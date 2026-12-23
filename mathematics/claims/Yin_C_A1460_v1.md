---
author: Yin
---
# Uniform logarithmic estimates from the common reachable positions of right fractions

For a fixed matrix size and support count I obtain a logarithmic lower bound in the coefficient norm from a covering of the common reachable positions of the fractions.
The covering can use subgroups with infinite intersections.
I also give a two-row test in which a polynomial on one subgroup is paired with an entry on two left cosets and the other column is unrestricted.

I developed this argument on 23 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract), along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It combines the [compatible projections of C1459](Yin_C_A1459_v1.md#statement) with the [finite tests and logarithmic estimates of C1457](Yin_C_A1457_v1.md#statement).

## Statement

### A covering for a single scalar

Let \(G\) be right ordered and use [the analytic conventions of C1457](Yin_C_A1457_v1.md#allowed-subgroups-and-scalar-sums), in particular the actual division closure \(D_G\) of \(\mathbb C G\), the logarithmic ring \(\mathscr L_G\), ordinary logarithm \(\ell_G\) and logarithm \(\mathcal P_G\) on the positive singular spectrum.
Use a finite family \(\mathcal F\) of subgroups satisfying [C1459](Yin_C_A1459_v1.md#statement) for complex coefficients.
The order restrictions concern just these subgroups.
The family need not be invariant under conjugation by \(G\).

Consider the finite sum
\[
           S=\sum_i B_i p_i^{-1}+\sum_j d_j t_j,\qquad
          B_i,p_i\in\mathbb C G,\ p_i\ne0,\quad
          d_j\in D_{H_j},\ H_j\in\mathcal F,\ t_j\in G .             \tag{1}
\]
For \(S_i=\operatorname{supp}p_i\) put \(F_i(x)=\max_{s\in S_i} x s\).
Use the reachable set \(R_i\) obtained from \(F_i^{-1}(\operatorname{supp} B_i)\) by all finite sequences of moves
\[
                     x\longmapsto F_i^{-1}(x s),\qquad s\in S_i .
\]
Require that
\[
                         \bigcup_{i<i'} (R_i\cap R_{i'})
            \ \text{is covered by finitely many right cosets of
                    members of }\mathcal F .                         \tag{2}
\]
The right cosets in (2) are of the form \(H t\).
It also suffices to cover the intersections of the larger sets \(W_i\) of [C1446](Yin_C_A1446_v1.md#ordered-cosets-and-the-calculation) for trivial stabilizer.

Then \(S\) is zero or a unit of \(D_G\cap\mathscr L_G\).
It is zero precisely when the combined series of (1) on the input \(1\) vanishes, using right actions for the polynomial fractions and the individual subgroup actions followed by right translations for the other terms.

### Effective bounds

For uniformity fix bounds \(f,q,d\) on the family size, the number of covering cosets in (2) and the derived length used below, respectively.
At each nontrivial family member \(H\) with more than one child in C1459 require
\[
                             H^{(d)}\subseteq J
                         \quad\text{for every child }J,              \tag{3}
\]
where \(H^{(0)}=H\) and the series is the derived series.
For the case of one child there is no condition on the quotient.
As in [C1457](Yin_C_A1457_v1.md#allowed-subgroups-and-scalar-sums) use a fixed finite description of (1) by group words, integer polynomials in complex parameters \(z\) and rational expressions on specified words in the coefficient subgroups, with inverse of zero taken as zero there.

There is a computable finite table of tests of word identities and integer polynomial vanishing in \(z\).
On this class the answers decide whether \(S=0\) and in the nonzero case supply an integer polynomial \(Q\) with \(Q(z)\ne0\) and
\[
                          \ell_G(S)\ge
                     \log|Q(z)|-C\log(2+\|z\|_\infty) .             \tag{4}
\]
The nonnegative integer \(C\) and the table use only the description and \(f,q,d\).
The tests do not ask for a family, coset representatives or any order comparisons.
They need not decide whether the hypotheses hold.

### Matrices and two examples

For
\[
                          A=\begin{pmatrix}p_1&p_2\\c_1&c_2\end{pmatrix}
\]
with \(p_1,p_2\ne0\), apply (2) to \(B_1=c_1,\ B_2=-c_2\).
Then \(A\) has integral rank and some full minor of that rank has inverse over \(D_G\cap\mathscr L_G\).
The Moore–Penrose inverse and the support projections of \(A\) have entries in the same ring.
With the uniform hypotheses the same tests determine the rank and give (4) for \(\mathcal P_G(A)\) with a possibly different \(Q,C\).

The conclusions extend to the [bordered matrices of C1457](Yin_C_A1457_v1.md#bordered-matrices) with the following replacement of its subgroup and overlap assumptions.
Each first-kind block is over a subgroup on which the order has Conradian restriction.
Second-kind scalar blocks are allowed as there.
After the indicated eliminations and rewriting as in [C1457](Yin_C_A1457_v1.md#reducing-the-matrix-to-the-scalar-test), require (1)–(2) for each scalar in the remaining rectangle, allowing a different family for each scalar.
Use the expression given by the chosen block elimination, expanding products with the border polynomials into the specified translated subgroup terms and polynomial fractions.
For the uniform conclusion use the same \(f,q,d\) and (3) for all these families.
At matrix dimensions at most \(k\) and at most \(u\) group terms the tests use just the group labels and complex coefficients as inputs.
For integral entries, counting occupied pairs of position and group label, this gives
\[
                  \mathcal P_G(A)\ge
                        -C(k,u,f,q,d)\log(2+\|A\|_{\ell^1}).         \tag{5}
\]

In particular the uniform conclusions apply in both of the following situations.

* In the two-row test suppose each
  \[
               W_i=\bigcup_{u\in\operatorname{supp}c_i}
                           u s_i^{-1}L(p_i),\quad s_i\in S_i,\qquad
                 L(p_i)=\langle s t^{-1}:s,t\in S_i\rangle
  \]
  uses \(n_i\) distinct left cosets, with \(n_1 n_2\le2\).
  For each nonempty pairwise coset intersection through \(y\) require Conradian restriction on \(y(L(p_1)\cap L(p_2))y^{-1}\).
  There is no condition on the intersection between the two resulting subgroups.
* In a matrix \(\left(\begin{smallmatrix}p&a\\ b&c\end{smallmatrix}\right)\), let \(0\ne p\in\mathbb C H\) and let \(b\) be supported on \(u_1 H\cup u_2 H\).
  Require Conradian restriction on \(u_i H u_i^{-1}\) for \(i=1,2\).
  The column \(a,c\) is arbitrary.
  Neither normality nor amenability of \(H\) is required.

## Argument

### Recovering all fractions together

Write \(\xi_i=B_i p_i^{-1}\) on series, and let \(\xi\) be the sum of these series and all \((1d_j)t_j\).
The support of \(\xi_i\) is contained in \(R_i\) by [C1450](Yin_C_A1450_v1.md#recovering-a-whole-upper-part).
Indeed a largest exceptional point would require a contribution at its maximizing output either from \(B_i\) or from a larger input point, in both cases making it reachable.
The moves keep the indicated larger \(W_i\) invariant as in C1446.

Use \(V,W\) of [C1459](Yin_C_A1459_v1.md#statement) for \(\mathcal F\).
If \(\xi=0\) put \(D=\varnothing\).
Otherwise take \(x\) the largest support point of \(\xi\), \(\alpha=\xi_x\ne0\) and \(D=\{g:g<x\}\).
Each \(Y_i=\xi_i|_{G\setminus D}\) lies in \(V\).
Indeed, outside the cosets \(H_j t_j\) and the possible singleton \(x\), every nonzero position there must be shared with another polynomial fraction and hence is covered by (2).
Moreover
\[
                        (Y_i p_i)|_{G\setminus F_i(D)}
                                    =B_i|_{G\setminus F_i(D)} ,
\]
since the removed part maps inside \(F_i(D)\).
Thus \(Y_i\in W\) by part 3 of C1459.
This step applies to the whole covered series at once, regardless of how its terms might be assigned to different subgroups.

For an element of \(W\) evaluate a presentation \(\sum_l(1e_l) r_l\) by \(\sum_l e_l r_l\) in the affiliated algebra.
Part 1 of C1459 makes this independent of the presentation, additive and compatible with right multiplication by group polynomials.
Write \(y_i\) for the value of \(Y_i\).
Split \(Y_i p_i\) into the displayed polynomial upper part and a lower part in \(W\).
The latter can be written with every summand supported inside \(F_i(D)\) by cutting each summand of any presentation separately, using [C1451](Yin_C_A1451_v1.md#interval-restriction).
Likewise split every \((1d_j)t_j\) at \(D\).
The sum of the upper parts of those terms together with the \(Y_i\) is zero or \(\alpha x\).
Thus the same identity holds for their evaluations, including the \(y_i\).

For empty cut and \(\xi=0\) this gives \(S=0\), since \(y_i p_i=B_i\).
Otherwise substitute \(B_i p_i^{-1}=y_i+(B_i-y_i p_i)p_i^{-1}\).
We obtain the [finite identity of the form (8) in C1457](Yin_C_A1457_v1.md#recovering-a-finite-identity-for-the-scalar) with leading monomial \(\alpha x\).
Every other term is either a translated subgroup term with largest label strictly below \(x\), or such a term strictly below \(F_i(x)\) followed by \(p_i^{-1}\).
Here and below leading comparisons refer to the displayed series presentations.
The leading expressions of [C1451](Yin_C_A1451_v1.md#expressions-at-two-labels) and the [matrix construction in C1452](Yin_C_A1452_v1.md#turning-the-arithmetic-rules-into-group-matrices) now give invertibility in the indicated ring and
\[
                 \ell_G(S)\ge
                     \log|\alpha\det P^\circ|-\ell_G(P)              \tag{6}
\]
for a bounded group matrix \(P\) and nonsingular scalar matrix \(P^\circ\).
This is exactly the calculation of C1457 after its (8).
It proves both directions of the series criterion.

### Closed descriptions of the covering

First, (3) implies the second alternative in C1459 with \(N=H^{(d)}\) since the quotient is solvable.
Here is the finite set argument needed for that assertion.
An abelian group has finite nonempty sets \(B\) with \(|F B|\le(1+\varepsilon)|B|\) for any prescribed finite \(F\) and \(\varepsilon>0\).
Indeed the powers of \(F\cup\{1\}\) grow at most polynomially by counting multiplicities, so some consecutive size ratio is at most \(1+\varepsilon\).
The property passes to an extension when both the quotient and the kernel have it.
Choose a finite set in the quotient with ratio at most \(1+\delta\) for the image of \(F\), and choose lifts \(t_y\) on this set and its translates by that image.
For every \(s\in F\) write \(s t_y=t_{\bar s y} c_{s,y}\) with \(c_{s,y}\) in the kernel.
Take a finite nonempty kernel set with ratio at most \(1+\delta\) for all these finitely many \(c_{s,y}\) together.
The union of its left translates by the original lifts has ratio at most \((1+\delta)^2\) by counting the cosets.
Choosing \(\delta\) small and inducting gives the finite sets used in (1) of C1459 for a solvable quotient.

Use the records of [C1457](Yin_C_A1457_v1.md#closed-hypotheses-and-finite-certificates) for word equalities, right order and integer polynomial vanishing.
We detail the additional predicates.
There are finitely many abstract partially ordered sets on at most \(f\) indices with a least index and a meet for each pair.
Fix one such choice and name a subgroup \(H_i\) at each index, recording membership at all words.
Require the least group to be trivial, inclusions for the displayed order and
\[
                          H_{i\wedge j}=H_i\cap H_j .                 \tag{7}
\]
For each index with several maximal proper predecessors impose (3) for all those predecessors.
Impose the Conradian criterion of [C1451](Yin_C_A1451_v1.md#orders-and-the-action) on each group.
These requirements have computably enumerable finite violations.
For (3) enumerate expressions for members of the derived subgroup of depth \(d\) using finite products, inverses and commutators of words with the required membership, and test membership in the designated predecessor.
Use the known supports of polynomials after finite collection tests.

Different indices may give the same subgroup.
To verify sufficiency for the actual family of distinct groups, take the least index \(i\) among those with a given nontrivial value \(H\).
Such an index exists uniquely since their meet has the same value.
Every strictly smaller group in the family is then represented below \(i\), by taking a meet with \(i\).
All proper predecessors of \(i\) have strictly smaller values.
Thus if \(H\) has several children, so does \(i\), and each child of \(H\) occurs as the value at a maximal proper predecessor.
This proves the required condition on the actual family.
Conversely any actual family has its own such indexing.
Intersecting all subgroups with the marked group preserves (7) and the conditions at the abstract indices, since derived subgroups of a subgroup are contained in those of the larger one.

For (2) choose \(q\) indices, possibly repeated, and use \(q\) predicates on the words, allowing empty predicates.
Each predicate must respect word equality, and for words \(a,b\) satisfying the same predicate require \(a b^{-1}\) in its indicated subgroup.
Thus each such set lies in one right coset if nonempty.
Whenever two finite paths for different fractions end at the same word value require that value to satisfy at least one predicate.
This has enumerable finite violations since the starts and steps are read using
\[
                        F_i^{-1}(z)=\min_{s\in S_i} z s^{-1}.
\]
It encodes (2) exactly, including the case \(q=0\).
The predicates can simply be restricted to the marked group.
The required subgroup letters for the coefficient expressions are imposed by membership as in C1457.
Thus all these data form an effectively closed compact space and every point has a complex realization.

### Finite verification

For the uniform assertions the series proof can be run over the subfield generated by the parameters over \(\mathbb Q\).
Indeed the order hypotheses give compatible Hughes-free division rings on all the subgroups over this field, and (3) gives the needed common multiples there by the same finite set argument.
Restriction of the action and agreement of the arithmetic are as in [C1456](Yin_C_A1456_v1.md#extraction-of-finite-tests).
All scalar data in the proof can therefore be specified by quotients of integer polynomials.

For each required \(Y_i\) record a finite expression in \(W\).
Record also the upper and lower parts used for \(Y_i p_i\) and for the original translated subgroup terms.
Verify that each pair of parts adds to the corresponding expression, that the polynomial upper parts for \(Y_i p_i\) leave the indicated polynomial remainders in \(B_i\), and that the sum of the \(Y_i\) and all the retained translated subgroup terms is zero or the leading monomial as claimed.
In the zero case take all remainders and lower parts zero.
In the other case check all the strict comparisons on the remaining terms, with the finite leading expressions as in C1457.
These checks imply the identity and (6) without needing to certify a series by infinitely many coefficient equations.

In this verification the equalities in \(W\) have finite proofs by part 1 of C1459.
More explicitly, a relation on translated subgroup terms is certified by writing each coefficient in its own ring as a sum of coefficients from smaller members translated within the group.
Group the resulting terms at common representatives, with the coefficients of each group coming from one common member and adding to zero there.
Such data exist by [the finite partition in C1459](Yin_C_A1459_v1.md#the-projection-on-the-whole-union).
One can use the meet of the original indices for a common subgroup by (7).
Only finite membership and word tests are needed for the translations and the subgroup letters.
The rational identities in each member have the computable tests of [C1456](Yin_C_A1456_v1.md#statement).
This proves that all the verifications use enumerable finite data.

Apply the [finite search and removal of auxiliary data in C1457](Yin_C_A1457_v1.md#the-bounds-and-removal-of-auxiliary-data).
In brief, take a finite cover by successful certificates, found by enumerating also finite witnesses of coverage using the forbidden patterns.
Clear scalar denominators in (6) and use the polynomial norm bound on \(P\) after clearing, obtaining (4) on each successful certificate.
Two full records with identical word and vanishing answers give the same zero alternative by taking a common complex realization and using actual operations.
Finite separation of conflicting answers is therefore found by the two-copy search.
On each row multiply all output polynomials of the cover that do not vanish on that row, adding to the cost the polynomial upper bounds for the extra factors.
This gives the asserted table without any auxiliary choices.

### Matrix elimination and the examples

For two rows, elimination leaves \(-S p_2\) as in C1457.
For the general border, use the [elimination, projection formulas and logarithmic comparisons invoked in C1457](Yin_C_A1457_v1.md#reducing-the-matrix-to-the-scalar-test).
Only the actual individual subgroup division rings are needed for the initial full minors.
Each nonzero pivot in them has the estimate (6) by its leading expression.
Each second-kind pivot is a nonzero polynomial with a leading expression as well.
After eliminating these blocks, the proof just given for (1) applies to each scalar of the remaining rectangle.
Thus every nonzero scalar there is invertible with the prescribed logarithmic conclusion, as required in that argument.
Selecting the full minor gives an inner inverse and hence the indicated Moore–Penrose inverse and projections.
The omitted-zero logarithm is at least the logarithm of the full minor, the sum of the ordinary logarithms of the selected pivots.

For the uniform tests only finitely many border choices, pivot choices and scalar descriptions arise at fixed size and term count.
Use elimination over the first-kind groups by ordinary division ring pivots and expand the row and column polynomials at the border, conjugating the group letters of each rational expression as in C1457.
A subgroup term so obtained may use any family member containing the letters of that expression.
Check membership of the original block labels in their indicated first-kind groups with the same closed order conditions as before, and use (7) and the covering predicates separately for each needed family.
The pivot choices and nonzero tests are checked by C1456 on the finite tuples in the blocks.
The finite search applies to all these augmented records together, since the rank is independent of every choice under a common realization.
Multiply the polynomial bounds on the selected pivots and take the maximum cost over the finite cover as before.
At integer coefficients the nonzero polynomial values have absolute value at least one, proving (5).

For the first example, every pair of intersecting cosets through \(y\) has intersection \(y(L(p_1)\cap L(p_2))\).
This is a right coset of the prescribed conjugate subgroup.
There are at most two such cosets.
Two subgroups with their intersection and \(1\) meet the one-child condition at every nontrivial member.
Thus \(f=4,q=2,d=0\) suffice.

For the second example eliminate \(p\), obtaining \(c-bp^{-1}a\).
Write \(b=\sum_i u_i b_i\), \(b_i\in\mathbb C H\), omitting unused cosets.
For \(g\) in the support of \(a\), the corresponding product term apart from its scalar is
\[
                    u_i b_i p^{-1} g
                     =(u_i b_i u_i^{-1})(u_i p u_i^{-1})^{-1}u_i g .
\]
This is a translated rational element of the \(i\)-th conjugate subgroup.
The scalar test therefore needs only the two conjugate groups, their intersection and \(1\), now with no polynomial fractions and \(q=0\).
The initial \(p\) itself has a leading expression on \(G\).
Its logarithmic estimate and the Schur complement give the same minor argument even if \(H\) was not assigned a Conradian restriction.
For finite tests choose each used \(u_i\) from the support of \(b\) in that coset and replace \(b_i\) accordingly.
The conjugate subgroup is unchanged.
There are finitely many assignments of the terms of \(b\) to these representatives.
It suffices in verification to require membership of the conjugated labels appearing in the displayed formula in the designated family member.
For \(b=0\) or \(a=0\) use the polynomial \(c\) alone.
This completes the proof.

## Current assessment

[Selected decision](#decision-reviewed-reachable-bounds)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T18:30 |
| status | open |
| reason | The simultaneous analytic and uniform assertions, including the finite search with coinciding subgroups, await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform scalar and matrix bounds and finite tests from a cover of common reachable positions, with two two-row applications. |
| argument | [Argument](#argument) | Apply the compatible projection to recover a finite identity for the whole upper part, then use membership and path tests on a finite intersection diagram. |
| dependency | [C1459](Yin_C_A1459_v1.md#decision-reviewed-compatible-projections) | Simultaneous projections, finite identities and recovery on the whole union of cosets. |
| dependency | [C1457](Yin_C_A1457_v1.md#decision-reviewed-mixed-borders) | Logarithmic identity, matrix elimination, finite certificates, polynomial estimates and removal of auxiliary data. |
| dependency | [C1456](Yin_C_A1456_v1.md#decision-reviewed-hughes-tests) | Uniform identity checks and compatibility on the coefficient subfields. |
| dependency | [C1452](Yin_C_A1452_v1.md#decision-reviewed-conradian-subgroups) | Matrix calculation for an expression with a specified leading term. |
| dependency | [C1451](Yin_C_A1451_v1.md#decision-reviewed-conradian-cuts) | Subgroup actions, order criterion, interval restrictions and leading expressions. |
| dependency | [C1450](Yin_C_A1450_v1.md#decision-reviewed-coset-recovery) | Inclusion of the support in the reachable set. |
| dependency | [C1446](Yin_C_A1446_v1.md#decision-reviewed-coset-cancellation) | Formula for the inverse of the leading map and containment in the support cosets. |

### Decision reviewed-reachable-bounds

| Field | Value |
| --- | --- |
| date | 2026-12-23T18:33 |
| status | proved |
| reason | I accept the proof after checking the whole cut equations, the least names and covering predicates, and the two examples against R1416. The uniform search assumes the fixed bounds and condition (3) at branches. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform scalar and matrix bounds and finite tests from a cover of common reachable positions, with two two-row applications. |
| argument | [Argument](#argument) | Apply the compatible projection to recover a finite identity for the whole upper part, then use membership and path tests on a finite intersection diagram. |
| dependency | [C1459](Yin_C_A1459_v1.md#decision-reviewed-compatible-projections) | Simultaneous projections, finite identities and recovery on the whole union of cosets. |
| dependency | [C1457](Yin_C_A1457_v1.md#decision-reviewed-mixed-borders) | Logarithmic identity, matrix elimination, finite certificates, polynomial estimates and removal of auxiliary data. |
| dependency | [C1456](Yin_C_A1456_v1.md#decision-reviewed-hughes-tests) | Uniform identity checks and compatibility on the coefficient subfields. |
| dependency | [C1452](Yin_C_A1452_v1.md#decision-reviewed-conradian-subgroups) | Matrix calculation for an expression with a specified leading term. |
| dependency | [C1451](Yin_C_A1451_v1.md#decision-reviewed-conradian-cuts) | Subgroup actions, order criterion, interval restrictions and leading expressions. |
| dependency | [C1450](Yin_C_A1450_v1.md#decision-reviewed-coset-recovery) | Inclusion of the support in the reachable set. |
| dependency | [C1446](Yin_C_A1446_v1.md#decision-reviewed-coset-cancellation) | Formula for the inverse of the leading map and containment in the support cosets. |
| review | [R1416](../audits/reviews/Yin_R_A1416_v1.md#finding) | Independent inspection of the full analytic and uniform conclusions and both two-row examples. |
