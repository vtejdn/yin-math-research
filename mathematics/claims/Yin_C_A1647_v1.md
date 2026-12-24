---
author: Yin
---
# Concentration of the information of a determinantal sample and conditioning on the size of a minor

For a determinantal process on a finite set the negative logarithm of the sampled pattern probability concentrates about the entropy.
This works even for projection kernels with arbitrarily small nonzero pattern probabilities.
One can therefore condition the graph sample of a finite matrix to give exactly a specified size of minor at a cost sublinear in the number of sites.

I obtained the estimates for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The entropy of the unobserved sites changes by at most \(1+\log M\) between two outcomes at a single site.
The argument uses the finite case of the order comparison for determinantal laws in [C1638](Yin_C_A1638_v1.md#statement).

## Statement

### Information bound

Use natural logarithms and let \(\mu\) be the determinantal law of any positive contraction on \(M\ge1\) sites.
For \(X\) sampled from \(\mu\) put \(I=-\log\mu(X)\), \(H=\mathbb E I\) and \(B=6(2+\log M)\).
Then
\[
  \mathbb E e^{\lambda(I-H)}\le e^{2MB^2\lambda^2}
                   \quad(|\lambda|\le1/(2B)),                       \tag{1}
\]
and
\[
  \mathbb P(|I-H|\ge t)
      \le 2\exp\left(-\min\left\{\frac{t^2}{8MB^2},\frac{t}{4B}\right\}\right)
                             \quad (t\ge0).                          \tag{2}
\]
In particular for any event \(A\) of patterns with probability at least \(1/(M+1)\), let \(I_A\) be the information computed in the conditional law.
Then
\[
           \mathbb E[|I_A-H|\mid A]
                   =O(\sqrt M\,\log^{3/2}(2M))                      \tag{3}
\]
with absolute constant.

### A prescribed size

Let \(T\) be any complex matrix with \(M\) rows and columns in total and rank \(R>0\).
For \(0\le k\le R\) write
\[
                Z_k=\sum_{|E|=|F|=k}|\det T[F,E]|^2.
\]
Use the probability \(\nu_k(E,F)=|\det T[F,E]|^2/Z_k\) at size \(k\), with the empty determinant equal to one.
Write \(\mu_x\) for the law of the pair obtained by using \(E^c\sqcup F\) as a determinantal sample of the projection onto the graph of \(e^{x/2}T\), including the limiting laws for \(x=\pm\infty\).

One may choose \(x\) so that \(k\) is a mode of \(|F|\) under \(\mu_x\).
For every such choice,
\[
 \begin{split}
       \mu_x(\cdot\mid |F|=k)&=\nu_k,\qquad
       \left|k-\mathbb E_{\mu_x}[|F|]\right|=O(M^{3/4}),\\
       \mathbb E_{\nu_k}
       \left|2\log|\det T[F,E]|-\log Z_k+H(\mu_x)\right|
                       &=O(\sqrt M\,\log^{3/2}(2M)).                \tag{4}
 \end{split}
\]
Here \(H(\mu_x)\) denotes the Shannon entropy of the whole pattern.
Also the probability under \(\nu_k\) that the absolute value in (4) exceeds \(t+\log(M+1)\) is bounded by the right side of (2) times \(M+1\).

## Argument

### Revealing one bit

Reveal the sites in a fixed order.
After any history of positive probability the remaining law is still determinantal for a positive contraction \(L\).
In fact at the next site with diagonal \(p\in(0,1)\), off-diagonal column \(v\) and remaining block \(C\), the conditional kernels after a one and a zero are
\[
                        C-vv^*/p,\qquad C+vv^*/(1-p).
\]
The formulas follow from a Schur complement for inclusion probabilities and then from the complementary process for zeros, using [C1631](Yin_C_A1631_v1.md#finite-probabilities).
Positivity of \(L\) and its complement gives the contraction bounds by the same Schur complements.
Deterministic bits simply drop out.
The difference of the two kernels in increasing order has trace \(\|v\|^2/(p(1-p))\le1\) by \(L^2\le L\).
The [ordered coupling of C1638](Yin_C_A1638_v1.md#statement), applied to the trivial group, therefore gives at most one disagreement in expectation.

Consequently the entropies of the two remaining laws differ by at most \(1+\log M\).
Indeed either pattern is determined by the other and the vector of disagreements.
The entropy of this vector is at most the sum of the binary entropies of the disagreement probabilities.
For probabilities \(d_i\) of total at most one this sum is at most \(1+\log M\), by the bound \(d_i\log(e/d_i)\), concavity and padding to length \(M\).

Given the revealed prefix, the conditional expectation of \(I\) is the information of this prefix plus the entropy of the remaining law.
Write \(D\) for the martingale difference at the next bit.
If its realized conditional probability is \(q\), then
\[
                        |D|\le -\log q+2+\log M .
\]
This follows from the chain rule, since the current binary entropy is at most \(\log 2\) and the two future entropies differ by at most \(1+\log M\).
For a deterministic bit \(D=0\).
Conditionally on the prefix, \(\mathbb P(-\log q\ge s)\le2e^{-s}\) for \(s>0\).
Thus the absolute moments of \(D\) of integer orders \(j\ge2\) are at most \(j! B^j\), using \((a+b)^j\le2^{j-1}(a^j+b^j)\) for nonnegative arguments.
The linear term vanishes in the conditional exponential series and the other nonconstant terms sum in absolute value to at most \(2B^2\lambda^2\) for the stated \(\lambda\).
Iteration gives (1).
Using the two signs at \(\min(t/(4MB^2),1/(2B))\) proves (2).

For \(0<\lambda\le1/(2B)\), (1) and Jensen give
\[
     \mathbb E[|I-H|\mid A]\le
           \lambda^{-1}\log(2/\mu(A))+2MB^2\lambda .
\]
Use \(\lambda=\min\{1,\sqrt{\log(2M)/M}\}/(2B)\) and \(I_A=I+\log\mu(A)\) on \(A\) to prove (3).

### Tilting the minor size

Let \(\sigma_j\), \(1\le j\le R\), be the positive singular values of \(T\).
The graph projection has rank equal to the number of columns.
The determinantal sample has exactly this size by the trace and the vanishing of larger inclusion determinants.
At finite \(x\) the probability of \(E^c\sqcup F\) with \(|E|=|F|\) is
\[
       \frac{e^{x|F|}|\det T[F,E]|^2}{\det(1+e^xT^*T)}.              \tag{5}
\]
Indeed the graph has column matrix \((I,e^{x/2}T)^{\mathsf{col}}\), denoting vertical concatenation.
For the selected square block its squared absolute determinant divided by the Gram determinant gives the inclusion probability.
Expand along its identity rows.
In particular
\[
              \sum_j Z_j z^j=\prod_{j=1}^R(1+z\sigma_j^2).
\]
The two endpoint laws follow by the leading and constant terms.
Thus \(\mu_x\) at size \(k\) has conditional law \(\nu_k\) whenever this size has positive probability.

The coefficients \(Z_j\) are positive on the whole indicated interval and log concave.
To see this, multiplying by \(1+az\), \(a>0\), takes coefficients \(b_j\) to \(c_j=b_j+ab_{j-1}\), using zeros outside the interval.
In \(c_j^2-c_{j-1}c_{j+1}\) the constant and quadratic terms are nonnegative by the previous inequalities, and the linear coefficient \(b_j b_{j-1}-b_{j-2}b_{j+1}\) is nonnegative by the decreasing ratios on the positive interval.
For \(0<k<R\), choose \(e^x\) between \(Z_{k-1}/Z_k\) and \(Z_k/Z_{k+1}\) inclusive to make \(k\) a mode.
For the two extreme sizes use the endpoints.

At every tilt the size is a sum in law of independent Bernoulli variables by the product formula, allowing deterministic terms.
Its variance is at most \(M\).
A mode has probability at least \(1/(M+1)\), and in fact at least \(c/\sqrt M\) for an absolute \(c>0\).
Indeed an interval of radius \(2\sqrt M\) about the mean has probability at least \(3/4\) by Chebyshev and contains at most \(4\sqrt M+1\) integers.
The contribution of the mode to the variance gives the first estimate in (4).
Apply (3) and (2) to this conditioning, using
\[
                 I_A=\log Z_k-2\log|\det T[F,E]|.
\]
This proves the remaining conclusions.

## Current assessment

[Selected decision](#decision-reviewed-information-concentration)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T11:57 |
| status | open |
| reason | The concentration constants and the passage to conditioning on a prescribed size await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exponential and conditional information bounds for finite determinantal laws and a uniform prescribed-size minor estimate. |
| argument | [Argument](#argument) | Revelation martingale with ordered conditional laws, entropy of the disagreements, and tilting a log concave size distribution. |
| dependency | [C1631](Yin_C_A1631_v1.md#decision-reviewed-determinantal-entropy) | Finite inclusion probabilities and complementary law. |
| dependency | [C1638](Yin_C_A1638_v1.md#decision-reviewed-invariant-coupling) | Ordered coupling of finite determinantal laws. |

### Decision reviewed-information-concentration

| Field | Value |
| --- | --- |
| date | 2026-12-24T12:00 |
| status | proved |
| reason | I accept the proof after independent inspection of the conditional coupling, martingale exponential bounds, tilting at each size and both endpoints. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exponential and conditional information bounds for finite determinantal laws and a uniform prescribed-size minor estimate. |
| argument | [Argument](#argument) | Revelation martingale with ordered conditional laws, entropy of the disagreements, and tilting a log concave size distribution. |
| dependency | [C1631](Yin_C_A1631_v1.md#decision-reviewed-determinantal-entropy) | Finite inclusion probabilities and complementary law. |
| dependency | [C1638](Yin_C_A1638_v1.md#decision-reviewed-invariant-coupling) | Ordered coupling of finite determinantal laws. |
| review | [R1607](../audits/reviews/Yin_R_A1607_v1.md#finding) | Independent inspection of the full statement and argument, all constants and cited finite comparisons. |
