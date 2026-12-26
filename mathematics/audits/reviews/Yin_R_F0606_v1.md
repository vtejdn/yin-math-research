---
author: Yin
---

# Infinite supports at a border and a common set of neighbors

## Finding

At 2026-12-26T12:57 UTC I found no remaining gap in either deterministic assertion of [Yin_C_F0602_v1](../../claims/Yin_C_F0602_v1.md#statement).
I checked the entire argument as an isolated agent with no role in its development.
I received the fixed candidate, its specified mathematical inputs and the review instructions, without development dialogue, author defenses or earlier review findings.
I checked the cited results at the uses specified below.
The probability and convergence questions of the Task remain outside this review.

### Projected kernels and analytic pairs

The two rank tests on \(P_0\) make the first projection injective on each kernel.
For example, a right kernel vector with \(x=0\) has \(Hy=F_{P_0}y=0\).
In the transpose calculation the roles of the tests interchange, and the two assumed projections interchange as well.
On the full domain restricted by \(B_jx_i=0\), the increment in block \((l,i)\) disappears.
If the generic vector lay there, all full column minors of this restriction would vanish, and the infinite image of the other germ would give the same identities for an arbitrary affine replacement.
With a curved pair left this violates induction.
Otherwise the one-dimensional generic kernel of the affine pencil would lie in the restriction, forcing \(B_jx_i=0\) throughout \(X\) by the constant relation test.
Surjectivity at \(i\) excludes this because \(B_j\ne0\).
This also checks the transpose exclusion after exchanging the two germs.

For either all columns or just the affine columns, let \(c_*'\) be the dimension of their transpose kernel intersected with \(\ker F_0^{\mathsf T}\).
Modulo \(\operatorname{im} F_0\) the differential image under \(M'\) has dimension \(qn-f-c_*'\), by its annihilator.
The free right coordinates still give all \(r\) dimensions of the projected kernel on either set of variations.
Thus the corresponding rank of \(dx\) is \(qn-f-c_*'+r\).
The disjoint bases estimate uses only nonzero derivative multipliers, and finite simultaneous specialization preserves the required nonzero minors over the germ field.
In particular \(a_0=c'-r\le c<\beta n/4\).
The full row rank of \(G_0\) on \(P_0\) lets \(X\) project jointly onto all sites outside \(P_0\), so the differential deficit there is at most \(a_0\).

On an active pair the slope is \(-z_i^{\mathsf T}B_jx_l/(z_l^{\mathsf T}B_jx_i)\) in the indicated orientation.
Its derivative in its own parameter is nonzero in the field, placing that parameter differential in the span of the rows of \(d(x,z)\).
Affine variations and the free right coordinates lie in the kernel of all these parameter differentials.
Dividing out the affine derivative multipliers leaves equations on \(z\) with coefficients in \(\mathbb C(x)\), so the upper rank bound is \(qn-f+c_{\rm lin}\).
This gives \(|T|\le c_{\rm lin}+c_{\rm lin}'-r\), with no loss proportional to \(s\).

Any \(q\) neighbor vectors from \(J_1\) form a basis by algebraic independence, so the nonzero endpoint row permits at most \(q-1\) inactive neighbors there per color.
The first deletion costs at most \(q-1+b/2\) per vertex and color.
Since \(|A|\le8c_{\rm lin}/b\le8qn/b<\beta n/4\), the count \(p=a_0+|A|\) satisfies \(p+|P_0|<\beta n\) for large \(n\).
The component estimate applies after excluding \(P_0\), with at most \(p\) further missing sites and only affine edges on \(J_0\).
For the deficient vertices outside \(J_0\cup A\), expansion already excludes \(P_0\), leaving at most \(p\) neighbors outside \(J_0\) to count and at most \(2q-2\) in \(J_0\) per vertex in the given color.
The coefficient of \(p\) in the resulting dimension estimate is below \(1/2\) by the stated \(L\), and \(8(q+1)/b<1/4\).
Hence \(c_{\rm lin}\le4h\).
Starting again with the original graph, removing all curved pairs costs at most \(q-1+12h+a_*\le b\) per vertex and color.

Changing one frozen pair changes two blocks, hence the symmetric part for a fixed family changes by rank at most \(4q\).
Both families meet the common bound \(2s+4q\le n^{2/3}\) for large \(n\), so uniqueness allows the same normalization.
Every \(x\in X\) has a lift satisfying the border constraint.
Projecting onto the two endpoints independently in the two arguments of (1) therefore gives
\[
        \Delta w\,S_iB_j+\Delta v\,(S_lB_j)^{\mathsf T}=0.
\]
The second matrix is nonzero, excluding a varying slope.
In the branch argument an irreducible factor over \(\mathbb C(w)\) with infinitely many original pairs divides every identity, since a coprime pair would have only finitely many common first coordinates.
A simple local branch therefore preserves all identities, and an affine branch would force infinitely many original points onto a real line.
The substitutions work successively with all other arguments fixed, including after earlier substitutions.
An infinite subset on a line of direction \(d\ne0\) gives the affine multipliers \(d,\bar d\).
Testing one additional original point uses just one deletion from the original graph.
The displayed equation with \(\Delta v=\overline{\Delta w}\) has a nonzero real-linear component and already holds along the line, so it admits no point off that line.

### Simultaneous choices and the common set

For \(n=m-t\) the border order is \(2qt\) and each additional list has \((2g-1)t\) sites.
For \(n=m\) these counts are \(qt\) and \(gt\).
All are at most \(n^{1/3}\) uniformly for large \(m\) because \(t\le m^{1/6}\) and \(q,g\) are fixed.

Orient each designated variable into the rows at \(V\) and columns at \(Z\).
On the indicated subspace supported on \(Z\) only that orientation enters, and the leading map is the direct sum of the injections \(B_{j_i}|_{U_i}\).
The transpose test uses only conjugate variables and the transpose kernels.
The zero-dimensional test is vacuous, and for \(g=1\) the sole noise is invertible.
After fixing these values, the distinct sites in a list isolate the remaining noise maps in the leading rows of \(F\).
Their common kernel is zero at \(V\) and exactly \(\bigoplus_i U_i\) at \(Z\), where \(H\) is already injective.
The transpose stack works with \(G^{\mathsf T},H^{\mathsf T}\).
Fixed offsets disappear from the scaled rows.
At each stage conjugating the opposite minors gives nonzero polynomials in the same oriented variables, whose product cannot vanish identically on a product of infinite sets.
This proves simultaneous feasibility, without any unboundedness requirement.
After prescribing one or two sites there is a disjoint list left, so both border equations can be solved using that list and the border coordinates.

The collection includes every admissible choice of \(V\) for every identically singular attachment.
If its matching number is at most two, a maximal disjoint subcollection gives a common set of size at most \(2t\), also for the empty collection.
Otherwise each core edge lies in the complement of at least one of three disjoint members.
Each infinite set determines its line uniquely, so a change of origin along it preserves the same symmetric part by the variable equations.
Pairwise overlaps omit at most \(2t\) sites with at most two neighbors per vertex and color among them.
They retain connected nonbipartite colors and size \(m-O(t)\).
The solutions there have a common choice of line origins and directions, with symmetric parts of rank at most \(4qt=o(m)\).
Uniqueness on each overlap and a nonzero block at one common site make the three normalizations consistent.
Restoring \(qt\) rows and columns raises the rank by at most \(2qt\), giving at most \(6qt\) sites for a column basis of \(K\).

Fix this set before testing any further attachment or choice of lists.
If all selected neighbors at \(Z\) avoid it, correction in the basis columns lifts their coordinates linearly into \(\ker K\).
The corrections never use a selected site.
The leading map of \(G\) on the lift is still \((u_{ij})\mapsto(\sum_j B_j u_{ij})_i\), onto by the full image span.
The leading map of \(F\) is injective by the joint kernel test.
The same polynomial argument enforces all three ranks at once.
With these crossing coefficients fixed, univariate restriction in each remaining variable extends the determinant identity to the full core lines.
Here the full core uses the second alternative of the affine result, since \(6qt<m^{2/3}\), so (1) holds for the fixed family even without a new two-site projection hypothesis.

Surjectivity of \(G\) on \(\ker K\) gives \(\ker G+\ker K=\mathbb C^{qm}\).
The restriction of \(K\) to \(\ker G\times\ker G\) vanishes by (1), so symmetry gives \(K=0\) and the zero defect argument gives invertibility of \(S\).
For \(x_1\in\ker G,\ y_1=0\), arbitrary \(y_2\) are possible, yielding \(\operatorname{im}SF\subseteq\operatorname{im}G^{\mathsf T}\).
Both ranks are \(qt\), giving \(SF=-(TG)^{\mathsf T}\) with \(T\) invertible.
Now take arbitrary \(y_1,y_2\) and solve \(Gx_i=-Hy_i\) by surjectivity.
Then \(x_1^{\mathsf T}SFy_2=-(Gx_1)^{\mathsf T}T^{\mathsf T}y_2=y_2^{\mathsf T}THy_1\), so (1) makes \(TH\) alternating.
The full alternating matrix has even rank and generic nullity one, forcing odd total order.
This contradicts failure of the odd alternating condition and proves the simultaneous assertion for the selected neighbors at \(Z\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0602_v1.md#statement) | Complete hypotheses, infinite supports, constrained identity, uniqueness, rank bound and common set. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0602_v1.md#argument) | Whole argument, including both kernel projections, analytic induction, slopes, deletions and frozen comparisons. |
| [Finding](#finding) | [Attachments](../../claims/Yin_C_F0602_v1.md#attachments) | Exact two graph regimes, three lists, excluded condition and simultaneous quantifiers. |
| [Finding](#finding) | [Rank tests](../../claims/Yin_C_F0602_v1.md#pairing) | Both orientations, designated variables, stacked minors and projections. |
| [Finding](#finding) | [Overlaps](../../claims/Yin_C_F0602_v1.md#overlap) | Disjoint choices, gluing and common column basis. |
| [Finding](#finding) | [Full core](../../claims/Yin_C_F0602_v1.md#full) | Lift, new rank tests, alternating extension and parity. |
| [Finding](#finding) | [Task](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Denominator question as motivation only. |
| [Finding](#finding) | [Bordered affine result](../../claims/Yin_C_F0601_v1.md#statement) | Hypotheses, nullity and applications of both alternatives. |
| [Finding](#finding) | [Pivots](../../claims/Yin_C_F0601_v1.md#argument) | Projected kernels and full and restricted differential images. |
| [Finding](#finding) | [Constant relations](../../claims/Yin_C_F0601_v1.md#relations) | Affine contradiction at either endpoint. |
| [Finding](#finding) | [First count](../../claims/Yin_C_F0601_v1.md#first) | Disjoint bases and specialization outside the pivots. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_F0601_v1.md#gradient) | Common low rank bound and uniqueness on large induced graphs. |
| [Finding](#finding) | [Germs](../../claims/Yin_C_F0600_v1.md#argument) | Independent parameters and specialization. |
| [Finding](#finding) | [Restrictions](../../claims/Yin_C_F0600_v1.md#marks) | Maximal minors and transpose induction. |
| [Finding](#finding) | [Slopes](../../claims/Yin_C_F0600_v1.md#count) | Differential ranks, inactive edges and deletion estimates. |
| [Finding](#finding) | [Strict expansion](../../claims/Yin_C_F0424_v1.md#pairs) | Transpose expansion, trivial joint kernels and spanning noise images. |
| [Finding](#finding) | [Branches](../../claims/Yin_C_F0597_v1.md#sets) | Infinite subsets, branch substitution and one extra value. |
| [Finding](#finding) | [Zero defect](../../claims/Yin_C_F0598_v1.md#uniqueness) | Invertibility at every site once the symmetric part vanishes. |
