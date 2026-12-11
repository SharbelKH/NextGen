# TD3 — Pair A cross-review of Pair B's decision

## Reviewer

Pair A: Yehor Nalyvaiko, Oussama Meziane, Adam Nasri.

## What was reviewed

`TD3/decision.md` (Pair B, commit `7543eb7`): the total cost per question of the six configurations and the
recommendation for the use case "revenue figure shown to the customer", error cost 200 USD, abstention cost 2 USD.

## What was recomputed

The total cost per question of all six configurations, from `TD3/configuration-table.csv` (call cost per question,
wrong answers and questions with no answer) and the formula of the assignment, Step 2:

    total = call cost per question + (wrong / 20) x 200 + (no answer / 20) x 2

| Configuration | Wrong | No answer | Call cost per question | Error + abstention part | Total, recomputed | Pair B |
|---|---:|---:|---:|---:|---:|---:|
| GPT-20B alone | 2 of 20 | 0 of 20 | 0.00019453 | 20.00 | 20.00019453 | 20.00019453 ✔ |
| GPT-120B alone | 1 of 20 | 0 of 20 | 0.00038630 | 10.00 | 10.00038630 | 10.00038630 ✔ |
| Day model alone | 2 of 20 | 0 of 20 | N/A | 20.00 | N/A | N/A, 20 ✔ |
| TD2 2-of-3 quorum | 2 of 20 | 2 of 20 | N/A | 20.20 | N/A | N/A, 20.20 ✔ |
| Day 2-of-3 quorum | 1 of 20 | 0 of 20 | N/A | 10.00 | N/A | N/A, 10 ✔ |
| TD2 routing rule | 0 of 20 | 0 of 20 | 0.00024440 | 0.00 | 0.00024440 | 0.00024440 ✔ |

The outcome counts of lines 4 to 6 were also checked against Pair B's own script
(`TD3/pair-b/person2_quorum_routing.py`), which recounts the votes with `Counter` instead of our `vote_k_sur_n`:
same counts in the first table and in the modified case.

## What was found

1. **The figures are exact.** Every total matches to the last digit, and the recommended configuration (routing
   rule, 0 of 20 wrong, 0.00024440 USD per question) is the one with the lowest total on this batch.
2. **A broken evidence path.** The evidence list cites `TD2/TD2/pair-c/routing-policy.md`; the file is
   `TD2/pair-c/routing-policy.md`.
3. **The source of the two costs is not in the repository.** "Lecture 3 transcript, around 10:14–10:16" cannot be
   opened by the marker. The same values are written in the TD 3 assignment, Step 3, worked example ("An abstention
   costs 2 USD", "a figure shown to the customer, at 200 USD per error") and in Lecture 3, slide 33.
4. **The check differs from our written routing rule.** `TD2/pair-c/routing-policy.md`, section 3, says a
   customer-facing figure gets a **2-of-3 quorum** (reference if disagreement remains). `decision.md` names a
   different check (read-only SQL, result format, age interval). The assignment asks that a customer figure has a
   quorum or a deterministic check, and that the written rule and the code agree. The check also has no cost in the
   table: 0.00024440 USD is the cost of the first model only.

## What was fixed

- Finding 2: path corrected in `decision.md`.
- Finding 3: source line replaced by the assignment's Step 3 example and Lecture 3, slide 33.
- Finding 4: left to Pair B, who own the decision: either name the quorum of the routing policy as the check, or
  name a deterministic reference query, and say that the call cost of the check is not included.
