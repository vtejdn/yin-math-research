---
author: Yin
---
# Relative logarithms of products with arbitrary affiliated right factor

The difference between the logarithmic moduli of \(XY\) and \(Y\) has both of its integrated tails controlled by those of \(\log|X|\).
Its trace equals the logarithmic integral of \(X\) whenever either side of that integral is finite.
This equality still detects a divergent negative integral even when both logarithms being compared have divergent integrals.
The difference is taken as an operator before applying the trace.

I obtained the result for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The comparison is related to [the exponential metric increasing property](https://doi.org/10.1016/S0024-3795(03)00647-5) and to [the geometry of positive invertibles in a finite algebra](https://arxiv.org/abs/0908.3725).
These references provide context.
The proof below uses the differential of the logarithm on bounded invertibles and separate approximations of the two factors.
It controls the difference on the original input space, complementing the [comparison of rearrangements in C1192](Yin_C_A1192_v1.md#a-bound-for-changing-coordinates).

## Statement

Let \((M,\tau)\) be a von Neumann algebra with a faithful normal finite trace.
Use invertible elements \(X,Y\) of its algebra \(L^0(M)\) of affiliated operators.
There are no bounds assumed on either operator or its inverse.
Write
\[
        L(Z)=\log |Z|,\qquad
        D=L(XY)-L(Y),\qquad H=L(X).
\]
The difference is the selfadjoint element of the affiliated algebra.
For every \(c\ge0\),
\[
             \tau((\pm D-cI)_+)\le \tau((\pm H-cI)_+) .              \tag{1}
\]
If one of \(\tau(H_+),\tau(H_-)\) is finite then the trace of \(D\) is defined and
\[
                         \boxed{\quad \tau(D)=\tau(H).\quad}         \tag{2}
\]
This includes either sign of infinity.
For \(H\ge0\) one has \(D\ge0\), and for \(H\le0\) one has \(D\le0\).
For \(1\le r<\infty\), \(\tau(|D|^r)\le\tau(|H|^r)\).
In particular any integrable logarithmic change of the output metric produces an integrable difference, regardless of integrability of \(L(Y)\).

## Argument

### Bounded positive logarithm

The unitary polar factor on the left of \(X\) has no effect, so take \(X=e^H\).
First assume \(H\ge0\) is bounded and \(Y,Y^{-1}\in M\).
Set
\[
        W_t=e^{tH}Y,\qquad C_t=W_t^*W_t,\qquad 0\le t\le1 .
\]
Then \(\dot C_t=2W_t^* H W_t\).
The derivative of \(\frac12\log C_t\) equals \(\Phi_t(H)\), where
\[
 \Phi_t(B)=\int_0^\infty
        (C_t+uI)^{-1}W_t^* B W_t(C_t+uI)^{-1}\,du .
\]
Indeed integrate the scalar resolvent difference
\((1+u)^{-1}I-(C_t+uI)^{-1}\) and differentiate.
There is a common positive lower bound on \(C_t\), and at infinity the derivative is \(O(u^{-2})\) in norm, so differentiation is valid.

Each \(\Phi_t\) is positive and unital since \(\int_0^\infty C_t(C_t+uI)^{-2}\,du=I\).
It preserves the trace by cyclicity and \(W_t C_t^{-1} W_t^*=I\).
The same holds for \(\Phi=\int_0^1\Phi_t\,dt\), and \(D=\Phi(H)\).
It follows that \(0\le D\le\|H\| I\), \(\tau(D)=\tau(H)\) and \(\tau((D-cI)_+)\le\tau((H-cI)_+)\).
For the inequality use \(D-cI\le\Phi((H-cI)_+)\) and take the trace on the positive spectral space of the left side.

### Removing the bounds

We recall some details of convergence in measure to make clear where an infinite integral is allowed.
Use [C1504](Yin_C_A1504_v1.md#truncating-the-positive-logarithm) for continuity of products and the spectral comparison for a norm error and a rank error.
The same intersection argument for selfadjoint quadratic forms gives weak convergence of the real spectral laws under convergence in measure.
In detail, split a selfadjoint error by its spectral projections at a norm tolerance into a norm-small part and a part of small rank.
Intersect the lower spectral space for one operator with the kernel of the rank error and compare with the higher spectral space for the other.
For unbounded operators one can intersect further with bounded spectral cuts of each term and let their discarded traces tend to zero.
Thus the positive cone is closed in measure.
Also order implies domination of upper tail masses, by the same dimension comparison.

If \(C_n\to C\) in measure are positive affiliated units then \(\log C_n\to\log C\) in measure.
Indeed \((I+C_n)^{-1}\to(I+C)^{-1}\) in measure by the resolvent identity.
Uniform polynomial approximation on \([0,1]\) gives convergence for every bounded continuous function of this resolvent.
Apply this to logarithms clipped above and below.
The discarded ranks are uniformly small for large \(n\) at sufficiently distant continuity cutoffs by weak convergence and the absence of a kernel in \(C\).
This proves the assertion and applies to \(Z^*Z\) when taking \(L(Z)\).

For bounded nonnegative \(H\), replace \(|Y|\) by its clipping to \([1/n,n]\), keeping the polar unitary.
The differences converge in measure to \(D\) and lie between zero and \(\|H\| I\).
Thus the traces, including traces of positive parts at any cutoff, converge by bounded continuity and the same conclusions hold for arbitrary \(Y\).

Now take any \(H\ge0\), using \(H_n=\min(H,nI)\).
The differences \(D_n=L(e^{H_n}Y)-L(Y)\) converge in measure to \(D\).
They are nonnegative and increasing.
Indeed the increment is the relative difference for left multiplier \(e^{H_{n+1}-H_n}\) and right factor \(e^{H_n}Y\), already covered.
Thus \(0\le D_n\le D\).
Their spectral upper tails increase to those of \(D\) at continuity points.
Integration from \(c\) to infinity gives convergence of \(\tau((D_n-cI)_+)\) to \(\tau((D-cI)_+)\), also for infinite values.
The estimates and trace identity therefore pass to the limit.
For \(H\le0\) use the positive result on \(e^{-H}\) with right factor \(e^H Y\), which changes the sign of the difference.

### Both signs

For general \(H\), let \(Z=e^{-H_-}Y\) and use
\[
        D=F-G,\qquad
        F=L(e^{H_+}Z)-L(Z),\quad G=L(Y)-L(Z).
\]
Here the two named terms are positive but need not be the spectral parts of \(D\).
The positive term comes from \(e^{H_+}\), the subtracted term from \(e^{H_-}\), both with right factor \(Z\).
Thus (1) follows from order comparison with the respective terms.
The traces of these terms are \(\tau(H_+)\) and \(\tau(H_-)\).
If either is finite, subtraction gives (2).
For instance when only the subtracted term is integrable the negative spectral part of \(D\) has finite trace by (1), and the positive spectral part must have infinite trace since otherwise the positive term of the decomposition would be integrable too.

Finally add the two estimates at \(c=0\) for \(r=1\).
For \(r>1\) integrate their sum against \(r(r-1)c^{r-2}\,dc\) using the scalar positive part formula for powers.

## Current assessment

[Selected decision](#decision-reviewed-relative-logarithm)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T14:05 |
| status | open |
| reason | The unbounded passage, the signed trace identity and the power comparisons await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Integrated positive and negative tails and the one-sided trace identity for the operator difference of logarithms with arbitrary affiliated right factor. |
| argument | [Argument](#argument) | Integrate a positive unital trace preserving derivative, remove the bounds using measure convergence and monotone increments, and split the left logarithm into its two signs. |
| dependency | [C1504](Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Products and spectral comparison in measure in a finite algebra. |

### Decision reviewed-relative-logarithm

| Field | Value |
| --- | --- |
| date | 2026-12-24T14:09 |
| status | proved |
| reason | I accept the proof after independent inspection of the positive trace preserving derivative, both unbounded limits, the two signed tails and the extended trace identity. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Integrated positive and negative tails and the one-sided trace identity for the operator difference of logarithms with arbitrary affiliated right factor. |
| argument | [Argument](#argument) | Integrate a positive unital trace preserving derivative, remove the bounds using measure convergence and monotone increments, and split the left logarithm into its two signs. |
| dependency | [C1504](Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Products and spectral comparison in measure in a finite algebra. |
| review | [R1641](../audits/reviews/Yin_R_A1641_v1.md#finding) | All relative logarithm statements, including the divergent case and the scope of comparison with bounded positive cone geometry. |
