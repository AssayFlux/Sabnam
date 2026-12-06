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


## 4. v0.1.0 candidate benchmark campaign

The deterministic campaign ran on Python 3.12.16 at source commit `772da711cb531d07f88962d794380bfb4497400b` (GitHub Actions run 47605682878). The JSON result and generated SVG figures are archived in the workflow artifact `sabnam-v0.1.0-research-artifacts` (artifact ID 15969495972).

| Experiment | Observed result | Scope |
|---|---:|---|
| SU(2) round-trip, 40 cases at each of three angular-velocity scales | worst Frobenius error (1.5101\times10^{-15}) | standard unitary conjugation inverse consistency |
| Diagonal inertia, condition numbers (1)–(10^{12}) | zero observed relative error in aligned-axis checks | finite diagonal SPD family |
| Rotated SPD, condition number (10^8) | (4.6313\times10^{-2}) relative error | illustrates conditioning sensitivity |
| Inertia scale covariance, scales (10^{-12},1,10^{12}) | maximum absolute error (5.56\times10^{-17}) | finite diagonal scale family |
| Smooth compliant RK4 refinement, (N=32,64,128) | diagnostic order (4.0051) | one smooth active-contact scenario |
| One-contact inelastic impact | energy (0.5\to0), complementarity product 0 | one frictionless contact |
| Three-candidate-contact impact, (e=0.2) | complementarity product max (6.66\times10^{-17}), energy (0.5\to0.02) | selected finite frictionless LCP; one impulse active |

The rotated SPD result at condition number (10^8) shows a meaningful loss of accuracy and must be discussed as a limitation. The compliant order estimate applies only to the smooth selected scenario. The three-contact LCP example has three candidate contacts but the lexicographic solution activates one impulse; the other contacts are separating afterward. These data do not validate general rigid Coulomb contact or all contact configurations.

See `../research/NUMERICAL_ASSESSMENT_REPORT.md` for full rows, equations and limitations.


### Analytic compliant-contact stiffness sweep

The additional exact-reference campaign uses a single always-active linear spring with stiffness (k=10^2,10^3,10^4), dimensionless phase one radian and RK4 step counts (N=8,16,32). For each stiffness the dimensionless final-state errors were approximately (4.0684\times10^{-8}), (2.5430\times10^{-9}), and (1.5894\times10^{-10}), with observed orders approximately (3.9998) and (4.0000). The duration was scaled inversely with natural frequency, so the matching dimensionless errors are expected. This supports fourth-order convergence for the selected smooth linear active-contact equation only; it does not cover nonsmooth contact transitions or arbitrary stiff contact networks.
