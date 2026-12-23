---
author: Yin
---
# Sums of fractions on cosets of subgroups with the Ore property

Take a right-ordered group over any field.
An element of the group algebra acts on formal series with ordered support, and every nonzero element acts invertibly by Dubrovin's theorem.
We prove the zero or bijective alternative for sums of translated fractions coming from different subgroups whose group algebras are Ore domains.
For complex coefficients this also gives invertibility with finite logarithmic determinant in the regular representation whenever the action on formal series is nonzero.

I developed this extension of [C1419](Yin_C_A1419_v1.md#statement) for Yin on 23 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It gives a case of [Bergman's Questions 12 and 13](../literature/pdf/Ber19--berkeley.pdf#page=14).
The new steps needed for noncommuting supports are to truncate a right fraction by a finite decomposition of the division equation, and to use the reverse order for surjectivity.

## Statement

### Definition of the series action and its leading label

Let \(K\) be a commutative field, \(G\) a group with a total right-invariant order and \(E(G)\) the \(K\)-space of functions on \(G\) whose support is well ordered for the **reverse** order.
Thus every nonempty subset of the support has a largest member in the given order.
Write \(v(\xi)\) for the largest label of \(0\ne\xi\in E(G)\).
Right multiplication by a group element translates the labels on the right, and right multiplication by \(p\in KG\) is the corresponding finite linear combination.
This is the convention of [Bergman, §§6–8](../literature/pdf/Ber19--berkeley.pdf#page=10) applied to the reverse order.
For \(0\ne p\in KG\) put
\[
                          F_p(x)=\max_{s\in\operatorname{supp}p} x s.
\]
We write actions on the right in their order of application.
Each such \(p\) acts bijectively and \(p^{-1}\) denotes its inverse action.

Take any finite sum of operators
\[
                     S=\sum_{i=1}^m d_i t_i,\qquad
                     d_i\in D_i=\operatorname{Frac}(K H_i),\quad t_i\in G,       \tag{1}
\]
where \(H_i\le G\) and \(K H_i\) satisfies the [right Ore condition](../audits/literature/Lin06/Yin_U001.md#crossed-product-and-ore-conventions) for the nonzero elements.
It is a domain by the order.
Use any right fraction to act by \(d_i\).
This includes arbitrary amenable subgroups \(H_i\), with no amenability hypothesis on \(G\).
Write \(S^\vee\) for the expression under the anti-involution extending \(g\mapsto g^{-1}\) linearly and reversing the order of factors.
This is again of the form (1) by conjugating the subgroups.

### The two actions

1. On \(E(G)\) the operator \(S\) is either zero or bijective.
   Vanishing is independent of the right order and is equivalent to \(1 S=0\), where \(1\) is the series at the identity.
   In this case the equality follows from finitely many identities inside the fraction rings, their inclusions for subgroups and right coset translations.
   Intersections of the given subgroups are allowed in the identities.

2. In the nonzero case the map
   \[
                         m_S(x)=v(x S)\qquad(x\in G)
   \]
   is an increasing bijection of \(G\) and \(v(\xi S)=m_S(v(\xi))\) for all \(\xi\ne0\).
   Its inverse is the leading map for \(S^\vee\) acting with the opposite order, thus taking smallest labels in the original order.
   For every \(x\) there is a finite identity
   \[
           x S=a z+\sum_j q_j p_j^{-1},\qquad z=m_S(x),\quad
           0\ne a\in K,\quad 0\ne p_j,q_j\in KG,\quad
           v(q_j)<F_{p_j}(z).                                     \tag{2}
   \]
   It holds as an identity of actions for all right orders.
   The inequalities refer to the order used to choose the identity.

3. When \(K\subseteq\mathbb C\), interpret (1) also in the affiliated algebra for left convolution.
   Vanishing in this algebra agrees with vanishing on the series space.
   In the other case \(S\) is invertible in the [logarithmic ring](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero), with ordinary logarithm for the regular trace satisfying
   \[
        \ell_G(S)\ \ge\ \log|a|+\sum_j
             \left(\log|(p_j)_{s_j}|-\ell_G(p_j)\right),\qquad z s_j=F_{p_j}(z). \tag{3}
   \]
   Here (2) may be taken at any one \(x\), and \((p_j)_{s_j}\) denotes the coefficient at the specified label.

A part of the proof also works for arbitrary \(H\) without the Ore assumption.
For \(0\ne p\in KH\) and \(q\in KH\), the restriction of the solution of \(\xi p=q\) to any upper or lower segment of \(H\) can be obtained from finite sums in \(KH\) by addition, subtraction and right actions of group-ring elements and inverses of nonzero group-ring elements.

### A consequence for two columns

In [Bergman's Question 12](../literature/pdf/Ber19--berkeley.pdf#page=14), take two columns \((x_1,x_2)^t,(y_1,y_2)^t\) over \(KG\) with \(x_1,x_2\ne0\).
The second column induces a zero map or a bijection from the kernel of the first on \(E(G)^2\) to \(E(G)\) if any one nonzero entry is supported on a coset of a subgroup as in (1).
The same hypothesis on one of the four entries suffices in the equivalent form of Question 13.
In particular one entry with at most two terms suffices.
All these statements apply also to series well ordered in the given order by reversing the order throughout.

## Argument

### Division at a moving largest label

We include the scalar argument of [Dubrovin as presented by Bergman, §§6–8, Theorem 11](../literature/pdf/Ber19--berkeley.pdf#page=13), with our order convention.
Each \(F_p\) is a strictly increasing bijection with inverse \(y\mapsto\min_{s\in\operatorname{supp}p} y s^{-1}\), by the inequalities \(x s\le y\).
At a fixed \(x\) exactly one label realizes the maximum.
Thus for nonzero \(\xi\),
\[
                             v(\xi p)=F_p(v(\xi)).
\]
Indeed every term from a smaller input is strictly smaller than the maximum.
The product is a series since its support is contained in a finite union of right translates.
This also proves the domain property.

We will use the following elementary observation for \(p\) and again for \(S\).
Suppose a linear map on \(E(G)\) sends each nonzero series with largest label \(x\) to one with largest label \(m(x)\), for a strictly increasing bijection \(m\).
Then it is bijective.
Injectivity is immediate.
Given a target, cancel its leading term by the image of a suitable multiple of the monomial at the unique preimage label and repeat on the residual.
The labels chosen are strictly decreasing.
At a limit ordinal take the series of all terms so far, which has the required order property.
The residual still lies strictly below each previous leading label if nonzero.
Indeed subtract the approximation just after any earlier step, and apply the leading-label hypothesis to the series of later terms.
Thus continuation without termination would yield a strictly decreasing family of distinct members of \(G\) indexed by an ordinal of cardinality larger than \(|G|\).
This proves the observation without a continuity assumption on the map.
In particular \(p\) acts bijectively and \(v(\eta p^{-1})=F_p^{-1}(v(\eta))\) for \(\eta\ne0\).

For a subgroup \(H\) the corresponding \(E(H)\) is preserved by these actions for \(p\in KH\), including the inverses by uniqueness.
If \(KH\) has the right Ore property, the right action on \(E(G)\) extends to a right vector space structure over its fraction ring \(D_H\).
Indeed common nonzero right multiples clear finite sums of fractions, and rewriting \(b^{-1}c\) as \(u v^{-1}\) using \(c v=b u\) gives the product rule.
The involution \(g\mapsto g^{-1}\) identifies right and left Ore conditions, so it extends by sending an inverse to the inverse of the image.
All these operations also work for the affiliated evaluation over complex coefficients because each nonzero group-ring element is a logarithmic unit by [C1418, (2)](Yin_C_A1418_v1.md#statement) for size one and the [inverse criterion](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms).

The Ore condition descends to subgroups here.
For nonzero \(a,b\in KJ\), \(J\le H\), decompose a nonzero common right multiple \(a u=b v\) in \(KH\) into right cosets of \(J\).
Any nonzero component gives a common right multiple in \(KJ\) after translating its representative away on the right.
The fraction rings are compatible under these inclusions.
Amenability suffices by [Linnell, Theorem 2.6](../audits/literature/Lin06/Yin_U001.md#amenable-domain-localization).
Indeed take a finite nonempty Følner set \(W\) for which the union of the two supports times \(W\) has size less than \(2|W|\).
The map \((u,v)\mapsto a u-b v\) on pairs supported in \(W\) has a nonzero kernel, and the domain property gives a nonzero common multiple.

### Truncating a right quotient

On a right-ordered subgroup \(H\), fix \(0\ne p\in KH\), \(q\in KH\) and a lower segment \(D\) of \(H\).
Use the finite alphabet \(B=\operatorname{supp}p\) and the maps
\[
                        T_s(x)=F_p^{-1}(x s)\le x
                                 \qquad(s\in B).
\]
Each is strictly increasing.
For a word \(w\) let \(T_w\) apply the maps in the written order.
Inserting a letter anywhere can only lower the final result.

Start at the finite set \(F_p^{-1}(\operatorname{supp}q)\), and let \(R\) consist of all points reached by finite words, including the empty word.
The series \(\xi=q p^{-1}\) is supported on \(R\).
Otherwise take its largest label \(x\) outside \(R\).
In \(\xi p\) there is a nonzero contribution from \(x\) at \(F_p(x)\), outside \(\operatorname{supp}q\).
It must be cancelled by a contribution from some \(y>x\), which belongs to \(R\).
But \(y s=F_p(x)\) implies \(x=T_s(y)\in R\), a contradiction.

For each \(x\in R\) record the language
\[
                          L_x=\{w:T_w(x)\in D\}.
\]
Only finitely many distinct languages occur.
Indeed for each starting point the language is upward closed for subsequence inclusion, by the insertion observation.
It has finitely many minimal words by the [finite alphabet lemma and proof in C521](Yin_C_A0521_v1.md#word-supports-and-finite-sums).
Membership can be tested by tracking, for each such word, the length of its longest prefix matched as a subsequence so far.
These finitely many bounded counts determine which continuations will be accepted.
They determine \(L_x\) at every point reached from this starting point.

The classes of equal languages in \(R\) are ordered intervals relative to \(R\), since \(x\le y\) gives \(L_x\supseteq L_y\).
Membership in \(D\) is constant on a class by the empty word.
Each \(T_s\) sends an entire class \(I\) into one class \(J\le I\), because \(L_{T_s(x)}=\{w:s w\in L_x\}\).
Let \(p_{I J}\) consist of the terms of \(p\) making this transition.
Every \(p_{I I}\) is nonzero, since for each \(x\in I\) a maximizing letter gives \(T_s(x)=x\).

Write \(\xi_I\) for restriction to \(I\) and \(q_J\) for restriction to \(F_p(J)\).
The partition just constructed gives the exact equations
\[
            \sum_{I\ge J}\xi_I p_{I J}=q_J,\qquad
            \xi_J=\left(q_J-\sum_{I>J}\xi_I p_{I J}\right)p_{J J}^{-1}.          \tag{4}
\]
Indeed \(x s\in F_p(J)\) precisely for the indicated transitions.
Solving from the highest class down and adding the parts in \(D\) proves the truncation assertion, including its complementary upper segment.
The case \(q=0\) needs no classes.
When \(KH\) has the Ore property these restrictions are thus of the form \(1 d\) for \(d\in D_H\).
In particular they can be given by single right fractions.

### Relations among the cosets

Close the list of subgroups under intersections and include the trivial group.
For each such \(H\), identify \(D_H\) with the subspace \(1 D_H\) of \(E(H)\) by evaluation on the identity label.
This is a right \(D_H\)-linear injection because each nonzero fraction acts bijectively.
For \(J\le H\) in the family, evaluation on \(1\) agrees in both spaces by uniqueness of the inverse actions.

We extend the [compatible projections of C1419](Yin_C_A1419_v1.md#passing-from-a-formal-relation-to-a-finite-identity) to right fractions.
In increasing order of inclusion choose right \(D_H\)-linear retractions \(P_H:E(H)\to D_H\) agreeing with the earlier ones on smaller members.
Start with the identity on the trivial group.
On the sum of the \(E(J)u\) for smaller members \(J<H\) and \(u\in H\), prescribe
\[
                               y u\longmapsto P_J(y)u .
\]
This respects every finite linear relation.
Partition the union of the cosets occurring in the relation according to the list of cosets containing each point.
For a nonempty part through \(t\), with \(L\) the intersection of its listed subgroups, each restricted summand belongs to \(E(L)t\).
Its new expression \(b t\) gives the same prescription \(P_L(b)t\), since in the old coset it is \((b t u^{-1})u\) with \(t u^{-1}\in J\).
All restrictions have the required order property and all translations here are on the right.
The pieces of the relation sum to zero after projection by linearity in \(E(L)\).
Reassembling proves consistency.

The prescription is right \(KH\)-linear by translating the representatives.
Common **right** denominators extend it to the right \(D_H\)-span, and a vector space complement over \(D_H\) completes the extension.
It fixes \(D_H\) since it fixes \(1\).
This construction uses no multiplication between arbitrary series.

If \(1 S=0\), use the same partition on the \(H_i t_i\) in \(G\).
Projecting the pieces on each part gives fractions over its intersection subgroup with sum zero.
Reassembling inside the corresponding \(D_i\) gives \(d_i\), with the representative translated back.
As in C1419 these are finitely many identities between fractions, now using right denominators.
They prove the equality for every right order and in every ring of evaluation of the group algebra in which the subgroup denominators are invertible.
In particular the equality holds for all the series actions and for the affiliated evaluation when defined.
The identities also give zero upon reversing products and inverting group elements, since that operation respects the subgroup fraction rings.

### A finite identity at a leading label

Suppose \(S\) does not act by zero.
For \(x\in G\), write \(x S\) in form (1) by conjugating each \(d_i\) by \(x\) and translating by \(x t_i\).
This uses the inverse of the action of \(x p x^{-1}\) for the conjugate of an inverse, with no change of order.
Then \(1(xS)\ne0\) by the preceding argument and invertibility of \(x\).
Put \(z=v(x S)\) and let \(a\) be its coefficient.

On each of these translated cosets restrict the summand of \(1(x S)\) to the labels strictly below \(z\).
The right translation pulls the cut back to a lower segment, so each piece comes from a right fraction followed by its coset representative, by (4).
Move a representative \(t\) inside a right fraction by
\[
                          b c^{-1}t=(b t)(t^{-1}c t)^{-1}.
\]
Omit zero pieces.
For each resulting \(q_j p_j^{-1}\), division at the largest label gives \(F_{p_j}^{-1}(v(q_j))<z\).
Together with \(a z\) these terms reproduce \(1(x S)\).
The difference of the two expressions, written before moving the representatives or equivalently using this identity, is a sum of the form (1) vanishing on \(1\).
The finite relations argument proves (2) in all the indicated evaluations and under reversal.

### Inverse leading maps

For any series \(\xi\) with largest label \(x\), apply (2) to \(\xi x^{-1}\), which has largest label \(1\).
Each term with a denominator gives a series with largest label \(F_{p_j}^{-1}(v(q_j))<z\), while the first term has largest label \(z\).
If \(y<x\), applying the same identity to \(y x^{-1}\) gives strictly smaller labels throughout, since \(F_{q_j}\) is strictly increasing.
Thus \(v(\xi S)=m_S(x)\), and \(m_S\) is strictly increasing.

Use the opposite order and write \(f_p(u)=\min_{s\in\operatorname{supp}p} u s\) in the original order, so \(f_{p^\vee}^{-1}=F_p\).
Reversing (2) gives
\[
                        S^\vee x^{-1}=a z^{-1}+
                                     \sum_j(p_j^\vee)^{-1}q_j^\vee .
\]
Apply it to the monomial \(z\) in the opposite order.
The smallest label of \(z(p_j^\vee)^{-1}\) in the original order is \(F_{p_j}(z)\).
All terms of its product with \(q_j^\vee\) have label strictly above \(1\), since \(F_{p_j}(z)>s\) for each label \(s\) of \(q_j\).
Hence \(z S^\vee x^{-1}\) has smallest label \(1\) and \(z S^\vee\) has smallest label \(x\).
In particular \(S^\vee\) acts nontrivially in the opposite order and its leading map is a left inverse of \(m_S\).
Applying the same argument to \(S^\vee\) in that order gives a right inverse as well.
The leading-label observation now proves bijectivity of \(S\).

### The analytic bound

For \(K\subseteq\mathbb C\), take a diagonal matrix \(P\) of the \(p_j\), the row \(q\) of the \(q_j\) and a column of ones \(\mathbf 1\).
The bounded matrix
\[
                        M=\begin{pmatrix}P&-\mathbf 1\\ q&a z\end{pmatrix}
\]
has Schur complement \(x S\) by (2).
At group coordinate \(u\) give the first rows level \(z u\), the last row level \(u\), the first columns levels \(F_{p_j}(z)u\) and the last column level \(z u\).
Right invariance and (2) ensure that every entry maps into levels at most its own.
Restrict to the countable subgroup generated by the labels, embedding its order in the real line by successive insertions.
The trace is unchanged by the right coset decomposition.
The [equal-level comparison of C1418](Yin_C_A1418_v1.md#keeping-only-terms-at-equal-levels) keeps the upper triangular matrix with diagonal entries \((p_j)_{s_j}s_j\) and \(a z\).
As in [C1419](Yin_C_A1419_v1.md#from-the-first-surviving-coefficient-to-a-square-matrix), subtract the size times \(\log t\) in the regularized comparison and let \(t\) tend to infinity.
The monotone limit gives
\[
                       \ell_G(M)\ge\log|a|+\sum_j\log|(p_j)_{s_j}|.
\]
All matrix logarithms use the sum of the diagonal traces.
Eliminating \(P\) by shears in the logarithmic ring gives \(\ell_G(M)=\sum_j\ell_G(p_j)+\ell_G(S)\) since \(x\) is unitary.
This proves (3) and puts the inverse of \(S\) in that ring.
The vanishing implication already proved gives the converse.

### The two-column question

Identify the kernel in Question 12 with \(E(G)\) by \(\eta\mapsto(\eta,-\eta x_1 x_2^{-1})\).
The test becomes the right action of
\[
                              y_1-x_1 x_2^{-1}y_2.
\]
If one of the \(y_i\) is zero the scalar result suffices.
Otherwise we may interchange the two rows, and we may multiply this expression on the right by \(-y_2^{-1}x_2\) to obtain \(x_1-y_1y_2^{-1}x_2\).
Consequently any of the four nonzero entries can be placed in the inverse position, preserving the zero or bijective alternative.
An entry on a subgroup coset is a nonzero subgroup polynomial times a group element.
Its inverse between two group-ring elements gives a sum as in (1), by distributing the outside terms and conjugating subgroups.
This proves the assertion, including Question 13 by the same invertible multiplications.
A two-term support lies on a coset of a cyclic group, which is amenable.

## Current assessment

[Selected decision](#decision-reviewed-ore-cosets)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T14:24 |
| status | open |
| reason | The noncommutative truncation, action on all series and analytic evaluation await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Order-independent vanishing, zero or bijective action over any field, finite identities, analytic logarithmic bound, general truncation and the two-column application. |
| argument | [Argument](#argument) | Leading-label division, finite word tests for cuts, retractions with right Ore denominators, opposite-order inversion, equal-level determinant bound and choice of pivot. |
| dependency | [C521](Yin_C_A0521_v1.md#word-supports-and-finite-sums) | Finite alphabet subsequence lemma and the test for an upward closed set. |
| dependency | [Lin06, U001](../audits/literature/Lin06/Yin_U001.md#amenable-domain-localization) | Amenable Ore domains, with the finite dimension argument repeated here. |
| dependency | [C1419](Yin_C_A1419_v1.md#decision-reviewed-coset-expansions) | Partition and projection argument adapted to right fractions, and passage from regularized logarithms to ordinary logarithms. |
| dependency | [C1418](Yin_C_A1418_v1.md#decision-reviewed-ordered-matchings) | The one-entry assertion of (2) and the equal-level estimate (3). |
| dependency | [HS07, U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring, unit criterion and ordinary determinant multiplicativity. |
| dependency | [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Trace on matrices and block shears. |
| support | [Ber19](../literature/pdf/Ber19--berkeley.pdf#page=13) | Bergman, final preprint, §§6–9, pp. 10–14, for Dubrovin's theorem, the series convention and Questions 12–13. The scalar fact is proved locally. |

### Decision reviewed-ore-cosets

| Field | Value |
| --- | --- |
| date | 2026-12-23T14:27 |
| status | proved |
| reason | I accept the proof after R1377. The coset fractions require the Ore hypothesis. The finite division procedure for cutting one quotient holds on all right-ordered groups. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Order-independent vanishing, zero or bijective action over any field, finite identities, analytic logarithmic bound, general truncation and the two-column application. |
| argument | [Argument](#argument) | Leading-label division, finite word tests for cuts, retractions with right Ore denominators, opposite-order inversion, equal-level determinant bound and choice of pivot. |
| dependency | [C521](Yin_C_A0521_v1.md#word-supports-and-finite-sums) | Finite alphabet subsequence lemma and the test for an upward closed set. |
| dependency | [Lin06, U001](../audits/literature/Lin06/Yin_U001.md#amenable-domain-localization) | Amenable Ore domains, with the finite dimension argument repeated here. |
| dependency | [C1419](Yin_C_A1419_v1.md#decision-reviewed-coset-expansions) | Partition and projection argument adapted to right fractions, and passage from regularized logarithms to ordinary logarithms. |
| dependency | [C1418](Yin_C_A1418_v1.md#decision-reviewed-ordered-matchings) | The one-entry assertion of (2) and the equal-level estimate (3). |
| dependency | [HS07, U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring, unit criterion and ordinary determinant multiplicativity. |
| dependency | [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Trace on matrices and block shears. |
| support | [Ber19](../literature/pdf/Ber19--berkeley.pdf#page=13) | Bergman, final preprint, §§6–9, pp. 10–14, for Dubrovin's theorem, the series convention and Questions 12–13. The scalar fact is proved locally. |
| review | [R1377](../audits/reviews/Yin_R_A1377_v1.md#finding) | Independent inspection of the full statement and argument, including bijectivity, the reversed order, the analytic estimate and the two-column application. |
