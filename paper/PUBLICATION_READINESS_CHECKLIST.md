# SABNAM Mathematics Manuscript — Publication Readiness Checklist

**Owner:** Md Safarujjaman  
**Working branch:** `Alpha`  
**Status:** Draft preparation; not submission-ready

This checklist is deliberately stricter than a software release checklist. Passing CI does not certify a mathematical proof, establish novelty, or validate a physical model.

## A. Mathematical correctness

- [x] Define the oloid as a specific convex hull of two congruent circles in perpendicular planes.
- [x] State the spatial-twist convention and frame consistently.
- [x] Derive the minimum support function.
- [x] State and prove the point/segment exposed-face classification for nonzero support directions.
- [x] State and prove the necessary-and-sufficient segment no-slip condition.
- [x] Separate point-contact kinematics from segment-contact kinematics.
- [x] State the standard (SU(2)) conjugation equation and its endpoint-memory limitation.
- [x] Define the contact-axis winding number only on closed, nondegenerate planar loops.
- [x] Derive and test the zero-winding result for the full signed two-contact chart cycle, with its physical-reachability limitation stated.
- [x] Distinguish the two thin-lamina and homogeneous-solid mass models.
- [ ] Independently verify every displayed algebraic simplification and sign convention.
- [ ] Have an independent mathematician check every proof line by line.
- [x] Derive and implement the signed two-sheet continuation of the same segment-contact support face.
- [x] Verify contact-point/support-face continuity and constant segment length across both chart boundaries.
- [x] Verify extended reduced energy and 3D pose/no-slip residuals for both declared mass models.
- [x] Derive and test pointwise signed-branch normal-reaction and Coulomb-friction diagnostics, including wrench closure and independent self-stress minimizer checks.
- [x] Derive exact pointwise unilateral normal-load speed intervals from the affine-gravity/quadratic-speed reaction decomposition.
- [ ] Establish continuous normal-reaction/friction feasibility over complete extended trajectories and compare against measured material friction.
- [ ] Derive any distinct point-contact or impact mode transition; do not conflate it with the same-segment signed continuation.

## B. Novelty and prior art

- [x] Cite the primary oloid rolling paper by Kuleshov et al. (2011).
- [x] Attribute the known (AB=\sqrt3R) contact-segment length.
- [x] Attribute the homogeneous-solid inertia tensor to Huisman (2026).
- [x] Identify geometric-phase/nonholonomic prior art: Kelly & Murray (1995) and Montgomery (1991).
- [ ] Compare the signed contact-axis reconstruction equation explicitly with the connection/holonomy formulations in those sources.
- [x] Identify the Pauli, (SU(2)), conjugation, rigid-body twist and circle-degree constructions as standard.
- [ ] Compare each theorem and formula with the exact statements and page/equation numbers in the primary sources.
- [ ] Search zbMATH Open, MathSciNet (if available), arXiv and relevant journal indexes for equivalent or stronger results.
- [ ] Compare with geometric mechanics, rolling constraints, Lie-group actions, holonomy and nonholonomic mechanics.
- [ ] Obtain an independent specialist's written assessment of whether any theorem is genuinely new.
- [ ] If no new result survives, retitle and submit only as an expository/computational or software contribution.

## C. Mechanics and numerical evidence

- [x] Keep the mass idealizations separate and state their assumptions.
- [x] Test reduced inertia derivatives against finite differences.
- [x] Test RK4 energy-drift refinement.
- [x] Test both-contact no-slip and support-plane residuals on the implemented open branch.
- [x] Test quaternion normalization and pose refinement.
- [x] Compare the scalar friction self-stress minimizer with an independent dense grid.
- [x] Extend the reduced two-segment branch through its square-root chart edge using a signed support coordinate; test both contact gaps and no-slip constraints.
- [ ] Establish reaction/friction feasibility across the full signed branch.
- [ ] Derive and validate any distinct hybrid unilateral contact/impact/stick-slip modes and reset maps.
- [ ] Recover the exact mass/inertia and initial-condition metadata for a quantitative ENOC comparison, or explicitly document why it cannot be recovered.
- [ ] Obtain independent numerical benchmark data and report uncertainty-bounded errors.
- [ ] Obtain measured specimen properties, friction data and calibrated motion-capture trajectories for experimental validation.

## D. Computational reproducibility

- [x] Keep source, tests and worked examples in the repository.
- [x] Run CI on Python 3.10–3.13.
- [x] Build source and wheel distributions and validate metadata in CI.
- [x] Document the code-to-equation-to-test traceability.
- [ ] Pin and record the exact dependency/environment versions used for the final paper figures.
- [ ] Generate all manuscript figures and tables from versioned scripts.
- [ ] Archive the exact source commit and the manuscript source together.
- [ ] Add a version-specific Zenodo DOI only after the archive is published.

## E. Submission package

- [x] Create a full mathematical/computational manuscript draft.
- [ ] Finalize title, abstract and contribution statement after the novelty decision.
- [ ] Add MSC2020 classifications and specialist keywords after the target journal is selected.
- [ ] Apply the target journal's LaTeX class and bibliography style.
- [ ] Include a data/code availability statement and exact software version.
- [ ] Check all references, page ranges, DOI/arXiv identifiers and permissions.
- [ ] Obtain independent proofreading and mathematical review.
- [ ] Submit only after all mandatory gates above are resolved or transparently scoped out.

## Current decision

The manuscript is a useful, auditable draft, but it is **not yet ready to be represented as an original mathematical research article**. The most important blockers are independent proof review, equation-level novelty comparison, a validated contact-mode transition, and independent benchmark/experimental evidence. The author can still publish a carefully scoped expository or computational note if no original theorem is established.
