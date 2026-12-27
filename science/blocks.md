# Sharp power for adaptive blocks

[Science index](README.md) · [Model](model.md) · [Related work](../references/RELATED_WORK.md)

A receiver gets $`n`$ independent qubits with a common unknown dominant eigenket $`\psi`$. Write $`P_\psi=|\psi\rangle\langle\psi|`$ and

```math
\rho_{\psi,p}=(1-p)P_\psi+p(I-P_\psi).
```

The null has $`p=0`$. The alternative has $`p=\lambda/n`$ for fixed $`\lambda>0`$. Take $`n>2\lambda`$ throughout. A receiver chooses the next block size $`1\le k\le b`$ and a joint measurement from the previous classical record and private randomness. It uses at most $`n`$ copies in disjoint blocks. Only classical data pass between blocks. The integer $`b\ge1`$ is fixed. The [last section](#stopping-inside-a-block) also allows a block to end in response to measurements on its own inputs.

**Theorem.** For an alarm event $`A`$, suppose $`\alpha_n=\sup_\psi\Pr_{\psi,0}(A)\to0`$ at any rate. Then

```math
\limsup_{n\to\infty}\inf_\psi\Pr_{\psi,p}(A)
\le 1-e^{-\lambda(1-1/b)}.
```

One test attains this limit for every axis with $`\alpha_n=0`$. In particular, single-copy measurements have vanishing worst-case power. The unrestricted benchmark is $`1-e^{-\lambda}`$.

## The symmetric test

Let $`\Pi_k`$ project onto the symmetric subspace of $`k`$ qubits. The test that alarms on $`I-\Pi_k`$ comes from [Zhang, Wang and Ying, Theorem 1](../references/RELATED_WORK.md). Identical pure copies always pass the symmetric projection. For the alternative, let $`D_{k,j}`$ be the normalized uniform superposition of strings with $`j`$ copies of $`\psi^\perp`$ and $`k-j`$ copies of $`\psi`$. There is one such symmetric vector per excitation number. Its eigenvalue under $`\rho_{\psi,p}^{\otimes k}`$ is $`(1-p)^{k-j}p^j`$. Put

```math
t=\frac{p}{1-p},\qquad Z_k=\sum_{j=0}^k t^j.
```

The probability of the symmetric outcome is

```math
a_k=(1-p)^k Z_k
    =1-(k-1)p+O_b(p^2)\qquad(k\le b).
```

Testing $`\lfloor n/b\rfloor`$ full blocks and ignoring the remainder gives miss probability $`a_b^{\lfloor n/b\rfloor}\to e^{-\lambda(1-1/b)}`$. For an unrestricted measurement, $`a_n\to e^{-\lambda}`$ since $`1\le Z_n\le 1/(1-t)`$. Every test misses with probability at least $`(1-p)^n(1-\alpha_n)`$ because the alternative contains the pure product with weight $`(1-p)^n`$.

The [one-qubit sampler](sampler.md) attains the unrestricted benchmark too. Take $`g_n=1/2`$ so the promise includes $`p=\lambda/n`$ eventually. Alarm on a positive count. The sampler is silent on pure inputs and the ideal binomial count is zero with probability $`(1-p)^n\to e^{-\lambda}`$.

The [weak-qubit lemma in Quantum-Readout-Rank-Threshold](../references/RELATED_WORK.md) gives the same $`k-1`$ coefficient for a fixed block in a local Fisher information problem. Here the concern is that many symmetric outcomes might teach the receiver the common axis well enough to detect more impurities.

## A normalized comparison experiment

For the upper bound on worst-case power, draw $`\psi`$ **once** from Haar probability $`\nu`$ on pure qubit rays. Include it in the probability space but keep it hidden from the receiver. Include all random coins used by the receiver in the classical record. Denote the joint laws of the axis and record by $`P`$ under the null and $`R`$ under the alternative. In a third law $`Q`$, run the same receiver and supply the normalized state

```math
\sigma_k=\frac{\Pi_k\rho_{\psi,p}^{\otimes k}\Pi_k}{a_k}
=\frac{1}{Z_k}\sum_{j=0}^k t^j |D_{k,j}\rangle\langle D_{k,j}|
```

whenever it chooses $`k`$. Conditional on the axis and past record, each block is fresh. This normalization is local to the chosen block. Global conditioning on all blocks being symmetric could bias the choices of sizes.

The product state commutes with $`\Pi_k`$, so the alternative dominates $`a_k\sigma_k`$ in positive semidefinite order. Each outcome kernel under $`R`$ therefore dominates $`a_k`$ times its counterpart under $`Q`$. Iterating on the same records gives

```math
R(A^c)\ge \mathbb E_Q\!\left[\mathbf{1}_{A^c}\prod_i a_{k_i}\right].
```

Since $`Z_k\ge1+t=1/(1-p)`$, we have $`a_k\ge(1-p)^{k-1}`$. On every path, $`\sum_i(k_i-1)\le (1-1/b)\sum_i k_i\le n(1-1/b)`$. Thus

```math
R(A^c)\ge (1-p)^{n(1-1/b)}\big(1-Q(A)\big).
```

It remains to show that $`P(A)\to0`$ implies $`Q(A)\to0`$. We prove a bounded relative entropy estimate for these joint laws.

## How concentrated can the axis posterior become?

Under $`Q`$, suppose the blocks supplied so far used $`m`$ copies. Conditional on the classical history $`h`$, the posterior $`\nu_h`$ of the axis satisfies, almost surely,

```math
\nu_h(d\psi)\le (m+1)\nu(d\psi).
```

Indeed, the map $`\mathcal D_p(X)=(1-2p)X+p\,\mathrm{tr}(X)I`$ sends $`P_\psi`$ to $`\rho_{\psi,p}`$. Applying it to each copy, projecting on both sides by $`\Pi_k`$ and dividing by the axis-independent $`a_k`$ gives a completely positive map from $`P_\psi^{\otimes k}`$ to $`\sigma_k`$. This map need only describe likelihoods on the given product inputs.

For any event $`F`$ in the history with fixed total $`m`$, its likelihood is $`\mathrm{tr}(E_F P_\psi^{\otimes m})`$ for some positive $`E_F`$. To see this, pull each outcome effect back through the block map, take the tensor product along each history and integrate over $`F`$. The choices and randomization weights along that history are fixed independently of the hidden axis. One can sum over all size sequences with that total. This argument applies to measurable measurement kernels, including continuous records.

The Haar average of $`P_\psi^{\otimes m}`$ is $`\Pi_m/(m+1)`$ by unitary invariance and irreducibility on the symmetric subspace. Since $`P_\psi^{\otimes m}\le\Pi_m`$, the likelihood of $`F`$ at every axis is at most $`m+1`$ times its Haar average. Applying this inequality to arbitrary history events gives the posterior bound. We use standard Borel records so conditional laws exist.

## Relative entropy for one more measurement

Fix a history, including the choice of the next measurement. Restrict its positive operator-valued measure (POVM) to the symmetric subspace, which supports both inputs under comparison. For the entropy bound we can refine it to effects

```math
|v_y\rangle\langle v_y|\,w(dy),\qquad
\|v_y\|=1,\qquad \int w(dy)=k+1.
```

For a continuous POVM, take its positive matrix density relative to its trace measure. Decompose the density into outer products of the columns of its positive square root. Append the column index to the outcome and absorb the squared column norms into $`w`$, dropping zero columns. Forgetting the index can only decrease relative entropy. This refinement is needed only for the current bound.

For a fixed $`v=v_y`$ set $`u_j=|\langle v|D_{k,j}\rangle|^2`$. The null and comparison outcome densities relative to $`w`$ are

```math
u=u_0,\qquad u'=Z_k^{-1}\sum_{j=0}^k t^j u_j.
```

In particular $`|u'-u|\le1-Z_k^{-1}\le C_b p`$. Controlling the logarithm of their ratio requires care near zeros of $`u`$.

The nonzero homogeneous polynomial $`\langle v|x^{\otimes k}\rangle`$ in two complex coordinates factors into linear forms,

```math
\langle v|x^{\otimes k}\rangle
=c\prod_{i=1}^k\langle a_i|x\rangle,\qquad \|a_i\|=1.
```

Let $`z_i=|\langle a_i|\psi\rangle|^2`$ and $`z=\min_i z_i`$. For $`z>0`$, insert $`x=\psi+s\psi^\perp`$ and divide by the constant term. The coefficient of $`s^j`$ on the left is $`\sqrt{\binom{k}{j}}\langle v|D_{k,j}\rangle/\langle v|D_{k,0}\rangle`$. On the right it is a sum of $`\binom{k}{j}`$ terms of modulus at most $`z^{-j/2}`$. Consequently

```math
\frac{u_j}{u}\le\binom{k}{j}z^{-j},\qquad
\frac{1}{Z_k}\le\frac{u'}u\le(1+t/z)^k.
```

Each $`z_i`$ is uniform on $`[0,1]`$ under Haar measure. The posterior cap implies that $`z=0`$ has posterior probability zero for each fixed outcome, hence also zero product measure by Tonelli's theorem. Set $`M=bn+1`$, allowing up to $`bn`$ copies in the comparison experiment below. Under $`\nu_h`$ the density of each $`z_i`$ is at most $`M`$. A decreasing function of $`z_i`$ has largest expectation under this cap when all mass fills $`[0,1/M]`$ at density $`M`$. Bounding a maximum by a sum yields

```math
\begin{aligned}
\mathbb E_{\nu_h}\log(1+t/z)
&\le kM\int_0^{1/M}\log(1+t/x)\,dx\\
&= k f(Mt),\\
f(a)&=(1+a)\log(1+a)-a\log a .
\end{aligned}
```

This is bounded uniformly in the history and outcome since $`Mt=O_{b,\lambda}(1)`$. Write $`D`$ for relative entropy in nats. For the next outcome laws $`Q_{\psi,h},P_{\psi,h}`$, bound the forward divergence by the sum of both divergences for the refinement. We get

```math
\begin{aligned}
\mathbb E_{\nu_h} D(Q_{\psi,h}\Vert P_{\psi,h})
&\le\int w(dy)\,\mathbb E_{\nu_h}
   \big[(u'-u)\log(u'/u)\big]\\
&\le C_{b,\lambda}p .
\end{aligned}
```

Indeed the absolute log ratio is bounded by $`\log Z_k+k\log(1+t/z)`$, the density difference is $`O_b(p)`$ and the total weight is $`k+1`$. All integrands in the symmetrized bound are nonnegative.

## From the record to the decision

There are at most $`n`$ blocks. Pad stopped records with deterministic symbols. The axis prior and the classical choice kernels contribute zero to the chain rule for relative entropy. Averaging each conditional divergence under $`Q`$ uses precisely the posterior just bounded. Hence

```math
D(Q\Vert P)\le C_{b,\lambda}np=O_{b,\lambda}(1).
```

By data processing to the alarm bit, $`Q(A)\log(1/P(A))\le D(Q\Vert P)+\log 2`$ when $`P(A)>0`$. Finite divergence forces $`Q(A)=0`$ if $`P(A)=0`$. Thus $`P(A)\le\alpha_n\to0`$ implies $`Q(A)\to0`$. The miss bound now gives $`\liminf_n R(A^c)\ge e^{-\lambda(1-1/b)}`$. The worst-axis power is at most the Haar-average power, proving the theorem.

## Stopping inside a block

Allow the receiver to measure and retain quantum systems within a block, requesting further fresh copies until a stopping decision at $`1\le k\le b`$. It can use only the copies already requested to decide whether to stop. It discards all quantum systems at the boundary, and the total number of requested copies is at most $`n`$.

In $`Q`$ now supply a fresh $`\sigma_b`$ at every start and discard the unused suffix at a stop. Use identical pure copies in blocks of length $`b`$ the same way in $`P`$. This leaves the null record unchanged. Each block is a POVM on $`b`$ inputs with the stopping time included in the record. An event ending at $`k`$ has an effect $`F_k\otimes I^{\otimes(b-k)}`$ since its suffix is untouched. The preceding posterior and entropy proof applies to this POVM with at most $`bn`$ virtual inputs and at most $`n`$ blocks. Again $`Q(A)\to0`$.

To compare with the real alternative, let $`\sigma_{b\to k}`$ be the first $`k`$ qubits of $`\sigma_b`$. Splitting each Dicke vector by the number of excitations in the suffix and tracing it out gives a diagonal state in the symmetric Dicke basis. Its weight on $`D_{k,i}`$ is $`t^i S_i/Z_b`$, where

```math
S_i=\sum_{\ell=0}^{b-k}t^\ell
\frac{\binom{k}{i}\binom{b-k}{\ell}}{\binom{b}{i+\ell}}.
```

Every fraction is at most one. For $`k=b`$ all $`S_i=1`$. For $`k\le b-1`$ and $`i\ge1`$, the constant term is at most $`k/b`$, so $`S_i\le k/b+t/(1-t)\le1\le S_0`$ for all sufficiently large $`n`$. Uniformly over the possible stops,

```math
S_0=1+(1-k/b)t+O_b(t^2).
```

The real product has eigenvalue $`(1-p)^k t^i`$ on $`D_{k,i}`$ and is positive on the orthogonal complement. Since $`Z_b=1+t+O_b(t^2)`$, we obtain

```math
\begin{aligned}
\sigma_{b\to k}
&\le \frac{S_0}{Z_b(1-p)^k}\rho_{\psi,p}^{\otimes k}\\
&\le e^{(1-1/b)kp+C_b p^2}\rho_{\psi,p}^{\otimes k}.
\end{aligned}
```

Apply this inequality to every stopped effect $`F_k`$ and multiply the resulting kernel bounds along each record. The actual lengths sum to at most $`n`$, so

```math
R(A^c)\ge e^{-(1-1/b)np-C_b np^2}\big(1-Q(A)\big).
```

As $`np^2\to0`$, the same sharp limit holds with these adaptive stopping decisions.
