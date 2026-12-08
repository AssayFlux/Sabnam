"""Reproducible pure-Python integration of one full segment-contact orbit.

Run: python benchmarks/hybrid_segment_orbit_holonomy.py

This is a numerical kinematic experiment, not a force-driven simulation or
an exact proof of the resulting SE(3) displacement.
"""
from __future__ import annotations

import math


def cross(a, b):
    return (
        a[1]*b[2] - a[2]*b[1],
        a[2]*b[0] - a[0]*b[2],
        a[0]*b[1] - a[1]*b[0],
    )


def matmul(a, b):
    return tuple(
        sum(a[3*i+k]*b[3*k+j] for k in range(3))
        for i in range(3) for j in range(3)
    )


def matvec(a, v):
    return tuple(sum(a[3*i+j]*v[j] for j in range(3)) for i in range(3))


def period(simpson_intervals=20000):
    """Numerically evaluate P = 2*sqrt(2)*K(-1/8).

    K(m) is the complete elliptic integral using parameter m:
    K(m) = integral[0, pi/2] (1-m*sin(theta)^2)^(-1/2) dtheta.
    The Simpson calculation remains a reproducible numeric cross-check
    of the exact period derived in the hybrid translation audit.
    """
    n = simpson_intervals + simpson_intervals % 2
    left, right = -math.pi/2, math.pi/2
    h = (right-left)/n

    def f(theta):
        return 1.0/math.sqrt(2.0 + 0.25*math.sin(theta)**2)

    total = f(left) + f(right)
    for i in range(1, n):
        total += (4 if i % 2 else 2)*f(left+i*h)
    return 2.0*h*total/3.0


def derivative(state):
    q = state[:3]
    rotation = state[3:12]
    x, y, z = q
    a, b = math.hypot(x, y), math.hypot(y, z)
    d = (x/a, 1.0+y/a-y/b, -z/b)

    q_dot = tuple(-v for v in cross(d, q))
    skew = (
        0.0, -d[2], d[1],
        d[2], 0.0, -d[0],
        -d[1], d[0], 0.0,
    )
    rotation_dot = tuple(
        sum(rotation[3*i+k]*skew[3*k+j] for k in range(3))
        for i in range(3) for j in range(3)
    )
    b1 = (-x/a, -0.5-y/a, 0.0)
    translation_dot = tuple(
        -v for v in matvec(rotation, cross(d, b1))
    )
    return q_dot + rotation_dot + translation_dot


def rk4_step(state, step):
    k1 = derivative(state)
    k2 = derivative(tuple(state[i]+step*k1[i]/2 for i in range(15)))
    k3 = derivative(tuple(state[i]+step*k2[i]/2 for i in range(15)))
    k4 = derivative(tuple(state[i]+step*k3[i] for i in range(15)))
    return tuple(
        state[i]+step*(k1[i]+2*k2[i]+2*k3[i]+k4[i])/6
        for i in range(15)
    )


def integrate(steps, yaw=0.0):
    c = math.sqrt(0.5)
    cy, sy = math.cos(yaw), math.sin(yaw)
    # R0 = Rz(yaw) Ry(-pi/4), so R0^T e3 = (1/sqrt(2),0,1/sqrt(2)).
    base = (c, 0.0, -c, 0.0, 1.0, 0.0, c, 0.0, c)
    rz = (cy, -sy, 0.0, sy, cy, 0.0, 0.0, 0.0, 1.0)
    r0 = matmul(rz, base)
    initial = (c, 0.0, c) + r0 + (0.0, 0.0, c)

    total_time = period()
    dt = total_time/steps
    state = initial
    max_gap = 0.0
    max_unit_error = 0.0
    for _ in range(steps):
        state = rk4_step(state, dt)
        x, y, z = state[:3]
        a, b = math.hypot(x, y), math.hypot(y, z)
        gap = state[14] + min(-0.5*y-a, 0.5*y-b)
        max_gap = max(max_gap, abs(gap))
        max_unit_error = max(
            max_unit_error, abs(x*x+y*y+z*z-1.0)
        )

    qf, rf, pf = state[:3], state[3:12], state[12:15]
    relative_rotation = matmul(rf, tuple(r0[3*j+i] for i in range(3) for j in range(3)))
    rotation_residual = max(
        abs(relative_rotation[3*i+j]-(1.0 if i == j else 0.0))
        for i in range(3) for j in range(3)
    )
    displacement = tuple(pf[i]-initial[12+i] for i in range(3))
    return {
        "period": total_time,
        "q_return_error": math.sqrt(sum((qf[i]-initial[i])**2 for i in range(3))),
        "rotation_identity_residual": rotation_residual,
        "translation_displacement": displacement,
        "translation_norm": math.sqrt(sum(v*v for v in displacement)),
        "max_contact_gap_drift": max_gap,
        "max_support_direction_unit_error": max_unit_error,
    }


def main():
    coarse = integrate(10000)
    fine = integrate(20000)
    rotated = integrate(10000, yaw=0.4)
    expected_rotated = (
        math.cos(0.4)*coarse["translation_displacement"][0]
        - math.sin(0.4)*coarse["translation_displacement"][1],
        math.sin(0.4)*coarse["translation_displacement"][0]
        + math.cos(0.4)*coarse["translation_displacement"][1],
        coarse["translation_displacement"][2],
    )
    yaw_covariance_error = math.sqrt(sum(
        (rotated["translation_displacement"][i]-expected_rotated[i])**2
        for i in range(3)
    ))
    alpha0 = math.atan2(1.0, math.sqrt(2.0))
    beta0 = math.asin(7.0/9.0)
    exact_magnitude = 8.0*math.pi*math.sqrt(3.0)/9.0
    exact_displacement = (
        exact_magnitude*math.cos(alpha0-beta0),
        exact_magnitude*math.sin(alpha0-beta0),
        0.0,
    )
    exact_vector_error = math.sqrt(sum(
        (fine["translation_displacement"][i]-exact_displacement[i])**2
        for i in range(3)
    ))
    print("one-orbit period:", fine["period"])
    print("exact period: 2*sqrt(2)*K(-1/8)")
    print("exact translation magnitude:", exact_magnitude)
    print("exact reference displacement: (40*pi/27, -8*pi*sqrt(2)/27, 0)")
    print("numeric exact reference vector:", exact_displacement)
    print("20k-step vs exact translation error:", exact_vector_error)
    print("10k-step result:", coarse)
    print("20k-step result:", fine)
    print("yaw-covariance displacement error:", yaw_covariance_error)


if __name__ == "__main__":
    main()
