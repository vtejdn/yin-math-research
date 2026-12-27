---
author: Yin
---

# Reducing a double coset cover of a kernel projection to finitely many single cosets

The hypothesis is on the Fourier support of the actual kernel projection.
The union of double cosets covering it may be infinite.
Under the conditions below a finite group-ring equation forces this support onto finitely many single cosets.
This gives a subgroup test for rationality and an integer trace conclusion in the virtually abelian case.

I obtained the result for Yin on 27 December 2026 UTC for [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract), along [S99](../strategies/Yin_S_A0099.md#next-discriminating-step-and-decision-conditions) and [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions).
Use the common neighbor observation in [C2161 (7)](Yin_C_A2161_v1.md#separating-the-translates-in-the-inverse-equation) on a bounded projection, with homogeneous equations.
No coset coloring, geometric group action or approximation of a relative inverse is required.

## Statement

Let \(H,K\) be subgroups of a discrete group \(G\), with \(u=|H\cap K|<\infty\).
Let \(\Omega\) be a union of double cosets \(H g K\).
Join \(H x\) to \(K y\) when \(x y^{-1}\in\Omega\).
Assume the following.

1. Any two distinct vertices \(H x,H x'\) have only finitely many common neighbors.
   A uniform bound is unnecessary.
2. For each \(H g K\) in the union, \(H\cap g K g^{-1}\) is finite or has finite index in at least one of \(H,gKg^{-1}\).

Let \(A\) be any finite rectangular complex group-ring matrix and \(P=\pi_{\ker A}\) its orthogonal kernel projection for left convolution.
Assume \(\operatorname{supp}P\subseteq\Omega\), taking the union of Fourier supports over its entries.
Then this support lies in a **finite union of left cosets of \(H,K\)**, and also in a finite union of their right cosets.

Suppose every complex group-ring matrix on each of \(H,K\) has kernel projection over the respective actual division closure \(D_H,D_K\) in the affiliated algebra.
Then the entries of \(P\) belong to
\[
                           \mathbb CG D_H+\mathbb CG D_K
                                        \ \subseteq\ D_G .          \tag{1}
\]
The products here allow finite sums.
This applies in particular if the finitely generated torsion-free subgroups \(H,K\) both admit complete deletion in A0003.

If \(G\) is torsion-free, \(H,K\) are finitely generated virtually abelian, and the two subgroups satisfy the intersection hypothesis [C2056 (1)](Yin_C_A2056_v1.md#statement) for trivial central subgroup, then
\[
                         (\operatorname{Tr}\otimes\tau_G)(P)
                                         \in\mathbb Z.              \tag{2}
\]
This also gives the formal selfadjoint lift in C2056.
The conclusions require the stated support and intersection hypotheses.

## Argument

### Finite support modulo the second subgroup after applying the rows

If \(A=0\) the assertion is immediate.
As in C2161 write \(A=\sum_i a_i A_i\) for distinct left cosets \(a_i H\), with \(A_i\) over \(\mathbb CH\), and set \(D=\operatorname{col}_i A_i\).
The operators \(Z_i=A_i P\) are bounded and supported in \(\Omega\).
The homogeneous equation \(\sum_i a_i Z_i=0\) forces
\[
                        \operatorname{supp}Z_i\subseteq
                  \bigcup_{j\ne i}(\Omega\cap a_i^{-1}a_j\Omega).
\]
Each intersection consists of finitely many left \(K\)-cosets by condition 1 at \(H a_i^{-1},H a_j^{-1}\), using the neighbor \(K z^{-1}\) for \(z\in a_i\Omega\cap a_j\Omega\).
Thus the stack \(Z=D P\) is a finite sum of translates \(x Z_x\) with \(Z_x\) over \(\mathcal N(K)\), by taking the Fourier restriction of \(x^{-1}Z\) to \(K\).

Let \(P_0=\pi_{\ker D}\) over \(\mathcal N(H)\).
Since \(\ker D\subseteq\ker A\), \(P_0P=P_0\).
Use the bounded inverse cut
\[
                 R_j=\mathbf1_{[1/j,\infty)}(|D|)D^\dagger
\]
over \(\mathcal N(H)\).
Then
\[
                        P=P_0+\lim_{j\to\infty}R_j Z                \tag{3}
\]
strongly and coefficientwise, because \(R_j D\) increases to \(I-P_0\).
In particular only finitely many double cosets occur in \(P-P_0\), among the cosets \(H x K\) of the finite list for \(Z\).

### The Fourier arrays

A double coset \(H g K\) with the finite index alternative in condition 2 is already a finite union of left \(K\)-cosets or right \(H\)-cosets.
Indeed for the former use representatives of \(H/(H\cap gKg^{-1})\) in \(H\), and for the latter take inverses.
Consider one remaining coset meeting the support of \(P\), putting \(L=H\cap gKg^{-1}\) finite.
For each scalar entry of \(P\), its coefficient array
\[
                    T(h,k)=\widehat P_{ab}(h g k)
                                  \qquad(h\in H,\ k\in K)
\]
has finite ordinary complex rank, meaning its finite submatrices have a common rank bound.

To verify this, use (3).
Any one product contributing from \(R_j Z\) has the form \(f g v\) with bounded factors over \(H,K\), after writing \(x=h_x g k_x\) and absorbing those units.
The number of products for a fixed entry is bounded independently of \(j\).
Its array is
\[
               \sum_{\ell\in L}
                   \widehat f(h\ell)\,
                    \widehat v\big((g^{-1}\ell^{-1}g) k\big) ,
\]
by the finite list of factorizations, as in [C2052 (9)–(10)](Yin_C_A2052_v1.md#an-ordered-product-in-the-idempotent-identity).
The formula also follows by the trace Hilbert inner product.
Each summand has rank at most one.
The \(P_0\) part vanishes unless the coset is \(H K\), in which case take \(g=e\) and only the \(u\) columns \(k\in H\cap K\) can contribute.
All minors above the resulting bound vanish in the entrywise limit, proving finite rank.

By selfadjointness of the entire projection, nonzero \(T(h,k)\) implies
\[
                       k^{-1}g^{-1}h^{-1}\in\Omega .
\]
Thus \(H k^{-1}\) and \(K h g\) are adjacent in the **original graph**.
Each of the maps \(k\mapsto H k^{-1}\), \(h\mapsto K h g\) has fibers of size at most \(u\).
By condition 1, any two columns of the array naming distinct \(H\)-vertices can be simultaneously nonzero in only finitely many rows.

Here are the details allowing repeated names.
Split the columns into at most \(u\) lists with distinct names within each list.
In any one list select a finite basis of columns, possible by the finite bound on ranks, since finitely many independent functions are separated on a finite set of points.
Outside the union of the finite common supports of all pairs of basis columns, each row has at most one nonzero entry among the basis columns.
Group the remaining nonzero rows by the index of that entry.
In each such group all rows in the entire list are proportional with nonzero ratios, by expansion of each column in the basis.
If this group of rows is infinite it therefore uses only a single column, since two different columns in the list cannot share infinitely many nonzero rows.
Finite groups of rows may be included in the exceptional finite set.
This proves that all nonzero positions lie in finitely many rows and columns over all lists.

A row gives a left \(K\)-coset, a column a right \(H\)-coset.
Together with \(P_0\) this places the total support in
\[
                          \bigcup_i H x_i\ \cup\ \bigcup_j y_j K
\]
for finite lists.
Intersect with the inverse cover, valid again by selfadjointness.
The part of \(H x_i\) outside all left cosets \(x_{i'}^{-1}H\) of the inverse cover must lie in some \(K y_j^{-1}\).
Each \(H x_i\cap K y_j^{-1}\) has at most \(u\) elements.
Thus a finite cover by left cosets suffices, and taking inverses gives the right cover as well.
Conclusion (2) now follows from [C2056](Yin_C_A2056_v1.md#statement) with the two subgroups only.

### Rationality using a left coset cover

Take one column \(\xi=P\delta\), where \(\delta\) is the corresponding coordinate at the group identity.
Partition its support between the two finite covers by left cosets, assigning points in both to one side.
Write \(\xi=\xi_H+\xi_K\) accordingly.
Then \(A\xi_H=-A\xi_K\) has finite support, since each output has a finite cover by translates of the same kind as its input, and any left \(H\)-coset meets any left \(K\)-coset in at most \(u\) elements.

Consider the full union of the chosen left \(H\)-cosets on all input coordinates, using no repeated coset.
Identify its Hilbert space with finitely many copies of \(\ell^2(H)\) by their representatives, using an isometry \(J\).
Take the analogous coordinates on all output cosets meeting their translates by terms in \(A\), with isometry \(J'\).
There is a finite matrix \(B\) over \(\mathbb CH\) with \(A J=J' B\), by decomposing each translated representative into its output representative times a member of \(H\).
Writing \(z=J^*\xi_H\), we have \(Bz=J'^* A\xi_H\) of finite support.

Every \(v\in\ker B\) has \(Jv\in\ker A\).
As \(\delta-\xi\) is orthogonal to that kernel,
\[
                 \pi_{\ker B} J^*\xi=\pi_{\ker B} J^*\delta .
\]
The term \(J^*\xi_K\) has finite support by the finite coset intersections.
Consequently
\[
           z=B^\dagger J'^* A\xi_H
                     +\pi_{\ker B} J^*(\delta-\xi_K).               \tag{4}
\]
The first term makes sense even for an unbounded relative inverse, since its input is \(Bz\).
The subgroup hypothesis and [C1985](Yin_C_A1985_v1.md#linear-operations-and-rank-arithmetic) put both operators on the right in matrices over \(D_H\).
In the trace Hilbert model a finitely supported column identifies with a group-ring column.
Applying an affiliated multiplier on its domain gives the affiliated product in this model, as is also seen by spectral truncation of the multiplier and uniqueness in measure.
Thus (4) expresses \(z\) by rational columns over \(H\).
For this use of truncation see the [finite trace measure topology of FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface).
Applying the representatives in \(J\) and doing the same for \(K\) proves (1), since the columns at the identity determine the bounded matrix \(P\).
The subgroup inclusions preserve affiliated products and inverses by right coset decomposition, so the formula is in the actual ambient division closure.

Finally, for a finitely generated torsion-free group complete deletion implies that the division closure is closed under the scalar kernel projections by [C131](Yin_C_A0131_v1.md#which-rationality-is-detected).
Equivalently it equals the star-regular closure there, giving the required matrix projections.
This use concerns the two subgroups, and gives no conclusion about projections outside the specified cover.

## Current assessment

[Selected decision](#decision-reviewed-finite-coset-cover)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T23:27 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Reduction from arbitrary unions of double cosets to finite covers by single cosets, rationality (1), integrality (2), and their exact group and intersection assumptions. |
| argument | [Argument](#argument) | Bounded homogeneous translates, regularized product arrays, repeated names and finite common supports, selfadjoint intersection of the two covers and the projection equation on subgroup coordinates. |
| dependency | [C2161](Yin_C_A2161_v1.md#decision-reviewed-inverse-equations) | Common neighbor calculation (7) for collisions of translated supports, used here on a bounded homogeneous input. |
| dependency | [C2052](Yin_C_A2052_v1.md#decision-reviewed-projection-support) | The finite intersection Fourier array in (9)–(10), with the representative inserted here. |
| dependency | [C2056](Yin_C_A2056_v1.md#decision-reviewed-two-ends) | Two listed subgroups with trivial central group, including the formal selfadjoint lift. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Rational kernel projection implies rational relative inverse over each subgroup. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Complete deletion yields the matrix projection property through the actual regular closure. |
| dependency | [FK86 U001](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Uniqueness in measure and continuity of multiplication at the recorded statement scope. |

### Decision reviewed-finite-coset-cover

| Field | Value |
| --- | --- |
| date | 2026-12-27T23:33 |
| status | proved |
| reason | I accept the reduction to finite single cosets, the rational reconstruction under the two subgroup assumptions and the separate virtually abelian conclusion. R2132 checked the implication from scalar regular closure to the needed matrix projections, distinguishing it from the earlier self-review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Reduction from arbitrary unions of double cosets to finite covers by single cosets, rationality (1), integrality (2), and their exact group and intersection assumptions. |
| argument | [Argument](#argument) | Bounded homogeneous translates, regularized product arrays, repeated names and finite common supports, selfadjoint intersection of the two covers and the projection equation on subgroup coordinates. |
| dependency | [C2161](Yin_C_A2161_v1.md#decision-reviewed-inverse-equations) | Common neighbor calculation (7) for collisions of translated supports, used here on a bounded homogeneous input. |
| dependency | [C2052](Yin_C_A2052_v1.md#decision-reviewed-projection-support) | The finite intersection Fourier array in (9)–(10), with the representative inserted here. |
| dependency | [C2056](Yin_C_A2056_v1.md#decision-reviewed-two-ends) | Two listed subgroups with trivial central group, including the formal selfadjoint lift. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Rational kernel projection implies rational relative inverse over each subgroup. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Complete deletion yields the matrix projection property through the actual regular closure. |
| dependency | [FK86 U001](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Uniqueness in measure and continuity of multiplication at the recorded statement scope. |
| review | [R2132](../audits/reviews/Yin_R_A2132_v1.md#finding) | Independent review of the full statement and argument including the two orientations of the cover, finite rank arrays, the analytic domain and rational recovery. |
