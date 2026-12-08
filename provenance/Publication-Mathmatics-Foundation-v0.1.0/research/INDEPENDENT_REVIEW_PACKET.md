# SABNAM v0.1.0 — Independent Review Packet

**Candidate branch:** Alpha  
**Package version:** 0.1.0  
**Review status:** reviewer not yet engaged; this packet is prepared for external use  
**Scope:** mathematical and computational research only

## 1. Review requested

An independent mathematical-mechanics reviewer is requested to evaluate the accuracy, scope and novelty of the current SABNAM research-software manuscript. The reviewer should not assume that a result is novel because it is implemented in this repository.

## 2. Materials to inspect

1. Manuscript: paper/SABNAM_mathematical_manuscript_draft.md
2. Complete mathematical reference: research/SABNAM_COMPLETE_MATHEMATICAL_REFERENCE.md
3. Mathematical proof audit: research/MATHEMATICAL_PROOF_AUDIT.md
4. Literature and novelty audit: research/LITERATURE_AND_NOVELTY_AUDIT.md
5. Numerical assessment: research/NUMERICAL_ASSESSMENT_REPORT.md
6. Source/equation/test traceability: research/IMPLEMENTATION_TRACEABILITY.md
7. Test and build evidence: research/TEST_EXECUTION_REPORT.md
8. Benchmark source and manifest: benchmarks/run_benchmarks.py and benchmarks/benchmark_manifest.json

## 3. Mathematical questions

### A. Oloid support geometry
- Independently derive the support minimum for the convex hull of the two declared perpendicular generating circles.
- Verify all sign conventions, zero-projection cases and the point/segment exposed-face classification.
- Check the constant segment length derivation and its relation to prior oloid literature.
- Identify degeneracies or counterexamples outside the stated support-direction domain.

### B. Segment no-slip compatibility
- Independently derive necessity and sufficiency of the endpoint condition.
- Verify the spatial-twist convention and the statement that angular velocity is parallel to the segment.
- Confirm that the result is kinematic only and does not determine time evolution or contact forces.

### C. Reduced mechanics
- Re-derive the thin-lamina and homogeneous-solid inertia and reduced Lagrangian equations independently.
- Verify the declared mass distributions, configuration coordinate, contact branch, potential and units.
- Identify any hidden assumptions or incorrect differentiations.

### D. Compliant finite-site ODE
- Check local Lipschitz continuity of every regularized force term.
- Check the global growth bound, quaternion norm preservation and Gronwall continuation argument.
- Verify the energy-dissipation statement and all parameter hypotheses.
- State explicitly whether the theorem is a standard ODE application or contains any genuinely new result.
- Do not generalize it to exact set-valued rigid Coulomb contact.

### E. Frictionless impact LCP
- Verify the Delassus matrix, Newton restitution complementarity formulation and energy identity.
- Examine redundant contact rows and deterministic active-set tie-breaking.
- Assess the solver's stated finite contact cap and whether any existence/uniqueness claim is too broad.
- Do not treat it as a general frictional or persistent-contact solver.

### F. SU(2) transport and connection identifiability
- Verify the standard Pauli/SU(2)/SO(3) identities and endpoint-factorized transport.
- Assess whether the manuscript correctly states the information lost by endpoint conjugation.
- Check the affine-space argument for connection underdetermination.
- Identify any statement incorrectly presented as new.

## 4. Novelty and literature review

Please compare exact equations and theorem statements with primary sources, especially oloid rolling/contact literature, geometric mechanics, convex support theory, Lie group/SU(2) representation theory, ODE well-posedness and complementarity mechanics.

The current author-side conclusion is conservative: no generally new theorem is presently claimed. The candidate contribution is a reproducible mathematical/computational software synthesis with explicit model boundaries. Please identify any narrower result that might be original, or confirm that the work should be presented as expository/computational software research.

## 5. Required reviewer deliverable

A written report should include:
- proof-by-proof verdict (correct, correct with changes, incorrect, or unclear);
- exact equation numbers and page/section references;
- counterexamples and missing hypotheses;
- prior-art references for overlapping claims;
- a novelty opinion with reasons;
- recommended manuscript positioning;
- any required code or benchmark corrections.

Please disclose relevant conflicts of interest and whether the review was independent of the author's derivations.

## 6. Scope exclusions and claims not requested

Physical specimen validation, material characterization, traction calibration and experiments are explicitly out of scope. No cryptographic primitive, hardness proof or post-quantum security claim is being submitted for review.

## 7. Review status

No external reviewer has been engaged or has approved this work. This packet is a request template only. The publication-readiness record must remain open until an actual written review is received and its recommendations are addressed.
