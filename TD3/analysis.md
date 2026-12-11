
# TD3 - Pair C: Analysis

## 1. Objective

The objective is to determine when one AI configuration
becomes more cost-effective than another, considering
API costs, wrong answers and abstentions.

## 2. Total cost per question

For each configuration:

T = c + (w / 20) * E + (a / 20) * A

Where:

- c: API-equivalent cost per question in USD.
- w: Number of wrong answers.
- a: Number of abstentions.
- E: Cost of one wrong answer in USD.
- A: Cost of one abstention in USD.
- 20: Total number of questions.

## 3. Tipping point

The tipping point is the error cost at which two
configurations have the same total cost per question.

We set:

T1 = T2

After rearranging:

E = [20 * (c2 - c1) + (a2 - a1) * A] / (w1 - w2)

If both configurations have the same number of wrong
answers, changing the error cost cannot change their
relative costs. Another variable must be selected.

## 4. Implementation and validation

The tipping point calculation is implemented in
TD3/analysis.py.

Run from the repository root:

    python TD3/analysis.py

The validation uses the professor's example based on
640 questions, with an expected tipping point of
approximately 2.36 USD.

This example is not a result of our own experiment.

## 5. Experimental results

## 5. Experimental results – Tipping point

### 5.1 Selected configurations

We compare GPT-OSS-20B alone with the TD2 routing rule using the results provided by Pair A in `TD3/configuration-table.csv`.

| Metric | GPT-OSS-20B | TD2 routing |
|---|---:|---:|
| Questions | 20 | 20 |
| Correct answers | 18 | 20 |
| Wrong answers | 2 | 0 |
| Abstentions | 0 | 0 |
| API-equivalent cost per question | $0.00019453 | $0.00024440 |

### 5.2 Calculation

Let E represent the business cost of one wrong answer.

GPT-OSS-20B:

T1 = 0.00019453 + (2/20) × E

TD2 routing:

T2 = 0.00024440

At the tipping point, both configurations have the same total cost:

0.00019453 + 0.1 × E = 0.00024440

E = (0.00024440 − 0.00019453) / 0.1

**Tipping point: E = $0.0004987 per wrong answer.**

### 5.3 Interpretation

- Below the tipping point, GPT-OSS-20B has a lower estimated total cost.
- At the tipping point, both configurations have the same estimated total cost.
- Above the tipping point, TD2 routing has a lower estimated total cost.

Routing is slightly more expensive in terms of API-equivalent cost, but it avoids two observed errors in our dataset.

### 5.4 Validation

The tipping point was reproduced using the Python function implemented in `TD3/analysis.py`.

### 5.5 Limitations and business decision
### 5.5 Business interpretation

Pair B selected a customer-facing use case in which an AI assistant provides sales-revenue figures to an online shop.

The assumed business costs are:

- Cost of one wrong answer: $200.
- Cost of one abstention: $2.

Our calculated tipping point is $0.0004987 per wrong answer.

Since $200 is significantly above this threshold, the tipping point analysis supports Pair B's recommendation to use the TD2 routing rule.

Using the observed outcomes, the estimated total costs per question are:

- GPT-OSS-20B: $20.00019453.
- TD2 routing: $0.00024440.

The estimated saving is $19.99995013 per question under the tested conditions.

However, because the result is customer-facing, routing must include an automatic verification mechanism before displaying the answer. This includes read-only SQL validation, result format validation and verification of age-related date intervals.

If verification fails, the answer must be withheld for independent calculation or manual review.

The cost and effectiveness of these additional checks were not measured. Therefore, the calculated tipping point and savings are conditional on the observed results and recorded API-equivalent costs.

Furthermore, zero observed errors on 20 questions does not guarantee zero errors in production.

Source: `TD3/decision.md` and `TD3/configuration-table.csv`.

## 6. Uncertainty

To be completed with the Wilson 95% confidence interval
and the evaluation of the decision at its upper bound.

## 7. Limitations

To be completed after the experimental analysis.
