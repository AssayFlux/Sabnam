# SABNAM

**Spatial Algebraic Basis for Nonlinear Analysis of Motion**

An exploratory mathematical research programme inspired by the geometry and rolling motion of the oloid.

**Researcher:** Md Safarujjaman  
**Organization:** AssayFlux  
**Repository:** https://github.com/AssayFlux/Binary  
**Status:** Preliminary research / pre-alpha

> Investigating spatial geometry, algebraic and complex-valued states, continuous transformations, reversibility and mathematical invariants.

## Current scientific status

SABNAM is a research programme under development. It is **not yet** an established mathematical theory, a validated new branch of mathematics, a cryptographic primitive, or a quantum-resistant security system.

The repository's complex rotation example is standard mathematics used as a reference baseline. No claim of a new theorem or cryptographic hardness result is made.

## North star

Can an oloid-inspired geometric configuration be paired with an internal algebraic state and later connected by precisely defined transformations whose properties can be rigorously characterized?

## Mathematical construction

The mathematics is being developed in explicit, reviewable steps:

1. **Step 1 — State space:** define the rigid spatial pose and the internal complex-valued state, including their domains and assumptions.
2. **Step 2 — Algebra and interaction:** decide whether a justified algebraic structure can be defined and specify any geometry–algebra coupling.
3. **Step 3 — Dynamics and properties:** define transformations and investigate reversibility, invariants, existence, uniqueness and limitations.

Each step distinguishes established mathematics from SABNAM modelling choices, hypotheses and proved results.

### Step 1 result (proposed foundation)

For a fixed reference body and an internal dimension \(m\geq1\), the candidate state is

\[
\mathsf X=(T,z)\in\mathcal M_m,
\qquad
\mathcal M_m=SE(3)\times\mathbb C^m.
\]

Here \(T=(R,p)\) is a rigid-body pose and \(z\) is an internal complex-valued vector. This is a proposed state-space definition assembled from established mathematical structures; it is not claimed to be novel. No coupling, evolution law, invariant or cryptographic property is asserted yet.

See [Step 1 — Mathematical State Space](research/MATHEMATICAL_STEP_1_STATE_SPACE.md) for definitions, conventions, dimension count, assumptions and validation checks.

## Research architecture

1. **Geometry** — define the oloid, coordinate frames, pose, orientation and rolling constraints.
2. **Algebra** — define complex-valued and other algebraic state variables and their operations.
3. **Dynamics** — formulate continuous evolution laws and establish existence and uniqueness conditions.
4. **Reversibility and invariants** — derive inverse evolution and test candidate conserved quantities.
5. **Computational research** — implement reproducible simulations, tests and numerical diagnostics.
6. **Proof and novelty review** — compare with existing literature and prove or refute conjectures.
7. **Applications** — explore scientific computation first; cryptographic research is conditional on a defensible hard problem.

## Project documents

- [North Star](NORTH_STAR.md) — mission, research question and guiding principles.
- [Masterplan](MASTERPLAN.md) — work packages, phase gates, milestones and first-month sequence.
- [Research Notebook](research/RESEARCH_NOTEBOOK.md) — dated record of ideas, derivations, experiments and failures.
- [Step 1 — Mathematical State Space](research/MATHEMATICAL_STEP_1_STATE_SPACE.md) — complete Step 1 definitions and assumptions.
- [Research Plan](research/RESEARCH_PLAN.md) — initial technical research stages.
- [Preliminary Research Note](paper/SABNAM_preliminary_research_note.md) — initial concept manuscript.
- [Citation metadata](CITATION.cff) — software citation information.

## Python package

The package is currently named `sabnam-math` and imports as `sabnam`.

### Install from source

Requires Python 3.10 or newer.

```bash
python -m pip install .
```

### Example

```python
from sabnam import complex_rotation, inverse_complex_rotation

initial = 3 + 4j
state = complex_rotation(initial, angular_velocity=2.0, time=0.25)
recovered = inverse_complex_rotation(state, angular_velocity=2.0, time=0.25)

print(state)
print(recovered)  # approximately (3+4j)
```

This is the standard flow for `dz/dt = i * omega * z`. It preserves complex magnitude and is inverted by applying negative time. It is not an original SABNAM equation.

## Research integrity

- Distinguish established mathematics, definitions, hypotheses, conjectures, numerical observations and proved results.
- Cite prior work and compare candidate constructions with existing mathematics.
- Preserve failed experiments and counterexamples.
- Computation supports discovery; it does not replace proof.
- Reversibility does not imply cryptographic hardness.
- Do not use experimental code to protect sensitive information.
- Do not claim quantum resistance or unbreakability without a rigorous security model and independent cryptanalysis.

## Roadmap

See [MASTERPLAN.md](MASTERPLAN.md). Step 1 now supplies a candidate state-space definition. The next mathematical task is Step 2: determine and justify the internal algebraic structure and any geometry–algebra interaction, after the relevant literature comparison.

## License

MIT. See [LICENSE](LICENSE).
## Step 2 — Internal algebra and spatial action

The internal factor is specialized to the standard complex matrix algebra

\[
\mathcal A=M_2(\mathbb C)\cong\mathbb C^4.
\]

The working state space is

\[
\mathcal M_{\mathrm{alg}}=SE(3)\times M_2(\mathbb C),\qquad \dim_{\mathbb R}=14.
\]

For \(R\in SO(3)\), define the standard rotation action \(\alpha_R(X)=U_RXU_R^\dagger\), where \(U_R\) is either lift under the standard double cover \(SU(2)\to SO(3)\). In Pauli coordinates \(X=aI_2+\sigma(w)\), it acts as \((a,w)\mapsto(a,Rw)\). This is established matrix algebra and representation theory, not a claimed new SABNAM algebra or theorem.

See [Step 2 — Internal Algebra and Spatial Action](research/MATHEMATICAL_STEP_2_ALGEBRA_AND_ACTION.md) for definitions, properties, limitations and validation checks.



### Step 3 — Dynamics, reversibility and invariant audit

The reference evolution for a prescribed spatial pose path is

\[
\dot T=\widehat{\xi}_sT,\qquad
\dot X=-\frac{i}{2}[\omega_s\cdot\sigma,X],
\]

where \(\xi_s=(\omega_s,v_s)\) is the spatial twist. In Pauli coordinates, \(\dot a=0\) and \(\dot w=\omega_s\times w\). The internal transport is unitary conjugation and has an explicit inverse. Trace, determinant, spectrum and Frobenius norm are preserved.

For rolling on a fixed plane, admissible poses must satisfy the contact and no-slip conditions documented in Step 3. Existing literature already studies oloid rolling and its integrable no-slip constraints. These formulas are standard reference mathematics, **not original SABNAM discoveries**.

See [Step 3 — Dynamics, Reversibility and Invariant Audit](research/MATHEMATICAL_STEP_3_DYNAMICS_REVERSIBILITY_INVARIANTS.md). The three-step reference construction is documented; a genuinely new oloid-dependent coupling has not yet been discovered or validated.
