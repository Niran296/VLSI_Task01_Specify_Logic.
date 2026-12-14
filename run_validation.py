import csv
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
INPUT_CSV = os.path.join(BASE_DIR, "input", "practice-data.csv")
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
EVIDENCE_DIR = os.path.join(BASE_DIR, "evidence")
RESULTS_CSV = os.path.join(OUTPUT_DIR, "validation_results.csv")
LOG_TXT = os.path.join(EVIDENCE_DIR, "validation_log.txt")


def evaluate_inputs(reset_val, enable_val, a_val, b_val):
    fields = [
        ("reset", reset_val),
        ("enable", enable_val),
        ("input_a", a_val),
        ("input_b", b_val),
    ]
    for name, raw in fields:
        val = "" if raw is None else str(raw).strip()
        if val == "":
            return f"ERROR: MISSING_INPUT ({name})"
        if val not in ("0", "1"):
            return f"ERROR: CONSTRAINT_VIOLATION ({name}={val})"

    r = int(str(reset_val).strip())
    en = int(str(enable_val).strip())
    a = int(str(a_val).strip())
    b = int(str(b_val).strip())

    if r == 1:
        return "0"
    if en == 0:
        return "0"
    return "1" if (a == 1 and b == 1) else "0"


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    os.makedirs(EVIDENCE_DIR, exist_ok=True)

    # Verify supplied practice-data.csv matches specification
    with open(INPUT_CSV, mode="r", newline="", encoding="utf-8") as f:
        practice_rows = list(csv.DictReader(f))

    mismatches = 0
    for row in practice_rows:
        obs = evaluate_inputs(row["reset"], row["enable"], row["input_a"], row["input_b"])
        if obs != str(row["expected_output"]).strip():
            mismatches += 1

    # Required 3 validation tests (using clearly labeled synthetic edge cases T17_SYNTH & T18_SYNTH)
    tests = [
        {
            "test_id": "T01",
            "test_case": "Normal input (T08: reset=0, enable=1, input_a=1, input_b=1)",
            "inputs": {"reset": "0", "enable": "1", "input_a": "1", "input_b": "1"},
            "expected": "1",
        },
        {
            "test_id": "T02",
            "test_case": "Missing or empty input (T17_SYNTH: input_a blank)",
            "inputs": {"reset": "0", "enable": "1", "input_a": "", "input_b": "1"},
            "expected": "ERROR: MISSING_INPUT (input_a)",
        },
        {
            "test_id": "T03",
            "test_case": "Constraint violation (T18_SYNTH: input_a=2)",
            "inputs": {"reset": "0", "enable": "1", "input_a": "2", "input_b": "1"},
            "expected": "ERROR: CONSTRAINT_VIOLATION (input_a=2)",
        },
    ]

    lines = []
    lines.append(f"Practice dataset checked: {len(practice_rows)} rows, mismatches={mismatches}")
    result_rows = []

    for t in tests:
        observed = evaluate_inputs(
            t["inputs"]["reset"],
            t["inputs"]["enable"],
            t["inputs"]["input_a"],
            t["inputs"]["input_b"],
        )
        pass_fail = "PASS" if observed == t["expected"] else "FAIL"
        evidence_ref = "evidence/validation_log.txt"
        line = (
            f"{t['test_id']} | {t['test_case']} | "
            f"expected={t['expected']} | observed={observed} | {pass_fail}"
        )
        lines.append(line)
        result_rows.append(
            {
                "test_id": t["test_id"],
                "test_case": t["test_case"],
                "expected": t["expected"],
                "observed": observed,
                "pass_fail": pass_fail,
                "evidence": evidence_ref,
            }
        )

    with open(LOG_TXT, mode="w", encoding="utf-8") as lf:
        lf.write("\n".join(lines) + "\n")

    with open(RESULTS_CSV, mode="w", newline="", encoding="utf-8") as rf:
        writer = csv.DictWriter(
            rf, fieldnames=["test_id", "test_case", "expected", "observed", "pass_fail", "evidence"]
        )
        writer.writeheader()
        writer.writerows(result_rows)

    print("\n".join(lines))
    print(f"\nSaved log to: {LOG_TXT}")
    print(f"Saved results to: {RESULTS_CSV}")


if __name__ == "__main__":
    main()