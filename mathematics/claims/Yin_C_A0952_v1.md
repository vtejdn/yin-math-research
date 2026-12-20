---
author: Yin
---

# A single logarithmic moment detects convergence of Brown probabilities

The area identity for the missing second moment needs a square integrable input.
The sphere has a finite area measure that permits a different comparison on the entire logarithmic class.
Under convergence of the scalar singular laws and their logarithmic moment, one additional scalar integral detects convergence of the Brown probabilities.
Vanishing relative rank and norm can still be imposed simultaneously in a matrix approximation.

## Statement

### The logarithmic class

Write \(\ell(X)=\tau\log(I+|X|)\) in a von Neumann algebra with faithful normal tracial state, allowing different algebras and using normalized traces for square matrices.
Take \(T,T_j\) affiliated with \(\ell\) finite.
Denote by \(\mu_T\) the Brown probability and by \(U_\gamma\) the logarithmic potential of a probability of finite positive logarithmic moment.
Assume
\[
       \operatorname{law}(|zI-T_j|)\longrightarrow
                   \operatorname{law}(|zI-T|)\quad\text{weakly for area a.e. } z,
             \qquad \ell(T_j)\to\ell(T).                            \tag{1}
\]
Put
\[
     \theta(z)=(1+|z|^2)^{-2},\qquad
                   J(\gamma)=\int\log(1+|w|^2)\,d\gamma(w).
\]
Use the formulas for \(H_z,K_z,\eta_z,V_T,W_T\) of [C946](Yin_C_A0946_v1.md#a-density-on-the-plane) and \(e_T\) of [C947](Yin_C_A0947_v1.md#assumptions-and-the-extra-measure) also on this class.
In particular
\[
   e_T(z,u)=\frac{u}{2\pi}\|(H_z+uI)^{-1}-(K_z+uI)^{-1}\|_2^2,\quad
      W_T(z)=\int_0^\infty e_T(z,u)\,du .
\]

The functions \(V_T,U_{\mu_T},W_T\) are in \(L^1(\theta\,dA)\).
The quantity
\[
     \mathcal L(T)=\frac2\pi\int_{\mathbb C}\theta V_T\,dA
               =J(\mu_T)+\int_{\mathbb C}\theta W_T\,dA             \tag{2}
\]
is continuous under (1), and is equal to \(J(\mu_T)\) exactly for normal \(T\).

### Limits

The Brown probabilities are tight, and on any subsequence with weak limit \(\gamma\) they converge also in the moment \(J\).
On that subsequence
\[
 \begin{split}
       U_\gamma&\le U_{\mu_T}\quad\text{everywhere},\qquad
           D=\frac2\pi(U_{\mu_T}-U_\gamma)\quad\text{a.e.},\\
       W_{T_j}&\longrightarrow W_T+D\quad\text{in }L^1(\theta\,dA),\\
       \theta e_{T_j}\,dA\,du&\Longrightarrow
                   \theta e_T\,dA\,du+\theta D\,dA\otimes\delta_0,\\
       \int_{\mathbb C}\theta D\,dA&=J(\mu_T)-J(\gamma).
 \end{split}                                                       \tag{3}
\]
The weak convergence is on \(\mathbb C\times[0,\infty)\) for bounded continuous tests.
In particular the following are equivalent on the full sequence.

1. \(\mu_{T_j}\to\mu_T\) weakly.
2. \(J(\mu_{T_j})\to J(\mu_T)\).
3. \(e_{T_j}\to e_T\) in \(L^1(\theta\,dA\,du)\).
4. \(\displaystyle\lim_{\delta\downarrow0}\limsup_j
          \int_{\mathbb C}\theta\int_0^\delta e_{T_j}(z,u)\,du\,dA(z)=0\).

### Matrix inputs

For matrix sequences \(A_j\) of size \(n_j\to\infty\) satisfying (1) with \(A_j\) in place of \(T_j\), the conclusions in [C948 on maximal limiting potentials](Yin_C_A0948_v1.md#the-largest-limiting-potential) hold with **finite positive logarithmic moment** in place of finite second moment.
In particular there are deterministic matrices \(X_j\) of the same sizes with
\[
            \|X_j-A_j\|\to0,\qquad
            \operatorname{rank}(X_j-A_j)/n_j\to0,\qquad
                        \mu_{X_j}\to\mu_T\ \text{weakly}.           \tag{4}
\]
Any changes \(B_j-A_j\) satisfying \(\ell(B_j-A_j)\to0\) preserve (1).
Such changes need not have vanishing relative rank.

## Argument

### Logarithmic tails on both laws

The translated singular laws converge at every point by the uniform quantile comparison of [C944](Yin_C_A0944_v1.md#removing-boundedness), as in C947.
In particular at zero, convergence of the integrals of \(\log(1+r)\) and weak convergence imply uniform integrability of this function.
Use bounded continuous truncations and subtract their integrals from the full logarithmic integrals.
Conversely such uniform integrability suffices for convergence of the integrals.
In terms of singular variables \(a_j\) this condition is equivalent to
\[
                   \sup_j\mathbb E\log^+(a_j/R)\to0
                                            \quad(R\to\infty),     \tag{5}
\]
by taking positive parts above levels of \(\log^+a_j\) and using the bounded difference from \(\log(1+a_j)\).
For translated inputs use \(\sigma_v(zI-T_j)\le |z|+\sigma_v(T_j)\), uniformly on bounded \(z\) sets.

The same tail estimate (5) holds for the moduli under the Brown probabilities.
Here we use [Haagerup and Schultz, Lemma 2.20 and the scaling in the proof of Theorem 2.19](../literature/pdf/HS07--author.pdf#page=19).
For the finite tracial logarithmic class the assertion applied to \(T_j/R\), \(R>0\), gives
\[
       \int\log^+(|w|/R)\,d\mu_{T_j}(w)
                                 \le\tau\log^+(|T_j|/R) .
\]
I inspected the statements and this application on p. 19 and the circular product argument on pp. 21–22 of the [author edition](../audits/literature/HS07/readme.md#yin-author-edition).
I accept this estimate at statement and applicability depth without re-auditing the underlying determinant inequalities.
The common logarithmic bound gives tightness, and (5) gives convergence of \(J\) to its value at any subsequential weak limit.

For matrix changes with \(\ell(B_j-A_j)\to0\), the difference tends to zero in measure by the scalar logarithm bound on its singular tails.
Deleting its singular values above a fixed positive tolerance costs vanishing relative rank.
The remaining change has norm at most that tolerance, giving weak convergence at every translate as in [C950](Yin_C_A0950_v1.md#necessity-and-a-matching-observation).
For the tails of a sum, the singular count above \(2r\) is at most the sum of the two counts above \(r\), by intersecting the two subspaces of norm at most \(r\).
Integrate with \(dr/r\) to obtain (5) for the sum, since the log tails of the differences are uniformly integrable by their vanishing \(\ell\).
This proves preservation of (1).

### The weighted planar integral

By [HS07 U002](../audits/literature/HS07/Yin_U002.md#affiliated-brown-probability) the Brown potential \(U_{\mu_T}\) equals the trace logarithm of \(|zI-T|\).
Its two marginal integrals and the segment logarithm are finite for almost every \(z\).
Indeed the positive logarithm of the segment is bounded by the sum of the positive logarithms of its two endpoints.
The lower tail of the segment logarithm satisfies [C946 (4)](Yin_C_A0946_v1.md#the-two-ways-of-averaging-the-logarithm) on this whole class, since that estimate is just [C944 (3)](Yin_C_A0944_v1.md#arbitrary-affiliated-translates).
The scalar formula [C946 (5)](Yin_C_A0946_v1.md#the-two-ways-of-averaging-the-logarithm) therefore gives
\[
                         V_T=U_{\mu_T}+\pi W_T/2
\]
by Tonelli applied to the nonnegative gap, without taking any second moment.

For a probability \(\gamma\) of finite positive logarithmic moment,
\[
                     \frac2\pi\int_{\mathbb C}\theta U_\gamma\,dA
                                    =J(\gamma).                    \tag{6}
\]
The negative logarithmic kernel is integrable uniformly in its center for this weight by \(\theta\le1\).
The positive part is controlled by \(\log(1+|z|)+\log(1+|w|)\).
The angular mean is \(\log\max(r,|w|)\) in the variable \(z\) at radius \(r\).
Its integral against \(4r(1+r^2)^{-2}\,dr\) is zero at \(w=0\) by inversion, and as a function of \(b=|w|>0\) has derivative \(2b/(1+b^2)\).
This proves (6).
The same bounds on the positive part, with a constant multiple and \(\ell(T)\) in place of the second scalar term, apply to \(V_T\).
Its negative part is controlled even in ordinary area by the segment bound.
Thus (2) holds with finite integrals.
If the excess is zero the inverse difference is zero for some \(z\in\mathbb C\) and \(u>0\).
Inversion in the affiliated algebra gives \(H_z=K_z\), hence normality.
The converse is immediate.

### Passing to the limit

The argument for [positive scales in C947](Yin_C_A0947_v1.md#recovering-the-segment-laws-under-scalar-convergence) applies as follows.
On a compact disk the logarithms at each positive cutoff are uniformly integrable by (5).
Their traces converge and are locally bounded, so the cutoff probabilities converge weakly at that scale by distributional differentiation and unit mass.
Integration against \((s+u)^{-2}\,ds\) gives the weak limit of the mixed trace of the two inverses times area by C944 (1).
The self-adjoint block resolvent argument there in C947 uses only \(u>0\) and bounds the Lipschitz constants by \(2u^{-5/2}\).
Thus the mixed traces converge pointwise in \(z\).
The inverse square tests determine the segment laws by the compactification argument in that proof.
Consequently \(e_{T_j}(z,u)\to e_T(z,u)\) everywhere for \(u>0\), with uniform bounds on compact sets in this open region.

The segment logarithms converge in local area \(L^1\).
For the upper tails use (5) for both marginals, and for clipping below \(\delta\) the error for the half logarithm is at most \(\pi\delta/2\) in area \(L^1\).
On disks tending to the whole plane the weighted tails are uniformly small by the growth bound for the positive part and the global unweighted negative bound.
This proves \(V_{T_j}\to V_T\) in \(L^1(\theta\,dA)\) and continuity of \(\mathcal L\).
For the subsequential Brown laws use (5) and the uniform scalar negative logarithm bound in the same way, with area error at most \(\pi\epsilon^2/2\) at distance cutoff \(\epsilon\).
Thus \(U_{\mu_{T_j}}\to U_\gamma\) in \(L^1(\theta\,dA)\).
This gives the second line of (3).
By Fatou at each \(z\) for the integral of \(e_{T_j}\) and passage to a further almost everywhere convergent subsequence of \(W_{T_j}\), \(D\ge0\) almost everywhere.
The same circular and disk averages as in [C947](Yin_C_A0947_v1.md#recovering-the-part-at-scale-zero) give the order everywhere, using just the positive logarithmic moment.
Equation (6) gives the mass of the difference.

At large scales we now have, for \(L>0\),
\[
             \int_L^\infty e_{T_j}(z,u)\,du
                         \le\frac2\pi\tau\log(I+H_z^{T_j}/L).
\]
Indeed subtract \(u^{-1}I\) from both inverses and use
\[
           \int_L^\infty\frac1u
                    \left(\frac{x}{x+u}\right)^2du
             \le\int_L^\infty\frac{x}{u(x+u)}du=\log(1+x/L).
\]
The right side of the estimate on \(e_{T_j}\) tends to zero uniformly on each compact disk in \(z\) and in \(j\), by uniform integrability of the translated logarithms.
The remaining convergence follows by [the scale separation in C947](Yin_C_A0947_v1.md#keeping-the-scale-coordinate), with the weighted spatial marginal.
Explicitly, subtract from a bounded continuous test its value at scale zero.
The integral of this subtracted value is already controlled by the weighted \(L^1\) convergence of \(W_{T_j}\).
For the difference use spatial tails, the displayed large-scale bound and uniform continuity near zero on each compact disk, leaving only compact sets at positive scales.
This proves (3).

On a subsequence with a Brown limit, \(\int\theta D\,dA=0\) is equivalent to equality of probabilities by strict positivity of \(\theta\) and the distributional Laplacian.
The integral of the weighted absolute difference of the densities tends to this mass, by integrating their minimum and using pointwise convergence at positive scales and domination by \(\theta e_T\).
The equivalences now follow by tightness.
For the fourth condition test a limit in (3) by continuous scale cutoffs supported near zero and equal to one there.
Conversely weighted \(L^1\) convergence excludes such a concentration by integrability of the limiting density.

### Selection at the matrix sizes

Take the finite determinant estimate [C948 (1)–(2)](Yin_C_A0948_v1.md#a-finite-matrix-estimate) at the prescribed budgets of that claim.
It is independent of input norms.
Every perturbation of norm at most one and relative rank tending to zero has vanishing \(\ell\), so the tightness, potential convergence and order proved above apply.
The proof of [C948 (3)–(4)](Yin_C_A0948_v1.md#compactness-and-the-maximal-law) then carries over.
Indeed one realization per size attains local area \(L^1\) error tending to zero from the clipped functions, by using a single Gaussian area weight and the exponential estimate.
The same estimate gives the probability and summability assertions exactly as there.
The local potential compactness for these selected laws and comparison with all competitors follow from (3) and the deterministic upper bound in C948 (1).
Hence the largest subsequential potential and the criterion for attaining \(\mu_T\) hold with the logarithmic hypothesis.

For existence of budgets use [C948 (8)](Yin_C_A0948_v1.md#choosing-both-budgets-to-vanish).
At a fixed fraction \(\alpha>0\) of positions clipped below \(\alpha\), the remaining portion has a positive lower bound on singular values at almost every fixed translate by [C938](Yin_C_A0938_v1.md#exceptional-points-continuity-and-necessity) and weak convergence.
Condition (5) gives uniform integrability of the positive logarithms on the quantile interval.
The negative parts of the clipped integrals are bounded on compact sets in the sense of uniform area integrability by the empirical negative logarithmic kernels, exactly as there.
Thus convergence to the quantile integral in C948 (8) holds in local area \(L^1\).
As \(\alpha\downarrow0\) this decreases to the Brown potential of \(T\), locally integrable by HS07.
The same diagonal choice gives (4).

## Current assessment

[Selected decision](#decision-reviewed-logarithmic-continuity)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T13:29 |
| status | open |
| reason | Replace the second moments by the positive logarithmic moments available on the full Brown class. Retain the scale of the defect, an exact convergence test and perturbations of prescribed matrix sizes. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The weighted identities on the logarithmic ring, all four convergence criteria, convergence with the extra mass at zero, joint matrix budgets and preservation of the input hypothesis by small logarithmic changes. |
| argument | [Argument](#argument) | Logarithmic uniform integrability, control of the two ends of the sphere, positive-scale convergence under exactly these tails, the inverse integral at infinity and verification of the matrix selection steps. |
| dependency | [C944](Yin_C_A0944_v1.md#decision-reviewed-circle-probability) | Quantiles, positive-scale laws and a uniform negative logarithm estimate via the segment formula. |
| dependency | [C946](Yin_C_A0946_v1.md#the-two-ways-of-averaging-the-logarithm) | Scalar logarithmic segment identity (5), applied before spatial integration. |
| dependency | [C947](Yin_C_A0947_v1.md#decision-reviewed-scale-zero) | Inverse-square determination, Lipschitz estimate, disk means and scale comparison, with the growth bounds replaced explicitly. |
| dependency | [C948](Yin_C_A0948_v1.md#decision-reviewed-two-budgets) | Finite determinant bound and simultaneous selection argument, with modified tail estimates. |
| dependency | [C938](Yin_C_A0938_v1.md#exceptional-points-continuity-and-necessity) | Almost everywhere injectivity. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#affiliated-brown-probability) | Logarithmic ring, Brown law and locally integrable potential. |
| dependency | [HS07, Lemma 2.20](../literature/pdf/HS07--author.pdf#page=19) | Positive logarithms of all scaled variables in the logarithmic ring. |

### Decision reviewed-logarithmic-continuity

| Field | Value |
| --- | --- |
| date | 2026-12-20T13:35 |
| status | proved |
| reason | The spherical area weight keeps the full logarithmic comparison integrable. The defect still lies at scale zero and its mass is a single logarithmic moment difference. The auxiliary adjoint error in HS07 is independent of the needed estimate as verified in R910. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The weighted identities on the logarithmic ring, all four convergence criteria, convergence with the extra mass at zero, joint matrix budgets and preservation of the input hypothesis by small logarithmic changes. |
| argument | [Argument](#argument) | Logarithmic uniform integrability, control of the two ends of the sphere, positive-scale convergence under exactly these tails, the inverse integral at infinity and verification of the matrix selection steps. |
| dependency | [C944](Yin_C_A0944_v1.md#decision-reviewed-circle-probability) | Quantiles, positive-scale laws and a uniform negative logarithm estimate via the segment formula. |
| dependency | [C946](Yin_C_A0946_v1.md#the-two-ways-of-averaging-the-logarithm) | Scalar logarithmic segment identity (5), applied before spatial integration. |
| dependency | [C947](Yin_C_A0947_v1.md#decision-reviewed-scale-zero) | Inverse-square determination, Lipschitz estimate, disk means and scale comparison, with the growth bounds replaced explicitly. |
| dependency | [C948](Yin_C_A0948_v1.md#decision-reviewed-two-budgets) | Finite determinant bound and simultaneous selection argument, with modified tail estimates. |
| dependency | [C938](Yin_C_A0938_v1.md#exceptional-points-continuity-and-necessity) | Almost everywhere injectivity. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#affiliated-brown-probability) | Logarithmic ring, Brown law and locally integrable potential. |
| dependency | [HS07, Lemma 2.20](../literature/pdf/HS07--author.pdf#page=19) | Positive logarithms of all scaled variables in the logarithmic ring. |
| support | [HS07 U002](../audits/literature/HS07/Yin_U002.md#the-unitary-in-lemma-223) | The corrected block in the proof of (2.54), the scalar check and independent deduction of (2.51) using C927 (3). |
| review | [R910](../audits/reviews/Yin_R_A0910_v1.md#finding) | All logarithmic limits, constants, weighted tails, convergence tests and matrix budgets. The scaled Brown estimate is independently verified by the power argument. |
