---
author: Yin
---
# Simultaneous rank and norm constraints in Brown approximation

## Finding

At 2026-12-20T13:04 UTC I completed the initial independent review for Yin of the [open C948 v1 revision](../../claims/Yin_C_A0948_v1.md#decision-initial) registered at 2026-12-20T12:59 UTC.
I worked in a separate agent context without participating in proof development.
I read the statement, argument, governing rules and named mathematical inputs, using the [A0009 contract](../../tasks/Yin_T_A0009_v1.md#contract) to identify the scope.
I received no proposer discussion, defense or earlier review of C948.
After forming my findings I compared the relevant dependency passages with [R896](Yin_R_A0896_v1.md#finding), [R902](Yin_R_A0902_v1.md#finding), [R904](Yin_R_A0904_v1.md#finding) and [R905](Yin_R_A0905_v1.md#finding).
I checked the C947 argument used here and confirmed that these passages were unchanged after selection of its [reviewed decision](../../claims/Yin_C_A0947_v1.md#decision-reviewed-scale-zero).

**Mathematical assessment.**
The full argument establishes (1)–(5) under the stated assumptions.
The maximality in (3) compares potentials along a fixed subsequence on which the clipped functions converge.
The existence of budgets for (4) allows dependence on the sequence.
This is a classical approximation result within A0009 and leaves Task completion outside this review.

### Determinants at one translate

The two unitary factors of the singular value decomposition and the sign preserve the set of allowable changes and the joint law of the two independent frames.
In these coordinates the specified diagonal change has at most \(k\) nonzero entries, each at most \(d\), and gives determinant modulus exactly \(\exp(nH)\).
For a principal minor of size \(m\le k\), the complementary product is at most \(\prod_{i\le n-m}s_i\), and the compression has all singular values at most \(d\).
Replacing the last \(m\) factors by \(d\) and keeping the rest unchanged gives a product bounded by the clipped product, including ties at \(d\).
Larger minors vanish by rank.
For \(t=k/n>0\), \(t^k\sum_{m=0}^k\binom nm\le(1+t)^n\le e^k\), giving the asserted error after taking the normalized logarithm.

In (6) either coefficient can be normalized by rotating the phase and, when needed, factoring out the phase itself.
The integrable angular singularity has order \(1/2\).
Conditional integration can keep either term because the reciprocal of the maximum to this power is at most the corresponding reciprocal for that term.
With infinite values allowed at zero, iteration is justified by nonnegativity.

Expanding the principal minors of \(UV^*\) gives exactly the minor products in the argument.
The column phases force \(F=I\), including exclusion of every other column.
The row phases force \(J\subseteq L\), hence \(L=J\) since both have cardinality \(m\).
Thus there is no cancellation in the chosen coefficient.
Its deterministic factor is \(d^m\prod_{i\notin J}s_i=\exp(nH)\), even if more than \(k\) singular values lie below \(d\).
For \(m=0\) the constant coefficient alone works.

For \(m>0\) the Gaussian polar factor has the first \(m\) columns' law by invariance and uniqueness of the invariant probability on frames.
The negative half power of the minor modulus is
\(\lvert\det G_J\rvert^{-1/2}\det(G^*G)^{1/4}\).
Cauchy–Schwarz separates the two factors without assuming independence.
The factor \((\mathbb E\det(G^*G)^{1/2})^{1/2}\) is at most \(n^{m/4}\) by the product of column lengths and their second moments.
For the square minor the conditional squared residual lengths have gamma densities of successive integer shapes \(m,\ldots,1\), since projection of a fresh circular Gaussian onto each residual space has independent standard coordinates there.
The conditional laws depend only on the dimensions.
The inverse length expectations therefore multiply, giving
\[
  \mathbb E\lvert\det G_J\rvert^{-1}
        \le \frac{\sqrt{\pi}}{\sqrt{(m-1)!}}
        =\frac{\sqrt{\pi m}}{\sqrt{m!}} .
\]
This includes the final one-dimensional projection, where the inverse squared length would have infinite expectation.
The resulting frame bound is at most \((\pi m)^{1/4}(en/m)^{m/4}\).
Since \(x\log(en/x)\) increases on \((0,n]\) and \(m+k\le 2k\le2h\), the two independent frame bounds and all phase factors cost at most \(\exp(Ch)\).

Restoring the original frame law and multiplying by \(\exp(nH/2)\) gives the claimed one-sided exponential estimate, excluding a zero determinant almost surely at each fixed admissible translate.
For the opposite sign (1) costs \(\exp(h/2)\).
The sum is absorbed into the constant for \(k\ge1\), and \(k=0\) gives zero error.
The frame rotations used in the proof may depend on \(z\).
The resulting estimate holds for the original law at each \(z\), so Jensen in \(z\) and Tonelli apply to the jointly measurable exponential for a single draw of \(B\).
One can set the error to zero on the fixed null set of eigenvalues of \(A\).
This also works for singular averaging probabilities satisfying the stipulated exclusion and needs no separate integrability of the two potentials against them.

### Limits under prescribed bounds

Restricting a spectral subspace strictly above a singular threshold to the kernel of the perturbation loses at most \(k_j\) dimensions.
On that intersection the lower bound is unchanged, and exchanging the matrices gives the reverse count bound.
The change in normalized trace Hilbert space norm is at most \(d_j\sqrt{k_j/n_j}\).
These estimates preserve both hypotheses of C947 (1) for every allowed sequence, including each realization.
The normalized log determinant gives precisely the potential of the empirical eigenvalue law with algebraic multiplicities.

I checked the use of [C947](../../claims/Yin_C_A0947_v1.md#recovering-the-part-at-scale-zero) through its everywhere upper bound.
C946 (2) bounds the second moments, giving tightness and a finite second moment for every weak limit.
The lower cutoff error for potentials in area is at most \(\pi\epsilon^2/2\), and the positive logarithm is subquadratic uniformly on compact disks in the parameter.
These give local \(L^1\) convergence along a weak limit.
For the upper bound, [C947's segment argument](../../claims/Yin_C_A0947_v1.md#recovering-the-segment-laws-under-scalar-convergence) uses the C944 quantile comparison to extend scalar convergence to every translate.
The cutoff probabilities converge by testing their potentials against Laplacians.
Their mixture against \((s+u)^{-2}\,ds\) gives the mixed inverse trace times area divided by \(\pi\), with total mass \(1/u\).
The self-adjoint block resolvent estimate bounds the Lipschitz constant of the mixed trace by \(2u^{-5/2}\), sufficient for pointwise convergence at each \(u>0\).
The inverse square tests determine the segment law by integration in \(u\) and polynomial approximation in \((1+x)^{-1}\).
C946 (4) controls the lower logarithmic cutoff in area and the translated second moments control the upper tail.
Thus C946 (1) gives the local limit of \(W_{T_j}\), and Fatou for its nonnegative scale integrand gives \(U_\lambda\le U_{\mu_T}\) almost everywhere for the selected limit.
The disk means tend to the actual potentials by the circular average \(\log\max(r,|z-w|)\), also at values \(-\infty\).

Since \(h_j/n_j\to0\), Jensen in probability gives mean averaged error at most \(2Ch_j/n_j\).
At each index one can select a realization with error at most \(2Ch_j/n_j+1/j\).
The density has a positive minimum on each compact disk, so the resulting local \(L^1\) distance tends to zero.
Tightness and local convergence of the potentials give relative compactness of \(H_j\).
Every cluster law along a convergent subsequence of \(H_j\) has that limit as potential, so \(\Delta U_\lambda=2\pi\lambda\) forces uniqueness.
For a fixed positive error level \(\delta\) the probability bound is eventually at most \(e^{-n_j\delta/4}\).
Strictly increasing sizes make this summable, and countably many levels suffice without independence.
For arbitrary \(n_j\to\infty\) every subsequence admits a further one with strictly increasing sizes, giving convergence in probability to the same law along the specified subsequence.

The deterministic upper bound in (1) passes to both local \(L^1\) limits along any competing weakly convergent subsequence.
The same disk means give the first comparison in (3) everywhere.
An attaining sequence forces equality throughout (3) on every convergent subsequence of \(H_j\), yielding (4) by compactness.
Conversely (4) gives attainment by the deterministic selection.

### Vanishing budgets and repeated shifts

The interpolation polynomials of C938 separate every finite family of distinct eigenvalue kernels on affiliated columns, so their traces sum to at most one.
Faithfulness leaves only countably many exceptional translates.
For fixed \(\alpha\), weak convergence gives quantile convergence at continuity indices.
At a continuity threshold with limiting lower mass below \(\alpha/2\), eventually fewer than \(\lfloor\alpha n_j\rfloor\) singular values fall below it.
This bounds the uncut portion away from zero at the given translate.
The cut portion is bounded below by \(\alpha\) before the logarithm.
The positive logarithms are uniformly integrable by the second moments, so the endpoint rounding does not affect (8).

For area convergence the eigenvalue average of \(\log^-|z-w|\) has truncation error at most \(\pi\delta^2/2\) by integrating \(\log(\delta/r)\) for \(r<\delta<1\).
The cut average is bounded by \(-\log\delta\).
This proves uniform integrability of the negative parts, while the positive parts are uniformly bounded on disks.
As \(\alpha\) decreases, both the clipped interval and the cutoff shrink, so the integrands in (8) decrease to the actual logarithm almost everywhere.
C946 identifies its integral with the locally integrable Brown potential.
Monotone convergence of the differences on disks and the successive disk error bounds give a diagonal choice with both \(k_j/n_j\) and \(d_j\) tending to zero.
This step uses fixed fractions only for (8), independently of the sublinear rank hypothesis in (3).

Closing the shifts changes relative rank by \(1/m_j\) and the factors in each telescoping word have norm at most one.
The roots of unity give the Haar limit, so bounded star moment convergence gives C947 (1), and C944 identifies the normal Brown law.
For \(0<r<1\) the rank-one comparison leaves at most one singular value per block below \(1-r\).
The inverse has a corner of modulus \(r^{-m_j}\) and norm bounded by \(\sum_{a=1}^{m_j}r^{-a}\), giving \(\log s_{\min}/m_j\to\log r\).
Eventually the smallest values from the \(b_j\) blocks are separated from all the others.
Exactly \(\min(k_j,b_j)\) of these positions enter the cutoff, and the contribution from other positions vanishes by the relative rank bound.
For \(\rho=0\) the smallest positions eventually give no increase at fixed \(r>0\).
For \(r>1\) the lower bound \(r-1\) suffices for all positions.
The limiting potential is \((1-p)\log r+p\log\max(r,\rho)\) off zero and the unit circle, including \(p=0,1\) and \(\rho=1\).
Circular averaging and local compactness identify the full limit in (5).

### Source assessment

I checked [Śniady, Section 2.6](../../literature/pdf/Sni02--arxiv-v4.pdf#page=5), [Theorem 7](../../literature/pdf/Sni02--arxiv-v4.pdf#page=10) and the [deduction on p. 16](../../literature/pdf/Sni02--arxiv-v4.pdf#page=16) in arXiv v4.
The deterministic comparison assumes convergence in star moments to a bounded element and yields a norm change tending to zero without a rank estimate.
The shift example compares \(\delta_0\) with the uniform unit circle law.
Both serve as comparisons only.

I checked [Haagerup and Schultz, (2.15) and Theorem 2.7](../../literature/pdf/HS07--author.pdf#page=7) on pp. 7–8 against U002.
The second moment supplies the required positive logarithmic moment, and the full logarithm includes any kernel.
[Theorem 2.19](../../literature/pdf/HS07--author.pdf#page=19) at exponent two also agrees with the bound from C946.
I accept the Brown formula at statement and applicability depth and used the recorded finite trace operations in [FK86 U001](../literature/FK86/Yin_U001.md#measure-topology-interface) at the scope checked in R902 and R904.
I did not audit the complete external proofs.
I found no unresolved mathematical dependency or attribution issue at the inspected scope.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C948 statement](../../claims/Yin_C_A0948_v1.md#statement) | All finite estimates, averaged test, subsequential comparisons and selection modes, full recovery criterion, existence of budgets and repeated shifts. |
| [Finding](#finding) | [C948 argument](../../claims/Yin_C_A0948_v1.md#argument) | Whole argument including the two determinant bounds, (6)–(8), frame minors, one common perturbation, compactness, limiting order, diagonal selection and shift endpoints. |
| [Finding](#finding) | [C947 statement](../../claims/Yin_C_A0947_v1.md#statement) | Both hypotheses in (1), bounded star moment specialization, tightness, limit moments and potential order. |
| [Finding](#finding) | [C947 argument](../../claims/Yin_C_A0947_v1.md#recovering-the-part-at-scale-zero) | Local convergence of potentials, segment limit and Fatou comparison through the disk means. |
| [Finding](#finding) | [C946](../../claims/Yin_C_A0946_v1.md#decision-reviewed-second-moment-loss) | Brown potential and integrability, density identity, moment bound and lower logarithmic cutoff. |
| [Finding](#finding) | [C938](../../claims/Yin_C_A0938_v1.md#exceptional-points-continuity-and-necessity) | Countable exceptional set for affiliated translates. |
| [Finding](#finding) | [C944](../../claims/Yin_C_A0944_v1.md#the-two-classical-limits) | Brown law for the normal target and circular averaging. |
| [Finding](#finding) | [C944 affiliated cutoffs](../../claims/Yin_C_A0944_v1.md#arbitrary-affiliated-translates) | Quantile perturbation and segment law in the C947 comparison. |
| [Finding](#finding) | [C852](../../claims/Yin_C_A0852_v1.md#subharmonic-functions-and-circle-means) | Circular means and distributional normalization of the logarithm. |
| [Finding](#finding) | [HS07 U002](../literature/HS07/Yin_U002.md#affiliated-brown-probability) | Full logarithm of affiliated translates and identification of the probability. |
| [Finding](#finding) | [FK86 U001](../literature/FK86/Yin_U001.md#measure-topology-interface) | Finite trace operations in the affiliated inputs. |
| [Finding](#finding) | [Śniady comparison](../literature/Sni02/readme.md#yin-on-deterministic-matrix-sequences) | Deterministic scope of Theorem 7 and the nilpotent shift of Section 2.6. |
