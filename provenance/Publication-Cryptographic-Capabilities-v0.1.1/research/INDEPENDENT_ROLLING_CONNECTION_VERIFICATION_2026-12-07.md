# Independent Mathematical Verification — Local Rolling Connection

**Controlled branch:** `Publication/Cryptographic-Capabilities/v0.1.1`  
**Date:** 2026-12-07  
**Status:** independent derivation and reproducible oracle checks completed for the stated local chart; external expert review remains open.  
**Model:** unit-radius oloid, fixed upward plane normal (n=e_3), prescribed smooth point-contact orientation path.

## 1. Frozen conventions and domain

The orientation chart is
[
R(a,b,c)=R_z(c)R_y(b)R_x(a),
qquad
dot R=widehat{omega_s}R,
qquad
omega_s=(dot R R^T)^ee.
]
The body support direction is (q=R^Te_3). A fixed body point (b_*) has world position (Rb_*+p), so point no-slip gives
[
dot p=-omega_s	imes Rb_*.
]
The translational connection coefficient for coordinate (u_iin{a,b,c}) is the horizontal part
[
A_i=Pi_{e_3}!left(-omega_i	imes Rb_*ight),
qquad
omega_i=(partial_iR,R^T)^ee,
qquad
Pi_{e_3}=operatorname{diag}(1,1,0).
]
The code and formulas in this branch use unit radius. For radius (r), the support point, all (A_i), the potential and the displacement scale linearly by (r).

The certified chart used by `_chart_angles` is
[
|a|<0.1,qquad |b|<0.1,qquad cinmathbb R.
]
The restriction on (c) is unnecessary for support selection: it is rotation about the fixed plane normal. The inequalities are strict; the chart does not include its (a,b) boundary.

## 2. Independent support-branch derivation

Direct multiplication gives
[
q=R^Te_3=
egin{pmatrix}
-sin b\
sin acos b\
cos acos b
end{pmatrix}.
]
For (|a|,|b|<0.1), (cos b>0), hence
[
ho_2=sqrt{q_y^2+q_z^2}=cos b,
quad
ho_1=sqrt{sin^2b+sin^2acos^2b}.
]
For the two generating circles of the unit oloid, the minimum support values are
[
m_1=-	frac12q_y-ho_1,
qquad
m_2=	frac12q_y-ho_2.
]
Uniform bounds on this chart are
[
m_2le -cos(0.1)igl(1-	frac12sin(0.1)igr)<-0.9453,
]
[
m_1ge-	frac12sin(0.1)-sqrt2sin(0.1)>-0.1912.
]
Therefore (m_2<m_1) throughout the chart. The active support point is on circle 2, not on the tie segment:
[
oxed{b_*(a,b)=left(0,	frac12-sin a,-cos aight).}
]
This proves the branch used by the local formula throughout its declared domain. It does not extend the formula to the point/segment tie set or to other support branches.

## 3. Independent derivation of all three coefficients

The spatial angular generators obtained by differentiating the rotation matrix are
[
omega_a=(cos ccos b, sin ccos b, -sin b),
]
[
omega_b=(-sin c, cos c, 0),
qquad
omega_c=(0,0,1).
]
Substituting these generators and (Rb_*(a,b)) into
(A_i=Pi_{e_3}(-omega_i	imes Rb_*)) gives, with
(mathcal A=A_a,da+A_b,db+A_c,dc),
[
A_a=
egin{pmatrix}
(1-	frac12sin a)sin c-	frac12sin bcos acos c\
-(1-	frac12sin a)cos c-	frac12sin bcos asin c
end{pmatrix},
]
[
A_b=	frac12(2-sin a)cos b
egin{pmatrix}cos c\sin cend{pmatrix},
]
[
A_c=
egin{pmatrix}
	frac12sin asin bsin c-sin bsin c+	frac12cos acos c\
-	frac12sin asin bcos c+sin bcos c+	frac12cos asin c
end{pmatrix}.
]
These agree term-by-term with `point_contact_connection_coefficients`. The new independent oracle tests reconstruct the Euler spatial generators and compute the cross products directly rather than using the closed-form coefficient implementation.

## 4. Gauge potential and exact decomposition

A potential whose partial derivatives give the exact part is
[
Phi(a,b,c)=rac12
egin{pmatrix}
(2-sin a)sin bcos c+cos asin c\
(2-sin a)sin bsin c-cos acos c
end{pmatrix}.
]
Direct differentiation yields
[
partial_bPhi=A_b,qquad
partial_cPhi=A_c,qquad
A_a-partial_aPhi=
egin{pmatrix}sin c\-cos cend{pmatrix}.
]
Thus the existing gauge identity is
[
oxed{mathcal A=dPhi+
egin{pmatrix}sin c\-cos cend{pmatrix}da.}
]
No new term or modified formula is introduced. The potential is now stated explicitly so the former shorthand identity is independently auditable.

## 5. Curvature and sign convention

Use the convention
[
F_{ij}=partial_iA_j-partial_jA_i.
]
Differentiating the three coefficients gives
[
F_{ab}=0,qquad F_{bc}=0,qquad
oxed{F_{ac}=
egin{pmatrix}-cos c\-sin cend{pmatrix}.}
]
The sign is tied to both the stated order (F_{ac}) and the spatial-twist convention. Reversing the coordinate order changes its sign. The result is local curvature of this translational connection; it is not a cryptographic hardness statement.

## 6. Closed rectangle and exact holonomy

Take (b=0) and the positively ordered boundary
[
(0,0)	o(arepsilon,0)	o(arepsilon,delta)
	o(0,delta)	o(0,0)
]
in the ((a,c))-plane, with (0<arepsilon,delta<0.1). The integral of (dPhi) vanishes on a closed loop. Only the two (a)-edges contribute to the gauge remainder. Therefore
[
Delta p=
arepsilon
egin{pmatrix}0\-1end{pmatrix}
-arepsilon
egin{pmatrix}sindelta\-cosdeltaend{pmatrix}
=
oxed{egin{pmatrix}
-arepsilonsindelta\
-arepsilon(1-cosdelta)
end{pmatrix}.}
]
This sign and orientation agree with `point_contact_rectangle_holonomy`. With (t=	an(delta/2)),
[
Delta p=
egin{pmatrix}
-2arepsilon t/(1+t^2)\
-2arepsilon t^2/(1+t^2)
end{pmatrix},
]
which is exactly the rational expression in
`rational_point_contact_rectangle_holonomy` for rational (arepsilon,t) in its declared bounds.

## 7. Coordinate-edge integration and finite encoding boundary

The coordinate-edge integrator in `rolling_path_words.py` represents each exact edge integral as rational values plus formal rational multiples of (2atan(t)). Its (a)-edge terms are precisely the integrated gauge remainder and potential difference; its (b)- and (c)-edge terms are the corresponding potential differences. Independent composite-Simpson integrations of the direct no-slip oracle are regression-tested against all three exact edge routines.

The finite endpoint map is a separate, deliberately approximate bit-level map. It evaluates the formal arctangent terms with the documented 12-term rational Taylor polynomial and rounds to a (2^{-128}) grid. The source computes a rigorous alternating-series remainder bound before returning an endpoint. New regression tests compare representative finite endpoints against the exact symbolic path endpoint and enforce the derived sub-one-unit error bound. This comparison verifies consistency of the implementation; it does not make finite endpoint equality equivalent to equality of ideal real displacements.

## 8. Verification evidence and interpretation

The independent regression module is `tests/test_rolling_connection_independent.py`. It covers:
- direct spatial-generator/no-slip reconstruction of all three coefficients;
- strict circle-2 support selection at representative chart points, alongside the uniform analytic bound above;
- numerical differentiation of the explicit potential and the gauge remainder;
- finite-difference curvature and sign;
- exact closed-rectangle holonomy and rational half-angle form;
- all three exact coordinate-edge integrals against independent quadrature;
- finite-endpoint error against the exact symbolic endpoint.

The independent module contributes 24 parameterized regression cases. At code/test commit `afaca607a4d436ff7b3e00685ae392cbb13622f5`, [CI run 47773865782](https://github.com/AssayFlux/Sabnam/actions/runs/47773865782) passed all 271 repository tests and worked examples on Python 3.10–3.13. The tests are numerical regression evidence. The algebraic derivations in §§2–6 are the mathematical argument; the tests detect implementation/sign regressions and do not replace a formal proof assistant or external peer review.

## 9. Conclusions and open boundaries

**Passed:** the local support branch, all three one-form coefficients, explicit gauge potential, curvature components/sign, closed-rectangle displacement, rational half-angle expression and the correspondence of coordinate-edge integrals with the exact symbolic implementation have been independently re-derived and checked.

**Still open:** external expert review; formal proof-assistant verification; global continuation of this local connection across support-mode transitions; force-driven rigid Coulomb dynamics; a unique geometry-derived SU(2) coupling; and any cryptographic hardness or post-quantum claim. None follows from this local calculation.

The original formula is preserved. No replacement equation, arbitrary variable or unmotivated coupling has been added.
