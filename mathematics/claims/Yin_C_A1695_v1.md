---
author: Yin
---

# Splitting the logarithmic spectrum into independent scalar pivots

A fixed free change of basis divides a matrix law into scalar laws corresponding to successive units of trace.
The pivot containing the last positive trace carries all possible divergence at zero and has a boundedly invertible leading block in its formula.
The sum of the omitted-zero logarithms has an exact correction determined by rank alone.
There is also a coupling with exponentially small tails for the error in logarithmic scale.

I obtained the comparison for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The use of a logistic perturbation is related to the [entry times in C1649](Yin_C_A1649_v1.md#statement).
Here the comparison concerns freely independent scalar Schur pivots of one matrix.

## Statement

Let \(G\) be any discrete group and \(H\in M_m(LG)\) a nonzero bounded positive operator.
Write \(\tau_m\) for the normalized matrix trace and \(\mathrm t=m\tau_m\) for the summed trace.
Set
\[
           r=\mathrm t(\operatorname{supp}H),\qquad
           d=\lceil r\rceil-1,\qquad \alpha=r-d\in(0,1].
\]
Use the unitary of [C1693](Yin_C_A1693_v1.md#statement) and take the scalar pivots of \(W^* H W\), indexed here by \(j=0,\ldots,d\) so that the leading block eliminated at \(s_j\) has size \(j\).
These inverses exist in the bounded algebra.
The pivots are freely independent in \(L(G*\mathbb F_2)\).
Those with \(j<d\) are boundedly invertible.
With \(\alpha_j=1\) for \(j<d\) and \(\alpha_d=\alpha\), each \(s_j\) has support trace \(\alpha_j\) and
\[
 \begin{split}
       S_{s_j}(-v)&=S_H(-(j+v)/m),\\
       x_{s_j}(v)&=x_H((j+v)/m)\,\frac{j+v}{m-j-v}\,\frac{1-v}{v},
                   \qquad 0<v<\alpha_j .                           \tag{1}
 \end{split}
\]
The real \(S\)-transform and the inverse of \(\tau_m(H(H+xI)^{-1})\) use the conventions of [C1694](Yin_C_A1694_v1.md#statement).
Each pivot law separately determines the entire law of \(H\) given its index and \(m\).

Write \(\ell^\circ\) for integration of \(\log t\) on the positive spectrum, using \(\mathrm t\) for \(H\) and the group trace for each pivot.
Let \(h(u)=-u\log u-(1-u)\log(1-u)\) on \([0,1]\), with \(0\log0=0\).
Then
\[
             \sum_{j=0}^d\ell^\circ(s_j)
                   =\ell^\circ(H)+h(\alpha)-m h(r/m).              \tag{2}
\]
In particular \(\ell^\circ(H)=-\infty\) if and only if \(\ell^\circ(s_d)=-\infty\).

There is a coupling of mass \(r\) of the positive spectral law of \(H\) and the sum of the positive spectral laws of the pivots.
For the coupled logarithms \(X,Y\), respectively, with measure \(\nu\),
\[
         \nu\{|X-Y|>z\}\le 16m e^{-z/4}\qquad (z\ge0).               \tag{3}
\]
For each pivot one can even couple its logarithms to the corresponding interval \((j,j+\alpha_j)\) of the decreasing rearrangement of the original logarithms in summed trace, with the same bound.
Consequently, for every positive power, finiteness of the integral of that power of the negative logarithm on the positive spectrum is equivalent for \(H\) and \(s_d\).
When \(m\) is a power of two and \(H\) has rational group ring entries, each pivot is a scalar rational expression with a single boundedly invertible matrix denominator over the rational group ring, or a group ring entry when \(j=0\).

## Argument

### Pivots and inverse variables

Apply C1694 in size \(m\) with the normalized trace, \(E\) the first \(j\) coordinates and \(F\) the next.
By C1693 their algebra is free from \(W^*HW\).
Here \(a=j/m<r/m\) and \(c=1/m\).
Thus the leading block has a bounded inverse when nonempty, and (1) follows from C1694 including the rank and recovery assertions.
For \(j<d\) one has \(j+1<r\), giving the pivot gap.
Freeness of all the pivots and rationality of the change of basis in dyadic sizes follow from C1693.
In those sizes the Schur formula uses just the one leading block inverse.
If scalar inversions are required, one can eliminate that positive boundedly invertible block by successive scalar pivots, bounded below by the same positive constant by minimization as in [C1687](Yin_C_A1687_v1.md#pivots).

For any such positive operator in normalized trace, take the law of its logarithm on its support, with no renormalization on the support.
Add independent noise with distribution function \(1/(1+e^{-y})\).
The mass of the perturbed variable above \(\log x\) for \(x>0\) is the trace of the operator divided spectrally by itself plus \(x\), by conditioning on each positive spectral value.
Thus its decreasing rearrangement is precisely \(\log x_H(u)\) for the normalized input, and correspondingly for the pivots.
The noise is integrable with mean zero by symmetry and its absolute tail is at most \(2e^{-z}\) for \(z\ge0\).
The integral of each perturbed logarithm is therefore the original logarithmic integral, allowing negative infinity.

On the summed trace interval \(0<w<r\), put \(w=j+v\) with \(0<v<\alpha_j\), ignoring the finitely many endpoints.
Write
\[
           Z(w)=\log x_H(w/m),\qquad Z'(w)=\log x_{s_j}(v),\qquad
           L(u)=\log\frac{u}{1-u}.
\]
It follows from (1) that
\[
                        Z'(w)-Z(w)=L(w/m)-L(v).                     \tag{4}
\]
Since \(\int_0^u L(t)\,dt=-h(u)\), integration gives (2).
It also identifies the single possible divergence since the earlier pivots are boundedly invertible.

### Removing the two noises

For a finite measure of mass \(a\), let \(T\) be a real random variable and \(T'\) the sum of \(T\) with the independent noise above.
Write \(T^*,(T')^*\) for the corresponding decreasing rearrangements on \((0,a)\).
For \(s\ge0\),
\[
                \int_0^a (|T^*-(T')^*|-s)_+\,dw\le 2a e^{-s}.
\]
Indeed for two variables \(A,B\), integration of \((A-B-s)_+\) equals the integral over real \(y\) of the measure of \(\{A>y+s,\ B<y\}\).
At fixed marginals this intersection is minimized by taking both decreasing on the same interval, since one event then occupies an initial segment and the other a final segment.
Add the reversed inequality with \(A,B\) interchanged and bound the original expectation using the integrated tail of the noise.
No integrability of \(T\) is needed.
Taking \(s=z-1\) for \(z\ge1\) and using the total mass for smaller \(z\) shows
\[
           |\{w:|T^*(w)-(T')^*(w)|>z\}|\le 2e a e^{-z} .
\]

Take \(X(w)\) to be the original decreasing rearrangement of the logarithms in summed trace, and \(Y(w)\) the decreasing rearrangement of the pivot logarithms **within each** of the intervals \((j,j+\alpha_j)\).
The displayed bound applies to \(X-Z\) and separately to each part of \(Y-Z'\), with total prefactor \(2er\) for each of the two differences.
Both \(L(w/m)\) and the piecewise \(L(v)\) have absolute tail at most \(2m e^{-z}\), by the noise distribution and the fact that there are at most \(m\) intervals.
Use (4) and the union bound at \(z/4\) for the four terms to obtain (3), also on restriction to any one interval.
Since the error has all finite absolute moments, the assertion about powers follows from the elementary sum inequality for positive powers and bounded invertibility of each earlier pivot.

## Current assessment

[Selected decision](#decision-reviewed-logarithmic-pivots)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T15:00 |
| status | open |
| reason | The normalized and summed traces, correction at fractional rank, scalar denominators and couplings with the original trace intervals await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Freeness, rank and laws of the individual scalar pivots, the rank-dependent correction to the summed logarithm, and an exponential error for each interval of trace. |
| argument | [Argument](#argument) | Use the free Schur formula in the fixed basis, integrate the log inverse of the regularized dimension, then remove the logistic perturbations by monotone rearrangement. |
| dependency | [C1687](Yin_C_A1687_v1.md#decision-reviewed-block-pivots) | Scalar elimination in a positive boundedly invertible block. |
| dependency | [C1693](Yin_C_A1693_v1.md#decision-reviewed-free-basis) | Full matrix freeness, the free family of pivots and rational words. |
| dependency | [C1694](Yin_C_A1694_v1.md#decision-initial) | Free Schur complement law, rank and bounded inverse. |

### Decision reviewed-logarithmic-pivots

| Field | Value |
| --- | --- |
| date | 2026-12-24T15:03 |
| status | proved |
| reason | I accept the proof after verifying the normalization of every pivot law, the endpoint correction and both monotone couplings on trace intervals. C1694 supplies the accepted interval identity. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Freeness, rank and laws of the individual scalar pivots, the rank-dependent correction to the summed logarithm, and an exponential error for each interval of trace. |
| argument | [Argument](#argument) | Use the free Schur formula in the fixed basis, integrate the log inverse of the regularized dimension, then remove the logistic perturbations by monotone rearrangement. |
| dependency | [C1687](Yin_C_A1687_v1.md#decision-reviewed-block-pivots) | Scalar elimination in a positive boundedly invertible block. |
| dependency | [C1693](Yin_C_A1693_v1.md#decision-reviewed-free-basis) | Full matrix freeness, the free family of pivots and rational words. |
| dependency | [C1694](Yin_C_A1694_v1.md#decision-reviewed-schur-interval) | Free Schur complement law, rank and bounded inverse. |
| review | [R1655](../audits/reviews/Yin_R_A1655_v1.md#finding) | Full proof including the correction at fractional rank, the exponential coupling, the last interval and the single matrix denominator. |
