---
author: Yin
---
# The first positive determinant measure and the signed trinomial test

## Finding

At 2026-12-31T01:52 UTC an isolated agent independent of proof development reviewed the entire statement and argument of [C2651 v1](../../claims/Yin_C_A2651_v1.md#statement) for Yin.
The initial inputs were the fixed mathematical texts identified below, the original contract and the applicable rules.
The reviewer saw no earlier findings, development discussion or author defenses.
The square alternatives, both rectangular equivalences and the strict cutoff follow at the stated scope.

### Nullity through the reductions

Independence of the variables gives width at most one by the rank-one expansion, even for coincident group labels.
C2646 covers the identically vanishing polynomial.
Otherwise the successive circle means in C2649 bound each nonzero integer coefficient in modulus by \(e^\mu<2\), including at measure zero.
Thus the numerical pivot at any supported exponent has determinant of modulus one and the mixed minor denominator is one.
The zero-character linearization of C2646 and the tree elimination of C2645 split off invertible blocks by invertible operations, independently of injectivity.

For square diagonal blocks the projection of a triangular kernel onto the last input has range closure in the last kernel and kernel equal to the preceding triangular kernel.
Trace dimension gives the sum upper bound.
Zero extension and reversal after taking adjoints give the maximum lower bound, since polar decomposition equates the two square nullities.
Consequently discarding off-diagonal blocks preserves nullity whenever at most one diagonal block is singular.
In C2648 a removed cycle reduces to \(1\pm w\) in cycle order.
The circle law gives zero nullity and logarithm for infinite order.
At the identity the minus sign forces nullity at least one for the original square and the plus sign contributes \(\log 2\).

The projection on the remaining exponent span preserves all equalities of sums, hence the squared modulus law by moments on compact support.
A pairing from a unit binomial after projection would lift with a single common difference and the same coefficient ratio.
The residual polynomial therefore has no such factor, has constant term one and uses all \(d\) coordinates.
Measure zero leaves \(d=0\).
At measure \(\mu\) two nonunit factors would each cost at least \(\mu\) by width additivity and the zero-measure classification.
Thus only one final block can be singular, and this remains true on reversing the triangular reductions unless a removed cycle already forced full unit loss.
This justifies using the algebraic steps of C2648 on singular inputs.

### Equality and the scalar

The normalized support has minimum zero in every coordinate, so exchanging the two parts of a row implements the inversion with its entire required monomial correction.
Variable signs and permutations also preserve real representability.
For the six-term polynomial, normalization by the constant matrix gives diagonal \(1,1,0\) and pair products \(1,-1,-1\) in order \(12,13,23\).
The two oriented triple products multiply to one and the transpositions contribute two in total.
Determinant one would require \(r^2+r+1=0\) for a nonzero real triple product \(r\), which is impossible.

In dimension two the missing corner can be sent to \((1,1)\) while retaining the coefficient signs.
At group inputs each exchanged row is multiplied on the left by the inverse label.
The numerical normalization has absolute determinant one, and the remaining matrix \(H\) has nonzero diagonal and zero determinant.
For \(H=ab^{\mathsf T}\), the two identity pivots give respectively \(1+b^{\mathsf T}\operatorname{diag}(u,v)a=Y\) and \(I+\operatorname{diag}(u,v)H\).
Hence the nullity equals \(1-\operatorname{rk}Y\).
C513 gives zero cost for the shears and additivity of full logarithms even at negative infinity.
The omitted logarithm identity uses injectivity.

Coincident labels give a signed unit, three times a signed unit, or a translate up to sign of \(2\pm w\) with \(w\) of infinite order.
The last case has logarithm \(\log 2\).
For distinct labels and infinite abelianization, the two-generator subgroup has free abelian rank at least one, as C2642 requires for two added entries.
The nonzero scalar then has integer rank one and nonnegative logarithm.

### All square submatrices

Restricting the numerical rows and columns preserves the presentation.
In a smallest fractional-rank submatrix every final column increment is positive, hence every earlier increment is positive by submodularity.
The earlier increments are integers at most one, so the column count equals the ceiling of the rank.
Rows give the same count, contradicting the square alternative.
Keeping the rank-increasing columns and then rows yields an injective square of the common positive rank.
For \(t>0\) the spectral subspace of the square's modulus for \([t,\infty)\), embedded in the input coordinates, intersects that of \(|T|\) for \([0,t)\) trivially since output restriction is contractive.
Equal positive masses therefore order the logarithmic integrals in the required direction.
Only one square incurs the loss \(C\).
Rank zero contributes zero, individual finiteness needs only that square's finite logarithm, and the strict cutoff excludes the positive case throughout.
Conversely the one-entry trinomial has independent measure \(\mu\) by sign invariance and nonzero rank, so integer rank forces injectivity.

### Sources and limits

The direct mathematical inputs cover the uses checked here.
Multiplication on the left by the inverse of the first signed label identifies the scalar test of C2644 with the one here.
C2644 serves only for comparison.
I found no missing direct source.
This review accepts the cited local results at their indicated interfaces and does not re-audit their transitive sources or decide the unrestricted A0006 questions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2651 statement](../../claims/Yin_C_A2651_v1.md#statement) | All square and rectangular assertions, quantifiers and boundary cases. |
| [Finding](#finding) | [C2651 argument](../../claims/Yin_C_A2651_v1.md#argument) | Whole proof including singular reductions, equality cases, implications and applications. |
| [Finding](#finding) | [C2649](../../claims/Yin_C_A2649_v1.md#statement) | Width-one gap and full-dimensional equality forms in (2). |
| [Finding](#finding) | [C2649 argument](../../claims/Yin_C_A2649_v1.md#argument) | Circle means, coefficient bound and zero-measure classification as used. |
| [Finding](#finding) | [C2646](../../claims/Yin_C_A2646_v1.md#statement) | Identically zero determinant and rank loss. |
| [Finding](#finding) | [C2646 linearization](../../claims/Yin_C_A2646_v1.md#linearization-at-a-chosen-coefficient) | Zero character, numerical pivot and preservation of nullity. |
| [Finding](#finding) | [C2648 argument](../../claims/Yin_C_A2648_v1.md#argument) | Component factorization, cycle elimination, residual projection and logarithm corrections. |
| [Finding](#finding) | [C2645 argument](../../claims/Yin_C_A2645_v1.md#argument) | Coordinate restriction, gauge, tree pivots, triangular reductions and mixed minors. |
| [Finding](#finding) | [C513 logarithms](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Full determinant multiplicativity and block shears with summed trace. |
| [Finding](#finding) | [C2642](../../claims/Yin_C_A2642_v1.md#statement) | Two integral occurrences with infinite abelianization of the generated subgroup. |
| [Finding](#finding) | [C2642 rectangles](../../claims/Yin_C_A2642_v1.md#rectangular-rank) | Minimal fractional rank and comparison at equal positive mass. |
| [Finding](#finding) | [C2644](../../claims/Yin_C_A2644_v1.md#statement) | Comparison of the normalized scalar tests only. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention and restricted scope of the conclusions only. |
