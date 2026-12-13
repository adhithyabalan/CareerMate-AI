import re


def calculate_resume_score(resume_text):

    text = resume_text.lower()

    scores = {}
    suggestions = []

    # 1. Structure and Completeness - 20 marks
    structure = 0

    sections = [
        "education",
        "skills",
        "projects",
        "experience",
        "internship",
        "certifications"
    ]

    found_sections = sum(
        section in text for section in sections
    )

    structure += min(found_sections * 3, 15)

    if re.search(r"\b[\w.+-]+@[\w.-]+\.[a-z]{2,}\b", text):
        structure += 5
    else:
        suggestions.append("Add a professional email address.")

    scores["Structure and Completeness"] = structure

    # 2. Technical Skills - 20 marks
    technical_skills = [
        "python", "java", "c++", "sql", "html",
        "css", "javascript", "machine learning",
        "deep learning", "pandas", "numpy",
        "tensorflow", "pytorch", "django",
        "flask", "git", "excel", "statistics",
        "power bi", "tableau"
    ]

    found_skills = [
        skill for skill in technical_skills
        if skill in text
    ]

    skill_score = min(len(found_skills) * 2, 20)

    scores["Technical Skills"] = skill_score

    if len(found_skills) < 5:
        suggestions.append(
            "Highlight relevant technical skills and tools."
        )

    # 3. Projects and Practical Work - 25 marks
    project_score = 0

    if "project" in text:
        project_score += 10

    if any(word in text for word in [
        "developed", "created", "implemented", "built"
    ]):
        project_score += 5

    if any(word in text for word in [
        "using", "technology", "framework", "tools"
    ]):
        project_score += 5

    if any(word in text for word in [
        "result", "improved", "accuracy", "performance"
    ]):
        project_score += 5

    scores["Projects and Practical Work"] = project_score

    if project_score < 15:
        suggestions.append(
            "Add project descriptions explaining your work, "
            "technologies and results."
        )

    # 4. Education - 15 marks
    education_score = 0

    if "education" in text:
        education_score += 7

    if any(word in text for word in [
        "bachelor", "b.tech", "b.e.", "degree",
        "b.sc", "mca", "master", "university", "college"
    ]):
        education_score += 8

    scores["Education"] = education_score

    if education_score < 15:
        suggestions.append(
            "Include your degree, institution and relevant education details."
        )

    # 5. Readability and Formatting - 10 marks
    readability = 0

    word_count = len(text.split())

    if 150 <= word_count <= 1200:
        readability += 5
    else:
        suggestions.append(
            "Review resume length and remove unnecessary content."
        )

    if "\n" in resume_text:
        readability += 5

    scores["Readability and Formatting"] = readability

    # 6. Achievements and Certifications - 10 marks
    achievement_score = 0

    if any(word in text for word in [
        "achievement", "award", "accomplishment"
    ]):
        achievement_score += 5

    if any(word in text for word in [
        "certification", "certified", "certificate"
    ]):
        achievement_score += 5

    scores["Achievements and Certifications"] = achievement_score

    # Final score
    total_score = sum(scores.values())

    if achievement_score == 0:
        suggestions.append(
            "Consider adding relevant achievements or certifications "
            "if you have them. These are optional for freshers."
        )

    return {
        "total_score": total_score,
        "category_scores": scores,
        "suggestions": suggestions,
        "identified_skills": found_skills
    }