## Outcomes of quorums and routing (Step 2)

### Method

- For each model and question, the last attempt determines the returned value.
- A 2-of-3 quorum requires at least two identical valid values.
- A model returning no value remains part of the panel but does not vote.
- The reference is used only after the decision to classify the outcome as correct, incorrect or abstention.
- The TD2 routing rule selects GPT-OSS-120B for family F2 (C02, C08, C09, C11) and GPT-OSS-20B for all other questions.

The verification script `person2_quorum_routing.py` independently implements majority voting using Python's `Counter`, while reusing Pair A's data-loading functions and routing rule.

Run from the repository root:

`python -B TD3/pair-b/person2_quorum_routing.py`

No API calls are required.

### Results (11/12/2026)

| Configuration | Correct | Incorrect | Abstentions | Accuracy | Error rate | Abstention rate |
|---|---:|---:|---:|---:|---:|---:|
| TD2 quorum (2-of-3) | 16 | 2 | 2 | 80% | 10% | 10% |
| Day quorum (2-of-3) | 19 | 1 | 0 | 95% | 5% | 0% |
| TD2 routing rule | 20 | 0 | 0 | 100% | 0% | 0% |

Each configuration sums to 20 questions. All results match Pair A's `configuration-table.csv`.

### Wrong consensus

All monetary values are expressed in cents.

| Configuration | Question | Returned value | Reference | Models agreeing on the wrong value |
|---|---|---:|---:|---|
| TD2 quorum | C09 | 0 | 487980 | Cohere and Qwen |
| TD2 quorum | C19 | 0 | 1990 | GPT-OSS-120B and Cohere |
| Day quorum | C19 | 0 | 1990 | GPT-OSS-120B and day model |

In all three cases, the remaining model returned the correct value. However, the majority selected an incorrect answer.

These cases demonstrate that agreement between models does not guarantee correctness, particularly when models share similar reasoning errors.

### Abstentions

| Configuration | Question | Model values | Reference |
|---|---|---|---:|
| TD2 quorum | C10 | 558980, 548920, no value | 558980 |
| TD2 quorum | C17 | 258180, 197080, 248490 | 258180 |

Neither question reached the required threshold of two matching values. Abstention prevents an unsupported answer from being returned, even when one model has the correct value.

### Observations and limitations

- The TD2 quorum returned 2 wrong answers and 2 abstentions out of 20 questions.
- The day quorum improved accuracy from 80% to 95%, but did not eliminate wrong consensus.
- The TD2 routing rule returned 20 correct answers out of 20.
- The routing rule was designed using the same TD1 questions, so its observed accuracy does not demonstrate generalisation to unseen questions.
- The routing results include first-model selection only, not additional use-case verification.
- Wrong consensus cannot be reliably detected through agreement alone. A deterministic check or independent reference is needed for high-risk decisions.
- The day model uses replayed traces.

### Modified case: GPT-OSS-120B withdrawn

GPT-OSS-120B returns HTTP 404 and no value. The quorum threshold remains two votes out of three.

| Configuration | Correct | Incorrect | Abstentions | Accuracy |
|---|---:|---:|---:|---:|
| TD2 quorum | 10 | 1 | 9 | 50% |
| Day quorum | 16 | 0 | 4 | 80% |
| TD2 routing rule | 16 | 0 | 4 | 80% |

All results match Pair A's `modified-case-table.csv`.

**TD2 quorum:** C09 remains a wrong consensus between Cohere and Qwen. Abstentions increase from 2 to 9.

**Day quorum:** C02, C11, C18 and C19 become abstentions. The remaining two models must agree to return a value.

**TD2 routing:** C02, C08, C09 and C11 become abstentions because no alternative model achieved 100% TD1 accuracy on family F2 under the existing fallback policy.

The withdrawal reduces the availability of correct answers in all three configurations. The day quorum and routing rule return no incorrect answers in this modified batch, but both abstain on 4 of 20 questions.

These results highlight the trade-off between correctness, availability and dependence on individual models.