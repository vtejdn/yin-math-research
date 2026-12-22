---
author: Yin
---
# Yin on the modular operators and the cocycle convention in Hiai

<a id="hia20-u002"></a>
## Relative modular operators

For Yin I checked the [concise lectures, arXiv v1](https://arxiv.org/abs/2004.02383v1), Sections 7.1–7.2, on 22 December 2026 UTC.
The following uses are at the level of established statements and the indicated matrix calculation.
I did not re-audit Tomita's theorem or the foundational proofs for left Hilbert algebras.

Let \(\varphi,\psi\) be faithful normal semifinite weights on a von Neumann algebra \(\mathcal M\).
Use the [finite ideals of Definition 7.1](Yin_U001.md#hia20-u001).
In the convention linear in the second variable the GNS space \(H_\varphi\) is the completion of \(\mathfrak n_\varphi\) with \(\langle\Lambda_\varphi(a),\Lambda_\varphi(b)\rangle=\varphi(a^*b)\).
The displayed GNS convention of [p. 64](../../../literature/pdf/Hia20--arxiv-v1.pdf#page=64) reverses the arguments.
The representation \(\pi_\varphi\) acts by left multiplication and is faithful and normal.
Close the conjugate-linear map
\[
  \Lambda_\varphi(a)\longmapsto\Lambda_\psi(a^*),
                \qquad a\in\mathfrak n_\varphi\cap\mathfrak n_\psi^*.
\]
Write \(S_{\psi,\varphi}\) for its closure and \(\Delta_{\psi,\varphi}=S_{\psi,\varphi}^*S_{\psi,\varphi}\) for the corresponding positive selfadjoint operator on \(H_\varphi\).
This positive square can equivalently be formed with the conjugate Hilbert space as target.
The operator is injective since reversing the variables and weights gives the inverse on the initial graphs, hence on their closures.
Use \(\Delta_\varphi=\Delta_{\varphi,\varphi}\) and \(S_\varphi=S_{\varphi,\varphi}\).

In the two by two construction on [pp. 65–66, (7.3)–(7.7)](../../../literature/pdf/Hia20--arxiv-v1.pdf#page=66) the weight on the diagonal is \(\varphi\) first and \(\psi\) second.
The four GNS entries are listed in row order, so the third is in \(H_\varphi\).
The involution sends the third entry to the second by the closed map above, putting \(\Delta_{\psi,\varphi}\) in the third diagonal block.
The source supplies the core, closure and polar decomposition in this construction.
The \((2,1)\) entry in the modular action at the matrix unit gives
\[
            \pi_\varphi((D\psi:D\varphi)_t)=
                  \Delta_{\psi,\varphi}^{\mathrm i t}
                  \Delta_\varphi^{-\mathrm i t}.
\]
I checked the multiplication at that entry and [Theorem 7.6 and Definition 7.7, p. 67](../../../literature/pdf/Hia20--arxiv-v1.pdf#page=67).
It gives the unitary cocycle implementing \(\sigma^\psi_t\) relative to \(\sigma^\varphi_t\), in the order shown.

### The two exponents on page 64

The display at the end of [item (B), arXiv v1, p. 64](../../../literature/pdf/Hia20--arxiv-v1.pdf#page=64) prints a negative exponent on **both** sides of the represented algebra.
I verified this directly in the rendered page.
Read the conjugation with positive \(\mathrm i t\) on the left and negative \(\mathrm i t\) on the right, as in item (C) immediately below, the calculation on p. 67 and [Blackadar III.4.3.1–2, printed p. 314](../../../literature/pdf/Bla06--author-2017-02-08.pdf#page=322).

Indeed take \(M_2(\mathbb C)\) with weight \(\varphi(a)=\operatorname{Tr}(ha)\), \(h=\operatorname{diag}(1,2)\).
Identify \(\Lambda_\varphi(a)\) with \(a h^{1/2}\) in Hilbert–Schmidt space.
Then \(S_\varphi(b)=h^{-1/2}b^*h^{1/2}\) and \(\Delta_\varphi(b)=h b h^{-1}\), by the norm square of \(S_\varphi\).
With \(t=\pi/(2\log 2)\), two negative powers flanking the identity operator give \(b\mapsto h^{-2\mathrm i t}b h^{2\mathrm i t}\).
This fixes the identity matrix and negates \(E_{12}\), so it cannot be left multiplication.
Thus the printed equality with the represented algebra in (B) fails literally.
The discrepancy concerns that display of this preprint only.
No source-author correction or comparison with a subsequent book is claimed.
