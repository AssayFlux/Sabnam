# SABNAM — Numerical Assessment Report

**Date:** 2026-12-06  
**Commit:** `602493a990fefe96f3d88361da48e6f7a4410df3`  
**Scope:** computational research only  
**Status:** preliminary internal assessment; not an independent numerical validation

## 1. Evidence reviewed

The exact-head GitHub Actions run 47602178922 passed on Python 3.10, 3.11, 3.12 and 3.13. The Python 3.12 job collected 195 tests and reported 195 passed. All 14 standalone worked examples completed successfully. The Python 3.12 package build and Twine metadata checks passed.

The test suite includes:
- matrix transport and algebra invariants;
- oloid support geometry and contact topology;
- rolling constraints and reduced dynamics;
- compliant finite-site contact and adaptive integration;
- rigid impact active-set cases, including randomized independent test-oracle comparisons and near-rank-deficiency classification.

## 2. Quantitative diagnostics visible in the CI example log

The following values are copied from example output for this exact commit. They are **illustrative deterministic simulation diagnostics**, not a statistically sampled benchmark campaign.

| Diagnostic | Observed value | Interpretation |
|---|---:|---|
| Reconstructed pose maximum energy drift | (3.955724636739433\times10^{-13}) | One configured trajectory |
| Published contact-segment length error | (2.7755575615628914\times10^{-17}) | Agreement with the constant-length identity in that run |
| Solid-model no-slip residual | (1.7626873426939533\times10^{-17}) | Sampled residual for the displayed trajectory |
| Solid-model support-plane gap residual | (2.498001805406602\times10^{-16}) | Sampled residual for the displayed trajectory |
| Solid-model energy drift | (5.551115123125783\times10^{-16}) | One configured trajectory |
| Thin-lamina no-slip residual | (2.0839257015733212\times10^{-17}) | Sampled residual for the displayed trajectory |
| Thin-lamina support-plane gap residual | (2.636779683484747\times10^{-16}) | Sampled residual for the displayed trajectory |
| Thin-lamina energy drift | (4.440892098500626\times10^{-16}) | One configured trajectory |
| Extended solid-model energy drift | (1.6653345369377348\times10^{-16}) | One configured continuation |
| Extended solid-model maximum contact gap | (2.220446049250313\times10^{-15}) | Sampled residual |
| Extended solid-model maximum no-slip residual | (1.193812447098184\times10^{-16}) | Sampled residual |
| Integrated contact-axis winding estimate | (-3.554934124849751\times10^{-17}) | Numerically consistent with the stated zero-winding branch |

Floating-point residuals near machine precision are expected for these algebraically constrained examples. They do not establish global accuracy, stability or robustness.

## 3. Impact-oracle evidence

The committed test suite contains a test-only reference LCP implementation that independently assembles the three-contact Delassus matrix and enumerates active subsets using a separate Gauss–Jordan solver. It compares the production solver on 60 deterministic randomized three-contact cases. A separate deterministic randomized two-contact nonorthogonal test covers 50 cases. These tests passed in the exact-head CI run.

This is meaningful internal cross-checking, but it is not an external library comparison or independent research-group replication. The oracle is restricted to small finite LCP instances and the tested random distributions.

## 4. What has not yet been established

No dedicated benchmark command currently emits a versioned machine-readable results bundle for the entire manifest. The CI workflow runs tests and examples but does not perform:
- a systematic tolerance-refinement sweep across all integrators;
- a broad stiffness/regularization parameter study;
- a systematic condition-number sweep for inertia and Delassus matrices;
- a broad dimensional scale-family benchmark for every solver;
- comparison against an independently maintained production LCP solver;
- uncertainty analysis or statistical performance characterization.

Therefore this report does not mark the full numerical-assessment gate as passed. The numerical values above must not be generalized beyond their specific configurations.

## 5. Required next computational work

1. Add versioned benchmark drivers that emit JSON/CSV with commit, environment, parameters, seed, solver tolerances and residuals.
2. Add at least three levels of time-step/tolerance refinement for the reduced, compliant and pose integrations.
3. Record observed convergence order only where the reference solution and asymptotic regime justify it.
4. Sweep impact contact geometry from well-conditioned to nearly redundant cases; record rank decisions, complementarity residual and energy change.
5. Sweep inertia eigenvalue ratios and scale factors, separating resolvable conditioning from binary64 underflow/overflow.
6. Preserve failed cases and classify them rather than silently discarding them.

## 6. Gate decision

- Exact-head CI, tests, examples, build and Twine checks: **PASS**.
- Selected analytic and independent test-oracle comparisons: **PASS for the committed cases**.
- Full numerical parameter/convergence/conditioning assessment: **OPEN**.
- Independent external numerical review: **NOT PERFORMED**.

Physical specimen validation is explicitly out of scope.
