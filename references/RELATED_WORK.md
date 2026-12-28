# Earlier results and what changes in a stream

[Overview](../README.md) · [Proofs](../science/README.md) · [Learning bridge](../learning/BRIDGE.md)

## Testing a pure source

Zhang, Wang and Ying show that the projection outside the symmetric subspace is the optimal unambiguous certificate of mixedness. Gardner and collaborators formulate detection of a weak incoherent component with unknown background, give the invariant minimax argument for weak Schur sampling and compare a pure qubit background with SWAP tests. Those results supply the collective benchmark. Applying the projector separately to identical groups also gives our achievable fixed-group power directly.

The [adaptive converse](../science/blocks.md) addresses the extra information in *symmetric* records. The direction is common to all groups, so earlier observations can steer later ones. The normalized comparison experiment controls the likelihood of these records even if the allowed false-alarm probability tends to zero arbitrarily slowly.

[Quantum Readout Rank Threshold, §2](https://github.com/GoGoKo699/Quantum-Readout-Rank-Threshold/blob/6e620aadee453168c43dd0a1ad901f8753d01a4f/science/copy-width-crossover.md) already identifies the loss of one leading unit of Fisher information for a fixed number of uncalibrated qubits. Its local limit does not bound the testing power of a sequence of adaptively aligned groups. Its [streaming qutrit method](https://github.com/GoGoKo699/Quantum-Readout-Rank-Threshold/blob/6e620aadee453168c43dd0a1ad901f8753d01a4f/science/streaming-qutrit-readout.md) uses repeated pair tests to preserve a fraction of a multiparameter information matrix.

## Counting and storage

Cervero-Martín and Mančinska give a streaming implementation of weak Schur sampling with logarithmic quantum memory for qubits. [Schur Sampling Memory](https://github.com/GoGoKo699/Schur-Sampling-Memory/blob/0bcf511548242cd8c58e5e072ea125b714c630ad/science/converse.md) allows inputs entangled across the cut in its lower bound. Here the input consists of identically prepared independent qubits. The [count](../science/model.md) is a classical sample of the minority population. There is no claim of measuring the spin sector of every input with one qubit.

Bene Watts and collaborators grow an antisymmetric register one copy at a time. With qubits and no copy reuse, the first growth step tests a pair. On a failure it keeps one member of a symmetric pair. The [rolling SWAP calculation](../science/receiver.md#why-repeatedly-testing-a-pair-falls-short) derives the limiting detection probability of that specialization. Changing the rotation at every step and retaining a uniform excitation instead lets the present receiver compare a new sample to the whole prefix.

## Estimation and the binomial target

Bagan and collaborators estimate the Bloch direction before measuring along it. Acharya and Guţă analyze both adaptive and collective estimation. In particular their spin law already has a nearly binomial form away from spectral degeneracy. Morelli and collaborators study stopping times for parameter testing, including unknown-direction purity measurements on growing batches.

The [simulator](../science/sampler.md) uses the familiar direction pilot. It controls the entire count distribution, including populations of order one over the sample size, and charges the pilot and trigger. The [two-point obstruction](../science/boundary.md) concerns the ordering of two nearly equal eigenvalues. Estimation risk at a fixed spectrum does not decide whether that distribution can be reproduced uniformly.

Two other one-qubit memory applications illustrate why the output matters. [Quantum Purification Memory](https://github.com/GoGoKo699/Quantum-Purification-Memory/blob/b1593edecc18080125c512b78cd61353dc9d5eef/science/stream.md) uses a learned frame to improve an eigenvector at known spectrum. [Quantum Superresolution Memory](https://github.com/GoGoKo699/Quantum-Superresolution-Memory/blob/86bb6b5ff003d04b2659218c6d0e7f0fd32edbca/science/receiver.md) preserves a decision between optical scenes. Neither task asks for a sample of the smaller-eigenvalue count over a whole interval.

## Sampling the spin distribution itself

The [spin sampler](../science/schur.md) uses the exact spin probabilities in Acharya and Guţă and bounds the positive excess over the binomial uniformly where the scaled gap diverges. In the complementary regime, a covariant measurement supplies a record for each small block. The proof compares a virtual preparation with the original product, including the cost of the pilot. Only classical probabilities of known states are computed at the end.

The [arbitrary-input streaming bounds](https://github.com/GoGoKo699/Schur-Sampling-Memory/blob/0bcf511548242cd8c58e5e072ea125b714c630ad/science/streaming.md) do not exclude a bounded memory on identical copies. The [consumed-copy test](https://github.com/GoGoKo699/Schur-Sampling-Memory/blob/main/science/iid.md) supplies that exclusion using the information retained over repeated compressions. Its axis is shared across all copies.

## Bibliography

| Source | Relevant result or section |
| --- | --- |
| C. Zhang, G. Wang and M. Ying, [Discrimination between pure states and mixed states](https://arxiv.org/abs/quant-ph/0611122), 2007 | Theorem 1, symmetric complement and unambiguous detection |
| J. W. Gardner, F. Belliardo, G. Lee, T. Gefen and L. Jiang, [Quantum superresolution and noise spectroscopy with quantum computing](https://arxiv.org/abs/2602.17862), 2026 | Proposition 2 and Eq. (8), invariant tests and rank testing |
| E. Cervero-Martín and L. Mančinska, [Weak Schur sampling with logarithmic quantum memory](https://arxiv.org/abs/2309.11947), 2023 | Incremental measurement and memory cost |
| A. Bene Watts, J. Bostanci, M. C. Caro, D. Grier, S. Liu and G. Mahajan, [Anti-symmetrization is cheap and useful](https://arxiv.org/abs/2610.06737), 2026 | Algorithms 1 and 2, growth without reuse |
| E. Bagan, M. A. Ballester, R. Muñoz-Tapia and O. Romero-Isart, [Purity estimation with separable measurements](https://arxiv.org/abs/quant-ph/0509087), 2005 | Adaptive direction estimate and purity readout |
| A. Acharya and M. Guţă, [Minimax estimation of qubit states with Bures risk](https://arxiv.org/abs/1708.04941), 2018 | Local strategy and collective spin probabilities, Eqs. (16)–(18) |
| S. Morelli et al., [Quantum sequential parameter testing](https://arxiv.org/abs/2608.01248), 2026 | Sequential purity testing and batch size |
| J. Watrous, [The Theory of Quantum Information](https://cs.uwaterloo.ca/~watrous/TQI/), Cambridge University Press, 2018 | Sections 2.1–2.3, 3.1, 5.1 and 7.1–7.2, mathematical foundations |
