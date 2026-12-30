import re

# Skills that our extractor will recognize
KNOWN_SKILLS = [
    "Python",
    "SQL",
    "PySpark",
    "Power BI",
    "AWS",
    "Excel",
    "Tableau",
    "Databricks",
    "MongoDB",
    "Java",
    "Machine Learning",
    "Pandas"
]

# 1. Extract candidate name
def extract_name(resume_text):

    import re

    lines = resume_text.strip().splitlines()

    # Check for explicitly labelled candidate names first
    for line in lines:
        line = line.strip()

        match = re.match(
            r"^(?:candidate\s+)?name\s*:\s*(.+)$",
            line,
            re.IGNORECASE
        )

        if match:
            name = match.group(1).strip()

            if re.fullmatch(
                r"[A-Za-z]+(?:[ .'-]+[A-Za-z]+)*",
                name
            ):
                return name

    # Common headings and labels to ignore
    ignored_phrases = [
        "curriculum vitae",
        "resume",
        "cv",
        "professional summary",
        "profile",
        "contact",
        "email",
        "phone",
        "technical skills",
        "skills",
        "experience",
        "work experience",
        "professional experience",
        "career summary"
    ]

    # Look for a likely name in the first lines
    for line in lines[:15]:

        line = line.strip()

        if not line:
            continue

        # Skip email addresses and phone numbers
        if "@" in line or re.search(r"\d", line):
            continue

        # Skip common headings
        if line.lower().rstrip(":") in ignored_phrases:
            continue

        # Skip section labels
        if ":" in line:
            continue

        # Check whether line resembles a person's name
        if re.fullmatch(
            r"[A-Za-z]+(?:[ .'-]+[A-Za-z]+)*",
            line
        ):
            return line

    return None



# 2. Extract email
def extract_email(resume_text):

    pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b'

    result = re.search(pattern, resume_text)

    if result:
        return result.group()

    return None

# 3. Extract total experience
def extract_experience(resume_text):

    patterns = [
        # Example: Total Experience: 7 years
        r'(?:total\s+)?experience\s*[:\-]?\s*(\d+(?:\.\d+)?)\s*\+?\s*(?:years?|yrs?)',

        # Example: 2 years experience
        # Example: 3.5 years of professional experience
        r'(\d+(?:\.\d+)?)\s*\+?\s*(?:years?|yrs?)\s+(?:of\s+)?(?:professional\s+)?experience'
    ]

    for pattern in patterns:

        result = re.search(
            pattern,
            resume_text,
            re.IGNORECASE
        )

        if result:
            return float(result.group(1))

    return None

# 4. Extract skills
def extract_skills(resume_text):

    found_skills = []

    for skill in KNOWN_SKILLS:

        pattern = r'(?<!\w)' + re.escape(skill) + r'(?!\w)'

        if re.search(pattern, resume_text, re.IGNORECASE):
            found_skills.append(skill)

    return found_skills


def extract_resume(resume_text):

    result = {
        "name": extract_name(resume_text),
        "email": extract_email(resume_text),
        "total_years_experience": extract_experience(resume_text),
        "skills": extract_skills(resume_text)
    }

    return result