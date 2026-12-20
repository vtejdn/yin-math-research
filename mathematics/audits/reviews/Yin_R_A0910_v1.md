---
author: Yin
---
# Brown convergence under a logarithmic moment

## Finding

At 2026-12-20T13:33 UTC I independently reviewed the full [statement](../../claims/Yin_C_A0952_v1.md#statement) and [argument](../../claims/Yin_C_A0952_v1.md#argument) of C952 at its [initial decision](../../claims/Yin_C_A0952_v1.md#decision-initial) of 2026-12-20T13:29 UTC.
I was the isolated reviewing agent for Yin and took no part in developing the proof.
I read the claim and the relevant [A0009 contract](../../tasks/Yin_T_A0009_v1.md#contract), then checked the cited arguments, source units and original passages needed below.
I received no development discussion, author defense or previous finding on this claim.

The argument establishes the weighted identities, the full subsequential description, all four equivalent tests and the matrix assertions under (1).
I found no unresolved mathematical step or missing source at the scope used.
This is a result on scalar translates in probability trace and does not settle the full matricial and algebraic contract of A0009.

### Logarithmic tails and source verification

The quantile estimate in [C944](../../claims/Yin_C_A0944_v1.md#removing-boundedness) gives a common Lipschitz bound in the translate for each bounded Lipschitz test.
The full area set is dense, so this gives weak convergence even at zero.
For \(Y=\log^+a\), the quantity in (5) for \(R\ge1\) is the expectation of \((Y-\log R)_+\).
Above \(2\log R\) this dominates \(Y/2\), and \(\log(1+a)-Y\) lies in \([0,\log 2]\).
Thus subtracting bounded truncations in (1) gives exactly the uniform integrability needed, also on bounded disks after translation.

I checked [HS07, Definition 2.1](../../literature/pdf/HS07--author.pdf#page=3), [Theorem 2.7](../../literature/pdf/HS07--author.pdf#page=8), [Proposition 2.14](../../literature/pdf/HS07--author.pdf#page=15) and [Lemma 2.20, (2.51)](../../literature/pdf/HS07--author.pdf#page=19) against [U002](../literature/HS07/Yin_U002.md#affiliated-brown-probability).
Finite \(\ell\) is equivalent to membership in \(M^\Delta\), preserved by scaling by \(1/R>0\).
Theorem 2.7 uses the full logarithm, permitting \(-\infty\), and gives a probability with the stated potential and Laplacian normalization.
Scaling in Proposition 2.14 and (2.51) give the Brown bound in (5) directly.
Only the later integration in the proof of Theorem 2.19 concerns a power moment.
Consequently the Brown laws are tight and \(J\) converges along each weakly convergent subsequence, since \(\log(1+r^2)\le2\log(1+r)\).

There is an adjoint slip in the auxiliary [proof of Lemma 2.23 on p. 21](../../literature/pdf/HS07--author.pdf#page=21).
With \(S^2=U|S^2|\), the upper right block for the claimed determinant equality must be \(S^2+U=U(|S^2|+I)\), with its adjoint below.
The added block with identity diagonal remains positive for this choice.
I checked the required estimate independently of that proof using the existing [power calculation in C927](../../claims/Yin_C_A0927_v1.md#what-a-single-power-sequence-can-force) linked by [U002](../literature/HS07/Yin_U002.md#powers-and-reciprocals).
For \(H(X)=\tau\log^+|X|\), the two contractions there and [multiplicativity](../literature/HS07/Yin_U001.md#affiliated-logarithms) give \(H(S^n)\le nH(S)\).
The intervening product of the two truncated moduli has contractive inverse, so its full logarithm gives its positive logarithm in trace.
The power image in [Proposition 2.15](../../literature/pdf/HS07--author.pdf#page=16), (2.18) applied to \(S^n\) and the singular shift bound by one give
\[
  n\int\log^+|w|\,d\mu_S(w)\le\log 2+H(S^n)\le\log 2+nH(S).
\]
Division by \(n\) and passage to infinity verify (2.51) for every \(S\in M^\Delta\) without the later convergence hypothesis of C927.
I accept the stated external inputs at statement and applicability depth.
I did not re-audit the full source proofs of the Brown representation, multiplicativity or the auxiliary dyadic inequalities.

### Weights, mixed traces and convergence

The affiliated segment formula in [C944 (1)–(3)](../../claims/Yin_C_A0944_v1.md#arbitrary-affiliated-translates) applies before any moment condition.
I checked the quantile cuts, passage by truncation using [measure continuity](../literature/FK86/Yin_U001.md#measure-topology-interface) and normalization of the cutoff mass by circular growth.
At almost every \(z\) the endpoints have finite logarithms in expectation by Theorem 2.7, so the scalar identity [C946 (5)](../../claims/Yin_C_A0946_v1.md#the-two-ways-of-averaging-the-logarithm) applies.
The segment gap gives \(2(V_T-U_{\mu_T})=\pi W_T\) by integrating the nonnegative squared difference.
For a segment variable \(s\) with endpoints \(x,y\), \(\frac12\log^+(s/R^2)\le\log^+(\sqrt{x}/R)+\log^+(\sqrt{y}/R)\).
The area error for clipping its half logarithm below \(\delta\) is \(\pi\delta/2\) by C944 (3).
The corresponding error for a probability potential at distance \(\epsilon\) is at most \(\pi\epsilon^2/2\) by radial integration.
Taking both cutoffs equal to one controls both negative parts in unweighted area.
The positive parts grow at most as a common constant times \(1+\log(1+|z|)\).
These estimates give uniformly small weighted spatial tails because \(\theta\) tends to zero and the growth bound is integrable against \(\theta\,dA\).

The factor \(2/\pi\) gives radial density \(4r/(1+r^2)^2\) after angular averaging.
Inversion cancels the integral of \(\log r\), and differentiating the integral of \(\log\max(r,b)\) gives \(b^{-1}\int_0^b4r(1+r^2)^{-2}dr=2b/(1+b^2)\).
The preceding bounds justify Fubini, giving (6) and (2) with the stated constants.
Zero excess forces equality of the two bounded inverses at a positive scale by positivity and faithfulness.
Inverting in the affiliated algebra and canceling the translation terms gives \(T^*T=TT^*\), also sufficient.

For [C947's recovery argument](../../claims/Yin_C_A0947_v1.md#recovering-the-segment-laws-under-scalar-convergence), (5) suffices for pointwise convergence and local boundedness of the clipped logarithmic traces at fixed positive scale.
Distributional convergence and unit mass give weak convergence of the cutoff laws.
The mixed trace times area is their integral against \(\pi(s+u)^{-2}ds\), of mass \(\pi/u\).
The block resolvent bound \(u^{-1/2}\) gives Lipschitz constant \(u^{-3/2}\) for each positive inverse and \(2u^{-5/2}\) for the mixed trace.
Averaging on small balls now gives pointwise convergence.
Integrating the inverse squares in the parameter and differentiating near one determines every positive power of \((1+s)^{-1}\).
Total mass fixes the remaining constant on the compactification, whose identified law has no mass at infinity.
This proves segment convergence and, with the marginal inverse squares, convergence of \(e_{T_j}\) in local area and scale \(L^1\) away from zero.

The two clipping estimates and the weighted spatial bounds therefore give global weighted \(L^1\) convergence of \(V_{T_j}\) and, along the indicated subsequence, of \(U_{\mu_{T_j}}\).
Subtraction gives the asserted limit for \(W_{T_j}\).
Fatou in the scale integral forces \(D\ge0\) almost everywhere.
Shrinking disk means give the order at every point, including infinite negative values, by [C947's circular averages](../../claims/Yin_C_A0947_v1.md#recovering-the-part-at-scale-zero).
Formula (6) identifies the weighted mass.

Subtracting \(u^{-1}I\) from both inverses costs a factor two in the squared norm estimate and the two marginal traces coincide.
This gives \(2/\pi\) times the logarithmic bound in C952 for \(u\ge L\).
For \(L\ge1\), \(\log(1+a^2/L)\le2\log(1+a)\), and on bounded \(a\) it decreases uniformly to zero.
Thus (5) controls large scales uniformly on each disk.
For a bounded continuous test its value at zero is integrated using the spatial marginal.
The difference tends uniformly to zero near that slice on each disk, and the total masses are bounded.
The spatial and large-scale estimates leave only compact positive scales, proving weak convergence in (3).
The minimum of the two weighted densities converges in integral by domination by \(\theta e_T\), so the limiting weighted absolute error equals \(\int\theta D\,dA\).
Zero weighted defect forces equal potentials almost everywhere and hence equal laws by the Laplacian.
Tightness passes these tests to the full sequence, and continuous cutoffs at zero detect any positive defect.
Conversely the limiting integrable density has arbitrarily small mass near zero, which transfers by \(L^1\) convergence.

### Matrix selection

For a difference \(E\), the proportion of singular values above \(t>0\) is at most \(\ell(E)/\log(1+t)\).
The truncation in [C950](../../claims/Yin_C_A0950_v1.md#necessity-and-a-matching-observation) therefore preserves translated weak limits by the rank count and the norm shift.
Integrating the count estimate for a sum from \(R\) to infinity against \(dr/r\) bounds its tail at \(2R\) by the two tails at \(R\).
Vanishing \(\ell(E_j)\) gives uniform integrability by discarding a finite initial segment and then controlling that segment separately.
This proves preservation of (1), even for full rank differences such as \(I/j\).

I checked [C948 (1)–(2)](../../claims/Yin_C_A0948_v1.md#a-finite-matrix-estimate) including the empty-minor convention.
The principal minors give the deterministic upper error \(h/n\).
Selecting the last \(m\) row phases and the first \(m\) column phases forces exactly the chosen minor, and the Gaussian frame estimate bounds each inverse half moment by \(C^m(n^m/m!)^{1/4}\) for an absolute \(C\).
Thus the exponential bound is independent of the input norm.
The Gaussian area average ignores the finite exceptional sets and controls local area norms on every disk.
Since \(h_j/n_j\to0\), the error admits deterministic selections tending to zero and the probability bound is summable for strictly increasing sizes at each fixed tolerance.
For general sizes every subsequence admits a further one with the average error tending to zero almost surely, with no independence between sizes.

All allowed changes have \(\ell\le(k_j/n_j)\log 2\).
Consequently the [compactness and comparison argument](../../claims/Yin_C_A0948_v1.md#compactness-and-the-maximal-law) uses the weighted potential convergence just checked, which implies local area convergence.
The normalized determinant gives the empirical potential with algebraic multiplicities.
Along any convergent subsequence of the clipped functions, the distributional Laplacian identifies a unique selected law, giving deterministic convergence and convergence in probability for the random selection, almost surely for strictly increasing sizes.
The upper determinant bound followed by disk means orders every competitor.
Compactness and this order give both directions of the full-sequence criterion.

For [C948 (8)](../../claims/Yin_C_A0948_v1.md#choosing-both-budgets-to-vanish), [C938](../../claims/Yin_C_A0938_v1.md#exceptional-points-continuity-and-necessity) excludes a kernel except on a countable set by independence of the distinct eigenspaces in affiliated dimension.
For fixed \(0<\alpha<1/2\), a positive continuity level with limiting lower mass below \(\alpha/2\) protects the uncut portion even with the floor in \(k_j\).
Condition (5) controls the upper quantile tails and the moving endpoint.
The empirical negative kernels dominate the negative parts in area with the uniform clipping error above.
Hence the fixed-fraction limit holds in local \(L^1\), and monotone descent to the locally integrable Brown potential permits the diagonal choice of both budgets.
This proves (4) at the prescribed sizes without a universal rate.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0952_v1.md#statement) | All logarithmic hypotheses, identities, subsequential limits, four equivalences, prescribed matrix budgets and perturbation stability. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0952_v1.md#argument) | Full proof including the scaled Brown estimate, segment and scalar tails, weighted integrals, scale convergence and every change to C948. |
