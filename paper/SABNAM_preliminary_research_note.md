# SABNAM: Toward an Oloid-Inspired Framework for Continuous Reversible Geometric–Algebraic Systems

**Author:** Md Safarujjaman  
**Affiliation:** Independent research; AssayFlux  
**Version:** Preliminary concept note, 0.1  
**Status:** Research proposal, not a peer-reviewed paper

## Abstract

This note proposes SABNAM (working expansion: *Spatial Algebraic Basis for Nonlinear Analysis of Motion*) as a research programme motivated by the geometry and rolling motion of the oloid. The programme aims to investigate coupled spatial, algebraic, and complex-valued states evolving under continuous transformations, with particular attention to reversibility and conserved quantities. A standard complex rotation flow is presented as a baseline example. The note does not claim a new mathematical structure, theorem, or cryptographic primitive. Its purpose is to define research questions, a staged methodology, and criteria for establishing mathematical novelty.

## 1. Motivation

The oloid provides a concrete geometric object whose rolling motion connects shape, orientation, contact geometry, and time evolution. Existing work has studied its geometry and kinematics; therefore, the oloid itself and its rolling behaviour are not claimed here as new. SABNAM asks whether this geometric inspiration can motivate a carefully defined framework for studying continuous transformations of coupled geometric and algebraic states.

## 2. Research objectives

The initial objectives are:

1. Define a state space combining position, orientation, and algebraic variables.
2. Specify continuous evolution laws on that state space.
3. Establish conditions under which the evolution is unique and reversible.
4. Identify candidate invariants and prove whether they are preserved.
5. Build reproducible computational experiments.
6. Assess whether any resulting mathematical problem has a useful application, without presuming cryptographic hardness.

## 3. Preliminary mathematical language

Let a candidate state be

    X(t) = (q(t), R(t), z(t), p(t)),

where q is a position vector, R is an orientation representation, z is a complex-valued variable, and p denotes optional auxiliary variables. A candidate evolution law is

    dX/dt = V(X), for an autonomous system.

Where existence and uniqueness conditions hold, denote the solution map by Phi_t. A flow satisfies

    Phi_(t+s) = Phi_t o Phi_s

on its valid domain. If negative-time evolution exists and is unique, then

    Phi_(-t) o Phi_t = Id.

These equations summarize standard theory of flows. A future SABNAM contribution would need to define a specific state space and vector field and prove a genuinely new property, not merely restate these identities.

## 4. Baseline example: complex rotation

Consider

    dz/dt = i * omega * z,     omega in R.

The solution is

    z(t) = z(0) exp(i omega t).

It has the properties

    |z(t)| = |z(0)|

and

    z(0) = z(t) exp(-i omega t).

This example illustrates continuous evolution, magnitude preservation, and exact analytic reversibility. It is standard mathematics and serves only as a reference test for the software.

## 5. Proposed investigation

The research will examine whether the complex state can be coupled to geometric orientation and oloid-inspired configuration variables. Candidate questions include:

- Which configuration space correctly represents the oloid's pose?
- What constraints describe rolling without slipping?
- Can a coupled evolution law be written intrinsically on that configuration space?
- Which quantities, if any, are conserved?
- Under what assumptions is the evolution invertible?
- Does the resulting system reduce to a known model or reveal a distinct theorem?

## 6. Computational methodology

The initial Python implementation provides the analytic complex-rotation baseline. Future experiments should compare numerical integration with analytic solutions, quantify reversibility error, track invariant drift, and use randomized tests to search for counterexamples. Computation can suggest conjectures and expose bugs; proofs are required for mathematical claims.

## 7. Cryptographic scope and limitations

Reversibility alone is not a cryptographic hardness assumption: an invertible transformation may be easy to compute in both directions. A cryptographic application would require a precisely defined problem, a threat model, reduction or other defensible security argument, and extensive independent cryptanalysis. No quantum-resistance claim is made in this note.

## 8. Conclusion

SABNAM is proposed as a structured research programme, not as an established mathematical discipline. Its first task is to define an oloid-inspired geometric state model and investigate its continuous reversible dynamics. Novelty will be claimed only after comparison with existing literature and proof of original results.

## References and starting literature

1. H. Dirnböck and H. Stachel, “The Development of the Oloid,” *Journal for Geometry and Graphics* (1997). The work studies analytic properties and rolling of the oloid.
2. A. S. Kuleshov, M. Hubbard, D. L. Peterson, and G. Gede, “Motion of the Oloid-toy,” ENOC 2011. Kinematic analysis and dynamic simulation of oloid motion. [Conference paper PDF](https://istina.fnkcrr.ru/download/9649068/1uYAqh%3AwJXo4KRDp1SghqmJAA6senpAi1HbTWGC91raWUhBqMo/).
3. Y. I. Sobolev et al., “Solid-body trajectoids shaped to roll along desired pathways,” *Nature* 620, 310–315 (2023), DOI: [10.1038/s41586-023-06306-y](https://doi.org/10.1038/s41586-023-06306-y). Related work on rolling bodies and prescribed trajectories.
4. Standard references on ordinary differential equations, dynamical systems, Lie groups, and geometric mechanics should be added after the literature review is completed.

---
This manuscript is an initial project proposal. It is not ready to be represented as a completed discovery or submitted as a results paper.
