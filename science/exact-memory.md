# Exact success and the minimum protected register

A parallel interrogator sends one qubit through each of $`N`$ slots. An index $`i`$ chosen uniformly from $`\{1,\ldots,N\}`$ locates a known amplitude-damping channel of strength $`0\lt\gamma\lt1`$. Every other slot acts as the identity. The interrogator may prepare an arbitrary state of the probes and a protected reference $`A`$, then measure them jointly and report one location on every trial. The environment is inaccessible. The reference dimension is measured during the channel use. Fresh readout workspace and retained classical random labels are allowed.

Write $`t=\sqrt{1-\gamma}`$ and $`a=1-t`$. The unrestricted optimal correct-location probability is

```math
P^\star(N,\gamma)=\gamma+\frac{t^2(1+t)}{a+2Nt}.
```

For $`N\ge 3`$, exactly achieving this probability requires a protected reference of dimension at least $`N+1`$. An $`(N+1)`$-dimensional reference attains it. Thus the exact implementation requires $`\lceil\log_2(N+1)\rceil`$ protected qubits if the reference is encoded into qubits. The small arrays $`N=1`$ and $`N=2`$ require protected dimension $`1`$ and $`2`$ respectively.

The [quantitative memory bound](memory-bounds.md) addresses near-optimality. It gives a uniform estimate of the success lost in terms of the number of missing dimensions, including the cost of losing just one tag.

## The two channel branches

Call a probe in state $`|0\rangle`$ a hole, so the hole vacuum is $`|1\rangle^{\otimes N}`$. Put $`h_i=|0\rangle\langle0|_i`$ and $`H=\sum_i h_i`$. For an input $`|\psi\rangle`$, the unnormalized no-jump and jump vectors for location $`i`$ are

```math
|\phi_i\rangle=(tI+a h_i)|\psi\rangle,\qquad
|\chi_i\rangle=\sqrt{\gamma}\,|0\rangle\langle1|_i|\psi\rangle.
```

The receiver sees $`|\phi_i\rangle\langle\phi_i|+|\chi_i\rangle\langle\chi_i|`$. For any reporting POVM $`(M_i)`$, its success is the sum of the no-jump and jump contributions computed with this same POVM. A mixed input can be decomposed into pure states while holding the POVM fixed. Both contributions are linear in the input, so pure inputs suffice for an upper bound. The same argument applies after conditioning on any retained classical label.

Write $`\mu=\langle H\rangle`$ and $`\nu=\langle H(H-1)\rangle`$. The jump contribution is at most the average jump probability $`\gamma(1-\mu/N)`$, with equality only when every nonzero $`|\chi_i\rangle`$ is reported as location $`i`$ with certainty.

## Optimizing the no-jump contribution

For the unrestricted upper bound, coherently average the pure input over all probe permutations and retain the permutation in an orthogonal reference register. Explicitly, replace $`|\psi\rangle`$ by $`(N!)^{-1/2}\sum_\pi |\pi\rangle U_\pi|\psi\rangle`$ with $`U_\pi`$ acting on the exposed probes. A decoder that reads the label and relabels the prior decoder preserves the original average score, since the location prior is uniform. This is an upper-bound device. Any conclusion about the original reference dimension must follow from the equality conditions for that labeled decoder.

The averaged no-jump Gram matrix $`G_s`$ has diagonal $`t^2+(2ta+a^2)\mu/N`$ and off-diagonal $`t^2+2ta\mu/N+a^2\nu/[N(N-1)]`$. Its eigenvalues on the all-ones direction and its orthogonal complement are

```math
\lambda_0=Nt^2+2ta\mu+\frac{a^2(\mu+\nu)}{N},\qquad
\lambda_\perp=a^2\left(\frac{\mu}{N}-\frac{\nu}{N(N-1)}\right).
```

The no-jump score is bounded by

```math
\frac{\big(\sqrt{\lambda_0}+(N-1)\sqrt{\lambda_\perp}\big)^2}{N^2}.
```

To see this, write $`S=\sqrt{G_s}`$ and use its columns $`Se_i`$ as coordinates for the no-jump vectors. The diagonal of $`S`$ is the constant $`c=\mathrm{Tr}(S)/N`$. Projecting the coordinate effects $`|e_i\rangle\langle e_i|`$ onto the support of $`S`$ gives the square-root POVM and attains score $`c^2`$. For an upper bound, the operator $`cS`$ dominates every $`S|e_i\rangle\langle e_i|S`$, since $`S^{1/2}|e_i\rangle`$ has squared norm $`c`$. Summing the resulting inequalities over the POVM and dividing by $`N`$ gives the same score. If $`S`$ is invertible, each slack $`cS-S|e_i\rangle\langle e_i|S`$ has kernel exactly $`\mathbb C e_i`$. Equality forces the compressed measurement to be the unique coordinate projective measurement. These arguments also apply when the original no-jump vectors are embedded in a larger Hilbert space, by first compressing the POVM to their span.

At fixed $`\mu`$, increasing $`\nu`$ strictly decreases the sum of the eigenvalue square roots wherever $`\lambda_\perp>0`$, because $`\lambda_0>\lambda_\perp`$. Continuity gives the same strict comparison with $`\nu=0`$ at a singular endpoint whenever $`\nu>0`$. We can therefore relax to $`\nu=0`$ for all $`\mu`$. Set $`x=\sqrt{\lambda_0}`$, $`y=\sqrt{\lambda_\perp}`$ in this relaxation and let $`\kappa=1+2Nt/a`$. Then $`x^2=Nt^2+\kappa y^2`$ and

```math
P\le \gamma-\frac{\gamma}{a^2}y^2+\frac{(x+(N-1)y)^2}{N^2}
\le \gamma+\frac{t^2}{N}\left(1+\frac{N-1}{\kappa}\right).
```

The second inequality uses $`2xy\le x^2/\kappa+\kappa y^2`$. The $`y^2`$ coefficient cancels after substituting $`x^2=Nt^2+\kappa y^2`$. The upper bound is $`P^\star(N,\gamma)`$. Its equality conditions for $`N\ge2`$ require $`\nu=0`$ and $`x=\kappa y`$, hence

```math
\mu=\mu_\star=\frac{t}{4t+2a/N}.
```

## Attainment with a protected reference

Let $`|\varnothing\rangle`$ denote the hole vacuum and $`|\{i\}\rangle`$ the corresponding one-hole string. Prepare

```math
|\psi_\star\rangle
=\sqrt{1-\mu_\star}\,|\varnothing\rangle|0\rangle_A
+\sqrt{\frac{\mu_\star}{N}}\sum_{i=1}^N|\{i\}\rangle|i\rangle_A
```

using $`N+1`$ orthogonal reference states. The no-jump Gram is $`G_s`$ at the optimizer. The jump vectors are mutually orthogonal and orthogonal to every no-jump vector. For two different locations, the only shared sensor string in their jump vectors is the two-hole string at those locations, where their reference tags differ. A jump from the vacuum component carries a one-hole sensor string with tag zero, whereas the no-jump vector ties that same string to its location tag. Every other jump component contains two holes. A joint measurement can consequently use the optimal square-root measurement on the no-jump span and assign the orthogonal jump states to their exact locations. This attains both branch bounds in one POVM.

### A compact implementation

For $`N\ge3`$, encode the $`N+1`$ tags as binary labels in $`k=\lceil\log_2(N+1)\rceil`$ reference qubits. Prepare amplitudes $`\sqrt{1-\mu_\star}`$ on label zero and $`\sqrt{\mu_\star/N}`$ on each nonzero label through $`N`$. Start the probes excited. For every $`i`$, flip probe $`i`$ conditioned on reference label $`i`$. This prepares the tagged probe. Apply the same flips again after interrogation. Every no-jump output now has all probes excited. Every jump output has one hole at the faulty site. Measuring the probe register distinguishes these possibilities while preserving the conditioned reference state.

In the no-jump case, let $`|u\rangle=N^{-1/2}\sum_{i=1}^{N}|i\rangle_A`$. The reference signal for site $`i`$ has common component $`t\sqrt{1-\mu_\star}|0\rangle_A+\sqrt{\mu_\star}(t+a/N)|u\rangle`$ and deviation $`a\sqrt{\mu_\star/N}(|i\rangle_A-|u\rangle/\sqrt N)`$. Rotate the normalized common component to $`|u\rangle`$ in the span of $`|0\rangle_A,|u\rangle`$, and fix the orthogonal complement. The resulting amplitudes in the nonzero labels are exactly column $`i`$ of $`\sqrt{G_s}`$. Measure the reference label to realize the optimum for the no-jump branch.

With ideal controlled rotations, the compact reference state can be prepared by a binary tree of at most $`2^k-1`$ prefix-controlled rotations. The final common-component rotation can be synthesized by taking $`|u\rangle`$ to one nonzero label with at most $`N-1`$ two-level Givens rotations among nonzero labels, rotating that label with $`|0\rangle_A`$, then reversing the Givens sequence. A two-level operation on label words uses a Gray path of at most $`k`$ controlled bit flips and one controlled rotation, reversing the flips afterward. Each control predicate on $`O(k)`$ bits can be computed and uncomputed with $`O(k)`$ ideal reversible gates and temporary scratch. Together with the probe flips, this gives a conservative $`O(N k^2)`$ all-to-all two-qubit gate budget. The scratch can be released before interrogation and supplied fresh afterward, so only the compact reference is protected during the round.

## Why any exact optimizer needs these dimensions

Fix a pure optimal input. Equality in the coherent average implies $`\mu=\mu_\star`$ and $`\nu=0`$, so its expansion has the form

```math
|\psi\rangle=|\varnothing\rangle v_0+\sum_{i=1}^N|\{i\}\rangle v_i.
```

The $`v_i`$ are unnormalized vectors of the original protected reference. We first show that the $`v_i`$ for $`i=1,\ldots,N`$ have equal norms, without assuming any permutation symmetry of the original input.

Let $`W_\pi`$ have as columns the no-jump vectors for the permuted input with label $`\pi`$, and let $`W_s`$ be the coherent average with that register. Then $`W_s^\dagger W_s=G_s`$ and $`U_s=W_sG_s^{-1/2}`$ is an isometry onto its no-jump span. Applying the original POVM conditional on $`\pi`$ attains the same branch score as before averaging. The jump score and the no-jump score must separately saturate their upper bounds, because their sum reaches $`P^\star`$. By uniqueness on the averaged no-jump span, the $`i`$th compressed effect equals $`|e_i\rangle\langle e_i|`$. Each label contributes a positive operator to this rank-one effect and therefore each such contribution is supported on the same coordinate. Summing the contributions for one label over all outcome indices, and using POVM completeness on that label, shows that

```math
G_s^{-1/2}G_\pi G_s^{-1/2}\quad\text{is diagonal for every }\pi,
\qquad G_\pi=W_\pi^\dagger W_\pi.
```

In particular use the unpermuted input. Let $`w=\mu_\star/N`$ and $`z_i=\|v_i\|^2-w`$, so $`\sum_i z_i=0`$. With $`\mathbf 1`$ the all-ones vector and $`J=\mathbf1\mathbf1^\dagger`$, the difference from the symmetric Gram is

```math
G_{\mathrm{id}}-G_s=ta(z\mathbf1^\dagger+\mathbf1z^\dagger)
+a^2\mathrm{diag}(z).
```

Write $`G_s^{-1/2}=bI+c_0J`$, with $`b=1/\sqrt{\lambda_\perp}`$ and $`d=1/\sqrt{\lambda_0}`$. The equality $`\sqrt{\lambda_0}=\kappa\sqrt{\lambda_\perp}`$ gives $`c_0=(d-b)/N=-2td/a`$. For $`i\ne j`$, the entry of $`G_s^{-1/2}(G_{\mathrm{id}}-G_s)G_s^{-1/2}`$ is $`(tabd+a^2bc_0)(z_i+z_j)=-tabd(z_i+z_j)`$. Diagonality and $`tabd>0`$ imply $`z_i+z_j=0`$ for each pair. When $`N\ge3`$, all $`z_i`$ vanish. Thus the original no-jump Gram itself equals $`G_s`$.

Every jump is perfectly localized at equality. Distinct jump vectors are orthogonal, and their inner product at sites $`i\ne j`$ comes only from the common two-hole string. Up to exchanging the order of the inner product, it is $`\gamma\langle v_i,v_j\rangle`$. It follows that the $`v_i`$ for $`i\ge 1`$ are mutually orthogonal.

It remains to separate the vacuum reference vector from those one-hole vectors. The original no-jump readout has a unique orthonormal measurement vector for each location on the no-jump span. The actual POVM effect fixes that vector and annihilates the other no-jump measurement vectors, because it lies between zero and the identity. Since that same effect fixes the jump state at its own location, the projection of $`|\chi_i\rangle`$ onto the no-jump span lies in the $`i`$th measurement direction. Its vector of overlaps with $`|\phi_1\rangle,\ldots,|\phi_N\rangle`$ must therefore be proportional to column $`i`$ of $`\sqrt{G_s}`$. At the optimizer the column direction is $`a e_i+2t\mathbf1`$. Directly expanding the jump vector gives the same overlap vector as

```math
\big(\langle\phi_j|\chi_i\rangle\big)_{j=1}^N
=\sqrt{\gamma}\,\langle v_i,v_0\rangle(a e_i+t\mathbf1).
```

The two directions are distinct since $`a,t>0`$ and $`N\ge2`$. This forces $`\langle v_i,v_0\rangle=0`$. All $`N+1`$ mutually orthogonal vectors are nonzero, with squared norms $`\mu_\star/N`$ on the one-hole sector and $`1-\mu_\star`$ on the vacuum. This proves the dimension lower bound on the original reference. If an optimal protocol uses mixed probes or randomized preparation, each positive-weight pure component with its assigned POVM must also reach $`P^\star`$. The same lower bound applies to each such component.

## One and two slots

For $`N=1`$ there is only one possible report. For $`N=2`$, prepare the vacuum with reference tag zero and the one-hole string at site 1 with an orthogonal reference tag. Use weights $`1-\mu_\star`$ and $`\mu_\star`$. The jump states are perfectly localized and orthogonal to the no-jump span. In the no-jump binary problem, for unnormalized hypothesis vectors $`|\phi_1\rangle,|\phi_2\rangle`$ under equal priors, the optimized contribution is

```math
\frac{\mathrm{Tr}G+\sqrt{(\mathrm{Tr}G)^2-4|G_{12}|^2}}4.
```

This follows by projecting onto the positive and negative parts of the difference of the two rank-one hypothesis operators. Both the Gram trace and its off-diagonal element agree with the symmetric Gram for the same $`\mu_\star`$ and $`\nu=0`$, so this two-dimensional reference attains the global bound.

For a one-dimensional reference, exactness would force one of the one-hole amplitudes to vanish, since the two jump states must be orthogonal. Place the nonzero one at site 1 and write the two surviving amplitudes as $`v_0,v_1\in\mathbb C`$. On the ordered vacuum and site-1 one-hole basis, the two no-jump columns are $`(tv_0,v_1)`$ and $`(tv_0,tv_1)`$. They are independent. Their rank-one operator difference has nonzero off-diagonal entry $`ta v_0\overline v_1`$. The jump state at site 1 points along the one-hole vector, which therefore cannot be the positive eigenvector of that difference. A decoder that is optimal on the no-jump span cannot simultaneously report that jump correctly with certainty. Thus the protected dimension is at least two.

The Kraus-branch upper bound and a sensor–reference construction were introduced for this position-identification model by Skotiniotis et al. Their construction uses local physical partners for the protected tags. The finite optimum above follows from the same branch bound, while its equality conditions determine the dimension those tags actually require. [Physical Review Research 6, 033329 (2024)](https://doi.org/10.1103/PhysRevResearch.6.033329)
