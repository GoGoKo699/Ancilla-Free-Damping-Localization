# A Fourier probe with no protected memory

The array has one exposed qubit per site. Exactly one uniformly chosen site undergoes amplitude damping of known strength $`0\lt\gamma\lt1`$. All other sites apply the identity. The receiver outputs a site on every trial. The probe and receiver below use only the exposed qubits, including during the measurement. The circuit assumes a known damping basis, ideal operations and all-to-all two-qubit connectivity.

Write $`t=\sqrt{1-\gamma}`$ and $`a=1-t`$. A hole denotes the physical ground state $`|0\rangle`$ against the all-excited background. In the hole-bit convention used for the circuit, bit one denotes a hole. If $`h_i`$ projects onto a hole at site $`i`$, the no-jump Kraus operator is $`K_{0,i}=tI+a h_i`$. The jump operator $`K_{1,i}`$ inserts a hole at site $`i`$ with amplitude $`\sqrt{\gamma}`$, and annihilates components that already have a hole there. These labels identify two terms of the output density matrix. The receiver learns which term occurred by measuring the probes' hole parity.

## Probe and jump localization

For $`N=2m\ge 4`$, split the sites into left and right halves of size $`m`$. Use zero-based positions $`j,k`$ within the halves. Let $`|\varnothing\rangle`$ be the all-excited state and $`|j,k\rangle`$ have exactly two holes, one at $`j`$ on the left and one at $`k`$ on the right. Set $`\omega=\exp(2\pi i/m)`$. For a weight $`0\lt q\lt 1`$, prepare

```math
|\psi_q\rangle
=\sqrt{1-q}|\varnothing\rangle
+\frac{\sqrt q}{m}\sum_{j,k=0}^{m-1}\omega^{jk}|j,k\rangle.
```

There are zero or two holes at input. A jump inserts one hole, so all jump outputs have odd parity. For a left jump at $`i`$, the one-hole term has a hole at $`i`$. The three-hole terms have two holes on the left, at $`\{i,j\}`$, and one on the right, at $`k`$. A right jump exchanges the roles of the halves.

Let $`|b_i\rangle=K_{1,i}|\psi_q\rangle`$. Its squared norm is $`\gamma(1-q/m)`$. A left-jump state and a right-jump state have disjoint supports. For distinct left jump sites $`i,i'`$, a three-hole basis word can contribute to their overlap only if the holes on the left are $`\{i,i'\}`$. The resulting sum over the right hole is proportional to $`\sum_k\omega^{(i-i')k}=0`$. The same argument with columns handles two right jump sites. Thus the jump Gram matrix is

```math
G_1=\gamma(1-q/m)I_N.
```

The receiver identifies all odd-parity outputs exactly. Measure the hole parity of each half. Next measure the even-parity half in the computational basis. If it has no holes, the lone hole in the other half is the jump site. If it has two holes, the odd-parity half has a one-hole state proportional to $`\sum_k\omega^{jk}|k\rangle`$ for the original paired address $`j`$. The inverse $`m`$-point Fourier transform on that half's one-hole subspace returns $`j`$. Of the two measured holes, the other one identifies the jump site.

## No-jump score

Put $`|s_i\rangle=K_{0,i}|\psi_q\rangle`$. Every site has hole probability $`q/m`$. Two different sites are both holes with probability $`q/m^2`$ when they lie in opposite halves and with probability zero when they lie in the same half. With $`J_N`$ the all-ones matrix and $`A`$ the adjacency matrix of the complete bipartite graph between the halves, this gives

```math
G_0=\left(t^2+\frac{2taq}{m}\right)J_N
  +a^2\left(\frac q m I_N+\frac{q}{m^2}A\right).
```

The uniform site vector has eigenvalue $`\lambda_{+}=Nt^2+4taq+4a^2q/N`$. The vector with opposite constant signs on the two halves has eigenvalue zero. The $`N-2`$ directions with a separate zero sum in each half have common eigenvalue $`\lambda_{\perp}=2a^2q/N`$. In particular, $`\sqrt{G_0}`$ has a constant diagonal equal to $`d=\mathrm{Tr}\sqrt{G_0}/N`$.

The receiver below maps the signal vectors to the columns of $`\sqrt{G_0}`$ in the one-hole location basis. A measurement in that basis returns the correct site with unconditional no-jump contribution $`d^2`$. To see its optimality for this ensemble, write $`S=\sqrt{G_0}`$. The operator $`Y=dS/N`$ upper bounds each $`S|i\rangle\langle i|S/N`$ by Cauchy–Schwarz with the positive operator $`S`$. Summing these inequalities against the corresponding POVM effects gives the upper bound $`\mathrm{Tr}(Y)=d^2`$. This argument holds when $`G_0`$ has a zero eigenvalue.

Combining both parities gives a closed score for the actual circuit.

```math
P_{2m}(q)=\gamma(1-q/m)
+\frac{\left(\sqrt{\lambda_+}+(N-2)\sqrt{\lambda_\perp}\right)^2}{N^2}.
```

## Circuit for the no-jump receiver

Let $`|u\rangle=m^{-1/2}\sum_j |j\rangle`$ be the uniform one-hole state of a half, and let $`|i_\perp\rangle=|i\rangle-|u\rangle/\sqrt m`$. First undo the controlled phases $`\omega^{jk}`$. All no-jump operators are diagonal in the hole basis, so their action commutes with these phases. The no-jump output for a left fault at $`i`$ becomes

```math
|C\rangle+a\sqrt{q/m}\,|i_\perp\rangle_L|u\rangle_R,
\qquad
|C\rangle=t\sqrt{1-q}|\varnothing\rangle
+\sqrt q(t+a/m)|u\rangle_L|u\rangle_R.
```

For a right fault, the deviation is on the right. Apply one-hole Givens rotations in each half to take $`|u\rangle`$ to a chosen reference mode. Number-preserving two-qubit gates implement successive rotations in the $`|01\rangle,|10\rangle`$ subspace while fixing the vacuum. This puts $`|C\rangle`$ in the even-parity span of the two reference bits, with all nonreference bits zero. Each deviation has one nonreference hole on its own side and a hole at the opposite reference. Implement the following operations in order.

1. Rotate the two reference bits in their even-parity subspace, taking $`|C\rangle`$ to $`\|C\|\,|11\rangle`$. Act as the identity in their odd-parity subspace, so the deviations are unaffected.
2. Use each nonreference probe as a CNOT control on the opposite reference. This removes the opposite reference hole of every deviation and fixes the common component.
3. Apply a two-qubit unitary on the references that fixes $`|00\rangle`$ and maps $`|11\rangle`$ to $`(|10\rangle+|01\rangle)/\sqrt2`$.
4. Reverse the local Givens circuits. The common component is now $`\|C\|`$ times the uniform one-hole state over all $`N`$ modes. Each deviation has become the corresponding $`|i_\perp\rangle`$ in its own half. Measure the location of the only hole.

The final amplitude vector for input $`|s_i\rangle`$ has a uniform component of norm $`\|C\|=\sqrt{\lambda_+/N}`$ and deviation amplitude $`a\sqrt{q/m}=\sqrt{\lambda_\perp}`$. These are precisely column $`i`$ of $`\sqrt{G_0}`$ in the full location basis. The rank deficiency of the signal Gram matrix requires no extra readout qubit.

## Gate and interrogation costs

To prepare the input, excite every probe and use a two-qubit unitary on the references to prepare the superposition of zero and two reference holes with probabilities $`1-q`$ and $`q`$. Givens rotations distribute one hole uniformly within each half, after which $`m^2`$ controlled phases on opposite-half pairs supply the Fourier coefficients. Each controlled phase acts only when both its input probes have holes.

To measure parity on any subset, collect the XOR into a probe belonging to the subset, measure that probe in the computational basis and reverse the CNOTs. This realizes the parity projection on the original register and preserves coherence within the measured parity sector. The circuit uses ordinary measurements in the gate model with an available post-measurement probe at the target position. A general inverse Fourier matrix on the one-hole subspace can be synthesized with at most $`m(m-1)/2`$ two-mode Givens rotations and $`m`$ diagonal mode phases.

Both preparation and adaptive readout use $`O(N^2)`$ all-to-all two-qubit gates at ideal rotation precision. The decoder uses classical feedforward on parity and location records. The scheme makes one parallel interrogation of all $`N`$ slots, uses exactly $`N`$ exposed qubits and carries no protected quantum register. The gate count excludes a routing compilation for restricted hardware connectivity.

## Fixed-strength asymptotics

At fixed $`0\lt\gamma\lt1`$, expansion of the circuit score gives

```math
P_N(q)=\gamma+\frac{(t+a\sqrt{2q})^2-2\gamma q}{N}
+O_\gamma(N^{-2}).
```

The coefficient is $`t^2+2ta(x-x^2)`$ for $`x=\sqrt{2q}`$, since $`\gamma-a^2=2ta`$. Its maximum occurs at $`x=1/2`$, so fix $`q=1/8`$ independent of the damping strength. At this choice the next coefficient is also explicit.

```math
P_N(1/8)=\gamma+\frac{t(1+t)}{2N}-\frac{3\gamma}{4N^2}
+O_\gamma(N^{-3}).
```

The [unrestricted optimum](exact-memory.md) has the same first two terms and second-order coefficient $`-\gamma/4`$. The circuit's gap is therefore $`\gamma/(2N^2)+O_\gamma(N^{-3})`$. The [all-pairs probe](all-pairs.md) halves this leading gap by allowing small jump errors. Its second-order coefficient $`-\gamma/2`$ is [optimal without protected memory](memory-bounds.md). The independent all-excited probe instead gives $`\gamma+t^2/N`$, so this circuit preserves the full order-$`1/N`$ improvement for every fixed $`0\lt\gamma\lt1`$.

For odd $`N\ge5`$, apply the even-size construction to $`N-1`$ sites and start the remaining probe excited. Measure the remaining probe first. Its decay identifies its position. Otherwise use the even-size receiver and return one of the other $`N-1`$ sites. The uniform-prior success is $`(N-1)P_{N-1}(1/8)/N+\gamma/N`$. Substitution gives the same expansion through order $`N^{-2}`$.
