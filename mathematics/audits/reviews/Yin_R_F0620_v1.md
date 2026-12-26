---
author: Yin
---

# Independent review of spectral tails for a Moore–Penrose realization with a commuting part

## Finding

At 2026-12-26T14:19 UTC I completed an independent review of the [statement](../../claims/Yin_C_F0618_v1.md#statement) and full [argument](../../claims/Yin_C_F0618_v1.md#argument) in the [candidate of 2026-12-26T14:14](../../claims/Yin_C_F0618_v1.md#decision-replacement-candidate).
I was an isolated reviewing agent for Yin and took no part in developing the proof.
I received the fixed candidate, its specified inputs and the review instructions, with no development discussion, author defense or prior findings.

**The argument establishes (2) under (1) at every stated size and rank.**
It works for each fixed semialgebraic joint set containing zero and every admissible exponent, including the least one.
I found no remaining proof gap or unresolved source requirement for this implication.
The reference to F0012 concerns free-injective examples satisfying the additional finite radius bound (1).
The estimate supplies neither a deduction of (1) from free injectivity nor a result on weak Brown-measure convergence.

### Rectangular blocks and coefficient lists

The channel orders of \(L\) are \(m,h_2,h_1\) in that order.
Eliminating \(-I_{h_1n}\) gives the sign \((-1)^{h_1n}\) and the matrix \(wI_{h_2n}+Q^*Q\).
Thus the order of \(q_X\) counts the right kernel, including any unavoidable nullity for a wide matrix.
Solving \(K\binom{U}{W}=\binom{0}{B}\) gives \(W=QU-B\) and \(U=S Q^*B\), so the Schur term in the numerator has sign \(+z\).
The fixed-input singular value limit gives (3) even at a zero of \(f_X\).
The inverse has only simple poles since the singular part of \(S\) is \(w^{-1}P\) and \(QP=PQ^*=0\).
An omitted power of degree at least \(h\) cannot contribute to a nonpositive degree in a product of at most \(h\) entries.

Each retained coefficient of the inverse uses fixed products of \(Q,Q^*,P,H\) and constants.
The three vector equations in the action lemma preserve both the orthogonal residual and membership of the solution in the range of the adjoint, even when compression changes rank.
There are only \(h(h+1)\) coefficient and channel pairs to retain.
On the enlarged span \(E\) of the listed vectors and their \(A_i,Y_i\) images, the weighted rows preserve the Gram matrix using at most \((\dim E)^2\) original sites.
This follows by eliminating real linear dependences among the row outer products.
The isometry intertwines the selected diagonal entries and the transported perturbations on the required vectors and preserves the pairings with \(v\).
Hence the norm constraint stays strict and no new joint value is needed.
Direct sums give exact convex combinations using the square roots of the weights.

At bounded size the unit-vector, diagonal, strict norm and Moore–Penrose constraints are real polynomial conditions or finite Boolean combinations thereof, with real parameters allowed.
I used the recorded statement of Coste, October 2002 text, Theorem 2.6, printed p. 28, for elimination including the least upper bound tests.
I checked its applicability without re-auditing the source proof.
For (4), nesting stabilizes the span \(S\) and the subspace \(V\) of vectors whose real inner products are bounded in absolute value on the whole coefficient set at the given scale.
The positive finite supremum of projected basis volumes, when \(\dim V>0\), is nondecreasing and semialgebraic.
The two comparable monomials on its graph give a single power on a final interval, so Cramer's rule with a basis of volume at least half the supremum gives the claimed cost for the projection.
The same graph argument for the finite radius supremum gives the attained least exponent.
For the residual in \(S\ominus V\), separation places it in the closure of the symmetric convex hull at scale \(u\).
Since that hull contains a neighborhood of zero in \(S\), the residual is a sum of two actual points of the hull.
This also handles \(V=0\) and avoids any assumption of bounded or closed coefficient sets.

### Rank increase and interpolation

The nullity drop is an integer rank increase bounded above by \(\operatorname{rank} Q_j\).
Zero is attainable, so the maximum has a finite witness whose base fits at all large scales by taking \(A=0\).
The determinant ratio at its witnessing increment proves that the coefficient in (5) is a nonzero polynomial.
It cannot vanish on an interval of either sign, however small.
The cube maximum therefore has positive modulus, and the coordinates divided by their nonzero sum are convex weights.
If the sum vanishes all coordinates vanish, which can maximize only when \(r_j=0\), with \(G(0,0,0)=1\).

Relative to \(X\oplus Z\), the signed outer product has off-diagonal coefficient \(\sigma^2\sqrt{|sd|}=\sqrt{sd}\).
Normalizing a nonzero vector in this product gives the allowed real increment \(\sigma\|e\|^2\), so (7) holds also on the enlarged space.
The zero increment satisfies (7) directly.
In the determinant identity the two diagonal inverse blocks contribute \(sM_j(X,v;w)\) and \(dM_j(Z,v';w)\) with no cross terms.
Consequently (8) holds for the truncated lists even if realizing the convex combination changed the base nullity.
Writing \(N_0=\nu(X)+\nu(Z)\), both \(p_{X(s),z}\) and \(q_{X(s)}\) vanish to order at least \(N_0-r_j\).
The nonzero \(q(0)\) forces \(q_{X(0)}\) to have exactly this order, hence \(\nu(Z')=\nu(Z)-r_j\).
At any strict inequality in (7) both extracted coefficients vanish.
At equality they are the coefficients at \(N_0-r_j\) divided by the same nonzero leading coefficient of \(q_Xq_Z\), proving (10).

For (9) the two Lagrange weight bounds multiply, allowing \(C_5=2h(\beta+2)\) because \(|a|/\delta=6(|a|/u)^2\).
Maximality controls all grid values by \(|q(0)|\), however small.
For the numerator the letter coefficient of \(L\) has order \(m+h\) and depends polynomially on \(z\).
At fixed \(w>0\) the two base inverses exist off a finite set of \(z\), and the same diagonal-block calculation gives a determinant of an affine matrix in \(s,d\).
The interpolation identity extends to the exceptional \(z\) before extracting a coefficient in \(w\).
Its weights are independent of \(w\), so extraction in the resulting rational identity is valid.
The nonzero polynomial \(q\) excludes only finitely many nodes, and the spacing bound leaves room to avoid them.
Division at \(s=0\) now gives (11).
In the scalar example the constant coefficient of \(p_{s,z}/q_0\) is \(1-z\) even at nonzero \(s\), where \(f_s=1\).
The enlarged matrix has eigenvalues \(0,s+d\), with \(s+d\ne0\) throughout, confirming the claimed pole at the target as well as the nodes.

### Uniform bound after the replacements

Within each color the previous main directions are orthogonal to the next one.
Each coupling has squared amplitude at most \(2|a|\cdot u^2/(2|a|)=u^2\), and the auxiliary directions lie in separate summands.
Thus the row times its adjoint is bounded by \(u^2 I\), independently of the number of replacements.
The bounds \(\max(|a_i|,3u/2)+u<3|a_i|\) and \(5u/2\) follow before each step and at the end, respectively.
Keeping the same auxiliary blocks in the comparison leaves at most two support dimensions per change and identical commuting parts.
Taking direct sums and selecting sites preserve membership in \(\mathcal A\), with no convexity, closedness or boundedness required of it.

I checked the all-rank comparison through the rectangular inverse difference identity and simultaneous compression.
In that identity the two projection terms reduce to \(P^\dagger(I-QQ^\dagger)\) and \(-(I-P^\dagger P)Q^\dagger\) for the matrices \(P,Q\) there.
For each rank-one step the factor actions and the resolvent equation are therefore retained on boundedly many sites with the same commuting part on both sides.
At \(t=3u\) all intermediate and reduced perturbations have norm at most \(9u\).
Since \(1+9u\le10u\), (1) bounds each reduced characteristic factor in modulus between \(1/2\) and \(3/2\) on the chosen circle.
This gives a constant log cost per step, and all auxiliary determinants cancel before averaging.

The remaining estimate is pointwise in \(z\) with fixed \(X,X^0\).
The circular average for a factor is \(\log^+(|z|\,|\lambda|)\), by the logarithm series inside the unit circle and factoring out the modulus outside it.
At equality the limit from inside is justified by an integrable bound of the form \(C+\big|\log|\theta|\big|\) near the root.
The mean for \(X^0\) is zero, also covering the case of no changes.
Finally \(u=2u_0v\) adds at least \(\log 2\) per listed singular value in the input sum at \(v\).
This absorbs the cost proportional to their number and yields the stated constants with the original multiplicities, including \(\gamma=0\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0618_v1.md#statement) | Full implication (1) to (2), rectangular orders, all decompositions, ranks and thresholds. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0618_v1.md#argument) | Whole proof from the regularized determinant through the final change of threshold. |
| [Finding](#finding) | [Coefficients](../../claims/Yin_C_F0618_v1.md#coefficients) | Laurent truncation, bounded size, semialgebraicity and (4). |
| [Finding](#finding) | [Rank increase](../../claims/Yin_C_F0618_v1.md#gain) | Witness, signed coupling, common order and (9). |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_F0618_v1.md#interpolation) | All nullities, exceptional parameters and (11). |
| [Finding](#finding) | [Example](../../claims/Yin_C_F0618_v1.md#example) | Scalar and enlarged determinant ratios. |
| [Finding](#finding) | [Iteration](../../claims/Yin_C_F0618_v1.md#iteration) | Coupling norms, comparison, cancellation and averaging. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Scope of the pseudoinverse question only. |
| [Finding](#finding) | [Regularization](../../claims/Yin_C_F0394_v3.md#tikhonov) | Positive-parameter block construction only. |
| [Finding](#finding) | [Real elimination](../literature/Cos00/readme.md#ordered-real-field) | Theorem 2.6 for real formulas with parameters. |
| [Finding](#finding) | [Growth](../../claims/Yin_C_F0591_v2.md#growth) | Leading monomials for a positive semialgebraic graph. |
| [Finding](#finding) | [Determinant identity](../../claims/Yin_C_F0591_v2.md#ratio) | Rectangular product interchange and determinant increments. |
| [Finding](#finding) | [Circular mean](../../claims/Yin_C_F0591_v2.md#iteration) | Logarithmic averages including circle roots. |
| [Finding](#finding) | [Exact precursor](../../claims/Yin_C_F0611_v1.md#statement) | Perturbation norm and exact-domain comparison in the introduction. |
| [Finding](#finding) | [Row selection](../../claims/Yin_C_F0611_v1.md#weighted) | Isometry and transported perturbations before exact completion. |
| [Finding](#finding) | [Two scales](../../claims/Yin_C_F0611_v1.md#responses) | Nested convex sets with possible unbounded directions. |
| [Finding](#finding) | [Replacement](../../claims/Yin_C_F0611_v1.md#step) | Signed coupling, Lagrange bounds and exact precursor of (11). |
| [Finding](#finding) | [Successive changes](../../claims/Yin_C_F0611_v1.md#iteration) | Orthogonality, norm bounds and rank accounting only. |
| [Finding](#finding) | [Finite test](../../claims/Yin_C_F0615_v1.md#statement) | Attainment of the least commuting exponent for the stated expression. |
| [Finding](#finding) | [Actions](../../claims/Yin_C_F0615_v1.md#argument) | Rectangular vector equations, rank changes and finite polynomial tests. |
| [Finding](#finding) | [Difference](../../claims/Yin_C_F0615_v1.md#difference) | Inverse differences and common compression for rank-one steps. |
| [Finding](#finding) | [Bounded comparison](../../claims/Yin_C_F0615_v1.md#comparison) | Estimate (9) at \(t=3u\) with any exponent in the radius bound. |
