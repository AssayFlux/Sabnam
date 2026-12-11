# SABNAM — Deep Theorem Proof and Mathematical Novelty Audit

**Audit date:** 2026-12-11  
**Repository:** `AssayFlux/Sabnam`  
**Audited source ref:** `Publication/Mathmatics-Foundation/v0.1.0`  
**Audit branch:** `Audit/Theorem-Originality-2026-12-11`  
**Method:** independent algebraic checks of displayed formulae, proof-structure review, cross-document theorem inventory, and targeted public-literature search.  
**Status:** internal audit; not an external specialist review, not a formal proof-assistant verification, and not a completed exhaustive global literature review.

## 1. Executive decision

**No theorem in the current SABNAM manuscript set has yet been established as a genuinely new theorem in mathematics.** Several statements are correct and useful in the declared model, but they are standard facts, elementary consequences of definitions, known oloid properties, or model-specific applications of standard ODE/energy/topology results.

Do not manufacture novelty by changing labels, splitting a proof into more propositions, or increasing the theorem count. A correct theorem need not be novel. The scientifically defensible action is to retain correct results, identify their provenance, narrow hypotheses where needed, and reserve an originality claim until a precise new result survives primary-literature comparison and independent review.

The most promising *candidate* for further originality work is the exact unilateral normal-load speed interval in `research/SABNAM_OLOID_REDUCED_LAGRANGIAN.md`, where endpoint reactions are asserted to have the form
`N_i(chi,u,G)=G A_i(chi)+u^2 B_i(chi)`.
It is a potentially useful model-specific closed-form reduction, but the current note is not yet a novelty proof: it needs a full derivation of the reaction coefficients, exact domain and contact-feasibility hypotheses, singular-chart handling, independent symbolic/numerical checks, and comparison with the oloid dynamics literature. It must remain a candidate, not a claimed discovery.

## 2. Theorem/proposition inventory and verdict

### A. Oloid support-face classification

**Locations:** `paper/SABNAM_Vancouver_Manuscript.md`, `paper/SABNAM_mathematical_manuscript_draft.md`, `research/SABNAM_COMPLETE_MATHEMATICAL_REFERENCE.md`.

**Claim:** For every nonzero support direction, the exposed minimizing face of the convex hull of the two declared perpendicular generating circles is a point or a segment.

**Proof verdict:** Correct for the stated construction and nonzero direction. The proof correctly handles the otherwise delicate cases where one projected direction vanishes: the corresponding circle cannot be active because the other circle has a strictly smaller minimum. For nonzero projections, each circle has a unique minimizer; comparing the two minima gives a point or the segment joining the two minimizers.

**Required precision:** State explicitly that the result concerns the convex hull of the two *circumference sets* as defined, with equal radii and the stated centre offset, and a nonzero linear functional. Do not generalize to arbitrary convex hulls or arbitrary pairs of curves.

**Novelty:** Model-specific elementary convex analysis; no broad mathematical novelty established. It may be a useful explicit classification for this particular representation, but the current proof is not a new general convex-geometric theorem.

### B. Constant contact-segment length

**Locations:** main Vancouver manuscript and consolidated mathematical reference.

**Claim:** At a tie of the two nondegenerate circle minima, the distance between the two support generators is `sqrt(3) R`.

**Proof verdict:** The identity is consistent with the tie relation `rho_2-rho_1=q_y` and the endpoint formulae. The internal proof audit records the algebraic reduction to squared length 3.

**Novelty:** Explicitly known oloid geometry, already attributed to prior work. Do not count as a SABNAM theorem or discovery. The oloid's established rolling and contact geometry are treated in Dirnböck–Stachel (1997) and Kuleshov et al. (2011).

### C. Straight-segment no-slip compatibility

**Locations:** Vancouver manuscript, draft manuscript, contact-reduced theory and mathematical reference.

**Claim:** One spatial twist enforces no-slip at every point of a nondegenerate straight segment iff `omega_s x d=0` and `v_s=-omega_s x x_0`.

**Proof verdict:** Correct and complete under the stated assumptions. Necessity follows by subtracting the two endpoint equations; sufficiency follows because the velocity residual is affine along the segment.

**Required precision:** Keep the spatial-twist convention explicit. The additional conclusion `omega_s dot n=0` and `v_s in span(n)` requires both the segment direction and an endpoint to lie in the fixed support plane.

**Novelty:** Elementary rigid-body kinematics, not a new theorem. The same instantaneous no-slip principle is standard in rolling mechanics; the oloid-specific contact segment is the application.

### D. Endpoint factorization / no-contact-history statement

**Locations:** Vancouver manuscript Proposition 5; draft Proposition 3; contact-reduced theory Proposition 2; mathematical reference Proposition 4; M1–M5 resolution Proposition 3.1.

**Claim:** Standard SU(2) conjugation transport depends on the endpoint relative propagator; a closed SO(3) orientation path returns the conjugated matrix to its initial value.

**Proof verdict:** Correct for the declared orientation-induced adjoint transport. The two lifts differ by sign, which cancels under conjugation. The result does not apply to an additional path-dependent connection unless that connection has trivial holonomy.

**Required precision:** Distinguish (i) transport induced solely by the body orientation path from (ii) a separately specified connection with potentially nontrivial holonomy. The current state law is the former.

**Novelty:** Standard representation theory and propagator composition. It is a valuable limitation/no-go statement for the present state choice, not a new algebraic result.

### E. Contact-axis winding and homotopy invariance

**Locations:** contact-reduced theory Proposition 3; Vancouver manuscript topology section; mathematical reference.

**Claim:** A continuous, closed, nonzero, oriented planar unit-axis loop has integer degree invariant under homotopies that preserve closure and nondegeneracy.

**Proof verdict:** Correct as the standard degree of a map `S^1 -> S^1`.

**Required precision:** The contact segment as an *unoriented geometric set* has no canonical signed direction. The implementation and theorem must explicitly orient the axis consistently (for example, by ordering the two generating-circle labels). If the axis is treated as an unoriented line, the target is projective `RP^1`, not an oriented `S^1` vector, and the winding convention must be reformulated. Also state that an open contact interval is not itself a loop.

**Novelty:** Standard algebraic topology applied to a model-defined descriptor. The integer and homotopy invariance are not new.

### F. Zero winding on the published horizontal-plane branch

**Locations:** contact-reduced theory Section 13; mathematical architecture; proof/claim register.

**Claim:** The published one-cycle contact-axis curve remains in an open half-plane because `D_y(theta) >= 7 R sqrt(3)/9 > 0`, hence its winding is zero.

**Proof verdict:** The inequality argument is sound as presented: with `u=sin^2(theta/2)`, the scalar function `f(u)=7+2/(1-u)-8u` is strictly convex on `[0,3/4]` and has its minimum 7 at `u=1/2`. A closed curve confined to an open half-plane has degree zero.

**Required precision:** Identify the exact published parameter interval and contact-point ordering; do not generalize to other support planes, contact modes, or all oloid trajectories.

**Novelty:** A branch-specific corollary derived from published contact trajectories and the standard degree theorem. Potentially a useful new observation about this chosen descriptor, but no literature search has established priority or mathematical novelty.

### G. Zero winding over the full signed chart cycle

**Location:** `research/SABNAM_OLOID_REDUCED_LAGRANGIAN.md`, Proposition 3.

**Claim:** The signed chart cycle has zero net contact-axis turning because
`rho(chi)=2-4/(4-3 sin^2 chi)` and the integral over `[0,2pi]` vanishes.

**Proof verdict:** The displayed definite integral is correct:
`integral_0^{2pi} dchi/(4-3 sin^2 chi)=pi`,
so the stated net angle is zero. The argument that equality of the support normal and contact axis at the endpoints fixes the final SO(3) orientation also requires those two vectors to be linearly independent at the endpoint; verify and state that explicitly. The note correctly warns that this kinematic signed cycle need not be physically feasible under unilateral contact.

**Novelty:** Branch-specific analytic calculation; not a new general topological theorem. It is a candidate original calculation only after comparison against the full primary oloid rolling literature. Keep the physical-realizability caveat adjacent to the proposition.

### H. Regularized finite-site compliant ODE: global existence and uniqueness

**Locations:** Vancouver manuscript Theorem 4; `research/REGULARIZED_CONTACT_MODEL_AND_WELLPOSEDNESS.md`.

**Claim:** The specified finite-site penalty/damping/regularized-sliding rigid-body ODE has a unique global solution for every finite initial state, with unit quaternion preserved.

**Proof verdict:** The proof architecture is sound under the listed assumptions: the positive-part and regularized tangential maps are locally Lipschitz; finite sample/plane sets and bounded rotations yield at-most-linear force/torque growth; the rotational energy estimate controls angular velocity; a Gronwall bound rules out finite-time escape; quaternion norm is invariant.

**Required precision / checks before publication:**
1. State that the vector field is defined on `R^3 x R^3 x S^3 x R^3` (or give a locally Lipschitz extension to an open Euclidean neighbourhood) and that the initial quaternion is unit.
2. Write the constants in the linear-growth estimate explicitly enough to show their dependence on the finite sample set, finite plane set, body-point norms, mass, SPD inertia and fixed model parameters.
3. Justify the Dini-derivative estimate for `||omega||` at `omega=0`; do not divide by zero without a limiting/Dini argument.
4. Clarify that gravity is constant and that the force law is exactly the stated finite-site law.
5. Keep the result separate from exact rigid Coulomb contact, impact switching, continuum traction and specimen-level physics.

**Novelty:** A standard locally-Lipschitz ODE continuation theorem applied to a particular regularized force law. The specific model theorem may be useful, but the proof method is standard and no theorem-level novelty is established. The literature already contains substantial rigorous work on compliant and regularized contact; this theorem must be compared against it.

### I. Compliant-model energy dissipation

**Locations:** regularized-contact note; Vancouver manuscript.

**Claim:** Spring energy cancels the elastic normal work, normal damping dissipates, and regularized tangential friction dissipates; total mechanical-plus-penalty energy is nonincreasing.

**Proof verdict:** Correct for the stated fixed planes, constant gravity, fixed contact sites and force convention. At `g<0`, `delta_dot=-u_n`; at `g>=0`, the penalty energy and spring force vanish. The damping term is nonpositive and the tangential power is nonpositive.

**Required precision:** Use a single consistent symbol for gravitational acceleration and gravitational potential; explicitly say no other applied loads or moving supports are present. This is a continuous-time identity, not a guarantee that a finite-step RK4 trajectory has monotonically decreasing computed energy.

**Novelty:** Model-specific energy estimate from a standard power balance; no new general dissipation theorem.

### J. Frictionless impact LCP energy inequality

**Location:** `research/STEP_1_MECHANICS_COMPLETION.md`.

**Claim:** For a feasible finite-contact Newton-restitution LCP, kinetic-energy change is
`Delta K=-(1-e)/(2(1+e)) lambda^T W lambda <=0`.

**Proof verdict:** Algebraically correct for `W=J M^{-1} J^T` positive semidefinite, `e in [0,1]`, and the stated complementarity solution. The coefficient and sign follow directly from complementarity. Redundant rows may make impulses nonunique while the generalized post-impact velocity remains unique under the convex quadratic formulation.

**Required precision:** State the contact Jacobian, positive-definite mass matrix and feasible LCP assumptions in the proposition itself. Do not generalize to frictional impact or arbitrary reset maps.

**Novelty:** Standard Newton restitution / complementarity energy accounting, not a new theorem.

### K. Single-contact restitution energy loss

**Location:** `research/HYBRID_CONTACT_AND_COUPLING_COMPLETION.md`, Proposition 2.

**Proof verdict:** Correct: substitution of `v_n^+=-e v_n^-` gives `Delta K_n=-1/2 m_eff(1-e^2)(v_n^-)^2`.

**Novelty:** Elementary standard impact mechanics; not new. It is also a special case of the multi-contact energy identity above, so avoid presenting both as separate original contributions.

### L. Maximum-dissipation Coulomb friction power

**Location:** `research/HYBRID_CONTACT_AND_COUPLING_COMPLETION.md`, Proposition 1.

**Proof verdict:** Correct under the stated assumptions of persistent contact, zero normal velocity on the force-carrying contact measure, and pointwise maximum-dissipation Coulomb traction. The pointwise tangential power is nonpositive and integrates against a nonnegative measure.

**Required precision:** Define the contact measure and measurability/integrability assumptions, or present this as a formal pointwise power statement rather than a theorem about existence of a traction field.

**Novelty:** Standard consequence of the maximum-dissipation Coulomb law; not new.

### M. Geometry-only SU(2) connection underdetermination

**Location:** `research/HYBRID_CONTACT_AND_COUPLING_COMPLETION.md`, Theorem 3 and Corollary 3.1.

**Proof verdict:** Correct once the base manifold has positive dimension and the principal bundle is fixed: the space of connections is affine over adjoint-bundle-valued one-forms, and nonzero such forms produce distinct connections. The corollary that no unique curvature/holonomy is predicted without a connection-selection rule is logically sound.

**Required precision:** State smoothness and the fixed-bundle setting. A connection is not selected merely by specifying the base geometry and contact constraints.

**Novelty:** Standard differential geometry and a logical underdetermination observation. It is a useful limitation theorem, not a new mathematical result.

### N. Prescribed-path SU(2) transport existence/uniqueness

**Location:** `research/SABNAM_M1_M5_MATHEMATICAL_RESOLUTION.md`, Theorem 4.1 and Corollary 4.2.

**Proof verdict:** Correct for a finite piecewise-C1 path and a generator that is integrable/bounded on each path segment. The linear matrix ODE has a unique absolutely continuous solution; skew-Hermitian traceless generators preserve unitarity and determinant one.

**Required precision:** Define “piecewise C1” using a finite partition (or otherwise require integrability of the pulled-back generator). Distinguish a continuous connection form on the base from its path pullback.

**Novelty:** Standard finite-dimensional linear ODE and Lie-group invariance; not new.

### O. Continuous dependence on the SU(2) generator

**Location:** M1–M5 resolution, Theorem 4.3.

**Proof verdict:** The variation-of-constants identity and Frobenius norm bound are correct when both generators are integrable and skew-Hermitian, so the propagators on both sides of the perturbation are unitary. The induced conjugation map is isometric in Frobenius norm for fixed propagator.

**Novelty:** Standard Duhamel/variation-of-constants estimate specialized to unitary propagators; not new.

### P. Curvature criterion for local path dependence

**Location:** M1–M5 resolution, Proposition 3.2.

**Proof verdict:** Correct in its standard infinitesimal-holonomy sense, provided the loop is sufficiently small and the curvature is nonzero on the chosen tangent two-plane. A nontrivial sufficiently small holonomy near identity is noncentral and therefore acts nontrivially by conjugation on some matrix.

**Required precision:** State the sign/order convention for holonomy and the second-order remainder. This proposition is about a chosen connection, not one derived by the current oloid geometry.

**Novelty:** Standard connection/holonomy theory; not new.

## 3. Independent algebraic checks performed

The thin-lamina reduced inertia coefficient was checked at the upright configuration:
`A_L(0)=29MR^2/128`.

The derivative polynomial was checked symbolically:
`-dA_L/dc = (5c^5+20c^4+37c^3+77c^2+74c+24)/(16(1+c)^3(1+2c)^2)`,
which agrees with the displayed `A'_L(theta)` after `c=cos(theta)`.

The derivative of the stated centre-of-mass height
`h_G(theta)=R(2+cos(theta))/(4 cos(theta/2))`
also agrees with the displayed gravitational-potential derivative.

These checks validate those specific algebraic identities only; they do not independently validate every reduced kinetic-energy derivation, the homogeneous-solid inertia source transcription, or the full numerical implementation.

## 4. Cross-document consistency defects

1. The Vancouver manuscript has its own proposition/theorem numbering (including a point-or-segment result, segment no-slip result, endpoint factorization, compliant ODE theorem and matrix/transport result). The draft manuscript, complete mathematical reference, contact-reduced theory, M1–M5 resolution and hybrid mechanics note use different numbering and sometimes reuse “Proposition 3” for different statements.
2. The master manuscript and draft do not contain the same complete theorem inventory. A claim appearing in a research note must not be silently treated as included in every thesis manuscript.
3. Some theorem statements are in research notes only (frictional power, single-impact energy loss, connection underdetermination, prescribed-path transport estimates, curvature criterion and unilateral speed interval). They need explicit inclusion decisions for each individual paper.
4. The signed-cycle zero-winding proposition is in the reduced-Lagrangian note and is not consistently presented alongside the published-branch zero-winding result. These are distinct paths/results and must not be conflated.
5. The contact-axis orientation convention needs to be stated consistently in every document that calls the descriptor an `S^1` winding.
6. The exact unilateral speed-interval statement is currently a derived formula/claim rather than a fully self-contained theorem with all hypotheses and proof. It should not be counted as a completed theorem until that is repaired.
7. The manuscript’s statement that the oloid segment length is known should cite the primary oloid literature at the point of use, not rely only on a secondary internal audit.

## 5. Literature comparison performed

The targeted search confirms important prior art:
- Dirnböck H, Stachel H. *The Development of the Oloid* (1997) treats analytic oloid geometry and explicit rolling on a fixed tangent plane.
- Kuleshov AS, Hubbard M, Peterson DL, Gede G. *Motion of the oloid on the horizontal plane* (2011), DOI 10.20537/nd1104006, gives analytic ground-contact trajectories, no-slip kinematics and dynamic analysis. This sharply limits novelty claims around the published horizontal-plane branch.
- Standard rolling kinematics already express the no-slip velocity constraints for rigid bodies.
- Regularized/compliant contact and existence/uniqueness issues have a substantial prior literature, including work on compliant regularization of Painlevé-type contact and existence/uniqueness for discrete unilateral contact systems.
- SU(2) adjoint action, unitary conjugation, connection curvature/holonomy, degree of circle maps, Euler–Lagrange equations and complementarity energy identities are established mathematics.

Targeted public sources consulted:
- Kuleshov et al. (2011), journal page: https://nd.ics.org.ru/nd1104006/
- Kuleshov et al. (2011), MathNet record: https://www.mathnet.ru/php/archive.phtml?jrnid=nd&option_lang=eng&paperid=294&wshow=paper
- Dirnböck & Stachel (1997), *The Development of the Oloid*.
- Charles & Ballard, *Existence and uniqueness of solutions to dynamical unilateral contact problems with Coulomb friction: the case of a collection of points*.
- *On the regularization of impact without collision: the Painlevé paradox and compliance*.

This was a targeted search, not a systematic review of all relevant databases, languages, theses, patents or unpublished work. It cannot establish global priority.

## 6. Recommended theorem policy

Use the following labels in every SABNAM document:

- **Established theorem/identity:** standard result with a primary citation.
- **Model proposition:** correct consequence of the explicitly defined oloid/contact model; no novelty implied.
- **Model-specific theorem:** a theorem proved for the exact finite-dimensional constitutive model; state all assumptions and do not generalize.
- **Candidate original result:** only after a precise statement, complete proof, counterexample search and literature comparison; not yet a novelty claim.
- **Conjecture/open problem:** not proved.
- **Numerical observation:** never label as a theorem.

Do not pad the manuscript with elementary theorems to make it appear more original. Do not delete correct standard results merely because they are not novel; cite and use them honestly.

## 7. Priority work before any originality claim

1. Re-derive the unilateral speed-interval coefficients `A_i(chi)` and `B_i(chi)` from the reduced equations, with exact symbolic expressions and all chart/contact hypotheses.
2. Independently derive the signed-cycle turning density and verify endpoint orientation closure and unilateral feasibility conditions.
3. Compare those exact branch-specific results against the full Dirnböck–Stachel and Kuleshov et al. derivations, including cited references and subsequent oloid work.
4. State the oriented-versus-unoriented contact-axis convention and test all chart boundaries.
5. Run symbolic identity checks and independent numerical tests for all reduced mechanics expressions; record the exact source commit and tool versions.
6. Obtain an external mathematician/mechanics specialist’s written line-by-line proof and novelty review.
7. Only then decide whether any candidate is a genuinely new mathematical contribution. If none survives, publish the work honestly as a reproducible synthesis/reference implementation rather than an original-theory paper.

## 8. Final audit status

**Proof status:** The core displayed proofs reviewed here are largely correct under their stated assumptions. The global regularized ODE theorem is plausible and its growth/continuation argument is structurally sound, but the detailed bounds and Dini-derivative step should be made explicit. The speed-interval result needs a complete theorem proof. No external independent proof review has occurred.

**Novelty status:** No generally novel theorem established. The strongest candidates are narrow, model-specific oloid branch calculations, particularly the exact unilateral normal-load speed interval and signed-cycle turning/zero-winding calculation. Their originality is unresolved.

**Repository safety:** This audit was added as a new file on a separate audit branch. No existing manuscript, theorem, source file, release tag or frozen baseline was overwritten or modified by this audit operation.
