# SABNAM — Zenodo Release Checklist

**Author:** Md Safarujjaman  
**ORCID:** https://orcid.org/0009-0003-0132-332X  
**Version:** 0.1.0  
**Publication source:** `Publication/Mathmatics-Foundation/v0.1.0`  
**Latest pre-synchronization source head:** `e3baf47667d3e5cc8cfa4fbffc2c9d2865941316`  
**Latest exact-head CI:** [47616860739](https://github.com/AssayFlux/Sabnam/actions/runs/47616860739) — all four Python matrix jobs passed  
**Final synchronization:** new exact-head CI required after this commit

## Release decision

This is the canonical publication branch and the sole Zenodo source. Its latest pre-synchronization head passed exact-head CI run 47616860739 (all four Python jobs). The final documentation synchronization commit must receive its own exact-head run and the resulting artifacts must be inspected. Earlier CI does not validate later commits.

## License and copyright

Copyright © 2026 Md Safarujjaman. All rights reserved. SABNAM is proprietary, source-available material. Public access is for reading and evaluation only; reuse requires prior written permission, subject to statutory exceptions and separate third-party licenses. It is not MIT licensed and is not OSI-approved open source. Set Zenodo's license to the closed/other option (`other-closed`) and include `LICENSE` plus `RIGHTS_AND_REUSE.md` in the deposit. Do not select MIT, CC-BY, CC0, Apache, BSD or another reuse-granting license.

## Files to deposit

For the **software record**, upload the exact source archive generated from the verified publication commit, together with `LICENSE`, `RIGHTS_AND_REUSE.md`, `CITATION.cff`, `.zenodo.json`, README, and the reproducibility/evidence documents. Prefer a GitHub source archive or a locally generated archive tied to the exact commit SHA. Do not mix CI artifacts from different commits.

For the **research-paper record**, upload a final inspected PDF of `paper/SABNAM_Vancouver_Manuscript.md`, `paper/Vancouver_References.txt`, the three SVG figures (or verified PDF/PNG exports embedded in the article), and the rights notice. The repository currently stores the editable manuscript and SVGs; a verified typeset PDF must be generated before a paper-only upload. Do not upload Markdown renamed as PDF.

## Metadata

- Title: SABNAM v0.1.0: Mathematics Foundation — Spatial Algebra and Bidirectional Nonlinear Analytical Mechanics
- Upload type: software for the code archive; publication for a separate paper record
- Creator: Md Safarujjaman
- ORCID: 0009-0003-0132-332X
- Version: 0.1.0 only if the uploaded files exactly match that versioned snapshot
- Access: open access to read/download; reuse restricted by the included All Rights Reserved notice
- License: other/closed; verify the displayed Zenodo selection before publishing
- Peer-review status: not peer reviewed
- Physical specimen tests: explicitly out of scope, not a publication blocker

## DOI handling

Let Zenodo mint the DOI for this new deposit. The identifier `10.5281/zenodo.24885770` was supplied by the author but has not been independently verified against a Zenodo landing page in this audit. Do not place it in the new record as an existing DOI or cite it as this version's DOI until its title, creator, version and files are confirmed. Do not overwrite or repurpose a DOI.

## Mandatory pre-publication gates

- [ ] Fresh exact-head CI passes after the consistency commit (all Python matrix jobs; build/Twine/artifacts in the designated job).
- [ ] Inspect source archive contents and SHA-256 manifest.
- [ ] Generate and inspect a real PDF; verify equations, fonts, figure placement, references and page breaks.
- [ ] Ensure manuscript references and Vancouver bibliography match exactly.
- [ ] Verify `.zenodo.json` parses and the Zenodo form reflects its intended metadata.
- [ ] Confirm the selected Zenodo license is closed/other and the rights notice is included.
- [ ] Verify author and ORCID.
- [ ] Upload only artifacts tied to the exact commit; record commit SHA and CI run in the record description.
- [ ] Preview the Zenodo landing page and files before publishing.

## Tag and branch safety

Only two branches are maintained: `Alpha` and `Publication/Mathmatics-Foundation/v0.1.0`. No additional branch is to be created. Work from deleted branches has been reviewed and recovered into these two branches. The owner will delete all existing tags locally and remotely. After the final publication commit passes exact-head CI, create one fresh `v0.1.0` tag at that exact commit and verify its peeled target. Do not tag Alpha. Do not create another branch.

## Scientific claim boundaries

The work is mathematical and computational. The current SU(2) conjugation map is reversible when its propagator is known; no cryptographic primitive, hardness reduction or post-quantum security result is established. The impact model is finite-contact and frictionless; the compliant ODE is regularized and finite-site. No generally novel theorem or independent novelty clearance is claimed. Independent specialist review remains outstanding.
