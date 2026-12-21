"""Finite checks of the protected-dimension bounds and receiver."""
from math import sqrt

import numpy as np
from numpy.testing import assert_allclose


def close(left, right):
    assert_allclose(left, right, rtol=2e-11, atol=2e-12)


def norm2(vector):
    return np.vdot(vector, vector).real


def assisted(n, gamma):
    t = sqrt(1 - gamma)
    return gamma + t**2 * (1 + t) / (1 - t + 2 * n * t)


def arrays(state, n):
    """Hole masks on physical qubits. Flatten the tag index last."""
    mask = (np.arange(1 << n)[None, :] >> np.arange(n)[:, None]) % 2 == 1
    h = (state[None, :, :] * mask[:, :, None]).reshape(n, -1)
    insert = np.zeros((n, *state.shape), complex)
    remove = np.zeros_like(insert)
    for i, occupied in enumerate(mask):
        insert[i, occupied] = state[~occupied]
        remove[i, ~occupied] = state[occupied]
    z = insert.reshape(n, -1).T
    w = remove.reshape(n, -1).T
    p = np.sum(abs(h)**2, axis=1)
    b = w.conj().T @ w
    close(z.conj().T @ z, np.eye(n) - 2 * np.diag(p) + b.T)
    v = state[1 << np.arange(n)].T
    assert np.linalg.eigvalsh(b - v.conj().T @ v)[0] >= -2e-12
    return h, z, p, b, v


def check_loss(n, r, gamma, rng):
    """Asymmetric full-support input and a single random projective readout."""
    t = sqrt(1 - gamma)
    a = 1 - t
    c = a / (2 * t)

    def random_complex(*shape):
        return rng.normal(size=shape) + 1j * rng.normal(size=shape)

    state = random_complex(1 << n, r)
    state /= np.linalg.norm(state)
    h, z, p, bgram, v = arrays(state, n)
    mu = sum(p)
    nu = norm2(h.sum(0)) - mu
    size = state.size
    # Rotate all signals to a common basis, then group rows into reports.
    rotation = np.linalg.qr(random_complex(size, size))[0]
    psi = rotation @ state.flatten()
    h = rotation @ h.T
    z = rotation @ z
    mask = np.arange(size)[:, None] % n == np.arange(n)
    b = h - mask * psi[:, None] / 2
    e = b.sum(1)
    delta = b - (1 + c * mask) * e[:, None] / (n + c)
    defect = 2 * t * a * norm2(delta * mask) + gamma * norm2(delta * ~mask)
    leakage = norm2(z * ~mask)
    score = (norm2(mask * (t * psi[:, None] + a * h)) + gamma * norm2(mask * z)) / n
    close(n * (assisted(n, gamma) - score), gamma * nu / (n + c) + defect + gamma * leakage)
    close(norm2(e), nu + 0.25)
    predicted = (
        (0.5 - mu) / (n + c)
        + (2 + c) * (mask.T @ (psi.conj() * e)).real / (n + c)
        + 2 * np.sum(abs(b)**2, axis=0)
        + ((2 * mask - 1) * psi.conj()[:, None] * delta).sum(0).real
    )
    close(p, predicted)
    assert np.linalg.norm(bgram - np.diag(p)) <= 2 * sqrt(leakage) + leakage + 2e-12
    # Vacuum overlap and discarded trace in the rank-(r-1) obstruction.
    vacuum = state[0]
    overlap = v.conj().T @ vacuum
    assert norm2(z.conj().T @ psi - overlap.conj()) <= nu + 2e-12
    vac_removed = v - np.outer(vacuum, overlap.conj()) / norm2(vacuum)
    close(norm2(v) - norm2(vac_removed), norm2(overlap) / norm2(vacuum))
    assert np.linalg.matrix_rank(vac_removed, tol=1e-11) <= r - 1
    k = n + 1 - r
    assert norm2(vac_removed) <= sum(sorted(p)[k:]) + sqrt(k) * np.linalg.norm(
        bgram - np.diag(p)
    ) + 2e-12


def fourier(n):
    return np.exp(2j * np.pi * np.outer(np.arange(n), np.arange(n)) / n)


def probe(n, d, x):
    """d tag directions orthogonal to tag zero. State uses physical hole masks."""
    assert 0 <= d <= n and 0 <= x <= 1 and (d > 0 or x == 0)
    mu = 0.25
    state = np.zeros((1 << n, d + 1), complex)
    state[0, 0] = sqrt(1 - x * mu - (1 - x) * mu / 2)
    f = fourier(n)
    for i in range(n):
        if d:
            state[1 << i, 1:] = f[i, :d] * sqrt(x * mu / (n * d))
        for j in range(i):
            state[(1 << i) + (1 << j), 0] = f[i, j] * sqrt((1 - x) * mu / (n * (n - 1)))
    close(norm2(state), 1)
    return state


def predicted_jump(n, d, x):
    """Closed Gram formula independent of the state-vector computation."""
    f = fourier(n)
    pairs = f - np.diag(np.diag(f))
    eye = np.eye(n)
    q = (pairs @ pairs.conj().T - (n - 1) * eye) * (1 - x) / (4 * n * (n - 1))
    assert np.max(abs(q)) <= (1 - x) / (2 * n * (n - 1)) + 2e-12
    gram = (1 - 1 / (4 * n)) * eye + q
    if d:
        frame = f[:d] / sqrt(d)
        gram += x / (4 * n) * (frame.T @ frame.conj() - eye)
    return gram


def no_jump_score(n, x, gamma):
    t = sqrt(1 - gamma)
    a = 1 - t
    mu, nu = 0.25, (1 - x) / 4
    u = sqrt(t**2 + 2 * t * a * mu / n + a**2 * (mu + nu) / n**2)
    b = sqrt(1 - 1 / n)
    rad = sqrt(mu - (mu + nu) / n)
    return (u + a * b * rad)**2 / n


def readout(columns):
    """Apply the polar isometry on the signal support, even if rank deficient."""
    left, s, right = np.linalg.svd(columns, full_matrices=False)
    keep = s > 1e-12
    decoder = right[keep].conj().T @ left[:, keep].conj().T
    amplitudes = decoder @ columns
    close(amplitudes.conj().T @ amplitudes, columns.conj().T @ columns)
    close(amplitudes, amplitudes.conj().T)
    assert np.linalg.eigvalsh(amplitudes)[0] >= -2e-12
    return amplitudes


def check_receiver(n, d, x, gamma):
    state = probe(n, d, x)
    h, z, p, _, _ = arrays(state, n)
    t = sqrt(1 - gamma)
    s = t * state.reshape(-1, 1) + (1 - t) * h.T
    close(p, np.full(n, 1 / (4 * n)))
    odd = np.array([mask.bit_count() % 2 == 1 for mask in range(1 << n)])
    sector = (odd[:, None] ^ (np.arange(d + 1) > 0)).flatten()
    close(s[sector], 0)
    close(z[~sector], 0)
    close(z.conj().T @ z, predicted_jump(n, d, x))
    no_jump, jump = readout(s), readout(z)
    close(np.diag(no_jump).real**2, no_jump_score(n, x, gamma))
    leakage = norm2(jump - np.diag(np.diag(jump)))
    g = 1 - 1 / (4 * n)
    assert leakage <= norm2(z.conj().T @ z - g * np.eye(n)) / g + 2e-12
    actual = (norm2(np.diag(no_jump)) + norm2(np.diag(jump)) * gamma) / n
    close(actual, no_jump_score(n, x, gamma) + gamma * (g - leakage / n))
    assert actual <= assisted(n, gamma) + 2e-12
    return actual


def scaled_gap(n, d, x, gamma):
    """Use the N by N Gram matrix only. Return N²(P* - P)/γ."""
    gram = predicted_jump(n, d, x)
    w, v = np.linalg.eigh(gram)
    diagonal = abs(v)**2 @ np.sqrt(w)
    score = no_jump_score(n, x, gamma) + gamma * np.mean(diagonal**2)
    return float((assisted(n, gamma) - score) * n**2 / gamma)


def main():
    rng = np.random.default_rng(91107)
    cases = receivers = 0
    for n in range(2, 7):
        for r in (1, 2, n, n + 1):
            for gamma in (0.0001, 0.15, 0.5, 0.997):
                check_loss(n, r, gamma, rng)
                cases += 1
                for x in ((0.0, 0.3, 1.0) if r > 1 else (0.0,)):
                    check_receiver(n, r - 1, x, gamma)
                    receivers += 1
    print(f"Verified {cases} loss identities and {receivers} receiver cases.")
    for d, x in ((0, 0), (4, 1)):
        score = check_receiver(8, d, x, 0.5)
        print(f"N=8, gamma=0.5, r={d+1}, x={x}, success={score:.8f}")
    for alpha, x in ((0, 0), (0.0625, 0.5), (0.125, 1), (0.5, 1)):
        target = (1 - x) / 4 + (x**2 * (1 / alpha - 1) / 64 if alpha else 0)
        gaps = [scaled_gap(n, int(alpha*n), x, 0.5) for n in (32, 128, 256)]
        print(f"d/N={alpha:g}, x={x:g}, scaled gaps {gaps}, limit {target:.6f}")
        assert abs(gaps[-1] - target) < 0.003
    # One omitted tag gives a signal at the finer N^-3 scale.
    for n in (32, 128, 256):
        value = n * scaled_gap(n, n - 1, 1, 0.5)
        assert 0.01 < value < 0.2


if __name__ == "__main__":
    main()
