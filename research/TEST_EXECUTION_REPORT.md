> **Historical-evidence warning (2026-12-07):** This report's finite-endpoint details and attack measurements refer to the earlier seven-field/168-byte endpoint whose orientation quaternion encoded twice the declared Euler angle. The active implementation now stores the exact rational SO(3) rotation matrix in a 12-field/288-byte endpoint. Treat prior finite-endpoint collision counts, test results and reconstruction campaigns as historical until rerun against the corrected implementation. The underlying local rolling one-form and gauge identity are not changed by this correction.

# SABNAM — Test Execution Report

**Execution date:** 2026-12-06  
**Branch:** `Alpha`  
**Commit tested:** `602493a990fefe96f3d88361da48e6f7a4410df3`  
**Workflow:** GitHub Actions `Tests`, run [47602178922](https://github.com/AssayFlux/Sabnam/actions/runs/47602178922)  
**Result:** PASS for all configured jobs and steps

## 1. Test matrix

The workflow completed successfully on all four configured Python versions:

| Python | Job result | pytest | Worked examples | Build / Twine |
|---|---|---|---|---|
| 3.10 | success | success | success | not run (3.12-only) |
| 3.11 | success | success | success | not run (3.12-only) |
| 3.12 | success | success | success | success |
| 3.13 | success | success | success | not run (3.12-only) |

The Python 3.12 job log identifies Python 3.12.16 and pytest 9.2.0. It collected **195 tests**, all of which passed in **1.30 seconds**. No test failures were recorded.

## 2. Worked examples

All 14 standalone example commands in `.github/workflows/tests.yml` completed successfully in the Python 3.10–3.13 matrix. The Python 3.12 log includes numerical diagnostics from the examples. Example process success is execution evidence, not an independent accuracy proof.

The repository also contains `scripts/reproduce_examples.py`, which runs the same 14 examples as separate subprocesses. The CI workflow invokes the commands directly; it does not currently invoke that wrapper script.

## 3. Distribution checks

On Python 3.12:
- `python -m build` successfully produced `sabnam-0.2.0.dev0.tar.gz` and `sabnam-0.2.0.dev0-py3-none-any.whl`.
- `python -m twine check dist/*` passed for both distributions.

These are build and metadata checks. They are not a publication or PyPI release.

## 4. Evidence and limitations

- The exact tested commit is recorded above; this report must not be applied to later commits without rerunning CI.
- The test suite includes the stiff linear reference case, scaled inertia checks, randomized impact-oracle cases and near-rank-deficiency classification tests.
- Passing tests establishes only the tested code properties and parameter cases.
- The workflow does not run a broad parameter-sweep benchmark campaign, independent external solver comparison for every subsystem, proof review, or novelty review.
- No physical specimen data or physical validation is involved or required.

## 5. Gate decision

**Step 1 — baseline CI/test execution: PASS.**  
**Step 1 — independent numerical benchmarking and research assessment: NOT PASSED by this report.**

Reproduce with:

```bash
python -m pip install -e ".[dev]" build twine
python -m pytest
python scripts/reproduce_examples.py
python -m build
python -m twine check dist/*
```


## 6. v0.1.0 candidate verification and benchmark artifacts

**Exact tested commit:** `b44fa332cb845136e91bb081ca255430361e4256`  
**GitHub Actions run:** [47604057636](https://github.com/AssayFlux/Sabnam/actions/runs/47604057636)  
**Python 3.12:** 3.12.16; pytest 9.2.0

The exact commit's full matrix passed on Python 3.10, 3.11, 3.12 and 3.13. Python 3.12 collected **196 tests**, all passed. All 14 worked examples passed. The Python 3.12 job also:
- ran `benchmarks/run_benchmarks.py`;
- generated three SVG figures and a figure manifest using `paper/figures/generate_figures.py`;
- uploaded the results and figures as artifact `sabnam-v0.1.0-research-artifacts` (artifact ID 15967774472);
- built `sabnam-0.1.0.tar.gz` and `sabnam-0.1.0-py3-none-any.whl`;
- passed Twine validation for both distributions.

The benchmark artifact includes the source commit and Python/platform metadata. Its numerical results and interpretation are documented in `research/NUMERICAL_ASSESSMENT_REPORT.md`.

**Important:** this report records the tested code snapshot. Documentation commits made after this SHA require a final exact-head workflow run before a source archive or tag is frozen. The historical Git tag `v0.1.0` is documented as pointing to an earlier snapshot; this candidate has not been tagged, released or published.


## 7. Final documentation-snapshot CI verification

**Exact Alpha head tested:** 1a0c6f761fafc4c3057a4395cc39982d549bb23d  
**GitHub Actions run:** [47604803950](https://github.com/AssayFlux/Sabnam/actions/runs/47604803950)  
**Conclusion:** success on all Python 3.10, 3.11, 3.12 and 3.13 jobs.

The Python 3.12 job collected 196 tests and reported 196 passed. All 14 worked examples passed. The benchmark script and SVG figure generator ran successfully; the results and figures were uploaded as artifact sabnam-v0.1.0-research-artifacts (ID 15968965635). The v0.1.0 source distribution and wheel built and both passed Twine checks.

This run covers the repository state at the SHA above. Any subsequent source or documentation commit should receive its own exact-head CI run before freezing an archive.


## 8. Final v0.1.0 candidate verification — 2026-12-06

**Exact tested Alpha head:** `2d5aa8e9aeff97b7029b3c1ad28696c41fa9db23`  
**GitHub Actions run:** [47605894403](https://github.com/AssayFlux/Sabnam/actions/runs/47605682878)  
**Result:** success on all Python 3.10, 3.11, 3.12 and 3.13 jobs.

Python 3.12.16 / pytest 9.2.0 collected 196 tests and reported 196 passed. All 14 worked examples passed. The Python 3.12 job also ran the expanded benchmark campaign, generated the three SVG figures and manifest, built the v0.1.0 sdist and wheel, passed Twine checks, and uploaded both artifact bundles:

- Research outputs and figures: artifact ID 15969017279, `sabnam-v0.1.0-research-artifacts`.
- Source distribution and wheel: artifact ID 15968918133, `sabnam-v0.1.0-distributions`.

The distribution bundle contains `sabnam-0.1.0.tar.gz` (approximately 257 KB) and `sabnam-0.1.0-py3-none-any.whl` (approximately 45 KB). The sdist excludes the unused 6.6 MB animation and archived specimen experiment templates, while retaining the benchmark JSON and generated figures. A filename-pattern scan of the built sdist found no .env, private-key, PEM or credential-named files; this is a limited archive hygiene check, not a complete source-code secret audit.

The exact tested commit above is the v0.1.0 candidate snapshot. No GitHub Release, PyPI upload or Zenodo DOI has been created because the historical v0.1.0 tag collision remains unresolved and independent external proof/novelty review has not occurred.


## 9. Final exact-head recheck — source and documentation snapshot

The current source and documentation head `2d5aa8e9aeff97b7029b3c1ad28696c41fa9db23` passed GitHub Actions run 47605894403 on all four Python versions. Python 3.12 passed 196 tests, 14 examples, benchmark execution, SVG generation, package build, Twine validation and distribution-artifact upload.

The final benchmark JSON records the same exact source SHA. The final artifacts are research outputs 15969017279 and distributions 15968918133. The sdist is approximately 264 KB and the wheel approximately 45 KB. The built sdist includes the generated benchmark JSON and figures but excludes the unused large animation and archived specimen templates. Filename-pattern inspection found no obvious credential/private-key filenames; this remains a limited archive hygiene check.


## Cross-branch release audit addendum — 2026-12-06

The v0.1.0 tag was reset by the owner to the pre-audit publication head `f2ba7b93aac572b023481cbc12bd0f2152771f59`. Subsequent cross-branch recovery and metadata/manuscript corrections have advanced the canonical publication branch. Historical CI runs in this report do not verify those later commits. A fresh exact-head CI run is mandatory before the owner creates the final annotated v0.1.0 tag. The former v0.1.1 branch's substantive manuscript and metadata work is being consolidated into the canonical publication branch before that temporary branch is deleted.


## Alpha metadata synchronization verification — 2026-12-06

**Exact Alpha commit:** `af8263edf3ec5d49cc091c1c5d427e0c3f1122de`  
**GitHub Actions:** [run 47621904036](https://github.com/AssayFlux/Sabnam/actions/runs/47621904036)  
**Result:** all four Python matrix jobs (3.10, 3.11, 3.12 and 3.13) succeeded after synchronizing package, citation, Zenodo and release-checklist metadata. This is development-branch verification only; it is not publication-branch release evidence.

## 10. Finite symbolic rolling-path research test — Alpha

**Code commit tested:** `4e2dbce3ff079224500075c70a64ecacac9f25e9`  
**GitHub Actions run:** [47734672871](https://github.com/AssayFlux/Sabnam/actions/runs/47734672871)  
**Result:** PASS on Python 3.10, 3.11, 3.12 and 3.13

The new module `src/sabnam/rolling_path_words.py` and tests `tests/test_rolling_path_words.py` define exact symbolic coordinate-edge integrations on the local smooth point-contact chart. All four matrix jobs passed. The Python 3.12 job collected **226 tests**, all passed, and also completed the worked examples, deterministic numerical benchmarks, rational-quaternion research benchmark, SVG generation, distribution build and Twine validation.

The new tests check:
- exact a-, b- and c-coordinate edge integrals against independent midpoint quadrature;
- exact symbolic agreement of the closed (a,c) rectangle with the curvature-derived holonomy;
- cancellation of an edge followed by its reverse;
- exact rational unit norm of the endpoint orientation quaternion;
- deterministic endpoint serialization and bounded formal-preimage enumeration.

**Historical scope:** this run verified the formal symbolic representation only and predates the bounded fixed-point endpoint map. The later fixed-point implementation, fixed-width binary encoder and structural attack are recorded in Section 11 and must be assessed against their own exact-head CI run. Neither snapshot establishes cryptographic hardness or post-quantum security.

This evidence applies to the code commit above. Later documentation-only commits require their own exact-head CI run before a repository snapshot is treated as fully verified.

## 11. Bounded fixed-point endpoint and structural attack — Alpha

**Code/test commit:** `0537077cfc1f3a27fdf99181fa229393314e1026`  
**GitHub Actions run:** [47736550034](https://github.com/AssayFlux/Sabnam/actions/runs/47736550034)  
**Result:** PASS on Python 3.10, 3.11, 3.12 and 3.13

The finite endpoint implementation defines a bounded input domain (at most 64 controls; reduced rational half-angle numerator and denominator each at most 16 bits; `|t|<1/100)), a fixed 12-term rational arctangent polynomial, a 128-fractional-bit output grid and nearest/ties-to-even rounding. An exact rational alternating-series remainder guard rejects any translation approximation whose bound reaches half an output unit. The seven-integer endpoint equality relation is therefore deterministic and finite.

The Python 3.12 job collected **231 tests**, all passed. The four Python matrix jobs succeeded.

The added tests verify fixed-point integer fields, deterministic serialization, input-bound rejection, bounded preimage equality and a structural equivalent-path attack. In the one-coordinate alphabet `((a,+1/5000),(a,-1/5000))) at length two, four words map to two distinct endpoints with multiplicity two each. The two positive-final-angle words have exactly equal symbolic endpoints; the collision is not caused by quantization.

**Interpretation:** the bounded finite equality specification is implemented and tested. The one-axis negative control is demonstrably weak. Mixed-axis collision structure, meet-in-the-middle attacks, scaling and quantum analysis remain open. This evidence does not establish a cryptographic primitive or post-quantum security.

## 12. Fixed-width binary endpoint verification — Alpha

**Exact tested snapshot:** `8ffbb51ba6807ac7d26d0feb5cad6959a6e716ef`  
**GitHub Actions run:** [47736871407](https://github.com/AssayFlux/Sabnam/actions/runs/47736871407)  
**Result:** PASS on Python 3.10, 3.11, 3.12 and 3.13

This snapshot includes the fixed-point endpoint function, its 12-term rational arctangent approximation and error guard, the seven-integer 128-fractional-bit endpoint, and the canonical 168-byte encoding (seven signed 192-bit big-endian integers). It also includes the overflow rejection test and the one-coordinate equivalent-path attack.

The Python 3.12 job collected **232 tests**, all passed. All four Python-version matrix jobs succeeded.

The test suite verifies that the canonical byte string has exactly 168 bytes and is deterministic, and that values outside the signed 192-bit range are rejected. The bounded input and approximation-error conditions are enforced in the implementation. The one-axis negative-control result remains: four words map to two endpoint tuples, multiplicity two each.

This is implementation and regression evidence for the named snapshot. It is not a cryptographic security proof. Mixed-axis collision analysis, optimized reconstruction, scaling and quantum attack assessment remain open.

## 13. Mixed-axis finite endpoint collision census — Alpha

**Benchmark/test snapshot:** `66b36f80843bc1bb2cec5a5353cd8fc9a9804dad`  
**GitHub Actions run:** [47738245098](https://github.com/AssayFlux/Sabnam/actions/runs/47738245098)  
**Result:** PASS on Python 3.10, 3.11, 3.12 and 3.13

The Python 3.12 job collected **234 tests**, all passed. The workflow also ran the new deterministic mixed-axis census over six controls: positive and negative 1/5000 half-angle steps on each of the three Euler axes, at word lengths one, two and three.

| Length | Words | Adjacent-axis reduced words | Distinct endpoints | Excess colliding words | Maximum multiplicity |
|---:|---:|---:|---:|---:|---:|
| 1 | 6 | 6 | 6 | 0 | 1 |
| 2 | 36 | 30 | 22 | 14 | 2 |
| 3 | 216 | 126 | 46 | 170 | 12 |

The benchmark separately counted formal symbolic keys and fixed-point endpoints. Those distinct counts agreed at all three lengths, so the census observed **zero additional quantization merges**. The collisions in this tiny sample were already present at the formal symbolic-key level. This does not prove semantic equality completeness for arbitrary arctangent expressions.

The census is a reproducible small-instance structural attack, not a scaling result or hardness estimate. The one-axis negative control and mixed-axis results both show that the selected small path alphabets are highly many-to-one.


## 14. Cryptographic Step 1 attack-campaign documentation — 2026-12-07

The cryptographic branch now contains `research/STEP_1_ATTACK_CAMPAIGN_REPORT.md`, consolidating the reversible SU(2) transport boundary, exact two-generator translation reconstruction, one-axis path-equivalence attack, same-axis normal-form reduction, mixed-axis finite endpoint census, attack coverage gaps and quantum threat-model limitations. The report records the gate decisions C0 partial, C1 failed for current restricted maps, C2 partial, and C3–C6 not passed.

The source of `benchmarks/rolling_path_endpoint_attack.py` was extended from word lengths 1–3 to 1–4. The new length-four case contains 1,296 words for the six-control alphabet and completed successfully in the Python 3.12 job of [GitHub Actions run 47751809171](https://github.com/AssayFlux/Sabnam/actions/runs/47751809171), on source SHA `9605341c0ea18e8bcfb15bdbc83fc74e89b69c21`. The four-length census returned 6, 22, 46 and 70 distinct endpoints at lengths one through four; the length-four case had 510 adjacent-axis normal forms, 1,226 excess colliding words, maximum multiplicity 56 and zero additional quantization merges versus formal symbolic keys.

The same run passed the Python 3.12 pytest, worked examples, reproducible numerical benchmarks, quaternion experiment, finite rolling-path endpoint census, SVG generation, artifact upload, package build and Twine validation. Python 3.10, 3.11 and 3.13 matrix jobs also completed their pytest and worked-example steps successfully in the observed run; final all-matrix completion is recorded by the run's conclusion. The subsequent report/figure synchronization commits require a new exact-head run before the updated documentation snapshot is considered fully verified.


## Step 2 state-aware rolling-path DP — 2026-12-07

- Exact branch head: `fb5921a6c1b55174beadc5fe2af2a691aef93c2c`
- GitHub Actions: [47752436250](https://github.com/AssayFlux/Sabnam/actions/runs/47752436250) — all Python 3.10, 3.11, 3.12 and 3.13 jobs succeeded.
- Python 3.12 test suite: **236 passed in 3.09s**.
- New state-aware benchmark: passed on Python 3.12.
- Benchmark lengths 1–4: final DP state counts 6, 22, 46 and 70; corresponding distinct finite endpoint counts 6, 22, 46 and 70.
- Length-four represented word count: 1,296; maximum finite endpoint multiplicity: 56.
- The DP's per-layer counts preserve all represented words and merge only equal current Euler states plus equal exact formal accumulated translation.

This validates the bounded implementation and its test comparisons only. It does not establish asymptotic complexity, a security reduction, one-wayness or post-quantum security. The workflow was updated on this branch to run the new state-aware attack benchmark on Python 3.12.


## Step 3 DP scaling sweep — 2026-12-07

- Exact tested head: `6538f37a0a495e1c2fd48297a13874c324e76a6a`
- GitHub Actions: [47753209894](https://github.com/AssayFlux/Sabnam/actions/runs/47753209894) — all four Python jobs succeeded.
- Python 3.12 test suite: **236 passed in 1.51s**.
- Step 2 state-aware DP benchmark: passed.
- Step 3 scaling benchmark: passed; results archived as `rolling-path-dp-scaling.json` in the workflow research artifact.
- Six controls, length 7: 279,936 words, 142 final DP states, 0.846s, 512 KB peak traced allocation.
- Twelve controls, length 5: 248,832 words, 2,988 final states, 10.937s, 10.72 MB peak traced allocation.
- Eighteen controls, length 4: 104,976 words, 4,914 final states, 14.357s, 15.51 MB peak traced allocation.

The wider-alphabet experiments show substantially less compression and higher resource costs than the six-control baseline. These bounded measurements do not establish an asymptotic law or security.


## Step 4 flat-direction path reduction — 2026-12-07

- Exact tested head: `a81a21d3627353ce49e2ce203339d049192b530a`
- GitHub Actions: [47753736223](https://github.com/AssayFlux/Sabnam/actions/runs/47753736223) — all Python 3.10, 3.11, 3.12 and 3.13 jobs succeeded.
- Python 3.12 test suite: **238 passed in 3.28s**.
- Exhaustive exact-symbolic reduction tests passed for all 1,296 words of the six-control length-four alphabet and all 216 words of a two-magnitude six-control length-three alphabet.
- State-aware DP attack and the bounded DP scaling benchmark both passed on Python 3.12.
- The per-layer DP state cap is now checked during unique-state insertion rather than only after a layer has been constructed.

The flat-direction reduction is supported by the local identities (F_{ab}=F_{bc}=0). It is an exact chart-local path-equivalence attack; it does not establish a general complexity result or cryptographic security.


## Step 5 exact gauge signature — 2026-12-07

- Exact tested head: `a3f0dba91a0c89370b7c9a66719e10514d509318`
- GitHub Actions: [47754575003](https://github.com/AssayFlux/Sabnam/actions/runs/47754575003) — all Python 3.10, 3.11, 3.12 and 3.13 jobs succeeded.
- Python 3.12 test suite: **240 passed in 3.50s**.
- Exhaustive gauge-signature equality check passed for every length-three word in the six-control alphabet.
- A distinct-ordering test confirmed identical exact signatures and endpoints when final state and per-c-level net a-angle changes match.
- State-aware DP attack and DP scaling benchmark passed on Python 3.12.

The exact decomposition `A = d(Phi) + (sin(c), -cos(c)) da` factors the path-dependent translation through weighted a-angle increments grouped by c-level. This is a structural characterization, not a hardness proof.


## Step 6 gauge-signature preimage reconstruction — 2026-12-07

- Exact tested head: `b2779f1f30460933d8dda386c2bcf99a6ca1254f`
- GitHub Actions: [47755354986](https://github.com/AssayFlux/Sabnam/actions/runs/47755354986) — all Python 3.10, 3.11, 3.12 and 3.13 jobs succeeded.
- Python 3.12 test suite: **241 passed**.
- The reconstruction solver found and exactly verified same-length preimages for every distinct finite endpoint at lengths 1, 2 and 3 in the six-control `±1/5000` alphabet: 74 targets total.
- The bounded state-aware DP benchmark and Step 3 scaling benchmark both passed.

This rejects the tested six-control finite map as a one-way candidate on all tested lengths. It does not establish a universal attack against arbitrary rational alphabets or every length.


## Step 7 longer-path preimage reconstruction — 2026-12-07

- Exact tested head: `ada06d2ae8b8a7e683cf681f2a3f82536e1563eb`
- GitHub Actions: [47755867679](https://github.com/AssayFlux/Sabnam/actions/runs/47755867679) — all Python 3.10, 3.11, 3.12 and 3.13 jobs succeeded.
- Python 3.12 test suite: **241 passed**.
- All 70 distinct finite endpoints at length four were reconstructed with same-length witnesses.
- Deterministic samples at lengths five through eight: 18/18 reconstructed.
- Total: **88/88** successful exact finite-endpoint reconstructions; no state-cap events.
- Per-target runtime ranged from approximately 4.4 ms at length four to 8.7 ms at length eight; largest observed DP layer had 118 states.

This is decisive negative evidence against preimage resistance for the tested six-control construction. It does not establish a general attack for arbitrary rational alphabets.


## Step 8 generic fixed-alphabet DP preimage attack — 2026-12-07

- Exact tested head: `8e434bab67122d3f18c0c0fcd653da3d71fa149d`
- GitHub Actions: [47756517370](https://github.com/AssayFlux/Sabnam/actions/runs/47756517370) — all Python 3.10, 3.11, 3.12 and 3.13 jobs succeeded.
- Python 3.12 test suite: **242 passed in 5.01s**.
- Generic DP attack: 12 controls, length 5, 248,832 possible words, 2,988 final DP states, 3.975s, exact preimage verification passed.
- Generic DP attack: 18 controls, length 4, 104,976 possible words, 4,914 final DP states, 5.164s, exact preimage verification passed.
- Gauge-signature same-length preimage benchmark and Step 3 scaling benchmark also passed.

This supports the fixed-alphabet polynomial state-bound argument. It does not cover alphabets whose parameter dimension grows with the security parameter.
