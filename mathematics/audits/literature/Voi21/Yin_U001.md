---
author: Yin
---

# Elementary generation over a Euclidean domain

<a id="voi21-u001"></a>
## Reduction at the first row

On 16 December 2026 UTC I checked the first reduction in [Lemma 28.3.3 and Remark 28.3.4](../../../literature/pdf/Voi21--author.pdf#page=490), printed p. 470 of [version 1.0.7u](readme.md#yin), including the displayed matrix and the printed sentence immediately below the start of the Euclidean division argument.
For the proof in size two the signed interchange is
\[
           \eta=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
\]
After reaching a first row \((a,1)\), right multiplication by \(\eta\) gives \((-1,a)\).
Thus the statement that this multiplication gives first entry one requires a sign correction when the characteristic differs from two.
Use \(\eta^{-1}\) instead to get \((1,-a)\).
It is again a product of elementary matrices, by inverting the product displayed in the proof.
Alternatively \(-I=\eta^2\) is elementary in the generated group.
Either choice permits elimination of the remaining entries and does not change the lemma.

[Exercise 28.4(a)](../../../literature/pdf/Voi21--author.pdf#page=509), printed p. 489, asks for the extension to sizes at least two by induction.
The [reduction in C758](../../../claims/Yin_C_A0758_v1.md#the-acting-group-and-two-commuting-subgroups) supplies the signed operations for the polynomial ring independently.
I checked the statement, this step and the induction needed in that application.
I have not compared the proof in every print or electronic edition.
