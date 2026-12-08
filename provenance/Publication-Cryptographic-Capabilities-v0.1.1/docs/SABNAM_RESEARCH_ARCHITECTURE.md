# SABNAM — Research Architecture and Model-Dependency Diagrams

These diagrams are conceptual dependency maps, not physical simulations. The canonical equations and assumptions are in [SABNAM_COMPLETE_MATHEMATICAL_REFERENCE.md](../research/SABNAM_COMPLETE_MATHEMATICAL_REFERENCE.md).

## 1. Geometry, kinematics and internal state

```mermaid
flowchart TD
    A["Oloid convex body B = conv(C1 union C2)"] --> B["Pose T=(R,p) in SE(3)"]
    B --> C["Support direction q=R^T n"]
    C --> D["Support gap g=n·p+h_B-(q)"]
    D --> E{"Exposed support face"}
    E -->|"Point"| F["Point no-slip: v_s + omega_s × x = 0"]
    E -->|"Segment"| G["Segment compatibility: omega_s × d = 0"]
    G --> H["omega_s = nu d_hat"]
    H --> I["v_s = -omega_s × x0"]
    F --> J["Admissible spatial twist"]
    I --> J
    J --> K["Orientation path R(t)"]
    K --> L["SU(2) lift U(t)"]
    L --> M["X(t)=U(t)X0 U(t)†"]
    G --> N["Closed persistent segment-axis loop"]
    N --> O["Degree / winding W in Z"]
```

## 2. Dynamics are separate model choices

```mermaid
flowchart TD
    A["Declared geometry and pose"] --> B["Kinematic constraints"]
    B --> C["Supplied angular path"]
    B --> D["Reduced one-coordinate model"]
    E["Mass distribution + external wrench"] --> F["Newton-Euler acceleration"]
    G["Finite sites + penalty law + regularization"] --> H["Compliant-contact ODE"]
    I["Finite contacts + restitution + frictionless normals"] --> J["Instantaneous impact LCP"]
    D --> K["Reduced trajectory"]
    H --> L["Compliant trajectory"]
    J --> M["Post-impact state"]
    F --> N["Acceleration only; wrench supplied"]
```

The four branches are not interchangeable. The reduced Lagrangian, Newton–Euler supplied-wrench evaluator, compliant penalty ODE and frictionless impact LCP each have their own assumptions and outputs.

## 3. Evidence flow

```mermaid
flowchart LR
    A["Definitions and assumptions"] --> B["Derivation and proof"]
    B --> C["Implementation"]
    C --> D["Unit/property tests"]
    D --> E["Independent numerical oracle"]
    E --> F["Reproducible benchmark"]
    F --> G["External specialist review"]
    G --> H["Evidence-backed manuscript / release"]
```

A later node does not follow automatically from an earlier one. A test is not a proof; an internal oracle is not external review; a passing build is not a novelty certificate.

## 4. Reversibility and memory boundary

```mermaid
flowchart LR
    A["Prescribed orientation path"] --> B["Endpoint relative lift Q"]
    B --> C["X1 = Q X0 Q†"]
    C --> D["Inverse: X0 = Q† X1 Q"]
    A --> E["Intermediate contact-axis path"]
    E --> F["Winding descriptor only if closed segment loop"]
    C --> G["Endpoint-only matrix transport"]
    G --> H["Does not encode detailed contact history"]
```


## 5. Mechanics-derived translational holonomy and finite path family

```mermaid
flowchart TD
    A["Smooth point-contact chart R=Rz(c)Ry(b)Rx(a)"] --> B["No-slip: p_dot = -omega_s × Rb(Rᵀn)"]
    B --> C["Horizontal translational one-form A"]
    C --> D["Curvature F=dA; F_ac=(-cos c,-sin c)"]
    C --> E["Coordinate-edge path controls"]
    E --> F["Exact rational trig values + symbolic 2 atan(t) terms"]
    F --> G["Endpoint: orientation quaternion + translation + contact height"]
    G --> H["Bounded formal-preimage enumeration"]
    H --> I["Attack baseline; fixed-point integer equality"]
    I --> J["168-byte endpoint; collision and reconstruction attacks"]
```

The finite path implementation is local to the certified smooth point-contact chart. It does not cover segment-contact mode transitions. The six-control mixed-axis attack census currently yields 6, 22 and 46 distinct endpoints from 6, 36 and 216 words at lengths 1, 2 and 3; maximum multiplicity is 12. These are small negative-control measurements, not hardness evidence. The exact symbolic arctangent expression remains noncanonical. A separate bounded endpoint function uses a fixed 12-term rational polynomial and 128-bit quantization, with exact seven-integer equality and a 168-byte fixed-width encoding. Quantization collisions and reconstruction attacks remain open.

## 6. Research boundary

- The matrix transport is standard SU(2) conjugation.
- The contact-axis winding is standard circle-map degree.
- The published one-cycle branch has a branch-specific zero-winding result.
- No unique extra SU(2) connection is selected by current assumptions.
- No cryptographic hardness or post-quantum security follows from these constructions.
- Physical specimen validation is explicitly out of scope.
