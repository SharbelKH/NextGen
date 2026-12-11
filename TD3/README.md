# TD3 — quantify and decide (11 December 2026)

Course TD 3: the cost of each configuration, the decision for a named use case and the three slides.
Assignment: https://storage.googleapis.com/docs.g.quanticfactory.io/ESILV/next-generation-ai/latest/students/kit-td1/enonce-td3-en.html
Hand-in: Sunday 13 December 2026, 23:59.

## Where each file is

| File | Content | Pair |
|---|---|---|
| `day-prices.csv`, `traces-day-model.csv`, `traces-day-model.jsonl`, `modified-case-en.md` | data of the day and modified case, as received at 13:30 (unchanged) | — |
| `configuration_table.py` | computes the configuration table from the traces and the prices of the day | A |
| `configuration-table.csv` | Step 1: the configuration table, prices of the day | A |
| `modified-case-table.csv` | Step 5: the same table with `openai/gpt-oss-120b` withdrawn | A |
| `decision.md` | Step 2: outcomes and decision | B |
| `analysis.md` | Step 3: tipping point, uncertainty, limits | C |
| `review-A.md`, `review-B.md`, `review-C.md` | cross-review | all |

## Rebuild the table (from the root of the repository)

    python3 -B TD3/configuration_table.py
    python3 -B TD3/configuration_table.py --withdrawn openai/gpt-oss-120b

The first command writes `TD3/configuration-table.csv`, the second `TD3/modified-case-table.csv`.
Inputs: `TD1/kit-td1/traces-td1.csv` (real TD1 traces, retries included), `TD1/kit-td1/reference-td1.csv`,
`TD3/traces-day-model.csv` (replay), `TD3/day-prices.csv`, and our `vote_k_sur_n` in
`TD2/pair-a/skeleton-multi-llm-en.py`. No network call.

## One call computed by hand

Question **C01**, model **`openai/gpt-oss-120b`** (Groq), trace `TD1/kit-td1/traces-td1.csv`, cell
`groq:openai/gpt-oss-120b:C01` (line 2 of the file, 2026-10-21 13:50:56 UTC):

- input tokens `tokens_prompt` = **638**, output tokens `tokens_completion` = **101**
  (the 19 `tokens_reasoning` are already inside `tokens_completion` on Groq: not added);
- prices of the day, `TD3/day-prices.csv`, Groq Developer, 2026-12-02, https://console.groq.com/docs/models:
  input **0.33** USD / million tokens, output **0.71** USD / million tokens.

    (638 x 0.33 + 101 x 0.71) / 1,000,000 = (210.54 + 71.71) / 1,000,000 = 0.00028225 USD ex tax

At the prices of 05/10/2026 (0.15 / 0.60) the same call cost 0.0001563 USD: the update is +81 %.

## How the table is built

- **Configurations:** 1 gpt-oss-20b alone; 2 gpt-oss-120b alone; 3 the day model
  (`inclusionai/ling-3.0-flash-sante:free`) alone; 4 the 2-of-3 quorum of TD 2 (120b, north, qwen); 5 the
  2-of-3 quorum of the day (120b, 20b, day model); 6 the routing rule of TD 2 (`TD2/pair-c/routing-policy.md`:
  family F2, C02 C08 C09 C11, to gpt-oss-120b, every other family to gpt-oss-20b); 7 (optional) the 3-of-5
  quorum of TD 2. No model was replaced in TD 1.
- **attempts** counts every call, retries included (eight first attempts of north and dots failed with
  HTTP 401 and were retried). **access_failures** are those refused calls: no token counter, cost 0.
- **Outcomes:** the last attempt of each cell settles the value. Single model: right / wrong / no value. Quorum:
  `vote_k_sur_n` decides, then the value is compared with `reference-td1.csv`; an abstention is a question with
  no answer. Right + wrong + no answer = 20 on every line.
- **Cost:** one call = (input x input price + output x output price) / 1,000,000, output counted once. A call
  that returned an answer is paid, even when wrong or rejected by the sandbox. North, Dots and the day model have
  no dated paid route of the exact same model (`day-prices.csv`): their calls cannot be costed, so the total of
  any line that contains them is **N/A**, with its coverage (costed / known-usage calls) and its known subtotal.
  The per-question cost divides by 20, the questions asked.
- **Real spend** is a separate column, never added to the API equivalent: `cost_native` = 0 on the OpenRouter
  `:free` routes; the Groq calls ran on free plans (course site, "Your path": free Groq and OpenRouter accounts),
  `cost_native` empty.
- **Replay:** the day-model lines keep the counters of the run that produced them; they are not a consumption
  of the day.
