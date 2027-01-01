---
author: Yin
---

# A universal torsion-free group with two generators forced to the identity by finite matrix tests

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), I examined on 1 January 2027 UTC the obstruction that remains after the cancellation of lattice costs in C2962.
The construction replaces the two commutators in [C561](Yin_C_A0561_v1.md#the-two-lists) by elements that disappear in two types of matrix ultraproduct.
It gives a single presentation that applies to all word matrices, independently of their size, precision and integer coefficients.
The comparison constants for individual matrices may depend on their words and coefficients.

## Statement

### A single presentation

There is a finitely presented torsion-free group
\[
                       V=\langle a,b\mid R_1,\ldots,R_h\rangle
\]
with all the following properties.

1. \(V\) contains every countably generated recursively presentable torsion-free group.
   There are fixed words \(u_1,u_2\) in \(a,b\) such that every torsion-free group \(Q\) with an ordered generating pair embeds in a torsion-free quotient \(V_Q\) of \(V\), with that pair represented by the images of \(u_1,u_2\).
   The quotient is obtained by adding the relations of \(Q\) on this pair of words.
   In particular finite and recursive presentations are preserved.
2. Every homomorphism of \(V\) into the unitary group of a tracial matrix ultraproduct is trivial.
   For every pair of unitary matrices \(A,B\) of common size \(d\) and every nondecreasing concave \(f:[0,\infty)\to[0,\infty)\) with finite values and \(f(0)=0\),
   \[
        \tau f(|A-I|^2)+\tau f(|B-I|^2)
                  \le C\sum_j \tau f(|R_j(A,B)-I|^2),                \tag{1}
   \]
   with one finite \(C\) and \(\tau=d^{-1}\operatorname{Tr}\).
   The same holds with the independent projective costs of C2963, after enlarging \(C\).
   This includes rank, and the same constant works for every normalized Schatten cost to its power \(0<p\le2\).
3. For each fixed characteristic \(p\), zero allowed, the following holds for all fields of that characteristic.
   For arbitrary **invertible** matrices \(A,B\) of size \(d\), use \(r(X)=d^{-1}\operatorname{rank}X\).
   Then
   \[
                r(A-I)+r(B-I)
                      \le C_p\sum_j r(R_j(A,B)-I).                   \tag{2}
   \]
   In particular every homomorphism into a metric ultraproduct of such general linear groups for normalized rank distance is trivial.
   No uniformity in positive characteristic is asserted for (2).

All these matrix estimates use just the displayed fixed relators, also for every quotient \(V_Q\).
On \(V\) itself the regular representation satisfies the relators exactly, while \(a,b\) each differ from the identity by an injective operator.
Every homomorphism from \(V\) or any of its quotients to a hyperlinear group is trivial.

### Uniform tests with words of unbounded length

For every finite nonempty subset of \(V\setminus\{e\}\) there is a finite multiplication table in \(V\) containing it, with a constant bounding the sum of its elements' squared normalized Hilbert–Schmidt distances to \(I\) by the sum of the squared multiplication errors times that constant.
More precisely, one tests those distances on the prescribed subset, using any assignment of unitaries to the labels with \(e\) assigned \(I\), and the bound is independent of dimension.
One may use a fixed table for an arbitrary fixed finite list of words in \(a,b\).
The estimate for that list survives mapping the whole table into any quotient, with repeated labels assigned the same value.
The analogous assertion holds for (1) with all \(f\) and for (2) at each characteristic.

For every fixed complex rectangular word matrix \(P\) in \(a,b\), on ordinary unitary inputs its regularized log singular lists satisfy [C2963 (4)](Yin_C_A2963_v1.md#word-matrices) against the constant matrix \(P(1,1)\), at every positive shift.
The presentation is fixed even for the tests of the two lower bounds of A0006.
In particular for **any** square integral word matrix \(Y\) on \(s\) letters,
\[
           \inf_{G\ \mathrm{torsion\text{-}free},\ g\in G^s}
                   \mathcal P_G(Y(g))
              =\inf_{v\in V^s}\mathcal P_V(Y(v)),                    \tag{3}
\]
where \(\mathcal P\) uses the regular trace summed on matrix diagonals and omits the zero singular values.
The right side concerns arbitrary marks in \(V\).
We make no assertion about attainment.
Individual finiteness on \(V\) suffices for the finitely presented torsion-free class.
For arbitrary torsion-free groups it suffices to test individual finiteness on torsion-free quotients of \(V\).

## Argument

### Combining two infinite-order elements

Let \(U\) be the universal group in [C413](Yin_C_A0413_v1.md#two-elements-of-a-finitely-presented-group).
By [C2485](Yin_C_A2485_v1.md#consequences-for-groups) it contains a single infinite-order element \(z\) killed in normalized rank ultraproducts over each fixed field.
We use its construction more precisely.
For characteristic zero take the group of C2485 at two, and for characteristic \(p>0\) the one at \(p\).
Each is embedded in \(U\) with its marked central element conjugate to \(z\) there.
For arbitrary fields of the indicated characteristic the [finite rank inequality of C2485](Yin_C_A2485_v1.md#a-finite-rank-inequality) holds on its fixed supports.

For the other obstruction use [Zeng, arXiv v2, Proposition 3.4, p. 5](../literature/pdf/Zen26.pdf#page=5).
I checked the statement and proof, including the pair on pp. 4–5 and the normalization of the tracial matrix ultraproduct and the relative commutant theorem on p. 3, against the [existing inspection](../audits/literature/Zen26/Yin_U001.md#the-two-non-hyperlinear-groups).
I accept Proposition 3.4 for the indicated group and word.
I did not re-audit the original spectral gap and normalization theorems it uses.

In detail, for the pair \(H_0\le\Gamma_0\) of Propositions 3.1 and 3.3 take
\[
           E=\left(\bigoplus_{\Gamma_0/H_0}\mathbb Z\right)
                                                 \rtimes\Gamma_0,
            \qquad w=[r,t a_0 t^{-1}],
\]
where \(a_0\) is the identity coset lamp and \(r,t\) are the elements of (3.2) there.
This group is finitely generated and torsion-free.
The two cosets \(rtH_0,tH_0\) are distinct, so the word is a difference of two distinct unit lamps and has infinite order.
In any homomorphism to a tracial matrix ultraproduct unitary group the relative commutant of the image of \(H_0\) is normalized by the image of \(t\), as both groups are Kazhdan and \(H_0\) is infranormal.
Thus the conjugate of the lamp by \(t\) still commutes with the image of \(r\in H_0\).
This is exactly the killing statement in the proposition.

The group \(E\) is recursively presentable.
For the finite generating lists of \(\Gamma_0,H_0\), equality of words in \(\Gamma_0\) is decidable by the matrix and Laurent polynomial operations in [Zeng (3.1)](../literature/pdf/Zen26.pdf#page=4), using the explicit exponent substitution action.
Fix expressions for the subgroup generators in the larger list.
Enumerate the true relators of \(\Gamma_0\), require \(a_0\) to commute with the generators of \(H_0\), and require all conjugates of \(a_0\) by words of \(\Gamma_0\) to commute with each other.
This presents \(E\), since a coset lamp is well-defined by the first commutations, and the commuting lamps and the given group define the inverse homomorphism from the split extension.
No algorithm for testing membership in \(H_0\) is needed.

Hence \(E\) embeds in a second copy \(U'\) of the universal group.
Take
\[
                           P=U*_{z=w}U',\qquad h=z=w .
\]
This is an amalgam over the two infinite cyclic subgroups identified by their generators.
By the [normal form and tree argument of C561](Yin_C_A0561_v1.md#the-two-lists) both vertices embed and every finite-order element is conjugate into a vertex group.
Thus \(P\) is torsion-free and \(h\) has infinite order.
The two finite presentations and one identifying relation give a finite presentation.
By restriction, \(h\) is killed by all tracial matrix ultraproduct representations and retains the finite rank tests above.

### Two generators with a fixed input pair

Use the construction of [C561 (4)](Yin_C_A0561_v1.md#the-two-lists) with this \(P,h\) and a disjoint copy \(P',h'\).
For clarity we describe the changed lengths.
Choose a finite generating list \(z_1,\ldots,z_l\) of \(P\) without identity entries and the corresponding primed list.
For the ordered pair \(g_1,g_2\) of \(Q\), allowing trivial or repeated entries, put
\[
  (d_1,\ldots,d_m)=(z_1,\ldots,z_l,g_1h,g_2h),
                  \qquad m=l+2,\qquad M=m+l+4.
\]
Use vertex groups \((Q*P)*\langle a\rangle\) and \(P'*\langle b\rangle\) with infinite cyclic last factors.
All \(d_i\) have infinite order, using projection killing \(Q\) for the last two.
Identify the following free lists one row at a time,
\[
 \begin{array}{c|c|l}
        a^M & h' &\\
        h   & b^M &\\
        a^2 h a^{-1} & b^3 h' b^{-3} &\\
        a^3 h a^{-3} & b^2 h' b^{-1} &\\
        a^i d_{i-3}a^{-i}& b^i h'b^{-i}&4\le i\le m+3\\
        a^i h a^{-i}& b^i z'_{i-m-3}b^{-i}&m+4\le i\le m+l+3 .
 \end{array}                                                       \tag{4}
\]
Indeed each side has its pure power, one ordered pair of distinct residues \((2,1)\) and loops at all remaining residues apart from \(1,2\).
The freeness proof of C561 uses only this pattern and infinite order of the labels, both preserved here.
Specifically, in a reduced list word two neighboring labels from the first free factor can meet only for zero intervening pure power and matching end and start residues.
At a nonloop that would retrace an edge.
At a loop it merges a run of nonzero powers of one label in the same direction.
Thus after reduction a nonempty list word stays nontrivial.

The two vertex groups embed, and the result \(V_Q\) is torsion-free by the same tree argument.
The first two identities give \(h,h'\) in the two generators and the last two families give every vertex generator in them.
In particular the words for the last two \(d_i\) followed by \(h^{-1}\) give the required \(u_1,u_2\) independent of \(Q\).
Take \(V=V_{F_2}\) with the free marking.
This is finitely presented by the finite edge lists and the finite vertex presentations, eliminating all generators except \(a,b\).
Passing to \(Q\) just adds the indicated relators on \(u_1,u_2\) in that presentation.
The copy of \(U\) survives already in a vertex of \(V\).
The two generators \(a,b\) have infinite order by the vertex embeddings, proving the assertion on their regular actions by the infinite cyclic orbits.

### Quantitative bounds

In any tracial matrix ultraproduct representation both \(h,h'\) vanish.
The third and fourth rows of (4) then force \(a=b=e\).
The conclusion for homomorphisms into hyperlinear groups uses their embedding into such unitary groups, or the embedding of the countable image subgroup, with the [convention of C2439](Yin_C_A2439_v1.md#testing-a-word-by-matrix-limits).
Now [C2963](Yin_C_A2963_v1.md#words-and-singular-tails) with the entire group and this finite presentation gives (1) and the projective and matrix conclusions.

For (2) fix the characteristic and take the corresponding support lists at the two copies of \(h\) above.
Choose word representatives in \(a,b\) of each label, using one word per element and the empty word for the identity.
Each multiplication relation is an identity in \(V\), so its free word is a finite product of conjugates of the fixed presentation relators and their inverses.
For invertible matrices in any field use
\[
               r(CD-I)\le r(C-I)+r(D-I)
\]
by expanding the difference, with invariance of this cost under inversion and conjugation.
Therefore each normalized error rank on those lists is bounded by a fixed multiple of the right side sum in (2).
The difference between product and assigned product label has the same rank as that of the corresponding quotient from the identity.
By C2485 (1) both distinguished central elements satisfy the same bound on their rank distances from \(I\).
Use the words for the conjugations to \(h,h'\), accounting for their relations by the same normal closure argument.
Finally \(a,b\) belong to the normal closure of \(h,h'\) in \(V\) by (4).
This proves (2) with a constant depending only on the chosen finite word expressions for that characteristic.
It applies to all fields of that characteristic because the group words and the C2485 constant are independent of the field.
In a metric ultraproduct the fixed relator errors tend to zero along the ultrafilter, proving the claimed consequence.

### A table instead of relators

Include the actual group elements along every prefix of the relators and the chosen words, both generators with their inverses and the identity.
Test multiplication by the next letter for each prefix and each product of a generator with its inverse in that order.
Take the identity assigned exactly.
If desired use the full square of the finite label set by adjoining values for the resulting products.
Assigned inverse letters differ from the actual matrix inverses by the errors at the inverse products up to left multiplication by unitaries, or by invertibles for rank.
Induction on each prefix bounds the distance from its assigned value to evaluation as a word in the generator matrices by the sum of errors with multiplicities for ordinary normalized Hilbert–Schmidt distance or normalized rank.
After squaring the first bound, Cauchy–Schwarz costs at most the fixed number of terms.
For the concave costs, use [C2439 (5)](Yin_C_A2439_v1.md#common-bounds-and-group-quotients) on quotients of unitaries at every scale and then its [finite interpolation](Yin_C_A2439_v1.md#phases-concave-costs-and-finite-order).
This works because the cost between two unitaries is computed on their quotient from the identity and is invariant under multiplying both on either side by a unitary.
The generators are now controlled by (1) or (2) using the prefix bounds at the relators, and hence so are all fixed words by the product bounds again.
This controls the assigned values on the required subset.
Identifying labels in a quotient just restricts the allowed assignments, with multiplicities bounded by the original table.

### Passage to determinant tests

In [C561 (2)](Yin_C_A0561_v1.md#the-two-universal-groups) the density and upper semicontinuity argument for (3) needs only that the group used on the right is torsion-free and contains every finitely generated recursively presentable torsion-free group.
Both conditions hold for \(V\).
Indeed the finite lists of word tests are realized by the recursive torsion-free quotients of [C413](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words).
On a fixed word matrix each strict upper bound on the omitted log integral persists in a neighborhood specified by finitely many such tests by [C466 (2)](Yin_C_A0466_v1.md#a-rational-logarithm-approximation).
This proves (3), also for infimum minus infinity.

For individual finiteness, finitely presented torsion-free groups embed in \(V\).
In the general torsion-free case the support subgroup of any one matrix is finitely generated.
It embeds in a two-generator torsion-free group by [the single-pair construction of C1394](Yin_C_A1394_v1.md#pairs-of-generators-with-a-shared-center) with trivial designated central subgroup.
Use this group as \(Q\).
In either case the original law is retained by decomposition over right cosets, proving sufficiency.
No index bound or approximation rate for the regular determinant follows from (1)–(2).

## Current assessment

[Selected decision](#decision-reviewed-universal-matrix-tests)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T21:36 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | One finite presentation with trivial tracial matrix ultraproduct representations, bounds at all unitary scales and for invertibles at every fixed characteristic, universal embeddings and the infimum test for all torsion-free groups. |
| argument | [Argument](#argument) | Zeng's word and the universal rank obstruction in an amalgam, two free lists encoding every ordered pair, estimates on fixed tables and upper semicontinuity of the omitted logarithm. |
| dependency | [Zen26](../audits/literature/Zen26/Yin_U001.md#the-two-non-hyperlinear-groups) | Propositions 3.1, 3.3 and 3.4 in v2, including the actual infinite-order word killed in all tracial matrix ultraproduct representations. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | The universal finitely presented group for countably generated recursive torsion-free presentations and finite marked tests. |
| dependency | [C2485](Yin_C_A2485_v1.md#decision-reviewed-linear-sofic) | Embedded conjugates at each characteristic and the finite normalized rank inequality. |
| dependency | [C561](Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | The two free lists, vertex embeddings, tree argument and universal determinant comparison. |
| dependency | [C2439](Yin_C_A2439_v1.md#decision-reviewed-uniform-word-costs) | Tracial matrix ultraproduct convention, products and interpolation at all scales. |
| dependency | [C2963](Yin_C_A2963_v1.md#decision-reviewed-all-scales) | Passage from tracial ultraproducts to all concave word costs and regularized log singular lists. |
| dependency | [C466](Yin_C_A0466_v1.md#decision-reviewed-finite-tests) | Decreasing polynomial approximation to the omitted-zero logarithm. |
| dependency | [C1394](Yin_C_A1394_v1.md#decision-reviewed-shared-center) | Single two-generator embedding at trivial designated central subgroup. |
| support | [C2962](Yin_C_A2962_v1.md#decision-reviewed-cyclic-denominators) | The cancellation of lattice costs motivating the alternative table test. |

### Decision reviewed-universal-matrix-tests

| Field | Value |
| --- | --- |
| date | 2027-01-01T21:45 |
| status | proved |
| reason | Both obstructions survive the infinite cyclic amalgam and the two free lists. The defining relators then control all fixed matrix tests at the stated scales. The regular determinant comparison uses finite marked patterns and upper semicontinuity. As flagged in R2954, the disclaimer following (3) has been made explicit in place. The result concerns equality of infima only, with no example or guarantee concerning attainment. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | One finite presentation with trivial tracial matrix ultraproduct representations, bounds at all unitary scales and for invertibles at every fixed characteristic, universal embeddings and the infimum test for all torsion-free groups. |
| argument | [Argument](#argument) | Zeng's word and the universal rank obstruction in an amalgam, two free lists encoding every ordered pair, estimates on fixed tables and upper semicontinuity of the omitted logarithm. |
| dependency | [Zen26](../audits/literature/Zen26/Yin_U001.md#the-two-non-hyperlinear-groups) | Propositions 3.1, 3.3 and 3.4 in v2, including the actual infinite-order word killed in all tracial matrix ultraproduct representations. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | The universal finitely presented group for countably generated recursive torsion-free presentations and finite marked tests. |
| dependency | [C2485](Yin_C_A2485_v1.md#decision-reviewed-linear-sofic) | Embedded conjugates at each characteristic and the finite normalized rank inequality. |
| dependency | [C561](Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | The two free lists, vertex embeddings, tree argument and universal determinant comparison. |
| dependency | [C2439](Yin_C_A2439_v1.md#decision-reviewed-uniform-word-costs) | Tracial matrix ultraproduct convention, products and interpolation at all scales. |
| dependency | [C2963](Yin_C_A2963_v1.md#decision-reviewed-all-scales) | Passage from tracial ultraproducts to all concave word costs and regularized log singular lists. |
| dependency | [C466](Yin_C_A0466_v1.md#decision-reviewed-finite-tests) | Decreasing polynomial approximation to the omitted-zero logarithm. |
| dependency | [C1394](Yin_C_A1394_v1.md#decision-reviewed-shared-center) | Single two-generator embedding at trivial designated central subgroup. |
| support | [C2962](Yin_C_A2962_v1.md#decision-reviewed-cyclic-denominators) | The cancellation of lattice costs motivating the alternative table test. |
| review | [R2954](../audits/reviews/Yin_R_A2954_v1.md#finding) | Independent review of both source interfaces, the group construction, the unitary and rank estimates, the finite tables, the logarithmic comparison and the determinant quantifiers. |
