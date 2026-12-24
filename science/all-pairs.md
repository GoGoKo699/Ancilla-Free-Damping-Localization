# A probe using all pairs of sites

The [split-array circuit](fourier-protocol.md) distinguishes jump locations perfectly. Its no-jump signals lose one mode because the two halves always have the same number of holes. Instead place equal weights on **all** pairs, including pairs within each half. This restores a no-jump direction. The Fourier phases now leave small jump overlaps, but their score cost is only third order. A protected register lets the protocol move some weight from pairs to tagged single holes.

Use the [parallel model](model.md) with $`N\ge2`$ and fixed $`0\lt\gamma\lt1`$. Write $`t=\sqrt{1-\gamma}`$, $`a=1-t`$ and $`L=t(1+t)/2`$. We will compare the attained score $`P(x,d)`$ with the [unrestricted optimum](exact-memory.md) $`P^\star`$. The [converse](memory-bounds.md) handles arbitrary probes and receivers.

## Preparation and branch readout

Use zero-based site labels and a reference of dimension $`r=d+1`$, where $`0\le d\le N`$. The unit vector $`u`$ denotes the vacuum tag. When $`d>0`$, use an orthonormal basis $`e_0,\ldots,e_{d-1}`$ of its orthogonal complement. Define the phase and the single-hole tags by

```math
\omega=e^{2\pi i/N},\qquad
f_j=\frac{1}{\sqrt d}\sum_{\ell=0}^{d-1}\omega^{\ell j}e_\ell.
```

Each tag has norm one. The matrix $`F`$ with these columns in the chosen basis satisfies $`FF^\dagger=(N/d)I_d`$ by row orthogonality. These tags form a tight frame. They need not distinguish the sites perfectly by themselves.

Fix $`\mu=1/4`$ and choose $`0\le x\le1`$. If $`d=0`$, take $`x=0`$ and omit the single-hole term. Using hole sets to label exposed basis vectors, prepare

```math
\begin{aligned}
|\psi\rangle={}&\sqrt{1-\mu(1+x)/2}\,|\varnothing\rangle u\\
&+\sqrt{x\mu/N}\sum_j|\{j\}\rangle f_j\\
&+\sqrt{(1-x)\mu/[N(N-1)]}
\sum_{j\lt k}\omega^{jk}|\{j,k\}\rangle u.
\end{aligned}
```

The total probabilities of one and two holes are $`x\mu`$ and $`(1-x)\mu/2`$. The mean hole count stays at $`\mu`$ and its second factorial moment is $`\nu=(1-x)\mu`$. Every site is a hole with probability $`\mu/N`$. Every distinct pair is jointly occupied with probability $`\nu/[N(N-1)]`$.

After interrogation measure **one bit**. It is the XOR of hole parity and the indicator of the tag being orthogonal to $`u`$. Compute this bit coherently before measuring it. Measuring its two inputs separately could decohere the signal. The no-jump operator $`tI+ah_i`$ preserves the bit at zero. A jump adds one hole and flips it to one. Here $`h_i`$ is the hole projector at site $`i`$. Even with no protected system the parity of the exposed register alone supplies the bit.

In each sector put the location signals into columns of a matrix $`W`$. With $`G_W=W^\dagger W`$, map the columns to those of $`\sqrt{G_W}`$ in an orthonormal site basis and measure the site. The equal Grams guarantee an isometry on their span, including for a singular Gram. This implements the [square-root measurement](../learning/ANCHOR_BRIDGE.md). Every trial gives an answer. The only branch information comes from the returned systems.

## The no-jump gain

The uniform one-site and two-site probabilities give precisely the [symmetric no-jump Gram](exact-memory.md#optimizing-the-no-jump-contribution), with no averaging over probes. Divide its uniform eigenvalue by $`N`$ to get $`U^2`$ and write the transverse eigenvalue as $`a^2R^2/(N-1)`$, where

```math
\begin{aligned}
U^2&=t^2+2ta\mu/N+a^2(\mu+\nu)/N^2,\\
R^2&=\mu-(\mu+\nu)/N,\qquad b=\sqrt{1-1/N}.
\end{aligned}
```

The positive square root has constant diagonal. The unconditional no-jump contribution is $`(U+abR)^2/N`$. Put $`g=1-\mu/N`$ and temporarily credit every jump as correct. The resulting score is

```math
\begin{aligned}
P_0(x)&=\gamma g+(U+abR)^2/N\\
&=\gamma+\frac{L}{N}
-\frac{\gamma(1/4+\nu)}{N^2}+O_\gamma(N^{-3}).
\end{aligned}
```

Indeed $`U=t+a\mu/N+O_\gamma(N^{-2})`$ and $`bR=1/2-(1/2+\nu)/N+O(N^{-2})`$. Substitution uses $`2a(t+a/2)=\gamma`$. The remainder is uniform in $`x`$ since $`0\le\nu\le1/4`$. Moving weight to single holes improves this score by reducing $`\nu`$. The cost will be the ambiguity between the jump states.

## How much the jump overlaps cost

Let $`z_i=|0\rangle\langle1|_i\psi`$ be a jump signal without its common factor $`\sqrt\gamma`$. The Gram $`G`$ of these columns has diagonal $`g`$. The off-diagonal terms come from singleton and pair amplitudes separately. With $`Q`$ the pair contribution and the frame term omitted at $`d=0`$,

```math
G=gI+E,\qquad E=\frac{x\mu}{N}(F^\mathsf{T}\overline F-I)+Q.
```

For sites $`i\ne j`$, a common two-hole output requires the original hole to have been at $`j`$ under hypothesis $`i`$ and at $`i`$ under hypothesis $`j`$. This gives the reversed tag overlap $`\langle f_j,f_i\rangle`$. A common three-hole output adds a third site $`k`$. Thus $`Q_{ii}=0`$ and for $`i\ne j`$,

```math
Q_{ij}=\frac{(1-x)\mu}{N(N-1)}
\sum_{k\notin\{i,j\}}\omega^{(i-j)k}.
```

The full Fourier sum vanishes. Deleting two terms leaves magnitude at most two for the sum, so $`\|Q\|_F=O(1/N)`$ in Frobenius norm. The squared Frobenius norm of the frame contribution is

```math
\|E-Q\|_F^2=(x\mu)^2(1/d-1/N)
```

for $`d>0`$, using the $`d`$ nonzero frame Gram eigenvalues $`N/d`$. The square-root receiver's unscaled sum of jump errors is

```math
\begin{aligned}
J&=\sum_{i\ne j}|(\sqrt G)_{ij}|^2\\
&\le\|\sqrt G-\sqrt g\,I\|_F^2\le\|E\|_F^2/g .
\end{aligned}
```

The last step follows eigenvalue by eigenvalue by rationalizing the difference of the square roots. The actual finite score is $`P(x,d)=P_0(x)-\gamma J/N`$. Optimality of the jump measurement is unnecessary for this construction.

## What different memory sizes achieve

**No protected memory.** Take $`x=d=0`$. Then $`J=O(N^{-2})`$ and

```math
P(0,0)=\gamma+L/N-\gamma/(2N^2)+O_\gamma(N^{-3}).
```

This halves the leading shortfall from $`P^\star`$ of the split-array circuit. In both cases the receiver measures parity. The all-pairs readout accepts a jump error of order $`N^{-3}`$ in average success to gain order $`N^{-2}`$ on no-jump trials.

**Close to full memory.** If $`N/2\le d\lt N`$, take $`x=1`$. Now $`Q=0`$ and $`J\le\mu^2(N-d)/(gdN)`$. Also $`P^\star-P_0(1)=O_\gamma(N^{-3})`$. Thus the total shortfall is $`O_\gamma((N-d)/N^3)`$, including when just one direction is missing. For $`d\lt N/2`$ the no-memory probe already gives that order. At $`d=N`$ use the [optimized tagged weights](exact-memory.md#attainment-with-a-protected-reference) to get exact success.

**A fixed fraction.** Suppose $`d/N\to\alpha\in(0,1]`$. The operator norm of $`E`$ is $`O_\alpha(N^{-1})`$ and the Frobenius norm is $`O_\alpha(N^{-1/2})`$. Expanding each eigenvalue of the square root gives

```math
\sqrt G=\sqrt g\,I+\frac{E}{2\sqrt g}+T,\qquad
\|T\|_F=O_\alpha(N^{-3/2}).
```

Indeed the quadratic remainder is bounded in Frobenius norm by a constant times $`\|E\|_{\mathrm{op}}\|E\|_F`$. The diagonal of $`E`$ is zero. The cross term with $`Q`$ in its squared norm costs at most order $`N^{-3/2}`$. Consequently

```math
J=\frac{(x\mu)^2}{4}(1/d-1/N)+O_\alpha(N^{-3/2}).
```

At fixed $`x`$ the normalized shortfall converges to

```math
\lim_{N\to\infty}\frac{N^2(P^\star-P(x,d))}{\gamma}
=\frac{1-x}{4}+\frac{x^2(1-\alpha)}{64\alpha}.
```

Choose $`x=\min\{1,8\alpha/(1-\alpha)\}`$ for $`\alpha\lt1`$ and $`x=1`$ at one. This minimizes the displayed expression and beats the no-memory limit of $`1/4`$ for every positive fraction. For example, $`d/N\to1/2`$ gives $`1/64`$, one sixteenth of the no-memory gap. This family attains the [optimal coefficient](fractional-memory.md) for $`1/8\le\alpha\lt1`$. Below one eighth, [complementary pair labels](complementary-probe.md) improve it by changing the jump overlaps while retaining uniform pair probabilities.

**Growing memory, even below linear size.** For $`1\le d\le N`$ take $`x=d/N`$. The bound on $`J`$ and the squared triangle inequality give

```math
J\le\frac{2\mu^2d}{gN^2}+O(N^{-2}).
```

The gain in $`P_0`$ over the all-pairs probe is $`\gamma\mu d/N^3+O_\gamma(N^{-3})`$. Since $`\mu-2\mu^2/g`$ stays positive, a diverging $`d`$ yields a gain of at least a positive constant times $`d/N^3`$, even over the [best unassisted score](memory-bounds.md#the-small-memory-bound), which differs from $`P(0,0)`$ by at most order $`N^{-3}`$. The bound is uniform and does not use the fixed-fraction expansion.

## Implementing the measurement

All amplitudes and Kraus matrices are known before the shot. The preparation has $`O(N^2)`$ occupied computational words, counting the binary tag components. From the vacuum, split off the prescribed amplitude into each other occupied word by a two-level unitary, leaving the residual norm on the vacuum. Release temporary scratch before interrogation. Only the $`r`$-level tag bypasses the devices. Binary synthesis can use $`q=\lceil\log_2 r\rceil`$ tag qubits before and after interrogation, with an isometry to and from those $`r`$ levels. If only whole qubits can be protected, budget dimension $`2^q`$ for that implementation.

After the XOR measurement the union of possible signal words in either branch has size $`O(N^3)`$. The jump sector uses one or three holes with vacuum tag, or two holes with one of $`d`$ basis tags. The no-jump sector uses the original support. To implement the indicated readout, choose $`N`$ output words, for example the single holes with tag zero. Pad the union to include these words. In that basis perform the following classical compilation for each possible branch.

1. Form its $`O(N^3)`$ by $`N`$ signal matrix. Compute its Gram and positive square root. Embed the square root in the designated output rows.
2. Reduce both matrices by two-level row rotations to the same triangular form. For each column, eliminate all components outside the previous pivot rows except one new nonnegative pivot. If the residual vanishes, skip that pivot. Equal Grams fix the coefficients on previous pivots and the remaining norm at every step.
3. Apply the first sequence of rotations followed by the inverse of the second. This sends each signal to its prescribed output column. Measure the exposed qubits and report the index of the lone hole. Define an arbitrary report on unused outcomes.

This takes $`O(N^4)`$ two-level rotations for readout and $`O(N^2)`$ for preparation. The dense classical Gram and row eliminations take $`O(N^5)`$ arithmetic operations with $`O(N^4)`$ matrix storage, plus the spectral square root of an $`N`$ by $`N`$ matrix. These are ideal arithmetic counts with externally specified rotations. They exclude bit precision and hardware routing.

Each pair of words differs in at most six exposed bits and $`O(\log N)`$ tag bits. A Gray path of conditional flips, a controlled two-state rotation and the reversed path realize the two-level operation. Computing and uncomputing each equality predicate takes $`O(N)`$ ideal all-to-all two-qubit gates with $`O(N)`$ clean temporary bits, by a chain of Toffoli gates and their inverses. Thus $`O(N^5\log N)`$ gates and $`O(N)`$ extra qubits outside interrogation suffice in total, including the parity and tag test. This conservative implementation trades a larger gate budget for the sharper memory guarantee. See the [finite checks](../verification/README.md) for direct branch simulations.
