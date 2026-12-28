# One-qubit spectrum sampling

**Can you count rare errors in a stream of qubits without knowing which direction represents an error?** A detector that keeps just one qubit between arrivals reaches the same limiting detection probability as a joint measurement of the entire stream.

Each of $`n`$ independent qubits has the same unknown eigenbasis. Its smaller eigenvalue is either zero or $`1/n`$. With one expected minority outcome, even an ideal detector sometimes gets a batch with none. The table gives the limiting probability of detecting the mixture when false alarms must vanish uniformly over the unknown axis.

| Detector | Detection probability |
| --- | ---: |
| Adaptive individual measurements | 0% |
| Best disjoint pairs with classical feedback | 39.35% |
| Repeated SWAP test retaining one member | 48.66% |
| **One qubit retaining a coherent comparison** | **63.21%** |
| All copies measured jointly | 63.21% |

The [streaming detector](science/receiver.md) learns a rough axis from a pilot sample. A common alignment error creates the same single-excitation amplitude at every position. The memory keeps their uniform superposition and tests each new qubit against it. A difference certifies mixedness, with **exactly zero false alarms** on pure inputs. At 120,000 copies a finite bound already guarantees more than 56.75% detection, including 6,000 pilot copies.

For any fixed group cap $`b`$ and minority probability $`\lambda/n`$, the best limiting power with only classical information between disjoint groups is $`1-e^{-\lambda(1-1/b)}`$. The [adaptive bound](science/blocks.md) includes choosing when to end each group. One retained qubit reaches $`1-e^{-\lambda}`$.

## The whole count distribution

If the eigenbasis were supplied, measuring every copy would give a binomial count with parameters $`n,p`$, where $`p`$ is the smaller eigenvalue. A [single-pass sampler](science/sampler.md) can reproduce this distribution to vanishing total variation error, uniformly over the interval $`0\le p\le(1-g_n)/2`$ and all axes, exactly when

```math
\sqrt n\,g_n\longrightarrow\infty .
```

The sampler uses one persistent qubit, classical feedback and a linear number of ideal local operations. It returns a count and does not locate individual errors. If the promise allows eigenvalues too close to equality, [hiding one sign](science/boundary.md) rules out uniform simulation even with unrestricted quantum storage.

## What if the target is total spin?

A spin measurement has its own random output even at equal eigenvalues. For two maximally mixed qubits it reports the singlet with probability 1/4. An ordered minority count equals one with probability 1/2. The count obstruction above cannot answer the spin question.

For a consumed stream of independent identical qubits, [sampling the full spin law](science/schur.md) to vanishing uniform TV error is possible exactly when the allowed quantum dimension tends to infinity, however slowly. One qubit suffices on the promised intervals exactly when $`\sqrt n\,g_n\to\infty`$. The construction uses the counter away from equal eigenvalues. Near equality it measures growing blocks and computes the final distribution from classical descriptions.

[Schur Sampling Memory](https://github.com/GoGoKo699/Schur-Sampling-Memory/blob/main/science/iid.md) proves necessity. For Bloch lengths zero and $`2/\sqrt n`$ with one hidden uniform axis and equal priors, every fixed memory dimension falls strictly short of the collective success of 0.71942248 in the limit. This single decision rules out a uniform sampler. The full distributional guarantee comes from the construction.

## Read and reproduce

- [Scientific guide](science/README.md) and [assumptions](science/model.md)
- [Earlier results and comparisons](references/RELATED_WORK.md)
- [Learning bridge](learning/BRIDGE.md) and [30 milestones](learning/MILESTONES.md)
- [Question guide](llms.txt) and [finite checks](verification/README.md)

With Python 3, NumPy and SciPy, run from the repository root

```sh
python3 verification/check.py
python3 verification/check_schur.py
```

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
