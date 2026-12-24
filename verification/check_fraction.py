"""Finite tests for proportional protected memory. Run directly with NumPy."""
from fractions import Fraction as Q

import numpy as np


def complementary(n, d, nu):
    """Return pairs of tag matrices before and after excluding equal sites."""
    frequency = np.arange(n)
    u = np.exp(2j * np.pi * np.outer(frequency, frequency) / n) / np.sqrt(n)
    start = d
    tags = []
    while start < n:
        length = 1 << ((n - start).bit_length() - 1)
        f = g = np.ones(1)
        while len(f) < length:
            f, g = np.r_[f, g], np.r_[f, -g]
        block = u[:, start:start + length]
        for signs in (f, g):
            tags.append((block * signs) @ block.T)
        start += length
    a = np.array(tags) * np.sqrt(nu / (2 * (n - d)))
    c = a.copy()
    c[:, frequency, frequency] = 0
    c *= np.sqrt(n / (n - 1))
    return u[:, :d].T, a, c


def gram(columns):
    return columns.conj().T @ columns


def close(x, y):
    np.testing.assert_allclose(x, y, atol=2e-12, rtol=0)


def verify_blocks(n, d, nu):
    v, a, c = complementary(n, d, nu)
    eye = np.eye(n)
    assert len(c) == 2 * (n - d).bit_count()
    assert d + len(c) <= n
    close(a, a.transpose(0, 2, 1))
    close(gram(v) @ gram(v), gram(v))
    target = nu / (n - d) * (eye - gram(v))
    close(gram(a.reshape(-1, n)), target)
    close(np.sum(abs(a)**2, axis=0), np.full((n, n), nu / n**2))
    close(np.sum(abs(c)**2, axis=0), nu * (1 - eye) / (n * (n - 1)))
    correction = np.linalg.norm(gram(c.reshape(-1, n)) - target)
    # Triangle bound from the three terms in the diagonal deletion.
    scale = n / (n - 1)
    bound = scale * (2 * nu / np.sqrt((n - d) * n) + nu / n**1.5)
    bound += (scale - 1) * nu / np.sqrt(n - d)
    assert correction <= bound + 2e-12
    return d + len(c)


def physical_test(n, d, nu, gamma):
    """Act with each site on hole masks and apply a polar readout by SVD."""
    v, _, c = complementary(n, d, nu)
    mu = 0.25
    mass = mu - nu
    v *= np.sqrt(mass / d)
    m = len(c)
    state = np.zeros((1 << n, m + d), complex)
    state[0, 0] = np.sqrt(1 - mass - nu / 2)
    for i in range(n):
        state[1 << i, m:] = v[:, i]
        for j in range(i):
            state[(1 << i) | (1 << j), :m] = c[:, i, j]
    close(np.vdot(state, state), 1)
    jumps = np.zeros((*state.shape, n), complex)
    no_jumps = np.zeros_like(jumps)
    t = np.sqrt(1 - gamma)
    for mask in range(1 << n):
        for i in range(n):
            bit = 1 << i
            if mask & bit:
                no_jumps[mask, :, i] = state[mask]
            else:
                no_jumps[mask, :, i] = t * state[mask]
                jumps[mask | bit, :, i] = np.sqrt(gamma) * state[mask]
    for mask in range(1 << n):
        label = (np.arange(m + d) >= m)
        flag = (mask.bit_count() % 2) ^ label
        close(jumps[mask, flag == 0], 0)
        close(no_jumps[mask, flag == 1], 0)
    y, z = [b.reshape(-1, n) for b in (no_jumps, jumps)]
    eye = np.eye(n)
    b = gram(v) + gram(c.reshape(-1, n))
    close(gram(z), gamma * ((1 - 2 * mu / n) * eye + b.T))
    joint = mu / n * eye + nu / (n * (n - 1)) * (1 - eye)
    close(gram(y), t*t + 2*t*(1-t)*mu/n + (1-t)**2 * joint)
    close(y.conj().T @ z, 0)
    close(np.diag(gram(z) + gram(y)), 1)
    success = 0.0
    for cols in (y, z):
        left, _, right = np.linalg.svd(cols, full_matrices=False)
        overlap = (left @ right).conj().T @ cols
        success += np.mean(abs(np.diag(overlap))**2)
    u = np.sqrt(t*t + 2*t*(1-t)*mu/n + (1-t)**2*(mu+nu)/n**2)
    trans = np.sqrt((1 - 1/n) * (mu - (mu + nu)/n))
    vals, vec = np.linalg.eigh((1 - 2 * mu/n) * eye + b.T)
    root = (vec * np.sqrt(vals)) @ vec.conj().T
    off = root - np.diag(np.diag(root))
    predicted = (u + (1-t)*trans)**2/n + gamma*(1 - mu/n)
    close(success, predicted - gamma * np.linalg.norm(off)**2 / n)
    return success


def frontier(alpha, expected):
    """Evaluate the variational minimum with exact rational arithmetic."""
    beta = 1 - alpha
    nu = max(Q(0), beta * (Q(1, 4) - 2*alpha))
    weight = Q(1, 4) - nu
    direct = nu + (weight**2/alpha + nu**2/beta - Q(1, 16))/4
    assert direct == expected
    slope = 1 - (beta/4 - nu)/(2*alpha*beta)
    assert slope == 0 if nu > 0 else slope >= 0
    return nu


if __name__ == "__main__":
    cases = [(9, 1), (19, 4), (64, 3), (101, 6), (128, 9)]
    for size, singles in cases:
        labels = verify_blocks(size, singles, 0.12)
        print(f"N={size}, d={singles}, total protected labels used={labels}")
    for alpha, expected in [(Q(1, 16), Q(45, 256)), (Q(1, 8), Q(7, 64)),
                            (Q(1, 4), Q(3, 64)), (Q(1, 2), Q(1, 64))]:
        print(f"fraction {alpha}, pair moment {frontier(alpha, expected)}, cost {expected}")
    for size, singles in [(6, 1), (8, 2), (9, 1)]:
        for strength in [0.15, 0.64, 0.9]:
            score = physical_test(size, singles, 15/128, strength)
            print(f"N={size}, d={singles}, damping={strength}, score={score:.10f}")
