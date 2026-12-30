---
author: Yin
---
# Right relations for free products of cyclic function algebras

## Finding

On 2026-12-30T19:40 UTC an isolated agent for Yin independently checked the entire statement and argument of C2598 v1, including the matrix and substitution consequences.
The reviewer had no part in developing the proof and received the fixed mathematical text, the direct C406 v2 input and the A0006 v2 contract without prior findings or development discussion.
The argument establishes injectivity and all stated consequences for every nonempty finite basis, including rank one.

For \(H=\{e\}\) in C406 v2 the coefficient ring is \(\mathbb C\), the sole nonzero scalar projection is the identity and \(b_G(H)=1\).
Thus the direction from bounded membership in \(R_\Delta\) to (2) there bounds the ordinary ranks of all finite blocks by some \(h\) for the given \(x\).
For first letter \(s\) of \(w\), the column at \(w^{-1}\) retains precisely the rows \(g\) for which \(gw\) is reduced.
An independent finite list has an invertible Gram matrix, hence the same holds on sufficiently many rows by entrywise convergence.
Consequently the joint column space has dimension at most \(2dh\).
Formula (5) there gives \(x_{as^n b}=(D_s^{n-1}V_{sb})(a)\) for every admissible pair \(a,b\), including empty words.
The characteristic polynomial \(q_s\) therefore works simultaneously for every such pair, with \(q_s=1\) on the zero space.

For each fixed coset, the support of \(Y\) prevents cancellation on the left of the nonzero power, and the representative prevents it on the right.
The convolution sum is absolutely bounded by \(\|Y\|_2\|x\|_2\), so each finite recurrence passes through the sum.
With \(s=u_i\), the product \(q_s(z^{-1})q_{s^{-1}}(z)\) kills both tails, leaving a Laurent polynomial even if the coefficient at zero is unrestricted.
This proves rationality almost everywhere.
Centered Fejér sums preserve the missing constant coefficient and have uniformly bounded norms, so telescoping in trace \(L^2\) preserves the asserted support of every finite alternating product.

For a shortest prefix \(g\), any distinct competing prefix \(g'\) leaves a nonempty suffix of \(g'\) after cancellation in \(g^{-1}g'\).
Its final axis differs from the next factor's axis, which also handles the case where the initial \(i\)-power exhausts that reduced word.
With equal prefixes, an uncollected first factor already starts off axis \(i\).
Thus all uncollected terms and all scalar corrections contribute rational functions after projection.
Clearing finitely many denominators preserves independence of \(1,f_{i,t}\) because a nonzero Laurent polynomial vanishes on a null set.
Left linearity over the cyclic algebra separates each \(t\), and the cosets recover every Fourier coefficient of its resulting bounded operator.
Vanishing follows from faithfulness of the group trace.

Only finitely many basis elements occur in each expansion, even for infinite \(I_i\).
Merging adjacent factors on one axis cannot increase the number of nonpolynomial factors in a summand.
Both the separated relation for each \(t\) and the residual relation after left multiplication and subtraction decrease the count at the largest depth being replaced, with no increase at higher depths.
This justifies both inductions at the fixed initial depth bound.
Depth zero reduces by balancing to \(1\otimes y\) with \(y=0\) in \(R_\Delta\).
For the affiliated column \(X=(x_j)_j\), the inverse \(b=(1+X^*X)^{-1}\) belongs to the regular closure and \(\|Xb\|\le 1/2\) by polar decomposition.
Right multiplication by \(b\) is invertible on the tensor product, so the bounded case suffices.

Agreement on each Laurent algebra gives agreement on the group algebra and hence a balanced map for every stated target.
Applying it entrywise to the row and column pairings preserves the relations with the prescribed image of the right matrix.
Positive measure gives uniqueness on each cell, and orthogonality and commutation with the corresponding generator give multiplicativity within that axis.
The free product imposes no commutation across axes.
For odd positive \(r\) the two sign cells give the two polynomial values, with one consistent selection per generator on the left.
This gives no substitution rule for arbitrarily interspersed rational factors.

The substantive input is the finite rank implication of C406 v2 and its column formula.
I checked their use at the cited specialization, taking that implication as established without reauditing the earlier results behind it.
I found no missing substantive source for the remaining deductions and treated the discovery comparison as background.
This review establishes no determinant bound or divergence under A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2598 v1 statement](../../claims/Yin_C_A2598_v1.md#statement) | All hypotheses, tensor injectivity, matrix relations and substitutions. |
| [Finding](#finding) | [C2598 v1 argument](../../claims/Yin_C_A2598_v1.md#argument) | Whole proof from the uniform recurrence through the change of target. |
| [Finding](#finding) | [C406 v2 bound](../../claims/Yin_C_A0406_v2.md#a-bound-using-only-invariant-central-cuts) | Crossing orientation and finite blocks in (2). |
| [Finding](#finding) | [C406 v2 group assertion](../../claims/Yin_C_A0406_v2.md#the-group-and-the-uniform-length-bound) | Bounded membership implies the rank bound for trivial coefficient group. |
| [Finding](#finding) | [C406 v2 columns](../../claims/Yin_C_A0406_v2.md#suffixes-and-observation-at-short-words) | Scalar column and terminal deletion identities in (5). |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison of scope with the determinant questions only. |
