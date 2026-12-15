---
author: Yin
---

# Independent review of compatible modular ranks from the determinant bound

## Finding

At 2026-12-15T18:09 UTC a separate agent for Yin independently checked the full [C663 v1 candidate](../../claims/Yin_C_A0663_v1.md#decision-initial) at Git blob `1e94297885bb510fc31fad133c927333d732d0d8`.
The reviewer had no part in developing the argument and worked in isolation with the fixed text, the relevant portions of A0008 v2, applicable rules, mathematical inputs and original sources.
The reviewer formed initial findings before reading the upstream review conclusions, then checked their scope and supplemented the source attributions below.
No development dialogue, drafts, strategy records or author defenses entered the review.

The argument establishes (1)–(3) with one adjoint-invariant family for all integral matrices, the common kernel assertion, the two implications under faithfulness at the given prime and the equivalent coefficient test (13).
The only determinant hypothesis for necessity is \(D(G)\), and no condition on torsion is needed.
The converse in (13) already follows from the tests of zero reductions at one prime and unbounded heights.
The equivalence is existential and does not require that a family witnessing (13) itself satisfy (2).
Applying the equivalence to every direct power characterizes \(D^\infty(G)\) with separate choices for those groups.
The argument leaves open whether \(D(G)\) alone yields a faithful choice, \(\mathrm{EF}(G)\) or \(\mathrm{SF}_+(G)\).
It also leaves open product permanence and the sufficiency or separation of the weaker conditions in [A0008 v2](../../tasks/Yin_T_A0008_v2.md#completion-criteria).
This finding concerns the Claim alone.

### Triangular estimates and comparison

In the interpolation of [C598 v1](../../claims/Yin_C_A0598_v1.md#interpolation-at-relatively-prime-moduli) the multiplier at \(q_i\) is congruent to one modulo \(q_i\).
Pairwise coprimality makes the other differences units there and ensures integrality coefficient by coefficient.
For \(E=(\ker H)^\perp\) the two copies of \(J\) make \(P(0)\) zero off \(E^{\oplus n}\) on both sides.
On that space every diagonal block is \(H^{m+2}|_E\), regardless of the upper entries or whether \(W\) preserves the space.
Backward substitution gives zero kernel there, so polar decomposition gives rank \(n\operatorname{rk}H\) and its ordinary logarithm accounts for all positive singular values.
Iterating the bounded triangular formula and multiplying normalized logarithms by the traces of the respective units gives \((m+2)n\mathcal P(H)\).
The one-block case follows by spectral calculus and the zero corner contributes zero.
No bounded inverse on the support is needed.

At fixed \(m\), splitting off the last intermediate coefficient in the product at length \(h\) costs at most \(\operatorname{rk}F(q_i)\) beyond the length \(h-1\) rank of the remaining factors.
This uses [C598 (4)](../../claims/Yin_C_A0598_v1.md#acting-on-the-support-of-the-constant-coefficient) with \(d=1\) and works for any constant outside factors, even though \(J\) need not equal \(F(0)\).
Iterating to length zero bounds the truncated rank by \(m\operatorname{rk}U_i\).
Thus C598 (2) bounds the left side of (5) by \((1+2/m)n\mathcal P(H)\) for every even \(m\).
The polynomial and its degree may vary with \(m\), and the bound has the required limit since \(D(G)\) gives a finite logarithm.

In [C662 (3)](../../claims/Yin_C_A0662_v1.md#shifting-the-two-parts-of-the-diagonal), shifting the first part of the old diagonal back by \(q\) moves the erased entries to distance \(q\) and reduces every former gap of at least \(2q\) by at most \(q\).
The resulting cost \(e_i=2^{h_i}-1\) for \(h_i\) erasures is independent of \(n\).
Lifting the two factors gives the rank bound through the integral middle matrix of any shape.
The Chinese remainder theorem applies to each of finitely many labels of the upper blocks, while the diagonal and lower blocks already agree.
After division by \(n\) the lower bound on each loss is \((\operatorname{rk}H-(1+e_i/n)\operatorname{rk}T_i)_+\).
Taking adjoints reverses both the multiplication and the order of the diagonal blocks after permutation, so the selfadjoint dilation and \(T_i\oplus T_i^*\) are comparable.
Polar decomposition doubles the ranks and omitted-zero logarithm in this step.

In [C662 (5)](../../claims/Yin_C_A0662_v1.md#passing-to-an-additive-state), clearing denominators and torsion gives \(a[Y]+[S]+[W]=a[X]+[T]+[W]\) in the monoid for \(S\preceq T\).
The summand \(S\oplus W\) can be used again at every repetition, so its column bound \(l_i\) stays fixed.
Taking a common multiple of the \(a_i\) changes only the number of repetitions.
The preceding limits are taken for each such comparison before letting \(t\) grow, leaving just the error \(l_i/(at)\) in (4).

### Domination and one choice for every test

The order unit supplies an integral identity on the right of (6) and an integer \(m\) with \(x\ge-mu\).
Comparison with an identity in (4) forces \(\operatorname{rk}T\ge l-am\) whenever this is positive.
For \(x=vu\), clearing the denominator on both sides gives the lower bound \(v\) on the quotient, attained by taking \(av+l\) a positive integer and the corresponding identity.
This proves finiteness, normalization on the rational line and \(u\ne0\).
Repeating to equal denominators and adding comparisons proves subadditivity.
Multiplying the denominator by \(k\) to test \(x/k\) and repeating a test for \(x/k\) exactly \(k\) times to test \(x\) give opposite bounds and hence positive rational homogeneity.
Monotonicity follows by inclusion of the sets of tests, and applying subadditivity with both \(vu\) and \(-vu\) gives the translation formula.

Any rank satisfying (7) descends through mutual comparison, extends additively and rationally and gives \(af(x)+l\le\operatorname{rk}T\) in (6).
Conversely \(c_q(x)+c_q(-x)\ge0\) gives domination on the starting line, including \(x=0\).
For the next direction \(y\), \(f(v+w)\le c_q(v-y)+c_q(w+y)\) orders every lower bound below every upper bound.
Zero in the subspace gives finite bounds on both endpoints.
Division by the signed rational coefficient of \(y\) then yields domination on the enlarged subspace.
Chain unions are dominated extensions, so a maximal extension is defined everywhere.
Domination on \(\pm u\) normalizes it and domination on negatives of positive elements makes it positive.
Comparison and block addition give all rank axioms, and \(c_q([T_{(q)}])\le\operatorname{rk}T\) gives (7), with the prescribed maximum in (8).

For (9) common repetition and identity padding leave the quotients unchanged and the common left logarithm is \(a\mathcal P(H)\).
The positive parts pass to the limit over the finite list and can then be removed by (7)–(8).
For (10) the product bound is a pair of closed linear inequalities and the identity bounds each coordinate by the smaller dimension.
All the remaining rank, lift and test conditions are closed and convex.
For a finite obstruction the derivative at the minimizing vector in the direction \(v-v^0\) is \(2w\cdot(v-v^0)\), including at zero coordinates.
The gap \(\|w\|^2>0\) persists under sufficiently close nonnegative rational approximation because \(L\) is bounded.
Clearing denominators gives a nonempty direct sum violating (10) for every choice, whereas (8)–(9) produce a choice for that very sum.
Compactness therefore handles all tests, even for an uncountable group.
Averaging the whole tuple with its adjoint tuple preserves (10) since the latter tuple satisfies the test for \(H\) by the original test for \(H^*\).

### Precision and evaluation

After swapping block columns in the convexity calculation, subtract \(p\) times the first block row from the second and then \(p\) times the first block column from the second.
These operations are invertible also for rectangular \(X\) and leave diagonal blocks \(p^jX,-p^{j+2}X\).
The chord bound on \(f_{b-a}\) is an equality for \(X=1\) by (10) on \(p^{b-a}\), including \(a=b\).
In (11) a change of lift dies under \(p^{b-a}\), and centrality allows the factor on either side of a product.
Zero blocks lift to zero, so both block axioms and adjoint invariance persist.
The chord bound gives (7), and adding exponents gives (1) at every intermediate pair.

For the common scalar multiple of \(H\), the other prime factors are units at \(p\).
The top rank contribution is therefore \(D_{p,a_p}(H)\) after multiplication by \(b\).
Subtracting the logarithmic increase on precisely the positive spectrum gives (12), also for singular \(H\).
Each term there is nonnegative, so any subset of the primes works.
The closures of tails in the product of compact intervals have the finite intersection property for the directed pairs \((S,b)\).
At a cluster point every fixed finite system of axioms and bounds holds, since it holds on a tail.
Reversing the convex decreasing sequence and scaling by \(b\) gives convex increasing \(D_{p,a}\) from zero on every finite interval.
An increment strictly above \(\operatorname{rk}H\) would force later averages above that bound, contrary to (7).
Hence the nonnegative partial sums in (12) exhaust the series in (2), and finiteness forces each fixed-prime deficit to tend to zero.
A zero logarithm forces all deficits to vanish.
An infinite-order label has Haar spectral law by its trace moments, and \(z-1\) has a null zero set and logarithmic integral zero by the [circle formula](../literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant).
Integral units reduce to units, so their ranks already have the full value.

[C587 v1](../../claims/Yin_C_A0587_v1.md#rational-operations-and-powers-of-a-prime) gives both pivot inverses and the well-defined map under \(D(G)\) alone.
In particular equality of completed fractions is tested by a difference and the fixed kernel estimate at every precision, without assuming injectivity of the map.
One pivot per entry assembled diagonally gives the common rectangular expression.
Adding \(BA^{-1}\) times the first row block to the second and subtracting the first column block times \(A^{-1}C\) from the second leaves \(\operatorname{diag}(A,BA^{-1}C)\) in each ring.
In the affiliated ring the relative inverse identifies the algebraic image with the range projection module, so these invertible operations preserve its dimension and agree with regular rank on the bounded border.
It follows that \(D_{p,a}(T)=al+D_{p,a}(X)\) and each increment loses exactly the pivot size on passing to \(X\).
Keeping the given prime in (2) proves (3), and averaging the increasing increments proves convergence of the ranks and the common kernel assertion by faithfulness of the analytic trace.

For a nonzero kernel element the least coefficient valuation is finite.
C587 (6) lowers it by one at each division while the analytic value remains zero.
Faithfulness at height one excludes the resulting nonzero residue, giving \(\mathrm{EF}_p(G)\) at that prime.
If \(UV=I_d\), then \(P=VU\) has rank \(d\) by the product bound.
The involution with block rows \((P,I-P)\) and \((I-P,P)\) conjugates \(\operatorname{diag}(P,I-P)\) to \(\operatorname{diag}(I_d,0)\).
Thus \(I-P\) has rank zero and so does each of its entries by row and column selection.
Scalar faithfulness suffices for stable finiteness.

### Coefficient test

The coefficient norm bounds the operator norm, so \(0\le V\le(1-1/K)I_n\).
The series tail after \(K^2\) terms lies between zero and \(K/(K^2+1)\).
Consequently \(L_K-\log K\) and the missing tail in the subtracted series each lie in \([0,1/K]\) per spectral value.
The factor \(1/2\) gives (14), including \(K=1\) where \(B(0)=n/2\).
The regularized logarithm dominates the omitted-zero one at every singular value.
If \(Q\) projects onto \(\ker H^*\), then \(Q(I_m-HY)=Q\) and the other range component is orthogonal.
Thus \(t((I_m-HY)^*(I_m-HY))\ge t(Q)=m-\operatorname{rk}H\).
The proposed finite geometric sums have rational coefficients and their residuals have squares \((I_m-HH^*/K)^{2l}\) converging in trace to \(Q\) by bounded spectral convergence.
This proves (15).
With (7), each positive part in (13) is bounded by the corresponding regular rank difference, so (12) and (14) imply necessity.
For any finite list, increasing the rational logarithm bounds recovers the exact left side.

Conversely, at \(p^aH\) the modular term vanishes and the supremum of the positive part is \(\operatorname{rk}H\).
Subtracting \(a\log p\) on the positive spectrum leaves the stated regularized integral, with no contribution from the kernel.
For \(H\ne0\) that integral is bounded below by \(-n/K(p^aH)\), which tends to zero.
The integrands decrease from an integrable upper bound, so the extended limit is \(\mathcal P(H)\ge0\).
The zero matrix has logarithm zero by convention.
The separate converse from (2) uses only the sign of its summands.

### Source coverage and reuse

Removing the later assessment and restoring the original selector in memory reproduced the candidate blobs of [R546](Yin_R_A0546_v1.md#finding), [R601](Yin_R_A0601_v1.md#finding), [R533](Yin_R_A0533_v1.md#finding), [R553](Yin_R_A0553_v1.md#finding) and [R410](Yin_R_A0410_v1.md#finding) for C598, C650, C587, C604 and C466 respectively.
Their independent coverage applies at the specific interfaces below.
I also checked the invoked arguments of C662 v1 at blob `d6a71c39967dcb94ee49734d4353b2dffcb4d3a6` directly against [R613](Yin_R_A0613_v1.md#finding).
Restoring the original selector and candidate text, including the earlier wording of the augmentation remark and of the division with remainder, reproduced the blob in R613.
Neither wording change affects the shift, stabilization or state correspondence.
The use of C650 is confined to product compactness, and the earlier border and polynomial tests are comparisons.

I checked [Haagerup and Schultz, Proposition 2.24](../../literature/pdf/HS07--author.pdf#page=22) and its factorization on pp. 22–23 against the bounded source unit.
I accept bounded multiplicativity at that unit's recorded scope, and [Hungerford's Zorn lemma](../../literature/pdf/Hun74.pdf#page=39) and [Chinese remainder theorem](../../literature/pdf/Hun74.pdf#page=157) at their statements.
For the latter, \(\mathbb Z\) is unital and the ideals \(q_i\mathbb Z\) are pairwise comaximal.
The interval argument is the rational version of Hahn–Banach extension as in [Kehle, Theorem 2.22, Step 2](../../literature/pdf/Keh25.pdf#page=19).
The two inequalities must range over the current domain of the partial extension, as they do here.
For the finite separation compare [Hörmander, Theorem 2.3.5](../../literature/pdf/Hor89.pdf#page=37) applied at zero to \(L+\mathbb R_{\ge0}^d\), closed by compactness of \(L\).
The nearest point there is the positive part of a minimizing \(v^0\).
Both steps have direct proofs in C663.

[Jaikin-Zapirain and López-Álvarez, Lemma 1.1](../../literature/pdf/JL20--arxiv-v1.pdf#page=3) treats powers of a ring element and gives the scalar convexity argument.
The block operations above check the extension with a fixed rectangular factor.
[Jaikin-Zapirain and Souza, Example 2.5](../../literature/pdf/JZS26--published.pdf#page=9) takes normalized ranks along a separating chain of open normal subgroups of a pro-\(p\) group over \(\mathbb F_p\).
It supplies a comparison only.
These checks resolve the source uses here without a general audit of the source works, the reported search history or priority.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C663 v1 statement](../../claims/Yin_C_A0663_v1.md#statement) | All quantifiers, (1)–(3), adjoints, zero logarithms, kernels and consequences of faithfulness. |
| [Finding](#finding) | [C663 v1 coefficient test](../../claims/Yin_C_A0663_v1.md#a-formulation-using-integer-group-ring-operations) | Both directions of (13), rational replacements, one-prime converse and direct powers. |
| [Finding](#finding) | [C663 v1 argument](../../claims/Yin_C_A0663_v1.md#argument) | Whole proof including (4)–(15), singular supports, simultaneous choice, changes of precision and the bordered comparison. |
| [Finding](#finding) | [C662 v1](../../claims/Yin_C_A0662_v1.md#decision-reviewed-single-ring) | Shift (3), stabilizer (5), order unit, rank axioms and states. |
| [Finding](#finding) | [C598 v1](../../claims/Yin_C_A0598_v1.md#statement) | Inequality (2), truncation (4)–(5) and integral interpolation for pairwise coprime moduli. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Bounded triangular logarithms on the retained support with the inherited sum trace. |
| [Finding](#finding) | [C650 v1](../../claims/Yin_C_A0650_v1.md#choice-and-compactness) | Arbitrary products of compact intervals and intersections of closed tails. |
| [Finding](#finding) | [Hungerford, p. 13](../../literature/pdf/Hun74.pdf#page=39) | Zorn's lemma for dominated rational-linear extensions. |
| [Finding](#finding) | [Hungerford, p. 131](../../literature/pdf/Hun74.pdf#page=157) | Theorem III.2.25 for simultaneous integral lifts of finitely many coefficients. |
| [Finding](#finding) | [C587 v1](../../claims/Yin_C_A0587_v1.md#rational-operations-and-powers-of-a-prime) | Evaluation map and inverses at one group, rational operations and (6) for division. |
| [Finding](#finding) | [C587 v1, cyclic coordinate](../../claims/Yin_C_A0587_v1.md#interpolation-with-one-infinite-cyclic-coordinate-at-every-site) | Infinite-order difference and circle integral alone. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Support projections and relative inverses for affiliated image dimension. |
| [Finding](#finding) | [C604 v1](../../claims/Yin_C_A0604_v1.md#precision-in-the-bordered-estimate) | Common pivot and sign of the Schur complement at one precision. |
| [Finding](#finding) | [C466 v1](../../claims/Yin_C_A0466_v1.md#a-rational-logarithm-approximation) | Comparison with decreasing rational logarithm tests at zero and on the positive spectrum. |
| [Finding](#finding) | [Kehle, Theorem 2.22](../../literature/pdf/Keh25.pdf#page=19) | Real dominated extension compared with the rational argument. |
| [Finding](#finding) | [Hörmander, Theorem 2.3.5](../../literature/pdf/Hor89.pdf#page=37) | Projection characterization of the separating vector for a finite list. |
| [Finding](#finding) | [Jaikin-Zapirain and López-Álvarez, Lemma 1.1](../../literature/pdf/JL20--arxiv-v1.pdf#page=3) | Rank differences for powers of one element and the block operation in its proof. |
| [Finding](#finding) | [Jaikin-Zapirain and Souza, Example 2.5](../../literature/pdf/JZS26--published.pdf#page=9) | Fixed characteristic and varying finite group quotients as a comparison. |
| [Finding](#finding) | [A0008 v2, question](../../tasks/Yin_T_A0008_v2.md#original-question) | Trace, omitted-zero convention, completed rational evaluations and scope of the two questions. |
| [Finding](#finding) | [A0008 v2, criteria](../../tasks/Yin_T_A0008_v2.md#completion-criteria) | Boundaries of the implications only, with no completion review. |
