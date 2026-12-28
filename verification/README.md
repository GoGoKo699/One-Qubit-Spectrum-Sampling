# Finite checks for one-qubit spectrum sampling

[Project overview](../README.md) · [Proofs](../science/README.md) · [Python source](check.py)

Run from the repository root with Python 3, NumPy and SciPy. The original count checks used Python 3.12.16, NumPy 2.3.5 and SciPy 1.17.0.

```sh
python3 verification/check.py
python3 verification/check_schur.py
```

The original script uses fixed random seeds and evaluates probabilities directly. It exits with an error on a failed check and prints `All finite checks passed.` on success. The absolute tolerance for matrix identities is 1e−12.

## Receiver dynamics

The contrast check propagates the unnormalized two-dimensional memory. It keeps the two continuation amplitudes coherent and accounts separately for flags and silent stops. At each prefix it checks that all three probabilities sum to one. It also compares the cumulative flag probability with the determinant formula.

Across 90 states and block lengths 2 through 9, the largest discrepancy in 720 comparisons was 2.22e−16. The largest absolute flag probability in the 360 pure-input cases was 1.51e−16. These small residuals reflect floating-point arithmetic. The proof establishes exact silence.

For rolling SWAP, the script projects a pair onto its symmetric subspace after a miss and traces out one qubit. Starting with each memory basis state gives the two columns of the population transition matrix. The script checks the matrix and its largest eigenvalue, then applies the transition once per arrival after the first.

## A finite power guarantee

At a minority probability of 1/120,000, the [contrast detector](../science/receiver.md#a-finite-guarantee-with-a-paid-pilot) uses 6,000 of its 120,000 copies for the pilot, split equally among the three Pauli measurements. The remaining 114,000 copies form 4,750 blocks of 24.

The script uses exact fractions. It bounds the probability of at least one flag with a perfectly aligned basis by truncating inclusion–exclusion after 16 and 17 terms. After subtracting the pilot penalty from both bounds, the expression for the guaranteed power lies strictly between 0.567597932487 and 0.567597932488. Thus the detector has **more than 56.75% power** for every eigenbasis. The interval bounds the guarantee. The actual power can be higher.

## Block tests and count laws

- For blocks of one through six copies, the code projects full tensor products onto the Dicke basis. It checks the symmetric-sector eigenvalues, a lower bound on their sum, and the overlap and likelihood bounds for rank-one symmetric outcomes.
- For [stopping inside a block](../science/blocks.md#stopping-inside-a-block), the code traces out the unused suffix of the normalized symmetric state at every possible stop in blocks of one through six copies. Across four minority probabilities, the largest entrywise difference between the 84 resulting matrices and the Dicke formula was 1.11e−15. The script also checks the operator inequality against the scaled product state by computing the smallest eigenvalue of their difference.
- At 120,000 copies and minority probability 1/120,000, the rolling SWAP power was 0.486582564. The power for disjoint triples was 0.486582881. The script compares rolling SWAP and six fixed block sizes with their respective limits to within 0.00002 at this sample size.
- For 20 binomial count laws, the script sums over all retained counts and all synthetic additions. It checks the total variation bound for padding and exact agreement at both endpoints.

## Hiding the axis

For local parameters 1 and 2, the script compares the two binomial count laws before and after averaging each law with its reflection. The sign is chosen once for the entire batch.

| Copies | Known-axis total variation | Hidden-axis total variation |
| ---: | ---: | ---: |
| 100 | 0.3880885626 | 0.3821915787 |
| 10,000 | 0.3829580212 | 0.3773432092 |
| 100,000 | 0.3829292224 | 0.3773060048 |

The observed gap exceeds 0.004 at each of these three sizes. The [proofs](../science/README.md) address the limiting gap, uniform sampling error and the bound for all adaptive fixed-block receivers. Finite examples alone cannot establish those claims.

## Sampling total spin

[check_schur.py](check_schur.py) compares the multiplicity formula with projections built from Pauli matrices and checks the far-regime transfer and padding. At block lengths one through four it verifies both virtual purifications, the overlap identity and the unbiased vector estimate. It also enumerates records of a pair and a singleton, then uses those same records to simulate two pilot copies. This checks the dependence in the [conditional comparison](../science/schur.md#paying-for-the-pilot-using-the-same-records). These small blocks do not measure the asymptotic memory threshold.
