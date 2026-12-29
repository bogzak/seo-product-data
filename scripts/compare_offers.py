"""Compare normalized, contemporaneous observations of the expected offer. Offline only."""
import argparse
from collections import Counter
from decimal import Decimal
import json
from pathlib import Path
import re
import sys

STAGES = ("feed", "listing", "response", "page", "markup", "cart")
FIELDS = ("sku", "amount", "currency", "stock")
STOCK = ("in_stock", "out_of_stock", "preorder", "backorder")


def unique_keys(items):
    result = {}
    for key, value in items:
        if key in result:
            raise ValueError("Duplicate JSON key")
        result[key] = value
    return result


def identifier(value):
    return isinstance(value, str) and value and value == value.strip() and value.isprintable()


def check_offer(row, required=False):
    if not isinstance(row, dict) or set(row).difference(FIELDS):
        raise ValueError("Expected an offer with known fields")
    if required and set(row) != set(FIELDS):
        raise ValueError("Incomplete expected offer")
    for field, value in row.items():
        if not identifier(value):
            raise ValueError("Expected a non-empty string for " + field)
        if field == "amount" and not re.fullmatch(r"[0-9]+(?:\.[0-9]+)?", value):
            raise ValueError("Use a nonnegative decimal amount as a string")
        if field == "currency" and not re.fullmatch("[A-Z]{3}", value):
            raise ValueError("Use a three-letter uppercase currency code")
        if field == "stock" and value not in STOCK:
            raise ValueError("Unknown stock status")


def inspect(expected, actual):
    if actual is None:
        return "unknown", []
    if actual in ("missing", "not_applicable"):
        return actual, []
    check_offer(actual)
    if "sku" not in actual:
        return "unidentified", []
    if expected["sku"] != actual["sku"]:
        return "wrong_variant", ["sku"]
    changed = [f for f in ("currency", "stock") if f in actual and actual[f] != expected[f]]
    if actual.get("currency") == expected["currency"] and "amount" in actual:
        if Decimal(actual["amount"]) != Decimal(expected["amount"]):
            changed.append("amount")
    if changed:
        return "different", changed
    return ("matched" if len(actual) == len(FIELDS) else "incomplete"), []


def compare(data, details=False):
    if not isinstance(data, dict) or set(data) != {"stages", "cases"}:
        raise ValueError("Supply stages and cases")
    stages = data["stages"]
    if (not isinstance(stages, list) or not stages or any(s not in STAGES for s in stages)
            or len(set(stages)) != len(stages)):
        raise ValueError("Supply one or more distinct supported stages")
    if not isinstance(data["cases"], list) or not data["cases"]:
        raise ValueError("Supply at least one case")

    seen = set()
    rows = []
    cases, observations, discrepancies = Counter(), Counter(), Counter()
    by_stage = {stage: Counter() for stage in stages}
    for case in data["cases"]:
        if not isinstance(case, dict) or set(case) != {"case", "expected", "observed"}:
            raise ValueError("Each row needs case, expected and observed")
        key, expected, observed = case["case"], case["expected"], case["observed"]
        if not identifier(key) or key in seen:
            raise ValueError("Use distinct non-empty case keys")
        seen.add(key)
        check_offer(expected, required=True)
        if not isinstance(observed, dict) or set(observed).difference(stages):
            raise ValueError("Unexpected stage or observation format")
        states = set()
        for stage in stages:
            actual = observed.get(stage)
            state, fields = inspect(expected, actual)
            states.add(state)
            observations[state] += 1
            by_stage[stage][state] += 1
            discrepancies.update(fields)
            if details:
                rows.append(dict(case=key, stage=stage, state=state, fields=fields,
                                 expected=expected, observed=actual))
        if states.intersection(("different", "wrong_variant", "missing")):
            cases["discrepancy"] += 1
        elif states.difference({"not_applicable"}) == {"matched"}:
            cases["matched"] += 1
        else:
            cases["unresolved"] += 1
    result = dict(cases=cases, observations=observations, by_stage=by_stage, discrepancies=discrepancies)
    if details:
        result["rows"] = rows
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("input", type=Path)
    parser.add_argument("--details", action="store_true", help="include private case keys and values")
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding="utf-8-sig"), object_pairs_hook=unique_keys)
        print(json.dumps(compare(data, args.details), ensure_ascii=True, indent=2))
    except (OSError, UnicodeError, json.JSONDecodeError, RecursionError):
        sys.exit("Cannot read the UTF-8 JSON file")
    except ValueError as exc:
        sys.exit(str(exc))


if __name__ == "__main__":
    main()
