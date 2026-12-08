import math
import pytest

from sabnam.dynamics import (
    oloid_reduced_acceleration, oloid_reduced_mass_coefficient,
    oloid_reduced_mass_derivative, oloid_reduced_potential_energy,
    oloid_two_lamina_inertia_tensor,
)


def test_two_lamina_inertia_tensor_about_midpoint():
    inertia = oloid_two_lamina_inertia_tensor(2.0, 1.0)
    assert inertia[0] == pytest.approx((1.25, 0, 0))
    assert inertia[1] == pytest.approx((0, 0.5, 0))
    assert inertia[2] == pytest.approx((0, 0, 1.25))


def test_reduced_inertia_closed_form_and_even_symmetry():
    assert oloid_reduced_mass_coefficient(0.0, 1.0, 1.0) == pytest.approx(29/128)
    for theta in (0.1, 0.5, 1.0):
        assert oloid_reduced_mass_coefficient(theta, 2.0, 0.4) == pytest.approx(
            oloid_reduced_mass_coefficient(-theta, 2.0, 0.4)
        )


def test_reduced_inertia_derivative_matches_central_difference():
    theta, mass, radius, step = 0.63, 1.7, 0.8, 1e-6
    numerical = (
        oloid_reduced_mass_coefficient(theta+step, mass, radius)
        - oloid_reduced_mass_coefficient(theta-step, mass, radius)
    ) / (2*step)
    analytic = oloid_reduced_mass_derivative(theta, mass, radius)
    assert analytic == pytest.approx(numerical, rel=1e-8, abs=1e-9)


def test_reduced_lagrange_acceleration_and_energy_identity():
    theta, rate, mass, radius, gravity = 0.4, 0.7, 1.2, 0.9, 9.81
    acceleration = oloid_reduced_acceleration(theta, rate, mass, radius, gravity)
    a = oloid_reduced_mass_coefficient(theta, mass, radius)
    ap = oloid_reduced_mass_derivative(theta, mass, radius)
    vp = -mass*gravity*radius*math.cos(theta)*math.sin(theta/2)/(4*(1+math.cos(theta)))
    assert a*acceleration + 0.5*ap*rate*rate + vp == pytest.approx(0.0, abs=1e-12)
    assert oloid_reduced_acceleration(0.0, 0.0, mass, radius, gravity) == pytest.approx(0.0)
    assert oloid_reduced_acceleration(0.2, 0.0, mass, radius, gravity) > 0.0
    assert oloid_reduced_potential_energy(0.0, mass, radius, gravity) > (
        oloid_reduced_potential_energy(0.5, mass, radius, gravity)
    )


def test_reduced_model_rejects_singular_endpoints():
    limit = 2*math.pi/3
    with pytest.raises(ValueError):
        oloid_reduced_mass_coefficient(limit, 1.0, 1.0)
    with pytest.raises(ValueError):
        oloid_reduced_acceleration(-limit, 0.0, 1.0, 1.0)



def test_rk4_trajectory_energy_error_decreases_under_refinement():
    from sabnam.dynamics import integrate_oloid_reduced
    coarse = integrate_oloid_reduced(0.2, 0.1, 1.0, 1.0, 0.5, 20)
    fine = integrate_oloid_reduced(0.2, 0.1, 1.0, 1.0, 0.5, 40)
    coarse_error = max(abs(value-coarse.energy[0]) for value in coarse.energy)
    fine_error = max(abs(value-fine.energy[0]) for value in fine.energy)
    assert len(coarse.time) == 21
    assert len(fine.theta) == 41
    assert fine_error < coarse_error
    assert coarse.theta[-1] > coarse.theta[0]



def test_homogeneous_solid_oloid_inertia_matches_published_elliptic_values():
    from sabnam.dynamics import oloid_homogeneous_solid_inertia_tensor
    inertia = oloid_homogeneous_solid_inertia_tensor(1.0, 1.0)
    assert inertia[0][0] == pytest.approx(0.47683923044159904, rel=2e-13)
    assert inertia[1][1] == pytest.approx(0.2507356921766397, rel=2e-13)
    assert inertia[2][2] == pytest.approx(inertia[0][0])
    assert inertia[0][1] == inertia[0][2] == inertia[1][2] == 0.0


def test_homogeneous_solid_reduced_inertia_derivative_matches_difference():
    from sabnam.dynamics import (
        oloid_solid_reduced_mass_coefficient,
        oloid_solid_reduced_mass_derivative,
    )
    theta, mass, radius, h = 0.61, 1.8, 0.7, 1e-6
    numerical = (
        oloid_solid_reduced_mass_coefficient(theta+h,mass,radius)
        - oloid_solid_reduced_mass_coefficient(theta-h,mass,radius)
    )/(2*h)
    analytic = oloid_solid_reduced_mass_derivative(theta,mass,radius)
    assert analytic == pytest.approx(numerical, rel=2e-8, abs=1e-9)


def test_solid_and_thin_lamina_models_are_distinct_and_energy_convergent():
    from sabnam.dynamics import (
        integrate_oloid_solid_reduced, oloid_solid_reduced_mass_coefficient,
    )
    assert oloid_solid_reduced_mass_coefficient(0.0,1.0,1.0) != pytest.approx(
        oloid_reduced_mass_coefficient(0.0,1.0,1.0), rel=1e-3
    )
    coarse = integrate_oloid_solid_reduced(0.2,0.1,1.0,1.0,0.5,20)
    fine = integrate_oloid_solid_reduced(0.2,0.1,1.0,1.0,0.5,40)
    coarse_error = max(abs(x-coarse.energy[0]) for x in coarse.energy)
    fine_error = max(abs(x-fine.energy[0]) for x in fine.energy)
    assert fine_error < coarse_error
    assert len(fine.time) == 41


def test_solid_inertia_rejects_invalid_inputs():
    from sabnam.dynamics import oloid_homogeneous_solid_inertia_tensor
    with pytest.raises(ValueError):
        oloid_homogeneous_solid_inertia_tensor(0.0,1.0)
    with pytest.raises(ValueError):
        oloid_homogeneous_solid_inertia_tensor(1.0,float("nan"))



def test_solid_reduced_inertia_endpoint_asymptotic_coefficient():
    from sabnam.dynamics import (
        oloid_homogeneous_solid_inertia_tensor,
        oloid_solid_reduced_mass_coefficient,
    )
    mass, radius = 1.3, 0.7
    inertia = oloid_homogeneous_solid_inertia_tensor(mass, radius)
    jp = inertia[0][0]/(mass*radius*radius)
    jpar = inertia[1][1]/(mass*radius*radius)
    expected = mass*radius*radius*3*(4*jp+12*jpar+9)/64
    limit = 2*math.pi/3
    theta = limit-1e-5
    observed = oloid_solid_reduced_mass_coefficient(theta,mass,radius) * (
        1+2*math.cos(theta)
    )
    assert observed == pytest.approx(expected, rel=2e-5)



def test_corrected_support_height_and_potential_derivative():
    from sabnam.dynamics import oloid_reduced_potential_energy
    mass, radius, gravity = 1.4, 0.6, 9.81
    def height(theta):
        return radius*(2+math.cos(theta))/(4*math.cos(theta/2))
    for theta in (-0.7, -0.2, 0.2, 0.7, 1.4):
        assert oloid_reduced_potential_energy(theta,mass,radius,gravity) == pytest.approx(
            mass*gravity*height(theta)
        )
        h = 1e-6
        numeric = (
            oloid_reduced_potential_energy(theta+h,mass,radius,gravity)
            - oloid_reduced_potential_energy(theta-h,mass,radius,gravity)
        )/(2*h)
        analytic = -mass*gravity*radius*math.cos(theta)*math.sin(theta/2)/(4*(1+math.cos(theta)))
        assert numeric == pytest.approx(analytic, rel=2e-8, abs=1e-9)
    assert oloid_reduced_acceleration(math.pi/2,0.0,mass,radius,gravity) == pytest.approx(0.0,abs=1e-12)



def test_two_contact_reaction_wrench_closes_for_solid_and_lamina_models():
    from sabnam.dynamics import oloid_two_contact_reactions
    for model in ("solid","thin_lamina"):
        result = oloid_two_contact_reactions(0.2,0.1,1.0,1.0,mass_model=model)
        assert abs(result.wrench_compatibility_residual) < 1e-9
        assert result.normal_a > 0.0
        assert result.normal_b > 0.0
        assert result.minimum_friction_coefficient >= 0.0
        assert all(math.isfinite(x) for x in result.force_a_body)
        assert all(math.isfinite(x) for x in result.force_b_body)
        for i in range(3):
            assert result.force_a_body[i]+result.force_b_body[i] == pytest.approx(
                result.required_force_body[i],abs=1e-10
            )
        from sabnam.geometry import cross
        r_a=(math.sin(0.2),-(0.5+math.cos(0.2)),0.0)
        r_b=(0.0,0.5-math.cos(0.2)/(1+math.cos(0.2)),
             -math.sqrt(1+2*math.cos(0.2))/(1+math.cos(0.2)))
        torque=tuple(cross(r_a,result.force_a_body)[i]+cross(r_b,result.force_b_body)[i] for i in range(3))
        assert torque == pytest.approx(result.required_torque_body,abs=1e-9)





def test_3d_pose_integrator_preserves_support_plane_and_no_slip():
    from sabnam.dynamics import integrate_oloid_pose, _quat_rotate
    from sabnam.dynamics import _oloid_support_normal
    from sabnam.geometry import cross
    trajectory = integrate_oloid_pose(
        theta0=0.2,theta_rate0=0.1,total_mass=1.0,radius=1.0,
        duration=0.1,steps=20,mass_model="solid",
    )
    assert len(trajectory.time)==21
    for i,theta in enumerate(trajectory.theta):
        q=trajectory.orientation_body_to_world[i]
        p=trajectory.position_world[i]
        n=_oloid_support_normal(theta)
        mapped=_quat_rotate(q,n)
        assert mapped == pytest.approx((0.0,0.0,1.0),abs=2e-10)
        r_a=(math.sin(theta),-(0.5+math.cos(theta)),0.0)
        r_b=(0.0,0.5-math.cos(theta)/(1+math.cos(theta)),
             -math.sqrt(1+2*math.cos(theta))/(1+math.cos(theta)))
        world_a=_quat_rotate(q,r_a)
        world_b=_quat_rotate(q,r_b)
        assert p[2]+world_a[2] == pytest.approx(0.0,abs=2e-9)
        assert p[2]+world_b[2] == pytest.approx(0.0,abs=2e-9)
        spin=trajectory.angular_velocity_body[i]
        body_contact_velocity_a=tuple(
            trajectory.com_velocity_world[i][j]
            +_quat_rotate(q,cross(spin,r_a))[j] for j in range(3)
        )
        r_b=(0.0,0.5-math.cos(theta)/(1+math.cos(theta)),
             -math.sqrt(1+2*math.cos(theta))/(1+math.cos(theta)))
        body_contact_velocity_b=tuple(
            trajectory.com_velocity_world[i][j]
            +_quat_rotate(q,cross(spin,r_b))[j] for j in range(3)
        )
        assert body_contact_velocity_a == pytest.approx((0.0,0.0,0.0),abs=2e-9)
        assert body_contact_velocity_b == pytest.approx((0.0,0.0,0.0),abs=2e-9)
    assert max(abs(e-trajectory.energy[0]) for e in trajectory.energy)<1e-8



def test_endpoint_regularized_metric_is_finite_at_both_boundaries():
    from sabnam.dynamics import (
        oloid_endpoint_regularized_metric, oloid_endpoint_regularized_rhs,
    )
    for model in ("solid","thin_lamina"):
        left=oloid_endpoint_regularized_metric(-math.pi/2,1.0,0.7,model)
        right=oloid_endpoint_regularized_metric(math.pi/2,1.0,0.7,model)
        assert left == pytest.approx(right,rel=1e-14)
        assert math.isfinite(left) and left>0.0
        for chi in (-math.pi/2,-1.4,0.0,1.4,math.pi/2):
            metric=oloid_endpoint_regularized_metric(chi,1.0,0.7,model)
            assert math.isfinite(metric) and metric>0.0
            chi_rate,arc_acc=oloid_endpoint_regularized_rhs(
                chi,0.3,1.0,0.7,mass_model=model
            )
            assert math.isfinite(chi_rate)
            assert math.isfinite(arc_acc)
        assert oloid_endpoint_regularized_rhs(
            math.pi/2,0.3,1.0,0.7,mass_model=model
        )[1] == pytest.approx(0.0,abs=1e-12)


def test_regularized_metric_matches_sqrt_generalized_inertia_interior():
    from sabnam.dynamics import (
        oloid_endpoint_regularized_metric, oloid_solid_reduced_mass_coefficient,
    )
    for theta in (-0.8,-0.2,0.2,0.8):
        chi=math.asin(math.sin(theta/2)/(math.sqrt(3)/2))
        metric=oloid_endpoint_regularized_metric(chi,1.2,0.8,"solid")
        a=math.sqrt(3)/2
        theta_prime=2*a*math.cos(chi)/math.sqrt(1-a*a*math.sin(chi)**2)
        expected=math.sqrt(oloid_solid_reduced_mass_coefficient(theta,1.2,0.8))*theta_prime
        assert metric == pytest.approx(expected,rel=1e-12)



@pytest.mark.parametrize("mass_model",["solid","thin_lamina"])
def test_3d_pose_has_both_contact_points_fixed_and_energy_converges(mass_model):
    from sabnam.dynamics import integrate_oloid_pose, _quat_rotate, _oloid_support_normal
    from sabnam.geometry import cross
    radius=0.2
    trajectory=integrate_oloid_pose(
        0.25,0.15,1.2,radius,0.12,24,mass_model=mass_model
    )
    max_velocity_residual=0.0
    max_gap_residual=0.0
    for i,theta in enumerate(trajectory.theta):
        q=trajectory.orientation_body_to_world[i]
        p=trajectory.position_world[i]
        n=_oloid_support_normal(theta)
        assert _quat_rotate(q,n)==pytest.approx((0,0,1),abs=3e-9)
        ra=(radius*math.sin(theta),-radius*(0.5+math.cos(theta)),0.0)
        rb=(0.0,radius*(0.5-math.cos(theta)/(1+math.cos(theta))),
            -radius*math.sqrt(1+2*math.cos(theta))/(1+math.cos(theta)))
        omega=trajectory.angular_velocity_body[i]
        for contact in (ra,rb):
            world=_quat_rotate(q,contact)
            max_gap_residual=max(max_gap_residual,abs(p[2]+world[2]))
            rotational=_quat_rotate(q,cross(omega,contact))
            residual=tuple(trajectory.com_velocity_world[i][j]+rotational[j] for j in range(3))
            max_velocity_residual=max(max_velocity_residual,math.sqrt(sum(x*x for x in residual)))
    assert max_gap_residual<3e-9
    assert max_velocity_residual<3e-9
    assert max(abs(e-trajectory.energy[0]) for e in trajectory.energy)<2e-8
    assert min(min(pair) for pair in trajectory.normal_reactions)>0.0
    assert max(trajectory.minimum_friction_coefficient)<float("inf")



def test_3d_pose_quaternion_and_trajectory_errors_converge_under_refinement():
    from sabnam.dynamics import integrate_oloid_pose
    def run(steps):
        return integrate_oloid_pose(0.25,0.15,1.2,0.2,0.12,steps,mass_model="solid")
    coarse,medium,fine=run(20),run(40),run(80)
    def endpoint_error(a,b):
        pa,pb=a.position_world[-1],b.position_world[-1]
        position=math.sqrt(sum((pa[i]-pb[i])**2 for i in range(3)))
        qa,qb=a.orientation_body_to_world[-1],b.orientation_body_to_world[-1]
        # Quaternion signs represent the same orientation.
        direct=math.sqrt(sum((qa[i]-qb[i])**2 for i in range(4)))
        flipped=math.sqrt(sum((qa[i]+qb[i])**2 for i in range(4)))
        orientation=min(direct,flipped)
        return math.hypot(position,orientation)
    assert endpoint_error(medium,fine)<endpoint_error(coarse,medium)
    for sample in fine.orientation_body_to_world:
        assert sum(x*x for x in sample)==pytest.approx(1.0,abs=2e-14)



@pytest.mark.parametrize("mass_model",["solid","thin_lamina"])
def test_contact_self_stress_friction_minimum_beats_independent_grid(mass_model):
    from sabnam.dynamics import oloid_two_contact_reactions
    from sabnam.geometry import dot
    theta,rate,mass,radius=0.47,0.38,1.1,0.3
    result=oloid_two_contact_reactions(theta,rate,mass,radius,mass_model=mass_model)
    assert result.normal_a>0 and result.normal_b>0
    d=(-math.sin(theta),(1+math.cos(theta)+math.cos(theta)**2)/(1+math.cos(theta)),
       -math.sqrt(1+2*math.cos(theta))/(1+math.cos(theta)))
    length=math.sqrt(dot(d,d))
    axis=tuple(x/length for x in d)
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
        norm_a=math.sqrt(dot(fa,fa))/result.normal_a
        norm_b=math.sqrt(dot(fb,fb))/result.normal_b
        grid.append(max(norm_a,norm_b))
    assert result.minimum_friction_coefficient <= min(grid)+2e-8


@pytest.mark.parametrize("mass_model", ["solid", "thin_lamina"])
def test_two_contact_reaction_wrench_closure_over_reduced_domain(mass_model):
    from sabnam.dynamics import oloid_two_contact_reactions
    from sabnam.geometry import cross

    mass, radius = 1.3, 0.27
    for theta in (-2.08, -1.7, -0.9, 0.0, 0.9, 1.7, 2.08):
        for rate in (-0.8, 0.0, 0.8):
            result = oloid_two_contact_reactions(
                theta, rate, mass, radius, mass_model=mass_model
            )
            c, s = math.cos(theta), math.sin(theta)
            q = math.sqrt(1.0 + 2.0*c)
            ra = (radius*s, -radius*(0.5+c), 0.0)
            rb = (
                0.0,
                radius*(0.5-c/(1.0+c)),
                -radius*q/(1.0+c),
            )
            force = tuple(
                result.force_a_body[i] + result.force_b_body[i]
                for i in range(3)
            )
            torque_a = cross(ra, result.force_a_body)
            torque_b = cross(rb, result.force_b_body)
            torque = tuple(torque_a[i] + torque_b[i] for i in range(3))

            force_scale = max(1.0, math.sqrt(sum(x*x for x in result.required_force_body)))
            torque_scale = max(1.0, math.sqrt(sum(x*x for x in result.required_torque_body)))
            assert force == pytest.approx(
                result.required_force_body, abs=2e-10*force_scale
            )
            assert torque == pytest.approx(
                result.required_torque_body, abs=2e-8*torque_scale
            )

            separation = tuple(rb[i]-ra[i] for i in range(3))
            moment_rhs = tuple(
                cross(rb, result.required_force_body)[i]
                - result.required_torque_body[i] for i in range(3)
            )
            separation_norm = math.sqrt(sum(x*x for x in separation))
            rhs_norm = math.sqrt(sum(x*x for x in moment_rhs))
            if rhs_norm > 1e-14:
                relative_compatibility = abs(sum(
                    separation[i]*moment_rhs[i] for i in range(3)
                ))/(separation_norm*rhs_norm)
                assert relative_compatibility < 2e-8


@pytest.mark.parametrize("mass_model", ["solid", "thin_lamina"])
def test_two_contact_reaction_compatibility_near_both_chart_endpoints(mass_model):
    """Stress the reaction reconstruction as the reduced theta chart degenerates."""
    from sabnam.dynamics import oloid_two_contact_reactions

    limit = 2.0 * math.pi / 3.0
    # Geometrically spaced distances probe the singular chart without evaluating
    # the excluded endpoints. Scale theta_rate by q so the contact angular
    # velocity remains bounded as q=sqrt(1+2*cos(theta)) tends to zero.
    for sign in (-1.0, 1.0):
        for distance in (1e-2, 3e-3, 1e-3, 3e-4):
            theta = sign * (limit - distance)
            q = math.sqrt(1.0 + 2.0 * math.cos(theta))
            for rate_factor in (-0.2, 0.0, 0.2):
                rate = rate_factor * q
                result = oloid_two_contact_reactions(
                    theta, rate, 1.3, 0.27, mass_model=mass_model
                )
                d = (
                    -0.27 * math.sin(theta),
                    0.27 * (1.0 + math.cos(theta) + math.cos(theta)**2)
                    / (1.0 + math.cos(theta)),
                    -0.27 * q / (1.0 + math.cos(theta)),
                )
                b = tuple(
                    x - y for x, y in zip(
                        __import__("sabnam.geometry", fromlist=["cross"]).cross(
                            (0.0, 0.27 * (0.5 - math.cos(theta)/(1.0+math.cos(theta))),
                             -0.27*q/(1.0+math.cos(theta))),
                            result.required_force_body,
                        ),
                        result.required_torque_body,
                    )
                )
                d_norm = math.sqrt(sum(x*x for x in d))
                b_norm = math.sqrt(sum(x*x for x in b))
                scale = max(1.0, d_norm * b_norm)
                assert abs(result.wrench_compatibility_residual) <= 2e-7 * scale
                assert all(math.isfinite(x) for x in result.force_a_body)
                assert all(math.isfinite(x) for x in result.force_b_body)
                force = tuple(
                    result.force_a_body[i] + result.force_b_body[i]
                    for i in range(3)
                )
                assert force == pytest.approx(result.required_force_body, abs=2e-8)
