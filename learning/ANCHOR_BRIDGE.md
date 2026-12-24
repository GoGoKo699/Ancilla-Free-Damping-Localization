# From Watrous to amplitude-damping localization

One device in a row of qubits damps its input. A receiver must name that device after a single parallel interrogation, even when the decay leaves no detectable jump. The mathematical task is state discrimination, with the extra responsibility of choosing which ensemble the channel locations produce. [Sensing model](../science/model.md)

The educational anchor is John Watrous, *The Theory of Quantum Information*, Cambridge University Press, 2018. Section numbers refer to the author's January 2018 prepublication manuscript. The author lists the published edition as April 2018. [Author's page](https://cs.uwaterloo.ca/~watrous/TQI/) · [Manuscript front matter](https://cs.uwaterloo.ca/~watrous/TQI/TQI.frontmatter.pdf)

## Targeted reading

| Watrous sections | What to bring into this problem | Milestones |
|---|---|---|
| [§§2.1.2–2.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) | Describe the exposed array and the protected reference as distinct tensor factors. Take a partial trace to model loss of access to the environment. | M01–M04 |
| [§§2.2.1–2.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) | Check trace preservation through the Kraus operators and connect the Kraus sum to an environment traced out after an isometry. | M02–M03 |
| [§§2.3.1–2.3.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) | Describe the final location decision as a POVM and interpret intermediate parity measurements as part of that one measurement. | M05, M23–M27 |
| [§3.1.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) | Form the ensemble, write its discrimination SDP, and use the optimality conditions and square-root measurement on the ensemble support. | M06–M09, M13–M21, M24–M26 |

## Translate the notation

| Watrous convention | Here | Operational meaning |
|---|---|---|
| Registers $`\mathcal X,\mathcal Y`$ and tensor products | Exposed probes and a protected reference | A location hypothesis acts on its one probe factor. The reference crosses the same time interval through an identity channel. |
| Ensemble operators $`\eta(i)`$ | $`\rho_i/N`$ | The density operator under hypothesis $`i`$ multiplied by its prior. |
| Measurement operator $`\mu(i)`$ | $`M_i`$ | The effect for reporting site $`i`$. |
| Average ensemble state $`\sum_i\eta(i)`$ | $`WW^\dagger/N`$ for one pure-vector branch | The trace includes the probability of that branch. The matrix $`W`$ has the unnormalized branch vectors as columns. |
| Square-root or pretty-good measurement | Effects built from the columns of $`W(W^\dagger W)^{-1/2}`$ with the inverse on the support | A location decoder whose effects sum to the projector onto the signal support before completion. |

## From channel use to a discrimination problem

For a fixed probe input $`|\psi\rangle`$, let the site label $`i`$ specify which channel changes. Write the no-jump vector as $`\phi_i`$ and the jump vector as $`\chi_i`$, as in the exact-memory proof. The state returned under location hypothesis $`i`$ is

```math
\rho_i = |\phi_i\rangle\langle \phi_i|+|\chi_i\rangle\langle \chi_i|,
\qquad
|\phi_i\rangle=K_{0,i}|\psi\rangle,
\quad
|\chi_i\rangle=K_{1,i}|\psi\rangle.
```

The vectors keep their original norms. Their squared norms are the probabilities needed to score a forced guess on every trial. The receiver observes $`\rho_i`$ through its chosen measurement. In the Fourier construction, total hole parity on the returned probes reveals which term is present and preserves the information within that term. In the exact-memory proof, optimizing the terms separately first gives an upper bound. The proposed input and measurement must then attain both terms together. [Model](../science/model.md) · [Exact-memory proof](../science/exact-memory.md) · [Fourier readout](../science/fourier-protocol.md)

As a small instance, suppose all four probes start excited. With probability $`\gamma`$ exactly one probe returns in its ground state, so an energy measurement gives its location. The remaining trials produce the same all-excited output under every location and a uniform guess succeeds with probability $`1/4`$. The total success is $`\gamma+(1-\gamma)/4`$. A more informative input has to make the no-jump vectors distinguishable without paying too much in jump probability. [Model and benchmark](../science/model.md)

## From the square-root measurement to the memory theorem

For weighted pure vectors, the square-root measurement is determined by their Gram matrix $`G=W^\dagger W`$. The overlap of the candidate measurement vectors with $`W`$ is $`\sqrt G`$. Equal diagonal entries then give the same success contribution at every site. Watrous supplies the general construction, its treatment of a singular average state, and the SDP conditions for optimality. The project uses those conditions to certify when its particular Gram matrices make this readout exactly optimal. On the full-rank symmetric no-jump span they also fix the optimal compressed effects. [Watrous §3.1.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) · [Exact-memory proof](../science/exact-memory.md)

The protected-dimension result needs more than an optimal discrimination value. The project derives a bound on the no-jump Gram matrix in terms of the first two hole-count moments, then follows what attaining the bound requires of the original measurement and input. At exact optimality, the vacuum and each of the single-hole amplitudes carry mutually orthogonal protected vectors for $`N\ge 3`$. Their number determines the minimum reference dimension. [Exact-memory proof](../science/exact-memory.md)

The Fourier construction takes a different route through the same discrimination framework. It puts phases on pairs of holes in opposite halves of the array. Fourier orthogonality separates the jump states, and the remaining no-jump Gram matrix admits a square-root readout on an explicit support. The protocol uses these facts to reach the unrestricted $`1/N`$ coefficient at fixed damping strength with no protected reference. The eigenspace computation and circuit are project-specific. [Fourier protocol](../science/fourier-protocol.md)

## From a measurement to a quantitative memory constraint

[Watrous, Theorem 2.42](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) represents a general measurement using orthogonal outcome spaces and fresh workspace. Apply this once to the receiver that must name a site. Both possible channel branches use the same projections $`\Pi_i`$. For a jump vector $`z_i`$ at site $`i`$, the component $`(I-\Pi_i)z_i`$ measures the amplitude sent to wrong reports. Summing those squared errors controls how far the jump Gram can be from diagonal. The [loss identity](../science/memory-bounds.md#a-loss-identity-for-one-receiver) couples this information to the no-jump errors. The tag vectors recorded on input retain their original dimension because the workspace is supplied for the measurement.

The square-root measurement of [Watrous, Eqs. (3.49)–(3.52)](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) also gives a constructive way to tolerate small jump errors. With eight sites and damping probability one half, the [all-pairs probe](../science/all-pairs.md) puts probability 7/8 on the all-excited state and 1/224 on each of the 28 two-hole words. The receiver measures hole parity, applies the appropriate square-root readout and reports the observed site. The resulting success 0.57155 exceeds the split-array score 0.56976 without using any protected register. The uniform bound over possible receivers comes from the [rank argument](../science/memory-bounds.md#the-jump-gram-and-available-rank).

Use the [30-milestone map](MILESTONES.md) to connect the exact theorem to the different memory scales. The [verification guide](../verification/README.md) describes how to check the finite instances.

## Why there is a threshold at one eighth

Start with the same two tools from Watrous. A single measurement dilation makes it possible to charge both kinds of mistakes. A square-root readout turns small amplitude overlaps into a quadratic error. The [fractional bound](../science/fractional-memory.md) connects them by centering the removal Gram at its mean eigenvalue. The rank of the singleton tags then sets a minimum amount of variation.

As a first calculation, take $`\alpha=1/16`$. Differentiating the scalar bound gives $`\nu=15/128`$, so the two-hole probability is $`15/256`$. At $`\alpha=1/8`$ the minimum moves to the endpoint $`\nu=0`$. To see why both predictions are physically attainable, work out the length-two sign pair in the [construction](../science/complementary-probe.md) and check that both even labels fit the protected budget. The complementary sign recursion and the new measurement tradeoff are developed separately from the textbook.
