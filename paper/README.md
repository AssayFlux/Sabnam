# SABNAM paper workspace

**Target software version:** 0.1.0 candidate  
**Branch:** Alpha  
**Publication status:** research-software manuscript draft; not peer reviewed

## Main manuscript and source documents

- [SABNAM mathematical manuscript draft](SABNAM_mathematical_manuscript_draft.md)
- [v0.1.0 software research note](SABNAM_v0.1.0_software_note.md)
- [Results and tables](RESULTS_AND_TABLES.md)
- [Reproducibility statement](REPRODUCIBILITY_STATEMENT.md)
- [Figure catalog](FIGURE_CATALOG.md)
- [Publication readiness checklist](PUBLICATION_READINESS_CHECKLIST.md)
- [Bibliography](references.bib)
- [Generated support-face figure](figures/generated/figure_01_support_face_modes.svg)
- [Generated segment-twist figure](figures/generated/figure_02_segment_twist.svg)
- [Generated compliant-refinement figure](figures/generated/figure_03_compliant_refinement.svg)
- [Figure provenance manifest](figures/generated/figure_manifest.json)
- [Complete mathematical reference](../research/SABNAM_COMPLETE_MATHEMATICAL_REFERENCE.md)
- [Test execution report](../research/TEST_EXECUTION_REPORT.md)
- [Numerical assessment report](../research/NUMERICAL_ASSESSMENT_REPORT.md)
- [Mathematical proof audit](../research/MATHEMATICAL_PROOF_AUDIT.md)
- [Literature and novelty audit](../research/LITERATURE_AND_NOVELTY_AUDIT.md)
- [Publication readiness assessment](../research/PUBLICATION_READINESS_ASSESSMENT.md)
- [Independent reviewer packet](../research/INDEPENDENT_REVIEW_PACKET.md)
- [Independent review response log](../research/INDEPENDENT_REVIEW_RESPONSE_LOG.md)

## Current evidence

The v0.1.0 candidate implementation snapshot 2d5aa8e9aeff97b7029b3c1ad28696c41fa9db23 passed GitHub Actions run 47605894403 on Python 3.10–3.13. Python 3.12 passed 196 tests, all 14 worked examples, the numerical benchmark campaign, SVG generation, source/wheel builds and Twine validation. The benchmark JSON and generated figures are archived in artifact 15969017279; the built source distribution and wheel are archived in artifact 15968918133.

The numerical study includes a fourth-order diagnostic for one smooth compliant-contact trajectory, a three-stiffness analytic RK4 sweep, and a rotated high-condition-number inertia accuracy loss. The paper explicitly limits these results to the tested parameter families.

## Publication boundary

The manuscript is a mathematical/computational research-software study, not a peer-reviewed original-theory paper. No generally new theorem has been established. SU(2)/Pauli/adjoint action, spatial twists and circle-map degree are established mathematics. The compliant ODE theorem is model-specific; the impact solver is finite-contact and frictionless. No cryptographic security claim is asserted. Physical specimen validation is explicitly out of scope.

A historical Git tag v0.1.0 points to an earlier source snapshot. The current candidate has not been tagged or published; no DOI or journal submission exists. Independent mathematical proof review and novelty assessment remain external requirements.


## v0.1.0 Mathematics Foundation publication update — 2026-12-06

The publication snapshot is maintained on `Publication/Mathmatics-Foundation/v0.1.0`; ongoing development remains on `Alpha`. The historical annotated `v0.1.0` tag targets commit `8795a5b1773968602f841c20062b2003764667de`, preserved on `Archive/pre-foundation-v0.1.0`. The new tag must be created on the final frozen publication commit after exact-head CI; the current connected GitHub tools cannot retarget annotated tags. The branch's full CI run 47608136308 passed on Python 3.10–3.13; Python 3.12 recorded 196 passing tests, all 14 examples, benchmark and figure generation, distribution build and Twine validation. See `research/TEST_EXECUTION_REPORT.md` for exact provenance.

v0.1.0 is the Mathematics Foundation, not a cryptographic product. The work is independent in authorship and development, while its mathematical ingredients are classified honestly as established theory, model-specific derivations, numerical evidence or open questions. No generally novel theorem, independent peer-review approval, hardness proof or post-quantum security claim is asserted. External proof and novelty review remain requested future gates; Zenodo is archival DOI infrastructure, not peer review.
