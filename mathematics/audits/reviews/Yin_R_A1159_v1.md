---
author: Yin
---
# Determinant approximation for a periodic array of lamps with infinite cyclic shift

## Finding

At 2026-12-22T03:11 UTC I found that the [argument of C1208 v1](../../claims/Yin_C_A1208_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1208_v1.md#statement), including matrices with a kernel.
I checked Git blob `32e35a87fe8f36ee66eee7479ad1608d740a522f` for Yin as an isolated Codex reviewer with no role in developing the proof.
I received the fixed input and scope without development discussion or author defenses.
I formed my findings from the mathematics and its inputs before consulting assessment rows and prior project reviews.
This finding concerns the claim alone.

### The trace and the two logarithms

The height homomorphism sends every torsion element to zero, and the subgroup at height zero is torsion-free.
Reduction modulo \(n\) eventually separates all sites in each fixed word, giving marked convergence.
In the fiber representation the shift conjugates a diagonal coefficient to its forward translate, including at the wrap because the two scalar phases cancel.
The \(n\)-th power of the shift is \(zI\), so integration kills every nonzero height, including when \(n=1\).
At height zero the independent coordinates pick out the identity coefficient.
This gives precisely \(1/n\) per scalar singular value after summing the input diagonal.

A nonzero maximal minor has a null zero set and integrable log modulus by C1207 (3).
At the generic rank the exterior power has rank one, hence its Hilbert–Schmidt norm gives the product used in (3) of C1208.
Bounded positive log parts control the passage from this product to the individual negative parts.
The empty minor gives logarithm zero in rank zero.
For integral entries, successive circle integrations retain the leading coefficient at each stage, ending at a nonzero integer.
The lower bound applies to each level since every integral matrix there lifts.

Rational functions and their nonzero reciprocals have integrable positive logarithms.
The HS07 ring and inverse criterion apply to the group von Neumann algebras and their matrix amplifications, with the normalized trace multiplied by the matrix size.
Conjugating a shear to its inverse makes its additive logarithm zero.
In the canonical extension the first lower rank increment for an injective constant term already equals the input width.
C836 (2) and (7) therefore give injectivity and the lower log bound for the bounded square polynomial.
When the constant term has finite logarithm this makes the polynomial a unit of the logarithmic ring.
Clearing denominators after moving the lowest exponent to zero applies this conclusion to each nonzero scalar skew Laurent polynomial.

### Comparison of the first-order systems

Right multiplication by \(D\) gives the coefficient \(-A\alpha(D)\) at height one.
In a periodic fiber the remaining block equations close with \(v_n=zv_0\), giving the product \(A_0\cdots A_{n-1}\) in that order.
The circle formula for \(1-z\lambda\) contributes \(\log^+|\lambda|\), also when \(|\lambda|=1\).
The diagonal multiplier contributes \(d\,\mathbb E\log|D|\) after division by \(n\).

On the line the full output window in C836 (1) puts this same scalar \(\alpha^{j+1}(D)\) in both blocks of the \(j\)-th column as a common factor.
The last \(N\) rows of blocks give full column rank almost everywhere.
Thus C836 (6) applies from length one, and dividing the columns removes exactly the same logarithm per site as on the circle.
The prepended columns give a unit upper triangular matrix whose first block row of the inverse is \(L\).
Taking the complementary Gram minor gives \(\det(LL^*)=\det(Z_N^*Z_N)\), including the factor \(1/2\) in (5).

The lower bound for the log volume in (5) follows from \(\sqrt{1+s^2}\ge\max(1,s)\) on the singular values of \(P_N\).
For (6) each removed prefix acts on the remaining exterior power, and repeated times give identity factors.
At most \(d\) interval ends can cut a block, with one additional final remainder.
For fixed block length the expected cost of these steps is \(O(\sqrt N)\) by the second moment of \(g(A_0)\), and counting the minors costs \(O(\log N)\).
Stationarity and subadditivity now give the same limiting rate in both bounds.

After freezing \(y\), a nonzero coefficient of the determinant numerator and one of each denominator stay nonzero outside a null set.
Transposition reverses the order in C1207 and preserves all the singular values and eigenvalue moduli.
The finite maximum is Lipschitz in the maximum norm, so the \(L^1\) limits of the exterior logarithms give (7).
The term of degree zero gives the lower bound zero.
For all sufficiently large \(n\) the one-step marginals agree, making \(\mathbb E_x g(A_0)\) an integrable common majorant in \(y\).
This justifies integration without any uniform conditional convergence rate.

### Reduction, kernels and tails

The companion elimination produces \(c_0^{-1}c_j u^j\) in increasing degrees because the coefficients stay to the left of the successive powers of \(u\).
The constant case needs no companion.
For division on the right, a pivot with top term \(p_hu^h\) times a monomial \(cu^{k-h}\) has top coefficient \(p_h\alpha^h(c)\), which can be prescribed.
The same width comparison as in the left division of C523 prevents new lower terms.
Every restart decreases the pivot width, and once its column is clear the divisible row entries can be removed without changing that column.
Only finitely many shifted sites occur in a fixed reduction and its inverse operations, so specialization eventually preserves all nonzero pivots.
Together with rank invariance on affiliated columns this proves integrality at every level and eventual equality of the ranks.

Padding with zero columns adds mass only at zero, while padding with zero rows leaves the input Gram matrix unchanged.
For \(XMY\) diagonal the zero positions select columns of \(Y\) for the kernel of \(M\) and of \(X^*\) for the kernel of \(M^*\).
The shifted denominator products scale these columns on the right by affiliated units.
The resulting \(V,U\) retain full column rank and have final projections equal to the respective kernel projections by C1076, also after sufficiently large specialization.
In \(H^*H\) the cross terms vanish and \(VV^*\) fills exactly the kernel of \(M^*M\).
The positive spectral masses of \(VV^*\) and \(V^*V\) agree.
This proves (8) with both factors \(1/2\), using multiplicativity only for units in the injective calculation.
The three finite terms give convergence, which transfers the integral lower bound to the line.

Marked convergence gives all fixed Gram moments on a common bounded interval.
The stabilized zero masses allow subtraction of the atom in each capped logarithm.
Monotonicity then controls \(D_s(c)\) uniformly by first treating the limit and the large levels and then the finitely many remaining ones.
The bound on \(0<t\le c^2\) includes the endpoint required in (1).

When \(b=0\) a fixed lamp index in a monomial brings any specified coordinate to at most one row per block.
A shift by \(j\) uses the wrap variable in at most \(|j|\) rows for \(n>|j|\).
Each determinant term uses each row only once.
The exponent bounds per coordinate therefore hold across the entire vector of minors, independently of its dimension.
C1207 (4) gives the centered estimate with \(an+1\) independent coordinates, and C1208 (3) identifies the center.
The two signs of the exponential parameter yield the asserted tails and finite \(L^p\) limits.
Finitely many small levels have all finite log moments by C1207 (3).
Summability at a countable sequence of tolerances gives almost sure convergence under any coupling across sizes.

### Scope of the input checks

I checked the invoked arguments and compared their scope with [R1158](Yin_R_A1158_v1.md#finding), [R790](Yin_R_A0790_v1.md#finding), [R1033](Yin_R_A1033_v1.md#finding) and [R466](Yin_R_A0466_v1.md#finding).
Restoring the original selectors and omitting the later decisions reproduced the reviewed blobs for C1207, C1076 and C523.
I used the recorded source inspections for HS07, Luc22 and Che26 at the scopes below.
Chen's scalar example has an infinite cyclic shift and supplies a comparison.
I also checked [Deninger, arXiv v2, pp. 13–15](../../literature/pdf/Den11--arxiv-v2.pdf#page=15) for the summed trace, forward product and Theorem 9 (29).
That comparison concerns an ergodic automorphism of a standard Borel probability space and a measurable invertible matrix rule with essentially bounded norm and integrable positive log inverse norm.
The proof of (4) derives the formulas directly even with poles or fixed coordinates.
I did not re-audit the external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1208_v1.md#statement) | All fixed complex rectangular matrices, torsion freeness, marked convergence, integral lower bounds, ranks, finiteness, (1) and the finite matrix assertions for \(b=0\). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1208_v1.md#argument) | Whole proof, including (3)–(8), the kernel correction, uniform logarithmic tails and concentration for arbitrary coupling across sizes. |
| [Finding](#finding) | [C1207](../../claims/Yin_C_A1207_v1.md#statement) | Exterior norm and spectral radius limits in \(L^1\) after conditioning and transposing in (7). |
| [Finding](#finding) | [C1207 estimates](../../claims/Yin_C_A1207_v1.md#concentration-of-the-logarithms) | Logarithmic moments and nonvanishing in (3), and (4) for vectors of minors with bounded exponent sets per coordinate. |
| [Finding](#finding) | [C836](../../claims/Yin_C_A0836_v1.md#decision-reviewed-two-windows) | Canonical trace, window orientation (1), the rank comparison (2), and (6)–(7) with full rank at the first increment. |
| [Finding](#finding) | [C1076](../../claims/Yin_C_A1076_v1.md#dimension-and-the-upper-estimate) | Affiliated column ranges, kernels, rank inequalities and equality of support projections from equality of ranges. |
| [Finding](#finding) | [C523](../../claims/Yin_C_A0523_v1.md#row-reduction-over-the-skew-laurent-polynomials) | Left division by width and the right division argument in C1208 for an automorphism of the coefficient field. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Lemmas 2.3–2.4 and Propositions 2.5–2.6 for logarithmic units, inverse integrability and multiplicativity under the sum trace. |
| [Finding](#finding) | [Luc22](../literature/Luc22/Yin_U001.md#the-determinant-excludes-the-kernel) | Kernel omission, sum trace and circle formula retaining the leading coefficient, including unit-circle roots. |
| [Finding](#finding) | [Che26](../literature/Che26/Yin_U001.md#the-periodic-calculation) | Scalar periodic lamp comparison, independent wrap phase and trace divided by the period. |
| [Finding](#finding) | [Den11](../../literature/pdf/Den11--arxiv-v2.pdf#page=15) | Theorem 9 (29) and conventions on pp. 13–15 for comparison only. |
