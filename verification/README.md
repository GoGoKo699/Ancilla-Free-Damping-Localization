# Verification

Run from the repository root with Python 3.10 or newer and NumPy.

```sh
python -m pip install -r verification/requirements.txt
python verification/check_science.py
python verification/check_memory.py
```

## Split-array circuit and exact score

[check_science.py](check_science.py) prepares the [split-array Fourier probe](../science/fourier-protocol.md) by two-qubit rotations and phases, then applies both Kraus operators at each possible site. It compares the even-parity decoder's output-amplitude matrix with the positive square root of the predicted Gram. In the odd branch it checks the parity record, inverse Fourier readout and exact jump-site recovery. Expect 25 Fourier circuits, 25 odd-array extensions and 30 assisted scores to pass.

## All-pairs probe and partial memory

[check_memory.py](check_memory.py) tests 80 loss identities with seeded random multidimensional inputs and a common projective readout for both branches. It also checks the site occupation identity, insertion versus removal Grams, jump Gram error, the vacuum overlap and the rank after removing the vacuum direction. The 200 receiver checks construct the [all-pairs signals](../science/all-pairs.md) directly on physical hole masks for two through six sites. They compare branch supports, the frame and Fourier overlap formula, and square-root readouts obtained from the physical columns by singular value decomposition.

The script also prints the following eight-site successes for damping probability one half.

| Protected dimension | Single-hole parameter | Success |
| ---: | ---: | ---: |
| 1 | 0 | 0.57154672 |
| 5 | 1 | 0.57341252 |

At 32, 128 and 256 sites the script uses only the smaller location Gram and closed no-jump score. For $`d/N=0,1/16,1/8,1/2`$ with respective choices $`x=0,1/2,1,1`$, the predicted limits of $`N^2(P^\star-P(x,d))/\gamma`$ are $`1/4,47/256,7/64,1/64`$. The script checks proximity at 256 sites and tests the finer cubic scaling for $`r=N`$.

These are finite ideal calculations. The second script checks the branch isometries on the signal support, without simulating the full gate compilation. The proofs of [exact dimension](../science/exact-memory.md#why-any-exact-optimizer-needs-these-dimensions) and [uniform asymptotic bounds](../science/memory-bounds.md) cover general inputs and measurements.
