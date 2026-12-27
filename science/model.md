# What the receiver must reproduce

[Science index](README.md) · [Receiver](receiver.md) · [Converse](boundary.md)

A source produces $`n`$ independent copies of one qubit state

```math
\rho_{\psi,p}=(1-p)P_\psi+p(I-P_\psi),\qquad
P_\psi=|\psi\rangle\langle\psi|.
```

The dominant eigenket $`\psi`$ is unknown and fixed throughout. The receiver knows $`n`$ and a lower bound $`g_n\in[0,1]`$ on the eigenvalue gap. Every $`0\le p\le(1-g_n)/2`$ is allowed. The Bloch vector has length $`s=1-2p`$. At degeneracy the choice of axis makes no difference.

A detector given the ordered eigenbasis could count minority outcomes. Its count has law $`\mathrm{Bin}(n,p)`$. We ask for a randomized integer $`T\in\{0,\ldots,n\}`$ whose distribution simulates that experiment. On a discrete alphabet total variation is

```math
\mathrm{TV}(P,Q)=\tfrac12\sum_j|P(j)-Q(j)|
=\sup_A|P(A)-Q(A)|.
```

If the simulator has error at most $`\epsilon`$, every decision rule based on the ideal count has a counterpart with probabilities changed by at most $`\epsilon`$. The same bound applies to expected losses in $`[0,1]`$ by integrating level sets. There is no requirement to infer which actual copies carried an impurity.

## Count theorem

Three statements are equivalent for a sequence of promises.

1. $`\sqrt n\,g_n\to\infty`$.
2. A streaming receiver retaining one qubit can make the worst-case TV error tend to zero and return zero surely at $`p=0`$ for every sample size.
3. A collective measurement can make the worst-case TV error tend to zero, even without imposing exact silence.

The supremum at each size ranges over all allowed eigenvalues and all common eigenbases. The [construction](sampler.md) proves the first implication. Composing the instruments gives the second. [Hiding a sign](boundary.md) proves the converse even if the gap promise fails the condition only along a subsequence.

## Memory and operations

The receiver gets one qubit at a time. Between arrivals it may retain one two-dimensional quantum system plus unlimited classical information. Fresh local ancillas, resets, measurements, classical feedback and randomness are available. Everything quantum except that one system leaves the apparatus before the next input. There is no retained environment, entanglement with future inputs or extra copy of the source. All pilot samples, failed tests and unused suffixes count toward $`n`$.

The stated linear operation count uses ideal rotations with angles chosen from the step and classical record. It excludes classical processing time. Exact null silence assumes perfect operations. Memory noise, faulty calibration and the cost of synthesizing rotations in a discrete gate set are outside the theorem.

## A test that exposes the memory advantage

Test $`p=0`$ against $`p=\lambda/n`$ for fixed $`\lambda>0`$. The false-alarm probability must vanish uniformly in the axis. Power is the infimum over axes of the probability of raising an alarm under the alternative.

A second receiver may process disjoint blocks of at most $`b`$ inputs, retaining only a classical record across blocks. The maximum size $`b`$ is fixed as $`n`$ grows. The [block theorem](blocks.md) gives its best limiting power as $`1-e^{-\lambda(1-1/b)}`$, including adaptive choices. The [one-qubit detector](receiver.md) reaches the collective limit $`1-e^{-\lambda}`$. Both attainments have zero false alarms.

A classical record alone therefore cannot simulate the count experiment on any interval containing zero and $`\lambda/n`$ eventually. For example, $`g_n=1/2`$ gives a strict memory advantage. If the promise permits only $`p=0`$, returning zero immediately suffices.

Growing disjoint blocks can approach collective power for this test. Choose a size tending to infinity but at most $`\sqrt n`$ and use [symmetric projections](blocks.md#the-symmetric-test). Their log miss probability is $`\lfloor n/b\rfloor[b\log(1-p)+O(p)]\to-\lambda`$. The streaming design uses constant coherent storage across such a growing group.
