from .scoring import resume_recommendations

ROLE_SKILL_MAP = {
    "python developer": ["Python", "Flask/Django", "SQL", "APIs", "Git", "OOP", "Debugging"],
    "java developer": ["Java", "Spring Boot", "OOP", "SQL", "REST APIs", "Git", "DSA"],
    "frontend developer": ["HTML", "CSS", "JavaScript", "React", "Responsive UI", "Git"],
    "backend developer": ["Python/Java", "APIs", "Databases", "Authentication", "Cloud basics"],
    "data analyst": ["Excel", "SQL", "Python", "Pandas", "Power BI/Tableau", "Statistics"],
    "ml engineer": ["Python", "NumPy", "Pandas", "Machine Learning", "TensorFlow/PyTorch", "Deployment"]
}


def roadmap_from_designation(designation, job_description):
    role = designation.strip().lower()
    skills = ROLE_SKILL_MAP.get(role, ["Communication", "Problem Solving", "Project Work", "Core Fundamentals"])

    plan = {
        "designation": designation,
        "skills_required": skills,
        "study_plan": [
            "Week 1-2: Understand role fundamentals and revise core concepts.",
            "Week 3-4: Build mini projects related to the role.",
            "Week 5-6: Practice coding, aptitude, and interview questions.",
            "Week 7-8: Tailor resume, solve mock interviews, and apply to jobs."
        ],
        "job_description_analysis": f"Based on the given job description, focus on keywords, tools, frameworks, and project experience relevant to {designation}."
    }
    return plan


def roadmap_from_resume(extracted_text):
    clean = extracted_text.lower()
    matched_roles = []

    if "python" in clean or "flask" in clean:
        matched_roles.append("Python Developer")
    if "java" in clean:
        matched_roles.append("Java Developer")
    if "html" in clean or "css" in clean or "javascript" in clean:
        matched_roles.append("Frontend Developer")
    if "sql" in clean or "database" in clean:
        matched_roles.append("Backend Developer")
    if "machine learning" in clean or "tensorflow" in clean or "pytorch" in clean:
        matched_roles.append("ML Engineer")

    if not matched_roles:
        matched_roles = ["Software Engineer Trainee", "Junior Developer", "Graduate Engineer Trainee"]

    improvements = resume_recommendations(extracted_text, 60)

    return {
        "recommended_roles": matched_roles,
        "improvements": improvements,
        "next_steps": [
            "Strengthen 2-3 core skills based on target job role.",
            "Add measurable project achievements.",
            "Practice aptitude, MCQ, and coding daily.",
            "Attend mock HR and technical interviews regularly."
        ]
    }