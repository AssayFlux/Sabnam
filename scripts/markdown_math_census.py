#!/usr/bin/env python3
"""Extract delimited mathematical expressions from frozen Markdown sources.

This is a high-recall syntax census, not a semantic formula classifier or proof
checker. Exact whitespace-normalized fingerprints are not semantic equivalence.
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
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
INVENTORY = ROOT / "research/theorem/FROZEN_SOURCE_BLOB_INVENTORY_2026-12-08.csv"
MATH_ENVS = {
    "equation", "equation*", "align", "align*", "gather", "gather*",
    "multline", "multline*", "flalign", "flalign*", "displaymath",
    "split", "aligned", "gathered", "cases", "array", "matrix",
    "pmatrix", "bmatrix", "Bmatrix", "vmatrix", "Vmatrix",
}
OPEN_RE = re.compile(
    r"\\\[|\$\$|\\begin\{(" +
    "|".join(re.escape(x) for x in sorted(MATH_ENVS, key=len, reverse=True)) +
    r")\}"
)
INLINE_PAREN_RE = re.compile(r"(?<!\\)\\\((.+?)(?<!\\)\\\)")
INLINE_DOLLAR_RE = re.compile(r"(?<!\\)(?<!\$)\$(?!\$)(.+?)(?<!\\)\$(?!\$)")
HEADING_RE = re.compile(r"^\s{0,3}(#{1,6})\s+(.+?)\s*#*\s*$")
FENCE_RE = re.compile(r"^\s*(\x60{3,}|~{3,})")

FAMILY_RULES = [
    ("CONN-004", re.compile(r"connection underdetermination|internal.{0,24}connection|gauge connection|covariance requirement for any future coupling", re.I)),
    ("CONN-005", re.compile(r"conditional connection model|prescribed.path transport|continuous dependence on the generator|global existence and uniqueness theorem", re.I)),
    ("CONN-006", re.compile(r"curvature and holonomy|small.loop holonomy|explicit mathematical example", re.I)),
    ("CONTACT-001", re.compile(r"distributed contact traction|maximum.dissipation|contact power|non.positive frictional power|coulomb.{0,24}traction", re.I)),
    ("IMP-002", re.compile(r"single.contact impact|single.{0,20}normal impact|impact energy identity|single.contact restitution", re.I)),
    ("FLOW-001", re.compile(r"complex.plane|complex flow|constant.angular.velocity|baseline example.{0,30}complex rotation|src/sabnam/complex_flow\.py", re.I)),
    ("LIFT-001", re.compile(r"path.lifting|continuous.{0,20}su\(2\).{0,20}lift|spinor path|closed orientation path|lift and internal transport", re.I)),
    ("LIFT-002", re.compile(r"contact.pose manifold|fundamental group|unrestricted contact.pose", re.I)),
    ("ALG-005", re.compile(r"endpoint.factorization|endpoint.only|conjugation transport", re.I)),
    ("INV-002", re.compile(r"general co.moving nonlinear term|co.moving derivative", re.I)),
    ("INV-001", re.compile(r"invariant audit|unitary conjugation|standard invariants|preserved standard structure", re.I)),
    ("F12", re.compile(r"finite endpoint|endpoint encoding|cryptograph|security|attack|hard problem|gauge reduction|finite chart coordinates|linear leakage|algorithmic upper bound|src/sabnam/rolling_path_words\.py|test_rolling_path_words", re.I)),
    ("F11", re.compile(r"homotopy|path space|path.class|classification", re.I)),
    ("F10", re.compile(r"segment orbit|elliptic|first integral|one.cycle translation|segment.contact twist|translation holonomy|exact orbit period|radius scaling|segment_stratum|segment_orbit", re.I)),
    ("F8", re.compile(r"winding|contact.axis|turning density|zero turning|published ground.plane contact trajectory|one.parameter contact benchmark|test_contact_topology|oloid_extended_contact_branch|src/sabnam/dynamics\.py", re.I)),
    ("F9", re.compile(r"rolling connection|curvature|gauge potential|point.contact connection|rectangle holonomy|point.contact chart|src/sabnam/rolling_holonomy\.py|test_rolling_connection_independent", re.I)),
    ("F7", re.compile(r"su\(2\)|pauli|spinor|internal matrix|matrix transport|complex.valued state|internal algebra|matrix representation|baseline evolution equation|co.moving internal state|spatial rotation action|closed.form transport|src/sabnam/transport\.py|test_algebra_transport", re.I)),
    ("F6", re.compile(r"impact|restitution|delassus|complementarity|impulse|src/sabnam/rigid_impact\.py|test_rigid_impact", re.I)),
    ("F5", re.compile(r"compliant|regularized contact|dissipation|gr[oö]nwall|well.posedness|constitutive law|ballistic free fall|src/sabnam/compliant_contact\.py|test_compliant_contact|test_integration", re.I)),
    ("F4", re.compile(r"lagrangian|inertia|reaction|normal load|speed interval|coulomb friction|kinetic energy|newton.euler|mechanics baseline|reduced one.coordinate mechanics|homogeneous solid|signed two.contact endpoint continuation|contact forces as an external wrench|src/sabnam/dynamics\.py|test_oloid_extended_contact_branch|reduced_lagrangian", re.I)),
    ("F3", re.compile(r"switch|junction|grazing|transversal|hybrid path|transition semantics|hybrid solution concept", re.I)),
    ("F2", re.compile(r"kinematic|no.slip|pose derivative|spatial twist|frame covariance|contact.reduced twist|pose evolution|rolling constraint boundary|exact no.slip compatibility|src/sabnam/rolling\.py|test_oloid_geometry", re.I)),
    ("F1", re.compile(r"support|exposed face|contact.face|tie segment|oloid geometry|reference body|unit oloid|support geometry|unilateral plane contact|geometry and contact state|src/sabnam/geometry\.py|test_oloid_geometry", re.I)),
    ("F0", re.compile(r"convention|frame|quaternion|se\(3\)|spatial pose|state space|mathematical assumptions|modelling assumptions|modeling assumptions", re.I)),
    # Broad path routes are multi-family review hints, never canonical IDs.
    ("F0", re.compile(r"NORTH_STAR\.md|REPOSITORY_AUDIT_2026-12-05\.md", re.I)),
    ("F1", re.compile(r"README\.md|REPOSITORY_AUDIT_2026-12-05\.md|SABNAM_CONTACT_REDUCED_THEORY\.md|MATHEMATICAL_PROOF_AUDIT\.md|STAGE_2_GLOBAL_CONTACT_PATH_MODEL\.md", re.I)),
    ("F2", re.compile(r"README\.md|REPOSITORY_AUDIT_2026-12-05\.md|RESEARCH_NOTEBOOK\.md|SABNAM_CONTACT_REDUCED_THEORY\.md|ROLLING_CONNECTION_EQUATION_AUDIT_2026-12-07\.md|IMPLEMENTATION_TRACEABILITY\.md|STAGE_2_GLOBAL_CONTACT_PATH_MODEL\.md", re.I)),
    ("F3", re.compile(r"MATHEMATICAL_PROOF_AUDIT\.md|STAGE_2_GLOBAL_CONTACT_PATH_MODEL\.md", re.I)),
    ("F4", re.compile(r"README\.md|REPOSITORY_AUDIT_2026-12-05\.md|RESEARCH_NOTEBOOK\.md|STEP_1_ANALYTICAL_BENCHMARKS\.md|IMPLEMENTATION_TRACEABILITY\.md", re.I)),
    ("F6", re.compile(r"README\.md|REPOSITORY_AUDIT_2026-12-05\.md|NUMERICAL_RELIABILITY_REMEDIATION\.md", re.I)),
    ("F7", re.compile(r"NORTH_STAR\.md|README\.md|REPOSITORY_AUDIT_2026-12-05\.md|RESEARCH_NOTEBOOK\.md|LITERATURE_AND_NOVELTY_AUDIT\.md|MATHEMATICAL_FOUNDATION_IMPLEMENTATION\.md|SABNAM_CONTACT_REDUCED_THEORY\.md|SABNAM_M1_M5_MATHEMATICAL_RESOLUTION\.md|WORKED_EXAMPLES_AND_PURPOSE\.md|IMPLEMENTATION_TRACEABILITY\.md", re.I)),
    ("F8", re.compile(r"REPOSITORY_AUDIT_2026-12-05\.md|README\.md", re.I)),
    ("F9", re.compile(r"README\.md|REPOSITORY_AUDIT_2026-12-05\.md|RESEARCH_NOTEBOOK\.md|ROLLING_CONNECTION_EQUATION_AUDIT_2026-12-07\.md|FINITE_ROLLING_PATH_ENCODING_ALPHA\.md", re.I)),
    ("F10", re.compile(r"RESEARCH_NOTEBOOK\.md|HYBRID_SEGMENT_STRATUM_ORBIT_AUDIT\.md|HYBRID_SEGMENT_TRANSLATION_HOLONOMY_AUDIT\.md|STAGE_1_MATHEMATICAL_OPPORTUNITY_AUDIT\.md|IMPLEMENTATION_TRACEABILITY\.md", re.I)),
    ("F12", re.compile(r"FINITE_ROLLING_PATH_ENCODING_ALPHA\.md|ORIENTATION_ENDPOINT_CORRECTION_AND_REVALIDATION\.md|STAGE_5_ADVERSARIAL_CRYPTANALYSIS\.md|LITERATURE_AND_NOVELTY_AUDIT\.md", re.I)),
    ("CONN-005", re.compile(r"SABNAM_M1_M5_MATHEMATICAL_RESOLUTION\.md", re.I)),
    ("FLOW-001", re.compile(r"WORKED_EXAMPLES_AND_PURPOSE\.md", re.I)),
    ("INV-001", re.compile(r"LITERATURE_AND_NOVELTY_AUDIT\.md", re.I)),
    ("F6", re.compile(r"HYBRID_CONTACT_AND_COUPLING_COMPLETION\.md", re.I)),
    ("F12", re.compile(r"STAGE_4_PARAMETERIZED_PROBLEM_FEASIBILITY\.md", re.I)),
    ("MULTI_FAMILY_REVIEW", re.compile(r"mathematical formula reference|traceability matrix|worked examples|latest mechanics milestone|selected benchmark findings|purpose and scope|executive result|repository audit|research notebook|mathematical manuscript|preliminary research note|vancouver manuscript|verification contract|contact.reduced geometric|mathematical foundation", re.I)),
]

def _mask_inline_code(line: str) -> str:
    return re.sub(r"(\x60+).*?\1", lambda m: " " * len(m.group(0)), line)


def _close_token(kind: str) -> str:
    if kind == r"\[":
        return r"\]"
    if kind == "$$":
        return "$$"
    return r"\end{" + kind + "}"


def _normalized(expression: str) -> str:
    return re.sub(r"\s+", " ", expression.strip())




def route_family_hints(source_path: str, heading: str, expression: str) -> str:
    """Return heuristic family routes; never assigns a canonical formula ID."""
    context = " ".join((source_path, heading, expression))
    matches = [family for family, pattern in FAMILY_RULES if pattern.search(context)]
    return ";".join(matches) if matches else "UNROUTED"


def extract_markdown_math(
    source: str, *, source_path: str, source_branch: str,
    frozen_commit: str, source_blob_sha: str,
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """Return formula occurrences and delimiter anomalies with source lines."""
    lines = source.splitlines()
    occurrences: list[dict[str, Any]] = []
    anomalies: list[dict[str, Any]] = []
    heading = ""
    heading_stack: list[str] = []
    fence_char: str | None = None
    fence_size = 0
    state: dict[str, Any] | None = None

    def emit(expression: str, start: int, end: int, delimiter: str) -> None:
        normalized = _normalized(expression)
        if not normalized:
            return
        occurrences.append({
            "source_branch": source_branch,
            "frozen_commit": frozen_commit,
            "source_path": source_path,
            "source_blob_sha": source_blob_sha,
            "start_line": start,
            "end_line": end,
            "heading_context": heading,
            "family_hints": route_family_hints(source_path, heading, expression),
            "canonical_formula_id": "",
            "delimiter": delimiter,
            "expression": expression.strip(),
            "normalized_expression": normalized,
            "expression_fingerprint_sha256": hashlib.sha256(
                normalized.encode("utf-8")
            ).hexdigest(),
            "contains_control_characters": any(
                ord(ch) < 32 and ch not in "\t\n\r" for ch in expression
            ),
            "review_status": "UNREVIEWED",
        })

    for line_no, original in enumerate(lines, start=1):
        fence = FENCE_RE.match(original)
        if fence_char is not None:
            if fence and fence.group(1)[0] == fence_char and len(fence.group(1)) >= fence_size:
                fence_char = None
                fence_size = 0
            continue
        if fence:
            fence_char = fence.group(1)[0]
            fence_size = len(fence.group(1))
            continue

        heading_match = HEADING_RE.match(original)
        if heading_match:
            level = len(heading_match.group(1))
            heading_stack = heading_stack[: level - 1]
            heading_stack.append(heading_match.group(2))
            heading = " > ".join(heading_stack)

        line = _mask_inline_code(original)
        if state is not None:
            close = state["close"]
            pos = line.find(close)
            if pos < 0:
                state["parts"].append(line)
                continue
            state["parts"].append(line[:pos])
            emit(
                "\n".join(state["parts"]), state["start_line"], line_no,
                state["delimiter"],
            )
            line = line[pos + len(close):]
            state = None

        cursor = 0
        while cursor < len(line):
            match = OPEN_RE.search(line, cursor)
            if not match:
                tail = line[cursor:]
                for m in INLINE_PAREN_RE.finditer(tail):
                    emit(m.group(1), line_no, line_no, r"\(\)")
                for m in INLINE_DOLLAR_RE.finditer(tail):
                    emit(m.group(1), line_no, line_no, "$")
                break

            prefix = line[cursor:match.start()]
            for m in INLINE_PAREN_RE.finditer(prefix):
                emit(m.group(1), line_no, line_no, r"\(\)")
            for m in INLINE_DOLLAR_RE.finditer(prefix):
                emit(m.group(1), line_no, line_no, "$")

            token = match.group(0)
            kind = match.group(1) if token.startswith(r"\begin{") else token
            close = _close_token(kind)
            after = match.end()
            close_pos = line.find(close, after)
            if close_pos >= 0:
                emit(line[after:close_pos], line_no, line_no, kind)
                cursor = close_pos + len(close)
            else:
                state = {
                    "start_line": line_no,
                    "delimiter": kind,
                    "close": close,
                    "parts": [line[after:]],
                }
                break

    if state is not None:
        anomalies.append({
            "source_branch": source_branch,
            "frozen_commit": frozen_commit,
            "source_path": source_path,
            "source_blob_sha": source_blob_sha,
            "start_line": state["start_line"],
            "end_line": len(lines),
            "delimiter": state["delimiter"],
            "anomaly": "UNTERMINATED_DISPLAY_MATH",
            "partial_expression": "\n".join(state["parts"]),
        })
    return occurrences, anomalies


def git_bytes(*args: str) -> bytes:
    return subprocess.run(
        ["git", *args], cwd=ROOT, check=True,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE,
    ).stdout


def git_blob_sha(data: bytes) -> str:
    header = b"blob " + str(len(data)).encode("ascii") + b"\0"
    return hashlib.sha1(header + data).hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", default="benchmark-results/formula-census")
    args = parser.parse_args()
    out_dir = ROOT / args.output_dir
    out_dir.mkdir(parents=True, exist_ok=True)
    with INVENTORY.open("r", encoding="utf-8", newline="") as stream:
        inventory = list(csv.DictReader(stream))
    markdown_rows = [
        row for row in inventory
        if row["extension"].lower() in {"md", "markdown"}
    ]
    commits = sorted({row["frozen_commit"] for row in markdown_rows})
    for commit in commits:
        try:
            git_bytes("cat-file", "-e", f"{commit}^{{commit}}")
        except subprocess.CalledProcessError:
            git_bytes("fetch", "--no-tags", "origin", commit)
            git_bytes("cat-file", "-e", f"{commit}^{{commit}}")

    occurrence_fields = [
        "source_branch", "frozen_commit", "source_path", "source_blob_sha",
        "start_line", "end_line", "heading_context", "family_hints", "canonical_formula_id", "delimiter", "expression",
        "normalized_expression", "expression_fingerprint_sha256",
        "contains_control_characters", "review_status",
    ]
    anomaly_fields = [
        "source_branch", "frozen_commit", "source_path", "source_blob_sha",
        "start_line", "end_line", "delimiter", "anomaly", "partial_expression",
    ]
    counts: Counter[str] = Counter()
    family_counts: Counter[str] = Counter()
    fingerprints: set[str] = set()
    blobs: set[str] = set()
    occurrences_csv = out_dir / "MARKDOWN_MATH_OCCURRENCES.csv"
    anomalies_csv = out_dir / "MARKDOWN_MATH_ANOMALIES.csv"
    with occurrences_csv.open("w", encoding="utf-8", newline="") as occ_stream, \
         anomalies_csv.open("w", encoding="utf-8", newline="") as anomaly_stream:
        writer = csv.DictWriter(occ_stream, fieldnames=occurrence_fields)
        anomaly_writer = csv.DictWriter(anomaly_stream, fieldnames=anomaly_fields)
        writer.writeheader()
        anomaly_writer.writeheader()
        for row in markdown_rows:
            sha = row["blob_sha"]
            blobs.add(sha)
            data = git_bytes("cat-file", "blob", sha)
            if git_blob_sha(data) != sha:
                raise RuntimeError(f"blob integrity mismatch: {row['source_branch']}:{row['path']}")
            source = data.decode("utf-8")
            found, anomalies = extract_markdown_math(
                source, source_path=row["path"],
                source_branch=row["source_branch"],
                frozen_commit=row["frozen_commit"], source_blob_sha=sha,
            )
            for item in found:
                writer.writerow(item)
                counts["formula_delimited_occurrences"] += 1
                for family in str(item["family_hints"]).split(";"):
                    family_counts[family] += 1
                counts["contains_control_characters"] += int(item["contains_control_characters"])
                counts["delimiter:" + str(item["delimiter"])] += 1
                fingerprints.add(str(item["expression_fingerprint_sha256"]))
            for item in anomalies:
                anomaly_writer.writerow(item)
                counts["delimiter_anomalies"] += 1

    summary = {
        "markdown_path_occurrences": len(markdown_rows),
        "distinct_markdown_blob_shas": len(blobs),
        "formula_delimited_occurrences": counts["formula_delimited_occurrences"],
        "distinct_whitespace_normalized_expression_fingerprints": len(fingerprints),
        "delimiter_anomalies": counts["delimiter_anomalies"],
        "expressions_containing_control_characters": counts["contains_control_characters"],
        "candidate_family_hint_counts": dict(sorted(family_counts.items())),
        "unrouted_occurrences": family_counts.get("UNROUTED", 0),
        "counts_by_delimiter": {
            key.split(":", 1)[1]: value for key, value in sorted(counts.items())
            if key.startswith("delimiter:")
        },
        "frozen_commits": commits,
        "semantic_deduplication": "NOT PERFORMED; whitespace-normalized exact expression fingerprints only",
        "status": "DELIMITED MARKDOWN MATH OCCURRENCES; NOT A PROOF OR SEMANTIC FORMULA LEDGER",
    }
    (out_dir / "MARKDOWN_MATH_SUMMARY.json").write_text(
        json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    print(json.dumps(summary, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
