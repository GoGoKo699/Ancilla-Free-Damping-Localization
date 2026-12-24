# Ancilla-Free Damping Localization

**How much protected memory helps locate one amplitude-damping fault?** With no protected register, a pair of ground-state entries spread over the array already recovers the entire first correction to the optimal success probability. To improve the next correction by any fixed fraction requires a protected **dimension linear in the array size**. That means logarithmically many protected qubits.

Use all $`N`$ devices once in parallel. Exactly one uniformly chosen device applies amplitude damping of known strength $`0\lt\gamma\lt1`$ in a known basis. All other devices apply the identity. The receiver has no access to the environment and returns a site on every trial.

Write $`P_r`$ for the best success with protected dimension at most $`r`$ during interrogation. Set $`t=\sqrt{1-\gamma}`$. The unrestricted optimum and the best score with no protected memory are

```math
\begin{aligned}
P^\star &=\gamma+\frac{t^2(1+t)}{1-t+2Nt},\\
P_1 &=P^\star-\frac{\gamma}{4N^2}+O_\gamma(N^{-3}).
\end{aligned}
```

For fixed damping strength as the array grows, the [memory bounds](science/memory-bounds.md) hold uniformly for $`1\le r\le N`$.

```math
P^\star-P_r=\Theta_\gamma\!\left(\frac{N+1-r}{N^3}\right).
```

Every $`r=o(N)`$ retains the same leading gap as no protected memory. Every positive limiting fraction of $`N`$ can reduce that gap. The gap becomes $`o(N^{-2})`$ exactly when at most a vanishing fraction of the $`N+1`$ required dimensions is missing. Exact attainment needs all of them for $`N\ge3`$.

## When pairs of holes help

Fix $`\gamma`$ and let $`r/N\to\alpha`$ with $`0\lt\alpha\lt1`$. The [optimal scaled gap](science/fractional-memory.md) changes form at **one eighth**.

```math
\lim_{N\to\infty}\frac{N^2(P^\star-P_r)}{\gamma}
=
\begin{cases}
(1-\alpha)(1/4-\alpha),&\alpha\le 1/8,\\
(1-\alpha)/(64\alpha),&\alpha\ge 1/8 .
\end{cases}
```

A ground-state entry in the array is a hole. Above the threshold, and at equality, the optimal coefficient is attainable with zero or one hole. Below it, adding pairs is essential. The [complementary probe](science/complementary-probe.md) gives these pairs the Fourier directions missing from the single-hole labels. With one sixteenth of the array size in protected dimensions the scaled gap falls from the unassisted $`1/4`$ to $`45/256`$.

## What the receiver measures

A decay adds a hole. The [all-pairs probe](science/all-pairs.md) superposes the background with every pair of holes, using Fourier phases. Measuring hole parity reveals whether a jump occurred. Allowing a small jump error improves the no-jump signal enough to halve the leading gap of the [split-array Fourier circuit](science/fourier-protocol.md). With protected memory, one can also tag a single hole using overlapping reference states.

For eight sites and $`\gamma=1/2`$, the following are achieved probabilities. The last row is the exact optimum.

| Probe and readout | Protected dimension | Success |
| --- | ---: | ---: |
| Excited probes with energy readout | 1 | 0.56250 |
| Split array with inverse Fourier and Givens gates | 1 | 0.56976 |
| All pairs with square-root readout | 1 | 0.57155 |
| Single holes with four Fourier tag directions and a vacuum tag | 5 | 0.57341 |
| Orthogonal tags with optimized weights | 9 | 0.57354 |

The split-array circuit needs only the exposed qubits and $`O(N^2)`$ ideal all-to-all two-qubit gates. The sharper memory bounds allow general joint measurements with fresh readout workspace. The [implementation](science/all-pairs.md#implementing-the-measurement) gives a polynomial synthesis for that receiver with a larger gate budget.

## Read the science

- [Channel model and scoring](science/model.md)
- [Exact score and minimum protected dimension](science/exact-memory.md)
- [Split-array Fourier circuit](science/fourier-protocol.md)
- [All-pairs probe, compressed tags and achieved scores](science/all-pairs.md)
- [Memory bounds and converse for arbitrary probes and readouts](science/memory-bounds.md)
- [Sharp coefficient for proportional memory](science/fractional-memory.md)
- [Complementary Fourier blocks and readout](science/complementary-probe.md)
- [Related work](references/RELATED_WORK.md)

## Learn and reproduce

The [learning route](learning/README.md) connects the channel and measurement tools in John Watrous’s *The Theory of Quantum Information* to the proofs and receivers. The [30 milestones](learning/MILESTONES.md) give the full sequence. The [verification guide](verification/README.md) documents the circuit and memory checks.

```sh
python -m pip install -r verification/requirements.txt
python verification/check_science.py
python verification/check_memory.py
python verification/check_fraction.py
```

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
