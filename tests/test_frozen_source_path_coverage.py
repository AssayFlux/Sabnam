import csv
import json
import subprocess
import sys


def test_path_coverage_accounts_for_every_inventory_path(tmp_path):
    inventory = tmp_path / "inventory.csv"
    with inventory.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(
            stream,
            fieldnames=["source_branch", "frozen_commit", "path", "blob_sha",
                        "extension", "size_bytes"],
        )
        writer.writeheader()
        writer.writerow({"source_branch":"Alpha","frozen_commit":"a"*40,
                         "path":"math.md","blob_sha":"b"*40,
                         "extension":"md","size_bytes":"10"})
        writer.writerow({"source_branch":"Alpha","frozen_commit":"a"*40,
                         "path":"notes.txt","blob_sha":"c"*40,
                         "extension":"txt","size_bytes":"5"})
    with (tmp_path / "UNIFIED_FORMULA_OCCURRENCE_INDEX.csv").open(
        "w", encoding="utf-8", newline=""
    ) as stream:
        writer = csv.DictWriter(
            stream,
            fieldnames=["source_blob_sha","source_path","extractor_layer"],
        )
        writer.writeheader()
        writer.writerow({"source_blob_sha":"b"*40,"source_path":"math.md",
                         "extractor_layer":"markdown_math"})
    subprocess.run(
        [sys.executable, "scripts/frozen_source_path_coverage.py",
         "--input-dir", str(tmp_path), "--inventory", str(inventory)],
        check=True,
    )
    with (tmp_path / "FROZEN_SOURCE_PATH_COVERAGE.csv").open(
        encoding="utf-8", newline=""
    ) as stream:
        rows = list(csv.DictReader(stream))
    assert len(rows) == 2
    assert {r["coverage_status"] for r in rows} == {
        "HAS_EXTRACTOR_CANDIDATES", "NO_EXTRACTOR_CANDIDATES"
    }
    assert all(r["review_status"] == "UNREVIEWED" for r in rows)
    summary = json.loads(
        (tmp_path / "FROZEN_SOURCE_PATH_COVERAGE_SUMMARY.json").read_text()
    )
    assert summary["source_path_occurrences"] == 2
    assert summary["paths_without_candidates"] == 1
