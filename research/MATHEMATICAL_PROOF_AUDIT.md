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
