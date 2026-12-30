
import sys
import unittest
from pathlib import Path

# Add src folder to Python path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from extractor import (
    extract_name,
    extract_email,
    extract_experience,
    extract_skills
)


class TestResumeExtractor(unittest.TestCase):

    def test_extract_name(self):
        text = "Rahul Sharma\nEmail: rahul@gmail.com"
        self.assertEqual(extract_name(text), "Rahul Sharma")

    def test_extract_email(self):
        text = "Email: rahul@gmail.com"
        self.assertEqual(extract_email(text), "rahul@gmail.com")

    def test_extract_experience(self):
        text = "Total Experience: 5.5 years"
        self.assertEqual(extract_experience(text), 5.5)

    def test_extract_skills(self):
        text = "Skills: Python, SQL, AWS, Excel"
        result = extract_skills(text)

        for skill in ["Python", "SQL", "AWS", "Excel"]:
            self.assertIn(skill, result)

    def test_missing_email(self):
        text = "Rahul Sharma\nPython Developer"
        self.assertIsNone(extract_email(text))


if __name__ == "__main__":
    unittest.main()
