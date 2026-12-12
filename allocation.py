"""Produce a balanced journal preview from a weighted cost pool."""
import argparse
import json
import sys
from pathlib import Path


def preview(pool):
    source = pool["source"]
    amount = pool["amount_minor"]
    weights = pool["weights"]
    if not isinstance(source, str) or not source.strip():
        raise ValueError("source must be a nonempty cost center")
    if type(amount) is not int or amount <= 0:
        raise ValueError("amount_minor must be a positive integer")
    if not isinstance(weights, dict) or not weights or source in weights:
        raise ValueError("supply destination weights distinct from the source")
    if any(not key.strip() or type(w) is not int or w <= 0 for key, w in weights.items()):
        raise ValueError("destinations require names and positive integer weights")
    total = sum(weights.values())
    shares = {key: divmod(amount * w, total) for key, w in weights.items()}
    debits = {key: q for key, (q, _) in shares.items()}
    order = sorted(weights, key=lambda key: (-shares[key][1], key))
    for key in order[:amount - sum(debits.values())]:
        debits[key] += 1
    return [{"center": source, "debit": 0, "credit": amount}] + [
        {"center": key, "debit": debits[key], "credit": 0} for key in sorted(weights)
    ]


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate field: {key}")
        result[key] = value
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pool", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.pool.read_text(encoding="utf-8"), object_pairs_hook=unique)
        print(json.dumps(preview(data), indent=2))
    except (OSError, ValueError, KeyError, TypeError) as error:
        sys.exit(f"Invalid pool: {error}")
