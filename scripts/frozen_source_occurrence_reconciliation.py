#!/usr/bin/env python3
"""Collapse extractor rows to frozen-source location groups without semantic merging.

Rows from identical source blobs in different frozen branches are one physical
source occurrence with multiple provenance branches. Overlapping extractor
intervals are joined; adjacent, non-overlapping intervals are kept separate.
No group is marked reviewed and no canonical formula ID is inferred.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path


def sha(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input-dir", default="benchmark-results/formula-census")
    args = parser.parse_args()
    root = Path(args.input_dir)
    source = root / "UNIFIED_FORMULA_OCCURRENCE_INDEX.csv"
    output = root / "FROZEN_SOURCE_OCCURRENCE_RECONCILIATION.csv"
    summary_path = root / "FROZEN_SOURCE_OCCURRENCE_RECONCILIATION_SUMMARY.json"

    by_file: dict[tuple[str, str], list[dict[str, str]]] = defaultdict(list)
    with source.open("r", encoding="utf-8", newline="") as stream:
        for row in csv.DictReader(stream):
            row["start_line_int"] = int(row["start_line"])
            row["end_line_int"] = int(row["end_line"])
            by_file[(row["source_blob_sha"], row["source_path"])].append(row)

    fields = [
        "source_occurrence_group_id", "source_blob_sha", "source_path",
        "start_line", "end_line", "source_branches", "frozen_commits",
        "extractor_layers", "candidate_row_count", "candidate_kinds",
        "family_hints", "expressions_json", "candidate_occurrence_ids_json",
        "routing_status", "review_status", "disposition",
    ]
    counts: Counter[str] = Counter()
    with output.open("w", encoding="utf-8", newline="") as target:
        writer = csv.DictWriter(target, fieldnames=fields)
        writer.writeheader()
        for (blob, path), rows in sorted(by_file.items()):
            rows.sort(key=lambda r: (r["start_line_int"], r["end_line_int"]))
            groups: list[dict[str, object]] = []
            current: dict[str, object] | None = None
            for row in rows:
                start, end = row["start_line_int"], row["end_line_int"]
                if current is None or start > int(current["end_line"]):
                    if current is not None:
                        groups.append(current)
                    current = {
                        "start_line": start, "end_line": end, "rows": [row]
                    }
                else:
                    current["end_line"] = max(int(current["end_line"]), end)
                    current["rows"].append(row)
            if current is not None:
                groups.append(current)

            for group in groups:
                candidates = group["rows"]
                assert isinstance(candidates, list)
                branches = sorted({r["source_branch"] for r in candidates})
                commits = sorted({r["frozen_commit"] for r in candidates})
                layers = sorted({r["extractor_layer"] for r in candidates})
                kinds = sorted({r["candidate_kind"] for r in candidates if r["candidate_kind"]})
                hints = sorted({
                    hint for r in candidates
                    for hint in r["family_hints"].split(";")
                    if hint and hint not in {"UNROUTED", "UNCLASSIFIED"}
                })
                expressions = sorted({
                    r["normalized_expression"] for r in candidates
                    if r["normalized_expression"]
                })
                start, end = int(group["start_line"]), int(group["end_line"])
                group_id = sha("|".join((blob, path, str(start), str(end))))
                row = {
                    "source_occurrence_group_id": group_id,
                    "source_blob_sha": blob,
                    "source_path": path,
                    "start_line": start,
                    "end_line": end,
                    "source_branches": ";".join(branches),
                    "frozen_commits": ";".join(commits),
                    "extractor_layers": ";".join(layers),
                    "candidate_row_count": len(candidates),
                    "candidate_kinds": ";".join(kinds),
                    "family_hints": ";".join(hints),
                    "expressions_json": json.dumps(expressions, ensure_ascii=False),
                    "candidate_occurrence_ids_json": json.dumps(
                        sorted(r["occurrence_id"] for r in candidates)
                    ),
                    "routing_status": (
                        "HAS_HEURISTIC_FAMILY_HINT" if hints else "NO_FAMILY_HINT"
                    ),
                    "review_status": "UNREVIEWED",
                    "disposition": "PENDING_SOURCE_AND_SEMANTIC_REVIEW",
                }
                writer.writerow(row)
                counts["source_location_groups"] += 1
                counts["candidate_rows"] += len(candidates)
                counts[f"layers:{'+'.join(layers)}"] += 1
                counts[f"routing:{row['routing_status']}"] += 1
                counts[f"review:{row['review_status']}"] += 1

    summary = {
        "status": "FROZEN_SOURCE_LOCATION_RECONCILIATION; GATE A NOT CLOSED",
        "candidate_rows_preserved": counts["candidate_rows"],
        "unique_overlapping_source_location_groups": counts["source_location_groups"],
        "groups_by_extractor_layer_combination": {
            k.removeprefix("layers:"): v for k, v in counts.items()
            if k.startswith("layers:")
        },
        "groups_with_family_hints": counts["routing:HAS_HEURISTIC_FAMILY_HINT"],
        "groups_without_family_hints": counts["routing:NO_FAMILY_HINT"],
        "semantic_deduplication": "NOT PERFORMED",
        "branch_duplicates": "COLLAPSED ONLY WHEN SOURCE BLOB, PATH AND OVERLAPPING LINES MATCH",
        "review_status": "ALL GROUPS UNREVIEWED",
        "closure_requirements": [
            "inspect each frozen source location and classify its mathematical content",
            "assign exact canonical formula IDs only after semantic review",
            "preserve distinct hypotheses, domains, conventions and model assumptions",
            "reconcile every source occurrence, including candidates outside extractor coverage",
        ],
    }
    summary_path.write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n")
    print(json.dumps(summary, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
