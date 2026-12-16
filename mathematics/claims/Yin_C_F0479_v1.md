---
author: Yin
---

# Stability under independent addition for deformations with matching shifted singular laws

<a id="statement"></a>
## A comparison without a prescribed free limit

Consider two sequences in the [independent additive model](Yin_C_F0475_v1.md#statement),
\[
     X_n=Z_n+B_n,\quad Z_n=\sum_j c_j W_j^\circ,\qquad
     X'_n=Z'_n+B'_n,\quad Z'_n=\sum_k c'_k (W'_k)^\circ .
\]
Each noise uses its own normalized coefficients, centered independent Hermitian colors with independent strict uppers of second absolute moment \(1/n\) satisfying (L-off), and zero diagonal.
Each deformation is independent of its own noise inputs at each size.
Allow any coupling between the two arrays and across sizes satisfying these hypotheses.
Assume
\[
      \sum_j|c_j|^2=\sum_k|c'_k|^2=1,\qquad
                        \sum_j c_j^2=\sum_k (c'_k)^2=\rho .
\]
Suppose almost surely the singular probabilities of \(B_n\) converge weakly to a fixed probability of finite positive logarithmic moment.
For every \(w\) in a countable dense subset of \(\mathbb C\), require almost surely
\[
         d_{\rm BL}(\nu_{|B_n-w|},\nu_{|B'_n-w|})\to0,                 \tag{1}
\]
where \(d_{\rm BL}\) tests absolute bound one and Lipschitz constant at most one and shifts are by scalar identities.
In particular a difference in the deformations tending to zero in measure suffices, allowing changes of rank \(o(n)\) with arbitrary norm.

Let \(\mu_n,\mu'_n\) be the eigenvalue probabilities of \(X_n,X'_n\) counting algebraic multiplicities, with log potentials \(U_n,U'_n\).
Use the scalars \(c_n^0,(c'_n)^0\) of the additive comparison and put
\[
                   e(\mu)=\int\log^+|y|\,d\mu(y) .
\]
Almost surely the following hold.

* Both sequences are tight.
  Along any subsequence with \(\mu_n\Rightarrow\mu\) we have \(e(\mu)<\infty\) and
\[
       e(\mu_n)-c_n^0\to e(\mu),\qquad
              U_n-c_n^0\to U_\mu
                         \quad\text{in every }L^p_{\rm loc},\quad 1\le p<\infty .
                                                                         \tag{2}
\]
  The limit potential is 1-Lipschitz on the plane, \(\mu(\overline D(z,r))\le r\) and for \(\beta=1-|\rho|^2>0\) it has the [gradient and density bounds](Yin_C_F0476_v1.md#limit), in particular density at most \(1/(\pi\beta)\).
  These single-sequence conclusions hold also for the primed array, and do not require the comparison array.
* The two outputs satisfy
\[
         d_{\rm BL}(\mu_n,\mu'_n)\to0,\qquad
              (U_n-c_n^0)-(U'_n-(c'_n)^0)\to0
                          \quad\text{in all the norms of (2)}.          \tag{3}
\]
  With \(e(\mu_n),e(\mu'_n)\) as centerings in (3), both errors tend to zero also in every positive finite moment on each fixed disk.

If moreover the shifted singular probabilities of \(B_n\) converge weakly almost surely to fixed laws on the dense set, the eigenvalue probabilities of both arrays converge weakly almost surely to one deterministic probability \(\mu\).
It depends only on these laws and \(\rho\).
The mean measures converge weakly as well.
In this case (2) holds along the whole sequence and
\(U_n-e(\mu_n)\to U_\mu-e(\mu)\)
also in all positive finite moments of each fixed disk norm, with the same result for the primed array.

This gives a stability test for [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) even if the deformations have no prescribed joint noncommutative limit.


<a id="proof"></a>
## Tightness and the logarithmic term at infinity

The ordered singular lists change pointwise by at most the shift distance.
Hence (1) holds on a single event locally uniformly in \(w\), by finite nets, and the primed singular probabilities at zero have the same limit.
For perturbations tending to zero in measure, split off rank \(o(n)\) leaving norm \(o(1)\) by singular decomposition.
The rank part changes the distribution functions uniformly by \(o(1)\) by interlacing.
At each fixed shift the original singular probabilities are tight by comparison with zero.
Thus the perturbation suffices for (1), by approximating the test functions on a bounded interval by steps of small mesh with bounded total variation there.
Use the pathwise conclusions of the additive comparison and of the [positive height estimates](Yin_C_F0476_v1.md#statement) simultaneously.

Consider the first array.
Use \(B_n=A+L\) as in the [bulk splitting](Yin_C_F0475_v1.md#proof).
Thus \(\operatorname{rank}L=o(n)\) and the lists \(\log(1+s_j(Y))\) of \(Y=Z_n+A\) are asymptotically uniformly integrable for normalized counting measure.
For \(\mathcal A_r=\{r<|z|<2r\}\) we show
\[
   \lim_{r\to\infty}\limsup_n
       \fint_{\mathcal A_r}|U_n(z)-c_n^0-\log|z||\,d^2z=0.             \tag{4}
\]
Use first a fixed \(r>4\).
It suffices to prove the bound with the doubly clipped singular log \(T_{n,b}\) in place of \(U_n-c_n^0\), taking \(n\) large first, then \(b\to\infty\), by the additive comparison.
For fixed \(b\) the rank term costs \(o(1)\) uniformly by interlacing, so we can use \(Y-z\) in this test.

Take \(b\ge\log(2r)\).
Write \(p_n(u)=n^{-1}\#\{j:s_j(Y)\ge u\}\) and \(p(u)=\limsup_n p_n(u)\).
The mean of the clipped positive logarithms lies between
\[
   (1-p_n(\sqrt r))\log(|z|-\sqrt r),\qquad
          \log|z|+n^{-1}\sum_j\log(1+s_j(Y)/r)
\]
by restricting to the domain where \(|Y|\) is below \(\sqrt r\) for the lower bound and perturbing by the scalar for the upper.
Both endpoints approximate \(\log|z|\) uniformly in the iterated limit by uniform integrability.
In particular \(p(\sqrt r)\log r\to0\).
The mean of the clipped negative logarithms equals
\[
                   \int_0^b \nu_{|Y-z|}([0,e^{-t}])\,dt .
\]
For every fixed \(t\ge0\) the limsup in \(n\) of the integrand is bounded uniformly in the annulus by
\(\min(p(r-1),2e^{-t})\).
The first bound uses the same domain argument with \(r-1\), and the second uses the positive height estimate for \(X_n\) and interlacing.
Reverse Fatou on the annulus times \([0,b]\) gives an upper bound on the limsup of the area average by the integral of this minimum up to infinity.
It goes to zero with increasing \(r\) by domination, proving (4).

Set \(H_n(r)=\int\log^+(|y|/r)\,d\mu_n(y)\).
The angular mean of \(U_n-\log|z|\) at radius \(r\) is \(H_n(r)\) by the circular average of the logarithm.
Its area average on \(\mathcal A_r\) is between \(H_n(2r)\) and \(H_n(r)\).
Applying (4) at \(r\) and \(r/2\) yields
\[
             \lim_{r\to\infty}\limsup_n|H_n(r)-c_n^0|=0 .              \tag{5}
\]
As \(H_n(r)-H_n(2r)\ge(\log 2)\mu_n\{|y|\ge2r\}\), this proves tightness.
Along a weakly convergent subsequence with limit \(\mu\), use
\[
    e(\mu_n)-c_n^0=
       \int\min(\log^+|y|,\log r)\,d\mu_n(y)+H_n(r)-c_n^0
\]
for \(r>1\).
By (5) the left side is bounded eventually, using one large fixed \(r\).
Pass to the limit at fixed \(r\) in the integral and then use (5) and monotone convergence to obtain finiteness and the first limit of (2).
The [continuity of the centered logarithmic kernel](Yin_C_F0393_v1.md#kernel) proves the second.

<a id="smooth"></a>
## Recovering each limiting potential by smoothing

For \(M=X_n-zI\), use \(L_{n,\eta},\alpha_n,q_n\) from the positive height estimates.
Write \(P_{n,b}(z)=\int(\log s-b)^+\,d\nu_{|M|}(s)\), with zero contribution at \(s=0\).
At height \(\eta=e^{-b}\), \(b>0\), we have
\[
      0\le L_{n,\eta}(z)-P_{n,b}(z)-T_{n,b}(z)\le\eta\alpha_n(z,\eta),
        \qquad |P_{n,b}(z)-P_{n,b}(0)|\le\eta|z| .                    \tag{6}
\]
Indeed the discarded positive excess has Lipschitz constant \(\eta\) as a function of \(s\), and
\[
     0\le \tfrac12\log(s^2+\eta^2)-\log\max(s,\eta)
             \le \eta^2/(s^2+\eta^2)
\]
by \(\log(1+t)\le t\) and \(2\max(s,\eta)^2\ge s^2+\eta^2\).

Along a weakly convergent subsequence, (2), (6) and the additive comparison give
\[
   \lim_{b\to\infty}\limsup_n
       \|L_{n,e^{-b}}-P_{n,b}(0)-U_\mu\|_{L^1(D_R)}=0
\]
on every fixed disk along that subsequence.
Here the limsup of the supremum of \(\alpha_n\) on each disk at any fixed height is at most one.
Take \(b_j\to\infty\) sufficiently slowly along further indices \(n_j\) so this norm is below \(1/j\) on \(D_j\) and the two positive height errors in (1) of that result are below \(1/j\) there.
At each step one may add finitely many other fixed-height estimates whose errors vanish with the size.

The approximants \(L_{n_j,e^{-b_j}}-P_{n_j,b_j}(0)\) have gradient \(-q_{n_j}\) at that height, bounded by \(1+o(1)\) locally.
The \(L^1\) convergence then implies locally uniform convergence to a 1-Lipschitz function.
Indeed if two late functions differ by a fixed positive amount at a point of a compact set they differ by half that amount on a disk of fixed positive radius contained in a common larger compact set.
By [shrinking disk averages](Yin_C_F0476_v1.md#heights), \(U_\mu\) agrees everywhere with this limit and the closed disk mass bound follows.
For \(\beta>0\) use the [gradient argument](Yin_C_F0476_v1.md#density) on these same approximants.
The second positive height estimate yields a locally uniformly convergent subsequence of gradients with the indicated bound, and testing the divergence of \(\beta\nabla U_\mu(z)+\rho\bar z\) gives the density estimate.

<a id="compare"></a>
## Comparing the frozen resolvents using only singular laws

At fixed positive height \(\lambda\) and point \(w\), denote by \(a_n,Q_n\) the \(\alpha,q\) entries for the matrix \(B_n\) alone and similarly for \(B'_n\).
Then (1) gives \(a_n-a'_n=o(1)\) locally uniformly in \((w,\lambda)\) by testing \(\lambda/(s^2+\lambda^2)\).
For \(Q_n\) use the scalar function
\[
       F_n(w,\lambda)=\tfrac12\int\log(s^2+\lambda^2)\,d\nu_{|B_n-w|}(s),
                \qquad \nabla_w F_n=-Q_n .
\]
The differences \(F_n(w,\lambda)-F_n(v,\lambda)\) and the corresponding primed differences agree up to \(o(1)\) locally uniformly.
To see this, clip the integrand including the half at its value at \(K\), use (1) for the bounded Lipschitz part and bound each discarded increment by \(|w-v|/K\) using ordered singular values.
The resolvent identity bounds the Lipschitz constants in \(w\) of both \(Q_n,Q'_n\) by \(\lambda^{-2}\).
Take differences along each coordinate direction at a fixed step and then decrease the step to zero.
This gives \(Q_n-Q'_n=o(1)\) with the same local uniformity.

Use the [conditional resolvent equation (3)](Yin_C_F0476_v1.md#proof) for each sequence, with the same map \(\mathcal S\) because the two normalized covariance parameters agree.
The frozen partial trace at \(z,\eta\) on the right is formed by evaluating \(a_n,Q_n\) at \(w=z+\rho\overline q,\ \lambda=\eta+\alpha\) for the conditional means \(q,\alpha\) of the noisy matrix entries \(q_n,\alpha_n\) of the partial trace.
The parameters stay in compact sets with positive height for \((z,\eta)\) in each such set by the resolvent norm bound.
We can therefore use \(B_n\) also on the right for the primed equation, with the primed conditional parameters, at cost \(o(1)\) in the two by two trace.
This replacement also preserves the primed bound (4) of the [strict contraction estimate](Yin_C_F0476_v1.md#contraction), since the squared resolvent trace there uses just \(a_n/\lambda\).
Thus for \(\Delta\) denoting the difference of the two arrays' conditional means,
\[
      \sqrt{(\Delta\alpha)^2+|\Delta q|^2}
          \le \frac1{1+\eta^2}\sqrt{(\Delta\alpha)^2+
                                        |\rho\,\overline{\Delta q}|^2}+o(1).
\]
This shows that the two actual gradients agree up to \(o(1)\) locally uniformly at positive heights by concentration.

On any subsequence with weak limits for both eigenvalue probabilities, make the choices in the smoothing argument simultaneously, also requiring the two gradients to differ by at most \(1/j\) on \(D_j\).
Integration on segments shows that the two limiting potentials differ by a constant.
Taking distributional Laplacians gives equality of the two measures, so their actual potentials agree.
By tightness, every subsequence admits such a further subsequence.
Here one may extract weak limits first on the one-point compactification by compactness of probabilities there, and tightness excludes mass at the added point.
Thus (2) and the bounded Lipschitz characterization of weak convergence prove (3).
With centering by the individual positive log means the same convergence follows, and the centered kernel bound gives convergence in all the asserted moments by domination.

When the shifted singular laws have prescribed deterministic limits, the comparison applies to any two convergent output subsequences even on different good paths and at different sizes.
Indeed the two conditional equations and the approximations by actual partial traces are already pathwise.
For sizes \(n,m\) the two input traces still agree up to \(o(1)\) at matching parameters by the common singular limits.
After the replacement both right sides use size \(n\), which is all the contraction needs.
This proves uniqueness across all such choices, hence deterministic convergence by tightness.
Bounded convergence on bounded continuous tests gives weak convergence of the means, and the centered kernel bound gives the last assertion.

## Current assessment

[Selected decision](#decision-stable-reviewed)

## Assessment history

### Decision stable-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T23:32 |
| status | open |
| reason | Annular comparison controls mass at infinity. The two partial traces at positive height can then be compared by differences of scalar functions of the shifted singular lists. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Comparison](#statement) | Noise, shifted singular hypothesis, subsequential regularity, centering, stability and the deterministic limit. |
| argument | [Annular estimate](#proof) | Tightness, finite moment of each limit and convergence of centered logarithms. |
| support | [Height approximation](#smooth) | All points of the limit potential, disk mass, gradient and density. |
| support | [Matching inputs](#compare) | Two frozen resolvents, contraction, weak uniqueness, differing sizes and moment conclusions. |
| dependency | [Independent additive model](Yin_C_F0475_v1.md#statement) | The common centering, double clipping and its fixed disk estimates. |
| dependency | [Gradient and density bounds](Yin_C_F0476_v1.md#limit) | Quantitative regularity bounds for reference. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope of the input question. |
| dependency | [Positive height estimates](Yin_C_F0476_v1.md#statement) | Finite matrix estimates with no joint convergence requirement. |
| dependency | [Bulk splitting](Yin_C_F0475_v1.md#proof) | Bulk with uniformly integrable positive logs and exceptional rank. |
| dependency | [Continuity of the centered logarithmic kernel](Yin_C_F0393_v1.md#kernel) | Bounds and continuity into disk norms. |
| dependency | [Shrinking disk averages](Yin_C_F0476_v1.md#heights) | Disk mean argument and circle mass bound. |
| dependency | [Gradient argument](Yin_C_F0476_v1.md#density) | Gradient compactness and distributional estimate. |
| dependency | [Conditional resolvent equation (3)](Yin_C_F0476_v1.md#proof) | Concentration and the two by two equation uniform in the frozen matrix. |
| dependency | [Strict contraction estimate](Yin_C_F0476_v1.md#contraction) | Trace expression for the contraction factor and comparison of the conditional equations. |

### Decision stable-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T23:36 |
| status | proved |
| reason | Independent inspection confirms tightness without a joint limit and the contraction after replacing the frozen partial trace by one with matching shifted singular probabilities. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Comparison](#statement) | Noise, shifted singular hypothesis, subsequential regularity, centering, stability and the deterministic limit. |
| argument | [Annular estimate](#proof) | Tightness, finite moment of each limit and convergence of centered logarithms. |
| support | [Height approximation](#smooth) | All points of the limit potential, disk mass, gradient and density. |
| support | [Matching inputs](#compare) | Two frozen resolvents, contraction, weak uniqueness, differing sizes and moment conclusions. |
| dependency | [Independent additive model](Yin_C_F0475_v1.md#statement) | The common centering, double clipping and its fixed disk estimates. |
| dependency | [Gradient and density bounds](Yin_C_F0476_v1.md#limit) | Quantitative regularity bounds for reference. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope of the input question. |
| dependency | [Positive height estimates](Yin_C_F0476_v1.md#statement) | Finite matrix estimates with no joint convergence requirement. |
| dependency | [Bulk splitting](Yin_C_F0475_v1.md#proof) | Bulk with uniformly integrable positive logs and exceptional rank. |
| dependency | [Continuity of the centered logarithmic kernel](Yin_C_F0393_v1.md#kernel) | Bounds and continuity into disk norms. |
| dependency | [Shrinking disk averages](Yin_C_F0476_v1.md#heights) | Disk mean argument and circle mass bound. |
| dependency | [Gradient argument](Yin_C_F0476_v1.md#density) | Gradient compactness and distributional estimate. |
| dependency | [Conditional resolvent equation (3)](Yin_C_F0476_v1.md#proof) | Concentration and the two by two equation uniform in the frozen matrix. |
| dependency | [Strict contraction estimate](Yin_C_F0476_v1.md#contraction) | Trace expression for the contraction factor and comparison of the conditional equations. |
| review | [Independent review](../audits/reviews/Yin_R_F0483_v1.md#finding) | Every subsequence conclusion, the comparison, deterministic targets, different sizes and the precise centering required for the moment conclusions. |
