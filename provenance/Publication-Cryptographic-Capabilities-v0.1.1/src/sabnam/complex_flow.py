"""Baseline reversible flows in the complex plane.

The rotation flow implemented here is standard mathematics. It is included
as a reference model against which future SABNAM hypotheses can be tested.
"""

from __future__ import annotations

import cmath
import math


def complex_rotation(
    value: complex,
    angular_velocity: float,
    time: float,
) -> complex:
    """Evolve a complex value under dz/dt = i * omega * z.

    Args:
        value: Initial complex state.
        angular_velocity: Constant angular velocity, in radians per unit time.
        time: Signed elapsed time. Negative values evolve the state backward.

    Returns:
        The evolved complex value.

    Raises:
        TypeError: If value is not complex-compatible or parameters are non-real.
        ValueError: If angular_velocity or time is not finite.
    """
    omega = float(angular_velocity)
    elapsed = float(time)
    if not (math.isfinite(omega) and math.isfinite(elapsed)):
        raise ValueError("angular_velocity and time must be finite")
    return complex(value) * cmath.exp(1j * omega * elapsed)


def inverse_complex_rotation(
    value: complex,
    angular_velocity: float,
    time: float,
) -> complex:
    """Recover the initial state by applying the inverse rotation."""
    return complex_rotation(value, angular_velocity, -float(time))
