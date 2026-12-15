---
author: Yin
---

# Early coefficients for a converse and small minors at a prescribed level

<a id="early"></a>
## A cancellation that would suffice for the affine converse

The lead agent and a strategy agent considered the remaining [affine converse](../claims/Yin_C_F0403_v2.md#converse) in [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).
Write \(X=\sum c_j W_j\), \(\sum|c_j|^2=1\), \(D_i=X_{ii}\), \(X^\circ=X-\operatorname{diag}(D_i)\).
Assume the combined diagonal truncation condition (1) there, without assuming (L-off).
The [Fourier example](Yin_L_F0080_v3.md#shift) precludes a purely Frobenius estimate giving the full diagonal logarithm to the large eigenvalues.

The strategy agent proposes paying only for the coefficients actually visible to the ordinary sites.
Take \(T=\{i:|D_i|>1\}\), \(k=|T|=o_{\mathbb P}(n)\), \(O=T^c\) and \(B=X_{O,O}\).
Take the [bordered polynomials](../claims/Yin_C_F0403_v2.md#minors) \(p_{IJ}(z)\) for this particular \(T\), with zero lower right block and \(b\) the log of their maximum absolute coefficient divided by \(n\).
Laplace expansion according to which entries of \(B-zI\) are used gives
\[
    P(z)=\det(X-zI)=\sum_{r\le k}\ \sum_{|I|=|J|=r}
       \pm p_{IJ}(z)\det(B-zI)_{O\setminus I,O\setminus J}.
\]
In fact the positions in \(I\) and \(J\) are exactly the ordinary rows and columns paired to \(T\).
The number of terms is \(\exp(o_{\mathbb P}(n))\).
For \(0<\epsilon<\delta<1\) and \(|z|=\epsilon\), bound the complementary determinant by
\[
      \delta^{-r}\exp\{n F_\delta(B)+n\epsilon/\delta\},\qquad
          F_\delta(B)=(2n)^{-1}\log\det(BB^*+\delta^2 I).
\]
This follows by taking the product of the largest \(|O|-r\) singular values and shifting each by at most \(\epsilon\).
For fixed \(\delta\), \(F_\delta(B)=F_\delta(X^\circ)+o_{\mathbb P}(1)\) by padding, diagonal truncation, rank interlacing on bounded tests and the \(O_{\mathbb P}(n)\) squared Frobenius bound for the upper tails.
Taking the circular log average now gives
\[
       n^{-1}\sum_i\log\max(\epsilon,|\lambda_i(X)|)
           \le b+ F_\delta(X^\circ)+\epsilon/\delta+o_{\mathbb P}(1).
\]

It would suffice to have some \(h=o_{\mathbb P}(n)\) with
\[
                  |[z^{n-h}]P|\ \ge\ \exp\{nb-o_{\mathbb P}(n)\}.
\]
Indeed the left side is bounded by
\(\binom nh K^h\exp\sum_i\log^+(|\lambda_i|/K)\) for each fixed \(K>1\).
Subtract the large eigenvalue logs, take \(\epsilon=\delta^2\) and use the [strict volume deficit](../claims/Yin_C_F0397_v1.md#volume) as in the [clipped argument](../claims/Yin_C_F0403_v2.md#outliers).
This would exclude failure of (L-off) on any active color if the mean eigenvalue measures converge to the target.
In particular the estimate could work even if \(b\) is much smaller than the normalized sum of positive diagonal logarithms.
One may drop terms whose complementary determinants vanish identically, and regroup terms before estimating their sizes.

<a id="feedback"></a>
## Short paths in the ordinary square

For a single effective correction \(tuv^*\) with unit vectors \(u,v\) and a square \(B\) of order \(n\) with \(\|B\|\le n^2\), expand at infinity
\[
 \frac{\det(zI-B-tuv^*)}{\det(zI-B)}
                 =1-t\sum_{a\ge0}v^* B^a u\,z^{-1-a}.
\]
A response \(|v^*B^a u|\ge e^{-o(n)}\) at \(a=o(n/\log n)\) would already force a coefficient of the numerator within \(a+1\) of the top to be at least \(|t|e^{-o(n)}\) in modulus.
Indeed the coefficients of the reciprocal of the monic denominator after removing \(z^n\) are bounded through that order by \(\binom{n+a}{a+1} n^{2(a+1)}\).
In contrast an edge closing a long Jordan chain can require a late response.

For fixed distinct coordinates \(i,j\), a two-step response has terms \(Y_l=B_{il}B_{lj}\), \(l\ne i,j\), on disjoint pairs of undirected edges.
In the independent model, if \(\sum_l\mathbb P(|Y_l-Y'_l|>e^{-o(n)})\to\infty\) at a common threshold with independent copies, many terms admit changes of this size with high probability.
The [sign test](../claims/Yin_C_F0402_v1.md#signs) after selecting a real projection then supplies a lower bound in probability up to a constant factor in the threshold.
Handling arbitrary directions from the eliminated block, several simultaneous corrections and entry laws with no such short paths is open.

A separate proposed test concerns subcritical support.
If the undirected edges where either orientation is nonzero have independent indicators of probabilities bounded by \(c/n\) for some \(c<1\), consider the connected component \(C(i)\).
Path counting gives \(\mathbb E|C(i)|\le(1-c)^{-1}\).
For the expected squared Frobenius norm of the restriction of \(X^\circ\), charge each edge to a path from \(i\) to one endpoint avoiding this edge.
The expected squared weight is \(2/n\), independent of such paths, giving a bound \(2/(1-c)\).
Within each component the diagonal disk argument allows displacement at most \(2|C(i)|\,\|X^\circ_{C(i),C(i)}\|\).
Taking \(\log(1+\text{displacement})\) and using the two expectation bounds suggests a bounded expected cost per exceptional diagonal, independently of the diagonals.
This would give a special case of the converse.
It would leave open the case of a giant component.

<a id="local"></a>
## A fixed level without diagonal logarithmic bounds

The lead agent proposes a different use of small minors for [F0013](../tasks/Yin_T_F0013_v2.md#strengthened-conclusions) and [F0014](../tasks/Yin_T_F0014_v2.md#contract).
For a strictly expanding affine block and a small exceptional set \(T\), take minors containing **all** channels at the sites of \(T\) on both sides and up to one more than that many additional coordinates on each side.
Use the full ordinary square inside these minors.
Add each minor to its transposed partner with the sign in the [two-parity ratio](../claims/Yin_C_F0422_v2.md#statement).
Minimize the largest modulus over the possible exceptional sets, bounded changes of output channels with bounded inverses, and diagonal site gauges.
This test is continuous for a fixed list of sets, even across singular principal restrictions.

At invertible restrictions the unsigned size at low orders measures the [eliminated determinant and the large correction](../claims/Yin_C_F0418_v5.md#defect).
A one-sided estimate on the signed ratio would bound the full determinant for **every** such set.
For a reverse estimate one could use the [second singular value bound](../claims/Yin_C_F0417_v2.md#statement) and, in case of an exceptional first loss, the [relative alignment](../claims/Yin_C_F0421_v3.md#statement) to exhibit **one** choice giving a sufficiently small signed maximum.
The two inequalities should be formulated multiplicatively to survive approximation by inputs with densities.
To interpret exact zeros one must also understand the linear relation after eliminating a singular restriction.
The expected alternatives are a kernel vector on the eliminated sites on one side, or a maximal isotropic relation of the wrong parity.
This proposed test would describe probability limits and exact singularity with high probability.
Almost-sure assertions still require separate estimates on the failure probabilities.
