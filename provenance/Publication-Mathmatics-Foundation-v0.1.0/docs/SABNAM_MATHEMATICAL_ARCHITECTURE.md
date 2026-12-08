> **Superseded diagram set:** This file is retained as a historical architecture note. For the current consolidated model-dependency diagrams and evidence flow, use [SABNAM_RESEARCH_ARCHITECTURE.md](SABNAM_RESEARCH_ARCHITECTURE.md). For canonical equations, use [SABNAM_COMPLETE_MATHEMATICAL_REFERENCE.md](../research/SABNAM_COMPLETE_MATHEMATICAL_REFERENCE.md).

# SABNAM — Mathematical Architecture and Diagrams

These diagrams summarize the exact current model. They are conceptual maps, not physical simulations.

## 1. Geometry-to-state dependency

```mermaid
flowchart TD
    A["Oloid convex hull B"] --> B["Pose T = (R,p) in SE(3)"]
    B --> C["Support function / plane gap"]
    C --> D{"Contact face"}
    D -->|"one point"| E["Point no-slip constraint"]
    D -->|"segment"| F["Segment no-slip compatibility"]
    F --> G["omega parallel to contact axis"]
    G --> H["v fixed by endpoint contact"]
    E --> I["Admissible spatial twist"]
    H --> I
    I --> J["Orientation path R(t)"]
    J --> K["SU(2) lift U(t)"]
    K --> L["Matrix state X(t) = U X0 U†"]
    F --> M["Closed contact-axis path"]
    M --> N["Winding number W in Z"]
    N --> Z["Published one-cycle branch: W = 0"]
    I --> P["External force and torque model"]
    P --> Q["Newton–Euler acceleration"]
    Q --> S["Contact reaction / friction solver still required"]
```

## 2. What each state remembers

```mermaid
flowchart LR
    A["Rolling history"] --> B["Endpoint orientation"]
    A --> C["Contact-axis loop"]
    B --> D["Matrix endpoint X(T)"]
    C --> E["Winding W"]
    D --> F["Standard conjugation"]
    E --> G["Topological path descriptor"]
    F --> H["Does not retain detailed contact history"]
    G --> I["Defined only for closed persistent segment contact"]
```

## 3. Segment-contact twist theorem

```mermaid
flowchart TD
    A["Two contact endpoints x0, x1"] --> B["d = x1 - x0"]
    B --> C["No-slip at x0 and x1"]
    C --> D["Subtract constraints"]
    D --> E["omega × d = 0"]
    E --> F["omega = nu d-hat"]
    F --> G["v = -omega × x0"]
    G --> H["omega lies in support plane"]
    G --> I["v is parallel to plane normal"]
```

## 4. Published one-cycle winding result

For the published Kuleshov parameter interval, the contact-axis vector has a strictly positive second coordinate, with lower bound \(7R\sqrt3/9\). The loop remains in an open semicircle and is therefore contractible; its winding number is zero. See Proposition 4 in the contact-reduced theory document. This result is specific to that one-cycle parameterization.


## 5. Zero-winding proof structure

```mermaid
flowchart TD
    A["Published contact trajectories A(theta), B(theta)"] --> B["D = B - A"]
    B --> C["u = sin²(theta/2), 0 ≤ u ≤ 3/4"]
    C --> D["D_y = R√3/9 · f(u)"]
    D --> E["f(u) = 7 + 2/(1-u) - 8u"]
    E --> F["Minimum f = 7 at u = 1/2"]
    F --> G["D_y ≥ 7R√3/9 > 0"]
    G --> H["Axis remains in open upper semicircle"]
    H --> I["Closed loop is contractible"]
    I --> J["Winding number W = 0"]
```

## 6. Evidence and maturity legend

- **Proved for the model:** written derivation with explicit assumptions.
- **Implemented and tested:** code path has automated numerical tests.
- **Known prior result:** reproduced from published literature.
- **Candidate descriptor:** mathematically defined; the published one-cycle branch is classified, while broader physical reachability remains open.
- **Not established:** no claim should be made.

## 7. Scope warning

The synthetic winding-number example demonstrates the API. The published Kuleshov horizontal-plane contact-axis branch is separately computed and proved to have zero winding for every closed path within its image because its second component remains strictly positive. The repository does not yet solve force-driven oloid dynamics, nor establish a new cryptographic primitive.


## 8. Force-to-motion mechanics layer

```mermaid
flowchart TD
    A["Mass m and body inertia I_b"] --> C["World inertia I_w = R I_b Rᵀ"]
    B["Applied and contact forces"] --> D["Net force and torque about COM"]
    C --> E["Euler angular-momentum balance"]
    D --> E
    D --> F["Newton translation: m a = F"]
    E --> G["Angular acceleration"]
    F --> H["Rigid-body acceleration"]
    G --> H
    H --> I["Pose integrator"]
    J["Gap + unilateral normal + friction + sticking constraints"] --> K["Contact solver"]
    K --> B
    I --> J
```

The implemented Newton–Euler module evaluates the acceleration stage when the external wrench is already known. The contact solver and pose integrator shown here are future components, not current capabilities.


## 9. Reduced one-coordinate mechanics

```mermaid
flowchart TD
    A["Two uniform thin disks"] --> B["Parallel-axis inertia I_b"]
    C["Published two-contact no-slip kinematics"] --> D["Angular speed per theta_dot"]
    C --> E["COM velocity from no-slip at A"]
    B --> F["Rigid-body kinetic energy"]
    D --> F
    E --> F
    F --> G["Generalized inertia A(theta)"]
    H["COM height h(theta)"] --> I["Potential V(theta)"]
    G --> J["Euler–Lagrange equation"]
    I --> J
    J --> K["theta_ddot"]
    K --> L["Fixed-step RK4; energy drift decreases under refinement"]
```

This reduced model has separate thin-lamina and homogeneous-solid variants. Its signed chi chart now continues the same segment-contact support face through the former square-root endpoints; this does not introduce a point-contact mode or solve complementarity. See Section 14 of the reduced Lagrangian derivation for the signed-sheet equations.


## 10. Two distinct oloid mass models

```mermaid
flowchart TD
    A["Published oloid two-contact kinematics"] --> C["Generalized kinetic energy"]
    B["Thin lamina assembly inertia"] --> C
    D["Huisman 2026 exact solid convex-hull inertia"] --> C
    C --> E["A(theta), A-prime(theta)"]
    F["Published COM height and gravity"] --> G["Euler-Lagrange equation"]
    E --> G
    G --> H["Reduced theta acceleration"]
    H --> I["RK4 trajectory and energy diagnostic"]
    J["Independent contact-force feasibility"] -. "not yet closed" .-> H
```

The two inertia models are separate idealizations and must never be conflated. The homogeneous-solid tensor is attributed to Huisman (2026); SABNAM's implementation is a reproduction and coordinate mapping of that published result.


## 11. Reconstructed 3D trajectory

```mermaid
flowchart TD
    A["Reduced theta and theta-dot dynamics"] --> B["Body angular velocity from contact axis"]
    B --> C["Quaternion orientation integration"]
    B --> D["COM velocity from no-slip at contact A"]
    D --> E["COM position integration"]
    C --> F["Support plane and two contact points"]
    E --> F
    F --> G["No-slip and plane-height regression"]
    A --> H["Instantaneous reaction and Coulomb diagnostic"]
    H --> I["Normal loads and minimum friction demand"]
    G --> J["Fixed two-contact branch only"]
    I --> J
```


## 11. Evidence and release gates

\`\`\`mermaid
flowchart TD
    A["Published oloid geometry"] --> B["Analytic contact reproduction"]
    B --> C["Two-contact 3D pose checks"]
    C --> D["Reduced-branch dynamics"]
    D --> E["Independent computational benchmarks"]
    E --> F["Independent mathematical and numerical review"]
    F --> G["Research consolidation and reproducible release"]
    D -. "current implementation boundary" .-> X["Open boundary: general rigid hybrid solver"]
    E -. "benchmarking incomplete" .-> Y["General multi-contact oracle / stiff references"]
\`\`\`

The graph is a research dependency map, not a claim that later stages are already implemented. See research/VALIDATION_AND_MILESTONE_GATES.md and research/COMPUTATIONAL_ONLY_SCOPE.md for the active computational evidence gates. Physical specimen validation is explicitly out of scope.


## 12. Signed two-contact continuation

\`\`\`mermaid
flowchart TD
    A["chi chart: sin(theta/2) = sqrt(3)/2 sin(chi)"] --> B["theta reaches +/- 2pi/3"]
    B --> C["signed support component q3 = sqrt(3) cos(chi)"]
    C --> D["Contact B z-coordinate changes sign continuously"]
    D --> E["Same exposed segment AB, length sqrt(3) R"]
    E --> F["omega parallel to AB; v = -omega x A"]
    F --> G["Extended reduced Lagrangian"]
    G --> H["Quaternion and COM pose reconstruction"]
    H --> I["Two gaps and two no-slip residuals"]
    I --> J["Kinematic/reduced-dynamics continuation checked"]
    J --> L["Signed contact-axis turning density"]
    L --> M["Full 2pi chart cycle: winding W = 0"]
    J --> K["Unilateral reaction/impact/stick-slip solver still open"]
\`\`\`

The two signed sheets are a continuation of one two-segment support mode. They are not two different contact modes. A point-contact transition, impact reset, and global contact complementarity remain separate open mechanics problems.
