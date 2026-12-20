---
author: Yin
---

# Joint free ranks for a continuum of generating tuples

Each of the tuples can generate the same C*-algebra.
Even so, in a factorial representation any finite number of distinct tuples together can have exactly the ranks of separate free letters, relative to a prescribed coefficient algebra.
In a diffuse algebra with center there is still a quantitative independence conclusion for the corresponding modules.

## Statement

Let \(\mathcal G\) and the nonempty list of representations with their \(E_\pi\) be as in [C978](Yin_C_A0978_v1.md#statement).
There is a dense subset \(\mathcal K\) of \(\mathcal G\) which is a countable union of Cantor sets such that the following hold.

1. For each \(\pi\), label the represented coordinates by \((X,i)\in\mathcal K\times I\), keeping distinct labels separate.
   Every finite list of distinct labels taken together satisfies the simultaneous maximum assertion (1) of C978 over \(E_\pi\).
2. In a factorial representation the whole family realizes the ranks of adjoining this many free letters over any unital star algebra \(B\subseteq E_\pi\) as in [C977](Yin_C_A0977_v1.md#greatest-rank-with-the-coefficient-algebra-fixed).
   This includes the isomorphisms between the two actual regular closures and between their rank closures, both fixing \(B\).
3. In **every** representation, write \(x_1,\ldots,x_m\) for the coordinates at any \(m\ge1\) distinct labels and \(E=E_\pi\).
   For arbitrary rectangular \(A_i\in M_{a,b}(E)\),
   \[
     \inf_{A_0\in M_{a,b}(E)}
       \operatorname{rk}\left(A_0+\sum_{j=1}^m A_j (I_b\otimes x_j)\right)
                                     \ge\max_{1\le j\le m}\operatorname{rk} A_j .  \tag{1}
   \]
   The analogous estimate holds for right coefficients.
   In particular the quotient \(L^0(\mathcal M_\pi)/E\) contains free left and right \(E\)-submodules on continuum many generators.
   Each individual coordinate has rank distance one from \(E\), as does every difference of two distinct coordinates.

For any diffuse finite von Neumann algebra \(\mathcal M\) with faithful normal tracial state, even without separability, take \(E\) as in [C975](Yin_C_A0975_v1.md#maximizing-all-ranks-at-once).
In **every** nonempty norm open set of selfadjoints, or of unitaries, one can find a Cantor set of letters with the preceding joint rank assertions, using \(\mathcal M\) itself and omitting the requirement of generation.
Moreover the Borel set \(E\) is meagre in \(L^0(\mathcal M)\) in measure.
For a countable group \(H\) with factorial group algebra of type \(\mathrm{II}_1\), this gives a rank-preserving star embedding of the star-regular closure of
\(\mathbb C[H*F_{\mathfrak c}]\) and its rank closure in their group-trace realization into \(L^0(\mathcal N(H))\) fixing \(\mathbb C H\).
Here \(F_{\mathfrak c}\) is free on continuum many generators, which may all be taken within any fixed positive norm distance of the identity.

## Argument

### Several independently generating tuples

Fix \(r\ge1\).
We need a dense countable intersection of open sets in \(\mathcal G^r\) on which all the finite combined tests have maximal rank.
Take the countably many open conditions of [C978](Yin_C_A0978_v1.md#dense-conditions-within-the-generating-tuples) in the combined coordinates, with suprema and witnesses in the full ambient domain of the appropriate representation.
There are only countably many choices of finite labelled subsets of the \(r\) index sets.
For density of a single condition start with its witness tuple and any prescribed nonempty relatively open set of generating tuples in each position.

Replace the first block of the witness by the corresponding coordinates of a tuple in its prescribed open set.
By C978 we can do this with no decrease in any of the tested ranks, since we may include the remaining witness entries in the countable coefficient list for this representation.
These entries are fixed at this step, and the rank comparison holds simultaneously for all the scalar slots on the ball.
Replace the second block with the first replacement and all remaining witness entries in the coefficient list, and continue for the finitely many blocks.
Unused blocks may be filled arbitrarily in their open sets.
This proves density.
The full intersections give the claimed maxima by the threshold and coefficient argument of [C975](Yin_C_A0975_v1.md#from-polynomial-to-regular-coefficients) applied in the combined variables.

### Selecting the letters

We give the [Mycielski](../audits/literature/Myc64/readme.md#unaudited-discovery-overview) selection argument.
Let \(S\) be the closure of \(\mathcal G\) in its complete metrizable product.
Each open dense condition on \(\mathcal G^r\) extends to an open dense set of \(S^r\).
Include also the countably many open dense conditions in \(S\) defining \(\mathcal G\), as in C978.
The space \(S\) has no isolated points, since changing one coordinate of a generating tuple by a small real scalar translation or by multiplication by a small scalar phase, respectively, preserves generation and gives distinct tuples.
The space is second countable by separability.
Choose a sequence of nonempty open sets forming a base.

Start with no branches.
At level \(n\ge1\) place two children inside each open ball at the preceding level and two new children in the \(n\)-th basic open set.
For this finite collection of children choose distinct centers satisfying the first \(n\) listed conditions on **every ordered choice of distinct children** of the relevant arity.
These choices exist in the product of the prescribed open sets.
Indeed each requirement is open dense by the open surjective coordinate projection from the full product to the indicated power, and exclusion of each diagonal is also open dense.
A finite intersection remains dense.
Shrink balls about these centers to positive radii so that their closures are pairwise disjoint, stay within the prescribed open sets, have diameters at most \(2^{-n}\), and every required product of closures stays in its prescribed open set.

Completeness gives a unique point on each infinite branch.
The branches starting at each new pair yield a Cantor set by the continuous injection of the compact binary sequence space with the first bit selecting this pair.
Every finite list of distinct branches lies in distinct balls at all sufficiently late levels.
Thus their points satisfy every required condition, including membership in \(\mathcal G\).
The union is dense by the choice of starting open sets.
This proves part 1.

For the version in the whole algebra use the norm complete space of selfadjoints or unitaries.
Start with just one pair in the given open set and add no new pairs apart from the binary splitting.
The open dense conditions for each arity are now given directly by C975.
This construction requires no countable base.

### Free evaluations and module bounds

In a factor apply [C976](Yin_C_A0976_v1.md#decision-reviewed-free-factor-rank) to the suprema of pencils and then use the linearization of C977 on any finite set of labels.
For the free evaluation with the full set of labels one can use the tracial free product with all the indicated free variables, with alternating centered tensors as in [C839](Yin_C_A0839_v1.md#gluing-the-tracial-data).
Equivalently the consistent finite free evaluations give an algebraic union with faithful trace, represented by bounded left multiplication on its trace Hilbert space.
The finite free product von Neumann algebras include trace preservingly by the same centered tensor construction.
Their increasing union acts with separating trace vector for its weak closure since right multiplication commutes with the action and has dense trace orbit.
The vector trace extends by separate weak continuity, and is normal.
Consequently ranks of finite evaluations, including those with affiliated coefficients, are unchanged under these inclusions, by preservation of spectral projections in the trace-preserving normal inclusions.
Every algebraic regular expression involves only finitely many labels.
Hence [the expression and rank completion argument of C977](Yin_C_A0977_v1.md#equality-in-the-original-factor) gives part 2.
Taking the group element list of \(H\) as coefficients gives the last group assertion, since every finite list of words has the free product trace as in [C977](Yin_C_A0977_v1.md#faithfulness-and-the-group-example).

For (1), fix \(j\) and keep all the other variables at scalar choices in their domains.
The restricted pencil is \(D+z A_j\).
Its maximum rank over all complex \(z\) is at least \(\operatorname{rk} A_j\) by division by \(z\) and lower semicontinuity at infinity.
The supremum over real \(z\) or over the unit circle is the same as the full supremum, since every rational rank sublevel is Zariski closed by [C128](Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) with the common weight for affiliated coefficients of [C975](Yin_C_A0975_v1.md#removing-at-most-one-direction-per-parameter), and either scalar set is infinite.
Part 1 therefore gives the lower bound for each \(A_0\).
The proof with right coefficients is identical since scalar substitutions commute with them.
For scalar-sized coefficients this bounds the rank distance to \(E\), proves independence in the additive quotient as left or right module, and gives the individual and difference distances by the upper bound one.

Finally use the unrestricted one-letter version of C975 on all affiliated operators in measure.
The same comparison for \(Z-a\), \(a\in E\), puts a dense \(G_\delta\) at rank distance one from \(E\).
Its complement is meagre, and [C973](Yin_C_A0973_v1.md#the-rank-closure-as-a-borel-set) supplies the indicated Borel property.

## Current assessment

[Selected decision](#decision-reviewed-continuum)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T15:54 |
| status | open |
| reason | Measure how much of the original affiliated algebra escapes the prescribed rank closure, even under the same generation requirement. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Simultaneous free ranks on continuum many labels of individually generating tuples, module estimates in diffuse algebras and the group embedding. |
| argument | [Argument](#argument) | Successive replacement of blocks, a countable nested selection, finite free evaluations, extension of both closures, and comparison on scalar lines. |
| dependency | [C978](Yin_C_A0978_v1.md#decision-reviewed-preserved-generation) | Generating tuples, relative open conditions and density under enlargement of the coefficient list. |
| dependency | [C975](Yin_C_A0975_v1.md#decision-reviewed-simultaneous-maxima) | Countable open tests, the coefficient extension, simultaneous maxima in diffuse algebras and the common weight for affiliated matrices. |
| dependency | [C976](Yin_C_A0976_v1.md#decision-reviewed-free-factor-rank) | Factor pencil suprema. |
| dependency | [C977](Yin_C_A0977_v1.md#decision-reviewed-internal-free-ranks) | Free linearizations, both closures and the finite new letter group identification. |
| dependency | [C839](Yin_C_A0839_v1.md#gluing-the-tracial-data) | Centered tensor representations of tracial free products. |
| dependency | [C128](Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Rank sublevels on a scalar line. |
| dependency | [C973](Yin_C_A0973_v1.md#the-rank-closure-as-a-borel-set) | Lower semicontinuity of rank and the Borel statement. |
| support | [Myc64](../audits/literature/Myc64/readme.md#unaudited-discovery-overview) | Attribution for the nested selection argument supplied here. |

### Decision reviewed-continuum

| Field | Value |
| --- | --- |
| date | 2026-12-20T15:59 |
| status | proved |
| reason | The combined conditions are dense by successive replacement with the other blocks held fixed. Nested disjoint sets control all finite arities, sufficient for regular expressions and then completion. Scalar substitutions give the module inequalities even with center. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Simultaneous free ranks on continuum many labels of individually generating tuples, module estimates in diffuse algebras and the group embedding. |
| argument | [Argument](#argument) | Successive replacement of blocks, a countable nested selection, finite free evaluations, extension of both closures, and comparison on scalar lines. |
| dependency | [C978](Yin_C_A0978_v1.md#decision-reviewed-preserved-generation) | Generating tuples, relative open conditions and density under enlargement of the coefficient list. |
| dependency | [C975](Yin_C_A0975_v1.md#decision-reviewed-simultaneous-maxima) | Countable open tests, the coefficient extension, simultaneous maxima in diffuse algebras and the common weight for affiliated matrices. |
| dependency | [C976](Yin_C_A0976_v1.md#decision-reviewed-free-factor-rank) | Factor pencil suprema. |
| dependency | [C977](Yin_C_A0977_v1.md#decision-reviewed-internal-free-ranks) | Free linearizations, both closures and the finite new letter group identification. |
| dependency | [C839](Yin_C_A0839_v1.md#gluing-the-tracial-data) | Centered tensor representations of tracial free products. |
| dependency | [C128](Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Rank sublevels on a scalar line. |
| dependency | [C973](Yin_C_A0973_v1.md#the-rank-closure-as-a-borel-set) | Lower semicontinuity of rank and the Borel statement. |
| support | [Myc64](../audits/literature/Myc64/readme.md#unaudited-discovery-overview) | Attribution for the nested selection argument supplied here. |
| review | [R937](../audits/reviews/Yin_R_A0937_v1.md#finding) | Finite block replacements, nested selection, the full free evaluation and both closures, the left and right module estimates, the group example and the category conclusion. |
