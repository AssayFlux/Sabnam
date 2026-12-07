# SABNAM North Star

## Identity

**SABNAM**  
**Spatial Algebra and Bidirectional Nonlinear Analytical Mechanics**

An exploratory mathematical research programme maintained in AssayFlux/Sabnam by Md Safarujjaman.

## One-sentence vision

Investigate whether a spatial configuration can be paired with an internal algebraic state and connected by a mathematically meaningful system of transformations with rigorously characterized properties.

## The central question

Can we define a mathematically precise system that combines:
- a geometric configuration space;
- internal algebraic and potentially complex-valued state variables;
- a justified interaction between those components;
- continuous or otherwise precisely specified transformations;
- reversibility and meaningful invariants, if they exist?

## What SABNAM is — today

SABNAM now has a formal contact-reduced geometric–algebraic reference theory: exact contact-face definitions, a segment-contact twist proposition, standard internal matrix transport, an endpoint-factorization limitation, and a contact-axis winding descriptor. These results form a coherent model, but they do not establish a new branch of mathematics or a theorem-level novelty claim. The physical reachability of nonzero contact-axis winding and a new contact-dependent internal matrix coupling remain open. The separately derived local translational one-form is documented as a point-contact kinematic result, not an internal-state law. SABNAM is not a cryptographic system.

## What SABNAM is not

- Not a claim that the oloid itself is a new discovery.
- Not a claim that complex numbers automatically provide security.
- Not a claim that every reversible transformation is difficult to invert.
- Not a quantum-resistant encryption algorithm.
- Not a replacement for established cryptographic standards.

## Three-step mathematical construction

1. **Step 1 — State space:** define the spatial pose and internal state, with exact domains, conventions and assumptions.
2. **Step 2 — Algebraic structure and coupling:** decide what operations the internal state carries and whether a justified interaction with geometry exists.
3. **Step 3 — Transformations and properties:** define the evolution or transformation system, then prove or refute reversibility and invariance claims.

### Step 1: current formal baseline

For a fixed rigid reference body and integer \(m\geq1\), the proposed state space is

\[
\mathcal M_m=SE(3)\times\mathbb C^m,
\qquad
\mathsf X=(T,z).
\]

The \(SE(3)\) factor represents position and orientation; \(\mathbb C^m\) is currently only a complex vector-space factor. This is a proposed modelling definition using established mathematics, not a claim of novelty. Step 1 does not define dynamics or a new algebra.

See [the complete Step 1 specification](research/MATHEMATICAL_STEP_1_STATE_SPACE.md).

## Five guiding principles

1. **Understand before inventing.** Learn the relevant existing mathematics and cite it.
2. **Define before calculating.** Every symbol, domain, assumption and operation must be explicit.
3. **Prove before claiming.** Simulations support exploration; proofs support theorems.
4. **Reproduce every result.** Keep equations, code, tests and experiment settings versioned.
5. **Be honest about novelty and security.** A failed conjecture is useful knowledge; an unsupported claim is not a result.

## Research compass

Every proposed idea should pass these questions:

1. What exactly is being defined?
2. Which known mathematical structures are related?
3. What properties are conjectured?
4. What would disprove the conjecture?
5. Can the result be proved?
6. Can another researcher reproduce it?
7. What, if anything, does it enable?

## Long-term possibility

If a precise computational problem with a defensible hardness basis emerges, SABNAM may be explored for cryptographic applications. This is a conditional future direction, not the project's current claim or primary validation criterion.

## The north-star test

**Does this work increase mathematical understanding and produce a result that another researcher can check?**

If yes, it belongs in SABNAM. If not, refine it before presenting it as a result.
## Step 2 baseline — internal algebra and spatial action

Choose \(\mathcal A=M_2(\mathbb C)\cong\mathbb C^4\), with working state space \(SE(3)\times M_2(\mathbb C)\). For \(R\in SO(3)\), the standard action is \(\alpha_R(X)=U_RXU_R^\dagger\), where \(U_R\) is either \(SU(2)\) lift. In Pauli coordinates this acts as \((a,w)\mapsto(a,Rw)\). This is established representation theory, not a new SABNAM result. See [Step 2 specification](research/MATHEMATICAL_STEP_2_ALGEBRA_AND_ACTION.md).



## Step 3 — Reference dynamics and limits

For a prescribed pose path, let \(\widehat{\xi}_s=\dot T T^{-1}\), and let \(U(t)\in SU(2)\) lift \(R(t)\). With \(\Omega=\dot U U^\dagger=-\frac{i}{2}\omega_s\cdot\sigma\), the co-moving state \(Y=U^\dagger XU\) obeys the transport identity

\[
\dot X-[\Omega,X]=U\dot YU^\dagger.
\]

The baseline choice \(\dot Y=0\) yields

\[
\dot T=\widehat{\xi}_sT,\qquad
\dot X=-\frac{i}{2}[\omega_s\cdot\sigma,X].
\]

This standard unitary transport is reversible for a known pose path and preserves the standard spectral invariants. It is not a claimed original SABNAM equation. Oloid rolling constraints can restrict the pose path; their specific equations must be compared with existing oloid kinematics literature.

See [Step 3 specification](research/MATHEMATICAL_STEP_3_DYNAMICS_REVERSIBILITY_INVARIANTS.md).

The three-step reference construction is documented. The north-star scientific challenge remains: find a well-motivated oloid-dependent coupling or property that is genuinely distinct from established mathematics, and prove it.


## Current status after the reference construction

As of 5 December 2026, the three-step reference model is documented:
- Step 1 defines the candidate spatial/internal state space.
- Step 2 selects the established algebra \(M_2(\mathbb C)\) and its standard SU(2)-based rotation action.
- Step 3 derives the prescribed-path unitary-conjugation transport and audits its inverse and standard invariants.

The current Alpha package implements complex and matrix algebra, SU(2) transport, analytic oloid support geometry, point/segment no-slip kinematics, a Newton–Euler acceleration evaluator for supplied external wrenches, and reduced one-coordinate gravity-driven models for both two uniform thin disks and the homogeneous solid convex-hull oloid (using the published 2026 inertia tensor). It reconstructs a 3D pose on the reduced branch and computes instantaneous two-contact reactions and minimum friction demand, but it does not solve hybrid contact-mode transitions or impacts, and it contains no validated novel internal-state law.

A targeted literature audit has identified prior work on oloid geometry and rolling, the SU(2)-SO(3) representation, rigid-body twists and isospectral matrix flows. The reference equations are not claimed as original mathematical discoveries.

**The open north-star question:** can the oloid's actual contact geometry justify an internal-state coupling or theorem that is mathematically meaningful and not reducible to established geometric mechanics, representation theory, connection/holonomy theory or matrix dynamics?

See the literature audit, worked examples and repository audit for the current evidence and limitations.



## Finite rolling-path research update — 7 December 2026

The no-slip equations now yield a local translational one-form on a smooth point-contact chart, with nonzero curvature in the (a,c) directions. Alpha implements exact symbolic coordinate-edge integrals and finite path endpoint records containing orientation, horizontal translation and contact height.

This advances the mechanics-to-computation bridge, but it does not create a cryptographic primitive. The exact symbolic arctangent representation remains noncanonical; a separate bounded finite map now specifies a 12-term rational arctangent polynomial and 128-bit fixed-point integer equality with an explicit remainder guard. The first six-control mixed-axis census yielded only 46 distinct endpoints from 216 length-three words; the formal symbolic and fixed-point distinct counts agreed. Larger mixed-axis reconstruction and path-reduction attacks are now the next gates. Segment-contact transitions and a justified coupling to the internal matrix state are also open.

The active programme is [FINITE_ROLLING_PATH_ENCODING_ALPHA.md](research/FINITE_ROLLING_PATH_ENCODING_ALPHA.md). The north-star requirement remains unchanged: prove what follows, attack what is proposed, and make no novelty or security claim without evidence.

## Contact-kinematic closure — Alpha branch

The current reference model now classifies the active oloid support face as a point or segment for a nonzero plane normal. Segment no-slip is possible exactly when the spatial angular velocity is parallel to the segment; the translation velocity is then fixed by either endpoint. This is a proved kinematic compatibility statement for the chosen convex-hull model, not a new theory.

The remaining north-star questions are now more sharply defined:
- Can published oloid rolling equations be reproduced from this support/contact formulation?
- Can a physically justified dynamics model determine angular velocity rather than taking it as input?
- Does the exact contact path justify any internal-state transport beyond standard SU(2) co-rotation?
- Can a resulting statement survive equivalence analysis, proof and independent review?

See `research/MATHEMATICAL_FOUNDATION_CONTACT_CLOSURE.md`, `research/IMPLEMENTATION_TRACEABILITY.md` and `MASTERPLAN.md`.


## Current theory snapshot — 5 December 2026

The central document is [SABNAM Contact-Reduced Geometric–Algebraic Theory](research/SABNAM_CONTACT_REDUCED_THEORY.md). It contains:
- Proposition 1: segment no-slip reduces the spatial twist to one scalar rate along the contact axis;
- Proposition 2: the present SU(2)-conjugation state depends only on endpoint orientation and cannot retain detailed contact history;
- Proposition 3: a closed planar contact-axis loop has an integer winding number invariant under homotopies that avoid degeneracy.
- Proposition 4: every closed contact-axis path within the published Kuleshov horizontal-plane branch has winding zero, since its second coordinate is bounded below by 7R√3/9.

The winding number is the standard degree of a circle map, applied to the oloid contact axis. It is not claimed as a new topological invariant. The published horizontal-plane branch is classified as zero for every closed path within its contact-axis image; winding across point-contact transitions or other geometries remains open. See [the architecture diagrams](docs/SABNAM_MATHEMATICAL_ARCHITECTURE.md) and [worked examples](research/WORKED_EXAMPLES_AND_PURPOSE.md).


## Validation status update — 5 December 2026

The current Alpha implementation now reproduces the published Kuleshov contact-point geometry and verifies both simultaneous contact-point no-slip constraints in its reconstructed 3D open-branch pose. It also includes reduced Lagrangian models, instantaneous contact-reaction/friction diagnostics, and an endpoint-regularized coordinate chart.

This does not yet constitute a full hybrid force-driven rolling theory. The ENOC 2011 generalized-speed Figure 3 is a qualitative prior-art target, but the source lacks machine-readable trajectories and complete mass/inertia/initial-condition metadata; the current integrator also lacks a derived contact-mode continuation. No quantitative full-cycle match or physical experiment is claimed.

The next work is explicitly evidence-gated in research/VALIDATION_AND_MILESTONE_GATES.md. Physical measurements must follow research/EXPERIMENTAL_VALIDATION_PROTOCOL.md. The north-star question of a genuinely new internal coupling remains open, and cryptographic work remains exploratory, with no primitive or security claim established.
