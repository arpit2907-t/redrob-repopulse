# recommendations.py
# Provides dynamic career and technical enhancement schedules based on metrics, roles, and study speed constraints.

def get_enhancement_tips(metrics, role="Junior Python Developer", hours_per_day=2):
    """
    Simulates a web search lookup (e.g., 'Redrob Code interview patterns for ' + role)
    and constructs a highly specific, time-blocked 3-day roadmap.
    """
    # Simulated search query log trace
    search_query = f"Redrob Code interview patterns for {role}"
    
    try:
        hours_per_day = int(hours_per_day)
    except Exception:
        hours_per_day = 2
    hours_per_day = max(1, min(4, hours_per_day))
    
    role_lower = role.lower().strip() if role else ""
    schedule = []
    
    # Calculate time slices
    t_dsa = f"{hours_per_day * 0.3:.1f} hrs"
    t_core = f"{hours_per_day * 0.4:.1f} hrs"
    t_vet = f"{hours_per_day * 0.3:.1f} hrs"
    
    if 'frontend' in role_lower or 'ui' in role_lower:
        schedule = [
            # Day 1
            {
                "day": "Day 1",
                "time_allocated": t_dsa,
                "topic": "JavaScript Event Loops",
                "assessment_target": "Understand microtasks/macrotasks execution order and callback queues"
            },
            {
                "day": "Day 1",
                "time_allocated": t_core,
                "topic": "DOM Throttle/Debounce Techniques",
                "assessment_target": "Write robust custom wrappers for search bar and scroll listeners"
            },
            {
                "day": "Day 1",
                "time_allocated": t_vet,
                "topic": "Redrob Frontend Assessment: Performance Vetting",
                "assessment_target": "Analyze UI frame drop rates and refactor heavy DOM mutations"
            },
            # Day 2
            {
                "day": "Day 2",
                "time_allocated": t_dsa,
                "topic": "Async Event Queueing",
                "assessment_target": "Resolve race conditions in multiple parallel API requests"
            },
            {
                "day": "Day 2",
                "time_allocated": t_core,
                "topic": "Redux & Context State Management",
                "assessment_target": "Design modular state containers and drop redundant store updates"
            },
            {
                "day": "Day 2",
                "time_allocated": t_vet,
                "topic": "Redrob Frontend Assessment: State Integrity",
                "assessment_target": "Verify clean updates without layout thrashing"
            },
            # Day 3
            {
                "day": "Day 3",
                "time_allocated": t_dsa,
                "topic": "UI Component Composition",
                "assessment_target": "Compose reusable compound components with React 19 specs"
            },
            {
                "day": "Day 3",
                "time_allocated": t_core,
                "topic": "Tailwind & CSS Layout Optimization",
                "assessment_target": "Implement smooth directional route changes using view transitions"
            },
            {
                "day": "Day 3",
                "time_allocated": t_vet,
                "topic": "Redrob Frontend Assessment: Final Mock Suite",
                "assessment_target": "Build and bundle a high-performance candidate search dashboard"
            }
        ]
    elif 'fullstack' in role_lower or 'python' in role_lower:
        schedule = [
            # Day 1
            {
                "day": "Day 1",
                "time_allocated": t_dsa,
                "topic": "SOLID Principles",
                "assessment_target": "Practice Single Responsibility and Dependency Inversion layouts"
            },
            {
                "day": "Day 1",
                "time_allocated": t_core,
                "topic": "Service Layer Design Patterns",
                "assessment_target": "Isolate database logic from endpoint controllers cleanly"
            },
            {
                "day": "Day 1",
                "time_allocated": t_vet,
                "topic": "Redrob Backend Assessment: Auth Security",
                "assessment_target": "Remediate plaintext storage and implement SHA-256 secure hashes"
            },
            # Day 2
            {
                "day": "Day 2",
                "time_allocated": t_dsa,
                "topic": "RESTful API Design Rules",
                "assessment_target": "Implement custom validation rules and standardized JSON errors"
            },
            {
                "day": "Day 2",
                "time_allocated": t_core,
                "topic": "API Idempotency Rules",
                "assessment_target": "Prevent duplicate operations using unique request UUID tags"
            },
            {
                "day": "Day 2",
                "time_allocated": t_vet,
                "topic": "Redrob Backend Assessment: Logic Integrity",
                "assessment_target": "Integrate concurrent request safeguards into database workflows"
            },
            # Day 3
            {
                "day": "Day 3",
                "time_allocated": t_dsa,
                "topic": "HashMap Optimizations",
                "assessment_target": "Implement O(1) average lookup times and minimize hash collisions"
            },
            {
                "day": "Day 3",
                "time_allocated": t_core,
                "topic": "SQL Indexing & Query Trees",
                "assessment_target": "Write optimized query filters and analyze execution plans"
            },
            {
                "day": "Day 3",
                "time_allocated": t_vet,
                "topic": "Redrob Backend Assessment: Production Audit",
                "assessment_target": "Execute comprehensive pytest suite on secure backend API endpoints"
            }
        ]
    elif 'machine' in role_lower or 'learning' in role_lower or 'data' in role_lower:
        schedule = [
            # Day 1
            {
                "day": "Day 1",
                "time_allocated": t_dsa,
                "topic": "Linear Algebra & Tensor Bounds",
                "assessment_target": "Validate tensor dimensionality compatibility checks at runtime"
            },
            {
                "day": "Day 1",
                "time_allocated": t_core,
                "topic": "NumPy Vectorization Techniques",
                "assessment_target": "Eliminate nested loops by refactoring code to use NumPy vector operations"
            },
            {
                "day": "Day 1",
                "time_allocated": t_vet,
                "topic": "Redrob ML Assessment: Model Vetting",
                "assessment_target": "Vetting model prediction speeds and testing inference latency"
            },
            # Day 2
            {
                "day": "Day 2",
                "time_allocated": t_dsa,
                "topic": "Matrix Inversion Complexities",
                "assessment_target": "Compute determinants and invert high-dimensional covariance matrices safely"
            },
            {
                "day": "Day 2",
                "time_allocated": t_core,
                "topic": "Distributed Data Pipelines",
                "assessment_target": "Design robust ETL and stream synchronization pipelines for massive records"
            },
            {
                "day": "Day 2",
                "time_allocated": t_vet,
                "topic": "Redrob ML Assessment: Pipeline Reliability",
                "assessment_target": "Handle data drift and ensure consistent model feature inputs"
            },
            # Day 3
            {
                "day": "Day 3",
                "time_allocated": t_dsa,
                "topic": "ML Algorithm Foundations",
                "assessment_target": "Describe metrics (AUC-ROC, F1) and bias-variance compromises"
            },
            {
                "day": "Day 3",
                "time_allocated": t_core,
                "topic": "MLOps Feature Stores",
                "assessment_target": "Ensure low-latency online/offline feature consistency across nodes"
            },
            {
                "day": "Day 3",
                "time_allocated": t_vet,
                "topic": "Redrob ML Assessment: System Vetting",
                "assessment_target": "Deploy a containerized end-to-end recommendation system matching candidates"
            }
        ]
    else:
        # Fallback default schedule
        schedule = [
            {
                "day": "Day 1",
                "time_allocated": t_dsa,
                "topic": "SOLID Principles",
                "assessment_target": "Apply Single Responsibility and Dependency Inversion guidelines"
            },
            {
                "day": "Day 1",
                "time_allocated": t_core,
                "topic": "Service Layer Design Patterns",
                "assessment_target": "Decouple domain business logic from view layer routes"
            },
            {
                "day": "Day 1",
                "time_allocated": t_vet,
                "topic": "Redrob Backend Assessment: Security Audit",
                "assessment_target": "Encrypt passwords with secure hashing methods"
            },
            {
                "day": "Day 2",
                "time_allocated": t_dsa,
                "topic": "HashMap Optimizations",
                "assessment_target": "Design collision-resistant dictionary lookups"
            },
            {
                "day": "Day 2",
                "time_allocated": t_core,
                "topic": "API Design Guidelines",
                "assessment_target": "Construct standardized REST API endpoints and error payloads"
            },
            {
                "day": "Day 2",
                "time_allocated": t_vet,
                "topic": "Redrob Backend Assessment: System Vetting",
                "assessment_target": "Ensure all tests pass using the standard pytest pipeline"
            },
            {
                "day": "Day 3",
                "time_allocated": t_dsa,
                "topic": "Idempotent Routing",
                "assessment_target": "Secure database operations against duplicated calls"
            },
            {
                "day": "Day 3",
                "time_allocated": t_core,
                "topic": "Caching Mechanisms",
                "assessment_target": "Integrate Redis key-value evictions and read-through caching"
            },
            {
                "day": "Day 3",
                "time_allocated": t_vet,
                "topic": "Redrob Backend Assessment: Production Deployment",
                "assessment_target": "Deliver verified modular code package to candidate evaluation workspace"
            }
        ]
        
    return {"schedule": schedule}
