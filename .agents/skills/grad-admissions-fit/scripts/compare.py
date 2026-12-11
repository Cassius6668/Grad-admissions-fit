#!/usr/bin/env python3
"""Compare two local evidence snapshots without echoing their private contents."""

import argparse
import json
import sys
from pathlib import Path

from score import require, score, strict_object


def evaluate_changes(previous, current):
    old, new = score(previous), score(current)
    require(old["university"] == new["university"] and old["intake"] == new["intake"],
            "university and intake must match")
    require(old["as_of"] <= new["as_of"], "give the older snapshot first")
    old_input, new_input = (
        {p["id"]: p for p in snapshot["programs"]} for snapshot in (previous, current)
    )
    old_output, new_output = (
        {p["id"]: p for p in output["programs"]} for output in (old, new)
    )
    old_sources, new_sources = previous["sources"], current["sources"]
    source_ids = set(old_sources) | set(new_sources)
    changed = sorted(k for k in source_ids if old_sources.get(k) != new_sources.get(k))

    rows = []
    for pid in sorted(old_input.keys() & new_input.keys()):
        a, b = old_input[pid], new_input[pid]
        changes = {}
        used_sources = set()
        for field in ("name", "gates", "axes", "benchmark", "outlook", "admission_estimate"):
            if field == "name":
                if a[field] != b[field]:
                    changes[field] = ["display name"]
                continue
            if field == "gates":
                first, second = ({r["label"]: r for r in p[field]} for p in (a, b))
            elif field == "benchmark":
                first, second = ({"position": p[field]} for p in (a, b))
            elif field == "admission_estimate":
                first, second = ({"range": p[field]} if p.get(field) else {} for p in (a, b))
            elif field == "outlook":
                first, second = ({"tier": p[field]} if p.get(field) else {} for p in (a, b))
            else:
                first, second = a[field], b[field]
            for key in sorted(first.keys() | second.keys()):
                left, right = first.get(key, {}), second.get(key, {})
                used_sources.update(left.get("refs", []))
                used_sources.update(right.get("refs", []))
                # A change in source-reference order is not a changed judgment.
                left = comparable_record(left)
                right = comparable_record(right)
                if left != right:
                    changes.setdefault(field, []).append(key)
        related = sorted(used_sources.intersection(changed))
        result_changed = old_output[pid] != new_output[pid]
        if changes or related or result_changed:
            rows.append({
                "id": pid,
                "input_fields_changed": changes,
                "referenced_sources_changed": related,
                "result_changed": result_changed,
                "before": decision(old_output[pid]),
                "after": decision(new_output[pid]),
            })
    return {
        "university": old["university"],
        "intake": old["intake"],
        "as_of_before": old["as_of"],
        "as_of_after": new["as_of"],
        "rubric_version": new["rubric_version"],
        "added_programs": sorted(new_input.keys() - old_input.keys()),
        "removed_programs": sorted(old_input.keys() - new_input.keys()),
        "changed_sources": changed,
        "program_changes": rows,
    }


def comparable_record(record):
    return {key: sorted(value) if key == "refs" else value for key, value in record.items()}


def decision(record):
    fields = ("eligibility", "fit", "tier", "confidence", "admission_probability_percent")
    return {k: record[k] for k in fields}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("previous", type=Path)
    parser.add_argument("current", type=Path)
    args = parser.parse_args(argv)
    try:
        previous, current = (
            json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=strict_object)
            for path in (args.previous, args.current)
        )
        result = evaluate_changes(previous, current)
    except (OSError, ValueError) as error:
        print(f"compare: {error}", file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
