---
author: Yin
---
# Single site rates and comparison under changes to the observed set

## Finding

On 2026-12-24T11:06 UTC I independently checked the entire [initial submission of C1636](../../claims/Yin_C_A1636_v1.md#decision-initial) for Yin.
As a separate agent I had no role in developing the argument.
I received the fixed proposal and consulted its mathematical inputs at the cited scope, without development discussions, defenses or earlier findings on this proposal.
**The proof establishes (1) and (2) for both signs, including arbitrary countable exteriors.**
I found no gap requiring a correction.

### Finite comparison and selection

The three squared component operators of the dilation sum to the identity, and the two coordinate projections compress in the same basis to the two ordered kernels.
Restriction preserves increasing events by taking their inverse images.
For a projection the expected cardinality and the vanishing larger minors force the rank as the sample size, so the Gram determinants give the exact squared wedge coordinates, including degree zero.
In the one-dimensional enlargement, \(DUD\xi=UD\xi\) by upward closure and \(U^*U\xi=\xi\) by orthogonality of the added vector.
These justify the displayed inner product identity even when \(D\xi=0\).

The positive margin permits a small positive perturbation, so the derivative pairs nonnegatively with every increasing indicator.
Pairing with cardinality bounds every nonnegative edge vector over a bounded set of divergences in the sum norm.
This proves closedness of the cone and bounds the minimizers, while the dual inequalities are exactly monotonicity on the cube.
Constants pair to zero, so decomposition by upper level sets validates the separation argument.

For a convergent subsequence of minimizers with limit \(w\), the competitor correction \(\alpha(z-w)\) preserves divergence and leaves a positive limit on each positive coordinate of \(w\) for \(0<\alpha<1\).
Off that support it can only increase a coordinate.
Passing first along the subsequence and then to \(\alpha\uparrow1\) proves optimality, hence continuity by uniqueness.
On the positive support, orthogonality to the restricted nullspace fixes a linear solution on the image.
Along any segment the finitely many extended solutions can switch only at isolated coincidences after identical restrictions are merged.
Summing over the resulting subsegments gives a uniform Lipschitz constant depending only on the cube size.
Uniqueness also gives permutation covariance.

Testing on the \(y\)-bit gives total edge mass \(|v_y|^2\), so all edges at a zero coordinate of \(v\) carry zero mass.
Reversing an edge and dividing by the probability of its new start negates the divergence and preserves this mass.
The successive predictor bounds with \(r=1-2\delta\) give \(p_S\ge\delta^{|B|}\).
Thus the polynomial probabilities and derivatives on bounded data yield uniform bounds and Lipschitz rates for each fixed pattern.

### Conditioning and comparison

The finite determinant and predictor arguments in C1631 use only the compressed positive contraction and a finite observation order.
In C1634 (2) the signs of prescribed zero columns cancel in the ratio, giving precisely (3).
These steps need no group invariance.
After the sign change the geometric series has ratio in norm at most \(1-2\delta\) on every observed subspace.
This gives uniform inverse bounds and strong convergence along finite exhaustions for every pattern.
The finite probabilities therefore converge pointwise, and the increasing information spaces identify the limits as conditional probabilities almost surely.
Compressing to an arbitrary unobserved unit vector together with the observations preserves the margins before conditioning and gives its conditional quadratic form by the scalar predictor afterward.
This verifies the two operator bounds needed for successive elimination, including at exceptional patterns.

The perturbation leaves the exterior law fixed and adds exactly \(t\sigma vv^*\) to the final block.
Uniformly bounded polynomial derivatives near zero justify differentiation under the exterior integral.
The edge masses give the asserted means even conditionally on that exterior.
Finite exhaustion gives measurable block entries, and the inverse formula is independent of the enumeration.
Compression to a finite test set replaces \(v\) by its restriction, giving zero derivative when the restricted block is empty.

For matching block bits, the common first conditioning commutes with restriction to \(F\) because its eliminated coordinates all belong to \(F\).
Each remaining correction is bounded by \(\delta^{-1}\|L_{DB}\|^2\), also for \(D\cap F\) by compression.
The \(D,B\) block of the inverse identity gives the claimed expression for \(L_{DB}\).
The two outside factors have norm at most \(1-\delta\), since \(G(\omega)_{BB}^{-1}\) is the last conditional kernel minus the prescribed zero projection on \(B\).
Thus the difference of the two final kernels is bounded by
\[
  2\delta^{-1}\sum_{b\in B}\sum_{z\in D}|G(\omega)_{zb}|^2 .
\]
This covers infinite \(D\) and gives equality of the rates when \(D\) is empty and the block bits agree.
The fixed-pattern Lipschitz estimate now gives (2), with boundedness covering unequal block bits.
The full inverse and its adjoint have norm at most \(\delta^{-1}\), which gives both square sum bounds.

### Sources and limits

I checked the exterior power attribution against Lyons, arXiv v4, Lemma 6.1 and Theorem 6.2 on pp. 17–18, and the finite comparison against Lyons and Thom, arXiv v2, Theorem 2.1 on p. 5.
The first concerns nested subspaces and the second covers ordered positive contractions on a finite set.
Both match the uses here and the proof supplies the comparison locally.
This finding covers the rate construction and its estimates only, with no conclusion about a coupling of processes or completion of a larger task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1636_v1.md#statement) | Both signed derivatives, means, covariance, boundedness, finite restrictions, comparison and square sums. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1636_v1.md#argument) | Full finite comparison, flow selection, conditional construction, differentiation and one-sided estimate. |
| [Finding](#finding) | [C1631](../../claims/Yin_C_A1631_v1.md#decision-reviewed-determinantal-entropy) | Pattern probabilities, positive predictor bounds and convergence of conditional expectations. |
| [Finding](#finding) | [C1634](../../claims/Yin_C_A1634_v1.md#decision-reviewed-entropy-rigidity) | Formula (2) for conditioning by block elimination, including finite exhaustion. |
| [Finding](#finding) | [Lyons](../literature/Lyo03/readme.md#yin) | Exterior power method for nested finite projection ranges. |
| [Finding](#finding) | [Lyons and Thom](../literature/LT16/readme.md#yin) | Finite positive contraction comparison in Theorem 2.1. |
