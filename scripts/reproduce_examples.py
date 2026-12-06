#!/usr/bin/env python3
"""Run every documented standalone SABNAM example in a clean subprocess.

Run from a source checkout after installing the package with:
    python -m pip install -e ".[dev]"
    python scripts/reproduce_examples.py

This script records command-level success/failure only. It does not certify
mathematical novelty, external validity, or physical specimen behaviour.
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXAMPLES = (
    "adaptive_compliant_contact.py",
    "compliant_contact_3d.py",
    "contact_axis_winding.py",
    "extended_contact_axis_winding.py",
    "extended_contact_branch.py",
    "oloid_3d_pose.py",
    "oloid_contact_reactions.py",
    "oloid_reduced_dynamics.py",
    "oloid_solid_dynamics.py",
    "published_contact_axis.py",
    "published_kinematics_validation.py",
    "rigid_body_dynamics.py",
    "rigid_simultaneous_impact.py",
    "segment_contact_twist.py",
)


def main() -> int:
    missing = [name for name in EXAMPLES if not (ROOT / "examples" / name).is_file()]
    if missing:
        print("Missing documented examples:", ", ".join(missing), file=sys.stderr)
        return 2

    failures: list[str] = []
    for name in EXAMPLES:
        command = [sys.executable, str(ROOT / "examples" / name)]
        print(f"\n=== {name} ===", flush=True)
        result = subprocess.run(command, cwd=ROOT, check=False)
        if result.returncode:
            failures.append(f"{name}: exit {result.returncode}")

    if failures:
        print("\nExample failures:", file=sys.stderr)
        for failure in failures:
            print(f"  - {failure}", file=sys.stderr)
        return 1
    print(f"\nAll {len(EXAMPLES)} example processes exited successfully.")
    print("This is execution evidence only; inspect numerical outputs separately.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
