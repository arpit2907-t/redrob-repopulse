# leaderboard.py
# Generates localized student datasets and dynamic rankings based on performance scores.

def get_leaderboard_rank(candidate_scores):
    # Mock dataset of 12 anonymous student profiles from Indian engineering colleges
    student_data = [
        {"name": "Student Alpha", "college": "IIT Delhi", "domain": "Machine Learning", "scores": {"code_hygiene": 95, "architectural_depth": 90, "security_posture": 90}},
        {"name": "Student Beta", "college": "IIT Mandi", "domain": "Backend Engineering", "scores": {"code_hygiene": 90, "architectural_depth": 85, "security_posture": 80}},
        {"name": "Student Gamma", "college": "G.L. Bajaj Institute", "domain": "Fullstack Development", "scores": {"code_hygiene": 88, "architectural_depth": 80, "security_posture": 70}},
        {"name": "Student Delta", "college": "NIT Trichy", "domain": "Cloud Computing", "scores": {"code_hygiene": 85, "architectural_depth": 75, "security_posture": 85}},
        {"name": "Student Epsilon", "college": "DTU Delhi", "domain": "Frontend Development", "scores": {"code_hygiene": 92, "architectural_depth": 70, "security_posture": 60}},
        {"name": "Student Zeta", "college": "NSUT Delhi", "domain": "SecOps", "scores": {"code_hygiene": 80, "architectural_depth": 72, "security_posture": 90}},
        {"name": "Student Eta", "college": "BITS Pilani", "domain": "Data Science", "scores": {"code_hygiene": 88, "architectural_depth": 82, "security_posture": 65}},
        {"name": "Student Theta", "college": "VIT Vellore", "domain": "Backend Engineering", "scores": {"code_hygiene": 82, "architectural_depth": 75, "security_posture": 70}},
        {"name": "Student Iota", "college": "SRM IST", "domain": "Fullstack Development", "scores": {"code_hygiene": 80, "architectural_depth": 68, "security_posture": 60}},
        {"name": "Student Kappa", "college": "PEC Chandigarh", "domain": "Machine Learning", "scores": {"code_hygiene": 85, "architectural_depth": 78, "security_posture": 50}},
        {"name": "Student Lambda", "college": "Thapar University", "domain": "Cloud Computing", "scores": {"code_hygiene": 78, "architectural_depth": 70, "security_posture": 55}},
        {"name": "Student Mu", "college": "Manipal Institute", "domain": "Frontend Development", "scores": {"code_hygiene": 82, "architectural_depth": 65, "security_posture": 40}}
    ]
    
    # Calculate overall scores for mock students
    leaderboard = []
    for s in student_data:
        metrics = s["scores"]
        overall = round((metrics["code_hygiene"] + metrics["architectural_depth"] + metrics["security_posture"]) / 3.0, 1)
        leaderboard.append({
            "Name": s["name"],
            "College": s["college"],
            "Coding Domain": s["domain"],
            "Code Hygiene": metrics["code_hygiene"],
            "Architectural Depth": metrics["architectural_depth"],
            "Security Posture": metrics["security_posture"],
            "Overall Score": overall,
            "Is Candidate": False
        })
        
    # Calculate candidate's overall score
    cand_hygiene = candidate_scores.get("code_hygiene", 0)
    cand_depth = candidate_scores.get("architectural_depth", 0)
    cand_posture = candidate_scores.get("security_posture", 0)
    cand_overall = round((cand_hygiene + cand_depth + cand_posture) / 3.0, 1)
    
    # Insert candidate into leaderboard
    leaderboard.append({
        "Name": "Active Candidate (You)",
        "College": "Current Workspace",
        "Coding Domain": "SecOps / Backend",
        "Code Hygiene": cand_hygiene,
        "Architectural Depth": cand_depth,
        "Security Posture": cand_posture,
        "Overall Score": cand_overall,
        "Is Candidate": True
    })
    
    # Sort leaderboard by overall score in descending order
    leaderboard.sort(key=lambda x: x["Overall Score"], reverse=True)
    
    # Calculate rank and percentile
    total_students = len(leaderboard)
    candidate_rank = 1
    
    for i, entry in enumerate(leaderboard):
        entry["Rank"] = i + 1
        if entry["Is Candidate"]:
            candidate_rank = i + 1
            
    # Calculate percentile: (total - rank) / (total - 1) * 100
    if total_students > 1:
        percentile = round(((total_students - candidate_rank) / (total_students - 1)) * 100.0, 1)
    else:
        percentile = 100.0
        
    return leaderboard, candidate_rank, percentile
