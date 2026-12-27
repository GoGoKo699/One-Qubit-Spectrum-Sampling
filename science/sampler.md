# Sampling the smaller-eigenvalue count

[Science index](README.md) · [Model](model.md) · [Receiver](receiver.md) · [Converse](boundary.md)

Suppose $`0 \le p \le (1-g_n)/2`$ and $`h=\sqrt n\,g_n \to \infty`$. With one qubit of memory between arrivals we can return an integer $`T`$ satisfying

```math
\sup_{p,\psi}
\mathrm{TV}\bigl(\mathcal L(T),\mathrm{Bin}(n,p)\bigr)
\longrightarrow 0.
```

The supremum runs over the promised interval and every dominant eigenket $`\psi`$. At $`p=0`$, $`T=0`$ with probability one for every $`n`$.

An estimated basis works well when there are many minority outcomes. On a pure input even a slight basis error can produce a spurious count. We therefore allow direct measurement only after a separate pair test has certified that the input is mixed. Otherwise we count [contrast flags](receiver.md), which are silent on every identical pure product.

## Divide the input budget

Set $`s=1-2p \ge g_n`$. Only the known lower bound enters the design. For $`h>0`$ take

```math
\begin{aligned}
L &= \min\{n^{1/32},\sqrt h\},\\
m &= \lfloor n/L\rfloor,\\
M &= \lfloor n^{13/16}\rfloor,\\
b &= \lfloor n^{1/3}\rfloor,\\
N &= b\left\lfloor\frac{n-m-2M}{b}\right\rfloor.
\end{aligned}
```

Use the following procedure when $`n\ge16`$, $`h>0`$, $`m\ge6`$, $`b\ge2`$ and $`N\ge n/2`$. Otherwise discard the inputs and return zero. The fallback eventually disappears since $`L\to\infty`$, $`m\to\infty`$ and

```math
\frac{n-N}{n}
\le L^{-1}+2n^{-3/16}+n^{-2/3}.
```

1. **Pilot.** Split the first $`m`$ copies as evenly as possible among Pauli $`X,Y,Z`$ measurements. Normalize the vector of sample means, choosing a fixed unit vector if it vanishes. Let $`\phi`$ be the pure state in that direction.
2. **Trigger.** Test the next $`M`$ disjoint pairs for antisymmetry. Record whether any test fires. Reserve all $`2M`$ inputs for this step even if the first pair fires.
3. **Count.** On a trigger, measure the next $`N`$ copies in the pilot basis and count outcomes orthogonal to $`\phi`$. With no trigger, use those same $`N`$ positions for $`N/b`$ fresh blocks of length $`b`$ with vacuum $`\phi`$. Count one per flagged block. Charge the whole block even on an early stop. Call either count $`K`$.
4. **Pad.** Discard the remaining $`n-m-2M-N`$ copies. Using fresh classical randomness, draw $`Y\mid K\sim\mathrm{Bin}(n-N,K/N)`$ and return $`T=K+Y`$.

All three quantum stages use disjoint inputs. The pair test stores the first qubit until the second arrives. The block receiver reuses that memory, resetting it at each block boundary. We charge all $`n`$ arrivals, including discards, and use $`O(n)`$ fixed-size quantum operations with ideal, classically controlled rotations. The [resource model](model.md) allows fresh local ancillas and unrestricted classical processing. These bounds do not address gate synthesis.

## How much error does the pilot introduce?

Write $`u,v`$ for the unit Bloch vectors of $`\psi,\phi`$, and $`x`$ for the vector of sample means. The source has Bloch vector $`su`$. Each coordinate uses at least $`m/6`$ copies, with single-shot variance at most one. Thus

```math
\mathbb E\|x-su\|^2 \le 18/m.
```

The vector $`sv`$ is a nearest point to $`x`$ on the sphere of radius $`s`$, even for the tie at zero. Hence $`s\|v-u\|\le2\|x-su\|`$. In the pilot basis the vacuum probability is $`r=\langle\phi|\rho|\phi\rangle=(1+s\,u\cdot v)/2`$. Write $`\delta=(1-p)-r`$ for the excess probability of a direct minority outcome. Then

```math
\begin{aligned}
\delta &= \frac{s}{4}\|v-u\|^2
\le \frac{\|x-su\|^2}{s},\\
\mathbb E\delta &\le \frac{18}{ms}.
\end{aligned}
```

We will bound each branch against $`\mathrm{Bin}(N,p)`$, conditioning on the pilot before averaging. The trigger is independent of the pilot and counting inputs for every fixed source.

## Direct count for many expected minority outcomes

Suppose $`np\ge n^{1/8}`$. Given the pilot, this count has law $`\mathrm{Bin}(N,p+\delta)`$. For Bernoulli laws with parameters $`a,p`$ and $`0\lt p\lt1`$, the bound $`\log t\le t-1`$ gives

```math
D(\mathrm{Ber}(a)\Vert\mathrm{Ber}(p))
\le \frac{(a-p)^2}{p(1-p)}.
```

Here $`D`$ is relative entropy in nats. Add over independent trials, apply Pinsker's inequality and take the sum of the trials. Averaging the resulting TV bound over the pilot gives a direct-count error at most

```math
\frac{\sqrt N\,\mathbb E\delta}{\sqrt{2p(1-p)}}
\le \frac{72L}{\min\{n^{1/16},h\}}.
```

Indeed $`m\ge n/(2L)`$. For $`p\le1/4`$ use $`s\ge1/2`$ and $`\sqrt{np}\ge n^{1/16}`$. For $`p\ge1/4`$ use $`\sqrt{2p(1-p)}\ge1/2`$ and $`\sqrt n\,s\ge h`$.

## Contrast count for rare minority outcomes

Suppose $`np\le n^{1/4}`$ and let $`X\sim\mathrm{Bin}(b,p)`$. Given the pilot, the [one-block flag probability](receiver.md) is

```math
q_b=p(1-p)\sum_{j=0}^{b-2}r^j.
```

Since $`r\le1-p`$, the sum gives $`q_b\le1-(1-p)^b-p\le\Pr(X\ge1)`$. First replace $`X`$ by its nonzero indicator, then change the indicator probability to $`q_b`$. This costs at most

```math
\begin{aligned}
&\Pr(X\ge2)+\Pr(X\ge1)-q_b\\
&\qquad\le \binom b2 p^2+bp-q_b.
\end{aligned}
```

Use $`1-r^j\le j(1-r)`$ and $`1-r=p+\delta`$ to obtain

```math
\begin{aligned}
bp-q_b
&=p+p\sum_{j=0}^{b-2}[1-(1-p)r^j]\\
&\le p+(b-1)p^2\\
&\quad +\binom{b-1}{2}p(p+\delta).
\end{aligned}
```

Conditional on the common pilot, the block flags are independent. Add the TV costs over $`N/b`$ blocks, then pass to the sum of the flags. The sum of the independent target counts has law $`\mathrm{Bin}(N,p)`$. Averaging over the pilot now bounds the contrast-count error by

```math
\begin{aligned}
&Np\left(\frac1b+bp+\frac b2\mathbb E\delta\right)\\
&\quad\le 2n^{-1/12}+n^{-1/6}+36L n^{-5/12}.
\end{aligned}
```

Here $`p\le n^{-3/4}`$ implies $`s\ge1/2`$, so $`\mathbb E\delta\le72L/n`$. Also $`n^{1/3}/2\le b\le n^{1/3}`$. The first error term accounts for the single direction lost to the symmetric sector of each block.

## Why the trigger works

The antisymmetric probability per pair is $`(1-\mathrm{tr}(\rho^2))/2=p(1-p)`$. Thus

* When $`np\le n^{1/8}`$, the trigger probability is at most $`Mp\le n^{-1/16}`$.
* When $`np\ge n^{1/4}`$, independence bounds the no-trigger probability by $`\exp(-Mp(1-p))\le\exp(-n^{1/16}/4)`$, using $`M\ge n^{13/16}/2`$.

Between these cutoffs both count bounds apply. Outside the overlap, charge TV one on the branch without a guarantee, weighted by its selection probability. Convexity therefore bounds the error of $`K`$ by the sum of the two count bounds and the two trigger bounds, uniformly over the source.

At $`p=0`$ the trigger probability and $`q_b`$ both vanish for every pilot. Consequently $`K=Y=T=0`$ almost surely.

## Restoring the paid copies in distribution

Write $`d=n-N`$. Padding is a fixed random map on counts, so it cannot increase the TV error already incurred. It remains to analyze the map on an ideal $`J\sim\mathrm{Bin}(N,p)`$.

Compare the joint law of $`J`$ and $`d`$ synthetic trials of parameter $`J/N`$ with the joint law using $`d`$ independent true trials of parameter $`p`$. For $`0\lt p\lt1`$ their relative entropy, in that order, is at most

```math
d\,\frac{\mathbb E[(J/N-p)^2]}{p(1-p)}
=\frac{d}{N}
```

by conditioning on $`J`$ and applying the Bernoulli bound above. The endpoint laws agree exactly. Pinsker's inequality and summation give an additional TV cost of at most $`\sqrt{d/(2N)}`$, since the true sum is $`\mathrm{Bin}(n,p)`$.

In particular the total uniform error is

```math
O\left(L^{-1/2}
+\frac{L}{n^{1/16}}+\frac{L}{h}\right)=o(1).
```

This follows from the budget bound, $`L\le n^{1/32}`$ and $`L\le\sqrt h`$. The output simulates the law of a count. No individual minority labels are recovered. The [converse](boundary.md) shows why the gap condition is necessary even for a collective measurement.
