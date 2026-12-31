---
author: Yin
---

# Cutting an unbounded free group fraction on finitely many subgroup cosets

For A0006 v2 on S49, [C2745](Yin_C_A2745_v1.md#sums-over-several-free-subgroups) transfers square summable coefficients among free subgroups.
We now permit arbitrary affiliated rational elements over the free subgroups.
The other summands in a coset cover may even be arbitrary affiliated operators.
The proof uses the coset lamps of [C1928](Yin_C_A1928_v1.md#statement) with integer lamp groups and a separate ordered series representation.

## Statement

### Intersection with a sum

For a discrete group \(G\) write \(U_G\) for the affiliated algebra of the group von Neumann algebra in left convolution with its regular probability trace, and \(D_G\) for the division closure of \(\mathbb C G\) there.
For a left coset \(C=aK\) put \(D[C]=aD_K\), and set \(D[\varnothing]=0\).
All sums of spaces below are algebraic.
The actual embeddings on subgroups preserve rational operations by right coset decomposition.
In particular \(D[C]\) is independent of the representative.

Let \(G\) be arbitrary, let \(F\le G\) be locally free, meaning that all its finitely generated subgroups are free, and take any finite list of subgroups \(H_j\le G\) and elements \(g_j\in G\).
Then
\[
             \boxed{\quad D_F\cap\sum_j g_j U_{H_j}
                           =\sum_j D[F\cap g_jH_j].\quad}              \tag{1}
\]
A nonempty intersection on the right is a left coset of \(F\cap H_j\).
Neither integrality of ranks on \(G\) nor square summability of any summand is assumed.

More precisely, for a given \(x\in D_F\) choose a finitely generated \(F_0\le F\) with \(x\in D_{F_0}\) and any two-sided order of \(F_0\).
In the ordered series realization below, membership of \(x\) on the left of (1) is equivalent to containment of its **formal** support in \(\bigcup_j g_j H_j\).
For this test one order suffices.

### Relations and the smallest supporting subgroup

For left cosets \(C_i=a_i F_i\) with locally free \(F_i\), the kernel of summation
\[
                    \bigoplus_i D[C_i]\longrightarrow U_G          \tag{2}
\]
on a finite list is generated additively by placing \(z,-z\) in two positions \(i,j\) with \(z\in D[C_i\cap C_j]\).
One summand may be replaced by \(a_i U_{F_i}\) for an arbitrary subgroup \(F_i\), with the same rule for all the generators.

Consequently any \(y=\sum_i a_i x_i\) with \(x_i\in D_{F_i}\) and all \(F_i\) locally free satisfies
\[
                 y\in U_H\quad\Longrightarrow\quad y\in D_H
                              \qquad(H\le G).                        \tag{3}
\]
Its smallest supporting subgroup is finitely generated.

## Argument

### A lamp at each coset

It is enough to prove the inclusion to the right in (1), since every term there belongs to both spaces by subgroup inclusion.
Take \(x\) on the left and restrict its finite rational expression to \(F_0\).
If \(F_0\) is trivial the series argument below applies with the singleton group and no letters.
Use disjoint copies of \(G/H_j\) with the left action of \(G\), and put
\[
         \mathcal I=\bigsqcup_j G/H_j,\qquad
         A=\mathbb Z^{(\mathcal I)},\qquad W=A\rtimes G,\quad W_0=A\rtimes F_0.
\]
Write the basis of \(A\) multiplicatively and use \(s_j,t_j\) for the basis elements at \(H_j,g_jH_j\) in the \(j\)-th orbit.
On \(U_W\) the maps \(T_j(y)=t_j y s_j^{-1}\) commute.
Every \(h\in H_j\) commutes with \(s_j\), hence so does \(U_{H_j}\), by the induced action on affiliated operators.
Also \(g_j s_j g_j^{-1}=t_j\).
Thus \(I-T_j\) kills \(g_j U_{H_j}\), just as for the involutive lamps of C1928.
We get
\[
                           \prod_j(I-T_j)x=0 .                       \tag{4}
\]
All terms of its expansion are over \(D_{W_0}\) by the choice of \(F_0\).
The inclusion \(U_{W_0}\to U_W\) is injective, so (4) holds in that smaller ring.

### The series representation with lamp coefficients

The free group \(F_0\) is locally indicable, since subgroups act freely without inversion on its Cayley tree and hence are free by the [tree argument](Yin_C_A0377_v4.md#the-specified-finite-index-kernel-is-free-of-finite-rank).
Every nontrivial free group maps onto \(\mathbb Z\).
A two-sided order exists by the [Magnus argument](Yin_C_A0568_v1.md#scope-of-the-action-hypothesis).
For a finite free basis send each generator to \(1+X_i\) in noncommuting series with distinct indeterminates.
The word of single letters of the successive syllable types in a nonempty reduced product of powers has coefficient the product of the exponents.
All syllables are needed to obtain that many runs.
This gives injectivity, and the first differing coefficient in degree and then lexicographic order gives an order invariant under multiplication on either side, since the constant terms are one.

The division closure for \(A\) is the field \(K=\operatorname{Frac}(\mathbb C A)\).
Indeed any nonzero Laurent polynomial on finitely many of the basis variables has zero set of Haar measure zero by induction on the variables and the one-variable root bound.
Hence these polynomials are affiliated units by Fourier transform, and fractions form a division field closed under adjoints and matrix relative inverses by elimination and the Gram inverse formula.
The latter formula follows by factoring a matrix as \(B C\) of full column and full row rank, respectively, and taking \(C^*(CC^*)^{-1}(B^*B)^{-1}B^*\), with zero inverse for the zero matrix.
In particular the regular closure is \(K\) and its ranks are integral by elimination.
By [C1436 (1) and (3)](Yin_C_A1436_v1.md#statement), using the single block with identity projection, \(D_{W_0}\) is the Hughes-free division ring generated by the crossed product \(K*F_0\) for the action on the lamp variables.

We use the Malcev–Neumann construction for this action.
For the twisted multiplication and the ordered series field see [Kielak, Definition 2.3 and Theorem 2.6, arXiv v3, pp. 6–7](../literature/pdf/Kie20--arxiv-v3.pdf#page=6).
The structure functions there are the permutation action on \(K\) and the trivial cocycle here.
I checked the statement and convention for attribution and give the construction directly.
Use all series \(\sum_{p\in F_0} c_p p\) with \(c_p\in K\) and well-ordered support for the chosen two-sided order.
Use the product
\[
                    (c p)(d q)=c\, (p\cdot d)\,p q .
\]
Two well-ordered sets have well-ordered product with only finitely many factorizations at each element.
For otherwise one obtains a sequence of pairs with strictly decreasing products or with a fixed product and distinct pairs.
Passing to a subsequence nondecreasing first in one coordinate and then in the other contradicts the two-sided order.
The subsequences exist by successively taking a least element on the remaining tail.
Thus multiplication is defined and associative by the finite sums at each coordinate and the action law.
The product of two nonzero series has as its least term the product of their least terms.

For nonzero \(a\) solve \(a b=1\) by starting at \(b=0\) and cancelling the least term of \(1-a b\) at each step.
The correction is a single term obtained by multiplying that least term on the left by the inverse of the least term of \(a\).
Correction labels strictly increase.
At a limit stage take the series of all corrections so far, which has well-ordered support.
Each earlier cancelled position and every lower position stay settled, since each later product with \(a\) starts strictly above that position and coefficients are finite sums.
So the same strict increase persists if a further correction is needed.
There cannot be distinct correction labels through all countable ordinals in the countable \(F_0\).
The resulting right inverse is two-sided by the absence of zero divisors.
This proves the required skew version of the ordered series construction, including for any subgroup of \(F_0\) by restriction.

The division subring generated there by \(K*F_0\) is Hughes-free.
For \(N\lhd L\le F_0\) with \(L/N\) infinite cyclic and \(L\) finitely generated, the subring generated as a division ring by \(K*N\) uses only labels of \(N\).
Distinct powers of a group lift of a quotient generator are left linearly independent over this ring by disjoint supports.
This is the [Hughes-free criterion](../audits/literature/JZLA20/Yin_U001.md#hughes-free).
By [Hughes uniqueness for locally indicable groups](../audits/literature/JZLA20/Yin_U001.md#key-induction), the generated ring is isomorphic over \(K*F_0\) to \(D_{W_0}\).
This identifies just the rational elements being used.
In particular the image of \(D_{F_0}\) is the division subring generated by \(\mathbb C F_0\), and its series have scalar coefficients, since the same construction with \(\mathbb C\) gives a division subring.

Write the image of \(x\) as \(\sum_p x_p p\).
Taking its coefficients in (4) gives
\[
                        x_p\prod_j\big(1-t_j(p\cdot s_j)^{-1}\big)=0 .
\]
As \(K\) is a field and the lamp variables are independent, every \(p\) with \(x_p\ne0\) must send \(H_j\) to \(g_jH_j\) for at least one \(j\).
This is precisely the required formal support condition, also giving zero for an empty list.

### The reduced words of a fraction

Conversely suppose we have the formal support condition for \(x\in D_{F_0}\).
Write its scalar series on reduced words in the finite signed basis, with coefficient zero on nonreduced words.
This is a recognizable series.
Here is the finite rank argument in the formal setting, related to [Lauve and Reutenauer, Theorem 3.1](../literature/pdf/LR13--arxiv-v1.pdf#page=6) on the Connes operator and the last-letter projections in [C2743](Yin_C_A2743_v1.md#from-the-graph-to-the-reduced-coefficients).

On the vector space of well-ordered scalar series let \(Q_s\) retain words ending in \(s^{-1}\) for a signed letter \(s\).
It is a linear projection since subsets retain well ordering.
Its commutator with left multiplication by a fixed group element has finite ordinary rank.
Indeed only words cancelled completely into the left multiplier can change the last-letter test, and these are among finitely many words including the empty word.
This reasoning applies on the entire series space since translation is a permutation of labels.
Finite rank of the commutator persists under addition, multiplication and inversion of nonzero elements by the product rule and
\[
                        [Q_s,L^{-1}]=-L^{-1}[Q_s,L]L^{-1}.
\]
It therefore holds for left multiplication \(L_x\) by our series.
For reduced \(q\) beginning with \(s\), use the column \(q^{-1}\) of \((I-Q_s)L_x Q_s\).
At a reduced row \(p\) not ending in \(s^{-1}\) its entry is \(x_{pq}\).
These are the whole possibly nonzero blocks of the word Hankel matrix, besides the empty column.
Finite rank and the row residual construction of C2743 give recognizability.

### Cutting and recovering the rational pieces

Use [C2742](Yin_C_A2742_v1.md#short-representatives-and-transfer) inside \(F_0\) with the nonempty intersections
\[
                     F_0\cap g_j H_j=h_j(F_0\cap H_j).
\]
If there are none the series is zero.
For each assigned part the encoded series has labels in a finitely generated subgroup \(K_j\le F_0\cap H_j\), obtained by translating the old labels on the left by \(h_j^{-1}\).
The label map on its nonzero words is injective, since this was true on reduced words and the encoding retains the original words.
Its label support is well ordered, since it is a left translate of a subset of the original support.

Let \(f(w)=u M_w v\) be one such nonzero encoded series, with label map \(\rho\).
Use the minimal representation formula in [C2138 (4)](Yin_C_A2138_v1.md#recovering-all-entries-of-the-linear-system), which is algebraic and does not require the norm estimates there.
Thus the entries of \(M_w\) are fixed finite linear combinations of \(f(b_i w c_l)\) for fixed words \(b_i,c_l\).
For each pair \(i,l\), the label set of contributing \(w\) is contained in the left and right translate of the label support of \(f\) by \(\rho(b_i)^{-1}\) and \(\rho(c_l)^{-1}\).
It is therefore well ordered.
There is at most one such \(w\) with any prescribed label for each pair, by the injectivity on nonzero words and cancellation of fixed words in the free monoid.
A finite union of these sets is well ordered.
Consequently
\[
                            V=\sum_w M_w \rho(w)
\]
is defined over the series division ring of \(K_j\), with finite sums at each label.
Separating the empty word and grouping by first and last letters, respectively, gives both inverse identities for \(V\) and \(I-\sum_a M_a\rho(a)\), where \(a\) ranges over the encoded alphabet.
Thus the entries of \(V\) are rational over \(\mathbb C K_j\) by elimination over the division subring it generates.
The piece before undoing translation is \(u V v\), so it comes from \(D_{K_j}\) by the isomorphism already proved.
Adding the left translates by \(h_j\) recovers \(x\) in the ordered series field, hence in the actual division ring.
This proves (1) and the equivalence with the support test.

### Elimination of the relations

In a relation in (2) keep any exceptional summand until last.
Divide by the representative of the first ordinary coset on the left.
Apply (1) to its coefficient with the other cosets translated by that same inverse.
Translating back, the first summand is a sum of elements in the indicated pairwise intersection spaces.
Subtract the corresponding two-position relations to remove this summand entirely.
The remaining entries still belong to their original spaces.
Repeating leaves at most one summand, necessarily zero.
Each indicated generator is a relation, proving the kernel description.

For (3) append the term \(-y\) on the coset \(H\) and apply this description with the appended summand exceptional.
Its coordinate is a sum of elements over the intersection cosets in \(H\), so belongs to \(D_H\).
Finally take \(H\) to be the smallest supporting subgroup, which exists by the bounded graph entries as in [C2740](Yin_C_A2740_v1.md#the-rings-and-the-smallest-subgroup), independently of rank assumptions for this observation.
A rational expression for \(y\) in \(D_H\) uses only finitely many labels of \(H\).
Their subgroup already supports \(y\) and thus equals \(H\).

## Current assessment

[Selected decision](#decision-reviewed-free-coset-sums)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T13:15 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Actual division closure intersection with a sum of arbitrary cosets, the series test, the additive relations and descent. |
| argument | [Argument](#argument) | Commuting lamps and ordered series with a crossed action, formal finite rank, subgroup recoding and recovery by finite inverses. |
| support | [C1928](Yin_C_A1928_v1.md#decision-reviewed-finite-common-support) | Coset detection by mixed two-sided translations, used with independent infinite cyclic lamps. |
| dependency | [C377 v4](Yin_C_A0377_v4.md#decision-reviewed-compatible-finite-graphs) | Free action on the basis tree. |
| dependency | [C568](Yin_C_A0568_v1.md#decision-reviewed-abelian-kernel) | Magnus construction of a two-sided order, repeated for any finite basis. |
| dependency | [C1436](Yin_C_A1436_v1.md#decision-reviewed-finite-denominator) | The crossed product and Hughes-free realization for an abelian kernel and locally indicable quotient. |
| dependency | [Hughes freeness](../audits/literature/JZLA20/Yin_U001.md#hughes-free) | The cyclic independence criterion for a crossed product over a division ring. |
| dependency | [Hughes uniqueness](../audits/literature/JZLA20/Yin_U001.md#key-induction) | Theorem 5.2 of JZLA20 over a locally indicable group. |
| support | [LR13](../literature/pdf/LR13--arxiv-v1.pdf#page=6) | Comparison with the formal Connes operator, Theorem 3.1. |
| dependency | [C2743](Yin_C_A2743_v1.md#decision-reviewed-first-visit) | The rectangular rank calculation and the row residual realization. |
| dependency | [C2742](Yin_C_A2742_v1.md#decision-reviewed-coset-lists) | Disjoint regular recoding and the subgroup transition labels. |
| dependency | [C2138](Yin_C_A2138_v1.md#decision-reviewed-projection-series) | Minimal representation formula by two-sided shifts. |
| dependency | [C2740](Yin_C_A2740_v1.md#decision-reviewed-nested-doubles) | The bounded entries of the graph recover the smallest supporting subgroup. |

### Decision reviewed-free-coset-sums

| Field | Value |
| --- | --- |
| date | 2026-12-31T13:22 |
| status | proved |
| reason | The independent review verifies the skew series proof and identification over the crossed product, the formal support test and recovery of actual fractions on intersections. For the requested attribution I checked the matching multiplication and statement of the Malcev–Neumann construction in Kie20, arXiv v3, pp. 6–7. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Actual division closure intersection with a sum of arbitrary cosets, the series test, the additive relations and descent. |
| argument | [Argument](#argument) | Commuting lamps and ordered series with a crossed action, formal finite rank, subgroup recoding and recovery by finite inverses. |
| support | [C1928](Yin_C_A1928_v1.md#decision-reviewed-finite-common-support) | Coset detection by mixed two-sided translations, used with independent infinite cyclic lamps. |
| dependency | [C377 v4](Yin_C_A0377_v4.md#decision-reviewed-compatible-finite-graphs) | Free action on the basis tree. |
| dependency | [C568](Yin_C_A0568_v1.md#decision-reviewed-abelian-kernel) | Magnus construction of a two-sided order, repeated for any finite basis. |
| dependency | [C1436](Yin_C_A1436_v1.md#decision-reviewed-finite-denominator) | The crossed product and Hughes-free realization for an abelian kernel and locally indicable quotient. |
| dependency | [Hughes freeness](../audits/literature/JZLA20/Yin_U001.md#hughes-free) | The cyclic independence criterion for a crossed product over a division ring. |
| dependency | [Hughes uniqueness](../audits/literature/JZLA20/Yin_U001.md#key-induction) | Theorem 5.2 of JZLA20 over a locally indicable group. |
| support | [LR13](../literature/pdf/LR13--arxiv-v1.pdf#page=6) | Comparison with the formal Connes operator, Theorem 3.1. |
| dependency | [C2743](Yin_C_A2743_v1.md#decision-reviewed-first-visit) | The rectangular rank calculation and the row residual realization. |
| dependency | [C2742](Yin_C_A2742_v1.md#decision-reviewed-coset-lists) | Disjoint regular recoding and the subgroup transition labels. |
| dependency | [C2138](Yin_C_A2138_v1.md#decision-reviewed-projection-series) | Minimal representation formula by two-sided shifts. |
| dependency | [C2740](Yin_C_A2740_v1.md#decision-reviewed-nested-doubles) | The bounded entries of the graph recover the smallest supporting subgroup. |
| support | [Kie20](../literature/pdf/Kie20--arxiv-v3.pdf#page=7) | Malcev–Neumann series field in the twisted case, Definition 2.3 and Theorem 2.6, arXiv v3. |
| review | [R2731](../audits/reviews/Yin_R_A2731_v1.md#finding) | Full independent review of the equivalence, decomposition, relations and descent. |
