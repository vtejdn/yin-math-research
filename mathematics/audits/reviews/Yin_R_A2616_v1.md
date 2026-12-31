---
author: Yin
---
# Extreme magnetic coefficients and the logarithm on graph covers

## Finding

At 2026-12-31T00:10 UTC I independently reviewed the full [statement](../../claims/Yin_C_A2634_v1.md#statement) and [argument](../../claims/Yin_C_A2634_v1.md#argument) of C2634 v1.
I was an isolated agent with no role in developing the proof.
I received the fixed mathematical inputs, the Task contract and the applicable rules without prior findings on this argument or proposer discussion.
I find the argument valid for all three assertions and the application to normal covers.

### Generic rank and its upper bound

On a maximal minor chart, the coordinates of a rational kernel basis determine the support outside finitely many polynomial zero sets.
A linear combination nonzero on the whole support extends smoothly with fixed coefficients.
The derivative in the angle of \(x_e\) pairs with this vector to give \(-2\operatorname{Im}(\overline{v_i}w_ex_ev_j)=0\), including on a loop.
On a simple cycle of the support, the vector coordinates contribute a strictly positive product of squared moduli.
The remaining product is real only on a null set of phases, even for a loop or a two-edge cycle.
Thus the generic support induces a forest.

After the tree gauges, the antisymmetric edge quantities have zero divergence by the two kernel equations.
Leaf removal and the absence of zero coordinates give exactly one null line per tree, also for a singleton.
In each boundary minor the chosen boundary variables identify the matching and the individual edges, independently of the tree monomials.
If a maximum matching misses a row, its alternating search reaches a nonempty set of columns because every boundary row has a neighbor.
The reached rows involve only these columns and the matched edges give full column rank on them.
This contradicts a kernel vector nonzero on every tree.
The scalar nullity is therefore \(m-r\).
In every unitary evaluation the same tree gauges use unitary words, and the map from the \(m\) null lines tensored with the coefficient space into the \(r\) boundary coordinates has rank at most \(r\) by polar decomposition.
This proves the upper bound without (2), including empty support.

### Constant determinant

If an inverse diagonal vanishes identically, the deletion has rank exactly \(n-2\) by its zero cofactor and the two possible lost dimensions.
Its null vector would extend by zero if the deleted vertex missed the support.
Restoring that boundary row therefore gives a square \(D\).
The row and column orders \((1,3,4,2)\) and \((2,3,4,1)\) in (5) give lower triangular form with diagonal \(D^*,T,B',D\) and net permutation sign \((-1)^m\).
The scalar determinant identity forces each factor to have zero width in every variable, and selfadjointness forces the exponent of \(\det B'\) to be zero.
The single monomial in \(\det D\) gives a unique perfect matching with edge choices.
A second edge on a matched pair or a directed cycle among distinct matched pairs would violate uniqueness.
Triangular substitution thus uses only inverses of nonzero scalar multiples of unitary words.
The strictly smaller \(B'\) falls under induction, with the empty case allowed.

If all inverse diagonals are nonzero rational functions, a loop contradicts the nonzero deletion determinant.
The cross terms of the scalar Schur complement have distinct incident phase monomials, including for parallel edges.
The inverse formula forbids a zero deletion inverse diagonal at a neighbor, so parallel edges are excluded and each neighbor has only its own label.
Along \(pq\) from a vertex labelled only by \(i\), differentiation of \(h_{ik}=0\) gives \(h_{ip}u h_{qk}=0\) for each other neighbor \(k\).
If \(q\) lacks all labels, then \(h_{qq}=C_{qq}\ne0\) and differentiation of \(h_{iq}=0\) gives the impossible \(h_{ip}u h_{qq}=0\).
These products are in a field, since the identities hold on the generic torus.
Propagation for every deleted vertex excludes every remaining cycle.
The forest gauge now reduces the inverse to a fixed scalar one.

In both cases the changes of basis and their inverses are polynomial in the unitary letters and their adjoints.
For an invertible smooth path the resolvent derivative under the trace gives \(\operatorname{Re}\mathrm t(M^{-1}M')\).
For a shear the trace reduces to that of a single off-diagonal block, hence vanishes.
Together with unitary invariance this proves the triangular logarithm formula and gives \(\log|c|\) with the summed trace.

### Every vertex and every eligible compression

Within one permutation term a cancelled edge can occur only in a transposition using both directions of that edge.
All nonzero exponents force entire disjoint cycles with their individual edge choices.
The remaining permutation runs exactly on the complement, so the coefficient at \(\alpha+\beta\) factors with the same signed weight \(a\) for every complementary exponent \(\beta\).
The coefficient at \(\alpha\) forces a nonzero constant term there, and any further exponent would pair with its negative to contradict extremality.
This also treats \(\alpha=0\) and the empty complement.
The row factors remove every negative power, leaving just the selected permutation in the top rows at zero.
The triangular inverse at zero is polynomial for arbitrary evaluations, with norm bounded by the sum of absolute coefficients over its entries.
The diagonal blocks contribute \(\log|a|+\log|c_0|\).

Under (2) only walks with zero counts can contribute to the moments, so edge phase changes preserve the bounded selfadjoint law.
The subsequent unitary row factors preserve singular values.
In the differentiation formula of C0512 use \(W=F/\epsilon\).
By cyclicity, twice the mixed derivative is the squared trace \(L^2\)-norm of \((I+WW^*)^{-1/2}W'(I+W^*W)^{-1/2}\).
The polynomial is bounded on a neighborhood of the closed disk, and the regularized argument is bounded below by \(\epsilon^2 I\).
The boundary logarithm is constant for each \(\epsilon\), so the submean inequality passes to the decreasing limit directly.
The finite lower bound excludes any kernel by faithfulness.

At generic phases the elementary symmetric function of degree \(\rho\) of the eigenvalues is the product of the nonzero eigenvalues.
Its expansion as a sum of principal minors ensures a nonzero one of that size.
Every eligible such compression is injective and forces equality in the full rank bound.
The two contraction factors of compression have zero upper count at threshold one.
Applying C2423 (5) twice therefore orders the upper tails at every \(s>0\), using only finite tracial dimension.
For each positive singular measure the truncated logarithmic integral equals
\(\rho\log\epsilon+\int_\epsilon^\infty d_T(s)\,ds/s\).
The common first term and the decreasing limit give (3), including \(\rho=0\).
Nonzero Gaussian integer coefficients have modulus at least one.

### Sources and application

I checked the relevant uses of C0512 and C2423 directly and found no missing source premise.
Neither the matching hypotheses of C0512 nor the group determinant sign hypothesis of C2423 enters the two local calculations.
I checked [Bordenave, Li and Thomas, arXiv:2609.36341v1](../../literature/pdf/BLT26--arxiv-v1.pdf) on pp. 1–2, 5–6, 9, 13–14 and 19–20.
Definitions 2.1, 2.11 and 4.3 agree with the voltage, normalized measure and magnetic conventions, with \(\det(H-\lambda I)=(-1)^n\varphi_G(\lambda,x)\).
The oriented cycle expansion on p. 14, Theorem 1.1 and the nonforest constant case of Definition 6.2 and Theorem 6.3 provide comparisons.
I did not rely on their proofs or assess the extent of the literature search.

Inverting the fiber coordinate carries \(f(xg_e)\) to the left regular action with argument \(g_e^{-1}x\).
An identity voltage closes the lift and therefore its image in the maximal abelian cover.
The walk's integer edge cycle then vanishes since the graph has no two-dimensional boundaries.
This gives (2) in the group trace and the normalized atom \((n-\rho)/n\) for \(n>0\), also for the maximal abelian cover itself.
For integral data the unnormalized omitted-zero logarithm agrees with the A0006 v2 contract.
The zero lower bound applies to this class of matrices only.
For example a loop assigned the identity violates (2) even over a torsion-free group.
This review establishes no general lower bound or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2634 v1 statement](../../claims/Yin_C_A2634_v1.md#statement) | All quantifiers, both unitary regimes, every specified principal minor and vertex, and the cover application. |
| [Finding](#finding) | [C2634 v1 argument](../../claims/Yin_C_A2634_v1.md#argument) | Whole proof, including the two induction cases, phase comparison, rank, logarithm and source interfaces. |
| [Finding](#finding) | [C0512 v1 phase comparison](../../claims/Yin_C_A0512_v1.md#removing-edges-by-a-phase-comparison) | Trace differentiation and regularized subharmonicity only. |
| [Finding](#finding) | [C2423 v1 singular counts](../../claims/Yin_C_A2423_v1.md#singular-counts) | Product inequality (5) and compression for bounded matrices in a finite tracial algebra. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Convolution, trace and omitted-zero conventions and scope of the restricted lower bound. |
