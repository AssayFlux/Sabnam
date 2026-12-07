# Stage 1 — Mathematical Opportunity Audit and Candidate Decision

**Controlled branch:** `Publication/Cryptographic-Capabilities/v0.1.1`  
**Assessment date:** 2026-12-07  
**Assessment type:** internal mathematical-opportunity review of the unchanged SABNAM baseline  
**Outcome:** **NO-GO for cryptographic candidate promotion after corrected endpoint revalidation**  
**Stage disposition:** Stage 1 is complete as an internal opportunity assessment. The finite endpoint defect was corrected and the full test/attack campaign rerun successfully. External specialist review remains outstanding.  
**Formula policy:** the existing SABNAM equations and conventions are preserved; no replacement formula, arbitrary coupling, hidden key or unsupported variable is introduced.

## 1. Executive decision

The original SABNAM mathematics contains legitimate mathematical and computational content: oloid support geometry, rigid-body contact kinematics, a local rolling connection with nonzero curvature, path-dependent translational holonomy, standard matrix transport, and a contact-axis winding descriptor.

However, the review found no structure that currently satisfies the requirements for a cryptographic problem:

- a naturally derived scalable family with a clearly defined security parameter;
- a precise public/secret boundary and instance distribution;
- a computational task for which equivalent solutions are not efficiently recoverable;
- a mechanics-derived reason that the task remains hard as parameters grow; and
- a defensible route to a reduction or explicit hardness assumption.

The apparently promising candidates have specific limitations. The matrix-conjugation state is endpoint-dependent and reversible when the propagator is known. The contact-axis winding is the standard degree of a circle map, not a new invariant or a secret; the published one-cycle branch has zero winding. The local translational holonomy is genuinely path-dependent, but its gauge-reduced information is compact and the current finite endpoint admits demonstrated equivalent-preimage reconstruction. Geometry and contact constraints do not select a unique SU(2) connection.

**Conclusion:** no candidate is promoted to Stage 2. This is a negative result about the examined baseline and candidate mechanisms, not a theorem that all future SABNAM-derived cryptography is impossible.

## 1C. Hybrid fundamental spinor path class (subsequent exploration; not promoted)

A closed point-contact 2pi rotation about the support-plane normal returns the complete SE(3) pose to itself but changes the fundamental SU(2) lift by -I. A local grazing excursion connects this loop to the segment tie stratum, giving two hybrid paths with identical SE(3) endpoints and opposite spinor signs. This is a genuine Z2 path-class observable if the fundamental lift is retained. The existing direct SU(2) lift API can retain it, but the adjoint/conjugation output erases it; it is efficiently generated/tracked rather than hard to invert. It therefore does not supply a cryptographic candidate or alter the original Stage 1 NO-GO. See [HYBRID_SPINOR_PATH_CLASS_AUDIT.md](HYBRID_SPINOR_PATH_CLASS_AUDIT.md).

## 1B. Subsequent hybrid segment-stratum exploration (not a Stage 1 promotion)

After the bounded Stage 1 decision, continued positive mathematical exploration derived a closed orbit on the point/segment support tie set. The segment no-slip field is tangent to this one-dimensional stratum; its normalized period is \(2\sqrt2 K(-1/8)\). The horizontal translation has exact phase invariance along a fixed periodic horizontal lift and scales linearly with geometric radius. Reversing traversal reverses the displacement. The translation is part of the full SE(3) endpoint and does not provide an extra independent coordinate once that endpoint is known.

Primary evidence: [hybrid segment-stratum orbit audit](HYBRID_SEGMENT_STRATUM_ORBIT_AUDIT.md) and [hybrid translational holonomy audit](HYBRID_SEGMENT_TRANSLATION_HOLONOMY_AUDIT.md).

This later result is positive mechanics/topology, but it does not define a public/secret computational problem, a scalable hardness family, or a security game. It has not passed a separate cryptographic opportunity review and is not promoted to Stage 2. The original Stage 1 NO-GO for the finite point-contact encoding remains intact. The two-component translation integral has since been evaluated in closed form; its magnitude is \(8\pi\sqrt3/9\) and its direction is fixed by the initial horizontal frame. This remains a geometric endpoint observable, not a hardness basis.

## 1A. Correction and completed revalidation — finite endpoint orientation defect

A deep implementation audit found that the previous finite endpoint's orientation field was not a faithful encoding of the stated Euler rotation. The path tokens define each Euler angle as `theta = 2*atan(t)`, but the old `orientation_quaternion` routine placed `(cos(theta), sin(theta))` in a unit-quaternion slot. Under the standard SU(2)/SO(3) convention, that pair represents a rotation by `2*theta`, not `theta`. The old test checked only unit norm and did not compare the represented rotation against the declared Euler matrix.

The endpoint encoder has therefore been corrected to store the exact rational SO(3) matrix for `Rz(c) Ry(b) Rx(a)`. This is justified by the existing rational half-angle identities and does not change the original mechanics, rolling one-form, gauge decomposition or formula.

**Impact and resolution:** the endpoint encoder now stores the exact rational SO(3) matrix for `Rz(c) Ry(b) Rx(a)`. The endpoint contains nine rotation-matrix entries, two translation entries and one contact-height entry: twelve signed 192-bit integers and 288 canonical bytes. The decoder and reconstruction code were updated.

The complete corrected endpoint campaign passed on commit `35f6194a5a690025d01320e7e694fe0863b9d542`, CI run [47782488640](https://github.com/AssayFlux/Sabnam/actions/runs/47782488640). All 271 tests passed on Python 3.10–3.13. The corrected six-control census retained 6, 22, 46 and 70 distinct endpoints at lengths 1–4. Gauge-signature reconstruction succeeded on all 70 distinct length-four targets and 18/18 deterministic samples at lengths five through eight (88/88 total), each verified against the complete 288-byte endpoint. The 12-control/length-five and 18-control/length-four state-aware DP cases also produced verified equivalent preimages.

**Conclusion:** the encoding defect is solved, but it does not create cryptographic hardness. The local no-slip one-form and nonzero curvature remain valid; the corrected finite map still admits the documented equivalent-preimage attacks on the tested families. See [orientation endpoint correction and revalidation](ORIENTATION_ENDPOINT_CORRECTION_AND_REVALIDATION.md).

## 2. Decision criteria

A mathematical structure was considered a Stage 1 candidate only if it could answer all of the following without adding unjustified assumptions:

1. **Derivation:** does it follow from the existing SABNAM equations, stated mechanics and declared assumptions?
2. **Well-defined problem:** can its inputs, outputs, equivalence relation and correctness condition be specified exactly?
3. **Scaling:** is there a principled parameterized family, not merely a fixed finite API with larger constants?
4. **Information boundary:** what is public, what is secret (if anything), and what information does the observable retain?
5. **Attack resistance:** do known reductions, normal forms, reconstruction methods or standard algorithms already solve the task?
6. **Independent scrutiny:** can the claim be presented for external mathematical and cryptographic review?

A nonzero curvature, a complicated trajectory, a large state space, noncommutativity, a topological integer or numerical expense is not by itself a hardness argument.

## 3. Candidate-by-candidate audit

### Candidate A — Standard SU(2) conjugation of the internal matrix

The existing internal state is (X\in M_2(\mathbb C)), acted on by the standard lift (U\in SU(2)):
[
X_1=UX_0U^\dagger.
]

**Positive mathematical content:** this is a well-defined unitary similarity action. It preserves trace, determinant, characteristic polynomial, eigenvalues, singular values and unitarily invariant norms.

**Cryptographic obstruction:**
- If (U) is known, the inverse is explicit:
  [
  X_0=U^\dagger X_1U.
  ]
- The prescribed-path transport is reversible by the inverse unitary.
- The conjugation representation erases the sign distinction between the two SU(2) lifts.
- For a closed orientation loop, the internal matrix returns to its initial value. It does not encode the detailed contact curve, contact translation or contact-axis winding.

**Decision:** reject as a one-way or path-history candidate under the present public-propagator model. Making (U) secret would be a different key-based construction and is not supplied by the existing mechanics.

Evidence: [Step 2 — Internal Algebra and Spatial Action](MATHEMATICAL_STEP_2_ALGEBRA_AND_ACTION.md); [Step 3 — Dynamics, Reversibility and Invariants](MATHEMATICAL_STEP_3_DYNAMICS_REVERSIBILITY_INVARIANTS.md); [SABNAM contact-reduced theory](SABNAM_CONTACT_REDUCED_THEORY.md).

### Candidate B — Contact-axis winding number

For a closed, nondegenerate segment-contact loop, the unit contact axis defines a map (S^1\to S^1). Its winding number is the integer degree:
[
W=\frac{1}{2\pi}\int_0^T n\cdot(\hat d\times\dot{\hat d})\,dt.
]

**Positive mathematical content:** the integer and homotopy invariance are valid for the stated continuous closed-loop domain. The descriptor can distinguish some path classes that the endpoint-only matrix transport forgets.

**Cryptographic obstruction:**
- This is the standard degree/winding number of a circle map, not a newly discovered SABNAM invariant.
- It is defined only when the contact segment remains nondegenerate and the axis closes in the fixed support plane.
- The published Kuleshov horizontal-plane contact-axis branch lies entirely in an open semicircle: the documented bound is (D_y(\theta)\ge 7R_0\sqrt3/9>0). Its winding is therefore (W=0).
- Nonzero winding on other physically admissible oloid branches or across mode transitions has not been established.
- The repository's synthetic loop example is a topology/API demonstration, not a simulated physical roll.
- For sampled axes, computing the integer is a direct path-processing task; no secret, inversion relation or hardness assumption is present.

**Decision:** retain as a mathematical path-history descriptor and possible mechanics research topic; reject as a cryptographic hardness candidate.

Evidence: [SABNAM contact-reduced theory, winding propositions](SABNAM_CONTACT_REDUCED_THEORY.md); [contact-axis winding implementation](../src/sabnam/rolling.py); [synthetic example](../examples/contact_axis_winding.py).

### Candidate C — Local rolling-connection holonomy

The independently checked local point-contact connection has the gauge decomposition
[
\mathcal A=d\Phi+
\begin{pmatrix}\sin c\\-\cos c\end{pmatrix}da,
]
and nonzero curvature
[
F_{ac}=(-\cos c,-\sin c)^T.
]

**Positive mathematical content:** the local connection has path-dependent translational holonomy. The closed-rectangle calculation and independent numerical oracles support the stated local derivation and sign convention.

**Cryptographic obstruction:**
- Path dependence does not imply computational hardness.
- In the declared coordinate-edge family, the integral factors through the final potential contribution and weighted net changes in (a) grouped by (c)-level.
- The resulting information map has rank at most three in the stated reduced description; many distinct words share the same endpoint information.
- The restricted three-level rational system supports algebraic recovery of the level sums.
- The existing reconstruction campaign recovered all 70 distinct length-four endpoints and 88/88 reported longer-path deterministic targets.
- The generic fixed-alphabet state-aware DP has a polynomial-in-length formal-state upper bound for each fixed alphabet. This bound is not uniform when the independent parameter dimension grows, but no justified growth family or hardness reduction has been found.

**Decision:** preserve the connection and holonomy as mathematical results. Do not interpret them as one-wayness, secrecy or a hard inversion problem.

Evidence: [Independent rolling-connection verification](INDEPENDENT_ROLLING_CONNECTION_VERIFICATION_2026-12-07.md); [Stage 3 gauge-information audit](STAGE_3_INFORMATION_SURVIVING_GAUGE_REDUCTION.md); [Stage 4 parameterized feasibility](STAGE_4_PARAMETERIZED_PROBLEM_FEASIBILITY.md); [Stage 5 adversarial cryptanalysis](STAGE_5_ADVERSARIAL_CRYPTANALYSIS.md).

### Candidate D — A new SU(2) connection derived from oloid geometry

The hybrid-contact and coupling analysis proves a no-selection result: the set of connections on a fixed principal SU(2) bundle is affine. The base geometry and contact constraints alone do not select one unique connection. An additional constitutive, variational, symmetry, calibration or other selection principle is required.

**Positive mathematical content:** this is a useful constraint on future modelling and prevents an arbitrary connection from being presented as a mechanical prediction.

**Cryptographic obstruction:** no unique mechanics-derived coupling currently exists. Selecting an arbitrary one to create path dependence or apparent complexity would change the model without justification. Even a valid new connection would still need a security problem, scaling family and attack analysis.

**Decision:** no coupling is proposed. This route remains mathematically underdetermined by the current data.

Evidence: [Hybrid contact and coupling completion, Theorem 3](HYBRID_CONTACT_AND_COUPLING_COMPLETION.md).

### Candidate E — State-space dimension, matrix algebra and noncommutativity

The state-space construction (SE(3)\times M_2(\mathbb C)), Pauli basis, SU(2)-SO(3) double cover and matrix conjugation use established geometry and algebra. Their use in SABNAM is a modelling framework, not by itself a new algebraic primitive or hard problem.

Increasing the matrix dimension or adding internal coordinates would not create a justified hardness assumption unless the extension followed from an explicit mechanics principle and came with a complete attackable specification.

**Decision:** retain as mathematical framework; no cryptographic candidate.

Evidence: [Mathematical Steps 1–3](MATHEMATICAL_STEP_1_STATE_SPACE.md).

### Candidate F — Full hybrid contact mechanics as a computational problem

The prescribed-control global point/segment kinematic path model is specified. Subsequent exploration derived a closed segment-stratum orbit, exact elliptic period, exact elementary translational holonomy, local point/segment grazing-switch conditions, and a Z2 fundamental spinor path-class collision between identical SE(3) endpoints. The general force-driven oloid hybrid system is still not proved globally well-posed; friction, impact, non-Zeno and uniqueness conditions remain open. The contact-geometry-only SU(2) connection is also underdetermined.

These are positive mechanics/topology results, but not a defined hard cryptographic search relation. The spinor path bit is easily generated and is erased by the existing adjoint matrix observable. Turning an unresolved physical model or an elementary topological class into a cryptographic assumption would be premature.

**Decision:** retain as a separate mechanics research programme. It is not a Stage 2 cryptographic candidate.

Evidence: [Hybrid contact and coupling completion](HYBRID_CONTACT_AND_COUPLING_COMPLETION.md); [global contact/path model](STAGE_2_GLOBAL_CONTACT_PATH_MODEL.md).

## 4. Consolidated candidate matrix

| Candidate structure | Mathematical status | Main obstruction | Stage 1 decision |
|---|---|---|---|
| SU(2) conjugation | Standard, reversible transport | Explicit inverse when propagator is known; closed-loop matrix holonomy trivial | NO-GO |
| Contact-axis winding | Standard integer degree on a restricted domain | Published branch has zero winding; reachability elsewhere open; no secret/hardness task | NO-GO as crypto |
| Local translational holonomy | Nonzero local curvature and path dependence established | Gauge reduction and demonstrated equivalent-preimage reconstruction | NO-GO for current finite map |
| New mechanics-derived SU(2) connection | Not uniquely selected | Geometry/contact constraints underdetermine the connection | NOT DEFINED |
| Larger state/matrix dimension | Standard algebraic extension possible | No derived scaling law or hardness basis | NOT JUSTIFIED |
| Hybrid contact/path family | Prescribed-control model specified; exact segment orbit/translation, local grazing switches and a Z2 spinor path class derived; force-driven global well-posedness open | No hard search relation; spinor bit is elementary and adjoint-invisible | NOT A CRYPTO CANDIDATE |

## 5. Why the present approach cannot be promoted to Stage 2

Stage 4 already states the finite endpoint is a bounded map with a fixed maximum length, fixed precision, fixed output width and fixed token limits—not an asymptotic security family. Its fixed-alphabet formal DP upper bound is polynomial in path length, with degree depending on the fixed alphabet's independent rational parameters.

Stage 5 then demonstrated equivalent-preimage reconstruction on the tested finite candidates. The known attacks are not merely a failed brute-force search: they exploit the gauge-reduced structure and exact state-aware formal DP.

A growing alphabet or increasing the number of rational parameters might make the known DP bound less useful, but the current mechanics supplies no principled scaling rule. A large upper bound on one algorithm is not a lower bound against all algorithms. It does not establish average-case hardness, a reduction or post-quantum security.

The unimplemented lattice, integer-optimization and SAT/SMT attacks remain unimplemented; they are not represented as successful attacks or as proof of security.

## 6. Stage 1 decision and dependency

**Internal Stage 1 result: COMPLETE — NO-GO for candidate promotion after corrected endpoint validation.**

- No naturally derived, scalable cryptographic problem was identified. The finite endpoint orientation defect was corrected and the complete attack suite was rerun successfully; the corrected results still do not establish a hard problem.
- No candidate is ready for Stage 2.
- Stage 2 remains BLOCKED; do not design a primitive or alter the formula to force progression.
- The original SABNAM mathematics, local connection and topological descriptor remain valid research subjects within their stated assumptions.
- External independent mathematical and cryptographic review remains outstanding. This report is an internal audit, not a substitute for external peer review.

This is a bounded negative conclusion about the examined structures and evidence. It is not a universal impossibility theorem for every future construction that might one day be derived from SABNAM.

## 7. Publication decision

The correction is a positive mathematical/implementation result, but the corrected finite endpoint still fails the tested equivalent-preimage objective. This branch is **not being deposited to Zenodo yet**. Keep Stage 3 on hold while the user decides whether to continue exploring another mechanics-derived candidate or freeze the bounded negative result for publication.

The publication must state clearly:
- the exact finite endpoint and threat model examined;
- the demonstrated reconstruction results and their bounded scope;
- the structural reasons the current candidate fails;
- which attack families were not demonstrated;
- that no secure cryptographic primitive or post-quantum capability has been established;
- that the negative result does not prove universal impossibility for all future SABNAM-derived approaches.

If a later positive candidate is explored, preserve this corrected Stage 1 assessment as an immutable evidence record. Any new candidate must have its own mechanics-derived specification, assumptions and attack campaign. Do not alter the original formula, invent a coupling or erase the negative findings. No separate branch is created by this report.

## 8. Recommended next actions

1. Preserve the corrected endpoint implementation and completed exact-head CI/attack report; obtain external specialist review before any stronger mathematical or cryptographic claim.
2. Obtain external review of the mathematical scope and cryptanalysis, especially the gauge reduction, fixed-alphabet DP bound and topology/reachability statements.
3. Keep Stage 3 on hold until the next research direction is selected; if no further justified candidate emerges, prepare the bounded negative-cryptanalysis manuscript.
4. Audit all claims, figures, references, source snapshots, tests and archive contents at one exact commit.
5. Deposit to Zenodo only after the publication-readiness checks pass. Do not invent a DOI; Zenodo assigns it on publication.
6. Treat any later positive-design attempt as a separate research path after the negative report is frozen.

## 9. Source evidence

- [SABNAM consolidated mathematical reference](SABNAM_COMPLETE_MATHEMATICAL_REFERENCE.md)
- [Mathematical Step 1 — State Space](MATHEMATICAL_STEP_1_STATE_SPACE.md)
- [Mathematical Step 2 — Algebra and Action](MATHEMATICAL_STEP_2_ALGEBRA_AND_ACTION.md)
- [Mathematical Step 3 — Dynamics, Reversibility and Invariants](MATHEMATICAL_STEP_3_DYNAMICS_REVERSIBILITY_INVARIANTS.md)
- [SABNAM contact-reduced theory](SABNAM_CONTACT_REDUCED_THEORY.md)
- [Hybrid contact and coupling completion](HYBRID_CONTACT_AND_COUPLING_COMPLETION.md)
- [Independent rolling-connection verification](INDEPENDENT_ROLLING_CONNECTION_VERIFICATION_2026-12-07.md)
- [Stage 3 — Information surviving gauge reduction](STAGE_3_INFORMATION_SURVIVING_GAUGE_REDUCTION.md)
- [Stage 4 — Parameterized finite-problem feasibility](STAGE_4_PARAMETERIZED_PROBLEM_FEASIBILITY.md)
- [Orientation endpoint correction and revalidation](ORIENTATION_ENDPOINT_CORRECTION_AND_REVALIDATION.md)
- [Stage 5 — Adversarial cryptanalysis](STAGE_5_ADVERSARIAL_CRYPTANALYSIS.md)
