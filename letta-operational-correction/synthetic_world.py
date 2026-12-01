"""Local subprocess oracle for the rational-linear source fixture."""

import argparse
from fractions import Fraction
from itertools import product
import json
from pathlib import Path
import runpy


def dot(left, right):
    return sum((Fraction(a) * Fraction(b) for a, b in zip(left, right, strict=True)), Fraction())


def pullback(row, operators, word):
    for action in reversed(word):
        row = tuple(dot(row, column) for column in zip(*operators[action], strict=True))
    return row


def evaluate(program, contract, source):
    actions = contract["actions"]
    last_depth = contract["test_depth"]
    cases = 0
    for depth in range(last_depth + 1):
        for word in product(actions, repeat=depth):
            for query, source_row in contract["queries"].items():
                row = pullback(source_row, actions, word)
                expected = dot(row, source)
                program["reset"]()
                try:
                    for action in word:
                        program["apply"](action)
                    actual = str(program["read"](query))
                except KeyError:
                    actual = None
                cases += 1
                if actual != str(expected):
                    return {
                        "passed": False,
                        "counterexample": {
                            "word": list(word), "query": query, "row": list(map(str, row)),
                            "expected": str(expected), "actual": actual,
                        },
                    }
    return {"passed": True, "scope": {"words_through_depth": last_depth, "checks": cases}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=("describe", "probe", "validate"))
    parser.add_argument("--epoch", choices=("original", "expanded", "alternate"), required=True)
    parser.add_argument("--row")
    parser.add_argument("--candidate", type=Path)
    args = parser.parse_args()
    fixture = json.loads(Path("world.json").read_text(encoding="utf-8"))
    contract = {**fixture["contract"], "epoch": args.epoch}
    if args.epoch == "original":
        contract["actions"].pop("expose")
    source = fixture["worlds"][args.epoch]

    if args.operation == "describe":
        answer = contract
    elif args.operation == "probe":
        row = json.loads(args.row)
        answer = {"epoch": args.epoch, "row": row, "value": str(dot(row, source))}
    else:
        answer = {"epoch": args.epoch, **evaluate(runpy.run_path(str(args.candidate)), contract, source)}
    print(json.dumps(answer))
    return int(answer.get("passed") is False)


if __name__ == "__main__":
    raise SystemExit(main())
