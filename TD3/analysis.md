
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

## 6. Statistical uncertainty – Maryem

### 6.1 Methodology

We use a 95% Wilson confidence interval to estimate the uncertainty associated with the observed wrong-answer frequency.

The sample contains 20 questions, and the confidence level is 95% (z = 1.96).

To evaluate a conservative scenario, we replace the observed error rate with the upper bound of the Wilson interval.

Conservative total cost per question:

T_upper = c + U × E + (a/20) × A

Where U is the Wilson upper bound, E = $200 and A = $2.

### 6.2 Original scenario

| Configuration | Wrong answers | Wilson interval | Observed total cost/question | Conservative cost/question |
|---|---:|---|---:|---:|
| GPT-OSS-20B | 2/20 | [2.79%, 30.10%] | $20.00019453 | $60.20783581 |
| GPT-OSS-120B | 1/20 | [0.89%, 23.61%] | $10.00038630 | $47.22756500 |
| TD2 routing | 0/20 | [0%, 16.11%] | $0.00024440 | $32.22626950 |

Although routing achieved 20 correct answers out of 20, its Wilson upper bound is 16.11%.

Routing remains the least expensive configuration among those with complete API-equivalent prices under this sensitivity scenario.

Therefore, Pair B's recommendation remains unchanged under the tested uncertainty assumptions.

### 6.3 Modified scenario

After the withdrawal of GPT-OSS-120B, the routing rule produces:

- 16 correct answers.
- 0 wrong answers.
- 4 abstentions.
- 20% abstention rate.
- 95% Wilson interval: [0%, 16.11%].
- API-equivalent cost per question: $0.00014940.
- Observed total cost per question: $0.40014940.
- Conservative total cost per question: $32.62617450.

The increase in observed total cost per question is:

$0.40014940 − $0.00024440 = $0.399905.

Although API costs decrease, business costs increase because four questions require manual handling.

Routing remains preferable to GPT-OSS-20B under both observed and conservative cost assumptions.

The withdrawn GPT-OSS-120B abstains on every question. Its zero observed error rate does not indicate reliability. Its API cost is currently reported as N/A in Pair A's table and requires confirmation because the assignment specifies that refused calls cost zero.

### 6.4 Reproducibility

Run the following commands from the repository root:

`python TD3/pair-c/uncertainty.py --error-cost 200 --abstention-cost 2`

`python TD3/pair-c/uncertainty.py --modified --error-cost 200 --abstention-cost 2`

Both commands were successfully executed and their numerical results reproduced.

Detailed analysis: `TD3/pair-c/uncertainty.md`.

## 7. Limitations

- Small sample size: only 20 questions were evaluated, resulting in wide confidence intervals.
- Evaluation bias: the routing rule was designed using the same TD1 questions.
- Correlated errors: models can agree on an incorrect answer, as observed in C09 and C19.
- Limited representativeness: all five individual-model errors concerned age-based questions.
- Missing prices: configurations with unavailable API prices retain N/A rather than zero.
- Verification costs: additional customer-facing checks were not included in the measured routing cost.
- Model availability: the withdrawal of GPT-OSS-120B causes four routing abstentions.
- Replay data: the day model uses stored traces rather than new executions.
- Statistical assumptions: the Wilson interval assumes independent observations with a common error probability. These assumptions may not hold for our benchmark.
- Conservative costs represent sensitivity estimates, not guaranteed maximum future costs.

## 8. Pair C conclusion

The tipping point between GPT-OSS-20B and TD2 routing is $0.0004987 per wrong answer.

Pair B assumes a business error cost of $200, which is above this threshold.

Our tipping point and uncertainty analyses support the routing recommendation under the tested assumptions and recorded costs.

However, independent evaluation on unseen questions and automatic customer-facing verification are necessary before production deployment.

## 9. Contributions

**Chaima:** tipping point methodology, Python implementation, business interpretation, Pair A cost cross-review and slide evidence preparation.

**Maryem:** Wilson confidence intervals, conservative cost analysis, modified-scenario uncertainty, limitations and reproducible Python implementation.

Both members contributed to integrating and verifying the final Pair C analysis.
