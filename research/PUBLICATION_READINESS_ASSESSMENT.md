# SABNAM — Publication Readiness Assessment

**Assessment date:** 2026-12-06  
**Branch:** Alpha  
**Target software version:** 0.1.0  
**Assessment type:** internal computational and mathematical review  
**Decision:** candidate research-software release prepared; not a peer-reviewed original-theory publication

## 1. Completed evidence

- The package version, runtime version, README, citation metadata and Zenodo metadata are aligned to 0.1.0.
- The CI test suite has 196 tests, including the new benchmark-campaign smoke test.
- The exact-head CI matrix passed on Python 3.10, 3.11, 3.12 and 3.13 for commit 772da711cb531d07f88962d794380bfb4497400b (run 47605682878).
- The 14 worked examples pass in the CI matrix.
- Python 3.12 builds the 0.1.0 source distribution and wheel; Twine metadata checks pass.
- A deterministic benchmark harness covers SU(2) transport round trips, diagonal and rotated SPD inertia families, inertia scale covariance, compliant-contact step refinement, an analytic three-stiffness RK4 sweep, and one-/three-candidate-contact frictionless impact checks.
- The benchmark JSON and generated SVG figures are archived as a CI artifact.
- The mathematical proof audit has been expanded with equation-level checks and explicit theorem hypotheses.
- The literature/novelty audit has been expanded to compare the oloid claims with Kuleshov et al. (2011) and classify standard mathematical components.
- The manuscript and software note have been aligned to the research-software contribution and explicit limitations.

## 2. Numerical interpretation

The smooth active-contact RK4 refinement case and the exact-reference stiffness sweep (k=1e2,1e3,1e4) produced observed diagnostic orders close to four in their selected smooth regimes. This is evidence for that one smooth finite-site ODE trajectory, not a global convergence theorem. The diagonal and rotated inertia tests cover finite deterministic condition-number families; they do not establish robustness for arbitrary SPD tensors near loss of representability. The impact tests cover selected finite frictionless LCP cases; they do not validate general rigid Coulomb contact.

The full data and run provenance are recorded in research/NUMERICAL_ASSESSMENT_REPORT.md and the CI artifact. Failed initial benchmark attempts are preserved in workflow history; the final campaign uses a smooth always-active spring-contact scenario because the earlier contact-onset case was nonsmooth and did not provide a clean classical RK4 order estimate.

## 3. Mathematical and novelty decision

The internal audit finds the support-face classification, segment no-slip proposition and regularized finite-site ODE well-posedness result defensible under their stated assumptions. SU(2)/Pauli representation theory, spatial twists, winding degree, Lagrangian mechanics and standard ODE/LCP theory are established mathematics. Oloid rolling kinematics and the constant contact-segment length overlap prior literature.

No generally new theorem has been identified. The present contribution is a reproducible mathematical/computational reference implementation and a transparent synthesis of established and model-specific results. An original-theory novelty claim is not justified.

## 4. External review gate

No independent external specialist has reviewed the proofs or supplied a written novelty opinion. This cannot be completed by an internal assistant audit. A qualified reviewer must independently check the theorem proofs, compare exact equations against primary sources, and issue a written assessment. Until then, label the manuscript not peer reviewed and do not claim independent novelty clearance.

## 5. Version and tag integrity

The package metadata is set to 0.1.0. A historical Git tag v0.1.0 is documented as pointing to an earlier source snapshot that does not contain the current Alpha work. The existing tag must not be silently moved or overwritten. The present branch is a v0.1.0 release candidate, but creating a matching immutable tag/release requires an explicit decision about the historical tag collision. No GitHub Release, PyPI upload or Zenodo DOI is asserted.

## 6. Scope exclusions

Physical specimen characterization, material/friction measurements, traction calibration and experimental validation are explicitly out of scope and are not publication blockers.

No cryptographic primitive, hardness reduction, independent cryptanalysis or post-quantum security result is established.
