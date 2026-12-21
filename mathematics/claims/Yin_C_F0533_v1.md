---
author: Yin
---

# Local logarithmic potentials of Gaussian-weight extremal polynomials

<a id="statement"></a>
## Weighted norm and zero measures

Let \(M_N\in\mathbb C[z]\) be monic of degree \(N\geq 1\).
Let \(\nu_N\) be its normalized zero counting measure, with multiplicities, and set
\[
  S_N=\sup_{x\in\mathbb R}|M_N(x)|e^{-Nx^2/4}.
\]
Suppose \(\limsup_{N\to\infty} S_N^{1/N}\leq e^{-1/2}\).
Then \(\nu_N\) converges weakly on \(\mathbb C\) to the standard semicircle probability \(\mu_{\rm sc}\) on \([-2,2]\), and
\[
  \int_{\mathbb C}\log^+|y|\,d\nu_N(y)
  \longrightarrow \int_{-2}^{2}\log^+|y|\,d\mu_{\rm sc}(y).
\]
With respect to planar area, for every \(1\leq q<\infty\),
\[
  \frac1N\log|M_N(z)|
  \longrightarrow \int_{-2}^{2}\log|z-y|\,d\mu_{\rm sc}(y)
  \quad\text{in }L^q_{\rm loc}(\mathbb C).
\]
Here \(\log^+0=0\), and the potentials are considered up to planar null sets.

In particular, for a sequence \(H_N\) with the standard GOE or GUE marginal law at each \(N\) on a common probability space, the normalized logarithm of \(\operatorname{per}(zI_N-H_N)\) converges almost surely in every finite local \(L^q\) to
\(\int_{-2}^{2}\log|z-ix|\,d\mu_{\rm sc}(x)\).
Each of the two ensembles is used with a fixed choice across \(N\), and the size marginals may be coupled arbitrarily.
The probability-one event may be chosen simultaneously for all the local norms.

<a id="argument"></a>
## Arcsine averaging and the centered logarithmic kernel

Write \(\omega(dx)=(\pi\sqrt{4-x^2})^{-1}dx\) on \((-2,2)\) for the arcsine probability.
Its positive-sign logarithmic potential \(G(y)=\int\log|y-x|\,d\omega(x)\) is continuous on \(\mathbb C\), nonnegative, zero on \([-2,2]\), and \(G(y)=\log|y|+o(1)\) as \(|y|\to\infty\).
Indeed \(x=2\cos\theta\) sends normalized angular measure to \(\omega\).
Choose \(v\) with \(v+v^{-1}=y\) and \(|v|\geq 1\).
The factorization
\[
  y-2\cos\theta=v^{-1}(v-e^{i\theta})(v-e^{-i\theta})
\]
and the circular log mean give \(G(y)=\log|v|\), including \(|v|=1\) by integrability of the logarithmic singularity.
The larger modulus of the two roots of \(v^2-yv+1\) is continuous in \(y\).
It equals one on the interval, and its logarithm differs from \(\log|y|\) by a term tending to zero at infinity.

Each root gives an integrable logarithm against \(\omega\), including at the endpoints.
Since \(\int x^2\,d\omega(x)=2\), monicity and the definition of \(S_N\) imply
\[
  0\leq \int_{\mathbb C}G(y)\,d\nu_N(y)
   =\frac1N\int_{-2}^2\log|M_N(x)|\,d\omega(x)
   \leq \frac{\log S_N}{N}+\frac12.
\]
Thus \(S_N^{1/N}\to e^{-1/2}\) and \(\int G\,d\nu_N\to0\).
The Gaussian-weight zero-distribution theorem gives \(\nu_N\Rightarrow\mu_{\rm sc}\).
The accepted input is part (b) of [FY26, Theorem 4.3](https://arxiv.org/html/2608.26038v1#S4), which uses exactly this Gaussian weight, monic complex polynomials of exact degree \(N\), and this limit of \(S_N^{1/N}\).
See the [source notes](../audits/literature/FY26/readme.md#checked-inputs) for the version and inspection scope.
The weak limit integrates \(G\) to zero because its support is \([-2,2]\).
The bounded continuous function \(y\mapsto \log^+|y|-G(y)\) then gives the claimed convergence of the positive logarithmic moments.

By the [centered kernel of C393 v1](Yin_C_F0393_v1.md#kernel), weak convergence of probabilities gives convergence in \(L^q(D)\) of the integrals of \(y\mapsto\log|\cdot-y|-\log^+|y|\) on every bounded disk \(D\).
The positive logarithmic moment supplies the additive constant.
The normalized logarithm of a monic polynomial agrees almost everywhere for planar area with the potential of its zero measure.
This proves all the asserted local norm limits.

<a id="gaussian-application"></a>
### Application to the permanental polynomial

Put \(P_N(z)=\operatorname{per}(zI_N-H_N)\) and \(R_N(z)=i^{-N}P_N(iz)=\operatorname{per}(zI_N+iH_N)\).
The map \(z\mapsto iz\) carries the zeros of \(R_N\) to those of \(P_N\) with multiplicity.
The [proof of FY26, Theorem 4.4](https://arxiv.org/html/2608.26038v1#S4) gives the needed weighted norm bound almost surely, using the second moment in [Theorem 3.2](https://arxiv.org/html/2608.26038v1#S3).
Specifically, with \(h_{N,N}=\sqrt{2\pi/N}\,N!/N^N\), the Gaussian squared norm of \(R_N\) divided by \(h_{N,N}\) has expectation bounded by \(9N^2\).
A threshold \(N^4\) for the ratio has summable exceptional probabilities by Markov's inequality.
The Gaussian weighted supremum estimate of Lemma 4.2 and Stirling's formula yield \(\limsup S_N^{1/N}\leq e^{-1/2}\) on a probability-one event by the first Borel–Cantelli lemma.
This step uses the individual size laws.
Multiplication by \(i\) preserves planar area and carries the limiting measure to the rotated semicircle.

The Gaussian conclusion gives the local norm convergence asked for in [FY26, Eq. (1.2)](https://arxiv.org/html/2608.26038v1#S1).
The pinned [Lean development](https://github.com/google-deepmind/formal-papers-2026/blob/323bbda9bfb64f20e1ae0644f2d8414d417c4d35/arxiv/2608.26038/Papers/arxiv_2608_26038/ExtremalZeros.lean#L650-L659) gives a related logarithmic estimate for zeros away from the interval after rotation to the real axis.
The local proof uses the arcsine average and C393's centered kernel.

## Current assessment

[Selected decision](#decision-independently-reviewed)

## Assessment history

### Decision independently-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-21T11:14 |
| status | proved |
| reason | The arcsine average controls the positive logarithmic moment, and the centered logarithmic kernel gives the local norm limits for the deterministic and Gaussian statements. The independent finding verifies these steps and the source hypotheses. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Weighted norm and zero measures](#statement) | Deterministic limit, positive logarithmic moment, and Gaussian application for each size coupling. |
| argument | [Arcsine average and Gaussian application](#argument) | Weighted extremality, the logarithmic moment, local norm convergence and the rotation. |
| dependency | [FY26 source inputs](../audits/literature/FY26/readme.md#checked-inputs) | Theorem 4.3(b) for the weak limit, and Theorem 3.2 and Lemma 4.2 for the Gaussian application. |
| dependency | [C393 v1 centered kernel](Yin_C_F0393_v1.md#kernel) | Passage from weak convergence and the positive logarithmic moment to every finite local norm. |
| review | [Independent finding](../audits/reviews/Yin_R_F0537_v1.md#finding) | Full deterministic argument and Gaussian application at the stated source depth. |
