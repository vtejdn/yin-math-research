---
author: Yin
---
# Voight on valuation extension and precision in Hensel lifting

<a id="voi21-u002"></a>
## Precision at a nonunit derivative

On 21 December 2026 UTC the independent reader of [C1141](../../claims/Yin_C_A1141_v1.md#chain-rings-and-restriction-of-scalars) identified a problem with the two Hensel statements.
I checked the two printed conclusions and the example on the rendered [p. 182 of the author's version 1.0.7u](../../../literature/pdf/Voi21--author.pdf#page=202), dated 5 August 2026 in the [edition note](readme.md#yin).
This is a local finding on that version.

In Lemma 12.2.17 let \(R\) be the valuation ring of a nonarchimedean local field, \(\mathfrak p\) its maximal ideal, \(v\) the integer valuation and \(a\in R\).
For \(f\in R[X]\) and \(m=v(f(a))>2v(f'(a))\), the printed conclusion includes a root congruent to \(a\) modulo \(\mathfrak p^m\).
Lemma 12.2.18 includes the same conclusion for one equation in several variables with derivative order the least order of a partial derivative, including the case of one variable.
For \(R=\mathbb Z_p\), \(a=0\) and \(f(X)=pX-p^3\), one has \(m=3>2\), but the unique root is \(p^2\), which is nonzero modulo \(p^3\).
Thus the congruence is false in both statements.
Taking a polynomial independent of all extra variables gives the same issue in any number of variables.

The loss is visible in the first Newton correction.
For \(s=v(f'(a))<\infty\) and \(m>2s\) finite it has order \(m-s\).
Taylor expansion gives a new error of order at least \(2(m-s)>m\), while the derivative order stays \(s\) since \(m-s>s\).
Iteration or termination in a root gives a root congruent modulo \(\mathfrak p^{m-s}\) by completeness.
For several variables fix all but a variable attaining the minimum derivative order and apply this calculation.
A unit derivative loses no precision.
The simple roots used in C1141 require only this last case, with the iteration given directly there.

## Valuation of a field norm

I also checked [Lemma 13.2.1, p. 196](../../../literature/pdf/Voi21--author.pdf#page=216).
For a finite separable extension of the fraction field of a complete discrete valuation ring, the lemma extends the normalized base valuation by taking the valuation of the field norm divided by the extension degree.
The source refers to proofs elsewhere.
I did not inspect those proofs.
The norm calculation for finite extensions of \(\mathbb Q_p\) in C1141 uses this normalization and supplies a compactness argument for the ultrametric inequality.
