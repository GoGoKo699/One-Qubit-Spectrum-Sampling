# Catching a rare component with one memory qubit

[Science index](README.md) · [Experiment](model.md) · [Count sampler](sampler.md)

Suppose a pilot sample suggests a direction $`|\phi\rangle`$. Measuring each new qubit along it would mistake a small, systematic angular error for a population in the orthogonal state. We can remove this ambiguity exactly. A pure source produces the same amplitude for an excitation at every position. Comparing those amplitudes cancels a common tilt.

## One update

Use $`|0\rangle=|\phi\rangle`$ and an orthogonal $`|1\rangle`$. In a block of length $`b`$, store the first qubit. After $`j`$ arrivals the two states still being processed are encoded as

```math
|0\rangle^{\otimes j}\mapsto |0\rangle,\qquad
|W_j\rangle=\frac{1}{\sqrt j}\sum_{i=1}^j |e_i\rangle
\mapsto |1\rangle .
```

Here $`e_i`$ is the string with its only one at position $`i`$. For arrival $`t=j+1`$, write memory first and incoming qubit second. Rotate the one-excitation plane to the following orthonormal basis.

```math
\begin{aligned}
|w_t\rangle&=\frac{\sqrt{t-1}|10\rangle+|01\rangle}{\sqrt t},\\
|d_t\rangle&=\frac{|10\rangle-\sqrt{t-1}|01\rangle}{\sqrt t}.
\end{aligned}
```

- **Continue** with the single Kraus operator $`|0\rangle\langle00|+|1\rangle\langle w_t|`$. The two amplitudes stay coherent.
- **Flag** on the projection onto $`d_t`$.
- **Stop silently** on $`|11\rangle`$. Even a pure source in a tilted basis can produce two excitations.

Either stop consumes the remainder of this block without another flag. At its end discard any continuing memory. The three effects sum to identity. One two-qubit rotation can map $`w_t,d_t`$ to $`|10\rangle,|01\rangle`$ and fix the other two basis states. Measure the second qubit. A zero leaves the first as memory. On a one, read the first qubit to distinguish a flag from a silent stop. This requires one coherent qubit between arrivals and at most a constant number of ideal local operations per arrival.

## Exact flag law

On the original prefix of length $`t`$ the flag projects onto

```math
\frac{\sum_{i=1}^{t-1}|e_i\rangle-(t-1)|e_t\rangle}
     {\sqrt{t(t-1)}} .
```

Indeed the earlier continuation maps retain the vacuum and the uniform single excitation and annihilate their orthogonal complement. This follows inductively from the definition of $`w_t`$. Pulling the flag back through those maps gives the displayed unit vector, including the probability of having reached that step.

Put $`r=\langle\phi|\rho|\phi\rangle`$. In the single-excitation coordinates of $`\rho^{\otimes t}`$ all diagonal entries are $`(1-r)r^{t-1}`$ and all off-diagonal entries are $`|\rho_{01}|^2r^{t-2}`$. The expectation on a zero-sum unit vector is their difference, $`r^{t-2}\det\rho`$. The disjoint flag times therefore give

```math
q_b(r)=p(1-p)\sum_{j=0}^{b-2}r^j .
```

An empty sum is zero. This formula holds conditionally on any pilot estimate independent of the block. Every pure input is silent, regardless of the pilot. At $`b=2`$ the flag is the singlet test. For $`b=3`$ its probability over the block is $`p(1-p)(1+r)`$. The third input contributes a new comparison to the first two together.

## A finite guarantee with a paid pilot

For the binary test alone, take $`m\ge6`$ pilot copies for balanced Pauli tomography, then $`B=\lfloor(n-m)/b\rfloor`$ independent blocks given the pilot. Alarm on any flag. This version needs neither a trigger nor a synthetic count. It works even at budgets for which the conservative universal [sampler](sampler.md) uses its fallback.

Let $`q_*=q_b(1-p)`$. On $`[0,1]`$ the derivative of the sum in the flag law is at most $`(b-1)(b-2)/2`$ for $`b\ge2`$. The probability of at least one flag, as a function of the block probability, has derivative at most $`B`$. The [pilot bound](sampler.md#how-much-error-does-the-pilot-introduce) gives $`\mathbb E[(1-p)-r]\le18/[m(1-2p)]`$. Thus for $`p\lt1/2`$ the power is at least

```math
1-(1-q_*)^B-
\frac{9Bp(1-p)(b-1)(b-2)}{m(1-2p)} .
```

For $`n=120{,}000`$, $`p=1/n`$, $`m=6{,}000`$ and $`b=24`$ this gives **more than 56.75%** for every eigenbasis. All 4,750 blocks and the pilot fit the supplied sample. See the [finite checks](../verification/README.md).

At $`p=\lambda/n`$ for fixed positive $`\lambda`$, choose $`m=\lfloor n^{2/3}\rfloor`$ and $`b=\lfloor n^{1/3}\rfloor`$. Then $`q_*=(b-1)p+O(b^2p^2)`$, so $`Bq_*=\lambda+O_\lambda(n^{-1/3})`$ and $`Bq_*^2=O_\lambda(n^{-2/3})`$. The pilot penalty is $`O_\lambda(b/m)`$. The power therefore reaches $`1-e^{-\lambda}`$ with error $`O_\lambda(n^{-1/3})`$, using the [no-impurity upper bound](blocks.md#the-symmetric-test).

## Why repeatedly testing a pair falls short

A natural alternative keeps one member of each symmetric pair for the next SWAP test. This is the qubit specialization of the [streaming antisymmetrization algorithm](../references/RELATED_WORK.md). Alarm on the first antisymmetric result. In the true eigenbasis, start the memory populations at $`(1-p,p)`$ as a column. The unnormalized update on a miss is

```math
A=\begin{pmatrix}
1-3p/4 &(1-p)/4\\
p/4 &(1+3p)/4
\end{pmatrix}.
```

Equal input labels survive unchanged. Different ones pass the symmetric test half the time, then leave equal populations on the retained qubit. This gives both columns. The sum of the entries after $`n-1`$ updates is the miss probability. The larger eigenvalue is

```math
\frac{5+\sqrt{9-32p(1-p)}}8=1-\frac{2p}{3}+O(p^2).
```

At zero impurity the initial vector is the eigenvector for one and the other eigenvalue is $`1/4`$. The eigenprojections vary continuously there. At $`p=\lambda/n`$ the limiting power is consequently $`1-e^{-2\lambda/3}`$. This comparison concerns that particular update rule. The contrast receiver keeps a growing prefix in a coherent superposition, recovering the missing fraction.
