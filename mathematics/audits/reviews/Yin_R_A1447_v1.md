---
author: Yin
---
# Coefficient height and linear loss on cubic covers

## Finding

At 2026-12-23T22:07 UTC I independently checked the full [C1490 proposal](../../claims/Yin_C_A1490_v1.md#decision-initial) of 22:04 UTC, including the full [C1489 construction](../../claims/Yin_C_A1489_v1.md#decision-initial) of 22:01 UTC on the same date.
I was an isolated reviewing agent for Yin with no role in developing either proof.
I read the proposals and the mathematical inputs at their uses without development discussions, author defenses or prior findings on the proposals.
I found no mathematical gap in the equivalence or its realization prerequisite.
The equivalence leaves the truth of the three assertions open.

### Ordinary columns and fixed complexity

For \(r>0\) exceptional columns, C1487 gives an integral \(r\)-square matrix with at most \(9r^2\) occupied pairs and coefficient sum at most \(9r^2D\), where \(1\le D\le9^N\).
In its logarithmic formula the ordinary part and the kernel correction are nonnegative, and the denominator costs at most \(r\log D/2\).
Thus (1) gives (2) uniformly after maximizing over \(1\le r\le k\), including dependent columns.
For \(r=0\) the sum of squares of maximal minors is at least one, also with the empty minor convention.
Each cover in assertion 3 satisfies (2) under assertion 2.
Any uniform estimate on just the stated restricted covers at a prescribed minimum girth likewise rules out the sequence by passing to a tail.
Bounded coefficient sum bounds integral support, and bounded integral \(W\) bounds the coefficient sum of C1488's \(S\) for fixed \(k\).
These observations verify the fixed-complexity comparisons without deriving a height rate from them.

### Injectivity and the exceptional block

Failure of (1) fixes one size and support bound.
If A0004 fails, C1397 supplies an attained divergent injective witness on the finitely presented torsion-free \(U\).
Otherwise C561 applies separately to each formal template, so evaluation on \(V_*\) below the stated strict threshold needs no attainment of an infimum.
Collection of labels cannot increase the old support or norm.
A0004 applies to rectangular matrices there.
Successive rank increases of one select a square submatrix of the same positive rank, since the range of a discarded column lies in the preceding closed range and the adjoint gives the row assertion.
Compression cannot increase any upper singular tail, hence cannot increase the logarithmic integral at equal positive mass, even at \(-\infty\).
Rank zero contributes zero and the remaining sizes admit a constant subsequence.

At \(t=2\) the two terms in C560 (4) have bounded support at fixed input size and support, independently of coefficient heights.
The new log norm \(\log(2+\|T\|_1)\) is at most a constant times the old one.
The doubled negative logarithm therefore still gives an unbounded ratio after the additive error of that same order.
The whole finitely presented group times the fixed torsion-free triangle lift embeds in \(V_*\), preserving the law on the identity right coset.
This proves (4) with identity augmentation and fixed dimensions.

The constant term forced by augmentation gives \(T=I+X\Delta Y\).
The two identity pivots give diagonal blocks \(T,I_k\) and \(I_n,I_k+YX\Delta\), with the indicated order of multiplication.
The intervening shears are boundedly invertible with ordinary determinant one.
Injectivity on both sides permits ordinary multiplicativity even for determinant zero.
Every nonzero row of \(Y\) selects a single row of \(X\), so \(\|YX\|_{\max}\le\|T\|_1\).
Generator slots and padding with zero rows and columns do not alter the determinant.
The triples in (3) then give precisely the exceptional block, and the identity edges connect all base vertices before the two generator edges are used to connect fibers.

### Realization of the inverse entries

In C1489 the sum constraint follows from \(C^{-1}C\).
The common denominator divides the absolute determinant, and the norm bound applies also to the cofactor submatrices.
Projection of \(C^{-1}\mathbb Z^N/\mathbb Z^N\) has order dividing \(|\det C|\) and contains the indicated lattice quotient, proving the index assertion.

The binary additions cost \(O(L)\) even counting repetitions, with a new pivot per new variable.
Canceling pairs connect the graph off the input columns at linear cost.
Each split removes one excess incidence and connects the two parts by an auxiliary vertex.
The three occurrences of each input survive.
Path parity restores the signs, the five-by-five block has zero transfer, and each deleted-edge link contributes the same factor \(-1/2\).
Distinct links give separate incident rows and remain attached to the old rows after deletion of the input columns.
This verifies connectivity, simplicity and the \(e^{Ag}L\) size bound.

All eliminated columns have constant coefficients, including the relations duplicating auxiliary variables.
Thus one row transformation works at both \(z\) and \(\mathbf1\).
With the inputs first, the upper left block of the inverse product is \(M(\mathbf1)^{-1}M(z)=M(z)/d\), so each attachment coefficient is exactly the required entry, with no residual sign or scale.
This includes zero coefficients, negative coefficients and the single triple.
The cofactor bound and \(L\le k+3k^2\log(1+H)\) give the claimed two-sided size order.

### Size and limiting logarithms

Here \(d=1\) for the prescribed entries and their magnitudes are at most \(1+\|T\|_1\), giving (5).
At each join the zero transfer followed by the two path eliminations returns a direct sum with unchanged old right sides.
The distinguished edges are untouched and the replacing paths and blocks stay connected after deletion of the distinguished vertices.
Consequently all entries of \(W\) persist and C1488 gives \(\mathcal P(B)=\log|\det C|+\mathcal P(T)\).

The tree ball in the added graph gives \(s_g\gtrsim 2^{bg/2}\), so a fixed large \(b\) makes \(d_g/s_g\to0\).
Since \(gN_0\le Js_g\le gN_0+s_g\), the initial and joining fractions vanish uniformly and the exponential size bound (6) follows.
Their ordinary logarithms per added vertex lie between zero and \(\log3\).
The remaining fraction tends to one with normalized logarithm tending to the tree value.
Choosing the ratio in (4) after fixing \(g\) and the constants in (6) gives \(\mathcal P(B)/N\le\log3-g\), including a repeated divergent witness.
There is no required lower rate of girth growth relative to \(\log N\).
For instance one can prescribe any finite number of extra joins at each \(g\) and raise the threshold in (4) by \(g\) times their added size divided by \(\log 2\).
The last component still contains a cycle of length \(O(g)\) by its exponential size bound and the subdivision of only one edge.

### Source scope

I found no missing source input at the inspected interfaces.
For the determinant convention I checked the [Haagerup–Schultz source unit](../literature/HS07/Yin_U001.md#affiliated-logarithms), including the passage to summed traces.
I used the earlier project results below at their specified scopes without a new audit of all their underlying sources or a completion review of A0004 or A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1490 statement](../../claims/Yin_C_A1490_v1.md#statement) | All three assertions, restricted tests and comparisons at fixed complexity. |
| [Finding](#finding) | [C1490 argument](../../claims/Yin_C_A1490_v1.md#argument) | Whole proof including both rank cases, exceptional block, quantitative enlargement and sequence selection. |
| [Finding](#finding) | [C1487](../../claims/Yin_C_A1487_v1.md#decision-reviewed-ordinary-columns) | (1)–(4) for the singular and injective ordinary column reductions. |
| [Finding](#finding) | [C1488](../../claims/Yin_C_A1488_v1.md#decision-reviewed-fixed-inverse) | Finite matrix, exact injective logarithm, bounded entries and preservation under joins. |
| [Finding](#finding) | [C1489 proposal](../../claims/Yin_C_A1489_v1.md#decision-initial) | Entire realization used in C1490, including size and connectivity after deletion. |
| [Finding](#finding) | [C1489 statement](../../claims/Yin_C_A1489_v1.md#statement) | Rational characterization, index and height, single triple and connected cover. |
| [Finding](#finding) | [C1489 argument](../../claims/Yin_C_A1489_v1.md#argument) | Necessity, construction with constant pivots and extraction of all entries. |
| [Finding](#finding) | [C1483](../../claims/Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) | Degree splitting, signs, completion block and edge transfer. |
| [Finding](#finding) | [C1484](../../claims/Yin_C_A1484_v1.md#decision-reviewed-logarithmic-girth) | Quantitative links and tree upper bound for ordinary graphs. |
| [Finding](#finding) | [C1488 proposal](../../claims/Yin_C_A1488_v1.md#decision-initial) | Finite matrix formulas invoked by C1489. |
| [Finding](#finding) | [C781](../../claims/Yin_C_A0781_v1.md#decision-reviewed-fixed-sparse) | Addition with fresh auxiliary variables. |
| [Finding](#finding) | [C1485](../../claims/Yin_C_A1485_v1.md#decision-reviewed-cubic-limits) | Ordinary components, zero transfer and size and logarithm costs per join. |
| [Finding](#finding) | [C1397](../../claims/Yin_C_A1397_v1.md#decision-reviewed-injective-reduction) | Attained divergence and equal-rank square compression. |
| [Finding](#finding) | [C561](../../claims/Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | Universal two-generator group and infimum for each word template. |
| [Finding](#finding) | [C560](../../claims/Yin_C_A0560_v1.md#decision-reviewed-identity-augmentation) | (1) and (4) at size factor two, including support and logarithm costs. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Ordinary determinant multiplicativity and block shears, including a zero product determinant. |
