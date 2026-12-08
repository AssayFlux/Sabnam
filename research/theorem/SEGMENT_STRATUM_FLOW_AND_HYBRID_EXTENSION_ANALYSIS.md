# Segment-Stratum Flow and the Hybrid-Theorem Extension

**Programme branch:** `Publication/Novel-Theorem/v0.1.2`  
**Source snapshot:** `Publication/Cryptographic-Capabilities/v0.1.1` at `482483f56dfe1ac756e8b1e6987c8b63e32e7830`  
**Source records:** `STAGE_2_GLOBAL_CONTACT_PATH_MODEL.md`, `HYBRID_SEGMENT_STRATUM_ORBIT_AUDIT.md`, `HYBRID_SEGMENT_TRANSLATION_HOLONOMY_AUDIT.md`, and `FULL_HYBRID_CONSTRAINED_HOMOTOPY_CLASSIFICATION.md` in the archived v0.1.1 snapshot.  
**Status:** exact reduction of positive-duration segment-mode arcs to a scalar flow parameter; not a complete classification of the full hybrid path space and not an external review.

## 1. Question and result

The extension target is not merely to allow a path to touch the point/segment tie set. It must allow a path to spend a nonzero interval in segment contact and then concatenate that interval with point-contact pieces under an explicit regularity convention.

The segment equations give a useful exact reduction:

> **Segment-flow reduction proposition.** On the stated ideal oloid support model, every absolutely continuous segment-contact path on an interval is a reparameterized integral curve of one fixed, smooth, nonvanishing vector field on the closed tie curve. Its only scalar control is the signed segment angular rate. Once the initial pose and that scalar control are fixed, the orientation and no-slip translation are determined.

This proposition is model-specific and follows from the already stated segment no-slip constraint. It does not classify how arbitrary point-contact pieces attach to segment arcs, nor does it prove that all hybrid paths with the same candidate data are homotopic.

## 2. Definitions and frozen conventions

Let (q=R^Tnin S^2) be the body-frame unit support direction and let (Sigmasubset S^2) be the tie curve (m_1(q)=m_2(q)). For unit radius, let (d(q)=b_2(q)-b_1(q)) be the oriented body-frame support-segment vector on (Sigma). The audited identities are

[
d(q)cdot q=0,qquad |d(q)|=sqrt3.
]

For geometric radius (r>0), the segment vector is (d_r(q)=r,d(q)). Use the spatial-twist convention

[
dot R=widehat{omega_s}R,qquad
dot p=-omega_s	imes Rb_1(q).
]

Segment no-slip is equivalent to (omega_s	imes R d_r(q)=0). Hence there is a scalar function (kappa(t)) such that

[
omega_s(t)=kappa(t)R(t)d_r(q(t)).
]

This scalar is a control parameter, not a force law. No claim is made that friction or dynamics selects (kappa).

## 3. Segment-flow reduction

Since (q=R^Tn) and (n) is fixed,

[
dot q=-R^T(omega_s	imes n)
      =-(R^Tomega_s)	imes q.
]

Substituting (R^Tomega_s=kappa d_r(q)=kappa r d(q)) gives

[
oxed{dot q=-kappa r,d(q)	imes q.}
]

Define the smooth vector field on (Sigma)

[
X(q)=-d(q)	imes q.
]

Because (dperp q), (|d|=sqrt3), and (|q|=1), it follows that (|X(q)|=sqrt3). In particular, (X) has no zero on the tie curve. The segment equation is

[
dot q=dot	au,X(q),qquad
	au(t)=rint_{t_0}^{t}kappa(s),ds.
]

Let (Phi_	au) denote the flow of (X) on the compact closed curve (Sigma). Then

[
oxed{q(t)=Phi_{	au(t)}(q(t_0)).}
]

This is the precise sense in which every segment-mode trajectory is a scalar reparameterization of the same geometric orbit. If (kappa) changes sign, the path reverses along the orbit; if (kappa=0), it pauses. A nonconstant positive-duration segment interval is not an arbitrary curve in the tie set.

The orientation and translation satisfy

[
dot R=kappa r,Rwidehat{d(q)},qquad
dot p=-kappa r,Rig(d(q)	imes b_1(q)ig)
]

for unit-radius support generators (b_1(q)). These are linear reconstruction equations driven by the already determined (q(t)). Thus a prescribed admissible (kappa) and initial pose determine at most one segment-mode lift. This is a kinematic uniqueness statement, not a force-driven existence theorem.

## 4. Tie-orbit coordinate and period

The archived tie parameterization uses (q=(x,y,z)), (A=sqrt{x^2+y^2}), (B=sqrt{y^2+z^2}), with

[
B-A=y,quad A+B=sqrt{2+y^2},quad AB=rac12,
]
[
x=arepsilon_xsqrt{A^2-y^2},qquad
z=arepsilon_zsqrt{B^2-y^2},qquad |y|leqrac12.
]

The four sign arcs join to form one closed curve. Along the unit-radius normalized flow (	au), the first integral is

[
oxed{left(rac{dy}{d	au}ight)^2
=2-7y^2-4y^4
=(1-4y^2)(2+y^2).}
]

A full orbit traverses the four arcs, so

[
P=4int_{-1/2}^{1/2}
rac{dy}{sqrt{2-7y^2-4y^4}}.
]

With (y=rac12sin	heta),

[
oxed{P=2sqrt2,K(-1/8),}
]

where (K(m)) uses the elliptic parameter convention
(K(m)=int_0^{pi/2}(1-msin^2	heta)^{-1/2}d	heta).
The period is approximately (4.313031294999288) in normalized unit-radius flow time. For radius (r), the normalized orbit is unchanged and the physical period under constant positive (kappa) is (P/(kappa r)).

## 5. Full-pose one-cycle holonomy

The tie curve divides the unit sphere into two regions of equal area (2pi). The segment lift is the standard horizontal lift satisfying (dcdot q=0). The parallel-transport holonomy is therefore a rotation by (2pi) in (SO(3)), so the orientation returns after one circuit. Its continuous fundamental spinor lift is (-Iin SU(2)).

The horizontal translation is not zero. The audited exact line integral is

[
Delta p_parallel=oint_Sigma h(q)R(q),dq,
qquad h(q)=-rac12sqrt{2+y^2}.
]

The independent elementary evaluation gives, in the declared reference frame,

[
oxed{Delta p_parallel(1)
=left(rac{40pi}{27},-rac{8pisqrt2}{27},0ight),}
]
[
oxed{|Delta p_parallel(1)|
=rac{8pisqrt3}{9}.}
]

A change of initial world yaw rotates this vector; changing the starting phase on the same lifted orbit does not change the phase-referenced full-cycle integral. For geometrically similar radius-(r) oloids,

[
Delta p_parallel(r)=r,Delta p_parallel(1).
]

Reversing traversal reverses the translation. Since the (SO(3)) orientation closes after each full circuit, (N) same-direction circuits contribute (NDelta p_parallel). The spinor sign is ((-I)^N).

**Endpoint consequence:** this geometric phase is already the translational component of the complete (SE(3)) endpoint. It is not an additional path-history coordinate once the full pose endpoint is retained. The adjoint matrix action also cannot distinguish (U) from (-U), since ((-U)X(-U)^dagger=UXU^dagger).

## 6. Transition regularity forced by the segment constraint

At a point/segment junction, a globally (C^1) pose path has a common limiting spatial twist. On the segment side that twist must satisfy

[
omega_s=kappa R d_r.
]

Consequently its first derivative of the discriminator is zero:

[
dotDelta=wcdot(q	imes d_r)=0,
qquad w=R^Tomega_s=kappa d_r.
]

Therefore a point-side approach with nonzero transversal (dotDelta) cannot be joined to a positive-duration segment arc with a globally continuous twist. Such a transversal point-to-point switch is admissible only under the separately stated piecewise-(C^1) convention allowing a one-sided velocity corner; it is not a (C^1) point-to-segment entry.

This condition is necessary at a (C^1) junction. It is not by itself sufficient for a complete local continuation theorem: higher-order departure from the tie curve, the sign of (Delta), and the chosen scalar control must also be checked.

## 7. What this proves for the extension programme

The following statements are now reduced to exact, checkable segment-mode data:

1. The segment stratum is a single closed one-dimensional tie orbit.
2. Every segment-mode path is a scalar reparameterization of its nonvanishing vector field.
3. Its normalized period is (2sqrt2K(-1/8)).
4. One complete segment circuit has identity (SO(3)) orientation holonomy, spinor lift (-I), and the exact nonzero translation stated above.
5. The complete (SE(3)) endpoint records that translation; it is not an extra invariant independent of the endpoint.
6. (C^1) point-to-segment junctions must satisfy the segment-compatible limiting twist and hence cannot be transversal at first order.

These are not a classification theorem for the full hybrid path space.

## 8. Remaining theorem obligations

The following are still open and block a global classification claim:

- Define a topology on the full path space containing point intervals, segment intervals, and allowed concatenations.
- Fix one transition convention (global (C^1), piecewise (C^1) with velocity corners, or a stratified hybrid topology) and do not mix its admissible path classes.
- Characterize all possible segment-arc insertions, including partial circuits, pauses, reversals, and repeated circuits.
- Prove the local matching/continuation conditions at both ends of every positive-duration segment arc.
- Derive concatenation laws for point-mode translation holonomy and segment-mode geometric phase in one common frame convention.
- Determine whether the complete (SE(3)) endpoint plus spinor lift and any remaining topological data are necessary and sufficient for homotopy equivalence.
- Search for pairs of paths with identical candidate invariants but no admissible endpoint-preserving homotopy.
- Independently re-prove the restricted winding-1/winding-3 point-mode theorem before using it as a lemma in the larger path space.
- Complete formula-by-formula extraction and verification across all three frozen source snapshots.

No theorem asserting completeness, no novelty claim, no physical reachability result, and no cryptographic security claim is made here.

## 9. Provenance and evidence boundary

The derivation above is a synthesis and proof reduction of the archived v0.1.1 sources, not a claim that every supporting source has already passed independent specialist review. Exact source blob identifiers are recorded by Git in the theorem branch archive. Numerical RK4/DOP853 agreement is corroborative only; the geometric and integral arguments are the mathematical evidence. The source branch snapshots remain immutable.
