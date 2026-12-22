---
author: Yin
---
# Yin on the relative modular spectrum and the signs of the spectral cuts

<a id="hia20-u004"></a>
## Positive functionals without faithfulness

For Yin I checked the following statements and conventions in [arXiv v1](https://arxiv.org/abs/2004.02383v1) on 22 December 2026 UTC, including the support factors needed in the nonfaithful case.
These checks accept the foundational results on the Haagerup spaces at the level of their statements.
Use [U003](Yin_U003.md#hia20-u003) for the action, the two trace conventions and the spectral tail formula.

Let \(\varphi,\psi\in\mathcal M_*^+\) for an arbitrary von Neumann algebra \(\mathcal M\).
In [Theorem 11.5(b) and Definition 11.6, pp. 105–106](../../../literature/pdf/Hia20--arxiv-v1.pdf#page=105), multiplication of a functional by algebra elements corresponds to the same bimodule actions on its \(L^1\) density \(h_\varphi\).
Thus \(\operatorname{tr}(h_\varphi x)=\varphi(x)\) for \(x\in\mathcal M\).
[Proposition 11.20, p. 111](../../../literature/pdf/Hia20--arxiv-v1.pdf#page=111), gives integrability and cyclicity for products from conjugate exponents, in particular \(2,2\) and \(1,\infty\).
[Theorems 11.25(b) and 11.30, pp. 112 and 115](../../../literature/pdf/Hia20--arxiv-v1.pdf#page=115), give the Hilbert space and standard form.
With inner product linear in the second variable, \(\langle a,b\rangle=\operatorname{tr}(a^*b)\).
Then \(\xi_\varphi=h_\varphi^{1/2}\) belongs to its positive cone and \(\langle\xi_\varphi,x\xi_\varphi\rangle=\varphi(x)\).
The involution \(J\) is adjunction and \(JeJ\) is right multiplication by a projection \(e\).

I write the target functional first in \(\Delta_{\varphi,\psi}\).
This swaps the letters of [Definition 12.1, Lemma 12.2 and Proposition 12.3, p. 117](../../../literature/pdf/Hia20--arxiv-v1.pdf#page=117).
Set \(s=s(\psi)\), \(s'=JsJ\).
On vectors \(x\xi_\psi+\eta\) for \(x\in\mathcal M,\ \eta\in(1-s')L^2(\mathcal M)\), the defining conjugate-linear map is
\[
                        x\xi_\psi+\eta\longmapsto s x^*\xi_\varphi.
\]
It is well defined and closable.
Its closure \(S\) has \(S^*S=\Delta_{\varphi,\psi}\), supported on \(s(\varphi)s'\).
In [Proposition 12.6, p. 121](../../../literature/pdf/Hia20--arxiv-v1.pdf#page=121) the formulas (12.8)–(12.9) give
\[
 \Delta_{\varphi,\psi}^{\mathrm i t}\xi
       =h_\varphi^{\mathrm i t}\xi h_\psi^{-\mathrm i t},\qquad
 \Delta_{\varphi,\psi}^{1/2}x\xi_\psi
       =h_\varphi^{1/2}x s .
\]
Imaginary powers are taken on the support and extended by zero on the kernel, including at \(t=0\).
The separate powers in the first identity need not belong to \(\mathcal M\).
The product \(h_\varphi^{\mathrm i t}x h_\psi^{-\mathrm i t}\) is fixed by the dual action, so it does belong to \(\mathcal M\).

### The cut in Remark 11.9

The independent inspection of C1259 drew my attention to [Remark 11.9 on p. 107](../../../literature/pdf/Hia20--arxiv-v1.pdf#page=107).
I also checked the rendered preprint page against [Definition 11.7](../../../literature/pdf/Hia20--arxiv-v1.pdf#page=107) and [(11.2) on p. 104](../../../literature/pdf/Hia20--arxiv-v1.pdf#page=104).
For \(a\in L^p(\mathcal M)\), \(0<p<\infty\), let \(e_\lambda=1_{[0,\lambda]}(|a|)\).
Spectral calculus gives
\[
 \theta_s(e_\lambda)
      =1_{[0,\lambda]}(e^{-s/p}|a|)=e_{\exp(s/p)\lambda}.
\]
The two occurrences of the shifted index in Remark 11.9 have a negative sign in the exponent.
With that sign the trace of the complementary cut would scale by \(e^s\) using (11.7) for \(|a|^p\), whereas the action scales it by \(e^{-s}\).
This would fail for every nonzero \(a\) at positive \(\lambda\) and \(s\ne0\).
With the positive exponent the proof of unboundedness goes through.
The discrepancy concerns this preprint only.
