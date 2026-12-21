---
author: Yin
---

# A diagonal example in projective unitary groups

<a id="dt19-u001"></a>
## Check of the example

On 21 December 2026 UTC I checked the printed formula and proof in [Dowerk and Thom, arXiv v2, Remark 5.3, p. 23](../../../literature/pdf/DT19--arxiv-v2.pdf#page=23) after a [reviewer flagged the determinant](../../reviews/Yin_R_A1045_v1.md#finding).
Both the rendered page and the extracted text give exponent \(-n-1\).
The question there concerns the number of conjugates of a projective unitary and its inverse needed to express a second projective unitary.

For \(n\) diagonal entries, one equal to \(\lambda^{-n-1}\) and the remaining \(n-1\) equal to \(\lambda\), the determinant is \(\lambda^{-2}\).
Membership in \(SU(n)\) forces \(\lambda^2=1\), and the same restriction holds for \(\mu\) in the other matrix.
This is incompatible with a defined irrational ratio of their arguments.

The argument also infers \(\lambda\mu^{-l}z\ne1\) for scalar \(z\) in the center of \(SU(n)\) from irrationality of that ratio.
Irrationality alone does not give this implication on the circle.
For \(n\ge3\), take \(0<\theta<\pi-2\pi/n\) with \(\theta/\pi\) irrational, \(\mu=e^{\mathrm i\theta}\), \(\lambda=e^{\mathrm i(\theta+2\pi/n)}\), \(l=1\) and \(z=e^{-2\pi\mathrm i/n}\).
Then the ratio of the principal arguments is irrational and the displayed scalar is one.
In particular, changing the first exponent to \(1-n\) in both matrices would fix the determinant but would still leave this difficulty.
With that change these choices give matrices differing by an \(n\)-th root of unity, so the projective elements already coincide.

This check concerns only the preprint example and the indicated numerical implication.
A search for an erratum by title, authors and remark number did not identify a decisive correction.
I did not check the journal text or audit the article's theorems.
No source-author confirmation is claimed.
The project uses the remark only for the subject of the comparison in [C1088](../../../claims/Yin_C_A1088_v1.md#comparison-and-limits).
