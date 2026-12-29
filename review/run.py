"""Offline review deck for A18-Discipline-OS. Run python review/run.py --help.

Use disposable local fixtures, mock integrations and synthetic data only.
These are proposed checks. A successful --check validates the deck, not the app.
"""
import argparse
import json
from pathlib import Path


def cards():
    result = {}
    for path in sorted(Path(__file__).with_name("cases").glob("*.json")):
        row = json.loads(path.read_text(encoding="utf-8"))
        if set(row) != {"topic", "setup", "exercise", "expect", "variant", "verify"}:
            raise ValueError(f"Invalid fields in {path.name}")
        if not all(isinstance(v, str) and v.strip() for v in row.values()):
            raise ValueError(f"Missing instructions in {path.name}")
        result[path.stem] = row
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--filter", default="", help="Match a topic, case ID or keyword")
    parser.add_argument("--check", action="store_true", help="Validate the full deck")
    parser.add_argument("--run", action="store_true", help="Record a manual review on stdout")
    args = parser.parse_args()
    deck = cards()
    if args.check:
        unique = {(r["topic"], r["variant"]) for r in deck.values()}
        if len(unique) != 49 or len(deck) != 49:
            parser.error("Expected 49 distinct cases")
        print("49 case definitions validated")
        return
    selected = {k: v for k, v in deck.items()
                if args.filter.casefold() in (k + " " + " ".join(v.values())).casefold()}
    if not selected:
        parser.error("No matching cases")
    print("Use local test fixtures only. Do not send messages or publish changes.")
    results = {}
    for key, row in selected.items():
        print(f"\n{key}  {row['topic']} / {row['variant']}")
        for field in ("setup", "exercise", "expect", "verify"):
            print(f"  {field.title()}  {row[field]}")
        if args.run:
            answer = input("Pass, fail, skip or quit [p/f/s/q] ").strip().lower()
            if answer == "q":
                break
            results[key] = {"p": "pass", "f": "fail"}.get(answer, "skip")
    if args.run:
        print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
