---
author: Yin
---

# Passing sums on different subgroups through the comparison

On S49 for A0006 v2 apply [C2822](../claims/Yin_C_A2822_v1.md#statement) to (7) of C1587 in the quotient by \(O(e)\).
Assume \(\delta>1/2\), so kernel coefficients give a division ring, the standard part gives \(D\) with maximal division rank, and each \(\mathcal H\) subgroup embeds exactly in the quotient by the small errors by C1586.
The estimates in (7) give finite costs modulo \(O(e)\) on these subgroups.
The entire group of labels does not have to belong to the hierarchy.
It may contain other unconstrained labels.

Use finitely many right cosets \(U_i=H_i g_i\) with \(H_i\in\mathcal H\).
Suppose one can order them so that the overlaps of \(U_i\) with later cosets are a finite union of right cosets of one \(K_i\le H_i\), each contained in one later coset with subgroup containing \(K_i\).
This always works on the cosets of any two subgroups, grouping by subgroup after deleting duplicates.
C2822 puts the first member of a vanishing sum in the overlap space.
Carry its components to the later cosets.
The two evaluations agree on each smaller subgroup by generation.
Thus the sum still vanishes.

For a nonzero sum use the abelian grades in C1586.
At the coarsest real scale take the first nonzero aggregate coefficient.
Each piece of an individual summand belongs to the same coset space and is represented at no greater tree cost, strictly smaller at a multidegree.
All earlier aggregate coefficients vanish in the comparison by the preceding elimination.
The remainder of each individual summand is again a single coset element, so calculate it by C1586 on that subgroup, shifted by a homogeneous unit.
Its degree is strictly greater in real image as seen by expanding the finite calculation in the division ring.
For the desired coefficient use the smaller degree group, shifting the whole expression by one common unit to restrict.
At the end the center of the whole calculation has strictly smaller total tree.
Induct to obtain a unit with controlled inverse for the sum.

A first format is a rectangular two-column matrix.
In a fixed column let the support of each entry lie on a coset of a permissible subgroup, which can vary from row to row.
Test two nonzero entries \(b_i,b_j\) in that column by comparing the slopes \(b_i^{-1}a_i-b_j^{-1}a_j\) with the other column.
This is of the displayed type, so rank one and rank two are both exact.
The input labels of all the \(a_i\) are unrestricted.

## Arbitrarily many additional amenable subgroups

Use the zero test of C2822 on the label at the identity.
It supplies a right \(F\)-linear map \(\alpha:D\to F\) that is the identity on \(F\) and kills all \(D_Hu_g\) with \(1\notin H g\).
Indeed \(1\) is outside the sum of those spaces, by part 1 there.
The function on \(L\) with component \(\alpha(x u_g^{-1})u_g\) respects right multiplication by \(R\).
On \(D_Hu_t\) it is supported in \(Ht\), without making an expansion on a chosen order.

The compatible projection argument of [C1421](../claims/Yin_C_A1421_v1.md#relations-among-the-cosets) works on all functions on a subgroup with right Ore crossed product, not just series.
Use right-module retractions to \(D_H\), building first on cosets of smaller members of a finite family closed under intersections.
Extension uses tensoring with \(D_H\), where a kernel is killed by a common right denominator.
A partition of any relation by coset membership transfers it through the projections.
If the function comes from \(d\in D_H\), a right denominator guarantees that projection returns \(d\).
Thus the Ore part of any vanishing sum can be reassigned to the other cosets by partitioning its support, using their intersections with the Ore subgroups.
The sum of two arbitrary subgroup spans in C2823 can carry arbitrarily many additional Ore spans this way.
Also a sum of ordinary right fractions with pairwise overlaps in Ore cosets admits exact zero transfer even without extension on their denominator subgroups.
In that case project the functions on the overlaps and use the equations after right multiplication by the original denominators.

## Matrix formats

The cost subring in the quotient by multiples of the error satisfies the unit rule directly by C1587 (7).
It is stably finite by inclusion in the ring with faithful ordered rank.
Thus C1586 consequence 2 puts every eligible subgroup division ring inside the cost subring.
For a matrix with two columns and for each row a different eligible left coset for the first entry, compare the nonzero rows by the slopes in the two subgroup spans.
For the matrix with an invertible block diagonal pivot and one further column, a Schur entry per additional row is a sum on translates of the subgroups supporting the blocks.
After fixed row and column shifts to put each block over its subgroup, the relevant conjugates per additional row are those by the labels multiplying the blocks on the left.
If all but at most two of these distinct conjugates are amenable, use the additional cosets argument.
A single pivot entry on a left coset of an amenable subgroup suffices for two columns under a positive rank margin for that entry.
All other entries can then be arbitrary.
In the ordered quotient, a reduction to a rank matrix over the cost subring gives an inner inverse there.
Project to the initial and final supports to recover the relative inverse, imposing the actual zero upper integrals of these projections as extra finite conditions.
