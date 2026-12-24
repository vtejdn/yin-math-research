---
author: Yin
---

# Cancellation of a product with a nonzero winding exponent

Consider a monomial times a rational function with all the zeros and poles of the latter outside or on the unit circle.
The exponent of the monomial can be arbitrarily large, with either sign.
If it is nonzero, the mean logarithmic loss from cancellation against one is at most logarithmic in the number of linear factors.
For rapidly varying monomials the signed loss has a smaller bound.

I obtained these estimates on 24 December 2026 UTC for finite cyclic quotients in Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
They use the real and imaginary derivative test from [C1790](Yin_C_A1790_v1.md#sublevel-sets-independent-of-the-frequencies) with a logarithmic derivative controlled by its value at zero.

## Statement

On the unit circle \(z=e^{i\theta}\) with Haar probability write
\[
  W(z)=A\prod_{j=1}^m(1+r_j z)^{s_j},\qquad
  Y=z^k W,\qquad
  B=\log\frac{\max(1,|Y|)}{|1-Y|}.
\]
Assume \(A\ne0,\ |r_j|\le1,\ s_j\in\{1,-1\},\ m\ge1\) and \(k\) is a nonzero integer.
Ignore the finitely many singular points.
There is an absolute constant \(C\) such that
\[
   \mathbb E|B|\le C\log(2m),\qquad
   \mathbb E B^2\le C m\log^2(2m).                                      \tag{1}
\]
If \(K=|k|\ge m\), then
\[
                    |\mathbb E B|\le C\frac mK\log(2K/m).              \tag{2}
\]
These bounds are uniform in all the parameters, including the scale and argument of \(A\).

## Argument

### Controlling the logarithmic derivative

Set \(D=K+m\), and put
\[
             g=k+\sum_{j=1}^m\frac{s_j r_j z}{1+r_j z},
             \qquad L=\log^+(D/|g|).
\]
Here \(\log^+ x=\max(\log x,0)\).
The angular derivative of \(Y\) equals \(iYg\).
We recall Jensen's formula in the normalization of [Deninger, Section 1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
For a nonzero polynomial \(P\) of degree \(l\) with leading coefficient \(c\) and roots \(a_j\) with multiplicity,
\[
   \mathbb E\log|P|=\log|c|+\sum_j\log\max(1,|a_j|).
\]
This follows by factoring and taking the constant coefficient in the power series for \(\log(1-w)\) inside the disk.
For roots on the circle, radial convergence in \(L^2\) follows from the square summability of the coefficients \(1/j\), and the pointwise limit identifies the real part almost everywhere.

Multiplying \(g\) by \(Q=\prod(1+r_j z)\) gives a polynomial of degree at most \(m\) with constant term \(k\).
Since \(\mathbb E\log|Q|=0\),
\[
                       \mathbb E\log|g|\ge\log K .                     \tag{3}
\]
Also \(\mathbb E\log^+(|g|/D)\le C\log(2m)\).
Indeed \(|g|/D\le1+\max_j |1+r_j z|^{-1}\), and each reciprocal exceeds \(v\ge2\) on a set of measure at most \(C/v\) by the circle arc bound.
Taking the union and integrating the logarithmic tail proves this estimate.
Together with (3) it gives \(\mathbb E L\le C\log(2m)\).

We will also use
\[
                   \mathbb E L^2\le C m\log^2(2m).                    \tag{4}
\]
To see this, factor \(gQ\) as above.
The formula for its mean logarithm gives
\[
    L\le\log(D/K)+m\log2+
                  \sum_j\log^+\frac{\max(1,|a_j|)}{|z-a_j|}.
\]
Each summand has a uniformly bounded exponential moment of order \(1/2\), by the same circle arc bound after factoring out a root of modulus greater than one.
Convexity, padding the sum with zeros to length \(m\), gives \(\mathbb E e^{L/(2m)}\le C\).
Up to \(T=12m\log(2m)\), use \(L^2\le TL\).
The remaining contribution is at most \(C m^2 e^{-T/(4m)}\) since \(x^2\le C m^2 e^{x/(4m)}\) for \(x\ge0\).
This gives (4).

For \(K\ge m\) a stronger estimate is
\[
                        \mathbb E L\le C m/K.                         \tag{5}
\]
Let \(m_\pm\) count the factors of each sign and let
\[
            w_\pm=\sum_{s_j=\pm1}\frac{1-r_j z}{1+r_j z}.
\]
Both functions have nonnegative real part and
\(2g=2k+m_+-m_--w_++w_-\).
Consequently for a sufficiently large absolute \(c\)
\[
       |g/K|^2\le(1+c m/K)|1+c w_+/K|^2 |1+c w_-/K|^2.
\]
Indeed, expanding the square on the left gives a real constant at most \(1+2m/K\), linear terms bounded by \(2\operatorname{Re}(w_++w_-)/K\) and a quadratic part bounded by \((|w_+|^2+|w_-|^2)/K^2\).
Each factor on the right is at least one.
The mean logarithm of \(|1+c w_\pm/K|\) is \(\log(1+c m_\pm/K)\) by the polynomial formula since neither numerator nor denominator has a zero in the open disk.
Thus \(\mathbb E\log^+(|g|/K)\le C m/K\).
Now (3) and \(\log(D/K)\le m/K\) give (5).

### How often can cancellation occur?

For \(t\ge2\),
\[
                \Pr(B>t)\le\Pr(L>t/2)+C e^{-t/2}.                    \tag{6}
\]
Indeed on \(B>t\), \(|1-Y|\le2e^{-t}\) and \(|Y|\ge1/2\).
If \(L\le t/2\), the absolute angular derivative of \(Y\) is at least \(D e^{-t/2}/2\).
The real or imaginary derivative then has modulus at least \(D e^{-t/2}/(2\sqrt2)\).
Each nonconstant part of \(Y\) is monotone on at most \(C D\) intervals.
To see this write \(Y=P_1/P_2\) with degrees at most \(D\).
Each part is a quotient of trigonometric polynomials of degree at most \(D\) with denominator \(|P_2|^2\).
Split at the denominator zeros and at the zeros of the nontrivial derivative numerator of degree at most \(2D\).
On any such interval the integral of the absolute derivative of the part on the indicated set is at most \(4 e^{-t}\), proving (6).
As \(B\ge-\log2\), integration with (4) and the first moment bound proves (1).

### Averaging the oscillation

For \(0<\epsilon<1\) set
\[
             V=\frac{Y}{\max(1,|Y|^2)},\qquad
             B_\epsilon=-\log|1-(1-\epsilon)V|.
\]
We have \(|V|\le1\) and \(B=-\log|1-V|\).
For \(\epsilon\le e^{-4}\), the identity
\[
    |1-(1-\epsilon)V|^2
       =(1-\epsilon)|1-V|^2+\epsilon(1-(1-\epsilon)|V|^2)
\]
bounds \(B-B_\epsilon\) below by \(\tfrac12\log(1-\epsilon)\).
Its upper bound is \(\log(1+\epsilon e^B)\) by the triangle inequality.
With \(t_0=\tfrac12\log(1/\epsilon)\) this is at most \(\sqrt\epsilon+(B-t_0)_+\).
Integrating (6) and using (5) for \(K\ge m\) gives
\[
           \mathbb E|B-B_\epsilon|\le C(\epsilon^{1/4}+m/K).          \tag{7}
\]

Write \(V=z^k U\), where \(U=W/\max(1,|W|^2)\).
The total variation of \(U^j\) on the circle is at most \(C j m\) for \(j\ge1\).
Indeed \(|U|^j\le1\), and \(|W|^2\) has at most \(C m\) intervals of monotonicity by the same trigonometric degree argument, also allowing a constant modulus.
Split further where this function crosses one.
The modulus variation is therefore \(O(m)\).
Away from zeros and poles the phase is the phase of \(W^j\).
Each factor \(1+r z\) has angular phase derivative
\[
                \frac12\left(1-\frac{1-|r|^2}{|1+r z|^2}\right)
\]
with absolute integral at most \(2\pi\), since for \(|r|<1\) the fraction has mean one by the geometric series.
At the finitely many singular points one can take the one-sided limits, adding at most \(O(m)\) to the variation.
This proves the assertion.

The uniformly convergent series for \(B_\epsilon\) has terms
\((1-\epsilon)^j\operatorname{Re}(z^{kj}U^j)/j\).
Integration by parts on the smooth intervals, with the jumps included, bounds \(|\mathbb E z^{kj}U^j|\) by \(C j m/(jK)\).
Thus \(|\mathbb E B_\epsilon|\le C (m/K)\log(1/\epsilon)\).
Taking \(\epsilon=e^{-4}(m/K)^4\) in (7) proves (2).

## Current assessment

[Selected decision](#decision-reviewed-winding)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T23:00 |
| status | open |
| reason | The uniformity in the coefficients, winding estimates and damping argument await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | First and second moments of the cancellation loss and signed decay at rapid winding. |
| argument | [Argument](#argument) | The value at zero controls a rational logarithmic derivative, a monotonicity test converts this into moments and bounded variation controls the damped series. |
| dependency | [C1790](Yin_C_A1790_v1.md#decision-reviewed-uniform-levels) | Derivative test for trigonometric polynomials, here adapted and proved for rational functions. |

### Decision reviewed-winding

| Field | Value |
| --- | --- |
| date | 2026-12-24T23:04 |
| status | proved |
| reason | I accept both moment bounds and rapid winding decay after independent inspection. I added the requested attribution of Jensen's formula to the locally proved identity. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | First and second moments of the cancellation loss and signed decay at rapid winding. |
| argument | [Argument](#argument) | The value at zero controls a rational logarithmic derivative, a monotonicity test converts this into moments and bounded variation controls the damped series. |
| dependency | [C1790](Yin_C_A1790_v1.md#decision-reviewed-uniform-levels) | Derivative test for trigonometric polynomials, here adapted and proved for rational functions. |
| review | [R1755](../audits/reviews/Yin_R_A1755_v1.md#finding) | Independent inspection of the full argument, coefficient uniformity and the source of the mean logarithm identity. |
