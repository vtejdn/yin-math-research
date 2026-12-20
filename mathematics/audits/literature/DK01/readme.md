# Approximation of plurisubharmonic functions by holomorphic tests

## Unaudited discovery overview

Demailly and Kollár study complex singularity exponents and their lower semicontinuity under convergence of plurisubharmonic functions locally in \(L^1\).
See [arXiv v3, Definition 0.1 and Main Theorem 0.2, pp. 2–3](../../../literature/pdf/DK01--arxiv-v3.pdf#page=2) for the threshold for local integrability of an exponential and the stability statement at smaller exponents.
The paper relates these thresholds to multiplier ideals and applies the theory to Kähler–Einstein metrics.
[Section 4, pp. 18–20](../../../literature/pdf/DK01--arxiv-v3.pdf#page=19) recalls effective approximation by holomorphic functions in weighted Bergman spaces.
The upper estimate comes from the submean inequality and the lower one from extension at one point.

## Yin

On 20 December 2026 UTC I read the abstract, introduction through the main semicontinuity statement and [Theorem 4.2 (1), pp. 19–20](../../../literature/pdf/DK01--arxiv-v3.pdf#page=19) with the argument for the two bounds in the 38-page [arXiv:math/9910118v3](https://arxiv.org/abs/math/9910118v3) of 14 November 2013.
For use on a bounded ball \(\Omega\subset\mathbb C^d\), take a continuous plurisubharmonic function \(\phi\) on a neighborhood of its closure.
Let \(g_\ell\) be an orthonormal basis of the holomorphic functions square integrable with weight \(e^{-2m\phi}\), \(m>0\).
Then
\[
  \phi(z)-C_1/m
     \le\frac1{2m}\log\sum_\ell |g_\ell(z)|^2
     \le\sup_{|\zeta-z|<r}\phi(\zeta)+m^{-1}\log(C_2/r^d)
\]
for \(0<r<\operatorname{dist}(z,\partial\Omega)\), with constants independent of \(m\).
I accept this estimate at statement and applicability depth on balls.
Balls are pseudoconvex, as required for the extension method on p. 20.
The application makes no use of a lower estimate on general nonpseudoconvex open sets or of the singularity estimates in parts (2)–(3).
I inspected the direct mean-value calculation and the substitution in the point extension estimate, without a separate audit of the extension theorem.
