# SABNAM — Publication Readiness Assessment

**Assessment date:** 2026-12-06  
**Author:** Md Safarujjaman  
**ORCID:** 0009-0003-0132-332X  
**Candidate branch:** `Publication/Mathmatics-Foundation/v0.1.0`  
**Candidate version:** 0.1.0  
**Rights:** Copyright © 2026 Md Safarujjaman. All rights reserved.

## Current decision

The v0.1.0 publication candidate consolidates updated package metadata, Zenodo software metadata, Citation File Format metadata, a Vancouver-style thesis-format research preprint, and a manual Zenodo preprint metadata template. Zenodo assigned deposit DOI [10.5281/zenodo.24889743](https://doi.org/10.5281/zenodo.24889743) during upload; the record's publication state and DOI landing-page resolution must be confirmed separately. The final `v0.1.0` tag must point to the exact audited publication commit after exact-head CI. The v0.1.0 candidate must not be tagged or deposited as a frozen source snapshot until its own exact-head CI, distribution build, Twine check, PDF inspection, and checksum generation are complete.

The manuscript is a research preprint. It is not a peer-reviewed thesis, journal article, or independently reviewed mathematical work. Zenodo is an archive and DOI service, not a peer-review process.

## Mathematical and computational scope

The manuscript includes: oloid convex-hull support geometry; point/segment exposed-face classification; the known √3R contact-segment length; spatial-twist point and segment no-slip constraints; published one-parameter oloid kinematics and contact trajectories; separate thin-lamina and homogeneous-solid reduced Lagrangian models; endpoint-regularized signed continuation; a two-contact reaction/friction-demand diagnostic; supplied-wrench Newton–Euler mechanics; a finite-site regularized compliant-contact ODE and its model-scoped global existence-and-uniqueness proof; a finite-contact frictionless impact LCP; Pauli-basis/SU(2) transport; contact-axis winding; fourteen executable examples; numerical diagnostics and reproducibility commands.

## Claims and exclusions

- Oloid geometry and published rolling relations are prior art.
- The homogeneous-solid oloid inertia tensor is attributed to Huisman (2026), arXiv:2603.15145.
- The SU(2) conjugation is standard representation theory and is efficiently invertible when the propagator is known.
- The contact-axis winding is the standard degree of a circle map under closed-loop, continuity, planarity and nondegeneracy assumptions.
- The compliant-contact theorem applies only to the stated finite-site regularized vector field.
- The impact LCP is finite-contact, frictionless and instantaneous.
- No generally novel theorem has passed independent novelty review.
- No general rigid Coulomb hybrid solver, unique physical SU(2) connection, cryptographic primitive, hardness reduction or post-quantum security result is claimed.
- Physical specimen testing, laboratory measurement, specimen characterization, traction calibration and experimental validation are explicitly outside scope and are not publication blockers.

## Metadata and rights

Package name is normalized to `sabnam`; package version, runtime version, `CITATION.cff`, and Zenodo software metadata are synchronized to 0.1.0. The source-distribution manifest explicitly includes code, tests, examples, benchmarks, scripts, research documents, paper sources, figures, README, citation and rights files.

The proprietary/source-available All Rights Reserved notice remains authoritative. For public Zenodo access, set access to Open for reading and select Other/Closed custom rights, using the exact name `SABNAM — All Rights Reserved`. Include `LICENSE` and `RIGHTS_AND_REUSE.md`; do not choose an open-source or Creative Commons license. Verify the final Zenodo preview manually.

## Release gates

1. Run exact-head CI on the final v0.1.0 candidate branch.
2. Confirm all configured Python jobs, tests, fourteen examples, benchmark and figure generation, source/wheel build, and Twine validation.
3. Generate and visually inspect the final PDF; check all numbered citations against the Vancouver list.
4. Create a source archive from the exact v0.1.0 tag only after the tag is created on the verified head.
5. Generate SHA-256 checksums and retain CI/artifact provenance.
6. Inspect Zenodo metadata, files, access and custom rights preview before publishing.
7. Confirm that DOI 10.5281/zenodo.24889743 is the version-specific DOI for this exact deposit (not merely a concept DOI), and verify the public landing page after publication.

## Existing v0.1.0 record

The previously verified annotated `v0.1.0` tag points to commit `the earlier pre-synchronization commit`. The v0.1.0 candidate is a subsequent revision and must receive its own tag and exact-head CI. Never move the v0.1.0 tag to represent these new files.


## Zenodo DOI assignment — 2026-12-06

The maintainer supplied the version DOI **10.5281/zenodo.24889743** as the identifier assigned by Zenodo during upload. This DOI is recorded in the repository README, Citation File Format metadata and manuscript front matter. The DOI was not independently resolved by the available lookup at the time of this edit; therefore, do not claim the record is publicly published until its Zenodo landing page is confirmed. If Zenodo also displays a concept DOI, keep it distinct from this version-specific DOI.
