# SABNAM — Results and Tables

**Frozen evidence snapshot:** `59a2e07c6b22a02a5d55f60936d33aa5e56b5143`  
**Freeze workflow:** [GitHub Actions run 47608596769](https://github.com/AssayFlux/Sabnam/actions/runs/47608596769)  
**Date:** 2026-12-06

## Table 1. CI and distribution checks

| Item | Result | Scope |
|---|---|---|
| Python 3.10 job | Pass | Frozen v0.1.0 workflow |
| Python 3.11 job | Pass | Frozen v0.1.0 workflow |
| Python 3.12 job | Pass | Tests, examples, benchmarks, figures, distributions |
| Python 3.13 job | Pass | Frozen v0.1.0 workflow |
| Test suite | 196 passed | Exact tested source snapshot; see test execution report |
| Worked examples | 14 passed | Configured standalone examples |
| Numerical campaign | Passed | Deterministic selected parameter families |
| SVG figures | Generated | Three manuscript figures |
| Source distribution and wheel | Built | Python 3.12 job |
| Twine metadata validation | Passed | Both built distributions |

## Table 2. Selected numerical findings

| Experiment | Observed result | Interpretation |
|---|---:|---|
| SU(2) round-trip, tested angular-velocity scales | Worst Frobenius reconstruction error about (1.5101\times10^{-15}) | Numerical inverse consistency for tested cases |
| Smooth compliant RK4 refinement, (N=32,64,128) | Diagnostic order about (4.0051) | One smooth always-active scenario only |
| Rotated SPD inertia, condition number (10^8) | Relative error about (4.6313\times10^{-2}) | Adverse conditioning result; do not omit |
| Diagonal SPD family | Zero observed relative error in aligned-axis checks | Finite diagonal family only |
| One-contact inelastic impact | Energy (0.5\to0) | Selected frictionless case |
| Three-candidate-contact impact, (e=0.2) | Complementarity residual about (6.66\times10^{-17}); energy (0.5\to0.02) | One impulse active; not a general three-active-contact validation |

## Interpretation and limitations

The SU(2) round-trip result validates numerical consistency of a standard reversible unitary action. It is not evidence of cryptographic one-wayness or hardness. The smooth RK4 diagnostic is not a global convergence theorem and does not cover nonsmooth contact activation or arbitrary stiffness/contact networks. The rotated SPD result records significant accuracy loss at high condition number and must remain visible. The three-candidate impact case has only one active impulse.

All values are numerical simulations or software diagnostics, not physical measurements. These selected cases do not establish general rigid Coulomb contact, universal SPD robustness, or independent replication.

## Revision provenance

The expanded manuscript and cryptographic-potential assessment were added on `Publication/Mathmatics-Foundation/v0.1.0-Revision` after the frozen v0.1.0 commit. Their results must not be attributed to the frozen tag. A new exact-head CI run is required for the revision branch.


## Current revision and provenance boundary — 2026-12-06

The publication branch currently contains a revised Vancouver manuscript and supporting documentation beyond the historical annotated `v0.1.0` tag. The previous exact-head CI run recorded for the pre-consistency branch head is [47614493508](https://github.com/AssayFlux/Sabnam/actions/runs/47614493508); it does not validate the consistency commit now being prepared. A fresh CI run on the resulting commit is required before deposit. Numerical values above remain historical results for their recorded tested configurations and must not be represented as newly recomputed by the consistency update. Physical tests are explicitly out of scope.
