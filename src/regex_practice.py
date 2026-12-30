import re

resume_text = """
Rahul Sharma
Email: rahul@gmail.com
Experience: 4 years
Skills: Python, SQL, AWS, Excel
"""

# Extract email

email_pattern = r'\S+@\S+'

result = re.search(email_pattern, resume_text)

if result:
    print("Email:", result.group())
else:
    print("Email not found")