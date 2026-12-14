# Task 01: Specify Logic (Simulated Digital Controller)

## 1. Derived Logic & Truth Table
From the 16 synthetic practice cases (`T01`–`T16`) in `input/practice-data.csv`, the controller produces `expected_output = 1` **only** when `reset = 0`, `enable = 1`, `input_a = 1`, and `input_b = 1` (case `T08`). All other combinations output `0`.

- **Boolean expression:** `output = (~reset) & enable & input_a & input_b`
- **Truth table location:** `output/truth_table.xlsx` (copied from `input/practice-data.csv` with `case_id` kept as text; original input file left unmodified).

## 2. Clock, Reset & Input Assumptions
- **Reset polarity & priority:** Active-high (`reset = 1` forces `output = 0` and overrides `enable`, `input_a`, and `input_b`; `reset = 0` permits normal evaluation).
- **Clock / timing model:** Pure combinational (unclocked) logic for this specification because no `clock` signal is present in the supplied dataset or data dictionary; output reflects active inputs immediately.
- **Enable polarity:** Active-high (`enable = 1` enables logic evaluation; `enable = 0` forces `output = 0`).
- **Signal domain & missing data handling:** All signals (`reset`, `enable`, `input_a`, `input_b`, `expected_output`) are expected to be single-bit binary values (`0` or `1`). Empty/missing inputs and out-of-range values are flagged as errors and are **not** silently replaced with `0`.

## 3. Original-to-Output Workflow & Reproduction Steps
1. Stored original unmodified files (`practice-data.csv` and `data-dictionary.csv`) in `input/`.
2. Recorded logic and clock/reset assumptions before editing working files.
3. Created `output/truth_table.xlsx` with all 16 rows (`T01`–`T16`) and `case_id` preserved as text.
4. Ran `python run_validation.py` locally in Command Prompt using Python 3.15.3 on synthetic practice and edge-case inputs (`T17_SYNTH`, `T18_SYNTH`).
5. Generated `output/validation_results.csv` and `evidence/validation_log.txt`.

## 4. Validation Summary
| test_id | test_case | expected | observed | pass_fail | evidence |
| :--- | :--- | :--- | :--- | :--- | :--- |
| T01 | Normal input (T08) | 1 | 1 | PASS | evidence/validation_log.txt |
| T02 | Missing or empty input (T17_SYNTH) | ERROR: MISSING_INPUT (input_a) | ERROR: MISSING_INPUT (input_a) | PASS | evidence/validation_log.txt |
| T03 | Constraint violation (T18_SYNTH) | ERROR: CONSTRAINT_VIOLATION (input_a=2) | ERROR: CONSTRAINT_VIOLATION (input_a=2) | PASS | evidence/validation_log.txt |

## 5. Limitations & Hygiene
- **Limitations:** Propagation delay, setup/hold timing, clock-edge behavior, multi-bit buses, and gate-level synthesis/area/power metrics are outside this specification because no clock or cell library was supplied.
- **Data hygiene:** All test inputs are synthetic or from the supplied fictional practice set; no real personal data, credentials, or external/production systems were used.