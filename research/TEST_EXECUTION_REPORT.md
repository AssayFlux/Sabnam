

## 10. Publication branch baseline and pending exact-head verification

The publication branch was created from Alpha commit `fdd5e9a50e793948733964de7e21a8198d00d87f`. That Alpha head's README workflow run `47607212789` completed successfully on all four configured Python jobs. The preceding full implementation/benchmark run `47607126725` on `8d07baa347fd9950038d30e2a6ef406a90149e32` recorded 196 passing tests, 14 worked examples, benchmark execution, figure generation, package build and Twine validation. These results apply to those exact commits. The publication branch contains additional documentation consolidation and must receive its own exact-head CI before its source snapshot is frozen.


## Exact-head verification boundary — 2026-12-06

Publication-branch CI run `47608136308` passed all four jobs on commit `475a5e2301aadcb02e8be816e9442233c300f20c`. The Python 3.12 log confirms 196 tests passed, all 14 worked examples, benchmark and figure generation, package build and Twine validation; artifacts: research `15970191386`, distributions `15970450843`. Subsequent documentation-only commits advanced the branch to `4136a0b2852b6a9ff4b61150a11fdbcf12f132c2`. Therefore run 47608136308 does **not** verify the current final branch head. A fresh exact-head run is still required before freezing/tagging. Do not report the current head as CI-passed until that run exists.


## Final publication-head verification — 2026-12-06

**Exact tested publication commit:** `9b55e7407ecbeb062b93d7e89d791a2198e819a5`  
**GitHub Actions run:** [47608309571](https://github.com/AssayFlux/Sabnam/actions/runs/47608309571)  
**Result:** all four Python jobs (3.10, 3.11, 3.12, 3.13) succeeded. Python 3.12 recorded **196 tests passed**, all 14 standalone examples, deterministic benchmark execution, three SVG figure generation, source distribution/wheel build and Twine validation. Research artifact ID `15970546256`; distribution artifact ID `15970101898`. These results are tied to this exact SHA and do not constitute external mathematical review.


## Latest exact publication-head CI — 2026-12-06

Commit `c814603d670fd50b26451609935e9e3366b1fb05` passed GitHub Actions run [47608410089](https://github.com/AssayFlux/Sabnam/actions/runs/47608410089): Python 3.10, 3.11, 3.12 and 3.13 all succeeded. The Python 3.12 log confirms 196 tests passed, all 14 examples, benchmark/figure generation, distribution build and Twine validation. Research artifact `15970221120`; distribution artifact `15969763172`. This is the exact verified source-and-documentation snapshot before this report synchronization commit. Any later commit must be checked by its own CI run before tag freeze.
