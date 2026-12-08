# F6 impact complementarity and F7 Pauli/SU(2) audit

**Controlled branch:** Publication/Novel-Theorem/v0.1.2  
**Audit date:** 2026-12-08  
**Frozen source:** Cryptographic Capabilities v0.1.1, commit 482483f56dfe1ac756e8b1e6987c8b63e32e7830  
**Review class:** internal independent derivation; not external specialist review  
**Status:** continuous algebraic identities re-derived; numerical active-set robustness and exhaustive source occurrence mapping remain open

## 1. F6 — finite frictionless impact model

### 1.1 Generalized coordinates and contact Jacobian

Use the generalized velocity
\[
\nu=\begin{pmatrix}v_C\\\omega_W\end{pmatrix},
\qquad
M=\begin{pmatrix}mI_3&0\\0&I_W\end{pmatrix},
\]
where \(v_C\) is centre-of-mass world velocity, \(\omega_W\) is world angular velocity, and \(I_W=RI_bR^T\) is the world inertia tensor. For a body-fixed contact point \(b_i\), put \(r_i=Rb_i\). With a unit outward world normal \(n_i\), its normal velocity is
\[
u_i=n_i\cdot(v_C+\omega_W\times r_i)
=\begin{pmatrix}n_i^T&(r_i\times n_i)^T\end{pmatrix}\nu
=:J_i\nu.
\]
Stacking the rows gives \(J\), and the pre-impact normal velocity vector is \(u^-=J\nu^-\).

A vector of nonnegative normal impulses \(\lambda\) changes generalized velocity by
\[
\nu^+=\nu^-+M^{-1}J^T\lambda.
\]
Consequently
\[
u^+=u^-+W\lambda,\qquad W=JM^{-1}J^T.
\]
Since \(M\) is symmetric positive definite, \(W\) is symmetric positive semidefinite. It is the finite-contact Delassus/effective-mass matrix.

### 1.2 Newton restitution complementarity

For a common Newton coefficient \(e\in[0,1]\), the unilateral post-impact condition and impulse complementarity are
\[
\lambda\ge0,\qquad
z:=u^++eu^-=W\lambda+(1+e)u^-\ge0,
\qquad
\lambda_i z_i=0.
\]
This is the LCP implemented by the archived solver. It is a frictionless, instantaneous, finite-contact law. It is not a frictional impact law, persistent-contact law, or event detector.

### 1.3 Kinetic-energy identity

The kinetic energy is \(K(\nu)=\tfrac12\nu^TM\nu\). With \(\Delta\nu=M^{-1}J^T\lambda\),
\[
\begin{aligned}
K^+-K^-
&=(\nu^-)^TJ^T\lambda
 +\tfrac12\lambda^TJM^{-1}J^T\lambda\\
&=\lambda^Tu^-+\tfrac12\lambda^TW\lambda.
\end{aligned}
\]
Complementarity gives
\[
0=\lambda^Tz
=\lambda^TW\lambda+(1+e)\lambda^Tu^-.
\]
Therefore
\[
\boxed{K^+-K^-=
\tfrac12(1-e)\lambda^Tu^-\le0,}
\]
because \(\lambda^TW\lambda\ge0\) implies \(\lambda^Tu^-\le0\) for \(e\ge0\). The impact does not increase kinetic energy for any exact solution of this LCP. For \(e=1\), energy is conserved; for \(e<1\), it is non-increasing and may decrease.

### 1.4 Exact active-set enumeration boundary

For a chosen active index set \(A\), exact complementarity requires
\[
W_{AA}\lambda_A=-(1+e)u^-_A,
\quad \lambda_A\ge0,
\]
with all inactive residuals nonnegative. If an LCP solution exists, a solution with minimal positive support has a nonsingular active principal block: otherwise a nonzero null vector of \(W_{AA}\), extended by zero, lies in the nullspace of \(W\); since \(W=JM^{-1}J^T\) and \(M^{-1}\) is positive definite, it is a dependence of the active contact rows and is orthogonal to \(u^-_A=J_A\nu^-\). One can move the active impulse along that null direction until a positive component reaches zero without changing the LCP residual, contradicting minimal support. Thus exact enumeration of independent active subsets can represent a solution whenever the LCP is feasible.

The implementation enumerates subsets in increasing size and lexicographic order, skips numerically rank-deficient blocks, and selects the first tolerance-feasible solution. It caps the contact count at 16. This is a deterministic algorithmic selection rule, not a universal physical selection principle for redundant contacts. Floating-point pivot rejection and tolerance tests mean the code is not an exact-arithmetic proof of feasibility for every ill-conditioned input.

### 1.5 Implementation correspondence and remaining checks

Frozen implementation: `src/sabnam/rigid_impact.py`, blob `d344ab399a7b6a1c3ed0f5ac5e03c3aed1741a51`; Jacobian, Delassus matrix, LCP and active-set search are in the central solver body (source lines 111–205 in the frozen file). Regression tests: `tests/test_rigid_impact.py`, blob `9c91f642bacf67b0c7423887943b288f215e9803`.

The code uses centre-of-mass world velocity, rotates body angular velocity and inertia to world coordinates, uses \(r_i\times n_i\) as the angular Jacobian block, then rotates the post-impact angular velocity back to body coordinates. Inspected tests include central/off-centre impacts, restitution, orthogonal and nonorthogonal multiple contacts, redundant and nearly redundant contacts, scale changes, tiny speeds and a relative energy guard.

**Disposition:** the mathematical LCP and energy identity are verified for the stated finite frictionless model. The numerical active-set solver remains conditionally verified; adversarial conditioning, tolerance sensitivity, and a separately implemented oracle are still required. No frictional or continuum-impact conclusion follows.

## 2. F7 — Pauli algebra and SU(2) transport

### 2.1 Pauli basis identities

For the standard Pauli matrices,
\[
\sigma_i\sigma_j=\delta_{ij}I+i\sum_k\varepsilon_{ijk}\sigma_k,
\qquad
[\sigma_i,\sigma_j]=2i\sum_k\varepsilon_{ijk}\sigma_k.
\]
Every complex \(2\times2\) matrix has the unique decomposition
\[
X=aI+w_x\sigma_x+w_y\sigma_y+w_z\sigma_z,
\]
with
\[
a=\tfrac12\operatorname{tr}X,\quad
w_x=\tfrac12(X_{12}+X_{21}),\quad
w_y=\frac{X_{21}-X_{12}}{2i},\quad
w_z=\tfrac12(X_{11}-X_{22}).
\]
These are standard basis-coordinate identities, not a new algebra.

### 2.2 Exponential and lift

For a real rotation vector \(r=\theta n\), \(\|n\|=1\), the Pauli identity gives \((n\cdot\sigma)^2=I\), hence
\[
\boxed{
U(r)=\exp\!\left(-\frac{i}{2}r\cdot\sigma\right)
=\cos\frac\theta2\,I
-i\sin\frac\theta2\,(n\cdot\sigma).
}
\]
It follows directly that \(U^\dagger U=I\) and \(\det U=1\), so \(U\in SU(2)\). The zero-vector case is \(U(0)=I\). The central sign at a full turn is \(U(2\pi n)=-I\).

### 2.3 Conjugation transport and chronological composition

The transport map is
\[
\mathcal T_U(X)=UXU^\dagger,
\qquad
\mathcal T_U^{-1}(X)=U^\dagger XU.
\]
It preserves trace, determinant and Frobenius norm. If increments \(U_1,U_2\) act in that chronological order, then
\[
\mathcal T_{U_2}(\mathcal T_{U_1}(X))
=(U_2U_1)X(U_2U_1)^\dagger.
\]
Thus the accumulated lift is left-multiplied by each new chronological increment. The implementation `compose_lifts` follows this order.

The central sign is invisible to conjugation:
\[
(-U)X(-U)^\dagger=UXU^\dagger.
\]
Accordingly, the repository's matrix-conjugation observable does not itself expose the fundamental spinor sign.

### 2.4 Implementation correspondence and limitations

Frozen modules: `src/sabnam/algebra.py`, blob `eabc9362d06403db071b5050b800e9cd87db3e88`; `src/sabnam/transport.py`, blob `76130c3e18db85c4e61ace2ce5f8efd6c775ec28`. Tests: `tests/test_algebra_transport.py`, blob `dd0414957f269e53eafd2be6b54c2b3ba35154f8`.

The code implements the stated Pauli matrices, decomposition, exponential, conjugation inverse and chronological product. Inspected tests check decomposition, the \([\sigma_x,\sigma_y]\) commutator, unitarity/determinant, inverse transport and trace/determinant/Frobenius invariance.

**Disposition:** standard Pauli/SU(2) identities and inspected implementation formulas are verified algebraically. Direct noncommuting chronological-composition and central-sign regressions now pass; full pathwise spinor coupling to rolling mechanics and exhaustive call-site mapping remain open. This representation theory does not create a new SABNAM algebra or cryptographic hardness result.

## 3. Audit limits and next obligations

- The source/test files above were inspected; this audit does not claim the complete frozen repository formula census.
- The tests were subsequently executed in theorem-branch CI; the noncommuting chronological-product and 2π/4π central-sign regressions passed on Python 3.10–3.13 (run `48025647091`).
- The numerical active-set solver needs independent randomized and adversarial conditioning tests.
- F0 still requires exhaustive occurrence scanning after the body-twist correction; F4 homogeneous-solid and reaction/friction branches remain open.
- F8 sampled winding needs a continuous-path sampling certificate; F9 is verified only on its strict local point-contact chart; F10 full-cycle translation phase assembly is now verified for the one-dimensional segment orbit.
- F11 is limited to the specified pairwise homotopy; global hybrid classification is not part of this formula audit.
- F12 endpoint encoding and cryptographic experiments require separate corrected-serialization verification. No security claim is made.


## 2.5 Baseline complex-plane reversible flow

The separate baseline module `src/sabnam/complex_flow.py`, blob `364f2a467b966505d5e159923a14cb4ca5163f66`, implements the standard ODE
\[
\dot z=i\omega z,\qquad
z(t)=z_0e^{i\omega t}.
\]
The inverse is \(z_0=z(t)e^{-i\omega t}\), and composition obeys \(\Phi_{t_2}\circ\Phi_{t_1}=\Phi_{t_1+t_2}\) for constant \(\omega\). Magnitude is preserved because \(|e^{i\omega t}|=1\). Tests: `tests/test_complex_flow.py`, blob `f57483b2b53f51b3e9b8ae297095070dd4ec1ac7`, check the closed form, magnitude, inverse, negative time and non-finite parameter rejection. This is explicitly standard reversible complex rotation, not a new SABNAM formula.

## 4.1 F7 chronological noncommuting-lift regression — 2026-12-08

The theorem branch now includes two direct regression tests in
`tests/test_algebra_transport.py`:

- A noncommuting x-axis then y-axis pair checks that sequential conjugation
  equals the chronological accumulated lift (U_2U_1), and explicitly
  differs from the reversed product (U_1U_2).
- A (2pi) rotation-vector lift is checked to equal (-I), while a
  (4pi) lift equals (+I), confirming the central sign of the stated
  double-cover convention.

These tests close the previously identified *implementation-order regression
gap* for the `compose_lifts` helper and its two-to-one central-sign convention.
They do not establish a pathwise spinor lift for the rolling mechanics endpoint:
the finite endpoint remains an (SO(3)) matrix, and the independent word-lift
experiment is not yet coupled to the continuous rolling path. This is a code
regression addition, not a new theorem or cryptographic result.


## 5. Theorem-branch adversarial and independent-oracle regression update

A direct inspection of the active theorem-branch tests/test_rigid_impact.py shows that the earlier frozen-source test summary understated current coverage. The active suite includes:

- 40 randomized one-contact cases checked against an independently computed effective-mass formula;
- 40 randomized orthogonal multi-contact cases with a componentwise closed-form oracle;
- 50 randomized nonorthogonal two-contact cases with an exact symmetric LCP oracle;
- 60 randomized three-contact cases checked against a separately coded test-only Gauss-Jordan active-set oracle;
- deterministic nearly redundant contacts, explicit near-rank-deficiency rejection, tiny-speed/tiny-mass scale checks, a large separating-speed/small approaching-speed case, and a relative energy guard.

These are implementation-level regression checks in the active theorem branch, not a proof of uniform floating-point conditioning for all admissible inputs. The independent three-contact oracle uses a test tolerance and its own finite-precision pivot cutoff; the near-rank case is a rejection test rather than a backward-error certificate. Thus F6's basic randomized/adversarial oracle gate is substantially covered, while a formal condition-number/error-bound analysis and systematic tolerance sweep remain open.


## 1.6 Tolerance and near-parallel conditioning regression expansion

The active theorem-branch tests now add:
- a 3-by-3 sweep over masses (10^{-6},1,10^6), approach speeds (10^{-9},1,10^6), and tolerances (10^{-6},10^{-9},10^{-12}) for the independently solvable single-contact case;
- symmetric two-contact cases with normals separated by (10^{-3}) and (10^{-4}) radians, where the exact active solution uses both contacts and the Delassus block becomes increasingly ill-conditioned.

The near-parallel cases are finite regression points, not a condition-number theorem. The solver's scaled pivot floor is (64\epsilon_{\rm mach}n); sufficiently near-dependent active blocks are intentionally rejected, while the global LCP search may still accept a smaller active set if its residual lies within the caller's velocity tolerance. This makes tolerance semantics part of the selected numerical solution. The implementation remains a tolerance-based solver, not an exact LCP solver for all condition numbers.



## 6. ALG-004 chronological composition and central-sign closure

The noncommuting chronological-product and \(2\pi/4\pi\) central-sign regressions are assigned the distinct ledger ID **ALG-004**. The active test blob is \`a45321d8959ad25649ff79f82143aab8ff328e3d\`; CI run \`48025647091\` passed on Python 3.10–3.13. ALG-001–003 remain the Pauli basis, SU(2) exponential and conjugation identities. The baseline complex-plane flow is separately indexed as FLOW-001; it is not ALG-004.

## 7. Internal-connection selection boundary

The F7 propagator is the standard SU(2) lift of the spatial orientation path. The F9 connection is a local translational rolling connection whose holonomy is a support-plane translation. Neither is a selected configuration-space internal SU(2) gauge connection. The affine-space non-selection theorem and its conditional consequences are audited in \`INTERNAL_CONNECTION_AND_CONTACT_POWER_AUDIT_2026-12-08.md\`. No new internal connection or physical coupling is implemented or claimed.
