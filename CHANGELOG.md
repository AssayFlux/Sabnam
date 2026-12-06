# Changelog

All notable changes to SABNAM are recorded here. This project uses research-software versioning; a version label does not imply mathematical novelty or physical validation.

## 0.1.0 — release candidate (2026-12-06)

### Added
- Analytic oloid convex-support geometry and point/segment support-face classification.
- Spatial-twist point and segment no-slip compatibility.
- Standard complex 2×2 matrix and Pauli algebra utilities.
- SU(2)/SO(3) lifts and reversible unitary-conjugation transport.
- Separate thin-lamina and homogeneous-solid reduced mechanics.
- Supplied-wrench Newton–Euler baseline.
- Regularized finite-site compliant-contact ODE with adaptive integration.
- Finite-contact frictionless instantaneous Newton-restitution LCP.
- Deterministic benchmark campaign for transport, inertia conditioning/scale covariance, analytic three-stiffness compliant ODE refinement and impact checks.
- Automated SVG figure generation and machine-readable benchmark artifact in CI.
- Mathematical proof audit, literature/novelty audit, reproducibility reports and publication-readiness documentation.

### Verified candidate snapshot
- GitHub Actions run 47604057636, source commit b44fa332cb845136e91bb081ca255430361e4256.
- Python 3.10–3.13 CI matrix passed.
- 196 tests and 14 worked examples passed.
- Python 3.12 source distribution and wheel built and passed Twine checks.
- Benchmark JSON and three SVG figures archived in CI artifact sabnam-v0.1.0-research-artifacts.

### Known limitations
- The benchmark campaign covers selected deterministic configurations, not exhaustive parameter domains.
- Rotated SPD inertia conditioning shows material accuracy loss at condition number 1e8.
- The compliant-contact theorem applies only to the specified regularized finite-site ODE.
- The impact solver is finite-contact and frictionless, not a general rigid Coulomb hybrid solver.
- No generally new theorem or independent novelty clearance is established.
- No cryptographic primitive, hardness reduction or post-quantum security is claimed.
- Physical specimen validation is explicitly out of scope.

### Release status
This changelog records the historical development candidate. Current release procedure (2026-12-06): Alpha is development only; the canonical Zenodo source is Publication/Mathmatics-Foundation/v0.1.0. The owner will delete all existing tags locally/remotely, then create a fresh v0.1.0 tag on the exact publication commit after its final CI passes. The release-tag workflow only tests/builds distributions; it does not publish to PyPI. Zenodo deposit remains an owner action. Independent proof and novelty review remain external scholarly processes.
