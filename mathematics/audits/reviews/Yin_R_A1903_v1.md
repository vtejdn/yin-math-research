---
author: Yin
---

# Independent review of the coset decomposition by commuting differences

## Finding

At 2026-12-26T10:09 UTC I found the full statement and argument of [C1936 v1](../../claims/Yin_C_A1936_v1.md#decision-initial), dated 2026-12-26T10:07 UTC, correct under the stated ordering condition.
I reviewed this proof for Yin as an isolated agent with no role in its development.
I formed my judgment from the fixed mathematics, its direct inputs and the relevant Task contracts before checking the selected decisions and review coverage of the dependencies.
I used no development discussions, drafts, strategy records or previous verdict on this claim.

### The induction and its two orientations

For \(C_i\cap C_j=x(H_i\cap H_j)\), the map \(xh\mapsto xhH_k\) has fibers indexed by the left cosets of \(H_i\cap H_j\cap H_k\) in \(H_i\cap H_j\).
This gives precisely (1), even when \(C_k\) misses the entire intersection.
The map on sites \(xH_i\mapsto xg_i^{-1}(g_iH_i g_i^{-1})\) is a \(G\)-equivariant bijection taking \(g_iH_i\) to the new base and \(H_i\) to the inverse coset.
Taking adjoints exchanges the two lamps and carries \(g_iU_{H_i}\) onto \(g_i^{-1}U_{g_iH_i g_i^{-1}}\).
Thus one may invert the whole list for a given step since each earlier test allows either orientation.

For the cover implication, after adjoining independent lamps for the covering list, remove one old difference at a time.
The expression with that factor omitted is fixed by the omitted involution and uses no lamps of that position.
Its bounded right cutoffs have support over the corresponding old coset by the fixed point test of C1934.
They retain the negative eigenvalue at every covering position, since two-sided unitary multiplication transports the right spectral cut and a sign leaves the absolute value unchanged.
Every label in that support is fixed by some covering involution, forcing its coefficient to vanish.
This proves the implication even for repetitions.
Within each initial class the intersection of its finitely many commensurate subgroups has finite index in every member.
The refined distinct cosets cover the original union and each refined space lies in its parent space.
The two-list kernel of C1934 or the zero case of C1931 (13) therefore gives the forward inclusion on the initial segment.
Commutation and the individual fixed point tests give the reverse inclusion for any length.

Intersections and both stabilizers lift by taking preimages under \(p\).
The indices are unchanged because \(p\) is surjective and its kernel lies in every lifted subgroup.
The earlier site sets for \(\Gamma\) carry exactly the quotient action of \(G\).
For \(w\ne0\) the last order-two lamp at each site embeds as the value \(w\), so the shorter product kills \(\Delta_w X\) in its required extension.
Induction applies to \(\Gamma\) without any torsion restriction.
The projection \(\Delta_w/2\) preserves the lifted spaces and fixes the sum.
Transporting one splitting by the same linear automorphism of \(W\) at every site preserves each singular distribution and hence gives the uniform bound in measure in (4).

### The correction and the cocycle

The errors sum to zero and each belongs both to its own space and to the sum of the others.
The common part of these lists lies over the finite union defining \(\mathcal S\).
The one-subgroup cover follows from C1934 (7) by repeating one covering coset as the extra coset if needed.
Thus each error lies in \(\mathcal B\).
On \(D=fK\), commuting \(v_w\) through \(U_{p^{-1}K}\) turns \(T_w\) into left multiplication by \(u_w u_{D,w}^*\).
In particular \(T_w\) fixes the \(C\) component.
Uniqueness by C1931 (8) and the negative eigenvalue of the error force this component to vanish.

For \(D\ne C\) a nonempty product of the first \(n\) distinct paired lamps has a nonzero value at \(C\), so the average projection there has trace \(2^{-n}\).
The left support of the projected component is dominated by that projection.
Taking the join over \(D\) and summing the geometric series gives a rank bound \(2|\mathcal S|2^{-n}\) for every finite tail after \(n\) in (5), uniformly in \(w\).
Its right support has the same trace, so the bound gives uniform Cauchy convergence in measure.
For a fixed initial sum, intersecting large right cuts of finitely many translates bounds its norm on the intersection uniformly in \(w\).
The uniform tails preserve this boundedness in measure in the limit.
Closedness of each single lifted space, the negative \(T_w\) eigenvalue and zero sum of the corrections preserve all requirements of (4).

Expanding the two differences of \(F_i\) cancels the terms in \(A_i(t)\) and leaves \(\Delta_t F_i(w,z)\).
The error after \(n\) corrections is consequently
\[
 F_i(w,z)-\sum_{j=1}^n(P_{j-1}-P_j)F_i(w,z)=P_n F_i(w,z),
\]
which tends to zero by the same rank bound.
Writing \(B=B_i\), the resulting symmetry gives \(B(w)+T_w B(z)=B(z)+T_z B(w)\).
Applying \(T_{w+z}\) to the left side gives \(-T_z B(w)-B(z)\), its negative.
The defect from \(B(w+z)\) is killed by every \(\Delta_t\) by symmetry and \(\Delta_{w+z}=\Delta_w+T_w\Delta_z\).
Taking \(t=w+z\) proves (6), including \(w=z\).

### Integration and descent

In the indicated matrix algebra the upper right entry of \(S_wS_z\) is \((h_w b_z v_w^*+b_w)v_{w+z}=b_{w+z}v_{w+z}\).
Thus \(S_w^{-1}=S_w\), and the entry bounds give tightness in the normalized matrix trace.
The positive units \(S_wS_w^*\) and their inverses are tight by squaring the corresponding singular values.
The finite-span averages are eventually invariant under each fixed translation.
In C872 (1) congruence with \(V=S_w^*\) translates the indexed family, so uniqueness for this same mean gives \(Q=S_wQS_w^*\).
Only bounded resolvents need to be averaged.
Any projection onto the kernel of \(Q_{22}\), placed in the lower corner, would be annihilated by \(Q^{1/2}\).
Hence \(Q_{22}\) is invertible in the affiliated algebra.
The lower right equation makes its inverse commute with \(v_w\), so right multiplication of the upper right equation by that inverse gives exactly \(\Delta_wY_i=B_i(w)\) after left translation by \(g_i\).
For the fixed remainder, each label over \(D\ne C\) has infinitely many distinct translates distinguished at \(C\).
Square summability of the bounded cutoffs forces vanishing there and subgroup restriction gives the asserted last lifted component.

In the doubled extension the two copies have the same sum.
For \(i<m\) the difference of the copies of \(Y_i\) belongs both to its own lifted space and to the sum of all the others.
The earlier pair intersections and the last coset \(C\) give the cover by the preimages of \(\mathcal S_i\), so C1934 (7) puts the difference in the sum on this cover when it is nonempty.
If the cover is empty C1928 (2) forces the difference to be zero.
Otherwise the representatives \(g_i^{-1}f_D\) lie in \(H_i\) and represent distinct cosets of \(p^{-1}K\).
C1934 (8) applied to the difference gives equality of the two residuals without requiring additivity of the retraction.
The swap preserves the conditioning subgroup and fixes the representatives.
Applying (9) there first to each copy subgroup and separately to \(p^{-1}H_i\) keeps the residuals in their respective copies and gives (7).
Bounded right cutoffs restrict the common residual to \(G\) and then to \(C_i\).

For the remaining \(Z\), intersecting the lifted list with the singleton list \(G\) gives the actual distinct cosets \(D\) of \(K\).
C1931 (2) supplies a decomposition in \(G\), and uniqueness in the lifted list identifies its components.
Removing the \(C\) component leaves just the non-\(C\) components of (7), each still in its earlier lifted space.
The earlier product kills this sum and restricts to the original product by the same identification of sites.
Its vanishing descends by the faithful subgroup inclusion, so the shorter induction in \(G\) completes (2).

### Consequences and evidence

Continuity gives closedness.
For (3), C1928 (4)–(8) give vanishing of the nonempty tuple product before any finiteness assumption on those tuples.
The cover argument removes the covered tuples.
By the finite coset covering argument of C1934 an infinite \(F_I\) covered except for finitely many points is already covered, leaving only tuples with finite \(F_I\).
The two expansions of the auxiliary product then have finite common support as in C1934, so C1928 (2) applies.
Over a covered point the negative eigenvalue kills every coefficient.
Over a point of \(E\) the \(2^m\) distinct lifts have alternating signs, giving the product applied to an element of \(\mathbb C[E]\).
Subtracting this element reduces to (2).
For the actual intersections every exceptional point belongs to some \(F_I\), and the reverse inclusion follows list by list.
C1928 (2) handles the wholly finite case, including empty common part.
The same reasoning applies entrywise in fixed finite sizes.
For exact relations, if \(x_s=\sum_{t>s}z_{st}\), replacing \(x_t\) by \(x_t+z_{st}\) preserves a zero sum on the remaining list and recovers \(z_{ts}=-z_{st}\).
Only the intersections at that step need the stated order.
The axes and free generator examples satisfy (1) by their common pair intersections, whereas each intersection line of the three coordinate planes has infinite image modulo the third plane.

I checked the selected input scopes against [R1901](Yin_R_A1901_v1.md#finding), [R1897](Yin_R_A1897_v1.md#finding), [R1894](Yin_R_A1894_v1.md#finding) and [R828](Yin_R_A0828_v1.md#finding).
I used their existing independent coverage for the underlying results and checked their applications here.
I accepted the retained FK86 finite-trace statements for the group and matrix algebras without a new audit of the original proofs.
The [A0006](../../tasks/Yin_T_A0006_v2.md#contract) and [A0003](../../tasks/Yin_T_A0003_v3.md#contract) contracts supply context only.
This finding gives no logarithmic control of the components, unrestricted three-direction theorem or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1936 v1 selection](../../claims/Yin_C_A1936_v1.md#decision-initial) | Fixed proposal of 2026-12-26T10:07 UTC and the roles of the selected inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1936_v1.md#statement) | All ordered lists, either orientation at each step, kernel, closure, auxiliary covers, actual intersections, matrices and exact relations. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1936_v1.md#argument) | Entire proof through (7), including uniformity, the telescoping correction, cocycle, integration, two-copy descent, consequences and examples. |
| [Finding](#finding) | [C1934 v1](../../claims/Yin_C_A1934_v1.md#decision-reviewed-two-directions) | Fixed point test, two-list kernel, one-subgroup cover, retraction (8)–(9), swap, removal of covered tuples, finite exceptions and (12). |
| [Finding](#finding) | [C1931 v1](../../claims/Yin_C_A1931_v1.md#decision-reviewed-common-direction) | Single-direction kernel from (13), uniqueness from (8) and descent to the original subgroup by (2). |
| [Finding](#finding) | [C1928 v1](../../claims/Yin_C_A1928_v1.md#decision-reviewed-finite-common-support) | Tuple product through empty-tuple removal, finite or empty common part, and recovery on the finite lifted support. |
| [Finding](#finding) | [C872 v1](../../claims/Yin_C_A0872_v1.md#decision-reviewed-resolvent-center) | Existence, uniqueness and affiliated congruence covariance of the center for the two-sided tight family and invariant mean. |
| [Finding](#finding) | [FK86](../literature/FK86/Yin_U001.md#measure-topology-interface) | Finite-trace completeness and continuity of sums, products and adjoints in measure. |
