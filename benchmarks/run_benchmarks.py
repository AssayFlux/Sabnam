"""Deterministic, machine-readable SABNAM numerical benchmark campaign.

This is a computational benchmark, not physical validation. It deliberately
records model assumptions and avoids wall-clock timing as a correctness metric.
Run: python benchmarks/run_benchmarks.py --output benchmarks/results.json
"""
from __future__ import annotations

import argparse
import json
import math
import os
import platform
import sys
from pathlib import Path

from sabnam import (
    __version__, I2, constant_angular_velocity_transport, inverse_transport_matrix,
    matrix2, newton_euler_acceleration, transport_matrix,
    resolve_frictionless_simultaneous_impact,
)
from sabnam.compliant_contact import (
    ContactParameters, RigidBodyState, integrate_compliant_contacts,
)
from sabnam.rigid_impact import ImpactContact
from sabnam.integration import compliant_contact_refinement_study


def _matrix_distance(a, b):
    return math.sqrt(sum(abs(a[i][j] - b[i][j]) ** 2
                         for i in range(2) for j in range(2)))


def transport_campaign():
    """Check SU(2) inverse round trips over fixed deterministic samples."""
    x = matrix2(((1.0 + 0.25j, -0.3 + 0.7j),
                 (0.8 - 0.1j, -0.4 + 0.5j)))
    rows = []
    for scale in (1e-6, 1.0, 1e6):
        worst = 0.0
        for k in range(1, 41):
            omega = (scale * 0.013 * k, scale * -0.009 * (k + 1),
                     scale * 0.007 * (2 * k - 1))
            u = constant_angular_velocity_transport(I2, omega, 0.125)
            y = transport_matrix(x, u)
            recovered = inverse_transport_matrix(y, u)
            worst = max(worst, _matrix_distance(x, recovered))
        rows.append({"angular_velocity_scale": scale,
                     "samples": 40, "worst_roundtrip_frobenius": worst})
    return {"case": "su2_transport_roundtrip", "rows": rows,
            "interpretation": "Internal consistency of standard unitary conjugation; not cryptographic evidence."}


def inertia_conditioning_campaign():
    """Exercise the public Newton-Euler path on diagonal SPD condition families."""
    rows = []
    for condition in (1.0, 1e2, 1e4, 1e6, 1e8, 1e10, 1e12):
        inertia = ((1.0, 0.0, 0.0),
                   (0.0, 1.0 / condition, 0.0),
                   (0.0, 0.0, 1.0 / (condition * condition)))
        result = newton_euler_acceleration(
            1.0, inertia, ((1.0, 0.0, 0.0), (0.0, 1.0, 0.0),
                           (0.0, 0.0, 1.0)),
            (0.0, 0.0, 0.0), (0.0, 0.0, 0.0),
            (0.0, 0.0, 1.0), (0.0, 0.0, 0.0))
        expected = condition * condition
        observed = result.angular[2]
        rows.append({"condition_number": condition,
                     "expected_z_angular_acceleration": expected,
                     "observed_z_angular_acceleration": observed,
                     "relative_error": abs(observed - expected) / expected})
    rotated_rows = []
    angle = 0.37
    cs, sn = math.cos(angle), math.sin(angle)
    q = ((cs, 0.0, sn), (0.0, 1.0, 0.0), (-sn, 0.0, cs))
    for condition in (1e2, 1e4, 1e6, 1e8):
        eigenvalues = (1.0, 1.0 / condition, 1.0 / (condition * condition))
        inertia = tuple(tuple(sum(q[i][k] * eigenvalues[k] * q[j][k]
                                  for k in range(3)) for j in range(3))
                        for i in range(3))
        axis = (sn, 0.0, cs)
        result = newton_euler_acceleration(
            1.0, inertia, ((1.0, 0.0, 0.0), (0.0, 1.0, 0.0),
                           (0.0, 0.0, 1.0)),
            (0.0, 0.0, 0.0), (0.0, 0.0, 0.0), axis,
            (0.0, 0.0, 0.0))
        expected = condition * condition
        projected = sum(result.angular[i] * axis[i] for i in range(3))
        rotated_rows.append({"condition_number": condition,
                             "expected_eigenaxis_acceleration": expected,
                             "observed_eigenaxis_acceleration": projected,
                             "relative_error": abs(projected - expected) / expected})
    scale_rows = []
    for scale in (1e-12, 1.0, 1e12):
        inertia = ((scale, 0.0, 0.0), (0.0, 2.0*scale, 0.0),
                   (0.0, 0.0, 3.0*scale))
        result = newton_euler_acceleration(
            1.0, inertia, ((1.0, 0.0, 0.0), (0.0, 1.0, 0.0),
                           (0.0, 0.0, 1.0)),
            (0.0, 0.0, 0.0), (0.0, 0.0, 0.0),
            (0.0, 0.0, scale), (0.0, 0.0, 0.0))
        scale_rows.append({"inertia_scale": scale,
                           "expected_z_angular_acceleration": 1.0/3.0,
                           "observed_z_angular_acceleration": result.angular[2],
                           "absolute_error": abs(result.angular[2] - 1.0/3.0)})
    return {"case": "inertia_conditioning_and_scale_covariance", "rows": rows,
            "rotated_spd_rows": rotated_rows, "scale_covariance_rows": scale_rows,
            "interpretation": "Diagonal and rotated SPD families plus scale covariance; finite deterministic samples do not establish robustness for arbitrary matrices or rank-deficient limits."}


def compliant_refinement_campaign():
    """Run N, 2N, 4N RK4 comparisons for a fixed finite-site penalty ODE."""
    initial = RigidBodyState((0.0, 0.0, -0.02), (1.0, 0.0, 0.0, 0.0),
                             (0.0, 0.0, 0.0), (0.0, 0.0, 0.0))
    parameters = ContactParameters(
        normal_stiffness=1000.0, normal_damping=0.0,
        friction_coefficient=0.0, slip_regularization_speed=0.01,
        penetration_regularization_length=0.001)
    common = dict(
        mass=1.0, inertia_body=((1.0, 0.0, 0.0), (0.0, 1.0, 0.0),
                                (0.0, 0.0, 1.0)),
        body_contact_points=((0.0, 0.0, 0.0),),
        support_planes=(((0.0, 0.0, 1.0), 0.0),),
        parameters=parameters, duration=0.005)
    study = compliant_contact_refinement_study(
        initial, steps=32, gravity_world=(0.0, 0.0, 0.0), **common)
    rows = []
    for steps in (32, 64, 128):
        trajectory = integrate_compliant_contacts(
            initial, steps=steps, gravity_world=(0.0, 0.0, 0.0), **common)
        rows.append({"steps": steps, "frames": len(trajectory.frames),
                     "final_time": trajectory.frames[-1].time,
                     "final_z": trajectory.frames[-1].state.position[2],
                     "final_vz": trajectory.frames[-1].state.linear_velocity[2],
                     "final_penetration_energy": trajectory.frames[-1].penalty_energy})
    return {"case": "compliant_contact_step_refinement",
            "base_steps": study.steps,
            "doubled_steps": study.doubled_steps,
            "coarse_to_fine_state_error": study.coarse_to_fine_error,
            "fine_to_reference_state_error": study.fine_to_reference_error,
            "diagnostic_order": (study.estimated_order if math.isfinite(study.estimated_order) else None),
            "rows": rows,
            "interpretation": "Single regularized finite-site scenario; order estimate is diagnostic and not a global convergence theorem."}



def compliant_stiffness_sweep_campaign():
    """Compare RK4 against the exact active linear-spring solution by stiffness."""
    rows = []
    for stiffness in (1e2, 1e3, 1e4):
        frequency = math.sqrt(stiffness)
        duration = 0.05 / frequency
        initial = RigidBodyState((0.0, 0.0, -0.02),
                                 (1.0, 0.0, 0.0, 0.0),
                                 (0.0, 0.0, 0.0),
                                 (0.0, 0.0, 0.0))
        parameters = ContactParameters(
            normal_stiffness=stiffness, normal_damping=0.0,
            friction_coefficient=0.0, slip_regularization_speed=0.01,
            penetration_regularization_length=0.001)
        errors = []
        for steps in (32, 64, 128):
            trajectory = integrate_compliant_contacts(
                initial, mass=1.0,
                inertia_body=((1.0, 0.0, 0.0), (0.0, 1.0, 0.0),
                              (0.0, 0.0, 1.0)),
                body_contact_points=((0.0, 0.0, 0.0),),
                support_planes=(((0.0, 0.0, 1.0), 0.0),),
                parameters=parameters, duration=duration, steps=steps,
                gravity_world=(0.0, 0.0, 0.0))
            state = trajectory.frames[-1].state
            exact_z = -0.02 * math.cos(frequency * duration)
            exact_vz = 0.02 * frequency * math.sin(frequency * duration)
            error = math.sqrt((state.position[2] - exact_z) ** 2 +
                              ((state.linear_velocity[2] - exact_vz) / frequency) ** 2)
            errors.append(error)
        order_32_64 = math.log(errors[0] / errors[1], 2)
        order_64_128 = math.log(errors[1] / errors[2], 2)
        rows.append({
            "stiffness": stiffness, "frequency": frequency,
            "duration": duration, "steps": [32, 64, 128],
            "dimensionless_final_state_errors": errors,
            "observed_orders": [order_32_64, order_64_128],
        })
    return {
        "case": "compliant_stiffness_sweep",
        "rows": rows,
        "interpretation": "Exact linear active-spring reference over three stiffnesses; does not cover nonsmooth contact onset, damping activation or arbitrary stiff contact networks."
    }

def impact_campaign():
    """Deterministic one- and three-contact frictionless LCP checks."""
    state = RigidBodyState((0.0, 0.0, 0.0), (1.0, 0.0, 0.0, 0.0),
                           (0.0, 0.0, -1.0), (0.0, 0.0, 0.0))
    result = resolve_frictionless_simultaneous_impact(
        state, mass=1.0,
        inertia_body=((1.0, 0.0, 0.0), (0.0, 1.0, 0.0),
                      (0.0, 0.0, 1.0)),
        contacts=(ImpactContact((0.0, 0.0, 0.0), (0.0, 0.0, 1.0)),),
        restitution=0.0)
    complementarity = max(
        (abs(result.normal_impulses[i] * result.postimpact_normal_speeds[i])
         for i in range(len(result.normal_impulses))), default=0.0)
    multi = resolve_frictionless_simultaneous_impact(
        state, mass=1.0,
        inertia_body=((1.0, 0.0, 0.0), (0.0, 1.0, 0.0),
                      (0.0, 0.0, 1.0)),
        contacts=(
            ImpactContact((0.0, 0.0, 0.0), (0.0, 0.0, 1.0)),
            ImpactContact((1.0, 0.0, 0.0), (0.0, 0.0, 1.0)),
            ImpactContact((0.0, 1.0, 0.0), (0.0, 0.0, 1.0)),
        ), restitution=0.2)
    multi_lcp = max(abs(multi.normal_impulses[i] *
                        (multi.postimpact_normal_speeds[i] +
                         0.2 * multi.preimpact_normal_speeds[i]))
                    for i in range(3))
    return {"case": "frictionless_impact_checks",
            "single_contact": {
                "normal_impulses": list(result.normal_impulses),
                "preimpact_normal_speeds": list(result.preimpact_normal_speeds),
                "postimpact_normal_speeds": list(result.postimpact_normal_speeds),
                "complementarity_product_max": complementarity,
                "kinetic_energy_before": result.kinetic_energy_before,
                "kinetic_energy_after": result.kinetic_energy_after,
                "active_contacts": list(result.active_contacts)},
            "three_contact_restitution_0_2": {
                "normal_impulses": list(multi.normal_impulses),
                "preimpact_normal_speeds": list(multi.preimpact_normal_speeds),
                "postimpact_normal_speeds": list(multi.postimpact_normal_speeds),
                "complementarity_product_max": multi_lcp,
                "kinetic_energy_before": multi.kinetic_energy_before,
                "kinetic_energy_after": multi.kinetic_energy_after,
                "active_contacts": list(multi.active_contacts)},
            "interpretation": "Selected finite-contact frictionless instantaneous LCP cases; not a general Coulomb or hybrid-contact validation."}


def run_campaign():
    return {
        "schema_version": 1,
        "project": "SABNAM",
        "package_version": __version__,
        "source_commit": os.environ.get("GITHUB_SHA", "not-provided"),
        "python": sys.version,
        "platform": platform.platform(),
        "physical_validation": "out_of_scope",
        "campaigns": [
            transport_campaign(),
            inertia_conditioning_campaign(),
            compliant_refinement_campaign(),
            compliant_stiffness_sweep_campaign(),
            impact_campaign(),
        ],
        "limitations": [
            "These deterministic numerical experiments cover selected configurations only.",
            "No wall-clock performance or physical specimen data are measured.",
            "No result establishes mathematical novelty or cryptographic security.",
            "The compliant model is regularized finite-site penalty contact.",
            "The impact model is finite-contact frictionless instantaneous impact.",
        ],
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()
    result = run_campaign()
    encoded = json.dumps(result, indent=2, sort_keys=True, allow_nan=False) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(encoded, encoding="utf-8")
    else:
        print(encoded, end="")


if __name__ == "__main__":
    main()
