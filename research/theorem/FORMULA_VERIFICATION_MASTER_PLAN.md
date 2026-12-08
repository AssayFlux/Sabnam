# Formula-by-formula verification and theorem establishment plan

**Destination:** \`Publication/Novel-Theorem/v0.1.2\`  
**Frozen sources:** Alpha, Mathematics Foundation v0.1.0, Cryptographic Capabilities v0.1.1  
**Status:** execution plan; formula extraction is incomplete

## 1. Mission

Create a complete, traceable and independently checkable record for every mathematical formula and claim in the three frozen source branches. Use the verified foundation to determine the strongest correct theorem about admissible hybrid contact paths.

The outputs are separate:
1. repository-wide formula/claim verification;
2. theorem research on the extension of the restricted point-mode homotopy to paths with positive-duration segment-contact intervals.

Correctness does not imply novelty. A useful theorem may be a model-specific application of established mathematics.

## 2. Formula acceptance record

Every formula requires:
- exact source branch, commit, path, line/section and blob SHA;
- canonical ID and exact expression;
- definitions, units, frames, domain and regularity;
- assumptions and excluded cases;
- derivation or primary-source justification;
- independent verification route;
- code and test mapping, if implemented;
- literature relationship and novelty boundary;
- dated status and reviewer record.

Statuses: unreviewed, needs correction, conditionally verified, verified for stated model, standard result, numerical only, conjecture, rejected. Tests alone never confer proof status.

## 3. Extraction coverage

A high-recall candidate extraction is now committed at `scripts/formula_occurrence_census.py`. It fetches/verifies the three frozen commits, checks all 500 inventory path occurrences and 256 distinct text blobs, and emits line-addressable candidate records as a CI artifact. The current baseline contains 15,753 candidate lines and 5,493 exact whitespace-normalized line fingerprints. This is not semantic deduplication or a complete formula ledger; every candidate remains unreviewed until classified.

Inspect all tracked source files:
- Markdown/text: equations, theorem statements, derivation prose, tables, captions and appendices;
- Python: expressions in source, tests, examples, scripts and benchmarks;
- configuration/data: numeric constants, tolerances, domains and formula metadata;
- SVG/figures: axes, labels, geometric assertions and formula annotations;
- bibliography: primary-source metadata and exact claim support.

Deduplicate mathematically identical formulas but preserve every occurrence. Expressions differing by sign, frame, normalization, branch, domain or model remain separate until equivalence is proved.

## 4. Proof gates

**A — Transcription and notation:** exact expression, symbol dictionary, frames, units, branches and hidden assumptions.

**B — Derivation:** start from definitions; show every algebra/calculus step; state denominator, square-root and chart restrictions; prove boundary and degenerate cases.

**C — Independent verification:** use coordinate expansions, invariant arguments, symbolic calculations, interval bounds, independent solvers, geometric constructions or topological proofs appropriate to the claim.

**D — Code correspondence:** map variables, signs, frames, normalization and units; test boundary/adversarial cases; compare with independent implementations.

**E — Literature:** compare exact mathematical objects and hypotheses with primary sources. “No match found” is not proof of novelty.

**F — Review:** preserve corrections; obtain independent specialist review for theorem-level claims.

## 5. Formula families and order

- **F0:** frames, spatial/body twists, pose derivatives, quaternion ordering, Pauli basis, signs, units and time/radius scaling.
- **F1:** generating circles, convex hull, support minima, support function, discriminator, exposed faces, zero projected radii, tie arcs and segment length.
- **F2:** pose kinematics, point no-slip, segment endpoint compatibility, affine interpolation and frame covariance.
- **F3:** tie-set regularity, discriminator gradient, tangency, transversal/grazing junctions and \(C^1\) compatibility.
- **F4:** thin-lamina and homogeneous-solid inertia, reduced Lagrangians, potentials, Euler–Lagrange equations, endpoint charts, reactions and friction feasibility.
- **F5:** finite-site regularized contact ODE, dissipation, local Lipschitz continuity, quaternion invariant and global continuation.
- **F6:** frictionless impact Jacobians, effective mass, restitution, complementarity, active-set rules and degeneracy.
- **F7:** Pauli multiplication, SU(2) propagator, unitarity, determinant, adjoint action and inverse.
- **F8:** winding/degree definition, closure, nondegeneracy, homotopy invariance and sampling limits.
- **F9:** point-contact translational one-form, curvature, gauge/exact terms, rectangular holonomy and chart limits.
- **F10:** segment tie orbit, first integral, elliptic period, orientation lift, spinor sign and exact translation.
- **F11:** baseline homotopy, admissible hybrid path space, junction regularity, endpoint map, invariance and completeness.
- **F12:** finite endpoint encoding, quantization, attack results and cryptographic non-claims.



- **FLOW-001 (baseline flow):** constant-angular-velocity complex-plane ODE \(\dot z=i\omega z\), exponential solution, group law, inverse and modulus invariant. This is standard reference mathematics, not a novelty claim.

## 6. Theorem target

The frozen source contains a specific winding-1/winding-3 pairwise homotopy under a piecewise-\(C^1\), prescribed-control convention permitting isolated transversal point-branch switches and velocity corners. It does not contain positive-duration segment-flow intervals and is not a classification.

The extension must define the path space and equivalence relation first. It must prove both invariance and completeness of any proposed classification, or provide a counterexample.

## 7. Diagrams

The theorem branch uses three proof-oriented SVGs: contact strata, homotopy parameter square and proof dependency map. They are explanatory diagrams, not evidence.

## 8. Execution and governance

All work is restricted to the theorem branch. Source branches and provenance snapshots remain unchanged. No new branch, PR, tag, release or DOI is part of this programme.

No phase is complete merely because documentation exists. Preserve failed derivations and adverse results. Do not change theorem hypotheses silently to avoid a counterexample.
