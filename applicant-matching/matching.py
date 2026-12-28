
import csv

ALIASES = {
    "py": "python",
    "js": "javascript",
    "postgres": "postgresql",
    "psql": "postgresql",
    "react.js": "react",
    "reactjs": "react",
    "amazon web services": "aws"
}


def normalize_skill(skill):
    skill = skill.strip().lower()
    return ALIASES.get(skill, skill)


def normalize_skills(skill_string):
    if not skill_string:
        return set()

    return {
        normalize_skill(skill)
        for skill in skill_string.split(";")
        if normalize_skill(skill)
    }


def count_duplicates(skill_string):
    if not skill_string:
        return 0

    original = [
        normalize_skill(s)
        for s in skill_string.split(";")
        if normalize_skill(s)
    ]

    return len(original) - len(set(original))


def load_applicants():
    applicants = []
    total_duplicates = 0

    with open("applicants.csv", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        for row in reader:
            total_duplicates += count_duplicates(row["skills"])

            applicants.append({
                "applicant_id": row["applicant_id"].strip(),
                "skills": normalize_skills(row["skills"]),
                "years": int(row["years"])
            })

    return applicants, total_duplicates


if __name__ == "__main__":
    applicants, duplicates = load_applicants()

    print("Total applicants:", len(applicants))
    print("Repeated skills removed:", duplicates)

    print("\nFirst 3 applicants:")
    for applicant in applicants[:3]:
        print(applicant)
