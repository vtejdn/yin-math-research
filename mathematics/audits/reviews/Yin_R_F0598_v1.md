---
author: Yin
---

# Independent review of the diagonal criteria for planar polynomial limits

## Finding

On 2026-12-26T11:48 UTC I independently reviewed the whole [candidate of 2026-12-26T11:36](../../claims/Yin_C_F0594_v1.md#decision-diagonal-candidate) for Yin.
I was a separate agent with no role in proof development.
For this initial review I read the statement and proof, the specified Task passages and the fixed Claim inputs below, without development discussions, author defenses or prior review findings.

**Verdict.** The argument establishes the stated equivalences, the separate guarantee for one polynomial under (5), and the three coupling examples.
I found no mathematical gap requiring repair.
The event may depend on the fixed polynomial.
The coordinate tests keep the original upper laws, whereas the necessity result for one polynomial under (5) concerns a guarantee over all admissible upper laws.
This review leaves necessity of (L-off) and the other Task questions outside its scope.

### The semicircle test

Integrating the bounded continuous planar test \(z\mapsto(\operatorname{Re}z-\mathrm i)^{-1}\) against the mean empirical probability of a Hermitian coordinate gives the expected normalized resolvent trace.
With the semicircle density \(\sqrt{4-x^2}/(2\pi)\), the odd part integrates to zero.
After \(x=2\sin v\) and \(u=\tan v\), the nonconstant term in the indicated decomposition uses \(\int_0^\infty(1+5u^2)^{-1}\,du=\pi/(2\sqrt5)\).
This gives \(\mathrm i a_0\) with \(a_0=(\sqrt5-1)/2\).

Resampling a group changes the resolvent by a matrix of rank at most two and norm at most two.
The resulting trace bound \(4/n\) controls each complex martingale difference by conditioning on the revealed groups and averaging an independent replacement.
Orthogonality gives \(\mathbb E|m_n-\mathbb E m_n|^2\le16/n\).
Zeroing a row and column leaves one additional resolvent entry \(\mathrm i\), explaining \(5/n\) with the same divisor \(n\).

Given the minor resolvent \(H\), the entries of \(v=v_i\) are independent, centered and have second absolute moment \(1/n\), including the conjugated entries.
In the off-diagonal second moment the reversed pairs contribute in modulus at most
\(n^{-2}\sum_{a\ne b}|H_{ab}H_{ba}|\le n^{-2}\|H\|_{\rm HS}^2\).
The equal pairs satisfy the same bound.
For the diagonal terms the truncated fourth powers are bounded by \(\eta^2|v_a|^2\) and centering the discarded part costs at most twice its first absolute moment.
In the Task normalization this gives, for the chosen color,
\[
 \frac1n\sum_i\mathbb E|v_i^*G^{(i)}v_i-\mathrm i a_0|
 \le \sqrt{2/n}+\eta+\frac{2(n-1)}n\Lambda^{\rm off}_{j,n}(\eta)
      +\frac5n+\frac4{\sqrt n}+|\mathbb E m_n-\mathrm i a_0|.
\]
The coefficient of \(\Lambda^{\rm off}_{j,n}\) counts each unordered pair twice and includes the centering cost.
Taking \(n\to\infty\) before \(\eta\downarrow0\) suffices even without uniform row estimates.

Since \(\operatorname{Im}H=H^*H\), both Schur denominators have modulus at least one.
The displayed bound therefore controls the average error after inversion.
For \(b_0=1+a_0\) the resulting imaginary part has deficit
\[
 a_0-\frac{b_0}{b_0^2+y^2}
 =\frac{y^2}{b_0(b_0^2+y^2)}
 \ge \frac{\min(1,y^2)}{b_0(b_0^2+1)}.
\]
Its mean averaged over sites tends to zero.
Summing over finitely many colors proves (D-trunc) without diagonal moments or centering.
The planar theorem applies in the reverse direction with normalized matrix trace and the tracial state of the free semicircular model.
Almost-sure weak convergence implies convergence in probability, and bounded continuous tests then give convergence of the means.

### Ordinary potentials on the given samples

On a disk containing the support of a smooth compactly supported test \(f\), the error of its integral is at most \(\|\Delta f\|_\infty/(2\pi)\) times the local \(L^1\) potential error, by the distributional Laplacian of the logarithm.
Every proposed mode thus gives convergence in probability of these bounded integrals, including for \(0<r<1\).
Compact approximation and cutoffs of target mass approaching one give weak convergence of the means and hence truncation.

Under truncation, the expected fraction of diagonal entries of one color above any fixed positive modulus tends to zero.
Independence gives the bound \(\exp(-\epsilon n+o(n))\) for the probability of a fraction above \(\epsilon>0\).
The fractions thus vanish in every coupling almost surely and in all positive moments.
For \(N_A(t)=\#\{d:s_d(A)>e^t\}\), deleting the singular terms above \(e^t\) from both summands of \(Y=W-W^\circ\) leaves a difference of norm at most \(2e^t\).
Consequently
\[
 \min(k,N_Y(t+\log2))
 \le \min(k,N_W(t))+\min(k,N_{W^\circ}(t)).
\]
Integration gives (7), with the first interval costing at most \(k\log2\), also for \(k=0\).

The scalar criterion on one disk applies because the centered errors vanish and the norm of a constant on that disk is a positive multiple of its modulus.
For \(W\), subtracting the bounded truncation at \(\log3\) from its positive logarithmic moment leaves a tail tending to zero in the specified mode, since the free coordinate is supported on \([-2,2]\).
For \(W^\circ\) the zero raw diagonal second moments give the same conclusion in all modes.
For either Hermitian matrix, each of the top \(k\) singular values \(s\) equals the modulus of a corresponding eigenvalue \(\lambda\), so \(\log^+s\le\log3+\log^+(|\lambda|/3)\).
This estimate holds pointwise even for the random \(k\), so no independence from \(k\) is needed.
Equation (7) now forces \(S_n\to0\) on the original samples.
Finite sums preserve every stated mode, using subadditivity of the power for \(r<1\).

### The projection and the quantifiers on the upper laws

Truncation implies (5) by contraction and \(\min(1,\sum_j y_j^2)\le\sum_j\min(1,y_j^2)\).
The displayed comparison of \(S_n^\pi\) with \(S_n\) follows from \(\|\pi y_i\|\le\sqrt g\max_j|y_{ji}|\).
The exceptional fraction has expectation at most \(gD_n\) and the same exponential tail estimate as above.

Under (5) alone, resampling one visible coordinate bounds its truncated squared difference from its copy by a constant times \(\mathbb E\min(1,\|\pi y_i\|^2)\) in expectation.
The deterministic translates in the removal argument therefore give truncation, retaining independence within each size.
Indeed, writing \(y_i^0\) for the vector with invisible coordinates zeroed and \(c_i\) for the deterministic centers, both \(y_i^0-c_i\) and \(\pi c_i\) have vanishing averaged truncated squares.
Their sum differs from \(y_i\) by a vector in the invariant subspace at every site.
Invariance with a site projection as the Hermitian perturbation and the unit determinant of the auxiliary word chains preserve the entire characteristic polynomial.
Thus the weak and centered conclusions transfer in every coupling, also when \(\pi=0\).
The common event for the disk comparisons follows by restriction and Hölder's inequality from integer radii and exponents.

The exact diagonal criteria now have their almost-sure weak premise for every allowed upper law.
The projected site variables are independent across sites.
Their sums may replace the sums of one-site determinant terms for vanishing in each mode, since the two bounds differ only by fixed factors and an error controlled by a vanishing exceptional fraction.
In particular \(S_n^\pi\to0\) almost surely in a prescribed diagonal coupling suffices on every admissible extension.
Conversely, independent circular Gaussian uppers of variance \(1/n\) extend any such coupling and attain the determinant offset up to an almost-sure vanishing error.
This proves almost-sure necessity for the guarantee over all upper laws and also gives the necessity in probability.
The positive-moment necessity uses the uniform one-site replacement estimate in the cited proof of the criteria.
Replacing one site costs at most \(1/n\) per color after removal, so the Gaussian offset approximation in probability holds uniformly over that site's prescribed value.
If a single normalized determinant term \(u_i=F_{L_z}(y_i)/(mn)\) exceeds one, the scalar logarithmic moment error is at least \(u_i/2\) except on a conditional event of uniformly vanishing probability.
Excluding other exceedances costs \(o(1)\) conditionally by independence and the probability criterion, giving the required disjoint events even for rare large terms.
An almost-sure remainder alone would give no such moment bound.

### Tests from marginal laws and the examples

The product for \(\mathbb E e^{-S}\) tends to one precisely when the sum of its factor deficits tends to zero, which gives (2) by comparison with \(\min(1,x)\).
Under (2), disjoint events with just one summand above one give the lower bound for (3) with factor at least \(1-\sum_l\mathbb P(X_l>1)\).
The sum of terms at most one has bounded exponential moments at parameter one and tends to zero in probability, hence in every positive moment.
For the remaining terms, subadditivity suffices up to order one.
Above order one the count of other large terms is independent of the selected term and has uniformly bounded exponential moment, justifying the convexity bound.

Summable exceedance probabilities at every positive threshold suffice in all couplings by a union bound on each tail of sizes.
If the sum diverges, independent sizes give infinitely many exceedances almost surely by the product bound for avoiding them.
For the converse estimate in (4), set \(p=\mathbb P(S>\delta)\).
Independence gives \(1-p\le\prod_l(1-\mathbb P(X_l>\delta))\), hence the stated \(2p\) bound eventually.
The event that a given block ends at a specified index depends only on the prefix up to that index.
The remaining capped sum exceeds \(\delta\) with probability at most \(p\) independently of this event.
Summing over the end index and iterating gives \(\mathbb P(H\ge k)\le p^k\).
Strict overshoot leaves each completed subtotal at most \(2\delta\) and the final one at most \(\delta\).
The proposed \(t\) gives geometric ratio \(\sqrt p\) and prefactor \(p^{7/4}\).
When \(p=0\) the capped sum is at most \(\delta\).
In the other direction the exponential bound at \(8\delta\) applies outside individual exceedances by bounding the unconditional capped tail.
Varying \(\delta\) recovers every threshold.

In the examples \(D_n=1/n\) and \(S_n=N_n/k_n\) with a uniform exponential moment for \(N_n\).
Each separating set attains the field rank of its block coefficient by detecting a maximal nonzero minor.
Visibility makes \(d_j>0\), and the Gaussian offset after division by \(mn\) is \(d_jN_n/(mk_n)+O(N_n/n)+o(1)\), giving (8).
For the coordinate the one-site determinant has degree one.
All positive moments of the potential errors vanish by the proved sufficiency, even though the pathwise offset can recur.

The binomial upper bound counts successful subsets and the lower bound uses exactly the threshold number of successes.
Their logarithms agree to \(O(l)\) at threshold \(l\) when \(p\le1/2\), the mean is bounded above and away from zero, and \(l\le M/2\).
At \(\lceil cL(n)\rceil\) this gives \(n^{-c+o(1)}\), yielding the first limsup by testing rational \(c\) on either side of one.
For shared marks the dyadic upper counts need only summability, and the lower counts use disjoint sets of indices and hence independence.
Their means are two and \(1/2\), respectively, and \(L(\log n)/L(l)\to1\) uniformly on the stated dyadic intervals.
For the common quantile, conditioning on the count divides the binomial mass by the number of subsets of that size, giving the product Bernoulli law.
The uniform exponential tail bounds all counts almost surely at the shared quantile.
Since \(L(\log n)=o(L(n))\), both asserted separations follow, although the individual exceedance series is finite for every \(\delta>0\).

### Source scope

I checked the fixed project inputs at their uses below.
The probability bounds and the resolvent and singular value calculations need no further substantive external theorem.
I found no missing source input in the candidate.
I did not re-audit the full antecedent proofs of the planar or determinant theorems or assess priority.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Coordinate criteria](../../claims/Yin_C_F0594_v1.md#statement) | All given-array weak and ordinary potential equivalences, modes, disks and event quantifiers. |
| [Finding](#finding) | [Marginal and projected criteria](../../claims/Yin_C_F0594_v1.md#marginals) | Tests (2)–(5), fixed diagonal couplings and the guarantee over upper laws. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0594_v1.md#argument) | Whole argument beginning with the resolvent calculation through the final coupling conclusions. |
| [Finding](#finding) | [Ordinary potentials](../../claims/Yin_C_F0594_v1.md#ordinary) | Distributional testing, (7), scalar transfer, projected sufficiency and necessity scope. |
| [Finding](#finding) | [Independent sums](../../claims/Yin_C_F0594_v1.md#independence) | Both directions of the probability, moment and complete convergence criteria. |
| [Finding](#finding) | [Couplings](../../claims/Yin_C_F0594_v1.md#example) | Offset (8), product laws, binomial tails and all three almost-sure comparisons. |
| [Finding](#finding) | [Input model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling, (L-off) and (D-trunc). |
| [Finding](#finding) | [Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope of the diagonal and coupling questions only. |
| [Finding](#finding) | [Invariant directions](../../claims/Yin_C_F0520_v1.md#invisible) | Real kernel and invariance for site perturbations. |
| [Finding](#finding) | [Word chains](../../claims/Yin_C_F0394_v1.md#planar) | Exact matrix polynomial realization with unit determinant of the denominator. |
| [Finding](#finding) | [Planar theorem](../../claims/Yin_C_F0592_v1.md#statement) | Polynomial weak and centered limits, arbitrary couplings and zero-diagonal ordinary limits. |
| [Finding](#finding) | [Root argument](../../claims/Yin_C_F0592_v1.md#assembly) | Local distributional inversion and recovery of weak convergence. |
| [Finding](#finding) | [Scalar criterion](../../claims/Yin_C_F0592_v1.md#modes) | One-disk equivalence, all positive moments and the common event. |
| [Finding](#finding) | [Offset theorem](../../claims/Yin_C_F0573_v1.md#statement) | Upper and moment bounds, centered comparison and Gaussian equality. |
| [Finding](#finding) | [Removal](../../claims/Yin_C_F0521_v1.md#remove) | Deterministic translation, preservation of independence and comparison with projected sums. |
| [Finding](#finding) | [Exact guarantees](../../claims/Yin_C_F0573_v1.md#criteria) | Three modes, projected substitution and quantifiers over upper laws and couplings. |
| [Finding](#finding) | [Attainment](../../claims/Yin_C_F0573_v1.md#attain) | Gaussian choice and its use for necessity in each mode. |
| [Finding](#finding) | [Positive moments](../../claims/Yin_C_F0521_v1.md#moments) | Uniform one-site replacement for the positive-moment necessity invoked by the Gaussian criterion. |
| [Finding](#finding) | [Independent sum calculation](../../claims/Yin_C_F0465_v1.md#modes) | Nonnegative sums in probability and positive absolute moments. |
| [Finding](#finding) | [One-site function](../../claims/Yin_C_F0520_v1.md#statement) | Separating sets, growth on a visible coordinate ray and the degree calculation. |
