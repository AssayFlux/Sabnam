"""Numerically lift one closed segment-stratum orbit to SU(2).

Run: python benchmarks/hybrid_segment_spinor_holonomy.py

The expected endpoint is the negative of the initial unit quaternion. The
geometric reason (2*pi spherical holonomy) is stated in the research report;
this script is a numerical regression experiment, not its proof.
"""
from __future__ import annotations

import math


def cross(a, b):
    return (
        a[1]*b[2]-a[2]*b[1],
        a[2]*b[0]-a[0]*b[2],
        a[0]*b[1]-a[1]*b[0],
    )


def qmul(a, b):
    w, x, y, z = a
    W, X, Y, Z = b
    return (
        w*W-x*X-y*Y-z*Z,
        w*X+x*W+y*Z-z*Y,
        w*Y-x*Z+y*W+z*X,
        w*Z+x*Y-y*X+z*W,
    )


def period(intervals=20000):
    n = intervals + intervals % 2
    left, right = -math.pi/2, math.pi/2
    h = (right-left)/n

    def f(theta):
        return 1.0/math.sqrt(2.0+0.25*math.sin(theta)**2)

    total = f(left)+f(right)
    for i in range(1, n):
        total += (4 if i % 2 else 2)*f(left+i*h)
    return 2.0*h*total/3.0


def derivative(state):
    x, y, z = state[:3]
    a, b = math.hypot(x, y), math.hypot(y, z)
    d = (x/a, 1.0+y/a-y/b, -z/b)
    q_dot = tuple(-v for v in cross(d, (x, y, z)))
    u_dot = tuple(0.5*v for v in qmul(state[3:7], (0.0, *d)))
    return q_dot+u_dot


def rk4_step(state, step):
    k1 = derivative(state)
    k2 = derivative(tuple(state[i]+step*k1[i]/2 for i in range(7)))
    k3 = derivative(tuple(state[i]+step*k2[i]/2 for i in range(7)))
    k4 = derivative(tuple(state[i]+step*k3[i] for i in range(7)))
    return tuple(
        state[i]+step*(k1[i]+2*k2[i]+2*k3[i]+k4[i])/6
        for i in range(7)
    )


def integrate(steps=20000):
    c = math.sqrt(0.5)
    q0 = (c, 0.0, c)
    # R0 = Ry(-pi/4); its continuous SU(2) lift is this quaternion.
    u0 = (math.cos(math.pi/8), 0.0, -math.sin(math.pi/8), 0.0)
    state = q0+u0
    dt = period()/steps
    for _ in range(steps):
        state = rk4_step(state, dt)
    qf, uf = state[:3], state[3:7]
    q_error = math.sqrt(sum((qf[i]-q0[i])**2 for i in range(3)))
    spinor_overlap = sum(uf[i]*u0[i] for i in range(4))
    spinor_norm = math.sqrt(sum(v*v for v in uf))
    return period(), q_error, spinor_overlap, spinor_norm, uf, u0


def main():
    for steps in (10000, 20000, 40000):
        result = integrate(steps)
        print(
            "steps:", steps,
            "period:", result[0],
            "q_return_error:", result[1],
            "spinor_overlap:", result[2],
            "spinor_norm:", result[3],
            "spinor_final:", result[4],
            "spinor_initial:", result[5],
        )


if __name__ == "__main__":
    main()
