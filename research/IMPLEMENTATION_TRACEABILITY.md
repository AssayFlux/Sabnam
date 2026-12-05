# SABNAM — Mathematical and Software Traceability

**Document ID:** SABNAM-TRACE-01  
**Date:** 2026-12-05  
**Purpose:** Show which documented mathematical statements have software implementations and automated tests.

## 1. Why this document exists

A mathematical specification and a software implementation are different deliverables. A formula in a research document must not be mistaken for a tested package feature.

This table connects each reference construction to the repository implementation and test evidence available on the audit date.

## 2. Traceability matrix

| Mathematical item | Specification | Software location | Test evidence | Status |
|---|---|---|---|---|
| Complex scalar state \(z\in\mathbb C\) | Preliminary note; Step 1 background | src/sabnam/complex_flow.py | tests/test_complex_flow.py | Implemented |
| Constant complex rotation \(\dot z=i\omega z\) | Preliminary note; worked examples | complex_rotation | Closed-form test | Implemented |
| Magnitude preservation \(|z(t)|=|z(0)|\) | Standard consequence of scalar rotation | complex_rotation | Magnitude test | Tested |
| Inverse scalar rotation | Standard negative-time flow | inverse_complex_rotation | Inverse and negative-time tests | Implemented and tested |
| Finite angular velocity and time validation | Function contract | complex_rotation | Non-finite parameter test | Tested |
| Oloid reference body \(B\) | Step 1 | None | None | Documented only |
| Pose space \(SE(3)\) | Step 1 and Step 3 | None | None | Documented only |
| Internal matrix algebra \(M_2(\mathbb C)\) | Step 2 | None | None | Documented only |
| Pauli decomposition and reconstruction | Step 2 | None | None | Documented only |
| SU(2)-lifted rotation action | Step 2 | None | None | Documented only |
| Spatial twist \(\dot T=\widehat{\xi}_sT\) | Step 3 | None | None | Documented only |
| Matrix transport \(\dot X=[\Omega,X]\) | Step 3 | None | None | Documented only |
| Matrix inverse transport | Step 3 | None | None | Documented only |
| Matrix trace, determinant and spectrum preservation | Step 2 and Step 3 | None | None | Documented theorem/consequence only |
| Oloid contact set and no-slip condition | Step 3 | None | None | General condition documented; oloid-specific solver absent |
| Physical oloid dynamics | Not yet specified completely | None | None | Not implemented |

## 3. Current software boundary

The package exports two public functions: complex_rotation and inverse_complex_rotation. They implement the analytic scalar complex-plane reference flow.

No software API currently represents:
- a body pose or spatial twist;
- an oloid mesh or contact set;
- a complex 2×2 matrix state;
- an SU(2) lift or Pauli basis;
- a matrix-valued time evolution;
- a physical rolling trajectory.

The worked matrix example is derived analytically from the documented representation. It is not evidence that a matrix transport implementation has been run.

## 4. Minimum tests before adding matrix transport

When a matrix API is designed, its tests should include:

1. Pauli-basis decomposition followed by exact or tolerance-based reconstruction.
2. Unitary condition \(U^\dagger U=I\) and determinant one for constructed lifts.
3. Independence of conjugation from the lift sign \(U\mapsto-U\).
4. Rotation-action identity and composition.
5. Agreement between matrix conjugation and the Pauli-vector rotation formula.
6. Forward transport followed by inverse transport.
7. Preservation of trace, determinant, characteristic polynomial, eigenvalues and Frobenius norm within numerical tolerance.
8. Composition of transports along consecutive path segments.
9. Closed-orientation-loop return of the conjugated matrix.
10. Explicit tests for invalid shapes, non-finite inputs and numerical tolerance policy.

## 5. Minimum tests before an oloid rolling solver

Before numerical integration:
- define the oloid body and exact contact geometry;
- identify whether the instantaneous contact set is a point, curve or segment in each regime;
- derive the no-slip equations with explicit frame conventions;
- state initial pose and velocity;
- define forces, mass distribution and mechanical assumptions if dynamics are to be predicted;
- reproduce at least one published analytic or numerical result;
- compare numerical error and constraint drift against that reference.

A solver should not be called an oloid simulator until it implements the shape, contact geometry and a stated motion model.

## 6. Numerical reporting standard

For every future experiment, record:
- source commit and software version;
- Python and dependency versions;
- initial state and parameters with units;
- integration method and step size;
- tolerances;
- forward/inverse reconstruction error;
- invariant drift;
- constraint residuals;
- random seed if randomness is used;
- whether the result is analytic, numerical or symbolic.

## 7. Interpretation

The current scalar software is a small reference implementation. The mathematical documents define a broader model that is not yet implemented. This is not a defect if the distinction remains visible; it becomes misleading only if documentation implies the package already performs those operations.

The traceability matrix should be updated whenever an equation is implemented, a test is added, or a mathematical assumption changes.
