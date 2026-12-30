import json
from pathlib import Path

from extractor import extract_resume


# Locate project folders
PROJECT_DIR = Path(__file__).resolve().parent.parent
RESUME_DIR = PROJECT_DIR / "data" / "resumes"
GROUND_TRUTH_FILE = PROJECT_DIR / "data" / "ground_truth.json"


# Load manually verified answers
with open(GROUND_TRUTH_FILE, "r", encoding="utf-8") as file:
    ground_truth = json.load(file)


FIELDS = [
    "name",
    "email",
    "total_years_experience",
    "skills"
]


def normalize_value(field, value):

    if value is None:
        return None

    if field == "name":
        return " ".join(value.split()).casefold()

    if field == "email":
        return value.strip().casefold()

    if field == "skills":
        return {skill.casefold() for skill in value}

    if field == "total_years_experience":
        return float(value)

    return value


# Store evaluation results
field_results = {
    field: {"correct": 0, "total": 0}
    for field in FIELDS
}

failures = []


# Evaluate each resume
for expected in ground_truth:

    resume_id = expected["resume_id"]
    resume_path = RESUME_DIR / f"{resume_id}.txt"

    with open(resume_path, "r", encoding="utf-8") as file:
        resume_text = file.read()

    predicted = extract_resume(resume_text)

    resume_errors = []

    for field in FIELDS:

        actual_value = predicted.get(field)
        expected_value = expected.get(field)

        is_correct = (
            normalize_value(field, actual_value)
            == normalize_value(field, expected_value)
        )

        field_results[field]["total"] += 1

        if is_correct:
            field_results[field]["correct"] += 1

        else:
            resume_errors.append({
                "field": field,
                "expected": expected_value,
                "predicted": actual_value
            })

    if resume_errors:
        failures.append({
            "resume_id": resume_id,
            "error_count": len(resume_errors),
            "errors": resume_errors
        })


# Print accuracy report
print("\n========== EVALUATION REPORT ==========")

for field, counts in field_results.items():

    accuracy = (
        counts["correct"] / counts["total"]
    ) * 100

    print(
        f"{field}: "
        f"{counts['correct']}/{counts['total']} "
        f"({accuracy:.2f}%)"
    )

# Print failure analysis
if failures:
    failures.sort(
        key=lambda item: item["error_count"],
        reverse=True
    )

    print("\n========== FIVE WORST FAILURES ==========")

    for failure in failures[:5]:
        print(f"\nResume: {failure['resume_id']}")
        print(f"Number of errors: {failure['error_count']}")

        for error in failure["errors"]:
            print(f"Field: {error['field']}")
            print(f"Expected: {error['expected']}")
            print(f"Predicted: {error['predicted']}")

else:
    print("\n========== FAILURE ANALYSIS ==========")
    print("No incorrect predictions were found.")
    print("Final evaluation failures: 0")

print("\n========== EVALUATION COMPLETED ==========")
