import math

N = 20
Z = 1.96


def wilson_interval(wrong, n=N):
    p = wrong / n

    denominator = 1 + Z**2 / n

    centre = (p + Z**2 / (2 * n)) / denominator

    half_width = (
        Z * math.sqrt(p * (1 - p) / n + Z**2 / (4 * n**2))
        / denominator
    )

    return max(0, centre - half_width), min(1, centre + half_width)


def total_cost(api_cost, wrong, abstentions, error_cost, abstention_cost):
    return (
        api_cost
        + (wrong / N) * error_cost
        + (abstentions / N) * abstention_cost
    )


def conservative_cost(api_cost, wrong, abstentions, error_cost, abstention_cost):
    _, upper = wilson_interval(wrong)

    return (
        api_cost
        + upper * error_cost
        + (abstentions / N) * abstention_cost
    )


if __name__ == "__main__":
    print("95% Wilson confidence intervals")
    print("-" * 50)

    for wrong in range(21):
        lower, upper = wilson_interval(wrong)

        print(
            f"{wrong:2d}/20 errors | "
            f"Rate: {wrong / N:6.1%} | "
            f"CI: [{lower:.1%}, {upper:.1%}]"
        )
