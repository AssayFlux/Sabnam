import pytest
from sabnam.algebra import (
    SIGMA_X, SIGMA_Y, SIGMA_Z, determinant, from_pauli, frobenius_norm,
    is_unitary, multiply, to_pauli, trace,
)
from sabnam.transport import (
    constant_angular_velocity_transport, inverse_transport_matrix,
    su2_from_rotation_vector, transport_matrix,
)

def close_matrix(a, b, tol=1e-10):
    return all(abs(a[i][j]-b[i][j]) < tol for i in range(2) for j in range(2))

def test_pauli_decomposition_reconstructs_arbitrary_matrix():
    x = ((1+2j, 3-4j), (-2+0.5j, 7-1j))
    a, w = to_pauli(x)
    assert close_matrix(from_pauli(a, w), x)

def test_pauli_commutator_identity():
    xy = multiply(SIGMA_X, SIGMA_Y)
    yx = multiply(SIGMA_Y, SIGMA_X)
    lhs = tuple(tuple(xy[i][j]-yx[i][j] for j in range(2)) for i in range(2))
    rhs = tuple(tuple(2j*SIGMA_Z[i][j] for j in range(2)) for i in range(2))
    assert close_matrix(lhs, rhs)

@pytest.mark.parametrize("r", [(0,0,0), (3.141592653589793,0,0), (0.2,-0.7,1.1)])
def test_su2_exponential_is_unitary(r):
    u = su2_from_rotation_vector(r)
    assert is_unitary(u)
    assert determinant(u) == pytest.approx(1+0j)

def test_transport_inverse_and_invariants():
    x = from_pauli(0.3+0.2j, (1+1j, -0.5j, 2))
    u = su2_from_rotation_vector((0.3,-1.2,0.7))
    y = transport_matrix(x, u)
    assert close_matrix(inverse_transport_matrix(y, u), x)
    assert trace(y) == pytest.approx(trace(x))
    assert determinant(y) == pytest.approx(determinant(x))
    assert frobenius_norm(y) == pytest.approx(frobenius_norm(x))

def test_constant_velocity_forward_backward():
    x = from_pauli(1, (0.3,0.4,-0.9))
    y = constant_angular_velocity_transport(x, (0.2,-0.4,0.8), 1.7)
    z = constant_angular_velocity_transport(y, (0.2,-0.4,0.8), -1.7)
    assert close_matrix(z, x)

def test_noncommuting_lift_composition_uses_chronological_left_product():
    from sabnam.transport import compose_lifts

    x = from_pauli(0.0, (1.0, 0.0, 0.0))
    first = su2_from_rotation_vector((0.73, 0.0, 0.0))
    second = su2_from_rotation_vector((0.0, -1.11, 0.0))

    sequential = transport_matrix(transport_matrix(x, first), second)
    chronological = transport_matrix(x, compose_lifts(first, second))
    reversed_order = transport_matrix(x, compose_lifts(second, first))

    assert close_matrix(chronological, sequential)
    assert not close_matrix(chronological, reversed_order, tol=1e-7)


def test_spinor_lift_retains_the_two_to_one_central_sign():
    from sabnam.algebra import I2

    one_turn = su2_from_rotation_vector((2.0 * 3.141592653589793, 0.0, 0.0))
    two_turns = su2_from_rotation_vector((4.0 * 3.141592653589793, 0.0, 0.0))
    minus_identity = tuple(tuple(-I2[i][j] for j in range(2)) for i in range(2))

    assert close_matrix(one_turn, minus_identity)
    assert close_matrix(two_turns, I2)
