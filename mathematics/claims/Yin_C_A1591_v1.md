---
author: Yin
---

# Computing central supports from subgroups of finite abelianization in a bounded word ball

Under bounded scalar nilpotence one can localize a projection over the regular closure to a subgroup with finite abelianization.
Here we control the words needed for the subgroup and the expressions needed for the projection.
One algorithm works as the group and the complex coefficients vary.
It also computes the central support of a fixed expression by expressions on that subgroup, which is useful when restricting traces for logarithmic estimates.

I developed this argument on 24 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract), along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It strengthens the subgroup conclusion of [C822](Yin_C_A0822_v1.md#a-subgroup-carrying-the-same-witness) using the finite selection in [C1588](Yin_C_A1588_v1.md#what-the-kernel-already-determines).

## Statement

### Subgroups in word balls

Let \(G=\langle s\rangle\) be a discrete group with a finite marking of length \(d\).
For a unital conjugation-stable subring \(k\subseteq\mathbb C\), write \(R_J(k)\) for the regular closure of \(kJ\) in the affiliated algebra of the group von Neumann algebra \(M_J\), using adjoints and all matrix relative inverses.
Take actual subgroup inclusions.
Write \(R_J=R_J(\mathbb C)\), \(T_G\) for expectation onto \(Z(M_G)\) with sum on matrix diagonals, and \(r_G(X)=T_G(\operatorname{lp}(X))\) for center-valued rank using the left support.
Use \(s_G(X)=s(r_G(X))\) for its central support.

In the free group on \(d\) letters let \(W_l\) be the words of length at most \(l\) with inverses allowed.
Flag a subset of \(W_l\) when the subgroup its evaluations generate has finite abelianization.
Let
\[
          L_l=\bigcup_{F\subseteq W_l\ {\rm flagged}} F,\qquad
          P_l=\langle w(s): w\in L_l\rangle .
\]
This is a finitely generated subgroup of finite abelianization.
Assume, for a given positive integer \(B\),
\[
                         \iota(R_G)\le B                           \tag{1}
\]
in the [scalar convention of C409](Yin_C_A0409_v1.md#statement).

Fix an \(m\)-by-\(n\) expression \(X\) using the marking, integers, scalar parameters in \(k\), arithmetic, adjoints and entries of matrix relative inverses.
One can compute a radius \(l\) and a finite rule depending only on \(d,B,X\).
Given the flags in \(W_l\), the rule gives expressions for the following objects.

* For \(P=\operatorname{lp}(X)\) it gives a projection \(E\in M_m(R_{P_l}(k))\) and a unit \(U\in M_m(R_G(k))\) with
  \[
                          UPU^{-1}=E.                               \tag{2}
  \]
* It gives \(s_G(X)\), all the level projections of \(r_G(X)\) and \(r_G(X)\) itself in \(R_{P_l}(k)\).
  If \(P\) is a central scalar projection then \(P=s_G(X)\) itself is obtained there.

In expressions over \(P_l\) use only words of \(L_l\) as group inputs.
The operations are the original ones, using the given parameters.
The algorithm produces the rule without deciding which subsets are flagged in an input group.
The flags need no specified bound on the lengths of relations witnessing finite abelianization.

## Argument

### Finite requirements on quotient labels

Use [conditions 1 through 4 of C1582](Yin_C_A1582_v1.md#tables-retaining-exact-comparisons) with ordinary expressions only and no extra symbols, as in [C1587](Yin_C_A1587_v1.md#ranks-and-upper-integrals-in-one-ordered-space).
For clarity the group \(Q\) is specified by the equalities of quotient words.
Each nontrivial tuple subgroup is assigned a nonzero ordered abelian quotient by signs of degrees, zero on every relation.
A trivial tuple gets zero degrees.
The expressions modulo equality form a ring \(V\) with positive definite involution, unitary letters, central parameters and matrix relative inverses.
The subring \(A\) uses only group inputs with trivial label in \(Q\).
Keep the faithful normalized ordered rank \(\rho\), the rank conditions for adjoints and sums of squares, separation at distinct tuple degrees and the finite compression bounds.
Omit the separate condition of separation at distinct labels of \(Q\).
Require the following gap on all ordinary scalar expressions, not just those in \(A\),
\[
                         a=0\quad\text{or}\quad \rho(a)\ge 1/B .      \tag{3}
\]
As there, equality, order and signs of rational linear combinations of ranks and one give a compact space with effectively enumerable forbidden patterns on finite alphabets.

In any complete table, the standard part of the rank is faithful by (3) and the entrywise bounds.
We verify independence over \(A\) at distinct labels.
In a putative relation \(\sum_{j=1}^t a_j w_j=0\) with distinct labels and all coefficients nonzero in \(A\), choose the fewest terms.
There are at least two since words are units.
Multiply on the right by \(w_1^{-1}\) and take the tuple consisting of all \(w_jw_1^{-1}\).
It is nontrivial and its degrees are not all identical since one word is the identity.
Group the terms at common degree, taking out one tuple word on the right in each group.
The remaining coefficient is generated by \(A\) and tuple words of degree zero.
Each coefficient is nonzero by minimality, contradicting separation at distinct degrees.
This is the only use of label separation needed to form \(A*Q\) in the ring and in the quotient by zero standard rank, which here is the same ring.

Consequently [the rank argument of C1588 through (5)](Yin_C_A1588_v1.md#what-the-kernel-already-determines) applies.
Indeed \(A\) is semisimple Artinian by the length bound, and in orbit coordinates each representative minimal corner of \(A*Q\) is a crossed product over a division ring by a locally indicable stabilizer.
The compression bounds give maximality on each subgroup and integrality in the normalized corner by [the two orders of compression in C1582](Yin_C_A1582_v1.md#division-in-the-two-rings).
Its division closure is a division ring.
Reassembly gives all of \(V\), since the assembled ring is closed under adjoints and matrix relative inverses.
These steps use only the stated rank conditions.
In particular no logarithmic or circle estimate is required for this argument.
The division rings are unique over their crossed products by [C1588](Yin_C_A1588_v1.md#uniqueness-from-maximality).

This description gives two conclusions.
First every projection in \(M_m(V)\) is conjugate by a unit to a projection in \(M_m(A)\), using a basis of the image and a basis of the kernel on each orbit and the original orthogonal diagonal units as in [C822](Yin_C_A0822_v1.md#recovering-the-full-regular-image).
Second the ring \(V\) with all expression values is determined up to isomorphism by the word equalities of \(Q\) and the zero bits of the scalar expressions over \(A\).
Record an invalid symbol when a displayed word does not have trivial label.
Indeed differences give all equalities on \(A\), including conjugations and twisting coefficients, so the crossed products agree.
Use identical matrix units and the uniqueness just proved.
The isomorphism respects adjoints by the generating operations and relative inverses by their equations.

For each complete table choose expressions for (2) inside that ring, with \(E\) over \(A\), and also record the zero bit of any prescribed scalar expression.
For \(U^{-1}\) one can use the relative inverse and test both products.
For matrices one can test \(P=0\) by its entries.
The identities, the bit values and the validity of the kernel words then hold on the entire fiber of the retained word equalities and zero bits.
By [the finite selection argument of C1582](Yin_C_A1582_v1.md#finite-selection-using-the-kernel-alone) a finite rule on the retained coordinates suffices.
Indeed failure of fixed identities or validity is clopen, so the whole fiber has a neighborhood given by finitely many retained coordinates where the choices work.
A finite subcover suffices, and all its implications follow from a finite subsystem of the table conditions by compactness.
Enumerating the candidate rules, terms and finite subsystems and testing the finite implications by truth tables finds them.
This gives a finite set of requirements on quotient words, degrees, ranks and expressions to realize.

### Realizing a finite part of the labels and degrees

Each \(P_j\) has finite abelianization since its abelianization is generated by finitely many finite images of the flagged subgroups.
For \(w\in W_j\), its value is in \(P_j\) if and only if \(w\in L_j\).
Indeed one can adjoin \(w\) to \(L_j\) when the value is already in this group.
Moreover the \(P_j\) increase and conjugation by a word of length \(h\) takes \(P_j\) into \(P_{j+2h}\), by conjugating each flagged subset.

We give a finite construction also allowing any prescribed starting radius \(j_0\).
For a finite set of table requirements choose a finite list \(F\) of all words whose trivial labels are used, testing equality of two labels by the label of their quotient.
Include the differences for word equalities, relations used for the degrees, tuple generators, and all words used as trivial-label inputs or in validity tests.
Include any intermediate differences needed for the finite congruence checks.
Choose \(h\ge1\) at least all the word lengths here and all conjugator lengths in those checks.
Start at \(a\ge\max(h,j_0)\), and try \(j=a,a+2h,\ldots,a+2h|F|\).
There is a choice such that
\[
           w(s)\in P_j\quad\Longleftrightarrow\quad
                    w(s)\in P_{j+2h}\qquad (w\in F),                \tag{4}
\]
since every change uses up a word.
The first such choice is determined by the flags up to \(a+2h(|F|+1)\).

Call \(w\) trivial in the quotient comparisons when \(w(s)\in P_j\).
This assignment satisfies the finite group requirements.
Products and inverses use subgroup closure.
For conjugation or multiplication of equalities, a difference in \(P_j\) conjugated by any indicated word lies in \(P_{j+2h}\), and (4) gives the needed implication back on each tested result.
The group requirements may throughout be listed as the elementary normal subgroup tests on trivial words, with comparisons defined by differences.
No global quotient by \(P_j\) is used.

For each required tuple \(v\) with some nontrivial label, the subgroup
\[
                          H=\langle P_j,v(s)\rangle
\]
has infinite abelianization.
Otherwise \(L_j\) together with the tuple words would be flagged inside \(W_j\).
Being finitely generated, \(H\) thus maps onto \(\mathbb Z\), as in [C822](Yin_C_A0822_v1.md#collecting-the-subgroups-with-finite-abelianization).
Choose such a map \(\chi\).
It kills \(P_j\), so its tuple degrees are nontrivial and kill all required tuple relations.
For a trivial tuple use zero degrees.
These choices suffice for all the finite label and degree checks.
They require no decision of a map \(\chi\) to use the rule, which retains only the word comparisons and kernel bits.

### Rank comparisons for the full center

Use a character of \(Z(M_G)\) on the center-valued ranks of the expressions.
By [C420](Yin_C_A0420_v1.md#central-ranks-and-points), these have values in the finite set of nonnegative rationals bounded by the smaller matrix dimension and of reduced denominator at most \(B\).
Use the quotient by zero rank for equality.
All the algebraic rank and relative inverse conditions hold there as in [C822](Yin_C_A0822_v1.md#a-finite-product-of-matrix-rings-at-a-rank), and (3) holds.

We need the finite comparisons involving tuple degrees.
For a trivial tuple these are immediate.
For a nontrivial one use \(H,\chi\) just chosen and \(K=\ker\chi\).
Every indicated coefficient on trivial labels is over \(P_j\subseteq K\).
The expressions on degree-zero tuple words and these coefficients lie in \(R_K\), and the matrices to be compared are over \(R_H\).
In particular this applies to the compressed matrices in [C1582 (3)](Yin_C_A1582_v1.md#tables-retaining-exact-comparisons).
The ranks in the following comparisons can be computed using the complex rings since the input operations agree.

Fix any central projection \(b\in M_G\).
It need not belong to \(M_H\).
Write \(\mathbb E_K\) for the trace preserving expectation onto \(M_K\).
For **each** matrix \(Y\) over \(R_H\),
\[
                \tau(b\,\operatorname{lp}(Y))
                     =\tau(\mathbb E_K(b)\,\operatorname{lp}(Y)),     \tag{5}
\]
with sums over matrix diagonals.
Indeed \(\iota(R_H)\le B\) by inclusion.
By [C822 (1)–(2)](Yin_C_A0822_v1.md#a-normal-subgroup) for \(K\lhd H\), the projection \(\operatorname{lp}(Y)\) is equivalent by two products in opposite orders over \(R_H\) to a projection over \(R_K\).
On the left equivalence preserves dimension by mutual factorization on \(b\).
On the right the positive contraction \(\mathbb E_K(b)\) is central in \(M_H\) by normality of \(K\) in \(H\) and equivariance of subgroup expectation there under conjugation by \(H\), also for the expectation from \(M_G\).
Use mutual factorization on its spectral projections and then integration.
For the projection over \(R_K\) equality is the defining trace pairing.

All tuple rank comparisons hold weighted by \(\mathbb E_K(b)\).
In fact on each of its nonzero spectral cuts they are just the separation and compression comparisons for the cyclic quotient of \(H\), with normalization on the cut as in [C1589](Yin_C_A1589_v1.md#the-logarithmic-comparison-on-a-cut).
Multiply by the trace of the cut and integrate over the level cuts.
In the boundary term the weight of the identity is \(\tau(\mathbb E_K(b))=\tau(b)\).
Equation (5) now gives the comparisons on \(b\).
Since \(b\) was arbitrary these non-strict inequalities hold in \(Z(M_G)\), hence at every character.
This proves all the required finite conditions.

### Patching and keeping the group inputs short

The rule found above uses finitely many bits stating that an expression over the labels declared trivial is zero at the character.
For such an expression \(Y\) the zero bit is evaluation of \(1-s_G(Y)\), by the finite rank spectrum.
The projection \(s_G(Y)\) is a join of the central supports of the left supports of its entries, since a central projection annihilates the matrix precisely when it annihilates every entry.
For each scalar left support \(f\) use the formula of [C420 (2)](Yin_C_A0420_v1.md#word-balls-and-central-projections),
\[
                         s_G(f)=\bigvee_{g\in W_{B-1}} g f g^{-1}.    \tag{6}
\]
Here and below words in operator formulas denote their evaluations.
Joins are given by the left support of a row.
Conjugation distributes over all expression operations, fixing the scalar parameters.
Consequently these projections are given by expressions on words of \(L_{j+2(B-1)}\).
Indeed the original words are in \(L_j\) and their conjugates belong to conjugates of flagged subsets.

Using these projections and complements, obtain the finite central partition giving the rule.
The partition includes a zero part for impossible combinations if necessary, with arbitrary default choices there.
Use only outputs with valid words in \(L_j\), which is decidable from the flags.
On each part take the selected expressions for \(U,U^{-1},E\) and sum after multiplying by the central projections.
All the claimed equations hold at every character in the corresponding rank quotients, so their differences have zero center-valued rank by separation by characters and vanish.
This proves (2) within the stated rings.
The selected bits for vanishing of the entries of \(X\) give \(s_G(X)\) by the same partition.
The construction uses no choices of scalar coefficients outside \(k\).

Finally \(r_G(X)=T_G(E)\) by (2).
For the levels of \(T_G(E)\) apply the finite comparison procedure of [C420 (6)–(7)](Yin_C_A0420_v1.md#word-balls-and-central-projections) to direct sums of copies of \(E\) and identity projections.
It gives every strict rational threshold projection, which suffices by the finite list of possible values.
At each removal step one takes the left and right supports of a product \(A g C\) of matrices with an intervening scalar word \(g\in W_{B-1}\), using a column and a row for \(A,C\).
The left support is unchanged after right multiplication by \(g^{-1}\) on each output column, giving \(A(g C g^{-1})\).
The right support is similarly that of \((g^{-1} A g) C\).
Thus if the current inputs use \(L_i\), the updated ones use \(L_{i+2(B-1)}\).
The final support join (6) has the same radius cost.
The number of removals is bounded by the matrix sizes and the word ball in that procedure.
Thresholds can be taken between the successive possible values in \([0,m]\), so all radius bounds are computable.
Taking the maximum over the initial choices and the finitely many branches gives \(l\).
Flags of smaller balls are among those of the final ball.
Summing the levels with their rational values gives \(r_G(X)\) itself since the inverse of each nonzero integer is available as a relative inverse.

## Current assessment

[Selected decision](#decision-reviewed-central-word-ball)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T06:00 |
| status | open |
| reason | The finite realization and the passage to small subgroups at every character await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform word bound, projection conjugacy and central supports and rank levels by expressions on a subgroup with finite abelianization. |
| argument | [Argument](#argument) | Reduced table requirements, finite labels and degrees, weighted rank comparison, central partition and bounded group inputs. |
| dependency | [C1582](Yin_C_A1582_v1.md#decision-reviewed-exact-kernel-tests) | Table requirements, maximal rank by compression and finite selection. |
| dependency | [C1587](Yin_C_A1587_v1.md#decision-reviewed-linear-loss) | Ordinary syntax and ordered rank convention. |
| dependency | [C1588](Yin_C_A1588_v1.md#decision-reviewed-fixed-logarithmic-tests) | Reassembly at faithful real rank, maximality, uniqueness and determination by kernel equalities. |
| dependency | [C822](Yin_C_A0822_v1.md#decision-reviewed-central-descent) | Rank quotients, projection representatives and equivalence in the cyclic subgroups, and finite abelianization. |
| dependency | [C420](Yin_C_A0420_v1.md#decision-reviewed-central-rank-tests) | Rank grid at characters, word ball supports and finite comparison of levels. |
| dependency | [C1589](Yin_C_A1589_v1.md#decision-reviewed-projection-traces) | Separation and compression with normalized traces on central cuts in the kernel. |

### Decision reviewed-central-word-ball

| Field | Value |
| --- | --- |
| date | 2026-12-24T06:04 |
| status | proved |
| reason | I accept the proof. Only finite normality comparisons are needed, and replacing a central weight for ranks by its expectation onto the degree kernel is justified by projection equivalence. The support joins provide the stated bounds on the group inputs of the patched expressions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform word bound, projection conjugacy and central supports and rank levels by expressions on a subgroup with finite abelianization. |
| argument | [Argument](#argument) | Reduced table requirements, finite labels and degrees, weighted rank comparison, central partition and bounded group inputs. |
| dependency | [C1582](Yin_C_A1582_v1.md#decision-reviewed-exact-kernel-tests) | Table requirements, maximal rank by compression and finite selection. |
| dependency | [C1587](Yin_C_A1587_v1.md#decision-reviewed-linear-loss) | Ordinary syntax and ordered rank convention. |
| dependency | [C1588](Yin_C_A1588_v1.md#decision-reviewed-fixed-logarithmic-tests) | Reassembly at faithful real rank, maximality, uniqueness and determination by kernel equalities. |
| dependency | [C822](Yin_C_A0822_v1.md#decision-reviewed-central-descent) | Rank quotients, projection representatives and equivalence in the cyclic subgroups, and finite abelianization. |
| dependency | [C420](Yin_C_A0420_v1.md#decision-reviewed-central-rank-tests) | Rank grid at characters, word ball supports and finite comparison of levels. |
| dependency | [C1589](Yin_C_A1589_v1.md#decision-reviewed-projection-traces) | Separation and compression with normalized traces on central cuts in the kernel. |
| review | [R1551](../audits/reviews/Yin_R_A1551_v1.md#finding) | Independent inspection of the reduced tables, finite labels, rank comparisons, conjugacy and all radius bounds. |
