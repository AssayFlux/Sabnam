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
- It does not complete the path/line/blob-level formula occurrence census.
- It does not establish full-domain correctness of the F4 reaction/minimax implementation or F6 impact solver under adversarial conditioning.
- It does not close the F8 continuous-path sampling certificate, F10 spinor/holonomy convention mapping, or F11 external review.
- It does not prove the global hybrid contact-path classification theorem.
- It does not establish cryptographic security. The finite endpoint remains a research encoding, not a cryptographic primitive.

## 5. Acceptance status

The quaternion/schema migration and current theorem-branch CI gate are closed for this commit. Step 1 remains INCOMPLETE until the remaining formula-occurrence, analytical, implementation, edge-case and independent-review obligations are resolved and evidenced.
