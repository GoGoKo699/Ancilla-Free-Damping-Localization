# The optimal score with a fraction of the tag space

When a device damps, the extra hole can reveal its position. When it does not, the receiver must distinguish tiny changes in amplitude. A single-hole component helps the second task, but if its protected labels overlap, two jumps can leave similar records. **How much weight should the probe move into pairs of holes?**

In the [parallel model](model.md), fix $`0\lt\gamma\lt1`$ and let the available protected dimension satisfy $`r/N\to\alpha`$, with $`0\lt\alpha\lt1`$. For the unrestricted optimum $`P^\star`$ and the best success $`P_r`$ at this budget,

```math
\begin{aligned}
\lim_{N\to\infty}\frac{N^2(P^\star-P_r)}{\gamma}
 &= C(\alpha),\\
C(\alpha)&=
\begin{cases}
(1-\alpha)(1/4-\alpha), & \alpha\le 1/8,\\
(1-\alpha)/(64\alpha), & \alpha\ge 1/8.
\end{cases}
\end{aligned}
```

At or above one eighth, a vacuum and tagged single holes suffice at this precision. Below one eighth, the [complementary probe](complementary-probe.md) adds a positive weight of pairs. Their amplitudes fill the Fourier directions missed by the single-hole tags. The readout still uses only the returned systems and fresh workspace.

For example, when $`r/N\to1/16`$, optimizing the [earlier single pair-tag family](all-pairs.md#what-different-memory-sizes-achieve) gives $`11/60`$. The new optimum is $`45/256`$. The difference in the coefficient is $`29/3840`$. The comparison concerns the success gap scaled by $`N^2/\gamma`$. The finite-size optimum at arbitrary restricted dimension remains open.

## A sharp constraint on the removal Gram

Use the definitions in the [loss identity](memory-bounds.md#a-loss-identity-for-one-receiver). A pure probe and one reporting measurement suffice for the converse. The measurement dilation adds no protected dimensions. Let $`\mu`$ be the mean hole count and $`\nu`$ its second factorial moment. The nonnegative costs $`D`$ and $`J`$ quantify the no-jump residual and jump mistakes for this same measurement. With $`c=(1-\sqrt{1-\gamma})/(2\sqrt{1-\gamma})`$,

```math
\frac{N^2(P^\star-P)}{\gamma}
=\frac{N\nu}{N+c}+N(D/\gamma+J).
```

The [unassisted probe](all-pairs.md) has bounded scaled cost. We may therefore restrict to sequences with $`\nu=O(1)`$, $`D+J=O(1/N)`$. The [occupation estimates](memory-bounds.md#occupations-of-arbitrary-subsets) yield $`\mu=1/4+o(1)`$ and $`\max_i p_i=O(N^{-1/2})`$, where $`p_i`$ is the probability of a hole at site $`i`$.

Write $`B`$ for the Gram of the vectors obtained by removing one hole at each site. Its diagonal is $`p`$. We need both parts of its deviation from a scalar matrix.

**Off the diagonal.** The [jump Gram comparison](memory-bounds.md#the-jump-gram-and-available-rank) against correctly reported jump components gives

```math
\|B-\mathrm{diag}(p)\|_F^2
\le(2\sqrt J+J)^2=4J+o(N^{-1}).
```

**On the diagonal.** We show

```math
\sum_i(p_i-\mu/N)^2\le D/\gamma+o(N^{-1}).
```

Apply the exact subset formula to individual sites and project the resulting real vector off the constant direction. The constant term disappears. The term involving $`\langle\Pi_i\psi,e\rangle`$ has Euclidean norm $`O(1/N)`$ because the projections are orthogonal and $`\|e\|=O(1)`$. The vector $`(2\|b_i\|^2)_i`$ has even its sum bounded by $`O(1/N)`$. For the remaining term put $`R_i=2\Pi_i-I`$. Weighted Cauchy–Schwarz gives

```math
\begin{aligned}
|\langle R_i\psi,\Delta_i\rangle|^2
&\le \langle\psi,W_i^{-1}\psi\rangle
     \langle\Delta_i,W_i\Delta_i\rangle,\\
\langle\psi,W_i^{-1}\psi\rangle
&=\gamma^{-1}(1+c\|\Pi_i\psi\|^2).
\end{aligned}
```

Here $`R_i`$ commutes with $`W_i`$ and squares to identity. By definition of $`b_i`$, $`\|\Pi_i\psi\|\le2(\sqrt{p_i}+\|b_i\|)=o(1)`$ uniformly. Summing, taking square roots and including the two small terms proves the diagonal estimate, since centering cannot increase the norm.

Together these bounds imply

```math
\|B-(\mu/N)I\|_F^2
\le 4(J+D/\gamma)+o(N^{-1}).
```

The factor four matters. It comes from an overlap receiving a first-order change from **both** jump columns. The square-root readout below recovers this factor.

## The rank constraint determines the crossover

The single-hole tag matrix $`V`$ has rank at most $`r`$, and $`B\succeq V^\dagger V`$. Choose a rank-$`r`$ projector $`P`$ containing the range of $`V^\dagger V`$. A word with $`h\ge2`$ holes contributes at least as much to $`\nu`$ as to $`\mu`$, so $`\mathrm{Tr}(PB)\ge\mathrm{Tr}(V^\dagger V)\ge\mu-\nu`$.

Put $`\rho=r/N`$. Subtract the scalar part of the projection to exploit the known trace of $`B`$. Then

```math
\begin{aligned}
(1-\rho)\mu-\nu
&\le \mathrm{Tr}[(P-\rho I)(B-\mu I/N)]\\
&\le\sqrt{N\rho(1-\rho)}\,\|B-\mu I/N\|_F .
\end{aligned}
```

Take a subsequence realizing the lower limit of the scaled cost and a further subsequence on which $`\nu\to v`$. Write $`\beta=1-\alpha`$ and $`x_+=\max(x,0)`$. Squaring only the positive part gives the lower bound

```math
v+\frac{(\beta/4-v)_+^2}{4\alpha\beta}.
```

The first term charges multiple holes. The second charges any single-hole mass that cannot fit a nearly uniform Gram. The minimum over nonnegative $`v`$ occurs at

```math
v_\star=\beta(1/4-2\alpha)_+.
```

Substitution gives $`C(\alpha)`$. In particular a probe using at most one hole has $`v=0`$ and cannot reach the optimum for $`\alpha\lt1/8`$. The [matching construction](complementary-probe.md) realizes the minimum for every fixed interior fraction.
