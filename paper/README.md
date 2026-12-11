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


## Current archive and rights policy — 2026-12-06

The maintained development branch is `Alpha`; the Zenodo deposit source is the separate `Publication/Mathmatics-Foundation/v0.1.0` branch after its exact-head verification. Copyright © 2026 Md Safarujjaman. All rights reserved. No general reproduction, modification, redistribution or commercial-use license is granted. See the repository `LICENSE` and `RIGHTS_AND_REUSE.md`. The project is not MIT-licensed or OSI-approved open source. Physical-object testing is explicitly out of scope.


## Alpha cryptography research update — 2026-12-07

Alpha now contains a bounded finite rolling-path endpoint experiment with a canonical 168-byte encoding, a rational approximation-error guard, and exhaustive small-instance attack tooling. The six-control mixed-axis census produced 6, 22 and 46 distinct endpoints from 6, 36 and 216 words at lengths 1–3; adjacent-axis reduction leaves 6, 30 and 126 normal forms. The 234-test Python 3.10–3.13 CI matrix passed on the research snapshot. This is preliminary negative cryptanalysis, not a security result. No cryptographic primitive, hardness reduction or post-quantum security is established.

- [Finite rolling-path encoding specification](../research/FINITE_ROLLING_PATH_ENCODING_ALPHA.md)
- [Finite endpoint attack report](../research/FINITE_ENDPOINT_ATTACK_REPORT_ALPHA.md)
- [Cryptography research programme](../research/CRYPTOGRAPHY_RESEARCH_PROGRAM_ALPHA.md)
- [Attack baselines and census tooling](../research/CRYPTOGRAPHY_ATTACK_BASELINES_ALPHA.md)
- [Current Alpha test execution evidence](../research/TEST_EXECUTION_REPORT.md)

This development work is not part of the canonical v0.1.0 publication snapshot and does not modify the Publication branch.

## Shared research records

- [Cryptographic potential assessment](../research/CRYPTOGRAPHIC_POTENTIAL_ASSESSMENT.md)
- [Proof and claim register](../research/PROOF_AND_CLAIM_REGISTER_v0.1.0.md)
- [Bibliography verification](../research/BIBLIOGRAPHY_VERIFICATION.md)
- [Mathematical foundation dossier](../research/PUBLICATION_FOUNDATION_v0.1.0.md)

These shared research records are now present on Alpha as well as the canonical publication branch. The Vancouver manuscript and release-specific materials remain maintained on the publication branch.


## Current thesis candidate

The current Vancouver-style thesis master is maintained separately at [thesis/mathematics-foundation/SABNAM_Vancouver_Thesis.md](../thesis/mathematics-foundation/SABNAM_Vancouver_Thesis.md). The canonical author declarations are in [AUTHOR_DECLARATIONS.md](AUTHOR_DECLARATIONS.md). The candidate has not passed independent proof review, exact-head CI, or final DOCX/PDF visual inspection; see [the publication-readiness audit](../research/PUBLICATION_READINESS_AUDIT_2026-12-11.md).
