#!/usr/bin/env python3
"""High-recall AST census of mathematical-looking Python expressions.

This complements formula_occurrence_census.py. It is an extraction aid only:
it does not decide whether an expression is mathematical, normalize formulas,
prove equivalence, or verify an implementation.
"""
from __future__ import annotations

import argparse
import ast
import csv
import hashlib
import json
import re
import subprocess
from collections import Counter
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
INVENTORY = ROOT / "research/theorem/FROZEN_SOURCE_BLOB_INVENTORY_2026-12-08.csv"
MATH_CALLS = {
    "sin", "cos", "tan", "asin", "acos", "atan", "atan2", "sqrt",
    "exp", "log", "sinh", "cosh", "tanh", "hypot", "dot", "cross",
    "norm", "mat_vec", "matmul", "_matmul", "det", "determinant",
    "trace", "solve", "_solve_linear", "ellipk", "ellipe",
    "rotation", "rotate", "_rotate", "quat", "_quat_multiply",
    "normalize", "_qnormalize", "conjugate", "multiply",
}
FAMILY_RULES = (
    ("F0", re.compile(r"twist|quaternion|rotation matrix|frame|adjoint|omega", re.I)),
    ("F1", re.compile(r"support|circle|exposed face|tie segment|oloid geometry|rho", re.I)),
    ("F2", re.compile(r"pose|no.?slip|SE\(3\)|kinematic|velocity", re.I)),
    ("F3", re.compile(r"switch|junction|graz|transvers|discriminator", re.I)),
    ("F4", re.compile(r"inertia|Lagrange|reaction|friction|Newton.Euler|Coulomb", re.I)),
    ("F5", re.compile(r"ODE|dissipat|Lipschitz|Gr[oö]nwall|compliant", re.I)),
    ("F6", re.compile(r"impact|restitution|Delassus|complementarity|impulse", re.I)),
    ("F7", re.compile(r"Pauli|SU\(2\)|spinor|lift|chronological", re.I)),
    ("F8", re.compile(r"winding|degree|topolog|contact.axis", re.I)),
    ("F9", re.compile(r"connection|holonomy|curvature|gauge", re.I)),
    ("F10", re.compile(r"segment orbit|elliptic|first integral|period|translation holonomy", re.I)),
    ("F11", re.compile(r"homotopy|path space|endpoint map|classification", re.I)),
    ("F12", re.compile(r"endpoint encoding|serialization|cryptograph|finite map|preimage", re.I)),
)


def git_bytes(*args: str) -> bytes:
    return subprocess.run(
        ["git", *args], cwd=ROOT, check=True,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE,
    ).stdout


def blob_sha(data: bytes) -> str:
    header = b"blob " + str(len(data)).encode("ascii") + b"\0"
    return hashlib.sha1(header + data).hexdigest()


def family_hints(path: str, function: str, expression: str) -> str:
    context = "\n".join((path, function, expression))
    matches = [name for name, pattern in FAMILY_RULES if pattern.search(context)]
    return ";".join(matches) if matches else "UNCLASSIFIED"


def _call_name(node: ast.Call) -> str:
    func = node.func
    if isinstance(func, ast.Name):
        return func.id
    if isinstance(func, ast.Attribute):
        return func.attr
    return ""


def collect_python_expressions(
    source: str, *, source_path: str, source_branch: str,
    frozen_commit: str, source_blob_sha: str,
) -> list[dict[str, Any]]:
    """Extract arithmetic/call/comparison AST nodes with exact line provenance."""
    tree = ast.parse(source, filename=source_path)
    lines = source.splitlines()
    found: dict[tuple[int, int, str, str], dict[str, Any]] = {}
    function_stack: list[str] = []

    class Visitor(ast.NodeVisitor):
        def visit_FunctionDef(self, node: ast.FunctionDef) -> None:
            function_stack.append(node.name)
            self.generic_visit(node)
            function_stack.pop()

        visit_AsyncFunctionDef = visit_FunctionDef

        def record(self, node: ast.AST, kind: str) -> None:
            segment = ast.get_source_segment(source, node)
            if not segment or not segment.strip():
                return
            start = int(getattr(node, "lineno", 1))
            end = int(getattr(node, "end_lineno", start))
            normalized = re.sub(r"\s+", " ", segment.strip())
            key = (start, end, kind, normalized)
            function = function_stack[-1] if function_stack else "<module>"
            found[key] = {
                "source_branch": source_branch,
                "frozen_commit": frozen_commit,
                "source_path": source_path,
                "source_blob_sha": source_blob_sha,
                "start_line": start,
                "end_line": end,
                "enclosing_function": function,
                "ast_kind": kind,
                "family_hints": family_hints(source_path, function, segment),
                "source_expression": segment,
                "expression_fingerprint_sha256": hashlib.sha256(
                    normalized.encode("utf-8")
                ).hexdigest(),
                "review_status": "UNREVIEWED",
            }

        def visit_BinOp(self, node: ast.BinOp) -> None:
            self.record(node, "AST_ARITHMETIC_EXPRESSION")
            self.generic_visit(node)

        def visit_UnaryOp(self, node: ast.UnaryOp) -> None:
            self.record(node, "AST_UNARY_EXPRESSION")
            self.generic_visit(node)

        def visit_Call(self, node: ast.Call) -> None:
            if _call_name(node) in MATH_CALLS:
                self.record(node, "AST_MATHEMATICAL_CALL_CANDIDATE")
            self.generic_visit(node)

        def visit_Compare(self, node: ast.Compare) -> None:
            if any(isinstance(child, (ast.BinOp, ast.Call)) for child in ast.walk(node)):
                self.record(node, "AST_MATHEMATICAL_COMPARISON_CANDIDATE")
            self.generic_visit(node)

    Visitor().visit(tree)
    return [found[key] for key in sorted(found)]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", default="benchmark-results/formula-census")
    args = parser.parse_args()
    output_dir = ROOT / args.output_dir
    output_dir.mkdir(parents=True, exist_ok=True)
    with INVENTORY.open("r", encoding="utf-8", newline="") as stream:
        inventory = list(csv.DictReader(stream))
    python_rows = [row for row in inventory if row["extension"].lower() == "py"]
    commits = sorted({row["frozen_commit"] for row in python_rows})
    for commit in commits:
        try:
            git_bytes("cat-file", "-e", f"{commit}^{{commit}}")
        except subprocess.CalledProcessError:
            git_bytes("fetch", "--no-tags", "origin", commit)
            git_bytes("cat-file", "-e", f"{commit}^{{commit}}")

    fields = [
        "source_branch", "frozen_commit", "source_path", "source_blob_sha",
        "start_line", "end_line", "enclosing_function", "ast_kind",
        "family_hints", "source_expression",
        "expression_fingerprint_sha256", "review_status",
    ]
    counts: Counter[str] = Counter()
    unique_blobs: set[str] = set()
    fingerprints: set[str] = set()
    output_csv = output_dir / "PYTHON_AST_EXPRESSION_CANDIDATES.csv"
    with output_csv.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        for row in python_rows:
            sha = row["blob_sha"]
            unique_blobs.add(sha)
            data = git_bytes("cat-file", "blob", sha)
            if blob_sha(data) != sha:
                raise RuntimeError(f"blob integrity mismatch: {row['source_branch']}:{row['path']}")
            try:
                source = data.decode("utf-8")
                records = collect_python_expressions(
                    source, source_path=row["path"],
                    source_branch=row["source_branch"],
                    frozen_commit=row["frozen_commit"], source_blob_sha=sha,
                )
            except (UnicodeDecodeError, SyntaxError) as exc:
                counts["parse_or_decode_errors"] += 1
                counts[type(exc).__name__] += 1
                continue
            for record in records:
                writer.writerow(record)
                counts["candidate_expression_nodes"] += 1
                counts[str(record["ast_kind"])] += 1
                fingerprints.add(str(record["expression_fingerprint_sha256"]))

    summary = {
        "python_path_occurrences": len(python_rows),
        "distinct_python_blob_shas": len(unique_blobs),
        "candidate_expression_nodes": counts["candidate_expression_nodes"],
        "distinct_whitespace_normalized_expression_fingerprints": len(fingerprints),
        "counts_by_ast_kind": {
            key: value for key, value in sorted(counts.items())
            if key not in {"candidate_expression_nodes", "parse_or_decode_errors"}
        },
        "parse_or_decode_errors": counts["parse_or_decode_errors"],
        "frozen_commits": commits,
        "semantic_deduplication": "NOT PERFORMED; exact AST source-expression fingerprints only",
        "status": "HIGH-RECALL PYTHON EXPRESSION CANDIDATES; NOT A FORMULA LEDGER",
    }
    (output_dir / "PYTHON_AST_EXPRESSION_SUMMARY.json").write_text(
        json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    print(json.dumps(summary, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
