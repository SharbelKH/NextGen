# TD3 cross-pair verification of Slide 3

**Reviewer** Valentina Candia (Pair B)  
**Review date** 11 December 2026  
**Result** All three figures reproduce from the original records and agree with final Slide 3 at its displayed precision.

## Evidence reviewed

- `origin/main` (`406007e589c0016b6904249baed7d83247b2f525`). Read `TD3/configuration-table.csv`, `TD3/decision.md`, `TD3/day-prices.csv`, `TD2/pair-c/routing-policy.md`, `TD1/kit-td1/traces-td1.csv` and `TD1/kit-td1/reference-td1.csv`.
- `origin/feature/td3-pair-c-analysis` (`d40b863df9d6e96bcba54ca596f94f52e5369d59`). Compared the independent calculations with `TD3/slide3-sources.md`, `TD3/analysis.md`, `TD3/pair-c/uncertainty.md` and the Wilson parameters in `TD3/pair-c/uncertainty.py`.
- Final deck. Compared the figures with Slide 3 in `TD3/slides.md` and its rendered layout in `TD3/slides.pdf`.

The calculations below use the saved branch records. The review made no model API calls.

## 1. Break-even error cost

In `TD3/configuration-table.csv`, configuration 1 (GPT-OSS 20B alone) has an API-equivalent cost of $0.00019453 per submitted question, 2 of 20 wrong and 0 of 20 abstentions. Configuration 6 (TD2 routing) has a call cost of $0.00024440, 0 of 20 wrong and 0 of 20 abstentions. Both rows cover C01–C20. As a cross-check, the GPT-OSS 20B trace values for C02 and C11 are 0 and 322,160 cents, against references of 590,320 and 446,690 cents.

Let `E` be the cost of one wrong answer. The abstention term is zero for both configurations.

```text
0.00019453 + (2 / 20) × E = 0.00024440
E = (0.00024440 − 0.00019453) / (2 / 20)
E = $0.0004987 per wrong answer
```

Using the costs as recorded in the table, routing has the lower estimated total above this threshold on the observed batch.

## 2. API-equivalent routing cost

Selected GPT-OSS 120B for the four F2 cases listed in `TD2/pair-c/routing-policy.md` and GPT-OSS 20B for the other 16. In `TD1/kit-td1/traces-td1.csv`, each selected `cell_id` had exactly one record, one attempt and HTTP 200. All 20 returned values matched the corresponding `revenue_cents` in `TD1/kit-td1/reference-td1.csv`.

The trace ID is `groq:openai/gpt-oss-<size>:<case>`. Prompt and completion counts come from `tokens_prompt` and `tokens_completion`.

| Case | Size | Prompt tokens | Completion tokens |
|---|---|---:|---:|
| C01 | 20b | 638 | 144 |
| C02 | 120b | 632 | 325 |
| C03 | 20b | 646 | 125 |
| C04 | 20b | 639 | 114 |
| C05 | 20b | 638 | 143 |
| C06 | 20b | 638 | 143 |
| C07 | 20b | 638 | 144 |
| C08 | 120b | 632 | 400 |
| C09 | 120b | 632 | 466 |
| C10 | 20b | 626 | 243 |
| C11 | 120b | 632 | 310 |
| C12 | 20b | 619 | 92 |
| C13 | 20b | 644 | 122 |
| C14 | 20b | 646 | 167 |
| C15 | 20b | 658 | 305 |
| C16 | 20b | 637 | 345 |
| C17 | 20b | 666 | 535 |
| C18 | 20b | 653 | 304 |
| C19 | 20b | 662 | 414 |
| C20 | 20b | 638 | 103 |

Applied the Groq Developer prices dated **2026-12-02** from `TD3/day-prices.csv` (CSV lines 2–3).

| Route | Selected calls | Prompt tokens | Completion tokens | USD per million input / output tokens | API-equivalent subtotal |
|---|---:|---:|---:|---:|---:|
| GPT-OSS 120B | 4 | 2,528 | 1,501 | $0.33 / $0.71 | $0.00189995 |
| GPT-OSS 20B | 16 | 10,286 | 3,443 | $0.17 / $0.36 | $0.00298810 |
| Total | 20 | 12,814 | 4,944 | | $0.00488805 |

```text
120B = (2,528 × 0.33 + 1,501 × 0.71) / 1,000,000 = $0.00189995
 20B = (10,286 × 0.17 + 3,443 × 0.36) / 1,000,000 = $0.00298810
Per question = $0.00488805 / 20 = $0.0002444025
```

The token totals match configuration 6. The cost rounds to **$0.00024440 per question**. Configuration 6 separately records $0 in actual lab spending. The API-equivalent estimate covers the routing calls and excludes the proposed verification step.

## 3. Conservative routing cost

Configuration 6 and the reference comparison both give `n = 20`, `x = 0` wrong answers and zero abstentions. For a two-sided 95% Wilson interval with `z = 1.96` and observed proportion `p = 0`, the lower bound is zero and the upper bound simplifies to `z² / (n + z²)`.

```text
Upper bound = 1.96² / (20 + 1.96²) = 0.161130125494933…
95% Wilson interval = [0%, 16.11%] at two decimal places
Conservative cost = 0.00024440 + 200 × 0.161130125494933… + 2 × (0 / 20)
                  = $32.2262694989866… per question
                  = $32.22626950 per question at eight decimal places
```

The $200 error cost and $2 abstention cost are the business assumptions in `TD3/decision.md`. This calculation uses the unrounded Wilson bound and the call cost recorded in configuration 6. Using the full-precision trace cost also rounds to $32.22626950. The result is a sensitivity estimate for the benchmark. Future requests may have a different error rate, especially since the routing rule was designed on these questions.

## Final Slide 3 comparison

| Figure | Independently verified | Final Slide 3 | Finding |
|---|---:|---:|---|
| Tipping point vs. GPT-OSS 20B | $0.0004987/error | $0.0004987 per error | Matches |
| Routing API-equivalent cost | $0.0002444025/question | $0.00024440 per question in the API-equivalent column | Matches after rounding |
| Conservative routing cost | $32.22626950/question | $32.22626950 per question in the Wilson sensitivity scenario | Matches |

No numerical discrepancies. Pair C's evidence file still labels cross-pair verification as pending. This review records its completion on behalf of Pair B.
