# SABNAM mathematical relevance and separation register

**Date:** 2026-12-08  
**Destination:** `Publication/Novel-Theorem/v0.1.2`  
**Classification basis:** the three frozen source branches and the current theorem-branch formula ledger.  
**Purpose:** retain the mathematics that belongs to the SABNAM model in one coherent research line, while separating standard tools, implementation studies and unrelated repository material. This is a scope decision, not a claim that every listed result has been proved.

## 1. Governing rule

A formula belongs in the **SABNAM core** only if it describes the proposed rolling/contact body, its support geometry, admissible motion, contact-mode transitions, mechanics, or a theorem about the resulting path space. A formula does not become a SABNAM result merely because it occurs in the repository or is used by the software.

Do not preserve every occurrence as a separate theorem. Consolidate mathematically equivalent expressions under one clear statement and retain source references only where they establish provenance or reveal a meaningful variant. Keep sign, frame, normalization, domain, and hypothesis differences explicit.

## 2. Keep in the main SABNAM mathematical development

These topics directly define or analyse the model and should be documented together in the main theorem/research narrative.

| Topic / existing IDs | Why it belongs | Required presentation |
|---|---|---|
| Support geometry: GEO-001–009 | Defines the generating geometry, support minima, exposed face, tie set and point/segment contact strata | One coherent geometric setup, with degenerate directions and scale conventions |
| Contact kinematics: KIN-001–006 | Defines rigid pose, contact-point velocity, no-slip constraints and compatibility across a segment face | One notation convention followed by point and segment cases |
| Switching and hybrid regularity: HYB-001–004 | Determines when contact strata meet and what differentiability/compatibility is possible | State necessary conditions separately from sufficient/global continuation results |
| Segment-stratum orbit and holonomy: SEG-001–012 | Describes the special segment-contact flow, its first integral, period, orientation return and translation | Keep the stated ideal/prescribed-control hypotheses attached to every result |
| Mechanical model: DYN/MECH-001–005 | Connects the kinematics to mass distribution, inertia, Lagrangian dynamics, reactions and friction feasibility | Separate thin-lamina and homogeneous-solid assumptions; distinguish derived equations from numerical solver evidence |
| Regularized contact dynamics: ODE/CONT-001–005 and CONTACT-001 | Supplies a specific compliant finite-site dynamics model and conditional well-posedness/dissipation results | Present as a model extension, not as a consequence of purely kinematic geometry |
| Restricted path/homotopy theorem: HOM-001–005 and TOP-001–002 where used | This is the actual theorem-level target concerning admissible contact paths | State the exact path class and hypotheses; do not imply a global classification or segment-flow extension unless proved |

**Core order recommended for the paper:** (1) geometry and contact strata; (2) rigid-body/contact kinematics; (3) switching and admissible hybrid paths; (4) segment-stratum dynamics and holonomy; (5) mechanical realization; (6) restricted homotopy theorem and its exact boundary.

## 3. Keep as supporting mathematics, not as SABNAM discoveries

These are necessary mathematical tools or conventions. Include them only where they support a core derivation, and identify them as standard results or definitions.

| IDs | Classification | Treatment |
|---|---|---|
| CONV-001–003 | Pose, twist, frame and quaternion conventions | Put in a compact notation/conventions section; preserve the corrected body-twist translation term |
| FLOW-001 | Constant-angular-velocity linear ODE flow | Cite/use as a standard preliminary; do not present as a new result |
| ALG-001–005 | Pauli algebra, SU(2) exponential/conjugation and group-composition facts | Keep only the identities actually needed for orientation/lift arguments; label standard representation mathematics |
| LIFT-001–002 | Covering-space path lifting and topology of the unrestricted pose manifold | Use as background; explicitly state that this does not classify the constrained hybrid no-slip path space |
| INV-001–002 | Standard unitary-conjugation and matrix derivative identities | Retain only if invoked in a core proof; otherwise move to mathematical appendix/background |
| IMP-001–002 | Finite frictionless impact complementarity and restitution energy identity | Separate impact-model appendix; not part of the smooth rolling/homotopy theorem unless impact paths are added to its definition |

## 4. Separate research and implementation track — do not mix into the main theorem

| Material | Why separate | Required disposition |
|---|---|---|
| CRY-001–002, CRY-006–007 and finite-endpoint/attack reports | Serialization, finite-state algorithms and attack experiments do not establish the rolling/contact theorem or cryptographic security | Move to a separate computational/encoding report; retain the explicit cryptographic **NO-GO** and quarantine measurements made against the retired quaternion endpoint |
| NUM-001 and numerical conditioning observations | Numerical performance evidence is not a mathematical theorem; the 4.6313% rotated-SPD observation is currently unreproduced | Keep in a numerical limitations register until the experiment is reconstructed |
| Solver implementations, benchmarks, test harnesses and runtime measurements | They validate particular implementations, not general mathematical truth | Keep as reproducibility evidence linked from the relevant core result |
| Diagrams and visualization assets | Explanatory aids, not proof | Link only where they clarify geometry or proof dependencies |

Cryptographic material may be relevant to a future, separate application of SABNAM, but it is not evidence for the mechanical theorem. No security property is implied.

## 5. Exclude from the mathematical theorem corpus

The following are not mathematical results and must not be counted as formula families:

- release, publication, DOI, submission and branch-management checklists;
- README instructions, project administration, contribution guidance and scope statements;
- CI configuration, package metadata, dependency declarations and build scripts;
- generic UI, file I/O, serialization plumbing and ordinary index/loop arithmetic;
- bibliography entries and citation metadata by themselves;
- templates, manifests and figure-generation metadata;
- duplicated prose or repeated copies of an already classified expression.

Keep these items in their normal software/publication locations. Do not delete frozen source material. If an administrative or implementation file contains a genuine mathematical statement, route only that statement to the relevant core/supporting record.

## 6. Specific boundary decisions

1. **GEO/KIN/HYB/SEG are the central mathematical spine.** They describe the contact geometry and admissible motion that make the SABNAM model distinctive.
2. **DYN/ODE/CONTACT are model extensions.** They belong to SABNAM when their physical assumptions are explicit, but they must not be silently treated as consequences of the kinematic model.
3. **HOM/TOP are theorem material only within their proved path class.** The existing winding-1/winding-3 pairwise result is restricted; it is not a classification of all hybrid paths and does not automatically include positive-duration segment-flow intervals.
4. **CONV/ALG/FLOW/LIFT/INV are support tools.** They may appear in derivations but are not novel SABNAM claims.
5. **CRY and endpoint attacks are a separate application track.** The historical seven-integer quaternion endpoint measurements are not evidence about the active 298-byte matrix schema. The cryptographic NO-GO remains.
6. **Numerical observations remain evidence with explicit quality labels.** In particular, do not upgrade the unreproduced NUM-001 error report to a verified result or silently discard it.

## 7. Documentation structure to enforce

- **Main theorem paper:** only the core spine in §2, with supporting facts from §3 cited as standard mathematics.
- **Mathematical appendix:** detailed derivations, notation, edge cases and proofs for core IDs.
- **Computational appendix/report:** implementations, tests, benchmarks, finite-endpoint algorithms and numerical limitations.
- **Separate cryptographic report:** CRY material and the current NO-GO conclusion.
- **Repository administration:** publication and software-management documents; excluded from the theorem corpus.

## 8. Completion status and next action

This register establishes the intended relevance boundary from the already audited family index. It does **not** claim that all 500 frozen path occurrences have been individually classified. The next review should use this simpler decision: assign each source document or mathematical cluster to **CORE**, **SUPPORTING**, **SEPARATE TRACK**, or **NON-MATHEMATICAL/EXCLUDE**. Only unresolved borderline items need further review. There is no requirement to retain every formula as a standalone ledger entry.

**Current disposition:** scope classification established; document-by-document routing and the consolidated main-paper rewrite remain in progress.
