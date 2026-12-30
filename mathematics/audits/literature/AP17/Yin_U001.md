---
author: Yin
---

# Separating coefficients in the proof of Theorem 7.4

<a id="ap17-u001"></a>
## The third tensor power

This inspection on 15 December 2026 UTC concerns the [author manuscript](readme.md#yin), pp. 16–18.
Theorem 7.4 begins with a group monomorphism into a rank ultraproduct over a field.
It obtains an algebra monomorphism of the group algebra using a different sequence of matrix sizes.
The claim concerns that new representation.
[Example 7.2](../../../literature/pdf/AP17.pdf#page=16) illustrates why the linear extension of the given monomorphism need not be injective.

The illustration in the proof of Claim 7.5 writes \(f=\sum_{i=1}^3a_i u_i\) with distinct group labels.
Equations (1)–(3) use the separate vanishing of the first three tensor powers applied linearly to \(f\).
In [equation (3) on p. 18](../../../literature/pdf/AP17.pdf#page=18), the third summand has \(\Theta(u_2)\) in the middle tensor position in the page image.
It must have \(\Theta(u_3)\) by the definition on [p. 17](../../../literature/pdf/AP17.pdf#page=17).
For the displayed (5), subtract the second-power equation tensored on the right with \(\Theta(u_3)\) from the third-power equation.
With the printed index the third summand leaves
\[
 a_3\,\Theta(u_3)\otimes(\Theta(u_2)-\Theta(u_3))\otimes\Theta(u_3),
\]
of positive rank by the rank product rule and injectivity.
With the corrected index this summand vanishes and the first two summands give (5).
This is a local transcription error.
The successive differences give the required nonvanishing for any finite support by isolating one term, as in [C473](../../../claims/Yin_C_A0473_v1.md#separating-one-quotient-value) and [C651](../../../claims/Yin_C_A0651_v1.md#faithfulness).
Both local arguments construct their own comparisons.

The author-hosted version and a bounded search for an erratum to Theorem 7.4 or Claim 7.5 were consulted.
No erratum was located in that search.
No conclusion about the typography of the journal version, author confirmation or the rest of the proof is intended.

## Separation at the identity

On 29 December 2026 UTC I checked the identity case raised for Proposition 6.4 in [R2457](../../reviews/Yin_R_A2457_v1.md#group-and-source-interfaces), and the preceding two formulations in the same author manuscript.
[Proposition 5.13 on p. 13](../../../literature/pdf/AP17.pdf#page=13), [Lemma 6.1 on p. 14](../../../literature/pdf/AP17.pdf#page=14) and [Proposition 6.4 on p. 15](../../../literature/pdf/AP17.pdf#page=15) quantify the separation bound over every element of the finite test set.
As printed this includes the identity when the set contains it.
Taking \(E=\{1\}\) and \(B=\phi(1)\), the multiplication condition gives
\[
           \rho(B-I)=\rho(B^2-B)\le\varepsilon
\]
by invertibility, also in the column formulation of Lemma 6.1.
This contradicts \(\rho(B-I)>1/4-\varepsilon\) when \(0<\varepsilon\le1/8\).
The positive separation condition needs to exclude the identity.
[Definition 4.1 and Proposition 4.4](../../../literature/pdf/AP17.pdf#page=7) have no such conflict.
[C2485](../../../claims/Yin_C_A2485_v1.md#relation-to-linear-soficity) uses the definition and proves its own finite estimates.
A bounded search for an erratum using the title and proposition numbers found no correction.
This check concerns just that quantifier in the author manuscript and provides no finding on publication typography or on the remaining arguments.
