# Pair C — Uncertainty Analysis

## 1. Objective

The objective is to evaluate the uncertainty of the observed
error rates and determine whether the recommended configuration
remains preferable under a more conservative assumption.

## 2. Observed Error Rate

Observed error rate = Number of wrong answers / 20

The evaluation is based on the 20 TD1 questions.

## 3. 95% Wilson Confidence Interval

| Wrong answers | Observed error rate | Lower bound | Upper bound |
|---|---|---|---|
| 0/20 | 0% | 0% | 16.1% |
| 1/20 | 5% | 0.9% | 23.6% |
| 2/20 | 10% | 2.8% | 30.1% |
| 3/20 | 15% | 5.2% | 36.0% |

Even if a configuration makes no errors on the 20 questions,
this does not guarantee that its true error rate is zero.

## 4. Conservative Cost Calculation

Initial total cost per question:

TC = C + (W/20) * E + (A/20) * S

Conservative total cost per question:

TC_upper = C + U * E + (A/20) * S

Where:

- C: API-equivalent cost per question
- W: number of wrong answers
- E: cost of one wrong answer
- A: number of abstentions
- S: cost of one abstention
- U: upper bound of the Wilson confidence interval

The abstention rate is kept unchanged for this sensitivity analysis.

## 5. Results

Pending results from Pairs A and B.

## 6. Limitations

- The evaluation contains only 20 questions.
- The questions may not represent all future requests.
- Models can make correlated errors.
- Quorum agreement does not guarantee correctness.
- API prices and model availability may change.
- The confidence interval assumes independent observations
  with a common error probability, which may not hold here.
- The upper-bound calculation is a conservative scenario,
  not a guaranteed maximum cost.

## 7. Conclusion

Pending the comparison between observed and conservative costs.
