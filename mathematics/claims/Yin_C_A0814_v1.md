---
author: Yin
---

# Comparing all Sylvester ranks above a rank with the cyclic extension property

For [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract), a limiting matrix rank can dominate the actual group rank without being known to take integer values.
The result below tests such a comparison on finitely generated subgroups with finite abelianization.
It places no regularity assumption on the larger rank.

[Jaikin-Zapirain and López-Álvarez, Theorem 8.1](../audits/literature/JZLA20/Yin_U001.md#universality), prove maximality of a Hughes-free epic division rank among division ranks for locally indicable groups.
Their [Propositions 7.8–7.9](../audits/literature/JZLA20/Yin_U001.md#approximation-proof) compare marked approximations over cyclic quotients.
We use their rational complexity and the [finite abelianization reduction of C513](Yin_C_A0513_v1.md#statement).
To handle arbitrary Sylvester ranks we invert all full matrices first, use a rank directly on Laurent series, and check the coefficient induction without assuming the coefficient ring regular.

## Statement

Let \(E*G\) be a crossed product of a division ring by a group.
Use [the homogeneous units and definition of Hughes-free rank](../audits/literature/JZLA20/Yin_U001.md#hughes-free) and [normalized Sylvester matrix ranks](../audits/literature/JZLA20/Yin_U001.md#rank-and-closures).
Write \(r\le s\) for comparison on **all** finite rectangular matrices over \(E*G\).

Suppose \(r,s\) are such ranks with \(r\le s\).
For each finitely generated \(H\le G\) with infinite abelianization, require that for at least one epimorphism \(H\to\mathbb Z\) with kernel \(N\), the restriction of \(r\) to \(E*H\) is the natural extension of its restriction to \(E*N\).
The precise truncation formula is given in (3) below.
For every finitely generated \(P\le G\) with finite abelianization, suppose
\[
                 r|_{E*P}=s|_{E*P},\qquad
                 r|_{E*P}\text{ takes integer values}.                          \tag{1}
\]
Then \(r=s\) and this common rank takes integer values everywhere.

In particular every Hughes-free Sylvester matrix rank on \(E*G\) for a locally indicable \(G\) is integer-valued and maximal among **all** Sylvester matrix ranks.
Indeed the only \(P\) in (1) is trivial and all ranks on a division ring are the same by elimination.
Maximality only compares ranks above the given rank.
Universality, which would require dominance over every rank, does not follow.

Here is a finite form.
Fix \(r\) with the cyclic property and integral restrictions in (1).
Given a matrix \(X\) and \(\varepsilon>0\), there are finitely many matrices \(Y_j\), each over some \(E*P_j\) as in (1), and \(\eta>0\) such that for every \(s\ge r\)
\[
              s(X)\ge r(X)+\varepsilon
                \ \Longrightarrow\
              s(Y_j)\ge r(Y_j)+\eta\quad\text{for some }j.                    \tag{2}
\]
The list may be empty.
No computability or uniformity in \(G\) is asserted.

## Argument

### Realizing full matrices by units

We use rank subadditivity, invariance under invertibles, and the bound by the smaller matrix size.
These follow from the Sylvester axioms, using the factorization of a sum through the block diagonal of its summands.
A rank on a unital ring \(R\) can be realized by a homomorphism to a unital ring \(U\) with faithful rank such that a square matrix over \(U\) is invertible exactly when it has full rank.
Indeed universally invert the set \(\Sigma\) of all full square matrices over \(R\).
By [Schofield's extension theorem as stated by Li, Theorem 8.4](../literature/pdf/Li21--arxiv-v2.pdf#page=28), the rank extends to this nonzero localization.
We use only [maps on finite free modules](../literature/pdf/Li21--arxiv-v2.pdf#page=27) of equal rank, for which the two required identity ranks are the size of the matrix.
The correspondence with matrix ranks is [Theorem 2.4 on pp. 4–5](../literature/pdf/Li21--arxiv-v2.pdf#page=4).
I accepted these theorems at statement and applicability depth.

Every matrix over the localization has a presentation \(A+B D^{-1} C\) with data over \(R\) and \(D\) full square over \(R\).
Compare [Malcolmson's fraction description in Li, Theorem 8.3](../literature/pdf/Li21--arxiv-v2.pdf#page=27).
The presentation above includes the generators.
Addition uses a block diagonal denominator, and for the product of two such expressions the denominator can be taken to be
\[
                   \begin{pmatrix}D_1&-C_1B_2\\0&D_2\end{pmatrix}
\]
with outside factors \((B_1,A_1B_2)\) and \(\left(\begin{smallmatrix}C_1 A_2\\ C_2\end{smallmatrix}\right)\).
It is full by the triangular axiom.
Entrywise assembly uses constant coordinate matrices and addition.
The rank of the expression equals the rank of
\(\left(\begin{smallmatrix}D&C\\-B&A\end{smallmatrix}\right)\)
minus the size of \(D\), by block elimination.
If a square expression has full rank, this bordered matrix is therefore inverted in the localization, so the expression is a unit as well.
Finally factor out the two-sided ideal of rank-zero elements.
Matrices with entries in this ideal have rank zero by subadditivity and coordinate embeddings.
The induced rank is faithful, and a full square matrix still has an invertible lift.
We will use such realizations without requiring any uniqueness of the ambient ring.

### A Laurent series realization

Fix \(H,N\) at one cyclic step, a homogeneous lift \(t\) of one and \(\tau=\operatorname{Ad}_t\).
The natural extension condition on a rank \(p\) says that for a matrix polynomial \(X=\sum_{j=0}^d C_j t^j\) over \(E*N\),
\[
                 p(X)=\lim_{n\to\infty}\frac{1}{n}
                         p\big((\tau^i C_{j-i})_{0\le i,j<n}\big),             \tag{3}
\]
with omitted coefficients zero.
This is the [right multiplication convention of Section 3](../audits/literature/JZLA20/Yin_U001.md#natural-extensions), in the left basis \(1,t,\ldots,t^{n-1}\).
Laurent matrices reduce to these by right multiplication by a common power of \(t\).

For **any** rank \(p\) on \(E*H\), take a realization \(U\) as above and a central variable \(z\).
For a matrix \(F=\sum_{j\ge0} F_j z^j\) over \(U[[z]]\) set
\[
                    p_z(F)=\lim_{n\to\infty}
                         \frac{p((F_{j-i})_{0\le i,j<n})}{n},                 \tag{4}
\]
writing \(p\) also for the rank in \(U\).
The numerators are superadditive by the triangular axiom and grow at most linearly.
This is [Fekete's lemma in the form stated by Zuiddam, Section 1.1](../literature/pdf/Zui19--arxiv-v2.pdf#page=1).
Indeed dividing \(n\) into equal blocks of any fixed length with a remainder proves that the limit equals the supremum.
Truncation respects products, and block sums and triangular matrices keep their form after coordinate permutations.
Thus (4) gives a Sylvester rank.
It is faithful, since a nonzero coefficient at the first degree \(j\) supplies \(n-j\) diagonal blocks of a triangular submatrix for \(n>j\).
Constants have their original ranks.
Multiplication by \(z\) does not change ranks, since the lost block row or column has bounded size.
Clearing negative degrees therefore extends this faithful rank to \(U((z))\), with all axioms following after clearing powers, using a common power on sums and triangular blocks.
Apply the preceding realization to this ranked ring.
We get an embedding into a ring \(\widehat U\) with the full-matrix property.
Units of \(U\) are reflected there, since ranks on \(U\) have not changed.

Map \(E*H\) to \(\widehat U\) using the original map on \(E*N\) and sending \(t\) to its old image times \(z\).
Call the new rank \(p'\).
Conjugating the truncated matrix for this map on \(X\) by the block diagonals with entries \(t^i\) on the left and \(t^{-j}\) on the right gives exactly the blocks in (3).
Also
\[
                           p'\ge p,\qquad p'|_{E*N}=p|_{E*N}.                  \tag{5}
\]
For the inequality use the polynomial \(F(z)=\sum_{j=0}^d C_j t^j z^j\) over \(U\).
Keep **all** \(n+d\) output degrees on inputs of degree below \(n\).
Replacing \(z\) by \(z+1\) gives invertible changes of both polynomial bases, hence does not change this rectangular rank.
The first \(n\) output degrees after replacement give a triangular matrix with \(F(1)\) on its diagonal.
Before replacement, discarding the last \(d\) output degrees costs at most \(d\) times the number of columns of \(X\).
Division by \(n\) proves (5).
This uses the translation idea of [JZLA20, Lemmas 7.6–7.7](../audits/literature/JZLA20/Yin_U001.md#approximation-proof) on the entire finite output, so translation need not act on the truncated polynomial quotient.

In particular a pair \(r\le s\) restricts to \(H\) and gives a new pair \(r'=r\le s\le s'\) there, choosing (3) for \(r\).
The cyclic assumption remains true for the lower rank on every subgroup of \(H\).
Every finitely generated subgroup of \(H\) with finite abelianization lies in \(N\), so (1) survives as well.

### Evaluating the same expression twice

Take realizations \(U_r,U_s\) of the ranks and evaluate in their product.
Use the rational operation \(x^\diamond=x^{-1}\) on units of this product and \(x^\diamond=0\) otherwise.
The values form the division closure of the crossed product image.
For every rational expression in the homogeneous units the value in the first coordinate has rank at most that in the second.
In particular the first coordinate decides invertibility and the second decides nonvanishing.

Indeed as we evaluate an expression we may replace each failed inverse by the constant zero.
The resulting expressions have common matrix fraction presentations in both rings.
In addition to the product and sum rules above, inverting a successful square expression uses the lower right corner of the inverse of the bordered matrix above, which is full for both ranks.
Thus the formula subtracting the size of the denominator from the rank of the bordered matrix proves the comparison.
This also proves that if the lower rank is unchanged and the upper rank increases, the same expression has the same successful inversions, the same first rank and weakly larger second rank.
For this last assertion proceed from the inner operations outwards, using the common presentations already obtained at each stage.
In particular a nonzero nonunit remains a nonzero nonunit.
The argument only needs the full-matrix property, including for the new realizations in (5).

### Descent on a minimal expression

We give the details of the adaptation of [JZLA20, Proposition 5.1](../audits/literature/JZLA20/Yin_U001.md#key-induction).
In their application the coefficient ring is regular.
Here reflection of units on the constant subring and the formal series embedding replace that hypothesis.

Use their [rational expressions, trees and sources](../audits/literature/JZLA20/Yin_U001.md#rational-complexity), in particular Lemmas 4.1–4.3 and Theorem 4.4.
Write \(T(\gamma)\) for the tree of a formal expression and \(T_H(c)\) for the least tree among expressions in homogeneous units of \(E*H\) for the value \(c\) in the specified product.
Include formal zero with the least tree.
The order is a well-order.
Multiplication on either side by a homogeneous unit preserves the minimum tree, by multiplying back.
Restriction to a subgroup cannot lower the minimum, since a formal expression keeps its tree on passage to the larger group.

Suppose some product realization in the statement has a nonzero nonunit in this division closure.
Choose the least tree of such a witness simultaneously among subgroups of the original \(G\), with the original lower rank restricted to them and any allowed upper rank and realizations there.
The collection of possible trees is a subset of the one fixed well-ordered set.
Choose a minimizing expression and strip off a right unit to make it primitive as in Theorem 4.4.
Let \(H\) be the image in the group of the source of this expression \(\gamma\).
It is finitely generated, the expression uses only homogeneous units of \(E*H\), and its tree is still minimal there.

If \(H\) has finite abelianization, (1) and the common fraction formula show that the two scalar ranks of the witness are the same integer.
Since it is nonzero, both must be one, impossible.
Otherwise use (3) for \(H\) and make the change (5).
By the comparison of expressions the new value \(a\) of \(\gamma\) is a nonzero nonunit.
Its minimum tree is still \(T(\gamma)\) by the simultaneous choice.
All nonzero elements of strictly smaller minimum tree in the new division closure are units.

Write \(A=U_r\times U_s\) for the original pair of rings now restricted to \(H\) and \(\mathcal P=\widehat U_r\times\widehat U_s\).
The subring \(A((z))\subseteq\mathcal P\) identifies with \(A((t;\tau))\) by sending the formal \(t\) to the old homogeneous unit times \(z\).
Indeed \(\tau\) on \(A\) is conjugation by that old unit and the identification is bijective coefficient by coefficient.
The crossed product map is the new one.
Let \(D_N,D_H\) denote the division closures in \(\mathcal P\) for this map.
The constant subring \(A\) reflects units, so \(D_N\) equals the division closure in \(A\), and \(\tau\) and its inverse preserve it by conjugation on the initial subring and successive inversions.

We claim that each nonzero \(b\in D_H\) with \(T_H(b)\le T_H(a)\) has an expansion
\[
       b=\sum_{j\ge v}b_j\ \in D_N((t;\tau)),\qquad
       b_j\in D_Nt^j,\qquad T_H(b_j)\le T_H(b).                                \tag{6}
\]
If equality holds for some \(j\), \(b=b_j\) and every minimizing expression for \(b\) lies in
\(\operatorname{Rat}(E^\times N)t^j\), where \(E^\times N\) denotes the homogeneous units over \(N\).
All trees from here through (6) and its proof refer to the new realization.

Induct on \(T_H(b)\), starting with the one-edge tree of a homogeneous unit.
Consider an arbitrary minimizing expression \(\beta\).
Each factor in a split of a single formal word into two nonunit words, each summand in a split of a formal sum, and the operand of a rational operation have strictly smaller tree and are minimizing for their values.
Indeed replacing a nonzero value by a smaller expression would decrease the tree by strict monotonicity, and a zero value in a sum can be omitted.
A zero factor or an unsuccessful outer inversion cannot give \(b\ne0\).

* For a sum, add the homogeneous terms degree by degree, bounding their minimum trees by the sums of the corresponding two trees.
  Equality requires equality for each summand at the same degree.
  The induction hypothesis gives the conclusion both for the values and for this choice of expression.
* For a word split as \(\beta=\gamma_1\gamma_2\), a homogeneous term is a finite sum of products of terms of the factors.
  Ignore zero contributions.
  Write \(\log\) on trees for the largest child tree.
  The logarithm of a sum of trees is the maximum of their logarithms, and that of a product is the sum of the logarithms.
  A term of the first factor has logarithm at most \(\log T(\gamma_1)\), and likewise for the second.
  If in every contributing pair at least one inequality is strict, the resulting tree is strictly smaller than \(T(\beta)\).
  Otherwise both factor terms have the full respective trees, since a nonzero tree bounded by a width-one tree with the same largest child must equal that tree, and the two words have width one.
  Thus both factors and their expressions are homogeneous by induction, giving (6) and the equality conclusion by the skew product rule.
* For \(\beta=\gamma_0^\diamond\), let \(c\) be the value of \(\gamma_0\) and \(c_v\) its leading term.
  Every nonzero homogeneous term of \(c\) has tree strictly below \(T_H(a)\), hence is a unit in \(\mathcal P\) by the simultaneous minimality.
  In particular \(c_v t^{-v}\in D_N\) has inverse there by division closure.
  Formal geometric inversion in \(D_N((t;\tau))\) gives the actual inverse in \(\mathcal P\).
  If \(T_H(c_v)=T_H(c)\), then \(c\) and \(\gamma_0\) are homogeneous of degree \(v\) by induction.
  The inverse expression and value are homogeneous of degree \(-v\), with \((d t^v)^{-1}=\tau^{-v}(d^{-1})t^{-v}\).
  Otherwise each nonzero term of the inverse is a finite sum of products of \(c_v^{-1}\) and negatives of higher terms \(c_j\).
  Choose an expression for \(c_v^{-1}\) by inverting a minimizing expression for \(c_v\).
  Its twice iterated tree logarithm is \(T_H(c_v)<T(\gamma_0)\).
  The twice iterated logarithm for a nonzero \(-c_j\) in a minimizing expression is strictly below its own tree, which is at most \(T(\gamma_0)\).
  By Lemma 4.3(ix)–(xii) the twice iterated logarithm of the assembled expression is bounded by the maximum of these bounds, strictly below \(T(\gamma_0)=\log^2 T(\beta)\).
  Thus every resulting term has strictly smaller tree.
  This uses the [corrected inverse identities](../audits/literature/JZLA20/Yin_U001.md#source-corrections).

These are all cases by the formal word and sum construction, absorbing outer homogeneous units into an inverse symbol by the rational operation rule.
This proves (6) and its equality assertion.

Apply (6) to \(a\).
Equality for any term would put the source of \(\gamma\) inside \(E^\times N\) by Theorem 4.4(iii), contrary to its image \(H\).
Thus the leading term is a unit by the simultaneous minimality.
As in the inverse step, \(a\) is invertible by geometric inversion, a contradiction.

The original diagonal division closure is therefore a division ring.
Elimination there reduces any matrix to an identity block with zeros elsewhere.
All the operations remain invertible in each coordinate, so the two ranks agree and are integral.

### Finite tests

Use [product compactness](../audits/literature/Keh25/Yin_U001.md#exact-accepted-interfaces) for the compact intervals from zero to the smaller matrix size, indexed by all finite matrices.
The Sylvester axioms and domination of \(r\) are closed conditions.
If (2) failed, the closed condition \(s(X)\ge r(X)+\varepsilon\) would be compatible with every finite family of inequalities \(s(Y)\le r(Y)+1/n\) for the indicated subgroup matrices and positive integers \(n\).
Compactness would give a rank satisfying all those conditions, contradicting the result just proved.

## Current assessment

[Selected decision](#decision-reviewed-rank-comparison)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T17:56 |
| status | open |
| reason | The comparison for arbitrary upper ranks and the adaptation of the coefficient induction await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equality and integrality, maximality among all Sylvester ranks and the finite test. |
| argument | [Argument](#argument) | Full-matrix realizations, Laurent ranks, comparison of inversions, minimality, the three cases in (6) and compactness. |
| dependency | [Li21](../literature/pdf/Li21--arxiv-v2.pdf#page=28) | Schofield's theorem in Theorem 8.4, pp. 27–28, extension across the localization at square full matrices. |
| dependency | [JZLA20 conventions](../audits/literature/JZLA20/Yin_U001.md#rank-and-closures) | Sylvester matrix ranks and division closure by successive inversions. |
| dependency | [JZLA20 cyclic ranks](../audits/literature/JZLA20/Yin_U001.md#hughes-free) | Crossed products, homogeneous units and the natural extension in the definition of a Hughes-free rank. |
| dependency | [JZLA20 trees](../audits/literature/JZLA20/Yin_U001.md#rational-complexity) | Section 4, Lemmas 4.1–4.3 and Theorem 4.4, including the order, formal operations and source of a primitive expression. |
| dependency | [JZLA20 coefficient argument](../audits/literature/JZLA20/Yin_U001.md#key-induction) | Adaptation of the proof of Proposition 5.1 on pp. 25–29 with reflection of units in place of regularity, as detailed in (6). |
| dependency | [Keh25](../audits/literature/Keh25/Yin_U001.md#exact-accepted-interfaces) | Proposition 1.21 and Theorem 1.22, finite intersection property and product compactness. |
| support | [C513](Yin_C_A0513_v1.md#statement) | Earlier reduction for analytic division rings. |
| support | [JZLA20 approximation](../audits/literature/JZLA20/Yin_U001.md#approximation-proof) | Translation of a polynomial variable and enlargement of the upper rank in Sections 7.1–7.2. |
| support | [JZLA20 maximality](../audits/literature/JZLA20/Yin_U001.md#universality) | Theorem 8.1 on division ranks and Lemma 8.3 on cyclic extensions with integral coefficient rank. |

### Decision reviewed-rank-comparison

| Field | Value |
| --- | --- |
| date | 2026-12-16T18:00 |
| status | proved |
| reason | The full matrix localization and the Laurent series rank preserve the two tests for a nonzero nonunit. The coefficient induction only needs reflection of units on constants. This gives the comparison without a regularity hypothesis on the larger rank. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equality and integrality, maximality among all Sylvester ranks and the finite test. |
| argument | [Argument](#argument) | Full-matrix realizations, Laurent ranks, comparison of inversions, minimality, the three cases in (6) and compactness. |
| dependency | [Li21](../literature/pdf/Li21--arxiv-v2.pdf#page=28) | Schofield's theorem in Theorem 8.4, pp. 27–28, extension across the localization at square full matrices. |
| dependency | [JZLA20 conventions](../audits/literature/JZLA20/Yin_U001.md#rank-and-closures) | Sylvester matrix ranks and division closure by successive inversions. |
| dependency | [JZLA20 cyclic ranks](../audits/literature/JZLA20/Yin_U001.md#hughes-free) | Crossed products, homogeneous units and the natural extension in the definition of a Hughes-free rank. |
| dependency | [JZLA20 trees](../audits/literature/JZLA20/Yin_U001.md#rational-complexity) | Section 4, Lemmas 4.1–4.3 and Theorem 4.4, including the order, formal operations and source of a primitive expression. |
| dependency | [JZLA20 coefficient argument](../audits/literature/JZLA20/Yin_U001.md#key-induction) | Adaptation of the proof of Proposition 5.1 on pp. 25–29 with reflection of units in place of regularity, as detailed in (6). |
| dependency | [Keh25](../audits/literature/Keh25/Yin_U001.md#exact-accepted-interfaces) | Proposition 1.21 and Theorem 1.22, finite intersection property and product compactness. |
| support | [C513](Yin_C_A0513_v1.md#statement) | Earlier reduction for analytic division rings. |
| support | [JZLA20 approximation](../audits/literature/JZLA20/Yin_U001.md#approximation-proof) | Translation of a polynomial variable and enlargement of the upper rank in Sections 7.1–7.2. |
| support | [JZLA20 maximality](../audits/literature/JZLA20/Yin_U001.md#universality) | Theorem 8.1 on division ranks and Lemma 8.3 on cyclic extensions with integral coefficient rank. |
| dependency | [Li21 on ranks](../literature/pdf/Li21--arxiv-v2.pdf#page=4) | Theorem 2.4, pp. 4–5, the matrix and map rank conventions for finite free modules. |
| support | [Malcolmson](../literature/pdf/Li21--arxiv-v2.pdf#page=27) | Theorem 8.3 in Li for the fractions constructed directly for the given localization. |
| support | [Fekete's lemma](../literature/pdf/Zui19--arxiv-v2.pdf#page=1) | The superadditive limit in (4), proved by the block argument. |
| review | [R767](../audits/reviews/Yin_R_A0767_v1.md#finding) | Whole argument for the general pair of ranks, maximality among all Sylvester ranks, the precise scope of the finite test and the external interfaces. |
