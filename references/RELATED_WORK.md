# Related work

## Channel position finding

- **Skotiniotis, Llorens, Hotz, Calsamiglia and Muñoz-Tapia (2024)** study the same parallel known-channel problem. Section III C, equations (24)–(30), gives the excited-state benchmark, the branchwise upper-bound argument, the tagged zero- and one-hole encoding using one protected partner per sensor, and the first two terms of the unrestricted score. We use that branch decomposition and the same optimal tagged populations. The protected-dimension converse proves that the tag space needs exactly N+1 dimensions for arrays of at least three sites. Their unassisted comparison includes a three-site numerical example. Here the [all-pairs probe](../science/all-pairs.md) recovers the full assisted first-order correction without storage. The [loss identity and rank proof](../science/memory-bounds.md) fix its optimal second-order coefficient and quantify the value of partial protection. The distinction matters because the branchwise upper bound alone discards the requirement that a single receiver handle both branches. [Identification of malfunctioning quantum devices](https://doi.org/10.1103/PhysRevResearch.6.033329)
- **Pereira, Banchi, Zhuang and Pirandola (2021)** study idler-free channel position finding for bosonic Gaussian channels, using multimode squeezed inputs and bounds from output fidelities. Their work supplies directly related motivation for eliminating protected partners. Here the outputs come from a finite qubit array and a single known damping channel among identities. [Idler-free channel position finding](https://doi.org/10.1103/PhysRevA.103.042614)
- **Pereira and Pirandola (2021)** give a diamond-norm characterization for one-shot discrimination of two qubit amplitude-damping channels and bounds for adaptive discrimination. Our alternatives are the sites of an array, which produce the common and transverse components used in both of our measurements. [Bounds on amplitude-damping-channel discrimination](https://doi.org/10.1103/PhysRevA.103.022610)

## Distributed fault sensing

**Deng (2026)** constructs two-uniform probes, including cycle graph states, for one unknown local channel with a false-alarm criterion. The known-damping comparison in Appendix D.1 uses zero false alarms and shows the value of excited probes when the mechanism and basis are known. Here one location is always present and the receiver always guesses, so the response to the no-jump branch contributes to the score. [Quantum Codes for Distributed Quantum Fault Sensing](https://arxiv.org/abs/2611.22530)

## Measurement

The branchwise pure-state optimization uses the square-root measurement and the dual optimum for minimum-error state discrimination. The equal-diagonal Gram condition also appears in the closest position-finding paper. The [reading bridge](../learning/ANCHOR_BRIDGE.md) connects these ingredients to the discrimination semidefinite programs and the Kraus representation in Watrous's textbook.

## Complementary sequences

Benedetto and Sugar Moore, [Geometric properties of Shapiro–Rudin polynomials](https://msp.org/involve/2009/2-4/involve-v2-n4-p07-p.pdf), section 2, equation (2-1), give the sign recursion behind Golay complementary pairs. The constant sum of squared moduli follows from the parallelogram identity. The [fractional-memory construction](../science/complementary-probe.md) uses those pairs on the Fourier frequencies left out of the single-hole tag space. The new step is to realize the missing part of the removal Gram while keeping the no-jump probabilities uniform. The [matching converse](../science/fractional-memory.md) allows arbitrary protected labels and measurements.
