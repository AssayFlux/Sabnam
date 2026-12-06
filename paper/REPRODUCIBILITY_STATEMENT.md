# Reproducibility Statement — SABNAM v0.1.0 candidate

**Sole author:** Md Safarujjaman  
**ORCID:** https://orcid.org/0009-0003-0132-332X  
**Repository:** https://github.com/AssayFlux/Sabnam  
**Frozen baseline tag:** `v0.1.0` → `f734591ff0de3c76d14bc4722942fd8c4d241d22`  
**Candidate branch:** `Publication/Mathmatics-Foundation/v0.1.0`  
**Candidate package version:** `0.1.0` (not yet tagged or deposited)

## 1. Provenance

The annotated v0.1.0 tag object is `3daa3c352d8fa70891b12eaf506ded67a108e496`; its peeled target is `f734591ff0de3c76d14bc4722942fd8c4d241d22`. Dedicated GitHub Actions workflow [47623433860](https://github.com/AssayFlux/Sabnam/actions/runs/47623433860) succeeded on that exact commit, verifying package/tag version consistency, the configured test suite, source/wheel build and Twine validation. It did not generate PDF/DOCX or independently review the mathematics.

GitHub reports the v0.1.0 annotated tag as unsigned. Its tagger email is the literal placeholder `YOUR_GITHUB_EMAIL`; the target commit author/committer email is `assayflux@gmail.com`. Preserve this tag unchanged.

The v0.1.0 candidate branch updates `pyproject.toml`, `src/sabnam/__init__.py`, `CITATION.cff`, `.zenodo.json`, and paper metadata to version 0.1.0. It corrects semantic Vancouver citations, synchronizes embedded/standalone references and BibTeX order, adds the approved dedication passage, and updates publication instructions. It is not a released version until its final exact-head CI passes and the final typeset manuscript is checked.

## 2. Reproduction commands

Run from a clean checkout of the exact candidate commit:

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

The GitHub Actions test matrix is configured for Python 3.10–3.13. Benchmark, figure generation, distribution build and Twine checks run in the Python 3.12 job. Record the exact commit SHA and workflow run ID. Do not transfer historical test counts or benchmark outputs to a different commit without rerunning them.

## 3. Evidence interpretation and limitations

Tests establish selected software behaviours on the tested commit; they do not prove general mathematical novelty, independent theorem review, physical validity, universal solver stability, cryptographic hardness or post-quantum security. Numerical trajectories are simulations, not physical measurements. The compliant-contact theorem is restricted to its stated finite-site regularized vector field. The impact module is finite-contact, frictionless and instantaneous. Newton–Euler evaluation uses supplied external wrenches and does not infer contact reactions.

SU(2) conjugation is a standard reversible unitary action; when its propagator is known, the inverse is explicit. The proposed path-sensitive connection is not uniquely determined by current assumptions. The thin-lamina and homogeneous-solid reduced mass models are distinct and must not be conflated. The winding descriptor is defined only for closed, continuous, nondegenerate planar loops under the stated projection.

## 4. Publication artifact status

The repository contains Markdown manuscript source, a Vancouver reference list, BibTeX records, three SVG figures and figure-generation code. The PDF and DOCX are not verified committed artifacts. Generate both from the same final source and inspect every PDF page for glyphs, equation wrapping, figure placement, tables, citations, references and pagination. Generate checksums only after the files are final.

The Vancouver semantic mapping has been corrected and first-citation order is 1–12. Primary metadata spot-checks are documented in `research/BIBLIOGRAPHY_VERIFICATION.md`; complete equation-by-equation source review and independent proof/novelty review remain open.

## 5. Explicit scope exclusions

Physical-object testing, prototype fabrication, laboratory measurements, specimen characterization, material/friction measurement, traction calibration and experimental validation are explicitly outside scope and are not publication prerequisites. No generally novel theorem, cryptographic primitive, hardness reduction or post-quantum security result is claimed. The manuscript is not peer reviewed. Zenodo deposit and DOI minting remain owner actions.


## v0.1.0 candidate CI evidence — 2026-12-06

The candidate commit `5486e995865a86fce71e13e81f2b7803ec0a4247` passed exact-head GitHub Actions workflow [47629430706](https://github.com/AssayFlux/Sabnam/actions/runs/47629430706). Python 3.10, 3.11, 3.12 and 3.13 matrix jobs passed version metadata alignment, tests, bibliography checks and all configured examples. The Python 3.12 job also passed benchmarks, SVG figure generation, artifact upload, sdist/wheel build and Twine validation. The run does not generate PDF/DOCX or establish peer review, independent novelty, physical validation or cryptographic security.
