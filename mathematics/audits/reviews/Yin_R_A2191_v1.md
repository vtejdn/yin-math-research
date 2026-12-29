---
author: Yin
---

# Independent review of invariant random bases and the retracted Fox module

## Finding

At 2026-12-29T02:43 UTC an isolated agent for Yin reviewed the complete [initial proposal in C2226](../../claims/Yin_C_A2226_v1.md#decision-initial).
The reviewer had no role in developing the proof and received the fixed proposal, its required C2220 input and the governing instructions without prior review findings or development discussion.
The argument establishes the stated conclusions.
In the invertible case the basis assertion means that one deterministic basis works for the whole group.
Uniqueness would be false, since negating every member gives a different permuted basis.

### Regular solutions and the two density questions

Inverting the group index turns \(v(hg)\) into left translation by \(g\), so the annihilation tests on translated rows use precisely the regular solutions of the presented module.
For bounded covariant matrices the expected diagonal trace compares initial and final projections by translating each squared entry to the other endpoint and applying this equality to the polar partial isometry.
Countability and covariance give faithfulness.
The finite offset and mass restrictions bound both row and column sums, and only finitely many intermediate rows contribute to each exact product row.
Thus the sum over identity row types of the probabilities of an incorrect row tends to zero and bounds the rank error.
Restriction to the rows retained at a fixed earlier stage justifies the reverse inference from vanishing ranks.

For finitely many free orbits, uniqueness of the basis expansion gives \(BU=D\) even after all other coordinates are discarded.
Together with \(QU=0\) this bounds the limiting ranks of \(U_l\) below by \(\operatorname{tr}D\) and above by \(\operatorname{tr}P\), since \(QU_l\) and \((1-P)U_l\) have equal kernels.
For \(WP=0\) the latter estimate on the complementary part gives \(WU=0\) by the reverse inference.
Exhausting the free orbits leaves only terms with infinite stabilizer, each killed by every regular solution.
Conversely, on rows with all free terms included and the product exact, \((1-U_lB_l)P\) vanishes.
Taking the truncation limit first and then exhausting the orbits gives the reverse trace bound because \(U_lD=U_l\).
In the labeled case every possible value at each identity label has a unique free orbit representative and translating index, giving one unit of trace per label type.

Translation and freeness identify the expected size of a column's support with the sum over generator types of the expected numbers of terms from that orbit.
Under the stated moment bound, countability makes all columns finite simultaneously.
Whole-column truncation retains exact solutions and recovers the lower bound from \(BU=D\), hence exhausts the kernel dimension.
In the free tree example distinct negative words give independent predecessor choices, and iteration of the offspring generating function from zero tends to one.
Finite substitutions therefore invert the map from the unchosen edge generators almost surely at every vertex.
Leaf removal kills every finite flow although the adjoint is injective and the nullity is one.

For the adjoint, freeness on nonzero elements makes the full \(1-UB\) a matrix of relations.
The countable choices of finite expressions translated from identity rows give \(QTQ=Q\) before any truncation.
Deleting the rows of \(1-QT_l\) that fail to annihilate \(Q\) loses rank tending to zero.
Before deletion the adjoint fixes \(\ker Q^*\), and after deletion every column of the adjoint is a finite solution.
This proves density without a moment bound.

### Retractions and the specific free kernel

The [relative graph calculation](../../claims/Yin_C_A2220_v1.md#what-a-direct-summand-would-require) uses finite paths and relator products and works over the stated countable base without a finite presentation of that base.
The free kernel acts regularly on the cosets, so the cokernel restricts to its augmentation ideal, free by the tree boundary calculation even in infinite rank.
Splitting over the kernel suffices for injectivity after coinvariants.
The indexed presentation and exponent sums give precisely the retracted rows.
A complex dependence of finite support would give a rational and then integral dependence on that finite submatrix.
Adjoint density and squareness would thus force zero nullity, contrary to the orbit formula for a nonempty basis with free orbits in a countable module.

For the [specific presentation](../../claims/Yin_C_A2220_v1.md#the-group-and-the-two-matrices), cyclic projections satisfy the valence condition for the [permutation bases](../../claims/Yin_C_A2220_v1.md#permutation-bases).
The \(t_0\)-axis in the relevant \(J\)-tree contracts to one vertex.
Any other finite orbit of contracted vertices would require a power preserving another coset of \(\langle t_0\rangle\), excluded by the axis stabilizer of a conjugate of a basis letter.
The remaining auxiliary letters and roots with trivial coset stabilizer have infinite orbits, and a nontrivial \(G\)-component moves the first index with infinite order.
This checks the fixed words and fixed sums.
The root projection separates different \(J\)-cosets.
Within one tree, a nonzero-index edge contributes modulo the \(y\)'s a nonzero increment that cannot cancel with a distinct outgoing increment at the same vertex, since the full tag sum differs from every singleton.
The surviving coordinates are separate for each \(g\), proving pairwise trivial intersection.

An invariant law on countably many finite supports assigns positive mass only to supports with finite orbit under the fixing element.
Consequently each \(E_P\) is spanned by a disjoint part of the sampled basis, giving the direct sum and covariant projection.
The distinct \(t_i\)-cosets survive the final coordinate projection while the zero and tag cosets disappear, giving \(AV=I\) with the indicated order of multiplication.
The rank error of \(AV_l-I\) tends to zero, so square \(A\) is injective.
Left multiplication by \(A\) then preserves the rank of \(V_lA-I\), which tends to zero by the first estimate.
Restricting to previously retained rows gives \(VA=I\) almost surely.
Uniqueness of finite row preimages from \(AV=I\) forces the translates of identity rows, hence an integral group ring inverse.
Conversely eliminating the singleton letters and applying that inverse leaves exactly the zero-edge identifications.

Abelianization distinguishes the members of each free basis.
The same finite-orbit argument applied to each marked lift would force the \(x\)'s to generate the free kernel.
In the proposed quotient every \(v_i\) has nonzero exponent vector by invertibility after augmentation.
Thus the points exchanged by \(z\) avoid the root, and repeated endpoints create no conflict since each \(y_i\) receives only one prescription on the new points.
The relation \(o v_i z y_i=o y_i z\) makes the image subgroup fix \(o\) while \(y_1\) moves it.
This gives the required contradiction for every positive size.

### Source scope

The declared C2220 input supplies the interfaces used above.
I found no missing substantive source input in the local deductions.
This review covers neither the other results of C2220 nor a separate external source audit, priority search or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2226_v1.md#statement) | Both identities, labeling, density hypotheses and example, Fox obstruction, existence of a common permuted basis in the invertible case and both classifications. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2226_v1.md#argument) | Whole proof from the trace estimates through the permutation action, including all uses of C2220. |
| [Finding](#finding) | [C2220](../../claims/Yin_C_A2220_v1.md#decision-reviewed-relative-fox) | Relative graph module, indexed presentation, cyclic permutation bases and specific retraction at their applications in C2226. |
