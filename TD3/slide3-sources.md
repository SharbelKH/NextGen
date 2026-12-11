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

## Statistical uncertainty evidence

| Figure | Value and unit | Source |
|---|---|---|
| Sample size | 20 questions | `TD3/configuration-table.csv` |
| Confidence level | 95% | `TD3/pair-c/uncertainty.py` |
| GPT-20B Wilson interval | [2.79%, 30.10%] | `TD3/pair-c/uncertainty.py` |
| GPT-120B Wilson interval | [0.89%, 23.61%] | `TD3/pair-c/uncertainty.py` |
| Routing Wilson interval | [0%, 16.11%] | `TD3/pair-c/uncertainty.py` |
| GPT-20B conservative cost | $60.20783581/question | `TD3/pair-c/uncertainty.py` |
| GPT-120B conservative cost | $47.22756500/question | `TD3/pair-c/uncertainty.py` |
| Routing conservative cost | $32.22626950/question | `TD3/pair-c/uncertainty.py` |

## Modified-case evidence

| Figure | Value and unit | Source |
|---|---|---|
| Routing correct answers | 16/20 | `TD3/modified-case-table.csv`, configuration 6 |
| Routing wrong answers | 0/20 | `TD3/modified-case-table.csv`, configuration 6 |
| Routing abstentions | 4/20 (20%) | `TD3/modified-case-table.csv`, configuration 6 |
| Routing API-equivalent cost | $0.00014940/question | `TD3/modified-case-table.csv`, configuration 6 |
| Routing observed total cost | $0.40014940/question | `TD3/pair-c/uncertainty.py` |
| Routing conservative cost | $32.62617450/question | `TD3/pair-c/uncertainty.py` |
| Increase in observed total cost | $0.399905/question | `TD3/analysis.md`, Section 6.3 |

## Reproduce the uncertainty calculations

Original scenario:

`python TD3/pair-c/uncertainty.py --error-cost 200 --abstention-cost 2`

Modified scenario:

`python TD3/pair-c/uncertainty.py --modified --error-cost 200 --abstention-cost 2`

Both commands were successfully executed and verified by Chaima using Maryem's implementation.

## Interpretation

The uncertainty analysis supports the routing recommendation under the tested assumptions. However, the conservative cost is a sensitivity estimate, not a guaranteed maximum cost.

The additional customer-facing verification costs remain unmeasured.
## Pending evidence

- Exact trace records and dated price rows supporting the API costs.
- Wilson confidence interval and upper-bound cost analysis.
- Actual spending evidence.
- Modified-case figures.
- Verification of three evidence links by another team member.

The evidence table must be checked against the final version of Slide 3 before submission.
## Exact routing cost evidence

Independent verification performed by Chaima Garoui.

### Trace source

File: `TD1/kit-td1/traces-td1.csv`

GPT-OSS-120B trace identifiers:

- groq:openai/gpt-oss-120b:C02
- groq:openai/gpt-oss-120b:C08
- groq:openai/gpt-oss-120b:C09
- groq:openai/gpt-oss-120b:C11

GPT-OSS-20B trace identifiers follow the pattern `groq:openai/gpt-oss-20b:<case_id>` for the remaining cases:

C01, C03, C04, C05, C06, C07, C10, C12, C13, C14, C15, C16, C17, C18, C19 and C20.

All 20 selected trace records have HTTP status 200.

### Dated price evidence

Source: `TD3/day-prices.csv`

| Model | CSV line | Input USD/1M tokens | Output USD/1M tokens | Price date |
|---|---:|---:|---:|---|
| GPT-OSS-120B | 2 | 0.33 | 0.71 | 2026-12-02 |
| GPT-OSS-20B | 3 | 0.17 | 0.36 | 2026-12-02 |

Provider price source: https://console.groq.com/docs/models

### Independent calculation

GPT-OSS-20B:

(10286 × 0.17 + 3443 × 0.36) / 1000000 = $0.00298810

GPT-OSS-120B:

(2528 × 0.33 + 1501 × 0.71) / 1000000 = $0.00189995

Total routing API-equivalent cost:

0.00298810 + 0.00189995 = $0.00488805

Cost per submitted question:

0.00488805 / 20 = $0.0002444025

Rounded result: $0.00024440 per question.

This independently reproduces configuration 6 in `TD3/configuration-table.csv`.

### Modified routing cost

After GPT-OSS-120B is withdrawn, the four F2 requests receive HTTP 404 refusals without token consumption.

The remaining 16 GPT-OSS-20B calls retain their original cost.

Modified API-equivalent cost per question:

0.00298810 / 20 = $0.000149405

Pair A's table reports $0.00014940.

The four abstentions add a business penalty of:

(4 / 20) × 2 = $0.40 per question.

### Verification result

The independently calculated original and modified routing costs agree with Pair A's reported values to the displayed precision.

No additional API calls were made during this verification.

These costs exclude additional customer-facing verification procedures.
## Independent verification by Maryem Dridi

All three evidence figures were independently reproduced:

| Figure | Reproduced value | Verification method |
|---|---:|---|
| Tipping point | $0.0004987/error | Execution of TD3/analysis.py |
| Routing API cost | $0.0002444025/question | Independent calculation from raw TD1 traces and dated prices |
| Conservative routing cost | $32.22626950/question | Execution of TD3/pair-c/uncertainty.py |

All three results match the reported figures to the displayed precision. No additional API calls were made.

Independent verification within Pair C: completed.

Cross-pair verification by a member of Pair A or Pair B: pending.