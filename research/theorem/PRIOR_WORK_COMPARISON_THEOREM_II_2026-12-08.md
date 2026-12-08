# Prior-work comparison: SABNAM Theorem II and classical oloid rolling

**Date:** 2026-12-08  
**Repository branch:** \`Theorem\`  
**Compared work:**
1. H. Dirnböck and H. Stachel, “The Development of the Oloid,” *Journal for Geometry and Graphics* 1 (1997), 105–118.
2. A. S. Kuleshov, M. Hubbard, D. L. Peterson and G. Gede, “Motion of the oloid on the horizontal plane,” *Russian Journal of Nonlinear Dynamics* 7 (2011), 825–835, DOI: 10.20537/nd1104006.

This is an equation-level comparison of the geometric and segment-contact part of Theorem II. It is not a comprehensive search of all rolling-holonomy literature and does not establish priority.

## 1. Coordinate and model identification

The SABNAM generating circles are
\[
C_1:\ x^2+(y+1/2)^2=1,\ z=0,\qquad
C_2:\ x=0,\ (y-1/2)^2+z^2=1.
\]
Dirnböck–Stachel equation (1), p. 106, gives exactly these two unit circles. Kuleshov et al. define the same body as the convex hull of two equal perpendicular disks whose boundary circles pass through the opposite disk centres (pp. 825–826). Thus the body itself and the coordinate normalization coincide.

**Result:** exact model match; no novelty claim for the oloid construction.

## 2. Support points, common generators, and the tie set

SABNAM uses
\[
m_1=-y/2-A,\quad m_2=y/2-B,\quad
A=\sqrt{x^2+y^2},\quad B=\sqrt{y^2+z^2}.
\]
The unique minimizers are
\[
b_1=(-x/A,-1/2-y/A,0),\quad
b_2=(0,1/2-y/B,-z/B).
\]
Equality \(m_1=m_2\) is \(B-A=y\), and its exposed face is the generator segment \([b_1,b_2]\).

The earlier papers formulate the same geometry through common tangent planes and their generator segments \(AB\). Dirnböck–Stachel, pp. 105–107, explicitly describe the developable torse as the envelope of planes tangent to both circles, with \(AB\) its generator. Their parametrization of the second circle by the first-circle parameter is equation (6), p. 107. Kuleshov et al. derive the relation between the two contact-circle parameters in their equation (9), pp. 831–832.

The SABNAM \(\Delta=0\) condition is therefore the support-normal formulation of the classical common-generator condition. The point-or-segment support theorem is a useful exact convex-support statement for this model, but it should not be presented as discovery of a new oloid surface or generator geometry.

## 3. Constant segment length

SABNAM proves
\[
d=b_2-b_1,\quad d\cdot q=0,\quad \|d\|=\sqrt3.
\]
Dirnböck–Stachel prove in Theorem 1, p. 107, that every generator \(AB\) has length \(\sqrt3\), equations (5)–(6). Kuleshov et al. independently state \(AB=R\sqrt3\) after their equation (9), p. 832.

**Result:** the constant \(\sqrt3\) length is established prior work. The algebraic proof in SABNAM is a support-coordinate derivation of that known fact.

## 4. Segment no-slip and angular-velocity direction

SABNAM's segment no-slip condition is
\[
v+\omega_s\times x_0=0,\quad
\omega_s\times(x_1-x_0)=0.
\]
Hence the angular velocity is parallel to the contact segment.

Kuleshov et al., Lemma 2, pp. 828–830, explicitly state that when the oloid has two no-slip contact points \(A,B\), its angular-velocity vector is collinear with \(\overrightarrow{AB}\). This is precisely the physical constraint used by SABNAM. SABNAM's endpoint-affine proof strengthens the statement to the necessary-and-sufficient condition for no slip at every point of the whole segment, but the resulting angular-axis constraint is not new.

## 5. Exact change of parameter between the two tie-curve descriptions

Let \(u\) be the arc-length parameter on the first generating circle used by Dirnböck–Stachel and Kuleshov et al.; for unit radius it is also their angular parameter. Put \(c=\cos u\), and define
\[
a(u)=\frac{1}{\sqrt{2(1+c)}}.
\]
On the branch where the second contact point has negative \(z\)-coordinate, matching the classical contact points with the SABNAM support minimizers gives
\[
q(u)=(-a\sin u,\ a\cos u,\ a\sqrt{1+2c}).
\]
Indeed, substituting this into the SABNAM minimizers gives
\[
b_1=(\sin u,-1/2-\cos u,0),
\]
\[
b_2=(0,1/2-\frac{\cos u}{1+\cos u},
-\frac{\sqrt{1+2\cos u}}{1+\cos u}),
\]
which are exactly the classical \(A,B\) contact points in Kuleshov et al., equation (9), p. 832, and Dirnböck–Stachel equations (2) and (4), pp. 106–107 (with the lower \(z\)-branch).

From the SABNAM definitions \(y=\frac12\sin\theta\) and \(xz=\frac12\cos\theta\), this yields the exact parameter map
\[
\sin\theta=\frac{\sqrt2\cos u}{\sqrt{1+\cos u}},\qquad
\cos\theta=-\frac{\sin u\sqrt{1+2\cos u}}{1+\cos u}.
\]
The pair on the right has unit squared norm, so it defines the global angle continuously on this branch. Differentiating and using
\[
\sqrt{8+\sin^2\theta}
=\frac{\sqrt2(2+\cos u)}{\sqrt{1+\cos u}}
\]
gives
\[
\frac{d\theta}{du}
=\frac{\sqrt2(2+\cos u)}
{2\sqrt{1+\cos u}\sqrt{1+2\cos u}},
\qquad
\boxed{\frac{d\tau}{du}=\frac{1}{2\sqrt{1+2\cos u}}}.
\]
As \(u\) runs from \(-2\pi/3\) to \(2\pi/3\), \(\theta\) runs from \(-\pi/2\) to \(3\pi/2\): this is a \(2\pi\)-long half of the SABNAM \(4\pi\) closed tie orbit. The full SABNAM orbit is the closed continuation through the symmetry-related second half.

**Result:** the \(\theta\)-parametrization and its normalized-time equation are a global reparameterization of the classical rolling branch and its symmetry continuation. The elliptic-integral period is a new closed form in this chosen normalized time, but it does not describe a new physical rolling motion.

## 6. Ruling-direction angle: exact identity with the classical developed-generator angle

Set the phase so that \(\alpha=\pi/2\) at \(u=0\). From the SABNAM formula
\[
\alpha=\frac{\pi}{2}-2\arcsin(\cos\theta/3)
\]
and the parameter map above, direct simplification gives
\[
\boxed{\sin\alpha=
\frac{7+7c+4c^2}{9(1+c)}},
\qquad
\boxed{\cos\alpha=
-\frac{4(2+c)\sin(u/2)\sqrt{1+2c}}{9(1+c)}}.
\]
Kuleshov et al., pp. 833–834, derive the direction of the developed generator as the angle \(\alpha_{\rm dev}+\gamma\) and give the same sine and cosine expressions (their equations following the contact-trajectory integration). Dirnböck–Stachel, equation (17), p. 111, give the same expressions on the positive-\(u\) branch. For negative \(u\), the signed \(\sin(u/2)\) form is the continuous branch of the angle-sum formula; an unsigned square-root version must be restricted to the positive branch.

This is a particularly strong equivalence: the SABNAM ruling-angle evolution is not a new angle law. It is the same classical generator direction expressed in the \(\theta\)-time coordinate. The differential identity \(d\alpha/d\tau=4y\) is a compact support-coordinate form of that known evolution.

## 7. Elliptic period

SABNAM obtains
\[
P=\int_0^{4\pi}\frac{d\theta}{\sqrt{8+\sin^2\theta}}
=2\sqrt2 K(-1/8).
\]
Under the parameter map, the classical \(u\)-interval corresponds to half the closed tie orbit and
\[
\frac P2=
\int_{-2\pi/3}^{2\pi/3}
\frac{du}{2\sqrt{1+2\cos u}}.
\]
The older papers use \(u\) as a circle arc-length parameter and give explicit rolling formulas; they do not state this elliptic-integral period in the SABNAM normalized time. It is a useful exact period expression for the chosen parameterization, not evidence of a new rolling trajectory.

## 8. Translation: comparison with the explicit classical pose formula

Dirnböck–Stachel Theorem 4, pp. 114–115, gives an explicit rigid-motion formula for the oloid rolling on the tangent plane, including the translation of its centre \(O\). This is stronger prior kinematic information than a mere contact-point trajectory. It means the translation part of SABNAM Theorem 7 must be treated as an extraction from an already explicit rolling motion, not as discovery of a new translational rolling law.

On the regular positive-\(u\) branch, differentiate the centre-path coordinates in Dirnböck–Stachel Theorem 4 and substitute the parameter map. The resulting horizontal derivative agrees with the SABNAM no-slip integrand
\[
\frac{dp_\parallel}{du}
= i\sqrt3\,h(u)e^{i\alpha(u)}
\frac{1}{2\sqrt{1+2\cos u}},
\qquad
h(u)=-\frac{2+\cos u}{2\sqrt{2(1+\cos u)}}.
\]
Equivalently, its real components are
\[
\frac{dI_O}{du}
=\frac{\sqrt3(2+c)(7+7c+4c^2)}
{36(1+c)\sqrt{2(1+c)(1+2c)}},
\]
\[
\frac{dII_O}{du}
=\frac{\sqrt3(2+c)^2\sin(u/2)}
{9(1+c)\sqrt{2(1+c)}}.
\]
The second identity follows by direct differentiation of the centre-path formula in Theorem 4; the first follows by differentiating its first coordinate and simplifying on the positive branch. This check confirms that the SABNAM horizontal translation differential is the same classical rolling translation on the compared branch.

The two papers do not, in the passages checked, state the full closed-\(4\pi\)-orbit \(SE(3)\) displacement as a holonomy theorem. SABNAM's integral is therefore a closed-orbit assembly and exact evaluation of the known local rolling motion. Whether that assembled value is independently novel is unresolved; a broader search of geometric-phase and rolling-holonomy literature is required.

## 9. Orientation return and the SU(2) lift

The two compared papers give explicit rolling motions, but do not formulate the closed tie orbit as a loop in \(SO(3)\), nor discuss the endpoint of its continuous \(SU(2)\) lift. SABNAM's use of spherical holonomy to show identity return in \(SO(3)\) and a sign change in \(SU(2)\) is an application of standard covering and parallel-transport theory to this particular closed support-normal curve.

This is not a new theorem about \(SO(3)\), \(SU(2)\), or spherical holonomy. Mark Levi's 1993 paper explicitly studies convex surfaces rolling along a fixed plane and relates their kinematics to parallel transport, Gauss–Bonnet, and geometric phases in \(SO(3)\). This makes the holonomy method itself established prior theory. The remaining possible contribution is the exact computation for this particular oloid support-normal loop, whose priority remains unresolved pending a broader comparison.

## 10. Phase convention correction required in the manuscript

In the manuscript,
\[
\alpha(\theta)=\alpha_*-2\arcsin(\cos\theta/3)
\]
uses \(\alpha_*\) as an integration constant. Therefore \(\alpha(0)\ne\alpha_*\); rather
\[
\alpha(0)=\alpha_*-2\arcsin(1/3).
\]
For the stated example
\[
q_0=(1,0,1)/\sqrt2,\quad R_0=R_y(-\pi/4),\quad
e_0=(\sqrt2,1,0),
\]
the initial angle is \(\arg(e_0)=\arctan(1/\sqrt2)\), and hence
\[
\alpha_*=\arctan(1/\sqrt2)+2\arcsin(1/3).
\]
Then
\[
\sin\alpha_*=\frac{5\sqrt3}{9},\quad
\cos\alpha_*=\frac{\sqrt6}{9},
\]
and
\[
-i\frac{8\sqrt3\pi}{9}e^{i\alpha_*}
=\frac{40\pi}{27}-i\frac{8\sqrt2\pi}{27}.
\]
Thus the displayed reference translation vector is consistent. Using \(\arg(e_0)\) directly as \(\alpha_*\) would rotate the vector incorrectly. The article draft has been amended to make this phase convention explicit.

## 11. Equation-by-equation status table

| SABNAM item | Prior-work comparison | Status |
|---|---|---|
| Two generating circles / convex hull | Dirnböck–Stachel eq. (1); Kuleshov definition | Established |
| Common tangent plane / ruling segment | Dirnböck–Stachel §§1–2 | Established |
| Constant segment length \(\sqrt3\) | Dirnböck–Stachel Theorem 1; Kuleshov p. 832 | Established |
| Angular velocity parallel to segment | Kuleshov Lemma 2 | Established |
| Tie set in support-normal coordinates | Equivalent to classical common-generator condition | Reparameterization |
| \(y=\frac12\sin\theta, xz=\frac12\cos\theta\) | Exact map to classical circle parameter \(u\) | Reparameterization |
| \(d\theta/d\tau=\sqrt{8+\sin^2\theta}\) | Exact transformed classical branch | Reparameterization |
| \(d\alpha/d\tau=4y\) | Equivalent to classical \(e_{AB}\) angle formulas | Reparameterization |
| Elliptic period \(2\sqrt2K(-1/8)\) | Closed normalized-time expression; not stated in these papers | New expression, not new motion |
| Segment translation differential | Matches Dirnböck–Stachel explicit pose derivative on regular branch | Established motion, re-expressed |
| Full closed-orbit translation vector | Not stated explicitly in the two papers checked | Candidate derived consequence; novelty unresolved |
| \(SO(3)\) return / \(SU(2)\) sign | Not formulated in these two papers; uses standard holonomy/covering theory | Model-specific application; novelty unresolved |

## 12. What this comparison does not prove

- It does not prove that the closed-cycle translation formula is absent from all prior literature.
- It does not prove the SU(2) sign observation is new in rolling-body geometry.
- It does not compare every later paper on oloid rolling, geometric phases, reconstruction, or rolling holonomy.
- It does not validate Theorem III or Theorem IV; those require their own proof and prior-art audits.
- It does not imply any cryptographic hardness or security property.

## References

- Dirnböck, H. and Stachel, H. (1997). “The Development of the Oloid.” *Journal for Geometry and Graphics* 1(2), 105–118. [Publisher PDF](https://www.heldermann-verlag.de/jgg/jgg01_05/jgg0113.pdf).
- Kuleshov, A. S., Hubbard, M., Peterson, D. L. and Gede, G. (2011). “Motion of the oloid on the horizontal plane.” *Russian Journal of Nonlinear Dynamics* 7(4), 825–835. DOI: [10.20537/nd1104006](https://doi.org/10.20537/nd1104006). [Full text](https://www.mathnet.ru/php/archive.phtml?jrnid=nd&option_lang=eng&paperid=294&wshow=paper).
- Levi, M. (1993). “Geometric phases in the motion of rigid bodies.” *Archive for Rational Mechanics and Analysis* 122(3), 213–229. DOI: [10.1007/BF00380255](https://doi.org/10.1007/BF00380255).
