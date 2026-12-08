#!/usr/bin/env python3
"""Audit candidate-extractor coverage against every frozen source path."""
from __future__ import annotations

import argparse
import csv
import json
from collections import Counter, defaultdict
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input-dir", default="benchmark-results/formula-census")
    parser.add_argument(
        "--inventory",
        default="research/theorem/FROZEN_SOURCE_BLOB_INVENTORY_2026-12-08.csv",
    )
    args = parser.parse_args()
    root = Path(args.input_dir)
    inventory_path = Path(args.inventory)
    candidates_path = root / "UNIFIED_FORMULA_OCCURRENCE_INDEX.csv"
    output_path = root / "FROZEN_SOURCE_PATH_COVERAGE.csv"
    summary_path = root / "FROZEN_SOURCE_PATH_COVERAGE_SUMMARY.json"

    counts: dict[tuple[str, str], Counter[str]] = defaultdict(Counter)
    with candidates_path.open("r", encoding="utf-8", newline="") as stream:
        for row in csv.DictReader(stream):
            key = (row["source_blob_sha"], row["source_path"])
            counts[key][row["extractor_layer"]] += 1

    fields = [
        "source_branch", "frozen_commit", "source_path", "source_blob_sha",
        "extension", "size_bytes", "line_candidate_rows",
        "python_ast_candidate_rows", "markdown_math_candidate_rows",
        "total_candidate_rows", "coverage_status", "review_status",
        "disposition",
    ]
    summary: Counter[str] = Counter()
    with inventory_path.open("r", encoding="utf-8", newline="") as source, \
         output_path.open("w", encoding="utf-8", newline="") as target:
        writer = csv.DictWriter(target, fieldnames=fields)
        writer.writeheader()
        for row in csv.DictReader(source):
            key = (row["blob_sha"], row["path"])
            c = counts[key]
            total = sum(c.values())
            status = "HAS_EXTRACTOR_CANDIDATES" if total else "NO_EXTRACTOR_CANDIDATES"
            writer.writerow({
                "source_branch": row["source_branch"],
                "frozen_commit": row["frozen_commit"],
                "source_path": row["path"],
                "source_blob_sha": row["blob_sha"],
                "extension": row["extension"],
                "size_bytes": row["size_bytes"],
                "line_candidate_rows": c["line"],
                "python_ast_candidate_rows": c["python_ast"],
                "markdown_math_candidate_rows": c["markdown_math"],
                "total_candidate_rows": total,
                "coverage_status": status,
                "review_status": "UNREVIEWED",
                "disposition": "PENDING_SOURCE_FILE_REVIEW",
            })
            summary["source_path_occurrences"] += 1
            summary[status] += 1
            summary[f"extension:{row['extension']}"] += 1

    result = {
        "status": "FROZEN_SOURCE_PATH_COVERAGE_AUDIT; GATE A NOT CLOSED",
        "source_path_occurrences": summary["source_path_occurrences"],
        "paths_with_candidates": summary["HAS_EXTRACTOR_CANDIDATES"],
        "paths_without_candidates": summary["NO_EXTRACTOR_CANDIDATES"],
        "extensions": {
            key.removeprefix("extension:"): value
            for key, value in summary.items() if key.startswith("extension:")
        },
        "all_path_reviews": "UNREVIEWED",
        "meaning_of_no_candidates": "NO HEURISTIC MATCH; NOT PROOF THAT FILE CONTAINS NO MATHEMATICS",
    }
    summary_path.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
