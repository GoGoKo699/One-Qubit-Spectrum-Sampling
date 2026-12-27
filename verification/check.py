"""Deterministic finite checks for the one-qubit spectrum sampler."""

from fractions import Fraction
from math import comb, exp, fsum, sqrt

import numpy as np
from scipy.stats import binom


TOL = 1e-12
I2 = np.eye(2)
SWAP = np.eye(4)[[0, 2, 1, 3]]
SYMMETRIC = (np.eye(4) + SWAP) / 2
ANTISYMMETRIC = np.eye(4) - SYMMETRIC


def close(actual, expected):
    np.testing.assert_allclose(actual, expected, atol=TOL, rtol=0)


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def random_ket(rng):
    v = rng.normal(size=2) + 1j * rng.normal(size=2)
    return v / np.linalg.norm(v)


def state(ket, p):
    return p * I2 + (1 - 2 * p) * np.outer(ket, ket.conj())


def contrast_step(memory, rho, t):
    """Return unnormalized continuation, flag mass and silent stopping mass."""
    a, b = sqrt((t - 1) / t), 1 / sqrt(t)
    # Columns are ordered by memory and arrival, 00, 01, 10, 11.
    # The first two rows form a single coherent outcome.
    rows = np.array([[1, 0, 0, 0], [0, b, a, 0], [0, -a, b, 0], [0, 0, 0, 1]])
    close(rows.T @ rows, np.eye(4))
    out = rows @ np.kron(memory, rho) @ rows.T
    return out[:2, :2], out[2, 2], out[3, 3]


def check_contrasts():
    rng = np.random.default_rng(8043)
    axes = [I2[0], I2[1], np.array([1, 1]) / sqrt(2), np.array([1, 1j]) / sqrt(2)]
    axes.extend(random_ket(rng) for _ in range(41))
    errors, pure_flags = [], []
    for index, ket in enumerate(axes, start=1):
        for p in (0, index / 90):
            rho = state(ket, p)
            det = np.linalg.det(rho)
            close(det, p * (1 - p))
            close(np.trace(ANTISYMMETRIC @ np.kron(rho, rho)), det)
            memory, flags, silent = rho, 0, 0
            for t in range(2, 10):
                memory, hit, stop = contrast_step(memory, rho, t)
                flags += hit
                silent += stop
                close(np.trace(memory) + flags + silent, 1)
                expected = det * sum(rho[0, 0] ** j for j in range(t - 1))
                errors.append(abs(flags - expected))
                if p == 0:
                    pure_flags.append(abs(flags))
    close(errors, 0)
    close(pure_flags, 0)
    print(f"Contrast flags, {len(errors)} cases, max error {max(errors):.2e}")
    print(f"Pure inputs, {len(pure_flags)} cases, max flag mass {max(pure_flags):.2e}")


def rolling_transition(p):
    """Project each basis input onto the symmetric pair and trace out one qubit."""
    rho = np.diag([1 - p, p])
    columns = []
    for ket in I2:
        pair = np.kron(np.outer(ket, ket), rho)
        miss = SYMMETRIC @ pair @ SYMMETRIC
        survivor = np.trace(miss.reshape(2, 2, 2, 2), axis1=0, axis2=2)
        close(survivor, np.diag(np.diag(survivor)))
        close(np.trace(survivor) + np.trace(ANTISYMMETRIC @ pair), 1)
        columns.append(np.diag(survivor))
    return np.column_stack(columns)


def check_rolling_swap():
    n = 120_000
    for p in (0, 0.01, 0.125, 0.4, 0.5, 1 / n):
        transition = rolling_transition(p)
        close(transition, [[1 - 3 * p / 4, (1 - p) / 4], [p / 4, (1 + 3 * p) / 4]])
        largest = max(np.linalg.eigvals(transition))
        close(largest, (5 + sqrt(9 - 32 * p * (1 - p))) / 8)
    # The first copy initializes memory, leaving n - 1 pair measurements.
    p = 1 / n
    survivors = np.linalg.matrix_power(rolling_transition(p), n - 1) @ [1 - p, p]
    power = 1 - sum(survivors)
    require(abs(power - (1 - exp(-2 / 3))) < 2e-5, "rolling SWAP power")
    print(f"Rolling SWAP, n = {n}, p = 1/n, power {power:.9f}")


def dicke_rows(k):
    """One normalized uniform vector for each Hamming weight."""
    rows = np.zeros((k + 1, 2**k))
    for x in range(2**k):
        j = x.bit_count()
        rows[j, x] = 1 / sqrt(comb(k, j))
    return rows


def tensor(factors):
    product = factors[0]
    for factor in factors[1:]:
        product = np.kron(product, factor)
    return product


def weights(k, p):
    return np.array([(1 - p) ** (k - j) * p**j for j in range(k + 1)])


def check_symmetric_blocks():
    rng = np.random.default_rng(604)
    for k in range(1, 7):
        rows = dicke_rows(k)
        close(rows @ rows.T, np.eye(k + 1))
        for p in (0, 0.001, 0.23, 0.5):
            rho = state(random_ket(rng), p)
            symmetric = rows @ tensor([rho] * k) @ rows.T
            w = weights(k, p)
            close(np.linalg.eigvalsh(symmetric), w[::-1])
            require(np.trace(symmetric).real + TOL >= (1 - p) ** (k - 1), "sector mass")

        # In the eigenbasis the dominant ket is |0>. Project a product of
        # linear factors to construct a rank-one symmetric measurement vector.
        for _ in range(32):
            factors = [random_ket(rng) for _ in range(k)]
            z = min(abs(v[0]) ** 2 for v in factors)
            u = abs(rows @ tensor(factors)) ** 2
            u /= sum(u)
            for j in range(k + 1):
                require(u[j] * z**j <= comb(k, j) * u[0] + TOL, "Dicke overlap")
            for p in (1e-5, 0.1, 0.4):
                w = weights(k, p)
                ratio = (w @ u) / (sum(w) * u[0])
                upper = (1 + p / ((1 - p) * z)) ** k
                require(w[0] / sum(w) - TOL <= ratio <= upper + TOL, "likelihood ratio")
    print("Symmetric projections and likelihood bounds, k = 1 through 6")

    n = 120_000
    for b in (1, 2, 3, 4, 8, 16):
        power = 1 - fsum(weights(b, 1 / n)) ** (n // b)
        limit = 1 - exp(-(1 - 1 / b))
        require(abs(power - limit) < 2e-5, "fixed-block power")
        print(f"Disjoint blocks, b = {b:2}, n = {n}, p = 1/n, power {power:.9f}")


def check_stopped_blocks():
    """Compare direct suffix traces with the Dicke weights at every stop."""
    errors = []
    for b in range(1, 7):
        rows = dicke_rows(b)
        projector = rows.T @ rows
        for p in (0, 1 / 120_000, 0.01, 0.1):
            rho = np.diag([1 - p, p])
            symmetric = projector @ tensor([rho] * b) @ projector
            symmetric /= np.trace(symmetric)
            t = p / (1 - p)
            normalizer = sum(t**j for j in range(b + 1))
            for k in range(1, b + 1):
                d, suffix = 2**k, 2 ** (b - k)
                joint = symmetric.reshape(d, suffix, d, suffix)
                marginal = np.trace(joint, axis1=1, axis2=3)
                coefficients = [
                    sum(
                        t**j * comb(k, i) * comb(b - k, j) / comb(b, i + j)
                        for j in range(b - k + 1)
                    )
                    for i in range(k + 1)
                ]
                masses = [t**i * c / normalizer for i, c in enumerate(coefficients)]
                prefix = dicke_rows(k)
                expected = prefix.T @ np.diag(masses) @ prefix
                errors.append(np.max(np.abs(marginal - expected)))
                require(max(coefficients) <= coefficients[0] + TOL, "prefix coefficients")
                scale = masses[0] / (1 - p) ** k
                slack = scale * tensor([rho] * k) - marginal
                require(np.linalg.eigvalsh(slack)[0] >= -TOL, "stopped-block domination")
    close(errors, 0)
    print(f"Stopped blocks, {len(errors)} marginals, max error {max(errors):.2e}")


def check_rare_power():
    """Bracket the finite power guarantee by exact inclusion-exclusion sums."""
    n, pilot, b = 120_000, 6_000, 24
    p = Fraction(1, n)
    blocks = (n - pilot) // b
    require(pilot % 3 == 0 and blocks == 4_750, "pilot and block budgets")
    q = p * (1 - p) * sum((1 - p) ** j for j in range(b - 1))
    penalty = blocks * p * (1 - p) * (b - 1) * (b - 2) * 9 / (pilot * (1 - 2 * p))

    # Bonferroni bounds for at least one flag among independent ideal blocks.
    # The pilot penalty is deducted from both bounds on that ideal probability.
    lower = -sum(comb(blocks, j) * (-q) ** j for j in range(1, 17)) - penalty
    upper = lower + comb(blocks, 17) * q**17
    require(lower > Fraction("0.5675"), "rare detector power")
    require(
        Fraction("0.567597932487") < lower <= upper < Fraction("0.567597932488"),
        "rare detector guarantee interval",
    )
    print(f"Rare detector, {pilot} pilot copies, {blocks} blocks, power > 0.567597932487")


def tv(left, right):
    return np.abs(left - right).sum() / 2


def check_augmentation():
    for kept, missing in ((21, 0), (64, 1), (80, 12), (60, 30)):
        k = np.arange(kept + 1)
        counts = np.arange(kept + missing + 1)
        # Column k gives the law of k plus a Bin(missing, k/kept) draw.
        kernel = binom.pmf(counts[:, None] - k, missing, k / kept)
        close(kernel.sum(axis=0), 1)
        for p in (0, 1 / kept, 0.1, 0.5, 1):
            output = kernel @ binom.pmf(k, kept, p)
            target = binom.pmf(counts, kept + missing, p)
            distance = tv(output, target)
            require(distance <= sqrt(missing / (2 * kept)) + TOL, "augmentation TV")
            if p in (0, 1):
                close(distance, 0)
    print("Count augmentation, 20 laws including both endpoints")


def check_reflections():
    for n in (100, 10_000, 100_000):
        a, b = [binom.pmf(np.arange(n + 1), n, (1 - h / sqrt(n)) / 2) for h in (1, 2)]
        known = tv(a, b)
        hidden = tv((a + a[::-1]) / 2, (b + b[::-1]) / 2)
        require(known - hidden > 0.004, "reflected-mixture TV gap")
        print(f"n = {n:6}, known-axis TV {known:.10f}, hidden-axis TV {hidden:.10f}")


if __name__ == "__main__":
    check_contrasts()
    check_rolling_swap()
    check_symmetric_blocks()
    check_stopped_blocks()
    check_rare_power()
    check_augmentation()
    check_reflections()
    print("All finite checks passed.")
