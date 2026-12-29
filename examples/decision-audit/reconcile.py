"""Check two local evidence projections for losses and changes. No network or writes."""
import argparse
import json
import sys
from pathlib import Path

FIELDS = ("row", "need", "scope", "revision", "origin", "finding", "state")
STATES = {"observed", "contradicted", "unknown", "blocked", "skipped"}


def index(rows, side):
    if not isinstance(rows, list) or not rows:
        raise ValueError(f"{side} needs a non-empty list")
    result = {}
    for n, row in enumerate(rows, 1):
        if not isinstance(row, list) or len(row) != len(FIELDS) or not all(
            isinstance(v, str) and v.strip() == v and v for v in row
        ):
            raise ValueError(f"{side} row {n} needs seven nonblank, trimmed strings")
        if row[-1] not in STATES:
            raise ValueError(f"{side} row {n} has invalid state")
        key = tuple(row[:2])
        if key in result:
            raise ValueError(f"{side} row {n} duplicates a row and need")
        result[key] = row
    return result


def compare(expected, received):
    left, right = index(expected, "expected"), index(received, "received")
    differences = []
    for key in sorted(left.keys() | right.keys()):
        if key not in right:
            changes = ["missing"]
        elif key not in left:
            changes = ["extra"]
        else:
            changes = [f for f, x, y in zip(FIELDS, left[key], right[key]) if x != y]
        if changes:
            differences.append([*key, changes])
    return differences


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("expected", type=Path)
    parser.add_argument("received", type=Path)
    args = parser.parse_args()
    try:
        if args.expected.samefile(args.received):
            raise ValueError("use distinct inputs")
        rows = [json.loads(p.read_text(encoding="utf-8")) for p in (args.expected, args.received)]
        changes = compare(*rows)
    except (OSError, ValueError, RecursionError) as error:
        print(f"Invalid input: {error}", file=sys.stderr)
        return 2
    print(json.dumps({"expected": len(rows[0]), "received": len(rows[1]), "differences": changes}))
    return int(bool(changes))


if __name__ == "__main__":
    sys.exit(main())
