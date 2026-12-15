---
author: Yin
---

# Almost-sure Brown convergence for a nonlinear expression with an independent additive color

<a id="statement"></a>
## Inputs and inverse choices

Use the [independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) with (L-off), (D-trunc), and centered strict upper entries of second absolute moment \(1/n\).
Partition the colors into \(W_1,\ldots,W_g\) and \(V_1,\ldots,V_l\), with \(g\ge1\), and put
\[
     Y=\sum_{j=1}^g c_j W_j,\qquad
               \sum_j|c_j|^2=1,\qquad
     X=Y+F(V,Q(V)^{-1},(Q(V)^{-1})^*) .
\]
Here \(F\) is any fixed scalar output given by sums of products of those letters and rectangular complex constants of compatible sizes, amplified by the physical identity.
In particular one may use **any scalar noncommutative polynomial** of \(V\), omitting \(Q\).
More generally \(Q\) is a fixed square affine pencil in the \(V\)'s of size \(h\), injective at the free semicircular inputs, with possibly unbounded affiliated inverse.
Multiple affine pencils can be combined by direct sum.
The letters of \(V\) do not include any of the additive colors.
A nonzero common scale on the additive term is allowed by rescaling the expression and the output.
Write \(x\) for the corresponding free expression on a freely independent standard semicircular tuple in a finite von Neumann algebra with faithful normal tracial state, using actual affiliated inverses.

Use \(Q_n=Q(V)\) and, in the finite expression, a chosen inverse \(I_n'\) and its adjoint.
The following choices use all sizes, whether singular or not.

* Use \((Q_n^*Q_n+t_n I)^{-1}Q_n^*\) with \(t_n\to0\), \(t_n>0\), or invert just the singular values of \(Q_n\) above \(t_n\), taking zero on the rest.
* Use the Moore–Penrose inverse, including the ordinary inverse whenever defined.
* One may switch between these choices, for example using the exact inverse on success and the first choice elsewhere.

The switch and positive thresholds may depend measurably on the \(V\)'s, all diagonals and auxiliary data.
That whole collection must be independent of the additive strict uppers at that size.
Positive thresholds on the sizes where used must tend to zero almost surely.

Assume, under any coupling across sizes, almost surely
\[
 \begin{split}
       g_n&=n^{-1}\sum_{i=1}^n
            \left(\log^+|Y_{ii}|+\sum_j\log^+|(V_j)_{ii}|\right)
                                                         =o(\log n),\\
       b_n&=n^{-1}\sum_i\log^+s_i(I_n')=o(\log n) .                     \tag{1}
 \end{split}
\]
Use \(\log^+0=0\) and omit the second test when there is no inverse.
This second test holds automatically for either positive regularization at **any** \(t_n\ge n^{-B}\) eventually for fixed \(B<\infty\).
The first holds in particular for diagonals bounded in normalized modulus by a fixed power of \(n\) eventually almost surely.
No power moments of the diagonal entries are then required.

<a id="limits"></a>
## Weak limits and ordinary potentials

Let \(\mu_n\) count eigenvalues with algebraic multiplicities, and let \(\mu\) be the Brown probability of \(x\).
On one event of probability one,
\[
 \begin{split}
            &\mu_n\Rightarrow\mu,\\
            &U_{\mu_n}-r_n\longrightarrow U_\mu
                    \quad\text{in all }L^p_{\rm loc}(\mathbb C),\quad 1\le p<\infty ,
       \qquad
          r_n=\int\log^+|y|\,d(\mu_n-\mu)(y),
 \end{split}                                                           \tag{2}
\]
with \(U_\lambda(z)=\int\log|z-y|\,d\lambda(y)\).
The mean probabilities tend weakly to \(\mu\), and each centered potential norm error on a fixed disk has every positive finite moment tending to zero.
Unadjusted potential convergence in any of these disk norms is equivalent to \(r_n\to0\), almost surely, in probability or in any specified positive finite moment, respectively.

If \(g_n\to0\) and, when present, \(b_n\to h\tau_h\log^+|Q(s)^{-1}|\) almost surely, then \(r_n\to0\) almost surely.
Here \(s\) denotes the free tuple for \(V\), and \(\tau_h\) the amplified normalized trace.
In particular for polynomials no inverse test is needed, and with bounded average raw second moments on all diagonals the [power, logarithmic and expectation conclusions](Yin_C_F0393_v1.md#statement) hold with the actual polynomial degree.
For arbitrary injective \(Q(s)\) there also exists a deterministic sequence of Tikhonov parameters tending to zero for which the stated \(b_n\) convergence holds almost surely.

This gives a class of [F0012](../tasks/Yin_T_F0012_v4.md#axis-b-operators) including, for example, \(W_1+V_1V_2-V_2V_1\) and \(W_1+V_1^{-1}V_2\).
The inverse symbol in the second example specifies the free target, with the finite choices and hypotheses above.
These conclusions give no general eventual invertibility assertion.

<a id="proof"></a>
## Singular comparison for the rational expression

Use the [affiliated logarithm rules](Yin_C_F0394_v1.md#proof) for the injective affine denominator and the [bidiagonal realization](Yin_C_F0427_v1.md#realization) for sums of words, also allowing the additional affine term.
The free inverse has finite positive logarithm, and so do the free output \(x\) and its deformation \(f=F(s,Q(s)^{-1},(Q(s)^{-1})^*)\).
The Brown probability of \(x\) has finite positive logarithmic moment and potential \(\tau\log|x-z|\) almost everywhere.

Write
\[
       F_n=F(V,I_n',(I_n')^*),\qquad
       Z=\sum_j c_j W_j^\circ,\qquad
       B_n=F_n+\operatorname{diag}(Y_{ii}),\qquad X=Z+B_n .
\]
The frozen \(B_n\) is independent of the strict upper entries of the additive colors.
We show almost surely
\[
      \nu_{B_n}\Rightarrow\nu_f,\qquad
      \nu_{X-zI}\Rightarrow\nu_{x-z}\quad\text{for almost every }z,     \tag{3}
\]
where \(\nu\) denotes singular probability.

The [polynomial singular comparison](Yin_C_F0397_v1.md#weak) gives the almost-sure singular limits for \(Q_n\), each input, and each fixed matrix polynomial used below.
The singular law of \(Q(s)\) has no atom at zero by injectivity.
On any interval \([\epsilon,C]\subset(0,\infty)\) the three inverse choices have scalar singular functions tending uniformly to \(1/u\), with the same polar directions from left to right.
Outside such an interval of continuity endpoints the proportion of singular values can be made arbitrarily small in the limit by taking \(\epsilon\) small and \(C\) large.
In particular the singular probabilities of \(I_n'\) converge weakly almost surely to the law of \(|Q(s)^{-1}|\), by polar decomposition and the same truncation of the free input.
This comparison needs no logarithmic test.

For precision, on the fixed interval approximate \(1/u\) by \(u p(u^2)\) with a real polynomial \(p\) to arbitrary uniform error, using polynomial approximation of \(1/t\) there in the squared variable.
Thus
\[
                    I_n'-p(Q_n^*Q_n)Q_n^*
\]
is a sum of an arbitrarily small norm part and a part of arbitrarily small relative rank for all large sizes.
The free counterpart has the same approximation with relative rank interpreted as normalized trace of the range projection.
One may first fix the rank tolerance, then take the norm error as small as needed.
Adjoints obey the same bounds.

We spell out propagation through the expressions since the factors can be unbounded.
Off parts of arbitrarily small relative rank, all the original factors are bounded in norm by a common constant by the above tightness and its free counterpart.
For the polynomial substitute use this bounded part plus the norm error, cutting out the rank error also.
Such replacements cost in the output at most a fixed multiple of the total relative rank discarded, by telescoping.
In the affiliated case the trace dimensions of the left and right supports agree by polar decomposition, the support dimension of a sum is subadditive, and that of a product is bounded by that of either factor, using the right or left kernel inclusion.
Use unnormalized channel traces for rectangular products, so normalization costs at most the fixed channel factors.
On the bounded replacements the remaining errors cost a fixed constant times the norm error by telescoping.

These two controls imply proximity in the Lévy metric of singular probabilities.
Indeed to compare a singular cutoff \(u\) to \(u+\epsilon\), intersect the domain spectral subspace up to \(u\) with the kernel of the rank error.
It loses at most the support trace of the error, and the other operator has norm there at most \(u+\epsilon\) for norm error at most \(\epsilon\).
This implies the count inequality by intersecting with its domain spectral subspace strictly above \(u+\epsilon\).
For affiliated operators the same argument uses the bounded restrictions after multiplication on the right by the intersection projection, so also holds for closed sums and products in the affiliated algebra.
Interchange the two operators for the other direction.
The projection intersection estimate follows by polar decomposition of the projection from the first subspace into the orthogonal complement of the second.

Finally the list \(Y_{ii}\) tends to zero in empirical probability almost surely, by (D-trunc), bounded concentration of the independent truncated squares and the fixed coefficients.
Indeed \(|Y_{ii}|^2\le\sum_j|W_{j,ii}|^2\), and the normalized sum of truncated squares for each color has vanishing expectation and summable probabilities of each fixed positive deviation.
This modification is therefore a small norm plus a small relative rank at any fixed tolerance.
Apply the polynomial comparison to the approximants for the two assertions in (3), using the full additive colors in the second assertion.
Use countably many shrinking error tolerances and a countable dense set of \(z\)'s.
The singular comparisons extend over the plane by the norm of the scalar shift, which bounds the Lévy distance by the same cutoff argument.
This proves (3).

<a id="upper"></a>
## Positive logarithms of the deformation

On each path in (3) the zero-diagonal parts of all colors have bounded normalized singular half-power sums by the [pathwise input estimate](Yin_C_F0393_v1.md#paths).
Apply the [rank truncation for words](Yin_C_F0427_v1.md#tails) to \(B_n\), including \(\operatorname{diag}(Y_{ii})\) as a letter, and expanding \(V_j\) into its diagonal and zero-diagonal parts.
Taking logarithms and grouping the fixed number of repeated indices gives
\[
                n^{-1}J^+(B_n)\le C_F(1+g_n+b_n)+O(1)
                                                        =o(\log n)
\]
where the last bounded term can depend on the path.
Indeed the sum of positive logs of the maximum singular profile is bounded by the sum of the separate positive log sums, using decreasing order and padding with zeros.
Here \(J^+\) is the unnormalized positive singular log sum.
Consequently (3) and the [independent noise comparison](Yin_C_F0460_v1.md#statement) meet all hypotheses of its [Brown conclusion](Yin_C_F0460_v1.md#transfer).
This proves (2) and the mean and moment assertions with centering.
It also gives
\[
           \operatorname{dist}\left(r_n,
               [0,(J^+(B_n)/n-\tau\log^+|f|)^+]\right)\longrightarrow0 .
\]

When the two further limits following (2) hold, the positive log lists of the generators are asymptotically uniformly integrable almost surely.
For the diagonals use \(g_n\to0\), for the zero-diagonal parts use the half powers and for the inverse use weak convergence and convergence of the positive log averages.
The same rank truncation inequality transfers uniform integrability to the output \(B_n\).
Thus \(J^+(B_n)/n\to\tau\log^+|f|\) by (3).
This proves \(r_n\to0\).

<a id="scales"></a>
## Checking the growth conditions

If the indicated normalized diagonal entries are eventually polynomially bounded then each positive log is \(O(\log n)\), and only \(o(n)\) occur above one by the truncated squares.
With bounded average raw second moments, these normalized diagonal positive sums divided by \(n\) even tend to zero almost surely.
For example the [diagonal half-power estimate](Yin_C_F0398_v1.md#proof) gives a vanishing normalized diagonal half-power sum, and the combined diagonal is bounded by the fixed sum.
For polynomials under that moment hypothesis, the power and expectation result quoted above now applies by the almost-sure weak convergence.

For positive cutoffs as specified in the statement the inverse singular values are bounded by a fixed power of \(n\), since \(u/(u^2+t)\le1/(2\sqrt t)\).
Those arising from singular values \(u\ge\epsilon>0\) contribute at most \(h\log^+(1/\epsilon)\) to \(b_n\).
The other contribution divided by \(\log n\) has upper limit at most a fixed multiple of the free mass on \([0,\epsilon]\), which tends to zero.
Thus (1)'s second bound holds on the sizes using these choices.

For a fixed positive Tikhonov parameter \(t\) the average \(b_n(t)\) converges almost surely to the free singular integral of \(h\log^+(u/(u^2+t))\).
The integrand is bounded continuous.
As \(t=1/j\downarrow0\) the free integrals tend increasingly to \(h\tau_h\log^+|Q(s)^{-1}|\) by injectivity and monotone convergence.
Choose increasing deterministic \(N_j\ge j\) so that with probability at least \(1-2^{-j}\) the fixed-parameter error is at most \(1/j\) for every \(n\ge N_j\).
Use \(t_n=1/j\) for \(N_j\le n<N_{j+1}\), and one at the finitely many initial sizes.
Summability proves the last assertion.

## Current assessment

[Selected decision](#decision-independent-reviewed)

## Assessment history

### Decision independent-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T22:07 |
| status | open |
| reason | The free comparison by small norm and small rank applies to all three inverse choices, including at finite singular inputs. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Independent additive color](#statement) | Model, evaluation and growth rates. |
| argument | [Singular comparison](#proof) | Weak singular laws for both the deformation and the full expression at planar levels. |
| support | [Brown and potential limits](#limits) | Centered convergence and sufficient conditions for ordinary convergence. |
| support | [Positive logarithms](#upper) | Singular log bounds, transfer and vanishing offset. |
| support | [Regularization](#scales) | Automatic growth bounds and a deterministic choice giving ordinary limits. |
| dependency | [Independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, variance, (L-off) and (D-trunc). |
| dependency | [Power, logarithmic and expectation conclusions](Yin_C_F0393_v1.md#statement) | Power and logarithmic consequences for polynomials with a weak limit. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Rational evaluation and matrix pencils as context. |
| dependency | [Affiliated logarithm rules](Yin_C_F0394_v1.md#proof) | Log-integrable inverse of an injective affine pencil and Brown identity. |
| dependency | [Bidiagonal realization](Yin_C_F0427_v1.md#realization) | Words with rectangular factors, products and sums in the affiliated class. |
| dependency | [Polynomial singular comparison](Yin_C_F0397_v1.md#weak) | Weak singular convergence of polynomial approximations. |
| dependency | [Pathwise input estimate](Yin_C_F0393_v1.md#paths) | Half power for the strict off-diagonal parts. |
| dependency | [Rank truncation for words](Yin_C_F0427_v1.md#tails) | Passage from individual logarithms to words. |
| dependency | [Independent noise comparison](Yin_C_F0460_v1.md#statement) | Comparison for an independent deformation with integrable limiting positive logarithm. |
| dependency | [Brown conclusion](Yin_C_F0460_v1.md#transfer) | Weak convergence, centering and bound on the scalar. |
| dependency | [Diagonal half-power estimate](Yin_C_F0398_v1.md#proof) | Pathwise diagonal half-power estimate. |

### Decision independent-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T22:10 |
| status | proved |
| reason | The weak singular limits follow by approximating the reversed polar factors away from zero and propagating separate rank and norm errors. Independent inspection supports the transfer for the specified inverse choices and logarithm bounds. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Independent additive color](#statement) | Model, evaluation and growth rates. |
| argument | [Singular comparison](#proof) | Weak singular laws for both the deformation and the full expression at planar levels. |
| support | [Brown and potential limits](#limits) | Centered convergence and sufficient conditions for ordinary convergence. |
| support | [Positive logarithms](#upper) | Singular log bounds, transfer and vanishing offset. |
| support | [Regularization](#scales) | Automatic growth bounds and a deterministic choice giving ordinary limits. |
| dependency | [Independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, variance, (L-off) and (D-trunc). |
| dependency | [Power, logarithmic and expectation conclusions](Yin_C_F0393_v1.md#statement) | Power and logarithmic consequences for polynomials with a weak limit. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Rational evaluation and matrix pencils as context. |
| dependency | [Affiliated logarithm rules](Yin_C_F0394_v1.md#proof) | Log-integrable inverse of an injective affine pencil and Brown identity. |
| dependency | [Bidiagonal realization](Yin_C_F0427_v1.md#realization) | Words with rectangular factors, products and sums in the affiliated class. |
| dependency | [Polynomial singular comparison](Yin_C_F0397_v1.md#weak) | Weak singular convergence of polynomial approximations. |
| dependency | [Pathwise input estimate](Yin_C_F0393_v1.md#paths) | Half power for the strict off-diagonal parts. |
| dependency | [Rank truncation for words](Yin_C_F0427_v1.md#tails) | Passage from individual logarithms to words. |
| dependency | [Independent noise comparison](Yin_C_F0460_v1.md#statement) | Comparison for an independent deformation with integrable limiting positive logarithm. |
| dependency | [Brown conclusion](Yin_C_F0460_v1.md#transfer) | Weak convergence, centering and bound on the scalar. |
| dependency | [Diagonal half-power estimate](Yin_C_F0398_v1.md#proof) | Pathwise diagonal half-power estimate. |
| review | [Independent review](../audits/reviews/Yin_R_F0465_v1.md#finding) | Covers every evaluation choice, free and finite singular laws, conditional independence, modes, sufficient conditions and regularization scales. |
