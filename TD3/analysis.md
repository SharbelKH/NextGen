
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

Pending the configuration table from Pair A and the
outcomes and business assumptions from Pair B.

The final analysis will include:

- The two selected configurations.
- Their API-equivalent costs per question.
- Their wrong answers and abstentions.
- The cost of an error and an abstention.
- The calculated tipping point.
- The interpretation below and above the tipping point.
- The position of our business use case.

## 6. Uncertainty

To be completed with the Wilson 95% confidence interval
and the evaluation of the decision at its upper bound.

## 7. Limitations

To be completed after the experimental analysis.
