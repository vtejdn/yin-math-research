---
author: Yin
---

# Strong Atiyah for finite permutation actions on products of free groups

## Statement

Let \(P\) be a torsion-free discrete group satisfying complex strong Atiyah, and let \(S\) be a finite \(P\)-set.
For a group \(H\) write
\[
        W(H)=H^S\rtimes P,\qquad
        (a\cdot f)(s)=f(a^{-1}s)\quad (a\in P,\ s\in S).
\]
Write \(\mathrm{UT}_m(\mathbb Z)\) for the group of upper triangular integer matrices with all diagonal entries one.
The following groups are torsion-free and satisfy complex strong Atiyah.

1. \(W(\mathrm{UT}_m(\mathbb Z))\) for every \(m\ge1\).
2. \(W(H)\) for \(P\) sofic and \(H\) a group for which every finite subset embeds under a homomorphism to some \(\mathrm{UT}_m(\mathbb Z)\).
   In particular \(H\) may be a free group.

For the second assertion \(W(H)\) is also sofic.
The strong Atiyah conclusion means that every finite complex group-ring matrix has integer kernel dimension in the left regular representation, with the unnormalized matrix trace.
The action on \(S\) can be intransitive.
The extension over its finite image need not split.
All the division closures below are taken in the actual affiliated algebras with canonical trace.

## Argument

### Polynomial coefficients with a finite action

Write \(K\) for the kernel of the action of \(P\) on \(S\) and \(Q=P/K\), of order \(d\).
Set \(D=D(K)\), where \(D(J)\) is the division closure of \(\mathbb CJ\) in \(U(J)=L^0(\mathcal N(J))\).
Both \(D\) and \(D(P)\) are division rings by [the torsion-free division-ring criterion](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) and subgroup induction.
Choose representatives \(u_q\in P\), with \(u_1=1\).
By [LL18, Lemmas 2.7–2.9](../audits/literature/LL18/Yin_U001.md#normal-crossed-product),
\[
             D(P)=\bigoplus_{q\in Q}D u_q,\qquad
             u_q u_r=c(q,r)u_{qr},\quad c(q,r)\in K .
 \tag{1}
\]
The rule \(u_q a=\sigma_q(a)u_q\) uses conjugation by \(u_q\) on \(D\).

Let \(Q\) act by permutations of \(m_0\) indeterminates, commuting with each other and with \(D\).
Extend \(\sigma_q\) to \(R=D[x_1,\ldots,x_{m_0}]\) by this action.
Then
\[
                         B=\bigoplus_{q\in Q} R u_q
 \tag{2}
\]
with exactly the multiplication rules of (1) is a domain.
The rules are associative since \(\sigma_q\sigma_r\) differs from \(\sigma_{qr}\) by conjugation by \(c(q,r)\) on \(D\), and this conjugation fixes the variables.
The cocycle identity is unchanged from (1).
The polynomial ring \(R\) itself is a domain by the leading monomial rule.

To prove the assertion, filter by total degree, taking the degree on a sum to be the maximum among its nonzero components.
For a left ideal \(I\) of \(B\), put \(b(n)=\dim_D(I\cap B_{\le n})\), using left vector spaces.
The subspace in parentheses is a left vector space over the division ring (1), since its elements of degree zero multiply without increasing degree.
Consequently
\[
                               d\mid b(n)
 \tag{3}
\]
for every \(n\).

Order the terms \(x^\alpha u_q\) first by total degree, then lexicographically on the exponent vector and finally by a fixed order on \(Q\).
In component \(q\) the exponent set of leading terms of elements of \(I\) is upward closed in \(\mathbb N_0^{m_0}\), by left multiplication by monomials.
Each such set is a finite union of translates of \(\mathbb N_0^{m_0}\).
Indeed any infinite sequence of nonnegative integers has an infinite nondecreasing subsequence, by either infinite repetition or successive increase.
Extracting in each of the finitely many coordinates successively gives a comparable pair, so the set of distinct minimal elements is finite.
Every element dominates a minimal one by finite descent.
This is Dickson's lemma, with the componentwise convention of [Nagel–Römer, arXiv v2, Remark 3.1(i), p. 3](../literature/pdf/NR17--arxiv-v2.pdf#page=3), checked for attribution.

Over \(D\), the dimension \(b(n)\) is precisely the number of these leading terms of degree at most \(n\).
Select one vector for each such term and normalize its leading coefficient on the left.
Distinct leading terms give independence, and successively cancelling the largest term proves spanning.
A translate by \(\alpha\) contributes \(\binom{n-|\alpha|+m_0}{m_0}\) terms for \(n\ge|\alpha|\).
A nonempty finite intersection of translates is a translate by the coordinatewise maximum.
Hence by inclusion-exclusion \(b(n)\) is eventually polynomial in \(n\), of degree at most \(m_0\).
Each nonempty component contributes \(1/m_0!\) to the coefficient of \(n^{m_0}\), since the alternating sum over nonempty subsets of its finite list of translates is one.
If \(k\) components are nonempty, the \(m_0\)-th forward difference of \(b(n)\) is eventually \(k\).
By (3), \(d\mid k\).
For \(I\ne0\) this forces \(k=d\).

If \(XY=0\) with both factors nonzero, use \(I=BX\).
Then \(I\cap R=0\), since \(IY=0\) while a nonzero element of \(R\) cannot kill a nonzero coefficient of \(Y\) on the left.
It follows that
\[
 b(n)\le(d-1)\binom{n+m_0}{m_0},
\]
contradicting \(k=d\).
This also handles \(m_0=0\), when (2) is already (1).

### Moment coefficients for the unitriangular group

Put \(L=\mathrm{UT}_m(\mathbb Z)^S\).
The coordinates \(g_i\) of \(g\in L\) are the strict upper entries in the indicated copies.
Give the entry in position \((a,b)\) weight \(b-a\).
Their number is \(m_0=|S|m(m-1)/2\).
For each multi-index \(\alpha\), write \(w(\alpha)\) for its weighted degree and \(|\alpha|\) for its ordinary degree.
Consider
\[
                        A=\bigoplus_{q\in Q} D[L]u_q ,
 \tag{4}
\]
with \(L\) commuting with \(D\), and \(u_q\) acting on \(L\) by the prescribed permutation.
This ring embeds in \(U(W(\mathrm{UT}_m(\mathbb Z)))\) by [normal subgroup crossed-product independence](../audits/literature/LL18/Yin_U001.md#normal-crossed-product) for \(K\triangleleft W(\mathrm{UT}_m(\mathbb Z))\).
Indeed \(K\) acts trivially on \(L\), and representatives for the quotient can be chosen as \(g u_q\), \(g\in L\).

For \(X=\sum_{g,q}a_{g,q}\,g u_q\ne0\) in (4), define
\[
             M_{\alpha,q}(X)=\sum_g a_{g,q}\,\frac{g^\alpha}{\alpha!}.
\]
Here \(g^\alpha\) denotes the product of the integer coordinates raised to the indicated powers, and \(\alpha!\) is the product of factorials.
Some moment is nonzero, since polynomials over \(\mathbb Q\) interpolate each point indicator on the finite set of distinct coordinate vectors.
For example, for each other point choose one separating coordinate, normalize a linear factor there to be zero at that point and one at the chosen point, and multiply the factors.

Take the smallest weight \(w_X\) of any nonzero moment and then the largest ordinary degree \(h_X\) at that weight.
All weights of coordinates are positive.
The polynomial
\[
     F_X=\sum_{\substack{q,\alpha\\w(\alpha)=w_X,\ |\alpha|=h_X}}
                       M_{\alpha,q}(X)x^\alpha u_q
                       \quad\text{in } B
\]
is nonzero, where the variables correspond to coordinates and the action sends \(x_i\) to \(x_{qi}\).
For nonzero \(X,Y\), the portion of the moment expansion of \(XY\) at weight \(w_X+w_Y\) and degree \(h_X+h_Y\) is
\[
                                  F_X F_Y .
 \tag{5}
\]
To verify this without assuming \(XY\ne0\), expand moments of the product bilinearly.
A pair of terms at \(g u_q\) and \(h u_r\) has group coordinate \(g(q\cdot h)\) and coefficient \(a_{g,q}\sigma_q(a_{h,r}')c(q,r)\), with \(a_{h,r}'\) from \(Y\).
For \(k=q\cdot h\), in each copy we have
\[
              (gk)_{ab}=g_{ab}+k_{ab}+
                       \sum_{a<j<b}g_{aj}k_{jb}.
\]
Every term has the same weight \(b-a\).
In a product of coordinates, choosing a quadratic term raises the combined ordinary degree in \(g,h\) above the original degree.
Each resulting monomial, after summing in \(g,h\), factors into the respective moments in the displayed coefficient order, times a rational scalar.
At total weight \(w_X+w_Y\) only the two minimal weights can contribute.
At those weights the combined degree cannot exceed \(h_X+h_Y\).
Thus for (5) all quadratic choices vanish.
The remaining linear choices expand \((g+k)^\alpha/\alpha!\) into \(g^\mu k^\nu/(\mu!\nu!)\) for \(\mu+\nu=\alpha\).
Here \(k_i=h_{q^{-1}i}\), which gives precisely the permutation in \(\sigma_q\), and the factor \(c(q,r)\) stays on the right.
This proves (5).
By (2) its right side is nonzero, so (4) is a domain.

### From the domain to the actual division ring

The group \(L\) is torsion-free nilpotent.
Filtering the strictly upper triangular matrices by vanishing in weights less than \(i\), multiplication of two such matrix ideals adds the weights as a lower bound.
This gives a central series of groups by adding the identity, with successive quotients free abelian on each superdiagonal, also in the product over \(S\).
In particular \(L\) is torsion-free elementary amenable.
Apply [Schick, corrected Corollary 3.2](../audits/literature/Sch00/Yin_U001.md#normal-torsion-free-elementary-amenable-extensions) to \(K\triangleleft K\times L\), with quotient \(L\).
Hence \(D(K\times L)\) is a division ring.

The domain \(D[L]\) has the right Ore property by [Lin06, Theorem 2.6](../audits/literature/Lin06/Yin_U001.md#amenable-domain-localization).
The left version follows by adjoints.
Its classical division ring inside \(U(K\times L)\) equals \(D(K\times L)\).
Indeed \(D[L]\) is contained in the latter ring, where all its nonzero elements have inverses, and its fractions give a division subring containing the original group algebra.
Both inclusions follow from these observations.

Write \(W=W(\mathrm{UT}_m(\mathbb Z))\).
Since \(K\times L\triangleleft W\) with quotient \(Q\), [LL18, Lemma 2.9](../audits/literature/LL18/Yin_U001.md#finite-index-closure) gives
\[
                        D(W)=\bigoplus_q D(K\times L)u_q .
\]
This ring is a domain.
For \(X,Y\ne0\) in it, choose nonzero \(a,b\in D[L]\) with \(aX,Yb\in A\).
For \(a\) take a common left denominator of the left coefficients.
For \(b\) first move all coefficients of \(Y\) to the right of their respective \(u_q\), possible since conjugation preserves \(K\times L\) and its division closure, and use a common right denominator.
Both multipliers are units, so \(XY=0\) would give a product of two nonzero elements of (4) equal to zero.
Finally \(D(W)\) is finite-dimensional on the right over \(D(K\times L)\).
Left multiplication by a nonzero element is injective and therefore surjective, proving division.
Since \(W\) is torsion-free by its kernel and quotient, this proves assertion 1.

### The passage to free groups and other separated groups

For assertion 2 one may restrict to a finitely generated subgroup of \(P\) and a finitely generated subgroup of \(H\), using all coordinates in \(S\).
They can be chosen to contain all entries of a given finite list of group elements, including the group supports of a matrix.
The original actions restrict to the same permutations.
Integer ranks, torsion-freeness and soficity of \(P\) pass to subgroups.
The separation assumption on \(H\) passes to subgroups and implies torsion-freeness.
The case \(S=\varnothing\) is immediate.

Choose homomorphisms \(\eta_j:H\to\mathrm{UT}_{m_j}(\mathbb Z)\) injective on the radius \(j\) ball of a finite marking.
Use the same homomorphism in every coordinate and the identity on \(P\).
This gives homomorphisms on the semidirect product, and every nonidentity element survives on a tail.
The images have integer regular matrix ranks by assertion 1 and subgroup induction.

Here are the soficity details for this passage.
The group \(H\) is residually finite, since a differing integer entry survives a suitable modular reduction.
The group \(H^S\rtimes Q\) is residually finite by using one common finite quotient of \(H\) on the finitely many coordinates, keeping \(Q\) itself.
The same reasoning applies to each unitriangular group.
There is an embedding
\[
              W(H)\longrightarrow P\times(H^S\rtimes Q),\qquad
              (f,a)\longmapsto(a,(f,\bar a)).
\]
For a finite ball in this product use a sofic model on the \(P\) factor and the regular action of a finite quotient separating all the required nonidentity elements in the second factor.
The action on pairs satisfies each word test wherever the first model satisfies all its corresponding tests.
In a finitely generated subgroup substitute fixed words for its generators, increasing the tested radius by at most their maximal length.
This verifies [the sofic approximation condition](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) for \(W(H)\) and the image groups.
By [JZ19, Corollary 1.4](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions), fixed complex matrix ranks pass to the marked limit, hence are integers.

For a free group, use the [truncated series construction](../ledger/Yin_L_A0065_v1.md#three-auxiliary-group-generators).
Take the finitely many nontrivial differences of the words to be separated and the generators involved.
In the free associative algebra over \(\mathbb Z\) kill all monomials of degree greater than the maximal syllable length of these differences.
Send each involved generator \(g_i\) to \(1+X_i\), and all other generators to the identity.
Negative powers exist by nilpotence of the positive-degree ideal.
For a nonempty reduced word \(g_{i_1}^{e_1}\cdots g_{i_l}^{e_l}\) in syllables, the coefficient of \(X_{i_1}\cdots X_{i_l}\) is \(\prod e_i\), with the product taken over the syllables.
Adjacent indices differ, so no syllable can contribute two or more letters to this monomial and every syllable must contribute one.
The coefficient is nonzero.
Left multiplication on the finite free abelian module of words, ordered by decreasing degree, gives upper unitriangular integer matrices, faithfully since evaluation on the constant recovers the element.
A set of at most one element is separated trivially.
This uses the classical Magnus expansion, with [the AD07 attribution in C376](Yin_C_A0376_v1.md#a-nonzero-alternating-coefficient), and supplies the finite calculation directly.

### Application boundary

For the graph construction the free kernel at each finite quotient acts through a finite set of coordinates after the wreath embedding.
Assertion 2 allows that finite action with an arbitrary torsion-free sofic group already satisfying complex strong Atiyah.
The argument gives no assertion for an unrestricted action on an infinite index set.
In particular (3) uses the **division** of (1) before adjoining variables.
Torsion-freeness of an arbitrary finite extension by itself does not give that input.

The 12 December 2026 comparison used the repository's normal crossed-product, Ore and nilpotent approximation materials and a search for strong Atiyah under wreath products and for polynomial crossed products under finite actions.
It did not supply the domain step (2) with the required cocycle.
For Dickson's lemma the inspected public preprint was [NR17, arXiv:1510.02757v2](https://arxiv.org/abs/1510.02757v2), 19 October 2015, title page and Remark 3.1(i).
No result about equivariant ideals from that article is needed.

## Assessment history

### Decision permutation-products

| Field | Value |
| --- | --- |
| date | 2026-12-12T18:39 |
| status | open |
| reason | The domain and integrality arguments await independent whole-proof inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both classes, all finite permutation actions and the asserted soficity. |
| argument | [Argument](#argument) | Polynomial filtration, unitriangular moments, Ore localization in the affiliated algebra, sofic models and free group specialization. |
| dependency | [Actual division criterion](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | LL18 Theorem 2.3(3) for torsion-free regular group representations. |
| dependency | [Normal crossed product](../audits/literature/LL18/Yin_U001.md#normal-crossed-product) | Lemmas 2.7–2.8 for normal subgroups, including the cocycle and independence. |
| dependency | [Finite-index closure](../audits/literature/LL18/Yin_U001.md#finite-index-closure) | Lemma 2.9 for both finite-index actual division closures. |
| dependency | [Normal extension](../audits/literature/Sch00/Yin_U001.md#normal-torsion-free-elementary-amenable-extensions) | Corrected Corollary 3.2 for the normal action kernel with torsion-free nilpotent quotient in its direct product with the unitriangular factors. |
| dependency | [Ore theorem](../audits/literature/Lin06/Yin_U001.md#amenable-domain-localization) | Theorem 2.6 on the domain over the action-kernel division ring and the amenable group of coordinates. |
| dependency | [Sofic limits](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | Corollary 1.4 with complex coefficients and sofic approximating groups. |

### Decision reviewed-permutation-products

| Field | Value |
| --- | --- |
| date | 2026-12-12T18:44 |
| status | proved |
| reason | Independent review confirms the polynomial dimension argument, the weighted moments with the actual cocycle, ordered Ore clearing and convergence of the free group approximations. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both classes, all finite permutation actions and the asserted soficity. |
| argument | [Argument](#argument) | Polynomial filtration, unitriangular moments, Ore localization in the affiliated algebra, sofic models and free group specialization. |
| dependency | [Actual division criterion](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | LL18 Theorem 2.3(3) for torsion-free regular group representations. |
| dependency | [Normal crossed product](../audits/literature/LL18/Yin_U001.md#normal-crossed-product) | Lemmas 2.7–2.8 for normal subgroups, including the cocycle and independence. |
| dependency | [Finite-index closure](../audits/literature/LL18/Yin_U001.md#finite-index-closure) | Lemma 2.9 for both finite-index actual division closures. |
| dependency | [Normal extension](../audits/literature/Sch00/Yin_U001.md#normal-torsion-free-elementary-amenable-extensions) | Corrected Corollary 3.2 for the normal action kernel with torsion-free nilpotent quotient in its direct product with the unitriangular factors. |
| dependency | [Ore theorem](../audits/literature/Lin06/Yin_U001.md#amenable-domain-localization) | Theorem 2.6 on the domain over the action-kernel division ring and the amenable group of coordinates. |
| dependency | [Sofic limits](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | Corollary 1.4 with complex coefficients and sofic approximating groups. |
| review | [Whole independent finding](../audits/reviews/Yin_R_A0334_v1.md#finding) | Both assertions including the cases of arbitrary finite coordinate actions, empty products and all direct dependencies. |

## Current assessment

[Selected decision](#decision-reviewed-permutation-products)
