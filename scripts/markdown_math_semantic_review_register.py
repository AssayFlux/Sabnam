#!/usr/bin/env python3
"""Create a unique-expression review queue for delimited Markdown mathematics.

Classification here is syntactic triage only. It does not assert mathematical
validity, equivalence, novelty, or canonical formula identity.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
from collections import defaultdict
from pathlib import Path


def normalize_expression(expression: str) -> str:
    """Normalize whitespace without merging adjacent mathematical tokens."""
    text = re.sub(r"\s+", " ", expression.strip())
    return re.sub(r"\s*([=<>+\-*/^])\s*", r"\1", text)


def classify(expression: str) -> str:
    text = normalize_expression(expression)
    if re.search(r"\bO\s*\\?\(", text) or r"\mathcal O" in text:
        return "ASYMPTOTIC_OR_COMPLEXITY"
    if re.fullmatch(r"(?:\\[A-Za-z]+|[A-Za-z][A-Za-z0-9_{}^]*(?:\([^)]*\))?|[0-9]+)", text):
        return "SINGLE_SYMBOL_OR_TOKEN"
    if re.search(r"(?:\\leq|\\geq|\\lt|\\gt|<=|>=|(?<!\\)<|(?<!\\)>)", text):
        return "DOMAIN_BOUND_OR_INEQUALITY"
    if re.search(r"(?:=|\\equiv|\\approx|\\sim|\\propto|\\mapsto|\\to)", text):
        return "EQUATION_OR_MAPPING_CANDIDATE"
    if re.search(r"(?:\\in|\\subset|\\times|\\operatorname|\\mathrm|\\mathcal|\\{)", text):
        return "SET_OR_STRUCTURED_OBJECT"
    if re.fullmatch(r"[0-9.eE+\-*/() ]+", text):
        return "NUMERIC_LITERAL_OR_EXPRESSION"
    return "OTHER_MATHEMATICAL_EXPRESSION"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input-dir", default="benchmark-results/formula-census")
    args = parser.parse_args()
    root = Path(args.input_dir)
    source = root / "MARKDOWN_MATH_OCCURRENCES.csv"
    target = root / "MARKDOWN_MATH_SEMANTIC_REVIEW_REGISTER.csv"
    summary_path = root / "MARKDOWN_MATH_SEMANTIC_REVIEW_SUMMARY.json"

    grouped: dict[str, list[dict[str, str]]] = defaultdict(list)
    with source.open("r", encoding="utf-8", newline="") as stream:
        for row in csv.DictReader(stream):
            expr = normalize_expression(row["expression"])
            fingerprint = hashlib.sha256(expr.encode("utf-8")).hexdigest()
            grouped[fingerprint].append({**row, "normalized_for_register": expr})

    fields = [
        "expression_fingerprint_sha256", "normalized_expression",
        "syntactic_candidate_class", "occurrence_count",
        "source_branches", "source_locations_json", "family_hints",
        "canonical_formula_id", "review_status", "disposition",
    ]
    class_counts: dict[str, int] = defaultdict(int)
    with target.open("w", encoding="utf-8", newline="") as output:
        writer = csv.DictWriter(output, fieldnames=fields)
        writer.writeheader()
        for fingerprint, rows in sorted(grouped.items()):
            expr = rows[0]["normalized_for_register"]
            kind = classify(expr)
            class_counts[kind] += 1
            hints = sorted({
                hint for row in rows
                for hint in row["family_hints"].split(";")
                if hint and hint not in {"UNROUTED", "UNCLASSIFIED"}
            })
            locations = sorted({
                (row["source_branch"], row["frozen_commit"], row["source_path"],
                 row["source_blob_sha"], row["start_line"], row["end_line"],
                 row["heading_context"])
                for row in rows
            })
            writer.writerow({
                "expression_fingerprint_sha256": fingerprint,
                "normalized_expression": expr,
                "syntactic_candidate_class": kind,
                "occurrence_count": len(rows),
                "source_branches": ";".join(sorted({r["source_branch"] for r in rows})),
                "source_locations_json": json.dumps(locations, ensure_ascii=False),
                "family_hints": ";".join(hints),
                "canonical_formula_id": "",
                "review_status": "UNREVIEWED",
                "disposition": "PENDING_SEMANTIC_REVIEW",
            })

    summary = {
        "status": "UNIQUE_MARKDOWN_EXPRESSION_REVIEW_QUEUE; GATE A NOT CLOSED",
        "delimited_occurrences": sum(len(rows) for rows in grouped.values()),
        "unique_whitespace_normalized_expressions": len(grouped),
        "syntactic_candidate_classes": dict(sorted(class_counts.items())),
        "family_hints": "HEURISTIC ROUTING ONLY",
        "semantic_equivalence": "NOT DETERMINED",
        "canonical_formula_ids_assigned": 0,
        "review_status": "ALL UNIQUE EXPRESSIONS UNREVIEWED",
    }
    summary_path.write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n")
    print(json.dumps(summary, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
