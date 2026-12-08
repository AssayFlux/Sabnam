import csv
import json
import subprocess
import sys
from pathlib import Path


def test_unified_index_preserves_all_extractor_rows(tmp_path):
    fixtures = {
        "FORMULA_OCCURRENCE_CANDIDATES.csv": (
            "source_branch,frozen_commit,source_path,source_blob_sha,start_line,end_line,candidate_kind,family_hints,exact_expression\n"
            "Alpha,abc,src/a.py,blob,1,1,python_arithmetic,F2,x = a+b\n"
        ),
        "PYTHON_AST_EXPRESSION_CANDIDATES.csv": (
            "source_branch,frozen_commit,source_path,source_blob_sha,start_line,end_line,enclosing_function,ast_kind,family_hints,source_expression\n"
            "Alpha,abc,src/a.py,blob,1,1,f,AST_ARITHMETIC_EXPRESSION,F2,a+b\n"
        ),
        "MARKDOWN_MATH_OCCURRENCES.csv": (
            "source_branch,frozen_commit,source_path,source_blob_sha,start_line,end_line,heading_context,family_hints,canonical_formula_id,delimiter,expression\n"
            "Alpha,abc,doc.md,blob2,2,2,Heading,UNROUTED,,inline,x=y\n"
        ),
    }
    for name, content in fixtures.items():
        (tmp_path / name).write_text(content, encoding="utf-8")
    subprocess.run(
        [sys.executable, "scripts/unified_formula_occurrence_index.py",
         "--input-dir", str(tmp_path)],
        check=True,
    )
    with (tmp_path / "UNIFIED_FORMULA_OCCURRENCE_INDEX.csv").open(
        encoding="utf-8", newline=""
    ) as stream:
        rows = list(csv.DictReader(stream))
    assert len(rows) == 3
    assert {r["extractor_layer"] for r in rows} == {"line", "python_ast", "markdown_math"}
    assert all(r["review_status"] == "UNREVIEWED" for r in rows)
    assert all(r["disposition"] == "PENDING_SEMANTIC_REVIEW" for r in rows)
    summary = json.loads(
        (tmp_path / "UNIFIED_FORMULA_OCCURRENCE_SUMMARY.json").read_text()
    )
    assert summary["unified_candidate_rows"] == 3
    assert summary["status"].endswith("GATE A NOT CLOSED")


def test_unified_index_uses_source_path_fallback_for_unclassified_rows(tmp_path):
    fixtures = {
        "FORMULA_OCCURRENCE_CANDIDATES.csv": (
            "source_branch,frozen_commit,source_path,source_blob_sha,start_line,end_line,candidate_kind,family_hints,exact_expression\n"
            "Alpha,abc,src/sabnam/geometry.py,blob,1,1,python_arithmetic,UNCLASSIFIED,x = a+b\n"
        ),
        "PYTHON_AST_EXPRESSION_CANDIDATES.csv": (
            "source_branch,frozen_commit,source_path,source_blob_sha,start_line,end_line,enclosing_function,ast_kind,family_hints,source_expression\n"
            "Alpha,abc,src/sabnam/geometry.py,blob,1,1,f,AST_ARITHMETIC_EXPRESSION,UNCLASSIFIED,a+b\n"
        ),
        "MARKDOWN_MATH_OCCURRENCES.csv": (
            "source_branch,frozen_commit,source_path,source_blob_sha,start_line,end_line,heading_context,family_hints,canonical_formula_id,delimiter,expression\n"
            "Alpha,abc,doc.md,blob2,2,2,Heading,UNROUTED,,inline,x=y\n"
        ),
    }
    for name, content in fixtures.items():
        (tmp_path / name).write_text(content, encoding="utf-8")
    subprocess.run(
        [sys.executable, "scripts/unified_formula_occurrence_index.py",
         "--input-dir", str(tmp_path)],
        check=True,
    )
    with (tmp_path / "UNIFIED_FORMULA_OCCURRENCE_INDEX.csv").open(
        encoding="utf-8", newline=""
    ) as stream:
        rows = list(csv.DictReader(stream))
    geometry_rows = [row for row in rows if row["source_path"] == "src/sabnam/geometry.py"]
    assert len(geometry_rows) == 2
    assert all(row["family_hints"] == "F1" for row in geometry_rows)
    assert all(row["routing_status"] == "HEURISTIC_FAMILY_ROUTE" for row in geometry_rows)


def test_unified_index_keeps_multifamily_reference_rows_in_review_queue(tmp_path):
    fixtures = {
        "FORMULA_OCCURRENCE_CANDIDATES.csv": (
            "source_branch,frozen_commit,source_path,source_blob_sha,start_line,end_line,candidate_kind,family_hints,exact_expression\n"
            "Alpha,abc,README.md,blob,1,1,display_math_block,UNCLASSIFIED,x = y\n"
        ),
        "PYTHON_AST_EXPRESSION_CANDIDATES.csv": (
            "source_branch,frozen_commit,source_path,source_blob_sha,start_line,end_line,enclosing_function,ast_kind,family_hints,source_expression\n"
            "Alpha,abc,README.md,blob,1,1,f,AST_ARITHMETIC_EXPRESSION,UNCLASSIFIED,x+y\n"
        ),
        "MARKDOWN_MATH_OCCURRENCES.csv": (
            "source_branch,frozen_commit,source_path,source_blob_sha,start_line,end_line,heading_context,family_hints,canonical_formula_id,delimiter,expression\n"
            "Alpha,abc,README.md,blob,1,1,3. Mathematical formula reference,UNROUTED,,inline,x=y\n"
        ),
    }
    for name, content in fixtures.items():
        (tmp_path / name).write_text(content, encoding="utf-8")
    subprocess.run(
        [sys.executable, "scripts/unified_formula_occurrence_index.py",
         "--input-dir", str(tmp_path)],
        check=True,
    )
    with (tmp_path / "UNIFIED_FORMULA_OCCURRENCE_INDEX.csv").open(
        encoding="utf-8", newline=""
    ) as stream:
        rows = list(csv.DictReader(stream))
    assert len(rows) == 3
    assert all("MULTI_FAMILY_REVIEW" in row["family_hints"] for row in rows)
    assert all(row["routing_status"] == "MULTI_FAMILY_REVIEW_REQUIRED" for row in rows)
