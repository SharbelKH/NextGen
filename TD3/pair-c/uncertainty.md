# Pair C — Uncertainty Analysis

## 1. Methodology

The observed error rate is calculated as the number of
incorrect answers divided by the 20 submitted questions.

A 95% Wilson confidence interval is used to quantify
statistical uncertainty.

The conservative cost is calculated using the upper bound
of the Wilson interval instead of the observed error rate.

## 2. Original scenario

Source: TD3/configuration-table.csv

| Configuration | Wrong | Abstentions | Error rate | 95% Wilson CI |
|---|---:|---:|---:|---|
| GPT-OSS-20B | 2 | 0 | 10% | [2.79%, 30.10%] |
| GPT-OSS-120B | 1 | 0 | 5% | [0.89%, 23.61%] |
| Day model | 2 | 0 | 10% | [2.79%, 30.10%] |
| TD2 quorum | 2 | 2 | 10% | [2.79%, 30.10%] |
| Day quorum | 1 | 0 | 5% | [0.89%, 23.61%] |
| TD2 routing | 0 | 0 | 0% | [0%, 16.11%] |
| 3-of-5 quorum (optional) | 0 | 4 | 0% | [0%, 16.11%] |

The routing rule achieved 20 correct answers out of 20.
However, its Wilson upper bound is 16.11%.

Zero observed errors do not guarantee zero future errors.

## 3. Conservative cost analysis

Observed total cost per question:

T = c + (w / 20) * E + (a / 20) * A

Conservative total cost per question:

T_upper = c + U * E + (a / 20) * A

Where:

- c: API-equivalent cost per question.
- w: number of wrong answers.
- a: number of abstentions.
- E: business cost of one wrong answer.
- A: business cost of one abstention.
- U: Wilson upper bound.

The observed abstention rate remains unchanged.

For GPT-OSS-20B:

T_upper = 0.00019453 + U_20B * E

For TD2 routing:

T_upper = 0.00024440 + U_routing * E

The final numerical comparison depends on Pair B's
business cost parameters.

Configurations with missing API-equivalent prices retain
N/A for their total costs. Their business penalties can
still be calculated separately.

## 4. Modified scenario

Source: TD3/modified-case-table.csv

| Configuration | Wrong | Abstentions | Error rate | 95% Wilson CI |
|---|---:|---:|---:|---|
| GPT-OSS-20B | 2 | 0 | 10% | [2.79%, 30.10%] |
| GPT-OSS-120B | 0 | 20 | 0% | [0%, 16.11%] |
| Day model | 2 | 0 | 10% | [2.79%, 30.10%] |
| TD2 quorum | 1 | 9 | 5% | [0.89%, 23.61%] |
| Day quorum | 0 | 4 | 0% | [0%, 16.11%] |
| TD2 routing | 0 | 4 | 0% | [0%, 16.11%] |
| 3-of-5 quorum (optional) | 0 | 7 | 0% | [0%, 16.11%] |

After the withdrawal of GPT-OSS-120B, the routing rule
still produces no incorrect answers but abstains on
4 of the 20 questions.

The withdrawn model alone abstains on every question.
Its zero observed error rate does not indicate reliability.

The Wilson interval measures the wrong-answer frequency
per submitted question, not accuracy among answered
questions or model availability.

For the withdrawn model, the upper-bound calculation
with a fixed 100% abstention rate is not a coherent joint
outcome scenario. It should not be interpreted as a
realistic conservative total cost.

The withdrawal demonstrates the importance of considering
both incorrect answers and abstentions.
## 4.1 Numerical conservative cost comparison

### Business assumptions

Source: TD3/decision.md (Pair B).

- Use case: customer-facing sales-revenue assistant.
- Cost of one wrong answer: E = $200.
- Cost of one abstention: A = $2.
- These costs are illustrative business assumptions.

### Original scenario

All costs are expressed in USD per submitted question.

| Configuration | Observed total | Conservative business penalty | Conservative total |
|---|---:|---:|---:|
| GPT-OSS-20B | 20.00019453 | 60.20764128 | 60.20783581 |
| GPT-OSS-120B | 10.00038630 | 47.22717870 | 47.22756500 |
| Day model | N/A | 60.20764128 | N/A |
| TD2 quorum | N/A | 60.40764128 | N/A |
| Day quorum | N/A | 47.22717870 | N/A |
| TD2 routing | 0.00024440 | 32.22602510 | 32.22626950 |
| 3-of-5 quorum | N/A | 32.62602510 | N/A |

The routing rule remains the cheapest configuration
among those with complete API-equivalent prices.

Pair B's recommendation therefore remains unchanged
under the Wilson upper-bound sensitivity scenario.

However, the conservative routing cost increases from
$0.00024440 to $32.22626950 per question.

This highlights the uncertainty associated with
observing zero errors on only 20 questions.

### Modified scenario

| Configuration | Observed total | Conservative business penalty | Conservative total |
|---|---:|---:|---:|
| GPT-OSS-20B | 20.00019453 | 60.20764128 | 60.20783581 |
| GPT-OSS-120B | N/A | Not applicable | N/A |
| Day model | N/A | 60.20764128 | N/A |
| TD2 quorum | N/A | 48.12717870 | N/A |
| Day quorum | N/A | 32.62602510 | N/A |
| TD2 routing | 0.40014940 | 32.62602510 | 32.62617450 |
| 3-of-5 quorum | N/A | 32.92602510 | N/A |

The routing rule remains preferable to GPT-OSS-20B
under both observed and conservative cost assumptions.

The withdrawal increases the observed routing cost by:

0.40014940 - 0.00024440 = $0.399905 per question.

Although the API-equivalent call cost decreases,
the business cost increases because four questions
require manual handling.

The withdrawn GPT-OSS-120B has a 100% abstention rate.
The script's mechanical conservative penalty of
$34.22602510 is not a coherent joint outcome scenario
and is therefore excluded from the comparison.

Its observed business penalty is $2 per question.

Its API-equivalent cost remains N/A in Pair A's table.
This should be checked with Pair A because the
withdrawn calls consume no tokens.

### Interpretation

The routing recommendation is robust to the tested
uncertainty scenario among configurations with
complete prices.

Nevertheless, this does not establish reliability on
unseen questions or prove superiority over every
configuration with missing prices.

Independent evaluation and customer-facing verification
are necessary before production deployment.

Verification costs and effectiveness remain unmeasured.

## 5. Limitations

### Small sample size

Only 20 questions were evaluated. The confidence
intervals are therefore wide.

### Evaluation bias

The routing rule was designed using the same TD1
questions on which it was evaluated.

Its observed 100% accuracy does not demonstrate
generalisation to unseen questions.

### Correlated errors

Pair B identified wrong consensus on questions C09
and C19.

Agreement between models does not guarantee correctness.

### Limited representativeness

All five individual-model errors concerned age-based
questions. The benchmark may not represent the
distribution of future business requests.

### Missing API prices

Several configurations have incomplete API-equivalent
costs because dated paid prices are unavailable.

N/A must not be interpreted as zero.

### Additional verification costs

The routing cost includes only the initial model call.
Additional business verification costs are not included.

### Model availability

The withdrawal of GPT-OSS-120B causes four routing
abstentions, demonstrating dependence on model availability.

### Replay data

The day model uses replayed traces rather than new
live executions.

### Statistical assumptions

The Wilson interval assumes independent observations
with a common error probability.

These assumptions may not hold for related benchmark
questions or a routing rule designed on the same dataset.

The conservative cost is a sensitivity scenario, not
a guaranteed maximum cost.

## 6. Reproducibility

Original scenario:

    python TD3/pair-c/uncertainty.py

Modified scenario:

    python TD3/pair-c/uncertainty.py --modified

The script reads Pair A's configuration tables directly.
No new API calls are required.

## 7. Conclusion

Using Pair B's business assumptions of $200 per wrong
answer and $2 per abstention, TD2 routing remains the
lowest-cost configuration among those with complete
API-equivalent prices, both under observed costs and
the Wilson upper-bound sensitivity scenario.

The original recommendation is therefore unchanged
under the tested uncertainty assumptions.

After GPT-OSS-120B is withdrawn, routing remains
preferable to GPT-OSS-20B, although its abstention
rate increases to 20%.

These results are limited by the small benchmark,
evaluation bias, correlated errors, missing prices,
unmeasured verification costs and model availability.

The conservative cost is a sensitivity estimate,
not a guaranteed maximum or a prediction of future
business costs.

