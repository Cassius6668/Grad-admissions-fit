#!/usr/bin/env python3
"""Validate an admissions evidence snapshot and score it without network access."""

import argparse
import json
import sys
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

VERSION = "1.1"
WEIGHTS = {"academic": 35, "technical": 30, "curriculum": 25, "preferences": 10}
KINDS = {"official-rule", "official-cohort", "official-admit-rate", "applicant", "community"}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def obj(item, fields, label):
    require(isinstance(item, dict), f"{label}: expected an object")
    require(set(item) == set(fields.split()), f"{label}: expected fields {fields}")


def nonempty(value, label):
    require(isinstance(value, str) and bool(value.strip()), f"{label}: expected text")


def refs(record, sources, label):
    nonempty(record["reason"], f"{label}.reason")
    keys = record["refs"]
    require(isinstance(keys, list), f"{label}.refs: expected a list")
    for key in keys:
        require(isinstance(key, str) and key in sources, f"{label}: unknown source {key!r}")
    require(len(keys) == len(set(keys)), f"{label}: duplicate source")
    return {sources[key]["kind"] for key in keys}


def evaluate(program, sources):
    fields = "id name gates axes benchmark"
    if isinstance(program, dict) and "admission_estimate" in program:
        fields += " admission_estimate"
    obj(program, fields, "program")
    pid = program["id"]
    nonempty(pid, "program.id")
    nonempty(program["name"], f"{pid}.name")
    require(isinstance(program["gates"], list) and program["gates"], f"{pid}: missing gates")
    gates = {}
    for gate in program["gates"]:
        obj(gate, "label status reason refs", f"{pid}.gate")
        label, status = gate["label"], gate["status"]
        nonempty(label, f"{pid}.gate.label")
        kinds = refs(gate, sources, f"{pid}.{label}")
        require(label not in gates, f"{pid}: duplicate gate {label}")
        require(status in ("met", "unmet", "unknown"), f"{pid}.{label}: invalid status")
        require(status == "unknown" or {"official-rule", "applicant"} <= kinds,
                f"{pid}.{label}: known gate needs an official rule and applicant evidence")
        gates[label] = status
    eligibility = ("ineligible" if "unmet" in gates.values() else
                   "unverified" if "unknown" in gates.values() else "eligible")

    obj(program["axes"], " ".join(WEIGHTS), f"{pid}.axes")
    lower = upper = 0
    levels = {}
    for axis, weight in WEIGHTS.items():
        rating = program["axes"][axis]
        obj(rating, "level reason refs", f"{pid}.{axis}")
        kinds = refs(rating, sources, f"{pid}.{axis}")
        level = rating["level"]
        require(level is None or (type(level) is int and 0 <= level <= 4),
                f"{pid}.{axis}: level must be 0 to 4, or null")
        required = {"applicant", "official-rule"} if axis == "curriculum" else {"applicant"}
        require(level is None or required <= kinds and "community" not in kinds,
                f"{pid}.{axis}: missing required evidence or cites community")
        levels[axis] = level
        lower += weight * (level if level is not None else 0)
        upper += weight * (level if level is not None else 4)

    benchmark = program["benchmark"]
    obj(benchmark, "position quality reason refs", f"{pid}.benchmark")
    kinds = refs(benchmark, sources, f"{pid}.benchmark")
    pos, quality = benchmark["position"], benchmark["quality"]
    require(pos in ("above", "comparable", "below", "well-below", "unknown"),
            f"{pid}: invalid benchmark position")
    require(quality in ("none", "limited", "detailed"), f"{pid}: invalid benchmark quality")
    require(quality == "none" or "official-cohort" in kinds, f"{pid}: missing official cohort")
    require(pos == "unknown" or quality != "none" and {"official-cohort", "applicant"} <= kinds,
            f"{pid}: a known benchmark needs official cohort and applicant evidence")
    require("community" not in kinds, f"{pid}: community evidence cannot set the benchmark")

    core = [levels["academic"], levels["technical"]]
    major_gap = any(level is not None and level <= 1 for level in core)
    ready = all(level is not None and level >= 3 for level in core)
    if eligibility == "ineligible":
        tier, confidence = "not-eligible", "high"
    elif eligibility == "unverified":
        tier, confidence = "eligibility-pending", "low"
    elif pos == "unknown":
        tier, confidence = ("provisional-high-reach" if major_gap else "provisional-reach"), "low"
    else:
        if pos == "well-below" or major_gap:
            tier = "high-reach"
        elif pos in ("above", "comparable") and quality == "detailed" and ready:
            tier = "match"
        else:
            tier = "reach"
        confidence = "high" if quality == "detailed" and lower == upper else "moderate"

    estimate = program.get("admission_estimate")
    probability = None
    if estimate is not None:
        obj(estimate, "low high reason refs", f"{pid}.admission_estimate")
        kinds = refs(estimate, sources, f"{pid}.admission_estimate")
        low, high = estimate["low"], estimate["high"]
        require(type(low) is int and type(high) is int and 0 < low < high < 100
                and low % 5 == high % 5 == 0 and high - low >= 15,
                f"{pid}: estimate needs a broad interval on 5-point percentage boundaries")
        require(eligibility == "eligible" and pos != "unknown" and quality == "detailed",
                f"{pid}: estimate needs verified eligibility and a detailed comparison")
        require({"official-admit-rate", "applicant"} <= kinds and "community" not in kinds,
                f"{pid}: estimate needs applicant evidence and an official admit-rate anchor, not community")
        probability = {"low": low, "high": high}
        if tier == "match" and pos == "above" and low >= 70:
            tier = "safety"

    return {
        "id": pid, "name": program["name"], "eligibility": eligibility,
        "fit": {"low": lower / 4, "high": upper / 4},
        "tier": tier, "confidence": confidence, "admission_probability_percent": probability,
        "unmet_gates": sorted(k for k, v in gates.items() if v == "unmet"),
        "unknown_gates": sorted(k for k, v in gates.items() if v == "unknown"),
    }


def score(case):
    obj(case, "university intake as_of sources programs", "case")
    for key in ("university", "intake", "as_of"):
        nonempty(case[key], key)
    require(date.fromisoformat(case["as_of"]).isoformat() == case["as_of"], "use YYYY-MM-DD")
    sources = case["sources"]
    require(isinstance(sources, dict) and sources, "provide a source map")
    for key, source in sources.items():
        nonempty(key, "source ID")
        require(isinstance(source, dict), f"{key}: expected an object")
        kind = source.get("kind")
        obj(source, "kind label" if kind == "applicant" else "kind label url", f"source {key}")
        nonempty(source["label"], f"{key}.label")
        require(isinstance(kind, str) and kind in KINDS, f"{key}: invalid kind")
        if kind != "applicant":
            nonempty(source["url"], f"{key}.url")
            parsed = urlsplit(source["url"])
            require(parsed.scheme in ("http", "https") and parsed.hostname and not parsed.username,
                    f"{key}: expected public HTTP(S) URL without embedded credentials")
    require(isinstance(case["programs"], list) and case["programs"], "provide program records")
    programs = [evaluate(program, sources) for program in case["programs"]]
    require(len({p["id"] for p in programs}) == len(programs), "duplicate program ID")
    order = {"eligible": 0, "unverified": 1, "ineligible": 2}
    programs.sort(key=lambda p: (order[p["eligibility"]], -p["fit"]["low"],
                                  p["fit"]["high"], p["id"]))
    return {"rubric_version": VERSION, "university": case["university"],
            "intake": case["intake"], "as_of": case["as_of"], "programs": programs}


def strict_object(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, f"duplicate JSON key: {key}")
        result[key] = value
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="local JSON evidence snapshot")
    args = parser.parse_args(argv)
    try:
        case = json.loads(args.input.read_text(encoding="utf-8"), object_pairs_hook=strict_object)
        result = score(case)
    except (OSError, ValueError) as error:
        print(f"score: {error}", file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
