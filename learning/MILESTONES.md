# Thirty milestones in amplitude-damping localization

The **11 background milestones** connect the channel model, the available registers and the discrimination problem. The **19 innovation milestones** give separate space to the exact-memory proof and the Fourier protocol before comparing their guarantees. Use the [Watrous bridge](ANCHOR_BRIDGE.md) for the source edition, relevant sections and notation.

| Phase | Milestones | Scientific role |
|---|---|---|
| Background and preliminaries | [M01](#m01-a-hidden-location)–[M11](#m11-the-full-excited-state-benchmark) | The channel, available records, state discrimination and excited-state benchmark |
| Narrative and innovation | [M12](#m12-the-first-two-hole-count-moments)–[M16](#m16-a-compact-reference-that-attains-the-value) | The moment bound and an exact attaining protocol |
| Narrative and innovation | [M17](#m17-uniqueness-on-the-symmetric-signal-span)–[M22](#m22-sufficiency-and-necessity-of-protected-dimension) | Equality in both branch readouts and the minimum protected dimension |
| Narrative and innovation | [M23](#m23-a-two-hole-fourier-probe)–[M28](#m28-the-same-first-correction-at-zero-memory) | The Fourier protocol, its circuit and its matching first correction |
| Narrative and innovation | [M29](#m29-checking-the-finite-construction)–[M30](#m30-the-complete-memory-and-accuracy-comparison) | Finite checks and interpretation of the resource gap |

## Phase I. Background and preliminaries

### M01 A hidden location

**Central question.** What choice is hidden in one trial?

**Understanding target.** Describe the N hypotheses, their common prior and the compulsory site report. Count all N simultaneous device calls in each round.

**Prerequisites.** None within this map.

**Conceptual connection.** Tie success to identifying a device, including trials in which its channel leaves no visible event.

**Sources.** [Sensing model](../science/model.md)

### M02 The damping channel

**Central question.** What changes when the selected device damps a qubit?

**Understanding target.** Distinguish the Kraus operator that preserves excitation number from the one that lowers it. Track each action on ground and excited basis states.

**Prerequisites.** [M01](#m01-a-hidden-location).

**Conceptual connection.** The diagonal operation can change the relative amplitudes of a superposition even when excitation number stays fixed.

**Sources.** [Sensing model](../science/model.md) · [Watrous Chapter 2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf)

### M03 Output states and branch weights

**Central question.** How do the two physical alternatives enter the output state?

**Understanding target.** Form the output density operator from the two unnormalized vectors for each hypothesized site. Recover the branch weights from their squared norms.

**Prerequisites.** [M02](#m02-the-damping-channel).

**Conceptual connection.** Adding the Kraus contributions models an inaccessible bath. A later projective measurement can reveal a branch only if the returned systems retain a suitable record.

**Sources.** [Sensing model](../science/model.md) · [Watrous Chapter 2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf)

### M04 Exposed probes and protected storage

**Central question.** Which systems carry information through the interrogation?

**Understanding target.** Distinguish the exposed array, a reference that bypasses the devices, the environment, and a stored classical preparation label. Measure protected quantum storage by its dimension.

**Prerequisites.** [M01](#m01-a-hidden-location), [M03](#m03-output-states-and-branch-weights).

**Conceptual connection.** Ancillas used entirely before or after the channel calls do not enlarge the quantum system held outside the array during the calls.

**Sources.** [Sensing model](../science/model.md)

### M05 A measurement that must name one site

**Central question.** What probability does the receiver actually maximize?

**Understanding target.** Express the average correct-site probability as a sum of traces using N positive effects that add to identity.

**Prerequisites.** [M01](#m01-a-hidden-location), [M03](#m03-output-states-and-branch-weights).

**Conceptual connection.** A parity bit or a jump flag may help choose a report. Every trial still contributes to the probability of a correct site guess.

**Sources.** [Sensing model](../science/model.md) · [Watrous Chapter 2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf)

### M06 Location hypotheses as a state ensemble

**Central question.** How does fixing the input turn channel localization into state discrimination?

**Understanding target.** Associate each location with its returned density operator multiplied by the prior. Distinguish optimizing the receiver for a chosen input from optimizing the input itself.

**Prerequisites.** [M03](#m03-output-states-and-branch-weights), [M05](#m05-a-measurement-that-must-name-one-site).

**Conceptual connection.** The discrimination SDP gives a value and a certificate for an ensemble. Different probes give different ensembles for the same list of device hypotheses.

**Sources.** [Sensing model](../science/model.md) · [Watrous §3.1.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf)

### M07 The Gram matrix of pure signals

**Central question.** Why can a small matrix describe a large register?

**Understanding target.** Arrange one branch's unnormalized signals as columns and form their Gram matrix. Interpret diagonal entries as weights, off-diagonal entries as overlaps, and rank as the signal-span dimension.

**Prerequisites.** [M03](#m03-output-states-and-branch-weights), [M06](#m06-location-hypotheses-as-a-state-ensemble).

**Conceptual connection.** A Gram spectrum concerns the span of a particular signal ensemble. The physical size of the exposed array or protected reference is a separate quantity.

**Sources.** [Exact-memory proof](../science/exact-memory.md) · [Fourier protocol](../science/fourier-protocol.md)

### M08 Square-root measurement on the support

**Central question.** How does the Gram matrix specify a receiver?

**Understanding target.** Use the inverse square root on the occupied support to form measurement vectors. Complete the outcomes on the unused subspace when necessary.

**Prerequisites.** [M06](#m06-location-hypotheses-as-a-state-ensemble), [M07](#m07-the-gram-matrix-of-pure-signals).

**Conceptual connection.** This definition works for the deficient Fourier signal span as well as for a linearly independent ensemble.

**Sources.** [Watrous §3.1.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) · [Fourier protocol](../science/fourier-protocol.md)

### M09 When a receiver is exactly optimal

**Central question.** How can one prove that no other measurement scores higher?

**Understanding target.** Read the primal and dual inequalities for state discrimination and use complementary slackness to connect optimal effects to dual kernels.

**Prerequisites.** [M06](#m06-location-hypotheses-as-a-state-ensemble), [M08](#m08-square-root-measurement-on-the-support).

**Conceptual connection.** A fixed optimal score can impose restrictions on the receiver. The memory converse will use those restrictions to constrain the input.

**Sources.** [Watrous §3.1.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) · [Exact-memory proof](../science/exact-memory.md)

### M10 Uniform priors and permutation symmetry

**Central question.** Why is relabeling useful when proving an unrestricted bound?

**Understanding target.** Track a permutation of both probe sites and reports. Explain how storing the permutation coherently can produce a symmetric ensemble without invalidating the original achieved score.

**Prerequisites.** [M01](#m01-a-hidden-location), [M04](#m04-exposed-probes-and-protected-storage), [M06](#m06-location-hypotheses-as-a-state-ensemble).

**Conceptual connection.** The symmetric ensemble serves as a bound. Further equality reasoning is needed before inferring anything about the dimension of the original non-symmetric strategy.

**Sources.** [Exact-memory proof](../science/exact-memory.md)

### M11 The full excited-state benchmark

**Central question.** What can the simplest local protocol achieve on all trials?

**Understanding target.** Combine the certain answer after a detected jump with the uniform guess when every probe returns excited. Account for both events and the N charged queries.

**Prerequisites.** [M02](#m02-the-damping-channel), [M03](#m03-output-states-and-branch-weights), [M05](#m05-a-measurement-that-must-name-one-site), [M06](#m06-location-hypotheses-as-a-state-ensemble).

**Conceptual connection.** This benchmark reaches the leading damping probability and has a specific first correction. It supplies the comparison for both project protocols.

**Sources.** [Sensing model](../science/model.md)

## Phase II. Narrative and innovation

### M12 The first two hole-count moments

**Central question.** Which input statistics control the unrestricted bound?

**Understanding target.** Write the input in the basis of hole sets with protected vectors as coefficients. Relate the expected number of holes to the jump probability and the second factorial moment to joint hole occupations.

**Prerequisites.** [M03](#m03-output-states-and-branch-weights), [M07](#m07-the-gram-matrix-of-pure-signals), [M10](#m10-uniform-priors-and-permutation-symmetry).

**Conceptual connection.** The moment statistics describe amplitudes in the input basis. The decoder does not need a hole-count measurement to make the upper-bound argument.

**Sources.** [Exact-memory proof](../science/exact-memory.md)

### M13 The symmetric no-jump Gram matrix

**Central question.** Why does the symmetrized no-jump matrix have only two eigenvalues?

**Understanding target.** Use the single-site and two-site hole occupations to find its constant diagonal and constant off-diagonal. Identify the uniform eigenspace and its orthogonal complement.

**Prerequisites.** [M07](#m07-the-gram-matrix-of-pure-signals), [M10](#m10-uniform-priors-and-permutation-symmetry), [M12](#m12-the-first-two-hole-count-moments).

**Conceptual connection.** Every hypothesis shares a common amplitude. Symmetry reduces the remaining discrimination problem to a transverse eigenvalue with multiplicity N−1.

**Sources.** [Exact-memory proof](../science/exact-memory.md)

### M14 Removing weight from multiple holes

**Central question.** What does an extra opportunity for holes to coincide cost?

**Understanding target.** Hold the first hole moment fixed and compare how a positive second factorial moment shifts the uniform and transverse eigenvalues. Use their square roots to identify the direction of change in the no-jump payoff.

**Prerequisites.** [M12](#m12-the-first-two-hole-count-moments), [M13](#m13-the-symmetric-no-jump-gram-matrix).

**Conceptual connection.** The strict decrease at the optimum forces all positive input weight into the zero- and one-hole sectors. That relation turns a bound on score into a structural constraint.

**Sources.** [Exact-memory proof](../science/exact-memory.md)

### M15 The exact unrestricted probability

**Central question.** How is the remaining balance between jump and no-jump performance optimized?

**Understanding target.** Combine the jump upper bound and the no-jump square-root score. Identify the hole weight that makes the final inequality an equality and compare with the excited-state benchmark.

**Prerequisites.** [M11](#m11-the-full-excited-state-benchmark), [M13](#m13-the-symmetric-no-jump-gram-matrix), [M14](#m14-removing-weight-from-multiple-holes).

**Conceptual connection.** The optimized value includes the forced guess structure and the probabilities of both branches. It is the benchmark for every protected dimension.

**Sources.** [Exact-memory proof](../science/exact-memory.md)

### M16 A compact reference that attains the value

**Central question.** What protected register is sufficient?

**Understanding target.** Assign one label to the vacuum component and one label to each hole location. Explain how the jump and no-jump outputs permit their respective optimal measurements.

**Prerequisites.** [M04](#m04-exposed-probes-and-protected-storage), [M14](#m14-removing-weight-from-multiple-holes), [M15](#m15-the-exact-unrestricted-probability).

**Conceptual connection.** One register of dimension N+1 accommodates all occupied labels. This gives an exact upper bound on the required memory and a direct construction.

**Sources.** [Exact-memory proof](../science/exact-memory.md)

### M17 Uniqueness on the symmetric signal span

**Central question.** Which part of the no-jump measurement does exact success fix?

**Understanding target.** Identify the rank-one dual kernels on the full-rank no-jump span and show why each optimal compressed effect must be the corresponding square-root projector.

**Prerequisites.** [M08](#m08-square-root-measurement-on-the-support), [M09](#m09-when-a-receiver-is-exactly-optimal), [M13](#m13-the-symmetric-no-jump-gram-matrix), [M15](#m15-the-exact-unrestricted-probability).

**Conceptual connection.** Effects can still vary outside that span. The converse only needs the constraints imposed where the no-jump signals live.

**Sources.** [Watrous §3.1.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) · [Exact-memory proof](../science/exact-memory.md)

### M18 What every permutation label must preserve

**Central question.** How can a property of a symmetric ensemble restrict an asymmetric optimal input?

**Understanding target.** Compress each permutation-labeled contribution to the symmetric signal span. Use positivity and the rank-one optimal effects to infer diagonality of each conjugated Gram matrix.

**Prerequisites.** [M10](#m10-uniform-priors-and-permutation-symmetry), [M17](#m17-uniqueness-on-the-symmetric-signal-span).

**Conceptual connection.** A sum of positive contributions with one-dimensional support cannot contain a contribution supported elsewhere. This carries equality back to the original strategy.

**Sources.** [Exact-memory proof](../science/exact-memory.md)

### M19 Uniform one-hole weights from equality

**Central question.** Can an exact optimum concentrate one-hole weight on a few sites?

**Understanding target.** For N at least three, use the off-diagonal conditions on the conjugated Gram matrix to show that the centered single-hole weights all vanish.

**Prerequisites.** [M14](#m14-removing-weight-from-multiple-holes), [M18](#m18-what-every-permutation-label-must-preserve).

**Conceptual connection.** The pairwise equations act on weights for individual sites. This is where the lower bound uses the stated range of array sizes.

**Sources.** [Exact-memory proof](../science/exact-memory.md)

### M20 Perfect jump localization and the site labels

**Central question.** What must happen to the protected vectors for distinct sites?

**Understanding target.** Use perfect discrimination of the jump outputs at equality. Identify the two-hole probe basis word shared by a jump at each of two distinct sites and read off the protected overlap.

**Prerequisites.** [M03](#m03-output-states-and-branch-weights), [M15](#m15-the-exact-unrestricted-probability), [M19](#m19-uniform-one-hole-weights-from-equality).

**Conceptual connection.** Orthogonal jump outputs force the vectors attached to different one-hole components to be orthogonal.

**Sources.** [Exact-memory proof](../science/exact-memory.md)

### M21 The protected label for the vacuum

**Central question.** Why does the vacuum need another independent protected direction?

**Understanding target.** Compare the vector of overlaps between one jump and the no-jump ensemble with the corresponding column of the symmetric square-root Gram matrix.

**Prerequisites.** [M17](#m17-uniqueness-on-the-symmetric-signal-span), [M19](#m19-uniform-one-hole-weights-from-equality), [M20](#m20-perfect-jump-localization-and-the-site-labels).

**Conceptual connection.** Their directions differ unless the protected vacuum vector is orthogonal to the site's vector. This extracts the extra dimension from the compatibility of the two branch decoders.

**Sources.** [Exact-memory proof](../science/exact-memory.md)

### M22 Sufficiency and necessity of protected dimension

**Central question.** What physical resource does the converse certify?

**Understanding target.** Combine the N orthogonal site vectors and the orthogonal vacuum vector with the matching construction. Explain how the pure-state equality argument extends to random choices and mixed inputs, and why the two-slot case is separate.

**Prerequisites.** [M16](#m16-a-compact-reference-that-attains-the-value), [M19](#m19-uniform-one-hole-weights-from-equality), [M20](#m20-perfect-jump-localization-and-the-site-labels), [M21](#m21-the-protected-label-for-the-vacuum).

**Conceptual connection.** The result concerns attainment of the exact score. It does not impose a comparable memory cost for approximating the score.

**Sources.** [Exact-memory proof](../science/exact-memory.md)

### M23 A two-hole Fourier probe

**Central question.** How can the exposed array encode more no-jump information without protected storage?

**Understanding target.** Split an even array into two halves. Form a superposition of the fully excited string with pairs having one hole in each half, and weight the pair amplitudes by Fourier phases.

**Prerequisites.** [M04](#m04-exposed-probes-and-protected-storage), [M11](#m11-the-full-excited-state-benchmark), [M14](#m14-removing-weight-from-multiple-holes).

**Conceptual connection.** Two holes allow relative phases among alternative starting configurations. The construction can trade a small amount of jump probability for information on the no-jump trials.

**Sources.** [Fourier protocol](../science/fourier-protocol.md)

### M24 Reading parity without exposing the hole pattern

**Central question.** Why can the receiver determine the branch before deciding the site?

**Understanding target.** Follow hole parity through each channel operator. Explain why a parity measurement separates jump and no-jump outputs while keeping coherence within the observed parity sector.

**Prerequisites.** [M03](#m03-output-states-and-branch-weights), [M05](#m05-a-measurement-that-must-name-one-site), [M23](#m23-a-two-hole-fourier-probe).

**Conceptual connection.** A reversible parity computation, one readout and its inverse can implement the branch measurement without holding a protected qubit during interrogation.

**Sources.** [Fourier protocol](../science/fourier-protocol.md)

### M25 Fourier orthogonality and jump readout

**Central question.** Why do three-hole jump records still reveal the jumped site?

**Understanding target.** Analyze jumps in opposite halves and in the same half separately. Use hole occupancy and orthogonality of Fourier rows or columns to explain why distinct jump vectors have zero overlap.

**Prerequisites.** [M07](#m07-the-gram-matrix-of-pure-signals), [M23](#m23-a-two-hole-fourier-probe), [M24](#m24-reading-parity-without-exposing-the-hole-pattern).

**Conceptual connection.** The one-hole jump branch already stores the location directly. The three-hole contribution can identify the original paired address and leave the extra hole as the report.

**Sources.** [Fourier protocol](../science/fourier-protocol.md)

### M26 The even-sector Gram matrix

**Central question.** What information about location remains on a no-jump trial?

**Understanding target.** Identify the common mode, the contrast between the two array halves, and the zero-sum directions within each half. Relate them to the spectrum of the Fourier no-jump Gram matrix.

**Prerequisites.** [M08](#m08-square-root-measurement-on-the-support), [M13](#m13-the-symmetric-no-jump-gram-matrix), [M23](#m23-a-two-hole-fourier-probe), [M24](#m24-reading-parity-without-exposing-the-hole-pattern).

**Conceptual connection.** The half-contrast mode vanishes in the signal span. Equal square-root Gram diagonals make the score computable from the occupied eigenvalues.

**Sources.** [Fourier protocol](../science/fourier-protocol.md)

### M27 Compiling the no-jump square-root readout

**Central question.** How does the receiver turn these eigenspaces into measured site labels?

**Understanding target.** Track the inverse Fourier phases, the within-half number-preserving rotations and the reference-mode operations. Match their output amplitudes on the common mode and on each within-half zero-sum subspace.

**Prerequisites.** [M08](#m08-square-root-measurement-on-the-support), [M24](#m24-reading-parity-without-exposing-the-hole-pattern), [M26](#m26-the-even-sector-gram-matrix).

**Conceptual connection.** Measuring the final one-hole coordinate implements the support-restricted square-root measurement. Gate costs assume all-to-all connectivity.

**Sources.** [Fourier protocol](../science/fourier-protocol.md)

### M28 The same first correction at zero memory

**Central question.** What comparison survives when the array grows?

**Understanding target.** Expand the exact score and the Fourier score at fixed damping, then identify their common leading and first-order terms. Explain how an extra excited probe extends the result to an odd array.

**Prerequisites.** [M11](#m11-the-full-excited-state-benchmark), [M15](#m15-the-exact-unrestricted-probability), [M25](#m25-fourier-orthogonality-and-jump-readout), [M26](#m26-the-even-sector-gram-matrix), [M27](#m27-compiling-the-no-jump-square-root-readout).

**Conceptual connection.** The matching correction gives a finite-size advantage over the excited-state strategy. It leaves an order-N⁻² shortfall bound from the unrestricted optimum.

**Sources.** [Exact-memory proof](../science/exact-memory.md) · [Fourier protocol](../science/fourier-protocol.md)

### M29 Checking the finite construction

**Central question.** Which numerical checks can catch a wrong state or receiver?

**Understanding target.** Reconstruct branch vectors for small arrays and compare their Gram entries, orthogonality and success probabilities with the formulas. Include a check at a damping value where the two benchmarks are separated.

**Prerequisites.** [M15](#m15-the-exact-unrestricted-probability), [M25](#m25-fourier-orthogonality-and-jump-readout), [M26](#m26-the-even-sector-gram-matrix), [M28](#m28-the-same-first-correction-at-zero-memory).

**Conceptual connection.** A finite check can expose a sign error, a missing normalization or a rank convention. The asymptotic and dimension claims come from the proofs.

**Sources.** [Verification guide](../verification/README.md) · [Exact-memory proof](../science/exact-memory.md) · [Fourier protocol](../science/fourier-protocol.md)

### M30 The complete memory and accuracy comparison

**Central question.** When is protected storage necessary for this localization task?

**Understanding target.** State the exact optimum and protected-dimension requirement, then state which terms the exposed-only protocol recovers. Keep the uniform prior, single parallel round, known damping and ideal gates in the account.

**Prerequisites.** [M11](#m11-the-full-excited-state-benchmark), [M22](#m22-sufficiency-and-necessity-of-protected-dimension), [M28](#m28-the-same-first-correction-at-zero-memory), [M29](#m29-checking-the-finite-construction).

**Conceptual connection.** The work distinguishes exact optimality from recovery of the whole first correction. It provides an explicit no-protected-memory protocol while leaving the optimal second-order gap at zero storage open.

**Sources.** [Sensing model](../science/model.md) · [Exact-memory proof](../science/exact-memory.md) · [Fourier protocol](../science/fourier-protocol.md)
