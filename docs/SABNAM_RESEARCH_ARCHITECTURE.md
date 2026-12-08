# SABNAM research architecture and evidence flow

## 1. Workstreams

The programme has two parallel workstreams.

**Repository verification:** identify every formula and mathematical claim in the frozen source branches, record each occurrence, re-derive it, compare with code and tests, and classify its relationship to established mathematics.

**Hybrid theorem research:** independently re-prove the restricted point-mode homotopy result and investigate the extension to positive-duration segment-flow paths.

## 2. Verification pipeline

```mermaid
flowchart TD
  A[Frozen branch and commit] --> B[File and formula inventory]
  B --> C[Exact transcription and assumptions]
  C --> D[Independent derivation]
  D --> E[Code and test correspondence]
  E --> F[Counterexample and boundary search]
  F --> G[Literature comparison]
  G --> H[Independent review]
  H --> I[Accepted claim or documented rejection]
```

Every arrow is a separate obligation. A passing test is not a proof, and a repository audit is not a novelty assessment.

## 3. Hybrid path research

```mermaid
flowchart TD
  A[Pose path in SE(3)] --> B[Support discriminator]
  B --> C{Active face}
  C -->|Point| D[Point no-slip]
  C -->|Segment tie| E[Segment tangency and no-slip]
  E --> F[Constrained tie-orbit flow]
  D --> G[Mode junction conditions]
  F --> G
  G --> H[Complete pose endpoint]
  H --> I[Endpoint-preserving homotopy question]
  I --> J[Classification theorem or counterexample]
```

The path class depends on its junction convention. Piecewise-(C^1) paths with corners and globally (C^1) paths are distinct mathematical objects.

## 4. Claim labels

Use explicit labels: definition, assumption, standard result, derived proposition, theorem, numerical observation, implementation result, conjecture, not established, or rejected. Do not use “proved” without a proof and exact scope.

## 5. Security and physical boundaries

No cryptographic primitive or post-quantum security result is established. The finite path encodings and attack experiments remain historical computational research and do not alter this conclusion. No numerical simulation is a physical specimen measurement.
