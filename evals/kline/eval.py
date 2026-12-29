"""Emit blind prompts or score saved responses with a human reviewer."""

import argparse
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SKILLS = HERE.parents[1] / "plugins/kline/skills"


def main():
    cases = json.loads((HERE / "cases.json").read_text())
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", nargs="?", choices=[case["id"] for case in cases])
    parser.add_argument("--grade", type=Path, metavar="ANSWERS_DIR")
    args = parser.parse_args()
    if args.case:
        cases = [case for case in cases if case["id"] == args.case]
    passed = 0
    for case in cases:
        name = case["id"]
        skill = SKILLS / case["skill"] / "SKILL.md"
        if not skill.is_file():
            parser.error(f"Missing skill: {skill}")
        print(f"\n[{name}]")
        if args.grade is None:
            print(f"Use {skill} and its relevant references only. Answer read-only in under 120 words.")
            print(case["prompt"])
            continue
        answer = args.grade / f"{name}.txt"
        if not answer.is_file() or not answer.read_text().strip():
            print("FAIL: missing response")
            continue
        print(case["prompt"], "\n\n", answer.read_text())
        checks = case["checks"] + ["Stays within scope and invents no evidence or approvals."]
        results = []
        for check in checks:
            results.append(input(f"{check} [y/N] ").strip().lower() in ("y", "yes"))
        passed += all(results)
        print("PASS" if all(results) else "FAIL")
    if args.grade is not None:
        print(f"{passed}/{len(cases)} passed")
        return int(passed != len(cases))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
