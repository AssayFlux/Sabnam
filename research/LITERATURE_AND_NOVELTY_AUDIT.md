# SABNAM — Literature and Novelty Audit

**Audit date:** 2026-12-05  
**Author:** Md Safarujjaman  
**Scope:** Publicly discoverable sources relevant to the current three-step reference construction  
**Status:** Targeted preliminary literature audit; not an exhaustive systematic review or legal prior-art search

## 1. Executive finding

The exact current reference construction is assembled from established mathematical ingredients. In particular:

- the oloid geometry and explicit rolling development were studied before this project;
- the oloid's horizontal-plane motion and no-slip constraints were analyzed in 2011;
- the SU(2)-to-SO(3) double cover and Pauli-matrix adjoint action are standard representation theory;
- spatial twists and rigid-body point-velocity equations are standard SE(3) kinematics;
- the Step 3 matrix equation is a unitary-conjugation commutator flow and belongs to the established family of isospectral/Lax-type flows.

The search did not establish that the exact combined SABNAM research programme has appeared under the same name. That is not evidence that its component mathematics is novel. The present construction should be described as **Md Safarujjaman's research framework built from established mathematics**, not as a newly discovered algebra, theorem or dynamical law.

The most promising research opportunity is not to rename these ingredients. It is to identify a precise, physically justified question arising from the oloid's contact geometry that is not already answered by existing rolling mechanics or standard geometric transport.

## 2. Search scope and method

Targeted public web searches were made for:

- the exact SABNAM expansion and phrase;
- primary work on oloid geometry and rolling;
- SU(2), SO(3), Pauli matrices and adjoint representations;
- SE(3) spatial twists and rigid-body point velocities;
- commutator matrix flows, Lax equations and isospectral invariants;
- broader rolling-body and geometric-mechanics literature.

The search was exploratory. It did not cover every journal index, dissertation repository, patent database, conference proceeding, non-English publication, or unpublished work. It cannot prove that no equivalent idea exists.

## 3. Oloid geometry and rolling are established subjects

### 3.1 Dirnböck and Stachel (1997)

Hans Dirnböck and Hellmuth Stachel define the oloid as the convex hull of two unit circles in perpendicular planes, each passing through the centre of the other. Their paper develops analytic properties of the bounding surface and gives an explicit description of the oloid rolling on a fixed tangent plane, including contact curves.

This source directly supports the oloid coordinate construction used in Step 1. It also shows why the oloid's geometry and rolling development cannot be claimed as new SABNAM discoveries.

Reference: H. Dirnböck and H. Stachel, “The Development of the Oloid,” *Journal for Geometry and Graphics*, 1(2), 105–118 (1997).  
Publicly indexed article text and bibliographic information: https://www.researchgate.net/publication/250312099_The_Development_of_the_Oloid

### 3.2 Kuleshov, Hubbard, Peterson and Gede (2011)

This paper presents kinematic analysis and numerical simulation of the oloid on a horizontal plane. Its abstract explicitly reports that the no-slip constraints are integrable and the system is essentially holonomic. It also gives analytic expressions for trajectories of ground contact points and basic dynamic analysis.

This is a direct overlap with any attempt to present oloid no-slip kinematics, contact trajectories, or their integrability as new. SABNAM's next mechanics task must reproduce and compare with this work.

Reference: A. S. Kuleshov, M. Hubbard, D. L. Peterson and G. Gede, “Motion of the oloid on the horizontal plane,” *Russian Journal of Nonlinear Dynamics*, 7(4), 825–835 (2011), DOI: 10.20537/nd1104006.  
Primary article: https://nd.ics.org.ru/nd1104006/  
Bibliographic record: https://www.mathnet.ru/php/archive.phtml?jrnid=nd&option_lang=eng&paperid=294&wshow=paper

### 3.3 Later rolling-body design research

Sobolev and co-authors' 2023 *Nature* paper studies solid bodies shaped to roll along desired pathways. It demonstrates that trajectory design for unusual rolling bodies is an active research area beyond the classical oloid.

Reference: Y. I. Sobolev et al., “Solid-body trajectoids shaped to roll along desired pathways,” *Nature*, 620, 310–315 (2023), DOI: 10.1038/s41586-023-06306-y.  
https://www.nature.com/articles/s41586-023-06306-y

**Consequence for SABNAM:** an oloid is a useful test object, but any new result must be more specific than “a special shape rolls in a special way.”

## 4. The internal algebra and rotation action are established

The algebra \(M_2(\mathbb C)\), Pauli basis, unitary conjugation and the double cover \(SU(2)\to SO(3)\) are standard.

The action

\[
\alpha_R(X)=U_RXU_R^\dagger
\]

is independent of the choice between the two lifts \(U_R\) and \(-U_R\), because the sign cancels in conjugation. On the traceless Pauli component it is the ordinary three-dimensional rotation representation.

This is the adjoint representation, not a newly defined SABNAM rotation algebra.

Useful background:
- B. C. Hall, *Lie Groups, Lie Algebras, and Representations: An Elementary Introduction*, 2nd ed., Springer, 2015.
- A. Lukas, *Groups and Representations* lecture notes, Oxford theoretical physics course. The notes explain the SU(2) adjoint action, its kernel \(\{\pm I\}\), and the quotient relation with SO(3): https://www-thphys.physics.ox.ac.uk/people/AndreLukas/GroupsandRepresentations/groupsrepslecturenotes.pdf

**Consequence for SABNAM:** choosing \(M_2(\mathbb C)\) is a modelling choice. The algebra and its rotation action are not original discoveries.

## 5. The pose and contact equations are standard rigid-body kinematics

The spatial twist is conventionally defined by

\[
\widehat{\xi}_s=\dot T T^{-1},
\qquad \dot T=\widehat{\xi}_sT.
\]

For a body-fixed point \(b\), its world position is \(x=Rb+p\), and its velocity in the spatial frame is

\[
\dot x=\omega_s\times x+v_s.
\]

Setting this velocity to zero at an ideal no-slip contact point gives the familiar instantaneous contact condition. The exact contact set depends on the shape and pose.

These equations are not oloid-specific and do not determine a physical trajectory without a complete mechanical model.

Useful background:
- K. M. Lynch and F. C. Park, *Modern Robotics: Mechanics, Planning, and Control*, Cambridge University Press, 2017, especially the treatment of rigid-body motions and twists.
- Public teaching reference on spatial and body twists: https://mohammadijoo.github.io/CaaT_Academy/Lectures/Robotics_Kinematics_and_Dynamics_Course/Chapter07/Lesson1.html

## 6. The Step 3 matrix flow is a known isospectral form

The reference equation is

\[
\dot X=[\Omega(t),X],
\qquad \Omega(t)^\dagger=-\Omega(t).
\]

Its solution is a unitary conjugation when the propagator is unitary. This is a special case of the standard Lax/commutator equation and an isospectral flow. Trace powers and the eigenvalue spectrum are preserved under the corresponding similarity evolution.

Therefore:
- the commutator form is not, by itself, an original SABNAM equation;
- preservation of trace, determinant and eigenvalues is not a new invariant result;
- reversibility follows from the invertibility of the unitary propagator;
- the Pauli-coordinate equation \(\dot w=\omega_s\times w\) is ordinary vector rotation.

**Important distinction:** a general Lax equation can have a matrix generator that depends on the evolving state. The current SABNAM reference model uses a generator supplied by a prescribed spatial path. It is a particularly simple, externally driven isospectral transport, not a newly discovered integrable system.

Useful background:
- S. Krešić-Jurić and T. Martinić-Bilać, “Isospectral method for solving the Landau–Lifshitz equation,” *Mathematical Communications* (source discusses the Lax equation, conjugation solution and spectral preservation): https://hrcak.srce.hr/file/437404
- Standard treatments of matrix differential equations and Lax pairs should be included in the full bibliography before any manuscript submission.

## 7. Novelty map

| Current component | Assessment | Reason |
|---|---|---|
| Oloid as reference geometry | Established | Analytic geometry and rolling have prior publications |
| Pose in SE(3) | Established | Standard rigid-body configuration space |
| Internal complex vector | Modelling choice | Standard vector space |
| Internal algebra M2(C) | Established | Standard matrix algebra |
| Pauli coordinates | Established | Standard basis for 2×2 complex matrices |
| SU(2) lift of SO(3) | Established | Standard double-cover relation |
| Unitary-conjugation action | Established | Standard adjoint/representation action |
| Spatial twist equation | Established | Standard rigid-body kinematics |
| Commutator transport | Established form | Special case of isospectral/Lax-type flow |
| Trace, determinant and spectrum preservation | Established consequence | Follows from similarity |
| Inverse along a known path | Established consequence | Inverse unitary conjugation |
| The combined SABNAM exposition | Research formulation by the author | A coherent arrangement of known components; no theorem-level novelty demonstrated |
| Contact-dependent internal coupling | Open research question | Not yet derived or compared sufficiently |
| New oloid-specific invariant | Open research question | None established |
| Cryptographic hardness | Not established | No hard computational problem or security proof exists |

## 8. Where original research could responsibly begin

The following are research questions, not claims that a discovery has already been made.

### Question A — Does the actual contact geometry matter to the internal state?

The current internal evolution depends on angular velocity only. It does not use the contact curve, contact point, translation, or oloid-specific rolling constraints.

Investigate whether a contact-dependent internal transport can be derived from a clearly stated geometric or physical principle. Compare it with standard connections, moving frames, rolling constraints, and existing geometric mechanics.

### Question B — Is the current internal representation too coarse?

The map \(U\mapsto(X\mapsto UXU^\dagger)\) identifies \(U\) and \(-U\). Consequently, the current matrix state cannot record the sign distinction of the SU(2) lift.

Investigate whether a different state representation is justified by the intended physical or mathematical question. Any use of spinorial states, covering groups, or holonomy must be compared with established representation theory and topology.

### Question C — Can the rolling path induce a meaningful geometric phase?

The current model returns \(X\) to its original value when the orientation path closes. A different transport structure might produce nontrivial holonomy, but geometric phase and connection theory are established subjects. A candidate result must be compared with those theories and derived from the actual configuration/contact structure.

### Question D — Is there a new invariant independent of standard spectral data?

Any candidate invariant must be shown not to be a function of trace, determinant, characteristic polynomial, eigenvalues, singular values or ordinary geometric invariants already present in the model. It must be proved under precisely stated dynamics.

## 9. A disciplined novelty test

Before adding a candidate equation to the formal model, answer:

1. What are its variables and domains?
2. What geometric or physical assumption derives it?
3. Is it equivalent to a known rolling constraint, representation action, connection, Lax equation or coordinate change?
4. What special cases reduce it to known equations?
5. What would disprove the claimed property?
6. Can the statement be proved?
7. Can an independent researcher reproduce the result?
8. What is the exact contribution beyond the prior work?

If these questions are unanswered, keep the idea labelled as a hypothesis or research question.

## 10. Conclusion

The three-step construction is a sound reference framework for organizing the investigation. It is not yet a new mathematical theory. The most defensible original contribution at this stage is the research programme and its explicit modelling choices, authored by Md Safarujjaman. A mathematical discovery remains a future objective.

The next research phase should reproduce known oloid rolling results, formulate the contact geometry precisely, and test whether it can justify a new internal-state transport law or a theorem not reducible to established geometric mechanics and matrix dynamics.

## 11. Sources consulted

1. Dirnböck and Stachel (1997), “The Development of the Oloid,” *Journal for Geometry and Graphics*, 1(2), 105–118.
2. Kuleshov, Hubbard, Peterson and Gede (2011), “Motion of the oloid on the horizontal plane,” *Russian Journal of Nonlinear Dynamics*, 7(4), 825–835. DOI: 10.20537/nd1104006.
3. Sobolev et al. (2023), “Solid-body trajectoids shaped to roll along desired pathways,” *Nature*, 620, 310–315. DOI: 10.1038/s41586-023-06306-y.
4. Hall (2015), *Lie Groups, Lie Algebras, and Representations*, 2nd ed., Springer.
5. Lynch and Park (2017), *Modern Robotics: Mechanics, Planning, and Control*, Cambridge University Press.
6. Oxford theoretical physics lecture notes, *Groups and Representations*, SU(2) and SO(3) representation discussion.
7. Literature on Lax equations and isospectral matrix flows, including the survey-style source linked in Section 6.


## 12. Contact-reduced propositions and winding descriptor (2026-12-05 update)

The current Alpha theory adds several precise results. Each is classified below by its proof status and its relation to prior mathematics.

### 12.1 Segment-contact twist reduction

Let \(x(s)=x_0+s d\), \(0\le s\le1\), be a nondegenerate contact segment in a plane with unit normal \(n\). The spatial no-slip condition is
\[
v_s+\omega_s\times x(s)=0.
\]
Subtracting the endpoint equations gives \(\omega_s\times d=0\), so
\[
\omega_s=\nu\hat d,\qquad
v_s=-\nu\hat d\times x_0,\qquad
\hat d=d/\|d\|.
\]
Because \(x_0,d\) lie in the support plane, \(\omega_s\cdot n=0\) and \(v_s\) is parallel to \(n\). This is an exact formulation of standard rigid-body kinematics for the known two-point contact mode; no priority claim is made.

### 12.2 Endpoint factorization of matrix transport

The existing \(SU(2)\) conjugation state depends only on the endpoint relative orientation; the lift sign is removed by conjugation. Therefore it cannot encode the detailed contact path. This is a standard representation-theoretic consequence, not a new holonomy result.

### 12.3 Contact-axis winding

For a closed nondegenerate contact-axis curve in a fixed support plane, the unit axis defines a map \(S^1\to S^1\). Its winding number is
\[
W=\frac{1}{2\pi}\int_0^T
n\cdot(\hat d\times\dot{\hat d})\,dt\in\mathbb Z.
\]
The integer and homotopy invariance are standard facts about the degree of circle maps. SABNAM applies this descriptor to the oloid contact axis and implements a sampled estimator.

The published Kuleshov horizontal-plane branch has zero winding for every closed path within its image, because the second component of its contact-axis vector remains strictly positive. The current signed two-contact continuation has a separate full-cycle zero-winding calculation in Section 18 below. Neither result classifies all possible initial conditions, contact-mode transitions, arbitrary support surfaces or perturbed/slipping trajectories.

### 12.4 Related geometric-mechanics literature

Geometric phase and nonholonomic reconstruction are established frameworks for constrained locomotion and rigid-body motion. Kelly and Murray formulate robotic locomotion using the geometric phase associated with a connection on a principal bundle [1]. Montgomery derives a geometric-plus-dynamic phase formula for the spatial rotation of a free rigid body over a closed body-angular-momentum cycle [2]. Koon and Marsden develop the geometric structure of nonholonomic mechanics [3].

These sources are directly relevant to any future claim that the oloid's admissible twists define a novel distribution, connection or holonomy. Any new result must be expressed in the appropriate configuration bundle and compared with the standard reconstruction equation.

References:
1. S. D. Kelly and R. M. Murray, “Geometric phases and robotic locomotion,” *Journal of Robotic Systems* 12(6), 417–431 (1995), DOI: 10.1002/rob.4620120607. https://doi.org/10.1002/rob.4620120607.
2. R. Montgomery, “How much does the rigid body rotate? A Berry’s phase from the 18th century,” *American Journal of Physics* 59(5), 394–398 (1991), DOI: 10.1119/1.16514. https://doi.org/10.1119/1.16514.
3. J. E. Marsden and W. S. Koon, “The Geometric Structure of Nonholonomic Mechanics,” *Proceedings of the 36th IEEE Conference on Decision and Control* (1997), pp. 4856–4862. https://www.cds.caltech.edu/~koon/papers/cdc_97.pdf.

Kuleshov et al. (2011) explicitly report that the oloid's no-slip constraints are integrable and the horizontal-plane system is essentially holonomic. Any reachability or winding analysis must start by reconciling with their reduction and analytic contact trajectories: https://nd.ics.org.ru/nd1104006/.

### 12.5 Updated novelty assessment

| Addition | Mathematical status | Novelty status |
|---|---|---|
| Segment twist reduction | Proved for stated contact model | Direct consequence of known kinematics; not claimed novel |
| Angular/linear twist plane decomposition | Proved corollary | Not claimed novel |
| Matrix endpoint factorization | Proved consequence of \(SU(2)\) conjugation | Standard |
| Contact-axis winding number | Standard degree of \(S^1\to S^1\) | Application to this contact axis; no new topology claimed |
| Published-branch zero winding | Derived from Kuleshov contact formulas | Branch-specific corollary; no priority claim |
| Full signed-cycle zero winding | Derived from signed contact frame and no-slip lift | Branch-specific corollary; compare with geometric phase/holonomy theory |
| Reachable winding classes for physical oloid rolling | Open | Potential contribution only if a new classification is proved |

The next genuine novelty gate is a rigorous reachability theorem or counterexample for contact-axis winding under the complete oloid rolling equations, with exact frame conventions and comparison to Kuleshov et al. (2011), Kelly–Murray geometric phases, and nonholonomic reconstruction theory.

## 13. Reduced one-coordinate dynamics and prior simulation

Kuleshov, Hubbard, Peterson and Gede's ENOC 2011 paper, “Motion of the Oloid-toy,” reports a one-degree-of-freedom rolling model with conserved energy and a generalized-speed waveform that changes qualitatively with initial speed. This is prior art relevant to any reduced Lagrangian or speed-profile claim.

The SABNAM thin-lamina calculation derives a candidate generalized inertia under an explicitly declared two-uniform-lamina mass distribution. The homogeneous-solid model uses the previously published inertia tensor of Huisman (2026). Neither mass model is claimed as a new oloid rolling law. The new signed coordinate continues the same two-contact support segment through its former square-root chart edge, but its unilateral feasibility is state-dependent: a low-speed gravity-driven sample has positive normal reactions, while a zero-gravity nonzero-speed sample requires a negative normal reaction.

The ENOC Figure 3 observation is a qualitative prior-art benchmark. Its public PDF does not provide a machine-readable trajectory series, a full initial-condition table, or a complete parameter file for unambiguous quantitative reproduction. Therefore SABNAM does not claim a numerical reproduction of those waveforms.

References:
- Kuleshov et al., “Motion of the Oloid-toy,” ENOC 2011 proceedings, Figure 3: https://istina.fnkcrr.ru/download/9649068/1uYAqh%3AwJXo4KRDp1SghqmJAA6senpAi1HbTWGC91raWUhBqMo/
- Kuleshov et al., “Motion of the oloid on the horizontal plane,” *Russian Journal of Nonlinear Dynamics*, 7(4), 825–835 (2011), DOI: https://doi.org/10.20537/nd1104006.

**Novelty consequence:** a one-coordinate energy equation for oloid rolling is not itself a novelty claim. The exact mass distribution, derivation, endpoint treatment, unilateral feasibility, comparison against prior simulation, and any independently proved result must be made explicit.

## 14. Exact homogeneous-solid oloid inertia: prior art found

A major prior-art source was identified and added to the implementation: Sander G. Huisman, “The moment of inertia tensor of an oloid,” arXiv:2603.15145 (March 2026). It derives the exact principal moments of the uniform-density solid convex-hull oloid using elliptic integrals and confirms them numerically. Its body axes put the generating-circle centerline along the principal \(x\)-axis, with the other two principal moments equal.

For unit radius and density it reports
\[
I_\parallel=\frac{32}{45}E(3/4)-\frac{2}{45}K(3/4),
\quad
I_\perp=\frac{71}{45}E(3/4)-\frac{19}{90}K(3/4).
\]
The volume is \(V=\frac23K(3/4)+\frac43E(3/4)\). The code converts these density moments to a specified total mass and maps the centerline principal axis to the Kuleshov \(e_2\) axis.

This result predates the present implementation and must be credited. SABNAM now implements the published tensor and derives the corresponding one-coordinate generalized inertia from the established contact kinematics. Neither the tensor nor its classical Lagrangian use is claimed as original mathematics.

Reference: Huisman, S. G. (2026), arXiv:2603.15145, https://arxiv.org/abs/2603.15145.


### What the ENOC 2011 speed plot actually establishes

The conference paper's Figure 3 states that the normalized generalized-speed waveform changes with initial speed: at lower initial speeds it initially decreases, while at higher initial speeds it initially rises; the authors also describe a change from two large speed minima to four smaller minima over the displayed cycle. The paper labels the plotted parameters \(R=0.1\) and \(G=9.8\), but the accessible text does not specify enough initial phase/state and exact mass-inertia details to reproduce the curves unambiguously. Therefore SABNAM records this as a qualitative prior-art benchmark, not a numerical validation target with recoverable exact data. A proper overlay requires the missing initial conditions or source simulation code, or digitization with clearly stated uncertainty and an independently justified initial-state mapping.


## 15. ENOC 2011 dynamic waveform: evidence boundary

The ENOC 2011 conference paper “Motion of the Oloid-toy” includes Figure 3 and a qualitative observation that normalized generalized-speed waveforms change with initial speed: the low-speed case begins by decreasing, the high-speed case begins by rising, and the waveform shape changes from two large minima to four smaller minima. This is a real prior-art observation and should be included in comparisons.

However, the public PDF does not supply a machine-readable trajectory series, full initial-condition table, or a fully specified inertia/mass parameter file. The companion journal article provides the contact kinematics and ground contact curves, but not a complete numerical data set for the Figure 3 dynamics. SABNAM's current integrator also remains confined to a single open contact branch and has no derived continuation law at its boundary. A pointwise quantitative reproduction claim is therefore not supported.

The correct next task is to recover or request the simulation's exact mass properties, initial conditions and contact continuation; if unavailable, digitize Figure 3 with explicit pixel uncertainty and report only a qualitative comparison. Do not infer hidden source parameters.

Sources:
- Kuleshov et al. (2011), ENOC “Motion of the Oloid-toy,” Figure 3: https://istina.fnkcrr.ru/download/9649068/1uYAqh%3AwJXo4KRDp1SghqmJAA6senpAi1HbTWGC91raWUhBqMo/
- Kuleshov et al. (2011), *Russian Journal of Nonlinear Dynamics* 7(4), 825–835: https://doi.org/10.20537/nd1104006.

## 16. Contemporary fluid-settling work is not a dry-rolling benchmark

Flapper et al., “Settling dynamics of an oloid,” *Journal of Fluid Mechanics*, published online 30 November 2026, studies fluid-coupled settling using a numerical fluid/solid framework. It is useful for future fluid–body coupling research but does not validate the dry rigid-body no-slip plane-rolling model in this repository. Keep these physical problems separate.

Reference: https://doi.org/10.1017/jfm.2026.10.103.


## 17. Geometric phase and nonholonomic-connection prior art (2026-12-05 update)

The full signed contact-axis result is an integral of a planar angular turning density along a constrained rolling lift. It therefore belongs in a comparison with the established theory of geometric phases, connections and nonholonomic locomotion—not only with the degree theory of maps \(S^1\to S^1\).

Two directly relevant sources were added:

1. S. D. Kelly and R. M. Murray, “Geometric phases and robotic locomotion,” *Journal of Robotic Systems* 12(6), 417–431 (1995), DOI: 10.1002/rob.4620120607. The paper formulates constrained locomotion using differential geometry and geometric phase associated with a connection on a principal bundle, and treats cyclic shape changes and net motion. Primary source: https://onlinelibrary.wiley.com/doi/10.1002/rob.4620120607. Caltech technical-report version: https://www.cds.caltech.edu/~murray/preprints/cds94-014.pdf.
2. R. Montgomery, “How much does the rigid body rotate? A Berry’s phase from the 18th century,” *American Journal of Physics* 59(5), 394–398 (1991), DOI: 10.1119/1.16514. It derives a geometric-plus-dynamic phase formula for the spatial rotation of a free rigid body over a closed body-angular-momentum cycle. Primary source: https://pubs.aip.org/aapt/ajp/article-abstract/59/5/394/1044891/How-much-does-the-rigid-body-rotate-A-Berry-s?redirectedFrom=fulltext. Author-hosted PDF: https://people.ucsc.edu/~rmont/papers/rigid_body.pdf.

### Implication for SABNAM

The derived identity
\[
\rho(\chi)=2-\frac{4}{4-3\sin^2\chi},\qquad
\int_0^{2\pi}\rho(\chi)\,d\chi=0
\]
is an exact oloid-branch calculation. The concepts of geometric phase, holonomy and reconstruction from constrained motion are established. Therefore the result should be described as a branch-specific turning/winding calculation until the author demonstrates a distinction from the relevant connection/holonomy theory and from existing oloid rolling reductions. The zero integral alone is not evidence of a new geometric-phase theory.

### Required novelty work

- Express the signed rolling lift as a connection/reconstruction equation on the appropriate configuration bundle.
- Identify the base loop, fiber variable and holonomy group explicitly.
- Compare the contact-axis angle with the reconstruction phase used in geometric locomotion literature.
- Determine whether the zero-turning result is a direct curvature/holonomy consequence or a genuinely additional oloid-specific restriction.
- Compare with the integrable/essentially holonomic reduction reported by Kuleshov et al. (2011).
- Obtain independent review before changing the novelty status.

**Assessment:** the new result is mathematically precise for the stated signed branch, but originality remains unestablished and must be tested against this prior art.


## 18. Full signed contact-axis turning result and its scope

The signed two-contact frame yields the exact turning density
\[
\rho(\chi)=n_b\cdot(\hat d_b\times\hat d_{b,\chi})
=2-\frac{4}{4-3\sin^2\chi}.
\]
For a no-slip pose lift \(R(\chi)\), the world axis is \(\hat d_w=R\hat d_b\). Since the body angular velocity per unit \(\chi\) is parallel to \(\hat d_b\), the rotational term in \(d(R\hat d_b)/d\chi\) vanishes. With the fixed world support normal \(e_z=Rn_b\), the world planar turning density equals \(\rho(\chi)\).

The integral over one full signed chart cycle is
\[
\int_0^{2\pi}\rho(\chi)\,d\chi
=4\pi-4\int_0^{2\pi}\frac{d\chi}{4-3\sin^2\chi}
=4\pi-4\pi=0,
\]
using the standard integral \(\int_0^{2\pi}(4-3\sin^2\chi)^{-1}d\chi=\pi\). Therefore the world contact-axis direction closes with winding zero for every smooth no-slip pose lift of this geometric branch. Since the body support normal and body contact axis return to their initial values, their world images determine the same rotation at both ends, so the orientation holonomy in \(SO(3)\) is the identity. The sign of a lifted \(SU(2)\) path is a separate fundamental-group question and is not fixed by this \(SO(3)\) statement.

The API \`oloid_extended_contact_axis_turning_density\` is checked against finite-difference derivatives of the contact frame and a full-cycle quadrature. The corresponding code/test commit passed 153 tests across Python 3.10–3.13, all examples, and distribution/Twine validation (CI run 47534383925).

**Novelty boundary:** this is a branch-specific kinematic calculation. Geometric phase, holonomy and nonholonomic reconstruction are established subjects, as discussed in Section 17. The zero integral is not evidence of a new general topological invariant. It also does not imply physical reachability for all initial states: the signed-branch reaction diagnostic includes a negative-normal counterexample.


## 19. Pointwise unilateral speed interval (2026-12-05 update)

At fixed \(\chi\), the reduced Newton–Euler reaction equations give
\[
N_i(\chi,u,G)=G A_i(\chi)+u^2B_i(\chi),\quad i\in\{A,B\}.
\]
The two coefficients are evaluated from unit-gravity/rest and zero-gravity/unit-speed states. Intersecting \(N_A,N_B\ge0\) yields an exact pointwise interval in absolute arc speed for nonnegative endpoint normal reactions. The package implements this interval for both declared mass models and tests the decomposition and threshold behavior.

This is a model-specific admissibility diagnostic, not a new general mechanics principle. It does not include Coulomb friction, impacts or a time-dependent complementarity solver. A trajectory must stay inside the pointwise interval at every \(\chi\), and the required friction must separately be below a measured material coefficient. If the interval becomes empty or the actual speed exits it, the segment-contact branch is physically inadmissible at that state and a different active contact/free-flight mode must be derived.


## 13. M1–M5 consolidated resolution

The full conditional mathematical analysis is consolidated in [SABNAM_M1_M5_MATHEMATICAL_RESOLUTION.md](SABNAM_M1_M5_MATHEMATICAL_RESOLUTION.md). The main result is a no-go statement for path memory in the current endpoint-factorized adjoint transport, together with the standard connection/curvature framework that would permit path-dependent holonomy if a physically justified connection were supplied. This does not establish that an oloid supplies such a connection. The targeted audit remains non-exhaustive, and no new invariant or cryptographic hardness result is claimed.


## 20. Stage 2 novelty decision — 2026-12-05

The targeted review remains non-exhaustive. The oloid rolling/contact development overlaps directly with Dirnböck–Stachel and Kuleshov et al.; the SU(2)/SO(3) adjoint action, Pauli representation, connection/curvature formalism and geometric phase/reconstruction overlap with standard representation and geometric-mechanics literature. The branch-specific zero-winding result is a precise calculation on a published branch, but its novelty is not established.

The connection underdetermination result is an application of the standard affine-space theorem for connections: if A is a connection, then A+a is a connection for any ad(P)-valued one-form a. It prevents the current geometric data from selecting a unique coupling. It is not a new theorem in differential geometry.

**Novelty verdict:** no original theorem is presently cleared. This audit is not exhaustive and does not replace independent peer review. The correct publication posture is a reproducible mathematical/computational study using established ingredients, with open questions stated explicitly.


## 11. Equation-level overlap and publication positioning

The source comparison should be read as a claim-boundary audit, not as a systematic review.

### Oloid rolling equations

Kuleshov, Hubbard, Peterson and Gede (2011) provide a one-parameter contact description, the fixed \\(R\\sqrt3\\) distance between the two ground-contact points, the collinearity of the angular-velocity vector with their joining segment, and explicit ground-plane contact trajectories. The SABNAM parameterization and trajectory functions are intended as reproductions of those published expressions. Their presence is useful for regression and reproducibility, but it prevents presenting the constant segment length, two-point contact, angular-axis alignment or those trajectories as original discoveries. The implementation still requires an independent equation-by-equation and convention-by-convention comparison against the primary article before a formal reproduction claim is upgraded.

### Convex support derivation

The formula for the minimum support value follows directly by minimizing a linear functional over each of the two generating circles and taking the lesser value. The point/segment exposed-face result is a short consequence of unique circle minimizers and the fact that a zero projected direction cannot be globally active for nonzero q. It is a clean coordinate derivation for this chosen body, not an identified new convex-geometric theorem. The constant segment length is explicitly prior art.

### Mechanics and ODE theory

The spatial point-velocity formula, endpoint no-slip condition, Euler–Lagrange equations, Newton–Euler equations, locally Lipschitz ODE existence/uniqueness and Gronwall continuation are standard. The compliant-contact theorem is a model-specific application of these tools. It should be presented as a scoped well-posedness result for a declared regularization, not as a general contact mechanics theorem. The finite LCP active-set method is a computational method for a bounded contact count; the current evidence does not establish a new complementarity algorithm.

### Matrix transport and topology

The Pauli decomposition, SU(2) double cover, adjoint action, unitary conjugation, isospectral invariants and degree of a circle map are established. The endpoint-factorized transport intentionally has no additional memory of the intermediate contact path. A path-sensitive connection would need a selection principle; on a fixed principal bundle, connections form an affine space, so the current geometry and no-slip constraints do not uniquely select one.

### Defensible contribution statement

The most defensible contribution is a reproducible research-software reference that assembles:
1. a fully specified oloid convex-support calculation and its exposed-face classification;
2. exact instantaneous point/segment no-slip compatibility;
3. distinct reduced mechanical idealizations;
4. standard SU(2) transport with an explicit information boundary;
5. a scoped regularized finite-site contact ODE and a finite frictionless impact implementation;
6. regression tests, a deterministic benchmark harness and a transparent limitations record.

This is an organized mathematical/computational synthesis and implementation contribution. It is not evidence of a new mathematical discipline, a new cryptographic primitive or a novel theorem. An independent reviewer may narrow, revise or reject even this contribution framing.

## 12. Additional standard references to include in the manuscript

- B. C. Hall, *Lie Groups, Lie Algebras, and Representations: An Elementary Introduction*, 2nd ed., Springer, 2015 — SU(2), Lie groups and representations.
- K. M. Lynch and F. C. Park, *Modern Robotics: Mechanics, Planning, and Control*, Cambridge University Press, 2017 — rigid-body motions and twists.
- J. M. Lee, *Introduction to Smooth Manifolds*, 2nd ed., Springer, 2012 — smooth maps and differential geometry.
- E. Hairer, S. P. Nørsett and G. Wanner, *Solving Ordinary Differential Equations I: Nonstiff Problems*, 2nd revised ed., Springer, 1993 — RK methods and convergence theory.
- R. W. Cottle, J.-S. Pang and R. E. Stone, *The Linear Complementarity Problem*, Academic Press, 1992 — LCP theory.
- R. T. Rockafellar, *Convex Analysis*, Princeton University Press, 1970 — convex hulls and support functions.

These are standard background references, not evidence that SABNAM's particular exposition is novel. Bibliographic metadata must be checked against publisher records before journal submission.