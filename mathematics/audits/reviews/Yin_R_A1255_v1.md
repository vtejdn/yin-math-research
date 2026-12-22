---
author: Yin
---

# Independent review of the diagonal injection and the separated singular intervals

## Finding

At 2026-12-22T19:51 UTC I independently reviewed the full [statement](../../claims/Yin_C_A1304_v1.md#statement) and [argument](../../claims/Yin_C_A1304_v1.md#argument) registered at 2026-12-22T19:47 UTC.
I was the isolated reviewing agent for Yin and took no part in proof development.
For this initial review I received the fixed claim, its mathematical inputs, the applicable rules and the [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) for scope.
I saw no development dialogue, defense or earlier review of this claim.
After forming my findings I checked the introductory clarification of 2026-12-22T19:49 UTC.
It now repeats the required division hypothesis on \(D_1\) for the alternative starting from rank loss.
I find the argument complete for the stated assertions.

### Evaluation and ideals

The word tests on paired marks converge because a relation in the pair is the conjunction of the two relations.
Finite products with separate markings preserve this convergence.
The common norm bound makes moments determine the weak limit of each polynomial singular law.
For an invertible limit pivot the relative inverse tail above \(M\) is bounded by the mass of the original law on \([0,1/M]\), arbitrarily small in the iterated limit.
The two inverse defects have ranks equal to the kernel trace, tending to zero.
Thus the localization acts modulo vanishing rank, and a change of representatives remains negligible after multiplication by any \(t_j\).

In [C1077](../../claims/Yin_C_A1077_v1.md#continuity-of-the-inverse-and-the-relations), tightness excludes the endpoint atom of the bounded transform.
Equation (5) there bounds the rank of the change in each polynomial matrix upon truncating the inverse transform.
This bound tends to zero as the cutoff decreases after taking the ultralimit.
This gives the joint limit rule used in C1191 in the tracial ultraproduct.
The inverse equations identify the unscaled limits on the standard copies.
The low spectral cuts give \(d(AB,uv)\le d(A,u)+d(B,v)\) by excluding from the low space of \(B\) the initial support of the map into the high space of \(A\).
With the corresponding sum estimate this proves both ideal properties and the inclusion \(I_FJ_F(t)+J_F(t)I_F\subseteq J_F^0(t)\).
No discreteness of ranks enters.

### Diagonals

Repetition reduces each coordinate to one of \(P,H,G\) and realizes every smaller assignment.
Coset decomposition preserves singular laws, so both ideals are respected and the denominator of (1) is contained in \(J_F(t)\).
The diagonal acts on the evaluation images by the same subgroup inclusion.

I checked the simultaneous inclusions in C1299, including the expectation identity obtained by moving finitely many unused positions and its use to retain centered words under the free product inclusions.
This identifies the entire unchanged ultraproduct together with the standard switched position.
Thus in (3) the scaled middle factor and both unscaled outside factors agree under the switch at the missing block.
Each summand cancels in pairs.

For the first comparison \(Q'_j\) projects to \(K\) on the marks.
The prescribed construction in C1303 applies with all unselected positions in the extra sequence.
At the last differing position the moving diagonal pairs with a standard word through just its Fourier coefficient there.
The factor expectation argument in C1303 reduces the projection to those tests even after earlier amalgamations.
The resulting orthogonality suffices for C1302 (4).
Its common multiplier has zero kernel by the tail estimate (2) there, and the bound on \(T(2rt)\) absorbs the integral of \(tT(t)\) with the stated choice of \(\epsilon\).
Thus the reduction to square integrable summands is valid without a moment assumption.
The nonempty signed coefficient sum is \((-1)^{h+1}\), so the paired limit vanishes.

In the second comparison only mixed choices require this vanishing, by equality of singular laws with the paired evaluation.
The empty choice is zero by reduction and the full choice is nonzero by selection, also when \(h=1\).
This contradiction requires no map \(Q_j\to K\).
Projection at a maximal subset isolates its coefficient on either side, invertible under the hypothesis on \(D_F\).
The [finite enlargement argument](../../claims/Yin_C_A1290_v1.md#independence-and-translations) applies because the defining matrices and any particular equality use finitely many positions, and both scale tests are preserved and reflected under enlargement.
A middle term on at most \(r\) positions misses one of \(r+1\) disjoint copies even after a permutation, independently of its multipliers.

### Rank and quantiles

The triangular inverse in C772 has the positive cross term required by the product formula.
With the signs of (4), elimination gives \(C+UR^\dagger V\) in the lower right modulo vanishing rank.
The pivot contributes \(q\) in the limit.
A surviving scaled class forces positive limiting rank on at least one moving test.
In the reverse direction, killing all of \(I_1\) would transfer both invertible changes of basis over \(D_1\) to the rank quotient and preserve the rank of the rectangular identity block.
This contradicts the assumed loss on \(P\).
The two separate group factors preserve each block law, so the summed trace gives \(2q+r\) against \(2q\).

For fixed \(0<v<r\), the rank exceeds \(v\) along the ultrafilter and the tail at every fixed positive threshold tends to zero.
Hence \(s_j(v)\) is positive there and tends to zero.
The open lower endpoint of the tail gives right continuity, including at atoms.
A bound for each smaller \(w\) suffices for tightness at \(1/s_j(v)\), with mass at least \(v\) above \(1/2\) in the limit.
Failure at every \(v\) supplies a smaller \(w\) with ratio tending to infinity by the ultrafilter property.
Decreasing \(w\) only enlarges the quantile on the relevant sets.

In (7) the two multiplier tails and the rank error cost at most \(3\delta/5\) in either direction.
The lower bound additionally loses at most \(\delta/5\) from the pivots, by weak convergence and zero limiting mass at zero.
Intersection with the error kernel costs at most its rank at the unchanged threshold.
Thus \(M\) can be fixed before \(v\), while the relevant index sets may depend on \(v\).
Subtracting the upper count from the lower gives \(v_{2i-1}-v_{2i}-2\delta_i=2\delta_i>0\) on the indicated half-open interval.
The consecutive gap ratio is the diverging quantile ratio divided by \(2M_i^2M_{i+1}^2\).
Only finite intersections of index sets are needed.
Clearing a common positive denominator scales both endpoints equally and preserves all ranks.

### Sources and limits

I found the source coverage adequate at these uses.
I checked the recorded [affiliated operations](../literature/AP18/readme.md#central-spectral-variables), [rank bounds](../literature/MSY23/Yin_U004.md#lemma-59-a-local-domain-aware-proof), [tracial expectation](../literature/AP18/readme.md#expectation-as-orthogonal-projection) and [amalgamated product](../literature/GY19/readme.md#the-two-factors-and-the-common-algebra) against the hypotheses used above.
I accepted these inputs at their recorded scope without a fresh audit of the original source proofs.
The final caution about logarithmic integrals concerns the insufficiency of rank data alone.
It supplies no fixed integral group-ring example of divergence and this review gives no A0006 completion finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1304_v1.md#statement) | Both fields, both scale ideals, (1), independence, support, rank implications, (2) and integral rescaling. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1304_v1.md#argument) | Whole argument through (7), with the two comparisons and all rank and quantile transfers. |
| [Finding](#finding) | [C810](../../claims/Yin_C_A0810_v1.md#evaluating-the-localization) | Inversion in the rank quotient and elimination at the given marked limit. |
| [Finding](#finding) | [C772](../../claims/Yin_C_A0772_v1.md#evaluation-and-the-radical) | Formal block realization and Schur elimination in (2)–(3). |
| [Finding](#finding) | [C1191](../../claims/Yin_C_A1191_v1.md#taking-limits) | Joint affiliated limits of tight variables and polynomial identities. |
| [Finding](#finding) | [C1299](../../claims/Yin_C_A1299_v1.md#statement) | Simultaneous construction and agreement on the algebra in (1). |
| [Finding](#finding) | [C1301](../../claims/Yin_C_A1301_v1.md#repeated-markings) | Subgroups of repeated markings, without the order hypotheses. |
| [Finding](#finding) | [C1301](../../claims/Yin_C_A1301_v1.md#counting-and-support) | Maximal subsets and direct limits for finite supports. |
| [Finding](#finding) | [C1302](../../claims/Yin_C_A1302_v1.md#passing-to-an-arbitrary-input) | Low cuts for products and the two directions of (7). |
| [Finding](#finding) | [C1302](../../claims/Yin_C_A1302_v1.md#statement) | Conditional normalization and (4) as used by C1303. |
| [Finding](#finding) | [C1303](../../claims/Yin_C_A1303_v1.md#statement) | Orthogonality in the specified construction and (2) for the paired assignment. |
