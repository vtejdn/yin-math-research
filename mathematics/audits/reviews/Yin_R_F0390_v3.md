---
author: Yin
---

# Independent review of the unbounded two-moment multi-color product

<a id="bare-middle-product"></a>
## Finding and exact original-law scope

Review performed on 2026-12-01T23:22 UTC for Yin.
I audited the earlier real fourth-moment product and previously developed the favorable-size input in C376v10 and the original-column return in C376v15 for a separate F0013 family.
I did not develop the present multi-color tail defect equations, sparse polynomial Gram proof, choice of what to expose in the middle color or their use to control the original singular frames.
I used fixed v3 and its necessary fixed predecessors.
The earlier favorable-size and reverse-column results are used at their independently accepted scope and are not given a new independent review here.

The stated ordinary fixed-point result for \((c_0+T)(h+XY+YX+\sum\alpha_j Z_j YZ_j)\) holds at each prescribed complex \(\omega\) under every allowed coupling.
All colors have the original centered unit strict-upper variance and independent centered real diagonal laws with finite second moments, and either every upper law is real or every upper covariance has real rank two.
The free logarithm is finite.
For each fixed model, coefficients and point there is a deterministic increasing sequence of dyadic dimensions such that the ordinary normalized logarithm converges almost surely to this free value under each coupling.
The full almost-sure limsup equals the same value.
The conditional one-color projection has a broader support scope in the predecessor, but v3 does not assert this terminal result for arbitrary mixtures of axial, oblique and planar laws, or convergence on every dyadic size.

### Favorable original dimensions and independent flags

Both dyadic sums of the variance tail and its first-moment truncation are finite: interchange the positive sums and expectation to bound each by a constant times \(\mathbb E|\xi|^2\).
At \(m=\lfloor j-\log_2(j+1)\rfloor\) the selected indices have bounded multiplicity, and a summable positive sequence cannot have its product by \(j\) bounded below on every sufficiently large \(j\).
Taking the finite sum over all colors gives simultaneous \(N\Pr(|\xi|>T_N)\to0\) and \(\sqrt N\,\mathbb E|\xi|\mathbf1_{|\xi|>T_N}\to0\), \(N=2^j\), at the stated raw threshold and fixed \(C_*\).
A complete independent conditional-small array, Bernoulli flags and separately sampled conditional-tail values reproduce the original parent exactly.
The union of all their incident physical sites has expected \(o(N)\) size and can be bounded by a deterministic \(o(N)\) size with probability tending to one.
Each old prefix's own endpoint set remains independent of its complete conditional-small array, including its genuine diagonals.
This provides one common full-matrix endpoint-count guard without making a later raw border conditional on its flags.

The difference between the conditional-small array and its centered fixed-\(R\) core consists of the centered middle layer, the conditional-small mean and the genuine diagonals.
The middle variance is bounded by the fixed raw second-moment tail, its normalized cutoff is \(O((C_*\sqrt{\log N})^{-1})\), the mean costs at most \(\sqrt N|\mathbb E\xi^0|=o(1)\), and \(N\Pr(|d|>\epsilon\sqrt N)=o(1)\) for any fixed \(\epsilon>0\).
Jensen against an independent copy produces a symmetric whole-edge law even for dependent real and imaginary parts.
Each surviving even mixed edge moment is bounded in absolute value by the variance times the maximal size to the remaining power.
The normal dimension factor \(N^{1/(2\lceil10\log N\rceil)}\) stays bounded.
Consequently the fixed \(R\) then fixed \(C_*\) choices do yield an arbitrarily small operator difference on the favorable sequence, with a bounded core norm independent of the requested tolerance.
Only fixed precisions are used and their constants can be fixed before taking one-size limits.

### Entire sparse-site Gram, including the original complex mirror law

For a fixed selfadjoint auxiliary pencil on the bounded centered core, condition on its complement minor before taking the Schur inverse on deterministic \(D\) with \(|D|=o(N)\).
Cross coordinates at distinct ordered physical pairs are independent; their adjoint returns give the usual whole-complex second absolute variance, regardless of the ordering or pseudo-variance.
This makes the conditional mean of \(Z^*G_*Z\) site-scalar, with channel block the actual covariance map of the partial normalized trace and factor \((M-|D|)/N\).
The partial traces of the complement resolvent converge to the native free partial trace at the moving scale \(\rho\); the deterministic sublinear removal, bounded triangular cores and original rank concentration permit fixed-precision exponential deviations for the bounded resolvent traces.
On a fixed unit vector use the positive and negative spectral parts of the Hermitian real and imaginary parts of \(G_*\).
Each norm \(\|K^{1/2}Zv\|\) is convex and \(O_z(N^{-1/2})\)-Lipschitz in the independent bounded whole blocks, also on a rank-one real support.
Integrating the ensuing Gaussian fixed-size tails matches squared median and second moment to \(o(1)\).
A fixed fine net costs \(\exp(O(|D|))\), leaving the needed exponential bound.
The within-\(D\) block itself has centered scalar forms with squared coefficient sum \(O_R(1/N)\) at each net point.
The Schur inverse and its mean-field counterpart have uniform fixed-height inverse bounds.
For the path pencil on \(d+1\) auxiliary sites the only length-\(d\) walk between opposite ends is the desired ordered word, so the \(d\)-th resolvent expansion coefficient gives the requested word.
The Vandermonde inverse on \(d+1\) distinct imaginary points of size \(L\) costs \(O(L^{d+1})\), while the remainder is \(O(L^{-d-2})\).
Fixing \(L\) then testing these finitely many resolvents sufficiently accurately proves the word compression with fixed precision.
The bounded-core norm failures can have any fixed power, allowing the polynomial number of prefixes; the separate full parent base norm is paid just once.
Applying this calculation conditional on independent \(D=S_M\) and transferring through the small norm error yields the full finite list of sparse-site product Grams.

### Tail defect and the actual hidden middle entries

Only affine pencil entries change on flagged pairs, so a true low vector satisfies \(\mathcal L^0 f=\iota_{S_M}g+e\) for some \(g\) with initially unrestricted magnitude and \(\|e\|\le a_N\).
Direct exchange-pivot substitution gives \(f_v=X^0 w-g_u\), \(f_u=Y^0 w-g_v\), \(f_{r_j}=Z_j^0w-g_{p_j}\) and \(f_{p_j}=\alpha_jY^0Z_j^0w-\alpha_jY^0g_{p_j}-g_{r_j}\), up to bounded multiples of \(a_N\).
The root and last rows therefore give \(B^0w+\lambda q=J_0g+O(a_N)\), \(\epsilon A^0q+\lambda w=g_a+O(a_N)\).
Elimination yields \((A^0B^0-\omega)w=A^0J_0g-(\lambda/\epsilon)g_a+O(a_N)\).
At zero retain only \(B^0w=J_0g+O(a_N)\).
The columns \(1,x,y,z_j,\alpha_j z_jy\) are independent scalar polynomials; multiplying by \(c_0+t\) and adjoining \(-\lambda/\epsilon\) preserves independence because every leading \(t\)-word has a distinct tail.
Their positive definite tracial Gram and the sparse operator-norm comparison just checked give a fixed lower bound on *all* vectors supported on \(S_M\) in these columns.
Consequently \(\|g\|\le C(\|w\|+a_N)\) without a true tail-amplitude bound, and the graph gives a fixed norm for the root of every actual low unit vector.
The same reasoning applies to the actual adjoint level with the conjugated crossing.
For the two columns \(1,x\), minimizing over the arbitrary \(1\)-column value on the sparse set proves \(\|P_{S_M^c}X^0\iota_{S_M}z\|\ge c\|z\|\).
Every unit \(v\) thus retains a fixed amount of \(v\) or \(X^0v\) outside that set.

Freeze all the flags in this prefix, the other base colors, the base middle diagonal and **all** middle base links meeting \(S_M\).
This determines the full range of \(J\) (or \(J_0\)), because its only middle factors involving a defect vector are \(Y^0\iota_{S_M}\) and \(Z_j^0Y^0\iota_{S_M}\).
Its orthogonal complement has codimension \(O(|S_M|)\).
The remaining strict upper of \(Y^0\) on \(S_M^c\) still has independent original conditional-small entries.
For a fixed frozen test, left columns \(A^0X^0,A^0,A^0Z_j^0\), or \(X^0,I,Z_j^0\) at zero, have the uniform macroscopic singular count from the distinct monomials and the true background rank law.
Transfer to the non-middle base costs \(O(|S_M|)\) ranks and a bounded norm net.
A small panel inside \(S_M^c\) retains a fixed fraction of one right feature.
Eliminating all left adjoint images on that panel and on \(S_M\) prevents the reflected coefficient from entering the surviving rectangular formal map, with only \(O(|S_M|)\) additional rank removed.
One may freeze every other unseen middle coordinate after this fixed test is chosen.
The translated norm bound applies on that true independent conditional-small rectangle, whose centered second covariance and fixed bounded nondegenerate truncation are uniform for all large sizes.
The \(W^0\) norm and sparse Gram guards are charged by their own failure probabilities; they are not made additional conditioning events in this small-ball estimate.

The candidate right spaces of the clipped affine forms on \(X^0,Z^0\) and the coordinate spaces on \(S_M\) and other \(\sqrt N\) sites are measurable under this conditioning.
Their fixed-accuracy unit nets have entropy less than the conditional exponential margin by shrinking the rank fractions first; the extra support choices cost \(o(N)\) in logarithm.
The projection dropping \(S_M\) and the replacement by the base cost only sublinear rank.
Testing at the original or conjugated prescribed level excludes normalized true roots near all these spaces.
This gives root mass after the terminal punctures, and at nonzero \(\omega\) the last equation gives nonvanishing last component because \(g_a\) is supported on the already excluded \(S_M\).
In the channel border the terms with only small \(e_0,e_{r_j}\) leave the other coordinates acting on these nonzero components.
Otherwise the \(Y\) observation off \(S_M\) gives the affine \(X^0,Z^0\) residual on exactly the excluded root space.
This yields the fixed observation lower bound on both true old frames, independent of the original exceptional amplitudes.

### Initialization, real or planar terminal, and coupling

The compact native affine family is full at all chosen scales, including the zero point by the nonzero \(y\)-coefficient at a suitable commuting specialization.
The deterministic-background free lower count has a fixed positive window exponent with polynomial dependence on its normalized background second-moment bound.
In the genuine two-moment frozen-background comparison one clips at a slowly growing inverse power of the spectral window, prices the removed rank by the second moment, and keeps a positive exponent after this choice.
The remaining comparison errors are inverse powers of \(N\) times fixed inverse powers of the window, permitting \(t=N^{-\gamma}\) with \(\gamma\) sufficiently small.
Original bounded rank per upper-row group makes the resulting initial count below the window smaller than \(o(n/\log^3 n)\) outside summable fixed-rank deviations.
Layer integration and positive-log tails identify the initial retained logs with the finite free channel value.
The two physical trims start \(B_0=\lfloor n/\log^3 n\rfloor\) sites early; their inverse-polynomial \(a_N\) for the row estimates need not equal the larger lower window used for initialization.
At each true addition the previously verified low-space covariance gives the paired \(\sqrt{d/N}\) projected norm where needed, and otherwise the old moderate values give the required gains.
Thus the cumulative \(O(B_0\log N)\) logarithmic cost is \(o(N)\), and subtracting the two endpoint trims supplies the adjacent log estimate.

On the final original sites the residue targets and their real or complex phase symmetries come from v1 or v2 on the same polynomial and point.
Fixed-height true inverse comparison, rare small-fraction ranks and rank-closed approximation on a singular old prefix require only original second moments.
The sparse root puncture covers the \(O((HK)^2)<\sqrt N\) labels of the early and late boxes.
The raw independent future column is conditioned on its actual old history and the preexposed links internal to the new sites, not on favorable future flags.
The largest gap and successful regular prefixes use the polynomial norm guard, which is available under the original covariance by Markov on the Frobenius norm.
The true normalized top coefficients meet the fixed-degree two-copy tensor test because the squared product of \(2m\) independent site-difference norms is uniformly integrable; its requirement is two moments per site, not a higher moment of one site.
The reverse-column bound with \(H=\lceil\log^2(N+3)\rceil,\ K=\lfloor N^{1/25}\rfloor\) gives vanishing overall conditional failure and an \(O(H^3\log N/N)\) terminal loss.
These genuine future experiments are not changed by the auxiliary flags used to prove marginal bounds on the old properties.

At zero the scalar first factor has the required actual probability convergence along the same favorable sizes by the real affine or positive planar covariance result.
At nonzero levels the exact fixed pivot already gives the ordinary product logarithm.
The finite-variance fixed-point upper bound is available at every dimension and the lower-deviation failure on arbitrarily large dyadics can be made smaller than \(2^{-j}\) at accuracy \(1/j\).
The deterministic sequence so obtained uses only the native marginal laws.
First Borel--Cantelli gives almost-sure lower convergence there under every coupling and the original upper bound proves the all-size limsup.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Bare middle-color product](#bare-middle-product) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Bare middle-color product](#bare-middle-product) | [Exact bare original family](../../claims/Yin_C_F0387_v3.md#statement) | All-real or all planar, arbitrary prescribed complex center, finitely many raw laws with second moments, favorable dyadics and full limsup. |
| [Bare middle-color product](#bare-middle-product) | [Independent flags and sizes](../../claims/Yin_C_F0387_v3.md#argument) | Genuine fixed-law reconstruction, common sparse endpoint sets and norm comparison without conditioning future borders. |
| [Bare middle-color product](#bare-middle-product) | [Sparse-site moment comparison](../../claims/Yin_C_F0387_v3.md#sparse-moments) | Complex fixed-height Schur comparison on independent sublinear sets, true mirrored moments and finite Vandermonde extraction. |
| [Bare middle-color product](#bare-middle-product) | [Original low-frame defects](../../claims/Yin_C_F0387_v3.md#defects) | Actual bounded-base rows, sparse polynomial Gram lower bound, real and adjoint root tests without amplitude loss. |
| [Bare middle-color product](#bare-middle-product) | [Hidden original middle rectangle](../../claims/Yin_C_F0387_v3.md#hidden-middle) | Exact exposed coordinates, independent conditional-small projected tests, frozen slice nets, punctures and transversality. |
| [Bare middle-color product](#bare-middle-product) | [Bare original return](../../claims/Yin_C_F0387_v3.md#ordinary) | Two-moment initialization and ratio tests, common zero factor, actual future column conditioning and probability order. |
| [Bare middle-color product](#bare-middle-product) | [Real terminal](../../claims/Yin_C_F0387_v1.md#return) | Fixed-point true real Schur targets, old gap and finite column degree at the retained polynomial. |
| [Bare middle-color product](#bare-middle-product) | [Complex rectangle](../../claims/Yin_C_F0387_v2.md#rectangle) | Elimination of the reflected term, actual complex supports and permissions for the smaller middle cross array. |
| [Bare middle-color product](#bare-middle-product) | [Planar terminal](../../claims/Yin_C_F0387_v2.md#terminal) | Ordered real and planar probes at a prescribed complex point and rank corrections. |
| [Bare middle-color product](#bare-middle-product) | [Favorable-size argument](../../claims/Yin_C_F0376_v10.md#sizes) | Applicability of the established finite-variance modulus selection. |
| [Bare middle-color product](#bare-middle-product) | [Even-walk comparison](../../claims/Yin_C_F0373_v5.md#core-norm) | Upper and reflected mixed even moments after whole-edge symmetrization. |
| [Bare middle-color product](#bare-middle-product) | [Free affine count](../../claims/Yin_C_F0352_v1.md#statement) | Fixed positive singular-count exponent on a compact full family with a cutoff-dependent background. |
| [Bare middle-color product](#bare-middle-product) | [Genuine frozen-background comparison](../../claims/Yin_C_F0195_v4.md#free-background) | Polynomial-window bound and acceptable physical errors at two moments. |
| [Bare middle-color product](#bare-middle-product) | [Independent terminal rows](../../claims/Yin_C_F0376_v15.md#return) | Applicability of the established reverse-column and whole-site-selector calculation at the original squarefree degree. |
