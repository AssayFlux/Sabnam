"""Exact support-face classification and no-slip constraints for the oloid."""
from __future__ import annotations
from dataclasses import dataclass
from math import asin, atan2, cos, isfinite, log, pi, sin, sqrt
from typing import Iterable
from .geometry import Vec3, _v3, _rotation3, contact_geometry, mat_vec, transpose, norm, cross, dot, no_slip_linear_velocity

@dataclass(frozen=True)
class OloidContactFace:
    """Exposed support face: point, segment, circle, or whole body."""
    kind: str
    support_value: float
    active_circles: tuple[int, ...]
    body_generators: tuple[Vec3, ...]
    degenerate: bool

    @property
    def segment_length(self) -> float | None:
        """Return the invariant endpoint distance for segment contact."""
        if self.kind != "segment" or len(self.body_generators) != 2:
            return None
        return norm(tuple(self.body_generators[1][i] - self.body_generators[0][i]
                          for i in range(3)))

@dataclass(frozen=True)
class OloidContactParameterization:
    """Published one-parameter contact-point coordinates for the unit oloid."""
    theta: float
    psi: float
    contact_1: Vec3
    contact_2: Vec3
    separation: float

@dataclass(frozen=True)
class OloidRollingConstraint:
    """Instantaneous pose derivative satisfying ideal no-slip contact."""
    contact_face: OloidContactFace
    angular_velocity: Vec3
    spatial_linear_velocity: Vec3
    rotation_derivative: tuple[Vec3, Vec3, Vec3]
    translation_derivative: Vec3
    world_contact_generators: tuple[Vec3, ...]

def classify_oloid_contact_face(rotation: Iterable[Iterable[float]], translation: Iterable[float],
                                plane_normal: Iterable[float] = (0.,0.,1.), *, tol: float = 1e-9) -> OloidContactFace:
    """Classify the exact support face of the two-circle convex-hull model."""
    r = _rotation3(rotation, tol)
    geometry = contact_geometry(r, translation, plane_normal, tol=tol)
    if not geometry.in_contact:
        raise ValueError("the oloid pose is not in contact with the plane")
    n = _v3(plane_normal)
    nn = norm(n)
    if nn <= tol:
        raise ValueError("plane normal must be nonzero")
    q = mat_vec(transpose(r), tuple(x/nn for x in n))
    s = geometry.support
    if norm(q) <= tol:
        raise ArithmeticError("unit plane normal produced a zero body-frame support direction")
    if s.degenerate:
        # A nonzero support direction cannot expose a whole generating
        # circle for this oloid; the other circle has a strictly lower value.
        raise ArithmeticError("impossible full-circle support face for nonzero oloid direction")
    if len(s.active_circles) == 2 and len(s.minimizers) == 2:
        kind = "segment"
    elif len(s.active_circles) == 1 and len(s.minimizers) == 1:
        kind = "point"
    else:
        raise ArithmeticError("unresolved support-face degeneracy")
    return OloidContactFace(kind, s.minimum, s.active_circles, s.minimizers, s.degenerate)

def oloid_rolling_constraint(angular_velocity: Iterable[float], rotation: Iterable[Iterable[float]],
                             translation: Iterable[float], plane_normal: Iterable[float] = (0.,0.,1.),
                             *, tol: float = 1e-8) -> OloidRollingConstraint:
    """Return an instantaneous ideal no-slip twist for a supplied angular rate.

    Point contact permits any angular rate. Segment contact requires the rate
    parallel to the segment. For a nonzero plane normal these are the only
    possible support-face modes for this oloid. This is kinematics, not a
    force-driven dynamics law.
    """
    omega = _v3(angular_velocity)
    r = _rotation3(rotation, tol)
    p = _v3(translation)
    face = classify_oloid_contact_face(r, p, plane_normal, tol=tol)
    points = tuple(tuple(dot(r[i], b) + p[i] for i in range(3))
                   for b in face.body_generators)
    spatial_v = no_slip_linear_velocity(omega, points, tol=tol)
    wx, wy, wz = omega
    hat = ((0.,-wz,wy),(wz,0.,-wx),(-wy,wx,0.))
    rdot = tuple(tuple(sum(hat[i][k]*r[k][j] for k in range(3)) for j in range(3))
                 for i in range(3))
    op = cross(omega, p)
    pdot = tuple(op[i]+spatial_v[i] for i in range(3))
    return OloidRollingConstraint(face, omega, spatial_v, rdot, pdot, points)


def oloid_contact_parameterization(theta: float, radius: float = 1.0) -> OloidContactParameterization:
    """Reproduce the published two-contact-point parameterization.

    The formula is from Kuleshov, Hubbard, Peterson and Gede (2011),
    "Motion of the oloid on the horizontal plane", pp. 830-831.
    Coordinates use their body frame centered at the midpoint of disk centers.
    This is a literature reproduction, not a new SABNAM equation.
    """
    theta, radius = float(theta), float(radius)
    if not isfinite(theta) or not isfinite(radius) or radius <= 0.0:
        raise ValueError("theta must be finite and radius must be finite and positive")
    limit = 2.0*pi/3.0
    if theta < -limit-1e-12 or theta > limit+1e-12:
        raise ValueError("theta must lie in [-2pi/3, 2pi/3]")
    c = cos(theta)
    denominator = 1.0 + c
    cos_psi = -c / denominator
    sin_psi = sqrt(max(0.0, 1.0 + 2.0*c)) / denominator
    psi = atan2(sin_psi, cos_psi)
    r1: Vec3 = (radius*sin(theta), -(radius/2.0 + radius*c), 0.0)
    r2: Vec3 = (0.0, radius/2.0 + radius*cos_psi, -radius*sin_psi)
    separation = norm(tuple(r2[i]-r1[i] for i in range(3)))
    return OloidContactParameterization(theta, psi, r1, r2, separation)


@dataclass(frozen=True)
class OloidContactTrajectories:
    """Published ground-plane trajectories of the two oloid contact points."""
    theta: float
    alpha: float
    point_a: tuple[float, float]
    point_b: tuple[float, float]
    separation: float


def oloid_contact_trajectories(theta: float, radius: float = 1.0) -> OloidContactTrajectories:
    """Evaluate Kuleshov et al. (2011), pp. 832-834, contact trajectories.

    Coordinates are in the paper's fixed ground-plane frame. The parameter
    domain is the open interval (-2pi/3, 2pi/3). These are published formulas
    reproduced for validation, not a new SABNAM trajectory law.
    """
    theta, radius = float(theta), float(radius)
    limit = 2.0*pi/3.0
    if not isfinite(theta) or not isfinite(radius) or radius <= 0.0:
        raise ValueError("theta must be finite and radius must be finite and positive")
    if not -limit < theta < limit:
        raise ValueError("theta must lie strictly inside (-2pi/3, 2pi/3)")
    half = theta/2.0
    c_half, s_half = cos(half), sin(half)
    c = cos(theta)
    root = sqrt(1.0 + 2.0*c)
    a1 = asin(2.0*s_half/sqrt(3.0))
    arg2 = s_half/(sqrt(3.0)*c_half)
    a2 = asin(arg2)
    alpha = 2.0*a1-a2
    common = a1+a2
    factor = 2.0*radius*sqrt(3.0)/9.0
    x_a = factor*(common + 2.0*s_half*root)
    y_a = (8.0*radius*sqrt(3.0)/9.0)*s_half*s_half - factor*log(c_half)
    x_b = factor*(common - (2.0*s_half/(1.0+c))*root)
    y_b = (7.0*radius*sqrt(3.0)/9.0
           + 2.0*radius*sqrt(3.0)/(9.0*c_half*c_half)
           - factor*log(c_half))
    separation = ((x_b-x_a)**2 + (y_b-y_a)**2)**0.5
    return OloidContactTrajectories(theta, alpha, (x_a,y_a), (x_b,y_b), separation)


def contact_axis_winding_number(
    axis_samples: Iterable[Iterable[float]],
    plane_normal: Iterable[float] = (0.0, 0.0, 1.0),
    *,
    tol: float = 1e-7,
    integer_tol: float = 1e-5,
) -> int:
    """Return the winding number of a sampled closed planar contact-axis loop.

    The samples are ordered world-frame axis vectors, such as normalized
    endpoints differences of a segment contact face. The curve must remain
    in the plane orthogonal to plane_normal, be closed, and be sampled finely
    enough that no adjacent angular increment is ambiguous (approximately pi).

    This is the integer degree of a map S^1 -> S^1. It is a path descriptor,
    not a new topological invariant and not evidence of physical reachability.
    """
    if not isfinite(tol) or tol <= 0.0 or not isfinite(integer_tol) or integer_tol <= 0.0:
        raise ValueError("tolerances must be finite and positive")
    n_raw = _v3(plane_normal)
    n_norm = norm(n_raw)
    if n_norm <= tol:
        raise ValueError("plane normal must be nonzero")
    n = tuple(v/n_norm for v in n_raw)
    raw = tuple(_v3(v) for v in axis_samples)
    if len(raw) < 4:
        raise ValueError("at least three distinct samples plus closure are required")
    unit = []
    for v in raw:
        length = norm(v)
        if length <= tol:
            raise ValueError("contact-axis samples must be nonzero")
        u = tuple(x/length for x in v)
        if abs(dot(n, u)) > tol:
            raise ValueError("every contact axis must lie in the support plane")
        unit.append(u)
    if norm(tuple(unit[-1][i]-unit[0][i] for i in range(3))) > tol:
        raise ValueError("contact-axis path must be closed")
    total_angle = 0.0
    for a, b in zip(unit[:-1], unit[1:]):
        cosine = max(-1.0, min(1.0, dot(a, b)))
        sine = dot(n, cross(a, b))
        increment = atan2(sine, cosine)
        if abs(abs(increment)-pi) <= tol:
            raise ValueError("adjacent samples are antipodal; increase sampling density")
        total_angle += increment
    turns = total_angle/(2.0*pi)
    nearest = round(turns)
    if abs(turns-nearest) > integer_tol:
        raise ValueError("sampled path does not resolve to an integer winding number")
    return int(nearest)


def oloid_contact_axis_direction(theta: float, radius: float = 1.0) -> Vec3:
    """Return the unit ground-plane contact-segment direction from Kuleshov et al.

    The parameter includes the closed endpoints [-2pi/3, 2pi/3]. The
    direction is computed from the difference between the published ground
    contact trajectories. Its positive second component on the whole domain
    gives the zero-winding result proved in the research theory document.
    """
    theta, radius = float(theta), float(radius)
    limit = 2.0*pi/3.0
    if not isfinite(theta) or not isfinite(radius) or radius <= 0.0:
        raise ValueError("theta must be finite and radius must be finite and positive")
    if theta < -limit-1e-12 or theta > limit+1e-12:
        raise ValueError("theta must lie in [-2pi/3, 2pi/3]")
    half = theta/2.0
    c_half, s_half = cos(half), sin(half)
    c = cos(theta)
    root = sqrt(max(0.0, 1.0+2.0*c))
    factor = 2.0*radius*sqrt(3.0)/9.0
    dx = -2.0*factor*s_half*root*(2.0+c)/(1.0+c)
    u = s_half*s_half
    dy = radius*sqrt(3.0)/9.0*(7.0+2.0/(1.0-u)-8.0*u)
    length = sqrt(dx*dx+dy*dy)
    if length <= 0.0:
        raise ArithmeticError("published contact segment unexpectedly has zero length")
    return (dx/length, dy/length, 0.0)


def certified_contact_axis_winding_number(
    axis_samples: Iterable[Iterable[float]],
    sample_times: Iterable[float],
    *,
    max_angular_speed: float,
    plane_normal: Iterable[float] = (0.0, 0.0, 1.0),
    tol: float = 1e-7,
    integer_tol: float = 1e-5,
) -> int:
    """Certify continuous-path winding, conditional on a genuine speed bound.

    The caller must supply a proven global bound ||a_dot|| <= L for the
    underlying continuous unit-vector path and the actual sample times.
    The path is assumed continuous, closed, and contained in the plane
    orthogonal to plane_normal. Every interval must satisfy L*dt < pi/2.
    Then the true subarc and its shortest great-circle chord lie in the same
    open hemisphere centred at the first sample; geodesic interpolation
    supplies a homotopy between them. The polygonal winding therefore equals
    the continuous path winding.

    This function checks the numerical sampling inequality, not the truth of
    the caller's derivative bound or that the samples came from the claimed
    continuous path. Without an independently justified bound, use
    contact_axis_winding_number only as a polygonal-sample descriptor.
    """
    from math import pi

    speed = float(max_angular_speed)
    if not isfinite(speed) or speed < 0.0:
        raise ValueError("max_angular_speed must be finite and nonnegative")
    samples = tuple(axis_samples)
    times = tuple(float(t) for t in sample_times)
    if len(times) != len(samples):
        raise ValueError("sample_times and axis_samples must have equal length")
    if len(times) < 4 or not all(isfinite(t) for t in times):
        raise ValueError("at least four finite sample times are required")
    intervals = tuple(times[i+1] - times[i] for i in range(len(times)-1))
    if any(dt <= 0.0 for dt in intervals):
        raise ValueError("sample_times must be strictly increasing")
    if any(speed * dt >= pi/2.0 for dt in intervals):
        raise ValueError(
            "sampling bound is insufficient: max angular travel per interval "
            "must be strictly less than pi/2"
        )
    return contact_axis_winding_number(
        samples, plane_normal=plane_normal, tol=tol, integer_tol=integer_tol
    )
