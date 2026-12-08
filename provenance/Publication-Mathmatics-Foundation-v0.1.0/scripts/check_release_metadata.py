#!/usr/bin/env python3
"""Check that all SABNAM release metadata files carry one version."""
import json
import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
pyproject = (root / "pyproject.toml").read_text(encoding="utf-8")
match = re.search(r'^version\s*=\s*"([^"]+)"', pyproject, re.MULTILINE)
if not match:
    raise SystemExit("Could not find [project].version in pyproject.toml")
version = match.group(1)

init_text = (root / "src" / "sabnam" / "__init__.py").read_text(encoding="utf-8")
cff_text = (root / "CITATION.cff").read_text(encoding="utf-8")
init_match = re.search(r'^__version__\s*=\s*"([^"]+)"', init_text, re.MULTILINE)
cff_match = re.search(r'^version:\s*([^\s]+)', cff_text, re.MULTILINE)
zenodo = json.loads((root / ".zenodo.json").read_text(encoding="utf-8"))
paper = json.loads((root / "paper" / "zenodo-paper-metadata.json").read_text(encoding="utf-8"))

versions = {
    "pyproject.toml": version,
    "src/sabnam/__init__.py": init_match.group(1) if init_match else None,
    "CITATION.cff": cff_match.group(1) if cff_match else None,
    ".zenodo.json": zenodo.get("version"),
    "paper/zenodo-paper-metadata.json": paper.get("version"),
}
if any(value != version for value in versions.values()):
    raise SystemExit(f"Version metadata mismatch: {versions}")
print(f"SABNAM version metadata consistent: {versions}")
