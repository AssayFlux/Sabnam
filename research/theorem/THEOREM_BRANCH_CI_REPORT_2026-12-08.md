# Theorem-branch CI verification report — 2026-12-08

**Repository:** `AssayFlux/Sabnam`  
**Branch:** `Publication/Novel-Theorem/v0.1.2`  
**Commit tested:** `434920e27caae1c4dde391bf1077993fa3668f9f`  
**Workflow:** Tests  
**Run:** [48024924580](https://github.com/AssayFlux/Sabnam/actions/runs/48024924580)  
**Final result:** SUCCESS

## 1. Python test matrix

| Python | Pytest result | Worked examples | Job |
|---|---:|---|---|
| 3.10 | 234 passed | Passed | Success |
| 3.11 | 234 passed | Passed | Success |
| 3.12 | 234 passed | Passed | Success |
| 3.13 | 234 passed | Passed | Success |

Total: 936 successful test executions across the four interpreter jobs. Each interpreter ran the same 234-test suite; this is not 936 distinct test cases.

## 2. Python 3.12 research and packaging checks

The Python 3.12 job additionally completed successfully:
- reproducible numerical benchmark campaign;
- rational quaternion word experiment;
- finite rolling-path endpoint collision census;
- manuscript SVG figure generation and artifact upload;
- source and wheel distribution build;
- Twine distribution validation.

Twine reported both built distributions as PASSED.

## 3. What this evidence establishes

- The theorem-branch source and test suite at the exact commit above install and run on Python 3.10–3.13.
- The corrected active rolling-path endpoint matrix implementation passes the new exact Euler-matrix test, orthogonality and determinant checks, and 288-byte serialization tests as part of the 234-test suite.
- The declared worked examples, numerical benchmark script, endpoint attack script, figure generator, build and distribution checks completed in this workflow.

## 4. What this evidence does not establish

- It does not prove every formula in the repository.
- It does not complete semantic formula classification, hypothesis reconciliation or source-to-proof/test traceability.
- It does not establish full-domain correctness of the F4 reaction/minimax implementation or F6 impact solver under adversarial conditioning.
- It does not provide a trajectory-specific angular-speed bound for F8, a production pathwise SU(2) lift for F10, or external specialist review for F11.
- It does not prove the global hybrid contact-path classification theorem.
- It does not establish cryptographic security. The finite endpoint remains a research encoding, not a cryptographic primitive.

## 5. Acceptance status

The quaternion/schema migration and current theorem-branch CI gate are closed for this commit. Step 1 remains INCOMPLETE until the remaining formula-occurrence, analytical, implementation, edge-case and independent-review obligations are resolved and evidenced.


## 6. Latest CI and extraction checkpoint

**Latest verified commit:** `3475009d8730e02292a1ca93a4326021181cc041`  
**Workflow run:** `48039940647` — SUCCESS  
**Python matrix:** 3.10, 3.11, 3.12 and 3.13 all passed.  
**Additional Python 3.12 steps:** frozen line-candidate extraction, Python AST expression census, delimited Markdown math census and artifact upload all passed.

The uploaded artifact contains the line-level, Python-AST and Markdown-math candidate indexes and their JSON summaries. The Markdown pass reports 5,348 delimited spans / 1,540 exact expression fingerprints with no unclosed display delimiters. These are candidate/extraction counts, not semantically distinct formulas.

Earlier sections 1–5 document historical CI runs and their exact test counts; they are not the latest branch state. The latest run does not close semantic formula classification, all proof obligations, external review, F10 production integration or cryptographic security.


## 7. Latest unified-index CI checkpoint

**Commit:** `94f1014ef8b112b7b3b58cdd5af46cee86a5f7db`  
**Workflow run:** `48044089353` — SUCCESS  
**Python matrix:** 3.10, 3.11, 3.12 and 3.13 all passed.  
**Python 3.12 research steps:** line census, Python AST census, Markdown math census, hierarchical family routing, unified index generation and artifact upload all passed.

The unified artifact contains 33,933 candidate rows: 15,753 line-level, 12,832 Python AST and 5,348 delimited Markdown math occurrences. It preserves all extractor rows and does not perform semantic deduplication. Family hints are heuristic only. Gate A remains open.


## 8. No-candidate source and historical endpoint attack review

The exact-head run `48047441091` passed the Python 3.10–3.13 matrix and generated the 34,081-row unified index. It records 127 source-path occurrences without heuristic candidates; this is not proof of no mathematics.

The new `FROZEN_SOURCE_UNDELIMITED_MATH_REVIEW_2026-12-08.md` maps the plain-text Step 2/3/7 attack descriptions, the Step 8 fixed-alphabet formal-state bound, and the unreproduced 4.6313% rotated-SPD observation. The Step 2/3/7/8 measured attack outcomes are quarantined because their exact source heads used the retired 168-byte quaternion endpoint. The active schema is 298 bytes. Current-schema DP/scaling/reconstruction reruns remain open.
