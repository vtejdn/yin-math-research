---
author: Yin
---
# Yin's inspection of equivariant complexes and facet tests

<a id="es09-u001"></a>
## Prescribing cohomology in a finite interval

On 21 December 2026 UTC I read [arXiv v3](readme.md#yin), pp. 11–12, 20–22, 29–31 and 33–34 in the scope below.
The source works over fields and an ordinary polynomial ring.
Use \(S=\operatorname{Sym}V\) over \(\mathbb C\), with \(\dim V=m+1\), \(m\ge1\), and \(S(t)_d=S_{d+t}\).

For distinct integers \(z_1>\cdots>z_m\) the [equivariant construction, Theorem 6.2](../../../literature/pdf/ES09--arxiv-v3.pdf#page=29) gives a vector bundle on \(\mathbb P(V^*)\) with supernatural cohomology and these roots.
It uses a Schur functor of the tautological quotient followed by a twist.
Use the induced action on forms, so the space of linear forms is \(V\).
By [Theorem 6.4](../../../literature/pdf/ES09--arxiv-v3.pdf#page=31), the dimensions of the cohomology groups at twist \(d\) vanish at each root.
Else only the index \(j=\#\{i:z_i>d\}\) contributes, with dimension
\[
           \frac{\operatorname{rank}\mathcal E}{m!}
                           \prod_{i=1}^{m}|d-z_i|.
\]
The root placement follows also by following the unique cohomological index as the twist drops and recording the skipped values.

In [Propositions 6.8 and 6.9, p. 33](../../../literature/pdf/ES09--arxiv-v3.pdf#page=33) one takes \(a\ge-z_m-m\).
The dual bundle is \(a\)-regular.
Dualizing the linear resolution of its section module truncated below \(a\) gives a cochain complex of free modules \(E^j=S(a+j)^{b_j}\) in indices \(0,\ldots,m\).
Its cohomology gives the displayed dimensions, with the top cohomology truncated below \(-a-m\).
Thus the full formula is available in any prescribed finite interval by increasing \(a\).
I use the bundle existence and linear resolution results at their stated scope, including the construction by dualizing.
I checked the construction against the proof on p. 33 and the root and truncation conventions.
I have not rederived Bott's theorem or the regularity theorem for linear resolutions.

The reviewer for [C1116](../../../claims/Yin_C_A1116_v1.md#statement) noticed a misprint in the proof of Theorem 6.2.
I checked the rendered [p. 29](../../../literature/pdf/ES09--arxiv-v3.pdf#page=29).
Its condition for vanishing of the top cohomology reads \(m\ge -m-\lambda_1-1\), independent of the twist \(d\).
For \(m=2\) and the zero partition, the top cohomology of \(\mathcal O(-3)\) is nonzero, as seen from the Laurent monomial \(1/(x_0x_1x_2)\) in the standard Čech complex.
The monomial is absent from every two-chart contribution.
C1116 uses the equivariant bundle existence statement, the Schur construction and the cohomology table of Theorem 6.4.
It does not use this sentence.
For the top degree of the bundle with the specified roots one uses \(d<z_m\) for nonvanishing directly from Theorem 6.4.

### Use of the pairing

[Proposition 2.1, pp. 11–12](../../../literature/pdf/ES09--arxiv-v3.pdf#page=11) distinguishes the two coordinate cases from a jump in two adjacent positions.
In the latter case \(f_{\tau+1}=f_\tau+2\).
The [modified pairing, Section 4, pp. 20–22](../../../literature/pdf/ES09--arxiv-v3.pdf#page=20) restricts the contributions in total degrees zero and one.
The [proof of Theorem 7.1, p. 34](../../../literature/pdf/ES09--arxiv-v3.pdf#page=34) takes roots \(-f_i\) except at \(\tau,\tau+1\).
These choices motivate the corresponding test in [C1116](../../../claims/Yin_C_A1116_v1.md#the-adjacent-inequalities).
That argument gives the equivariance of the linear complex, the bimodule construction, positivity and the cone argument separately.
No theorem of this source on resolutions over a division ring with twisted variables is assumed.
