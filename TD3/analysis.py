# TD3 - Pair C
# Tipping point analysis

N = 20


def total_cost(api_cost, wrong, abstentions,
               error_cost, abstention_cost):
    return (
        api_cost
        + (wrong / N) * error_cost
        + (abstentions / N) * abstention_cost
    )


def tipping_point(c1, w1, a1, c2, w2, a2, A):
    # The error cost cannot change the decision
    # if both configurations have the same error count.
    if w1 == w2:
        return None

    return (
        N * (c2 - c1) + (a2 - a1) * A
    ) / (w1 - w2)
if __name__ == "__main__":

    # Professor's example: 640 questions
    api_difference = 0.00115
    wrong_avoided = 13
    extra_abstentions = 15
    abstention_cost = 2
    n = 640

    expected = (
        api_difference
        + (extra_abstentions / n) * abstention_cost
    ) / (wrong_avoided / n)

    # Equivalent frequencies scaled to our 20-question formula
    result = tipping_point(
        0.000245,
        13 * 20 / n,
        0,
        0.001395,
        0,
        15 * 20 / n,
        abstention_cost
    )

    assert abs(result - expected) < 1e-9

    print(f"Tipping point: ${result:.2f}")
    print("Test passed!")