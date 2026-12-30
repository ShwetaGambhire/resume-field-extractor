# Project Notes – Resume Field Extractor

## 1. Approach

I built a rule-based resume field extractor using Python regular expressions and a predefined skills dictionary.

The tool reads plain-text resumes and extracts four fields:

- Candidate name
- Email address
- Total years of experience
- Skills

I created a synthetic evaluation dataset containing 20 resumes and manually prepared the expected answers in ground_truth.json.

I used exact-match comparison for name, email and experience. Skills were compared using order-independent set comparison.

## 2. Technical Decisions

### Decision 1 – Rule-based extraction

I selected Python regular expressions instead of using a machine learning model or an external API.

**Reason:** The required fields have identifiable text patterns. A rule-based approach was lightweight, easy to debug and did not require external dependencies.

**Rejected:** Using an external LLM API because it would introduce API costs, dependencies and less predictable evaluation behaviour.

### Decision 2 – Separate extraction and evaluation

I kept extraction logic in extractor.py and evaluation logic in evaluator.py.

**Reason:** This separation makes the code easier to maintain, test and improve independently.

**Rejected:** Keeping extraction and evaluation in a single script because it would make the project harder to maintain and test.

## 3. Experiments

### Successful experiments

- Improved name extraction from 85% to 100%.
- Improved experience extraction from 90% to 100%.

### Unsuccessful experiment

I restricted name extraction to the first two resume lines.

The name accuracy dropped from 100% to 90%.

Two resumes failed because candidate names appeared after headings or contact information.

I reverted this change and retained the wider search approach.

## 4. Final Evaluation

The final evaluation used 20 synthetic resumes.

| Field | Accuracy |
|---|---:|
| Name | 100% |
| Email | 100% |
| Total Experience | 100% |
| Skills | 100% |

Five automated unit tests also passed successfully.

These results apply to the current synthetic dataset and should not be considered a guarantee of real-world accuracy.

## 5. Current Limitations / Unfinished Work

- The extractor currently supports plain-text resumes.
- PDF and DOCX extraction is not implemented.
- Skills are identified using a predefined dictionary.
- Unfamiliar resume layouts may affect name extraction.
- The evaluation dataset is limited to 20 synthetic resumes.
- More extensive testing with unseen real-world resume formats is still required.

## 6. What I Would Do With Another Day

If I had another day, I would:

1. Expand the evaluation dataset with more diverse resume formats.
2. Add more automated tests for edge cases.
3. Improve name extraction for unusual resume layouts.
4. Add PDF and DOCX resume support.
5. Evaluate the extractor on unseen resumes.
6. Explore an NLP-based approach and compare its performance against the current rule-based implementation.

## 7. Reproducing Results

Run the following command from the project root:

python run_all.py

This executes the automated unit tests followed by the evaluation script.