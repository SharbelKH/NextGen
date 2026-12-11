
import sys
from pathlib import Path
from collections import Counter

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import configuration_table as ct

refs = {
    r["case_id"]: int(r["revenue_cents"])
    for r in ct.read_csv(ct.REFERENCE)
}

def evaluate(withdrawn=None):
    calls = ct.load_calls(withdrawn)

    print("\n" + "=" * 70)
    print("MODIFIED CASE" if withdrawn else "ORIGINAL CASE")
    print("=" * 70)

    for name, kind, members, k in ct.CONFIGURATIONS[3:6]:

        counts = Counter()

        print(f"\n{name}")

        for case in ct.CASES:

            if kind == "routing":
                selected = [ct.route(case)]
            else:
                selected = members

            values = [
                ct.value_of(calls[(case, member)][-1])
                for member in selected
            ]

            if kind == "routing":
                result = values[0]
            else:
                votes = Counter(
                    v for v in values if v is not None
                )

                result = next(
                    (v for v, n in votes.items() if n >= k),
                    None
                )

            if result is None:
                outcome = "abstention"
            elif result == refs[case]:
                outcome = "correct"
            else:
                outcome = "incorrect"

            counts[outcome] += 1

            if outcome != "correct":
                print(
                    f"{case}: {outcome} | "
                    f"votes={values} | "
                    f"result={result} | "
                    f"reference={refs[case]}"
                )

        assert sum(counts.values()) == 20

        print(
            f"TOTAL: {counts['correct']} correct, "
            f"{counts['incorrect']} incorrect, "
            f"{counts['abstention']} abstentions"
        )


evaluate()
evaluate("openai/gpt-oss-120b")
