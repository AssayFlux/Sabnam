# Rolling-Connection Equation Audit — Scope and Verification Record

**Branch:** \`Publication/Cryptographic-Capabilities/v0.1.1\`  
**Date:** 2026-12-07  
**Status:** independent derivation and regression oracle checks completed for the declared local chart; external expert review remains open.

## 1. What is being audited

The local smooth point-contact model uses the spatial-twist convention

\[
\dot R=\widehat{\omega_s}R,\qquad
\omega_s=(\dot R R^T)^\vee,
\]

and the body contact point \(b\) has world position \(x=Rb+p\). Its velocity is

\[
\dot x=\dot p+\omega_s\times Rb.
\]

Ideal point no-slip gives

\[
\boxed{\dot p=-\omega_s\times Rb.}
\]

For a fixed plane normal \(n\), horizontal displacement is projected with \(\Pi_n=I-nn^T\). This is a prescribed-path kinematic relation, not a complete force-driven dynamics model.

## 2. Local chart and reported results

The rolling-connection documents use the chart

\[
R(a,b,c)=R_z(c)R_y(b)R_x(a),\qquad n=e_3.
\]

The local translational one-form is written

\[
\mathcal A=A_a\,da+A_b\,db+A_c\,dc.
\]

The research record reports the gauge decomposition

\[
\mathcal A=d\Phi+
\begin{pmatrix}\sin c\\-\cos c\end{pmatrix}da
\]

and curvature

\[
F_{ab}=F_{bc}=0,\qquad
F_{ac}=\begin{pmatrix}-\cos c\\-\sin c\end{pmatrix}.
\]

These are local-chart claims. The precise support-point branch, chart domain, orientation convention and one-form coefficient definitions must accompany any use of these identities. The local results do not establish a global contact law.

## 3. Verification status

The independent derivation and regression evidence are recorded in [Independent Rolling-Connection Verification](INDEPENDENT_ROLLING_CONNECTION_VERIFICATION_2026-12-07.md).

- [x] Re-derive the active support point and chart validity bounds from the oloid support function. The entire declared chart |a|,|b|<0.1 selects circle 2 strictly.
- [x] Substitute the no-slip constraint and confirm all three one-form coefficients from the spatial Euler generators.
- [x] Differentiate the explicit Phi and verify each component of the gauge identity.
- [x] Differentiate the one-form and verify all curvature components and sign conventions using F_ij = partial_i A_j - partial_j A_i.
- [x] Integrate a closed (a,c)-rectangle and compare with the exact displacement and rational half-angle expression.
- [x] Compare coordinate-edge integrals with independent quadrature and the exact symbolic / finite endpoint implementation, with finite approximation error kept distinct from exact-real equality.
- [x] Add an independent regression oracle in tests/test_rolling_connection_independent.py; its exact-commit CI result is recorded in the master plan.
- [ ] Obtain external expert review and, if required, formal proof-assistant verification.

The independent calculation confirms the local equations. It is not a formal proof-assistant certificate or external peer review.
## 4. Known boundaries

1. Segment contact is not the same chart as unique point contact.
2. Mode guards, transitions, reset/continuity rules and global path admissibility remain open.
3. Geometry/no-slip data do not uniquely determine a nonzero SU(2) connection.
4. Nonzero curvature and path dependence do not imply one-wayness or cryptographic hardness.
5. Finite fixed-point endpoint equality is not exact equality of ideal real endpoints.

## 5. Decision

Preserve the existing formula. Do not change it or add arbitrary terms to evade reconstruction attacks. Preserve the existing formula. The local equation audit is complete for its stated chart; external review and all global/cryptographic boundaries below remain open. Continue to treat the current finite candidates as broken for preimage-resistance purposes.
