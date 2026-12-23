---
author: Yin
---
# Two columns and diagonal pivots with amenable intersections

For a two by two matrix over a right-orderable group the two entries of one row may each have nonamenable support groups.
The intersection of the two groups of differences can suffice for the rank, the logarithmic determinant and the action in Bergman's question.
A related condition applies to arbitrarily many diagonal pivots with a last row and column.

I developed these consequences of [C1423](Yin_C_A1423_v1.md#statement) for Yin on 23 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract), along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).

## Statement

Let \(K\) be a commutative field and \(G\) a right-orderable group.
For \(a\in KG\) use the groups
\[
             L(a)=\langle g h^{-1}:g,h\in\operatorname{supp}a\rangle,\qquad
             R(a)=\langle g^{-1}h:g,h\in\operatorname{supp}a\rangle.
\]
Use the trivial group for an empty support.
Consider either of the following matrices.

1. Let \(A=\begin{pmatrix}a&b\\ c&d\end{pmatrix}\).
   Assume that at least one of
   \[
        L(a)\cap L(b),\qquad L(c)\cap L(d),\qquad
        R(a)\cap R(c),\qquad R(b)\cap R(d)                           \tag{1}
   \]
   is amenable.

2. Let
   \[
                     A=\begin{pmatrix}
                         \operatorname{diag}(p_1,\ldots,p_n)&v\\
                          w&d
                        \end{pmatrix},\qquad p_i\ne0,              \tag{2}
   \]
   with \(v\) a column and \(w\) a row.
   For each \(i\) with \(w_i\ne0\) and each \(g\in\operatorname{supp}v_i\) form the subgroup \(g^{-1}L(p_i)g\).
   Assume that the intersection for any two **different indices \((i,g)\)** is amenable, even if the two subgroups coincide.
   The same conclusions hold with the condition imposed on the transpose with all group elements inverted.

### Formal action

Fix any right order, with the [series action of C1421](Yin_C_A1421_v1.md#definition-of-the-series-action-and-its-leading-label).
In case 1 with \(a,c\ne0\), the map induced by the second column on the kernel of the first column on \(E(G)^2\) is zero or bijective, with the same alternative for all orders.
This is the assertion asked for in [Bergman, Questions 12–13](../literature/pdf/Ber19--berkeley.pdf#page=14) under hypothesis (1).
In case 2 the analogous assertion holds on the kernel of the first \(n\) columns on \(E(G)^{n+1}\).
In both statements it is enough for the indicated intersections to have group algebras over \(K\) satisfying the right Ore condition.

### Analytic conclusions

For \(K\subseteq\mathbb C\), use the [notation of C1422](Yin_C_A1422_v1.md#statement) for regular rank, logarithms, the division closure \(D_G\) and the logarithmic ring \(\mathscr L_G\).
In both cases the following hold.

* The regular rank \(r\) is an integer and the omitted-zero logarithm \(\mathcal P_G(A)\) is finite.
  There is an \(r\)-square submatrix invertible over the affiliated algebra, and its inverse, the Moore–Penrose inverse of \(A\) and both support projections have entries in \(D_G\cap\mathscr L_G\).
  In the situations of the formal assertion, the bijective alternative gives full rank and the zero alternative gives rank one less than full.
* As in [C1422, (1)](Yin_C_A1422_v1.md#individual-and-local-assertions), a finite list of word identity tests and polynomial vanishing tests on the specified complex coefficients \(z_j\) suffices for the same conclusions about rank, inverses and projections on all right-orderable markings agreeing on these tests, and for a bound
  \[
                 \mathcal P(A')\ge
                   \log|Q(z')|-C\log(2+\max_j |z_j'|),              \tag{3}
  \]
  with a fixed integer polynomial \(Q\) nonvanishing throughout these tests and a finite constant \(C\).
  Take the maximum to be zero for no terms.
  The rank approximation assertions of [C1422, (3)](Yin_C_A1422_v1.md#approximation-without-an-order-on-the-approximants) hold, including for arbitrary approximating groups with the same word identity data through length \(R\), at error \(o(1/\log R)\) for fixed coefficients and fixed limit matrix.

If the indicated intersections have derived length at most \(h\), dimensions are at most \(k\) and there are at most \(m\) specified terms, the finite lists for the rank and choice of polynomial in (3) and a common nonnegative integer \(C(k,m,h)\) are computable.
Thus for integral matrices of total absolute coefficient sum at most an integer \(B\) in these subclasses, taking the collected terms,
\[
                     \mathcal P_G(A)\ge-C(k,B,h)\log(2+B).           \tag{4}
\]
Neither ambient solvability nor solvability of the separate groups of differences is required.

## Argument

### Row tests and diagonal pivots

For a two by two matrix with all entries nonzero take the Schur expression \(S=d-c a^{-1}b\).
It acts on series by the scalar bijections and their inverses.
The kernel of the first column consists of \((-\eta c a^{-1},\eta)\) as \(\eta\) varies over the series space, so the action in question is \(S\).
One has
\[
                       S b^{-1}=d b^{-1}-c a^{-1}.                 \tag{5}
\]
For \(u\) any label of \(a\), write \(c a^{-1}=(c u^{-1})(a u^{-1})^{-1}\), with the denominator in the group algebra of \(L(a)\).
Do the same for \(b\).
The first intersection in (1) therefore gives the [intersection hypothesis of C1423](Yin_C_A1423_v1.md#the-hypothesis-on-intersections).
The expression in (5) is zero or bijective on series and so is \(S\).
For the second intersection use
\[
                         -a c^{-1} S=b-a c^{-1}d
\]
and multiply by \(d^{-1}\) on the right.
All nonzero outer factors and their inverses have strictly increasing bijective leading maps.
Hence in the nonzero case the same is true for \(S\), by composing these maps with that of C1423.
If some entry vanishes but \(a,c\ne0\), the formal assertion follows immediately from the parametrization.

For (2), solve the first \(n\) equations with the last input \(\eta\) free.
This gives the last output \(\eta S\) with
\[
                       S=d-\sum_i w_i p_i^{-1} v_i .
\]
Each occurrence of a label \(g\) in \(v_i\) gives a scalar multiple of
\[
             (w_i g)(g^{-1}p_i g)^{-1}
\]
and \(L(g^{-1}p_i g)=g^{-1}L(p_i)g\).
Normalize each denominator by right translation as before.
The remaining polynomial \(d\) can be included with denominator \(1\) and trivial subgroup.
C1423 gives the formal assertion and the increasing bijective leading map in the nonzero case.

### Column tests by the pairing of the two orders

Write \(a^\vee\) for the \(K\)-linear map inverting the group elements, an anti-involution of the group algebra.
For a matrix use transpose as well.
A row test on \(A^\vee\) is the corresponding column test on \(A\), since \(L(a^\vee)=R(a)\).
The Schur expression made with the transposed diagonal pivot is \(S^\vee\), where products are reversed and each inverse is taken to the inverse of the image.

Pair the series space for the given order with the one for the opposite order by
\[
                           \langle \xi,\eta\rangle=\sum_g \xi_g\eta_g .
\]
Only finitely many labels occur in both supports, since an infinite intersection would have an infinite strictly decreasing sequence and the opposite order excludes it.
This bilinear pairing is nondegenerate by the monomials.
For \(p\in KG\) one has \(\langle\xi p,\eta\rangle=\langle\xi,\eta p^\vee\rangle\) by translation.
For \(p\ne0\) the corresponding identity with inverses follows by substitution using bijectivity on both spaces.
Thus the same formula holds for \(S,S^\vee\).

If \(S^\vee\) acts by zero, so does \(S\).
Otherwise let \(m\) be the increasing bijection giving the smallest label of \(\eta S^\vee\) from the smallest label of \(\eta\) in the original order.
For \(\xi\) with largest label \(x\), the coefficient of \(\xi S\) at \(y\) pairs \(\xi\) with \(y S^\vee\).
It is zero if \(m(y)>x\) and nonzero if \(m(y)=x\), since in the equality case the supports meet exactly at \(x\).
Thus the leading map of \(S\) is \(m^{-1}\).
The [leading-label observation of C1421](Yin_C_A1421_v1.md#division-at-a-moving-largest-label) proves bijectivity.
This gives all the remaining formal assertions without assuming that injectivity of an arbitrary map implies surjectivity of its adjoint.

### Analytic evaluation and tests

Over a subfield of \(\mathbb C\), all nonzero scalar group-ring elements are units in \(\mathscr L_G\), by [C1418](Yin_C_A1418_v1.md#statement) and the [logarithmic unit criterion](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms).
In (5), its row-switched counterpart and the expansion for (2), the finite identities of C1423 prove zero or its [determinant estimate (6)](Yin_C_A1423_v1.md#evaluation-and-logarithmic-cost) proves invertibility in the same ring.
In the row case the outer factors relating the tested sum to \(S\) are units of this ring.
The same is true after using the transpose with inverted labels.
Indeed on group matrices the latter operation is the adjoint followed by coefficient conjugation implemented by the antiunitary fixing each basis vector.
It extends to the affiliated algebra, preserving \(D_G\) and \(\mathscr L_G\), and preserves rank and ordinary logarithm for square matrices by polar decomposition and conjugation.
This also identifies the two zero alternatives.

For a zero entry in case 1 with no distinguished pivot, use rank zero for the zero matrix.
Otherwise permute a nonzero entry into the pivot position.
The Schur expression is zero, a nonzero group-ring entry or a signed product of three units including one inverse, since an entry other than the pivot vanishes.
In both cases 1 and 2, the pivot block thus suffices for the stated submatrix in the deficient case and the whole matrix works at full rank.
The inverse lies in matrices over \(D_G\cap\mathscr L_G\) by elimination with scalar pivots.
The [support and inverse formulas of C1420](Yin_C_A1420_v1.md#projections-and-the-moorepenrose-inverse) give the rest.
At full rank the ordinary logarithm is the sum of those of the scalar pivots, by [multiplicativity and elementary shears](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero).
At deficient rank the [equal-rank submatrix comparison](Yin_C_A1420_v1.md#reducing-to-scalar-sums) gives a lower bound by the sum over the selected pivots.

For the local assertions use [the proof of C1422](Yin_C_A1422_v1.md#removing-the-order-from-the-tests) with (6) of C1423 in place of (3) of C1421.
Here are the changes in the finite certificates.

* The zero identities in C1423 use ordinary polynomial identities and two-sided scalar inverse rules, including after transposition.
  Thus they persist whenever the finitely many tested group-ring scalars stay nonzero in another right-orderable marking.
  At rank deficiency, elimination with the initial pivots gives a factorization of \(A\) of inner size \(r\) using only these rules, as in [C1422, (6)](Yin_C_A1422_v1.md#rank-error-from-the-scalar-inverse-rules).
  At full rank the factorization is trivial.
  Consequently the rank error and [moment proof](Yin_C_A1422_v1.md#the-rate) apply with the displayed pivots, using the full-rank submatrix already found.
* The lower bound for each tested sum uses a finite identity with the largest-label comparisons of C1423.
  Its lower estimate is a sum of logarithms of absolute values of nonzero coefficients minus ordinary logarithms of nonzero group-ring scalars.
  To pass to the actual pivots one adds or subtracts logarithms of other nonzero group-ring scalars.
  Bound the positive contributions of those scalars below by the logarithm of a leading absolute coefficient via [the equal-level comparison](Yin_C_A1418_v1.md#keeping-only-terms-at-equal-levels), and the subtracted ones above by the logarithm of the absolute coefficient sum.
  Thus the clearing of numerical denominators and removal of order from the tests are exactly as in C1422.
  All identities may use coefficients in the field generated by the input coefficients, since the assumed amenability gives the Ore condition also over that field.
  No coefficient conjugation occurs in the formal inverse rules for the column tests.

Finally the uniform search of [C1422](Yin_C_A1422_v1.md#bounded-derived-length) works with the new hypotheses.
After collecting labels the subgroups in (1) and (2) each have finite generating lists of words.
For two such lists the failure of the intersection to have derived length at most \(h\) has a finite witness.
Supply a tuple of words in each list representing the same tuple of group elements, on which the derived word of depth \(h\) is nontrivial.
Conversely such a witness proves failure by the derived word criterion there.
Requiring any one of the conditions in (1), or the finite conjunction in (2) with the option of transposition, therefore still allows finite witnesses of exclusion.
Nonzero pivots and the specified support choices are checked by finite tests.
All numerical and group-ring identities proving the conclusions are enumerable as in C1422, so the same finite search and the two-order test give (3) uniformly.
The integral specialization gives (4).

## Current assessment

[Selected decision](#decision-reviewed-two-columns)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T14:47 |
| status | open |
| reason | The two-column applications, transposition and specialization arguments await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two-column and diagonal-pivot tests, formal actions, analytic alternatives, rational supports, local and uniform bounds and approximation. |
| argument | [Argument](#argument) | Right fraction differences, formal transposition by the opposite-order pairing, determinant bounds, finite certificates and derived length of intersections. |
| dependency | [C1423](Yin_C_A1423_v1.md#decision-reviewed-support-intersections) | Pairwise Ore intersections, the leading map, the finite identities and the analytic bound. |
| dependency | [C1421](Yin_C_A1421_v1.md#decision-reviewed-ore-cosets) | Scalar series actions, the leading-label criterion, amenable Ore subgroups and the two-column convention. |
| dependency | [C1422](Yin_C_A1422_v1.md#decision-reviewed-amenable-blocks) | Order-free tests, bounded derived length search, rank approximation including the representation convention. |
| dependency | [C1420](Yin_C_A1420_v1.md#decision-reviewed-abelian-blocks) | Idempotent and positivity construction of the projections and inverse, and equal-rank comparison. |
| dependency | [C1418](Yin_C_A1418_v1.md#decision-reviewed-ordered-matchings) | Logarithmic bounds for single scalars. |
| dependency | [HS07, U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Affiliated logarithmic ring, inversion and ordinary determinant multiplicativity. |
| dependency | [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Trace on matrices and elementary shears. |
| support | [Ber19](../literature/pdf/Ber19--berkeley.pdf#page=14) | Bergman, final preprint, §9, p. 14, for Questions 12 and 13. |

### Decision reviewed-two-columns

| Field | Value |
| --- | --- |
| date | 2026-12-23T14:54 |
| status | proved |
| reason | I accept the proof after R1380 with its two clarifications. The tests retain all word and coefficient equalities along with nonvanishing of the inverted scalars. The finite lists generate each group before intersection, with paired words witnessing a derived-length violation in the intersection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two-column and diagonal-pivot tests, formal actions, analytic alternatives, rational supports, local and uniform bounds and approximation. |
| argument | [Argument](#argument) | Right fraction differences, formal transposition by the opposite-order pairing, determinant bounds, finite certificates and derived length of intersections. |
| dependency | [C1423](Yin_C_A1423_v1.md#decision-reviewed-support-intersections) | Pairwise Ore intersections, the leading map, the finite identities and the analytic bound. |
| dependency | [C1421](Yin_C_A1421_v1.md#decision-reviewed-ore-cosets) | Scalar series actions, the leading-label criterion, amenable Ore subgroups and the two-column convention. |
| dependency | [C1422](Yin_C_A1422_v1.md#decision-reviewed-amenable-blocks) | Order-free tests, bounded derived length search, rank approximation including the representation convention. |
| dependency | [C1420](Yin_C_A1420_v1.md#decision-reviewed-abelian-blocks) | Idempotent and positivity construction of the projections and inverse, and equal-rank comparison. |
| dependency | [C1418](Yin_C_A1418_v1.md#decision-reviewed-ordered-matchings) | Logarithmic bounds for single scalars. |
| dependency | [HS07, U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Affiliated logarithmic ring, inversion and ordinary determinant multiplicativity. |
| dependency | [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Trace on matrices and elementary shears. |
| support | [Ber19](../literature/pdf/Ber19--berkeley.pdf#page=14) | Bergman, final preprint, §9, p. 14, for Questions 12 and 13. |
| review | [R1380](../audits/reviews/Yin_R_A1380_v1.md#finding) | Independent inspection of both classes, formal and analytic elimination, the finite tests, rank errors and estimates. |
