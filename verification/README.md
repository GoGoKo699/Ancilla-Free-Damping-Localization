# Verification

Run from the repository root with Python 3.10 or newer.

```sh
python -m pip install -r verification/requirements.txt
python verification/check_science.py
```

The deterministic verifier prepares the Fourier state by two-qubit rotations and phases, then applies the two Kraus branches at each possible site. It reconstructs the even-parity decoder's output-amplitude matrix and compares it with the positive square root of the theoretical Gram matrix. In the odd branch it checks the parity record, inverse Fourier readout and exact jump-site recovery. It also checks odd-array padding, the assisted formula and the leading asymptotic coefficients.

The verifier tests finite ideal circuits and probability expressions. The general memory lower bound follows from the [equality argument](../science/exact-memory.md#why-any-exact-optimizer-needs-these-dimensions).
