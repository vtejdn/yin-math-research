---
author: Yin
---
# A finite-section lower bound for substituting an independent operator at a singular point

Let a square polynomial matrix have full generic rank but possibly singular constant coefficient.
A linear lower bound along any subsequence of its lower triangular Toeplitz sections controls the logarithmic determinant at a nonnormal tensor variable.
The limiting kernel dimension of the sections gives exactly the mass of the logarithmic singularity at zero.
It can be fractional and need never be attained.

I obtained the transfer on 24 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It combines the [companion identity](Yin_C_A1513_v1.md#companion-formula) with a scaling of the sections.
Compare [C534 (5)](Yin_C_A0534_v1.md#bounds-and-the-limit-at-zero) for pencils and [C565 (1)](Yin_C_A0565_v1.md#the-limit-and-exponential-thresholds) for the limit after a fixed singular mass is removed.

## Statement

Let \(B(z)=\sum_{j=0}^d B_jz^j\), \(d\ge1\), have bounded coefficients in a von Neumann algebra with a faithful normal finite trace of mass \(h>0\).
This may be a matrix corner with inherited trace.
Use summed traces on further matrices, the full logarithm \(\ell\), and \(\mathcal P\) omitting zero singular values.
Assume that the maximum scalar rank of \(B(z)\) is \(h\).
Set
\[
  W_n=(B_{i-j})_{0\le i,j<n},\qquad
  a_n=nh-\operatorname{rk}W_n,\qquad
  L_*=\limsup_{n\to\infty}\mathcal P(W_n)/n,
\]
with missing coefficients zero.
Suppose \(L_*>-\infty\).
Then \(a_n\) increases to \(a\in[0,dh]\) and
\[
  f(s)=\int_{\mathbb T}\ell(B(su))\,du,\qquad
  L_0=\lim_{s\downarrow0}\big(f(s)-a\log s\big)
           =\inf_{0<s\le1}\big(f(s)-a\log s\big)\ \ge L_* ,          \tag{1}
\]
where \(du\) is Haar probability.
In particular \(L_0\) is finite.

Let \(T\) in an independent tensor factor with faithful normal tracial state have
\(\tau\log^+|T|<\infty\), \(\ell(T)>-\infty\) and \(c_0(T)<\infty\) as in [C1513 (1)](Yin_C_A1513_v1.md#statement).
Then
\[
        \ell(B(T))\ \ge\ L_0+a\ell(T)-(dh-a)c_0(T).                  \tag{2}
\]
These estimates use no bound on rank denominators.

## Argument

### Removing delays at zero

Define \(B^{[0]}=B\).
For \(j\ge0\), let \(p_j\) be the final support of \(B^{[j]}(0)\), and put
\[
    B^{[j+1]}(z)=\big(p_j+z^{-1}(1-p_j)\big)B^{[j]}(z),
       \qquad \delta_j=h-\operatorname{tr}p_j .
\]
This is a polynomial of degree at most \(d\) since the constant coefficient vanishes after projection by \(1-p_j\).
For the length \(n\) section of \(B^{[j]}\), the output up to degree \(n-1\) consists, after a rearrangement of orthogonal summands, of the first \(n-1\) coefficients of \(B^{[j+1]}\) times the input, together with the \(p_j\) component of its last coefficient.
The last input can vary this component over the entire range module \(p_j\) while leaving the first \(n-1\) coefficients unchanged.
Indeed its contribution is \(B^{[j]}(0)\) on that component.
This is a rank computation over the affiliated algebra, so the support inverse suffices.
Subtracting the rank from \(nh\) and iterating yields
\[
                              a_n=\sum_{j=0}^{n-1}\delta_j .          \tag{3}
\]
Also \(a_n\le dh\).
The full polynomial multiplication on columns of degree less than \(n\) has rank \(nh\), by translation to a scalar point of full rank and lower triangularity there, as in [C1512](Yin_C_A1512_v1.md#translation-and-scalar-interpolation).
Dropping its last \(d\) outputs costs at most \(dh\).

For every fixed \(n\), on \(0<s\le1\) multiplicativity and the factorization by the \(p_j+z(1-p_j)\) give
\[
                         f(s)\le a_n\log s+C_n                       \tag{4}
\]
for a finite constant \(C_n\) bounding the logarithm of \(B^{[n]}\) above on the unit disk.
This estimate does not need uniformity in \(n\).

### Scaling the sections

Write \(W_n(s)\) for the corresponding section of \(B(sz)\) and \(D=\operatorname{diag}(1,s,\ldots,s^{n-1})\) with the block identities understood.
Then
\[
  W_n(s)=D W_n D^{-1},\qquad
  \mathcal P(W_n(s))\ge\mathcal P(W_n)+(n-1)a_n\log s
                                      \quad(0<s\le1).                \tag{5}
\]
To see this, for an invertible bounded multiplier \(V\) with bounded inverse and an operator \(W\) with final support \(p\),
\[
                         \mathcal P(VW)=\mathcal P(Vp)+\mathcal P(W).
\]
Here one uses the polar isometries to identify the supports and multiplies the two maps between their supports.
Equivalently, on the initial support of \(W\) the positive square of \(VW\) is the congruence by \(|W|\) of the compression of \(V^*V\) transported by the polar isometry.
For a right multiplier take adjoints.
When \(1-p\) has trace \(a_n\), singular comparison with \(V\) gives
\[
                \mathcal P(Vp)\ge \ell(V)-a_n\log\|V\| .
\]
Indeed \(V^*V\) compressed to \(p\) retains in its decreasing singular list at least the list of \(V^*V\) after deleting the largest \(a_n\) units.
This follows by intersecting each upper spectral subspace with \(p\), losing at most \(a_n\) units of dimension, and comparing quadratic forms.
Apply this to \(D,D^{-1}\), whose full logarithms cancel and whose norms have product \(s^{1-n}\), proving (5).

For fixed \(s\) the singular laws of \(W_n(s)\) with trace divided by \(n\) tend weakly to the Haar average of the singular laws of \(B(su)\).
Indeed replacing the truncated shift by the cyclic shift changes rank by at most \(dh\), and the cyclic shift gives the average over the \(n\)-th roots of unity by scalar Fourier transformation.
The bounded coefficients give norm continuity in \(u\) and a common norm bound.
Thus the cyclic averages converge on continuous spectral tests, and the rank comparison gives the same limit for the sections.
The zero mass of the sections in this normalization is \(a_n/n\to0\).
Clip the logarithm below at a fixed negative number, take the upper limit and then remove the clipping.
This gives
\[
                  f(s)\ge \limsup_n \mathcal P(W_n(s))/n
                       \ge L_*+a\log s\qquad(0<s\le1).              \tag{6}
\]
In particular some \(w\) on the unit circle satisfies \(\ell(B(w))>-\infty\).

### The mass and the reduced logarithm

Use [C1513 (3)](Yin_C_A1513_v1.md#companion-formula) with this \(w\) and its companion Brown measure \(\beta\) of mass \(dh\).
Scalar substitution and circular averaging give
\[
              f(s)=\ell(B(w))+
                   \int\log\max\{|1+w\lambda|,s|\lambda|\}\,d\beta .
                                                                       \tag{7}
\]
Indeed the circular mean of the logarithm of an affine polynomial is the logarithm of the larger of its two coefficient moduli.
The positive logarithm is integrable by the companion moment, and for each fixed \(s>0\) the maximum is bounded below by \(s/(1+s)\).
Thus \(f(s)\) is finite.
For the right derivative in \(\log s\) the integrand contributes one on \(s|\lambda|\ge|1+w\lambda|\) and zero elsewhere.
The difference quotients are bounded by one.
Equivalently by taking slopes from \(s=1\) and using dominated convergence,
\[
                 \lim_{s\downarrow0} f(s)/\log s
                                   =\beta\{-1/w\}.
\]
Comparison with (4) and (6), remembering the negative denominator, shows this mass is exactly \(a\).
It contributes \(a\log s\) since \(|w|=1\).
The remaining integral decreases to \(\int_{\lambda\ne-1/w}\log|1+w\lambda|\,d\beta\) as \(s\downarrow0\).
It is bounded below after adding \(\ell(B(w))\) by (6).
This proves (1).

In the tensor substitution (3) of C1513 the atom at \(-1/w\) now contributes \(a\ell(T)\).
For every other \(\lambda\), factor
\[
                      1-(z-w)\lambda
                =(1+w\lambda)\big(1-z\lambda/(1+w\lambda)\big).
\]
The Brown integral in \(z\) is bounded below by \(\log|1+w\lambda|-c_0(T)\).
Integrating over \(\beta\) proves (2).

### A strict increase at every length

In the product of the matrix algebras of orders \(j\ge1\) give the normalized matrix traces weights \(2^{-j}\).
In component \(j\) use the polynomial \(J_j-zI\), where \(J_j\) is the nilpotent shift of order \(j\).
Every nonzero scalar gives full rank.
The equations of the length \(n\) section determine all preceding inputs from the last input, which lies in \(\ker J_j^n\).
Thus \(a_n=\sum_{j\ge1}2^{-j}\min(n,j)/j\) increases strictly to one.
Each finite component section has integral entries, so the product of its positive squared singular values is at least one by the first nonzero coefficient at zero of the characteristic polynomial of its Gram matrix.
The uniform norm bound by two justifies summation with the weighted traces and gives \(L_*\ge0\).
Giving this entire example weight \(1/2\) and a scalar identity summand the remaining weight gives the same strict increase with limit \(1/2\).

## Current assessment

[Selected decision](#decision-reviewed-substitution-sections)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T00:23 |
| status | open |
| reason | The finite-section limits, identification of the atom and substitution bound await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A lower bound from arbitrary long singular sections, equality of the limiting nullity with the mass at zero and the nonnormal tensor substitution estimate. |
| argument | [Argument](#argument) | Remove finitely many delays, scale the sections keeping exact track of the missing trace, and identify the atom and the remaining integral through the companion. |
| dependency | [C1512](Yin_C_A1512_v1.md#decision-initial) | Polynomial multiplication rank at a full-rank point. |
| dependency | [C1513](Yin_C_A1513_v1.md#decision-initial) | Companion identity for central scalar and independent tensor substitution. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Multiplicativity in corners with inherited traces. |
| support | [C534](Yin_C_A0534_v1.md#bounds-and-the-limit-at-zero) | Comparison with square pencils and the bound at zero. |
| support | [C565](Yin_C_A0565_v1.md#the-limit-and-exponential-thresholds) | Comparison with trimmed sections. |

### Decision reviewed-substitution-sections

| Field | Value |
| --- | --- |
| date | 2026-12-24T00:26 |
| status | proved |
| reason | I accept the proof. Finite delay extraction and the scaled section inequality bound the atom from opposite sides, and the companion identity transfers the remaining finite logarithm. Both rank and companion premises have separate reviews. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A lower bound from arbitrary long singular sections, equality of the limiting nullity with the mass at zero and the nonnormal tensor substitution estimate. |
| argument | [Argument](#argument) | Remove finitely many delays, scale the sections keeping exact track of the missing trace, and identify the atom and the remaining integral through the companion. |
| dependency | [C1512](Yin_C_A1512_v1.md#decision-reviewed-tensor-ranks) | Polynomial multiplication rank at a full-rank point. |
| dependency | [C1513](Yin_C_A1513_v1.md#decision-reviewed-tensor-cost) | Companion identity for central scalar and independent tensor substitution. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Multiplicativity in corners with inherited traces. |
| support | [C534](Yin_C_A0534_v1.md#bounds-and-the-limit-at-zero) | Comparison with square pencils and the bound at zero. |
| support | [C565](Yin_C_A0565_v1.md#the-limit-and-exponential-thresholds) | Comparison with trimmed sections. |
| review | [R1473](../audits/reviews/Yin_R_A1473_v1.md#finding) | Independent inspection of both section bounds, kernel limit, mass, transfer to tensor variables and examples. |
