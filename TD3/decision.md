# TD3 — Pair B: use case and recommendation

## Use case

Our assistant gives an online shop a sales-revenue figure calculated from its orders. The shop is our customer. If we show it a wrong figure, we may need to correct it, handle a complaint or give a refund. If the assistant cannot answer, someone in our company checks the figure and replies later.

To compare the configurations, we use the examples from Lecture 3: **$200 for one wrong answer** and **$2 for one question with no answer**. These are assumptions for our use case, not costs measured at a real company.

## How we compared the configurations

Pair A calculated the API-equivalent cost of the model calls per question in `TD3/configuration-table.csv`. Pair B counted how often each configuration was correct, wrong or unable to answer on the same 20 questions. We combine those results as follows:

**Total cost per question = call cost per question + (wrong answers / 20 × $200) + (questions with no answer / 20 × $2).**

| Configuration | Wrong | No answer | Call cost per question | Total cost per question |
|---|---:|---:|---:|---:|
| GPT-20B alone | 2/20 | 0/20 | $0.00019453 | **$20.00019453** |
| GPT-120B alone | 1/20 | 0/20 | $0.00038630 | **$10.00038630** |
| Day model alone | 2/20 | 0/20 | N/A | **N/A**; error cost is $20 |
| TD2 2-of-3 quorum | 2/20 | 2/20 | N/A | **N/A**; error and no-answer cost is $20.20 |
| Day 2-of-3 quorum | 1/20 | 0/20 | N/A | **N/A**; error cost is $10 |
| TD2 routing rule | 0/20 | 0/20 | $0.00024440 | **$0.00024440** |

For example, GPT-120B alone gives `$0.00038630 + (1/20 × $200) = $10.00038630` per question. Routing gives `$0.00024440 + (0/20 × $200) + (0/20 × $2) = $0.00024440` per question.

`N/A` means that the exact model has no documented paid price in the data of the day. We can calculate the cost of its mistakes, but we cannot claim a complete API-equivalent total or treat the missing price as zero. Real lab spending is a separate quantity from the API-equivalent call costs used above.

## Recommendation

We recommend **our TD2 routing rule** for this customer-facing figure. On these 20 questions, it sent the four F2 questions to GPT-120B and the other 16 to GPT-20B. It gave **20 correct answers, no wrong answers and no abstentions**. Its calculated total is **$0.00024440 per question**, less than the other configurations' measured totals or known error costs on this batch.

Because a customer will see the result, we would add an **automatic check before showing the figure**. The code should reject SQL that is not read-only, verify the expected result format, and check that any age condition uses the date interval requested in the question. If the check fails, the system should withhold the figure for an independent calculation or manual review. The same check applies when a fallback model is used. This check is proposed; its cost and effect on the answers were not measured in our table.

This recommendation describes our **20 tested questions**. It does not prove that routing will always answer correctly on future questions.

### Evidence used

- `TD3/configuration-table.csv`: the six configuration rows, outcome counts and API-equivalent costs at the prices of the day.
- `TD3/pair-b/person1.md`: individual-model outcomes; Pair B's preliminary quorum and routing counts match the configuration table.
- `TD2/pair-c/routing-policy.md`: our TD2 question-family routing rule and checks.
- TD 3 assignment, Step 3, worked example (an abstention costs 2 USD; a figure shown to the customer, 200 USD per error) and Lecture 3, slide 33: the illustrative customer-facing error cost and manual-answer cost.
