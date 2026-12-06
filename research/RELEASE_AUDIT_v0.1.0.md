# SABNAM v0.1.0 — Historical Release Audit (Superseded)

**Historical date:** 2026-12-05  
**Current status:** historical implementation audit; superseded for licensing, branch and release decisions by the 2026-12-06 release audit  
**Author:** Md Safarujjaman  
**Target branch:** Alpha  
**Purpose:** Reconcile mathematical documentation with the current reference implementation and prepare a reproducible Zenodo software archive.

## 1. Release identity

- Distribution: `sabnam`
- Import package: `sabnam`
- Version: `0.1.0`
- Python: `>=3.10`
- License: MIT
- Author: Md Safarujjaman
- Branch for release preparation: `Alpha`

The release version is a pre-alpha research-software version. A Zenodo DOI is not assigned until the archive is successfully deposited and published.

## 2. Implemented mathematical components

### 2.1 Complex scalar flow

The scalar reference equation is
[
\dot z=i\omega z,\qquad z(t)=z(0)e^{i\omega t},
\]
for real constant angular velocity `omega`. Its inverse is evolution for negative time. This is a standard complex rotation.

### 2.2 Matrix algebra

The package implements complex 2x2 matrix construction and validation, addition, scalar multiplication, multiplication, adjoint, trace, determinant, Frobenius norm, commutator, unitarity checks and Pauli decomposition/reconstruction:
[
X=aI_2+w_x\sigma_x+w_y\sigma_y+w_z\sigma_z.
]
The coordinate identities and Pauli commutator are documented in `research/MATHEMATICAL_FOUNDATION_IMPLEMENTATION.md`.

### 2.3 SU(2) transport

For a real rotation vector (r=\theta n),
[
U(r)=\cos(\theta/2)I_2-i\sin(\theta/2)n\cdot\sigma.
]
The package applies (X\mapsto UXU^\dagger) and its inverse. The constant-angular-velocity generator is
[
\dot X=-\frac{i}{2}[\omega_s\cdot\sigma,X].
]
This is standard unitary conjugation. Its trace, determinant, eigenvalues and Frobenius norm preservation are established consequences, not new SABNAM results.

### 2.4 Oloid support and contact kinematics

The body is modelled as the convex hull of two unit-radius circles in perpendicular planes, with centres separated by one unit along their common axis. The minimum support value for (q=(q_x,q_y,q_z)) is
[
h_B^-(q)=\min\left(
-\frac12q_y-\sqrt{q_x^2+q_y^2},
\frac12q_y-\sqrt{q_y^2+q_z^2}
\right).
]
For plane normal (n), pose ((R,p)), the signed gap is
[
g(R,p;n)=n\cdot p+h_B^-(R^Tn).
]
The implementation identifies active generating-circle minimizers, flags degeneracies, computes contact geometry and checks finite-generator no-slip compatibility. For each contact point (x_i=Rb_i+p),
[
v_s=-\omega_s\times x_i.
]
A common (v_s) exists for all listed points exactly when
[
\omega_s\times(x_i-x_j)=0
]
for every pair. The code evaluates the instantaneous pose derivative for a supplied angular velocity.

This is not a complete 3D contact-mode dynamics model. Alpha now has reduced one-coordinate gravity-driven models for both the two-thin-lamina assembly and homogeneous solid convex hull (the latter's inertia is reproduced from Huisman 2026), instantaneous two-contact reaction/friction diagnostics, and quaternion/COM pose reconstruction along the fixed two-contact branch. It does not solve hybrid contact transitions, impacts or a full contact-complementarity problem. Full contact-set parameterization in all degenerate cases remains incomplete.

## 3. What has been verified

The repository includes automated tests for:
- scalar complex rotation, inverse recovery and magnitude preservation;
- matrix construction, Pauli decomposition/reconstruction and commutator identity;
- SU(2) unitarity/determinant and conjugation inverse;
- preservation of standard matrix invariants under transport;
- constant-angular-velocity forward/backward transport;
- oloid support values, homogeneity and degenerate directions;
- support-plane gap and contact generator handling;
- no-slip residual and finite-contact compatibility;
- instantaneous kinematics and invalid input rejection.

The previous implementation pull request's CI completed successfully for Python 3.10–3.13. A new final-commit workflow result must be checked after these release-documentation changes; historical CI success is not a substitute for that run.

## 4. Mathematical classification

| Component | Classification | Novelty claim |
|---|---|---|
| (SE(3)) pose and product state space | Standard geometry; modelling choice | None |
| (M_2(\mathbb C)), Pauli basis | Standard algebra | None |
| (SU(2)\to SO(3)) and conjugation | Standard representation theory | None |
| Commutator transport and spectral invariants | Standard unitary/ispectral flow | None |
| Oloid convex-hull support calculation | Analytic reference derivation for the chosen body coordinates | No prior-art clearance claimed |
| No-slip point velocity | Standard rigid-body kinematics | None |
| Combined SABNAM research programme and implementation | Author's organized research/software contribution | Does not establish a new mathematical theory |

## 5. Open research tasks

1. Reproduce primary-source oloid contact geometry and published rolling equations, with exact frame and sign conventions.
2. Fully characterize the contact set, including transitions and degenerate support faces.
3. Formulate a mechanically closed model with forces, mass properties, gravity and constraint reactions.
4. Prove existence/uniqueness conditions and compare numerical integration against analytical or published results.
5. Investigate whether contact geometry induces a nontrivial internal-state law not reducible to established mechanics, representation theory, connections or Lax flows.
6. State and prove a genuinely new theorem or record counterexamples; seek independent review.
7. Keep any future cryptographic exploration separate and require a formal computational problem, security reduction and independent cryptanalysis.

## 6. Zenodo status

The repository-root `.zenodo.json` and `CITATION.cff` provide metadata for a software archive. The account owner must connect the GitHub repository to Zenodo, publish a GitHub Release from the correct source commit, review the imported metadata, and publish the Zenodo record. A DOI cannot be generated or asserted from repository metadata alone.

See `docs/ZENODO_RELEASE_CHECKLIST.md`.

## 7. Release conclusion

Version 0.1.0 is a coherent, testable reference-software snapshot when the final Alpha CI and package-build checks pass. It is suitable for archival as **pre-alpha research software**, provided the archive clearly states its limitations. It is not a completed mathematical discovery, full oloid simulator, or security product.


## 8. Contact-closure supplement

The current Alpha source includes `src/sabnam/rolling.py`, which classifies point and segment support faces and evaluates their exact instantaneous ideal no-slip compatibility. The segment compatibility theorem and constant √3 contact-segment length are proved in `research/MATHEMATICAL_FOUNDATION_CONTACT_CLOSURE.md` and tested in `tests/test_rolling_constraints.py`. The constant length is known from Kuleshov et al. (2011), not claimed as new. The support analysis also proves that a full generating circle cannot be the active contact face for a nonzero plane-normal direction in this oloid model. This expands the kinematic and reduced-mechanics reference layers. Alpha now also has two reduced Lagrangian mass models, instantaneous two-contact reaction/friction diagnostics and reconstructed 3D pose integration. It still does not contain a hybrid 3D contact solver or establish mathematical novelty. The historical v0.1.0 Git tag was previously found to point to an older commit, so this additional implementation must not be represented as part of that tag until a new release snapshot is prepared.


## 9. Published-kinematics reproduction on Alpha

The current Alpha branch additionally exposes:
- the published relation \(\cos\psi=-\cos\theta/(1+\cos\theta)\) and the two body-frame contact-point coordinates;
- the published fixed-plane contact trajectories \((x_A(\theta),y_A(\theta))\) and \((x_B(\theta),y_B(\theta))\);
- tests for the open parameter domain, radius scaling and constant contact-point separation \(R\sqrt3\).

These formulas reproduce Kuleshov, Hubbard, Peterson and Gede (2011), especially pp. 829–834. Their paper explicitly states the angular velocity is collinear with the two-point contact segment and derives the contact-point paths. The SABNAM implementation is a reproduction/benchmark, not a novelty claim. Source: https://doi.org/10.20537/nd1104006.

The new source files remain on the current Alpha branch and are not included in the historical `v0.1.0` tag inspected earlier. Do not deposit the historical tag as though it contains these additions.


## 10. Contact-reduced theory extension on Alpha

The current Alpha branch now includes:
- a formal contact-reduced geometric–algebraic theory;
- a proof of the one-dimensional segment-contact twist condition and its tangent/normal decomposition;
- an endpoint-factorization result for standard SU(2) conjugation;
- a closed planar contact-axis winding definition and proof of integer/homotopy invariance;
- a sampled winding estimator, automated tests, runnable examples and Mermaid architecture diagrams.

The winding number is the standard degree of a circle map. Its application to the oloid contact axis is a project-specific descriptor, not a new topological invariant. The published Kuleshov horizontal-plane contact-axis branch is now proved to have zero winding for every closed path within its image, by the positivity bound D_y >= 7R√3/9. Reachability across point-contact transitions, other support surfaces and non-ideal rolling remains unproved. The new material is on Alpha and not in the historical v0.1.0 tag. Commit 7e8681938a4348d03e03ef8f672a3eb0e396d639 passed 78 tests on Python 3.10–3.13, all three worked examples, and Python 3.12 distribution build/Twine validation.


## 11. Alpha validation update — 5 December 2026

The Alpha source now includes published contact-curve reproduction tests, both-contact support-plane/no-slip checks for the reconstructed 3D pose, pose integration refinement, and an independent dense-grid check of the scalar contact self-stress friction minimizer. A physical-validation protocol and explicit evidence/exit-gate register have also been added.

The latest completed full CI run for the mechanics code, commit d0e3e3a02ad19429232b4431ec9b374a4fd6a520, passed 109 tests on Python 3.10–3.13, ran all worked examples, built distributions on Python 3.12 and passed Twine validation. Later changes are documentation-only; the current Alpha head's own workflow must pass before any release snapshot is considered.

This evidence supports software consistency and published-geometry reproduction. It does not complete the hybrid unilateral contact/impact solver, full-cycle ENOC waveform comparison, independent experimental validation, mathematical novelty review or cryptographic security gates. The historical v0.1.0 tag remains an older source snapshot and must not be represented as containing the current Alpha work.



## 8. v0.1.0 candidate verification addendum — 2026-12-06

**Tested implementation commit:** 2d5aa8e9aeff97b7029b3c1ad28696c41fa9db23  
**CI run:** 47605894403  
**CI result:** all four Python jobs passed.

- Python 3.12: 196 tests passed.
- All 14 standalone examples passed.
- Deterministic numerical benchmark campaign executed.
- Three SVG figures and figure manifest generated from the benchmark result.
- Source distribution and wheel built as sabnam-0.1.0.tar.gz and sabnam-0.1.0-py3-none-any.whl.
- Twine checks passed for both distributions.
- CI artifact: sabnam-v0.1.0-research-artifacts (artifact ID 15969017279).

The benchmark results are documented in research/NUMERICAL_ASSESSMENT_REPORT.md. In particular, the smooth finite-site contact refinement case gives an observed diagnostic order of approximately 4.005, while the rotated SPD inertia family shows a relative error of approximately 4.63% at condition number 1e8. The latter is a numerical limitation that must remain visible in release notes.

## 9. Final release blockers and integrity

1. The historical Git tag v0.1.0 points to an earlier source snapshot. Do not overwrite or force-move it silently. The current Alpha candidate is versioned 0.1.0 in package metadata, but a matching immutable tag/release requires an explicit resolution of that tag collision.
2. The exact final documentation snapshot must pass CI after all report/manuscript updates.
3. Independent mathematical proof review and novelty assessment have not been obtained. The internal proof audit does not replace them.
4. The release should be described as research software, not a newly established mathematical discipline or original-theory result.
5. No PyPI publication, GitHub Release or Zenodo DOI has been created.

Physical specimen validation remains explicitly out of scope. Cryptographic hardness and post-quantum security are not established.


## 10. Analytic stiffness sweep addendum

The benchmark harness now includes an exact active linear-spring reference sweep for stiffness k=1e2, 1e3 and 1e4, using RK4 with N=8,16,32 at fixed dimensionless phase. The final research artifact is 15969495972 and the distribution artifact is 15968918133. All three cases produced dimensionless errors approximately 4.0684e-8, 2.5430e-9 and 1.5894e-10, with observed orders approximately 3.9998 and 4.0000. The duration scales with inverse natural frequency, so these matching dimensionless results are expected. This is a smooth one-site reference test, not a general stiff-contact stability claim. Full results are in research/NUMERICAL_ASSESSMENT_REPORT.md.


## Supersession notice — 2026-12-06

This document preserves the historical findings from the 2026-12-05 audit. Its provisional MIT-license entry and any earlier Alpha release recommendation are obsolete. The final project-wide rights policy is Copyright © 2026 Md Safarujjaman. All rights reserved, as stated in the current root `LICENSE` and `RIGHTS_AND_REUSE.md`. The only maintained branches are `Alpha` (development) and `Publication/Mathmatics-Foundation/v0.1.0` (release source). The existing tags are to be removed by the owner before the new release; create `v0.1.0` only after exact-head CI on the publication branch. No DOI is preassigned; Zenodo mints one for the exact deposit. Physical-object testing remains explicitly out of scope.
