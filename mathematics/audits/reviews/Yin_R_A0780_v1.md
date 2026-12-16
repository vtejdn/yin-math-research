---
author: Yin
---

# A transported direction in an unequal pair table

## Finding

At 2026-12-16T19:34 UTC I found the entire [statement and proof of C826](../../claims/Yin_C_A0826_v1.md#decision-initial) valid at Git blob `43af24871f98a4f56abaca19b1af464bf2e0104d`.
I reviewed it for Yin in an isolated agent context and took no part in its development.
I formed and reported my initial findings from the statement, proof and necessary mathematical inputs before reading assessments or earlier reviews.
I then checked the selected dependencies, the role of C817 and the existing source evidence.
This gives necessary conditions for a restricted case of [A0002](../../tasks/Yin_T_A0002_v2.md#contract).

### Lifting the cliques

For this minimal rectangle at spectral equality, C795 gives both centered maxima zero, and the unit lists of C801 have the swap identities used in (2).
On cross pairs of columns the positive integer \(mR_B(j,l)\le 2m/n<2\) equals one.
Assume first that the \(D\) values in each part are distinct.
For fixed \(j\) each eligible row index therefore specifies a different column \(l\) in its \(D\) class, and all other members of the class occur because no two lie in one part.
The identity \(a_i^{-1}a_h=b_jb_l^{-1}\) gives the claimed intersection, with a second nonbase intersection excluded by the pair fiber.
Rebasing the cliques at this vertex sends the transported color to \(P_h=Y_l\).
Thus the bijection holds at both ends of an edge, even when counting row indices rather than distinct translates.

On an outward step each incoming row index at the lower endpoint contributes a distinct vertex in the same sphere, since its row clique meets the previous sphere and the column clique meets the next one.
Together with the lower endpoint these give at least one more incoming index at the upper endpoint.
The resulting bounded radius and finite degrees imply finite components.
Equal colors in one component would give a left translation stabilizing that component and fixing \(\xi\) under \(\rho\).
Its finite permutation order forces the translating element to have finite order, hence to be the identity.
Every color edge lifts from either end, so two row pairs with the same oriented colors would have the same group difference and realize the same ordered column pair twice.
This proves uniqueness in (5), while (6) follows from constancy of \(u_{Y_j}b_j\) on each \(D\) class.

### Number of parts

Summation gives \(2v\le m\le(k-1)v\).
For complete rows and \(k\ge4\) the double graph has degree \(t+1\).
The bound \((t+1)(k-4)\le k\) in C818 gives \(k\le6\) and \(t\le4\) for \(k\ge5\).
C819 then forces \(v=t\) and \(p_s=k-1\), too large for (5).

For \(k=3\) both sums are equalities, so \(v=t\), every \(D\) class has size three and the color graph has degree two.
Its covering by triangles makes these the components.
The bound \(r_{ih}\le3\) in (4) gives \(y_s\le3\), hence equality everywhere.
Each component has three distinct row pairs and nine columns split into three \(D\) classes, proving the three asserted partitions without identifying them.
If \(t=3\), every \(q_d\) in (6) occurs at each color.
The selected twelve cells are closed under mating because the mate row has \(X\) value \(U_iY_j\).
Coincident compressed row labels would force mates with equal \(D\) values, impossible for these cells.
Two matches to one other row give two distinct arrows of a single nonidentity translation on three column labels.
Injectivity and infinite order force a path of length two.
Writing the columns as \(q,gq,g^2q\), a row of maximal exponent in its coset \(w\langle g\rangle\) gives a unique product with \(g^2q\).
This excludes the single triangle.

### Four parts

The double graph bound \(t\le9\) in C818 applies.
Deleting one part lowers each included multiplicity by one.
The common post-deletion histogram determines the counts lowered at levels four through one successively, giving \(jw_j/4\) per part.
Since \(p_{Y_j}=d(D_j)-1\), the second count in (8) includes all columns at the indicated level.
A maximizing \(Y_j\) forces \(D_j\) into every part, so \(F>0\).

I checked the possibilities from \(F+h\ge4\) and \(F+3h\le9\).
When \(F+h\le6\), (7) bounds \(y_s\) by two on level three, forcing \(F\le h\).
For \(h=1\) only \(F=6,t=9\) remains, with total twelve on three level-two colors that can carry at most six.
For \(h=2\) one gets \(F=2\).
At \(t=9\) the four spare places give either three level-one colors with no columns or a singleton at that level, both impossible.
At \(t=8\) the bounds force the respective \(y\) values two and four on levels three and two.
There are six \(X\) classes of size two and four of size three by (4)–(5) and the row total.
Within a size-two class the edge is double.
Each endpoint has one double neighbor in each size-three class, and the reverse counts are even, forcing a common neighbor in each such class.
The Gram inner product \(-1/2\) on double edges determines a unique third vector on a triangle, contradicting these four distinct neighbors.

For \(h=0\) the common maximizer set is invariant under all column generators by \(V_1=1\), giving \(F=v=t\) by transitivity.
Equations (4) and (7) and the totals give \(y_s=4,\ x_s=3\) and double edges within each \(X\) class.
Consequently \(7\le t\le9\).
In \(AB\) mating preserves the two outer indices and the terms cancel.
For each off-diagonal row contribution \(\overline{c_i}c_h\) in \(A^*A\), the two matches give two separate terms \(d_j\overline{d_l}=-\overline{c_i}c_h\) in \(BB^*\) by the normalized moduli.
Conversely each such column term comes from the unique row pair.
The diagonals three and four thus give \(BB^*=10I-2A^*A\).
Since \(AB=0\), the nonzero eigenvalues of \(A^*A\) are five, incompatible with trace \(3t\) in this range.

### Unconditional consequences and source scope

Two or three unit directions of sum zero cannot repeat, so these part sizes are excluded by the preceding argument.
For size four the same argument forces a repetition in some part.
For \(t=4,\ k\ge4\), C819 excludes mixing repeated and distinct parts by comparing deletion maxima.
The repeated case leaves two opposite directions.
Both colors occur in \(X,Y\), and (2) is exactly the direct coloring criterion of C801 for unequal sides.
Its scalar extraction applies in the finitely generated amenable supporting group and gives the bound \(n/2<m\) with an unrestricted new annihilator.
No global minimality is needed.

I found no unresolved source issue.
The argument adapts [C817's sphere count](../../claims/Yin_C_A0817_v1.md#moving-out-one-step) locally and does not invoke its complete-table theorem.
I checked the grading and generation inputs of C103 and the scalar use of C1 v2, including the [finite-set estimate](../../claims/Yin_C_A0001_v1.md#matrix-boundary-estimate).
I reused the original-source checks in [R747](Yin_R_A0747_v1.md#source-checks) and [R753](Yin_R_A0753_v1.md#source-scope) for discrete subgroups, Følner sets and bounded positive spectral calculus, and the [finite-trace criterion](../literature/MSY23/Yin_U004.md#lemmas-51-55-finite-trace-invertibility-and-stable-finiteness) for affiliated units.
The supporting subgroup is countable and infinite, and each affected scalar restriction has finite propagation.
C826 invokes no additional external theorem.
I did not re-audit external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0826_v1.md#statement) | All hypotheses, parameter restrictions, multiplicities, triple partitions, unconditional exclusions and the support conclusion. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0826_v1.md#argument) | The full proof through (2)–(8), the compressed table, every four-part case and removal of the distinctness hypothesis. |
| [Finding](#finding) | [C819](../../claims/Yin_C_A0819_v1.md#decision-reviewed-direction-deletions) | Common action, repeated row directions, part sums, deletion counts, uniformity and the repeated part of size four. |
| [Finding](#finding) | [C818](../../claims/Yin_C_A0818_v1.md#decision-reviewed-unequal-sides) | Column partition, row Gram matrix and complete-row bounds in (3). |
| [Finding](#finding) | [C801](../../claims/Yin_C_A0801_v1.md#decision-reviewed-affine-descent) | Unit directions, swaps and direct two-color criterion with unequal sizes. |
| [Finding](#finding) | [C795](../../claims/Yin_C_A0795_v1.md#decision-reviewed-spectral-tests) | Equality of both centered maxima to zero, list identities and normalized coefficient moduli. |
| [Finding](#finding) | [C817](../../claims/Yin_C_A0817_v1.md#decision-reviewed-complete-mate-graphs) | Source of the incoming clique argument only. |
| [Finding](#finding) | [C103](../../claims/Yin_C_A0103_v1.md#decision-minimal-support-degree) | Finite grading and both generating sets for the normalized minimal rectangle. |
| [Finding](#finding) | [C1 v2](../../claims/Yin_C_A0001_v2.md#decision-reviewed-complete-localization) | Finite-support annihilators for scalar nonunits in the two-color argument. |
