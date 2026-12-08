import pytest

from sabnam.compliant_contact import RigidBodyState
from sabnam.rigid_impact import ImpactContact, resolve_frictionless_simultaneous_impact

I3 = ((1.,0.,0.), (0.,1.,0.), (0.,0.,1.))
Q = (1.,0.,0.,0.)


def test_single_central_impact_obeys_newton_restitution():
    initial = RigidBodyState((0,0,0), Q, (0,0,-2), (0,0,0))
    result = resolve_frictionless_simultaneous_impact(
        initial, mass=2, inertia_body=I3,
        contacts=[ImpactContact((0,0,0), (0,0,1))], restitution=0.5,
    )
    assert result.normal_impulses == pytest.approx((6.0,))
    assert result.state_after.linear_velocity == pytest.approx((0,0,1))
    assert result.postimpact_normal_speeds == pytest.approx((1.0,))
    assert result.kinetic_energy_after == pytest.approx(1.0)
    assert result.kinetic_energy_after <= result.kinetic_energy_before


def test_simultaneous_orthogonal_impacts_satisfy_complementarity():
    initial = RigidBodyState((0,0,0), Q, (-1,-2,0), (0,0,0))
    result = resolve_frictionless_simultaneous_impact(
        initial, mass=1, inertia_body=I3,
        contacts=[ImpactContact((0,0,0), (1,0,0)),
                  ImpactContact((0,0,0), (0,1,0))],
        restitution=0,
    )
    assert result.normal_impulses == pytest.approx((1,2))
    assert result.postimpact_normal_speeds == pytest.approx((0,0), abs=1e-12)
    assert result.state_after.linear_velocity == pytest.approx((0,0,0))
    assert result.kinetic_energy_after == pytest.approx(0)


def test_redundant_contact_selection_is_deterministic_and_feasible():
    initial = RigidBodyState((0,0,0), Q, (0,0,-1), (0,0,0))
    contacts = [ImpactContact((0,0,0), (0,0,1)),
                ImpactContact((0,0,0), (0,0,2))]
    result = resolve_frictionless_simultaneous_impact(
        initial, mass=1, inertia_body=I3, contacts=contacts, restitution=0,
    )
    assert result.normal_impulses == pytest.approx((1,0))
    assert result.postimpact_normal_speeds == pytest.approx((0,0), abs=1e-12)
    assert result.active_contacts == (0,)


def test_impact_rejects_invalid_restitution_and_contact_set():
    initial = RigidBodyState((0,0,0), Q, (0,0,-1), (0,0,0))
    with pytest.raises(ValueError):
        resolve_frictionless_simultaneous_impact(
            initial, mass=1, inertia_body=I3,
            contacts=[ImpactContact((0,0,0), (0,0,1))], restitution=1.1,
        )
    with pytest.raises(ValueError):
        resolve_frictionless_simultaneous_impact(
            initial, mass=1, inertia_body=I3, contacts=[],
        )

def test_off_centre_impact_updates_rotation_consistently():
    initial = RigidBodyState((0,0,0), Q, (0,-1,0), (0,0,0))
    result = resolve_frictionless_simultaneous_impact(
        initial, mass=1, inertia_body=I3,
        contacts=[ImpactContact((1,0,0), (0,1,0))], restitution=0,
    )
    assert result.normal_impulses == pytest.approx((0.5,))
    assert result.state_after.linear_velocity == pytest.approx((0,-0.5,0))
    assert result.state_after.angular_velocity_body == pytest.approx((0,0,0.5))
    assert result.postimpact_normal_speeds == pytest.approx((0,), abs=1e-12)
    assert result.kinetic_energy_after == pytest.approx(0.25)


def test_impact_solver_is_scale_consistent_for_small_mass():
    initial = RigidBodyState((0, 0, 0), Q, (0, 0, -2), (0, 0, 0))
    result = resolve_frictionless_simultaneous_impact(
        initial, mass=1e-12, inertia_body=I3,
        contacts=[ImpactContact((0, 0, 0), (0, 0, 1))], restitution=0.5,
    )
    assert result.normal_impulses == pytest.approx((3.0e-12,), rel=1e-10)
    assert result.state_after.linear_velocity[2] == pytest.approx(1.0)
    assert result.postimpact_normal_speeds == pytest.approx((1.0,))


def test_single_contact_matches_randomized_effective_mass_oracle():
    import math
    import random

    rng = random.Random(20261205)
    restitution = 0.37
    for _ in range(40):
        mass = 0.2 + 4.0 * rng.random()
        diagonal = tuple(0.3 + 2.0 * rng.random() for _ in range(3))
        inertia = ((diagonal[0], 0.0, 0.0),
                   (0.0, diagonal[1], 0.0),
                   (0.0, 0.0, diagonal[2]))
        point = tuple(2.0 * rng.random() - 1.0 for _ in range(3))
        raw = tuple(2.0 * rng.random() - 1.0 for _ in range(3))
        length = math.sqrt(sum(x*x for x in raw))
        normal = tuple(x/length for x in raw)
        omega = tuple(2.0 * rng.random() - 1.0 for _ in range(3))
        angular_velocity_at_contact = (
            omega[1]*point[2] - omega[2]*point[1],
            omega[2]*point[0] - omega[0]*point[2],
            omega[0]*point[1] - omega[1]*point[0],
        )
        angular_row = (
            point[1]*normal[2] - point[2]*normal[1],
            point[2]*normal[0] - point[0]*normal[2],
            point[0]*normal[1] - point[1]*normal[0],
        )
        # Construct a translational velocity with exactly -0.25 normal speed.
        velocity = tuple(
            -0.25*normal[i] - angular_velocity_at_contact[i]
            for i in range(3)
        )
        inverse_effective_mass = 1.0/mass + sum(
            angular_row[i]**2/diagonal[i] for i in range(3)
        )
        expected = (1.0 + restitution)*0.25/inverse_effective_mass
        state = RigidBodyState((0, 0, 0), Q, velocity, omega)
        result = resolve_frictionless_simultaneous_impact(
            state, mass=mass, inertia_body=inertia,
            contacts=[ImpactContact(point, normal)], restitution=restitution,
        )
        assert result.normal_impulses[0] == pytest.approx(expected, rel=2e-10, abs=2e-12)
        assert result.postimpact_normal_speeds[0] == pytest.approx(0.25*restitution, abs=2e-10)
        assert result.normal_impulses[0] >= 0.0
        assert result.kinetic_energy_after <= result.kinetic_energy_before + 1e-9


def test_impact_is_covariant_under_mass_inertia_scaling():
    state = RigidBodyState((0, 0, 0), Q, (0, -1, 0), (0, 0, 0))
    contacts = [ImpactContact((1, 0, 0), (0, 1, 0))]
    base = resolve_frictionless_simultaneous_impact(
        state, mass=1.0, inertia_body=I3, contacts=contacts, restitution=0.2,
    )
    for factor in (1e-9, 1e-6, 1.0, 1e6, 1e9):
        inertia = tuple(tuple(factor*x for x in row) for row in I3)
        scaled = resolve_frictionless_simultaneous_impact(
            state, mass=factor, inertia_body=inertia,
            contacts=contacts, restitution=0.2,
        )
        assert tuple(x/factor for x in scaled.normal_impulses) == pytest.approx(
            base.normal_impulses, rel=2e-9, abs=2e-12,
        )
        assert scaled.state_after.linear_velocity == pytest.approx(base.state_after.linear_velocity, abs=2e-9)
        assert scaled.state_after.angular_velocity_body == pytest.approx(
            base.state_after.angular_velocity_body, abs=2e-9,
        )


def test_impact_solver_preserves_relative_tolerance_at_tiny_speeds():
    initial = RigidBodyState((0, 0, 0), Q, (0, 0, -1e-12), (0, 0, 0))
    result = resolve_frictionless_simultaneous_impact(
        initial, mass=1e-6, inertia_body=I3,
        contacts=[ImpactContact((0, 0, 0), (0, 0, 1))],
        restitution=0.5,
    )
    assert result.normal_impulses == pytest.approx((1.5e-18,), rel=1e-10)
    assert result.state_after.linear_velocity[2] == pytest.approx(5e-13, rel=1e-10)
    assert result.kinetic_energy_after <= result.kinetic_energy_before


def test_impact_energy_guard_is_relative_at_tiny_energy(monkeypatch):
    import sabnam.rigid_impact as impact

    values = iter((1e-24, 2e-24))
    monkeypatch.setattr(impact, "_energy", lambda *args: next(values))
    initial = RigidBodyState((0, 0, 0), Q, (0, 0, -1e-12), (0, 0, 0))
    with pytest.raises(RuntimeError, match="non-increase of kinetic energy"):
        resolve_frictionless_simultaneous_impact(
            initial, mass=1e-6, inertia_body=I3,
            contacts=[ImpactContact((0, 0, 0), (0, 0, 1))],
            restitution=0.5,
        )


def test_randomized_orthogonal_multi_contact_impact_matches_closed_form_oracle():
    import random

    rng = random.Random(20261206)
    normals = ((1., 0., 0.), (0., 1., 0.), (0., 0., 1.))
    for _ in range(40):
        mass = 0.1 + 5.0*rng.random()
        restitution = rng.random()
        velocity = tuple((2.0*rng.random()-1.0) for _ in range(3))
        # Include only approaching axes; all contacts act at the COM, so W is
        # diagonal and the exact multi-contact oracle is componentwise.
        axes = [i for i, value in enumerate(velocity) if value < -1e-8]
        if not axes:
            continue
        contacts = [ImpactContact((0, 0, 0), normals[i]) for i in axes]
        result = resolve_frictionless_simultaneous_impact(
            RigidBodyState((0, 0, 0), Q, velocity, (0, 0, 0)),
            mass=mass, inertia_body=I3, contacts=contacts,
            restitution=restitution,
        )
        expected = tuple(-(1.0+restitution)*mass*velocity[i] for i in axes)
        assert result.normal_impulses == pytest.approx(expected, rel=2e-10, abs=1e-14)
        for i, axis in enumerate(axes):
            assert result.postimpact_normal_speeds[i] == pytest.approx(
                -restitution*velocity[axis], rel=2e-10, abs=1e-13,
            )
            assert result.normal_impulses[i] >= 0.0
        assert result.kinetic_energy_after <= result.kinetic_energy_before + (
            1e-9*result.kinetic_energy_before
        )


def test_nearly_redundant_contacts_have_deterministic_feasible_solution():
    import math

    epsilon = 1e-7
    normal_a = (0.0, 0.0, 1.0)
    normal_b = (epsilon, 0.0, math.sqrt(1.0-epsilon*epsilon))
    initial = RigidBodyState((0, 0, 0), Q, (0, 0, -1), (0, 0, 0))
    contacts = [ImpactContact((0, 0, 0), normal_a),
                ImpactContact((0, 0, 0), normal_b)]
    first = resolve_frictionless_simultaneous_impact(
        initial, mass=1, inertia_body=I3, contacts=contacts, restitution=0,
    )
    second = resolve_frictionless_simultaneous_impact(
        initial, mass=1, inertia_body=I3, contacts=contacts, restitution=0,
    )
    assert first.normal_impulses == second.normal_impulses
    assert first.active_contacts == second.active_contacts
    assert all(value >= -1e-10 for value in first.postimpact_normal_speeds)
    assert all(value >= 0.0 for value in first.normal_impulses)


def test_two_contact_nonorthogonal_impact_matches_closed_form_lcp_oracle():
    import math
    import random

    rng = random.Random(20261207)
    for _ in range(50):
        angle = 0.2 + 1.2*rng.random()
        cosine, sine = math.cos(angle), math.sin(angle)
        normals = ((1.0, 0.0, 0.0), (cosine, sine, 0.0))
        mass = 0.1 + 3.0*rng.random()
        approach = 0.1 + 2.0*rng.random()
        restitution = rng.random()
        velocity = tuple(-approach*(normals[0][i]+normals[1][i]) for i in range(3))
        result = resolve_frictionless_simultaneous_impact(
            RigidBodyState((0, 0, 0), Q, velocity, (0, 0, 0)),
            mass=mass, inertia_body=I3,
            contacts=[ImpactContact((0, 0, 0), normals[0]),
                      ImpactContact((0, 0, 0), normals[1])],
            restitution=restitution,
        )
        # For COM contacts W=(1/m)[[1,c],[c,1]] and the chosen
        # symmetric approach vector, the exact solution is lambda_i=m(1+e)s.
        expected_impulse = mass*(1.0+restitution)*approach
        assert result.normal_impulses == pytest.approx(
            (expected_impulse, expected_impulse), rel=2e-9, abs=2e-12,
        )
        assert result.postimpact_normal_speeds == pytest.approx(
            (restitution*approach*(1.0+cosine),)*2, rel=2e-9, abs=2e-12,
        )
        assert result.kinetic_energy_after <= result.kinetic_energy_before*(1+1e-9)


def test_large_separating_speed_does_not_mask_small_approaching_contact():
    initial = RigidBodyState((0, 0, 0), Q, (0, 0, -1e-12), (0, 0, 0))
    # A second contact normal is reversed and therefore separating at speed 1e12.
    contacts = [ImpactContact((0, 0, 0), (0, 0, 1)),
                ImpactContact((0, 0, 0), (0, 0, -1))]
    result = resolve_frictionless_simultaneous_impact(
        initial, mass=1.0, inertia_body=I3, contacts=contacts, restitution=0.5,
    )
    assert result.normal_impulses[0] == pytest.approx(1.5e-12, rel=1e-10)
    assert result.normal_impulses[1] == pytest.approx(0.0, abs=0.0)


def test_randomized_multi_contact_impacts_match_independent_small_lcp_oracle():
    import itertools
    import math
    import random

    def dot3(a, b):
        return sum(x*y for x, y in zip(a, b))

    def cross3(a, b):
        return (a[1]*b[2]-a[2]*b[1],
                a[2]*b[0]-a[0]*b[2],
                a[0]*b[1]-a[1]*b[0])

    def gaussian_solve(matrix, rhs):
        # Separate test-only Gauss-Jordan implementation; no production solver
        # routines or Delassus assembly helpers are used by this oracle.
        n = len(rhs)
        a = [list(map(float, matrix[i])) + [float(rhs[i])] for i in range(n)]
        for col in range(n):
            pivot = max(range(col, n), key=lambda row: abs(a[row][col]))
            if abs(a[pivot][col]) < 1e-12:
                return None
            a[col], a[pivot] = a[pivot], a[col]
            divisor = a[col][col]
            a[col] = [value/divisor for value in a[col]]
            for row in range(n):
                if row == col:
                    continue
                factor = a[row][col]
                a[row] = [x-factor*y for x, y in zip(a[row], a[col])]
        return tuple(a[i][-1] for i in range(n))

    def reference_lcp(matrix, q):
        n = len(q)
        tolerance = 2e-8
        for size in range(n+1):
            for active in itertools.combinations(range(n), size):
                impulses = [0.0]*n
                if active:
                    sub = [[matrix[i][j] for j in active] for i in active]
                    values = gaussian_solve(sub, [-q[i] for i in active])
                    if values is None or any(value < -tolerance for value in values):
                        continue
                    for index, value in zip(active, values):
                        impulses[index] = max(0.0, value)
                residual = [q[i]+sum(matrix[i][j]*impulses[j] for j in range(n))
                            for i in range(n)]
                if (all(value >= -tolerance for value in residual)
                        and all(abs(impulses[i]*residual[i]) <= tolerance
                                for i in range(n))):
                    return tuple(impulses)
        raise AssertionError("independent oracle found no feasible LCP active set")

    rng = random.Random(20261208)
    inertia = ((1.1, 0.0, 0.0), (0.0, 1.4, 0.0), (0.0, 0.0, 1.8))
    inverse_diagonal = (1/1.1, 1/1.4, 1/1.8)
    mass = 1.7
    for _ in range(60):
        points = []
        normals = []
        contacts = []
        for _contact in range(3):
            point = tuple(1.4*rng.random()-0.7 for _ in range(3))
            raw = tuple(2*rng.random()-1 for _ in range(3))
            length = math.sqrt(dot3(raw, raw))
            normal = tuple(value/length for value in raw)
            points.append(point)
            normals.append(normal)
            contacts.append(ImpactContact(point, normal))

        velocity = tuple(2*rng.random()-1 for _ in range(3))
        omega = tuple(2*rng.random()-1 for _ in range(3))
        restitution = 0.15 + 0.7*rng.random()
        rows = []
        pre = []
        for point, normal in zip(points, normals):
            lever_normal = cross3(point, normal)
            rows.append((normal, lever_normal))
            spin_velocity = cross3(omega, point)
            pre.append(dot3(normal, tuple(velocity[i]+spin_velocity[i] for i in range(3))))

        matrix = []
        for i in range(3):
            row = []
            for j in range(3):
                translational = dot3(normals[i], normals[j])/mass
                rotational = sum(rows[i][1][k]*inverse_diagonal[k]*rows[j][1][k]
                                 for k in range(3))
                row.append(translational+rotational)
            matrix.append(row)
        q = tuple((1.0+restitution)*value for value in pre)
        expected = reference_lcp(matrix, q)

        result = resolve_frictionless_simultaneous_impact(
            RigidBodyState((0, 0, 0), Q, velocity, omega),
            mass=mass, inertia_body=inertia, contacts=contacts,
            restitution=restitution, tolerance=1e-10,
        )
        assert result.normal_impulses == pytest.approx(expected, rel=2e-7, abs=2e-8)
        assert all(value >= -2e-8 for value in result.normal_impulses)
        residual = [q[i]+sum(matrix[i][j]*result.normal_impulses[j]
                             for j in range(3)) for i in range(3)]
        assert all(value >= -2e-8 for value in residual)
        assert all(abs(result.normal_impulses[i]*residual[i]) <= 2e-8
                   for i in range(3))
        assert result.kinetic_energy_after <= result.kinetic_energy_before*(1+2e-8)


def test_active_set_linear_solver_classifies_near_rank_deficiency():
    from sabnam.rigid_impact import _solve_linear

    with pytest.raises(ArithmeticError, match="rank-deficient"):
        _solve_linear(((1.0, 1.0), (1.0, 1.0+1e-15)), (1.0, 1.0))


def test_single_contact_impact_relative_scale_and_tolerance_sweep():
    for mass in (1e-6, 1.0, 1e6):
        for speed in (1e-9, 1.0, 1e6):
            for tolerance in (1e-6, 1e-9, 1e-12):
                restitution = 0.37
                initial = RigidBodyState((0, 0, 0), Q, (0, 0, -speed), (0, 0, 0))
                result = resolve_frictionless_simultaneous_impact(
                    initial, mass=mass, inertia_body=I3,
                    contacts=[ImpactContact((0, 0, 0), (0, 0, 1))],
                    restitution=restitution, tolerance=tolerance,
                )
                expected = mass * (1.0 + restitution) * speed
                assert result.normal_impulses[0] == pytest.approx(expected, rel=2e-12)
                assert result.postimpact_normal_speeds[0] == pytest.approx(
                    restitution * speed, rel=2e-12, abs=1e-30,
                )


def test_nearly_parallel_symmetric_contacts_exercise_active_set_conditioning():
    import math

    initial_speed = 1.0
    mass = 1.0
    restitution = 0.0
    for angle in (1e-3, 1e-4):
        half = angle / 2.0
        normals = (
            (math.sin(half), 0.0, math.cos(half)),
            (-math.sin(half), 0.0, math.cos(half)),
        )
        initial = RigidBodyState(
            (0, 0, 0), Q, (0, 0, -initial_speed), (0, 0, 0)
        )
        result = resolve_frictionless_simultaneous_impact(
            initial, mass=mass, inertia_body=I3,
            contacts=[
                ImpactContact((0, 0, 0), normals[0]),
                ImpactContact((0, 0, 0), normals[1]),
            ],
            restitution=restitution, tolerance=1e-12,
        )
        expected_each = (
            (1.0 + restitution) * math.cos(half)
            / (1.0 + math.cos(angle))
        )
        assert result.active_contacts == (0, 1)
        assert result.normal_impulses == pytest.approx(
            (expected_each, expected_each), rel=2e-7, abs=2e-9,
        )
        assert min(result.postimpact_normal_speeds) >= -1e-10
        assert result.kinetic_energy_after <= result.kinetic_energy_before + 1e-10
