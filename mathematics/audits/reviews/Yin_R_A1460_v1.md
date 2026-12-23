---
author: Yin
---
# Three terms on covers of degree at most five

## Finding

At 2026-12-23T23:24 UTC I found the full [C1501 proposal](../../claims/Yin_C_A1501_v1.md#decision-initial) correct, including the four possible exceptional lines and both consequences of the selection.
I reviewed it as a separate agent in isolation, with no role in its development.
I received the fixed proposal through its initial decision, J15, the mathematical prerequisites at their invoked scope and the applicable rules.
I saw no proposer discussion, defense or earlier review of this proposal.

### Characters and covers

After right multiplication by \(t^{-1}\) the labels include \(t^{-1}\), so they still generate the group.
Their action on the points therefore has the same image up to conjugacy.
The score identity follows by inserting the representative at the intermediate point.
It propagates a gradient on the generators to a gradient for every word, including inverses.
At the base coset the score of \(h\in H\) is \(\chi(h)\) even if its representative is an arbitrary element of \(H\).
Thus for each fixed normalization and numbering the map from characters to classes is linear and injective.
The inverse image of each listed line has dimension at most one, and finitely many such subspaces miss some direction in every real plane.

If the score sum is nonzero, the three values are nonconstant and at least one extreme occurs only once.
Otherwise the zero-sum reduction applies.
Restriction to the permutation kernel remains nonzero by taking a positive power of an element detected by \(\chi\).
I checked the small images in C1498's selection argument directly.
In degree four a group of order eight fixes one of the three partitions into pairs since orbit sizes divide eight.
The stabilizer has order eight and preserves the square with those opposite pairs.
In degree five a group of order ten contains an element of order five, since otherwise all nonidentity elements would be involutions and the group would be elementary abelian of exponent two.
The subgroup of order five has index two, and an element outside it is an involution since \(S_5\) has no element of order ten.
Together with the abelian groups of orders four and five and the transitive subgroups in degrees at most three this gives only the abelian cases avoiding order six and the dihedral cases with nontrivial returns.

On a vector orbit the permutation action gives \(W_{gh}(s)=W_g(hs)+W_h(s)\) by a change of index.
The stabilizer character therefore induces the stated scores up to a row and column difference of total zero on matchings.
An original gradient has the same cancellation after pairing with the moving vector.
C1496's potential argument applies because the identity matching exists and the graph is finite, including parallel edges.
The levels on actual elements shift by a common amount under right translation by the stabilizer.

### Exact finite verification

I inspected [covers.py](../../computations/programs/Yin_J_A0015/covers.py) and [lifts.py](../../computations/programs/Yin_J_A0015/lifts.py) and ran both [reproduction commands](../../computations/programs/Yin_J_A0015/readme.md#reproduction) with Python 3.14.3.
I also checked coverage independently by closing the orbit of point zero for every ordered pair.
For each representative I formed the normalized pair by sending \(pA(i)\) to \(pB(i),pC(i)\), respectively, for each ordering \(A,B,C\) of the labels and numbering \(p\).
These sets partitioned the 426 transitive pairs in degree four and the 11,064 in degree five.
I recovered the stated representative counts by group order.

The gradient columns are independent because a function fixed by both generators is constant and the last coordinate is fixed at zero.
Each new pivot vanishes at all earlier pivots, so integer elimination selects a genuine complement over the reals.
The orbit routine uses the inverse permutation to transport coordinates and the original site for the score.
The signed supports include every nonzero vector.
Optimality on all rays makes each matching deficit nonnegative there, hence zero at an interior point exactly when zero on every ray.
For a failed comparison the new ray has positive coefficients in the two opposed rays.
Subtracting its largest possible multiple leaves one of the two coefficients positive or both zero, exactly the three recursive cases.
Each cut fixes the comparison after finitely many such steps, and no descendant can reverse it.
There are finitely many matching pairs over the tested orbits.

The first pass enumerates labels with distinct target rows, so parallel alternatives survive.
In later passes the verified potentials bound every matching score and the chosen permutation attains the bound.
A tight alternative lies in an optimum exactly when it closes a directed cycle after contraction.
As a cross-check I forced each tight alternative in turn and tested whether the remaining tight graph had a perfect matching by augmenting paths.
This agreed with the computed union in all 1,036 calls during a separate degree-five run.
With at most one alternative per column and identical sets of starts and ends, the nonempty part is a permutation.
Both programs multiply the forward label and then the inverse matched label on the left.
Omitting identity letters preserves the group word, so a repeated segment with nonidentity permutation gives a nontrivial return by torsion-freeness.

The degree-four run certified \(138,160,188,130\) cells with none left.
In degree five the successive residual counts were \(148,24,8\), with all 24 intermediate cells rays.
The final multiset comparison expands the eight rays back to the original two lists and verifies both signs of each printed row of C1501 with image order 120.
The proof gives no verdict on the two conclusions for the excluded data.

### Consequences and sources

Every lifted cycle is a doubly infinite path because a circuit would kill a positive power of its return.
At the highest occupied column level a finite set has an end on such a path or an isolated matched edge, giving a row reached once.
Neither lower columns nor strictly decreasing edges can reach that row.
Reversing the edges and negating the levels gives the same test for inverse labels on \(F^{-1}\).
The unique term is nonzero in the crossed product on either side.

For C1499 (4)–(5) the coset coordinates need only a subgroup, and conjugation preserves the coefficient algebra by normality of \(K\).
Level comparisons are constant on each coefficient displacement coset as required for the affiliated comparison.
The induced trace multiplies by the cover degree.
Factoring the matched permutation and eliminating with identity pivots leaves an infinite-order degree up to conjugation on each cycle, including parallel pairs.
C1499 (6) thus gives zero kernel and a nonnegative additional logarithm under the respective hypotheses.
There is one coefficient logarithm per column, so their average is at least the minimum.
Right translation preserves both product assertions and the singular law of each block and their sum.
The scalar and Gaussian integer bounds follow at size one.

I found the cited interfaces sufficient and no missing substantive source input.
I used the accepted prerequisites at the scopes below without reauditing their underlying literature.
This finding concerns the stated criterion only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1501 statement](../../claims/Yin_C_A1501_v1.md#statement) | All degrees, character choice and exclusions, selection, both finite products, crossed products, kernel and logarithmic assertions. |
| [Finding](#finding) | [C1501 argument](../../claims/Yin_C_A1501_v1.md#argument) | Whole argument through the initial decision, including orbit scores, finite coverage, power test, reversed levels and induction on a possibly nonnormal cover. |
| [Finding](#finding) | [C1496](../../claims/Yin_C_A1496_v1.md#decision-reviewed-finite-cover-assignments) | Realizing the optimal union by levels with a common subgroup translation law. |
| [Finding](#finding) | [C1498](../../claims/Yin_C_A1498_v1.md#decision-reviewed-planar-images) | Small abelian and dihedral selections, return convention and highest finite support. |
| [Finding](#finding) | [C1499](../../claims/Yin_C_A1499_v1.md#decision-reviewed-homogeneous-blocks) | Induction (4), affiliated comparison (5), binomial estimate (6) and elimination along cycles with nonidentity returns. |
| [Finding](#finding) | [J15](../../computations/programs/Yin_J_A0015/readme.md) | Source inspection and exact reproduction of both programs on all stated markings, directions and passes, including residual multiplicities. |
