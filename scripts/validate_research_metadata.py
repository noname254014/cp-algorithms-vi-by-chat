#!/usr/bin/env python3
"""Validate P39+ article metadata.yaml against schemas/article.schema.json (v3.2).

Usage:
    python3 scripts/validate_research_metadata.py path/to/metadata.yaml [more.yaml ...]

Exit code 0 = all files valid; 1 = at least one file invalid; 2 = usage/IO error.
Errors are printed as `path: field.path: message`.
"""
import json
import sys
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator, FormatChecker

SCHEMA_PATH = Path(__file__).resolve().parent.parent / "schemas" / "article.schema.json"

GATE_IDS = [f"G{i}" for i in range(8)]
DEPRECATED_ROOT_FIELDS = {
    "review_status",
    "rubric_score",
    "hard_gate_status",
    "reproducibility_level",
    "ai_roles_used",
    "foundational_sources",
    "follow_up_sources",
    "survey_sources",
    "implementation_sources",
}


def load_schema():
    with open(SCHEMA_PATH, encoding="utf-8") as f:
        return json.load(f)


def cross_validate(data, path):
    """Rules JSON Schema cannot express conveniently. Returns list of error strings."""
    errors = []

    def err(field, msg):
        errors.append(f"{path}: {field}: {msg}")

    # chapter_id must be the chapter prefix of article_id
    article_id = data.get("article_id", "")
    chapter_id = data.get("chapter_id", "")
    if isinstance(article_id, str) and isinstance(chapter_id, str):
        prefix = article_id.split(".", 1)[0]
        if chapter_id != prefix:
            err("chapter_id", f"must equal article_id chapter prefix '{prefix}', got '{chapter_id}'")

    # deprecated root fields (schema's additionalProperties also catches these;
    # explicit check gives a clearer message)
    for f in DEPRECATED_ROOT_FIELDS:
        if f in data:
            err(f, "deprecated field not allowed in schema v3.2; see migration table in spec section 19.3")

    # contribution fields requiring reasons
    if data.get("contribution_class") == "not_applicable" and not data.get("contribution_class_reason"):
        err("contribution_class_reason", "required when contribution_class is not_applicable")
    if data.get("contribution_maturity") == "not_applicable" and not data.get("contribution_maturity_reason"):
        err("contribution_maturity_reason", "required when contribution_maturity is not_applicable")
    if data.get("contribution_maturity") == "independently_assessed" and not data.get("contribution_maturity_evidence"):
        err("contribution_maturity_evidence", "required when contribution_maturity is independently_assessed (reviewer/org and scope)")

    novelty = data.get("novelty") or {}
    if novelty.get("status") == "not_applicable" and not novelty.get("not_applicable_reason"):
        err("novelty.not_applicable_reason", "required when novelty.status is not_applicable")

    # unique claim ids
    claims = data.get("claims") or []
    seen = set()
    for c in claims:
        cid = c.get("claim_id")
        if cid in seen:
            err("claims", f"duplicate claim_id '{cid}'")
        seen.add(cid)

    # gates: exactly G0..G7 once each, N/A needs reason, roll-up consistency
    gates = (data.get("rubric") or {}).get("gates") or []
    ids = [g.get("gate_id") for g in gates]
    for gid in GATE_IDS:
        if ids.count(gid) != 1:
            err("rubric.gates", f"gate_id '{gid}' must appear exactly once")
    for g in gates:
        if g.get("status") == "not_applicable" and not g.get("not_applicable_reason"):
            err(f"rubric.gates[{g.get('gate_id')}]", "not_applicable requires not_applicable_reason")
    statuses = [g.get("status") for g in gates]
    if "fail" in statuses:
        expected = "fail"
    elif "blocked" in statuses:
        expected = "blocked"
    elif "pending" in statuses:
        expected = "pending"
    else:
        expected = "pass"
    declared = (data.get("rubric") or {}).get("hard_gate_rollup")
    if declared != expected:
        err("rubric.hard_gate_rollup", f"inconsistent with gate statuses (expected '{expected}', got '{declared}')")

    # proof/experiments not_applicable reasons
    proof = data.get("proof") or {}
    if proof.get("applicability") is False and not proof.get("not_applicable_reason"):
        err("proof.not_applicable_reason", "required when proof.applicability is false")
    exp = data.get("experiments") or {}
    if exp.get("applicable") is False and not exp.get("not_applicable_reason"):
        err("experiments.not_applicable_reason", "required when experiments.applicable is false")

    repro = data.get("reproducibility") or {}
    if repro.get("level") == "not_applicable" and not repro.get("not_applicable_reason"):
        err("reproducibility.not_applicable_reason", "required when reproducibility.level is not_applicable")

    # supported claims should have evidence paths (warning-level enforced as error:
    # an unsupported 'supported' claim is a governance failure)
    for c in claims:
        if c.get("status") == "supported" and not c.get("evidence_paths"):
            err(f"claims[{c.get('claim_id')}]", "status 'supported' requires non-empty evidence_paths")

    return errors


def validate_file(path, validator):
    try:
        with open(path, encoding="utf-8") as f:
            data = yaml.safe_load(f)
    except yaml.YAMLError as e:
        return [f"{path}: YAML parse error: {e}"]
    if not isinstance(data, dict):
        return [f"{path}: top-level YAML must be a mapping"]

    errors = []
    for e in validator.iter_errors(data):
        loc = ".".join(str(p) for p in e.absolute_path) or "(root)"
        errors.append(f"{path}: {loc}: {e.message}")
    errors.extend(cross_validate(data, path))
    return errors


def main(argv):
    if len(argv) < 2:
        print("usage: validate_research_metadata.py <metadata.yaml> [...]", file=sys.stderr)
        return 2
    schema = load_schema()
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    all_errors = []
    for arg in argv[1:]:
        all_errors.extend(validate_file(arg, validator))
    for e in all_errors:
        print(e)
    if all_errors:
        print(f"FAIL: {len(all_errors)} error(s)")
        return 1
    print(f"OK: {len(argv) - 1} file(s) valid")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
