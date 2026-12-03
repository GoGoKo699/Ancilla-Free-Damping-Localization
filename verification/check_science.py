"""Check the damping-localization circuits and success formulas on small arrays."""

from math import sqrt

import numpy as np
from numpy.testing import assert_allclose


TWO_HOLE_WEIGHT = 1 / 8


def rotate_basis(state, bitmask, first, second, cosine, sine):
    """Apply [[c,s],[-s,c]] to two local basis states for all other bits."""
    free = np.flatnonzero((np.arange(state.size) & bitmask) == 0)
    first_indices = free | first
    second_indices = free | second
    first_amplitudes = state[first_indices]
    second_amplitudes = state[second_indices]
    state[first_indices] = cosine * first_amplitudes + sine * second_amplitudes
    state[second_indices] = -sine * first_amplitudes + cosine * second_amplitudes


def combine_hole_amplitudes(state, sites, inverse=False):
    """Map the uniform one-hole vector to the first site, or undo that map."""
    reference = 1 << sites[0]
    steps = range(1, len(sites))
    if inverse:
        steps = reversed(steps)
    for step in steps:
        other = 1 << sites[step]
        cosine = sqrt(step / (step + 1))
        sine = sqrt(1 / (step + 1))
        rotate_basis(
            state, reference | other, reference, other, cosine, -sine if inverse else sine
        )


def apply_pair_phases(state, half_size, inverse=False):
    basis = np.arange(state.size)
    sign = -1 if inverse else 1
    for left in range(half_size):
        for right in range(half_size):
            pair = (1 << left) | (1 << (half_size + right))
            phase = np.exp(sign * 2j * np.pi * left * right / half_size)
            state[(basis & pair) == pair] *= phase


def prepare_probe(half_size):
    state = np.zeros(2 ** (2 * half_size), dtype=complex)
    state[0] = sqrt(1 - TWO_HOLE_WEIGHT)
    state[1 | (1 << half_size)] = sqrt(TWO_HOLE_WEIGHT)
    combine_hole_amplitudes(state, range(half_size), inverse=True)
    combine_hole_amplitudes(state, range(half_size, 2 * half_size), inverse=True)
    apply_pair_phases(state, half_size)
    return state


def damping_branches(state, site, gamma):
    hole_bit = 1 << site
    basis = np.arange(state.size)
    excited_indices = basis[(basis & hole_bit) == 0]
    no_jump = state.copy()
    no_jump[excited_indices] *= sqrt(1 - gamma)
    jumped = np.zeros_like(state)
    jumped[excited_indices | hole_bit] = sqrt(gamma) * state[excited_indices]
    return no_jump, jumped


def apply_cnot(state, control, target):
    control_bit = 1 << control
    target_bit = 1 << target
    basis = np.arange(state.size)
    targets = basis ^ np.where((basis & control_bit) != 0, target_bit, 0)
    return state[targets]


def decode_even_branch(state, half_size, t):
    """Implement the no-jump readout using the same circuit for every site."""
    decoded = state.copy()
    left_sites = range(half_size)
    right_sites = range(half_size, 2 * half_size)
    left_reference = 1
    right_reference = 1 << half_size
    references = left_reference | right_reference

    apply_pair_phases(decoded, half_size, inverse=True)
    combine_hole_amplitudes(decoded, left_sites)
    combine_hole_amplitudes(decoded, right_sites)

    vacuum = t * sqrt(1 - TWO_HOLE_WEIGHT)
    two_references = sqrt(TWO_HOLE_WEIGHT) * (t + (1 - t) / half_size)
    norm = np.hypot(vacuum, two_references)
    rotate_basis(decoded, references, 0, references, two_references / norm, -vacuum / norm)

    for site in left_sites[1:]:
        decoded = apply_cnot(decoded, site, half_size)
    for site in right_sites[1:]:
        decoded = apply_cnot(decoded, site, 0)

    rotate_basis(decoded, references, references, left_reference, 0, -1)
    balanced = 1 / sqrt(2)
    rotate_basis(decoded, references, left_reference, right_reference, balanced, -balanced)
    combine_hole_amplitudes(decoded, left_sites, inverse=True)
    combine_hole_amplitudes(decoded, right_sites, inverse=True)
    return decoded


def half_outcomes(jumped, half_size, measured_offset, transform):
    """Condition on measurement of the even half and decode the one-hole half."""
    outcomes = np.zeros(2 * half_size)
    measured_sites = range(measured_offset, measured_offset + half_size)
    other_offset = half_size - measured_offset
    other_bits = 1 << np.arange(other_offset, other_offset + half_size)
    for measured in range(2**half_size):
        count = measured.bit_count()
        if count not in (0, 2):
            continue
        amplitudes = jumped[(measured << measured_offset) | other_bits]
        if count == 0:
            outcomes[other_offset : other_offset + half_size] += np.abs(amplitudes) ** 2
            continue

        # The inverse Fourier transform returns the original address in the
        # measured half. Its other occupied site is the added hole.
        address_probabilities = np.abs(transform @ amplitudes) ** 2
        for address, probability in enumerate(address_probabilities):
            if measured & (1 << address):
                remaining_bit = measured ^ (1 << address)
                location = measured_offset + remaining_bit.bit_length() - 1
                assert location in measured_sites
                outcomes[location] += probability
            else:
                assert_allclose(probability, 0, atol=1e-14)
    return outcomes


def decode_odd_branch(jumped, half_size):
    addresses = np.arange(half_size)
    inverse_fourier = np.exp(
        -2j * np.pi * np.outer(addresses, addresses) / half_size
    ) / sqrt(half_size)
    # The half-parity projections are enforced by which basis coordinates
    # enter each term, so interference within a projection is preserved.
    return half_outcomes(jumped, half_size, 0, inverse_fourier) + half_outcomes(
        jumped, half_size, half_size, inverse_fourier
    )


def expected_even_score(n, gamma):
    t = sqrt(1 - gamma)
    a = 1 - t
    q = TWO_HOLE_WEIGHT
    center = n * t**2 + 4 * t * a * q + 4 * a**2 * q / n
    wing = 2 * a**2 * q / n
    return gamma * (1 - 2 * q / n) + ((sqrt(center) + (n - 2) * sqrt(wing)) / n) ** 2


def assisted_score(n, gamma):
    t = sqrt(1 - gamma)
    return gamma + t**2 * (1 + t) / (2 * n * t + 1 - t)


def check_circuit(half_size, gamma):
    n = 2 * half_size
    t = sqrt(1 - gamma)
    state = prepare_probe(half_size)
    assert_allclose(np.linalg.norm(state), 1)

    expected = np.zeros_like(state)
    expected[0] = sqrt(1 - TWO_HOLE_WEIGHT)
    for left in range(half_size):
        for right in range(half_size):
            pair = (1 << left) | (1 << (half_size + right))
            expected[pair] = (
                sqrt(TWO_HOLE_WEIGHT)
                * np.exp(2j * np.pi * left * right / half_size)
                / half_size
            )
    assert_allclose(state, expected, atol=1e-14)

    branches = [damping_branches(state, site, gamma) for site in range(n)]
    no_jump, jumped = (np.column_stack(part) for part in zip(*branches))
    assert_allclose(jumped.conj().T @ no_jump, 0, atol=1e-14)
    jump_probability = gamma * (1 - TWO_HOLE_WEIGHT / half_size)
    assert_allclose(jumped.conj().T @ jumped, jump_probability * np.eye(n), atol=1e-14)

    one_hole_indices = 1 << np.arange(n)
    even_columns = np.column_stack(
        [decode_even_branch(no_jump[:, site], half_size, t) for site in range(n)]
    )
    outside_one_hole = np.ones(state.size, dtype=bool)
    outside_one_hole[one_hole_indices] = False
    assert_allclose(even_columns[outside_one_hole, :], 0, atol=1e-14)
    readout_amplitudes = even_columns[one_hole_indices, :]

    # A positive square root is unique. This checks the complete amplitude
    # matrix, including the off-diagonal elements and its rank deficiency.
    assert_allclose(readout_amplitudes, readout_amplitudes.conj().T, atol=1e-14)
    assert np.min(np.linalg.eigvalsh(readout_amplitudes)) > -1e-13
    assert_allclose(readout_amplitudes @ readout_amplitudes, no_jump.conj().T @ no_jump)

    score_by_site = np.square(np.abs(np.diag(readout_amplitudes)))
    for site in range(n):
        outcomes = decode_odd_branch(jumped[:, site], half_size)
        expected_outcomes = np.zeros(n)
        expected_outcomes[site] = jump_probability
        assert_allclose(outcomes, expected_outcomes, atol=1e-14)
        score_by_site[site] += outcomes[site]
    assert_allclose(score_by_site, expected_even_score(n, gamma), atol=1e-13)
    assert np.mean(score_by_site) <= assisted_score(n, gamma) + 1e-13
    return score_by_site


def check_spectator(half_size, gamma, even_scores):
    """A separate excited spectator labels its own jump before array decoding."""
    even_probe = prepare_probe(half_size)
    probe = np.concatenate([even_probe, np.zeros_like(even_probe)])
    n = 2 * half_size + 1
    for site in range(n - 1):
        no_jump, jumped = damping_branches(probe, site, gamma)
        assert_allclose(no_jump[even_probe.size :], 0)
        assert_allclose(jumped[even_probe.size :], 0)

    no_jump, jumped = damping_branches(probe, n - 1, gamma)
    assert_allclose(jumped[: even_probe.size], 0)
    assert_allclose(no_jump[even_probe.size :], 0)
    spectator_score = np.linalg.norm(jumped) ** 2
    assert_allclose(spectator_score, gamma)
    score = (sum(even_scores) + spectator_score) / n
    assert_allclose(score, ((n - 1) * expected_even_score(n - 1, gamma) + gamma) / n)
    assert score <= assisted_score(n, gamma) + 1e-13


def check_assisted_formula(n, gamma):
    t = sqrt(1 - gamma)
    a = 1 - t
    mu = t / (4 * t + 2 * a / n)
    no_jump_states = np.zeros((n + 1, n))
    no_jump_states[0, :] = t * sqrt(1 - mu)
    no_jump_states[1:, :] = sqrt(mu / n) * (t * np.ones((n, n)) + a * np.eye(n))

    gram = no_jump_states.T @ no_jump_states
    assert_allclose(np.diag(gram), gram[0, 0])
    assert_allclose(gram[~np.eye(n, dtype=bool)], gram[0, 1])
    uniform = np.ones(n) / sqrt(n)
    difference = np.zeros(n)
    difference[:2] = (1 / sqrt(2), -1 / sqrt(2))
    # Norms of signal vectors avoid extracting tiny Gram eigenvalues
    # from a matrix with a much larger eigenvalue in the uniform direction.
    center_root = np.linalg.norm(no_jump_states @ uniform)
    wing_root = np.linalg.norm(no_jump_states @ difference)
    assert_allclose(center_root / wing_root, 1 + 2 * n * t / a)
    square_root_score = ((center_root + (n - 1) * wing_root) / n) ** 2
    assert_allclose(gamma * (1 - mu / n) + square_root_score, assisted_score(n, gamma))

    # The symmetric moment upper bound decreases with nu at fixed mu.
    # Relax its second factorial moment to zero and sample the remaining
    # variable over its full interval, including unphysical pairs (mu, 0).
    moment = np.linspace(0, n, 513)
    center = n * t**2 + 2 * t * a * moment + a**2 * moment / n
    wing = a**2 * moment / n
    result = gamma * (1 - moment / n) + (
        (np.sqrt(center) + (n - 1) * np.sqrt(wing)) / n
    ) ** 2
    assert np.max(result) <= assisted_score(n, gamma) + 1e-13


def main():
    damping_probabilities = (0.01, 0.25, 0.5, 0.85, 0.99)
    for gamma in damping_probabilities:
        for half_size in (2, 3, 4, 5, 6):
            even_scores = check_circuit(half_size, gamma)
            check_spectator(half_size, gamma, even_scores)
        for n in (3, 4, 5, 8, 31, 257):
            check_assisted_formula(n, gamma)

        t = sqrt(1 - gamma)
        n = 2**18
        coefficient = t * (1 + t) / 2
        assert_allclose(n * (expected_even_score(n, gamma) - gamma), coefficient, atol=1e-5)
        assert_allclose(n * (assisted_score(n, gamma) - gamma), coefficient, atol=1e-5)

    print("Verified 25 Fourier circuits, 25 odd-array extensions and 30 assisted scores.")


if __name__ == "__main__":
    main()
