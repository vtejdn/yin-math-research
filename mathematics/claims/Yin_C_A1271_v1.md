---
author: Yin
---

# A finite list of polynomial values controlling logarithmic losses on locally indicable groups

For an integral matrix with a fixed number of group labels, how fast can its determinant decrease as the coefficients grow?
The computable bound in [C514](Yin_C_A0514_v1.md#statement) depends on the sum of the coefficients in absolute value.
Here the dependence is at most logarithmic, even as the marking varies.
The same proof identifies where a failure of this estimate would have to occur on a group with integral ranks.

I developed this argument for Yin on 22 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) under [S49](../strategies/Yin_S_A0049.md#route).
In the compact space for the proof, both the coefficient field and the division ring can change.
We record one ordered quotient at each tuple.
This retains enough independence to make the leading coefficient induction of [C816](Yin_C_A0816_v1.md#the-two-ways-to-bound-an-expression) work without an analytic rank comparison at the limiting parameters.

## Statement

Use left convolution, regular ranks given by traces of range projections, the group trace summed on matrix diagonals and the logarithmic determinant \(\mathcal P\) on positive singular values, with zero omitted.
Allow rectangles, or equivalently pad by zeros.
Put \(L(X)=\max\{0,-\mathcal P(X)\}\), possibly infinite.

Fix a rectangular matrix \(X\) over \(\mathbb Z[z_1,\ldots,z_p]F_d\), where \(F_d\) is the free group on \(d\) marked letters and the \(z_i\) commute with each other and all group elements.
For a finite set \(\mathcal B\) of nonzero integral polynomials put
\[
  H_{\mathcal B}(z)=1+\log\max(1,\|z\|_\infty)
          +\sum_{b\in\mathcal B,\ b(z)\ne0}|\log|b(z)|| .
\]
An empty parameter tuple has norm zero.

There is an algorithm, given \(X\), returning \(\mathcal B\), a positive integer \(C\) and a finite list of pairs \((h,W)\).
Here \(h\) is a tuple of words in \(F_d\) and \(W\) is a square matrix of positive size over the integral polynomials in the same parameters and words in the tuple letters.
Let \(s\) be any marking by \(d\) elements of a group \(G\).
Take \(k=\mathbb Q\) or \(\mathbb C\), assume every finite matrix over \(kG\) has integral rank, and take \(z\in k^p\).
For a listed pair put \(P=\langle h(s)\rangle\).
Include it in the sum below only if \(P\) is **nontrivial with finite abelianization** and \(W(z,h(s))\) is injective.
Then
\[
          L(X(z,s))\le C\left(H_{\mathcal B}(z)
                   +\sum_{(h,W)\ {\rm included}} L(W(z,h(s)))\right).          \tag{1}
\]
All tests are determined before choosing the marking or any scalar values.

For a locally indicable group, meaning that every nontrivial finitely generated subgroup maps onto the integers, (1) holds over \(\mathbb C\) with empty sum and without a rank hypothesis.
The following consequences also hold with an arbitrary prescribed bound \(j\) on the index of a locally indicable subgroup.

* For each fixed \(X,j\) there are computable \(\mathcal B,C\) with
  \[
                          L(X(z,s))\le C H_{\mathcal B}(z)                     \tag{2}
  \]
  at all complex parameters.
  In particular for each \(m,n,u,j\) there is a computable constant \(C'\) such that every integral \(m\)-by-\(n\) matrix \(A\) with at most \(u\) nonzero entry and group label pairs satisfies
  \[
                         \mathcal P(A)\ge-C'\log(2+\|A\|_{\ell^1}).           \tag{3}
  \]
* For a number field \(K\) of degree \(D\) with ring of integers \(O\), take \(\beta\in K^p\) and \(J=\{a\in O:a\beta_i\in O\text{ for all }i\}\).
  Counting all \(D\) embeddings into \(\mathbb C\), one has a computable \(C''\) depending only on \(X,j\) such that
  \[
    \frac1D\sum_\sigma L(X(\sigma\beta,s))
       \le C''\left(1+\frac{\log[O:J]+\sum_\sigma\log\max(1,\|\sigma\beta\|_\infty)}{D}\right).
                                                                                \tag{4}
  \]
  Even the markings and groups in this sum can depend on \(\sigma\).

On any family of groups with integral ranks over \(\mathbb Q\), (3) with a constant depending on the family for each \(m,n,u\) is equivalent to the corresponding assertion for **injective square matrices on its nontrivial finitely generated subgroups with finite abelianization**.
More precisely, suppose the quotient
\[
               L(A_i)/\log(2+\|A_i\|_{\ell^1})
\]
tends to infinity with fixed shape and at most \(u\) occupied positions.
After taking a subsequence one fixed pair from (1), applied with the occupied coefficients as parameters and the group labels as letters, gives an included matrix at each index with the same divergence of its own quotient.
Its entries have degree bounded independently of the sequence and its norm is bounded by a fixed polynomial in \(2+\|A_i\|_{\ell^1}\).
There is no bound here uniform in the number \(u\) of occupied positions.

## Argument

### Remembering one quotient of each tuple

Use countable syntax for scalar expressions in the group letters, the parameters and rational constants, with addition, multiplication, negatives and inverse or zero.
A table specifies word equalities and expression equalities.
As in [C514](Yin_C_A0514_v1.md#a-compact-space-of-zero-tests), require a group, a compatible division ring with inverse of zero set to zero, and agreement on the group units.
Require characteristic zero and central parameters.
The scalar expressions without group letters generate a field \(E\) of the form \(\mathbb Q(z)\), possibly with polynomial relations on the tuple.
Require distinct group elements to be linearly independent over \(E\), by tests on finite lists of scalar expressions and words.
The table thus realizes \(E[G_s]\) in a division ring generated by it, where \(G_s\) is the abstract marked group.
For a subgroup \(H\) use the division subring \(D_H\) generated by \(E[H]\).

For each finite tuple \(h\) of words add either a terminal symbol or the signs of a nonzero ordered abelian quotient of \(H=\langle h\rangle\).
Concretely take the signs on the free abelian group on the tuple positions, as in [C514](Yin_C_A0514_v1.md#orders-of-the-degrees).
The zero signs form a subgroup, the signs descend to an additive order on the quotient and every tuple relation has zero sign.
A nonzero choice has at least one tuple letter of nonzero sign.
Write \(\pi:H\to\Lambda\) for the corresponding epimorphism and \(N=\ker\pi\).
Impose the extra requirement
\[
  \sum_i d_i g_i\ne0 \quad
  (0\ne d_i\in D_N,\quad g_i\in H,\quad
                          \pi(g_i)\text{ pairwise distinct})                 \tag{5}
\]
for nonempty finite sums.
Each test uses words in the tuple for the \(g_i\) and expressions on tuple words of sign zero for the \(d_i\).
There is no extra condition at a terminal symbol.

This space is compact and described by computably enumerable forbidden finite patterns.
Indeed the group and ring laws are tests on finite lists of words or expressions, as are the centrality, order and independence requirements.
A terminal flag and all signs can be recorded together, requiring all signs zero in the terminal case.
Use [product compactness and the finite intersection property](../audits/literature/Keh25/Yin_U001.md#exact-accepted-interfaces) on the finite alphabets.

Every actual input in (1) gives a point.
The division closure for \(k\) is a division ring by the [integral rank criterion](Yin_C_A0816_v1.md#statement).
Use the subring generated by the marked group and the field of the chosen parameters under the indicated rational operations.
For each tuple with infinite abelianization choose any epimorphism onto \(\mathbb Z\).
For all other tuples choose the terminal symbol.
Independence (5) follows from the [cyclic coordinates of C513](Yin_C_A0513_v1.md#division-by-the-height-variable-after-cancelling-the-constant), by restricting coefficients to the smaller division ring.
In this paragraph finiteness of the abelianization is used to choose the flag on actual inputs.
No conclusion about abelianization at a limit with this flag will be used.

### The algebra at a nonterminal tuple

We explain why (5) suffices even at an abstract point.
The finitely generated ordered abelian group \(\Lambda\) is free abelian of finite positive rank.
The finite sums in (5), allowing zero as well, form a crossed product over \(D_N\) inside \(D_H\).
For any subgroup of \(\Lambda\) the corresponding ring of finite sums has common nonzero left multiples for two nonzero elements.
Indeed choose a basis for this subgroup, put both supports in a box of radius \(a\), and solve \(U b=V c\) for two left multipliers supported in a box of radius \(l\).
In rank \(r\) there are \(2(2l+1)^r\) left unknowns over \(D_N\) and at most \((2l+2a+1)^r\) left linear equations.
For large \(l\) the nonzero solution gives a nonzero common multiple since the ring is inside a division ring.
The left fractions form the division ring generated by the sums, by clearing a pair of denominators at a time.
In particular for the whole quotient this is \(D_H\).

Let \(\eta:\Lambda\to\mathbb Z\) be onto.
For \(J=\ker(\eta\pi)\), \(D_J\) is precisely the division ring of fractions just described for \(\ker\eta\).
In a finite relation on distinct powers of a lift \(t\) of one with coefficients in \(D_J\), clear these coefficients by a common left denominator from that smaller crossed product.
The resulting supports in \(\Lambda\) are disjoint between powers.
By (5) every coefficient vanishes.
Consequently \(D_H\) is also the skew rational division ring in \(t\) over \(D_J\), embedded in the skew Laurent series by the same common multiple argument.
This conclusion uses the quotient as an abstract group, so \(\eta\) need not preserve its entire order.

For finitely many nonzero expressions \(a\in D_H\) choose certificates
\[
             Q_a a=P_a,\qquad
             Q_a=\sum_i q_i h_i,\qquad P_a=\sum_l p_l g_l ,                    \tag{6}
\]
with nonzero coefficient expressions over \(E[N]\), and both lists in strictly increasing order of degree.
Here and below coefficient expressions allow inverses in the division ring.
Such certificates exist by the fraction description.
One \(\eta\) can be chosen to keep all these finitely many comparisons strict, by the [separation argument of C514](Yin_C_A0514_v1.md#orders-of-the-degrees), dividing out the common divisor of its values.
Thus
\[
                              z_a=(q_1 h_1)^{-1} p_1 g_1                      \tag{7}
\]
is the whole leading homogeneous term in that cyclic expansion.
The identities, the degree comparisons, the zero signs of words in the coefficients and nonvanishing are finite tests.
At every actual point satisfying them, (7) is the leading term for the chosen cyclic quotient of that tuple, with no requirement that the same integer functional work at different points.

### A finite tree

At a point and a nonzero expression \(x\), minimize its [rational tree complexity](../audits/literature/JZLA20/Yin_U001.md#rational-complexity) over the group of monomials \(E^\times G_s\) in the table division ring.
Use the same normalization as in [C513](Yin_C_A0513_v1.md#the-rank-reduction).
After removal of zero subtrees we may write
\[
                         x=\beta\,\lambda g
\]
where \(\lambda\in E^\times\), \(g\) is a group word and \(\beta\) is a primitive minimizing expression on a tuple generating the image \(H\) of its source.
All its inverse inputs are nonzero.
Every field element used at this point can be written as a quotient of two integral polynomials, with the denominator nonzero on a clopen neighborhood.
A nonzero coefficient can also be required to have nonzero numerator.
These presentations are scalar constants for purposes of the tree.
If the source projects trivially one can take a scalar times a word and stop.

At a nonterminal symbol take (6) for the output and all inverse inputs of \(\beta\), retaining occurrences separately.
Every expression (7) for this list has strictly smaller least tree than \(x\) in the table division ring.
Indeed the cyclic realization above permits [JZLA20, Proposition 5.1](../audits/literature/JZLA20/Yin_U001.md#key-induction) over \(E\), with coefficient division subring \(D_J\), inside the skew Laurent series.
All nonzero values are already invertible.
For the output the equality case would put the primitive source in \(E^\times J\), impossible since it projects onto \(H\).
For an inverse input the weak inequality suffices since the input has smaller tree.
Complexity can only decrease on enlarging \(H\) to \(G_s\) and is unchanged by the stripped monomial, as in [C513](Yin_C_A0513_v1.md#induction-for-logarithms).
No minimality test has to be included in the certificates.

Induct on this well-order to give a local finite tree for \(x\).
Keep the equality, scalar conditions, nonvanishings and flag above.
If the flag is terminal record the two matrices specified below and stop.
Otherwise impose (6) and its finite checks and intersect with the neighborhoods supplied by induction for all (7).
This proves existence on a clopen neighborhood of the point.
At the top use finite Gaussian elimination on \(X\) in the table division ring, retaining a full minor on the pivot rows and columns when the rank is positive.
All branches use only finitely many expression tests.
Provide trees for every nonzero scalar pivot.
The resulting neighborhoods have a finite subcover by compactness.

This finite object can be found by search.
Enumerate finite covers by cylinders with the displayed algebraic data and child inclusions, and the elimination tests for the specified pivots and rank.
Check that no point is uncovered or violates a specified finite test on its indicated domain.
Each failed requirement on a point is a clopen condition.
When such a failure set is empty in the table space, finitely many forbidden cylinders cover it in the ambient product.
Enumerate these finite witnesses in parallel as in [C816](Yin_C_A0816_v1.md#existence-and-extraction-of-finite-certificates).
Only the finite checks are used for soundness, including the terminal or nonterminal flag, membership of the expressions in the named tuple syntax, and the identities and order tests for every child.
The descent argument is for termination of the search.

### Analytic estimates at actual markings

Use ordinary logarithms \(\ell\) counting the kernel when discussing invertible elements of the [logarithmic ring](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) of affiliated operators with integrable positive logarithm.
We prove membership of a scalar and its inverse in this ring together with the lower bound.
This assertion concerns actual complex operators only.
Passage to a subgroup containing all labels preserves the spectral laws by right coset decomposition.

For each \(\beta\) use the [group ring realization in C514](Yin_C_A0514_v1.md#leading-terms-and-the-ordinary-logarithm)
\[
                 \beta=D-C_1 L_0^{-1} E_1,\qquad
                 U=\begin{pmatrix}L_0&E_1\\ C_1&D\end{pmatrix}.
\]
The two matrices \(L_0,U\) are square over group words with rational functions of the parameters as coefficients.
They are full at the point, and on the checked domain, by the nonzero tests for the inverse inputs and output.
Scalar fractions are evaluated at the outset as constants.
Thus each displayed matrix can be multiplied by a scalar polynomial \(m\), nonzero on the domain, to give a matrix over integral polynomials.
Use one common \(m\) for the two.

At every terminal node retain \((h,mU)\) and, for a pivot of positive size, \((h,mL_0)\).
Also retain among the scalar polynomials the ordinary determinants of these two polynomial matrices after setting every tuple letter equal to the identity, if those polynomials are nonzero.
Let \(\mathcal B\) contain all these nonzero polynomials and all nonzero numerators, denominators and clearing polynomials used in the finitely many trees.
For any rational scalar \(\lambda\) used as a nonzero monomial coefficient we have
\[
                        |\log|\lambda||\le 2 H_{\mathcal B}(z).
\]
Here and below constants may be increased by computable integers for products and repetitions.
Each group ring matrix in the display has log of the maximum of one and its operator norm at most a computable multiple of \(H_{\mathcal B}(z)\).
Indeed an integral polynomial \(b\ne0\) is bounded in modulus by its coefficient sum in absolute value times \(\max(1,\|z\|_\infty)^{\deg b}\).
Apply the triangle inequality to the finitely many terms and use the nonzero denominators.
In particular whenever \(\ell(L_0)\) is finite it is bounded above by a computable multiple of \(H_{\mathcal B}(z)\), by multiplying this norm bound for the logarithm by the size of \(L_0\).
Take the empty pivot logarithm to be zero.

Fix an actual point with the prescribed choice of flags.
If the sum on the right of (1) is infinite the inequality is automatic.
Otherwise at a terminal node of the selected tree both cleared matrices are injective by their full division ranks.
When \(P\ne1\) their losses are in that sum.
When \(P=1\) their nonzero ordinary determinants were put into \(\mathcal B\), so the losses are at most \(H_{\mathcal B}(z)\).
Removing \(m\) changes logarithms by the matrix size times \(\log|m|\).
Consequently \(U,L_0\) and their inverses belong to the logarithmic ring.
For the inverses this uses injectivity, the square sizes and finiteness of the negative logarithmic integrals.
Schur elimination now gives membership for \(\beta,\beta^{-1}\) and
\[
                        \ell(x)=\ell(U)-\ell(L_0)+\log|\lambda| .
\]
This gives the required lower bound at the node.

For a nonterminal node, the child assertions supply membership for (7) and its inverse, hence also for the coefficient and its inverse after removing the group unit in the chosen cyclic direction.
Use [C816, (5)–(7)](Yin_C_A0816_v1.md#a-cyclic-inequality-with-hypotheses-only-on-leading-terms) before estimating its pivot cost.
The conclusion needed there is membership for \(\beta,\beta^{-1},L_0,L_0^{-1}\) and
\[
                \ell(x)\ \ge\ \log|\lambda|+\sum_a\ell(z_a)-\ell(L_0).         \tag{8}
\]
To specify the application with varying scalars, at each actual point work over \(k\) and fix all the specialized coefficients.
The cyclic fraction realization over the kernel division ring holds over either field.
Scaling a lift of one by a positive rational fixes every scalar and every degree zero coefficient.
The cancellation identity of [C513, (3)](Yin_C_A0513_v1.md#division-by-the-height-variable-after-cancelling-the-constant) therefore gives the same logarithmic memberships and the asymptotics C816 (6) for the list of outputs and inverse inputs.
The pivot recursion gives C816 (7) with these same occurrences.
The radial regularized logarithm of \(U\) is convex in log radius by the [subharmonic comparison](Yin_C_A0468_v1.md#a-local-logarithmic-comparison).
The chord argument at rational radii in C816 yields \(\ell(U)\ge\sum_a\ell(z_a)\).
This proves (8) with complex as well as rational coefficients.
The upper bound for \(\ell(L_0)\) just proved replaces the constant used for a single fixed expression in C816.

The scalar leaves cost at most \(2H_{\mathcal B}(z)\).
Adding the bounds up the finite trees and then on the pivots of the full minor gives (1).
Indeed the original entries are bounded, so the scalar memberships at successive pivots justify the elementary shears in the logarithmic ring and give the sum formula on the minor.
The [full minor comparison of C513](Yin_C_A0513_v1.md#singular-matrices-and-the-group-consequences) bounds the omitted-zero logarithm below by the minor logarithm, and rank zero costs nothing.
An integer \(C\) is obtained by adding the individual norm and scalar costs and counting the occurrences of the tests over the finite cover.

### Heights and the location of a possible failure

Locally indicable groups have integral complex ranks by [JZLA20, Corollaries 6.2–6.3](../audits/literature/JZLA20/Yin_U001.md#atiyah-proof).
No nontrivial subgroup in the sum of (1) can occur.
For a locally indicable subgroup of index \(l\le j\), use the matrix of the group action on the \(l\) left translates of the subgroup space obtained from representatives of the cosets \(gH\).
Explicitly identify \(\delta_h\) in component \(i\) with \(\delta_{g_i h}\).
Each marked generator gives a permutation of the components with one element of \(H\) per column, by \(g g_i=g_{i'}h_{g,i}\).
For the logarithm use the summed subgroup trace divided by \(l\), since each diagonal trace at a coset representative equals the group trace by right translation, first for spectral projections and hence for the integral.
This is the [finite index calculation](../audits/literature/Luc22/Yin_U001.md#transfers-and-finite-group-calculations).
For each \(l\) enumerate the finitely many generating permutations and give the subgroup entries fresh labels.
Take the union of the polynomial lists and the maximum of the constants.
This proves (2).

To get (3), take one parameter and one group letter for each occupied position, and enumerate their finitely many placements.
Each nonzero evaluated polynomial at an integer tuple has modulus at least one.
The polynomial upper bound thus controls (2) by a computable multiple of \(\log(2+\|A\|_{\ell^1})\).

For (4), fix \(b\in\mathcal B\) of total degree \(a\).
If \(b(\beta)=0\), its term is omitted at every embedding.
Otherwise \(b(\beta)J^a\subseteq O\), so
\[
           \prod_\sigma |\sigma b(\beta)|\ \ge\ [O:J]^{-a}.
\]
Indeed multiplication by this nonzero element scales lattice covolume by the absolute field norm and \([O:J^a]=[O:J]^a\) by [C471, (6)](Yin_C_A0471_v1.md#paying-only-for-the-denominator-ideal).
The lattice computation is the one in [C475](Yin_C_A0475_v1.md#a-multiplier-balanced-at-the-embeddings).
Hence the sum of the absolute logarithms is at most twice the sum of their positive parts plus \(a\log[O:J]\).
Use the polynomial upper bound and sum (2) to get (4).

Finally, on the general integral rank family apply (1) with the placements used for (3).
The norms of the listed polynomial matrices are bounded by a fixed polynomial in the coefficient norm plus two, even when labels coincide.
Thus a logarithmic bound for the indicated injective matrices on subgroups suffices.
Necessity follows by subgroup inclusion.
For a diverging sequence pass to one placement and choose the largest included loss at each index where that list is nonempty.
By (1) the list must be nonempty eventually and the selected loss divided by the original logarithmic cost tends to infinity.
A fixed pair recurs on a subsequence and its own logarithmic cost is at most a constant times the original one.
This gives the asserted transfer.

## Current assessment

[Selected decision](#decision-reviewed-coefficient-heights)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T13:08 |
| status | open |
| reason | The ordered quotient chosen in a varying division table, the analytic estimates and the uniform height consequences await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(4), effectivity, finite index, and the transfer of divergence with boundedly many occupied positions. |
| argument | [Argument](#argument) | Chosen signs and independence, cyclic comparison, finite certificates, scalar and matrix bounds, and the consequences for heights and subgroups. |
| dependency | [C816](Yin_C_A0816_v1.md#decision-reviewed-finite-logarithmic-tests) | Integral rank criterion, cyclic logarithmic calculation through (7), finite search and pivot method, with the pointwise field check in (8) here. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Cyclic coordinates, cancellation and logarithmic ring, primitive tree argument and comparison with a full minor. |
| dependency | [C514](Yin_C_A0514_v1.md#decision-reviewed-uniform-indicable) | Division tables, ordered comparisons, scalar realization, elimination and effective finite covers. |
| dependency | [JZLA20](../audits/literature/JZLA20/Yin_U001.md#rational-complexity) | Source normalization, [Proposition 5.1](../audits/literature/JZLA20/Yin_U001.md#key-induction) in cyclic series and [complex integral ranks](../audits/literature/JZLA20/Yin_U001.md#atiyah-proof) on locally indicable groups. |
| dependency | [Keh25](../audits/literature/Keh25/Yin_U001.md#exact-accepted-interfaces) | Compactness of products and finite subcovers for the table argument. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring, inverse membership and multiplicativity on the actual inputs. |
| dependency | [C468](Yin_C_A0468_v1.md#a-local-logarithmic-comparison) | Radial logarithmic convexity at a cyclic quotient as in C816. |
| dependency | [Luc22](../audits/literature/Luc22/Yin_U001.md#transfers-and-finite-group-calculations) | Subgroup and finite index trace calculations in the regular representations. |
| dependency | [C471](Yin_C_A0471_v1.md#paying-only-for-the-denominator-ideal) | Only the index identity (6) in a number field for (4). |
| dependency | [C475](Yin_C_A0475_v1.md#a-multiplier-balanced-at-the-embeddings) | Covolume and archimedean scaling of the embedded ideal in the same calculation. |

### Decision reviewed-coefficient-heights

| Field | Value |
| --- | --- |
| date | 2026-12-22T13:14 |
| status | proved |
| reason | The selected quotient in the compact table suffices for cyclic descent. The analytic estimate then separates the terminal logarithms from the polynomial costs. The independent finding confirms the field, subgroup and bounded support hypotheses. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(4), effectivity, finite index, and the transfer of divergence with boundedly many occupied positions. |
| argument | [Argument](#argument) | Chosen signs and independence, cyclic comparison, finite certificates, scalar and matrix bounds, and the consequences for heights and subgroups. |
| dependency | [C816](Yin_C_A0816_v1.md#decision-reviewed-finite-logarithmic-tests) | Integral rank criterion, cyclic logarithmic calculation through (7), finite search and pivot method, with the pointwise field check in (8) here. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Cyclic coordinates, cancellation and logarithmic ring, primitive tree argument and comparison with a full minor. |
| dependency | [C514](Yin_C_A0514_v1.md#decision-reviewed-uniform-indicable) | Division tables, ordered comparisons, scalar realization, elimination and effective finite covers. |
| dependency | [JZLA20](../audits/literature/JZLA20/Yin_U001.md#rational-complexity) | Source normalization, [Proposition 5.1](../audits/literature/JZLA20/Yin_U001.md#key-induction) in cyclic series and [complex integral ranks](../audits/literature/JZLA20/Yin_U001.md#atiyah-proof) on locally indicable groups. |
| dependency | [Keh25](../audits/literature/Keh25/Yin_U001.md#exact-accepted-interfaces) | Compactness of products and finite subcovers for the table argument. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring, inverse membership and multiplicativity on the actual inputs. |
| dependency | [C468](Yin_C_A0468_v1.md#a-local-logarithmic-comparison) | Radial logarithmic convexity at a cyclic quotient as in C816. |
| dependency | [Luc22](../audits/literature/Luc22/Yin_U001.md#transfers-and-finite-group-calculations) | Subgroup and finite index trace calculations in the regular representations. |
| dependency | [C471](Yin_C_A0471_v1.md#paying-only-for-the-denominator-ideal) | Only the index identity (6) in a number field for (4). |
| dependency | [C475](Yin_C_A0475_v1.md#a-multiplier-balanced-at-the-embeddings) | Covolume and archimedean scaling of the embedded ideal in the same calculation. |
| review | [R1222](../audits/reviews/Yin_R_A1222_v1.md#finding) | Whole argument, finite search, variable coefficients and number fields, finite index, and the precise scope of the subgroup transfer. |
