# SABNAM v0.1.0 — Proof and Claim Register

**Status:** internal author audit; independent review not yet performed.  
**Purpose:** index statements, hypotheses, proof routes, implementation, evidence and claim boundaries.

## Evidence classes

- **P:** written proof/derivation is present and internally checked under stated assumptions.
- **S:** established mathematical result applied or implemented by SABNAM.
- **N:** numerical observation for specified configurations only.
- **O:** open or not established.
- A passing test is not a mathematical proof. An internal audit is not independent review.

## Register

| ID | Statement | Hypotheses / scope | Proof route | Implementation / evidence | Classification and boundary |
|---|---|---|---|---|---|
| G-01 | (h_B^-(q)=\min(m_1(q),m_2(q))) | Declared two-circle convex hull | Minimize linear functional on each circle; minimum over convex hull equals minimum over generators | `geometry.py`; geometry tests | P/S; coordinate-specific |
| G-02 | Every nonzero support direction exposes a point or segment, not a full generating circle | (q\ne0) | Unique minimizer on nonzero projected circle direction; zero projection cannot be globally active | Geometry/contact-topology tests | P; excludes (q=0) |
| K-01 | Point no-slip iff (v_s=-\omega_s\times x_0) | Fixed point; spatial twist | Rigid-body point velocity | `geometry.py`, `rolling.py`; rolling tests | S; instantaneous only |
| K-02 | Segment no-slip iff (\omega_s\times d=0), (v_s=-\omega_s\times x_0) | Straight segment (d\ne0); one spatial twist | Subtract endpoint constraints for necessity; affine interpolation for sufficiency | `rolling.py`; `test_rolling_constraints.py` | P; not a dynamics/force law |
| K-03 | (|b_2-b_1|=\sqrt3r) on active segment branch | Declared oloid coordinates | Substitute circle minimizers | Rolling tests; Kuleshov et al. (2011) | S/prior art; not novel |
| M-01 | (A(q)\ddot q+\frac12A'(q)\dot q^2+V'(q)=0) | (L=\frac12A(q)\dot q^2-V(q)) | Euler–Lagrange differentiation | `dynamics.py`; reduced-dynamics tests | S; separate mass models |
| M-02 | Supplied-wrench Newton–Euler acceleration | Declared inertia frame and applied wrench | Classical rigid-body balance | `dynamics.py`; dynamics tests | S; does not infer contact reactions |
| C-01 | Regularized finite-site compliant-contact ODE has a unique local solution, with continuation under stated boundedness conditions | Exact regularized vector field and admissible state domain in model proof | Picard–Lindelöf plus continuation argument | `compliant_contact.py`; compliant/integration tests | P/S; not set-valued rigid Coulomb contact |
| I-01 | Finite-contact frictionless Newton-restitution LCP | Finite candidate set; stated Delassus matrix and restitution convention | Complementarity formulation and finite active-set solver | `rigid_impact.py`; impact tests and test-only oracle | S/N; not frictional or persistent contact |
| A-01 | Pauli decomposition and (SU(2)\to SO(3)) adjoint action | Complex (2\times2) matrices | Linear algebra and representation theory | `algebra.py`, `transport.py`; algebra tests | S; no new algebra |
| A-02 | (X(t)=U(t)X_0U(t)^\dagger) and inverse conjugation | (dot U=\Omega U), (Omega\in\mathfrak{su}(2)) | Differentiate conjugation and use unitarity | `transport.py`; transport tests | S; reversible and endpoint-dependent |
| A-03 | Same endpoint rotation gives same conjugation action | SU(2) lifts differ by central sign | Group action and central-kernel argument | Transport tests | S; no path memory |
| T-01 | Winding (W\in\mathbb Z), homotopy invariant | Continuous closed nonzero planar unit loop | Lift angle to real line; degree of (S^1\to S^1) | Contact-axis code/tests | S; undefined outside domain |
| T-02 | Published horizontal-plane branch has zero winding | Specific Kuleshov branch and stated positive-image bound | Branch-specific analytic inequality | Winding proof and examples | P/S; not all oloid motions |
| H-01 | Current geometric/no-slip data do not uniquely determine an internal connection | No additional selection principle | Connections form an affine space over adjoint-bundle-valued one-forms | Mathematical proof audit | S; underdetermination, not a new theorem |
| N-01 | SU(2) round-trip residual about (1.51\times10^{-15}) | Tested deterministic cases and binary64 environment | Numerical reconstruction experiment | Benchmark JSON/report | N; not a security result or universal error bound |
| N-02 | Smooth one-site RK4 diagnostic order about 4.005 | Smooth always-active case, (N=32,64,128) | Step-refinement ratio | Benchmark script/artifact | N; not nonsmooth/global convergence |
| N-03 | Rotated SPD inertia relative error about 4.63% at condition (10^8) | Specific rotated SPD family and binary64 | Conditioning experiment | Benchmark artifact/report | N; adverse result retained |
| Q-01 | A hard computational problem or post-quantum security claim exists | No finite bit-level problem, reduction, parameters or cryptanalysis | No proof available | No cryptographic implementation | O; excluded from v0.1.0 |

## Required proof audits

1. **Frames and signs:** reconcile body/world frames, support minimum/maximum, normal orientation, spatial/body twist, and restitution signs between prose, equations and code.
2. **Boundary cases:** check (q=0), vanishing projected directions, (m_1=m_2), segment degeneracy, loop continuity, antipodal samples and chart endpoints.
3. **Regularity:** identify where square roots, normalized directions, contact activation and friction regularization are differentiable or merely locally Lipschitz.
4. **ODE hypotheses:** state the exact state domain, vector field, parameter bounds, local Lipschitz argument and continuation condition.
5. **Impact degeneracy:** distinguish LCP solution existence/uniqueness from solver tie-breaking; preserve redundant and nonunique cases.
6. **Novelty:** compare exact equations and hypotheses with primary literature; renaming a combination is not evidence of novelty.
7. **Security:** reversibility, state dimension, geometric complexity and runtime do not establish hardness without a formal reduction.

## Independent reviewer protocol

For each ID, a reviewer should mark: correct; correct with missing hypotheses; incorrect; equivalent to cited prior art; or potentially novel and requiring further comparison. Record reviewer identity, affiliation if supplied, date, exact version/commit, comments and author response in `INDEPENDENT_REVIEW_RESPONSE_LOG.md`. Never label this internal register as an independent review.

## Cross references

- `SABNAM_COMPLETE_MATHEMATICAL_REFERENCE.md`
- `MATHEMATICAL_PROOF_AUDIT.md`
- `MATHEMATICAL_FOUNDATION_CONTACT_CLOSURE.md`
- `REGULARIZED_CONTACT_MODEL_AND_WELLPOSEDNESS.md`
- `LITERATURE_AND_NOVELTY_AUDIT.md`
- `NUMERICAL_ASSESSMENT_REPORT.md`
- `IMPLEMENTATION_TRACEABILITY.md`

## Cryptographic potential claim boundary — 2026-12-06

| ID | Claim | Current status | Evidence / required next step |
|---|---|---|---|
| C-SEC-01 | SABNAM v0.1.0 is a cryptographic primitive | Not established; explicitly not claimed | No primitive definition, security game, finite encoding or parameter set |
| C-SEC-02 | Current SU(2) conjugation is one-way | False when the propagator is known | Proposition in `research/CRYPTOGRAPHIC_POTENTIAL_ASSESSMENT.md` gives the explicit inverse |
| C-SEC-03 | Geometry/nonlinearity/numerical cost implies hardness | Not established | Must define a finite computational problem and analyze classical/quantum attacks |
| C-SEC-04 | SABNAM is a potential research substrate for future security work | Conditional research proposition, not a security theorem | Requires finite path problem, adversarial game, reductions, attack baselines and independent cryptographic review |
| C-SEC-05 | SABNAM is post-quantum secure | Not established; must not be claimed | No quantum security reduction or independent cryptanalysis |

The existence of a research direction is not evidence that a proposed primitive will survive cryptanalysis. The falsification gates and stop conditions are maintained in the cryptographic potential assessment.
