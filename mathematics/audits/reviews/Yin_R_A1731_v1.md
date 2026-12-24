---
author: Yin
---

# Signed trinomials at exponential distance from the critical norm

## Finding

At 2026-12-24T20:41 UTC an independent agent for Yin completed the review of the whole [C1771 proposal](../../claims/Yin_C_A1771_v1.md#decision-initial) dated 2026-12-24T20:39 UTC.
The reviewer had no part in development and read the fixed submission and its mathematical inputs in isolation, without proposer discussion, defenses or prior findings on the submission.
The proof establishes all the stated conclusions, including the endpoint \(\alpha=1/3\).

### Reduction and singular cases

The full norm dominates the regular norm, so C1769 applies eventually in either convention.
In each component the number of degree-three vertices is even by the degree sum.
The upper bound \(2/(3\alpha)\) is strictly below four in the first interval and strictly below two above it.
At zero branches C1769 already gives both conclusions.
With two branches in one component the number of connections must be three or one, since a return consumes two incidences.
Bipartiteness fixes the parity of all connections and makes each return even.

After unit translations, each nonzero difference or sum of two signed units reduces to an integral constant or a nonzero polynomial in one infinite-order element.
The circle calculation in C1762 gives injectivity and finite nonnegative logarithm, since the zero set has measure zero and the leading coefficient has modulus at least one.
For three even connections a distinct pair of lower entries therefore gives an injective two-column minor after a unit pivot.
For equal entries a single column has the full rank one.
With returns at like colors a nonzero return and the connecting column give a triangular minor of rank two, and two vanishing returns leave just the connecting column.
For returns at opposite colors the pivot leaves \(-yu^{-1}x\), injective with nonnegative logarithm when both binomials survive.
Otherwise the pivot alone has the full rank one.
These checks use multiplicativity only on injective square factors, where the ordinary logarithm agrees with the omitted-zero convention.
In the rank-one cases a retained unit suffices because the intermediate ranks also equal one.
Restoring rows or columns increases the relevant Gram matrix, so the positive spectral tails increase at fixed total positive mass as in C1767.
This proves the required logarithmic comparison even before assuming determinant class for the larger matrix.

For three odd connections the block size is
\[
 M=(l_1+l_2+l_3-1)/2\ge 3\alpha N-3\log_2 20-1/2\ge\alpha N
\]
eventually by C1769, and the block lies inside the original matrix.
Each squared metric in C1763 is \(M\) times the identity on the corresponding kernel corner.
The two kernel traces agree, giving exactly \(\nu(T)\log M\) in total, also when the initial logarithm is \(-\infty\).
Restoring a leaf adds one column and one rank, a cycle adds integral nullity, and an isolated column adds one null dimension while an isolated row adds none.
Their logarithmic costs are finite and nonnegative by C1769.
This verifies the sign as well as integrality of the nullity difference in (2).

### Converse and endpoint

A common sign reversal changes the parity of the sum of the three initial parameters and preserves singular values and invertibility.
Transferring two from \(a\) to \(b\) for \(a-b\ge3\) lowers the sum of squares by \(4(a-b-2)>0\) while preserving nonnegativity and all parities.
The final parameters sum to \(N-1\), have range at most two and are positive for large \(N\).
C1763 now gives positive labels, invertible elimination to \((\pm T)\oplus I_{N-1}\), and the same metric calculation with \(M=N\).

The length deviations from \(L=(2N+1)/3\) have mean zero and absolute value at most \(8/3\) since the range is at most four.
For \(s=2^{-1/2}\) and \(h=2^{-N/3}\) the chord estimate gives
\[
  h^{-1}\sum_i s^{l_i}
  \le \tfrac32(2^{4/3}+2^{-4/3})2^{-1/6}
  <\tfrac32(2.52+0.4)0.9<4.
\]
The smaller root \(u\) tends to \(s\) from below.
The left side of (5) divided by \(h\) is at most \(4(u^{-1}-u)\), tending to \(4s\).
The right side divided by \(h\) tends to four since \(h=(s-u)(1/(su)-1)\) and \(u^{-1}-2u=(s-u)(1/(su)+2)\).
The strict margin is uniform over the length choices.
The interior recurrence and both branch inequalities thus give the full norm bound by the C1768 weight comparison.

### Consequences and sources

Odd augmentation forces every \(T\) to have positive rank, hence integer rank exactly at injectivity.
At any fixed admissible size the correction in (3) lies in \([0,\log N]\), giving both directions for finite lower bounds and individual finiteness together with (2).
Monotonicity in \(M\) gives the lower infimum bound, and (3) and the identity matrix give both upper alternatives.
An injective exceptional \(B\) forces \(\nu(T)=0\) by (2), and every injective \(T\) lifts without cost.
For distinct labels C1731 applies with field \(\mathbb Q\) under its unrestricted local hypothesis.
Upon collection fewer terms reduce to the same cyclic calculation with nonzero integral coefficients.

The cited inputs suffice at the scopes below.
For multiplicativity I used the recorded HS07 author-edition inspection of Propositions 2.5–2.6 on page 7 and its summed-trace specialization.
Unit triangular shears have determinant one since changing one coordinate sign conjugates a shear to its inverse.
C1727 supplies only the stated comparison.
I found no missing source for a substantive step and did not re-audit the original external proofs, the internal prerequisites beyond their invoked scope or either Task as a whole.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1771 statement](../../claims/Yin_C_A1771_v1.md#statement) | Both norm conventions, (1)–(4), all family comparisons, invertibility and both additional positive regimes. |
| [Finding](#finding) | [C1771 argument](../../claims/Yin_C_A1771_v1.md#argument) | Whole proof including all graph cases, singular costs, parity, endpoint constants and corollaries. |
| [Finding](#finding) | [C1769](../../claims/Yin_C_A1769_v1.md#decision-reviewed-short-shapes) | Branch and length estimates, compression and restoration of leaves, cycles and isolated vertices. |
| [Finding](#finding) | [C1768](../../claims/Yin_C_A1768_v1.md#decision-reviewed-two-branches) | Segment recurrence and full norm comparison for unitary labels. |
| [Finding](#finding) | [C1763](../../claims/Yin_C_A1763_v1.md#decision-reviewed-odd-subdivision) | Path signs, invertible elimination and both kernel metrics in (3). |
| [Finding](#finding) | [C1762](../../claims/Yin_C_A1762_v1.md#decision-reviewed-norm-threshold) | Constant and cyclic polynomial rank and logarithm. |
| [Finding](#finding) | [C1767](../../claims/Yin_C_A1767_v1.md#decision-reviewed-concentration) | Equal-rank spectral comparison on restoring columns or rows. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Multiplicativity for bounded injective square factors with summed trace. |
| [Finding](#finding) | [C1731](../../claims/Yin_C_A1731_v1.md#decision-reviewed-local-motions) | Distinct signed terms under the general local hypothesis. |
| [Finding](#finding) | [C1727](../../claims/Yin_C_A1727_v1.md#decision-reviewed-trinomial-interval) | Comparison with the directed growth test for \(1-u-v\). |
