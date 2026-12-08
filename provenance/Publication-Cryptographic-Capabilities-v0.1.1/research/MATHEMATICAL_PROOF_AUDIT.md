# SABNAM — Mathematical Proof and Claim Audit

**Date:** 2026-12-06  
**Commit reviewed:** `602493a990fefe96f3d88361da48e6f7a4410df3`  
**Reviewer type:** internal model-assisted audit  
**Status:** preliminary; not an independent specialist review

## 1. Purpose

This audit separates statements that follow from the declared assumptions from standard mathematical facts, model-specific propositions, numerical evidence and open claims. It is not a certificate of correctness or novelty. Each displayed proof still requires independent line-by-line review before submission as a mathematical research article.

## 2. Claim classification

| Claim | Classification | Audit finding / boundary |
|---|---|---|
| Oloid convex-hull support minimum | Model-specific derivation from the declared generating circles | Formula is directly obtained by minimizing a linear functional on each circle and taking the smaller value. Check sign convention and zero-projection cases in the source proof. |
| Point-or-segment exposed-face classification | Proposition under the declared nonzero support direction | The proof must explicitly handle zero projected directions; the consolidated reference does so. |
| Constant segment length \\(\sqrt{3}r\\) | Established oloid identity | Prior literature is cited; not a novelty claim. |
| Segment no-slip twist compatibility | Elementary necessary-and-sufficient kinematic proposition | Subtract endpoint velocity constraints for necessity; affine interpolation proves sufficiency. It does not determine the trajectory. |
| Pauli decomposition and SU(2) action | Standard linear algebra and representation theory | Not a new algebra or rotation law. |
| Endpoint-factorized unitary conjugation | Standard unitary transport | Invertibility and spectral invariants follow from unitarity; no path-history encoding or cryptographic one-wayness. |
| Contact-axis winding integer | Standard degree of a circle map | Applies only to closed, continuous, nondegenerate planar axis loops in the stated contact regime. |
| Zero winding on the published branch | Branch-specific analytic result | Not a statement about all oloid paths or contact-mode changes. |
| Reduced thin-lamina and homogeneous-solid equations | Model-specific Lagrangian derivations | Mass models are distinct and must not be conflated; branch and parameter domains must accompany each equation. |
| Compliant finite-site ODE existence/uniqueness | Theorem scoped to the declared regularized finite-dimensional vector field | Does not establish well-posedness for exact rigid Coulomb contact, arbitrary set-valued laws or a continuum contact patch. |
| Compliant-model energy dissipation | Model-specific energy inequality | Applies to the specified spring, damping and regularized sliding law under the stated assumptions. |
| Frictionless simultaneous impact LCP | Finite-dimensional complementarity formulation | The implemented active-set solver has a finite contact limit and deterministic selection; not a general rigid Coulomb hybrid solver. |
| Newton–Euler acceleration | Standard rigid-body dynamics | Implementation assumes supplied external wrench; does not infer unknown contact reactions. |

## 3. Key mathematical boundary checks

### 3.1 Kinematics versus dynamics

The no-slip equations constrain an instantaneous twist. They do not provide an equation for the evolution of the scalar angular speed, the applied wrench or contact reactions. Any claim of a complete rolling dynamics law must specify those additional ingredients.

### 3.2 SU(2) connection underdetermination

The current oloid geometry and no-slip constraints do not uniquely select an additional principal SU(2) connection. On a fixed principal bundle, the space of connections is affine: adding an adjoint-bundle-valued one-form to a connection gives another connection. A physically meaningful selection rule would require additional independently justified structure. No unique specimen-derived connection is established here.

### 3.3 Compliant and rigid contact are distinct models

The finite-site penalty ODE has a regularized sliding law and no exact set-valued static-friction branch. The instantaneous impact LCP is frictionless. Neither is a complete general multi-contact rigid Coulomb hybrid solver. The two models must not be merged in prose or diagrams.

### 3.4 Global existence argument scope

The global existence/uniqueness theorem belongs only to the stated finite-dimensional regularized ODE with finite sites, fixed parameters and positive-definite inertia. A final proof review should explicitly verify the growth bound needed to rule out finite-time escape, quaternion norm preservation, and the dependence of force/torque bounds on the finite sample set. The theorem must not be generalized to unregularized or set-valued contact laws.

## 4. Novelty determination

No theorem in the current framework is classified here as a newly discovered theorem. The oloid contact geometry and rolling kinematics have direct prior literature. The SU(2), Pauli, adjoint-action, circle-degree, spatial-twist and Lax/commutator ingredients are established mathematics. The compliant ODE theorem is a model-specific well-posedness result and requires comparison with standard ODE existence theory before any novelty claim.

The current defensible contribution is a carefully specified, auditable mathematical/computational reference implementation and synthesis of distinct oloid geometry, kinematics, reduced models and numerical solvers. Whether any narrower proposition constitutes a publishable original result remains open.

## 5. External review still required

An independent reviewer should:
1. check every proof without relying on the implementation;
2. derive the support-face and contact-twist results independently;
3. audit the compliant ODE global-growth argument;
4. compare the reduced Lagrangian formulae against primary sources and independent derivations;
5. examine exact theorem statements and equation-level prior art;
6. identify counterexamples and clarify all domains and degeneracies;
7. provide a written novelty opinion.

This document is an internal audit record, not the requested independent review. No reviewer identity or approval is implied.


## 6. Equation-level internal proof checks

### 6.1 Support minimization and exposed face

For a linear functional, minimization over \\(B=\\operatorname{conv}(C_1\\cup C_2)\\) reduces to the smaller of the two circle minima. Each circle minimum is unique when its projected direction is nonzero. If one projected direction vanishes, the corresponding circle functional is constant, but the other circle has strictly smaller value for every nonzero full direction. Thus the active exposed face is a point or the segment between the two unique minimizers. This proof is valid for the stated equal-radius, perpendicular-circle construction and the stated nonzero support direction; it is not a classification for arbitrary convex hulls.

### 6.2 Constant segment length

On a tie, \\(\\rho_2-\\rho_1=q_y\\). The endpoint difference for unit radius is
\\[
d=\\left(\\frac{q_x}{\\rho_1},1+\\frac{q_y}{\\rho_1}-\\frac{q_y}{\\rho_2},-\\frac{q_z}{\\rho_2}\\right).
\\]
Using \\(q_x^2=\\rho_1^2-q_y^2\\), \\(q_z^2=\\rho_2^2-q_y^2\\), and \\(\\rho_2-\\rho_1=q_y\\), direct expansion gives \\(\\|d\\|^2=3\\). The cancellation uses \\( (1/\\rho_1-1/\\rho_2)^2=q_y^2/(\\rho_1^2\\rho_2^2)\\). This is an established oloid identity and is explicitly not a novelty claim.

### 6.3 Segment no-slip condition

Subtracting the two endpoint no-slip equations gives \\(\\omega_s\\times d=0\\). Conversely, with \\(v_s=-\\omega_s\\times x_0\\), the residual at \\(x_0+sd\\) is identically zero for all \\(s\\in[0,1]\\). This is a complete necessary-and-sufficient instantaneous kinematic statement for a straight, nondegenerate segment and a single spatial twist. It is not a dynamical equation for \\(\\omega_s(t)\\).

### 6.4 SU(2) transport

For anti-Hermitian traceless \\(\\Omega(t)\\), the propagator equation \\(\\dot U=\\Omega U\\) preserves \\(U^\\dagger U=I\\) and \\(\\det U=1\\) when \\(U(0)\\in SU(2)\\). Hence \\(X(t)=U(t)X(0)U(t)^\\dagger\\) is invertible by the inverse conjugation. The invariants are consequences of similarity. The current code implements the closed-form constant-angular-velocity map and composition of supplied lifts; it does not implement a general path-ordered integrator for arbitrary time-varying \\(\\Omega(t)\\).

### 6.5 Regularized ODE global well-posedness

The proof in \`research/REGULARIZED_CONTACT_MODEL_AND_WELLPOSEDNESS.md\` is internally coherent under its stated assumptions: finite fixed contact samples and planes, positive mass and SPD inertia, finite regularization parameters with \\(\\ell,v_s>0\\), and constant gravity. The positive-part and regularized sliding maps are locally Lipschitz. The finite sample set gives a linear-growth bound in position, translational velocity and angular velocity; rotational kinetic energy and SPD inertia control angular speed. Quaternion norm is preserved. Gronwall therefore excludes finite-time escape. This is a theorem for this particular finite-site penalty ODE only; it does not imply well-posedness of exact set-valued rigid Coulomb contact or impact switching.

### 6.6 Winding and impact solver boundaries

The winding integral is an integer degree only when the normalized axis defines a continuous, closed, nondegenerate loop in a fixed oriented plane. Discrete angular unwrapping is a numerical estimator and requires sampling fine enough to avoid unresolved jumps. The impact implementation solves a finite frictionless LCP by active-set enumeration with a finite contact cap and deterministic selection; this audit does not establish a universal existence theorem or a general physical selection principle for every redundant contact configuration.

## 7. Internal audit verdict

The stated support, segment-twist and regularized-ODE propositions are defensible under their explicit hypotheses. The matrix, winding and classical mechanics components are standard. The implementation evidence is consistent with the selected tests and examples, but finite tests do not prove the whole software correct. No generally new theorem is identified. Independent proof review and equation-level novelty review by external specialists remain mandatory for an original-theory claim.