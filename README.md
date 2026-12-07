> **SABNAM — Cryptographic Capabilities Research Snapshot v0.1.1**
>
> **Research status: exploratory mathematical and cryptanalytic work only. No cryptographic primitive or post-quantum security claim is established. Stage 1 is complete as an internal NO-GO after correcting the finite-endpoint orientation and rerunning attacks.**
>
> This branch is an independently organized research snapshot. It does not modify or merge Alpha or the canonical Mathematics Foundation publication branch.
>
> **Branch:** Publication/Cryptographic-Capabilities/v0.1.1 · **Repository:** AssayFlux/Sabnam · **Research record:** former Stages 1–5 are documented; corrected endpoint and attack campaign validated · **Remaining plan:** three stages · **Cryptographic decision:** no primitive claim.

<div align="center">

# SABNAM

### Spatial Algebra and Bidirectional Nonlinear Analytical Mechanics

A mathematical and computational research framework for oloid geometry, rigid-body contact, nonlinear mechanics, matrix transport and mechanics-derived path research.

![SABNAM project identity animation](Assets/Sabnam.gif)

**Author:** Md Safarujjaman · **ORCID:** [0009-0003-0132-332X](https://orcid.org/0009-0003-0132-332X)

[Repository](https://github.com/AssayFlux/Sabnam) · [Cryptographic research branch](https://github.com/AssayFlux/Sabnam/tree/Publication/Cryptographic-Capabilities/v0.1.1) · [Branch guide](docs/CRYPTOGRAPHIC_CAPABILITIES_BRANCH_GUIDE.md)

</div>

---

## 1. Current decision at a glance

**This repository branch is not a cryptosystem.** It does not currently provide a secure encryption scheme, key-encapsulation mechanism (KEM), digital signature, one-way function, or post-quantum primitive.

| Research area | Current assessment |
|---|---|
| Oloid geometry and rigid-body kinematics | Mathematical definitions, derivations and implementations exist |
| Smooth point-contact rolling connection | Local chart model and path-dependent holonomy are documented |
| Global point/segment kinematic path model | **Stage 2 passed:** support modes, tie transitions, continuity, conditional well-posedness and frame covariance specified and regression-tested; force-driven Coulomb dynamics remain out of scope |
| Hybrid point/segment path family | Exact tie-curve orbit and translation, local grazing switches, a Z2 spinor path-class collision and continuous SU(2) lifting across switches established; no cryptographic hardness |
| Gauge reduction / Stage 3 information audit | Local mathematical factorization and rank bound remain documented; corrected finite-endpoint equivalence and attack revalidation are complete |
| SU(2) matrix transport | Conjugation is reversible when the propagator is known |
| Corrected finite rolling-path candidate | Equivalent-preimage attacks still succeed on tested families; no hardness claim |
| Parameterized finite problem | Corrected endpoint validated; no mechanics-derived asymptotic hardness basis established |
| Parameterized hard problem | Not established |
| Classical cryptographic security | Not established |
| Quantum / post-quantum security | Not established |
| Cryptographic primitive | **NO-GO** |

The present mathematical formula is being preserved. This research phase does not replace it with an invented formula or add an unjustified coupling merely to avoid known attacks.

## 2. Read this first

These documents are the current navigation and decision authorities for this branch.

| Order | Document | What it answers |
|---:|---|---|
| 1 | [Stage 1 mathematical opportunity audit](research/STAGE_1_MATHEMATICAL_OPPORTUNITY_AUDIT.md) | Complete internal NO-GO after corrected endpoint and attack revalidation |
| 1A | [Orientation endpoint correction and revalidation](research/ORIENTATION_ENDPOINT_CORRECTION_AND_REVALIDATION.md) | Exact SO(3) correction, CI and corrected attack results |
| 2 | [Three-stage remaining plan](research/THREE_STAGE_REMAINING_PLAN.md) | Current work order, continued positive research and conditional publication tracks |
| 3 | [Mathematical assumptions and security claims](research/CRYPTOGRAPHIC_ASSUMPTIONS_AND_SECURITY_CLAIMS.md) | Controlling assumptions, known weaknesses and prohibited claims |
| 4 | [Security gate status](research/SECURITY_GATE_STATUS.md) | Stage 1 complete internal NO-GO, Stage 2 blocked, Stage 3 on hold |
| 5 | [Cryptographic research master plan](research/CRYPTOGRAPHIC_RESEARCH_MASTERPLAN.md) | Current research decision and completed-foundation summary |
| 6 | [Stage 5 adversarial cryptanalysis](research/STAGE_5_ADVERSARIAL_CRYPTANALYSIS.md) | Consolidated attacks, quantum-query boundary, untested methods and negative assessment |
| 7 | [Cryptographic documentation map](research/CRYPTOGRAPHIC_DOCUMENTATION_MAP.md) | Derivations, implementation, attacks, tests, figures and provenance |
| 8 | [Cryptographic capabilities index](research/CRYPTOGRAPHIC_CAPABILITIES_INDEX.md) | Claim-to-evidence index for the research programme |
| 9 | [Stage 4 parameterized finite-problem feasibility](research/STAGE_4_PARAMETERIZED_PROBLEM_FEASIBILITY.md) | Finite inversion relation, scaling requirements and fixed-alphabet DP bound |
| 10 | [Stage 3 information surviving gauge reduction](research/STAGE_3_INFORMATION_SURVIVING_GAUGE_REDUCTION.md) | Endpoint information map, equivalence, rank and public leakage |
| 11 | [Stage 2 global contact and admissible path model](research/STAGE_2_GLOBAL_CONTACT_PATH_MODEL.md) | Point/segment modes, transitions, no-slip rules and covariance |
| 12 | [Independent rolling-connection verification](research/INDEPENDENT_ROLLING_CONNECTION_VERIFICATION_2026-12-07.md) | Independent support-branch, gauge, curvature and holonomy derivation |
| 13 | [Rolling-connection equation audit](research/ROLLING_CONNECTION_EQUATION_AUDIT_2026-12-07.md) | Equation scope, sign conventions and review boundary |
| 14 | [Branch guide](docs/CRYPTOGRAPHIC_CAPABILITIES_BRANCH_GUIDE.md) | Branch boundaries and source snapshots |
| 15 | [Source-branch reconciliation](research/SOURCE_BRANCH_RECONCILIATION.md) | Consolidation and provenance record |
| 16 | [Hybrid segment translational holonomy audit](research/HYBRID_SEGMENT_TRANSLATION_HOLONOMY_AUDIT.md) | Exact elliptic orbit period, phase/frame dependence, radius scaling and endpoint reduction |

**Authority rule:** use the assumptions/security-claims document for claim wording, the security-gate document for the current decision, and the three-stage plan for work order. Older dated reports remain historical evidence; they are not silently rewritten as current results.

## 3. Research architecture and visual overview

The diagrams below are the authored SVG assets stored in this branch and are embedded directly in this README.

### 3.1 Research architecture and security gates

![SABNAM cryptographic research architecture](docs/figures/cryptography/01_research_architecture.svg)

### 3.2 Rolling holonomy and path dependence

![Rolling holonomy and path dependence under the local point-contact model](docs/figures/cryptography/02_rolling_holonomy_path_dependence.svg)

### 3.3 Finite endpoint collision census

> The collision census was rerun against the corrected SO(3) endpoint; see [the revalidation report](research/ORIENTATION_ENDPOINT_CORRECTION_AND_REVALIDATION.md) for exact counts.


![Finite endpoint collision census for the tested six-control alphabet](docs/figures/cryptography/03_finite_endpoint_collision_census.svg)

The collision census is a bounded experiment, not an asymptotic theorem. For the documented six-control mixed-axis setting, lengths one through four contain 6, 36, 216 and 1,296 candidate words and 6, 22, 46 and 70 distinct encoded endpoints, respectively. At length four, the maximum observed endpoint multiplicity is 56. See the attack reports and reproducibility records before generalizing these observations.

### 3.4 Oloid geometry and rolling visualizations

![Oloid isometric rendering](docs/figures/oloid/rendered/oloid_isometric.png)

![Oloid alternate rendering](docs/figures/oloid/rendered/oloid_alternate_view.png)

![Oloid rolling visualization](docs/figures/oloid/oloid_rolling.gif)

The oloid images and animation illustrate the geometric model and supplied rendering algorithm. The rolling GIF has not been validated as an exact no-slip trajectory; it is a visualization, not mechanical proof. See the [visualization assets and validation notes](docs/figures/oloid/03_visualization_pipeline.svg) and the [figure asset guide](docs/figures/cryptography/README.md).

### 3.5 Hybrid segment-contact orbit and translational holonomy

The point/segment support tie also carries a closed segment-contact orbit. Its normalized period is exactly
\[
P=2\sqrt2\,K(-1/8),
\]
where \(K(m)\) is the complete elliptic integral of the first kind in the parameter convention. The full translation is the exact weighted development integral
\[
\Delta p_\parallel=\oint h(q)R(q)\,dq.
\]
The integral is invariant under a cyclic change of starting phase along the same horizontal lift; an independent world-yaw choice rotates the vector. For geometrically similar oloids, the one-cycle displacement scales linearly with radius, reverses sign with traversal direction, and adds linearly over repeated circuits.

The one-cycle displacement now has the exact closed form \(\|\Delta p_\parallel\|=8\pi\sqrt3/9=8\pi/(3\sqrt3)\). For the reference initialization, its exact vector is \((40\pi/27,-8\pi\sqrt2/27,0)\), matching independent full-pose integration. This translation is part of the full SE(3) endpoint, not an additional independent path-history coordinate. See the [hybrid translational holonomy audit](research/HYBRID_SEGMENT_TRANSLATION_HOLONOMY_AUDIT.md), [orbit benchmark](benchmarks/hybrid_segment_orbit_holonomy.py) and [regression tests](tests/test_hybrid_segment_translation.py). This is a positive geometric result, not a cryptographic primitive.


### 3.6 Exact point/segment switching geometry

On the support tie set, the exact identity \(\nabla_q\Delta=-d\) gives
\[
\dot\Delta=w\cdot(q\times d),\qquad w=R^T\omega_s.
\]
Thus a segment-compatible twist \(w=\kappa d\) is tangent to the tie curve. A transversal point-side velocity cannot be continued into segment mode with a globally \(C^1\) pose; smooth-velocity grazing switches are locally possible through a second-order departure. Pose remains continuous and the mode is always recomputed from the support discriminator. See the [switching audit](research/HYBRID_POINT_SEGMENT_SWITCHING_AUDIT.md), [global Stage 2 model](research/STAGE_2_GLOBAL_CONTACT_PATH_MODEL.md), and regression tests in tests/test_hybrid_segment_stratum.py. This is local kinematic transition geometry, not arbitrary switching reachability or a cryptographic result.

### 3.7 Hybrid spinor path-class collision

A strict point-contact mode admits a closed \(2\pi\) rotation about the support-plane normal: its full \(SE(3)\) pose returns exactly, while the fundamental \(SU(2)\) lift changes sign. By adjoining this loop to a local grazing excursion from the segment tie set, two hybrid paths can have identical complete \(SE(3)\) endpoints but opposite spinor-lift signs. The contact-pose set is homeomorphic to \(SO(3)\times\mathbb R^2\), so its fundamental group is exactly \(\mathbb Z_2\); both classes have admissible hybrid no-slip representatives. This is the nontrivial \(\mathbb Z_2=\pi_1(SO(3))\) path class. The existing matrix-conjugation transport cannot observe it because \(U\) and \(-U\) act identically by conjugation. It is a positive path-topology result, not a cryptographic hardness result. See the [spinor path-class audit](research/HYBRID_SPINOR_PATH_CLASS_AUDIT.md) and [point-loop regression](tests/test_hybrid_segment_stratum.py).

### 3.8 Continuous spinor lifting across hybrid switches

Every continuous orientation path \(R(t)\in SO(3)\) has a unique continuous fundamental \(SU(2)\) lift after its initial lift is fixed. A point/segment switch therefore causes no spinor reset: the lift remains continuous even when angular velocity has a corner. Existing chronological left-composition is consistent with the spatial-angular-velocity convention. For unrestricted continuous paths in the fixed-plane contact-pose manifold, the complete pose endpoints plus the spinor sheet classify the two ordinary homotopy classes; no third ordinary topological path bit exists. The adjoint observable factors through \(SU(2)/\{\pm I\}\cong SO(3)\), so it necessarily erases the central sign. The earlier statement that constrained no-slip homotopy might be finer is superseded by §3.11: the specific winding-1 versus winding-3 comparison is now proved under the documented piecewise-C1 transversal-switch convention; this does not classify arbitrary paths with positive-duration segment intervals. See the [continuous-lift audit](research/HYBRID_CONTINUOUS_SPINOR_LIFT_AUDIT.md) and [constructive classification](research/FULL_HYBRID_CONSTRAINED_HOMOTOPY_CLASSIFICATION.md). This is standard covering-space structure, not cryptographic hardness.\n\n### 3.9 Restricted hybrid homotopy: integer winding versus spinor parity

A new exact audit distinguishes ordinary contact-pose homotopy from homotopy constrained to a strict point-contact mode. In the strict \(C_1\) point-mode orientation domain, the base support-direction region is an open disk and its \(SO(2)\) fibre gives \(\pi_1\cong\mathbb Z\). One and three full fibre turns are no-slip closed pose loops with identical complete \(SE(3)\) endpoints and identical SU(2) endpoint \(-I\), but distinct integer winding. This integer is proved only while the homotopy remains in that strict point mode. It does not survive the explicit full-hybrid tie-crossing homotopy between winding 1 and 3: see §3.11. This is a pairwise result, not a classification of every path containing positive-duration segment intervals. See the [restricted hybrid homotopy audit](research/RESTRICTED_HYBRID_HOMOTOPY_AUDIT.md), the [full-hybrid classification](research/FULL_HYBRID_CONSTRAINED_HOMOTOPY_CLASSIFICATION.md), and regressions in tests/test_hybrid_segment_stratum.py and tests/test_hybrid_homotopy_translation_correction.py. No cryptographic hardness is established.

## 4. Mathematical foundation

SABNAM represents the oloid as the convex hull of two congruent circles in perpendicular planes. A rigid-body pose is T = (R,p) in SE(3), with orientation R in SO(3) and translation p in R³.

For a fixed body point b, its world position is x = Rb + p. Under the spatial angular-velocity convention omega_s = (dot R Rᵀ) vee, ideal point no-slip gives:

\[
\dot p = -\omega_s \times Rb.
\]

This is a kinematic constraint for a prescribed orientation path. It is not, by itself, a force law, a global hybrid contact model or a unique trajectory-selection principle.

### 4.1 Local rolling connection

The current mechanics-derived rolling connection is defined on a documented smooth point-contact chart, using the Euler convention:

\[
R(a,b,c)=R_z(c)R_y(b)R_x(a).
\]

The local one-form is recorded as:

\[
\mathcal A=A_a\,da+A_b\,db+A_c\,dc.
\]

The reported local curvature is:

\[
F_{ab}=F_{bc}=0,\qquad
F_{ac}=
\begin{pmatrix}
-\cos c\\
-\sin c
\end{pmatrix}.
\]

The documented gauge representation is:

\[
\mathcal A=d\Phi+
\begin{pmatrix}
\sin c\\
-\cos c
\end{pmatrix} da.
\]

These statements are restricted to their stated chart, support-point branch, sign convention and assumptions. They show local path dependence; they do not prove cryptographic hardness. The independent derivation is now recorded in [the local equation verification report](research/INDEPENDENT_ROLLING_CONNECTION_VERIFICATION_2026-12-07.md). It confirms the support branch, three coefficients, gauge potential, curvature sign, closed-loop displacement and coordinate-edge integrals for the declared local chart. Its independent regression oracle passed all 271 tests and worked examples on Python 3.10–3.13 in [CI run 47773865782](https://github.com/AssayFlux/Sabnam/actions/runs/47773865782). External expert review remains open.

### 4.2 Internal matrix transport

The implemented SU(2) conjugation operation is:

\[
X_1=UX_0U^\dagger.
\]

If U is known, the inverse is immediate:

\[
X_0=U^\dagger X_1U.
\]

Therefore this operation alone is not a one-way transformation under a known-propagator model. Geometry and no-slip constraints do not uniquely select an additional nonzero SU(2) connection. No arbitrary coupling is assumed.

### 4.3 Full mathematical reference

For definitions, support functions, contact constraints, mechanics models, algebra, transport, topology and detailed conventions, use the [complete mathematical reference](research/SABNAM_COMPLETE_MATHEMATICAL_REFERENCE.md). Supporting documents are indexed in the [documentation map](research/CRYPTOGRAPHIC_DOCUMENTATION_MAP.md).

## 5. Finite candidate and cryptanalysis

The finite rolling-path experiment is a bounded computational encoding, not exact real arithmetic and not a cryptographic primitive. Its implementation uses finite control words, bounded rational half-angle parameters, a finite arctangent approximation, fixed-point rounding and a fixed-size serialized output. The exact active bounds and semantics are recorded in the implementation and [security assumptions document](research/CRYPTOGRAPHIC_ASSUMPTIONS_AND_SECURITY_CLAIMS.md).

### 5.1 What the attacks show

The current branch records several reconstruction results:

- The six-control exhaustive census finds many-to-one endpoint collisions at the tested lengths.
- Gauge-based reconstruction reports same-length witnesses for all 70 distinct length-four endpoints and 88/88 reported deterministic targets through length eight.
- Generic fixed-alphabet dynamic programming reports verified reconstructions for documented 12-control and 18-control examples.
- SU(2) conjugation is reversible whenever its propagator is known.

The consolidated Stage 5 adversarial assessment is [here](research/STAGE_5_ADVERSARIAL_CRYPTANALYSIS.md). It distinguishes demonstrated full-map attacks from separate quaternion-only MITM code, unimplemented lattice/SAT/SMT methods and the generic Grover query baseline. These results defeat preimage-resistance claims for the tested finite candidates. They do not prove that every possible future construction based on the SABNAM mechanics is insecure. A future construction would need a new, explicit parameterized problem and a fresh threat model; it must not inherit security claims from geometric path dependence.

### 5.2 Attack reports — preserve and read in order

1. [Step 1 — Attack campaign](research/STEP_1_ATTACK_CAMPAIGN_REPORT.md)
2. [Step 2 — State-aware reconstruction](research/STEP_2_STATE_AWARE_ATTACK.md)
3. [Step 3 — Dynamic-programming scaling](research/STEP_3_DP_SCALING.md)
4. [Step 4 — Flat-direction reduction](research/STEP_4_FLAT_DIRECTION_REDUCTION.md)
5. [Step 5 — Gauge reduction](research/STEP_5_GAUGE_REDUCTION.md)
6. [Step 6 — Gauge-signature reconstruction](research/STEP_6_GAUGE_SIGNATURE_RECONSTRUCTION.md)
7. [Step 7 — Reconstruction scaling](research/STEP_7_RECONSTRUCTION_SCALING.md)
8. [Step 8 — Generic fixed-alphabet DP attack](research/STEP_8_GENERIC_DP_PREIMAGE_ATTACK.md)

**Stage 5 synthesis:** [Adversarial cryptanalysis report](research/STAGE_5_ADVERSARIAL_CRYPTANALYSIS.md). Stage 5 is complete as a negative assessment; its security exit gate is not passed. Stage 1 is complete internally with no candidate promoted, so Stage 2 remains blocked.

Also consult the [finite endpoint attack report](research/FINITE_ENDPOINT_ATTACK_REPORT_ALPHA.md), [attack baselines](research/CRYPTOGRAPHY_ATTACK_BASELINES_ALPHA.md) and [finite rolling-path encoding specification](research/FINITE_ROLLING_PATH_ENCODING_ALPHA.md).

## 6. Security claims and threat-model boundary

| Proposed claim | Current status | Safe interpretation |
|---|---|---|
| Nonzero local curvature | Supported under the documented local model | Local geometric path dependence |
| Gauge decomposition | Documented for the stated chart | An analytical reduction that must be considered in attacks |
| One-way function / preimage resistance | Not established; tested candidates are attacked | Do not claim one-wayness |
| Collision resistance | Not established; collisions are observed | Do not claim collision resistance |
| SU(2) irreversibility | False when U is known | State the inverse explicitly |
| Quantum resistance / post-quantum security | Not established | Do not use quantum-safe or PQC claims |
| Cryptographic primitive | Not established | Research programme only |
| Mathematical novelty / priority | Requires independent literature review | Do not assert priority as established fact |

Before any future candidate can be assessed, it must define a public interface, secret witness, sampling distribution, exact equivalence relation, adversary capabilities, security parameter, scaling family, success probability, time/memory/query costs, leakage model, failure behaviour and candidate-specific classical and quantum attack models.

A larger alphabet, longer word, larger state space, numerical instability or expensive simulation is not itself a hardness assumption.

## 7. Remaining work — three stages only

The current three-stage plan is governed by the [remaining plan](research/THREE_STAGE_REMAINING_PLAN.md). Stage 1 remains an internal NO-GO for the existing finite point-contact candidate; the user has directed continued positive mathematical exploration before any publication freeze.

| Remaining stage | Status | Decision |
|---|---|---|
| **1 — Mathematical Opportunity & Independent Review** | **COMPLETE — internal NO-GO** | No naturally derived scalable cryptographic candidate identified; external specialist review remains open |
| **2 — Cryptographic Feasibility & Go/No-Go** | **BLOCKED** | No candidate to formalize or attack |
| **3 — Final Research Validation & Publication** | **ON HOLD — continued research** | No negative or positive deposit is authorized; preserve evidence while exploring the hybrid result |

The candidate-by-candidate findings are in [Stage 1 — Mathematical Opportunity Audit](research/STAGE_1_MATHEMATICAL_OPPORTUNITY_AUDIT.md). Standard SU(2) conjugation is reversible when its propagator is known; the published contact-axis branch has zero winding; local rolling holonomy is path-dependent but its gauge-reduced finite map admits demonstrated reconstruction; and oloid geometry/contact constraints do not uniquely select a new SU(2) connection.

**Publication direction:** defer any Zenodo freeze or deposit while the user-directed positive research continues. Preserve the negative evidence unchanged. Any future candidate must have its own specification, assumptions and attack campaign; it must not erase or inherit claims from the current finite candidate.

## 8. Source code, tests and reproducibility

| Component | Main location |
|---|---|
| Geometry and support | src/sabnam/geometry.py |
| Rigid-body rolling/contact | src/sabnam/rolling.py and related mechanics modules |
| Algebra and matrix transport | src/sabnam/algebra.py, src/sabnam/transport.py |
| Rolling holonomy | src/sabnam/rolling_holonomy.py |
| Finite rolling-path encoding | src/sabnam/rolling_path_words.py |
| Classical reconstruction attacks | src/sabnam/crypto_attacks.py, src/sabnam/crypto_research.py, src/sabnam/rolling_path_attacks.py |
| Tests | tests/ |
| Benchmarks | benchmarks/ |
| Worked examples | examples/ |
| Reproduction scripts | scripts/ |
| CI workflows | .github/workflows/ |

For a local development environment:

\`\`\`bash
python -m pip install -e ".[dev]"
python -m pytest
python scripts/reproduce_examples.py
python -m build
python -m twine check dist/*
\`\`\`

These commands reproduce software checks only. A successful CI run is not a mathematical proof, security reduction, novelty review or cryptographic validation. Use [computational reproducibility](research/COMPUTATIONAL_REPRODUCIBILITY.md), the [test execution report](research/TEST_EXECUTION_REPORT.md) and the [experimental validation protocol](research/EXPERIMENTAL_VALIDATION_PROTOCOL.md) with their exact commit scopes.

## 9. Publication and Zenodo boundary

The cryptographic research branch is not the canonical mathematical publication branch and is not a secure-cryptosystem release.

- [Zenodo release checklist](docs/ZENODO_RELEASE_CHECKLIST.md) describes the separate publication-source workflow and exact-head checks.
- [Publication readiness assessment](research/PUBLICATION_READINESS_ASSESSMENT.md) records the publication evidence and limitations.
- [Literature and novelty audit](research/LITERATURE_AND_NOVELTY_AUDIT.md) tracks novelty-related work.
- No DOI is asserted or invented here. Do not publish this work as a secure or post-quantum cryptosystem.

The current appropriate publication framing, if prepared, is mathematical and cryptanalytic research that transparently includes the negative attack results and open proof obligations.

## 10. Branch isolation, provenance and preservation

This work is confined to Publication/Cryptographic-Capabilities/v0.1.1.

- Alpha is a source/development branch and remains untouched.
- Publication/Mathmatics-Foundation/v0.1.0 is the canonical mathematical publication source and remains untouched.
- No pull request, merge, or new branch is part of this work.
- Exact source commits and file provenance are recorded in provenance/SOURCE_SNAPSHOT_MANIFEST.json.
- Differing Publication-source files are preserved under provenance/source-publication-v0.1.0/.
- Attack reports, dated audits, mathematical derivations, tests and source snapshots are retained as research evidence.

A document is not obsolete merely because it is older or overlaps a newer summary. Deletion requires a duplicate/evidence/reference/provenance audit and a recorded reason. The current documentation map identifies the canonical reading order without erasing historical records.

## 11. Rights and citation

Copyright © 2026 Md Safarujjaman. All rights reserved. See [LICENSE](LICENSE), [RIGHTS_AND_REUSE.md](RIGHTS_AND_REUSE.md) and [CITATION.cff](CITATION.cff). The branch name v0.1.1 is a research-branch identifier, not a package release; the Python package version remains 0.1.0.

---

**Last README restructuring:** 2026-12-07  
**Controlling research decision:** NO-GO for a cryptographic primitive or post-quantum security claim.  
**Stage 4 result:** the finite relation is specified, but no justified asymptotic hard family emerged. **Stage 5 result:** the documented finite candidates admit equivalent-preimage reconstruction on the reported targets; fixed-alphabet DP has a polynomial-in-length formal-state upper bound; candidate-specific quantum costs and independent external cryptanalysis remain open. Former Stage 5 is complete as a negative assessment, not as a passed security gate. **New positive mechanics result:** the hybrid segment stratum has a 2π geometric holonomy and an SU(2) lift of -I; this is not a cryptographic primitive. **Remaining roadmap:** three stages, governed by `research/THREE_STAGE_REMAINING_PLAN.md`. **Next mathematical task:** evaluate the exact weighted translation integral in closed form, establish its parameter dependence, and compare it with the global endpoint information map.


## New exploratory result — hybrid segment geometric phase

A new mechanics-derived result has been obtained outside the current finite point-contact cryptographic candidate. The point/segment support tie is a closed curve on the support-direction sphere; the segment no-slip lift is horizontal, and the tie curve bisects the sphere into equal-area regions. Its standard parallel-transport holonomy is therefore a 2π rotation: identity in SO(3), but the central sign -I in the continuous SU(2) lift.

- [Hybrid segment-stratum orbit and geometric-phase audit](research/HYBRID_SEGMENT_STRATUM_ORBIT_AUDIT.md)
- [Full SE(3) orbit integration](benchmarks/hybrid_segment_orbit_holonomy.py)
- [SU(2) spinor-lift integration](benchmarks/hybrid_segment_spinor_holonomy.py)
- [Independent geometric regression tests](tests/test_hybrid_segment_stratum.py)

This is a positive geometric/topological result, not a cryptographic primitive. The sign is predictable from public geometry and disappears under the existing adjoint matrix-conjugation observable. The existing finite candidate remains NO-GO; Stage 2 remains blocked and Stage 3 remains on hold.


### 3.10 Full-hybrid constrained homotopy: endpoint-closure audit

This was the interim endpoint-closure audit: it identified the exact translation condition that a valid hybrid homotopy must satisfy. Its open conclusion is superseded by §3.11 and the [constructive classification report](research/FULL_HYBRID_CONSTRAINED_HOMOTOPY_CLASSIFICATION.md), which supplies exact translation correctors and resolves the winding-1 versus winding-3 question under the documented piecewise-C1 model.


### 3.11 Full-hybrid constrained homotopy: pairwise constructive proof

The specific strict point-mode loops with fibre winding 1 and 3 are homotopic under the Stage 2 piecewise-C1 transversal-switch convention, with the complete SE(3) endpoint fixed throughout. A based stereographic contraction supplies the orientation homotopy. Relative transversality makes each intermediate path meet the tie hypersurface at finitely many isolated times. The original point no-slip law is integrated on each open point-mode interval; at an isolated transversal switch the pose remains continuous and the one-sided translational derivatives may have a corner. No positive-duration segment interval is inserted. The resulting translation endpoint error is cancelled exactly by two independent strict point-mode rectangle holonomies, with determinant 2 sin(epsilon)(1-cos(epsilon))>0. Thus winding 1 and 3 are homotopic in this stated path category. This is a pairwise theorem, not a classification of arbitrary paths containing positive-duration segment intervals, and not a globally C1 or force-driven result. See the [corrected proof](research/FULL_HYBRID_CONSTRAINED_HOMOTOPY_CLASSIFICATION.md) and [algebraic regression tests](tests/test_hybrid_homotopy_translation_correction.py). It is positive topology/kinematics, not cryptographic hardness.
