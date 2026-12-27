# Why an unknown axis matters near degeneracy

[Science index](README.md) · [Count theorem](model.md) · [Construction](sampler.md)

Suppose $`\sqrt n\,g_n`$ stays below a finite $`C`$ along a subsequence. Two allowed spectra then give more distinguishable ideal counts than available states. It suffices to hide a single bit about the axis.

## Reflecting the count

Fix $`u>t>C\ge0`$. For $`h=t,u`$ put

```math
p_h=\frac{1-h/\sqrt n}{2},\qquad B_h=\mathrm{Bin}(n,p_h).
```

Both parameters are allowed for all sufficiently large sizes on the subsequence. Choose the dominant eigenket to be either computational basis vector with equal probabilities, **once for the whole batch**. For each choice the input is still a valid independent product. A uniform guarantee survives this averaging.

The two averaged inputs commute. Conditional on the computational Hamming weight, the strings are uniform under both hypotheses. Measuring in that basis and randomly processing the string thus simulates any POVM on these diagonal states. The full distinguishability is the TV distance between the two weight laws

```math
M_h(j)=\tfrac12[B_h(j)+B_h(n-j)],\quad h=t,u .
```

If a measurement simulates the ordered count with worst-case error $`\epsilon_n`$, contraction of TV and two triangle inequalities imply

```math
\mathrm{TV}(B_t,B_u)
\le \mathrm{TV}(M_t,M_u)+2\epsilon_n.
```

## Strict loss in the limit

For a count $`J`$ use the coordinate $`(n-2J)/\sqrt n`$. Add uniform noise on $`[-1/\sqrt n,1/\sqrt n]`$ independently. Each count now occupies its own interval up to null endpoints. This transformation preserves TV exactly and turns reflection of the count into reflection about zero.

For $`J`$ of law $`B_h`$ the resulting density tends in $`L^1`$ to $`f_h(x)=e^{-(x-h)^2/2}/\sqrt{2\pi}`$. At fixed $`x`$, take the nearest grid point, with index $`j`$ and $`a=j/n`$. The density there is $`\sqrt n\,B_h(j)/2`$. Stirling's formula gives

```math
B_h(j)=
\frac{\exp[-nD(a\Vert p_h)]}{\sqrt{2\pi n a(1-a)}}(1+o(1)),
```

where $`D`$ is Bernoulli relative entropy in nats. Both parameters tend to one half and $`a-p_h=(h-x)/(2\sqrt n)+O(1/n)`$. Taylor expansion gives $`nD(a\Vert p_h)\to(x-h)^2/2`$. Thus the densities converge pointwise away from grid boundaries. Integrating their minimum with the limiting density by dominated convergence proves $`L^1`$ convergence since both densities have unit mass.

Put $`m_h(x)=[f_h(x)+f_h(-x)]/2`$. Reflection preserves normal TV distance but averaging the two orientations reduces it strictly,

```math
\mathrm{TV}(m_t,m_u)\lt\mathrm{TV}(f_t,f_u).
```

Indeed for $`x>(t+u)/2`$, $`f_t(x)-f_u(x)`$ is negative while $`f_t(-x)-f_u(-x)`$ is positive. The triangle inequality for the absolute value is strict on this whole interval. Hence the earlier bound forces positive limiting error along the subsequence even if all inputs are held together.

The obstruction requires uniformity over an interval containing **two** local radii. If the spectrum itself were specified, the target count could simply be drawn classically. See the [finite comparison](../verification/README.md#hiding-the-axis) at radii one and two.
