---
author: Yin
---

# Independent review of the tensor product error and its realization by powers of a single shift

## Finding

At 2027-01-02T02:16 UTC an isolated agent for Yin, uninvolved in developing the proof, checked the full statement and argument of C3004 v1.
The initial inputs were the fixed claim, the A0006 v2 contract and the specified mathematical sources.
No prior findings, assessments, development discussion or author defenses were consulted.
I find the claim proved on the stated inputs.

### The optimum over arbitrary ordinary tuples

The identity tuple makes every distance finite.
For tuples of sizes \(a,b\), direct sums of \(r,t\) copies give weight \(ra/(ra+tb)\) in every coordinate, dense in \([0,1]\) as the multiplicities vary.
Thus [C3002's direct sum argument](../../claims/Yin_C_A3002_v1.md#one-signed-comparison) gives convexity also for the uncentered closure.
Scaling every approximating tuple by \(e^{2b'}\) translates its volume vector by \(b'\mathbf 1\), so the closure is invariant under constant translations.
For \(0<e<E\) the compact cube and closed convex set have a nearest pair \(u,v\) in Euclidean distance, with \(u\) in the cube.
For \(l=(u-v)/\|u-v\|_1\), the two segment derivatives give
\[
 \sup_{y\in\mathcal C} l\cdot y=l\cdot v<l\cdot u=l\cdot x-e .
\]
Finiteness on the left forces \(l\cdot\mathbf 1=0\).
Hence \(2l^\pm\) are probability laws with a gap of at least \(2e\) on every error vector.
For \(E=0\) equal laws suffice, including for a singleton test set.

On a product law the mixture factors, so the logarithm is the sum of the factor logarithms on separate tensor coordinates and the probability trace preserves each summand.
Fixing every marginal except \(p_j\) leaves the ordinary mixture linear in \(p_j\) with coefficients that are convex combinations of positive definite matrices in the original common dimension.
The separating laws therefore apply for every conditioning, even when the multi-index matrices have no tensor structure.
The other regular terms cancel.
Changing marginals one at a time gives a difference of expected errors at least \(2\sum_j e_j\), bounded above by twice the maximum absolute error.
Taking \(e_j\uparrow E_j\) where positive and tensoring separate near-minimizers for the reverse bound proves (2) without assuming attainment.

### Fixed group, powers and costs

[C3003 (1)](../../claims/Yin_C_A3003_v1.md#a-scalar-word-independent-of-the-period) cancels the [uniform reference](../../claims/Yin_C_A3002_v1.md#the-comparison-at-one-position) and gives \(\alpha\ge\eta/2\) on the union of the two finite supports.
Each tested law there is a strictly positive rational probability vector.
The interval of sites from \(1-m\) to \(B-1\) injects in every chosen cycle, so all factors have the same tested laws and scalar costs.
The recursion for \(L_j\) gives computable pairwise coprime lengths exceeding \(m\).
The summand presentations, cross commutations and shift action are enumerable, and projection to \(\mathbb Z\) puts every torsion element in the torsion-free base.
Thus [C2964](../../claims/Yin_C_A2964_v1.md#a-single-presentation) applies to the whole countable group, including the shift, before \(d\) is chosen.
Appending the exponent preserves injectivity and gives a shift of infinite order in the fixed finitely presented torsion-free group.

Right cosets preserve the regular norm and trace on the embedded finite direct product.
Distinct choices of support elements remain distinct, giving coefficient sum \(C^d\), while tensoring gives norm \(R^d\) and lower bound \(2^d I\), with \(C\ge R\ge2\) by the triangle inequality for regular unitaries.
The product of all moduli other than \(L_j\) is invertible modulo \(L_j\), giving the simultaneous residue representatives in the stated interval.
These are distinct since \(i_j<L_j\), send the zero index to zero and act by the required conjugations \(s^{-i_j}Y^2s^{i_j}\) in each factor.
Thus (2) gives exactly (3).
In scalar size the contract trace has mass one and \(|Y_d|=Y_d\), so \(\mathcal P_G(Y_d)\ge d\log2\).

For each distinct pair the relative exponent is nonzero.
The [irrational rotation assignment](../../claims/Yin_C_A3000_v1.md#passing-to-two-relative-matrices) on the second coordinate respects every finite table exactly and no positive power of its relative rotation is the identity.
Its constant sequence excludes every finite order in [C2966](../../claims/Yin_C_A2966_v1.md#a-finite-table-and-the-order-seen-by-ordinary-matrices).
The sum dominates \(2\cdot4^d I\).
Taking the first conjugated scalar and the relative shift supplies [C2972](../../claims/Yin_C_A2972_v1.md#all-binary-tensor-mixtures) separately at each fixed [spectral precision](../../claims/Yin_C_A2966_v1.md#the-two-differences), with the power-of-two scale of that input.
No common selection for different pairs or precisions follows.

### Enlarged lists, regularization and constant paths

For any fixed enlarged competitor, the finite positive lower bounds give continuity at the face supported on the selected powers.
The supremum over interior weights therefore controls the tests on that face.
A prescribed difference of reference volumes is a constant absorbed by scaling the restricted competitor.
The identity tuple gives the stated upper bounds since all original volumes and references belong to \([d\log2,d\log R]\).
Both logarithmic growth comparisons follow from the exact costs above.

For every real \(c\ge R^d\) the regularizing summand lies between zero and \(I\), so all mixtures increase by at most a factor \(1+4^{-d}\) in positive order.
Trace logarithm is monotone since its derivative along \(H+tD>0\) for \(D\ge0\) is \(\tau((H+tD)^{-1}D)\ge0\) by cyclicity, as in [C1192](../../claims/Yin_C_A1192_v1.md#expansion-in-a-positive-direction).
The resulting uniform volume change \(\delta_d=\tfrac12\log(1+4^{-d})\) bounds the change of the infimum in either direction.

In (4) the product term has already been divided by \(N\) through tensor additivity.
All constant-path coefficients range from \(\beta^d\) to one, so the two sums at any two tests compare in both directions within \(\beta^{-d}\), independently of matrix conditioning and dimension.
Freezing both subtractions at one test costs at most \(d\log(1/\beta)/N\) in the error.
Scaling absorbs the frozen difference.
Taking \(\delta_d\le\alpha d/4\) and \(N\ge4\log(1/\beta)/\alpha\) gives independent thresholds for the lower bound.
Both regular terms lie in \([0,\tfrac12\log(R^{2d}+1)]\) even after regularization, so the identity tuple suffices for the upper bound.

### Sources and limits

The cited fixed results supply the uses checked above.
[C2974](../../claims/Yin_C_A2974_v1.md#error-for-all-weights-at-once) provides the binary comparison for context only.
Formula (4) subtracts the constant-path volume on both sides for the full list.
I found no missing source for the new deductions and did not re-audit the upstream proofs or their external literature.
This construction uses simultaneous tests with a growing number of letters and resolves neither determinant lower-bound question of A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3004 v1 statement](../../claims/Yin_C_A3004_v1.md#statement) | All hypotheses and conclusions, including quantifiers, normalizations and limits. |
| [Finding](#finding) | [C3004 v1 argument](../../claims/Yin_C_A3004_v1.md#argument) | Entire proof and applicability of the fixed inputs identified above. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Scalar determinant convention, coefficient sum and scope of the comparison only. |
