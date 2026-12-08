"""SABNAM: Spatial Algebra and Bidirectional Nonlinear Analytical Mechanics.

The numerical reference modules are not cryptographic implementations.
"""
from .complex_flow import complex_rotation, inverse_complex_rotation
from .integration import (AdaptiveStatistics, AdaptiveTrajectory, RefinementResult, integrate_compliant_contacts_adaptive, compliant_contact_refinement_study)
from .rigid_impact import (ImpactContact, ImpactResult, resolve_frictionless_simultaneous_impact)
from .algebra import (
    I2, SIGMA_X, SIGMA_Y, SIGMA_Z, add, commutator, dagger, determinant,
    frobenius_norm, from_pauli, is_unitary, matrix2, multiply, pauli_vector,
    scale, to_pauli, trace,
)
from .transport import (
    compose_lifts, constant_angular_velocity_transport,
    inverse_transport_matrix, su2_from_rotation_vector, transport_matrix,
)
from .rolling import OloidContactFace, OloidRollingConstraint, OloidContactParameterization, OloidContactTrajectories, classify_oloid_contact_face, oloid_rolling_constraint, oloid_contact_parameterization, oloid_contact_trajectories, contact_axis_winding_number, certified_contact_axis_winding_number, oloid_contact_axis_direction
from .dynamics import (ContactWrench, NewtonEulerAcceleration, contact_wrench, newton_euler_acceleration, sticking_contact_residual, oloid_two_lamina_inertia_tensor, oloid_reduced_mass_coefficient, oloid_reduced_mass_derivative, oloid_reduced_potential_energy, oloid_reduced_acceleration, OloidReducedTrajectory, integrate_oloid_reduced, oloid_homogeneous_solid_inertia_tensor, oloid_solid_reduced_mass_coefficient, oloid_solid_reduced_mass_derivative, oloid_solid_reduced_acceleration, integrate_oloid_solid_reduced, OloidContactReaction, oloid_two_contact_reactions, OloidPoseTrajectory, integrate_oloid_pose, oloid_endpoint_regularized_metric, oloid_endpoint_regularized_metric_derivative, oloid_endpoint_regularized_rhs, OloidExtendedContactFrame, oloid_extended_contact_frame, oloid_extended_angular_velocity_body, OloidExtendedReducedTrajectory, integrate_oloid_extended_reduced, OloidExtendedPoseTrajectory, integrate_oloid_extended_pose, oloid_extended_two_contact_reactions, oloid_extended_contact_axis_turning_density, OloidUnilateralSpeedInterval, oloid_extended_unilateral_speed_interval)
from .geometry import (
    ContactGeometry, OloidSupport, RollingKinematics, contact_geometry, no_slip_linear_velocity, no_slip_residual, oloid_no_slip_linear_velocity, oloid_rolling_kinematics, world_contact_generators,
    oloid_support_minimum,
)

__all__ = [
    "complex_rotation", "inverse_complex_rotation",
    "AdaptiveStatistics", "AdaptiveTrajectory", "RefinementResult",
    "integrate_compliant_contacts_adaptive", "compliant_contact_refinement_study",
    "ImpactContact", "ImpactResult", "resolve_frictionless_simultaneous_impact",
    "ContactWrench", "NewtonEulerAcceleration", "contact_wrench", "newton_euler_acceleration", "sticking_contact_residual",
    "oloid_two_lamina_inertia_tensor", "oloid_reduced_mass_coefficient", "oloid_reduced_mass_derivative", "oloid_reduced_potential_energy", "oloid_reduced_acceleration", "OloidReducedTrajectory", "integrate_oloid_reduced", "oloid_homogeneous_solid_inertia_tensor", "oloid_solid_reduced_mass_coefficient", "oloid_solid_reduced_mass_derivative", "oloid_solid_reduced_acceleration", "integrate_oloid_solid_reduced", "OloidContactReaction", "oloid_two_contact_reactions", "OloidPoseTrajectory", "integrate_oloid_pose", "oloid_endpoint_regularized_metric", "oloid_endpoint_regularized_metric_derivative", "oloid_endpoint_regularized_rhs", "OloidExtendedContactFrame", "oloid_extended_contact_frame", "oloid_extended_angular_velocity_body", "OloidExtendedReducedTrajectory", "integrate_oloid_extended_reduced", "OloidExtendedPoseTrajectory", "integrate_oloid_extended_pose", "oloid_extended_two_contact_reactions", "oloid_extended_contact_axis_turning_density", "OloidUnilateralSpeedInterval", "oloid_extended_unilateral_speed_interval",
    "I2", "SIGMA_X", "SIGMA_Y", "SIGMA_Z", "add", "commutator",
    "dagger", "determinant", "frobenius_norm", "from_pauli", "is_unitary",
    "matrix2", "multiply", "pauli_vector", "scale", "to_pauli", "trace",
    "compose_lifts", "constant_angular_velocity_transport",
    "inverse_transport_matrix", "su2_from_rotation_vector", "transport_matrix",
    "OloidContactFace", "OloidRollingConstraint", "OloidContactParameterization", "classify_oloid_contact_face", "oloid_rolling_constraint", "oloid_contact_parameterization", "OloidContactTrajectories", "oloid_contact_trajectories", "contact_axis_winding_number", "certified_contact_axis_winding_number", "oloid_contact_axis_direction",
    "ContactGeometry", "OloidSupport", "contact_geometry", "no_slip_residual",
    "oloid_support_minimum", "no_slip_linear_velocity", "oloid_no_slip_linear_velocity", "oloid_rolling_kinematics", "world_contact_generators", "RollingKinematics",
]
__version__ = "0.1.0"
