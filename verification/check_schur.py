"""Finite checks for the spin sampler, with direct Pauli-matrix projectors."""

from functools import lru_cache, reduce
from itertools import product
from math import comb, fsum, sqrt

import numpy as np
from scipy.stats import binom


PAULI = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
AXIS = np.array([2, -1, 3]) / sqrt(14)
TOL = 5e-12


def close(value, target):
    np.testing.assert_allclose(value, target, atol=TOL, rtol=0)


def bounded(value, limit):
    if not value <= limit + TOL:
        raise AssertionError(f"{value} exceeds {limit}")


def tensor(*args):
    return reduce(np.kron, args)


def rho(x):
    return (np.eye(2) + np.einsum("i,ijk->jk", x, PAULI)) / 2


def distance(a, b):
    return abs(np.linalg.eigvalsh(a - b)).sum() / 2


def tv(a, b):
    return abs(a - b).sum() / 2


@lru_cache(None)
def spin(d):
    """Construct total Pauli sums and their Casimir projectors in k order."""
    sums = np.array([
        sum(tensor(*(a if i == t else np.eye(2) for i in range(d)))
            for t in range(d))
        for a in PAULI
    ])
    vals, vecs = np.linalg.eigh(sum(a @ a for a in sums))
    sectors = []
    for m in range(d, -1, -2):  # m = twice the spin
        basis = vecs[:, abs(vals - m * (m + 2)) < TOL]
        sectors.append(basis @ basis.conj().T)
    close(sum(sectors), np.eye(2**d))
    return sums, np.array(sectors)


def direct_law(state, d):
    return np.einsum("kij,ji->k", spin(d)[1], state).real


def schur(n, p):
    def mass(k):
        copies = comb(n, k) - (comb(n, k - 1) if k else 0)
        return copies * fsum(p**l * (1 - p)**(n - l) for l in range(k, n - k + 1))
    return np.array([mass(k) for k in range(n // 2 + 1)])


def clipped(law):
    k = (len(law) - 1) // 2
    return np.r_[law[:k], law[k:].sum()]


def check_transfer():
    for n in range(1, 7):
        for p in (0, 0.01, 0.25, 0.49, 0.5):
            state = tensor(*([rho((1 - 2 * p) * AXIS)] * n))
            close(direct_law(state, n), schur(n, p))
    for n, missing in ((21, 1), (64, 3), (115, 7), (256, 13)):
        kept = n - missing
        j, k = np.arange(n + 1), np.arange(kept + 1)
        pad = binom.pmf(j[:, None] - k, missing, k / kept)
        for p in (0, 1 / n, 0.1, 0.25, 0.4, 0.49):
            target = schur(n, p)
            close(target.sum(), 1)
            full = binom.pmf(j, n, p)
            padded = pad @ binom.pmf(k, kept, p)
            bound = (sqrt(n) + 1) / (n * (1 - 2 * p))
            expanded = np.pad(target, (0, n + 1 - len(target)))
            bounded(tv(expanded, full), bound)
            bounded(tv(clipped(full), target), tv(expanded, full))
            bounded(tv(clipped(padded), target), bound + sqrt(missing / (2 * kept)))
    print("Spin projectors, 30 laws. Binomial transfer and padding, 24 laws.")


def directions(d):
    # Polar Gauss quadrature with equally spaced azimuths for exact first moments.
    nodes, weights = np.polynomial.legendre.leggauss(d + 1)
    for z, weight in zip(nodes, weights):
        for phase in np.arange(d + 2) * (2 * np.pi / (d + 2)):
            r = sqrt(1 - z**2)
            yield np.array([r * np.cos(phase), r * np.sin(phase), z]), weight / (2 * (d + 2))


def coherent_records(d):
    """Resolve joint highest weights, then rotate each coherent vector."""
    (sx, sy, sz), sectors = spin(d)
    for k, sector in enumerate(sectors):
        m = d - 2 * k
        indices = np.where(np.abs(sz.diagonal() - m) < TOL)[0]
        vals, vecs = np.linalg.eigh(sector[np.ix_(indices, indices)])
        for v in vecs[:, vals > 0.5].T:
            highest = np.zeros(2**d, complex)
            highest[indices] = v
            ladder = [highest]
            for l in range(1, m + 1):
                ladder.append((sx - 1j * sy) @ ladder[-1] / (2 * sqrt(l * (m - l + 1))))
            for u, weight in directions(d):
                a = sqrt((1 + u[2]) / 2)
                b = (u[0] + 1j * u[1]) / (2 * a)
                ket = sum(sqrt(comb(m, l)) * a**(m - l) * b**l * ladder[l]
                          for l in range(m + 1))
                close(np.vdot(ket, ket), 1)
                variance = np.linalg.norm(sz @ ket)**2 - abs(np.vdot(ket, sz @ ket))**2
                close(variance, m * (1 - u[2]**2))
                yield (m + 1) * weight, np.outer(ket, ket.conj()), (m + 2) * u


def check_block(d, x):
    records = list(coherent_records(d))
    close(sum(c * p for c, p, y in records), np.eye(2**d))
    for i in range(3):
        close(sum(c * p * y[i] for c, p, y in records), spin(d)[0][i])
    state = tensor(*([rho(x)] * d))
    vals, vecs = np.linalg.eigh(state)
    root = (vecs * np.sqrt(vals)) @ vecs.conj().T
    # Stack the two purifications one outcome at a time.
    left, right, law = [], [], []
    variance_sum = 0
    for c, p, y in records:
        left.append(sqrt(c) * (p @ root))
        right.append(sqrt(c) * (root @ p))
        prob = c * np.trace(p @ state).real
        law.append((prob, p, y))
        variance_sum += prob - c * np.trace(p @ root).real**2
    left, right = np.array(left), np.array(right)
    output = sum(prob * p for prob, p, _ in law)
    for purif, target in ((left, output), (right, state)):
        close(np.einsum("kij,klj->il", purif, purif.conj()), target)
    overlap = np.vdot(left, right).real
    close(overlap + variance_sum, 1)
    bounded(distance(output, state), sqrt(max(0, 1 - overlap**2)))
    close(sum(prob * y for prob, _, y in law), d * x)
    return law, overlap


def check_near():
    for s in (0, 0.17, 0.43):
        x = s * AXIS
        (pair, a), (single, b), _, _ = [check_block(d, x) for d in (2, 1, 3, 4)]
        # Enumerate records of a two-copy block and a final singleton.
        # The two synthetic states depend on those very same records.
        true = tensor(rho(x), rho(x))
        actual, reference = np.zeros(3), np.zeros(3)
        cost = 0
        for (p, v, y), (q, w, z) in product(pair, single):
            estimate = (y + z) / 3
            estimate /= max(1, 2 * np.linalg.norm(estimate))
            fake = tensor(rho(estimate), rho(estimate))
            bounded(distance(true, fake), sqrt(2) * np.linalg.norm(estimate - x))
            cost += p * q * distance(true, fake)
            actual += p * q * direct_law(tensor(v, w, fake), 5)
            reference += p * q * direct_law(tensor(v, w, true), 5)
        close(actual.sum(), 1)
        close(reference.sum(), 1)
        target = schur(5, (1 - s) / 2)
        bounded(tv(actual, reference), cost)
        bounded(tv(reference, target), sqrt(max(0, 1 - (a * b)**2)))
        print(f"Virtual blocks, s = {s:.2f}, TV before padding {tv(reference, target):.8f}, "
              f"after padding {tv(actual, target):.8f}")


if __name__ == "__main__":
    check_transfer()
    check_near()
    print("All finite Schur checks passed.")
