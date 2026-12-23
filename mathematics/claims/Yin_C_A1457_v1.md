---
author: Yin
---
# A computable logarithmic bound for borders with overlapping denominator supports

A scalar pivot on a right-ordered group can involve both arbitrary polynomial denominators and rational terms from different locally indicable subgroups.
The estimate here controls cancellations when the overlaps between the denominators are carried by a family of subgroups with Conradian restrictions.
It is uniform in the ambient group and in the lengths of words needed to witness the overlaps.
In particular the ambient group need not be locally indicable.

I developed this argument on 23 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract), along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It combines the [recovery in C1452](Yin_C_A1452_v1.md#recovery-for-one-order), the [finite tests in C1456](Yin_C_A1456_v1.md#statement) and the [border argument of C1420](Yin_C_A1420_v1.md#reducing-to-scalar-sums).

## Statement

### Allowed subgroups and scalar sums

Let \(G\) have a right order and let \(\mathcal H\) be a family of subgroups containing the trivial group and stable under conjugation by \(G\).
Require distinct members to intersect trivially.
On every member require a Conradian restriction, that is, [C1451, (1)](Yin_C_A1451_v1.md#statement) for the restricted order.
This permits a single normal subgroup together with \(1\), or all the conjugates of a malnormal subgroup together with \(1\), subject to the order condition.

Use the actual division closure \(D_G\) of \(\mathbb CG\) in the affiliated algebra, the logarithmic ring \(\mathscr L_G\), ordinary logarithm \(\ell_G\) and logarithm \(\mathcal P_G\) omitting zero singular values as in [C1420](Yin_C_A1420_v1.md#statement).
Use left convolution and the group trace summed on matrix diagonals.
For \(H\in\mathcal H\) write \(D_H\) for the actual division ring on \(\mathbb C H\).
Consider
\[
             S=\sum_{i=1}^m B_i p_i^{-1}+\sum_j d_j t_j,\qquad
       B_i,p_i\in\mathbb C G,\ p_i\ne0,\quad d_j\in D_{H_j},\
                             H_j\in\mathcal H,\ t_j\in G .             \tag{1}
\]
All sums are finite.
Put \(L(p)=\langle s t^{-1}:s,t\in\operatorname{supp}p\rangle\).
Assume
\[
          L(p_i)\cap L(p_{i'})\ \text{is contained in a member of }
                        \mathcal H\quad\text{for every }i<i'.        \tag{2}
\]
There is no further intersection condition between \(L(p_i)\) and the \(H_j\).
In particular one completely unrestricted denominator is allowed alongside all the rational subgroup terms.

Then \(S\) is zero or a unit of \(D_G\cap\mathscr L_G\).
For a fixed finite description by words and integer polynomials in complex parameters \(z\), with each \(d_j\) given by a rational expression in specified words in \(H_j\) and the scalars, finitely many word identities and integer polynomial vanishing tests determine which case holds.
Take inverse of zero to be zero in the specified subgroup expressions.
In the nonzero case the tests give a polynomial \(Q\) with \(Q(z)\ne0\) such that
\[
             \ell_G(S)\ \ge\ \log|Q(z)|-C\log(2+\|z\|_\infty).       \tag{3}
\]
Here and below the polynomials have integer coefficients, the constants are nonnegative integers and the norm of the empty tuple is zero.
The table and \(C\) are computable from the description.
The tests require neither subgroup membership answers nor order comparisons on input.
The stated hypotheses are promises.

### Bordered matrices

Let \(A\) be a complex group matrix with one distinguished row and one distinguished column, possibly added as zeros.
After permuting the other rows and columns suppose the matrix remaining on their deletion is block diagonal, allowing rectangular and singular blocks and isolated rows or columns.
Use the following two kinds of blocks.

* A block may have all its entries over one member of \(\mathcal H\).
* A block may be an arbitrary nonzero scalar polynomial \(p_i\) in a single position.
  Write \(w_i,v_i\) for its entries in the distinguished row and column, respectively.
  For these blocks together make the list of denominators
  \[
                 g^{-1}p_i g\quad
            (w_i\ne0,\ g\in\operatorname{supp}v_i).                 \tag{4}
  \]
  Require (2) on this list, indexed by the pairs \((i,g)\).

Then the rank is an integer \(r\).
There is an invertible submatrix of size \(r\) whose inverse has entries in \(D_G\cap\mathscr L_G\).
The Moore–Penrose inverse and the range and kernel projections have entries there too.

At dimensions at most \(k\) with at most \(u\) terms \(z_j g_j\) altogether, including possible repetitions and zero coefficients, there are computable finite tests as above determining \(r\) and a \(Q\) with \(Q(z)\ne0\) such that
\[
              \mathcal P_G(A)\ \ge\
                         \log |Q(z)|-C(k,u)\log(2+\|z\|_\infty).
                                                                        \tag{5}
\]
Neither a choice of border nor a block decomposition is needed as input to these tests.
In particular, for integral \(A\) with at most \(u\) occupied pairs of position and group element,
\[
                 \boxed{\quad\mathcal P_G(A)\ \ge\
                          -C(k,u)\log(2+\|A\|_{\ell^1}).\quad}        \tag{6}
\]
At fixed complex coefficients ranks are locally constant within this class of marked groups.

For example, for
\[
                          A=\begin{pmatrix}p_1&p_2\\c_1&c_2\end{pmatrix}
\]
with \(p_1,p_2\ne0\), conclusions (5)–(6) and the rank and inverse conclusions also hold whenever \(L(p_1)\cap L(p_2)\) is contained in a member of \(\mathcal H\).
There is no restriction on the second row in this example.

## Argument

### Recovering a finite identity for the scalar

For the fixed description work over the field \(E\subseteq\mathbb C\) generated by the coefficients or parameters over \(\mathbb Q\).
Use the actual division subrings generated over \(E\).
They are Hughes-free on the subgroups concerned by [C1451](Yin_C_A1451_v1.md#statement), and the arithmetic and series actions restrict to the smaller field as in [C1456](Yin_C_A1456_v1.md#extraction-of-finite-tests).
All logarithmic calculations may use the full complex algebras.

Take the series on the input \(1\) for the first sum of (1) as in [C1450](Yin_C_A1450_v1.md#a-test-on-one-order), and add the series \((1d_j)t_j\) on their own right cosets.
Write \(\xi\) for this combined series and \(\xi_i=B_i p_i^{-1}\) for the polynomial fractions on series.
If \(\xi=0\) put \(D=\varnothing\).
Otherwise write \(x=\max\operatorname{supp}\xi\), \(a=\xi_x\ne0\) and put \(D=\{g:g<x\}\).
For a polynomial \(p_i\) use \(F_i(r)=\max_{s\in\operatorname{supp}p_i}r s\).
Thus \(F_i(D)\) is empty or consists of all points strictly below \(F_i(x)\).

We need to cover the parts of \(\xi_i\) outside \(D\).
Choose \(s_i\in\operatorname{supp}p_i\).
The support of \(\xi_i\) is contained in the union of \(u s_i^{-1} L(p_i)\) over \(u\in\operatorname{supp}B_i\) by [C1450](Yin_C_A1450_v1.md#applying-the-test).
Where such a coset meets one for a different index \(i'\), the intersection has the form
\[
                    y\big(L(p_i)\cap L(p_{i'})\big)
                          \ \subseteq\ (y H y^{-1})y
\]
for a member \(H\) in (2) and any point \(y\) of the intersection.
These give finitely many right cosets of members of \(\mathcal H\).
Add all \(H_j t_j\) and the singleton \(x\) when present.
This covers the required parts since every position outside \(D\) other than \(x\) must cancel.
There is no bound required on the word lengths for the \(y\).

Combine equal subgroups in one family of cosets, indexed now by \(\lambda\) with subgroup \(J_\lambda\).
Cosets for distinct subgroups meet in at most one point since the subgroups meet trivially.
The same is true after independent right translations, so the intersections after multiplying the families by \(\operatorname{supp}p_i\) are finite.
Assign each covered point to just one containing family.
For each \((1d_j)t_j\) first cut away \(D\).
The retained and discarded parts are rational on its own coset by [C1451](Yin_C_A1451_v1.md#interval-restriction).
Of the retained part only finitely many points can be assigned to other families.
They are monomials, and each can be written on its assigned coset using that subgroup.
Thus the retained series in every family is rational there.

For each \(i,\lambda\) write \(Y_{i\lambda}\) for the part of \(\xi_i\) outside \(D\) assigned to that family.
By [the separation in C1450](Yin_C_A1450_v1.md#separating-subgroups) the restriction of \(Y_{i\lambda}p_i\) outside \(F_i(D)\) is a polynomial \(b_{i\lambda}\).
Indeed the full sum there is \(B_i\) restricted to this region and all overlaps after multiplication are finite.
The [recovery in C1452](Yin_C_A1452_v1.md#recovery-for-one-order) gives rationality of \(Y_{i\lambda}\) on these cosets.
Let \(y_{i\lambda}\) be its affiliated value.
We have identities
\[
             y_{i\lambda}p_i=b_{i\lambda}+q_{i\lambda},\qquad
             B_i=\sum_\lambda b_{i\lambda}+b_i^- ,                  \tag{7}
\]
where \(q_{i\lambda}\) is a finite sum of rational terms on right cosets of \(J_\lambda\), each supported in \(F_i(D)\) on series, and \(b_i^-\) is polynomial supported there.
Indeed take the lower cut of the product on each output coset, again using C1451.
For each \(\lambda\) the sum of its \(y_{i\lambda}\) and its assigned rational terms from the second sum in (1) is zero or the assigned \(a x\).
These equalities hold in the affiliated algebra since on each right coset equality of series from its division ring gives equality of coefficients in that ring, by injectivity of evaluation at \(1\).

If \(D\) was taken empty because \(\xi=0\), every lower part vanishes, and (7) gives \(S=0\).
Otherwise, substituting (7) gives an identity
\[
               S=a x+\sum_h f_h u_h+
                              \sum_l e_l r_l p_{i(l)}^{-1}.          \tag{8}
\]
Here \(f_h,e_l\) are nonzero rational coefficients in individual subgroup rings, including the trivial one.
The first sum uses the discarded parts of the original rational terms and the second uses \(b_i^-\) and the negatives of \(q_{i\lambda}\).
Consequently the largest labels of \((1 f_h)u_h\) and \((1 e_l)r_l\) are strictly below \(x\) and \(F_{i(l)}(x)\), respectively.

Now use [C1451](Yin_C_A1451_v1.md#expressions-at-two-labels) on each coefficient at \(1\) and translate the outputs on the right.
Widen to the indicated upper labels, setting the coefficients there to zero.
For \(p_i\) the arrow from \(x\) to \(F_i(x)\) has nonzero coefficient at the unique maximizing group element, so it can be inverted.
We obtain a finite expression for \(S:1\to x\) with coefficient \(a\).
By [the matrix construction of C1452](Yin_C_A1452_v1.md#turning-the-arithmetic-rules-into-group-matrices) this gives a unit in \(D_G\cap\mathscr L_G\), and a bounded square group matrix \(P\) and a nonsingular scalar matrix \(P^\circ\) with
\[
                  \ell_G(S)\ \ge\
                     \log|a\det P^\circ|-\ell_G(P).                 \tag{9}
\]
Empty blocks have determinant one and logarithm zero.
The very same conclusion holds for any single nonzero subgroup coefficient, by its leading expression alone.

### Reducing the matrix to the scalar test

Use the elimination in [C1420](Yin_C_A1420_v1.md#reducing-to-scalar-sums).
Take a full minor of maximum size over the subgroup division ring in each block of the first kind.
All the nonzero pivots in ordinary elimination over that division ring have logarithmic inverses by (9) for individual coefficients.
Those minors therefore have inverses over \(D_G\cap\mathscr L_G\), and the rest of each block vanishes on eliminating its minor.
For a block of the second kind use \(p_i\) itself, invertible with the same logarithmic conclusion by the arrow to its largest label.

Eliminating the sum of the chosen square blocks leaves a rectangle
\[
                            \begin{pmatrix}0&v\\w&s\end{pmatrix}.
\]
Each entry contributed by a first-kind block is a finite sum of terms \(a d b\), where \(a,b\) are group elements and \(d\) belongs to its division ring, incorporating scalar factors.
Write \(a d b=(a d a^{-1})(a b)\) with coefficient in the division ring on the conjugate subgroup, since conjugation preserves the generated operations and inverses.
The distinguished row and column themselves also give polynomial contributions.
The only contribution from a second-kind block is to \(s\), and it is
\[
                   -w_i p_i^{-1}v_i
                    =-\sum_{g\in\operatorname{supp}v_i}
                                   (v_i)_g w_i g (g^{-1}p_i g)^{-1}
\]
when \(w_i\ne0\).
Thus every scalar entry has the form (1) with (2) by (4).

If \(v,w\) are both nonzero, take a nonzero entry of each, giving an invertible triangular minor of size two after a permutation.
The rank is at most two by the shape.
If exactly one is nonzero, one of its nonzero entries suffices and the rank is one.
Otherwise the rank is the zero or one given by \(s\).
Combining this minor with the eliminated blocks gives a minor \(M\) of the full rank with the asserted inverse, by the [block and projection argument of C1420](Yin_C_A1420_v1.md#projections-and-the-moorepenrose-inverse).
In particular the inserted inverse gives an inner inverse, from which the two projections and the Moore–Penrose inverse there have entries in the stated ring.
By [the logarithmic and deletion comparisons of C1420](Yin_C_A1420_v1.md#reducing-to-scalar-sums), \(\mathcal P_G(A)\ge\ell_G(M)\) and the latter is the sum of ordinary logarithms of the eliminated nonzero scalar pivots and at most two selected entries of the last rectangle.
The empty minor contributes zero.

In the two-row example take \(S=c_1 p_1^{-1}-c_2 p_2^{-1}\).
Eliminating \(p_1\) leaves \(-S p_2\).
Use \(p_1\) alone for \(S=0\) and otherwise the full matrix with logarithm \(\ell_G(p_1)+\ell_G(p_2)+\ell_G(S)\).
This gives the same conclusions by the same comparisons.

### Closed hypotheses and finite certificates

We describe the uniformity argument, including why unknown intersections of subgroups require no membership oracle.
Restrict to the subgroup generated by the input letters.
The analytic operations and trace are preserved by [subgroup inclusion](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).
Intersect all members of \(\mathcal H\) with this subgroup.
They still satisfy the hypotheses, including conjugation by the smaller group.
All needed overlaps can be witnessed inside this marked group.
Subgroup expressions using specified words also restrict, by C1456.

Record word equalities, a right order, and vanishing of integer polynomials in the parameters.
Use the [closed conditions of C1420](Yin_C_A1420_v1.md#a-computable-finite-list-independent-of-the-order), so every possible record has a complex realization.
Indeed the scalar data give a prime ideal disjoint from nonzero integers.
The fraction field of the quotient embeds in \(\mathbb C\) by choosing algebraically independent complex numbers for a transcendence basis and extending over a finite algebraic extension.

Only finitely many subgroups need be named, one per required coefficient group or first-kind block and one witness per pair in (2), allowing repetitions.
In the matrix problem also record the finite choices of decomposition and supports after collecting equal labels and coefficients.
For each named subgroup use a membership bit at every word.
The following conditions have computably enumerable finite witnesses of failure.

* Membership respects word equality, describes a subgroup and includes the required labels.
  Add the trivial subgroup and use all conjugates by words, whose memberships are read by conjugating back.
* On every conjugate impose the [two-element criterion of C1451](Yin_C_A1451_v1.md#orders-and-the-action) with the reverse opposite convention.
  For any two conjugates, a nonidentity member of both forces agreement of membership at every word.
* For (2), whenever a word in the support differences of one denominator and a word in those of the other have equal values, require membership of that value in the named witness.

In particular the last condition uses all pairs of such words and does not require a fixed length for the first intersection.
These requirements are exact, since taking just the named subgroups, their conjugates and the trivial group yields an allowed family.
The finite choices and the nonzero denominator tests, including any required collected support, also use finite answers.
Thus the augmented records form an effectively closed compact space.

At each record the preceding proofs give finite certificates.
We detail the equalities that need checking.
For (7) list the \(y_{i\lambda},q_{i\lambda}\) as finite sums of subgroup expressions times words, and the polynomials \(b_{i\lambda},b_i^-\).
For the other terms list the retained and discarded expressions for each \(d_j t_j\) on its own coset and the finitely many monomials reassigned between families.
Check that the two parts add to the original and that each reassignment is an equality of monomials.
Check (7) and the assigned sums in each family, keeping the scalar monomial \(a x\) only in the nonzero case.
In the zero case require all the discarded and lower terms to vanish.
In the nonzero case check the finite arrows for the right side of (8), using the indicated leading coefficients and strict comparisons.
No verification of the full cut is needed, since the finite identities imply the expression for \(S\) and the arrows give (9) directly.

All these checks use group polynomial identities or a single subgroup at a time.
Indeed multiplication on the right by a polynomial just translates cosets and scales terms.
For equalities in a family, group terms by right coset of that subgroup using membership tests on word differences, writing each term on the chosen representative.
Check equality of the resulting coefficients in the subgroup division ring.
This is sufficient for the identity, and the construction gave equality on every such coset.
The words used in any one subgroup check need only lie in that subgroup.
By [C1456](Yin_C_A1456_v1.md#statement) there are computable finite tests for these checks, including identities of the arrows with the prescribed values, on the finite tuples of subgroup words.
The scalar coefficients needed can all be expressed by quotients of integer polynomials, with nonzero denominators tested.
The matrix eliminations involve just finitely many additional subgroup expressions, pivot decisions and choices of nonzero entries.
Any conjugation of an expression can be checked syntactically by conjugating all its group letters.
The verification can use conjugates of named groups even if some of those conjugates coincide.
The proof of existence groups identical subgroups before choosing the certificate, while verification needs only the indicated memberships and identities.

### The bounds and removal of auxiliary data

For every nonzero scalar used in a logarithm take its certificate (9).
For a matrix \(P\) of size \(h\) in (9) choose a common nonzero polynomial denominator \(b(z)\) for its coefficients, using \(1\) if empty.
Write \(a\det P^\circ=N(z)/D_0(z)\) with both values nonzero.
The operator norm of \(b(z)P\) is at most the sum of absolute values of its group coefficients, which for positive size is bounded above by a computable power of \(2+\|z\|_\infty\) using polynomial degrees and sums of absolute coefficients.
This bounds its logarithm above by \(h\) times the logarithm of that power.
For size zero the logarithm is zero.
Thus (9) gives (3) on the certificate with \(Q=N b^h\), bounding \(\log|D_0|\) above by the same polynomial estimate with its own exponent.
For the matrix result multiply these \(Q\)'s over the pivots just used and add the costs.
Use \(1\) for the empty product.
This includes the two-row calculation.

Enumerate the finite certificates and their successful answer patterns, recording also the nonvanishing of every output polynomial.
They cover the augmented compact space.
As in [C1456](Yin_C_A1456_v1.md#extraction-of-finite-tests), search for a finite cover with a finite witness excluding failure of coverage.
All words, polynomials, subgroup references by names and conjugating words, and syntactic proof data can be enumerated.
Only finite tests and finite enumerated exclusions are used at any one trial.
This gives a terminating algorithm.

To remove order, membership and all finite auxiliary choices, project to the word equalities and scalar vanishing answers.
Over a single projected record all successful certificates give the same rank or the same zero alternative.
Indeed realize the coefficients by the same complex tuple and the group by the same marked group.
All the hypotheses and certificates are still met in their respective augmented records.
The matrix or the scalar is the same in that realization, since the specified rational terms are evaluated by actual operations in the affiliated algebra, with zero inversions fixed.
The two disjoint compact sets for different answers can therefore be separated by finite base tests.
One finds enough tests effectively by the [two-copy search of C1420](Yin_C_A1420_v1.md#a-computable-finite-list-independent-of-the-order), using two full sets of auxiliary data and the same base record, excluding each conflicting pair of certificates by finitely many forbidden patterns.

For the logarithm, refine the base tests by vanishing of every output polynomial in the finite cover.
On each row take the product of **all** the listed polynomials that do not vanish on it.
This includes a valid one whenever a bound is required.
Each extra absolute value is at most a computable power of \(2+\|z\|_\infty\), so increasing the constant by the sum of all these exponents preserves the bound.
Use the maximum over the finite cover, and for (5) over all position and dimension patterns.
This proves (3) and (5) and the assertions about tests.
A nonzero integer value has absolute value at least one, proving (6).
The argument gives no practical size estimate for the finite search.

## Current assessment

[Selected decision](#decision-reviewed-mixed-borders)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T18:14 |
| status | open |
| reason | The mixed recovery argument and the computable estimates await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite tests, rank and logarithmic estimates for mixed scalar sums, bordered matrices and the two-row example. |
| argument | [Argument](#argument) | Separate cuts on finitely many cosets, use the resulting identities at leading labels, then extract uniform certificates with named subgroups and remove the auxiliary choices. |
| dependency | [C1452](Yin_C_A1452_v1.md#decision-reviewed-conradian-subgroups) | Recovery by cosets with Conradian restriction and the group matrix attached to a finite expression. |
| dependency | [C1450](Yin_C_A1450_v1.md#decision-reviewed-coset-recovery) | Supports of right fractions, separation at finite intersections and the lower restriction identities. |
| dependency | [C1451](Yin_C_A1451_v1.md#decision-reviewed-conradian-cuts) | Order criterion, cuts in individual subgroup rings and leading expressions. |
| dependency | [C1456](Yin_C_A1456_v1.md#decision-reviewed-hughes-tests) | Uniform finite checks of subgroup identities, restriction and effective compact searches. |
| dependency | [C1420](Yin_C_A1420_v1.md#decision-reviewed-abelian-blocks) | Border elimination, logarithmic and projection calculations, complex records and removal of auxiliary orders. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Restriction of the analytic operations and trace to the marked group. |

### Decision reviewed-mixed-borders

| Field | Value |
| --- | --- |
| date | 2026-12-23T18:18 |
| status | proved |
| reason | I accept the proof after checking the assigned monomials, the right coset equations, the residual rank and the closed family conditions against R1413. The lower bound allows logarithmic loss at fixed size and support count. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite tests, rank and logarithmic estimates for mixed scalar sums, bordered matrices and the two-row example. |
| argument | [Argument](#argument) | Separate cuts on finitely many cosets, use the resulting identities at leading labels, then extract uniform certificates with named subgroups and remove the auxiliary choices. |
| dependency | [C1452](Yin_C_A1452_v1.md#decision-reviewed-conradian-subgroups) | Recovery by cosets with Conradian restriction and the group matrix attached to a finite expression. |
| dependency | [C1450](Yin_C_A1450_v1.md#decision-reviewed-coset-recovery) | Supports of right fractions, separation at finite intersections and the lower restriction identities. |
| dependency | [C1451](Yin_C_A1451_v1.md#decision-reviewed-conradian-cuts) | Order criterion, cuts in individual subgroup rings and leading expressions. |
| dependency | [C1456](Yin_C_A1456_v1.md#decision-reviewed-hughes-tests) | Uniform finite checks of subgroup identities, restriction and effective compact searches. |
| dependency | [C1420](Yin_C_A1420_v1.md#decision-reviewed-abelian-blocks) | Border elimination, logarithmic and projection calculations, complex records and removal of auxiliary orders. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Restriction of the analytic operations and trace to the marked group. |
| review | [R1413](../audits/reviews/Yin_R_A1413_v1.md#finding) | Independent inspection of both scalar and matrix claims, including the examples and computability under the promises. |
