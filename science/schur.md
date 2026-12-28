# Sampling total spin from identical qubits

[Science index](README.md) · [One-qubit count sampler](sampler.md) · [Streaming converse](https://github.com/GoGoKo699/Schur-Sampling-Memory/blob/main/science/iid.md)

Near equal eigenvalues a perfectly aligned counter would reveal information that even a collective spin measurement cannot supply. What if the requested output is the spin measurement's own random label? A growing memory can reproduce its whole distribution. The construction uses the one-qubit counter far from equality and a different measurement close to equality.

## The target and the memory threshold

Write $`\rho_x=(I+x\cdot\sigma)/2`$, $`s=\|x\|`$ and $`p=(1-s)/2`$. Each arrival is an independent copy of $`\rho_x`$ with the **same** unknown vector $`x`$. Weak Schur sampling measures the total spin $`j`$ of all $`n`$ copies. Equivalently it returns the integer $`k=n/2-j`$. With $`P_j`$ the full projector onto spin $`j`$, define

```math
\begin{aligned}
Q_{n,p}(k)&=\mathrm{tr}(P_{n/2-k}\rho_x^{\otimes n}),\\
\epsilon_n&=\sup_x\frac12\sum_{k=0}^{\lfloor n/2\rfloor}
\big|\Pr_x(\widehat k=k)-Q_{n,p}(k)\big|.
\end{aligned}
```

The sum compares probabilities at the exact labels. No tolerance in the value of a label is allowed. The receiver consumes each copy in one pass with unlimited classical storage and feedback. It can carry a quantum system of dimension at most $`D_n`$ between arrivals under the [same rules for temporary workspace](model.md#memory-and-operations). No input or purification must be returned.

* **All spectra.** Vanishing $`\epsilon_n`$ is possible exactly when $`D_n\to\infty`$. The growth can be arbitrarily slow.
* **One persistent qubit.** For the interval promise $`s\ge g_n`$, with the supremum restricted accordingly, vanishing error is possible exactly when $`\sqrt n\,g_n\to\infty`$.

For necessity use the [fixed-memory testing theorem](https://github.com/GoGoKo699/Schur-Sampling-Memory/blob/main/science/iid.md). At any two distinct fixed local radii $`0\le a\lt c`$, the lengths are $`a/\sqrt n,c/\sqrt n`$. Draw a uniform axis once under either hypothesis and use equal priors. Averaging makes each state scalar in every full spin sector, so a likelihood test on the ideal label is collectively optimal. Every fixed quantum dimension suffers a strictly positive asymptotic shortfall. A sampler with uniform TV error $`\epsilon_n`$ would lose at most $`\epsilon_n`$ in this test, since the guarantee survives averaging and classical decisions.

If $`D_n`$ stays bounded on a subsequence, take $`a=0,c=2`$ there. If $`\sqrt n\,g_n\le C`$ on a subsequence, take $`C\lt a\lt c`$ there instead. Both hypotheses then lie inside the promise for all sufficiently large sizes on that subsequence. This argument uses only one decision to obstruct a sampler. The sufficiency proofs below control all decisions at once.

## Far from equality, transfer a binomial sample

At spin $`n/2-k`$ the multiplicity is $`\binom nk-\binom n{k-1}`$, taking $`\binom n{-1}=0`$. Indeed the weight-$`k`$ subspace in the eigenbasis counts each sector with second row at most $`k`$ once per multiplicity. Each copy of this spin has one vector at each weight from $`k`$ through $`n-k`$. Thus

```math
Q_{n,p}(k)=\left[\binom nk-\binom n{k-1}\right]
\sum_{l=k}^{n-k}p^l(1-p)^{n-l}.
```

Let $`B=\mathrm{Bin}(n,p)`$ and extend $`Q_{n,p}`$ by zero on the remaining counts. For $`0\lt p\lt1/2`$ a geometric sum gives, on the valid labels,

```math
\begin{aligned}
\frac{Q_{n,p}(k)}{B(k)}
&\le\frac{(n-2k+1)(1-p)}{(n-k+1)s}\\
&=1+\frac{np-k+p}{(n-k+1)s}.
\end{aligned}
```

Summing only the positive differences and using $`\mathbb E_B|k-np|\le\sqrt n/2`$ gives

```math
\mathrm{TV}(Q_{n,p},B)
\le\frac{\sqrt n+1}{ns}.
```

Both laws concentrate at zero for $`p=0`$. Clipping a count at $`\lfloor n/2\rfloor`$ fixes the target law, so it can only improve the bound. The [one-qubit count sampler](sampler.md) followed by clipping therefore proves sufficiency on the promised intervals, including the pure endpoint.

## A pilot selects the measurement

For the full spectrum choose the block size and budget

```math
\begin{aligned}
b&=\min\{\lfloor\log_2 D_n\rfloor,\lfloor n^{1/8}\rfloor\},\\
h&=b^{1/8},\qquad m=\lceil n/h\rceil,\qquad N=n-m.
\end{aligned}
```

Use the procedure once $`b\ge2`$, $`m\ge6`$, $`N\ge b`$ and $`2h/\sqrt n\le1/2`$. Otherwise consume the stream and output zero. The fallback eventually disappears. All of $`b,h,m,N`$ diverge and $`m/N\to0`$.

Measure the first $`m`$ qubits in three nearly equal Pauli groups. Their vector of sample means $`z`$ obeys $`\mathbb E\|z-x\|^2\le18/m`$. Use the far measurement if $`\|z\|>3h/(2\sqrt n)`$ and the near measurement otherwise. With probability at least $`1-72n/(mh^2)`$, the chosen method is in its range of validity,

* the far method requires $`s\ge h/\sqrt n`$,
* the near method requires $`s\le2h/\sqrt n`$.

Indeed the norm error exceeds or equals $`h/(2\sqrt n)`$ with at most the stated failure probability. The pilot is independent of all subsequent data for each source.

**Far measurement.** Run the count sampler on the remaining $`N`$ copies with lower bound $`h/\sqrt n`$. Its scaled gap is $`h\sqrt{N/n}\to\infty`$. For the returned count $`K`$, add a classical $`\mathrm{Bin}(m,K/N)`$ draw and clip the sum at $`\lfloor n/2\rfloor`$. [Padding](sampler.md#restoring-the-paid-copies-in-distribution) costs at most $`\sqrt{m/(2N)}`$ beyond the original count error. The binomial comparison above costs another $`O(1/h)`$.

## Near equality, keep classical descriptions of spin states

Divide the remaining $`N`$ inputs into blocks of size $`b`$ with a possible shorter last block. Store one block at a time. For a block of size $`d\le b`$, let $`S=\sum_{i=1}^d\sigma^{(i)}`$ denote the vector of Pauli sums, twice the angular momentum.

Resolve the spin $`j`$ and a basis index in its multiplicity space. In that spin space measure the coherent-state POVM with elements

```math
(2j+1)|j,u\rangle\langle j,u|\,du,
```

where $`du`$ is uniform probability on the unit sphere and $`|j,u\rangle`$ is the highest weight along $`u`$. Record the spin, index and direction together as $`y`$. This specifies a rank-one projector $`P_y`$ on the original block. Discard the block. Only its classical description crosses the block boundary.

The resolution of identity follows by rotation symmetry and trace. A block record also gives an unbiased vector observation

```math
Y=(2j+2)u,\qquad \mathbb E_x Y=d x.
```

To see the first moment, in the spin basis with magnetic number $`l`$ along an axis, the corresponding diagonal distribution of $`(1+u_z)/2`$ has beta parameters $`j+l+1,j-l+1`$. This follows by expanding the symmetric product of $`2j`$ qubits along $`u`$. Azimuthal averaging removes the off-diagonal terms. The resulting mean of $`u_z`$ is $`l/(j+1)`$, proving the identity along every axis. One may replace the sphere by a finite weighted set preserving both the matrix resolution and these first moments, by convexity in finite dimension.

Let $`\widehat x`$ be the sum of the block observations divided by $`N`$, projected onto the ball of radius $`1/2`$. Given the records, compute the spin probabilities of the **known** state

```math
\left(\bigotimes_{\mathrm{blocks}}P_y\right)
\otimes\rho_{\widehat x}^{\otimes m}.
```

Draw one label from these probabilities classically. This can use direct matrix arithmetic with unrestricted classical resources. The expression specifies a distribution to compute. No physical copies are recreated. The procedure requires at most $`2^b\le D_n`$ retained levels and makes no claim of efficient classical simulation.

## Why the block descriptions suffice

Analyze a virtual channel that prepares the indicated projector after measuring each block. Write its Kraus operators as $`K_y=\sqrt{c_y}P_y`$, where the weights include the spin factor and any quadrature weights. Sums include integration for continuous outcomes. Both $`\sum_y K_y^*K_y`$ and $`\sum_y K_y K_y^*`$ equal the identity.

Set $`R=\rho_x^{\otimes d}`$ and stack the Kraus operators in an isometry $`V`$. Regard the two matrices

```math
V\sqrt R,\qquad (\sqrt R\otimes I)V
```

as unit vectors by vectorization. Tracing out the column index and the Kraus label yields the channel output and $`R`$, respectively, using trace preservation and unitality. Their overlap is

```math
\begin{aligned}
F_d&=\sum_y c_y\big(\mathrm{tr}(P_y\sqrt R)\big)^2,\\
1-F_d&=\sum_y c_y\,\mathrm{Var}_y(\sqrt R),
\end{aligned}
```

where the variance is in the pure state $`P_y`$. Rotate coordinates so $`x`$ points along the third axis. Then

```math
\sqrt R=2^{-d/2}(1-s^2)^{d/4}
\exp\!\left(\tfrac12\mathrm{atanh}(s)S_z\right).
```

Since $`ds\le2bh/\sqrt n=o(1)`$, this function on $`[-d,d]`$ has Lipschitz constant at most $`C2^{-d/2}s`$. A Lipschitz function increases variance by at most its squared Lipschitz constant, by comparing two independent draws from the spectral law. A coherent state has $`\mathrm{Var}_y(S_z)=2j(1-u_z^2)`$ by its symmetric product representation. The weights $`2^{-d}c_y`$ are exactly the record law at the maximally mixed state, where $`\mathbb E_0[4j(j+1)]=3d`$ by tracing $`S^2`$. Consequently

```math
1-F_d\le C s^2\sqrt d.
```

The vector overlaps multiply for independent blocks. Trace distance, defined as half the trace norm of the difference, contracts under partial trace. Thus the distance of the averaged virtual blocks from $`\rho_x^{\otimes N}`$ is at most

```math
\sqrt{2\sum_{\mathrm{blocks}}(1-F_d)}
\le C s\sqrt{N/\sqrt b}
\le C h/b^{1/4}=o(1).
```

Here $`N\ge b`$ absorbs the last short block. This estimate also holds with $`m`$ independent true copies appended.

## Paying for the pilot using the same records

For each block,

```math
\mathbb E_x[4j(j+1)]=3d+d(d-1)s^2,
```

by expanding $`S^2`$ in the product input. Hence $`\mathbb E_x\|Y\|^2\le C d`$ in the near range. Independence, unbiasedness and projection onto a ball containing $`x`$ give $`\mathbb E_x\|\widehat x-x\|^2\le C/N`$.

On that ball both density matrices have eigenvalues at least $`1/4`$. The Hilbert–Schmidt distance of their square roots is at most that of the matrices themselves. Indeed, writing $`A,B`$ for the roots, the map $`Z\mapsto AZ+ZB`$ has singular values at least one and takes $`A-B`$ to $`A^2-B^2`$. Vectorizing the roots and taking tensor powers therefore bounds the trace distance for $`m`$ copies by $`C\sqrt m\,\|\widehat x-x\|`$.

Apply this last comparison **conditional on the records**, holding every block projector fixed. Averaging costs at most $`C\sqrt{m/N}`$. No independence between the estimate and the prepared block descriptions is needed. With true pilot copies in place, averaging over records gives exactly the virtual channel analyzed above. Measuring total spin cannot increase either trace distance. Adding the vanishing pilot selection error proves the uniform TV claim.

[Finite checks](../verification/check_schur.py) compare the virtual channel and the count transfer with direct spin calculations.
