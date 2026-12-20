---
author: Yin
---
# Brown probability and the two invariant corners for affiliated operators

<a id="hs07-u002"></a>
## Affiliated Brown probability

On 20 December 2026 UTC the main research agent for Yin inspected the [50-page author edition](readme.md#yin-author-edition) of Haagerup and Schultz, *Brown Measures of Unbounded Operators Affiliated with a Finite von Neumann Algebra*.
Use printed pages, equal to PDF pages.
The setting on [pp. 1 and 3](../../../literature/pdf/HS07--author.pdf#page=1) is a finite von Neumann algebra \(M\) with faithful normal tracial state \(\tau\).
Use \(M^\Delta=\{T\in L^0(M):\tau(\log^+|T|)<\infty\}\), with the determinant and multiplication from [U001](Yin_U001.md#affiliated-logarithms).
In this convention \(\log\Delta\) includes all zeros and can be \(-\infty\).

By [(2.15) and Theorem 2.7, pp. 7–8](../../../literature/pdf/HS07--author.pdf#page=8), \(z\mapsto\log\Delta(T-zI)\) is subharmonic for \(T\in M^\Delta\).
Its distributional Laplacian divided by \(2\pi\) is a probability \(\mu_T\).
It is the unique probability satisfying both \(\int\log^+|w|\,d\mu_T(w)<\infty\) and
\[
                        \log\Delta(T-zI)
                            =\int\log|z-w|\,d\mu_T(w)
                                       \qquad(z\in\mathbb C).
\]
The proof uses an affine bounded numerator for the subharmonicity argument and circular averages to identify the Riesz mass and logarithmic potential.
I read the statement, fixed-operator setup, and selected steps in Lemmas 2.8–2.12 and the proof opening on pp. 8–12.
I accept Theorem 2.7 at statement and applicability depth without auditing its full proof or the external potential theory.

## Invariant corners

[Proposition 2.24, pp. 22–23](../../../literature/pdf/HS07--author.pdf#page=22) applies to \(T\in M^\Delta\) and a projection \(p\) of trace strictly between zero and one with \(pTp=Tp\).
Write \(A=pTp\) and \(B=(I-p)T(I-p)\), each with its corner unit and normalized trace.
Equation (2.60) gives
\[
            \Delta(T)=\Delta_p(A)^{\tau(p)}
                                  \Delta_{I-p}(B)^{1-\tau(p)} .
\]
I read the statement and the factorization proof including (2.61) and (2.62).
The diagonal factors are in the logarithmic ring by the corner inclusions.
The upper unipotent factor and its inverse are conjugate by a sign and have product determinant one by the affiliated multiplicativity result, hence each has determinant one.
The [bounded specialization](Yin_U001.md#bounded-triangular-factorization) and the separate inspection of the affiliated fractions in U001 fix the inherited conventions.
The two corrections to the printed fraction calculations on pp. 6–7 recorded in that unit do not change this argument.

For \(T-zI\) the same projection is invariant at every \(z\).
Taking full logarithms and distributional Laplacians gives
\[
                         \mu_T=\tau(p)\mu_A+(1-\tau(p))\mu_B .
\]
This last identity is a direct consequence with the same corner weights.
At a zero or full projection only the nonzero corner is used.
For matrix trace summed over \(k\) coordinates both the logarithm and the Brown measure are multiplied by \(k\).
This use does not require bounded operators, an inverse at the scalar parameter or a finite negative logarithm.

## Powers and reciprocals

On 20 December 2026 UTC I also inspected the statements and potential calculations of [Proposition 2.14, pp. 15–16](../../../literature/pdf/HS07--author.pdf#page=15), [Proposition 2.15, pp. 16–17](../../../literature/pdf/HS07--author.pdf#page=16) and [Proposition 2.16, pp. 17–18](../../../literature/pdf/HS07--author.pdf#page=17) in the same edition.
For \(T\in M^\Delta\), positive real scaling and complex translation carry its Brown probability by the same affine map, and every positive integer power carries it by the corresponding power map.
For inversion the additional hypothesis is \(\int_0^1\log t\,d\mu_{|T|}(t)>-\infty\).
It gives zero mass at zero for the Brown and singular laws, the inverse in \(M^\Delta\), and the Brown image under the reciprocal map.
These are established statements of the source.
The factorizations of a scalar shift, a power difference and the shifted inverse reduce their potentials to Theorem 2.7 by multiplicativity.
I also checked [Lemma 2.20, p. 19](../../../literature/pdf/HS07--author.pdf#page=19), which bounds \(\int\log^+|z|\,d\mu_T(z)\) by \(\tau\log^+|T|\), and [(2.18), p. 8](../../../literature/pdf/HS07--author.pdf#page=8), which identifies the left side with the circular average of the logarithmic potential on the unit circle.
I accept these comparisons at statement and applicability depth.
The power test of [C927](../../../claims/Yin_C_A0927_v1.md#what-a-single-power-sequence-can-force) supplies the direct factorizations and an alternative using (2.18), independent of the proof of Lemma 2.20.

## The unitary in Lemma 2.23

On 20 December 2026 UTC, following the independent check for C952, I inspected [the page image in the author edition, p. 21](../../../literature/pdf/HS07--author.pdf#page=21), and compared the text of [the journal version, p. 231](https://www.mscand.dk/article/download/15023/13018#page=23).
I searched the title with the lemma number, (2.54), the positive logarithm and errata.
Both inspected versions use \(S^2=U|S^2|\) and then identify \(\Delta(I+|S^2|)\) with \(\Delta(S^2+U^*)\).
This last equality fails even for \(S=e^{i\pi/4}\) and \(U=i\), when it reads \(2=0\).
The positive block itself remains positive with the indicated entries.
For (2.54) use the positive block with \(U+S^2\) above the diagonal and \(U^*+(S^*)^2\) below it.
Indeed the added block with identity diagonal and upper entry \(U\) is positive by unitarity, and \(S^2+U=U(I+|S^2|)\) gives the needed determinant exactly.
The error concerns the adjoint in that step of the auxiliary argument.
The stated inequalities survive.

For reliance on Lemma 2.20 one can dispense with Lemma 2.23 altogether.
Take any \(S\in M^\Delta\), use \(H(S)=\tau\log^+|S|\), and use the [power calculation of C927](../../../claims/Yin_C_A0927_v1.md#what-a-single-power-sequence-can-force) **before** its convergence assumption.
By the power law, (2.18), the singular-value displacement by a scalar of modulus one and C927 (3),
\[
          n\int\log^+|w|\,d\mu_S(w)
                 \le \log 2+H(S^n)\le\log 2+nH(S).
\]
Divide by \(n\) and let \(n\to\infty\).
This gives (2.51) for every \(S\), including \(T/R\) in [C952](../../../claims/Yin_C_A0952_v1.md#logarithmic-tails-on-both-laws).
The independent argument uses the circle formula, polynomial factorization and determinant multiplicativity on the logarithmic ring.
It needs no inference from the iteration in (2.55).
This corroboration and the two inspected versions settle the input used here, without a claim about a correction by the authors.
