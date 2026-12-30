# import json
# Resume information

#name = "Shweta Gambhire"
#email = "shweta@example.com"
#experience = 5.5

#skills = ["Python", "SQL", "Power BI", "PySpark"]

# Store information in a dictionary

#resume = {
   # "name": name,
   # "email": email,
   # "total_years_experience": experience,
   # "skills": skills
#}

# Display resume information

#print(resume)
# Convert dictionary into JSON

#json_output = json.dumps(resume, indent=4)

#print("\nJSON Output:")
#print(json_output)
import json

from pathlib import Path
from extractor import extract_resume

# Find project directory
project_dir = Path(__file__).resolve().parent.parent

# Read resume text
resume_path = project_dir / "data" / "resumes" / "resume_01.txt"

with open(resume_path, "r", encoding="utf-8") as file:
    resume_text = file.read()

# Extract resume information
result = extract_resume(resume_text)

# Display JSON output
print(json.dumps(result, indent=4))