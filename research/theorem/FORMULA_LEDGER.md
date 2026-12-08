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
