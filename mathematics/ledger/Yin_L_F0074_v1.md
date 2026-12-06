---
author: Yin
---

# F0012: eigenvalue-statistic concentration and the joint node tests in the Brown limit

Date and owner: 2026-12-06T02:30 UTC, Yin.
Yin requested one round of proof simplification for the two main conclusions of the completed [F0012 theorem](../claims/Yin_C_F0186_v47.md#statement) and then asked that the resulting concentration reduction be retained here.
Theorem A is the almost-sure weak Brown limit through all dimensions under every coupling, and Theorem B is the summable integrated bottom loss.
The responding agent drafted and self-checked this account; it is not an independent review, a Claim assessment or a change to the completed Task.
The selected proof remains [C_F0186 v47](../claims/Yin_C_F0186_v47.md#decision-all-supports-brown-reviewed) with its base [C_F0186 v46](../claims/Yin_C_F0186_v46.md#statement).

<a id="outcome"></a>
## Outcome

No substantive shortening of the proof of Theorems A and B was established.
The round produced one rigorous reduction: concentration of eigenvalue linear statistics under bounded-rank site changes.
This reduction converts convergence in probability into complete convergence once a weak integrated lower bound for the bottom singular values holds with summable failure.
Within the area-moment method of the existing proof, that bound already requires a per-node failure exponent larger than \(1/2\), whereas the joint tests supply exponents at most \(1/8\) per node.
The reduction therefore does not remove the multi-node joint tests, the separation of spectral classes or the axial case analysis of v47.
Those sections are forced by the conditional product over a single chronological exposure order, as explained [below](#joint-tests).

<a id="concentration"></a>
## Concentration of eigenvalue statistics on a rank-typical set

Use the original F0012 model at a fixed size \(N\).
For each site \(s\) let \(x_s\) collect the entries \((W_a)_{st}\), \(t\ge s\), of all colors.
These site vectors are independent by the within-size independence of the contract.
Changing the vectors on a set \(I\) of sites changes every \(W_a\) only in the rows and columns indexed by \(I\), hence by rank at most \(2|I|\).
Telescoping each word of \(P\) gives
\[
 \operatorname{rank}\bigl(P(W)-P(W')\bigr)\le R_P|I|,\qquad R_P=2\sum_{\text{words of }P}\deg(\text{word}).
\]

If \(\operatorname{rank}(A'-A)\le\rho\), the Weyl inequality \(\sigma_{i+j-1}(X+Y)\le\sigma_i(X)+\sigma_j(Y)\) with \(\sigma_{\rho+1}(A-A')=0\) gives \(\sigma_{i+\rho}(A)\le\sigma_i(A')\) in decreasing order.
Write \(t_1(B)\le t_2(B)\le\cdots\) for increasing singular values.
Comparing the top \(N-\rho\) singular values of \(A'-w\) with those of \(A-w\) shifted by \(\rho\), and then exchanging the roles of \(A\) and \(A'\), gives
\[
 \bigl|\log|\det(A'-w)|-\log|\det(A-w)|\bigr|
 \le\rho\bigl(\log^+\|A-w\|+\log^+\|A'-w\|\bigr)
 +\sum_{k\le\min(\rho,N)}\bigl(\log^-t_k(A-w)+\log^-t_k(A'-w)\bigr).
\]

Fix \(\varphi\in C_c^\infty(\mathbb C)\) supported in a closed disk \(D\) of radius \(R_D\).
Put \(L_N(w)=N^{-1}\log|\det(P_N-w)|\) and \(F_N=\int\varphi L_N\,dA\).
For \(K>0\) and \(C_0>0\) define the event
\[
 \Gamma_N(K)=\{\|P_N\|\le N^{C_0}\}\cap
 \Bigl\{\int_D\sum_{k\le m}\log^-t_k(P_N-w)\,dA(w)\le mK\ \text{for all }1\le m\le N\Bigr\}.
\]
For two configurations in \(\Gamma_N(K)\) differing on a set \(I\) of sites, the display gives
\[
 |F_N(y)-F_N(z)|\le c_N|I|,\qquad
 c_N=\frac{2R_P\|\varphi\|_\infty\bigl(|D|\log(N^{C_0}+R_D)+K\bigr)}N .
\]
Thus \(F_N\) is \(c_N\)-Lipschitz on \(\Gamma_N(K)\) for the Hamming distance in the sites.
The McShane extension \(\widetilde F_N(x)=\inf_{y\in\Gamma_N(K)}\bigl(F_N(y)+c_N\,d_H(x,y)\bigr)\) agrees with \(F_N\) on \(\Gamma_N(K)\) and is \(c_N\)-Lipschitz in each site everywhere.
It is the minimum over site subsets \(J\) of infima of a Borel function over Borel sections, hence universally measurable, and McDiarmid's inequality applies on the completed product space.
It is bounded, since \(F_N\ge-C_\varphi\) for every probability eigenvalue measure.
Therefore
\[
 \Pr\bigl(|F_N-\mathbb E\widetilde F_N|\ge t\bigr)
 \le\Pr\bigl(\Gamma_N(K)^c\bigr)+2\exp\Bigl(-\frac{2t^2}{Nc_N^2}\Bigr).
\]
The bounded-differences inequality is the external input already source-checked in [C_F0186 v4](../claims/Yin_C_F0186_v4.md).

<a id="reduction"></a>
## The resulting reduction of Theorem A

Let \(u=\tau\log|p-\cdot|\) be the free Brown potential and \(F(\varphi)=\int\varphi u\,dA\).
Assume:

- (a) \(F_N(\varphi)\to F(\varphi)\) in probability for every \(\varphi\in C_c^\infty(\mathbb C)\);
- (b) for some \(\delta>0\) and \(C_0\), \(\sum_N\Pr(\Gamma_N(N^{1/2-\delta})^c)<\infty\).

Then \(\sum_N\Pr(|F_N(\varphi)-F(\varphi)|>\varepsilon)<\infty\) for every \(\varphi\) and \(\varepsilon>0\).
Indeed \(Nc_N^2=O(N^{-2\delta})\), so the exponential term is summable.
Since \(\widetilde F_N=F_N\) with probability tending to one, \(\widetilde F_N\to F(\varphi)\) in probability; together with the concentration of \(\widetilde F_N\) this forces \(\mathbb E\widetilde F_N\to F(\varphi)\).
Taking \(\varphi=\Delta\psi/2\pi\) gives \(\int\psi\,d\mu_{P_N}=\int\varphi L_N\,dA\).
Complete convergence on a countable dense family of \(\psi\), the first Borel--Cantelli lemma and the almost-sure positive-log tightness of [C_F0186 v4](../claims/Yin_C_F0186_v4.md#statement) then give Theorem A under every coupling.
Theorem B follows from Theorem A exactly as in the [final paragraph of the area proof](../claims/Yin_C_F0186_v46.md#area).

For a self-adjoint polynomial, \(t_k(P_N-w)\ge|\operatorname{Im}w|\) gives (b) deterministically with \(K\) a constant depending on \(D\).
This consistency check recovers complete convergence of the spectral distribution from convergence in probability.

<a id="obstruction"></a>
## What hypothesis (b) requires

For any \(A\) with \(\|A\|\le N^{C_0}\), the bound \(t_1(A-w)\ge|\det(A-w)|/\|A-w\|^{N-1}\) gives
\[
 \log^-t_1(A-w)\le\sum_{\lambda\in\operatorname{spec}A}\log^-|\lambda-w|+(N-1)\log^+\|A-w\|.
\]
For a measurable \(S\subset D\) of area \(a\le1\), radial rearrangement gives \(\sup_\lambda\int_S\log^-|\lambda-w|\,dA\le a(\tfrac12\log(\pi/a)+\tfrac12)\).
Hence
\[
 \int_S\log^-t_1(A-w)\,dA(w)\le C\,Na\bigl(\log(1/a)+\log N\bigr).
\]
If \(t_1(P_N-w)\ge N^{-C_1}\) off a set of area \(a_N\), the \(m=1\) condition in (b) holds when \(a_N\le N^{-1/2-2\delta}\).
This deterministic bound is the only available control of the logarithm on the exceptional nodes.

In the [area argument of C_F0186 v46](../claims/Yin_C_F0186_v46.md#area), the exceptional area is controlled through its \(D\)-th moment: \(\Pr(a_N>a)\le a^{-D}\int_{D^D}\Pr(\text{all }D\text{ nodes fail})\).
A joint bound \(N^{-Dc+o(1)}\) gives a summable series at \(a=N^{-1/2-2\delta}\) for large \(D\) only if \(c>1/2+2\delta\).
The [joint regular-ratio estimate](../claims/Yin_C_F0186_v46.md#regular) supplies \(c=1/(q2^{2q+1})\le1/8\), and v47 keeps that form.
These exponents come from second-moment spread and Cartesian differencing; they use no arithmetic structure of the old inverse coefficients.
For sign laws, a linear form with equal-modulus coefficients already has small-ball probability of order \(n^{-1/2}\).
An exponent above \(1/2\) would therefore need structural information on the coefficient vectors, of least-common-denominator type, which the present chain does not contain.

The reduction thus replaces the bad-area deviation threshold \(\varepsilon\) by \(N^{-1/2-2\delta}\).
It also needs the remaining range \(2\le m\le N^{1/2+2\delta}\) in (b); whether the all-size trims supply that range was not checked.
Hypothesis (a) for axial colors has no proof in the repository independent of v47.
The route is retained as a possible simplification conditional on a per-node small-ball exponent above \(1/2\); it is not a shorter proof with the present tools.

<a id="joint-tests"></a>
## Why simultaneous tests at several nodes remain necessary

The proof multiplies conditional failure bounds along one exposure order of the restored sites.
For this product, the test of each node at site \(s\) must be measurable with respect to the history before \(s\) and the fresh column of \(s\).
Hence every node's restoration order must be a linear extension of the common exposure order, so all nodes share one chain of prefixes apart from the choice of initial group.
Nodes whose first failures occur at different steps contribute independent factors, but several nodes may first fail at the same step.
At such a step the only gain comes from a joint small-ball estimate for the vector of their statistics on one fresh sample.
That estimate needs a jointly nondegenerate output basis, which is exactly the [separation of spectral classes](../claims/Yin_C_F0186_v46.md#separation) and, for axial colors, the [reflected classes and the symmetric or skew cases](../claims/Yin_C_F0186_v47.md#nodes) of v47.
Assigning different omitted site sets or different orders to different nodes does not avoid this, since every node must restore all omitted sites of the same matrix.

An alternative proof of the separation step was checked and gives no shortening.
For a fixed transform \(P'\) and level \(w'\), each irreducible component of \(\{X:\det(P'(X)-w')=0\}\) at the cycle-test size lies in \(\{\det(P(X)-w)=0\}\) for at most that size many values of \(w\), because \(w\) must lie in the spectrum of \(P(X_0)\) at a generic point \(X_0\) of the component.
The pairs of levels with a common nonconstant factor form a Zariski closed set by properness of polynomial multiplication, and the fibers are finite, so the set lies in a proper complex curve.
This replaces the Bézout argument of v46 but still needs the cycle test, and v47 already records the equivalent pointwise construction.

The forty initial groups enter only through a first-moment bound on the initial failure area.
Any number of groups with total exponent above one suffices; seventeen groups at \(n^{-1/16+o(1)}\) each would do.
This affects constants only.

## Reopening condition

Reopening this route requires a per-node small-ball exponent above \(1/2\) at polynomial thresholds, or a different control of the logarithm on exceptional nodes.
