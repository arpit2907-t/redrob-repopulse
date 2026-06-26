# ats_evaluator.py
# Calculates ATS match compatibility scores based on candidate performance metrics and target roles.

def calculate_ats_match(metrics, role):
    # Standardize inputs
    role = role.strip()
    
    # Mock profiles specifying weights for metrics: (code_hygiene, architectural_depth, security_posture)
    profiles = {
        "Junior Python Developer": {
            "weights": {"code_hygiene": 0.50, "architectural_depth": 0.30, "security_posture": 0.20},
            "threshold": 70,
            "feedback": {
                "pass": "Strong code hygiene; candidate is well-suited for hands-on Junior Python Developer tasks.",
                "fail": "Improve code cleanliness, input validations, and error handling before proceeding."
            }
        },
        "Security Engineer": {
            "weights": {"code_hygiene": 0.20, "architectural_depth": 0.20, "security_posture": 0.60},
            "threshold": 80,
            "feedback": {
                "pass": "Exceptional security posture; candidate is ready to join the SecOps security engineering pipeline.",
                "fail": "Candidate failed security checks; critical vulnerabilities must be resolved first."
            }
        },
        "Enterprise Solutions Architect": {
            "weights": {"code_hygiene": 0.20, "architectural_depth": 0.60, "security_posture": 0.20},
            "threshold": 75,
            "feedback": {
                "pass": "Deep architectural foundation; demonstrates strong structural design principles.",
                "fail": "Architectural depth is insufficient; focus on design patterns and modular layouts."
            }
        },
        "Data Scientist": {
            "weights": {"code_hygiene": 0.40, "architectural_depth": 0.40, "security_posture": 0.20},
            "threshold": 70,
            "feedback": {
                "pass": "Competent analytical skills; code hygiene and model layouts are suitable for statistical execution.",
                "fail": "Refine programming structures and standard hygiene practices for production models."
            }
        },
        "Machine Learning Engineer": {
            "weights": {"code_hygiene": 0.30, "architectural_depth": 0.50, "security_posture": 0.20},
            "threshold": 75,
            "feedback": {
                "pass": "Well-balanced system engineering and ML design depth; ready for scalable pipeline creation.",
                "fail": "Candidate lacks architectural depth required for large-scale model orchestration."
            }
        },
        "DevOps Cloud Engineer": {
            "weights": {"code_hygiene": 0.20, "architectural_depth": 0.40, "security_posture": 0.40},
            "threshold": 78,
            "feedback": {
                "pass": "Strong foundations in environment configuration patterns and system security hygiene.",
                "fail": "Elevate security practices and system architecture knowledge to protect cloud infrastructure."
            }
        },
        "Fullstack Web Developer": {
            "weights": {"code_hygiene": 0.40, "architectural_depth": 0.30, "security_posture": 0.30},
            "threshold": 75,
            "feedback": {
                "pass": "Solid programming versatility; meets essential software design and validation criteria.",
                "fail": "Strengthen code cleanliness and core security metrics for deployment readiness."
            }
        },
        "Frontend UI Specialist": {
            "weights": {"code_hygiene": 0.60, "architectural_depth": 0.30, "security_posture": 0.10},
            "threshold": 70,
            "feedback": {
                "pass": "Very strong formatting and logic verification capabilities; ready for high-fidelity UIs.",
                "fail": "Improve overall formatting accuracy, logic hygiene, and component design patterns."
            }
        },
        "Backend API Engineer": {
            "weights": {"code_hygiene": 0.30, "architectural_depth": 0.40, "security_posture": 0.30},
            "threshold": 75,
            "feedback": {
                "pass": "Strong logic structures and system validations; suitable for reliable backend APIs.",
                "fail": "Improve modular architecture design and secret protections in API endpoints."
            }
        },
        "QA Automation Tester": {
            "weights": {"code_hygiene": 0.50, "architectural_depth": 0.30, "security_posture": 0.20},
            "threshold": 68,
            "feedback": {
                "pass": "Accurate validation structures; shows strong potential for automation scripting.",
                "fail": "Cleanliness and structured logic metrics must be improved for automated test cases."
            }
        },
        "Data Engineer": {
            "weights": {"code_hygiene": 0.40, "architectural_depth": 0.45, "security_posture": 0.15},
            "threshold": 72,
            "feedback": {
                "pass": "Strong design modeling capabilities; ready for pipeline pipeline operations.",
                "fail": "Focus on data validation design patterns and logic isolation techniques."
            }
        },
        "Site Reliability Engineer (SRE)": {
            "weights": {"code_hygiene": 0.30, "architectural_depth": 0.30, "security_posture": 0.40},
            "threshold": 77,
            "feedback": {
                "pass": "Excellent combination of platform reliability, system design, and security measures.",
                "fail": "Improve infrastructure modularity and access security to guarantee system reliability."
            }
        },
        "Cybersecurity Analyst": {
            "weights": {"code_hygiene": 0.15, "architectural_depth": 0.15, "security_posture": 0.70},
            "threshold": 82,
            "feedback": {
                "pass": "Top-tier compliance and security metrics; highly recommended for system auditing tasks.",
                "fail": "Security controls and system scanning thresholds are currently insufficient."
            }
        },
        "Product Manager (Technical)": {
            "weights": {"code_hygiene": 0.20, "architectural_depth": 0.60, "security_posture": 0.20},
            "threshold": 65,
            "feedback": {
                "pass": "Strong grasp of product modularity, system flows, and technical dependency models.",
                "fail": "Improve theoretical understanding of system architectures and service designs."
            }
        },
        "Blockchain Developer": {
            "weights": {"code_hygiene": 0.20, "architectural_depth": 0.40, "security_posture": 0.40},
            "threshold": 80,
            "feedback": {
                "pass": "Strong encryption fundamentals and layout patterns; ready for decentralized services.",
                "fail": "Critical gaps in access security and contract validations must be addressed."
            }
        }
    }
    
    # Find matching profile or fallback to a default even distribution
    profile = profiles.get(role)
    if not profile:
        # Check case-insensitive match or substring matches
        for key in profiles:
            if role.lower() in key.lower() or key.lower() in role.lower():
                profile = profiles[key]
                break
        
        # Fallback if no match
        if not profile:
            profile = {
                "weights": {"code_hygiene": 0.34, "architectural_depth": 0.33, "security_posture": 0.33},
                "threshold": 70,
                "feedback": {
                    "pass": "General suitability standards met; proceeding with next pipeline evaluation steps.",
                    "fail": "Candidate metrics require general improvement across all domains."
                }
            }
            
    # Calculate weighted compatibility score
    hygiene = metrics.get("code_hygiene", 0)
    depth = metrics.get("architectural_depth", 0)
    posture = metrics.get("security_posture", 0)
    
    w = profile["weights"]
    match_score = (hygiene * w["code_hygiene"]) + (depth * w["architectural_depth"]) + (posture * w["security_posture"])
    match_percentage = round(match_score, 1)
    
    # Determine feedback
    status = "pass" if match_percentage >= profile["threshold"] else "fail"
    feedback_str = profile["feedback"][status]
    
    return {
        "match_percentage": match_percentage,
        "hiring_feedback": feedback_str,
        "feedback": feedback_str
    }
