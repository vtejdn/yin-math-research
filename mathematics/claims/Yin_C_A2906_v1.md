---
author: Yin
---

# A negative relation through length seven for two inverse pairs

On 1 January 2027 UTC along [S49](../strategies/Yin_S_A0049.md#route) for Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract), I tested the last possible length in [C2877](Yin_C_A2877_v1.md#statement).
The degree-four case there gives a relation through length eight under positive injectivity.
Here the count required for the last length is incompatible with the simultaneous word equations.
Two congruences at the identity coefficient allow a kernel in the original positivity test.

## Statement

### Positivity

Let \(a,b\) represent two distinct nonidentity inverse pairs in a torsion-free discrete group.
Use left convolution of
\[
           A=\alpha(a+a^{-1})+\beta(b+b^{-1}),\qquad
           \alpha,\beta\in\{1,-1\}.
\]
Suppose \(3-A\) is positive semidefinite.
A word uses \(a^{\pm1},b^{\pm1}\), with sign the product of the corresponding signs of \(A\), the same on either orientation.
Then there is a **nonempty freely reduced negative relation of length at most seven**.
If there is any nonempty freely reduced relation of length at most five, there is a negative one of length at most five.

In particular the remaining positive injective cases for the two-pair logarithmic question can be confined to a first negative relation at length six or seven, using the lower bound of [C2873](Yin_C_A2873_v1.md#statement) for shorter words.
[C2904](Yin_C_A2904_v1.md#statement) and [C2905](Yin_C_A2905_v1.md#statement) give the two exceptional words at length six and necessary additional identifications for each.
We obtain no general logarithmic lower bound in those cases or in the case of length seven.

### A restriction on lists of identities

The following assertion does not require the operator inequality.
Assume there is no nonempty freely reduced relation of length below six, no negative one through length seven and at least one negative one at length eight.
Count cyclically reduced relations up to rotation and inversion of the entire word.
Let \(n_j\) be the number of negative classes and \(m_j\) the number of positive classes at length \(j\), with \(b_j=n_j-m_j\).
Then
\[
                n_8+n_9\le4,\qquad
                n_8=4\ \Longrightarrow\ m_8\ge1.                      \tag{1}
\]
In particular
\[
                          48 b_8+18 b_9\le162 .                       \tag{2}
\]
The assertions concern actual identities even in the presence of arbitrary further relations.

## Argument

### When a shorter relation occurs

By right cosets take \(K=\langle a,b\rangle\) throughout.
We use the [character test of C2877 (3)](Yin_C_A2877_v1.md#circle-characters), which assumes only positive semidefiniteness.
In particular no circle character can give both assigned signs.

If \(a,b\) commute, first consider the case without any relation \(a^i b^j=1\) for \((i,j)\ne(0,0)\).
Then the two signs give a character, which is impossible.
In the remaining commuting case \(K\) is infinite cyclic, since it is finitely generated abelian of rank one and torsion-free.
Orient \(a,b\) to have positive heights \(l,t\) in a cyclic generator.
C2877 gives \(l+t\le5\) and \(\alpha^t\beta^l=-1\), so use \(a^t b^{-l}\).

For a noncommuting pair suppose there is a nonempty reduced relation through length five.
Cyclically reduce it.
As in [C2873](Yin_C_A2873_v1.md#the-possible-short-relations), both letters must occur at least twice.
Let \(b\) be one occurring twice.
Opposite orientations give, after orienting the generators, \(b^{-1}ab=a^m\) with \(1\le |m|\le2\).
By the [necessity calculation in C2873](Yin_C_A2873_v1.md#conjugation-to-a-power) positivity forces \(\alpha=-1,\ |m|=2\), giving a negative relation of length five.

For equal orientations write \(b a^i b a^j=1\) with \(|i|+|j|\le3\), orienting \(a\) to have \(i-j\ge0\).
Then \(c=b a^i\) satisfies \(c^2=a^{i-j}\).
Differences zero and one imply commutation.
At difference two put \(u=c a^{-1}\), so \(a u a^{-1}=u^{-1}\).
Every word on \(u,a\) has form \(u^l a^s\).
If \(a^s=u^{-l}\), conjugation by \(a\) gives \(u^{2l}=1\), hence \(l=s=0\) since \(u\ne1\).
Thus the only rule needed in multiplying these forms is inversion by \(a\), and every choice of signs for \(u,a\) gives a character.
Since \(b=u a^{1-i}\), we can prescribe both original signs, a contradiction.

At difference three \(z=c^2=a^3\) is central of infinite order.
The quotient by \(\langle z\rangle\) is infinite, since otherwise the [lift-exponent calculation of C2900](Yin_C_A2900_v1.md#truncating-by-the-sum-of-lengths) makes \(K\) cyclic.
For \(i=0,1,2,3\) the [central calculation in C2873](Yin_C_A2873_v1.md#the-central-parameter-and-the-sign-on-the-cube-root) forces \(\alpha=-1\).
Indeed the changes there reduce to \(b=c\) or \(b=ca^{-1}\) and preserve the sign at \(a\).
The sign of \(b a^i b a^j\) is then negative since \(i+j\) is odd.
This proves the short assertion.

### Removing the injectivity requirement

Assume from now on that no nonempty reduced relation occurs through length five.
Write \(\tau\) for the regular probability trace and \(P_j(A)\) for the sum of all signed reduced words of length \(j\).
As in [C2877](Yin_C_A2877_v1.md#counting-reduced-walks),
\[
 P_0=1,\quad P_1=z,\quad P_2=z^2-4,\qquad
 P_{j+1}=zP_j-3P_{j-1}\quad(j\ge2)
\]
as polynomials in \(z\).
The recurrence follows by counting the possible cancelled first letters.

We will use the two integral polynomials
\[
                 f_c=36+27P_1+15P_2+6P_3+cP_4,\qquad c=1,2 .
\]
They have \(\tau f_c(A)=36\), while \(f_1(3)=231,\ f_2(3)=234\).
In both cases
\[
                               (3-A)f_c(A)\ne0.                        \tag{3}
\]
If this failed, \(Y=f_c(A)\) would satisfy \(A Y=3Y\), hence \(Y^2=f_c(3)Y\).
For every prime \(p\), the identity coefficient of \(Y^p\) is congruent to that of \(Y\) modulo \(p\), by the [cyclic count of C2208](Yin_C_A2208_v1.md#prime-powers-for-the-two-blocks).
Indeed nonconstant returning lists occur in orbits of size \(p\) and a constant returning list uses the identity by torsion-freeness.
The remaining coefficient is \(\tau(Y)^p\equiv\tau(Y)\).
Taking \(p=7\) or \(13\) respectively contradicts \(\tau(Y)=36\) and \(p\mid f_c(3)\).
This proves (3).

Suppose for the moment that there is no negative relation through length eight.
Use the central edge tree of [C2877](Yin_C_A2877_v1.md#pushing-a-finite-tree-to-the-group) in the free group on \(a,b\), with one endpoint at the identity.
Take the initial edge to one of the four possible neighbors.
On either side of this edge keep the three outward levels, giving a tree of diameter seven.
Give the vertices at depths \(0,1,2,3\) from the respective endpoint the values \(9,6,3,1\), multiplied by the word sign from the identity.
Let \(w\) be this signed vector, zero elsewhere, and \(A_{\rm free}\) the signed adjacency.
Then \((A_{\rm free}-3)w\) vanishes on the tree, since the four neighbor sums before signs are \(9+3\cdot6,\ 9+3\cdot3,\ 6+3,\ 3\), respectively.
Off the tree this vector has nonnegative magnitudes multiplied by the sign of the outside word.

Let \(S\) sum finite vectors in the fibers of the map from the free group to \(K\).
It intertwines the adjacencies.
Whenever an outside neighbor and an inside vertex have the same image, their signs agree since their distance is at most eight.
Consequently
\[
           \langle Sw,(A-3)Sw\rangle
             =\langle Sw,S(A_{\rm free}-3)w\rangle\ge0 .
\]
This is a linear push of the coefficients, which suffices because the residual on the tree is zero.
Positivity of \(3-A\) gives \((3-A)Sw=0\).
Sum the four choices of central edge.
Before projection the unsigned weights on a path of length \(0,1,2,3,4\) are respectively
\[
                     36,\quad9+3\cdot6,\quad6+3\cdot3,\quad
                       3+3\cdot1,\quad1 .
\]
For a nonempty path exactly one central edge is its first edge.
Thus the sum after projection is \(f_1(A)\delta_e\), contradicting (3) since a group-ring coefficient list is determined by its value on \(\delta_e\).
There is a negative relation through length eight.

For the other polynomial, (3) and positivity give
\(\tau(f_2(A)(3-A)f_2(A))>0\).
The [reduced-word calculation in C2877 (2)](Yin_C_A2877_v1.md#two-pairs-without-a-relation-through-length-five) therefore applies without an injectivity assumption.
More explicitly, \((3-A) f_2(A)=-3P_3(A)-2P_5(A)\).
Using the recurrence to expand the product and omitting terms with zero trace through degree five gives
\[
        0>648+96\tau P_6(A)+44\tau P_7(A)+12\tau P_8(A)+4\tau P_9(A).
\]
There are \(2j\) readings in each cyclic class of a relation in degrees six through nine.
A proper power would give a shorter relation through degree four by torsion-freeness.
A reflection matching each letter to its inverse would fix a letter or pair two adjacent letters, impossible for a cyclically reduced word.
Besides cyclically reduced returns, degrees eight and nine allow one pair of inverse end letters around a return of degree six and seven respectively, with two choices avoiding cancellation.
Thus the four traces are
\(-12b_6,-14b_7,-16b_8-24b_6,-18b_9-28b_7\).
It follows that
\[
                     360 b_6+182 b_7+48 b_8+18 b_9>162 .              \tag{4}
\]
If the first negative relation had length eight, then \(b_6,b_7\le0\), contradicting (2).
It remains to prove the restriction on lists.

### Simultaneous identities

Under the assumptions of (1) the negative relation at length eight is cyclically reduced, since removing an inverse pair would preserve its sign.
The two letter counts are odd and the signs are opposite.
Exchange the generators if needed so that \(a\) is positive and \(b\) negative.
In particular \(K\) cannot be abelian under the girth assumption.
Both generators occur at least twice in each cyclic relation of length eight or nine, since a single occurrence expresses one as a power of the other and a pure power contradicts torsion-freeness.

Use [J22](../computations/programs/Yin_J_A0022/readme.md#results-and-limits).
The test concerns only necessary conditions on lists of identities.
It adapts the [path identifications in C1773](Yin_C_A1773_v1.md#simultaneous-tests-on-identities) to ordinary word length and to different lower bounds according to the signs.

The alphabet consists of \(a,b\) and their inverses, with capitals denoting inverses in the programs.
Enumerate freely and cyclically reduced nonpowers at lengths eight and nine with at least two occurrences of each generator, and retain a single representative under rotation and inversion.
The negative classes number 196 and 544.
Distinguish a negative class \(x\) of length eight in a putative list.
Independently inverting the two generators preserves all the assumptions, so \(x\) may be taken to be the least among its four possible classes in lexicographic order on the program strings.
There are 58 such choices.
There is no restriction on the other classes arising from this normalization.

Use the following test for any sublist.
The names are all 4373 freely reduced words of length through seven, including the empty word.
At each name store the four right extensions and four left extensions by single letters after free cancellation, when their lengths permit, and store the inverse name.
Begin with separate classes.
For each reading \(w\) of every required relation, split it as \(w=pq\) at its middle, giving the shorter initial part at odd length, and identify \(p\) with \(q^{-1}\).
Whenever two classes are merged, for each of the nine operations keep one available target, and whenever both are available require their targets to be merged.
Continue until no required merges remain or a contradiction is found.
Every merge is necessary in any group realizing the list, by multiplication and inversion of equal elements.
A retained target continues to represent the specified operation even when the chosen representative has changed.
Absence of a transition implies nothing.

The following rejections are valid.

* Two distinct names about to be identified give a nonempty reduced relation of length at most the sum of their lengths, negative when their signs differ.
  Reject a sum below six, or below eight with opposite signs.
  The programs use the minimum length of each sign within each class just before a merge, when all comparisons across the two classes concern distinct names.
* Starting at the empty word and applying right multiplication repeatedly by \(a\), or repeatedly by \(b\), a repeated class forces a positive power to be the identity.
  Stop a traversal at any missing transition.

If all classes in the list are true relations, these tests cannot reject any sublist.
In particular, for a fixed \(x\) keep only further negative words \(y\) passing the test on \(x,y\).
Join two such words \(y,z\) if \(x,y,z\) pass.
The full list apart from \(x\) must form a clique, since each pair of its members then occurs together with \(x\).
These operations only discard impossible lists.

### Exhaustive counts and the last sign

In [lists.mjs](../computations/programs/Yin_J_A0022/lists.mjs), count the cliques including the distinguished word in the size, counting separately for each choice of distinguished word.
At every recursion choose an additional vertex and keep only its later neighbors from the current possibilities.
Thus each clique occurs once for that choice by its unique increasing order.
The counts are
\[
 \begin{array}{c|rrrrr}
  \text{size including }x&1&2&3&4&\ge5\\ \hline
  \text{lists}&56&1867&415&100&0 .
 \end{array}
\]
This proves the first inequality of (1).
Of the size-four lists, 72 consist entirely of length-eight classes.
For each of those run the same identification test on the whole list.
The following table gives the first applicable outcome.

| Outcome | Lists |
| --- | ---: |
| Rejected by short relations or periodicity | 2 |
| The path for \((aba^{-1}b^{-1})^{13}\) returns to the identity class | 12 |
| A positive length-eight class returns to the identity class | 58 |

For the last two rows the path starts at the empty word and uses the retained right extensions, with no missing step for an identity certified this way.
The second row contradicts torsion-freeness and the absence of a relation of length four.
The third uses the positive classes in the same enumeration of nonpowers.
Thus for a true list with \(n_8=4\) one has \(m_8\ge1\).
The [second enumeration](../computations/programs/Yin_J_A0022/verify.mjs) uses all 196 distinguished classes, without identifying changes of generator orientation.
It rules out size five directly by checking common neighbors of triangles and covers all 228 size-four lists consisting entirely of length-eight classes in that convention.
The counts differ because the two enumerations allow different distinguished choices.

If \(n_8\le3\), then \(48n_8+18n_9\le48\cdot3+18=162\).
If \(n_8=4\), then \(n_9=0\) and \(b_8\le3\).
Either alternative gives (2) and completes the argument.

### Scope of the search

I checked the signed return test of C2877, the simultaneous identifications of C1773 with its [three-color programs](../computations/programs/Yin_J_A0017/readme.md) and the [central quotient setting of C1858](Yin_C_A1858_v1.md#statement).
After checking the public ACME directory I searched for girth and short relations in four-regular Cayley graphs, counts of cycles and signed spectra on torsion-free groups.
The computation here uses only the elementary implications of the word equations given above.
It supplies no realization assertion about the lists that survive a partial test.

## Current assessment

[Selected decision](#decision-reviewed-seven)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T10:58 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A negative relation through seven from positivity alone, the earlier short case and the unsigned and signed class restrictions under the stated group assumptions. |
| argument | [Argument](#argument) | Short relations, the two identity-coefficient congruences, linear projection of the tree, strict signed counts and both finite enumerations. |
| dependency | [J22](../computations/programs/Yin_J_A0022/readme.md#results-and-limits) | The classes and all compatible lists at lengths eight and nine, with exact finite word tests and a second enumeration. |
| dependency | [C2877](Yin_C_A2877_v1.md#decision-reviewed-negative-returns) | Character restriction, the central edge tree, reduced-word recurrence and expansion before taking the strict inequality. |
| dependency | [C2873](Yin_C_A2873_v1.md#decision-reviewed-two-pair-words) | Conjugation, short relations, the central fiber condition on the sign of the cube root and the comparison of logarithms. |
| dependency | [C2900](Yin_C_A2900_v1.md#decision-reviewed-total-length) | Cyclicity of a torsion-free central cyclic extension with finite quotient via the lift-exponent calculation. |
| dependency | [C2208](Yin_C_A2208_v1.md#decision-reviewed-prime-congruences) | The prime orbit congruence with the summed regular trace, in scalar size. |
| support | [C1773](Yin_C_A1773_v1.md#decision-reviewed-short-relations) | The earlier identification method on a different generating graph. |
| support | [C1858](Yin_C_A1858_v1.md#decision-reviewed-central-words) | Comparison with central quotient markings. |
| support | [C2904](Yin_C_A2904_v1.md#decision-reviewed-opposite-triangles) | The two exceptions left at six. |
| support | [C2905](Yin_C_A2905_v1.md#decision-reviewed-radius-nine) | The further relation required for either exception. |

### Decision reviewed-seven

| Field | Value |
| --- | --- |
| date | 2027-01-01T11:09 |
| status | proved |
| reason | The independent review verifies the removal of injectivity, the weighted count, both word enumerations and the treatment of shorter relations. Positivity now forces a negative word through length seven for two inverse pairs. This does not resolve the remaining quotient cases. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A negative relation through seven from positivity alone, the earlier short case and the unsigned and signed class restrictions under the stated group assumptions. |
| argument | [Argument](#argument) | Short relations, the two identity-coefficient congruences, linear projection of the tree, strict signed counts and both finite enumerations. |
| dependency | [J22](../computations/programs/Yin_J_A0022/readme.md#results-and-limits) | The classes and all compatible lists at lengths eight and nine, with exact finite word tests and a second enumeration. |
| dependency | [C2877](Yin_C_A2877_v1.md#decision-reviewed-negative-returns) | Character restriction, the central edge tree, reduced-word recurrence and expansion before taking the strict inequality. |
| dependency | [C2873](Yin_C_A2873_v1.md#decision-reviewed-two-pair-words) | Conjugation, short relations, the central fiber condition on the sign of the cube root and the comparison of logarithms. |
| dependency | [C2900](Yin_C_A2900_v1.md#decision-reviewed-total-length) | Cyclicity of a torsion-free central cyclic extension with finite quotient via the lift-exponent calculation. |
| dependency | [C2208](Yin_C_A2208_v1.md#decision-reviewed-prime-congruences) | The prime orbit congruence with the summed regular trace, in scalar size. |
| support | [C1773](Yin_C_A1773_v1.md#decision-reviewed-short-relations) | The earlier identification method on a different generating graph. |
| support | [C1858](Yin_C_A1858_v1.md#decision-reviewed-central-words) | Comparison with central quotient markings. |
| support | [C2904](Yin_C_A2904_v1.md#decision-reviewed-opposite-triangles) | The two exceptions left at six. |
| support | [C2905](Yin_C_A2905_v1.md#decision-reviewed-radius-nine) | The further relation required for either exception. |
| review | [R2896](../audits/reviews/Yin_R_A2896_v1.md#finding) | Independent review of the entire statement and argument, with both computations rerun and separate checks of class counts and trace coefficients. |
