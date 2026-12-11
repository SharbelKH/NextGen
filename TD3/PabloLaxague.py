"""TD 3, Person 1: right / wrong / no answer for each model alone.

Put this file in TD3/ and run it from anywhere (or with the Run button):

    python3 -B TD3/person1_individual_models.py

Rules (TD 3 assignment, Step 2, one model alone):
- right   : the value equals revenue_cents in the reference
- wrong   : the model returned a value, but another one
- no answer: the model returned no value (empty value or HTTP status other than 200)
If a question was retried, the last attempt settles the outcome (no question counted twice).
Check: right + wrong + no answer = 20 for each model.
"""

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]  # repository root (this file is in TD3/)


def read_csv(relative_path):
    with open(ROOT / relative_path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


refs = {
    r["case_id"]: int(r["revenue_cents"])
    for r in read_csv("TD1/kit-td1/reference-td1.csv")
}
CASES = sorted(refs)
rows = read_csv("TD1/kit-td1/traces-td1.csv") + read_csv("TD3/traces-day-model.csv")

MODELS = {
    "GPT-OSS-20B": "openai/gpt-oss-20b",
    "GPT-OSS-120B": "openai/gpt-oss-120b",
    "Day model (ling-3.0-flash-sante)": "inclusionai/ling-3.0-flash-sante:free",
}

for name, model_id in MODELS.items():
    mine = [r for r in rows if r["model_requested"] == model_id]
    by_case = {}
    for r in mine:
        by_case.setdefault(r["case_id"], []).append(r)  # file order, retries kept
    assert set(by_case) == set(CASES), f"{name}: missing {set(CASES) - set(by_case)}"

    correct = incorrect = abstention = 0
    wrong, mismatches = [], []
    for case in CASES:
        last = by_case[case][-1]  # the last attempt settles the outcome
        if last["value"] == "" or last["http_status"] != "200":
            abstention += 1
            continue
        if int(last["value"]) == refs[case]:
            correct += 1
            label = "correct"
        else:
            incorrect += 1
            label = "incorrect"
            wrong.append((case, int(last["value"]), refs[case]))
        if label != last["verdict"]:  # cross-check with the traces' own verdict
            mismatches.append((case, label, last["verdict"]))

    n = len(CASES)
    assert correct + incorrect + abstention == n
    print(
        f"{name}: rows={len(mine)} correct={correct} incorrect={incorrect} abst={abstention} "
        f"total={n} acc={correct/n:.0%} err={incorrect/n:.0%} abst_rate={abstention/n:.0%} "
        f"verdict_mismatch={mismatches}"
    )
    for case, value, reference in wrong:
        print(f"   wrong ({case!r}, returned {value}, reference {reference})")
