import math
import csv
import argparse
from pathlib import Path

N = 20
Z = 1.96

TD3_DIR = Path(__file__).resolve().parents[1]


def wilson_interval(wrong, n=N):
    p = wrong / n
    denominator = 1 + Z**2 / n

    centre = (p + Z**2 / (2 * n)) / denominator

    half_width = (
        Z * math.sqrt(p * (1 - p) / n + Z**2 / (4 * n**2))
        / denominator
    )

    return max(0, centre - half_width), min(1, centre + half_width)


def total_cost(api_cost, wrong, abstentions,
               error_cost, abstention_cost):
    return (
        api_cost
        + (wrong / N) * error_cost
        + (abstentions / N) * abstention_cost
    )


def conservative_cost(api_cost, wrong, abstentions,
                      error_cost, abstention_cost):
    _, upper = wilson_interval(wrong)

    return (
        api_cost
        + upper * error_cost
        + (abstentions / N) * abstention_cost
    )


def parse_cost(value):
    if value is None or value.strip().upper() in ("", "N/A", "NA"):
        return None

    return float(value)


def analyse_table(filename, error_cost=None, abstention_cost=None):
    path = TD3_DIR / filename

    print(f"\nSource: {filename}")
    print("=" * 70)

    with path.open(encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            name = row["configuration"]
            correct = int(row["correct"])
            wrong = int(row["incorrect"])
            abstentions = int(row["abstentions"])

            api_cost = parse_cost(
                row["api_equivalent_per_question_usd_ex_tax"]
            )

            assert correct + wrong + abstentions == N, (
                f"Invalid question count: {name}"
            )

            lower, upper = wilson_interval(wrong)

            print(f"\nConfiguration: {name}")
            print(f"Correct: {correct}/{N}")
            print(f"Wrong: {wrong}/{N}")
            print(f"Abstentions: {abstentions}/{N}")
            print(f"Observed error rate: {wrong / N:.2%}")
            print(f"95% Wilson CI: [{lower:.2%}, {upper:.2%}]")

            if api_cost is None:
                print("API cost/question: N/A")
            else:
                print(f"API cost/question: ${api_cost:.8f}")

            if error_cost is not None and abstention_cost is not None:

                observed_penalty = (
                    wrong / N * error_cost
                    + abstentions / N * abstention_cost
                )

                conservative_penalty = (
                    upper * error_cost
                    + abstentions / N * abstention_cost
                )

                print(f"Observed business penalty: ${observed_penalty:.8f}")
                print(f"Conservative business penalty: ${conservative_penalty:.8f}")

                if api_cost is None:
                    print("Observed total cost: N/A")
                    print("Conservative total cost: N/A")

                else:
                    observed = total_cost(
                        api_cost, wrong, abstentions,
                        error_cost, abstention_cost
                    )

                    conservative = conservative_cost(
                        api_cost, wrong, abstentions,
                        error_cost, abstention_cost
                    )

                    print(f"Observed total cost: ${observed:.8f}")
                    print(f"Conservative total cost: ${conservative:.8f}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()

    parser.add_argument("--error-cost", type=float)
    parser.add_argument("--abstention-cost", type=float)
    parser.add_argument("--modified", action="store_true")

    args = parser.parse_args()

    if (args.error_cost is None) != (args.abstention_cost is None):
        parser.error("Provide both business costs or neither.")

    if args.error_cost is not None:
        if args.error_cost < 0 or args.abstention_cost < 0:
            parser.error("Business costs must be non-negative.")

    filename = (
        "modified-case-table.csv"
        if args.modified
        else "configuration-table.csv"
    )

    analyse_table(
        filename,
        args.error_cost,
        args.abstention_cost
    )
