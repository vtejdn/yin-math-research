---
author: Yin
---

# All loss in Brown approximation lies at scale zero

The singular laws of the translates may converge everywhere while the Brown measures converge to a different probability.
Under convergence of the second trace moments, the amount lost and its position on the plane can both be recovered.
Only scalar translated singular laws are required.
We allow unbounded operators in different finite tracial algebras.

## Statement

### Assumptions and the extra measure

Let \(T_j,T\) be square integrable affiliated operators with faithful normal tracial states, denoted by \(\tau\) on their respective algebras.
Assume
\[
  \operatorname{law}(|zI-T_j|)\longrightarrow
                   \operatorname{law}(|zI-T|)\quad\text{weakly for area a.e. }z,
          \qquad \|T_j\|_2^2\longrightarrow\|T\|_2^2 .               \tag{1}
\]
Uniformly bounded inputs converging in star moments satisfy (1).
Write \(\mu_T\) for the Brown probability and \(U_\lambda(z)=\int\log|z-w|\,d\lambda(w)\) for the logarithmic potential of a probability with finite second moment.
Use \(H_z,K_z,V_T,W_T,N_u\) of [C946](Yin_C_A0946_v1.md#statement), adding a superscript for the input if needed.
Set
\[
      e_T(z,u)=\frac{u}{2\pi}
          \|(H_z+uI)^{-1}-(K_z+uI)^{-1}\|_2^2,\qquad u>0 .
\]
Thus \(\int_0^\infty e_T(z,u)\,du=W_T(z)\) and
\(\int_{\mathbb C}e_T(z,u)\,dA(z)=N_u^T-1\).
Here \(dA\) is planar area.

The probabilities \(\mu_{T_j}\) are tight.
On any subsequence converging weakly to a probability \(\lambda\), use \(j\) for that subsequence.
Then
\[
     U_\lambda\le U_{\mu_T}\quad\text{everywhere},\qquad
       m_2(\mu_{T_j})\to m_2(\lambda)\le m_2(\mu_T).
\]
Define \(D=(2/\pi)(U_{\mu_T}-U_\lambda)\) almost everywhere.
Then
\[
 \begin{split}
        &D\ge0,\qquad \int_{\mathbb C} D\,dA=m_2(\mu_T)-m_2(\lambda),\\
        &W_{T_j}\longrightarrow W_T+D
                              \quad\text{in }L^1(\mathbb C,dA),\\
        &e_{T_j}\,dA\,du\ \Longrightarrow\
                 e_T\,dA\,du+D\,dA\otimes\delta_0
                               \quad\text{on }\mathbb C\times[0,\infty),\\
        &\int_{\mathbb C}\int_0^\infty |e_{T_j}-e_T|\,du\,dA
                        \longrightarrow \int_{\mathbb C}D\,dA .
 \end{split}                                                       \tag{2}
\]
The weak convergence of these finite measures tests bounded continuous functions.
For every smooth compactly supported \(\phi\),
\[
                \int\phi\,d(\mu_T-\lambda)
                                 =\frac14\int D\Delta\phi\,dA .      \tag{3}
\]

### Criteria for the original sequence

Under (1) all of the following are equivalent.

1. \(\mu_{T_j}\) tends weakly to \(\mu_T\).
2. \(m_2(\mu_{T_j})\to m_2(\mu_T)\).
3. \(W_{T_j}\to W_T\) in area \(L^1\).
4. \(e_{T_j}\to e_T\) in \(L^1(dA\,du)\).
5. \(\displaystyle\lim_{\delta\downarrow0}\limsup_j
                \int_0^\delta (N_u^{T_j}-1)\,du=0.\)

In (1), the translated singular laws may equivalently be tested on a dense set.
No choice of eigenvectors, or identification of the tracial algebras, is part of these criteria.

## Argument

### Recovering the segment laws under scalar convergence

Translating the scalar parameter by \(a\) changes each singular quantile by at most \(|a|\) by [C944](Yin_C_A0944_v1.md#removing-boundedness).
Thus every bounded Lipschitz test is equicontinuous in \(z\) and convergence on a dense set gives convergence everywhere.
Approximation of interval indicators at continuity points gives weak convergence.
For uniformly bounded inputs convergence of star moments gives the moments of each squared singular variable on a common compact interval and hence weak convergence there.

For \(s>0\) the clipped logarithms of the translates converge in trace for every \(z\).
Indeed the positive logarithm is subquadratic in the singular value and the squared singular moments have a common bound for \(z\) in compact sets by (1) and the triangle inequality.
The same reasoning applies to the centering term in [C944 (2)](Yin_C_A0944_v1.md#arbitrary-affiliated-translates).
Consequently the cutoff probabilities \(\nu_s^{T_j}\) converge on smooth compact tests by distributional differentiation, and weakly as all have mass one.

For fixed \(u>0\) write
\[
           k_j(z)=\tau\big((H_z^{T_j}+uI)^{-1}(K_z^{T_j}+uI)^{-1}\big).
\]
Let \(k\) denote the analogous function for \(T\).
For the segment law \(\eta_z^{T_j}\) of C946, this is the integral of \((x+u)^{-2}\), by the scalar segment calculation there.
Thus [C944 (1)](Yin_C_A0944_v1.md#holomorphic-matrices) gives
\[
          k_j(z)\,dA(z)=\pi\int_0^\infty(s+u)^{-2}\nu_s^{T_j}(dz)\,ds.
\]
It follows by dominated convergence that the measures converge weakly to \(k(z)\,dA(z)\).

The functions are bounded by \(u^{-2}\) and uniformly Lipschitz in \(z\) for fixed \(u\).
Indeed use the self-adjoint block with diagonal zero, lower left \(zI-T_j\) and upper right its adjoint.
Its resolvent with the block minus \(i\sqrt u I\) in the denominator has norm at most \(1/\sqrt u\).
The diagonal entries of the inverse are \(i\sqrt u\) times the two positive inverses in \(k_j\), by spectral calculus on the square.
The block changes by at most the parameter distance in operator norm of the difference, so the inverse difference formula gives the asserted bounds.
The same applies to \(k\).
Testing on small balls with a continuous probability density therefore gives pointwise convergence \(k_j(z)\to k(z)\).

At each \(z\) the segment laws converge weakly.
To verify determination here, use subsequential limits on the compactification \([0,\infty]\) identified by \(x\mapsto (1+x)^{-1}\).
Integrating the second inverse powers from \(u\) to infinity gives the first inverse power for each \(u>0\).
The integrands extend by zero at infinity and are bounded by the integrable inverse square of the parameter on that interval.
Differentiating in \(u\) near one gives all positive integer powers of \((1+x)^{-1}\).
Together with total mass one they determine the compactified measure, whose identified limit has no mass at infinity.
This proves the claim without reconstructing the coupling from its two marginals.

In particular \(e_{T_j}(z,u)\to e_T(z,u)\) at each positive \(u\) and every \(z\), by the mixed term just proved and the two marginal tests in the square.
This convergence also holds in \(L^1\) on compact sets in the open region \(u>0\), by the inverse bounds.
Moreover
\[
                         V_{T_j}\to V_T
                                    \quad\text{in }L^1_{\rm loc}(dA). \tag{4}
\]
For the positive logarithm of the segment variable use sublinear growth and the uniform local bound on its first moment.
For the negative logarithm the uniform error from replacing each \(x\) by \(\max(x,\delta)\) in the segment logarithm integral is at most \(\pi\delta\) in area \(L^1\) by [C946 (4)](Yin_C_A0946_v1.md#the-two-ways-of-averaging-the-logarithm).
This gives (4).

### Recovering the part at scale zero

By [C946 (2)](Yin_C_A0946_v1.md#a-sum-over-scales) the Brown second moments are uniformly bounded, hence the probabilities are tight.
On a weakly convergent subsequence the limit \(\lambda\) has finite second moment by truncation.
For a fixed disk, the logarithmic potentials \(U_{\mu_{T_j}}\to U_\lambda\) in area \(L^1\) on the disk.
Indeed, a cutoff at distance \(\epsilon\) costs at most
\(\int_{|z|<\epsilon}\log(\epsilon/|z|)\,dA(z)=\pi\epsilon^2/2\) by translation and integration against the probabilities.
Positive logarithmic tails on this disk are uniformly negligible by the second moment bound.
For both ends cut, use bounded continuous tests and bounded convergence on the disk.

It follows from (4) and [C946 (1)](Yin_C_A0946_v1.md#a-density-on-the-plane) that \(W_{T_j}\to W_T+D\) locally in \(L^1\).
Pointwise convergence of the nonnegative \(e_{T_j}\) gives \(\liminf_j W_{T_j}\ge W_T\) by Fatou.
Thus \(D\ge0\) almost everywhere, by taking a subsequence realizing pointwise convergence of the local \(L^1\) limits almost everywhere.
The potential inequality follows at every point by averaging over disks shrinking to the point.
Indeed the circular means of a logarithmic potential there integrate \(\log\max(r,|z-w|)\) in \(w\), decreasing to the potential as \(r\downarrow0\).
The disk means have the same limit, including minus infinity.

For any probability \(\sigma\) of finite second moment,
\[
       \lim_{R\to\infty}\frac2\pi
               \int_{|z|<R}(U_\sigma(z)-\log|z|)\,dA(z)=m_2(\sigma)
\]
by the nonnegative angular means used in [C946](Yin_C_A0946_v1.md#the-brown-term-and-the-positive-scales).
Subtracting these formulas and using \(D\ge0\) gives the first line of (2).
It also gives \(m_2(\lambda)\le m_2(\mu_T)\).
The distributional Laplacian of the difference gives (3), since \(\Delta\log|z|=2\pi\delta_0\).

There is no further loss at spatial infinity.
In fact
\[
 \begin{split}
 \limsup_j\int W_{T_j}\,dA
   &=\|T\|_2^2-\liminf_j m_2(\mu_{T_j})\\
   &\le \|T\|_2^2-m_2(\lambda)=\int(W_T+D)\,dA
                \le\liminf_j\int W_{T_j}\,dA .
 \end{split}
\]
The last comparison uses local convergence and positivity.
Equality throughout proves convergence of the second moments by C946 and (1).
It upgrades the local \(L^1\) convergence to the global assertion by cutting outside a sufficiently large disk.

### Keeping the scale coordinate

For compactly supported continuous tests on \(\mathbb C\times[0,\infty)\), contributions bounded away from zero in \(u\) converge by the positive-scale argument.
There is uniform control at \(u=\infty\) on every fixed disk in \(z\).
Indeed for a positive \(H\),
\[
        \|(H+uI)^{-1}-u^{-1}I\|_2^2
             \le u^{-3}\tau H ,
\]
by spectral integration, and the same bound holds for \(K\).
Hence \(e_{T_j}(z,u)\le 2\|zI-T_j\|_2^2/(\pi u^2)\).
The spatial tails are uniformly small by global convergence of \(W_{T_j}\).
For a bounded continuous test \(f\), subtract \(f(z,0)\), whose integral is covered by convergence of \(W_{T_j}\).
On a fixed disk the difference is uniformly small near zero by continuity.
Between these tails the convergence follows from the interior \(L^1\) result.
This gives the weak convergence with the stated extra measure.
Finally \(\min(e_{T_j},e_T)\) converges to \(e_T\) in \(L^1\) by domination, so subtracting twice its integral from the two masses gives the last line of (2).

### Equivalences

On a convergent subsequence, \(D=0\) almost everywhere exactly when \(\lambda=\mu_T\), by (3) and the definition.
Vanishing of the excess is therefore equivalent to equality of the Brown second moments.
The global \(L^1\) assertions in (2) give the equivalence with the two density tests.
These implications hold on the original sequence by tightness and subsequence selection, or by compactifying the plane and using the second moment bound to exclude mass at infinity.
Convergence in the fourth test implies the fifth by integrability of \(e_T\) and its scale marginal.
Conversely the fifth condition excludes any mass on scale zero in every limit in (2), by testing continuous functions of scale between zero and one supported in \([0,\delta)\) with value one at zero.
It thus forces \(D=0\) on every such subsequence.

## Current assessment

[Selected decision](#decision-reviewed-scale-zero)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T12:55 |
| status | open |
| reason | Identify the exact loss of continuity for Brown probabilities from convergence of the scalar translated singular laws, keeping the scale coordinate and allowing different finite tracial algebras. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Subsequential limits and their exact densities, pointwise potential order, convergence of second moments to the subsequential moment, and all five tests for Brown convergence. |
| argument | [Argument](#argument) | Recovery of the segment law via a scalar resolvent and a self-adjoint block, uniform logarithmic control, spatial tightness, scaled measures, and identification of the excess at zero. |
| dependency | [C944](Yin_C_A0944_v1.md#decision-reviewed-circle-probability) | Scalar cutoff probabilities, tracial quantiles and segment law for affiliated translates. |
| dependency | [C946](Yin_C_A0946_v1.md#decision-reviewed-second-moment-loss) | The second moment identities, logarithmic density and the angular integral. |
| dependency | [C852](Yin_C_A0852_v1.md#subharmonic-functions-and-circle-means) | Circular means of the scalar logarithm. |
| support | [Sni02](../audits/literature/Sni02/readme.md#unaudited-discovery-overview) | Upper semicontinuity at deterministic matrix approximations in Lemma 2 and the example of the nilpotent shift. |

### Decision reviewed-scale-zero

| Field | Value |
| --- | --- |
| date | 2026-12-20T13:01 |
| status | proved |
| reason | The positive scales converge already under the scalar hypotheses. The difference of the two logarithmic potentials records all excess mass in the limit, including its distribution on the plane. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Subsequential limits and their exact densities, pointwise potential order, convergence of second moments to the subsequential moment, and all five tests for Brown convergence. |
| argument | [Argument](#argument) | Recovery of the segment law via a scalar resolvent and a self-adjoint block, uniform logarithmic control, spatial tightness, scaled measures, and identification of the excess at zero. |
| dependency | [C944](Yin_C_A0944_v1.md#decision-reviewed-circle-probability) | Scalar cutoff probabilities, tracial quantiles and segment law for affiliated translates. |
| dependency | [C946](Yin_C_A0946_v1.md#decision-reviewed-second-moment-loss) | The second moment identities, logarithmic density and the angular integral. |
| dependency | [C852](Yin_C_A0852_v1.md#subharmonic-functions-and-circle-means) | Circular means of the scalar logarithm. |
| support | [Sni02](../audits/literature/Sni02/readme.md#unaudited-discovery-overview) | Upper semicontinuity at deterministic matrix approximations in Lemma 2 and the example of the nilpotent shift. |
| support | [Sni02 source scope](../audits/literature/Sni02/readme.md#yin-on-deterministic-matrix-sequences) | Read the polynomial upper estimate on the norm interval of the translated limit, as detailed by R905. |
| review | [R905](../audits/reviews/Yin_R_A0905_v1.md#finding) | Both tightness arguments, the segment law at a fixed translate, convergence in area, all five tests and the application scope of the comparison. |
