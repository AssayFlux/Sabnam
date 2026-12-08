import csv
import json
import subprocess
import sys


def test_source_reconciliation_collapses_only_overlapping_locations(tmp_path):
    rows = [
        ("a1", "Alpha", "blob", "doc.md", "1", "2", "line", "F1", "x=y"),
        ("a2", "Crypto", "blob", "doc.md", "2", "3", "markdown_math", "F1", "x=y"),
        ("a3", "Alpha", "blob", "doc.md", "8", "8", "line", "UNROUTED", "ordinary = 3"),
        ("a4", "Alpha", "blob", "code.py", "1", "1", "python_ast", "F2", "a+b"),
    ]
    fields = [
        "occurrence_id", "source_branch", "frozen_commit", "source_blob_sha",
        "source_path", "start_line", "end_line", "extractor_layer",
        "family_hints", "candidate_kind", "normalized_expression",
    ]
    with (tmp_path / "UNIFIED_FORMULA_OCCURRENCE_INDEX.csv").open(
        "w", encoding="utf-8", newline=""
    ) as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        for oid, branch, blob, path, start, end, layer, hint, expr in rows:
            writer.writerow({
                "occurrence_id": oid, "source_branch": branch,
                "frozen_commit": "c" * 40, "source_blob_sha": blob,
                "source_path": path, "start_line": start, "end_line": end,
                "extractor_layer": layer, "family_hints": hint,
                "candidate_kind": layer, "normalized_expression": expr,
            })
    subprocess.run(
        [sys.executable, "scripts/frozen_source_occurrence_reconciliation.py",
         "--input-dir", str(tmp_path)],
        check=True,
    )
    with (tmp_path / "FROZEN_SOURCE_OCCURRENCE_RECONCILIATION.csv").open(
        encoding="utf-8", newline=""
    ) as stream:
        output = list(csv.DictReader(stream))
    assert len(output) == 3
    merged = next(row for row in output if row["source_path"] == "doc.md"
                  and row["start_line"] == "1")
    assert merged["end_line"] == "3"
    assert merged["candidate_row_count"] == "2"
    assert merged["source_branches"] == "Alpha;Crypto"
    assert merged["review_status"] == "UNREVIEWED"
    summary = json.loads(
        (tmp_path / "FROZEN_SOURCE_OCCURRENCE_RECONCILIATION_SUMMARY.json").read_text()
    )
    assert summary["candidate_rows_preserved"] == 4
    assert summary["unique_overlapping_source_location_groups"] == 3
    assert summary["semantic_deduplication"] == "NOT PERFORMED"
