## Outcomes of the individual models (Step 2, "one model alone")

### Method

Rules from the TD 3 assignment, Step 2. For one model alone:

- **Right answer**: the value returned equals `revenue_cents` in `TD1/kit-td1/reference-td1.csv`.
- **Wrong answer**: the model returned a value, and it differs from the reference.
- **No answer (abstention)**: the model returned no value (empty value, or HTTP status other than 200).

Implementation choices:

- One row per (model, question). If a question was retried, the last attempt settles the outcome, so no question is counted twice.
- The script asserts that all 20 questions C01-C20 are present for each model and that right + wrong + no answer = 20.
- The labels were also compared with the `verdict` column of the traces: 0 differences.

Inputs:

- `TD1/kit-td1/traces-td1.csv` (gpt-oss-20b, gpt-oss-120b)
- `TD3/traces-day-model.csv` (day model, `nature = replay`)
- `TD1/kit-td1/reference-td1.csv`

Script: `person1_individual_models.py`. Run it from outside the repository with `python3 -I person1_individual_models.py <path-to-repository-root>`. It makes no network call.

### Results (data of the day, 11/12/2026)

| Model                                                     | Correct | Incorrect | Abstentions | Accuracy | Error rate | Abstention rate |
| --------------------------------------------------------- | ------: | --------: | ----------: | -------: | ---------: | --------------: |
| openai/gpt-oss-20b                                        |      18 |         2 |           0 |     90 % |       10 % |             0 % |
| openai/gpt-oss-120b                                       |      19 |         1 |           0 |     95 % |        5 % |             0 % |
| inclusionai/ling-3.0-flash-sante:free (day model, replay) |      18 |         2 |           0 |     90 % |       10 % |             0 % |

Each row sums to 20. These figures match lines 1, 2 and 3 of `TD3/configuration-table.csv`.

### Wrong answers (all on age-based questions)

| Model        | Question | Value returned | Reference | What the SQL did                                                                             |
| ------------ | -------- | -------------: | --------: | -------------------------------------------------------------------------------------------- |
| gpt-oss-20b  | C02      |              0 |    590320 | birth-date window `> 2025-09-25 AND <= 2026-09-25` (customers aged 0, not 25)                |
| gpt-oss-20b  | C11      |         322160 |    446690 | window `<= 2006-12-01 AND > 2001-12-01` spans five years instead of one                      |
| gpt-oss-120b | C19      |              0 |      1990 | `birth_date = date('2026-09-25','-25 years')`: exact-date equality, no match                 |
| day model    | C18      |          25290 |     62480 | matches birthday month/day within the order month, not "exactly 25 at the time of the order" |
| day model    | C19      |              0 |      1990 | convoluted year-difference condition that matches nobody                                     |

### Observations and limits

- The 120B has the most right answers (19 of 20). The 20B and the day model each have 2 wrong answers of 20.
- No model abstained, so every failure is a wrong value returned with no warning. A wrong answer cannot become an abstention without a quorum or a check.
- All five errors are on the "exactly 25 years old" family. This is an observation on this batch of 20 questions.
- 1 wrong of 20 has a 95 % interval of 0.9 % to 23.6 %. 2 wrong of 20 has 2.8 % to 30.1 % (table of the assignment, Step 3). The differences between the three models are one question and are not significant.
- The day model's lines are a replay: they keep the counters of the run that produced them and are not a consumption of the day.
- The reference values exist only on this test bench.

### Modified case (withdrawn `openai/gpt-oss-120b`), for the individual models only

Source: `TD3/modified-case-table.csv`, lines 1 to 3.

| Model               | Correct | Incorrect | Abstentions |
| ------------------- | ------: | --------: | ----------: |
| openai/gpt-oss-20b  |      18 |         2 |           0 |
| openai/gpt-oss-120b |       0 |         0 |          20 |
| day model           |      18 |         2 |           0 |

The 120B is refused on every question (HTTP 404, no value), so all 20 are questions with no answer. The other two do not change.
