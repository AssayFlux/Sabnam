import math
import pytest

from sabnam.dynamics import (
    integrate_oloid_extended_reduced,
    oloid_endpoint_regularized_metric,
    oloid_endpoint_regularized_rhs,
    oloid_extended_angular_velocity_body,
    oloid_extended_contact_frame,
)


@pytest.mark.parametrize("chi", [-2.2, -math.pi/2, -1.2, 0.0, 1.2, math.pi/2, 2.2])
def test_signed_contact_frame_is_a_valid_two_point_support_face(chi):
    frame = oloid_extended_contact_frame(chi, radius=0.7)
    q = frame.body_support_normal
    assert sum(x*x for x in q) == pytest.approx(1.0, abs=2e-13)
    assert math.dist(frame.body_contact_a, frame.body_contact_b) == pytest.approx(
        math.sqrt(3.0)*0.7, abs=2e-12
    )
    a, b = frame.body_contact_a, frame.body_contact_b
    rho1 = math.hypot(q[0], q[1])
    rho2 = math.hypot(q[1], q[2])
    minimum = min(-0.5*q[1]-rho1, 0.5*q[1]-rho2)
    assert sum(q[i]*a[i] for i in range(3)) == pytest.approx(minimum*0.7, abs=2e-12)
    assert sum(q[i]*b[i] for i in range(3)) == pytest.approx(minimum*0.7, abs=2e-12)


@pytest.mark.parametrize("boundary", [-math.pi/2, math.pi/2])
def test_signed_contact_frame_and_angular_velocity_are_continuous_at_boundary(boundary):
    epsilon = 1e-7
    left = oloid_extended_contact_frame(boundary-epsilon)
    right = oloid_extended_contact_frame(boundary+epsilon)
    assert math.dist(left.body_contact_a, right.body_contact_a) < 2e-7
    assert math.dist(left.body_contact_b, right.body_contact_b) < 1e-6
    assert math.dist(left.body_support_normal, right.body_support_normal) < 1e-6
    assert math.dist(left.body_contact_axis, right.body_contact_axis) < 1e-6
    omega_left = oloid_extended_angular_velocity_body(boundary-epsilon, 0.3)
    omega_right = oloid_extended_angular_velocity_body(boundary+epsilon, 0.3)
    assert math.dist(omega_left, omega_right) < 1e-6


@pytest.mark.parametrize("mass_model", ["solid", "thin_lamina"])
def test_extended_metric_and_rhs_are_finite_and_symmetric(mass_model):
    for chi in (-2.2, -math.pi/2, -1.2, 0.0, 1.2, math.pi/2, 2.2):
        metric = oloid_endpoint_regularized_metric(chi, 1.0, 0.8, mass_model)
        chi_rate, speed_rate = oloid_endpoint_regularized_rhs(
            chi, 0.2, 1.0, 0.8, gravity=0.0, mass_model=mass_model
        )
        assert math.isfinite(metric) and metric > 0.0
        assert math.isfinite(chi_rate)
        assert speed_rate == pytest.approx(0.0, abs=1e-14)
        assert metric == pytest.approx(
            oloid_endpoint_regularized_metric(chi+2*math.pi,1.0,0.8,mass_model),
            rel=2e-12,
        )


@pytest.mark.parametrize("mass_model", ["solid", "thin_lamina"])
def test_extended_reduced_integrator_crosses_endpoint_with_energy_conservation(mass_model):
    trajectory = integrate_oloid_extended_reduced(
        chi0=math.pi/2-0.1, arc_speed0=0.2, total_mass=1.0, radius=0.8,
        duration=1.2, steps=600, gravity=0.0, mass_model=mass_model,
    )
    assert max(trajectory.chi) > math.pi/2
    assert max(trajectory.theta) <= 2*math.pi/3 + 2e-14
    assert min(trajectory.theta) >= -2*math.pi/3 - 2e-14
    assert max(abs(value-trajectory.energy[0]) for value in trajectory.energy) < 2e-9
    assert all(math.isfinite(value) for value in trajectory.theta_rate)


def test_extended_reduced_energy_error_decreases_under_step_refinement():
    def run(steps):
        return integrate_oloid_extended_reduced(
            0.7,0.2,1.0,0.8,0.8,steps,gravity=9.81,mass_model="solid"
        )
    coarse, fine = run(50), run(100)
    error_coarse = max(abs(x-coarse.energy[0]) for x in coarse.energy)
    error_fine = max(abs(x-fine.energy[0]) for x in fine.energy)
    assert error_fine < error_coarse


@pytest.mark.parametrize("mass_model", ["solid", "thin_lamina"])
def test_extended_pose_integrator_records_loss_of_unilateral_feasibility(mass_model):
    from sabnam.dynamics import integrate_oloid_extended_pose
    trajectory = integrate_oloid_extended_pose(
        chi0=math.pi/2-0.1, arc_speed0=0.2, total_mass=1.0, radius=0.8,
        duration=1.2, steps=600, gravity=0.0, mass_model=mass_model,
    )
    assert max(trajectory.chi) > math.pi/2
    assert max(abs(gap) for pair in trajectory.contact_gaps for gap in pair) < 2e-8
    assert max(
        math.sqrt(sum(component*component for component in residual))
        for pair in trajectory.contact_velocity_residuals
        for residual in pair
    ) < 2e-8
    assert max(abs(value-trajectory.energy[0]) for value in trajectory.energy) < 2e-9
    assert len(trajectory.normal_reactions) == len(trajectory.time)
    assert len(trajectory.minimum_friction_coefficient) == len(trajectory.time)
    # The kinematic no-slip branch is integrable, but this zero-gravity,
    # nonzero-speed state requires a tensile normal reaction at one contact.
    # The diagnostic must expose that loss of unilateral feasibility.
    assert min(min(pair) for pair in trajectory.normal_reactions) < 0.0
    assert any(math.isinf(value) for value in trajectory.minimum_friction_coefficient)
    for quat in trajectory.orientation_body_to_world:
        assert sum(value*value for value in quat) == pytest.approx(1.0, abs=2e-14)


def test_extended_pose_endpoint_convergence_under_rk4_refinement():
    from sabnam.dynamics import integrate_oloid_extended_pose
    def run(steps):
        return integrate_oloid_extended_pose(
            math.pi/2-0.1,0.2,1.0,0.8,1.2,steps,
            gravity=0.5,mass_model="solid"
        )
    coarse, medium, fine = run(80), run(160), run(320)
    assert min(min(pair) for pair in fine.normal_reactions) > 0.0
    assert all(math.isfinite(value) for value in fine.minimum_friction_coefficient)
    def distance(a,b):
        pa,pb=a.position_world[-1],b.position_world[-1]
        pos=math.sqrt(sum((pa[i]-pb[i])**2 for i in range(3)))
        qa,qb=a.orientation_body_to_world[-1],b.orientation_body_to_world[-1]
        direct=math.sqrt(sum((qa[i]-qb[i])**2 for i in range(4)))
        flipped=math.sqrt(sum((qa[i]+qb[i])**2 for i in range(4)))
        return math.hypot(pos,min(direct,flipped))
    assert distance(medium,fine) < distance(coarse,medium)


@pytest.mark.parametrize("mass_model", ["solid", "thin_lamina"])
def test_extended_metric_derivative_matches_finite_difference(mass_model):
    from sabnam.dynamics import oloid_endpoint_regularized_metric_derivative
    for chi in (-2.1,-1.2,-0.3,0.4,1.2,2.1):
        h=1e-6
        numeric=(
            oloid_endpoint_regularized_metric(chi+h,1.2,0.7,mass_model)
            -oloid_endpoint_regularized_metric(chi-h,1.2,0.7,mass_model)
        )/(2*h)
        analytic=oloid_endpoint_regularized_metric_derivative(
            chi,1.2,0.7,mass_model
        )
        assert analytic == pytest.approx(numeric,rel=2e-7,abs=2e-8)
    for boundary in (-math.pi/2,math.pi/2):
        assert oloid_endpoint_regularized_metric_derivative(
            boundary,1.2,0.7,mass_model
        ) == pytest.approx(0.0,abs=1e-12)


@pytest.mark.parametrize("mass_model", ["solid", "thin_lamina"])
@pytest.mark.parametrize("chi", [0.2,1.35,math.pi/2,1.75,-math.pi/2])
def test_extended_two_contact_reaction_wrench_closes(mass_model,chi):
    from sabnam.dynamics import oloid_extended_two_contact_reactions
    from sabnam.geometry import cross
    result=oloid_extended_two_contact_reactions(
        chi,0.025,1.0,0.7,gravity=9.81,mass_model=mass_model
    )
    assert abs(result.wrench_compatibility_residual) < 2e-7
    for i in range(3):
        assert result.force_a_body[i]+result.force_b_body[i] == pytest.approx(
            result.required_force_body[i],abs=2e-8
        )
    frame=oloid_extended_contact_frame(chi,0.7)
    torque=tuple(
        cross(frame.body_contact_a,result.force_a_body)[i]
        +cross(frame.body_contact_b,result.force_b_body)[i]
        for i in range(3)
    )
    assert torque == pytest.approx(result.required_torque_body,abs=2e-7)
    if result.normal_a>0.0 and result.normal_b>0.0:
        assert math.isfinite(result.minimum_friction_coefficient)
        assert result.minimum_friction_coefficient >= 0.0
    else:
        assert math.isinf(result.minimum_friction_coefficient)


@pytest.mark.parametrize("chi", [0.4, math.pi/2, 1.8])
@pytest.mark.parametrize("mass_model", ["solid", "thin_lamina"])
def test_extended_metric_scales_with_square_root_of_total_mass(chi,mass_model):
    from sabnam.dynamics import oloid_endpoint_regularized_metric_derivative
    g1=oloid_endpoint_regularized_metric(chi,1.0,0.7,mass_model)
    g4=oloid_endpoint_regularized_metric(chi,4.0,0.7,mass_model)
    gp1=oloid_endpoint_regularized_metric_derivative(chi,1.0,0.7,mass_model)
    gp4=oloid_endpoint_regularized_metric_derivative(chi,4.0,0.7,mass_model)
    assert g4 == pytest.approx(2.0*g1,rel=2e-13)
    assert gp4 == pytest.approx(2.0*gp1,rel=2e-13,abs=1e-14)


@pytest.mark.parametrize("mass_model", ["solid", "thin_lamina"])
@pytest.mark.parametrize("chi", [0.2, math.pi/2, 1.75])
def test_extended_reaction_self_stress_minimum_beats_independent_grid(mass_model,chi):
    from sabnam.dynamics import oloid_extended_two_contact_reactions
    from sabnam.geometry import dot
    result=oloid_extended_two_contact_reactions(
        chi,0.025,1.0,0.7,gravity=9.81,mass_model=mass_model
    )
    assert result.normal_a > 0.0 and result.normal_b > 0.0
    axis=oloid_extended_contact_frame(chi,0.7).body_contact_axis
    lam=result.self_stress_parameter
    fa0=tuple(result.friction_a_body[i]-lam*axis[i] for i in range(3))
    fb0=tuple(result.friction_b_body[i]+lam*axis[i] for i in range(3))
    parallel_b=dot(fb0,axis)
    low,high=min(0.0,parallel_b),max(0.0,parallel_b)
    grid=[]
    for index in range(1001):
        candidate=low+(high-low)*index/1000
        fa=tuple(fa0[i]+candidate*axis[i] for i in range(3))
        fb=tuple(fb0[i]-candidate*axis[i] for i in range(3))
        ratio_a=math.sqrt(dot(fa,fa))/result.normal_a
        ratio_b=math.sqrt(dot(fb,fb))/result.normal_b
        grid.append(max(ratio_a,ratio_b))
    assert result.minimum_friction_coefficient <= min(grid)+2e-8


def test_extended_apis_are_exported_from_package_root():
    from sabnam import (
        integrate_oloid_extended_pose,
        integrate_oloid_extended_reduced,
        oloid_extended_contact_frame,
        oloid_extended_two_contact_reactions,
        oloid_endpoint_regularized_metric_derivative,
        oloid_extended_contact_axis_turning_density,
        oloid_extended_unilateral_speed_interval,
    )
    assert callable(integrate_oloid_extended_pose)
    assert callable(integrate_oloid_extended_reduced)
    assert callable(oloid_extended_contact_frame)
    assert callable(oloid_extended_two_contact_reactions)
    assert callable(oloid_endpoint_regularized_metric_derivative)
    assert callable(oloid_extended_contact_axis_turning_density)
    assert callable(oloid_extended_unilateral_speed_interval)


def test_extended_contact_axis_turning_density_matches_geometric_derivative():
    from sabnam.dynamics import oloid_extended_contact_axis_turning_density
    from sabnam.geometry import cross, dot
    for chi in (-2.1,-1.4,-0.2,0.4,1.3,math.pi/2,2.1):
        h=1e-6
        frame=oloid_extended_contact_frame(chi)
        plus=oloid_extended_contact_frame(chi+h).body_contact_axis
        minus=oloid_extended_contact_frame(chi-h).body_contact_axis
        derivative=tuple((plus[i]-minus[i])/(2*h) for i in range(3))
        numeric=dot(
            frame.body_support_normal,
            cross(frame.body_contact_axis,derivative),
        )
        analytic=oloid_extended_contact_axis_turning_density(chi)
        assert analytic == pytest.approx(numeric,rel=2e-7,abs=2e-8)


def test_full_signed_contact_axis_cycle_has_zero_net_turning():
    from sabnam.dynamics import oloid_extended_contact_axis_turning_density
    steps=20000
    width=2*math.pi/steps
    values=[oloid_extended_contact_axis_turning_density(
        index*width
    ) for index in range(steps+1)]
    integral=width*(
        0.5*values[0]+sum(values[1:-1])+0.5*values[-1]
    )
    assert integral == pytest.approx(0.0,abs=2e-8)


@pytest.mark.parametrize("mass_model", ["solid", "thin_lamina"])
@pytest.mark.parametrize("chi", [0.2,1.35,math.pi/2,1.75])
def test_unilateral_normal_loads_are_affine_in_gravity_and_speed_squared(mass_model,chi):
    from sabnam.dynamics import (
        oloid_extended_two_contact_reactions,
        oloid_extended_unilateral_speed_interval,
    )
    gravity=0.7
    interval=oloid_extended_unilateral_speed_interval(
        chi,1.0,0.8,gravity,mass_model
    )
    assert len(interval.normal_per_gravity)==2
    assert len(interval.normal_per_speed_squared)==2
    for speed in (0.0,0.1,0.25,0.5):
        result=oloid_extended_two_contact_reactions(
            chi,speed,1.0,0.8,gravity,mass_model
        )
        predicted=tuple(
            gravity*interval.normal_per_gravity[i]
            +speed*speed*interval.normal_per_speed_squared[i]
            for i in range(2)
        )
        assert predicted == pytest.approx(
            (result.normal_a,result.normal_b),rel=3e-8,abs=3e-9
        )


@pytest.mark.parametrize("mass_model", ["solid", "thin_lamina"])
def test_unilateral_speed_interval_detects_contact_loss_threshold(mass_model):
    from sabnam.dynamics import (
        oloid_extended_two_contact_reactions,
        oloid_extended_unilateral_speed_interval,
    )
    interval=oloid_extended_unilateral_speed_interval(
        math.pi/2,1.0,0.8,gravity=0.5,mass_model=mass_model
    )
    assert interval.feasible
    assert interval.minimum_speed == pytest.approx(0.0,abs=1e-12)
    assert math.isfinite(interval.maximum_speed)
    assert interval.maximum_speed > 0.0
    inside=0.5*interval.maximum_speed
    outside=1.5*interval.maximum_speed
    reaction_inside=oloid_extended_two_contact_reactions(
        math.pi/2,inside,1.0,0.8,gravity=0.5,mass_model=mass_model
    )
    reaction_outside=oloid_extended_two_contact_reactions(
        math.pi/2,outside,1.0,0.8,gravity=0.5,mass_model=mass_model
    )
    assert min(reaction_inside.normal_a,reaction_inside.normal_b) >= 0.0
    assert min(reaction_outside.normal_a,reaction_outside.normal_b) < 0.0
