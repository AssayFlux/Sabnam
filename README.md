# SABNAM

**SABNAM** is the working name for an exploratory mathematical research programme.

**Working expansion:** Spatial Algebraic Basis for Nonlinear Analysis of Motion

> Oloid-inspired investigation of continuous, reversible geometric–algebraic systems.

## Research status

SABNAM is at the **preliminary proposal / pre-alpha** stage. The project currently contains a research plan, a preliminary concept note, and a small Python reference implementation of a standard complex-plane rotation flow.

It does **not** yet claim a new mathematical theorem, a validated mathematical discipline, a new oloid-motion equation, a cryptographic primitive, or classical/quantum cryptographic security.

The complex rotation example is established mathematics and is included as a baseline for future experiments.

## Research vision

Investigate a mathematical framework connecting:
1. oloid-inspired spatial geometry and rigid-body configuration;
2. algebraic and complex-valued state representations;
3. continuous-time transformations;
4. reversibility and conservation laws;
5. computational experiments followed by proofs.

## Repository map

- `research/RESEARCH_PLAN.md` — staged research roadmap and success criteria.
- `paper/SABNAM_preliminary_research_note.md` — preliminary manuscript; not a completed results paper.
- `src/sabnam/` — Python reference implementation.
- `tests/` — automated tests.
- `CITATION.cff` — citation metadata.

## Install from source

Requires Python 3.10 or newer.

```bash
python -m pip install .
```

## Example

```python
from sabnam import complex_rotation, inverse_complex_rotation

initial = 3 + 4j
state = complex_rotation(initial, angular_velocity=2.0, time=0.25)
recovered = inverse_complex_rotation(state, angular_velocity=2.0, time=0.25)
print(state)
print(recovered)  # approximately (3+4j)
```

This implements the standard differential equation dz/dt = i·ω·z. It preserves complex magnitude and can be reversed by applying negative time. It is a reference example, not a novel cryptographic construction.

## Run tests

```bash
python -m pip install pytest
python -m pytest
```

## Research integrity

Newness must be established by literature review and precise mathematical comparison. Computational experiments can reveal patterns and counterexamples, but do not replace proofs. Reversibility alone does not imply cryptographic hardness. Do not use this package to protect sensitive information.

## License

MIT. See [LICENSE](LICENSE).
