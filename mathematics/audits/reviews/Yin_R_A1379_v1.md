---
author: Yin
---
# Cancellation on intersections of supports in ordered division

## Finding

At 2026-12-23T14:46 UTC I completed an independent review for Yin of [C1423 v1 through its initial decision](../../claims/Yin_C_A1423_v1.md#decision-initial) dated 2026-12-23T14:42 UTC.
I was a separate agent with no role in developing the proof.
I read the fixed submission, the prerequisites at their invoked scope, the governing rules and neutral references.
I received no development discussion, defense or earlier review of this submission.

**The full claim passes.**
The argument establishes the cut identity, the alternative for every right order and the complex estimate under (2).
For general numerators in \(\mathcal V\) the hypothesis concerns the specified \(W_i\).
The simplification to pairwise subgroup intersections applies to the stated polynomial numerators.
This finding addresses the claim alone.

### Why the projection recovers the part above the cut

The finite family closed under intersections admits the compatible retractions of C1421 because right Ore descends by taking one nonzero coset component of a common multiple.
On a part through \(u\) of the finite coset partition, translating by \(u^{-1}\) places all contributions in the same intersection subgroup.
For each original coset \(Jt\) containing \(u\), the multiplier \(ut^{-1}\) belongs to \(J\).
Compatibility and right linearity therefore identify the prescriptions on that part, including after any right translation.
This proves the asserted module property using finite fraction relations.
An interval restriction of a numerator is fixed by evaluation after projection because each restricted coset term is a difference of two truncated right fractions from C1421.
Moving its representative inside conjugates the denominator, and \(F_b^{-1}(y)=\min_s ys^{-1}\) over its support gives (4).

Right multiplication by \(p_i\) preserves the left cosets of \(H_i\), so injectivity on each coset confines the solution to \(W_i\).
Cancellation puts every restriction of \(Y_i\) in the domain of \(P\).
For a possibly infinite right hand side the largest exception argument still works, since at \(F_p(x)\) only a larger input could cancel the maximizing term from \(x\).
An infinite strictly increasing sequence of reachable labels would have a subsequence with nonincreasing starts.
An earlier word embedded in a later one then contradicts increase, since inserting letters lowers the output weakly.
If there were infinitely many languages, selecting successive largest representatives of as yet unchosen languages would give a strictly increasing chain of upward closed languages.
Words in the successive differences would contradict the same subsequence lemma.

The classes above the cut thus give a finite triangular system.
A letter acts on a class by taking the language of continuations, and a maximizing letter supplies a nonzero diagonal polynomial.
Taking the convex hull of \(F_p(J)\) adds no other points of \(F_p(R)\), so the projected right hand sides evaluate to their original values.
Uniqueness holds in the whole series space, even if projection initially gives no support control within an individual class.
This proves (5).
Now \(\sum_iP(Y_i)=0\) holds by finite fraction identities, and (4) applied with \(L=Dp_i\) gives (3) in the stated factor order.
The projection itself need never be evaluated in another order.
The set formula for each translated cut transfers the inclusion, and the empty cut forces an empty sum.

### Leading terms and surjectivity

Conjugating numerator subgroups transports (2) under left multiplication, and a singleton summand requires only the trivial subgroup for its intersections.
The two inverse leading maps applied to \(v(q_j)<F_{b_j}(F_{c_j}(z))\) give a label strictly below \(z\).
The same finite comparisons preserve the leading coefficient across nearby orders.
Right translation by \(x^{-1}\) reduces a series led by \(x\) to one led by \(1\), and a smaller input gives strictly smaller output.

The countable reduction preserves each selected fraction and shrinks the support covers.
The restriction of the original order witnesses nonvanishing there, so the empty-cut assertion excludes vanishing even for orders of the subgroup that do not extend.
The identifications on left cosets intertwine inverses by uniqueness.
Diagonal extraction preserves right invariance and gives finite range of \(w_x\) by local constancy, hence both unbounded directions of \(xw_x\) for a nontrivial group.

For a missed \(y\), any \(u\in Ih\setminus Ig\) lies in \(Jg\cap Ih\).
This gives \(xg<u\le xh\) eventually on the cofinal side and \(xg\le u<xh\) eventually on the coinitial side, including terminal constant sequences.
Thus both limiting orders refine strict inclusion of translates of \(I\).
Transferring the two lower segments in opposite directions yields \(Iw_-=Iw_+\).
Eventual constancy and cofinality put \(Iw_-\) strictly below \(y\) and \(Jw_+\) strictly above it, contradicting complementarity.
The leading-label criterion of C1421 now applies to all series.

### Analytic evaluation

The one-entry case of C1418 gives full rank and finite logarithm for each nonzero denominator.
The inverse of a diagonal block has upper right entry \(b_j^{-1}c_j^{-1}\), so \(q_jb_j^{-1}c_j^{-1}\) enters the Schur complement with a plus sign.
Right invariance preserves the stated level comparisons at every site.
The two connecting entries of coefficient \(-1\) survive at equal levels, whereas every \(q_j\) disappears.
The remaining triangular diagonal consists of the two indicated maximizing monomials per block and \(az\).
For matrix size \(N\), subtracting \(N\log t\) gives the summed trace of \(\log(M^*M+t^{-1}I)\), decreasing to \(2\ell_G(M)\) in trace by monotone convergence from a bounded upper value.
The same factor two occurs on both sides.
The triangular lower bound is finite, and eliminating the blocks by logarithmic shears subtracts precisely \(\sum_j(\ell_G(b_j)+\ell_G(c_j))\).
The translation contributes zero.
This gives (6) and the unit criterion, including the case of no blocks.

### Examples and source scope

For polynomial numerators, the two left cosets through \(u\) intersect in \((u(H_i\cap H_j)u^{-1})u\).
Simultaneous right multiplication of numerator and denominator by \(b^{-1}\) preserves the fraction and places all denominator labels in the indicated ratio subgroup.
The nonamenable case is genuine.
For example, use the two factors in a lexicographically ordered \(F_2\times F_2\), with each denominator supported on the identity and the two free generators of its factor.
The factors have trivial intersection.
I checked the free group order in [Rolfsen, Ordered Groups and Topology, Luminy 2001, p. 4](https://www.math.ubc.ca/~rolfsen/papers/luminynotes/lum.pdf#page=4) at the statement level.
[Linnell, Proposition 2.2](../literature/Lin06/Yin_U001.md#free-subgroup-obstruction) excludes right Ore for each factor, while [Theorem 2.6](../literature/Lin06/Yin_U001.md#amenable-domain-localization) supplies it for amenable subgroups since the order gives the domain property.

I found the source support adequate for the uses above.
I checked the finite alphabet proof in C521 and its identification with [Higman's lemma, Definition 1.3.5 and Lemma 1.3.8, pp. 15–16](https://www.mpi-inf.mpg.de/fileadmin/inf/rg1/Documents/script-1-2.pdf#page=2).
Only subsequence inclusion is needed, independently of any order on group products.
I checked the analytic hypotheses against the recorded Haagerup–Schultz source inspection and the matrix conventions of C513.
I used the cited results within their specified scope without a fresh audit of the original publications or of the full prerequisite claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1423 statement](../../claims/Yin_C_A1423_v1.md#statement) | All hypotheses, polynomial specialization, order-independent alternative, leading map, finite identities, transfer of lower cuts and complex evaluation. |
| [Finding](#finding) | [C1423 argument](../../claims/Yin_C_A1423_v1.md#argument) | Whole proof through (6), including projection, infinite right hand sides, countable reduction, both limit orders and the block estimate. |
| [Finding](#finding) | [C1421](../../claims/Yin_C_A1421_v1.md#decision-reviewed-ore-cosets) | Scalar division, bijectivity criterion, Ore descent, truncation, compatible retractions, finite identities and matrix levels. |
| [Finding](#finding) | [C521](../../claims/Yin_C_A0521_v1.md#word-supports-and-finite-sums) | Finite alphabet subsequence lemma in both finiteness arguments. |
| [Finding](#finding) | [C1418](../../claims/Yin_C_A1418_v1.md#decision-reviewed-ordered-matchings) | One-entry rank and determinant estimate and equal-level comparison (3). |
| [Finding](#finding) | [HS07 U001](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring, inversion and ordinary determinant multiplicativity. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Summed matrix trace and elementary block shears. |
