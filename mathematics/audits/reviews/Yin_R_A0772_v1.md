---
author: Yin
---

# Directions after deleting a column part at spectral equality

## Finding

At 2026-12-16T18:38 UTC I found all four assertions and the argument of [C819 v1](../../claims/Yin_C_A0819_v1.md#decision-initial) valid at Git blob `6b2289305375c245deac9b22701d58dc00429631`.
I reviewed the proof for Yin in a separate context and took no part in its development.
I received the fixed candidate and the review scope without development discussions or author defenses.
I reported my first findings before reading assessments or earlier reviews, then checked the dependency arguments and the applicable source evidence.

### Common directions and the maximum

The normalized supports generate the same subgroup by the two coset decompositions in [C103](../../claims/Yin_C_A0103_v1.md#the-symmetric-supporting-subgroup).
Complex minimality also gives the grading hypothesis there.
In particular any real labeling constant in sum on mates must be constant on each side, since the maximizing rows and columns form a rectangle closed under taking mates.

The swaps in (2) and the zero sums give \(R_AX=0\) and \(R_BD=0\) for the same lists.
Column neighbors exhaust the complement of a part exactly once, so each part has zero sum.
Completeness on rows makes the size of the set of \(X\) values after removing a label independent of that label.
Hence singleton and repeated values cannot coexist.
If all values were singletons, pulling the sum of the remaining vectors back by \(U_i^{-1}\) would give the same \(-P_i\) for every row, contrary to unit lengths and zero sum.
Thus every value survives every deletion and \(m\ge4\).
The identity row now identifies the value sets of \(X,Y\), and row generation makes them invariant under the whole group.
The swaps exchange orbit indicators on mates, so the real grading test gives a single orbit.

For a fixed column \(j\) in part \(c\), the list \(V_j^{-1}P\) runs through exactly the \(D\) entries outside \(c\).
Moreover \(V_j^{-1}Y_j=D_j\), so a maximizer of \(p\) realized as \(Y_j\) comes from a direction with total multiplicity strictly above \(M\).
That direction must occur in every part.
With distinct entries in each part this gives \(M=k-1\).
Each extra maximizer for one deletion is missing precisely the deleted part, hence contributes once in each of the other \(k-1\) parts.
Equal numbers of maximizers give (4).
When \(k\ge t\), any extras would saturate (4) with \(k=t\) and one extra per deletion.
Subtracting two part sums would then identify two distinct missing vectors.
Thus the maximizer set after every deletion is exactly \(F\).
The identity column identifies \(F\) with the maximizers of \(p\), so column generation and transitivity give \(F=\Omega\) and all asserted counts.

### Small parts and support reduction

For \(t=2,3\), the lower bound \(m\ge4\) gives \(k\ge3\), as required for part 1.
For two entries per part the directions are opposite and both signs occur equally often in each list.
For \(k\ge4\), [C818](../../claims/Yin_C_A0818_v1.md#complete-row-graph) gives multiplicities one and two, with \(t+1=3\) double neighbors per row.
Its degree inequality gives \(3(k-4)\le k\), hence \(k\le6\).
At \(k=3\) the opposite-edge weights coincide by regularity, and two zero centered eigenvalues would force two weights to equal \(n/2\), leaving zero for the third.
At \(k\ge4\), \(DX=X\) gives two neighbors of the same sign and one of the opposite sign.
At \(k=4\) the two triangles and the matching give eigenvalues \(3,1\) on the space of lists constant on each triangle and only \(0,-2\) on its orthogonal complement.
Thus both \(k=3,4\) violate the kernel bound in [C795 (4)](../../claims/Yin_C_A0795_v1.md#statement).
At \(k=5,6\) each sign class has four or five vertices, too few to split into two simple cycles.

Three unit vectors of sum zero have all mutual inner products \(-1/2\), so the first assertion applies and the Gram kernel consists of constants.
For \(t=4,\ k\ge4\), a repetition forces two copies of each of two opposite directions.
The direction present in every part fixes this line for all repeated parts.
If \(0<b<k\) parts repeat, then \(\max(k+b-2,k-b)<k+b-1\), separating the maxima for the two types of deletion.
If all repeat, (3) and the identity column put all \(P\) entries on the line and force every \(Y_j\) there as well.
Otherwise all parts have the same four distinct directions.
Complementary edges have equal inner products because complementary pair sums are negatives.
If the three inner product values are not all equal, one occurs in just one edge class and gives an invariant pairing.
If there is no invariant pairing, the common inner product is \(-1/3\) and the Gram kernel again consists of constants, forcing uniformity.

Any invariant two-part partition satisfies [C801 (4)](../../claims/Yin_C_A0801_v1.md#splitting-one-factor-in-half) because \(U_i\) preserves equality of colors in both directions.
Both \(X,Y\) use both colors.
The direct argument there forces both \(P\) colors by minimality and uses no equality of side lengths.
If \(A_+\) and \(B_-\) are affiliated units, C801 (5) makes each row-color restriction a left multiple of \(1-B_+B_-^{-1}\), which annihilates \(\beta\) by cancellation of \(A_+\).
This contradicts minimality, and units \(A_+,B_+\) would force \(B_-\) to be a unit as well by the same identity.
The signs may be interchanged.
Thus on one side both restrictions are nonzero nonunits, with finite annihilators by [C1 v2](../../claims/Yin_C_A0001_v2.md#finite-column-descent).
The smaller restriction has support at most \(n/2<m\) since \(k>2\) in these cases.
The second alternative of part 4 includes the absence of an invariant pairing.
A preserved pairing gives the first alternative even for a regular tetrahedron.
Global support minimality excludes this reduction.
Inclusion-minimality of the rectangle alone gives no such contradiction since the new annihilator has unrestricted support.

### Source scope

I found no unresolved mathematical or attribution input.
I reused the original-source checks in [R747](Yin_R_A0747_v1.md#source-checks) and [R753](Yin_R_A0753_v1.md#source-scope) for the unchanged spectral and scalar arguments.
The supporting group is finitely generated, infinite, amenable and torsion-free.
Hence the countable [assembly](../literature/HK97/Yin_U001.md#amenable-assembly) and [trace](../literature/BCM04/Yin_U001.md#assembly-trace) statements used in the kernel bound apply, and both spectral localizations concern bounded positive operators.
The [affiliated invertibility criterion](../literature/MSY23/Yin_U004.md#lemmas-51-55-finite-trace-invertibility-and-stable-finiteness) and [finite-set estimate](../../claims/Yin_C_A0001_v1.md#matrix-boundary-estimate) apply to the restrictions and their adjoints.
I did not re-audit external proofs.
C819 introduces no further external theorem and supplies necessary conditions for a restricted case of [A0002](../../tasks/Yin_T_A0002_v2.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0819_v1.md#statement) | All four assertions, size restrictions, alternatives and support minimality qualification. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0819_v1.md#argument) | Entire proof including the group action, deletion counts, small graphs, Gram matrices and both uses of two-color descent. |
| [Finding](#finding) | [C795](../../claims/Yin_C_A0795_v1.md#decision-reviewed-spectral-tests) | Pair equality, vanishing centered maxima, walks, column parts and the kernel dimension bound. |
| [Finding](#finding) | [C801](../../claims/Yin_C_A0801_v1.md#decision-reviewed-affine-descent) | Common unit lists, action, swaps, orbit indicators and the direct coloring criterion with unequal side lengths. |
| [Finding](#finding) | [C103](../../claims/Yin_C_A0103_v1.md#decision-minimal-support-degree) | Both generating sets and the real grading consequence under complex inclusion-minimality. |
| [Finding](#finding) | [C818](../../claims/Yin_C_A0818_v1.md#statement) | Complete rows in (3), double multiplicities, degree and the bound on the number of parts via (6). |
| [Finding](#finding) | [C1 v2](../../claims/Yin_C_A0001_v2.md#decision-reviewed-complete-localization) | Scalar nonunits and extraction of finite annihilators for the two-color argument. |
