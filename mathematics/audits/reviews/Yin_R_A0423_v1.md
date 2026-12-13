---
author: Yin
---

# Independent review of determinant inequalities on finite balls of a free quotient

## Finding

Reviewed at 2026-12-13T19:10 UTC for Yin.
I independently checked the entire [initial candidate](../../claims/Yin_C_A0481_v1.md#decision-initial) dated 2026-12-13T19:00 UTC, with unfiltered Git blob `4e38cf5b631dc8eb09c55197f1e384a311e9318e`.
I worked in a separate agent context and took no part in proof development.
I received the fixed input, scope and source locations without proposer dialogue, defenses or prior findings on this candidate.
I formed my conclusions from the statement, proof, [original question](../../tasks/Yin_T_A0007_v1.md#original-question) and mathematical inputs before consulting prior project reviews.

The proof establishes the stated comparison, both monotonicities, the equivalent pencil tests with the allowed loss, the nullity formula and both counterexamples for their respective compression procedures.
I found no substantive gap.
The sign in (3) for all pencils of C467 and the converse in A0007 remain open here.

### The two trees and the trace limit

In the copy \(x\Gamma\), moving the coefficient past \(x\) conjugates it by \(x^{-1}\), with \(g=xz^{-1}\) for the transition from \(z\).
Thus the finite matrix compresses \(A^*A\) with all intermediate sites allowed.
Right translation by \(a\) applies \(\alpha_{a^{-1}}\) throughout, preserving the trace since \(p\) is fixed.
At the identity copy the trivial free coefficient gives the group trace after restriction and division by the same \(\tau_\Gamma(p)=\tau_P(p)\).
The matrix trace sums all \(k\) coordinates.

In the tree of left multiplications a rooted walk translates freely, even with repeated sites.
For \(R\ge ml\) the possible ball centers form a nonempty finite convex set \(I\) containing the starting site of the representative.
If two adjacent centers together cover the walk, the one on the side of any chosen point of \(I\) lies in every required ball by convexity.
Each unoriented edge has one positive label and one initial endpoint.
Counting incident edges therefore gives \(4|I|-(|I|-1)\), leaving multiplicity one after subtraction, including degree zero.

Cutting the two edge neighborhoods gives the four half-balls up to translation.
Each branch occurs in three half-balls, also with the empty-branch convention at \(R=0\).
This proves (6).
For the interpolation on each set, every changed block has both indices in the indicated neighborhoods of the cut because its propagation is at most \(l\).
Cyclicity permits compression of the traced derivative to that support.
Its trace bound \(2k|B_l|\) times the norm bound \(2M\|h'\|_\infty\), plus at most \(k|h(0)|\) for the omitted root, gives the claimed estimate.
The absolute coefficients in (6) sum to nine.
Approximating \(h'\) uniformly and matching \(h(0)\) therefore controls the differences uniformly in \(R\) after passage on each fixed finite set.
It also controls the target by the uniform error in \(h\) times \(k\).
Together with eventual polynomial equality this works for each \(t>0\) without uniformity down to zero.

### Monotonicity and the singular term

For \(t>0\), minimizing the quadratic form leaves the lower bound \(tI\) on each Schur pivot.
Triangular elimination makes the increment exactly the logarithm traced on the new block.
Enlarging the minimizing space decreases the pivot, and integrating the inverse order inequality preserves this comparison for the logarithms.
In the tree of right multiplications the new vertex \(x\) has just one neighbor in the connected old set.
For each positive \(s\) the two possible overlaps are \(xs^{-1}\in K\) and \(xs\in K\).
Exactly one occurrence over the two labels overlaps.
The old union contains both \(K\) and \(Ks\), so right translation and the pivot comparison bound each new cost by \(\delta\), even after another site is added.
The total is at most \(3\delta\) even for negative increments.

For the derivative, the old compression of the new inverse dominates the old inverse by the opposite Schur comparison.
Each double count pairs the two copies belonging to one internal edge of \(K\).
Discarding the child's contribution at every such edge leaves three copies per nonroot site and four at the root, proving the derivative inequality.
This also covers a singleton.

For fixed \(t\) the infimum over radii gives the full trace.
Subtracting \(\nu\log t\) then leaves only the positive spectrum, where a rational sequence decreasing to zero and monotone convergence give (1), allowing \(-\infty\).
No monotonicity of the corrected expression in \(t\) at finite radius is required.
When \(\nu=0\), faithfulness and extension by zero imply injectivity of each Gram compression.
Its entries are restrictions of integral coefficients over \(\Gamma\), so the assumed bound ensures finite individual limits.
The two infima commute, giving (2).
For (8), division by the negative \(\log t\) reverses both comparisons, and bounded convergence on each spectral interval recovers the zero masses without determinant class.

### The central test and pencil reduction

In the Laurent ring notation of C467 the action fixes the order-two class of \(t^{-1}e_1\).
In C470 the dyadic central projections have successive differences of weights \(2^{-n-1}\), giving the full logarithm as a weighted sum on the normalized negative summand.
Conversely the integral tests \((1-j)(A^*A)^m\) have full logarithm \(r\log 2+m\mathcal P_{G,-}(A)\) with \(r\) independent of \(m\).
This checks both directions for \(P\) and the transfer of the kernel bound from \(\Gamma\).
Equation (1) now tests every size, radius and allowed rational parameter in (3).

The proof of C408, equation (8), uses no discreteness assumption for the maximization.
For the two free generators its two auxiliary rows have ranks \(\operatorname{rk}_\Gamma(YW^\alpha)\) and \(2\operatorname{Tr}_\Gamma W\) on the three transported copies, with equality in the joint kernel estimate at the expected support.
On each central summand \(AW=[Y_i\alpha_{u_i}(W)]_i(u_i I_k)_i\), with the last factor a column.
The trial value is thus at most the dimension of the kernel inside \(W\).
The two nonnegative deficits sum to zero at the unrestricted maximizer with inherited traces.
Rescaling the chosen summand gives (7) with an attained maximum.

The suffix equations solve in increasing length, including \(z_{u^{-1}w}=u^{-1}z_w\), while the pencil itself uses only positive letters.
The triangular pivot has integral inverse and unitary diagonal, hence zero ordinary logarithm.
The extra identity blocks on the output chain leave the pivot unchanged and give exactly the superdiagonal shift after elimination.
The kernel of \(C\) reduces the chain, yielding one copy of its nullity and only unit positive singular values there.
Back substitution on the complement needs only injectivity.
The triangular determinant formula with inherited traces gives \(n\mathcal P_{P,p}(C)\) there even for value \(-\infty\).
Empty corners contribute zero.
Both shears and their inverses have bounds independent of \(n\).
By C347 the correction for each lies on a complementary projection of trace \(\nu\), since the ordinary shear logarithm vanishes and the square matrix has equal kernel and range defect dimensions.
Thus \(-b\nu/2\le 2n\mathcal P_{P,p}(A)+c\nu\) excludes divergence and every negative value for fixed \(A\).
This uses only the chain calculation of C474 and the metric identity of C347, without assuming \(D(P)\).

### The examples

Free coordinates retain their regular trace on either allowed summand.
For the incidence row, infinite \(y\)-orbits imply injectivity of its adjoint, giving nullity one for the square matrix.
Finite separating permutations of reduced paths and products of their finite images give soficity of \(F\), so ES05 supplies the nonnegative target.
The \(2|U|\) oriented edges for connected \(U\) are distinct and connected in the ambient tree.
Every row deletion of the incidence matrix has minor of absolute value one by leaf removal.
The Gram determinant is consequently \(2|U|+1\), and restriction to subsets preserves column independence.
The ball and edge sizes give \(F_R(0)=-R\log 3+O(1)\), despite zero finite nullities.

For \(1+y\), Haar measure and the factorization of \(1-z^2\) give zero logarithm and nullity, hence both targets for the doubled selfadjoint matrix vanish.
In its bipartite graph an identity label cannot be followed by another on a reduced walk.
Deleting such labels leaves like signs at each new adjacency, so no reduced cycle occurs.
The rooted labeled trees at the two signs are isomorphic by matching successive labels.
After zero edges are removed, each component away from the root path belongs to two of the three truncated balls.
Gluing along either active label joins two paths on \(R+1\) vertices to form one on \(2R+2\) vertices.
The resulting difference is \(2(h_{2R+2}-h_{2R+1})\).
The recurrence gives \(P_{2R}(0)=(-1)^R\) and \(P'_{2R+1}(0)=(-1)^R(R+1)\), hence the signed kernel count \(-2\) and logarithm \(-2\log(R+1)\).
This second calculation compresses \(H\) itself and leaves (2) intact.

### Source coverage and limits

I found no missing substantive source input.
I checked the cited C arguments at the interfaces above and compared the group, central test and rank inputs with [R408](Yin_R_A0408_v1.md#finding), [R412](Yin_R_A0412_v1.md#finding) and [R350](Yin_R_A0350_v1.md#simultaneous-ranks).
I accept bounded multiplicativity, triangular factorization and the sofic determinant theorem at the scopes of the source units below.
In particular normalized corner weights become inherited traces upon rescaling, and ES05 omits zero and leaves the matrix trace unnormalized.
I did not re-audit those original papers or the full proofs behind the project inputs.

I checked Austin arXiv v3, pp. 6–7, 28 and 146, and Bowen arXiv v2, p. 12, directly for the comparisons.
Inverting indices in Austin's (1.4) gives \(B_R\cup B_Rs^{-1}\), whose translate by \(s\) gives the same two-set value.
The finite complex Gram determinants, conditional inequality and regular representation discussion there and the partition splitting in Bowen agree with the uses stated.
For the scalar periodic comparison I used the recorded BBGSS23 inspection including its positive edge hypothesis.
These comparisons supply no premise of the operator argument.
I did not audit the comparison papers in full or assess priority.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A0481_v1.md#decision-initial) | Fixed open candidate and its declared inputs before adoption. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0481_v1.md#statement) | All quantifiers, traces, both monotonicities, (1)–(4), (7), the uniform loss and both failures. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0481_v1.md#argument) | Whole proof including (5)–(8), central cut, chain bounds, examples and source comparisons. |
| [Finding](#finding) | [C467](../../claims/Yin_C_A0467_v1.md#decision-reviewed-explicit-extension) | Group, action, central involution, LEF kernel, nonsofic context and free path separation. |
| [Finding](#finding) | [C470](../../claims/Yin_C_A0470_v1.md#decision-reviewed-central-projection) | Equivalent normalized central test for both groups and the kernel bound. |
| [Finding](#finding) | [C408, (8)](../../claims/Yin_C_A0408_v1.md#the-smallest-maximizing-projection) | Unrestricted maximum for bounded coefficients and passage to the selected cut. |
| [Finding](#finding) | [C408, suffixes](../../claims/Yin_C_A0408_v1.md#all-matrices-and-the-two-closures) | Integral equations for both letter signs and determination of the auxiliary coordinates. |
| [Finding](#finding) | [C474](../../claims/Yin_C_A0474_v1.md#a-chain-with-bounded-kernel-dimension) | Positive diagonal chain and fixed nullity under repeated realization. |
| [Finding](#finding) | [C347](../../claims/Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric) | Complementary projection correction under left and right shears, including divergence. |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Finite tracial multiplicativity for Schur elimination. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Triangular shears, unitary pivots and injective corner with inherited trace. |
| [Finding](#finding) | [ES05](../literature/ES05/Yin_U001.md#es05-u001) | Theorem 5 for the free group with the omitted-zero convention. |
| [Finding](#finding) | [Austin](../../literature/pdf/Aus25.pdf#page=7) | ArXiv v3, (1.2)–(1.4), (4.11), (13.8)–(13.9), comparison only. |
| [Finding](#finding) | [Bowen](../../literature/pdf/Bow10--arxiv-v2.pdf#page=12) | ArXiv v2, Proposition 5.1, comparison only. |
| [Finding](#finding) | [L16](../../ledger/Yin_L_A0016_v1.md#setting-and-inspected-sources) | Recorded BBGSS23 Theorem 2.1, (2.6), scalar comparison only. |
| [Finding](#finding) | [L15](../../ledger/Yin_L_A0015_v1.md#a-geometric-index-mechanism-beyond-algebraicity) | Positive edge restrictions on that comparison. |
