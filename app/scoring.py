import re

TECH_KEYWORDS = [
    "python", "java", "c", "c++", "sql", "flask", "django", "html", "css", "javascript",
    "react", "node", "machine learning", "data structures", "algorithms", "git", "github",
    "rest api", "mongodb", "mysql", "postgresql", "pandas", "numpy", "tensorflow", "pytorch"
]

SECTION_KEYWORDS = [
    "education", "skills", "projects", "experience", "internship", "certification", "summary"
]


def calculate_ats_score(text):
    score = 0
    clean = text.lower()

    found_sections = sum(1 for s in SECTION_KEYWORDS if s in clean)
    score += min(found_sections * 8, 40)

    found_skills = sum(1 for k in TECH_KEYWORDS if k in clean)
    score += min(found_skills * 2, 30)

    word_count = len(clean.split())
    if 250 <= word_count <= 900:
        score += 15
    elif 150 <= word_count < 250 or 900 < word_count <= 1200:
        score += 8

    if re.search(r"github|linkedin|portfolio", clean):
        score += 10

    if re.search(r"%|improved|developed|built|designed|implemented|optimized", clean):
        score += 5

    return min(score, 100)


def resume_recommendations(text, ats_score):
    clean = text.lower()
    recs = []

    for section in SECTION_KEYWORDS:
        if section not in clean:
            recs.append(f"Add a clear '{section.title()}' section.")

    if "github" not in clean:
        recs.append("Add your GitHub profile link for technical credibility.")
    if "linkedin" not in clean:
        recs.append("Add your LinkedIn profile link.")
    if "project" not in clean:
        recs.append("Add at least 2 strong academic or personal projects with tech stack and outcomes.")
    if "experience" not in clean and "internship" not in clean:
        recs.append("Include internship, freelance, volunteer, or project-based experience.")
    if len(clean.split()) < 250:
        recs.append("Your resume may be too short. Add measurable project impact and detailed skills.")

    missing_skills = [skill for skill in ["sql", "git", "data structures", "algorithms"] if skill not in clean]
    if missing_skills:
        recs.append("Consider adding or improving these important skills: " + ", ".join(missing_skills))

    if ats_score < 60:
        recs.append("Resume ATS alignment is low. Use role-specific keywords from job descriptions.")
    elif ats_score < 80:
        recs.append("Resume is decent, but it can be improved by adding stronger achievements and job-specific keywords.")
    else:
        recs.append("Resume is ATS-friendly overall. Focus on tailoring it for each job role.")

    return recs