# SABNAM — Three-Stage Research and Development Roadmap

**Project:** AssayFlux/Sabnam  
**Official expansion:** Spatial Algebra and Bidirectional Nonlinear Analytical Mechanics  
**Owner / researcher:** Md Safarujjaman  
**Controlled branch:** `Alpha`  
**Plan revision:** 1.0  
**Plan date:** 2026-12-05  
**Current active stage:** Stage 2 — Original Theory and Physical Validation (blocked at physical-evidence gate)  
**Status:** Active plan; completion is evidence-gated

---

## 1. Purpose and governance

This document is the canonical execution plan for SABNAM. It coordinates the mathematical research, software engineering, numerical verification, physical investigation, publication work and conditional security research.

The programme has exactly three major stages. Work may be prepared in parallel when useful, but a later stage cannot be declared complete until its entry conditions and evidence gates are met.

### Non-negotiable rules

1. Work on the `Alpha` branch only unless the researcher explicitly changes this rule.
2. Inspect the live branch and commit before making changes.
3. Define the mathematical model and assumptions before implementing it.
4. Keep different physical models separate; do not transfer theorems between models without proof.
5. Distinguish implementation, numerical evidence, analytic proof, independent benchmark, physical experiment and independent review.
6. A passing test suite or CI run is not proof of novelty, physical validity or cryptographic security.
7. Do not describe a result as original until related work has been compared and the claim has survived independent review.
8. Preserve negative results, counterexamples, limitations and unresolved questions.
9. Update the relevant documentation in the same milestone as code changes.
10. Do not make quantum-resistance, unbreakability or infeasible attack-time claims without a defensible formal security argument.

---

## 2. Stage overview

| Stage | Name | Main outcome | Gate |
|---|---|---|---|
| 1 | Mathematical and Computational Foundation | A precise, tested and reproducible mechanics framework | Model, implementation, numerical and proof obligations documented and independently checkable |
| 2 | Original Theory and Physical Validation | A physically justified model and a defensible original mathematical result, if one exists | Measurements, proof, literature comparison and independent review |
| 3 | Security Research and Release | A formally specified cryptographic candidate, only if a defensible hard problem emerges | Formal security analysis, attack evaluation and independent cryptanalysis |

A stage can conclude with a documented negative result or a finding that a proposed direction is not viable. The plan does not require a predetermined positive discovery.

---

# Stage 1 — Mathematical and Computational Foundation

**Objective:** Establish a mathematically coherent and numerically dependable reference framework for oloid geometry, rigid-body mechanics, contact and internal-state transport.

## 1.1 Work packages

### S1.1 — Mathematical model and conventions
- Audit the definitions of the oloid convex body, support function, signed gap and active support set.
- Fix body/world frames, spatial/body twist conventions, units, sign conventions and degeneracy handling.
- Keep the two-lamina assembly and homogeneous solid convex-hull mass models distinct.
- Maintain the standard SU(2)/SO(3) action as a baseline, not as a novelty claim.
- State precisely which results are kinematic, dynamic, algebraic or merely diagnostic.

**Deliverables:** corrected equations and conventions in the mathematical architecture, foundation notes and manuscript.

### S1.2 — Contact and hybrid mechanics
- Preserve the existing regularized finite-site compliant ODE as its own continuous-time model.
- Preserve the existing finite-contact frictionless Newton-restitution simultaneous-impact resolver as a separate instantaneous reset model.
- Specify the target rigid-contact solution concept before implementing it.
- Develop persistent rigid contact and event localization.
- Formulate frictional impacts and persistent friction with explicit stick/slip modes and admissibility conditions.
- Define deterministic handling of redundant contacts without confusing an algorithmic tie-break with physical uniqueness.
- Investigate contact-mode transitions, contact loss, grazing and possible Zeno behaviour.

**Deliverables:** model specification, solver architecture, implementation, analytic test cases and explicit scope/limitations.

### S1.3 — Numerical reliability
- Add scale-invariance and dimensional-consistency tests for geometry, contact and impact calculations.
- Add randomized/property-based tests over valid states and degenerate boundary cases.
- Compare rigid-impact solutions against an independent small-system oracle or independently derived cases.
- Test quaternion sign invariance, rotation-distance error control and normalization.
- Document accepted/rejected trial statistics and the meaning of maximum-error diagnostics.
- Perform step-size and tolerance refinement studies.
- Track energy, momentum, contact residuals, complementarity residuals and constraint drift.
- Add numerical failure diagnostics and reproducible benchmark settings.

**Deliverables:** test suite, independent reference cases, benchmark reports and numerical reliability record.

### S1.4 — Model-specific mathematical results
- Retain the existing global existence-and-uniqueness theorem only for the stated regularized compliant finite-site ODE.
- State the frictionless impact energy result only for the implemented Newton-restitution complementarity model.
- Prove any additional statements only under fully specified hypotheses.
- Analyse whether the chosen rigid frictional model has existence, uniqueness, selection or non-uniqueness properties.
- Record counterexamples and limits of each theorem.

**Deliverables:** proof notes with assumptions, lemmas, propositions, proof dependencies and explicit non-claims.

### S1.5 — Documentation and reproducibility
- Keep README, MASTERPLAN, research plan, mathematical architecture, completion dossier, validation gates and manuscript synchronized.
- Add derivations, diagrams, worked examples and references only when they accurately reflect the implementation and evidence.
- Maintain a traceability map from equations to source modules, tests and documents.
- Record the exact commit and CI run for each completed engineering milestone.

**Deliverables:** coherent documentation set and reproducible release-candidate evidence bundle.

## 1.2 Existing baseline entering Stage 1

Already present in the repository (subject to continued audit):
- Oloid support geometry and contact-face classification.
- Point/segment no-slip kinematic reduction.
- Reduced dynamics for two explicitly different mass models.
- Newton–Euler baseline and contact reaction diagnostics.
- Standard complex (2\times2) matrix and Pauli-coordinate operations.
- Standard SU(2) lift and unitary-conjugation transport.
- Regularized finite-site compliant 3-D contact ODE with a model-specific well-posedness proof.
- Adaptive RK4 step-doubling and refinement diagnostics.
- Finite-contact frictionless simultaneous Newton-impact LCP solver.

These components do not collectively constitute a complete general rigid hybrid mechanics engine.

## 1.3 Stage 1 exit criteria

Stage 1 is complete only when all applicable criteria below are met:

- [ ] Model definitions, units, conventions and domains are internally consistent.
- [ ] Compliant, rigid-impact and future frictional models are explicitly separated.
- [ ] Persistent contact, event handling and the selected friction model are implemented or explicitly excluded by a justified scope decision.
- [ ] Scale, degeneracy, quaternion and complementarity tests pass.
- [ ] Independent solver reference cases agree within documented tolerances.
- [ ] Numerical refinement and conservation/residual diagnostics are reproducible.
- [ ] Every theorem is linked to its exact model and assumptions.
- [ ] Documentation, examples, diagrams, manuscript and source traceability agree.
- [ ] CI passes on the exact final Stage 1 commit.
- [ ] Remaining external-validation and novelty obligations are clearly handed to Stage 2.

**Stage 1 does not require** a specimen-specific traction law, a unique physical SU(2) connection, a novel theorem cleared by independent review, or a cryptographic primitive. Those belong to Stage 2 or Stage 3.

---

# Stage 2 — Original Theory and Physical Validation

**Objective:** Determine whether SABNAM supports a genuinely distinct mathematical contribution and whether its proposed mechanics and internal coupling correspond to a measurable physical system.

## 2.1 Work packages

### S2.1 — Specimen characterization
- Select and document the actual oloid specimen.
- Measure generating geometry, mass, centre of mass and inertia-relevant dimensions.
- Document material, surface finish, roughness and manufacturing tolerances.
- Record the support surface and environmental conditions.
- Define calibrated motion and force measurement procedures.

### S2.2 — Contact constitutive law
- Identify the contact regime and relevant material parameters.
- Measure or estimate normal compliance, damping and friction under controlled conditions.
- Determine whether a distributed traction law is required instead of a finite-site approximation.
- Fit parameters on calibration data and evaluate predictions on held-out runs.
- Report uncertainty, sensitivity and the range of validity.

### S2.3 — Physical internal-state coupling
- Identify a real internal degree of freedom or a defensible geometric/variational/symmetry principle.
- Derive the candidate SU(2) connection or other coupling from that principle.
- Establish gauge conventions and distinguish gauge-dependent quantities from observables.
- Analyse curvature and holonomy only after the connection is defined.
- Demonstrate that the coupling is not an arbitrary term selected for mathematical appearance.
- If physical data do not determine a unique connection, report the remaining equivalence class or underdetermination.

### S2.4 — Original theorem and novelty review
- State a narrow theorem with exact hypotheses and conclusion.
- Compare it against oloid rolling, geometric mechanics, Lie groups, connections, holonomy, matrix flows and relevant contact mechanics.
- Search for counterexamples and equivalent formulations.
- Obtain independent proof review and independent literature/novelty assessment.
- Publish a negative or equivalence result if no distinct theorem survives.

### S2.5 — Independent physical validation
- Compare predicted motion, contact geometry, forces and internal observables against calibrated measurements.
- Separate calibration and held-out validation data.
- Quantify uncertainty and sensitivity.
- Reproduce the analysis from raw data and versioned scripts.
- Record deviations and model failures without tuning away unexplained discrepancies.

### S2.6 — Research publication
- Prepare a full mathematical/physical manuscript with definitions, assumptions, proofs, related work, methods, uncertainty, limitations and reproducibility materials.
- Obtain independent review before presenting a result as original or experimentally validated.
- Archive the exact reviewed code, data, metadata and manuscript snapshot.

## 2.2 Stage 2 exit criteria

- [ ] Specimen geometry and material properties are documented with measurement uncertainty.
- [ ] The selected traction/contact law is justified and calibrated, or a documented reason explains why it is not identifiable.
- [ ] The proposed internal coupling is derived from a stated principle and its gauge/physical meaning is clear.
- [ ] Any theorem has a complete proof and explicit hypotheses.
- [ ] Related work and novelty have been independently reviewed.
- [ ] Physical predictions are compared with independent held-out measurements.
- [ ] The manuscript and reproducibility archive match the reviewed evidence.

A genuinely new theorem is not guaranteed. If no new result survives review, Stage 2 must state that conclusion accurately rather than manufacture novelty.

---

# Stage 3 — Security Research and Release

**Objective:** Evaluate whether any rigorously defined SABNAM-derived mathematical problem can support a secure cryptographic construction. This stage is conditional: mechanics and geometric complexity do not automatically produce cryptographic hardness.

## 3.1 Work packages

### S3.1 — Computational problem definition
- Define finite inputs, outputs, encoding, parameter family and success condition.
- Specify correctness and efficient verification.
- Establish whether the problem is distinct from known group, matrix, lattice, isogeny, coding or other computational problems.
- Determine whether the mechanics model contributes anything essential or is merely an inefficient encoding.

### S3.2 — Threat model and assumptions
- Define classical and quantum adversaries, resources, oracle access and security goals.
- State the exact hardness assumption.
- Seek a reduction from a well-studied problem where possible.
- If no reduction exists, label the assumption as new and unproven.
- Analyse structural, algebraic, statistical, side-channel and implementation attacks.

### S3.3 — Cryptographic construction
- Specify key generation, encapsulation/encryption, decapsulation/decryption, authentication and failure behaviour as appropriate.
- Prove correctness.
- Define IND-CPA/IND-CCA or other relevant goals where applicable.
- Select parameters from concrete attack estimates, not intuition or claimed astronomical times.
- Compare performance and security with established post-quantum standards.

### S3.4 — Implementation and independent cryptanalysis
- Build a reference implementation only after the mathematical construction is stable.
- Use constant-time and memory-safe implementation practices where relevant.
- Test malformed inputs, fault behaviour, randomness, key lifecycle and protocol integration.
- Obtain independent cryptanalysis and implementation audit.
- Do not recommend real-world deployment before review and standardization-level scrutiny.

### S3.5 — Publication and release
- Publish the precise problem, construction, assumptions, reductions, attack analysis and limitations.
- Release reproducible code, test vectors, parameters and benchmark data.
- Version and archive the exact reviewed snapshot.
- Clearly label research prototypes and prohibit unsupported post-quantum claims.

## 3.2 Stage 3 exit criteria

- [ ] Finite computational problem and security goals are fully specified.
- [ ] Correctness is proved.
- [ ] Security argument is rigorous under explicit assumptions.
- [ ] Classical and quantum attack analyses are independently reviewed.
- [ ] Parameters have defensible concrete security estimates.
- [ ] Implementation and protocol audits are complete.
- [ ] Independent cryptanalysis has been performed.
- [ ] Publication and release claims match the actual evidence.

If no defensible hardness basis emerges, the correct outcome is to publish the negative result and not create or market a cryptographic system.

---

## 4. Cross-stage document maintenance

| Document | Maintenance responsibility |
|---|---|
| `README.md` | Concise current status, scope, quick links and evidence summary |
| `MASTERPLAN.md` | Long-term research architecture and historical decisions |
| `research/RESEARCH_PLAN.md` | Detailed research questions and work packages |
| `research/VALIDATION_AND_MILESTONE_GATES.md` | Evidence levels, acceptance tests and gate decisions |
| `research/IMPLEMENTATION_TRACEABILITY.md` | Equation-to-code-to-test-to-document mapping |
| `research/STEP_1_MECHANICS_COMPLETION.md` | Stage 1 engineering record; update as work is completed |
| `paper/SABNAM_mathematical_manuscript_draft.md` | Scientific claims and derivations; never use as a substitute for proof review |
| `CITATION.cff` and `.zenodo.json` | Metadata synchronized only with the exact archived software snapshot |

### Documentation freshness rules

1. Every implementation milestone updates the completion record, traceability map, tests/benchmark references and README summary.
2. Every mathematical change updates the architecture and relevant proof note before being described as a result.
3. Every validation result records data provenance, parameter set, commit, environment and uncertainty.
4. Every release updates citation/archive metadata to match the actual released contents.
5. Historical records remain historical; do not rewrite them to imply later work existed earlier.
6. The roadmap is the canonical three-stage plan. Other documents may summarize it but must not introduce conflicting stage names or completion claims.

---

## 5. Current status snapshot — 2026-12-05

**Completed:** Stage 1 — internal software/documentation baseline, subject to the exact-commit CI result. **Next active stage:** Stage 2 — Original Theory and Physical Validation. External solver review and physical validation remain explicit evidence obligations.

**Known implemented foundation:** compliant finite-site contact ODE, adaptive RK4 step-doubling/refinement diagnostics, and finite-contact frictionless simultaneous-impact reference solver, alongside the earlier oloid geometry, reduced dynamics and matrix transport components.

**Stage 1 internal close-out deliverables:**
1. Randomized one-contact analytic effective-mass oracle tests.
2. Mass/inertia covariance tests over factors from 10^-9 to 10^9.
3. Quaternion-antipode regression and corrected adaptive-integrator documentation.
4. Explicit separation of compliant persistent contact and instantaneous frictionless impact.
5. Updated completion, validation, traceability and numerical-remediation records.

**Outstanding evidence (not claimed complete):** external independent multi-contact solver comparison, near-singular active-set conditioning review, stiff-ODE reference comparison, independent proof review and specimen experiment.

**Not yet established:** complete rigid frictional hybrid solver; specimen-calibrated traction; unique physical SU(2) connection; independent physical validation; independently reviewed novelty; cryptographic construction or hardness proof.

**Last known repository baseline before this plan update:** branch `Alpha`, commit `6e59779ee78727bd42ef0cfcbf53bb87dcacf0c4`. The plan-update commit and its CI result must be recorded after this document is committed.

---

## 6. Decision log

| Date | Decision |
|---|---|
| 2026-12-05 | Consolidate the programme into three gated stages: foundation; original theory/physical validation; conditional security research. |
| 2026-12-05 | Keep mechanics and cryptographic claims separate. No hardness or quantum-resistance claim follows from the current geometry or matrix transport. |
| 2026-12-05 | Maintain `Alpha` as the controlled working branch. |


## 7. Stage 1 close-out decision — 2026-12-05

The Stage 1 internal reference-foundation gate is closed. The close-out includes randomized single-contact impact comparisons against an independently derived effective-mass formula, mass/inertia covariance tests over nine orders of magnitude, quaternion antipode invariance regression, clarified adaptive error-statistic semantics, and synchronized scientific documentation.

The scope decision is explicit: the regularized compliant ODE is the persistent-contact continuous-time reference; the frictionless Newton-restitution LCP is an instantaneous rigid-impact reference. A general rigid Coulomb hybrid solver, exact static friction, full stick/slip event handling and specimen-specific traction are not claimed as implemented.

The exact-commit CI result is the final software gate. External multi-contact solver comparison and independent proof review remain quality-assurance obligations; physical characterization and held-out experiment are Stage 2. Stage 2 may proceed, but none of those open obligations may be represented as completed.


## 8. Stage 2 evidence status — 2026-12-05

The Stage 2 theoretical assessment is consolidated in [research/STAGE_2_COMPLETION_DOSSIER.md](research/STAGE_2_COMPLETION_DOSSIER.md). The present mathematical result is an underdetermination finding: oloid geometry and ideal contact constraints do not select a unique additional SU(2) connection. The existing endpoint-conjugation model is standard and does not independently retain contact-path history. The targeted prior-art audit does not establish a new theorem.

Stage 2 is **not complete**. The repository contains no measured specimen properties, contact/friction data, calibrated 3-D trajectories, raw marker tracks, held-out runs or independent review reports. Empty intake templates are available in `experiments/stage2/`. No synthetic values may be represented as measurements.

**Gate decision:** S2-A has a preliminary targeted audit; S2-B specimen characterization, S2-C traction calibration and S2-F physical validation are blocked on real data; S2-D physical connection is not identified; S2-E novelty clearance is not achieved; S2-G publication as a novel validated theory is not ready. Stage 3 remains conditional.
