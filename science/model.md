# Parallel damping localization

An array of quantum devices can lose an excitation at a malfunctioning site. Preparing all probes excited gives a direct detector when a decay occurs. A no-decay output can also contain information about the fault location: the damping channel attenuates the excited component relative to the ground component. How much of that information can the receiver read from the exposed probes alone?

## One round and one location

There are $`N`$ qubit slots. Exactly one, $`i`$, applies amplitude damping of known probability $`\gamma\in(0,1)`$ in a known basis. The other slots apply the identity. A preparation and measurement must identify $`i`$ from one simultaneous use of all $`N`$ slots. The prior is uniform, and every trial returns a site. The environment is inaccessible.

Use $`|0\rangle`$ as the ground state and $`|1\rangle`$ as the excited state. A hole is a ground-state entry in the all-excited register. Set $`t=\sqrt{1-\gamma}`$ and $`a=1-t`$. With $`h=|0\rangle\langle0|`$, the local Kraus operators are

```math
K_0=tI+ah,\qquad K_1=\sqrt{\gamma}\,|0\rangle\langle 1|.
```

A preparation can include a protected quantum register $`A`$ that passes through the round untouched. The receiver can measure it jointly with the exposed outputs. The protected dimension is $`\dim A`$, including every quantum system held across interrogation other than the $`N`$ supplied inputs. Dimension one means there is no protected storage. Preparation randomness and ordinary classical postprocessing are permitted. An ideal circuit implementation can also measure and apply feedforward after interrogation. The protocols specify any additional workspace they use.

For prior $`1/N`$, an input $`\rho`$ and a POVM $`\{M_i\}_{i=1}^N`$ have score

```math
P=\frac{1}{N}\sum_{i=1}^{N}\mathrm{Tr}\!\left[
M_i\left(K_0^{(i)}\rho K_0^{(i)\dagger}
       +K_1^{(i)}\rho K_1^{(i)\dagger}\right)\right].
```

Every local Kraus operator in this expression acts as the identity on the other probes and the protected register. We refer to the two contributions as the no-jump and jump branches. The receiver sees their sum. When a circuit resolves branches using parity, it measures the output probes themselves.

## Benchmarks

Preparing $`|1\rangle^{\otimes N}`$ and measuring in the energy basis succeeds whenever an excitation decays. If every probe remains excited, the record supplies no location information and a uniform guess succeeds with probability $`1/N`$. This gives $`P_{\mathrm{exc}}=\gamma+t^2/N`$. [Skotiniotis et al., Sec. III C](https://doi.org/10.1103/PhysRevResearch.6.033329) derived this benchmark, split the objective into Kraus branches, and exhibited a realization using individually paired protected probes that attains the full $`1/N`$ correction.

The [exact memory theorem](exact-memory.md) evaluates the unrestricted score in closed form and determines the minimum protected dimension for $`N\ge3`$. The [Fourier protocol](fourier-protocol.md) uses only exposed probes. At fixed $`\gamma`$, it matches the full $`1/N`$ correction, with an $`O_\gamma(N^{-2})`$ shortfall from the unrestricted score. The [all-pairs probe](all-pairs.md) reduces the leading shortfall by half. The [memory theorem](memory-bounds.md) proves this leading gap is optimal without storage and remains unchanged for every sublinear protected dimension. The finite-array optimum for general restricted storage is open. The explicit resource counts describe ideal gates with all-to-all connectivity. The analysis assumes the fault occurs between preparation and readout.
