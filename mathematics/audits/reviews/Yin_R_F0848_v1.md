---
author: Yin
---

# Independent review of the Lindeberg converse with unitary coefficients and separate linear terms

<a id="finding"></a>
## Verdict and scope

At 2026-12-27T23:08 UTC a separate agent for Yin independently reviewed the whole [candidate of 2026-12-27T23:04](../../claims/Yin_C_F0844_v1.md#statement).
The reviewer took no part in development and used the fixed argument, its specified inputs and the directly linked facts needed to check their use, without development discussions or other review findings.

The proof establishes the stated converse, the uniform finite order estimate and neighborhood under strictness, and the indicated modes.
I found no gap requiring repair.
This settles the indicated class in Axis A.1.
It gives no criterion for necessity outside the class, and the array assertions keep the polynomial and channel dimension fixed.

### Pairings and the reciprocal series

The coefficient of the reversed quadratic word is the adjoint, even for complex Hermitian \(\mathcal B\).
Noncrossing forces every position inside a pair to be paired internally.
Disjointness of the lists therefore forces an even number of interior quadratic positions, including when linear pairs surround entire quadratic words.
The parity in the quadratic subsequence selects \(U_j\) and \(U_j^*\) in one of the two orders.
Linear pairs carry \(H_l,H_l\).
Deleting innermost pairs cancels the entire matrix product without moving factors past one another.
The normalized trace of the remaining identity is one.
The shift by \(c\) acts on moment differences up to any fixed order by a triangular matrix with diagonal one, so removal and restoration preserve the asserted uniformity.

Failure of the strict bound would give models with errors less than \(\delta/r\) through order \(r\) as \(r\to\infty\).
For qualitative failure we can take \(\delta\) bounded below.
In either case a vanishing fraction of missing variance on the whole quadratic list would give a pure quadratic second moment error \(o(\delta)\) by edge telescoping.
The mixed terms have odd length and the remaining loss is \(\sum_l\ell_l^2 E(D'_l\mathbf1)\), impossible since each linear weight is nonzero.
Thus the retained quadratic list is nonempty, also when the linear list is empty.
If only one sign were retained, every retained coordinate would have strictly that sign on the diagonal by the nonzero row hypothesis, contradicting first moment agreement.
The one-dimensional sign case passes strictly since after orientation there is at most one negative eigenvalue, giving a sum strictly less than one.

In the [two-step recursion](../../claims/Yin_C_F0841_v1.md#formal), a fully paired path still switches between base and internal states an even number of times, because linear loops do not switch sides.
The internal block remains \((I-S(G)\mathcal B)^{-1}\) for the oriented coefficient matrix.
With base series \(zG\), the two linear loops contribute \(z^{-2}\ell_l^2S'_l(zG)\) before taking the reciprocal and scaling by \(z\).
This gives \(-\ell_l^2S'_lG\) in \(G^{-1}\) and \(+t\ell_l^2\) in the full inverse parameter.
Consequently the residual at \(G=th\) gains \(t^2\ell_l^2(\mathbf1-S'_lh)=t^2\ell_l^2 D'_lh\) at exact mean one.

Only quadratic tables with vanishing limiting share are replaced by full tables, at cost \(o(\delta)\) in each fixed averaged moment.
The fixed coefficients of the rooted series are bounded uniformly by the finite tree sums, so division by its normalized mean \(1+o(\delta)\) costs \(o(\delta)\) coefficientwise in sup norm.
Each omitted nonzero eigenspace vanishes on the retained coordinates and hence reduces \(Y=I-D(h)\) with restriction equal to the identity.
Its diagonal contribution on the full tables cancels its trace, with no change to the linear term.
The extra term of the residual starts at order two in \(t\), so the inverse of \((u,e)\mapsto(u+e\mathbf1,Eu)\) still controls the coefficient induction for \(\eta=o(\delta)\).

### Real estimates and analytic continuation

For \(u=hv\) of mean zero the two factorizations of \(Z=S(u)=-D(u)\) in the constrained argument remain valid, since they only use \(Eh=1\), positivity and the quadratic tables.
Thus the trace estimate using \(0\preceq S(hv^2)+ZRZ\preceq E(hv^2)I\) is unchanged.
Substitution for \(1/h\) in \(Ev^2\) adds \(t^2 E[h v^2(D'h)]\) and differentiating adds \(t^2 E[u(D'u)]\).
Symmetry gives their sum as the weighted square in (3), including diagonal pairs.
This preserves coercivity even if \(D'\) has negative eigenvalues.

Writing \(L=\sum_l\ell_l^2\), we have \(0\le D'h\le L\) on the real branch and \(\|D'\|_{2\to\infty}\le L\) for normalized site measure.
On every compact initial interval below the pole this gives bounded \(h,h^{-1}\), a uniform inverse on the mean zero compression, and the same recovery of the scalar and sup norm in the full derivative.
The extra polynomial term has uniformly bounded derivatives there.
On the resulting common complex disks the mean identity (4) follows by multiplying (2) by \(h\) and averaging.
The new term is bounded by \(|t|^2\|h\|_\infty^2\sum_l\ell_l^2 E(D'_l\mathbf1)\).
Together with \(C-R=C(I-Y)R\), this bounds \(\eta/\delta\) locally uniformly.
Its Taylor coefficients vanish in the limit at zero, and every subsequential holomorphic limit on the next disk vanishes on the overlap by uniqueness of the local solutions.
Since \(\delta\) is bounded, the smallness condition on \(\eta\) holds eventually at each succeeding real center.
Finitely many such steps suffice for each fixed endpoint below the pole.

The enlarged \(M_t\) still grows at most linearly in \(p=ta/(1-ta)\).
The retained top projection has \(\lim\sum_j\Pi_{jj}m_j/\delta>0\) because some retained coordinate projects nontrivially onto it.
Hence the positive loss in (10) divided by \(\delta\) grows at least as a positive multiple of \(p\) after taking the model limit inferior.
The extra real term of (4) is nonnegative.
The negative sums are bounded in the qualitative contradiction.
Under strictness \(c_t\) stays bounded away from zero up to the pole, so the negative difference is bounded by \(2gt\|A\| E\|D(h)\|=O(\delta)\) uniformly for late models at each fixed \(t\).
Both contradictions use the model limit first.

### Array and source checks

Each perturbed coefficient product changes by \(O_K(\epsilon)\) in normalized trace, with constants controlled by the fixed scalar coefficients.
For each tree the difference of the averaged weights is bounded by the sum of the missing means on its edges.
This gives \(O_K(\epsilon\delta)\) uniformly in channel order, including words absent at the center.
Each letter occurs in a coefficient of fixed positive norm, so a common smaller radius preserves activity.

The free output is bounded and selfadjoint for every polynomial tested before the affine change.
The compact mean limit reduction therefore supplies all table moments and the tail bound \(n m_j/(n-1)\) even for mixed terms without squares.
This is exactly the off-diagonal normalization after summing over ordered pairs.
With the specified centering and variances of the strict upper entries, the [selfadjoint array limit](../../claims/Yin_C_F0477_v1.md#arrays) applies under the two stated negligibility conditions for every coupling.
The [centered kernel](../../claims/Yin_C_F0510_v1.md#centering) gives convergence with bounded disk norms and hence convergence in all finite positive moments of the errors.
The [ordinary potential result](../../claims/Yin_C_F0393_v1.md#statement) applies with the additional raw diagonal bound.
Conversely the [Laplacian argument](../../claims/Yin_C_F0537_v1.md#modes) gives vague convergence of the means from local \(L^1\) convergence in probability, hence weak convergence since the limit has mass one.
Affine pushforward and its inverse preserve weak convergence, and the same kernel and moment arguments apply to the transformed probabilities.

The fixed project inputs cover the uses identified above.
I found no missing substantive source in this argument.
I checked the compact limit reduction and the general array and potential results as theorem inputs at their stated scopes, without a new audit of their underlying proofs or a Task completion review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0844_v1.md#statement) | Both tests, all active letters, uniformity, modes and affine changes. |
| [Finding](#finding) | [Pairings](../../claims/Yin_C_F0844_v1.md#words) | Ordered cancellation and scalar shift. |
| [Finding](#finding) | [Constraint](../../claims/Yin_C_F0844_v1.md#constraint) | Missing shares, additional loops, exact mean and omission. |
| [Finding](#finding) | [Derivative](../../claims/Yin_C_F0844_v1.md#derivative) | Quadratic form, uniform disks, averaged identity and pole. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_F0844_v1.md#transfer) | Perturbations, compact limit, tails and modes. |
| [Finding](#finding) | [Axis A.1](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Necessity on the active letters in the stated class. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling, diagonal and off-diagonal conditions. |
| [Finding](#finding) | [Spectral test](../../claims/Yin_C_F0842_v1.md#statement) | Retained multiplicities, orientation and strict estimate. |
| [Finding](#finding) | [Tree moments](../../claims/Yin_C_F0840_v1.md#uniform) | Normalized channels, site averages and missing mass. |
| [Finding](#finding) | [Mean constraint](../../claims/Yin_C_F0842_v1.md#reduction) | Formal contradiction, normalization and hidden eigenspaces. |
| [Finding](#finding) | [Paired paths](../../claims/Yin_C_F0824_v1.md#paths) | Base loop weights and first-pair recursion. |
| [Finding](#finding) | [Tangent bound](../../claims/Yin_C_F0842_v1.md#tangent) | Matrix order estimate and mean zero coercivity. |
| [Finding](#finding) | [Continuation](../../claims/Yin_C_F0842_v1.md#continuation) | Uniform inverse, local disks and normalized compactness. |
| [Finding](#finding) | [Pole](../../claims/Yin_C_F0842_v1.md#obstruction) | Projection estimate, negative sums and order of limits. |
| [Finding](#finding) | [Coefficient stability](../../claims/Yin_C_F0840_v1.md#transfer) | Telescoping and normalized trace bounds. |
| [Finding](#finding) | [Compact limit reduction](../../claims/Yin_C_F0843_v1.md#statement) | Forward implication (1) and (2) for every letter. |
| [Finding](#finding) | [Modes](../../claims/Yin_C_F0840_v1.md#statement) | Weak and potential implications with their respective hypotheses. |
