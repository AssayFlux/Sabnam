# Rolling-Connection Equation Audit — Scope and Verification Record

**Branch:** \`Publication/Cryptographic-Capabilities/v0.1.1\`  
**Date:** 2026-12-07  
**Status:** documentation scope recorded; independent symbolic rerun remains pending.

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

This file records the scope and equations to be independently checked. It does **not** claim a fresh symbolic proof or an independent reproduction of every coefficient. The prior branch documents and implementations remain the evidence sources until the checks below are executed and recorded.

- [ ] Re-derive the active support point and chart validity bounds from the oloid support function.
- [ ] Substitute the no-slip constraint and confirm all three one-form coefficients.
- [ ] Differentiate the stated \(\Phi\) and verify each component of the gauge identity.
- [ ] Differentiate the one-form and verify all curvature components and sign conventions.
- [ ] Integrate a closed \((a,c)\)-rectangle and compare with the exact displacement and implementation.
- [ ] Compare coordinate-edge integrals with the finite encoding implementation.
- [ ] Record exact software versions, commands, outputs and independent review.

## 4. Known boundaries

1. Segment contact is not the same chart as unique point contact.
2. Mode guards, transitions, reset/continuity rules and global path admissibility remain open.
3. Geometry/no-slip data do not uniquely determine a nonzero SU(2) connection.
4. Nonzero curvature and path dependence do not imply one-wayness or cryptographic hardness.
5. Finite fixed-point endpoint equality is not exact equality of ideal real endpoints.

## 5. Decision

Preserve the existing formula. Do not change it or add arbitrary terms to evade reconstruction attacks. Complete the checklist above before marking the local equation audit independently verified. Continue to treat the current finite candidates as broken for preimage-resistance purposes.
