

## 9. Reconciliation note for v0.1.0 publication snapshot

Sections 1–6 are a historical baseline assessment of commit `602493a990fefe96f3d88361da48e6f7a4410df3`; the earlier statement that a machine-readable benchmark campaign was not yet present was true for that baseline only. Sections 7–8 record later completed deterministic campaigns and supersede that earlier status for their specified commits. The selected campaign includes SU(2) inverse-consistency checks, diagonal and rotated SPD inertia families, smooth compliant-contact RK4 refinement, a three-stiffness analytic spring reference sweep, and finite frictionless impact cases. It is not exhaustive. The 4.6313% relative error in the rotated SPD family at condition number (10^8) remains an adverse result. Smooth RK4 order estimates do not prove convergence for nonsmooth contact activation or arbitrary stiffness/contact networks. Every result remains tied to the exact commit, configuration and CI artifacts recorded above.
