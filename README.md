# Resume Field Extractor

## Project Overview

A Python-based resume field extraction tool that reads plain-text resumes and extracts four key fields:

- Candidate name
- Email address
- Total years of experience
- List of skills

The project uses rule-based extraction with Python regular expressions and a predefined skills dictionary.

## Approach

I selected a rule-based approach because the task involves extracting specific fields from structured plain-text resumes. Regular expressions are lightweight, easy to understand, and do not require external model dependencies.

## Project Structure

```text
resume-field-extractor/
├── data/
│   ├── resumes/
│   └── ground_truth.json
├── src/
│   ├── extractor.py
│   ├── evaluator.py
│   └── main.py
├── tests/
│   └── test_extractor.py
├── baseline_results.md
├── requirements.txt
├── run_all.py
└── README.md
```

## Installation

Python 3.10 or later is recommended.

Clone the repository:

```bash
git clone https://github.com/ShwetaGambhire/resume-field-extractor.git
cd resume-field-extractor
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

No external dependencies are currently required.

## Run the Project

Execute all automated tests and the evaluation using one command:

```bash
python run_all.py
```

## Evaluation Dataset

- 20 synthetic plain-text resumes.
- Manually prepared ground-truth answers.
- Field-level exact-match evaluation.
- Skills evaluated using order-independent set comparison.

## Final Evaluation Results

| Field | Correct | Accuracy |
|---|---:|---:|
| Name | 20/20 | 100% |
| Email | 20/20 | 100% |
| Total Experience | 20/20 | 100% |
| Skills | 20/20 | 100% |

These results apply to the current synthetic evaluation dataset and do not guarantee equivalent performance on unseen real-world resumes.

## Testing

Automated tests are implemented using Python's built-in unittest framework.

Run tests separately:

```bash
python -m unittest discover -s tests -v
```

## Limitations

- The extractor is rule-based and may struggle with unfamiliar resume formats.
- Skills are identified using a predefined dictionary.
- Name extraction depends on the resume's text layout.
- Experience extraction may miss unusual wording or date-based employment histories.
- The current evaluation dataset is synthetic and limited to 20 resumes.

## Future Improvements

- Expand the evaluation dataset with diverse resume formats.
- Improve extraction rules for unusual layouts.
- Introduce support for PDF and DOCX resumes.
- Explore NLP-based extraction approaches.
- Evaluate performance on unseen real-world resumes.
