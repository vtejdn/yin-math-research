---
author: Yin
---

# Uniform determinant bounds from two letters and a monomial commutative determinant

On 16 December 2026 UTC I investigated the [generator bounds of S49](../strategies/Yin_S_A0049.md#current-question-and-mechanism) for [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0004](../tasks/Yin_T_A0004_v1.md#contract).
One may test a constant depending on the group and marking, in a class of two-generator groups with prescribed word problem degree.
The resulting bound, if true throughout that class, is uniform over all groups in the original question and independent of the sizes of the integer coefficients.
We also give a test inside a fixed finitely presented group, where the pair of elements is allowed to vary.

## Statement

Choose one of two classes \(\mathcal G\), all discrete groups or all torsion-free discrete groups.
Use left convolution and the sum of the group traces on matrix diagonals.
Write \(\mathcal P\) for the logarithm integrated over the positive singular values, omitting zero with \(\mathcal P(0)=0\).
A matrix is boundedly invertible if it has a bounded inverse on the regular Hilbert space.
For a finite symmetric marking \(S\) use the pencils \(A_0+\sum_{s\in S}A_s s\) of size \(k\ge1\) with arbitrary \(A_s,A_0\in M_k(\mathbb Z)\).
Only the displayed elements need be considered as generators since restriction to their subgroup preserves regular spectral measures.

For elements \(x,y\), define the restricted tests of size \(k\) by
\[
     M(x,y)=A+xP+yQ,\qquad
     \det(A+XP+YQ)=\pm X^iY^j\quad(i,j\ge0),                        \tag{1}
\]
where \(X,Y\) are commuting indeterminates, \(A\in M_k(\mathbb Z)\), and \(P,Q\) are diagonal projections with disjoint supports.
Require \(M(x,y)\) to be boundedly invertible.
Let \(V\) be [\(V_{\rm all}\) or \(V_*\) of C561](Yin_C_A0561_v1.md#the-two-universal-groups) respectively.

The following are equivalent.
All constants are finite and nonnegative and may change between assertions.

1. For each finitely generated group in \(\mathcal G\) and each finite symmetric generating set \(S\), all pencils on \(S\) satisfy \(\mathcal P\ge-C_{G,S}k\).
2. For every ordered generating pair \(x,y\) of a group in \(\mathcal G\) with word problem of Turing degree \(0'\) and **no nontrivial finite-dimensional linear representation over any field**, the tests (1) satisfy \(\mathcal P\ge-C_{G,x,y}k\).
3. All pencils on \(x,x^{-1},y,y^{-1}\) for all pairs in all groups in \(\mathcal G\) satisfy \(\mathcal P\ge-Ck\) with one constant.
4. The tests (1) on all pairs of elements in the single finitely presented \(V\) satisfy \(\mathcal P\ge-Ck\) with one constant.
   In the torsion-free case there is another equivalent test, using just the pairs
   \[
                      b,\ s^{-l}bs^l\quad(l>0\text{ odd})
   \]
   in the fixed \(U\) of [C413](Yin_C_A0413_v1.md#two-elements-of-a-finitely-presented-group), with one constant for all \(l\).
5. For any rectangular matrix \(T\) over any \(\mathbb ZG\) in the class, consider any finite linear computation using integer scalar matrices and single-coordinate translations by elements of \(G\).
   If distinct nonidentity labels are used \(n_1,\ldots,n_m>0\) times, \(n=\sum_i n_i\), then with one constant
   \[
                      \mathcal P(T)\ge
                        -C\sum_{i=1}^m n_i\log_2(2n/n_i).           \tag{2}
   \]
   Use zero on the right for an empty list.

In particular these conditions imply, with a uniform constant, the lower bound
\[
                \mathcal P(T)\ge -C\,c\log_2(2c)                    \tag{3}
\]
when the bipartite support graph has total cycle rank \(c\ge1\), and nonnegativity for \(c=0\).
The [support graph of C266](Yin_C_A0266_v1.md#statement) uses one edge for each nonzero coefficient at one group element of one entry, regardless of its size.
Thus (3) gives a coefficient-independent bound at bounded support size, and in particular the complexity and individual bounds of A0006.
We have not deduced any of 1–5 from individual determinant class.

A separate equivalence concerns a linear bound in \(\|T\|_{\ell^1}\), the sum of absolute coefficients over all entries and labels.
For either class, the bound \(\mathcal P(T)\ge-C\|T\|_{\ell^1}\) for all integral square matrices throughout the class is equivalent to a bound \(-C'k\) only for **boundedly invertible** integral matrices of size \(k\) over the fixed \(V\) with unimodular augmentation and sum of absolute coefficients at most three in each row and column.
This last test permits arbitrary group labels.

## Making the augmentation unimodular

Let \(B\) be any integral square matrix of size \(k\) over \(G\).
Use the fixed two-generator torsion-free group \(\Gamma\) and the positive integral two-square matrix \(S_0\) denoted by \(S\) in [C560 (2)](Yin_C_A0560_v1.md#a-relator-matrix-with-unimodular-augmentation).
It has regular rank one, augmentation \(I_2\) and finite \(\mathcal P(S_0)\).
Over \(G\times\Gamma\) form
\[
           L=\begin{pmatrix}
                    B\otimes I_2&I_k\otimes S_0\\
                    I_k\otimes S_0&0
             \end{pmatrix}.
\]
Its augmentation is unimodular by exchanging block columns.
The exact identities are
\[
 \begin{split}
         \mathcal P(L)&=\mathcal P(B)+2k\mathcal P(S_0),\\
         \|L\|_{\ell^1}&=2\|B\|_{\ell^1}+2k\|S_0\|_{\ell^1}.        \tag{4}
 \end{split}
\]
Indeed the support of \(S_0\) and its complement reduce all the blocks.
On the complement of trace one the upper block contributes exactly \(\mathcal P(B)\) by the product trace, and the other block vanishes.
On the support of trace one exchange block columns.
The triangular matrix then has two injective diagonal blocks \(I_k\otimes S_0\) on that support, hence is injective there.
The [bounded triangular formula](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) gives the second term in (4).
In particular no logarithm of the scalar coefficient norm of \(B\) is lost.

The [boundedly invertible approximation of C773](Yin_C_A0773_v1.md#statement) preserves unimodularity of the augmentation with the following change.
In its [free letter estimate](Yin_C_A0773_v1.md#a-lower-norm-estimate-using-free-letters) replace each \(w_{ij}\) by \(w_{ij}-w'_{ij}\), using distinct free generators for all entries of both lists.
For a projection of trace \(d\), the lower bound in (3) there becomes
\[
                          \sqrt{2r-1}-\sqrt{2d}.                    \tag{5}
\]
In fact the creation parts have mutually orthogonal ranges, so the lower bound on \(C^*C\) is \((2r-1)I\), counting the \(2r\) terms in each column.
The mixed terms of \(D^*PD\) vanish as before, and each diagonal upper bound is \(2d\).
In the [chain of C773](Yin_C_A0773_v1.md#closing-one-end-of-a-chain), take \(r=\lfloor d\rfloor+3\) as there, with \(d\) the amplified nullity.
A cut of trace less than \(r-1\) still has a positive lower bound in (5).
On the kernel the bound is at least \(1/(\sqrt{2r-1}+\sqrt{2d})\).
The added matrix now has norm at most \(2\sqrt{rb}\) for \(b\) columns.
These are exactly the two estimates needed for the vanishing errors in [C773 (6)–(8)](Yin_C_A0773_v1.md#the-lower-and-upper-logarithms).
The number of free generators doubles and total word length is still \(O_a(N^4)\) in its [linearization](Yin_C_A0773_v1.md#linearization-and-the-coefficient-count).
The limits (1) and (2) of C773 are unchanged.

If the input has unimodular augmentation, the self-adjoint dilation and then the triangular chain \(F\) in that proof have unimodular augmentation.
The added rows augment to zero.
Thus the Schur complement at the negative identity in its final square matrix augments to the Gram matrix of a unimodular matrix.
The last unit triangular linearization preserves unimodularity.
Applied to \(L\), this gives boundedly invertible pencils over
\[
                       (G\times\Gamma)*F(u,v)
\]
with unimodular augmentation and logarithms per coordinate tending to
\[
                     \frac{\mathcal P(B)}{4k}
                              +\frac{\mathcal P(S_0)}2.             \tag{6}
\]
The new letters beyond the labels of \(B\) and their inverses are \(u,v\), the fixed words in the generators of \(\Gamma\) occurring in \(S_0\), and inverses of these letters.
In particular when the original number of labels is bounded, the new number and the needed word lengths in the enlarged marking are bounded independently of \(k,B\).

## Two generators and a scalar determinant

We recall the coding of [C447](Yin_C_A0447_v1.md#making-the-groups-available-at-prescribed-distances).
For a group \(H\) generated by an ordered list \(h_1,\ldots,h_m\), take an HNN extension of \(H*F(a,x)\) with stable letter \(y\) sending by conjugation
\[
         x\mapsto a,\qquad a^{-j}xa^j\mapsto h_j x^{-j}a x^j
                          \quad(1\le j\le m).
\]
Projection to \(F(a,x)\) shows that both lists freely generate their subgroups.
The normal form gives an embedding, preserving torsion-freeness when imposed.
The new group is generated by \(x,y\), since
\[
       a=y^{-1}xy,\qquad
       h_j=y^{-1}a^{-j}xa^j y\,x^{-j}a^{-1}x^j .                    \tag{7}
\]
The words for \(h_j\) have zero exponent sum in **both** variables after the substitution for \(a\).
The word problem degree is preserved by the membership and rewriting procedures in C447 and [C413](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words).
For finite \(m\) finite and recursive presentations are preserved by the displayed presentation.

If needed, next embed this two-generator group into the [two-generator overgroup of C561](Yin_C_A0561_v1.md#statement), which has no nontrivial finite-dimensional linear representations over any field.
This preserves the word problem degree, torsion-freeness and the presentation properties just used.
The words for the two old generators have bounded length independent of the group.
A substitution of words for the two letters in (7) keeps both total exponent sums zero.

Consider now a boundedly invertible pencil with unimodular augmentation on a list of at most \(m'\) labels, each replaced by one of these balanced words of length at most \(D\), in a pair of generators.
Use the [equations in C413](Yin_C_A0413_v1.md#a-fixed-linear-pencil) in blocks of the size \(q\) of the pencil.
Compute each word only once on the full input, then combine the outputs with the original scalar coefficient matrices.
At each step make a fresh copy of the source and use a fresh output.
For a positive occurrence impose \(x\,\mathrm{source}-\mathrm{output}=0\), and for a negative one \(x\,\mathrm{output}-\mathrm{source}=0\), with the corresponding equations for \(y\).
All variable terms are on distinct rows and columns with coefficient \(+1\), giving (1) after permutations.
The size is at most \((1+2m'D)q\).
The auxiliary pivot is triangular with diagonal signs and group elements up to sign.
Thus the result is boundedly invertible and has the same logarithm by [bounded multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) and triangularity.
For commuting variables, eliminate over the Laurent ring.
The Schur complement is the original augmentation because each substituted word is balanced.
The auxiliary determinant is a signed monomial with nonnegative exponents, proving the scalar identity in (1).

## Passing from the fixed groups to all pairs

Condition 3 implies 4, including its orbit version.
Conversely first take an arbitrary pair generating a finitely presented group in the unrestricted class, or a recursively presented group in the torsion-free class, with presentations on the given pair.
For a square pencil \(B\) on the pair and inverses, apply (4)–(7) and the preceding linearization.
The groups in (6) have the corresponding presentation property and belong to the class.
The final pair group embeds in \(V\) by [C561](Yin_C_A0561_v1.md#the-two-universal-groups).
Left convolution on right cosets gives copies of the subgroup operator, preserving bounded invertibility and the logarithms.
The size factor in the preceding paragraph is an absolute constant for this construction.
Hence 4 bounds (6) below by a fixed constant and gives 3 on the specified presented pairs.

For the orbit version, in the torsion-free case take the two-generator recursively presented group obtained from (7) as a marking in [C413](Yin_C_A0413_v1.md#an-orbit-with-prescribed-odd-distances).
Its two generators occur as the fixed words \(w_1,w_2\) in the required pair \(b,s^{-l}bs^l\).
Make this additional substitution **before** linearization.
The words representing the original letters remain balanced, and the factor in size is still uniformly bounded.

Finally both classes of presented pairs used here are dense in the corresponding marked spaces.
Given a finite pattern of true word equalities and inequalities, take the group with those equalities as relators in the unrestricted case, and its universal torsion-free quotient in the other case.
The latter has a recursive presentation by [C413](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words).
In either case the map onto the given marked group ensures that the specified inequalities also hold in the constructed group.
For each fixed pencil, moments of its Gram matrix converge and its norm is uniformly bounded by the coefficient count.
The [upper semicontinuity in C641](Yin_C_A0641_v1.md#singular-limits) passes the common lower bound to the limit including at zero atoms.
Thus 4 implies 3.
We used density only after returning to the original pencil, so the approximating pairs need no stability of bounded invertibility.

## A single group when uniformity fails

Clearly 1 implies 2.
Suppose 3 fails.
For each \(j\ge1\) find a two-marked group \(H_j\) in the chosen class and a pencil \(B_j\) of size \(k_j\) on the pair and inverses with
\[
                       \mathcal P(B_j)<-j^3 k_j.                    \tag{8}
\]
These choices can be made with word problems uniformly computable in \(0'\), the ordinary halting problem.
Indeed the [rational polynomial tests of C466](Yin_C_A0466_v1.md#a-rational-logarithm-approximation) decrease in trace to twice the omitted-zero logarithm, so strict violation is witnessed by a computably recognizable finite word pattern together with the pencil and the polynomial index.
Test whether a finite pattern is realizable by using the presented groups of the previous paragraph.
It suffices to decide the required inequalities in those groups, which \(0'\) does by enumerability of the word equalities.
Searching with this oracle terminates for each \(j\) under the failure assumption.
We take the presented realization, whose word problem is uniformly decidable with that oracle once the finite presentation data for the construction are given.

Form the free product of the \(H_j\), also including for each \(j\) a cyclic group on \(z_j\) that is trivial for \(j\in0'\) and infinite otherwise, using positive integer indices for the halting problem.
Interleave the two letters of \(H_j\) and \(z_j\) at indices \(3j-2,3j-1,3j\) of a countable marking.
The word problem in this marking has degree exactly \(0'\), by free product reduction and the tests \(z_j=1\).
Use (7) for all indices at once, obtaining a group \(K\) generated by \(x,y\).
The two lists are free on every finite sublist.
For completeness, membership in the first projected subgroup requires total \(a\)-exponent zero and each run of \(x\) in the reduced word at nonpositive prefix \(a\)-exponent.
The index is minus that exponent, including zero.
Collecting the runs writes the word in the indicated basis.
The second projected test exchanges \(x,a\).
In the base free product lift the recovered projected word and compare with the given word by its word problem.
Projection is one-to-one on each associated subgroup, so this test decides membership and supplies the rewriting.
Britton reduction therefore shows \(K\) still has degree \(0'\), the reverse reduction following from (7).

The letters of \(H_j\) now have length \(O(j)\) by (7).
If \(K\) had a finite linear pencil bound on \(x,y\) and their inverses, [C769 (1)–(3)](Yin_C_A0769_v1.md#statement) would give \(\mathcal P(B_j)\ge-O(jk_j)\), contradicting (8).
Thus there are pencils on this single fixed pair and inverses with arbitrarily large loss per coordinate.

Repeat the construction (4)–(7) on \(K\), adjoining the overgroup of C561 as well.
The word problem of the fixed finitely presented \(\Gamma\) is decidable in \(0'\) by enumerability of its word equalities.
The direct product and the free product in (6) retain degree \(0'\) by the inclusion of \(K\) and the elementary normal forms.
All the constructions use the same marked groups for every pencil on \(K\).
For each such pencil we can take the limit in (6) before changing to the next one.
The uniform size factor of the last linearization therefore contradicts 2 in one group with one pair.
This proves \(2\Rightarrow3\).

## Counting the translations

Assume 3.
First, pencils on four generators and their inverses have a uniform bound by (7) and C769 applied on the resulting pair.
The finite list of substituted words is fixed.
For the computation in 5, order the labels \(g_i\) by decreasing \(n_i\).
Choose distinct words without inverse letters, allowing the empty word, \(w_i\) in two letters \(a,b\) of length at most \(1+\log_2 i\), for instance by deleting the leading digit of the binary expression of \(i\).
In \(G*F(a,b,c)\) the conjugates \(u_i=w_i c w_i^{-1}\) freely generate by reduction between successive powers of \(c\).
The list \(g_i u_i\) is free by projection to \(F(a,b,c)\).
Use an HNN extension sending \(u_i\) to \(g_i u_i\) by \(t^{-1}u_i t\).
Again the base embeds and torsion-freeness passes, by [HNN normal form and the tree argument in C413](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words).
Each label now belongs to the subgroup generated by \(a,b,c,t\) and has a word there of length at most \(8+4\log_2 i\).
Since \(i n_i\le n\), computing these words one letter at a time and applying C769 on this subgroup gives (2).
An empty list uses only a scalar integer matrix, whose product of nonzero squared singular values is a positive integer by the characteristic polynomial of its Gram matrix.

Conversely a \(k\)-square pencil with \(m\) nonidentity labels can be computed with \(k\) translations for each label and otherwise scalar operations.
Thus (2) implies 1, with a constant at most \(C m\log_2(2m)\) for \(m>0\).
This completes the equivalence.

For (3), multiply individual rows and columns by group unitaries to set every label along a spanning forest to the identity, as in [C266](Yin_C_A0266_v1.md#statement).
Choose the multipliers successively from a root in each component.
These operations preserve singular measures.
There remain at most \(c\) occurrences of nonidentity labels, each requiring just one translation with all scalar additions and coefficients free.
This proves (3) by (2).
Since \(c\le\|T\|_{\ell^1}\), the asserted consequences follow.

## The separate linear coefficient bound

A bound linear in coefficient count implies the restricted bound on \(V\) immediately.
Conversely take an integral matrix \(B\) on any presented marking of the specified type, now of any finite length.
The boundedly invertible approximants in (6) have coefficient counts divided by size bounded in upper limit by
\[
                   \frac{\|B\|_{\ell^1}}{2k}
                           +\frac{\|S_0\|_{\ell^1}}2+2
\]
by (4) and the modified C773 construction.
They are over a group embedding in \(V\).
Apply the [three-term linearization of C773](Yin_C_A0773_v1.md#three-terms-per-row-and-column) to each.
The auxiliary pivot is unit triangular, so unimodular augmentation is preserved.
The size is at most five times the coefficient count.
The proposed test on \(V\) bounds (6) below by minus \(5C'\) times the last display.
It follows that \(\mathcal P(B)\ge-C_1(\|B\|_{\ell^1}+k)\) with an absolute choice of \(C_1\) depending only on \(C'\) and the fixed \(S_0\).

For any nonzero input, remove zero rows and columns and pad back only to a square of size at most the coefficient count, preserving the positive singular spectrum.
Pass from presented markings to arbitrary markings as before, retaining the distinctness of the finitely many labels of the given input in the finite patterns.
This keeps the coefficient count unchanged.
It proves the separate linear assertion, with zero again immediate.

## Current assessment

[Selected decision](#decision-reviewed-uniform-tests)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T12:04 |
| status | open |
| reason | Check the augmentation and exact additive term, the uniformity of the substitutions, the ordered limits through bounded inverses and the quantifier change using the halting problem. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence 1–5, (1)–(3), both group classes, the orbit test and the separate coefficient bound. |
| argument | [Augmentation](#making-the-augmentation-unimodular) | Formula (4), the two lists of free letters, the unimodular approximation and (5)–(6). |
| argument | [Two generators](#two-generators-and-a-scalar-determinant) | Degrees, exponent sums, invertibility, size and scalar determinant. |
| argument | [Universal groups](#passing-from-the-fixed-groups-to-all-pairs) | Fixed groups, the orbit, and the order of the two limiting procedures. |
| argument | [Single obstruction](#a-single-group-when-uniformity-fails) | Finite tests for (8), degree, simultaneous coding, all inverses and the implication from 2. |
| argument | [Translations](#counting-the-translations) | Weighted count, converse and support graph. |
| argument | [Coefficient count](#the-separate-linear-coefficient-bound) | Three-term linearization preserving unimodularity and passage to all markings. |
| dependency | [C560](Yin_C_A0560_v1.md#a-relator-matrix-with-unimodular-augmentation) | Fixed torsion-free group and rank-one integral matrix with identity augmentation and finite logarithm. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Upper triangular logarithms on reducing supports and on auxiliary blocks. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Determinants under invertible elimination. |
| dependency | [C773](Yin_C_A0773_v1.md#statement) | Boundedly invertible approximation, its chain and logarithmic estimates and the three-term construction with a linear size bound. |
| dependency | [C447](Yin_C_A0447_v1.md#making-the-groups-available-at-prescribed-distances) | Two-generator encoding for finite lists and its word problem. |
| dependency | [C413](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words) | Normal forms and word tests, recursive quotients, the [odd orbit](Yin_C_A0413_v1.md#an-orbit-with-prescribed-odd-distances) and [linearization](Yin_C_A0413_v1.md#a-fixed-linear-pencil). |
| dependency | [C561](Yin_C_A0561_v1.md#statement) | Two-generator embedding with fixed words and preservation of degree, and [the universal groups](Yin_C_A0561_v1.md#the-two-universal-groups). |
| dependency | [C641](Yin_C_A0641_v1.md#singular-limits) | Upper semicontinuity for each fixed original pencil. |
| dependency | [C466](Yin_C_A0466_v1.md#a-rational-logarithm-approximation) | Rational upper approximations and finite word tests for strict failure. |
| dependency | [C769](Yin_C_A0769_v1.md#statement) | Estimate by computation cost for a symmetric marking with fixed linear bound. |
| support | [C266](Yin_C_A0266_v1.md#statement) | Bipartite support graph and normalization by a spanning tree. |

### Decision reviewed-uniform-tests

| Field | Value |
| --- | --- |
| date | 2026-12-16T12:12 |
| status | proved |
| reason | The two trace corners give the claimed fixed offset even at infinite loss. The free rows have zero augmentation and the two-letter substitution has uniformly bounded length where the proof needs it. The oracle construction obtains the contradiction on one marked group, and the two counting arguments use different classes of tests. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence 1–5, (1)–(3), both group classes, the orbit test and the separate coefficient bound. |
| argument | [Augmentation](#making-the-augmentation-unimodular) | Formula (4), the two lists of free letters, the unimodular approximation and (5)–(6). |
| argument | [Two generators](#two-generators-and-a-scalar-determinant) | Degrees, exponent sums, invertibility, size and scalar determinant. |
| argument | [Universal groups](#passing-from-the-fixed-groups-to-all-pairs) | Fixed groups, the orbit, and the order of the two limiting procedures. |
| argument | [Single obstruction](#a-single-group-when-uniformity-fails) | Finite tests for (8), degree, simultaneous coding, all inverses and the implication from 2. |
| argument | [Translations](#counting-the-translations) | Weighted count, converse and support graph. |
| argument | [Coefficient count](#the-separate-linear-coefficient-bound) | Three-term linearization preserving unimodularity and passage to all markings. |
| dependency | [C560](Yin_C_A0560_v1.md#a-relator-matrix-with-unimodular-augmentation) | Fixed torsion-free group and rank-one integral matrix with identity augmentation and finite logarithm. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Upper triangular logarithms on reducing supports and on auxiliary blocks. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Determinants under invertible elimination. |
| dependency | [C773](Yin_C_A0773_v1.md#statement) | Boundedly invertible approximation, its chain and logarithmic estimates and the three-term construction with a linear size bound. |
| dependency | [C447](Yin_C_A0447_v1.md#making-the-groups-available-at-prescribed-distances) | Two-generator encoding for finite lists and its word problem. |
| dependency | [C413](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words) | Normal forms and word tests, recursive quotients, the [odd orbit](Yin_C_A0413_v1.md#an-orbit-with-prescribed-odd-distances) and [linearization](Yin_C_A0413_v1.md#a-fixed-linear-pencil). |
| dependency | [C561](Yin_C_A0561_v1.md#statement) | Two-generator embedding with fixed words and preservation of degree, and [the universal groups](Yin_C_A0561_v1.md#the-two-universal-groups). |
| dependency | [C641](Yin_C_A0641_v1.md#singular-limits) | Upper semicontinuity for each fixed original pencil. |
| dependency | [C466](Yin_C_A0466_v1.md#a-rational-logarithm-approximation) | Rational upper approximations and finite word tests for strict failure. |
| dependency | [C769](Yin_C_A0769_v1.md#statement) | Estimate by computation cost for a symmetric marking with fixed linear bound. |
| support | [C266](Yin_C_A0266_v1.md#statement) | Bipartite support graph and normalization by a spanning tree. |
| review | [R726](../audits/reviews/Yin_R_A0726_v1.md#finding) | Independent review of all equivalences in both classes, the orbit variant, coefficient counts, dependencies and limits of the conclusions. |
