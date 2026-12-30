import fitz
import re

SKILLS = [
    "Python", "Java", "JavaScript", "React",
    "Node.js", "SQL", "MongoDB", "Machine Learning",
    "Deep Learning", "Pandas", "NumPy", "Docker",
    "AWS", "Git", "HTML", "CSS", "Power BI"
]

ACTION_VERBS = [
    "developed", "created", "implemented",
    "designed", "managed", "built", "improved",
    "optimized", "led", "achieved"
]


def read_resume(path):
    with fitz.open(path) as doc:
        return "\n".join(page.get_text() for page in doc)


def extract_skills(text):
    return [
        skill for skill in SKILLS
        if re.search(
            r"(?<!\w)" + re.escape(skill) + r"(?!\w)",
            text,
            re.IGNORECASE
        )
    ]


def extract_action_verbs(text):
    return [
        verb for verb in ACTION_VERBS
        if re.search(r"\b" + verb + r"\b", text, re.IGNORECASE)
    ]


def extract_achievements(text):
    return [
        line.strip() for line in text.splitlines()
        if "%" in line or "award" in line.lower()
    ]


def analyze_resume(path):
    text = read_resume(path)

    if not text.strip():
        print("No readable text found in the PDF.")
        return

    print("\n===== RESUME ANALYSIS =====")
    print("\nTechnical Skills:")
    print(", ".join(extract_skills(text)) or "None found")

    print("\nAction Verbs:")
    print(", ".join(extract_action_verbs(text)) or "None found")

    print("\nPossible Achievements:")
    for line in extract_achievements(text):
        print("-", line)


if __name__ == "__main__":
    path = input("Enter resume PDF path: ").strip().strip('"')

    try:
        analyze_resume(path)
    except Exception as e:
        print("Error:", e)