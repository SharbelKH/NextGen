"""TD 3, Step 1 (pair A): configuration table on the data of the day.

Run from the root of the repository:

    python3 -B TD3/configuration_table.py
    python3 -B TD3/configuration_table.py --withdrawn openai/gpt-oss-120b

The first command writes TD3/configuration-table.csv (prices of the day, 11/12/2026).
The second applies the modified case of the day (the withdrawn model answers every call
with HTTP 404, no value, no token counter) and writes TD3/modified-case-table.csv.

Inputs, all read from the repository:
- TD1/kit-td1/traces-td1.csv      real TD1 traces of the five models (108 rows, retries included)
- TD1/kit-td1/reference-td1.csv   our reference values (compared only after each decision)
- TD3/traces-day-model.csv        twenty replayed lines of the day model, as received
- TD3/day-prices.csv              dated prices of the paid routes, as received
- TD2/pair-a/skeleton-multi-llm-en.py   our vote_k_sur_n of TD 2
"""
import argparse
import csv
import importlib.util
import sys
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[1]
TD1_TRACES = ROOT / "TD1" / "kit-td1" / "traces-td1.csv"
REFERENCE = ROOT / "TD1" / "kit-td1" / "reference-td1.csv"
DAY_TRACES = ROOT / "TD3" / "traces-day-model.csv"
DAY_PRICES = ROOT / "TD3" / "day-prices.csv"
SKELETON = ROOT / "TD2" / "pair-a" / "skeleton-multi-llm-en.py"
QUESTIONS = 20
CASES = [f"C{i:02d}" for i in range(1, QUESTIONS + 1)]

M120 = ("groq", "openai/gpt-oss-120b")
M20 = ("groq", "openai/gpt-oss-20b")
COHERE = ("openrouter", "cohere/north-mini-code:free")
QWEN = ("groq", "qwen/qwen3.8-27b")
DOTS = ("openrouter", "dots-studio/dots-3-note-preview:free")
DAY = ("openrouter", "inclusionai/ling-3.0-flash-sante:free")

# Routing rule of TD 2 (TD2/pair-c/routing-policy.md, section 2): family F2 (age on a reference
# date) goes to gpt-oss-120b, every other family to gpt-oss-20b. Fallback (section 4): the next
# available model with 100 % TD1 accuracy on the same family, else defer when a quota refills
# before the deadline, else abstain. On F2 no other TD1 model has 4/4, and a withdrawn model has
# no refill: the question has no answer.
F2_CASES = {"C02", "C08", "C09", "C11"}
FALLBACK_100_PERCENT = {}  # family F2: no second model at 100 % in TD1


def route(case):
    return M120 if case in F2_CASES else M20


CONFIGURATIONS = [
    ("1 gpt-oss-20b alone", "single", [M20], 1),
    ("2 gpt-oss-120b alone", "single", [M120], 1),
    ("3 day model alone (ling-3.0-flash-sante)", "single", [DAY], 1),
    ("4 2-of-3 quorum of TD 2", "quorum", [M120, COHERE, QWEN], 2),
    ("5 2-of-3 quorum of the day", "quorum", [M120, M20, DAY], 2),
    ("6 routing rule of TD 2", "routing", [M20, M120], None),
    ("7 3-of-5 quorum of TD 2 (optional)", "quorum", [M120, M20, COHERE, QWEN, DOTS], 3),
]


def read_csv(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def load_vote():
    sys.path.insert(0, str(SKELETON.parent))  # the skeleton imports sandbox_sqlite next to it
    spec = importlib.util.spec_from_file_location("skeleton", SKELETON)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return lambda proposals, k: module.Orchestrateur.vote_k_sur_n(None, proposals, k)


def load_calls(withdrawn):
    """All calls per (case, member), in file order, last one last. Retries are kept."""
    calls = {}
    for row in read_csv(TD1_TRACES) + read_csv(DAY_TRACES):
        key = (row["case_id"], (row["provider"], row["model_requested"]))
        calls.setdefault(key, []).append(row)
    if withdrawn:
        for case in CASES:
            for member in [m for m in {M120, M20, COHERE, QWEN, DOTS, DAY} if m[1] == withdrawn]:
                calls[(case, member)] = [{
                    "case_id": case, "provider": member[0], "model_requested": member[1],
                    "value": "", "verdict": "access_error", "http_status": "404",
                    "tokens_prompt": "", "tokens_completion": "", "cost_native": "",
                    "latency_ms": "", "nature": "modified case",
                }]
    return calls


def load_prices():
    prices = {}
    for row in read_csv(DAY_PRICES):
        try:
            pin, pout = float(row["input_usd_per_million"]), float(row["output_usd_per_million"])
        except ValueError:
            pin = pout = None
        prices[(row["provider"], row["model_id"])] = (pin, pout, row["price_date"], row["price_source"])
    return prices


def answered(row):
    """A call that returned an answer: HTTP 200 with token counters."""
    return row["http_status"] == "200" and row["tokens_prompt"] != ""


def value_of(row):
    ok = row["verdict"] in {"correct", "incorrect"} and row["value"] != ""
    return int(row["value"]) if ok else None


def outcome(value, reference):
    if value is None:
        return "abstention"
    return "correct" if value == reference else "incorrect"


def build(withdrawn):
    vote = load_vote()
    calls = load_calls(withdrawn)
    prices = load_prices()
    refs = {r["case_id"]: int(r["revenue_cents"]) for r in read_csv(REFERENCE)}
    assert set(refs) == set(CASES), "reference-td1.csv must hold C01-C20"
    table = []
    for name, kind, members, k in CONFIGURATIONS:
        used = []  # every call issued by this configuration
        counts = {"correct": 0, "incorrect": 0, "abstention": 0}
        for case in CASES:
            if kind == "routing":
                first = route(case)
                issued = calls[(case, first)]
                used += issued
                value = value_of(issued[-1])
                if value is None and issued[-1]["verdict"] == "access_error":
                    for nxt in FALLBACK_100_PERCENT.get(case, []):
                        used += calls[(case, nxt)]
                        value = value_of(calls[(case, nxt)][-1])
                        break
            else:
                proposals = []
                for member in members:
                    issued = calls[(case, member)]
                    used += issued
                    value = value_of(issued[-1])
                    proposals.append(SimpleNamespace(
                        provider=member[0], model_requested=member[1], value=value,
                        verdict="executed" if value is not None else "error"))
                if kind == "single":
                    value = proposals[0].value
                else:
                    value = vote(proposals, k)["value"]  # the reference is not passed to the vote
            counts[outcome(value, refs[case])] += 1
        assert sum(counts.values()) == QUESTIONS

        known = [c for c in used if answered(c)]
        failures = [c for c in used if c["http_status"] != "200"]
        costed, subtotal = 0, 0.0
        for c in known:
            pin, pout, _, _ = prices.get((c["provider"], c["model_requested"]), (None, None, "", ""))
            if pin is not None:
                costed += 1
                # Output counted once: on Groq the reasoning tokens are inside tokens_completion.
                subtotal += (int(c["tokens_prompt"]) * pin + int(c["tokens_completion"]) * pout) / 1e6
        complete = costed == len(known)
        natures = sorted({c["nature"] for c in used})
        spend_known = all(c["cost_native"] != "" or c["provider"] == "groq" for c in known)
        spend = sum(float(c["cost_native"] or 0) for c in known)
        panel = sorted({m for m in members} if kind != "routing" else {route(c) for c in CASES})
        table.append({
            "configuration": name,
            "panel": " + ".join(m[1] for m in members),
            "threshold": f"{k} of {len(members)}" if kind == "quorum" else
                         ("F2 -> gpt-oss-120b, other families -> gpt-oss-20b" if kind == "routing" else "1 of 1"),
            "case_ids": "C01-C20",
            "nature": " + ".join(natures),
            "questions_submitted": QUESTIONS,
            "correct": counts["correct"],
            "incorrect": counts["incorrect"],
            "abstentions": counts["abstention"],
            "access_failures": len(failures),
            "attempts": len(used),
            "known_usage_attempts": len(known),
            "costed_attempts": costed,
            "coverage": f"{costed}/{len(known)}" if known else "N/A (no call returned an answer)",
            "input_tokens": sum(int(c["tokens_prompt"]) for c in known),
            "output_tokens": sum(int(c["tokens_completion"]) for c in known),
            "elapsed_seconds": round(sum(float(c["latency_ms"] or 0) for c in known) / 1000, 1),
            "actual_spend_usd_ex_tax": f"{spend:.6f}" if spend_known else "N/A",
            "actual_spend_evidence": "cost_native of OpenRouter :free routes = 0; Groq free plan (course site, "
                                     "'Your path': free Groq and OpenRouter accounts), cost_native empty",
            "api_equivalent_usd_ex_tax": f"{subtotal:.6f}" if complete and known else "N/A",
            "known_subtotal_usd_ex_tax": "" if complete and known else (f"{subtotal:.6f}" if costed else "N/A"),
            "api_equivalent_per_question_usd_ex_tax": f"{subtotal / QUESTIONS:.8f}" if complete and known else "N/A",
            "price_date": "; ".join(f"{m[1]} {prices[m][2]}" for m in panel),
            "price_source": "TD3/day-prices.csv (" + "; ".join(sorted({prices[m][3] for m in panel})) + ")",
            "trace_file": "TD1/kit-td1/traces-td1.csv" + (" + TD3/traces-day-model.csv" if DAY in members else ""),
            "limitations": limitations(kind, members, complete, withdrawn),
        })
    return table


def limitations(kind, members, complete, withdrawn):
    notes = []
    if not complete:
        missing = [m[1] for m in members if m in (COHERE, DOTS, DAY)]
        notes.append("no dated paid route of the exact same model for " + ", ".join(missing) + ": total N/A")
    if DAY in members:
        notes.append("day-model lines are replayed (counters of the original run, not a consumption of the day)")
    if kind == "routing":
        notes.append("first model of the rule only; the check of the use case (quorum or reference) is not included")
    if withdrawn:
        notes.append(f"modified case: {withdrawn} refused, HTTP 404, one refused call per question asked to it")
    notes.append("twenty questions of one batch, last attempt settles the outcome, every attempt is counted")
    return "; ".join(notes)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--withdrawn", help="model_id refused with HTTP 404 (modified case of the day)")
    args = parser.parse_args()
    table = build(args.withdrawn)
    out = ROOT / "TD3" / ("modified-case-table.csv" if args.withdrawn else "configuration-table.csv")
    with open(out, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(table[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(table)
    for row in table:
        print(f"{row['configuration']:<45} attempts {row['attempts']:>3}  fail {row['access_failures']:>2}  "
              f"cov {row['coverage']:<6} in {row['input_tokens']:>6} out {row['output_tokens']:>6}  "
              f"api {row['api_equivalent_usd_ex_tax']:>9} sub {row['known_subtotal_usd_ex_tax'] or '-':>9} "
              f"/q {row['api_equivalent_per_question_usd_ex_tax']:>11}  "
              f"{row['correct']}/{row['incorrect']}/{row['abstentions']}")
    print(f"written: {out.relative_to(ROOT).as_posix()}")


if __name__ == "__main__":
    main()
