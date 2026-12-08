# SABNAM Formula Ledger — Initial Seed

**Status:** seeded from the first-pass audit; not yet exhaustive.  
**Rule:** every row is provisional until exact occurrences, line numbers, blob SHAs, hypotheses and independent checks are entered. The IDs are stable identifiers, not proof certificates.

| ID | Formula family / statement | Primary source locations to reconcile | Current evidence label | Required next check |
|---|---|---|---|---|
| CONV-001 | Oloid generating circles (C_1,C_2) and (B_r=\operatorname{conv}(C_1\cup C_2)) | v0.1.0 manuscript; Alpha complete reference; v0.1.1 Stage 2 model | Definition | Verify circle placement, radius and centre convention across all branches |
| GEO-001 | Projected radii `ρ₁,ρ₂` | Contact-closure and Stage 2 model | Definition | Domain and zero-projection cases |
| GEO-002 | Circle support minima `m₁,m₂` | Contact-closure; Stage 2 model | Derived | Re-derive signs from minimization convention |
| GEO-003 | Support function and signed gap `h⁻, g(T;n)` | Complete reference; Stage 2 model | Derived | Verify world/body frame, plane offset and contact sign |
| GEO-004 | Discriminator `Δ=m₁−m₂` and mode sign | Stage 2 model; switching audit | Definition | Reconcile all mode labels and sign conventions |
| GEO-005 | Point/segment exposed-face classification | Contact-closure; proof audit; manuscript | Model-specific proposition | Full proof including vanishing projected radii |
| GEO-006 | Tie identities and endpoint difference | Contact-closure; hybrid segment audits | Derived | Check all four sign arcs and endpoint orientation |
| GEO-007 | Segment length `√3 r` | Contact-closure; manuscript; Stage 2 | Established identity | Verify algebra; document prior-art status |
| KIN-001 | Spatial twist and pose derivative on `SE(3)` | Stage 2 model; rolling implementation | Standard kinematics | Freeze spatial/body convention and signs |
| KIN-002 | Point no-slip and `dot p=−ω×Rb*` | Complete reference; Stage 2; rolling code | Kinematic identity | Differentiate world point and compare code |
| KIN-003 | Segment compatibility `ω×d=0` | Contact-closure; Stage 2; tests | Necessary-and-sufficient instantaneous proposition | Re-prove endpoint subtraction and affine sufficiency |
| KIN-004 | Contact-gap derivative and frame covariance | Stage 2 model; global model tests | Model-scoped derivation | Check all frame transformations |
| HYB-001 | `∇qΔ=−d`, `d·q=0`, `||d||=√3` on tie set | Stage 2 model; homotopy proof | Model-specific identities | Derive from exact support formulas |
| HYB-002 | `dotΔ=w·(q×d)` | Stage 2 model | Kinematic identity | Check `dot q=−w×q` sign and scalar triple product |
| CONN-001 | Local rolling one-form `A=dΦ+u(c) da` | Alpha rolling connection; v0.1.1 independent verification | Chart-specific derivation | Verify exact chart, coefficient, gauge and branch |
| CONN-002 | Local curvature `F_ac` | Connection audit; independent verification | Chart-specific derivation | Recompute exterior derivative and orientation sign |
| CONN-003 | Rectangular holonomy `H(α,δ)` | Pairwise homotopy proof; connection audit | Exact local integral | Re-integrate boundary orientation and signs |
| DYN-001 | Thin-lamina inertia and reduced Lagrangian | v0.1.0 manuscript; Alpha reduced Lagrangian | Model-specific derivation | Recompute mass properties and parallel-axis terms |
| DYN-002 | Homogeneous-solid inertia and reduced Lagrangian | v0.1.0 manuscript; Alpha reduced Lagrangian | Model-specific derivation / cited inertia result | Check source, parameter convention and model separation |
| DYN-003 | Reduced Euler–Lagrange and endpoint-chart equations | Reduced Lagrangian; tests | Model-specific derivation | Derive independently, verify chart boundaries |
| DYN-004 | Contact reactions and friction-demand inequalities | Manuscript; examples; dynamics module | Model-specific diagnostics | Verify force balance and unilateral feasibility |
| ODE-001 | Finite-site regularized contact force/torque law | Regularized-contact proof; source module | Model definition | Match every constitutive term to code |
| ODE-002 | Compliant-contact energy/dissipation identity | Manuscript; regularized-contact audit | Model-specific identity | Re-derive signs and nonpositive terms |
| ODE-003 | Global existence/uniqueness for regularized finite-site ODE | Well-posedness proof; manuscript | Model-scoped theorem | Check local Lipschitz, growth bound, quaternion invariance and continuation |
| IMP-001 | Frictionless impact complementarity/LCP | Rigid-impact module; manuscript; tests | Finite model/algorithm | Re-derive sign and restitution conventions; characterize selection scope |
| ALG-001 | Pauli multiplication and commutator identities | Complete reference; algebra module | Standard algebra | Direct matrix multiplication and basis normalization |
| ALG-002 | `SU(2)` propagator invariance | Complete reference; transport module | Standard ODE/Lie-group result | Verify anti-Hermitian generator and initial condition |
| ALG-003 | Adjoint conjugation and explicit inverse | Manuscript; proof audit; crypto audit | Standard reversible map | Verify endpoint factorization and lift-sign cancellation |
| TOP-001 | Contact-axis winding integral/degree | Manuscript; winding examples | Standard topological degree under hypotheses | Define map domain/codomain; closure and nondegeneracy checks |
| SEG-001 | Tie-stratum parameterization and segment vector | v0.1.1 segment orbit audit | Model-specific derivation | Re-derive all sign branches and joins |
| SEG-002 | Quartic first integral `(dy/dτ)²=2−7y²−4y⁴` | Segment orbit and translation audits | Exact derivation claimed | Independent derivation from segment vector field |
| SEG-003 | Period `P=2√2 K(−1/8)` | Segment translation audit | Exact integral | Verify substitution and elliptic parameter convention |
| SEG-004 | Segment spinor cycle `U_cycle=−I` | Segment orbit audit | Standard holonomy theorem applied to model | Verify enclosed area, orientation and lift |
| SEG-005 | Exact translational integrand `∮h(q)R(q)dq` | Segment orbit audit | Exact identity claimed | Re-derive projection and sign |
| SEG-006 | Angular-rate identity `dotα=4y` | Segment translation audit | Exact identity claimed | Independent differentiation on all four arcs |
| SEG-007 | Exact one-cycle translation vector and magnitude | Segment translation audit | Exact closed form claimed | Verify quarter integral, four-lobe symmetry, frame and radius scaling |
| HOM-001 | Based quaternion contraction `Q_s(t)` | Pairwise homotopy proof | Explicit construction | Verify unit norm, boundary values and basedness |
| HOM-002 | Relative transversality / isolated tie crossings | Pairwise homotopy proof | Differential-topology argument | Verify hypotheses, relative perturbation and Morse projection |
| HOM-003 | (L^1) convergence and continuous lifted translation family | Pairwise homotopy proof | Analysis argument | Verify uniform bounds and almost-everywhere convergence |
| HOM-004 | Two-vector correction determinant and exact endpoint cancellation | Pairwise homotopy proof | Exact local holonomy construction | Verify determinant, bounded coefficients and chart bounds |
| HOM-005 | Winding-1/winding-3 fixed-`SE(3)` endpoint homotopy | Pairwise homotopy proof | Restricted theorem claimed proved | Re-prove all dependencies and retain exact exclusions |
| CRY-001 | Finite endpoint encodings and approximation bounds | v0.1.1 encoding/attack reports | Algorithmic/numerical | Reproduce bounds; do not interpret as security |
| CRY-002 | Equivalent-preimage attacks on tested families | v0.1.1 attack reports | Bounded computational evidence | Preserve exact test domains; not a universal impossibility theorem |

## Required expansion

This seed is only the high-level family index. Phase 1 of the master plan must expand it into one record per distinct formula and one occurrence record per branch/file/line. Every source-code equation, manuscript occurrence, example, test oracle, benchmark formula and figure annotation must be linked. No family is closed by this seed table.


## Segment-stratum occurrence-level expansion — 2026-12-08

The following records expand the initial SEG/HYB family seeds. Source paths below refer to the immutable archived v0.1.1 snapshot in this branch. Blob SHAs identify the exact source contents; line ranges are 1-based in those files. These records are internally cross-reconciled with the new synthesis at `research/theorem/SEGMENT_STRATUM_FLOW_AND_HYBRID_EXTENSION_ANALYSIS.md`. They are **not** marked fully verified: a second independent derivation and specialist review remain open.

| ID | Exact mathematical statement | Frozen source occurrence | Hypotheses / scope | Current status and remaining check |
|---|---|---|---|---|
| SEG-008 | `d·q=0`, `||d||=√3`; `ω_s=κRd`; `q̇=−κ(d×q)` for unit radius | `provenance/Publication-Cryptographic-Capabilities-v0.1.1/research/HYBRID_SEGMENT_STRATUM_ORBIT_AUDIT.md`, lines 46–75; blob `15f0c0fb2a9cd0202c0e3e8ee5f50414d9bfe615` | Unit radius, tie set, active support segment, prescribed scalar angular rate | Model-specific derivation recorded. Independently rederive all four sign arcs and check vector orientation/sign. |
| SEG-009 | `(dy/dτ)²=2−7y²−4y⁴`; `P=4∫[-1/2,1/2]dy/√(2−7y²−4y⁴)=2√2 K(−1/8)` | Orbit audit lines 76–90; blob `15f0c0fb2a9cd0202c0e3e8ee5f50414d9bfe615`; exact elliptic reduction in `HYBRID_SEGMENT_TRANSLATION_HOLONOMY_AUDIT.md`, lines 25–52; blob `f9c6dc1c91c9ae980f13b9e0307c6f55efda906e` | Unit-radius normalized orbit time; complete-elliptic-integral parameter convention (K(m)), not modulus | Exact derivation present. Independently verify the substitution, endpoint multiplicity and parameter convention. |
| SEG-010 | Equal-area tie curve gives (SO(3)) holonomy (2π) (identity); continuous (SU(2)) lift (U_{cycle}=−I) | Orbit audit lines 148–178; blob `15f0c0fb2a9cd0202c0e3e8ee5f50414d9bfe615` | Standard horizontal/parallel transport on the unit sphere; tie curve bounds equal-area regions | Standard Gauss–Bonnet/parallel-transport result applied to model. Independently verify curve simplicity, region area, orientation convention and spinor sign. |
| SEG-011 | `Δp∥=∮h(q)R(q)dq`; reference vector ((40π/27,−8π√2/27,0)); magnitude (8π√3/9) | Orbit audit lines 183–215; blob `15f0c0fb2a9cd0202c0e3e8ee5f50414d9bfe615`; exact evaluation in translation audit lines 121–186; blob `f9c6dc1c91c9ae980f13b9e0307c6f55efda906e` | Unit radius, declared initial phase/frame, complete one-cycle horizontal lift | Exact integral claimed and algebraically reduced in source. Independently verify `α̇=4y`, quarter-cycle integral, four-lobe symmetry and vector components. Numerical agreement is corroboration only. |
| SEG-012 | `Δp∥(r)=rΔp∥(1)`; reverse traversal negates displacement; (N) repeated same-direction circuits add (NΔp) | Translation audit lines 53–119; blob `f9c6dc1c91c9ae980f13b9e0307c6f55efda906e` | Geometrically similar bodies; full (SO(3)) orientation closes after each complete circuit | Exact dimensional and concatenation argument recorded. Independently verify frame/phase conventions and that no unrecorded rotation remains. |
| HYB-003 | At a (C^1) point/segment junction, (omega_s=κRd), hence (dot Δ=0); a point-side transversal limit with (dot Δ\ne0) cannot be matched by a common continuous twist | `provenance/Publication-Cryptographic-Capabilities-v0.1.1/research/STAGE_2_GLOBAL_CONTACT_PATH_MODEL.md`, lines 87–99; blob `9da33cec152889c2219c0d036ae7c07c64f21108` | (C^1) pose/twist matching at a positive-duration segment interval; contrast with piecewise-(C^1) point-to-point corners | Necessary first-order junction condition. Higher-order local continuation and sign-side conditions remain open. |

### Occurrence and chronology notes

1. The earlier portion of the orbit audit (lines 93–102 and 126–143) explicitly labels full-pose closure and exact translation as unresolved at that time. Its later follow-up §§8–10 and the companion translation audit §§2–6 supersede that *status assessment* with later derivations; they do not erase the historical chronology.
2. The exact reference translation vector has norm (8π√3/9). The earlier numerical approximation ((4.6542,-1.3164,0)) agrees with its components. The magnitude is approximately (4.8367983), not (4.6542).
3. The spinor sign (-I) is invisible to the existing adjoint conjugation (X\mapsto UXU^\dagger). It must not be described as an observable of that matrix representation.
4. The one-cycle translation is part of the complete (SE(3)) endpoint. It is not an extra independent invariant when that endpoint is retained.
5. These segment records do not close the hybrid theorem: concatenation with arbitrary point-mode intervals, endpoint-preserving homotopy completeness, and the chosen global path-space topology remain open.



## F0 / F4 audit records — 2026-12-08

| ID | Exact expression / result | Source | Independent check | Status |
|---|---|---|---|---|
| CONV-001 | `T=(R,p)`, `dot(T)T^{-1}=[hat(ω_s),v_s;0,0]`; `dot R=hat(ω_s)R`, `dot p=ω_s×p+v_s` | Archived `SABNAM_COMPLETE_MATHEMATICAL_REFERENCE.md`, blob `96f8d5874504861e854c48162c36ae4d2847821a`; archived `SABNAM_OLOID_REDUCED_LAGRANGIAN.md`, blob `4b213bfffa486fb190b2936ce95b9ab9c6440dd4` | Direct block multiplication and differentiation of `x=Rb+p`; body twist gives `ω_b=Rᵀω_s`, `v_b=Rᵀv_s` | Algebraically verified; repository-wide convention occurrence audit open |
| CONV-002 | Scalar-first quaternion: `q̇=½q⊗(0,ω_b)=½(0,ω_s)⊗q` | Archived consolidated reference, blob `96f8d5874504861e854c48162c36ae4d2847821a`; compliant ODE source blob `2897e5eeb9846f2e0659f6ede7de3137961a0f02` | Standard quaternion kinematics; multiplication side follows body/spatial angular-velocity choice | Convention frozen; all call sites still require audit |
| MECH-001 | Thin-lamina `I_b=MR² diag(5/8,1/4,5/8)` | Archived `SABNAM_OLOID_REDUCED_LAGRANGIAN.md`, blob `4b213bfffa486fb190b2936ce95b9ab9c6440dd4` | Independent centroidal disk tensors plus parallel-axis theorem | Verified for declared two-lamina assembly only |
| MECH-002 | Thin-lamina generalized inertia `A(θ)=MR²(2+2c−c²)(5c²+12c+12)/[32(1+c)²(1+2c)]`, `c=cosθ` | Same source, sections 3–4, blob `4b213bfffa486fb190b2936ce95b9ab9c6440dd4` | Independent symbolic differentiation; `A(0)=29MR²/128`; positivity proved on `−2π/3<θ<2π/3` | Algebraically verified against stated inputs; derivation of contact kinematics still needs independent geometric reconstruction |
| MECH-003 | Source `A'(θ)` polynomial formula | Same source, section 4, blob `4b213bfffa486fb190b2936ce95b9ab9c6440dd4` | Differentiate rational `a(c)`, apply `dc/dθ=−sinθ`; exact polynomial match | Symbolically verified |
| MECH-004 | `V=MgR(2+cosθ)/(4cos(θ/2))`; `V'=−MgR cosθ sin(θ/2)/[4(1+cosθ)]` | Same source, section 5, blob `4b213bfffa486fb190b2936ce95b9ab9c6440dd4` | Independent trigonometric differentiation | Symbolically verified; earlier unnormalized potential remains withdrawn |
| MECH-005 | `A θ̈ + ½A' θ̇² + V'=0`; `E=½A θ̇²+V` | Same source, section 5 | Direct Euler–Lagrange calculation and time-independent Lagrangian energy identity | Verified within the smooth one-coordinate ideal model; endpoint and contact-transition dynamics remain open |

These statuses are deliberately narrow. Algebraic confirmation of a formula does not independently validate the geometric kinematics from which its inputs were obtained, the mass model as a specimen model, or any claim of novelty.


## F1–F3 support and switching records — 2026-12-08

| ID | Exact statement | Source | Independent derivation | Status |
|---|---|---|---|---|
| GEO-001 | (m_1=-rq_y/2-r\rho_1), (m_2=rq_y/2-r\rho_2), (h_B^- =\min(m_1,m_2)) | Archived consolidated reference blob `96f8d5874504861e854c48162c36ae4d2847821a`, geometry section | Direct minimization of a linear functional over each radius-r circle and the convex-hull minimum property | Verified under declared generating-circle construction |
| GEO-002 | Active exposed face is a point or segment for every nonzero q | Same reference, Proposition 1 | Unique minimizer on each nondegenerate circle; both zero-projection cases separately excluded from being active | Verified under declared construction |
| GEO-003 | On unit tie set, (B-A=y), (AB=1/2), (A+B=\sqrt{2+y^2}) | Archived switching audit blob `4bbbde0ee1381c2295ce7dda8b7d2cbcd92c19eb` | Combine (A^2+B^2=1+y^2) with (B-A=y) | Verified |
| GEO-004 | (d=(x/A,1+y/A-y/B,-z/B)), (d\cdot q=0), (|d|=\sqrt3) | Same switching audit; consolidated reference | Direct algebra using (AB=1/2), (A^2+B^2=1+y^2) | Verified on tie set |
| HYB-001 | For normalized (delta=B-A-y), (
abla_{S^2}delta=-d) on tie set | Switching audit blob `4bbbde0ee1381c2295ce7dda8b7d2cbcd92c19eb` | Differentiate (delta); use (d\cdot q=0) | Verified for unit-radius normalized discriminator; unnormalized gradient is (-rd) |
| HYB-002 | (dotdelta=w\cdot(q\times d)); segment-compatible (w=\kappa d) implies (dotdelta=0) | Same switching audit | Combine (dot q=-w\times q) with scalar triple-product identity | Verified as first-order kinematic identity |
| HYB-004 | Transversal point-side approach with nonzero (dotdelta) cannot enter a positive-duration segment interval with a common continuous twist | Same switching audit | Segment constraint forces limiting (wparallel d), hence (dotdelta=0) | Necessary C¹ junction obstruction; not a full continuation theorem |

The detailed derivations are in `research/theorem/F1_F2_F3_SUPPORT_AND_SWITCHING_AUDIT.md`. Global tie-curve connectedness, full four-arc reconstruction, and higher-order junction continuation remain open.


## F5 regularized contact ODE — 2026-12-08

| ID | Statement | Source | Independent check / code mapping | Status |
|---|---|---|---|---|
| CONT-001 | `δ=(-g)_+`, `a=δ/(δ+ℓ)`, `N=kδ+ca(-u_n)_+`, `T=−μN u_t/sqrt(||u_t||²+v_s²)` | Archived `REGULARIZED_CONTACT_MODEL_AND_WELLPOSEDNESS.md`, blob `2897e5eeb9846f2e0659f6ede7de3137961a0f02` | Re-derived from constitutive definitions; code `compliant_contact.py::_contact_forces`, blob `052e9939981aacf2f710886eef2529500c890fce` | Conditionally verified for finite-site regularized law |
| CONT-002 | `T·u_t≤0`, damping power `ca(-u_n)_+u_n≤0`, spring power cancels penalty-energy derivative | Same source, energy section | Direct sign calculation for each contact pair | Verified for continuous ODE |
| CONT-003 | Quaternion norm invariant under `q̇=½q⊗(0,ω_b)` | Same source; implementation `_rhs` | Pure-quaternion right multiplication is skew with respect to Euclidean inner product | Verified for continuous ODE; implementation also projects/normalizes stages |
| CONT-004 | Finite-site force/torque linear-growth bound and Gronwall continuation | Same source, global existence proof | Bounded rotation, finite contact sets, `a≤1`, friction factor norm ≤1, SPD rotational-energy estimate | Conditionally verified; no continuum/set-valued extension |
| CONT-005 | Unique global solution for all (t≥0) under stated finite-site, positive-parameter, SPD-inertia assumptions | Same source theorem | Local Lipschitz + quaternion invariant + linear-growth continuation; code map reviewed | Model-specific theorem conditionally verified; external review and adversarial numerical checks pending |

Detailed proof and implementation correspondence: `research/theorem/F5_REGULARIZED_CONTACT_ODE_AUDIT.md`.
