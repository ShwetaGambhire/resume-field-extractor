# Baseline Evaluation Results

## Approach

Implemented a rule-based resume field extractor using Python regular expressions and a predefined skill dictionary.

## Dataset

- Total synthetic resumes: 20
- Ground-truth answers: Manually prepared
- Evaluation method: Exact-match comparison
- Skills comparison: Order-independent set comparison

## Accuracy Results

| Field | Correct | Total | Accuracy |
|---|---:|---:|---:|
| Name | 17 | 20 | 85% |
| Email | 20 | 20 | 100% |
| Experience | 18 | 20 | 90% |
| Skills | 20 | 20 | 100% |

## Five Historical Baseline Failures-Before Improvements

1. Resume 08: Name extraction included the `Name:` label.
2. Resume 11: Experience format `2 years experience` was not recognized.
3. Resume 12: Experience format containing `professional` was not recognized.
4. Resume 16: Extractor identified `CURRICULUM VITAE` instead of the candidate name.
5. Resume 17: Extractor identified the email line instead of the candidate name.

## Initial Observations

Email and skill extraction performed well on this dataset. Name extraction was affected by resume formatting and contact information placement. Experience extraction struggled with variations in wording.

## Next Steps

Experiment with alternative extraction rules, compare the results against the baseline, and document both successful and unsuccessful changes.

## Experiment 2 – Improved Experience Extraction

**Change attempted:** Modified the regular expression to recognize additional experience formats, including optional wording such as "of professional experience".

**Baseline experience accuracy:** 18/20 (90%)

**Improved experience accuracy:** 20/20 (100%)

**Result:** Improvement of 10 percentage points.

**Observation:** The updated regular expression successfully extracted decimal experience values and different experience sentence structures from the evaluation dataset.

## Final Evaluation Results

| Field | Baseline | Final |
|---|---:|---:|
| Name | 85% | 100% |
| Email | 100% | 100% |
| Experience | 90% | 100% |
| Skills | 100% | 100% |

The final rule-based extractor achieved 100% exact-match accuracy on the 20 synthetic resumes.

**Limitation:** This result applies only to the current synthetic evaluation dataset. It does not establish 100% accuracy on real-world resumes with unseen formats.
## Experiment 3 – Restricting Name Search to the First Two Lines

**Change attempted:** Restricted candidate name extraction to the first two resume lines.

**Reason for testing:** To determine whether limiting the search area could simplify name identification.

**Previous accuracy:** 20/20 (100%).

**Experimental accuracy:** 18/20 (90%).

**Result:** Accuracy decreased by 10 percentage points.

**Failures observed:**
- Resume 16: Expected Rahul Desai, predicted None.
- Resume 17: Expected Nikhil Jain, predicted None.

**Explanation:** Both resumes contained headings or contact information before the candidate's name. Restricting the search area prevented the extractor from identifying these names.

**Decision:** Reverted the change and retained the wider search approach, which achieved better accuracy on the evaluation dataset.

## Final Evaluation – Failure Analysis

The final evaluation was performed on 20 synthetic resumes using manually prepared ground-truth answers.

All four fields achieved 100% accuracy.

- Name: 20/20 correct
- Email: 20/20 correct
- Total experience: 20/20 correct
- Skills: 20/20 correct

**Final evaluation failures: 0**

Since the final evaluation produced no incorrect predictions, there are no genuine final failures to report in the five-worst-failures section.

### Historical Failure Analysis

During earlier development and experiments, the following failures were observed:

1. Resume 08 – Name extraction included an unwanted label.
2. Resume 11 – Experience extraction returned None instead of 2.0.
3. Resume 12 – Experience extraction returned None instead of 3.5.
4. Resume 16 – Name extraction initially failed to identify Rahul Desai.
5. Resume 17 – Name extraction initially failed to identify Nikhil Jain.

These issues were investigated and addressed through subsequent improvements.

The restrictive first-two-lines experiment also demonstrated that narrowing the search area reduced name accuracy from 100% to 90%.

**Conclusion:** Historical failures were used to guide improvements. The final implementation achieved 100% field-level accuracy on the current evaluation dataset.
