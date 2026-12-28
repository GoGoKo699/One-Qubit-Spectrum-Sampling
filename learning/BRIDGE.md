# From symmetry to a counter that never clicks on a pure source

[Overview](../README.md) · [30 milestones](MILESTONES.md) · [Scientific guide](../science/README.md)

Use John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/) (Cambridge University Press, 2018). The author's page provides individual chapters and a [full text](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf). The section numbers below refer to that text.

## Three copies to start

Choose a working basis. For an identical pure input $`a|0\rangle+c|1\rangle`$ on each of three sites, the one-excitation amplitudes in position order are all $`a^2c`$. Consider three orthogonal directions in that space.

```math
\frac{(1,-1,0)}{\sqrt 2},\qquad
\frac{(1,1,-2)}{\sqrt 6},\qquad
\frac{(1,1,1)}{\sqrt 3}.
```

The first two directions are silent on that input for any basis. Start with the first difference. Keep the sum of the first two amplitudes coherent with the vacuum, so it can interfere with the third arrival. That interference tests the second difference. Only the uniform direction survives both comparisons in the single-excitation sector.

If the working basis happens to be correct and exactly one copy is in the minority eigenstate, its position vector has squared overlap one third with the uniform direction. The detector then flags with probability two thirds. This conditional example explains the factor lost per group. The [exact calculation](../science/receiver.md#exact-flag-law) also allows a misaligned basis and more than one minority outcome.

## How the notation travels

| Read in Watrous | Use here |
| --- | --- |
| §§2.1–2.2, registers, reductions and channels | Each register is one arriving qubit. Its density operator is ρ. The trace over a discarded suffix in the [stopping argument](../science/blocks.md#stopping-inside-a-block) is a reduction. |
| §2.3, measurements | A POVM gives probabilities. To see what survives an outcome, also specify its state update. The [continue outcome](../science/receiver.md#one-update) uses a single map on a two-dimensional span. |
| §3.1, binary state discrimination | For diagonal states, half the trace norm of the difference is the TV distance of the diagonal laws. This is the comparison behind the [hidden sign](../science/boundary.md). |
| §5.1, classical entropy | Use natural logarithms in our bounds. The sampler compares two trial distributions, while the [block proof](../science/blocks.md#from-the-record-to-the-decision) compares two entire records. |
| §7.1.1, symmetric subspace | On qubits the symmetric basis has one vector per excitation count. Its one-excitation vector is the prefix held in memory. |
| §7.2.1, uniform spherical and Haar measures | Average the unknown axis once for a whole experiment. A pure product of m copies then averages to the symmetric projection divided by m+1. This limits how much an early record can narrow the axis. |

## What remains to prove

The three-copy example gives a way to compare amplitudes. It does not yet give an accurate count. Follow the [sampler](../science/sampler.md) to see why rare outcomes need coherent comparisons while larger populations allow direct readout. Classical padding accounts for the inputs spent deciding which regime applies.

The [block proof](../science/blocks.md) faces the opposite question. A sequence of apparently uninformative outcomes might still identify the axis. The proof bounds the likelihood of a whole record even after such adaptation. Finally, [reflection](../science/boundary.md) removes only the sign of the axis and exhibits a loss no amount of memory can repair.

## Two ways to read the same pair

For M10 and M28–M30, take two maximally mixed qubits. A detector given a basis can count occurrences of its second vector. A weak Schur measurement instead reports total spin. Express its answer as the length of the shorter row, one minus the spin for this pair. Use Watrous §§2.3 and 7.1 to compute both distributions.

| Report | Basis count | Shorter row |
| --- | --- | --- |
| 0 | 1/4 | 3/4 |
| 1 | 1/2 | 1/4 |
| 2 | 1/4 | 0 |

The triplet occupies three dimensions and the singlet one. All four dimensions carry equal weight. This gives the right column directly. Rotating both qubits together preserves the spin sectors even away from the maximally mixed state.

For many copies, let the shorter row be $`n/2-j`$ for total spin $`j`$. Far enough from equal eigenvalues its law approaches that of the minority count in total variation. This is where the one-qubit receiver enters the [spin construction](../science/schur.md). Near equal eigenvalues, a new measurement processes blocks. In each spin space rotate a highest-weight vector through all directions. As in Watrous §7.2, the average projector is the identity divided by the dimension. Multiplying by that dimension gives a measurement with a direction as outcome.

The direction, spin and an index specifying which copy of that spin space was observed describe a pure block state. The receiver keeps just those descriptions between blocks. It also uses them to estimate the source for the positions spent on the pilot. With unlimited classical computation it can now sample the spin law of a known product of block states and estimated pilot states. No physical sample is returned.

Why does replacing a block work? Imagine preparing its recorded state again. The proof bounds how much this changes the input after averaging over the outcomes. The key term is the variance of the square root of the original block state in each recorded vector. At the maximally mixed state the square root is scalar and all these variances vanish. Nearby, the [product overlap estimate](../science/schur.md#why-the-block-descriptions-suffice) keeps the total error small over all blocks.

Watrous §3.1 gives a way to check necessity. Any accurate spin sampler would also reproduce a decision based on the spin. The [common-axis test](https://github.com/GoGoKo699/Schur-Sampling-Memory/blob/main/science/iid.md) finds a strict loss for every fixed quantum dimension near equal eigenvalues. The converse uses one decision. The construction controls every event in the spin law.
