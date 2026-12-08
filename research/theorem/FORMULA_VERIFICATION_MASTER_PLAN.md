# Formula-by-Formula Verification and Theorem Establishment Plan

**Destination:** `Publication/Novel-Theorem/v0.1.2`  
**Source branches:** Alpha, Publication/Mathmatics-Foundation/v0.1.0, Publication/Cryptographic-Capabilities/v0.1.1  
**Rule:** source branches are immutable during this programme. All new audit records, corrections, proofs, diagrams, and manuscript work are made only in this theorem branch. No PR is to be created.

## 1. Mission

Create a complete, traceable, independently checkable mathematical record for every formula and mathematical claim in the three source branches, then use the verified results to prove the strongest valid theorem about global admissible hybrid contact paths.

The programme has two distinct outputs:

1. **Repository formula verification:** establish what every formula means, where it comes from, under which assumptions it is valid, whether the code implements it correctly, and what evidence supports it.
2. **New theorem research:** build from the verified foundation and determine whether the existing restricted pairwise homotopy theorem extends to admissible paths containing positive-duration segment-contact intervals, or whether a counterexample limits such an extension.

A formula may be correct and standard without being novel. A theorem may be useful without being a new discovery. Novelty is assessed only after the exact theorem and hypotheses are compared with primary literature.

## 2. Non-negotiable proof standard

Every formula must have:
- exact source branch, commit, file, line/section, and source blob SHA;
- a canonical formula ID and exact transcription (preserving signs, frames, parameters and domains);
- definitions of every symbol and its units/type;
- all hypotheses, regularity conditions, non-degeneracy conditions and excluded cases;
- a derivation from stated definitions or a precise citation to an established theorem;
- a proof classification: definition, algebraic identity, standard theorem, model-specific proposition, model-specific theorem, numerical approximation, algorithmic expression, conjecture, or rejected claim;
- an independent verification route that does not simply call the production implementation;
- a code mapping, if implemented, identifying function and source lines;
- tests that include ordinary, boundary, degenerate, sign-reversed and adversarial cases where applicable;
- a result and reviewer record.

**Acceptance rule:** no formula receives “verified” status solely because it appears in a manuscript, passes a unit test, matches a simulation, or was accepted in an earlier internal audit.

## 3. Source coverage and formula extraction

### 3.1 Source snapshots

The audit is pinned to the exact source commits recorded in `REPOSITORY_AUDIT_2026-12-08.md`. If a source branch later moves, the audit does not silently follow it. A new snapshot must be explicitly added to the provenance record.

### 3.2 Extraction coverage

Process all tracked files in the three source branches, not only the main manuscript:
- Markdown and text: inline math, display math, theorem statements, derivation prose, tables, captions and appendices;
- Python: mathematical expressions in implementation, examples, benchmarks, scripts and tests;
- configuration/data: numeric constants, tolerances, parameter domains and formula-bearing metadata;
- SVG/figure sources: axes, labels, geometric assertions and formula annotations;
- bibliography: cited theorem/identity metadata and primary-source traceability.

Binary illustrations and animations are catalogued for provenance and reference use; they are not mathematical proof sources.

### 3.3 Deduplication without losing provenance

Create one canonical formula record for mathematically identical expressions, but record every occurrence across branches. If two expressions differ by a sign, frame, parameter convention, branch, domain, approximation, or model, they receive separate linked records until equivalence is proved.

The formula inventory must distinguish:
- a formula newly introduced in Alpha;
- the exact expression frozen in v0.1.0;
- later extensions/corrections in v0.1.1;
- copied archival occurrences in the theorem branch.

## 4. Formula register schema

Each row in `FORMULA_LEDGER.md` must contain:

| Field | Required content |
|---|---|
| ID | Stable ID such as GEO-001 or HYB-006 |
| Exact expression | Verbatim normalized formula, not a paraphrase |
| Occurrences | Branch, commit, path, line/section, blob SHA |
| Meaning | Symbol definitions, units, frame and orientation |
| Domain | Parameter ranges, regularity, non-degeneracy and boundary cases |
| Origin | Definition, derivation, cited theorem, model assumption or numerical fit |
| Proof obligations | Numbered steps needed to establish the formula |
| Independent check | Hand derivation, symbolic algebra, interval bound, geometric construction, or independent solver |
| Implementation | Function and source mapping, if applicable |
| Tests | Existing tests and missing adversarial tests |
| Literature | Primary references and exact overlap assessment |
| Status | Unreviewed / needs correction / conditionally verified / verified / standard result / numerical only / conjecture / rejected |
| Reviewer | Internal verifier and independent reviewer status |

Never overwrite a previous status without a dated audit entry. Keep failed derivations and corrected versions in the history.

## 5. Proof workflow for every formula

### Gate A — Transcription and notation
1. Extract the expression exactly.
2. Normalize notation only in a separate canonical field.
3. reconcile variable names, units, coordinate frames, handedness, support-minimum convention and time parameter.
4. Identify hidden assumptions in surrounding prose or code.

### Gate B — Derivation
1. Start only from definitions and already accepted lemmas.
2. Show every algebraic and calculus step.
3. State where divisions, square roots, inverse maps or coordinate charts require nonzero denominators or branch choices.
4. Prove boundary and degenerate cases separately.
5. Mark any step that depends on a cited theorem.

### Gate C — Independent verification
Choose the right independent method:
- convex geometry: direct support minimization and exposed-face arguments;
- vector identities: coordinate expansion and invariant derivation;
- matrix/Lie algebra: direct multiplication, adjoint action and group identities;
- ODE: local Lipschitz estimates, continuation and invariant preservation;
- variational mechanics: independently recompute kinetic/potential energy and Euler–Lagrange equations;
- holonomy: derive the one-form, curvature and path integral independently;
- topology: define the path space and equivalence first, then prove invariance or construct a counterexample;
- numerical formula: exact error bounds, convergence/refinement and independent implementation.

### Gate D — Code correspondence
For each implemented expression:
1. map mathematical variables to code variables;
2. verify frame, sign, normalization and units;
3. test limiting and singular cases;
4. compare against an independent reference implementation;
5. document numerical error and solver dependence.

Code correspondence is a separate result from mathematical proof.

### Gate E — Literature and novelty
Search primary sources for the exact equation, theorem and hypotheses. Compare mathematical objects, not names. Record:
- same result and same assumptions;
- known result with a different presentation;
- known special case;
- genuinely stronger or different result;
- no match found (not proof of novelty).

### Gate F — Review and acceptance
A formula is marked verified only after all applicable gates pass. A new theorem additionally requires a complete proof, adversarial counterexample search, independent mathematical review, and an equation-level novelty assessment.

## 6. Formula families and exact proof order

### F0 — Global conventions and notation
Audit all frame conventions, cross-product matrices, `SO(3)`, `SE(3)`, spatial/body twists, quaternion ordering, Pauli basis, sign conventions, units, radii and time scalings. No later formula is accepted until its convention dependencies are frozen.

### F1 — Oloid construction and support geometry
Audit:
- both generating-circle equations and their placement;
- convex-hull definition;
- projected radii `ρ₁, ρ₂`;
- circle support minima `m₁, m₂`;
- support function and signed contact gap;
- discriminator `Δ=m₁−m₂`;
- point/segment exposed-face classification;
- tie-set identities, endpoint coordinates, segment direction and length `√3 r`.

Proof route: minimize the linear functional on each generating circle; prove the convex-hull exposed-face statement; explicitly handle vanishing projected radii and all sign arcs; derive the segment length without dividing by a possibly zero quantity.

### F2 — Pose kinematics and no-slip constraints
Audit:
- pose and body/world coordinate transforms;
- spatial twist and pose derivative;
- point-contact no-slip;
- segment endpoint compatibility `ω×d=0`;
- affine interpolation along the segment;
- contact-gap derivative and frame covariance.

Proof route: differentiate the world point (x=Rb+p), establish each identity from the frozen twist convention, and test invariance under a rigid change of world frame.

### F3 — Point/segment switching geometry
Audit:
- tie set `Σ`;
- regular-value / smooth-stratum argument;
- `∇Δ=−d`;
- `d·q=0`;
- `dΔ/dt=w·(q×d)`;
- segment-stratum tangency;
- transversal, grazing and (C^1)-compatible transitions.

Proof route: derive the discriminator gradient from the support formulas, prove non-vanishing on the tie stratum, and distinguish one-sided piecewise-(C^1) switching from a common continuous twist. This gate is a prerequisite for the new theorem.

### F4 — Reduced mechanical models
Audit each model independently:
- two-disk thin-lamina mass and inertia;
- homogeneous solid convex-hull volume, centre of mass and inertia;
- generalized inertia, potential and reduced Lagrangian;
- Euler–Lagrange equations;
- endpoint charts and signed continuation;
- normal reactions and friction-demand diagnostics.

Proof route: recompute integrals/tensors from the declared mass distribution, apply the parallel-axis theorem where appropriate, derive (L=T−V), and verify the Euler–Lagrange equation independently. Do not transfer results between the lamina and solid models.

### F5 — Regularized compliant contact
Audit:
- gap/penetration law;
- normal damping and positive-part functions;
- regularized tangential friction;
- finite-site force and torque sums;
- energy/dissipation identity;
- local Lipschitz conditions;
- quaternion norm preservation;
- growth bounds and global continuation.

Proof route: establish local Lipschitz continuity for the exact finite-site vector field, derive a valid growth bound, control rotational energy using SPD inertia, and apply a continuation theorem. State prominently that this does not prove well-posedness for exact set-valued rigid Coulomb contact.

### F6 — Frictionless impact/complementarity
Audit:
- contact Jacobians and normal velocities;
- effective mass matrix;
- restitution convention;
- complementarity problem;
- active-set enumeration and selection rules;
- degeneracy, redundant contacts and finite contact caps.

Proof route: derive impulse–velocity relations and complementarity from the declared frictionless impact assumptions. Prove only the properties justified for the finite implementation; do not claim universal uniqueness or frictional impact validity.

### F7 — Algebra, complex flow and SU(2) transport
Audit:
- Pauli multiplication and commutators;
- matrix representation and state action;
- `SU(2)` propagator;
- unitary/determinant preservation;
- adjoint/conjugation transport;
- inverse and endpoint factorization;
- quaternion/SU(2)/SO(3) conventions.

Proof route: direct matrix algebra and group identities. Separate standard representation theory from any model-specific coupling. Explicitly preserve the known inverse when the propagator is supplied.

### F8 — Winding and topological descriptors
Audit:
- normalized contact-axis definition;
- integral/degree formula;
- closure, planarity and nondegeneracy assumptions;
- homotopy invariance;
- numerical angle unwrapping and sampling limits;
- branch-specific zero-winding result.

Proof route: define the continuous map (S^1\to S^1) before using degree. Prove invariance only while the required hypotheses persist. Discrete samples cannot by themselves prove an integer degree.

### F9 — Local rolling connection and holonomy
Audit:
- exact support branch and chart;
- connection coefficients;
- decomposition into exact/gauge and non-exact parts;
- curvature and sign;
- rectangular holonomy;
- coordinate-edge integration;
- chart boundaries and branch transitions.

Proof route: derive the one-form from point no-slip on the declared chart, differentiate it to obtain curvature, integrate around an exact loop, and compare with an independent derivation. Do not call this a global contact connection.

### F10 — Segment-stratum orbit and holonomy
Audit:
- tie-set parameterization and four sign arcs;
- segment vector and its derivatives;
- first integral ((dy/d\tau)^2=2−7y^2−4y^4);
- normalized period (P=2\sqrt2 K(-1/8));
- horizontal lift and (SU(2)) cycle sign;
- exact translational integrand;
- angular-rate identity;
- quarter-cycle integral and four-lobe symmetry;
- exact vector ((40\pi/27,-8\pi\sqrt2/27,0));
- magnitude (8\pi\sqrt3/9), radius scaling, yaw covariance and reversal.

Proof route: derive each sign arc independently; verify the elliptic-integral parameter convention; independently derive the angular-rate identity and evaluate the translation integral; prove all four lobe contributions and frame transformations. Compare exact results with independent high-precision integration only as a secondary check.

### F11 — Hybrid path topology and homotopy
First re-prove the existing restricted theorem exactly as stated in v0.1.1:
- based orientation loops and quaternion lift;
- explicit (S^3) contraction;
- tie-set transversality and relative perturbation;
- finite isolated crossings;
- piecewise point-mode no-slip translation;
- (L^1) continuity and dominated convergence;
- endpoint displacement (D(s));
- two independent local rectangle holonomies;
- nonzero determinant and bounded correction widths;
- strict chart admissibility;
- complete (SE(3)) endpoint closure.

Then investigate the extension:
- positive-duration segment-flow arcs;
- admissible point-to-segment and segment-to-point junctions;
- piecewise-(C^1) versus globally (C^1) regularity;
- grazing and non-transversal contacts;
- multiple segment circuits and their holonomy;
- path equivalence with fixed complete pose endpoint;
- connected components and complete invariants;
- counterexamples to proposed classification maps.

Do not assume a segment arc can be inserted at an arbitrary point on the tie set. Its state must lie on an actual segment-flow integral curve and satisfy the transition law.

### F12 — Finite encodings, attacks and cryptographic claims
Audit finite-word maps, quantization, rounding, endpoint maps, approximation errors and attack algorithms as mathematical/computational objects. Preserve every documented NO-GO result. A finite attack on tested families is not a universal impossibility proof; a complicated endpoint map is not a hardness proof.

## 7. Theorem development: baseline and target

### 7.1 Baseline theorem already present

The v0.1.1 pairwise result for the winding-1 and winding-3 strict point-mode loops is the baseline theorem. The exact source is archived in this branch under:

`provenance/Publication-Cryptographic-Capabilities-v0.1.1/research/FULL_HYBRID_CONSTRAINED_HOMOTOPY_CLASSIFICATION.md`

It must be independently re-proved and its hypotheses retained verbatim before it is used as a lemma or cited result.

### 7.2 Main extension question

Determine whether the pairwise endpoint-preserving homotopy result extends to path families that include positive-duration segment-contact intervals, with all transitions satisfying a single explicit regularity convention.

A candidate target is:

**Hybrid Contact-Path Classification Theorem (working title only).** Under a precisely specified oloid support geometry, admissible twist law, transition regularity, and endpoint constraint, characterize the equivalence classes of all admissible point/segment hybrid paths, including positive-duration segment-flow arcs.

This is not yet a theorem statement. The final result may be a classification theorem, a restricted extension, or a counterexample showing that the proposed invariant set is incomplete.

### 7.3 Mandatory proof obligations

1. Define the hybrid path space `P` as an actual topological space.
2. Define the equivalence relation and fixed endpoint condition.
3. Prove the stratum decomposition and admissible transition conditions.
4. Characterize all segment-flow integral curves and their allowable endpoints.
5. Prove existence and continuity of any proposed path homotopies.
6. Derive the translation/rotation endpoint map along each stratum.
7. Prove proposed invariants are well-defined and invariant.
8. Prove completeness if claiming classification.
9. Search for counterexamples at degenerate, grazing, repeated-orbit and mixed-mode cases.
10. Compare the exact result with primary literature before claiming novelty.

## 8. Minimal high-quality diagram set

Use only diagrams that remove a genuine proof burden. Initial target: **three diagrams maximum**.

1. **Contact-strata diagram:** the two strict point strata, tie/segment stratum, discriminator sign, and allowed/forbidden transition types. It must distinguish a transversal point-to-point corner from a positive-duration segment arc.
2. **Hybrid path/homotopy diagram:** parameter square ((s,t)), fixed boundary collars, tie-set preimage, isolated crossing/fold structure, and endpoint correction loops. Use it to explain the transversality argument.
3. **Proof-dependency diagram:** support geometry → no-slip strata → segment-flow dynamics → endpoint/holonomy map → path-space invariants → theorem.

Diagram standards:
- vector SVG source, monochrome or restrained two-tone, consistent typography;
- labels, axes, arrows and all assumptions defined in the caption;
- no decorative 3D renderings in the proof;
- no diagram may be cited as evidence of an equation or theorem;
- generate diagrams from versioned source and keep them reproducible.

## 8.1 Versioned proof diagrams\n\n- [Figure 1 — Contact strata](figures/figure_01_contact_strata.svg)\n- [Figure 2 — Homotopy parameter square](figures/figure_02_homotopy_square.svg)\n- [Figure 3 — Proof dependency map](figures/figure_03_proof_dependencies.svg)\n\nThese are explanatory vector diagrams, not proof evidence.\n\n## 9. Execution order and deliverables

| Phase | Work | Deliverable | Exit condition |
|---|---|---|---|
| 0 | Freeze refs, source inventories, branch reconciliation | Audit report and provenance manifest | Every source file tied to a fixed commit |
| 1 | Extract all displayed/inline formulas and code equations | Complete formula ledger | Every occurrence has a stable ID and source location |
| 2 | Reconcile notation, signs, frames, domains | Convention and symbol dictionary | No unresolved convention conflict |
| 3 | Prove geometry and kinematics | F1–F3 proof dossiers | Independent derivations and edge-case checks |
| 4 | Prove mechanics and contact models | F4–F6 proof dossiers | Each model independently derived and scoped |
| 5 | Verify algebra, topology and local connections | F7–F9 proof dossiers | Exact assumptions and independent checks |
| 6 | Re-derive segment orbit and holonomy | F10 proof dossier | Exact identities plus independent high-precision check |
| 7 | Re-prove baseline homotopy theorem | Baseline proof dossier | Every lemma and endpoint correction verified |
| 8 | Extend or refute classification | New theorem/counterexample dossier | Complete proof or explicit obstruction |
| 9 | Literature and independent review | Novelty matrix and review log | Exact theorem compared with primary literature |
| 10 | Manuscript and release audit | Self-contained theorem paper | Reproducible, internally consistent, review-ready |

## 10. Quality controls

- Maintain an append-only correction log.
- Use exact rational/symbolic arithmetic where possible.
- Use interval arithmetic for delicate inequalities and determinant/chart bounds.
- Use at least one independent derivation for every central identity.
- Keep numerical tests separate from proof status.
- Add property-based and adversarial tests for code correspondence.
- Verify generated diagrams from source.
- Pin Python/dependency versions and exact commit IDs for computational evidence.
- Never rewrite the old publication branch to make its historical claims appear stronger.
- Never delete adverse results, failed approaches, attack reports, or counterexamples.
- No PR, merge, cherry-pick, tag, DOI, or source-branch edit is part of this plan.

## 11. Immediate next action

Start with Phase 1 on the three frozen source snapshots: extract every mathematical expression from all manuscripts, research notes, source modules, examples, benchmarks and tests; deduplicate identical expressions while retaining every occurrence; then populate the formula ledger before attempting to change or strengthen any theorem.
