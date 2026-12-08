#!/usr/bin/env python3
"""Merge independent frozen-source formula candidate passes into one traceable index.

This preserves every extractor row. It deliberately does not call exact matches
semantic equivalents and never promotes heuristic family hints to reviewed IDs.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path

from markdown_math_census import route_family_hints

INPUTS = {
    "line": ("FORMULA_OCCURRENCE_CANDIDATES.csv", "exact_expression"),
    "python_ast": ("PYTHON_AST_EXPRESSION_CANDIDATES.csv", "source_expression"),
    "markdown_math": ("MARKDOWN_MATH_OCCURRENCES.csv", "expression"),
}


def digest(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def normalized(value: str) -> str:
    return " ".join(value.split())


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input-dir", default="benchmark-results/formula-census")
    args = parser.parse_args()
    root = Path(args.input_dir)
    out_path = root / "UNIFIED_FORMULA_OCCURRENCE_INDEX.csv"
    fields = [
        "occurrence_id", "extractor_layer", "source_branch", "frozen_commit",
        "source_path", "source_blob_sha", "start_line", "end_line",
        "heading_context", "enclosing_function", "candidate_kind",
        "delimiter", "family_hints", "canonical_formula_id",
        "exact_expression", "normalized_expression", "exact_expression_sha256",
        "same_source_location_group", "routing_status", "review_status",
        "disposition",
    ]
    counts: Counter[str] = Counter()
    exact_groups: dict[str, set[str]] = {}
    with out_path.open("w", encoding="utf-8", newline="") as output:
        writer = csv.DictWriter(output, fieldnames=fields)
        writer.writeheader()
        for layer, (filename, expression_field) in INPUTS.items():
            path = root / filename
            with path.open("r", encoding="utf-8", newline="") as stream:
                for source in csv.DictReader(stream):
                    expression = source.get(expression_field, "")
                    norm = normalized(expression)
                    if not norm:
                        counts[f"{layer}:empty_expression"] += 1
                        continue
                    branch = source.get("source_branch", "")
                    commit = source.get("frozen_commit", "")
                    blob = source.get("source_blob_sha", "")
                    source_path = source.get("source_path", "")
                    start = source.get("start_line", "")
                    end = source.get("end_line", "")
                    family = source.get("family_hints", "")
                    if family in {"", "UNCLASSIFIED", "UNROUTED"}:
                        family = route_family_hints(source_path, source.get("heading_context", ""), expression)
                    family_parts = [part for part in family.split(";") if part]
                    if len(family_parts) > 1 and "MULTI_FAMILY_REVIEW" not in family_parts:
                        family_parts.append("MULTI_FAMILY_REVIEW")
                    family = ";".join(family_parts)
                    location_key = "|".join((branch, commit, blob, source_path, start, end))
                    occurrence_key = "|".join((layer, location_key, digest(norm)))
                    group_key = digest("|".join((location_key, digest(norm))))
                    routing = (
                        "MULTI_FAMILY_REVIEW_REQUIRED"
                        if len(family_parts) > 1
                        else "HEURISTIC_FAMILY_ROUTE"
                        if family and family not in {"UNCLASSIFIED", "UNROUTED"}
                        else "UNROUTED_REVIEW_REQUIRED"
                    )
                    row = {
                        "occurrence_id": digest(occurrence_key),
                        "extractor_layer": layer,
                        "source_branch": branch,
                        "frozen_commit": commit,
                        "source_path": source_path,
                        "source_blob_sha": blob,
                        "start_line": start,
                        "end_line": end,
                        "heading_context": source.get("heading_context", ""),
                        "enclosing_function": source.get("enclosing_function", ""),
                        "candidate_kind": source.get("candidate_kind", source.get("ast_kind", "")),
                        "delimiter": source.get("delimiter", ""),
                        "family_hints": family,
                        "canonical_formula_id": source.get("canonical_formula_id", ""),
                        "exact_expression": expression,
                        "normalized_expression": norm,
                        "exact_expression_sha256": digest(norm),
                        "same_source_location_group": group_key,
                        "routing_status": routing,
                        "review_status": "UNREVIEWED",
                        "disposition": "PENDING_SEMANTIC_REVIEW",
                    }
                    writer.writerow(row)
                    counts[f"{layer}:rows"] += 1
                    counts[f"{layer}:{routing}"] += 1
                    exact_groups.setdefault(group_key, set()).add(layer)

    summary = {
        "status": "UNIFIED_TRACEABLE_CANDIDATE_INDEX; GATE A NOT CLOSED",
        "source_layers": dict(counts),
        "unified_candidate_rows": sum(v for k, v in counts.items() if k.endswith(":rows")),
        "same_source_location_groups": len(exact_groups),
        "groups_seen_in_multiple_extractor_layers": sum(len(v) > 1 for v in exact_groups.values()),
        "semantic_deduplication": "NOT PERFORMED",
        "heuristic_family_hints": "ROUTING ONLY; NOT CANONICAL FORMULA ASSIGNMENTS",
        "remaining_gate_a_work": [
            "review every candidate row and assign formula/non-formula disposition",
            "resolve every unrouted family hint",
            "semantically deduplicate mathematical results while preserving differing hypotheses and conventions",
            "assign canonical formula IDs to all genuine mathematical results",
            "verify every frozen source occurrence is accounted for",
        ],
    }
    (root / "UNIFIED_FORMULA_OCCURRENCE_SUMMARY.json").write_text(
        json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    print(json.dumps(summary, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
