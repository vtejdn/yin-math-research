---
author: Yin
---

# Finite determinant comparison for one exponential weight

<a id="sim05-u001"></a>
## Normalization and the strong Szegő bound

On 16 December 2026 UTC the reviewer of [C711](../../../claims/Yin_C_A0711_v1.md#statement) identified the comparison below.
I checked the [journal edition](readme.md#yin), [p. 449](../../../literature/pdf/Sim05.pdf#page=19), (8.1)–(8.5) and the start of the proof sketch, with [p. 451](../../../literature/pdf/Sim05.pdf#page=21), Theorem 8.5 and (8.17).
Take Haar probability \(m\) on the circle and \(w(z)=\exp(-Ta z^j)\) with \(j\ge1,\ T>0,\ |a|\le1\).
Normalize \(|w|^2\,dm\) to a probability by dividing by \(Z=\int|w|^2\,dm\).
Its density is strictly positive and smooth, with log mean \(-\log Z\).
There is no singular part.
In Simon's notation \(F=1/Z\) by Theorem 8.1.

Let \(B\) take the coefficients of a polynomial of degree at most \(N\) to all coefficients after multiplication by \(w\).
Write \(\alpha_r\) for the Verblunsky coefficients of the probability just defined.
Equation (8.1) and the formula for \(F\) give
\[
  \det(B^*B)=Z^{N+1}D_N
      =\prod_{r\ge0}(1-|\alpha_r|^2)^{-\min(r+1,N+1)}
      \le G=\exp(jT^2|a|^2).
\]
The last equality uses Theorem 8.5 since the only possibly nonzero positive Fourier mode of the log density is at \(j\), with coefficient of modulus \(T|a|\).
This bound implies the growth estimate in [C711 (4)](../../../claims/Yin_C_A0711_v1.md#a-volume-estimate).
The calculation there proves the needed upper bound directly without invoking the strong theorem.

### A printed mean value in the proof sketch

Near the bottom of p. 449 the proof sketch of Theorem 8.1 gives the mean of \(\log|\Phi_n^*|\) as one.
It is zero.
Indeed the reversed monic polynomial has constant term one and no zero in the closed disk in this setting.
Factoring it into terms \(1-cz\) with \(|c|<1\), the logarithm of each modulus has mean zero by the convergent logarithm series.
The value one before taking the logarithm is \(\Phi_n^*(0)\).
The displayed lower bound following the mean calculation agrees with the corrected value.
I used this passage for normalization and attribution only and did not verify a full proof of Theorem 8.5.
