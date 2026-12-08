# SABNAM formula ledger — occurrence register

**Status:** PARTIAL. This is a controlled register, not a complete formula census or proof certificate.  
**Frozen sources:** Alpha `26d10410c1a5a51f8ca1a58b8d2a1ba42921ed1f`; Mathematics Foundation `f723ed17b3bcf7cd723f46123cf642fbcc4b31e7`; Cryptographic Capabilities `482483f56dfe1ac756e8b1e6987c8b63e32e7830`.

## 1. Acceptance rule

Every formula occurrence must ultimately have a canonical ID, exact expression, source branch/commit/path/line/blob, definitions, units, frame, domain, assumptions, derivation, independent check, code/test mapping, literature classification and reviewer status.

The family index below is provisional. A family entry does not imply that every occurrence has been found or verified.

## 2. Canonical family index

| ID | Family | Current evidence class | Main open obligation |
|---|---|---|---|
| FLOW-001 | Constant-angular-velocity complex-plane flow | Standard linear ODE flow | Frozen-source/test occurrence mapping completed; standard result, no novelty claim |
| CONV-001 | Pose and spatial twist convention | Definition | Reconcile all occurrences and notation |
| CONV-002 | Body/spatial twist adjoint conversion, including the translational term | Standard SE(3) kinematics | Exhaustive call-site scan and frame covariance tests |
| GEO-001–007 | Projected radii, support minima, support function, discriminator, exposed face, tie identities and segment length | Model-specific geometry | Full occurrence extraction and all degenerate/sign cases |
| KIN-001–004 | Spatial/body twist, point no-slip, segment compatibility, gap derivative and frame covariance | Standard kinematics/model-specific identities | Repository-wide convention and code mapping |
| GEO-008 | Circle support minima, convex-hull minimum and exposed-face classification | Exact convex geometry | Degenerate directions and numerical tolerance-band audit |
| GEO-009 | Tie-segment length (r\sqrt3) | Reproduced oloid geometry | Literature comparison and full occurrence scan |
| KIN-005 | Point/segment no-slip compatibility and spatial twist translation | Standard rigid-body kinematics / model-specific contact face | Code tolerance and call-site scan |
| KIN-006 | (SE(3)) adjoint conversion and rigid-world-frame covariance | Standard Lie-group kinematics | Transformed support-plane offsets and exhaustive call-site mapping; 30-case covariance regression passes |
| HYB-001–004 | Tie gradient, discriminator derivative, segment tangency and junction obstruction | Model-specific kinematic results | Higher-order continuation and path-space topology |
| CONV-003 | Quaternion ordering, angular-velocity trivialization and frame conversion | Standard rigid-body kinematics / implementation convention | Exhaustive occurrence scan and cross-module tests |
| ALG-004 | Noncommuting chronological SU(2) composition and 2π/4π central-sign convention | Standard representation/implementation convention | Pathwise spinor coupling to rolling mechanics remains open |
| ALG-005 | Endpoint-factorized adjoint transport cannot retain closed-path history | Standard group/representation consequence | Only applies to the declared endpoint-conjugation observable |
| CONN-001–003 | Point-contact translational rolling one-form, curvature and rectangular translation holonomy | Chart-specific derivation | External review and global continuation across support-mode changes |
| CONN-004 | Geometry-only data do not select a unique internal SU(2) connection | Standard affine-space geometry applied to the model | Additional constitutive/variational/gauge-covariant selection principle required |
| CONN-005 | Conditional connection-transport ODE: existence, uniqueness, unitarity and continuous dependence | Standard linear ODE / Lie-group result | Requires a specified connection and prescribed regular path; no physical A selected |
| CONN-006 | Curvature criterion and small-loop holonomy expansion for a specified connection | Standard differential geometry | Example is nonphysical; physical connection selection remains open |
| DYN-001–005 | Thin-lamina/solid inertia, reduced equations, reactions and friction demand | Model-specific mechanics | Dense/adversarial reaction-solver validation, compatibility tolerance policy and specimen-specific friction feasibility |
| ODE-001–003 | Regularized finite-site contact law, dissipation and well-posedness | Model-specific ODE theorem | Independent solver and adversarial code checks |
| CONTACT-001 | Maximum-dissipation Coulomb traction has non-positive power under persistent contact | Conditional measure-valued contact result | Contact-measure existence/uniqueness and persistence are not proved |
| IMP-001 | Finite frictionless multi-contact impact complementarity | Finite algorithm/model | Formal floating-point active-set conditioning/backward error and broader tolerance sweeps; independent randomized oracles now pass |
| IMP-002 | Single frictionless normal-impact restitution energy loss | Standard impact mechanics | Restricted to one normal contact and Newton restitution |
| ALG-001–003 | Pauli algebra, SU(2) exponential and conjugation inverse | Standard mathematics | Exhaustive source/call-site mapping beyond the tested convention identities |
| TOP-001–002 | Contact-axis degree/winding | Standard topology under hypotheses | Sampling certificate for an underlying continuous path; broader hybrid path family |
| LIFT-001 | Unique continuous SU(2) lift of an SO(3) path after fixing initial lift | Standard covering-space path lifting | General path-ordered numerical lift not implemented |
| LIFT-002 | Unrestricted fixed-plane contact-pose manifold is SO(3)×R² with fundamental group Z₂ | Standard topology | Does not classify the constrained no-slip hybrid path space |
| INV-001 | Unitary conjugation preserves trace, determinant, spectrum, singular values and Frobenius norm | Standard linear algebra | No new invariant claimed |
| INV-002 | General co-moving trace/norm derivative identities and sufficient preservation/dissipation conditions | Standard matrix calculus | No nonlinear physical term selected or implemented |
| SEG-001–012 | Tie-orbit parameterization, flow, period, spinor lift and translation holonomy | Model-specific derivations / standard holonomy | Complete occurrence mapping, code correspondence and remaining spinor/connection conventions |
| HOM-001–005 | Quaternion contraction, transversality, translation continuity, endpoint correction and restricted pairwise homotopy | Internally re-derived restricted theorem | External specialist review and global constrained path-space classification |
| CRY-001–002 | Finite endpoint encoding and bounded attack experiments | Algorithmic/computational evidence | Coverage-guided serialization fuzzing and current-schema attack reruns; cryptographic NO-GO retained |
| CRY-006 | Fixed-finite-rational-alphabet state-aware DP has polynomial formal-state count O(L^(2d)), d=1+|P| | Model-specific exact-state counting lemma | Fixed alphabet and formal syntax only; no uniform bound as alphabet grows; no security claim |
| CRY-007 | Step 2/3/7/8 DP and reconstruction measurements | Historical evidence against retired seven-integer quaternion endpoint | Quarantine measured endpoint results; rerun against active 298-byte matrix schema |

## 3. Current occurrence-level records

### 3.1 Segment stratum

| ID | Expression/result | Frozen source occurrence | Scope/status |
|---|---|---|---|
| SEG-008 | \(d\cdot q=0,\ \|d\|=\sqrt3,\ \omega_s=\kappa Rd,\ \dot q=-\kappa(d\times q)\) | Archived v0.1.1 `research/HYBRID_SEGMENT_STRATUM_ORBIT_AUDIT.md`, blob `15f0c0fb2a9cd0202c0e3e8ee5f50414d9bfe615` | Unit-radius tie set; four sign arcs and first integral independently re-derived in the segment-stratum note |
| SEG-009 | \((dy/d\tau)^2=2-7y^2-4y^4\), \(P=2\sqrt2K(-1/8)\) | Orbit audit blob above; translation audit blob `f9c6dc1c91c9ae980f13b9e0307c6f55efda906e` | Verified for normalized orbit; complete source mapping remains |
| SEG-010 | One-cycle \(SO(3)\) orientation return; spinor lift \(-I\) | Orbit audit blob above | Standard equal-area holonomy under simple-loop hypotheses; implementation convention audit remains |
| SEG-011 | \(\Delta p_\parallel=(40\pi/27,-8\pi\sqrt2/27,0)\), norm \(8\pi\sqrt3/9\) | Translation audit blob above | Exact four-lobe phase assembly and full-cycle vector independently proved in segment derivation §10 |
| SEG-012 | Radius scaling, reversal and repeated-circuit translation law | Translation audit blob above and independent segment derivation §10 | Verified for the one-dimensional segment-orbit family; not a global hybrid invariant |
| HYB-003 | A globally \(C^1\) point/segment junction requires \(\dot\delta=0\) | Archived v0.1.1 Stage 2 global model, blob `9da33cec152889c2219c0d036ae7c07c64f21108` | Necessary first-order condition only |

### 3.2 Conventions and thin-lamina mechanics

| ID | Expression/result | Source | Current status |
|---|---|---|---|
| CONV-001 | \(T=(R,p)\), \(\dot T T^{-1}=(\widehat{\omega_s},v_s)\) | Archived consolidated reference blob `96f8d5874504861e854c48162c36ae4d2847821a` | Algebraically checked; all source occurrences not scanned |
| CONV-002 | \(\omega_b=R^T\omega_s,\ v_b=R^T\dot p=R^T(v_s+\omega_s\times p)\); spatial/body adjoint conversion | Derived from \(T^{-1}\dot T\) and the declared spatial twist | **Corrected:** the earlier \(v_b=R^Tv_s\) transcription omitted the adjoint translation term; exhaustive call-site scan remains open |
| MECH-001 | \(I_b=MR^2\operatorname{diag}(5/8,1/4,5/8)\) | Reduced Lagrangian blob `4b213bfffa486fb190b2936ce95b9ab9c6440dd4` | Verified for two uniform thin laminae only |
| MECH-002 | \(A(\theta)=MR^2(2+2c-c^2)(5c^2+12c+12)/[32(1+c)^2(1+2c)]\) | Same source | Symbolically checked under stated kinematics and mass model |
| MECH-003 | Analytic \(A'(\theta)\) | Same source | Symbolically checked |
| MECH-004 | Corrected \(V=MgR(2+\cos\theta)/(4\cos(\theta/2))\) and derivative | Same source | Symbolically checked; old unnormalized potential withdrawn |
| MECH-005 | Euler–Lagrange equation and energy | Same source | Checked for smooth one-coordinate ideal model |

### 3.3 Support geometry and switching

| ID | Expression/result | Source | Current status |
|---|---|---|---|
| GEO-002 | \(m_1=-rq_y/2-r\rho_1,\ m_2=rq_y/2-r\rho_2\) | Archived consolidated reference blob above | Direct circle minimization checked |
| GEO-003 | \(B-A=y,\ AB=1/2,\ A+B=\sqrt{2+y^2}\) | Switching audit blob `4bbbde0ee1381c2295ce7dda8b7d2cbcd92c19eb` | Algebraically checked on unit tie set |
| GEO-004 | \(d=(x/A,1+y/A-y/B,-z/B)\), \(d\cdot q=0,\|d\|=\sqrt3\) | Same switching audit | Algebraically checked on tie set |
| HYB-001 | \(\nabla_{S^2}\delta=-d\), \(\delta=B-A-y\) | Same switching audit | Verified for normalized discriminator; \(\nabla\Delta=-rd\) unnormalized |
| HYB-002 | \(\dot\delta=w\cdot(q\times d)\) | Same switching audit | First-order kinematic identity checked |
| HYB-004 | Transversal point-side approach cannot enter a positive-duration segment interval with common continuous twist | Same switching audit | Necessary \(C^1\) junction obstruction only |

### 3.4 Regularized finite-site ODE

| ID | Expression/result | Source | Current status |
|---|---|---|---|
| CONT-001 | \(\delta=(-g)_+\), \(a=\delta/(\delta+\ell)\), \(N=k\delta+ca(-u_n)_+\), \(T=-\mu N u_t/\sqrt{\|u_t\|^2+v_s^2}\) | Archived regularized-contact note blob `2897e5eeb9846f2e0659f6ede7de3137961a0f02` | Conditional model-law/code match |
| CONT-002 | Spring-energy cancellation and nonpositive damping/friction power | Same source | Continuous-time dissipation checked |
| CONT-003 | Quaternion norm invariance | Same source | Continuous ODE identity checked |
| CONT-004 | Linear-growth bound and Grönwall continuation | Same source | Conditional finite-site proof; external review open |
| CONT-005 | Unique global solution under declared finite-site regularization assumptions | Same source | Model-specific theorem, conditional status |

## 3.5 Pass-1 independent segment derivation (2026-12-08)

The detailed derivation is recorded in [INDEPENDENT_SEGMENT_STRATUM_DERIVATION_2026-12-08.md](INDEPENDENT_SEGMENT_STRATUM_DERIVATION_2026-12-08.md). This section records the resulting status changes without promoting numerical checks to proof.

| ID | Exact source occurrence | Independent audit result | Current status |
|---|---|---|---|
| SEG-008 | Archived orbit audit, blob `15f0c0fb2a9cd0202c0e3e8ee5f50414d9bfe615`, lines 22–83 | Re-derived \(A,B\) parameterization, four-arc closure, \(d\cdot q=0\), \(\|d\|=\sqrt3\), scalar-flow reduction and quartic first integral | **Verified for stated ideal kinematic model**; excludes force-driven timing |
| SEG-009 | Archived orbit audit, same blob, lines 80–96; translation audit blob `f9c6dc1c91c9ae980f13b9e0307c6f55efda906e`, lines 31–51 | Re-derived four-arc period and \(P=2\sqrt2K(-1/8)\), with parameter \(m\) convention | **Verified for stated normalized flow** |
| SEG-010 | Archived orbit audit, same blob, lines 128–151; translation audit, lines 54–80 | Equal-area argument and standard spherical holonomy imply identity in \(SO(3)\), continuous lift \(-I\in SU(2)\) | **Standard result under stated simple-loop/connection hypotheses**; convention and implementation audit still open |
| SEG-011 | Archived orbit audit, same blob, lines 174–228; translation audit, lines 83–185 | Re-derived projected translation one-form, angular-rate identity, paired positive-lobe integral and explicit negative-lobe phase relation; all four lobe contributions have the same world-frame phase and value | **Verified for the stated unit-radius prescribed-control segment orbit** |
| SEG-012 | Archived translation audit, blob `f9c6dc1c91c9ae980f13b9e0307c6f55efda906e`, lines 83–124 and 187–205 | Dimensional radius scaling follows from \(d(r)=rd(1)\), \(b_i(r)=rb_i(1)\), \(ds/dt=\kappa r\); reversal follows from line-integral orientation | **Conditionally verified**; repeated-cycle composition requires the full-cycle orientation/translation result and phase convention |
| HYB-003 | Archived switching audit blob `4bbbde0ee1381c2295ce7dda8b7d2cbcd92c19eb` and Stage 2 model blob `9da33cec152889c2219c0d036ae7c07c64f21108` | Not re-audited in this pass | **Unreviewed in pass 1** |

### Evidence boundary

The archived regression tests use finite differences and numerical tolerances; they are useful implementation checks but do not independently prove the identities. The full-cycle translation vector was promoted to verified only after the explicit phase assembly was added in §10 of the independent segment derivation. This pass does not close the formula census, code correspondence, literature, external-review, junction, or global-classification gates.



## 3.6 F0 core convention audit (2026-12-08)

Detailed source-to-code reconciliation is recorded in [CONVENTION_AUDIT_F0_2026-12-08.md](CONVENTION_AUDIT_F0_2026-12-08.md).

| ID | Source occurrences | Result | Status |
|---|---|---|---|
| CONV-003 | Consolidated reference blob `96f8d5874504861e854c48162c36ae4d2847821a`, lines 20–38 and 92–115; geometry blob `b5fd757827f494c521c1ce2e2d096a85363df6ae`, lines 108–169 and 208–242; rolling blob `9e40b11b9bf893c06634a98e5a24abbc1f21c2bc`, lines 44–94; compliant-contact blob `052e9939981aacf2f710886eef2529500c890fce`, lines 1–5 and 147–198 | Spatial/body angular velocity, spatial twist linear component, world COM velocity, quaternion ordering and rotation derivatives reconciled; no core sign/frame contradiction found | **Conditionally verified for inspected core modules**; exhaustive occurrence scan remains open |
| ALG-001–003 | Consolidated reference blob above, lines 117–165; algebra blob `eabc9362d06403db071b5050b800e9cd87db3e88`, lines 23–26 and 54–74; transport blob `76130c3e18db85c4e61ace2ce5f8efd6c775ec28`, lines 13–30 and 32–48; test blob `dd0414957f269e53eafd2be6b54c2b3ba35154f8`, lines 14–46 | Pauli basis, `-i/2` exponential sign and adjoint action are mutually consistent | **Verified as standard representation identities** |

**Source-quality warning:** the frozen consolidated reference blob contains control characters at lines 33, 58–59, 63, 67, 139, 147, 171, 175–176, 203 and 207. TeX command prefixes are corrupted there. The provenance snapshot remains unchanged; see the F0 audit note for exact character codes and affected commands.


## 3.7 F1 support-face and no-slip audit (2026-12-08)

Detailed derivations and implementation caveats are recorded in [SUPPORT_FACE_AND_NO_SLIP_AUDIT_F1_2026-12-08.md](SUPPORT_FACE_AND_NO_SLIP_AUDIT_F1_2026-12-08.md).

| ID | Source occurrences | Result | Status |
|---|---|---|---|
| GEO-008 | Contact-closure blob `ab505b10ac6317eb052921d1bf64ee3462dd0b70`, lines 14–49; geometry blob `b5fd757827f494c521c1ce2e2d096a85363df6ae`, lines 67–106 | Both circle minima, minimizers, convex-hull minimum and point/segment classification re-derived including zero projected directions | **Verified for stated convex-hull model** |
| GEO-009 | Contact-closure blob above, lines 51–68; rolling test blob `85a10af6a3522969e06bb11fc8a7262093b8e975`, lines 23–40 | Tie condition gives \(\rho_1\rho_2=1/2\), then exact segment length \(r\sqrt3\) | **Verified for stated unit-normal support model**; reproduced known oloid property |
| KIN-005 | Contact-closure blob above, lines 70–108; geometry blob `b5fd757827f494c521c1ce2e2d096a85363df6ae`, lines 138–169 and 185–242 | Point contact fixes spatial \(v_s\) for any supplied \(\omega_s\); segment no-slip is equivalent to \(\omega_s\times d=0\) | **Verified for instantaneous ideal no-slip kinematics** |

**Implementation qualification:** support-face activation and contact-gap detection use numerical tolerances. Exact theorem statements concern exact minima equality and exact contact. The finite-precision tolerance band is not itself a mathematical segment-contact stratum.


## 3.8 F2 pose kinematics and frame covariance (2026-12-08)

Detailed derivations are recorded in [KINEMATICS_AND_FRAME_COVARIANCE_AUDIT_F2_2026-12-08.md](KINEMATICS_AND_FRAME_COVARIANCE_AUDIT_F2_2026-12-08.md).

| ID | Source occurrences | Result | Status |
|---|---|---|---|
| KIN-006 | Contact-closure blob `ab505b10ac6317eb052921d1bf64ee3462dd0b70`, lines 70–108; geometry blob `b5fd757827f494c521c1ce2e2d096a85363df6ae`, lines 138–169 and 208–242; rolling blob `9e40b11b9bf893c06634a98e5a24abbc1f21c2bc`, lines 71–94 | Spatial/body twist adjoint conversion, point/segment pose derivatives, affine segment interpolation and rigid world-frame covariance re-derived | **Verified as mathematical identities**; direct code-level covariance regression remains open |



## 3.9 F3 switching regularity audit (2026-12-08)

Detailed derivation is recorded in [SWITCHING_REGULARITY_AUDIT_F3_2026-12-08.md](SWITCHING_REGULARITY_AUDIT_F3_2026-12-08.md).

| ID | Source occurrences | Result | Status |
|---|---|---|---|
| HYB-001 | Switching audit blob `4bbbde0ee1381c2295ce7dda8b7d2cbcd92c19eb`, lines 12–24 | \(\nabla_{S^2}\Delta=-d\) on the tie set | **Verified for the stated support model** |
| HYB-002 | Same blob, lines 26–33 | \(\dot\Delta=w\cdot(q\times d)\) | **Verified for the stated kinematic convention** |
| HYB-003 / HYB-004 | Same blob, lines 35–45 | A common C1 twist at a point/segment junction must be segment-compatible; a transversal point-side limit is obstructed | **Verified as a necessary local condition**, not a global continuation theorem |
| HYB-005 | Same blob, lines 47–65; test blob `19b7312113604c2e0fe8f7dd86bfc22eb45d2ec1`, lines 182–210 | Transverse derivative of angular control enters \(\ddot\Delta\) with coefficient \(\|q\times d\|^2=3\), permitting either sign of local quadratic departure | **Verified as a local prescribed-control calculation**; global continuation open |

The pairwise winding-1/winding-3 homotopy uses its own piecewise-C1 path convention with isolated point-to-point switches and one-sided velocity corners. It must not be conflated with the C1 point/segment junction condition or with positive-duration segment-flow arcs.


## 3.10 Pairwise hybrid homotopy proof audit (2026-12-08)

Detailed independent derivation is recorded in [BASELINE_HOMOTOPY_INDEPENDENT_PROOF_AUDIT_2026-12-08.md](BASELINE_HOMOTOPY_INDEPENDENT_PROOF_AUDIT_2026-12-08.md).

| ID | Source occurrences | Result | Status |
|---|---|---|---|
| HOM-001 | Constructive proof blob `1b247154741c39e7772c08d6b02a410f44e6cde4`, lines 7–49 | Based \(S^3\) contraction and exact \(SO(3)\) boundary loops; tie preimage is a compact 1-manifold after relative transversality | **Verified for the specified loop pair**, with boundary-fixed genericity |
| HOM-002 | Same blob, lines 92–189; rolling-connection verification blob `4a9222b9fab36bed36003673a4bd4478be690092`, lines 108–181 and 183–202 | Point-mode translation lift is continuous in homotopy parameter; two exact rectangle holonomies span the contact plane and cancel the complete translation endpoint; zero-width boundary retraces are contracted in the exact flat subchart | **Verified for the specified loop pair** |
| HOM-003 | Theorem-branch proof audit, section 4 | Smooth nonnegative defining function for the tie hypersurface yields an endpoint-fixing reparameterization with zero speed at every isolated tie time | **Explicit regularity strengthening**; avoids ambiguity at grazing ties |

The result is pairwise only. It does not prove a complete classification of all admissible hybrid paths or paths with positive-duration segment-flow intervals. External review and end-to-end regression remain open.

## 4. Important chronology and correction rules

1. Early segment-orbit records stated that full-pose closure and translation remained open. Later v0.1.1 follow-up audits supplied a one-cycle orientation and translation calculation. Preserve this chronology; independently rederive the later result.
2. The exact translation vector has magnitude \(8\pi\sqrt3/9\), approximately \(4.8367983\). The x-component is approximately \(4.6542\); these are different quantities.
3. The spinor sign \(-I\) is invisible to adjoint conjugation \(X\mapsto UXU^\dagger\).
4. The segment translation is part of the full \(SE(3)\) endpoint, not an extra coordinate when the full pose is retained.
5. The old unnormalized gravitational potential is withdrawn.
6. Thin-lamina and homogeneous-solid mass models must never be conflated.
7. The frozen Alpha 168-byte quaternion encoding remains historical and invalid as a physical orientation. The active theorem branch uses a 12-scalar/288-byte rational SO(3) payload inside a 298-byte schema-v1 envelope; the frozen Cryptographic-Capabilities 288-byte payload remains unversioned provenance. The exact-symbolic JSON object has a separate domain/version tag.

## 5. Expansion still required

The ledger is not exhaustive. Extract every occurrence from Markdown/text, Python, tests, examples, benchmarks, configuration/data, SVG and bibliography in all three frozen snapshots. Add source line ranges and blob SHAs for every occurrence, and split formulas that differ by convention, branch, model, domain or approximation.

No family is closed until all occurrences are indexed and all applicable proof gates pass.



## 3.11 F6 impact complementarity and F7 Pauli/SU(2) audit (2026-12-08)

Independent derivations and code mapping are recorded in [F6_F7_IMPACT_AND_SU2_AUDIT_2026-12-08.md](F6_F7_IMPACT_AND_SU2_AUDIT_2026-12-08.md).

| ID | Source occurrence | Result | Status |
|---|---|---|---|
| IMP-001 | Frozen `src/sabnam/rigid_impact.py`, blob `d344ab399a7b6a1c3ed0f5ac5e03c3aed1741a51`; tests blob `9c91f642bacf67b0c7423887943b288f215e9803` | Re-derived contact Jacobian, Delassus matrix, Newton restitution LCP and kinetic-energy identity; checked active-set mathematical structure | **Verified for exact finite frictionless LCP**; floating-point solver robustness and adversarial conditioning remain open |
| ALG-001–003 | Frozen `src/sabnam/algebra.py`, blob `eabc9362d06403db071b5050b800e9cd87db3e88`; `src/sabnam/transport.py`, blob `76130c3e18db85c4e61ace2ce5f8efd6c775ec28`; tests blob `dd0414957f269e53eafd2be6b54c2b3ba35154f8` | Re-derived Pauli multiplication/decomposition, SU(2) exponential, unitarity/determinant, inverse conjugation | **Verified as standard mathematics and inspected implementation identities**; full call-site coverage remains open |
| ALG-004 | Active `tests/test_algebra_transport.py`, blob `a45321d8959ad25649ff79f82143aab8ff328e3d`; `src/sabnam/transport.py`, blob `76130c3e18db85c4e61ace2ce5f8efd6c775ec28` | Noncommuting chronological product `U_2U_1`, rejection of `U_1U_2`, and `2π/4π` central signs | **Regression gap closed; CI run `48025647091` passed Python 3.10–3.13** |

### F0 correction carried forward

The earlier F0 note `F0_CONVENTION_AND_F4_THIN_LAMINA_AUDIT.md` contained the incorrect line (v_b=R^Tv_s). It has been corrected in the theorem branch by deriving (T^{-1}\dot T) directly:
[
v_b=R^T\dot p=R^T(v_s+\omega_s\times p).
]
The frozen provenance snapshots remain unchanged. The corrected file is the active convention statement; exhaustive occurrence scanning is still required to find any other stale copies.


## 3.12 F4 homogeneous-solid and reduced-mechanics audit (2026-12-08)

Independent source, scaling, axis-mapping and derivative checks are recorded in [F4_HOMOGENEOUS_SOLID_AND_REDUCED_MECHANICS_AUDIT_2026-12-08.md](F4_HOMOGENEOUS_SOLID_AND_REDUCED_MECHANICS_AUDIT_2026-12-08.md).

| ID | Source occurrence | Result | Status |
|---|---|---|---|
| MECH-006 | Frozen `src/sabnam/dynamics.py`, blob `e82fcbfe1606303b7f924581acc741cadec6dc05`; Huisman, arXiv:2603.15145v1, Eqs. 22–24 | Elliptic moments, volume normalization, fixed-mass scaling and source-to-code axis permutation reconciled; AGM values cross-checked | **Verified against primary published formula and independent numerical evaluation** |
| MECH-007 | Same dynamics blob | Homogeneous-solid reduced-inertia derivative symbolically differentiated; thin-lamina principal moments substituted into general expression reproduce thin-lamina coefficient exactly | **Verified as algebraic identities** |
| MECH-008 | Same dynamics blob; tests blob `a3c825d9c50cacef1dd87398cac48de579a01ea4` | Two-contact reaction kinematics, wrench compatibility and self-stress minimax inspected | **Analytical derivation verified; floating-point minimax error and full-domain solver validation remain open** |

The existing thin-lamina formulas MECH-001–005 remain restricted to the two-disk mass model. The homogeneous-solid tensor is not interchangeable with them.


## 3.13 SEG-011/012 full-cycle closure update (2026-12-08)

The earlier pass-1 limitation has been resolved. [INDEPENDENT_SEGMENT_STRATUM_DERIVATION_2026-12-08.md](INDEPENDENT_SEGMENT_STRATUM_DERIVATION_2026-12-08.md) §10 explicitly tracks the phase on the positive and negative lobes. It proves that each of the four lobe contributions is exactly
[
\frac{2\pi\sqrt3}{9}e^{i(\alpha_0-\beta_0)}
]
for the chosen reference lift, and therefore
[
\Delta p_\parallel=\left(\frac{40\pi}{27},-\frac{8\pi\sqrt2}{27},0\right),
\qquad \|\Delta p_\parallel\|=\frac{8\pi\sqrt3}{9}.
]
SEG-011 is now **verified for the stated one-dimensional prescribed-control segment orbit**. SEG-012 is verified for radius scaling, reversal and repeated circuits in that same orbit family. Neither result classifies arbitrary hybrid paths or adds an invariant beyond the complete (SE(3)) endpoint.


## 3.14 F8 contact-axis topology and sampled winding (2026-12-08)

Detailed derivation: [F8_CONTACT_AXIS_TOPOLOGY_AND_SAMPLED_WINDING_AUDIT_2026-12-08.md](F8_CONTACT_AXIS_TOPOLOGY_AND_SAMPLED_WINDING_AUDIT_2026-12-08.md).

| ID | Exact source occurrence | Independent audit result | Current status |
|---|---|---|---|
| TOP-001 | Frozen `src/sabnam/rolling.py`, blob `9e40b11b9bf893c06634a98e5a24abbc1f21c2bc`; `tests/test_contact_topology.py`, blob `7fc6c6dbf9700991d2c990143a58089b85de624`; Kuleshov et al. (2011), DOI `10.20537/nd1104006` | Re-derived published contact-axis components, proved normalized second component (a_y\ge7/9), and proved the published one-parameter path is null-homotopic with winding zero | **Verified for the published contact branch**; generic sample polygon degree does not certify an unknown continuous curve without a sampling/homotopy bound |

The generic winding routine computes the degree of the circular polygon determined by its samples. The source docstring's word “distinct” is not enforced by code; repeated samples are allowed and harmless for that polygonal degree. This minor wording mismatch is recorded, not silently treated as a distinctness check.

## 3.15 F9 local point-contact rolling connection (2026-12-08)

The full independent derivation is preserved in frozen provenance at `provenance/Publication-Cryptographic-Capabilities-v0.1.1/research/INDEPENDENT_ROLLING_CONNECTION_VERIFICATION_2026-12-07.md`, blob `4a9222b9fab36bed36003673a4bd4478be690092`. Source: `src/sabnam/rolling_holonomy.py`, blob `5a273bdac9a03e78ecdce3f251932132f156384e`; independent oracle tests: `tests/test_rolling_connection_independent.py`, blob `15601b4c4687c8182761ee35d6cf2a8847d1f4ee`.

| ID | Exact occurrence | Independent audit result | Current status |
|---|---|---|---|
| CONN-001 | Local chart (R=R_z(c)R_y(b)R_x(a)), (|a|,|b|<0.1) | Strict support-circle-2 dominance bound and all three translational one-form coefficients re-derived from spatial Euler generators and point no-slip | **Verified on the declared open chart** |
| CONN-002 | Same chart and source | Explicit gauge potential differentiated; (F_{ab}=F_{bc}=0), (F_{ac}=(-\cos c,-\sin c)) re-derived with stated orientation convention | **Verified on the declared open chart** |
| CONN-003 | (b=0), positively ordered ((a,c)) rectangle | Exact boundary integral (( -\epsilon\sin\delta,-\epsilon(1-\cos\delta))) and rational half-angle form re-derived | **Verified for (0<\epsilon,\delta<0.1)** |

This closes the local chart/gauge audit. It does not extend the connection across segment-contact strata or establish a global hybrid connection, force-driven law, or cryptographic hardness result.


## 3.16 F12 finite endpoint encoding and bounded attacks (2026-12-08)

Detailed derivation: [F12_FINITE_ENDPOINT_AND_CRYPTO_ATTACK_AUDIT_2026-12-08.md](F12_FINITE_ENDPOINT_AND_CRYPTO_ATTACK_AUDIT_2026-12-08.md).

| ID | Exact source occurrence | Independent audit result | Current status |
|---|---|---|---|
| CRY-001 | Frozen `src/sabnam/rolling_path_words.py`, blob `d93375efb76d8d688c81ec7a44b372ec653fe9e0`; active theorem-branch `src/sabnam/rolling_path_words.py`, blob `276dc49c9e8b0c72d85671f3e46800c0e10c626c` | Rational half-angle matrix, gauge-reduced endpoint, formal symbolic representation, 12-term Taylor remainder, 128-bit rounding bound and 288-byte payload; active schema-v1 envelope adds 10-byte domain/version header (298 bytes total) | **Verified as a deterministic finite map on the declared bounded domain**; not an exact-real equality oracle |
| CRY-002 | Frozen `src/sabnam/rolling_path_attacks.py`, blob `93439e1a9b2ba11d39ec805eaa96e4a55833ac2a`; `src/sabnam/crypto_research.py`, blob `201fec22838aaa5832c836132d1b5a834a94a102`; `src/sabnam/crypto_attacks.py`, blob `6df3ff21a5a8f983f9ce2fd571e02922c142e441` | Rational quaternion group law, chronological composition, meet-in-the-middle equation, bounded two-translation attack and three-c-level reconstruction equations checked | **Verified only for the finite restricted attack models**; generic semantic equivalence and cryptographic hardness remain unproved / NO-GO |

The F12 audit corrects an earlier conservative-bound wording: each of at most 64 a-edges contributes at most two arctangent terms, so the sum of absolute coefficients is bounded by 128. The resulting Taylor remainder remains strictly below half a (2^{-128}) output unit on the declared (|t|<10^{-2}) domain.

No cryptographic capability is established. The present bounded attack code and restricted endpoint model are research baselines only.


### CRY-003 — frozen-source divergence and active schema-v1 policy

The frozen Alpha commit `26d10410c1a5a51f8ca1a58b8d2a1ba42921ed1f` contains a 168-byte finite quaternion endpoint; it is rejected as a physical orientation encoding under CRY-004. The frozen Cryptographic-Capabilities commit `482483f56dfe1ac756e8b1e6987c8b63e32e7830` contains the corrected 288-byte rational SO(3) matrix payload. The theorem branch no longer has an unresolved choice between these formats: its active schema-v1 envelope is 298 bytes, consisting of an 8-byte `SABNAMFE` domain magic, a 2-byte big-endian version, and the 288-byte matrix payload.

The finite JSON data uses domain `org.assayflux.sabnam.finite-endpoint`, version 1. The exact-symbolic JSON endpoint uses the separate domain `org.assayflux.sabnam.exact-symbolic-endpoint`, version 1. Active tests reject wrong domain magic, unsupported versions, incorrect lengths, malformed scalar counts/types and signed-192-bit overflow. The active collision benchmark reports the schema domain/version and 298-byte size.

Active implementation blob: `276dc49c9e8b0c72d85671f3e46800c0e10c626c`; active test blob: `46af940dff3a7c8755b374449982c8c5f7e4d7d9`; active benchmark blob: `305296e173d4691989437929526af1dc3b9b2e74`. CI run `48031514850` passed 248 tests and worked examples on Python 3.10–3.13, plus the Python 3.12 benchmark, endpoint collision census, package build and Twine checks.

The active serialization version/domain gate is closed for schema v1. Broad fuzzing and exhaustive protocol-hardening remain open; no cryptographic security claim follows.
### CRY-004 — Alpha quaternion orientation factor-of-two error

In the frozen Alpha-root source `src/sabnam/rolling_path_words.py`, blob `2b889921b6ac4fea868264af4001112c55c2dc57`, `_sin_cos_half_parameter(t)` returns ((\sin\theta,\cos\theta)) for \(\theta=2\arctan t\), but `_axis_quaternion` uses these as quaternion ((\cos\theta,\sin\theta\,\hat e_i)). Under the standard double cover this represents a rotation by (2\theta). The documented (R_z(c)R_y(b)R_x(a)) orientation is therefore wrong by a factor of two on each Euler factor. The Alpha test blob `363c013289cdfa281eba2bff8fa5c6d56e40cde7` checks unit norm only, not the represented rotation. **Status: needs correction; not accepted as a valid physical orientation endpoint.** The later Cryptographic-Capabilities matrix implementation blob `d93375efb76d8d688c81ec7a44b372ec653fe9e0` is the correct rational representation and is tested against the explicit Euler matrix.


## 3.17 Frozen-branch regression evidence (2026-12-08)

See [FROZEN_BRANCH_CI_EVIDENCE_2026-12-08.md](FROZEN_BRANCH_CI_EVIDENCE_2026-12-08.md). Existing Actions runs passed tests and worked examples on Python 3.10–3.13 for the exact frozen Alpha, Math Foundation and Cryptographic-Capabilities commits. Additional benchmark/endpoint experiments ran only on Python 3.12. These are historical source-branch runs; the theorem branch has not been tested as a complete suite. The Alpha CI success did not detect the factor-of-two quaternion orientation error because its test checked only unit norm.


### CRY-005 — no pathwise spinor lift in finite endpoint schemas

The active 298-byte schema-v1 finite endpoint stores only the final (SO(3)) matrix and therefore cannot distinguish the two (SU(2)) lifts (U) and (-U). The Alpha 168-byte quaternion is not a valid Euler rotation (CRY-004) and is constructed from the final Euler state rather than by pathwise multiplication of lifted increments. The independent rational-quaternion word experiment is not coupled to the rolling endpoint. **Status: no verified pathwise SU(2) lift or central-sign observable is implemented by either finite endpoint schema.**


## 3.18 F1–F3 root implementation correspondence (2026-12-08)

The support/no-slip derivation is now mapped to the active root implementation: `src/sabnam/geometry.py` blob `b5fd757827f494c521c1ce2e2d096a85363df6ae`, `src/sabnam/rolling.py` blob `9e40b11b9bf893c06634a98e5a24abbc1f21c2bc`; regression files `tests/test_oloid_geometry.py` blob `15e05b8e037023ae40353703364d4843204b72ee` and `tests/test_rolling_constraints.py` blob `85a10af6a3522969e06bb11fc8a7262093b8e975`.

The implementation matches the derived support minima, contact minimizers, tie segment, segment no-slip compatibility, point no-slip velocity and spatial pose derivative. Frozen Alpha CI passed these tests, but the theorem branch has not been rerun and the tests do not prove global hybrid continuation.


## 3.19 F5 adaptive integration and FLOW-001 baseline-flow entries (2026-12-08)

| ID | Source | Independent check | Status |
|---|---|---|---|
| ODE-004 | `src/sabnam/integration.py`, blob `ed8d9df87866ee83228fca4c123b388a66c17774`; `src/sabnam/compliant_contact.py`, blob `052e9939981aacf2f710886eef2529500c890fce`; tests `tests/test_integration.py`, blob `b1093f7d0f9ac6eded5880637cbbdde04408cd44` | Scalar-first quaternion ODE, unit-norm invariant, sign-invariant (SO(3)) error angle, RK4 weights, step-doubling divisor 15 and (h\propto error^{-1/5}) controller checked | **Formula-consistent**; projected internal quaternion stages need a full coupled-contact convergence proof/experiment |
| FLOW-001 | `src/sabnam/complex_flow.py`, blob `364f2a467b966505d5e159923a14cb4ca5163f66`; tests `tests/test_complex_flow.py`, blob `f57483b2b53f51b3e9b8ae297095070dd4ec1ac7` | (z(t)=z_0e^{i\omega t}), inverse, composition and norm preservation re-derived | **Verified standard reversible complex rotation; not a novel SABNAM result** |


## 4. Active endpoint schema correction and regression evidence — 2026-12-08

The theorem branch has retired the Alpha-derived 168-byte quaternion endpoint from active code, because its orientation encoded twice the declared Euler angles. The active implementation stores the exact rational (SO(3)) matrix for (R_z(c)R_y(b)R_x(a)) in a 12-scalar/288-byte payload with a 10-byte domain/version header (298 bytes total). The exact-symbolic and finite JSON objects have separate domain/version tags.

The exact orientation is checked against the closed-form Euler matrix, row orthonormality and determinant +1. The theorem-branch CI run 48024924580 passed all 234 tests and worked examples on Python 3.10–3.13; Python 3.12 additionally passed benchmarks, endpoint attack census, figure generation, build and Twine checks. See `THEOREM_BRANCH_CI_REPORT_2026-12-08.md`.

The finite matrix endpoint stores (SO(3)), not a pathwise (SU(2)) lift; the binary format has no explicit version/domain-separation field; cryptographic security remains NO-GO. Formula census and other Step-1 gates remain open.


## 3.7a F1 tolerance defect and correction (2026-12-08)

The theorem-branch audit found and corrected an absolute-tolerance scale defect in `oloid_support_minimum`. The classifier now compares projected radii and circle-minimum differences against (\texttt{tol}\,\|q\|), preserving positive-scale invariance for nonzero support directions. Exact regression cases cover scales (10^{-15},1,10^{15}) for point exposure and zero-projection circle degeneracy.

- Corrected implementation blob: `775dab5a53797e62294d4a898a5cfbd31614dee9`.
- Regression test blob: `75c22cbe236f5fa5e61fb09b7c6b9d5441ffcc80`.
- Commit: `8fee567440881afa10756e9b145c770595925e7c`.
- CI run `48029803341` was queued/in progress when this note was authored; its result must be recorded only after completion.

The correction establishes scale invariance of the tolerance rule, not a uniform error bound for the numerical near-tie band. GEO-008 remains verified for the exact model; the classifier's finite-precision error analysis remains open.


### F0/F2/F4 implementation-regression updates (2026-12-08)

- **F0 / ALG-004:** `tests/test_algebra_transport.py` blob `a45321d8959ad25649ff79f82143aab8ff328e3d` now contains direct noncommuting chronological-product and 2π/4π central-sign tests. CI run `48025647091` passed Python 3.10–3.13.
- **F1 / GEO-008:** scale-invariant support-tolerance correction is recorded in §3.7a above; regression commit `8fee567440881afa10756e9b145c770595925e7c`, CI run `48029803341` passed Python 3.10–3.13.
- **F2 / KIN-006:** the 30-case rigid-world-frame covariance test blob is `e092965f2b2c95031eff88e5d2ee40658bab8655`; commit `0de5848216de43397f7b06296880f90f24e23641`, CI run `48030071801` passed Python 3.10–3.13.
- **F4 / DYN reaction reconstruction:** near-endpoint stress tests cover both mass models, both endpoint signs, four chart distances and three bounded-angular-rate scalings; commit `d182868501b1f16ad75b5f9323bc13ea2cca95e6`, CI run `48029622515` passed Python 3.10–3.13.

These regression results are implementation evidence only. They do not close the remaining analytic error-bound, source-census, or reviewer gates.


## 1.1 Automated frozen-source candidate extraction baseline

A reproducible high-recall extraction pass now reads the exact three frozen commits listed above and verifies each source blob against the inventory SHA before scanning. It covers:

- 500 source path occurrences across the three frozen commits;
- 256 distinct UTF-8 text-eligible source blobs;
- 15,753 line-level candidate occurrences;
- 5,493 whitespace-normalized exact-line fingerprints.

The candidate rows carry source branch, frozen commit, path, blob SHA, exact start/end line, candidate kind, provisional family hints, exact source line, fingerprint and `UNREVIEWED` status. The run artifact is `sabnam-formula-occurrence-candidates`, GitHub Actions run `48030849683`; the extraction script is `scripts/formula_occurrence_census.py`, blob `93c200270ebb4a9e5f5dc6e575181dfab069e32b`, added at commit `4ffb3b979a56c4ad22376cef1a25e980fd63968c`.

**Boundary:** these are candidate lines, not 15,753 proven distinct formulas. The 5,493 fingerprints are exact-line/whitespace fingerprints only; semantic equivalence, sign/frame/model differences, formula IDs, assumption extraction, derivations and code/test linkage still require review. SVG drawing coordinates, ordinary arithmetic and prose matches create false positives; formula prose without recognizable syntax can create false negatives. The candidate index is an auditable starting point, not completion of A0.


## 3.20 F8/F10 occurrence and implementation boundary refinement

- TOP-004: the generic sampled winding routine computes the degree of its shortest-geodesic polygon. The active theorem branch now additionally exposes certified_contact_axis_winding_number, which returns that degree as the continuous-path degree only under a supplied genuine angular-speed bound and actual sample times satisfying L*dt < pi/2. The caller's bound remains an external mathematical premise; the function cannot validate it.
- SEG-011/012: the segment tie-orbit, first integral, elliptic period, horizontal lift and full-cycle translation are independently derived in INDEPENDENT_SEGMENT_STRATUM_DERIVATION_2026-12-08.md. Active rolling.py and geometry.py implement instantaneous support/no-slip kinematics, not the segment-orbit ODE. Active transport.py implements generic SU(2) increments and chronological composition, not a pathwise lift of the segment trajectory. Accordingly the one-cycle spinor sign is analytic, not an implemented endpoint observable.


## Appendix A — Additional formula-family records (2026-12-08)

### A.1 DYN-005 — affine normal loads and unilateral speed interval

For the extended reduced two-contact branch, the endpoint normal loads are affine in
gravitational acceleration \(G\) and squared arc speed \(u^2\):
\[
N_i(\chi,u,G)=G A_i(\chi)+u^2B_i(\chi),\quad i\in\{A,B\}.
\]
The coefficient functions are evaluated from the unit-gravity/rest and zero-gravity/unit-speed reaction states. Intersecting \(GA_i+B_i s\ge0\) for \(s=u^2\ge0\) gives the exact real-arithmetic unilateral speed interval. See F4 audit §8 for the derivation, inequality cases, implementation map and floating-point tolerance boundary. This is a normal-load condition only, not a Coulomb or persistence theorem.

### A.2 TOP-002 — signed extended-chart contact-axis degree

For the full \(2\pi\)-periodic signed two-contact chart, the ground-plane angular turning density of the world contact axis is
\[
\rho(\chi)=n_b\cdot(\widehat d_b\times\widehat d_b')
=\frac{2(3\sin^2\chi-2)}{3\sin^2\chi-4}
=2-\frac4{4-3\sin^2\chi}.
\]
Using \(\int_0^{2\pi}(4-3\sin^2\chi)^{-1}d\chi=\pi\) gives
\(\int_0^{2\pi}\rho\,d\chi=0\). Since the world axis is a unit horizontal vector, this is zero degree for that closed signed-chart path. The result is distinct from TOP-001's \(7/9\) semicircle bound for the published Kuleshov path, and neither result covers arbitrary hybrid paths. See F8 audit §7.


### A.3 Notation crosswalk — spatial twist versus compliant slip scale

In the frozen preliminary manuscript, \(v_s\) was overloaded: F0 uses \(v_s\) for the spatial-twist linear component, while the compliant-contact regularization formula used \(v_s\) for a positive slip speed. The theorem-branch F5 audit renames the latter \(v_{\mathrm{reg}}\), matching the code field `slip_regularization_speed`. These quantities have different dimensions and roles and must never be merged during semantic formula deduplication.


### A.4 CONTACT-001, IMP-002 and CONN-004 — conditional contact power, impact loss and internal-connection non-selection

The full derivation and scope boundaries are recorded in
`INTERNAL_CONNECTION_AND_CONTACT_POWER_AUDIT_2026-12-08.md`.

- **CONTACT-001:** under persistent contact, zero normal velocity on the support of the normal measure, and maximum-dissipation Coulomb traction, \(P_c=\int u_t\cdot d\Tau\le0\). This is conditional; it does not establish a contact-measure solution or uniqueness.
- **IMP-002:** for one frictionless normal impact with \(m_{\rm eff}>0\), \(v_n^-<0\) and \(e\in[0,1]\), \(\Delta K_n=-\tfrac12m_{\rm eff}(1-e^2)(v_n^-)^2\le0\). This is not a multi-contact frictional impact theorem.
- **CONN-004:** the set of connections on a fixed principal \(SU(2)\) bundle is affine over \(\Omega^1(Q;\operatorname{ad}P)\). For positive-dimensional \(Q\), nonzero adjoint-valued one-forms exist locally with compact support, so geometry/contact constraints alone cannot select a unique internal connection. The F9 translational rolling connection and F7 orientation lift are different objects.

These are standard mathematical results/limitations applied to the declared model, not a new physical internal coupling.


### A.5 LIFT-001 and LIFT-002 — spinor path lifting and unrestricted contact-pose topology

The proofs and scope boundary are recorded in
`SPINOR_PATH_LIFT_AND_CONTACT_POSE_TOPOLOGY_AUDIT_2026-12-08.md`.

- LIFT-001 is the standard path-lifting theorem for the double cover \(SU(2)\to SO(3)\). A continuous pose orientation path has a unique continuous lift once its initial lift is fixed; a continuous point/segment switch does not create a sign reset.
- LIFT-002 follows from \(\mathcal C_n\cong SO(3)\times\mathbb R^2\), hence \(\pi_1(\mathcal C_n)\cong\mathbb Z_2\). The endpoint spinor sheet distinguishes the two unrestricted continuous path-homotopy classes.
- Neither result classifies the finer no-slip constrained hybrid path space. The current H1 proof is only the specified winding-1/winding-3 pairwise theorem; the global constrained classification remains open.


### A.6 ALG-005, CONN-005 and CONN-006 — endpoint no-go and conditional connection theory

The proof and source mapping are in
`INTERNAL_CONNECTION_AND_CONTACT_POWER_AUDIT_2026-12-08.md`, §§6–8.

- ALG-005: the current adjoint-only endpoint-conjugation state cannot retain closed-path history when the lift endpoint is central/trivial; this is a no-go for that observable, not for an enlarged state.
- CONN-005: for a specified continuous \(\mathfrak{su}(2)\)-valued connection along a prescribed piecewise-\(C^1\) path, the linear transport ODE has a unique global solution in \(SU(2)\), with the stated generator continuous-dependence bound.
- CONN-006: the curvature \(F_A=dA+A\wedge A\) controls leading small-loop holonomy; the explicit \(A=\kappa xT_3\,dy\) example is mathematical only and is not a physical oloid law.
- INV-001/002: standard unitary-similarity invariants and general co-moving derivative identities; neither supplies a new physical invariant or nonlinear coupling.


### A.7 CRY-006 / CRY-007 — fixed-alphabet DP bound and attack-evidence schema reconciliation

The derivation and source mapping are in
`FROZEN_SOURCE_UNDELIMITED_MATH_REVIEW_2026-12-08.md`, §§3–4.

- CRY-006: for a fixed finite rational half-angle alphabet and fixed start state, the current Euler state ranges over a constant finite set. Each of two formal translation coordinates has \(d=1+|P|\) rational coefficients. After \(L\) transitions, the scaled integer coefficients are \(O(L)\), giving \(O(L^{2d})\) formal DP states per layer. The result is a model-specific formal-syntax bound, not a semantic equality oracle.
- CRY-007: Step 2/3/7/8 empirical endpoint attack results were measured against the retired seven-integer quaternion schema. The active theorem-branch binary schema is 298 bytes (10-byte magic/version header plus twelve signed 24-byte matrix entries). Historical endpoint collision/multiplicity/reconstruction results are quarantined pending active-schema reruns.
