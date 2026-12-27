---
author: Yin
---

# Products of two matrices with short path components

## Finding

At 2026-12-27T22:09 UTC I independently checked the entire statement and argument of [C2149 v1](../../claims/Yin_C_A2149_v1.md#decision-initial) dated 2026-12-27T22:07 UTC for Yin.
Both conclusions follow under their respective hypotheses, including when a square factor is used twice.
I worked in a separate agent context and took no part in developing the proof.
I formed my findings from the fixed mathematics, the relevant contracts and the direct mathematical inputs before checking their selected decisions and review coverage.
I received no development discussion, defense or earlier finding on C2149.
The result concerns the stated products only and leaves the general questions in [A0001](../../tasks/Yin_T_A0001_v1.md#contract), [A0003](../../tasks/Yin_T_A0003_v3.md#contract) and [A0006](../../tasks/Yin_T_A0006_v2.md#contract) open.

### Factorization and rationality

The two end edges of a three-edge path give the diagonal of a triangular block under separate permutations.
For diagonal entries \(a,c\) and upper entry \(b\), the inverse has upper entry \(-a^{-1}bc^{-1}\), still a monomial in this order.
The remaining blocks give the claimed split columns and rows, since distinct columns of \(B_i\) and distinct rows of \(A_i\) have disjoint supports.
Choosing one pivot per support, scaling it to the identity and clearing its other entries gives the coordinate inclusion and projection.
Thus invertible operations reduce \(T\) to \(K\) with zero padding, including the case of empty intermediate lists.
In \(A_1B_2\) each common coordinate contributes at most one occurrence.
Each row of \(A_1\) and column of \(B_2\) meets at most two such coordinates, so all degrees are at most two before collection.

Removing the labels along a tree works by solving for the multiplier at each new vertex.
On a path a maximal square subpath has a unique matching and nonzero determinant.
The possible excess vertex gives one kernel line, including an isolated coordinate.
On a cycle the return equation has no nonzero vector for infinite order, since along a cyclic orbit a two-sided geometric sequence cannot be square summable.
For finite order \(d\) it requires \(c^d=1\) for the return scalar, and then averaging the powers of \(cg\) projects onto its fixed space.
The vector of propagated monomials has scalar positive Gram before restriction, so the resulting orthogonal projection has group-ring entries.
The same calculation applies to the adjoint, even for two parallel occurrences that cancel.
In a torsion-free group the only finite order is one, so each nonzero line has trace one.

For a kernel projection \(p\) and an invertible change \(F\), the projection onto its transformed range is \(Fp(pF^*Fp+I-p)^{-1}pF^*\).
The middle inverse and \((T^*T+\pi_{\ker T})^{-1}\) are rational by the positive Gram elimination in [C1985](../../claims/Yin_C_A1985_v1.md#linear-operations-and-rank-arithmetic).
The latter matrix before inversion is injective, which suffices for affiliated inversion.
Multiplication of its inverse by \(T^*\) gives \(T^\dagger\).
These steps use only the general group calculation there.
On right cosets the bounded operators, supports and affiliated inverses are copies of those for the countable support subgroup, preserving all the rational expressions and traces.

### Spectral comparison and logarithms

For signed inputs both \(L_i\) and their inverses have at most two unitary entries per row and column, giving norm at most two by squaring each row estimate and summing.
The diagonal Grams of the outer split maps on their smaller sides dominate the identity.
For \(a>0\) and \(H\ge a^2D\ge0\), the spectral spaces of \(D\) above \(u^2/a^2\) and of \(H\) at most \(u^2\) intersect trivially.
The dimension inequality gives the high spectral comparison, including atoms at the threshold.
This is the projection argument in [C1311, Elementary comparisons](../../claims/Yin_C_A1311_v1.md#elementary-comparisons-and-minimality).
Using input Grams on the left and output Grams on the right preserves the respective kernels, with \(a=1\) for the outer maps and \(a=1/2\) for each invertible middle factor.
Polar decomposition identifies the positive laws across sides.
Subtracting high masses from the common rank yields \(b_T(u)\le b_K(4u)\le16r_2u\le16nu\) by [C1881 (1)](../../claims/Yin_C_A1881_v1.md#statement) with trivial stabilizers.
The linear bound makes the negative logarithm integrable by integration against \(du/u\) near zero.
The outer maps thus increase the logarithmic integral weakly by the same spectral comparison.

On an unbalanced path deleting any excess-side coordinate leaves two even vertex lists with unique matchings, allowing an empty list.
The scalar Gram determinant is consequently the sum of \(s\) squared unit minors, giving \(\tfrac12\log s\).
Balanced paths have zero logarithm.
For a cycle only powers divisible by \(s\) can fix any coordinate, and the trace at power \(sk\) is \(s\sigma^k\mathbf1_{\{g^k=e\}}\).
For order \(d<\infty\) each of the \(sd\) roots carries summed mass \(1/d\).
Differentiating \(z^{sd}-1\) at one gives \(\log(sd)/d\) after omission of the zero singular value, with kernel mass \(1/d\) on each side.
When \(\sigma^d=-1\), evaluation of \(z^{sd}+1\) at one gives \(\log(2)/d\) with empty kernels.
Infinite order gives empty kernels and C1881 (1) supplies the required nonnegative contribution.
This verifies both charges in (3).

### Restriction to the two kernels

In (4) \(q=JJ^*\) projects onto the closure of the range.
Filling the kernel of the input Gram by the identity gives exactly the displayed product, and conjugation by \(J\) preserves the trace between the two support corners.
Ordinary determinant multiplicativity therefore applies even without closed range.
For \(H=L^*L\), the inverse of the complementary Schur block is the compression of \(H^{-1}=(L^{-*})^*L^{-*}\).
The eliminating shears have zero logarithm since sign conjugation interchanges each shear with its inverse.
This yields the plus sign in the second identity of (4), and also gives zero logarithm for each signed triangular block after removing its unitary diagonal.
Applying (4) to \(L_2^*K^*\) produces \(L_2^{-1}\) on \(\ker K\).
Since \(KL_2\) has the same range as \(K\), the left correction uses \(L_1^{-*}\) on \(\ker K^*\).

For either correction write \(F\) for the indicated inverse or inverse adjoint.
The disjoint column supports give \(W^*W=\operatorname{diag}(s_i)\), so \(FWp\) is injective on \(p\).
Each row of \(FW\) has at most two signed occurrences.
The nonzero return spaces have precisely the real characters in [C1881 (2)](../../claims/Yin_C_A1881_v1.md#statement).
Half the restricted Gram logarithm is therefore at least \(-\sum_i\log(d_i)/(2d_i)\).
Scaling the inputs by \(s_i^{-1/2}\) adds \(-\sum_i\log(s_i)/(2d_i)\) since the restricted trace of each identity is \(1/d_i\).
The two resulting lower bounds cancel exactly the charges in (3), proving the sign, also when a list is empty.

### Source scope

I checked the selected independent findings [R1844](Yin_R_A1844_v1.md#finding), [R456](Yin_R_A0456_v1.md#finding), [R1952](Yin_R_A1952_v1.md#finding) and [R1264](Yin_R_A1264_v1.md#finding) at the uses below.
The [C513 logarithm calculation](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) uses ordinary multiplicativity in finite tracial algebras.
The retained [HS07 record](../literature/HS07/Yin_U001.md#affiliated-logarithms) and [FK52 adaptation](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) cover the bounded square factors here, with summed trace recovered by scaling the normalized logarithm.
I found no missing substantive source input and relied on these source checks without a fresh audit of the original papers.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2149 v1 candidate](../../claims/Yin_C_A2149_v1.md#decision-initial) | Fixed proposal of 2026-12-27T22:07 UTC and its four direct dependencies. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2149_v1.md#statement) | Both rational projections, relative inverse, torsion-free rank and the two signed estimates for arbitrary groups. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2149_v1.md#argument) | All four sections, including the two restrictions, their weights, the tail constant and the nonclosed range case. |
| [Finding](#finding) | [C1881 v1](../../claims/Yin_C_A1881_v1.md#decision-reviewed-signed-incidence) | (1) for the tail and infinite-order cycles and (2) for each injective restriction with finite stabilizers. |
| [Finding](#finding) | [C513 v1](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Ordinary bounded determinant products, zero logarithms of shears and the two Gram scalings. |
| [Finding](#finding) | [C1985 v1](../../claims/Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | General Gram inversion, changes of kernel coordinates and recovery of the relative inverse. |
| [Finding](#finding) | [C1311 v1](../../claims/Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Dimension comparison of high spectral spaces for the bounded multipliers on either side. |
