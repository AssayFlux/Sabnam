# SABNAM — Results and Tables

**Evidence snapshot:** `602493a990fefe96f3d88361da48e6f7a4410df3`  
**Workflow:** [GitHub Actions run 47602178922](https://github.com/AssayFlux/Sabnam/actions/runs/47602178922)  
**Date:** 2026-12-06

## Table 1. Test and build execution

| Item | Result | Evidence |
|---|---|---|
| Python 3.10 CI job | Pass | workflow job |
| Python 3.11 CI job | Pass | workflow job |
| Python 3.12 CI job | Pass | workflow job |
| Python 3.13 CI job | Pass | workflow job |
| pytest on Python 3.12 | 195 passed, 1.30 s | job log |
| Standalone examples | 14/14 commands passed | matrix job logs |
| Source distribution | built | Python 3.12 job |
| Wheel | built | Python 3.12 job |
| Twine metadata checks | both passed | Python 3.12 job |

## Table 2. Selected simulated trajectory diagnostics

Values are transcribed from the Python 3.12 worked-example log. They are single-run numerical diagnostics, not physical measurements or a convergence campaign.

| Quantity | Value |
|---|---:|
| Reconstructed-pose maximum energy drift | (3.955724636739433\times10^{-13}) |
| Contact-segment length error | (2.7755575615628914\times10^{-17}) |
| Solid reduced-trajectory maximum no-slip residual | (1.7626873426939533\times10^{-17}) |
| Solid reduced-trajectory maximum support gap residual | (2.498001805406602\times10^{-16}) |
| Solid reduced-trajectory maximum energy drift | (5.551115123125783\times10^{-16}) |
| Thin-lamina maximum no-slip residual | (2.0839257015733212\times10^{-17}) |
| Thin-lamina maximum support gap residual | (2.636779683484747\times10^{-16}) |
| Thin-lamina maximum energy drift | (4.440892098500626\times10^{-16}) |
| Extended solid-model maximum contact gap | (2.220446049250313\times10^{-15}) |
| Extended solid-model maximum no-slip residual | (1.193812447098184\times10^{-16}) |
| Extended solid-model maximum energy drift | (1.6653345369377348\times10^{-16}) |
| Contact-axis winding estimate on displayed branch | (-3.554934124849751\times10^{-17}) |

## Table 3. Independent test-only impact oracle cases

| Test family | Deterministic cases | Method |
|---|---:|---|
| Two-contact nonorthogonal central impact | 50 | Analytic closed-form impulse comparison |
| Three-contact simultaneous impact | 60 | Independent Delassus assembly and test-only Gauss–Jordan active-subset enumeration |
| Near-rank-deficiency | Regression case(s) | Deterministic classification and feasibility assertions |

These are internal test oracles committed with the package. They are not a third-party solver or external replication.

## Interpretation

The data demonstrate that the committed tests and selected example trajectories execute and satisfy their configured residual checks. The very small residuals are specific to the displayed parameter sets and should not be presented as universal error bounds.

No broad convergence-order estimate, stiffness sweep, condition-number sweep, performance benchmark or external numerical review is reported. The numerical assessment remains preliminary. See `../research/NUMERICAL_ASSESSMENT_REPORT.md`.
