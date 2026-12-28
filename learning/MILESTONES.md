# From one unknown qubit to count and spin laws

The first ten milestones connect a single state to a measurement and its output law. The next twenty build a receiver, locate the limits of adaptive blocks and follow the same source to a second target, total spin. The longer second phase explains why one memory qubit can suffice for both targets far from degeneracy and what changes near it.

Use the [notation bridge](BRIDGE.md) alongside [John Watrous, *The Theory of Quantum Information* (2018)][book]. Section numbers below point to the book for foundations. Each project link leads to the argument that builds on them.

## Phase 1 · Background and preliminaries

### States and observations

**M01 · Which features of a qubit describe its spectrum?**

Start with a density matrix. Its smaller eigenvalue p fixes the Bloch vector length s = 1−2p. For s positive the dominant eigenket ψ fixes the direction. Separating length from direction identifies what we want to sample and what we must work around. [§2.1][book] · [Source model](../science/model.md)

**M02 · What stays fixed across arrivals?**

Use M01 to describe n independent copies of the same density matrix. A common unknown axis lets early observations teach us about later inputs. Redrawing the axis at every arrival would change the experiment. [§2.1][book] · [Input assumptions](../science/model.md)

**M03 · What would knowing the basis buy us?**

From M01 and M02, measuring each copy in its eigenbasis gives independent minority outcomes of probability p. Their sum has law Bin(n,p). This supplies a target that specifies a whole distribution while leaving the individual outcomes unrequested. [§§2.1–2.3][book] · [Count objective](../science/model.md)

### Coherence and symmetry

**M04 · What can a receiver carry into the next step?**

Using M02, distinguish the classical outcome of a measurement from the quantum state left by its instrument. Trace which systems cross each arrival or block boundary. This separates a one-qubit stream from disjoint blocks connected only by classical records. [§§2.2–2.3][book] · [Resource models](../science/model.md)

**M05 · Why can two identical pure inputs never give an antisymmetric outcome?**

Apply M02 and M04 to the SWAP measurement. Exchanging equal pure factors leaves the vector unchanged. A mixed product can instead have antisymmetric mass p(1−p). This gives a reliable signal that purity has failed. [§§2.3, 7.1.1][book] · [Pair trigger](../science/sampler.md#why-the-trigger-works)

**M06 · What replaces the symmetric pair for k qubits?**

Extend M05 by grouping basis strings according to their number of excitations. Their normalized uniform sums form k+1 symmetric Dicke vectors. Seeing that only one direction per excitation number is symmetric explains which directions can signal impurity. [§7.1.1][book] · [Symmetric test](../science/blocks.md#the-symmetric-test)

**M07 · What does averaging an unknown axis accomplish?**

Combine M02 and M06. Drawing a single Haar-uniform ray for the batch averages its m-copy pure projector to the symmetric projector divided by m+1. The average will bound worst-case power even though no prior is required of the source. [§§7.1.1, 7.2.1][book] · [Axis posterior](../science/blocks.md#how-concentrated-can-the-axis-posterior-become)

### Comparing experiments

**M08 · How can we detect a bad simulation?**

Use M03 and M04 to interpret total variation as the largest event-probability error. Any measurement's output distance is bounded by the input trace distance. This gives a way to disprove simulation by comparing just two input laws. [§3.1][book] · [Distance obstruction](../science/boundary.md)

**M09 · What can a bound on relative entropy tell us?**

Build on M08. Vanishing relative entropy gives vanishing total variation by Pinsker's inequality. Even bounded relative entropy in one direction controls the probability of events that vanish under the reference law. The two strengths serve different proofs. [§5.1][book] · [Count comparison](../science/sampler.md#direct-count-for-many-expected-minority-outcomes) · [Alarm comparison](../science/blocks.md#from-the-record-to-the-decision)

**M10 · What would success mean for a single receiver?**

Bring M03, M04, M07 and M08 together. One procedure must work for every axis and every p from zero to (1−gₙ)/2, using only the promised gap and n. Distinguish uniform convergence of count laws from exact silence at p = 0 and from the weaker task of deciding whether to alarm. Use M05 to compare the law of a two-copy count with the singlet probability. [§§2.3, 3.1][book] · [Problem and guarantees](../science/model.md) · [Two-copy comparison](BRIDGE.md#two-ways-to-read-the-same-pair)

## Phase 2 · Narrative and innovation

### Building the receiver

**M11 · How can a growing prefix fit in one qubit?**

Use M04 and M06 to identify the two continuing states in a chosen basis. They are the basis state with zero excitations and the uniform single-excitation state. Preserving their relative phase lets a new arrival interfere with the entire surviving prefix. [§§2.2, 7.1.1][book] · [Memory encoding](../science/receiver.md#one-update)

**M12 · Which interference outcome should raise a flag?**

From M05 and M11, rotate the old and new single-excitation amplitudes into their weighted sum and an orthogonal difference. The difference cancels on identical pure inputs in every basis. This protects the null even with a poor axis estimate. [§§2.2–2.3][book] · [Contrast instrument](../science/receiver.md#one-update) · [Dynamics checks](../verification/README.md#receiver-dynamics)

**M13 · How often does a mixed input flag?**

Use M01 and M12 to subtract the common off-diagonal entry from the diagonal entry in the one-excitation sector. The determinant p(1−p) remains, weighted at step t by the vacuum probability r raised to t−2. Summing these disjoint events gives the block law used below. [§§2.1, 2.3][book] · [Flag probability](../science/receiver.md#exact-flag-law)

**M14 · How accurately can we learn the basis?**

Combine M01, M03 and M13. Normalizing three Pauli sample means from m copies gives expected excess minority probability at most 18/(ms). This is also the expected shortfall of r from 1−p, so the same estimate controls direct measurements and contrast flags. [§§2.1, 2.3][book] · [Pilot error](../science/sampler.md#how-much-error-does-the-pilot-introduce)

**M15 · Can a simpler detector handle p = λ/n?**

Apply M10, M13 and M14 with a pilot of order n^(2/3) and blocks of order n^(1/3). Explain why the pilot costs a vanishing fraction of copies yet makes the accumulated vacuum loss within a block small. Alarming on any flag gives limiting power 1−exp(−λ). [§§2.1–2.3][book] · [Finite guarantee and rare-event detector](../science/receiver.md#a-finite-guarantee-with-a-paid-pilot)

**M16 · Does repeatedly testing a pair give the same power?**

Compare M05 and M15 with the rolling SWAP procedure that retains one qubit after a symmetric result. Its no-alarm population update gives an exponent 2λ/3 instead of λ. This comparison isolates a feature of that update rule and leaves other one-qubit designs open. [§§2.2–2.3][book] · [Rolling SWAP](../science/receiver.md#why-repeatedly-testing-a-pair-falls-short) · [Prior work](../references/RELATED_WORK.md)

### Simulating the entire count

**M17 · When does a single flag represent a block count well?**

Combine M08, M13 and M14. Bound both the chance of multiple minority outcomes and the shortfall of the flag probability from bp. Condition on the shared pilot before adding block errors. This controls the rare branch through np ≤ n^(1/4). [§§2.3, 3.1][book] · [Block approximation](../science/sampler.md#contrast-count-for-rare-minority-outcomes)

**M18 · How can we choose a branch without knowing p?**

Use M05, M09, M14 and M17. Compare the pilot error with binomial fluctuations to justify direct measurement for np ≥ n^(1/8) when √n gₙ diverges. Independent pairs choose between the two methods. Either works in the overlap, the wrong branch is rare elsewhere, and pure inputs always take the contrast branch. [§§2.3, 5.1][book] · [Direct count](../science/sampler.md#direct-count-for-many-expected-minority-outcomes) · [Branch choice](../science/sampler.md#why-the-trigger-works)

**M19 · Who pays for the pilot, trigger and unused copies?**

Apply M09 and M18 to the retained count K on N inputs. Simulate the missing trials with probability K/N. Conditioning first on an ideal count bounds the extra total variation by √((n−N)/(2N)). This closes the construction when √n gₙ diverges and preserves zero exactly. [§5.1][book] · [Padding proof](../science/sampler.md#restoring-the-paid-copies-in-distribution) · [Finite checks](../verification/README.md#block-tests-and-count-laws)

### Locating the sharp gap

**M20 · How can hiding one sign make the problem harder?**

Use M02, M08 and M10 on a subsequence with bounded √n gₙ. Choose two distinct gap radii of order 1/√n above the promise. Randomly reverse the diagonal axis once per batch. The commuting input laws become mixtures of counts with their reflections, while the requested count ignores the sign choice. [§3.1][book] · [Two-point construction](../science/boundary.md)

**M21 · Why does the loss of distinguishability persist?**

Starting from M20, spread each lattice mass over its own short interval to preserve total variation. Obtain convergence of the resulting densities in integrated absolute error. The reflected Gaussian differences cancel strictly on a tail, leaving a positive gap between the two distances. [§3.1][book] · [Limiting comparison](../science/boundary.md) · [Numerical example](../verification/README.md#hiding-the-axis)

**M22 · Exactly which gap promises permit uniform sampling?**

Combine M08, M19 and M21. A simulator with vanishing error would violate contraction on the two mixtures. Thus √n gₙ must diverge even for a collective receiver, and one memory qubit suffices then. Identify where the argument needs an interval containing two radii. [§3.1][book] · [Construction](../science/sampler.md) · [Necessity](../science/boundary.md)

### Testing and the price of a fixed block limit

**M23 · What is the best possible alarm probability for p = λ/n?**

Use M03, M15 and M22. The alternative contains the identical pure product with weight (1−p)ⁿ. Vanishing worst-case false alarms force misses on this component. Alarming on a positive simulated count attains the resulting power limit 1−exp(−λ) with zero false alarms. [§3.1][book] · [Unrestricted benchmark](../science/blocks.md#the-symmetric-test)

**M24 · What can disjoint blocks of fixed size b attain?**

Use M06 and M23 to sum one eigenvalue per Dicke vector. A block of size k has nonsymmetric probability (k−1)p to first order. Repeating full blocks gives limiting power 1−exp(−λ(1−1/b)). The remaining question is whether adaptive use of symmetric outcomes improves this. [§7.1.1][book] · [Attaining test](../science/blocks.md#the-symmetric-test)

**M25 · How much can adaptive histories teach us about the axis?**

Build on M04, M07 and M24. Supply a normalized symmetric state each time the receiver chooses a block size. Pull the resulting measurements back to positive effects on m pure copies. Their Haar average bounds the posterior density relative to Haar by m+1. Explain why conditioning the whole experiment on symmetric outcomes could bias block choices. [§§2.3, 7.1.1, 7.2.1][book] · [Comparison experiment](../science/blocks.md#a-normalized-comparison-experiment) · [Posterior bound](../science/blocks.md#how-concentrated-can-the-axis-posterior-become)

**M26 · Can a nearly impossible outcome reveal the impurity?**

Use M06 and M25 to factor a symmetric effect’s pure-state amplitude into linear forms. Small overlaps can cause large likelihood ratios, but the posterior cap controls the average logarithm. Show why the resulting relative entropy of order p per block stays bounded over the record. M09 transfers vanishing false alarms to the comparison experiment. [§§3.1, 5.1, 7.2.1][book] · [Likelihood estimate](../science/blocks.md#relative-entropy-for-one-more-measurement) · [Decision bound](../science/blocks.md#from-the-record-to-the-decision)

**M27 · Can the receiver gain by stopping within a block?**

Extend M25 and M26 to a comparison block of size b whose unused suffix is traced out. Charge only the lengths actually requested. The accumulated second-order cost vanishes, preserving the M24 power bound. Contrast that fixed block limit with the growing comparisons made by the single qubit in M15. [§§2.1–2.3][book] · [Stopping argument](../science/blocks.md#stopping-inside-a-block)

### Sampling total spin

**M28 · When can a minority count stand in for a spin label?**

Use M05, M08 and M22. For total spin j, the shorter Schur row has length n/2−j. Compare its probabilities with the binomial count far from degeneracy. Explain how to turn the count into a legal row in every run and why a two-copy example warns against assuming exact equality. [§§3.1, 7.1][book] · [Two-copy comparison](BRIDGE.md#two-ways-to-read-the-same-pair) · [Spin sampler](../science/schur.md)

**M29 · What can a small block preserve near the maximally mixed state?**

Combine M04, M07 and M14. Measure a block’s spin and a direction in that spin space. Keep the classical description of the corresponding spin coherent state. Use the variance of the square root of the block state to bound the overlap loss across many blocks. Explain how a pilot selects a regime and how to account for the copies it consumes. [§§2.2–2.3, 7.2][book] · [Selecting the regime](../science/schur.md#a-pilot-selects-the-measurement) · [Product bound](../science/schur.md#why-the-block-descriptions-suffice)

**M30 · Which memory costs depend on the requested law?**

Join M08, M22 and M27–M29. Reflection rules out an ordered count even collectively when √n gₙ stays bounded along a subsequence. For spin, a strict loss on a common-axis test rules out every fixed memory there. Explain why a diverging dimension suffices, why one qubit suffices when √n gₙ diverges, and why matching an alarm rate alone cannot certify either sampler. [§§3.1, 7.1–7.2][book] · [Count obstruction](../science/boundary.md) · [Full spin law](../science/schur.md) · [Test and converse](https://github.com/GoGoKo699/Schur-Sampling-Memory/blob/main/science/iid.md)

[book]: https://cs.uwaterloo.ca/~watrous/TQI/
