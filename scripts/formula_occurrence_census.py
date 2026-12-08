#!/usr/bin/env python3
"""Extract a high-recall, line-addressable candidate index from frozen sources.

This is an extraction aid, not a semantic formula classifier or proof checker.
Every candidate remains UNREVIEWED until a human assigns a canonical formula ID,
normalizes its notation, checks assumptions, and links its derivation/tests.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import subprocess
from collections import Counter
from pathlib import Path
from typing import Iterable

ROOT = Path(__file__).resolve().parents[1]
INVENTORY = ROOT / "research/theorem/FROZEN_SOURCE_BLOB_INVENTORY_2026-12-08.csv"
TEXT_EXTENSIONS = {
    "md", "py", "svg", "json", "yml", "yaml", "toml", "csv", "cff",
    "bib", "txt", "rst", "tex", "xml", "ini", "cfg", "gitignore", "[none]",
}
MATH_TOKEN = re.compile(
    r"(?:\\(?:frac|dfrac|tfrac|sqrt|sum|prod|int|iint|oint|cdot|times|"
    r"leq|geq|neq|approx|sim|propto|partial|nabla|widehat|widetilde|"
    r"overline|underline|operatorname|mathrm|mathbb|mathcal|mathfrak|"
    r"mathbf|mathsf|begin|end|boxed|alpha|beta|gamma|delta|epsilon|theta|"
    r"lambda|mu|nu|xi|pi|rho|sigma|tau|phi|psi|omega|Omega|Gamma|Delta|"
    r"Theta|Lambda|Pi|Sigma|Phi|Psi|in|notin|subset|subseteq|supset|"
    r"supseteq|cap|cup|emptyset|forall|exists|Rightarrow|Leftrightarrow|"
    r"implies|mapsto|to|gets|perp|parallel|mid|sin|cos|tan|arctan|"
    r"det|tr|exp|log|diag|argmin|argmax)(?![A-Za-z])"
    r"|[∑∏∫√×·≤≥≈≠∂∇⊗×]"
    r"|\b(?:sin|cos|tan|asin|atan|atan2|sqrt|exp|log|dot|cross|norm|"
    r"det|trace|diag|argmin|argmax)\s*\()"
)
INLINE_MATH = re.compile(r"\\\(.*?\\\)|\\\[.*?\\\]|\$[^$]+\$")
DISPLAY_OPEN = re.compile(r"\\\[|\\begin\{(?:equation|align|gather|multline|split)\*?\}")
DISPLAY_CLOSE = re.compile(r"\\\]|\\end\{(?:equation|align|gather|multline|split)\*?\}")
ASSIGNMENT = re.compile(r"(?<![=!<>])=(?!=)")
ARITHMETIC = re.compile(r"(?:\*\*|//|[+\-*/^@])")
NUMBER = re.compile(r"(?<![A-Za-z_])(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?")
PARAMETER_NAME = re.compile(
    r"\b(?:tol(?:erance)?|epsilon|eps|step|scale|radius|mass|gravity|"
    r"coefficient|limit|threshold|bits|precision|restitution|friction)\b",
    re.IGNORECASE,
)

FAMILY_RULES = (
    ("F0", re.compile(r"twist|quaternion|rotation matrix|frame|adjoint|omega|\\omega", re.I)),
    ("F1", re.compile(r"support|circle|exposed face|tie segment|oloid geometry|\\rho", re.I)),
    ("F2", re.compile(r"pose|no.?slip|SE\\(3\\)|kinematic|velocity", re.I)),
    ("F3", re.compile(r"switch|junction|graz|transvers|discriminator", re.I)),
    ("F4", re.compile(r"inertia|Lagrange|reaction|friction|Newton.Euler|Coulomb", re.I)),
    ("F5", re.compile(r"ODE|dissipat|Lipschitz|Gr[oö]nwall|compliant", re.I)),
    ("F6", re.compile(r"impact|restitution|Delassus|complementarity|impulse", re.I)),
    ("F7", re.compile(r"Pauli|SU\\(2\\)|spinor|lift|chronological", re.I)),
    ("F8", re.compile(r"winding|degree|topolog|contact.axis", re.I)),
    ("F9", re.compile(r"connection|holonomy|curvature|gauge", re.I)),
    ("F10", re.compile(r"segment orbit|elliptic|first integral|period|translation holonomy", re.I)),
    ("F11", re.compile(r"homotopy|path space|endpoint map|classification", re.I)),
    ("F12", re.compile(r"endpoint encoding|serialization|cryptograph|finite map|preimage", re.I)),
)


def git_bytes(*args: str) -> bytes:
    return subprocess.run(
        ["git", *args], cwd=ROOT, check=True, stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    ).stdout


def git_blob_sha(data: bytes) -> str:
    header = b"blob " + str(len(data)).encode("ascii") + b"\0"
    return hashlib.sha1(header + data).hexdigest()


def family_hints(context: str, path: str) -> str:
    combined = path + "\n" + context
    found = [name for name, pattern in FAMILY_RULES if pattern.search(combined)]
    return ";".join(found) if found else "UNCLASSIFIED"


def detect_candidates(path: str, text: str) -> list[dict[str, object]]:
    """Return one candidate per source line; preserve exact source text."""
    suffix = Path(path).suffix.lower().lstrip(".")
    lines = text.splitlines()
    results: list[dict[str, object]] = []
    in_display = False
    for index, line in enumerate(lines, start=1):
        stripped = line.strip()
        kinds: list[str] = []
        if suffix in {"md", "rst", "tex"}:
            if in_display or DISPLAY_OPEN.search(line):
                kinds.append("display_math_block")
            if INLINE_MATH.search(line) or MATH_TOKEN.search(line):
                kinds.append("inline_or_tex_math")
            if not kinds and ASSIGNMENT.search(line) and (
                ARITHMETIC.search(line) or NUMBER.search(line)
            ):
                kinds.append("equation_like")
        elif suffix == "py":
            if MATH_TOKEN.search(line):
                kinds.append("math_function_or_symbol")
            if ASSIGNMENT.search(line) and ARITHMETIC.search(line):
                kinds.append("python_arithmetic")
            if PARAMETER_NAME.search(line) and NUMBER.search(line) and ASSIGNMENT.search(line):
                kinds.append("numeric_model_parameter")
            if not kinds and stripped.startswith("#") and MATH_TOKEN.search(line):
                kinds.append("mathematical_comment")
        else:
            if MATH_TOKEN.search(line) or INLINE_MATH.search(line):
                kinds.append("math_function_or_symbol")
            if ASSIGNMENT.search(line) and ARITHMETIC.search(line):
                kinds.append("equation_like")
            if PARAMETER_NAME.search(line) and NUMBER.search(line):
                kinds.append("numeric_model_parameter")
        if stripped and kinds:
            lo, hi = max(1, index - 2), min(len(lines), index + 2)
            context = "\n".join(lines[lo - 1:hi])
            normalized = re.sub(r"\s+", " ", stripped)
            results.append({
                "start_line": index,
                "end_line": index,
                "candidate_kind": ";".join(dict.fromkeys(kinds)),
                "family_hints": family_hints(context, path),
                "exact_expression": line,
                "line_fingerprint_sha256": hashlib.sha256(normalized.encode("utf-8")).hexdigest(),
                "review_status": "UNREVIEWED",
            })
        if DISPLAY_OPEN.search(line):
            in_display = True
        if DISPLAY_CLOSE.search(line):
            in_display = False
    return results


def ensure_commit(commit: str) -> None:
    try:
        git_bytes("cat-file", "-e", f"{commit}^{{commit}}")
    except subprocess.CalledProcessError:
        git_bytes("fetch", "--no-tags", "origin", commit)
        git_bytes("cat-file", "-e", f"{commit}^{{commit}}")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", default="benchmark-results/formula-census")
    args = parser.parse_args()
    output_dir = ROOT / args.output_dir
    output_dir.mkdir(parents=True, exist_ok=True)

    with INVENTORY.open("r", encoding="utf-8", newline="") as stream:
        inventory = list(csv.DictReader(stream))

    eligible = [row for row in inventory if row["extension"].lower() in TEXT_EXTENSIONS]
    commits = sorted({row["frozen_commit"] for row in eligible})
    for commit in commits:
        ensure_commit(commit)

    fields = [
        "source_branch", "frozen_commit", "source_path", "source_blob_sha",
        "start_line", "end_line", "candidate_kind", "family_hints",
        "exact_expression", "line_fingerprint_sha256", "review_status",
    ]
    counts: Counter[str] = Counter()
    unique_blobs: set[str] = set()
    fingerprints: set[str] = set()
    output_csv = output_dir / "FORMULA_OCCURRENCE_CANDIDATES.csv"
    with output_csv.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        for row in eligible:
            blob_sha = row["blob_sha"]
            unique_blobs.add(blob_sha)
            data = git_bytes("cat-file", "blob", blob_sha)
            actual_sha = git_blob_sha(data)
            if actual_sha != blob_sha:
                raise RuntimeError(
                    f"blob integrity mismatch for {row['source_branch']}:{row['path']}: "
                    f"{actual_sha} != {blob_sha}"
                )
            try:
                decoded = data.decode("utf-8")
            except UnicodeDecodeError:
                counts["non_utf8_skipped"] += 1
                continue
            for candidate in detect_candidates(row["path"], decoded):
                record = {
                    "source_branch": row["source_branch"],
                    "frozen_commit": row["frozen_commit"],
                    "source_path": row["path"],
                    "source_blob_sha": blob_sha,
                    **candidate,
                }
                writer.writerow(record)
                counts["candidate_occurrences"] += 1
                counts[candidate["candidate_kind"]] += 1
                fingerprints.add(str(candidate["line_fingerprint_sha256"]))

    summary = {
        "inventory_rows": len(inventory),
        "text_eligible_path_occurrences": len(eligible),
        "distinct_text_blob_shas": len(unique_blobs),
        "candidate_occurrences": counts["candidate_occurrences"],
        "distinct_whitespace_normalized_line_fingerprints": len(fingerprints),
        "unreviewed_candidates": counts["candidate_occurrences"],
        "counts_by_candidate_kind": {
            key: value for key, value in sorted(counts.items())
            if key != "candidate_occurrences"
        },
        "frozen_commits": commits,
        "semantic_deduplication": "NOT PERFORMED; exact-line fingerprints only",
        "status": "CANDIDATE EXTRACTION ONLY; NOT A COMPLETE FORMULA LEDGER",
    }
    (output_dir / "SUMMARY.json").write_text(
        json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    print(json.dumps(summary, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
