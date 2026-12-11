# TD3 – Slide 3 Evidence

## Purpose

This document links the numerical figures presented on Slide 3 to their original data sources and reproducible calculations.

## Evidence table

| Figure | Value and unit | Source |
|---|---|---|
| Number of questions | 20 questions | `TD3/configuration-table.csv` |
| Business cost of one error | $200/error | `TD3/decision.md` – Use case |
| Business cost of one abstention | $2/abstention | `TD3/decision.md` – Use case |
| GPT-20B API cost | $0.00019453/question | `TD3/configuration-table.csv` – GPT-20B alone |
| Routing API cost | $0.00024440/question | `TD3/configuration-table.csv` – TD2 routing |
| GPT-20B wrong answers | 2/20 | `TD3/pair-b/person1.md` |
| Routing wrong answers | 0/20 | `TD3/pair-b/person2.md` |
| Tipping point | $0.0004987/error | `TD3/analysis.py` and `TD3/analysis.md`, Section 5 |
| GPT-20B estimated total cost | $20.00019453/question | `TD3/decision.md` |
| Routing estimated total cost | $0.00024440/question | `TD3/decision.md` |

## Reproduce the tipping point

Run from the repository root:

`python -c "from TD3.analysis import tipping_point; print(tipping_point(0.00019453, 2, 0, 0.00024440, 0, 0, 2))"`

Expected result: approximately $0.0004987 per wrong answer.

## Limitations

The business costs are assumptions, not measured company expenses. The routing API cost excludes the proposed additional verification mechanism.

## Pending evidence

- Exact trace records and dated price rows supporting the API costs.
- Wilson confidence interval and upper-bound cost analysis.
- Actual spending evidence.
- Modified-case figures.
- Verification of three evidence links by another team member.

The evidence table must be checked against the final version of Slide 3 before submission.