# Filling the missing Fourier directions

[Optimal coefficient and converse](fractional-memory.md) · [Channel model](model.md) · [Finite checks](../verification/README.md)

A useful pair of holes must do two things. Its **site probabilities** should be uniform so that all locations are equally visible when no jump occurs. Its **amplitudes** should avoid the directions already occupied by single-hole tags so that distinct jumps are easier to tell apart. Complementary sign sequences let us satisfy both conditions up to the small cost of excluding a double hole at the same site.

## Assign the protected labels

Fix $`r/N\to\alpha\in(0,1)`$. Set

```math
\mu=1/4,\qquad \nu=(1-\alpha)(1/4-2\alpha)_+,
\qquad M=\mu-\nu.
```

Give the zero-, one- and two-hole sectors probabilities $`1-M-\nu/2`$, $`M`$ and $`\nu/2`$. These have mean hole count $`\mu`$ and second factorial moment $`\nu`$. No other sector is used.

Reserve $`m=2\lceil\log_2(N+1)\rceil`$ labels for even hole counts when $`\nu>0`$ and just one when $`\nu=0`$. Set $`d=r-m`$ and $`q=N-d`$. For all sufficiently large arrays, $`1\le d\lt N`$, $`d/N\to\alpha`$, and $`q/N\to1-\alpha`$. Assign the vacuum any one even label. Use the other group of $`d`$ labels for single holes.

Number sites and frequencies from zero. Let $`U_{j\ell}=e^{2\pi i j\ell/N}/\sqrt N`$. Write $`U_S`$ for the columns indexed by $`S=\{0,\ldots,d-1\}`$ and use as single-hole tags the columns of

```math
V=\sqrt{M/d}\,U_S^{\mathsf T},\qquad
V^\dagger V=(M/d)P,\quad P=\overline{U_S}U_S^{\mathsf T}.
```

Each site gets single-hole weight $`M/N`$. If $`\nu=0`$ skip directly to the readout, using zero pair contributions.

## Put a pair on every distinct pair of sites

Split the remaining $`q`$ consecutive frequencies into blocks with the power-of-two lengths in the binary expansion of $`q`$. For each block of length $`b`$, start with polynomials $`f=g=1`$. At a step with coefficient length $`u`$, replace both simultaneously by

```math
(f+z^u g,\ f-z^u g).
```

Stop at length $`b`$. These are the [Shapiro–Rudin complementary sequences](../references/RELATED_WORK.md#complementary-sequences). Each coefficient is a sign. On the unit circle the sum of squared moduli doubles at every step, so $`|f|^2+|g|^2=2b`$. For a length-two block this is simply $`|1+z|^2+|1-z|^2=4`$.

Use two different even labels per block. For each of the two coefficient lists $`s`$ on block $`H`$ form the symmetric matrix

```math
A_s=\sqrt{\frac{\nu}{2q}}\,
 U_H\,\mathrm{diag}(s)\,U_H^{\mathsf T}.
```

In sums over labels, identical lists on distinct labels still count separately. The binary partition uses at most $`m`$ labels. Before any diagonal is removed we have two exact identities,

```math
\sum_s A_s^\dagger A_s=\frac{\nu}{q}(I-P),
\qquad
\sum_s |(A_s)_{ij}|^2=\frac{\nu}{N^2}.
```

For the first identity multiply using orthonormal Fourier columns. For the second, the entry evaluates a polynomial at $`z=e^{2\pi i(i+j)/N}`$ times the starting-frequency phase and $`\sqrt{\nu/(2q)}/N`$. Sum the two squared magnitudes on each block, then sum the block lengths.

Zero the diagonals and rescale each remaining entry by $`\sqrt{N/(N-1)}`$ to obtain $`C_s`$. For $`i\lt j`$ place amplitude $`(C_s)_{ij}`$ on the two-hole word $`\{i,j\}`$ with label $`s`$. Use the word once. Its probability summed over tags is $`\nu/[N(N-1)]`$, so the total pair weight is $`\nu/2`$. The overall probability of a hole at each site is exactly $`\mu/N`$.

## Readout and error

Measure the XOR of hole parity and membership in the single-hole tag group. A jump flips the first bit and leaves the second alone. Measuring only the XOR preserves the superposition within a branch. Apply the [square-root measurement](all-pairs.md#preparation-and-branch-readout) to its location signals and report one site, including on a jump. The environment is inaccessible.

In the no-jump branch the Gram depends only on the one- and two-site probabilities. Consequently the [uniform score expansion](all-pairs.md#the-no-jump-gain), temporarily crediting every jump as correct, gives

```math
P^\star-P_0=\frac{\gamma\nu}{N^2}+O_\gamma(N^{-3}).
```

The removal Gram from [the converse](fractional-memory.md) is

```math
B=(M/d)P+\sum_s C_s^\dagger C_s.
```

Indeed removing one hole from a singleton leaves the vacuum, whereas removing one from a pair leaves the other hole. To bound the diagonal correction, stack the matrices $`A_s`$ vertically into $`A`$ and their diagonals into $`H_0`$. The two identities above give

```math
\|A\|_{\mathrm{op}}=\sqrt{\nu/q},\quad
\|H_0\|_F=\sqrt{\nu/N},\quad
\|H_0\|_{\mathrm{op}}=\sqrt\nu/N .
```

The cross term $`A^\dagger H_0`$ has Frobenius norm at most $`\sqrt{\nu/q}\sqrt{\nu/N}=O(N^{-1})`$. The squared diagonal term and the correction from rescaling the Gram by $`N/(N-1)`$ are each $`O(N^{-3/2})`$. Thus $`B`$ differs in Frobenius norm by $`O(N^{-1})`$ from $`B_0=(M/d)P+(\nu/q)(I-P)`$. Both have diagonal $`\mu/N`$.

The unscaled jump Gram is $`(1-\mu/N)I+E`$, where $`E=(B-\mu I/N)^{\mathsf T}`$. Write $`a_N=d/N`$. The two eigenvalues of $`B_0`$ on the complementary subspaces give

```math
\begin{aligned}
\|E\|_F^2
&=M^2/d+\nu^2/q-\mu^2/N+O(N^{-3/2})\\
&=\frac{(M-a_N\mu)^2}{N a_N(1-a_N)}+O(N^{-3/2}).
\end{aligned}
```

Here $`\|B_0-\mu I/N\|_F=O(N^{-1/2})`$, which bounds the cross term from the correction. Also $`\|E\|_{\mathrm{op}}=O(N^{-1})`$. Expand the positive square root around $`gI`$ with $`g=1-\mu/N`$. After the linear term $`E/(2\sqrt g)`$, the Frobenius remainder is $`O(\|E\|_{\mathrm{op}}\|E\|_F)=O(N^{-3/2})`$. The sum of squared off-diagonal entries of this square root is the unscaled jump error $`J`$. Since $`E`$ has zero diagonal, $`J=\|E\|_F^2/4+O(N^{-2})`$.

Subtract $`\gamma J/N`$ from $`P_0`$. The scaled gap tends to

```math
\nu+\frac{(M-\alpha\mu)^2}{4\alpha(1-\alpha)}
=C(\alpha).
```

This matches the converse with one physical receiver. It makes no assumption about the optimality of the jump measurement at finite size.

## Resources

All $`d+m=r`$ labels are charged during interrogation. Only $`O(\log N)`$ **levels** in the even group suffice, including the one shared with the vacuum. A binary register of $`\lceil\log_2 r\rceil`$ qubits can encode the labels if whole qubits are available.

There are $`O(N^2\log N)`$ occupied input words and $`O(N^3\log N)`$ possible output words. The [row-rotation synthesis](all-pairs.md#implementing-the-measurement) therefore uses at most $`O(N^4\log N)`$ two-level rotations for readout, or $`O(N^5\log^2 N)`$ ideal all-to-all two-qubit gates with $`O(N)`$ temporary qubits outside interrogation. Each rotation connects words with at most three holes apiece and logarithmic tag length. Classical reduction of the signal matrices costs $`O(N^5\log N)`$ arithmetic operations and $`O(N^4\log N)`$ entries of storage, plus the order-$`N`$ spectral square root. Precision and local routing are separate costs.
