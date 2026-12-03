# Ancilla-Free Damping Localization

**Can an array locate one amplitude-damping fault without keeping an extra quantum system protected?** Yes, to within order $`N^{-2}`$ of the optimal score. Reaching the exact optimum requires a protected register of dimension $`N+1`$ for $`N\ge3`$.

Use all $`N`$ devices once in parallel. Exactly one uniformly chosen device applies amplitude damping of known strength $`0<\gamma<1`$ in a known basis. All other devices apply the identity. The receiver has no access to the environment and returns a site on every trial. Write $`t=\sqrt{1-\gamma}`$.

```math
P^\star(N,\gamma)=\gamma+\frac{t^2(1+t)}{1-t+2Nt}.
```

| Probe and receiver | Protected dimension during interrogation | Correct-location probability |
| --- | --- | --- |
| Excited probes with energy readout | 1 | $`\gamma+t^2/N`$ |
| Fourier two-hole probe and parity decoder | 1 | $`\gamma+t(1+t)/(2N)-3\gamma/(4N^2)+O_\gamma(N^{-3})`$ |
| Tagged zero- and one-hole probe with joint readout | $`N+1`$ for $`N\ge3`$ | Attains $`P^\star(N,\gamma)`$ exactly |

The Fourier circuit distributes a pair of ground-state entries across the two halves of the array and encodes their positions in Fourier phases. It reads the exposed probes’ hole parity. On a jump, one inverse Fourier transform recovers the original paired address, leaving the fault site. Without a jump, a Givens circuit converts the attenuation pattern into a site measurement. The preparation and decoder use $`O(N^2)`$ ideal all-to-all two-qubit gates and exactly $`N`$ exposed qubits. At fixed $`\gamma`$, the circuit recovers the full $`1/N`$ gain and trails the unrestricted optimum by $`\gamma/(2N^2)+O_\gamma(N^{-3})`$.

For example, with eight sites and $`\gamma=1/2`$, the excited-state benchmark succeeds with probability 0.5625, the Fourier circuit with 0.56976, and the exact optimum with 0.57354. The best second-order coefficient without protected memory remains open.

## Read the science

- [Channel model and scoring](science/model.md)
- [Exact score and minimum protected dimension](science/exact-memory.md)
- [Fourier probe, native circuit and finite score](science/fourier-protocol.md)
- [Related work](references/RELATED_WORK.md)

## Learn and reproduce

The [learning route](learning/README.md) connects the channel and measurement tools in John Watrous’s *The Theory of Quantum Information* to the proof and receiver. The [30 milestones](learning/MILESTONES.md) give the full sequence. The [verification guide](verification/README.md) documents the executable circuit checks.

```sh
python -m pip install -r verification/requirements.txt
python verification/check_science.py
```

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
