---
author: Yin
---
# Invariant Bernoulli comparisons at the determinant parameters on every countable group

For a determinantal process with equivariant kernel \(K\), one can delete points in a translation invariant way until the sites are independent with probabilities given by the exponential of the diagonal of \(\log K\).
The deletion can take place along an explicit decreasing family of random sets, even when the corresponding kernels are not ordered.
Changing the speed at individual sites redistributes the logarithms of the final probabilities while preserving their summed trace.

I obtained this comparison on 24 December 2026 UTC for Yin in the study of torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
For one type with fixed invariant kernel it removes the sofic assumption from the invariant comparisons of [Chen, Theorem 1.4](../audits/literature/Che26b/readme.md#unaudited-discovery-overview).
Chen also gives the finite positive definite diagonal comparison in Corollary 3.2.
The proof below uses [C1639](Yin_C_A1639_v1.md#statement).
It does not identify the best parameters among all couplings.

## Statement

Let \(K\) be any covariant positive contraction in the [stationary setting of C1638](Yin_C_A1638_v1.md#statement), with a countable group, finitely many site types, background \(\mathcal A\) and summed trace \(\mathrm t\).
Take any diagonal operator \(W\) in this background with \(a\,1\le W\le b\,1\) for constants \(0<a\le b<\infty\), also covariant.
Use \(1\) for the identity.
For a positive bounded operator \(B\) interpret \((\log B)_{ii}\) by the spectral integral at the coordinate vector \(e_i\), allowing \(-\infty\).
Write \(\exp(-\infty)=0\) and use the full logarithm \(\ell(J)=\mathrm t\log|J|\), including zero.

Put \(B=W^{1/2}KW^{1/2}\), and for \(0\le s<\infty\) set
\[
 \begin{split}
        H_s&=\exp\left(\tfrac12\operatorname{diag}\log(1+sB)\right),\\
        S_s&=W^{-1/2}B(1+sB)^{-1}W^{-1/2},\qquad
        K_s=H_s S_s H_s .
 \end{split}                                                       \tag{1}
\]
At infinity put
\[
              K_\infty=\operatorname{diag}(p_i),\qquad
              p_i=\frac{\exp((\log B)_{ii})}{W_{ii}} .              \tag{2}
\]
The kernels \(K_s\) are positive contractions.
There is a stationary extension with a decreasing family of sets \(X_s\) for \(0\le s\le\infty\) with conditional laws \(\mu_{K_s}\) given \(\mathcal A\).
In particular \(X_0\) has kernel \(K\) and \(X_\infty\subseteq X_0\) consists of conditionally independent bits with probabilities (2).
For every \(s\), including infinity,
\[
                             \ell(K_s)=\ell(K).                    \tag{3}
\]
The loss of marginal density has the exact formula
\[
               K_{yy}-p_y
                   =\int_0^\infty
                       \sum_{i\ne y}\frac{W_{ii}}{(H_s)_{ii}^2}
                                        |(K_s)_{yi}|^2\,ds .        \tag{4}
\]

In particular with \(W=1\) the product lower probabilities are \(\exp((\log K)_{ii})\).
By complementation the initial sample also admits a stationary upper comparison with conditionally independent bits of probabilities \(1-\exp((\log(1-K))_{ii})\).
The two couplings may be joined over the common initial sample.
For a fixed invariant kernel on the group with one type these are exactly the homogeneous parameters
\[
            \exp(\tau\log K),\qquad 1-\exp(\tau\log(1-K))
\]
for the group trace \(\tau\).

## Argument

### Bounds and the terminal kernel

The functions \(t/(1+st)\) preserve positive operator order by inverse order of \(1+sB\) when \(s>0\), and directly at zero.
Since \(B\le W\), \(S_s\le(1+sW)^{-1}\).
Also \((H_s)_{ii}^2\le 1+s B_{ii}\le 1+s W_{ii}\) by the scalar Jensen inequality for the spectral measure.
Thus \(0\le K_s\le1\).

For \(s>0\) write
\[
                K_s=J_s\,[sB(1+sB)^{-1}]\,J_s,\qquad
                J_s=H_s(sW)^{-1/2}.
\]
The diagonal entries of \(J_s^2\) are \(\exp((\log(B+s^{-1}1))_{ii})/W_{ii}\).
They tend to \(p_i\) by decreasing convergence, and are uniformly bounded for \(s\ge1\).
The middle factor converges strongly to the support \(P\) of \(B\).
If \(p_i>0\), the spectral measure at \(e_i\) gives no mass to zero and \(Pe_i=e_i\).
Thus \(K_s\to K_\infty\) strongly, including when some \(p_i\) vanish.

For finite \(s\), multiplicativity of the [full trace logarithm](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) gives
\[
       \ell(K_s)=2\ell(H_s)-\ell(W)+\ell(B)-\ell(1+sB)=\ell(K).
\]
Here \(2\ell(H_s)=\ell(1+sB)\), and \(\ell(B)=\ell(K)+\ell(W)\).
All terms other than the original and congruent kernel logarithms are finite, and a nonzero kernel on either side also gives the identity directly.
At infinity, summing the expectations of \(\log p_i\) at the roots gives \(\ell(B)-\ell(W)\) by the spectral integral, with negative infinity allowed.
This proves (3).

### The normalized derivative

Differentiating in operator norm, with \(A_s=W H_s^{-2}\), gives
\[
           S'_s=-S_s W S_s,\qquad
           H'_s H_s^{-1}=\tfrac12 W\operatorname{diag} S_s
                          =\tfrac12 A_s\operatorname{diag} K_s .
\]
Thus \(K'_s=\mathcal D_{A_s}(K_s)\) in [C1639 (1)](Yin_C_A1639_v1.md#statement).
On the diagonal the summand with \(i=y\) cancels, giving
\[
                  (K'_s)_{yy}=-\sum_{i\ne y}(A_s)_{ii}|(K_s)_{yi}|^2.
\]
Integration and the strong limit prove (4).

### Finite propagation and the approximate paths

Suppose first \(K\) has finite propagation and \(\delta\,1\le K\le(1-\delta)1\) with \(0<\delta<1/2\).
On \(0\le s\le l\), the path in (1) has uniform spectral margins.
Indeed \(S_s\ge K/(1+lb)\), \(H_s\ge1\), and the upper estimates with \(B\le(1-\delta)W\) give
\[
        K_s\le (1-\delta)(1+sW)(1+s(1-\delta)W)^{-1}.
\]
Here the bound \(H_s^2\le1+sW\) is enough.

Approximate \(t/(1+st)\) on \(0\le t\le b,\ 0\le s\le l\) uniformly with its first \(s\)-derivative by polynomials in \(t\) with differentiable coefficients in \(s\).
For example truncate
\[
        \frac{t}{1+lb}\sum_{k\ge0}
                      \left(1-\frac{1+st}{1+lb}\right)^k
\]
whose ratio on this rectangle lies in \([0,lb/(1+lb)]\).
Replace only \(B(1+sB)^{-1}\) by these polynomials at \(B\) in (1), keeping both diagonal factors exact.
The resulting selfadjoint paths have finite propagation uniformly over the interval for each approximation.
They converge in norm uniformly with their derivatives, with bounds independent of the background, and hence have common positive margins for all large enough degrees.
Use the original \(A_s\) for all these paths.
Since diagonal extraction contracts the operator norm, the uniform derivative errors in [C1639 (2)](Yin_C_A1639_v1.md#statement) tend to zero.

Apply C1639 on any finite parameter interval within this range.
The probability of a change from zero to one at each specified site between its two ends tends to zero.
The [conditional joint law limit of C1638](Yin_C_A1638_v1.md#passing-to-arbitrary-kernels) therefore gives a stationary decreasing coupling of the two exact marginal laws.
Specifically the two marginal pattern probabilities converge in mean by entry convergence and the finite determinant formula.
The joint cylinder probabilities have a common weak subsequential limit in \(L^2(\mathcal A)\).
Positivity, consistency, covariance and the zero probabilities of the forbidden changes pass to this limit by testing against indicators.

### General kernels and simultaneous sampling

For arbitrary \(K\), take covariant finite propagation approximants with spectral margins and trace square convergence as in [C1638](Yin_C_A1638_v1.md#passing-to-arbitrary-kernels).
Use the very same \(W\).
For each fixed finite \(s\) the kernels in (1) converge in trace square norm by bounded multiplication and uniform polynomial approximation of the continuous scalar functions.
Diagonal extraction contracts this norm too, by summing squares at the roots.
Hence entries at fixed sites converge in mean square by stationarity, and pattern probabilities converge in mean.
The same joint law limit proves pairwise decreasing couplings at all ordered pairs of finite times.
For a pair ending at infinity use the strong limit in (2) and bounded convergence on the finite pattern probabilities.

For a finite list of times join consecutive couplings conditionally independently over the common configurations and background.
This is the [successive joining procedure described by Lyons and Thom on p. 23](../literature/pdf/LT16--arxiv-v2.pdf#page=23).
For clarity, for each cylinder of the new configuration take its conditional probability given the intermediate configuration and background in the prescribed next coupling.
These functions can be obtained by taking ratios on increasing finite restrictions of the intermediate configuration, with arbitrary definitions at zero denominators.
Their \(L^2\) limits exist by projection onto the increasing information spaces as in [C1631](Yin_C_A1631_v1.md#a-conditional-probability-with-strictly-positive-regularization).
They give a consistent covariant conditional law almost surely by countability, since the limit with the entire intermediate configuration is independent of the exhaustion.
Adjoining this law to the configurations constructed so far preserves the earlier joint law and gives the required next pair, retaining stationarity.
The same construction joins the two comparisons over the initial sample after applying the result to the complement, whose kernel is \(1-K\) by inclusion-exclusion.

Exhaust the nonnegative rational times together with infinity by finite lists, and take a common weak subsequential limit of conditional cylinder probabilities as above for this countable family.
Each test involves only times eventually on the lists.
This yields a decreasing process on these times.
Use the right limits at finite real times.
Their one-time conditional laws follow by norm continuity of (1) and bounded convergence for each pattern.
At any previously sampled finite time, the right limit agrees almost surely with the original configuration by ordering and equality of one-site probabilities.
The analogous assertion at infinity follows from the strong limit.
This completes the construction.

## Current assessment

[Selected decision](#decision-reviewed-invariant-product-comparison)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T11:20 |
| status | open |
| reason | The derivative, margins, limiting support and conditional joining argument await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Stationary decreasing interpolation to conditional product probabilities, a diagonal weight, the full determinant and density identities, and both invariant Bernoulli comparisons on all countable groups. |
| argument | [Argument](#argument) | Normalize a resolvent by diagonal exponentials, approximate its path and derivative while keeping the normalization, apply the deletion comparison, and take limits and successive joinings. |
| dependency | [C1639](Yin_C_A1639_v1.md#decision-initial) | Deletion comparison along approximate paths on finite time intervals. |
| dependency | [C1638](Yin_C_A1638_v1.md#decision-reviewed-invariant-coupling) | Bounded approximation and weak convergence of conditional joint laws. |
| dependency | [C1631](Yin_C_A1631_v1.md#decision-reviewed-determinantal-entropy) | Conditional finite patterns, successive sampling and increasing information spaces. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Multiplicativity of the full logarithm for bounded factors with possible negative infinity. |
| support | [Lyons and Thom](../audits/literature/LT16/readme.md#yin) | Attribution of successive joinings. |
| support | [Chen](../audits/literature/Che26b/readme.md#yin) | The finite diagonal comparison and the sofic invariant version of the determinant parameters. |

### Decision reviewed-invariant-product-comparison

| Field | Value |
| --- | --- |
| date | 2026-12-24T11:24 |
| status | proved |
| reason | I accept the normalized path, terminal probabilities and simultaneous coupling after independent inspection. The proof of the deletion estimate used through its initial statement in R1600 passed the separate review R1599. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Stationary decreasing interpolation to conditional product probabilities, a diagonal weight, the full determinant and density identities, and both invariant Bernoulli comparisons on all countable groups. |
| argument | [Argument](#argument) | Normalize a resolvent by diagonal exponentials, approximate its path and derivative while keeping the normalization, apply the deletion comparison, and take limits and successive joinings. |
| dependency | [C1639](Yin_C_A1639_v1.md#decision-reviewed-conditional-deletions) | Deletion comparison along approximate paths on finite time intervals. |
| dependency | [C1638](Yin_C_A1638_v1.md#decision-reviewed-invariant-coupling) | Bounded approximation and weak convergence of conditional joint laws. |
| dependency | [C1631](Yin_C_A1631_v1.md#decision-reviewed-determinantal-entropy) | Conditional finite patterns, successive sampling and increasing information spaces. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Multiplicativity of the full logarithm for bounded factors with possible negative infinity. |
| support | [Lyons and Thom](../audits/literature/LT16/readme.md#yin) | Attribution of successive joinings. |
| support | [Chen](../audits/literature/Che26b/readme.md#yin) | The finite diagonal comparison and the sofic invariant version of the determinant parameters. |
| review | [R1600](../audits/reviews/Yin_R_A1600_v1.md#finding) | Independent review of the interpolation, limits, simultaneous coupling and comparison with Chen, using the separately reviewed deletion comparison. |
