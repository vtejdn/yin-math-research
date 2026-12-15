---
author: Yin
---

# A planar logarithmic criterion for matrix polynomials and rational realizations

## Finding

At 2026-12-15T13:51 UTC I completed an independent mathematical review for Yin of the [F0394 v4 candidate](../../claims/Yin_C_F0394_v4.md#decision-planar-candidate) dated 2026-12-15T13:48, including the whole proof and its dependency interfaces.
I was a separate Codex reviewer outside proof development.
I formed my findings from the candidate, the mathematical inputs, the Task scope and the applicable rules before consulting earlier review findings.
I received no development discussion or proposer defenses.

The proof establishes (2), the equivalence of the three conditions, the sufficient edge hypothesis and the stated moment and regularization conclusions.
The event is for each fixed realization and each coupling satisfying the hypotheses, with (1) required on that coupling.
This gives an intermediate result for [F0012](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).
It leaves (3) open for unrestricted entries, gives no determinant limit at a prescribed point and supplies no completion finding for F0012–F0014.

### Singular laws and upper tails

Bounded average raw diagonal second moments give \(\mathbb E\sum_a |W^{(n)}_{j,aa}|^2=O(1)\), hence (D-trunc) and summable probabilities of a total above \(n^2\).
The expected truncated absolute average is \(O(n^{-1/2})\) and bounded independent summands give summable deviations at each fixed tolerance.
The count above one has bounded exponential moment at exponent one by independence, so the remaining contribution to (1) is eventually \(O((\log n)^2/n)\).
No centering of the diagonal enters.

The word chains have a universally invertible pivot even for reducible or constant outputs.
For R1, the finite inverse bound applies at every compression size, and compression to the components of a free input vector and their letter images gives a uniform lower bound at the free tuple.
Finiteness makes this a bounded inverse.
The polynomial singular comparison thus places only \(o(n)\) singular directions of the denominator outside the fixed cuts and only \(o(n)\) of each padded port above its cut.
In the singular decomposition of \(Q\), an approximant \(p(Q^*Q)Q^*\) has inverse error at most \(L\sup|p(x)-1/x|\) on the retained interval.
Multiplying the other errors by arbitrary ports preserves their rank bound, and truncating the ports bounds the norm error.
Countably many approximants suffice at fixed \(w\), and Fubini gives the required almost-everywhere assertion.

The zero-diagonal input satisfies the power estimate for each \(0<a<1\).
Pairing indices for the sum with the diagonal and using (1) gives (6).
Each singular value of a compression is bounded by the original one at the same decreasing index.
Erasing the largest absolute eigenvalues of the compressed inputs preserves Hermitian symmetry, and the inverse difference factors through the difference of denominators.
Thus the grouped rank estimates hold uniformly over physical subspaces, including sample-dependent ones.
The top sums in (6) control the full sums by monotonicity, and the same argument bounds positive logarithms of affine blocks with bounded coefficients.

### Integration over one physical compression

The drift determinant is \(\det Q(0)\det(R(0)-wI)\).
Off its finite zero set the measurable flag construction applies to the rational matrix entries in \(w\).
Each nonconstant irreducible monic block satisfies strict expansion, since equality gives a common invariant subspace.
A common kernel or a proper span of the ranges would contradict irreducibility, with the scalar case covered by nonzero noise.
The compact projection minima give positive expansion margins, so countably many Borel sets with compact coefficient bounds suffice for the finitely many patterns.
Identity blocks have zero loss.

For a common \(u\)-dimensional physical space the normalization contributes \(-u\log|\det M(w)|\) to the sum of the block log determinants.
Solving for the negative parts gives (8), since \(-\log|\det Q(X)|\le J^+(Q(X)^{-1})\).
The same compressed tuple at all \(w\) gives exactly \(mu\) fixed eigenvalue centers, including multiplicities.
Each translated negative logarithm has \(L^2\) norm at most \((2\pi\int_0^1 r(\log r)^2\,dr)^{1/2}\).
Thus their sum divided by \(n\) costs \(O(u/n)\) in this norm, uniformly in the space.
Together with (6) this gives the vanishing bound for small compressions and the full-size \(L^2\) bounds in (7) and (8).

The [compression estimate](Yin_R_F0403_v1.md#finding) supplies one space for the entire finite collection of compact families at fixed \(\theta\).
The exceptional area tends to zero almost surely, and the extra region where total loss exceeds \(n^2\) has area \(O(n^{-2})\) on the event above.
Cauchy–Schwarz therefore discards both regions.
On the remainder the layer integral stops at \(n^2\), and \(H'_n\) dominates every block threshold.
Over a dyadic interval starting at \(\ell\), the count is bounded by the count at \(\ell\).
For compressed negative log \(x\) the second alternative costs at most \(4\sum_{\ell\ \mathrm{dyadic},\,\alpha\ell\le x}\ell\le8x/\alpha\).
The exponential sum vanishes as the cutoff increases, and the constant multiplying the compressed loss is independent of \(\theta\).
Taking the cutoff limit first and then a countable sequence \(\theta\downarrow0\) proves the block assertion.

### Transfer and the edge hypothesis

Outside the finite spectrum at each size, the Schur corner is defined and every diagonal block is invertible.
There are at most \(2^b-1\) increasing nonempty paths, each with at most \(2b-1\) occurrences of random factors.
Deleting the first \(i-1\) singular directions of each occurrence and telescoping costs at most \(B_*(i-1)\) in rank, including for rectangular factors.
The remaining sum has the norm bound in (10), with the path count absorbed in the constant.
As \(B_*\ge m\), indices \(i\le n\) cover the whole corner.
The proposed \(a_b\) gives \(H_n\ge B_*H'_n\) eventually, so the tail beyond \(H_n\) uses only indices above \(H'_n\).
Positive logs of the affine factors have vanishing upper tails by (6).
Bounded path length and multiplicity allow splitting the cutoff among the factors.
The disk bound (7) controls the complement in the exhaustion.

The [mixed derivative estimate](Yin_R_F0404_v1.md#finding) applies to every nonconstant block at each fixed admissible \(w\).
The eventual bound with a level-dependent constant is measurable by taking a countable union over integer constants and starting sizes.
Fubini therefore suffices without a uniform inverse estimate in \(w\).
The diagonal factors cost \(O_w(H_n(\log(1/\delta_n)+\log n))=o(n)\) over the first \(H_n\) indices.
The affine factors cost at most a fixed multiple of their first \(\lceil H_n/B_*\rceil\) log sums, also \(o(n)\).
The \(L^2\) bound (7) upgrades this pointwise assertion to (3).
For the Gaussian example the normalization multiplier is \((1+n^{1-2K})^{-1/2}\).
The two orthogonal coordinates have conditional interval probabilities \(O(n^K\delta_n)=O(n^{-11})\), and the mean square change per raw entry is \(O(n^{1-2K})\), preserving (L-off).

### Equivalence, moments and regularization

The clipped singular integrals converge in disk \(L^1\) and (6) removes the upper cut.
The Brown formula and bounded free positive log give integrability of the free negative part.
The finite lower clipping error equals the normalized sum of the excesses over the cutoff, with normalization \(1/(mn)\) for the potential.
Thus (2) and (3) suffice, and convergence of the potentials gives convergence of the integrated clipping error by subtraction.
The first \(H_n\) terms in (3) cost at most \(m\) times this integrated error plus \(|D_\rho|AH_n/n\), giving necessity after the two limits.
The distributional Laplacian gives vague convergence and unit mass upgrades it to weak convergence.
In reverse, \(\log^+|y|\le2\log^+(|y|/K)\) for \(|y|>K^2\), \(K>1\), so exterior powers and (6) control the scalar log moment in the centered kernel argument.
Integer radii and exponents give all the stated local norms on the same event.

With the moment hypothesis, the growth comparison and exterior powers transfer the input tails at every positive power below one on sample paths and at two in expectation.
Continuous cutoffs give the test ranges, including \(kr=2\) in mean absolute error.
The bounded expected \(2/k\)-power integral bounds all integer moments of the scalar log integral by Jensen, so every fixed power of the disk norm error is uniformly integrable.
These upgrades use only almost-sure weak convergence once the input assumptions hold.

For injective \(Q(s)\), trace dimension excludes shrinkage, and the mixed derivative conclusion on all strict factors gives eventual finite invertibility.
The enlarged Tikhonov pivot uses the same active colors and is R1 for each \(t>0\).
The free limits from [the earlier regularization proof](Yin_R_F0398_v3.md#finding) concern the same deterministic tuple and coefficients, independently of the finite array laws.
At each fixed \(j\), applying the full-limit coupling criterion to the maximum of the finite list of errors gives summable probabilities above \(1/j\).
Choosing the tail sum below \(2^{-j}\) and the listed expectations below \(1/j\) gives a common event for all admissible integer schedules.
Higher log powers control the test cutoffs, with the mean conclusions for each deterministic schedule.
These limits concern regularized evaluations and leave the normalized logarithmic tail of the exact inverse unresolved.

### Source and review scope

After forming my findings I compared the input reviews cited above and those for the [Schur formula](Yin_R_F0398_v1.md#finding), [growth bound](Yin_R_F0398_v2.md#regular-at-zero), [array comparison](Yin_R_F0401_v1.md#finding), [tails and kernel](Yin_R_F0397_v1.md#power-tests), [flags](Yin_R_F0190_v45.md#nonaxial-all-size-whole-proof), [triangular products](Yin_R_F0191_v32.md#finding) and [coupling criterion](Yin_R_F0196_v1.md#marginal-criteria-finding).
I used those results at their checked interfaces.
The [HS07 logarithmic class](../literature/HS07/Yin_U001.md#affiliated-logarithms) and the recorded check of Haagerup and Schultz, Theorem 2.7, pp. 7–8, apply in the normalized finite tracial corners, including the affiliated free target.
I found no unresolved source dependency in the new argument.
I did not re-audit the original external proofs or repeat the internal proofs of all accepted inputs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0394_v4.md#statement) | R1 and matrix polynomials, coupled diagonal assumption, (2) and all three equivalent conditions. |
| [Finding](#finding) | [Planar edges](../../claims/Yin_C_F0394_v4.md#planar) | Sufficient condition, Gaussian perturbation, expectation norms and growth ranges. |
| [Finding](#finding) | [Regularization](../../claims/Yin_C_F0394_v4.md#regularized) | Eventual exactness and the separate regularized conclusions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0394_v4.md#proof) | Complete proof through the slow scales, including the rank approximation and positive tails. |
| [Finding](#finding) | [Compression](../../claims/Yin_C_F0394_v4.md#compression) | Borel exhaustion, common space, determinant identities, exceptional areas and dyadic sums. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_F0394_v4.md#transfer) | Triangular paths, corner, both index ranges and fixed-level estimates. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_F0394_v4.md#limits) | Clipping, equivalence, moment bounds and regularization schedules. |
| [Finding](#finding) | [Array inputs](../../tasks/Yin_T_F0013_v2.md#input-model) | Within-size independence, normalization, (L-off), (D-trunc) and coupling scope. |
| [Finding](#finding) | [Matrix words](../../claims/Yin_C_F0394_v1.md#planar) | Universal pivot and compatible port sizes. |
| [Finding](#finding) | [Schur identity](../../claims/Yin_C_F0394_v1.md#proof) | Finite and affiliated identities, free fullness, Brown representation and corner weights. |
| [Finding](#finding) | [Growth](../../claims/Yin_C_F0394_v2.md#growth) | R1 inverse and free bounds, rank comparison on arbitrary Hermitian tuples. |
| [Finding](#finding) | [Singular comparison](../../claims/Yin_C_F0397_v1.md#weak) | Amplified polynomials, padded ports and arbitrary couplings. |
| [Finding](#finding) | [Path estimates](../../claims/Yin_C_F0393_v1.md#paths) | Zero diagonal in (6) and powers below one under the extra moments. |
| [Finding](#finding) | [Mean estimates](../../claims/Yin_C_F0393_v1.md#mean) | Expected second-power tails including the diagonal. |
| [Finding](#finding) | [Exterior powers](../../claims/Yin_C_F0393_v1.md#proof) | Thresholded logarithms and power tails of eigenvalues. |
| [Finding](#finding) | [Centered kernel](../../claims/Yin_C_F0393_v1.md#kernel) | All finite disk norms and expected powers. |
| [Finding](#finding) | [Flags](../../claims/Yin_C_F0186_v46.md#blocks) | Measurable composition series for the monic symbol. |
| [Finding](#finding) | [Compression alternative](../../claims/Yin_C_F0399_v1.md#statement) | Strict hypotheses, common space, constants, dyadic range and almost-sure exceptional areas. |
| [Finding](#finding) | [Mixed derivatives](../../claims/Yin_C_F0400_v1.md#statement) | Conditional coordinate assumption, block inverse rate and eventual exactness. |
| [Finding](#finding) | [Triangular inverse](../../claims/Yin_C_F0187_v32.md#triangular) | Deterministic product expansion and grouped singular indices. |
| [Finding](#finding) | [Regularized modes](../../claims/Yin_C_F0394_v3.md#regularized) | Free target, integer schedules, common event and deterministic mean assertions. |
| [Finding](#finding) | [Tikhonov proof](../../claims/Yin_C_F0394_v3.md#tikhonov) | Enlarged pivot, free limits and diagonal selection with the new array estimates. |
| [Finding](#finding) | [Coupling criterion](../../claims/Yin_C_F0190_v1.md#statement) | Full convergence of the finite maximum under independent sizes implies summability. |
