---
author: Yin
---

# Rank and logarithm under changing commutations between two families of lamps

On 31 December 2026 UTC I continued A0006 v2 on S49.
A proposed failure of a lower bound uses a scalar expression vanishing at a limit where new commutations hold.
[C2736](Yin_C_A2736_v1.md#statement) treats finite products with coefficients on the position group without rank assumptions.
Here we compare **all** matrix ranks and also the signed logarithms.
The comparison of logarithms in one direction is unconditional.
For the continuity conclusion we use integer ranks, which are necessary even for the individual assertion in A0006 on torsion-free groups.

## Statement

### Markings

Fix positive finite \(p,q\).
For a torsion-free group \(H\) on a finite marking and arbitrary subsets \(S_{ab}\subseteq H\) for \(1\le a\le p,\ 1\le b\le q\), put
\[
  \Gamma(H,S)=
       \big\langle H,x_1,\ldots,x_p,y_1,\ldots,y_q
          \mid [x_a,s y_b s^{-1}]=1\quad(s\in S_{ab})\big\rangle .
\]
Use the original marking and the \(p+q\) new letters.
These groups are torsion-free.
Allow arbitrary changes of \(H\) and of the sets.
Convergence of \((H_i,S_i)\) to \((H,S)\) means eventual agreement on each word equality in the original marking and on each test that an original word belongs to \(S_{ab}\).
It implies convergence of the new markings.

For a complex rectangular word matrix \(X\) use left convolution, regular probability trace summed over the diagonals and
\[
      J_t(X)=\tfrac12\mathrm t\log(X^*X+tI)\quad (t>0),\qquad
      \mathcal P(X)=\int_{(0,\infty)}\log u\,d\mu_{|X|}(u).
\]
Use rank of the closed range with the same summed trace.
Write \(N_x,N_y\) for the numbers of occurrences of the respective new letters and their inverses across the word terms, before collecting and without weighting by the scalar coefficients.

### More commutations

For fixed \(H\) and \(S_{ab}\subseteq S'_{ab}\) for all \(a,b\), abbreviate the evaluations by \(X_S,X_{S'}\).
Without any rank hypothesis,
\[
 \operatorname{rk}X_S\ge\operatorname{rk}X_{S'},\qquad
 J_t(X_S)\ge J_t(X_{S'})-\min(N_x,N_y)\log2 .                          \tag{1}
\]
At equal ranks (1) holds also for \(\mathcal P\) in place of \(J_t\), allowing \(-\infty\).

### Passing ranks through the construction

Assume now that every complex group-ring matrix on every torsion-free group has integer regular rank.
For every converging sequence of the indicated data the following are equivalent.

* Each fixed complex word matrix on the original labels has converging ranks, with the value at the limit equal to the limit of the values.
* The same holds for all the enlarged labels in \(\Gamma(H_i,S_i)\) with limit \(\Gamma(H,S)\).

Each convergence of ranks here is eventual equality for that matrix.
This also gives eventual equality of the ranks of any fixed expression using arithmetic, blocks, adjoints and relative inverses in the affiliated algebra when the equivalent conditions hold.

For fixed \(H,X\), there are finite sets \(D_{ab}\subseteq H\) such that the rank is determined by the sets \(D_{ab}\cap S_{ab}\).
Consequently for
\[
                     \widehat S_{ab}=S_{ab}\cup (H\setminus D_{ab})
\]
one has
\[
              \mathcal P(X_S)\ge
                    \mathcal P(X_{\widehat S})-\min(N_x,N_y)\log2 .      \tag{2}
\]
There are only finitely many possible \(\widehat S\).

### Torsion-free consequences

If the individual finiteness assertion of A0006 holds for every torsion-free group, then at fixed \(H\) each **integral** template has a uniform finite lower bound over **all** \(S\).
No global uniform determinant assumption is needed for this implication.
The same is true at each bound on size, coefficient sum and word length in the indicated marking.
The length restriction matters here when passing from templates to families.

Under just the single-coordinate condition of [C2731](Yin_C_A2731_v1.md#single-coordinate), the integral template conclusion also holds as \(H\) varies over any compact family of fixed marking length on which every complex word rank is continuous.
The sets \(S_{ab}\) remain arbitrary.
No conclusion about those open conditions is assumed in (1).

## Argument

### Two presentations

For \(h\in H\) use the conjugates \(x_{a,h}=h x_a h^{-1}\), \(y_{b,h}=h y_b h^{-1}\).
As in [C2736](Yin_C_A2736_v1.md#words-at-the-positions), the group is the graph product of infinite cyclic groups at the indexed letters, extended by \(H\) acting by left translation.
The only edges are between \(x_{a,g}\) and \(y_{b,gs}\) for \(s\in S_{ab}\).
Indeed translating each defining relation gives all these commutations, and the substitution by conjugates gives the inverse map.
The same interchange and inverse-pair reduction as in C2736 applies with the additional indices, since the argument uses only which pairs of distinct generators commute.
A fixed word tests only finitely many positions and adjacencies after moving \(H\) to the right.
This proves convergence of the markings.

We will use two other descriptions.
Set
\[
  J=H*F(y_1,\ldots,y_q),\qquad
  L_a=\langle y_{b,s}:1\le b\le q,\ s\in S_{ab}\rangle\le J,\qquad
  B_a=L_a\times\langle x_a\rangle .
\]
Then \(\Gamma(H,S)\) is the group of the star with center \(J\), edges \(L_a\) and outer vertices \(B_a\), joined by the subgroup inclusions.
This follows directly from the presentation, since imposing commutation with the displayed generators is equivalent to centralizing \(L_a\).
The letters \(y_{b,h}\) freely generate the kernel of \(J\to H\) by free product normal form.
In particular the displayed generating sets of \(L_a\) are bases.

Put
\[
           Q=H*F(x_1,\ldots,x_p),\qquad
           C_b=\langle x_{a,s^{-1}}:1\le a\le p,\ s\in S_{ab}\rangle
                  \le Q .
\]
The same presentation over \(Q\) adjoins \(y_b\) commuting with \(C_b\).
Consequently
\[
               \Gamma(H,S)=F(I)\rtimes Q,\qquad
                        I=\bigsqcup_{b=1}^{q} Q/C_b .                  \tag{3}
\]
Indeed send \(y_b\) to the letter at \(C_b\), and conversely send the basis letter at \(g C_b\) in its orbit to \(g y_b g^{-1}\).
These maps are well defined and inverse, with \(Q\) acting by left translation of cosets.
In particular the full group is torsion-free since \(Q\) is by free product normal form.
Each \(L_a\) is generated by a subset of the basis in (3), since \(C_b\) lies in the kernel of \(Q\to H\) and hence \(hC_b\) for distinct \(h\in H\) are distinct.

### Comparing logarithms

For \(S\subseteq S'\) coordinatewise, \(Q\) is unchanged and \(C_b\subseteq C'_b\).
Apply [C1905 (4)](Yin_C_A1905_v1.md#cyclic-letters) to the empty-edge graph on \(I\) with infinite cyclic groups at its vertices, acting group \(Q\), and extra coefficient algebra \(M_{F(I')}\), where \(I'=\bigsqcup_b Q/C'_b\).
Substitute the unitary at \(gC'_b\) for the generator at \(gC_b\) in the \(b\)-th orbit.
These substitutions are equivariant and there are no edge constraints.
The target crossed product is the regular algebra of (3) for \(S'\).
The occurrences of vertex generators in the given template are just the \(y\)-occurrences, so this gives both comparisons with cost \(N_y\log2\).
Use the other presentation over \(J\) in the same form, with \(x_a\) at the coset \(L_a\), to get cost \(N_x\log2\).
All groups here are countable, even with arbitrary subsets of \(H\).
At equal ranks subtract the common kernel term \(\tfrac12\nu(X)\log t\) before taking \(t\downarrow0\).
An upper bound on the positive part for \(0<t\le1\) and monotone convergence give the same comparison with the omitted-zero convention.

### Factorization at the limiting marking

For this and the following rank arguments assume the indicated integer ranks on torsion-free groups.
Use \(D_M,R_M\) for the actual division and star-regular closures of \(\mathbb C M\) in the affiliated algebra \(U_M\) of each group \(M\).
These closures coincide and are division rings here.
Indeed the graph presentation of a regular projection in [C2735](Yin_C_A2735_v1.md#regular-closure-and-affiliation) uses only finite systems over the group ring and works for any group.
Its trace is a difference of two integral nullities as in [C2737](Yin_C_A2737_v1.md#recovering-the-join).
Consequently a nonzero scalar of \(R_M\) has support trace one and is a unit there by relative inversion.
Conversely when starting with the group ring, operations on matrices over its division closure can be performed in this division ring.
To see equality directly, a matrix over the division closure can be reduced by invertible operations over that closure to an identity and zeros, since every nonzero scalar in it is an affiliated unit.
The column and row spaces then have bases over the division closure.
If \(X=L R\) is the corresponding factorization with \(L\) of full column rank and \(R\) of full row rank, the relative inverse is
\[
                    R^*(R R^*)^{-1}(L^*L)^{-1}L^* .
\]
Indeed the two Gram matrices are affiliated units and the products in the two orders give the orthogonal supports by the relative inverse identities.
The division closure is adjoint closed and contains these matrix inverses by elimination.
The zero matrix has zero relative inverse, proving the equality of closures in all cases.

Use the star above at the limit, with the division closures of the vertex and edge groups.
We check hypothesis (H) of [C398](Yin_C_A0398_v1.md#coefficients-and-edge-supports).
The actual regular closure generated by the vertex rings is \(R_{\Gamma(H,S)}\), since it contains the group ring and the vertex closures are already inside this regular closure by subgroup inclusion.
For any finite projection \(P\) over it and any edge \(L_a\), use (3) and [C2737 (2)](Yin_C_A2737_v1.md#a-finite-join) with \(F=F(I)\).
For a projection of size \(k\) the required amalgam of \(k+1\) copies over \(F\) is torsion-free, since it is the semidirect product by the free product of the copies of \(Q\).
Thus the join hypothesis holds.
We obtain
\[
                       s(E_{L_a}P)\in M_k(D_{L_a})
\]
for the trace preserving subgroup expectation and support, exactly (H).
By [C398, part 4](Yin_C_A0398_v1.md#conclusions), the rank of the word matrix equals inner rank over the algebraic ring formed from \(D_J,D_{B_a}\) by identifying their copies of \(D_{L_a}\).
In particular, at rank \(r\) there is a factorization through size \(r\) over this ring, with size zero denoting a zero matrix.

### Transferring the factorization

Here are details on the use of changing division rings.
Use the quotient of the direct product of the \(D_{\Gamma(H_i,S_i)}\) by the ideal of eventually zero sequences.
Equalities between a finite list of matrices in this ring are equalities at every sufficiently late index.
There is no passage to equality in operator norm or in a weaker metric.

If ranks of all fixed complex word matrices converge on given markings, they are eventually equal to the limiting ranks by integrality.
The same is true of ranks of fixed regular expressions by [C1191 (7)](Yin_C_A1191_v1.md#argument).
Indeed the graph system has a polynomial matrix for its full equations, and adjoining rows forcing the output to be zero reduces the kernel dimension by exactly the rank of the expression.
Hence evaluation on the markings induces a homomorphism from the limiting division ring to the quotient of the product above, whenever the marked groups along the sequence embed in the current groups with the indicated labels.
Use the same regular expression at each stage.
If two expressions are equal at the limit, the difference has rank zero eventually and thus is zero eventually.
This gives well-definedness and the ring identities.

In the other direction, a factorization at the limit through size \(r\) over any ring mapping to the quotient in a way that respects the tested labels implies rank at most \(r\) eventually.
For the opposite bound use weak convergence of Gram measures from the word tests.
The kernel dimension at the limit is at least the upper limit of the earlier kernel dimensions, by continuous approximation of the atom from above.
Thus the lower limit of ranks is at least \(r\), and integer ranks give eventual equality.

Apply these observations first to \(J=H*F(y_1,\ldots,y_q)\).
Its marked versions converge by reduced words.
The assumed convergence of all old ranks gives the map on \(D_H\), and the free factor on the \(y_b\) is fixed.
Part 4 of C398 applies to this free product with trivial edge group, since support after expectation to the edge is a complex matrix.
The two maps agree on \(\mathbb C\).
Thus factorizations over their algebraic free product transfer, giving convergence of all word ranks on the \(J_i\).
This gives a homomorphism on \(D_J\) as well.

For \(D_{B_a}\), every finite set of ingredients in regular expressions uses only finitely many of the basis letters \(y_{b,s}\), besides \(x_a\).
Represent each needed \(s\) by a word in the original marking.
The corresponding positions are eventually still in \(S_{i,ab}\), with all distinct labels still distinct.
These free letters together with \(x_a\) therefore generate a copy of the same direct product of a free group with an infinite cyclic group at each sufficiently late index.
Evaluation of the expressions on those subgroups preserves the affiliated operations and ranks by right cosets.
Two descriptions of an element agree by taking the union of their lists and using eventual agreement of any word representatives of the same position.
This defines the map from \(D_{B_a}\) into the quotient.
On \(D_{L_a}\) it agrees with the map from \(D_J\) because both send each finite expression in the same basis letters to its evaluations.
Thus the maps define a homomorphism on the entire algebraic ring of the star.
The factorization at the limiting marking now gives the asserted rank convergence for \(\Gamma(H_i,S_i)\).
The converse follows by restricting to \(H_i\), and the same graph systems give the assertion for regular expressions.

### Uniformity at a fixed template

For fixed \(H\), the sets vary in the compact metrizable space \(\{0,1\}^{H\times\{1,\ldots,p\}\times\{1,\ldots,q\}}\).
The rank of a fixed template is continuous by what was just proved and integer-valued.
A finite cover by cylinder sets of constant rank therefore supplies the finite lists \(D_{ab}\).
Filling in all relations outside them and applying (1) at equal ranks gives (2).

If individual determinant class holds throughout the torsion-free class, then complex strong Atiyah holds there by [C1114](Yin_C_A1114_v1.md#statement).
For an integral template each of the finitely many right sides of (2) is finite by individual finiteness, with zero padding for rectangular inputs.
This proves the common bound.
At bounded word length, dimensions and coefficient sum there are only finitely many templates.

Finally assume the single-coordinate condition and let the old groups vary in the indicated compact family.
A contrary sequence of losses tending to infinity for a fixed integral template has a subsequence with convergent old markings.
By further diagonal selection fix a limiting membership answer for every word and each of the finitely many sets.
These specify subsets of the limiting group, since equal words at the limit eventually agree.
By [C2731](Yin_C_A2731_v1.md#three-consequences-which-also-suffice) we have the needed integer ranks, and by the assumed continuity on the family the original ranks converge.
Thus the enlarged template has constant rank eventually at its limiting value.
[C2733](Yin_C_A2733_v1.md#marked-groups-and-low-mass) now bounds its losses on this sequence, a contradiction.

## Current assessment

[Selected decision](#decision-reviewed-changing-commutations)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T12:14 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two families of lamps with arbitrary commutations between types, marked rank equivalence under integer ranks and signed comparisons. |
| argument | [Argument](#argument) | Two splittings, free subgroup support descent, transfer through the vertex rings and finite determining lists. |
| dependency | [C2736](Yin_C_A2736_v1.md#decision-reviewed-finite-commutations) | Word reduction with two types, now with additional indices. |
| dependency | [C1905](Yin_C_A1905_v1.md#decision-reviewed-orbit-logarithms) | Logarithmic comparison (4) and the equal-rank specialization for infinite cyclic letters on coset sets. |
| dependency | [C2735](Yin_C_A2735_v1.md#decision-reviewed-permuted-basis) | Finite system presentation of regular projections. |
| dependency | [C2737](Yin_C_A2737_v1.md#decision-reviewed-free-supports) | Finite joins and the supports over subgroups of the normal free group. |
| dependency | [C398](Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Inner rank and the ring of the star under its support hypothesis. |
| dependency | [C1191](Yin_C_A1191_v1.md#decision-reviewed-valuation-at-rank-loss) | Ranks of regular expressions by the fixed polynomial systems of (7). |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Integer ranks forced by individual finiteness on all torsion-free groups. |
| dependency | [C2731](Yin_C_A2731_v1.md#decision-reviewed-single-coordinate) | Integer ranks from the single-coordinate bound. |
| dependency | [C2733](Yin_C_A2733_v1.md#decision-reviewed-local-low-mass) | Local uniformity at constant rank. |

### Decision reviewed-changing-commutations

| Field | Value |
| --- | --- |
| date | 2026-12-31T12:18 |
| status | proved |
| reason | The independent review verifies the unconditional regularized logarithm comparison and the equal-rank passage to omitted zero. Under the stated integer ranks the free subgroup support gives the edge condition and the limiting factorization transfers. The finite comparison and both conditional uniform conclusions follow. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two families of lamps with arbitrary commutations between types, marked rank equivalence under integer ranks and signed comparisons. |
| argument | [Argument](#argument) | Two splittings, free subgroup support descent, transfer through the vertex rings and finite determining lists. |
| dependency | [C2736](Yin_C_A2736_v1.md#decision-reviewed-finite-commutations) | Word reduction with two types, now with additional indices. |
| dependency | [C1905](Yin_C_A1905_v1.md#decision-reviewed-orbit-logarithms) | Logarithmic comparison (4) and the equal-rank specialization for infinite cyclic letters on coset sets. |
| dependency | [C2735](Yin_C_A2735_v1.md#decision-reviewed-permuted-basis) | Finite system presentation of regular projections. |
| dependency | [C2737](Yin_C_A2737_v1.md#decision-reviewed-free-supports) | Finite joins and the supports over subgroups of the normal free group. |
| dependency | [C398](Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Inner rank and the ring of the star under its support hypothesis. |
| dependency | [C1191](Yin_C_A1191_v1.md#decision-reviewed-valuation-at-rank-loss) | Ranks of regular expressions by the fixed polynomial systems of (7). |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Integer ranks forced by individual finiteness on all torsion-free groups. |
| dependency | [C2731](Yin_C_A2731_v1.md#decision-reviewed-single-coordinate) | Integer ranks from the single-coordinate bound. |
| dependency | [C2733](Yin_C_A2733_v1.md#decision-reviewed-local-low-mass) | Local uniformity at constant rank. |
| review | [R2723](../audits/reviews/Yin_R_A2723_v1.md#finding) | Full independent review including all required auxiliary groups and varying inclusions of the edge division rings. |
