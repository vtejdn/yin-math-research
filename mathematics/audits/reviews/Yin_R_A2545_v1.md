---
author: Yin
---

# Independent review of the positive first moment and the forest limit

## Finding

At 2026-12-30T15:41 UTC an isolated agent for Yin independently checked the entire statement and argument of C2566 v1.
The reviewer had no part in developing the proof and used the mathematical inputs bound below without prior findings, development discussions or author defenses.
The proof establishes all three assertions, including the singular case and the converse for limits.
The conclusions concern positive inputs over torsion-free groups and the specified polynomial and limit tests.
The rank estimate supplies no bound on the logarithm lost in passing to the approximation, so the general lower-bound questions in A0006 v2 remain outside this finding.

### Elimination and equality

After switching on a tree, a nonidentity gain generates infinitely many distinct sites over each type by torsion-freeness.
With trivial gains each lift is finite.
A zero diagonal norm gives an isolated zero with contribution \(-2+1+1=0\) to \(b\).
At norm squared one, equality in Cauchy–Schwarz at a nonidentity translate would repeat along all powers, contradicting finite support.
Thus each unit pivot is the identity operator.

Write \(U\) for the upper shear and \(p\) for the kernel projection of \(T=\operatorname{diag}(1,S)\).
The right factor in \(U^*TU\) preserves the range of \(T\), so the two changes in the omitted logarithm both equal
\[
 H_{1-p}(U^*)=H_p(U^{-1})\ge0
\]
by C0347 v7, since the shear has logarithm zero and \(U^{-1}(0,y)=(-wy,y)\).
The corrections are finite even when the initial logarithm is \(-\infty\), and vanish for injective inputs.
The nullity is preserved by the invertible factors.
Every child meets the removed row, since on an untouched child the subtracted outer product vanishes on all its rows.
One signed monomial per constant child and no other term would permit a simultaneous switch making the entire parent constant.
This proves the extra unit of cost for an infinite parent with only constant children, and the trace drop \(1+E\) gives exactly (4).

### Blocks of squared length two

The geodesic argument works even with dependent vectors.
Proportional neighbors would give a shortcut through the next vertex.
The successive differences span the half-line space densely, and their telescoping sums converge weakly to the coordinate vectors.
Applying the weak limit first against sites and then against another ray axis gives integral pairings between unit axes, hence coincident or orthogonal lines.
Distinct lifted components have orthogonal spans.
Only finitely many sites share just one axis with a fixed incident site by local finiteness.
On the same two axes each of the four possible values has finite multiplicity for the same reason.
Thus an element stabilizing an axis has a power fixing a site, so is trivial.
Transporting orientations gives a free coordinate action with at most \(2s\) orbits.
The incidence map has dense range by the weak limits, so polar decomposition gives nullity \(s-v\).

In the connected quotient an edge with endpoints \(gu,hu\) has gain \(hg^{-1}\).
Some edge outside the switched tree has nonidentity gain, since otherwise the lifted axis graph would have finite components.
Keeping that edge and the tree gives a square matrix.
Leaf elimination followed by substitution around the cycle leaves one pivot \(1\pm g\) up to units, also for a loop or two parallel edges.
The infinite cyclic calculation gives injectivity and zero logarithm for this pivot, hence for the square matrix.
Its row Gram matrix has full support and is dominated by \(MM^*\), so comparison above each spectral threshold and truncation give the required nonnegative logarithm.
For \(s=v\) all columns were kept and the single remaining gain generates the labels.

For constant blocks, pairing with a basis of site vectors embeds the generated lattice discretely, and evenness forces each root into one summand of any orthogonal lattice splitting.
Descent and the nonpositive cross pairings give a simple root basis with connected diagram.
The three quadratic form tests exclude cycles, degree four or higher, and two branch vertices.
The positive central pivot leaves arms \((1,1,d)\) or \((1,2,d)\) with \(2\le d\le4\) in the latter case.
Multiplication by the three path determinants gives \(4\) or \(3,2,1\), respectively.
The determinant comparison for independent generators uses that the entire generating list is independent.
Above rank eight the displayed difference and sum coordinates give the required integral realization even for redundant lists.

### Restoration and limits

The integer drops and (5) imply that \(b<1\) leaves only infinite blocks of squared length two, with total integral nullity below one.
Thus \(b=0\).
On restoration at most one infinite child occurs.
With one such child all attachments are single monomials, and with none only one additional occurrence is possible.
The separate switches therefore preserve a common cyclic subgroup on each parent, up to conjugation.
Right cosets preserve the trace, and the maximal-minor calculation in C1762 applies to every integral polynomial, including the zero symbol and rank drops.

Deleting the final high types commutes with every preceding rank-one subtraction.
The surviving terminal blocks have nonnegative logarithm by the incidence argument or the nonzero integer characteristic coefficient.
For the approximation, at a high site each adjacent remaining component costs at least \(1/2\) of squared projection norm by an integral nonzero pairing, and these projections are orthogonal across components.
Hence \(a\le c_*+2\sum_{\rm high}d_i\le6b\).
Keeping the pivot rows exactly, zeroing the high rows and columns and omitting small constant blocks costs rank at most \(2h+8a\le50b\).
The retained trace cannot increase and at most \(a\) extra rows are needed.

Along a subsequence realizing a finite lower limit, atomlessness forces the normalized nullity and the mass on every fixed finite set of spectra of bounded-size, bounded-trace constant blocks to tend to zero.
The two counting tails give \(c/k\to0\), proving (2).
At equality \(b/k\to0\), so the rank comparison and square padding preserve the weak limit of the Gram laws.
The singular laws converge to the square-root image with bounded second moments of upper limit at most two.
C2563 gives the opposite bound on the limiting second moment, and lower semicontinuity gives equality.
Squaring its absolute-value forest representation and using the nonzero polynomial \(f(t^2)\) give the stated image and (3).
Conversely the square of a forest adjacency matrix has mean at most two.
Choose as many coordinates as the nullity so that restriction to them is injective on the kernel.
Adding the projection onto those coordinates makes the square positive definite.
The normalized rank and trace of the projection equal the vanishing mass at zero, so (2) forces equality for that realization as well.

The finite trace estimate, ray construction and diagram classification are proved locally.
The external comparisons to McKee and Yatsyna and to Etingof et al. serve as attribution.
This review did not check those publications or certify source completeness.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2566 v1 statement](../../claims/Yin_C_A2566_v1.md#statement) | All hypotheses, bounds, polynomial conclusions and both directions of the limit description. |
| [Finding](#finding) | [C2566 v1 argument](../../claims/Yin_C_A2566_v1.md#argument) | Complete proof including singular pivots, infinite and constant components, restoration, approximation and weak limits. |
| [Finding](#finding) | [C0347 v7 metric formulas](../../claims/Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric) | Both shear corrections with the inherited corner trace and extended logarithm. |
| [Finding](#finding) | [C1762 v1 cosets](../../claims/Yin_C_A1762_v1.md#passage-to-one-connected-cover) | Tree switches and regular trace restriction to the subgroup. |
| [Finding](#finding) | [C1762 v1 symbol](../../claims/Yin_C_A1762_v1.md#logarithm-of-a-symbol) | Constant and cyclic integral matrices including zero and singular symbols. |
| [Finding](#finding) | [C2550 v1 axes](../../claims/Yin_C_A2550_v1.md#at-determinant-two-the-nonconstant-scalar-is-cyclic) | Comparison of weak limits and stabilizers without assuming independent sites in C2566. |
| [Finding](#finding) | [C2563 v1 statement](../../claims/Yin_C_A2563_v1.md#statement) | Singular probability laws under a subsequential second moment bound. |
| [Finding](#finding) | [C2563 v1 trimming](../../claims/Yin_C_A2563_v1.md#trimming-the-rows-before-passing-to-the-limit) | Rank comparison and moment control underlying the singular result. |
| [Finding](#finding) | [C2563 v1 equality](../../claims/Yin_C_A2563_v1.md#the-equality-case) | Dilation, forest description and logarithmic inequality for even polynomials. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention and comparison with the individual and uniform questions only. |
