# SABNAM — Computational Reproducibility Protocol

**Scope:** mathematical/computational only  
**Python:** 3.10+  
**Branch:** Alpha

## 1. Environment

Create an isolated environment and install the development extras:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

On Windows PowerShell, activate with `.venv\Scripts\Activate.ps1`.

## 2. Canonical commands

The complete standalone example runner is `python scripts/reproduce_examples.py`. The declared numerical cases and their intended metrics are listed in `benchmarks/benchmark_manifest.json`; the manifest contains no pre-filled or invented result values.


```bash
python -m pytest
python examples/oloid_3d_pose.py
python examples/segment_contact_twist.py
python examples/oloid_reduced_dynamics.py
python examples/oloid_solid_dynamics.py
python examples/compliant_contact_3d.py
python examples/adaptive_compliant_contact.py
python examples/rigid_simultaneous_impact.py
python examples/contact_axis_winding.py
python examples/extended_contact_axis_winding.py
python -m build
python -m twine check dist/*
```

Install Twine if needed: `python -m pip install twine`. These commands are the reproducibility protocol; execution and assessment are recorded separately against an exact commit.

## 3. Model configuration record

Every numerical experiment should record:
- source commit SHA and Python/platform versions;
- model identifier and equations/document revision;
- all dimensional parameters and units;
- initial state and integration interval;
- solver, tolerances, step limits and termination status;
- contact samples/planes or impact contacts;
- random seed, if any;
- output path and summary metrics.

Never compare results from different mass idealizations or contact laws as if they were the same model.

## 4. Required numerical reports

### Reduced dynamics
Report energy drift under step refinement and verify the exact mass model and parameter branch.

### Compliant contact
Report adaptive accepted/rejected steps, tolerance settings, minimum/maximum step, penetration, energy balance and a reference-solution error where available. Stiffness and regularization parameters are part of the model, not disposable numerical knobs.

### Impact LCP
Report pre/post normal speeds, impulses, complementarity residual, active-set indices, kinetic-energy change, rank/conditioning warnings and the deterministic active-set selection convention. Redundant contacts can yield nonunique impulses.

### Matrix transport
Report unitarity residual, inverse round-trip residual, trace/determinant/Frobenius invariants and orientation-path discretization where applicable. These checks validate the standard representation implementation, not a cryptographic property.

### Contact topology
Report loop closure error, minimum sampled axis norm, minimum angular separation/ambiguity, winding integer and whether the loop remains in the persistent segment-contact domain.

## 5. Evidence separation

- A theorem is supported by a proof and explicit hypotheses.
- A unit test establishes only the tested code property.
- A numerical benchmark establishes agreement for its specified cases and tolerances.
- An independent review requires an external reviewer and written report.
- A simulation is not a physical measurement.

## 6. Output discipline

Do not commit generated binary outputs unless the run configuration, script and provenance are included. Keep raw output immutable; derive plots/tables from scripts. A release snapshot must point to one exact source commit and one manuscript revision.
