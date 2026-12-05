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

Can an oloid-inspired geometric state space be coupled to algebraic and complex-valued variables through continuous transformations for which well-posedness, reversibility and nontrivial invariants can be rigorously characterized?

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

### Run tests

```bash
python -m pip install -e ".[dev]"
python -m pytest
```

## Research integrity

- Distinguish established mathematics, definitions, hypotheses, conjectures, numerical observations and proved results.
- Cite prior work and compare candidate constructions with existing mathematics.
- Preserve failed experiments and counterexamples.
- Computation supports discovery; it does not replace proof.
- Reversibility does not imply cryptographic hardness.
- Do not use experimental code to protect sensitive information.
- Do not claim quantum resistance or unbreakability without a rigorous security model and independent cryptanalysis.

## Roadmap

See [MASTERPLAN.md](MASTERPLAN.md). The immediate priority is an annotated literature review followed by a precise oloid geometric and kinematic model.

## License

MIT. See [LICENSE](LICENSE).
