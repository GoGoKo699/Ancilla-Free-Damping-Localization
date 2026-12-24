# The price of missing reference dimensions

The [exact optimizer](exact-memory.md) stores a distinct tag for the all-excited array and one for each single hole. What happens when fewer tags are available? An exact equality argument alone cannot tell whether losing a dimension costs a tiny error or a large one. Here a sum of nonnegative errors controls how closely a probe can imitate those orthogonal tags.

## Memory theorem

In the [one-round model](model.md), let $`P_r`$ be the largest correct-site probability with protected dimension at most $`r`$. The reference can be entangled with the array. All sites are equally likely, and each trial must give a site. Fix the known strength $`0\lt\gamma\lt1`$ and basis. Put

```math
t=\sqrt{1-\gamma},\quad a=1-t,\quad
c=\frac{a}{2t},\quad L=\frac{t(1+t)}2.
```

The [unrestricted optimum](exact-memory.md) can also be written as

```math
P^\star=\gamma+\frac L N-\frac{\gamma}{4N(N+c)}.
```

As $`N`$ grows, the following bounds hold **uniformly for integers** $`1\le r\le N`$. All implicit constants may depend on $`\gamma`$.

```math
\begin{aligned}
P_r&=\gamma+\frac L N-\frac{\gamma}{2N^2}
       +O_\gamma\!\left(\frac r{N^3}\right),\\
P^\star-P_r&=\Theta_\gamma\!\left(\frac{N+1-r}{N^3}\right).
\end{aligned}
```

For $`r\to\infty`$ in this range one also has

```math
P_r-P_1=\Theta_\gamma(r/N^3).
```

These statements resolve three different accuracy questions.

- **Without memory**, the leading gap is $`\gamma/(4N^2)`$. The same coefficient persists for all $`r=o(N)`$. A diverging but sublinear dimension improves the score at a smaller scale.
- **A fixed positive fraction of the gap** can be recovered with any positive limiting fraction of the tag space. This follows from the [Fourier frame construction](all-pairs.md#what-different-memory-sizes-achieve). Conversely, such an improvement requires $`r=\Omega(N)`$ by the first bound.
- **Matching the assisted second-order coefficient** is equivalent to missing only $`o(N)`$ dimensions. With just one dimension missing, the cost is still of order $`N^{-3}`$. Exact success needs all $`N+1`$ dimensions for $`N\ge3`$.

The [sharp fractional law](fractional-memory.md) determines the optimal coefficient at intermediate fractions. The general restricted optimum at finite array size remains open. The theorem concerns protected dimension during interrogation. Temporary workspace for readout is free in this model.

## A loss identity for one receiver

For fixed measurement, success is linear in the input state. A pure state therefore suffices for the upper bound, even if the protocol randomizes and keeps a classical label. Represent any reporting POVM by orthogonal projections $`\Pi_i`$ summing to identity on a larger space. For example, extend the isometry with blocks $`\sqrt{M_i}`$ to a unitary with fresh workspace and pull back its outcome projections. Include the fixed workspace state in $`\psi`$, with the channel acting trivially on it. The protected vectors in the rank argument below still have dimension at most $`r`$. No extra system is carried through the interrogation by this representation.

Let $`h_i`$ project onto a hole at site $`i`$ and set

```math
\begin{aligned}
H&=\sum_i h_i,\qquad p_i=\langle\psi,h_i\psi\rangle,\\
\mu&=\langle H\rangle,\qquad \nu=\langle H(H-1)\rangle,\\
z_i&=|0\rangle\langle1|_i\psi,\qquad
J=\sum_i\|(I-\Pi_i)z_i\|^2.
\end{aligned}
```

Here $`J`$ measures the total jump error before multiplication by $`\gamma/N`$. To measure error on the no-jump signals, define

```math
\begin{aligned}
b_i&=h_i\psi-\tfrac12\Pi_i\psi,\\
e&=\sum_i b_i=(H-\tfrac12 I)\psi,\\
W_i&=2ta\Pi_i+\gamma(I-\Pi_i),\\
\Delta_i&=b_i-\frac{(I+c\Pi_i)e}{N+c},\\
D&=\sum_i\langle\Delta_i,W_i\Delta_i\rangle.
\end{aligned}
```

**Identity.** For the actual score $`P`$ of this state and this one receiver,

```math
N(P^\star-P)=\frac{\gamma\nu}{N+c}+D+\gamma J.
```

To verify it, write the jump contribution to $`NP`$ as $`\gamma(N-\mu-J)`$. Expand the no-jump terms $`\|\Pi_i(t\psi+ah_i\psi)\|^2`$ and use $`\gamma-a^2=2ta`$. Completing the square yields

```math
NP=N\gamma+L-\sum_i\langle b_i,W_i b_i\rangle-\gamma J.
```

Now $`W_i(I+c\Pi_i)=\gamma I`$ and $`\sum_i\Delta_i=0`$. In the quadratic sum the cross term vanishes, leaving

```math
\sum_i\langle b_i,W_i b_i\rangle=D+\frac{\gamma\|e\|^2}{N+c}.
```

Since $`\|e\|^2=\nu+1/4`$, this proves the identity. A small gap therefore constrains multiple-hole weight, no-jump readout and jump readout **simultaneously**. No symmetry assumption on the input or separate branch access is needed.

## Occupations of arbitrary subsets

The [all-pairs benchmark](all-pairs.md) lets us restrict the search for an optimizer to scores within $`O_\gamma(N^{-2})`$ of $`P^\star`$. The identity then gives

```math
\nu=O(1),\quad D+J=O(1/N),\quad \|e\|=O(1).
```

We suppress the dependence on $`\gamma`$ in this proof. Because $`W_i\succeq 2ta I`$, the sums of squared norms of the $`\Delta_i`$ and of the $`b_i`$ are respectively $`O(D)`$ and $`O(1/N)`$. Expanding $`\mu=\sum_i\|b_i+\Pi_i\psi/2\|^2`$ gives

```math
\begin{aligned}
\mu={}&\tfrac14+\frac{1+c}{N+c}\,\mathrm{Re}\langle\psi,e\rangle\\
&+\sum_i\mathrm{Re}\langle\Pi_i\psi,\Delta_i\rangle+\sum_i\|b_i\|^2\\
={}&\tfrac14+O(1/N+\sqrt D).
\end{aligned}
```

The last estimate uses Cauchy–Schwarz and $`\sum_i\|\Pi_i\psi\|^2=1`$. For a subset $`S`$ of $`k`$ sites write $`p(S)=\sum_{i\in S}p_i`$ and $`\Pi_S=\sum_{i\in S}\Pi_i`$. Each $`p_i`$ equals both $`\|h_i\psi\|^2`$ and $`\langle\psi,h_i\psi\rangle`$. Twice the first expression minus the second cancels the leading squared output amplitude. Substituting the definition of $`b_i`$ gives exactly

```math
\begin{aligned}
p(S)={}&\frac{k(1/2-\mu)}{N+c}
+\frac{2+c}{N+c}\,\mathrm{Re}\langle\Pi_S\psi,e\rangle\\
&+2\sum_{i\in S}\|b_i\|^2\\
&+\sum_{i\in S}\mathrm{Re}\langle(2\Pi_i-I)\psi,\Delta_i\rangle .
\end{aligned}
```

Each reflection preserves norm, so the last sum is $`O(\sqrt{kD})`$. The bound on $`\mu`$ now gives, uniformly in the choice of $`S`$,

```math
p(S)=\frac{k}{4N}+O(1/N+\sqrt{kD}).
```

We need a sharper **lower** estimate when $`D=o(k/N^2)`$, even for $`k=1`$. In that case $`p(S)=O(k/N)`$ and

```math
\|\Pi_S\psi\|\le 2\sqrt{p(S)}+
2\left(\sum_{i\in S}\|b_i\|^2\right)^{1/2}.
```

Thus the term containing $`\Pi_S`$ in the exact formula is $`O(\sqrt{k/N}/N)=o(k/N)`$. Discarding the nonnegative squared norms and using $`\mu\to1/4`$ proves

```math
D=o(k/N^2)\quad\Longrightarrow\quad
p(S)\ge\frac{k}{4N}-o(k/N).
```

## The jump Gram and available rank

Expand $`\psi`$ in the hole-set basis. Write $`v_0`$ for its vacuum tag and $`v_i`$ for its single-hole tag at site $`i`$, using sites numbered one through $`N`$. These are unnormalized vectors in a space of dimension at most $`r`$. Put $`V=[v_1,\ldots,v_N]`$ and $`M=\mathrm{Tr}(V^\dagger V)`$. This one-hole probability satisfies $`M\ge\mu-\nu`$ because every hole count $`m\ge2`$ obeys $`m\le m(m-1)`$.

Let $`B`$ be the Gram of the vectors $`|1\rangle\langle0|_i\psi`$ obtained by removing a hole. Their vacuum components are $`v_i`$. With $`Z`$ the matrix of hole-insertion columns $`z_i`$,

```math
\begin{aligned}
B&\succeq V^\dagger V,\qquad B_{ii}=p_i,\\
Z^\dagger Z&=I-2\,\mathrm{diag}(p)+B^\mathsf{T}.
\end{aligned}
```

The off-diagonal overlaps reverse order because operators on distinct sites commute. The diagonal of the jump Gram is $`1-p_i`$. Let $`Y`$ have columns $`\Pi_i z_i`$. They are orthogonal with norms at most one. Hence $`\|Z-Y\|_F=\sqrt J`$, $`\|Z\|_{\mathrm{op}}\le1+\sqrt J`$ and

```math
\|Z^\dagger Z-Y^\dagger Y\|_F\le2\sqrt J+J.
```

This follows by expanding about $`Y`$. In particular $`B-\mathrm{diag}(p)`$ is traceless with Frobenius norm $`O(\sqrt J)`$.

For any $`0\preceq A\preceq B`$ of rank at most $`s\le N`$, choose a rank-$`s`$ projection containing its range. The trace of $`A`$ is at most the trace of $`B`$ against this projection. The diagonal part contributes at most the sum of the largest $`s`$ occupations, since the diagonal projection weights lie in $`[0,1]`$ and sum to $`s`$. The remaining part contributes at most $`O(\sqrt{sJ})`$ by Frobenius Cauchy–Schwarz. Tracelessness lets us instead use the complementary projection, giving $`O(\sqrt{(N-s)J})`$ when that is smaller.

## The small-memory bound

Take $`A=V^\dagger V`$ and $`s=r`$. The subset estimate for the largest $`r`$ occupations implies

```math
\mu-\nu\le M\le
\frac r{4N}+O(1/N+\sqrt{rD}+\sqrt{rJ}).
```

Since $`\mu=1/4+O(1/N+\sqrt D)`$, this bounds $`\nu`$ from below by $`1/4-O(r/N+\sqrt{rD}+\sqrt{rJ})`$. In the loss identity, the possible error $`C\sqrt{rD}/N`$ is at most $`D+C^2r/(4N^2)`$. Absorb the analogous jump term into $`\gamma J+O(r/N^2)`$. We obtain

```math
N(P^\star-P)\ge\frac{\gamma}{4(N+c)}-O(r/N^2).
```

Together with the [all-pairs receiver](all-pairs.md#what-different-memory-sizes-achieve), this proves the first bound. It also gives $`P_r-P_1=O(r/N^3)`$. For $`r\to\infty`$ the matching lower bound comes from that receiver with single-hole weight parameter $`x=(r-1)/N`$.

## Why the vacuum still costs a dimension

The previous calculation used all $`r`$ dimensions for single holes. To detect the cost of even one missing tag, we must also constrain their overlap with the vacuum. Put

```math
A=V^\dagger\left(I-\frac{|v_0\rangle\langle v_0|}{\|v_0\|^2}\right)V.
```

Here $`\|v_0\|^2\ge1-\mu`$ stays bounded below, $`0\preceq A\preceq B`$, and $`A`$ has rank at most $`r-1`$. We show that the trace lost in removing the vacuum direction is small.

Because $`h_i z_i=z_i`$, the definition of $`b_i`$ gives

```math
2\langle b_i,z_i\rangle=
\langle\psi,z_i\rangle+\langle\psi,(I-\Pi_i)z_i\rangle .
```

The second terms on the right have summed squares at most $`J`$. On the left, write $`b_i=\Delta_i+(I+c\Pi_i)e/(N+c)`$. The $`\Delta_i`$ overlaps have summed squares $`O(D)`$. For the common $`e`$ term use $`\|Z^\dagger e\|^2=O(1)`$. For the $`\Pi_i e`$ terms use $`\sum_i\|\Pi_i e\|^2=\|e\|^2=O(1)`$. Thus

```math
\sum_i|\langle\psi,z_i\rangle|^2=O(D+J+N^{-2}).
```

The one-hole part of $`\langle\psi,z_i\rangle`$ is $`\langle v_i,v_0\rangle`$. The rest has magnitude at most $`\|\Pi_{\ge2} h_i\psi\|`$, where $`\Pi_{\ge2}`$ projects onto two or more holes. The sum of these squared bounds is at most $`\nu`$. We conclude

```math
M-\mathrm{Tr}(A)
=\frac{\|V^\dagger v_0\|^2}{\|v_0\|^2}
=O(\nu+D+J+N^{-2}).
```

Let $`k=N+1-r`$ and take $`S`$ to contain the $`k`$ smallest occupations. The complementary rank estimate with $`s=r-1`$ gives $`\mathrm{Tr}(A)\le\mu-p(S)+O(\sqrt{kJ})`$. Using $`M\ge\mu-\nu`$ now yields

```math
p(S)\le O(\nu+D+J+N^{-2}+\sqrt{kJ}).
```

If the uniform lower bound on the gap failed, some sequence of array sizes and dimensions would have $`P^\star-P_r=o(k/N^3)`$. Along that sequence the loss identity forces $`\nu=o(k/N)`$ and $`D+J=o(k/N^2)`$. Hence $`p(S)=o(k/N)`$, contradicting the [subset lower estimate](#occupations-of-arbitrary-subsets). This proves the lower bound even when $`k=1`$. The matching upper bound comes from [compressed tags for large memory and the all-pairs probe for small memory](all-pairs.md#what-different-memory-sizes-achieve).

The vacuum cost is a consequence of using the same measurement to handle the two channel branches. Looking only at the distinguishability of jump locations would miss this last constraint. The [verification guide](../verification/README.md) describes finite checks of the decomposition and the rank argument.
