# Reproducibility Statement — SABNAM

**Sole author:** Md Safarujjaman  
**ORCID:** https://orcid.org/0009-0003-0132-332X  
**Repository:** https://github.com/AssayFlux/Sabnam  
**Frozen baseline tag:** `v0.1.0`  
**Frozen baseline commit:** `f734591ff0de3c76d14bc4722942fd8c4d241d22`  
**Remediation candidate branch:** `Publication/Mathmatics-Foundation/v0.1.1`  
**Status:** v0.1.0 tag workflow passed; remediation branch requires its own exact-head CI and final artifact checks.

## 1. Immutable release provenance

The annotated `v0.1.0` tag object is `3daa3c352d8fa70891b12eaf506ded67a108e496`; its peeled target is `f734591ff0de3c76d14bc4722942fd8c4d241d22`. Dedicated GitHub Actions workflow [47623433860](https://github.com/AssayFlux/Sabnam/actions/runs/47623433860) succeeded on that exact commit. The workflow verified package/tag version consistency, ran the configured test suite, built the source distribution and wheel, passed Twine validation, and uploaded CI artifacts. It did not generate the paper PDF/DOCX or independently review the mathematics.

GitHub reports the annotated tag as unsigned. Its tagger email field is the literal placeholder `YOUR_GITHUB_EMAIL`; the target commit author/committer email is `assayflux@gmail.com`. This does not change the peeled commit or CI result. The v0.1.0 tag is preserved unchanged.

The remediation branch was created from the frozen tag to correct semantic Vancouver citation numbering, update publication guidance, and add the approved dedication passage. Its package metadata still identifies the frozen 0.1.0 baseline; it must not be represented as a released v0.1.1. The candidate must receive exact-head CI, artifact generation and inspection, and a deliberate version/metadata update before any new tag.

## 2. Reproduction commands

Run from a clean checkout of the exact commit being assessed:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e ".[dev]" build twine
python -m pytest -q
python scripts/reproduce_examples.py
python benchmarks/run_benchmarks.py --output benchmark-results/results.json
python paper/figures/generate_figures.py --benchmark-json benchmark-results/results.json --output-dir benchmark-results/figures
python -m build
python -m twine check dist/*
```

The GitHub Actions test matrix is configured for Python 3.10–3.13. The benchmark, figure generation, distribution build and Twine checks run in the Python 3.12 job. Record the exact commit SHA and workflow run ID for every result. Do not transfer historical test counts or benchmark outputs to a different commit without rerunning them.

## 3. Evidence interpretation

Tests establish selected software behaviours on the tested commit; they do not prove general mathematical novelty, independent theorem review, physical validity, universal solver stability, cryptographic hardness or post-quantum security. Numerical trajectories are simulations, not physical measurements. The finite-site compliant-contact theorem is restricted to its stated regularized vector field and assumptions. The impact module is a finite-contact, frictionless, instantaneous Newton-restitution LCP. The Newton–Euler routine evaluates acceleration for supplied external wrenches and does not infer contact reactions.

## 4. Model limitations

- SU(2) conjugation is a standard reversible unitary action; when the propagator is known, the inverse is explicit.
- The proposed path-sensitive connection is not uniquely determined by the present geometry and constraints.
- The compliant-contact implementation is a finite-site regularized penalty/damping ODE, not exact set-valued rigid Coulomb contact.
- The impact solver is frictionless and instantaneous, not a general persistent-contact or frictional hybrid solver.
- The reduced Lagrangian models use distinct thin-lamina and homogeneous-solid mass distributions; their inertia tensors and trajectories must not be conflated.
- The winding descriptor is defined only for closed, continuous, nondegenerate planar loops under the stated projection.

## 5. Publication artifact status

The repository has Markdown manuscript source, a standalone Vancouver reference list, BibTeX records, three SVG figures, and figure-generation code. The v0.1.0 tagged tree does not contain verified committed files named `SABNAM_Vancouver_Manuscript.pdf` or `SABNAM_Vancouver_Manuscript.docx`. Generate both from the same final manuscript source; inspect every PDF page for missing glyphs, equation wrapping, figure placement, tables, citations, references and page numbering. Generate checksums only after the files are final.

The Vancouver citation mapping was corrected on the remediation branch because the former check verified only that all numbers appeared, not that each number cited the intended source. Primary-record and equation-by-equation verification remain open.

## 6. Explicit research scope exclusions

Physical-object testing, prototype fabrication, laboratory measurements, specimen characterization, material/friction measurement, traction calibration and experimental validation are explicitly outside the declared scope. They are not prerequisites for this mathematical/computational manuscript. No claim is made that the simulations describe a manufactured specimen.

Independent mathematical proof review and novelty review remain external and outstanding. The work is not peer reviewed. No generally novel theorem, cryptographic primitive, hardness reduction or post-quantum security result is claimed. Zenodo deposit and DOI minting are owner actions; Zenodo is an archive, not peer review.
