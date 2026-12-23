---
author: Yin
---
# Approximate kernel ranks suffice away from an arbitrarily small spectral tail

For extensions by locally indicable groups I give finite kernel tests controlling all but a prescribed mass of the positive singular values.
The tests need only approximate a common rank denominator.
They need no bound on ranks outside the finite list.
A second rank obtained from regularized logarithms allows the quotient argument to work without treating small positive ranks as zeros.

I developed this argument on 23 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract), along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It combines [C1474](Yin_C_A1474_v1.md#statement) with [the rank comparison of C814](Yin_C_A0814_v1.md#statement), [the boxes of C1438](Yin_C_A1438_v1.md#boxes-in-the-ordered-image) and [the kernel tests of C1440](Yin_C_A1440_v1.md#statement).

## Statement

Fix \(d\ge1\) integral, \(0<\varepsilon<1\) rational, finitely many group letters, a finite tuple \(z\) of parameters and a finite rectangular matrix \(X\) of sums of group words with coefficients in \(\mathbb Z[z,\bar z]\).
There is an algorithm giving a rational \(\delta>0\), an integer \(C\ge1\) and a finite list \(\mathcal T\) of such matrices, possibly of other dimensions.
Take any discrete group \(G\), any \(N\lhd G\) with locally indicable quotient, arbitrary values of the letters in \(G\) and any complex values of the parameters.
Use a test \(T\in\mathcal T\) if every word of its presentation belongs to \(N\).
Write \(r_Z\) for the regular rank, \(n_Z(s)\) for the trace of the singular tail strictly above \(s>0\) and \(L_\pm(Z)\) for the integrals of the positive and negative parts of the logarithm on the positive singular spectrum.
All matrix traces sum the group traces on the diagonal.

Suppose
\[
             \operatorname{dist}(r_T,d^{-1}\mathbb Z)\le\delta
                                 \qquad(T\ {\rm used}).              \tag{1}
\]
Then \(\operatorname{dist}(r_X,d^{-1}\mathbb Z)<\varepsilon\), independently of any logarithmic assumption.
Moreover, put
\[
                A=C\left(1+\sum_{T\ {\rm used}} L_-(T)\right).
\]
If \(A<\infty\), then
\[
             r_X-n_X(e^{-A})<\varepsilon,\qquad
                  L_{-,(r_X-\varepsilon)_+}(X)\le n A,                \tag{2}
\]
where \(n\) is the number of columns and the partial integral is as in [C1473](Yin_C_A1473_v1.md#marked-quotients-and-the-spectral-estimate).
In particular all tests are integral for an integral input without parameters.
The procedure is uniform in the quotient and the marking.
It does not give a bound for the omitted final mass under (1).
For an actual common denominator on the whole kernel the [full integral estimate of C1440](Yin_C_A1440_v1.md#word-matrices) remains stronger in this respect.

## Argument

### Two ranks in a limiting table

Use words in the free group on the letters and record their equality in the marked subgroup \(Q\) of the quotient.
As in [C1439](Yin_C_A1439_v1.md#table-conditions), for each finite tuple generating a subgroup \(H\) of \(Q\) record a sign on every integer vector of exponents of its tuple letters.
If \(H=1\) take all signs zero.
Otherwise require an additive total preorder with nontrivial ordered quotient \(\Gamma\), killing the exponent vectors of all relations on the tuple.
At least one tuple letter has nonzero sign.
Thus \(\pi:H\to\Gamma\) is onto a nonzero finitely generated ordered free abelian group.
These requirements are closed, with failures witnessed by finite word and sign tests.
At an actual instance use any onto map to \(\mathbb Z\) at each nontrivial tuple subgroup.
Local indicability gives all these choices.

Use kernel expressions formed from kernel words, parameters and their conjugates, integers, arithmetic, adjoints and entries of matrix relative inverses.
Here kernel words are words trivial in \(Q\), with no condition of triviality in \(G\).
Also use polynomials \(\sum a_i w_i\) with kernel expressions \(a_i\) and arbitrary words \(w_i\).
Take ranks \(h\le s\) on their matrices, with values in \([0,\min(m,n)]\) in each size \(m\)-by-\(n\).
The requirements on these real coordinates are the following.

1. Both are normalized Sylvester matrix ranks.
   Use formal ring operations and impose zero \(s\)-rank on the defining relations specified below.
   Require \(s\) to respect adjoints, and \(s(\sum_j a_j^*a_j)\ge s(a_i)\) for each finite list of kernel expressions and each \(i\).
2. On matrices of kernel expressions require \(s=h\) with values in \(d^{-1}\mathbb Z\).
3. For each nontrivial tuple above and each polynomial matrix \(Y\) with coefficients in the kernel expressions and words in the tuple, impose
   \[
        |P|h(Y)-n|(P+S)\setminus P|\le h(Y[P])\le |P+S|h(Y)           \tag{3}
   \]
   using \(n\) columns, the finite set \(S\) of displayed degrees with zero added and any finite nonempty set \(P\) of distinct degrees represented by tuple words \(g_a\).
   The block at \(a,b\in P\) of \(Y[P]\) is \(g_a Y_{b-a}g_b^{-1}\), using the sum of terms of degree \(b-a\).
   Equality of these degrees and all counts are determined by finite sign tests.
   One can use any tuple words as representatives.

Here are details on the syntax and the algebra meant by these requirements.
Use a free unital involutive ring on the letters and parameters and on symbols for entries of the relative inverses in the kernel syntax, with one symbol for each specified entry and input expression.
Use adjoints for inverse group letters.
Impose group unitarity, centrality of parameters, the four Moore–Penrose equations for each specified inverse, and conjugation of kernel expressions by words by substituting the conjugated kernel words.
In the last requirement the parameters do not change.
There are no relations forcing the kernel words to be the identity.
Use matrix ranks on free polynomials in the symbols, allowing the formal involution, so equality by expansion is decidable.
Every free polynomial represents a sum of the required form after moving word factors to the right by the conjugation relations.
All requirements involving kernel words are conditional on the corresponding finite tests.
One may include every rewriting into this form as an explicit zero-rank relation.
On any one marked group use the subring of symbols with valid kernel word conditions, leaving other coordinates unconstrained except for the ambient compact bounds.
In (3) use the specified presentation before collecting degrees.

Zero \(s\)-rank elements form a two-sided ideal, by the rank axioms and subadditivity from factoring a sum through a block diagonal.
Both ranks descend modulo it since \(h\le s\), by subadditivity and the entrywise bound on a matrix rank.
It contains all the specified relations.
The kernel expressions in this quotient give a unital star-regular ring \(B\) with faithful \(s\), since the involution is positive definite by the inequality in condition 1, and the relative inverse equations give the required inverses.
Conjugation by each word preserves \(B\).
Use the abstract crossed product \(B*Q\) with a word lift for each label.
The conjugations and twisting factors are those in the quotient ring, with changing a representative corresponding to multiplication by a unit of \(B\).
There is a homomorphism of this crossed product into the quotient ring and we pull the two ranks back along it.
Injectivity on the crossed product is unnecessary.

By the [finite length argument of C1439](Yin_C_A1439_v1.md#corners-of-a-formal-table), \(B\) is semisimple Artinian since its faithful rank has the indicated denominator.
For each orbit of primitive central idempotents of \(B\), take a minimal projection \(p\) in a representative block with stabilizer \(L\le Q\).
Use the [matrix coordinates of C1436](Yin_C_A1436_v1.md#matrix-units-on-an-orbit) on the abstract crossed product.
Its corner is \(F*L\) with \(F=pBp\) a division ring, and \(h(p)=s(p)=c>0\).

On this corner \(h/c\) satisfies the cyclic hypothesis of C814.
Indeed in a tuple subgroup \(H\le L\), one may change the representatives in (3) to homogeneous corner units.
The replacements are by row factors \(v_a g_a^{-1}\) and column factors \(g_b v_b^{-1}\), with reverse factors \(g_a v_a^{-1}\) and \(v_b g_b^{-1}\), so the ranks agree by factorization both ways.
This gives [C1438, (3)](Yin_C_A1438_v1.md#boxes-in-the-ordered-image) for \(h/c\), including for matrices over \(F*H\) obtained in another compression.
Use its box proof with any surjection \(\Gamma\to\mathbb Z\).
The transverse boxes in the kernel of that map give the truncation in its last coordinate, whose relative boundary then tends to zero as the length increases.
Only (3) for the same tuple throughout and the rank axioms are used.
Every nontrivial finitely generated subgroup of \(L\) admits such a map, so the finite-abelianization test subgroup is just the identity.
On \(F\) the two normalized ranks agree and are integral by elimination.
[C814](Yin_C_A0814_v1.md#decision-reviewed-rank-comparison) applied to \(h/c\le s/c\) makes them equal and integral everywhere on \(F*L\).
The orbit coordinates preserve ranks by factorization in both directions on the corresponding supports.
Summing their ranks, with factors \(c\in d^{-1}\mathbb Z\), proves
\[
                            h(X)=s(X)\in d^{-1}\mathbb Z .             \tag{4}
\]

### Finite accuracy and kernel matrices

All tests above are finite word or sign tests and closed rational linear inequalities on finitely many real ranks, allowing finite disjunctions for the grid.
Use a growing enumeration of the tests.
At stage \(j\) use the first \(j\) tests with every numerical inequality relaxed by \(1/j\), treating an equality by the two inequalities.
For a grid condition allow distance at most \(1/j\).
Keep the word and sign tests exact and the rank variables in fixed compact intervals \([0,\min(m,n)+1]\), imposing the sharper size bounds among the enumerated conditions.
Find a stage at which every such finite assignment satisfies
\[
           \operatorname{dist}(s(X),d^{-1}\mathbb Z)<\varepsilon,
                       \qquad s(X)-h(X)<\varepsilon/4 .              \tag{5}
\]
Include the coordinates for \(X\) throughout.
This search is effective by enumeration of the finite sign choices and elementary elimination of real variables in rational linear inequalities, splitting disjunctions.
A failure at every stage would give a subsequence eventually constant on each discrete coordinate with a limit on each rank coordinate by diagonal compactness.
The limit would satisfy all conditions and violate (5), contradicting (4).
Fix the successful stage and write \(\eta=1/j\).

For each kernel expression matrix whose grid condition occurs at this stage, take two ordinary kernel matrices expressing its rank as the difference of two nullities, by [C399 v4, (8)](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) applied to its range projection.
These can be constructed by the graph equations on the expression syntax.
All words in them belong to \(N\) when the expression is used.
Set \(\delta=\eta/3\).
Condition (1) on these tests gives the grid condition with error at most \(2\delta\).
All word choices in the argument can be made for each of the finitely many patterns of the successful stage, taking the union of the tests.
Use the actual rank on both coordinates for now.
All other conditions hold exactly, including (3) by [C1438, (2)](Yin_C_A1438_v1.md#a-finite-compression-in-a-cyclic-quotient) applied on the preimage of the tuple subgroup.
In a fixed actual assignment the recorded degrees come from a single cyclic quotient for that tuple.
Thus (5) proves the rank assertion, without any integrability condition.

### Realizing the second rank at one finite scale

For the selected stage add the kernel matrices in [C1440](Yin_C_A1440_v1.md#operations-with-bounded-logarithmic-cost) for every fixed polynomial matrix entering the tests, including their free polynomial expansions rewritten with coefficients on the left.
Also include the block columns on the finite boundaries in (3) and \(X\) itself in this calculation.
Here it is the ordinary kernel tests for these expressions that are added.
The \(L_+\)'s of all the indicated matrices, and both \(L_+\) and \(L_-\) of the kernel matrices of expressions in the tests comparing \(h,s\), are at most
\[
                        D=C_0\left(1+\sum_{T\ {\rm used}} L_-(T)\right)
\]
for a computable integer \(C_0\ge1\).
Indeed the [two graph matrices of C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) suffice for a kernel expression, word lifts are unitary and fixed sums, products and adjoints have the bounds of C1440.
All expressions in use have their actual evaluations in \(G\).
Cyclic compressions in the indicated preimage subgroup have identical spectral laws there by subgroup inclusion.
If a used test loss is infinite, only the already proved rank assertion is needed.

At a scale \(a\ge1\) set
\[
                   s(Z)=r_Z,\qquad
                   h_a(Z)=\Phi_G(Z;e^{2a})/(2a)
\]
on the actual evaluations in this finite assignment.
The following estimates are finite versions of [C1474](Yin_C_A1474_v1.md#verification-of-the-sylvester-axioms).

* With \(l\) the smaller matrix dimension,
  \[
               r_Z-L_-(Z)/a\ \le\ h_a(Z)\
                          \le r_Z+(L_+(Z)+l)/a .
  \]
  Thus normalization, the upper size bound, \(h_a\le s\) and agreement on the specified kernel ranks hold with computably bounded errors.
  Equality on zero, block diagonal additivity and the triangular lower bound hold exactly.
* The product rank inequalities have errors at most the larger of \(\Phi_G(U;1)/(2a)\) on the two factors \(U\).
  Each of these is bounded by \((L_+(U)+l_U)/a\).
  All zero-relation conditions on \(s\) hold exactly.
* The upper inequality in (3) is exact by [C1474, (2)–(3)](Yin_C_A1474_v1.md#a-whole-row-section).
  For the lower one, each of the \(|(P+S)\setminus P|\) discarded block columns contributes at most \(n+(D+n)/a\) to \(h_a\) by the size bound.
  The extra error is at most \(|(P+S)\setminus P|(D+n)/a\).

For definiteness take \(M\ge1\) to bound all dimensions, boundary sizes and the column size of \(X\) in these finitely many tests.
Use the displayed rank axioms in their ordinary form, splitting the product minimum into two inequalities.
Take \(a=A\) with \(C\) an integer so large that
\[
              (M+1)(C_0+M)/C<\min(\eta,\varepsilon/4).
\]
The assignment therefore passes the finite conditions, including the ambient compact bounds, and (5) gives \(r_X-h_A(X)<\varepsilon/4\).

Finally the integrand \((A+\log t)_+\) is zero for \(0<t\le e^{-A}\) and is at most \(A+\log^+t\) elsewhere.
It differs from \(\tfrac12\log(1+e^{2A}t^2)\) by at most \(\tfrac12\log 2\).
Consequently
\[
                  h_A(X)\le n_X(e^{-A})+(L_+(X)+n)/A
                                      < n_X(e^{-A})+\varepsilon/4 .
\]
This gives the first assertion of (2).
For the partial integral in C1473 the integrand vanishes beyond \(A\) and is always at most \(n\), proving the second.

## Current assessment

[Selected decision](#decision-reviewed-approximate-kernel-ranks)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T20:33 |
| status | open |
| reason | The finite section input, two-rank comparison and effective finite estimate await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite tests on approximate kernel ranks, an output rank estimate and a uniform bound above all but a prescribed mass of the positive singular spectrum. |
| argument | [Argument](#argument) | Two ordered ranks on a formal crossed product, cyclic compression of the lower one, approximate rational constraints and realization at one logarithmic scale. |
| dependency | [C1474](Yin_C_A1474_v1.md#statement) | Two-sided regularized section inequalities, rank axioms after scaling and their finite errors. |
| dependency | [C1439](Yin_C_A1439_v1.md#decision-reviewed-corner-tables) | Sign tables and finite length of the kernel expression ring. |
| dependency | [C1436](Yin_C_A1436_v1.md#decision-reviewed-finite-denominator) | Actual and algebraic matrix units on the block orbits. |
| dependency | [C1438](Yin_C_A1438_v1.md#decision-reviewed-moving-corners) | Ordinary rank inequalities, conversion to corner lifts and passage through transverse boxes. |
| dependency | [C814](Yin_C_A0814_v1.md#decision-reviewed-rank-comparison) | Equality of the two corner ranks and their integrality from the cyclic formula. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Nullity difference for each kernel rank. |
| dependency | [C1440](Yin_C_A1440_v1.md#decision-reviewed-uniform-kernel) | Computable positive logarithm bounds from kernel tests. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Graph construction for both logarithmic tails on kernel expressions. |
| support | [C1473](Yin_C_A1473_v1.md#decision-reviewed-nearby-kernel-tests) | Partial negative logarithm and comparison with finite tests on ordered quotients. |

### Decision reviewed-approximate-kernel-ranks

| Field | Value |
| --- | --- |
| date | 2026-12-23T20:40 |
| status | proved |
| reason | I accept the two rank comparison, finite extraction and realization at one scale. The positive spectral estimate allows the stated exceptional mass. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite tests on approximate kernel ranks, an output rank estimate and a uniform bound above all but a prescribed mass of the positive singular spectrum. |
| argument | [Argument](#argument) | Two ordered ranks on a formal crossed product, cyclic compression of the lower one, approximate rational constraints and realization at one logarithmic scale. |
| dependency | [C1474](Yin_C_A1474_v1.md#decision-reviewed-scaled-sections) | Two-sided regularized section inequalities, rank axioms after scaling and their finite errors. |
| dependency | [C1439](Yin_C_A1439_v1.md#decision-reviewed-corner-tables) | Sign tables and finite length of the kernel expression ring. |
| dependency | [C1436](Yin_C_A1436_v1.md#decision-reviewed-finite-denominator) | Actual and algebraic matrix units on the block orbits. |
| dependency | [C1438](Yin_C_A1438_v1.md#decision-reviewed-moving-corners) | Ordinary rank inequalities, conversion to corner lifts and passage through transverse boxes. |
| dependency | [C814](Yin_C_A0814_v1.md#decision-reviewed-rank-comparison) | Equality of the two corner ranks and their integrality from the cyclic formula. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Nullity difference for each kernel rank. |
| dependency | [C1440](Yin_C_A1440_v1.md#decision-reviewed-uniform-kernel) | Computable positive logarithm bounds from kernel tests. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Graph construction for both logarithmic tails on kernel expressions. |
| support | [C1473](Yin_C_A1473_v1.md#decision-reviewed-nearby-kernel-tests) | Partial negative logarithm and comparison with finite tests on ordered quotients. |
| review | [R1432](../audits/reviews/Yin_R_A1432_v1.md#finding) | Independent inspection of the full assertion, effectivity and integral specialization. |
