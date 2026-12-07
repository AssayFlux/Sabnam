# SABNAM Cryptographic Research — Three-Stage Remaining Plan

**Revalidation complete (2026-12-07):** The finite endpoint orientation defect has been corrected with an exact rational SO(3) matrix. The corrected endpoint passed the full 271-test Python 3.10–3.13 matrix and the complete finite attack campaign. Stage 1 is now complete as an internal NO-GO for cryptographic candidate promotion; Stage 2 remains blocked. The correction is a positive mathematical/implementation result, not a cryptographic primitive.


**Controlled branch:** `Publication/Cryptographic-Capabilities/v0.1.1`  
**Repository:** `AssayFlux/Sabnam`  
**Revision:** 2026-12-07  
**Current cryptographic decision:** NO-GO for a primitive or post-quantum claim  
**Stage 1 result:** COMPLETE — internal NO-GO after corrected endpoint revalidation  
**Publication direction:** Stage 3 on hold; continue only with a justified mechanics-derived research direction or, if none emerges, prepare a bounded negative publication

This is the sole active plan for the remaining work. It replaces the former seven-stage forward roadmap. Historical former Stages 1–5 remain preserved as completed evidence records and are not renumbered.

## 1. Current research position

The SABNAM baseline contains meaningful mathematical work: oloid support geometry, rigid-body contact kinematics, a local rolling connection, path-dependent translational holonomy, standard SU(2) matrix transport and a contact-axis winding descriptor.

The Stage 1 opportunity audit examined these structures for a naturally derived cryptographic problem. It found no candidate that currently has all of:
- a mechanics-justified scalable family;
- a precise public/secret boundary and instance sampler;
- a well-defined security game and equivalent-solution relation;
- a defensible hardness basis not contradicted by the known reductions; and
- a route to independent cryptographic review.

The known limitations are specific: standard matrix conjugation is reversible when its propagator is known; the contact-axis winding is a standard degree descriptor and the published one-cycle branch has zero winding; the local rolling holonomy has a compact gauge-reduced signature and demonstrated finite equivalent-preimage reconstruction; and geometry/contact constraints alone do not select a unique SU(2) connection.

The NO-GO applies to the examined baseline and candidate mechanisms. It is not a universal impossibility theorem for every future construction derived from SABNAM.

## 2. The three remaining stages

### Stage 1 — Mathematical Opportunity and Independent Review

**Status: COMPLETE as an internal opportunity assessment**  
**External specialist review: OPEN**  
**Candidate promotion: NO-GO**

The original mathematics was examined without changing the formula. The finite endpoint orientation defect was corrected and the full attack campaign rerun successfully. Candidate families assessed:
1. standard SU(2) conjugation and endpoint transport;
2. contact-axis winding and topology;
3. local rolling-connection holonomy and gauge-reduced information;
4. a possible mechanics-derived SU(2) connection;
5. state-space dimension and matrix-algebra extensions;
6. full hybrid contact mechanics.

**Finding:** no naturally derived scalable cryptographic problem is currently justified. The detailed candidate-by-candidate analysis is [STAGE_1_MATHEMATICAL_OPPORTUNITY_AUDIT.md](STAGE_1_MATHEMATICAL_OPPORTUNITY_AUDIT.md).

The earlier internal assessment is retained as historical evidence but is not treated as final until the corrected endpoint and attacks are revalidated. External specialist review of the mathematical scope, gauge reduction, fixed-alphabet DP bound and topology/reachability claims remains outstanding. External review must not be described as completed.

**Stage 1 exit decision:** NO-GO for candidate promotion. Corrected endpoint attacks still recover equivalent preimages on all tested families. Stage 2 remains blocked. This is a bounded internal result, not a universal impossibility theorem.

### Stage 2 — Cryptographic Feasibility, Adversarial Testing and Go/No-Go

**Status: BLOCKED — no Stage 1 candidate**

Stage 2 may be reopened only if a separate, justified mathematical development supplies a candidate with:
1. a precise input/output relation, correctness condition and security game;
2. a mechanics-derived parameterized family and explicit scaling functions;
3. a defined public/secret boundary and instance sampler;
4. a defensible reduction or explicit, falsifiable hardness assumption;
5. complete-map classical and candidate-specific quantum attack analysis;
6. independent cryptanalysis and concrete parameter margins.

No arbitrary couplings, hidden keys, extra variables, replacement equations or parameter growth may be introduced merely to avoid the current attacks. A large DP state bound is not a hardness proof. Generic Grover query complexity is not a candidate-specific quantum resource estimate.

**Exit gate:** GO only if all mathematical, security and independent-review evidence supports the specific primitive. Otherwise record NO-GO or INCONCLUSIVE and do not claim a cryptographic capability.

### Stage 3 — Final Research Validation and Publication

**Status: ON HOLD — user-directed research continuation / publication decision pending**  
**Cryptographic primitive release: NOT AUTHORIZED**

Stage 3 is not being started yet. The corrected endpoint is a positive mathematical/implementation result, but the tested finite candidate remains cryptographically unsuitable. If no further mechanics-derived candidate is found, the negative-cryptanalysis publication remains available. Stage 3 has two conditional publication tracks:

**Track A — Bounded negative-cryptanalysis publication (conditional)**
- freeze the exact branch commit and preserve the original Stage 1–5 reports;
- prepare a standalone manuscript describing the finite endpoint, threat model, demonstrated equivalent-preimage attacks, structural obstructions, bounded evidence and untested methods;
- obtain external review where feasible, particularly for the mathematical derivations and attack interpretation;
- reproduce tests and benchmarks from a clean environment;
- audit citations, diagrams, source provenance, metadata, rights, checksums and archive contents;
- deposit to Zenodo only after the exact release candidate passes the publication-readiness audit;
- state explicitly that no secure primitive, one-way function, KEM, signature, secure hash or post-quantum capability has been established.

**Track B — Future positive candidate (not part of this release)**
- exploratory work toward a positive mechanics-derived result may continue before any publication freeze, as the user has directed; if it yields a cryptographic candidate, that candidate must have its own specification, assumptions, code/evidence provenance and attack campaign;
- it must not rewrite or erase this negative result;
- it must not inherit security claims from the present branch;
- no separate branch is created by this plan; any future repository separation requires an explicit later decision.

**Exit gate:** publish only claims supported by the exact archived evidence. Zenodo is an archival DOI service, not peer review. Never invent or pre-assign a DOI.

## 3. Global research rules

1. Preserve the original SABNAM equations, definitions, sign/frame conventions and derivations.
2. Do not invent a replacement formula, arbitrary coupling, hidden key, unsupported state variable or security parameter.
3. Distinguish mathematical identity, finite encoding, formal symbolic attack model and software implementation.
4. A nonzero curvature, topological integer, noncommutativity, large state space or slow computation is not a hardness proof.
5. A test/CI pass is software evidence, not a theorem, reduction, security proof or external review.
6. Preserve negative findings, failed/untested attack distinctions, reports, source snapshots, figures and provenance.
7. Retire duplicate navigation, not unique research evidence.
8. All current work stays on this branch. No PR, merge, new branch, or edits to Alpha or the Mathematics Foundation publication branch.
9. Never describe the current result as a secure cryptographic or post-quantum system.

## 4. Current stage ledger

| Remaining stage | Status | Outcome / dependency |
|---|---|---|
| Stage 1 — Mathematical Opportunity and Independent Review | **COMPLETE — internal NO-GO** | Corrected endpoint and attack campaign passed; external review open |
| Stage 2 — Cryptographic Feasibility and Go/No-Go | **BLOCKED** | No Stage 1 candidate to formalize or attack |
| Stage 3 — Final Research Validation and Publication | **ON HOLD** | Await next research direction or negative-publication decision; primitive publication is not authorized |

## 5. Canonical evidence

| Investigation | Primary record |
|---|---|
| Stage 1 candidate-by-candidate opportunity audit | [Stage 1 mathematical opportunity audit](STAGE_1_MATHEMATICAL_OPPORTUNITY_AUDIT.md) |
| Local independent rolling-connection derivation | [Independent verification](INDEPENDENT_ROLLING_CONNECTION_VERIFICATION_2026-12-07.md) |
| Global prescribed-control contact/path model | [Stage 2 global contact/path model](STAGE_2_GLOBAL_CONTACT_PATH_MODEL.md) |
| Information surviving gauge reduction | [Stage 3 information audit](STAGE_3_INFORMATION_SURVIVING_GAUGE_REDUCTION.md) |
| Finite problem and scaling feasibility | [Stage 4 feasibility](STAGE_4_PARAMETERIZED_PROBLEM_FEASIBILITY.md) |
| Adversarial cryptanalysis | [Stage 5 cryptanalysis](STAGE_5_ADVERSARIAL_CRYPTANALYSIS.md) |
| Assumptions and claim boundaries | [Security assumptions](CRYPTOGRAPHIC_ASSUMPTIONS_AND_SECURITY_CLAIMS.md) |
| Corrected finite endpoint | [Orientation endpoint correction and revalidation](ORIENTATION_ENDPOINT_CORRECTION_AND_REVALIDATION.md) |
| Current gate ledger | [Security gate status](SECURITY_GATE_STATUS.md) |
| Documentation navigation | [Documentation map](CRYPTOGRAPHIC_DOCUMENTATION_MAP.md) |

Historical former-stage numbers are retained only for traceability to completed evidence. The active forward plan has exactly the three stages above.


## 6. Research-continuation addendum (2026-12-07)

The user has explicitly directed continued attempts to obtain positive mathematical results before deciding whether to freeze or publish a bounded negative report. Accordingly, Track B exploration is active now; it does not erase or rewrite the existing Stage 1–5 evidence, and it does not authorize publication.

A new mechanics-derived result has been established outside the current finite point-contact cryptographic candidate:
- the global point/segment tie set has an exact four-arc closed-curve parameterization on the support-direction sphere;
- the segment no-slip vector field is tangent to this curve and has a one-dimensional periodic orbit;
- the segment angular velocity is horizontal relative to the support direction;
- the tie curve bisects the sphere into equal-area regions by a proper rotation that exchanges the two support branches;
- standard parallel-transport holonomy gives a 2π rotation in SO(3), whose continuous SU(2) lift is -I for one circuit.

Primary record: [Hybrid segment-stratum orbit and geometric-phase audit](HYBRID_SEGMENT_STRATUM_ORBIT_AUDIT.md).

This is a positive mechanics/topology result, **not** a cryptographic primitive. The central sign is predictable from public geometry and is invisible to the existing adjoint matrix-conjugation observable. The full SE(3) numerical integration additionally suggests a nonzero horizontal translation after one circuit; its exact integral and dependence on the starting point still require proof.

The current stage gates remain unchanged:
- Stage 1 remains internally NO-GO for the existing finite point-contact candidate; the new hybrid object has not yet passed a separate cryptographic opportunity review.
- Stage 2 remains blocked until a justified candidate, scalable family and defensible hardness basis exist.
- Stage 3 remains on hold; no negative or positive Zenodo deposit is authorized.

The exact horizontal translation integrand has now been derived as a weighted development integral over the tie curve. The next mathematical task is to evaluate that integral in closed form if possible, establish its dependence on the starting point and radius, and determine whether any resulting observable survives a properly defined global/hybrid endpoint reduction. No arbitrary coupling, hidden key, or security parameter may be added.


## 7A. Exact point/segment switching geometry (2026-12-07)

A further audit derives the exact tie-set identity \(\nabla_q\Delta=-d\) and directional derivative \(\dot\Delta=w\cdot(q\times d)\). A segment-compatible twist has zero first-order discriminator velocity. This excludes transversal switching under a globally C1 pose, while allowing local grazing switches with continuous angular velocity and a second-order departure; piecewise-C1 transversal switches require a velocity corner. Pose transition remains the identity. See [HYBRID_POINT_SEGMENT_SWITCHING_AUDIT.md](HYBRID_POINT_SEGMENT_SWITCHING_AUDIT.md) and the Stage 2 model §4.1. This remains mechanics-only; no cryptographic candidate is promoted.

## 7B. Hybrid spinor path-class endpoint collision (2026-12-07)

A closed point-contact 2pi spin loop returns exactly to the same SE(3) pose but lifts to -I in SU(2). Combining this loop with a local grazing excursion from the segment tie set gives two admissible hybrid paths with identical complete pose endpoints and opposite fundamental spinor signs. The contact-pose set is SO(3) x R2 with fundamental group exactly Z2, and both classes have admissible hybrid representatives. The direct SU(2) lift API can retain the sign, while adjoint matrix conjugation erases it. The bit is topological and easily generated, not a hardness basis. See [HYBRID_SPINOR_PATH_CLASS_AUDIT.md](HYBRID_SPINOR_PATH_CLASS_AUDIT.md). This is not a Stage 1 candidate promotion.

## 7C. Continuous SU(2) lifting across hybrid switches (2026-12-07)

The standard path-lifting theorem gives a unique continuous SU(2) lift for every continuous orientation path once its initial lift is fixed. Point/segment switches therefore cause no spinor reset, including piecewise-C1 switches with angular-velocity corners. The existing chronological left-composition convention is consistent with spatial angular velocity. For unrestricted paths in the fixed-plane contact-pose manifold, pose endpoints plus the spinor sheet classify the two ordinary homotopy classes; finer no-slip-constrained homotopy remains open. The adjoint-only observable factors through SU(2)/{+I,-I} ≅ SO(3), erasing the central sign. Regression tests cover a noncommuting excursion / 2pi loop / reverse excursion and invariance under time partition. See [HYBRID_CONTINUOUS_SPINOR_LIFT_AUDIT.md](HYBRID_CONTINUOUS_SPINOR_LIFT_AUDIT.md). This is a standard mathematical representation result, not a cryptographic primitive.

## 7D. Restricted hybrid homotopy: integer point-mode winding (2026-12-07)

The strict \(C_1\) point-mode orientation domain is an open disk base with \(SO(2)\) fibre, so its fundamental group is \(\mathbb Z\). Exact point no-slip loops with 1 and 3 fibre turns have identical complete pose endpoints and identical SU(2) endpoint \(-I\), but distinct integer winding if the entire homotopy remains in that strict mode. This is a proved finer invariant for the strict point-mode subfamily. It is not yet proved to survive homotopies that cross the segment tie stratum under the full hybrid no-slip constraints. See [RESTRICTED_HYBRID_HOMOTOPY_AUDIT.md](RESTRICTED_HYBRID_HOMOTOPY_AUDIT.md). The full hybrid constrained-homotopy question remains open; no cryptographic candidate is promoted.

## 7. Hybrid translational-holonomy continuation (2026-12-07)

The segment-stratum translation audit now establishes:
- normalized orbit period \(P=2\sqrt2 K(-1/8)\), with \(K\) the complete elliptic integral in the parameter convention;
- phase invariance of the one-cycle translation when the initial orientation is taken from the same periodic horizontal lift;
- covariance under independent initial world yaw;
- exact linear scaling \(\Delta p(r)=r\Delta p(1)\) for geometrically similar oloid radii;
- sign reversal under reversed traversal and additive displacement over repeated circuits;
- the translation is part of the full SE(3) endpoint, not a separate path-history coordinate.

Primary record: [Hybrid segment translational holonomy audit](HYBRID_SEGMENT_TRANSLATION_HOLONOMY_AUDIT.md). Regression coverage: \`tests/test_hybrid_segment_translation.py\`.

The weighted vector integral is now evaluated in closed form: \(\|\Delta p_\parallel\|=8\pi\sqrt3/9\), with its direction fixed by the initial horizontal frame. The reference vector agrees with independent full-pose integration. This is a positive kinematic/geometric-phase result only. It does not create a new cryptographic candidate, does not change the existing Stage 1 internal NO-GO, and does not unblock Stage 2.


## 7E. Full-hybrid constrained homotopy: endpoint-closure audit (2026-12-07)

The follow-up audit shows why the integer-winding question cannot be settled by ordinary orientation topology. Any intermediate hybrid path must satisfy both the point/segment angular-velocity constraints and the exact vector closure condition \(\int_0^1v_s(t)dt=0\). A complete segment-stratum orbit carries nonzero exact translation \(8\pi\sqrt3/9\) at unit radius; other intervals would have to cancel it continuously throughout a proposed homotopy. Local grazing feasibility does not establish such a global family, and no invariant excluding it has been proved. The \(k=1\) versus \(k=3\) full-hybrid question therefore remains unresolved. See [FULL_HYBRID_CONSTRAINED_HOMOTOPY_ENDPOINT_CLOSURE_AUDIT.md](FULL_HYBRID_CONSTRAINED_HOMOTOPY_ENDPOINT_CLOSURE_AUDIT.md). Stage gates and the original formula are unchanged.


## 7F. Full-hybrid constrained homotopy: constructive classification (2026-12-07)

The winding-1 and winding-3 strict point-mode loops are now shown to be homotopic in the full prescribed-control, piecewise-C1 hybrid path model while preserving the complete SE(3) endpoint at every homotopy parameter. The orientation part uses an explicit based stereographic contraction of the 4pi bubble, hybridized across the tie surface by short segment-flow arcs and the proved grazing fold rule. Translation closure is restored exactly by two strict point-mode rectangle holonomies whose vectors form a basis of the contact plane; finite repetition keeps every rectangle inside the certified local chart. Therefore the strict-mode integer does not survive full hybrid homotopy; the full-hybrid class is Z2, measured by the continuous SU(2) lift endpoint. Proof and assumptions: [FULL_HYBRID_CONSTRAINED_HOMOTOPY_CLASSIFICATION.md](FULL_HYBRID_CONSTRAINED_HOMOTOPY_CLASSIFICATION.md). Regression ingredients: tests/test_hybrid_homotopy_translation_correction.py. This is mechanics/topology only; cryptographic gates are unchanged. The result assumes the documented velocity-corner and grazing switch convention, not globally C1 dynamics or force-driven friction.
