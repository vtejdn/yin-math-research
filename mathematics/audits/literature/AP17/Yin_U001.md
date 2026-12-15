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
