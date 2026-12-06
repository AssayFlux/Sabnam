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


## 7. Deterministic benchmark campaign — exact artifact

**Workflow run:** 47604803950  
**Benchmark source commit:** `1a0c6f761fafc4c3057a4395cc39982d549bb23d`  
**Python:** 3.12.16  
**Artifact:** `sabnam-v0.1.0-research-artifacts` (artifact ID 15968965635; JSON plus generated SVG figures)

### 7.1 SU(2) round-trip campaign

Forty deterministic matrix round trips were evaluated at each of three angular-velocity scales ((10^{-6},1,10^6)). The worst Frobenius reconstruction error was (1.5100665727558131\times10^{-15}) at every scale. This is a floating-point inverse-consistency check for standard unitary conjugation, not cryptographic evidence.

### 7.2 Inertia conditioning and scale covariance

The public Newton–Euler path was tested on diagonal SPD tensors with condition numbers from (1) through (10^{12}). The selected aligned-axis angular-acceleration checks had zero observed relative error in binary64 for those diagonal cases.

A rotated SPD family gave the following results:

| Condition number | Relative error on smallest-eigenvalue axis |
|---:|---:|
| (10^2) | (4.7112\times10^{-14}) |
| (10^4) | (4.9013\times10^{-10}) |
| (10^6) | (4.9756\times10^{-5}) |
| (10^8) | (4.6313\times10^{-2}) |

The rotated family demonstrates growing numerical sensitivity as the condition number increases. The 4.63% relative error at (10^8) is an important limitation, not a pass. The test must not be generalized to arbitrary SPD matrices or interpreted as a universal conditioning threshold.

For diagonal tensors scaled by (10^{-12},1,10^{12}), with torque scaled consistently, the expected angular acceleration (1/3) was reproduced with absolute error no greater than (5.56\times10^{-17}). This is a finite scale-covariance check.

### 7.3 Smooth compliant-contact step refinement

For the specified smooth always-active single-site spring-contact scenario, RK4 was run at (N=32,64,128). The final-state differences were:
- (E_{32,64}=4.601374758445578\times10^{-13})
- (E_{64,128}=2.865802013814608\times10^{-14})
- observed diagnostic order (p=4.005054112926184)

This is consistent with fourth-order behavior in this selected smooth regime. It is not a general convergence proof for nonsmooth contact onset, damping activation, arbitrary contact modes or stiff parameter ranges. The earlier benchmark configuration crossed a nonsmooth contact boundary and gave a low apparent order; that run was not used for the final classical-order diagnostic and remains visible in CI history.

### 7.4 Frictionless impact checks

The single-contact inelastic check used impulse (1), preimpact normal speed (-1), postimpact speed (0), and kinetic energy (0.5	o0).

A three-candidate-contact LCP with restitution (e=0.2) produced impulses ((1.2,0,0)), postimpact normal speeds ((0.2,0.2,0.2)), complementarity product maximum (6.66\times10^{-17}), and kinetic energy (0.5	o0.02). The lexicographic solver selected one active impulse; the other candidate contacts are separating after the impulse. This is not evidence that all three contacts carry impulse, and it does not validate frictional or persistent contact.

### 7.5 Overall benchmark conclusion

The campaign now supplies reproducible numerical evidence across four families and machine-readable results. It also identifies a clear conditioning limitation for rotated high-condition-number inertia. The campaign remains a selected deterministic study, not a comprehensive numerical characterization. Broader randomized distributions, parameter sweeps, independent external solver comparisons and uncertainty/performance studies remain open.

### 7.6 Analytic stiffness sweep

A second compliant-contact campaign compared RK4 against the exact solution of the single-site always-active linear spring equation over stiffness values (k=10^2,10^3,10^4). For each stiffness, the dimensionless phase was held at one radian and step counts (N=8,16,32) were used. The dimensionless final-state errors and observed orders were:

| Stiffness (k) | Error at N=8 | Error at N=16 | Error at N=32 | Observed orders |
|---:|---:|---:|---:|---:|
| (10^2) | (4.0684\times10^{-8}) | (2.5430\times10^{-9}) | (1.5894\times10^{-10}) | 3.9998, 4.0000 |
| (10^3) | (4.0684\times10^{-8}) | (2.5430\times10^{-9}) | (1.5894\times10^{-10}) | 3.9998, 4.0000 |
| (10^4) | (4.0684\times10^{-8}) | (2.5430\times10^{-9}) | (1.5894\times10^{-10}) | 3.9998, 4.0000 |

The near-identical dimensionless results are expected because duration is scaled inversely with the natural frequency, holding the nondimensional phase fixed. This is a controlled consistency test of the linear active-spring equation and classical RK4 in a smooth regime. It does not characterize nonsmooth contact onset, damping activation, high-frequency contact networks, or arbitrary multi-contact stiffness matrices.

**Benchmark source:** `benchmarks/run_benchmarks.py`; Final candidate CI run 47605682878, source commit `772da711cb531d07f88962d794380bfb4497400b`.


## 8. Final v0.1.0 exact-head provenance

The expanded benchmark campaign, including the analytic three-stiffness sweep, was rerun on exact Alpha commit 772da711cb531d07f88962d794380bfb4497400b in GitHub Actions run 47605682878. The Python 3.12 job passed all 196 tests, all 14 examples, benchmark execution, figure generation, package build and Twine validation. The final research artifact is 15969495972; the distribution artifact is 15969485947. The final test/build report is research/TEST_EXECUTION_REPORT.md.
