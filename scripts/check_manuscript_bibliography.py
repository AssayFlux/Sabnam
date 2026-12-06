#!/usr/bin/env python3
"""Validate SABNAM's Vancouver numbering and semantic citation map.

This checks internal consistency only; it is not an external source or proof review.
"""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
MANUSCRIPT = ROOT / "paper" / "SABNAM_Vancouver_Manuscript.md"
REFERENCES = ROOT / "paper" / "Vancouver_References.txt"
BIB = ROOT / "paper" / "references.bib"

text = MANUSCRIPT.read_text(encoding="utf-8")
refs = REFERENCES.read_text(encoding="utf-8").strip()
start_marker = "## References (Vancouver style)\n\n"
end_marker = "---\n\n**Copyright:**"
if start_marker not in text or end_marker not in text:
    raise SystemExit("Manuscript reference section or copyright footer is missing.")
start = text.index(start_marker) + len(start_marker)
end = text.index(end_marker, start)
embedded = text[start:end].strip()
if embedded != refs:
    raise SystemExit("Embedded manuscript references do not exactly match Vancouver_References.txt.")

numbers = [int(n) for n in re.findall(r"\[(\d+)\]", text[:text.index(start_marker)])]
expected_numbers = list(range(1, 13))
if sorted(set(numbers)) != expected_numbers:
    raise SystemExit(f"Expected citation numbers 1–12; found {sorted(set(numbers))}.")
first_order = list(dict.fromkeys(numbers))
if first_order != expected_numbers:
    raise SystemExit(f"Vancouver first-citation order is {first_order}, expected {expected_numbers}.")

ref_lines = [line for line in refs.splitlines() if line.strip()]
parsed = {}
for line in ref_lines:
    match = re.match(r"^(\d+)\.\s+(.+)$", line)
    if not match:
        raise SystemExit(f"Malformed Vancouver reference line: {line}")
    parsed[int(match.group(1))] = match.group(2)
if list(parsed) != expected_numbers:
    raise SystemExit(f"Reference list must be numbered 1–12 in order; found {list(parsed)}.")

expected_source_fragments = {
    1: "Dirnböck",
    2: "Kuleshov",
    3: "Sobolev",
    4: "Lynch",
    5: "Rockafellar",
    6: "Huisman",
    7: "Cottle",
    8: "Stewart",
    9: "Hall",
    10: "Lee",
    11: "Kelly",
    12: "Hairer",
}
for number, fragment in expected_source_fragments.items():
    if fragment not in parsed[number]:
        raise SystemExit(f"Reference {number} should identify {fragment}; found {parsed[number]!r}.")

semantic_checks = [
    ("Kuleshov et al. report the same separation [2]", "published oloid rolling"),
    ("Huisman [6]", "homogeneous-solid inertia attribution"),
    ("linear complementarity problem [7]", "linear complementarity framework"),
    ("[8]; the present LCP", "related rigid-body frictional time-stepping work"),
    ("adjoint action X↦UXU† [9]", "SU(2) representation theory"),
    ("circle map [10]", "degree/winding theory"),
    ("descriptor [11]", "geometric-phase context"),
    ("integration is standard [12]", "ODE numerical integration"),
]
for needle, label in semantic_checks:
    if needle not in text:
        raise SystemExit(f"Missing expected semantic citation for {label}: {needle!r}.")

keys = re.findall(r"@\w+\s*\{([^,]+),", BIB.read_text(encoding="utf-8"))
expected_keys = [
    "DirnboeckStachel1997",
    "KuleshovEtAl2011Oloid",
    "SobolevEtAl2023Trajectoids",
    "LynchPark2017ModernRobotics",
    "Rockafellar1970ConvexAnalysis",
    "Huisman2026OloidInertia",
    "CottlePangStone1992LCP",
    "StewartTrinkle1996RigidImpact",
    "Hall2015LieGroups",
    "Lee2012SmoothManifolds",
    "KellyMurray1995GeometricPhase",
    "HairerNoersettWanner1993ODE",
]
if keys != expected_keys:
    raise SystemExit(f"BibTeX entry order/keys differ: {keys!r}")

print("Vancouver bibliography check passed: 22 in-text citations, references 1–12, embedded/list match, semantic map and 12 BibTeX keys.")
