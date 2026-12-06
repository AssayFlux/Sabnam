# SABNAM — Figure Catalog and Provenance Plan

**Status:** figure specifications prepared; final publication figures not yet generated.

| Figure | Content | Source / provenance | Publication status |
|---|---|---|---|
| 1 | Two perpendicular generating circles and their convex hull | `src/sabnam/geometry.py`; oloid definition in mathematical reference | Generate from a versioned plotting script |
| 2 | Support-direction cases: point face and segment face | `src/sabnam/geometry.py`; support minimizers | Generate from analytic parameter cases |
| 3 | Segment no-slip spatial twist geometry | `src/sabnam/rolling.py`; segment compatibility proposition | Generate from a deterministic worked example |
| 4 | Pauli-vector/SU(2) conjugation and SO(3) action | `src/sabnam/transport.py` | Label explicitly as standard representation action |
| 5 | Thin-lamina versus homogeneous-solid reduced model outputs | `src/sabnam/dynamics.py` | Keep mass models separate and annotate assumptions |
| 6 | Compliant finite-site contact energy and penetration diagnostics | `src/sabnam/compliant_contact.py` | Label as regularized penalty simulation |
| 7 | Frictionless simultaneous-impact complementarity residual | `src/sabnam/rigid_impact.py` | Label as instantaneous frictionless LCP |

## Figure-generation requirements

- Use scripts committed under `paper/figures/` or `scripts/`; do not hand-edit numerical data into plotted arrays.
- Record source commit, Python version, dependencies, parameter values, units, solver tolerances and random seed.
- Keep raw data and plotting code; export vector PDF/SVG where possible and a raster preview where required.
- Put model assumptions and limitations in each caption.
- Do not label simulated data as physical measurements.
- Do not imply the Pauli/SU(2) construction is novel.
- Do not use a figure to imply a general rigid Coulomb contact solver or cryptographic security.

Final figures are a publication gate and are not marked complete by this catalog.
