import csv
import json
import subprocess
import sys

from scripts.markdown_math_semantic_review_register import classify, normalize_expression


def test_syntactic_classes_are_only_triage_labels():
    assert classify(r"\chi") == "SINGLE_SYMBOL_OR_TOKEN"
    assert classify(r"\dot x=\omega\times x") == "EQUATION_OR_MAPPING_CANDIDATE"
    assert classify(r"|t|<1/100") == "DOMAIN_BOUND_OR_INEQUALITY"
    assert classify(r"O(\sqrt{N/M})") == "ASYMPTOTIC_OR_COMPLEXITY"


def test_review_register_deduplicates_exact_normalized_expressions_only(tmp_path):
    source = tmp_path / "MARKDOWN_MATH_OCCURRENCES.csv"
    fields = [
        "source_branch", "frozen_commit", "source_path", "source_blob_sha",
        "start_line", "end_line", "heading_context", "family_hints",
        "expression",
    ]
    with source.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        for branch, expr in [("Alpha", r"x=y"), ("Crypto", " x = y "), ("Alpha", r"\chi")]:
            writer.writerow({
                "source_branch": branch, "frozen_commit": "a" * 40,
                "source_path": "doc.md", "source_blob_sha": "b" * 40,
                "start_line": "1", "end_line": "1", "heading_context": "Heading",
                "family_hints": "F2", "expression": expr,
            })
    subprocess.run(
        [sys.executable, "scripts/markdown_math_semantic_review_register.py",
         "--input-dir", str(tmp_path)],
        check=True,
    )
    with (tmp_path / "MARKDOWN_MATH_SEMANTIC_REVIEW_REGISTER.csv").open(
        encoding="utf-8", newline=""
    ) as stream:
        rows = list(csv.DictReader(stream))
    assert len(rows) == 2
    assert sum(int(row["occurrence_count"]) for row in rows) == 3
    assert all(row["review_status"] == "UNREVIEWED" for row in rows)
    summary = json.loads(
        (tmp_path / "MARKDOWN_MATH_SEMANTIC_REVIEW_SUMMARY.json").read_text()
    )
    assert summary["canonical_formula_ids_assigned"] == 0


def test_whitespace_normalization_does_not_merge_adjacent_identifiers():
    assert normalize_expression("x = y") == normalize_expression("x=y")
    assert normalize_expression("a b") != normalize_expression("ab")
