---
author: Yin
---

# Decay orders and the leading coefficient in the stationary phase formulas

<a id="tao07-u001"></a>
## Inspected formulas

On 26 December 2026 UTC I read the [UCLA copy](readme.md#yin), [§3 on printed and PDF pp. 9–11](../../../literature/pdf/Tao07.pdf#page=9) and the leading terms in [Lemmas 2.7–2.8 on p. 7](../../../literature/pdf/Tao07.pdf#page=7).
The oscillatory integral is \(\int_{\mathbb R^d} a(x)e^{\mathrm i\lambda\phi(x)}\,dx\) with ordinary Lebesgue measure.
Lemma 3.1 gives \(O_N(\lambda^{-N})\) for every \(N\) when the smooth real phase has nonzero gradient on the support of the smooth compactly supported amplitude.
Its proof covers the support by finitely many coordinate patches with a controlled nonzero phase derivative, and integrates along that direction.
Lemma 3.3, (12), gives order \(\lambda^{-d/2}\) with a single stationary point of nonsingular Hessian.
The remarks on p. 11 identify derivative bounds, nondegeneracy and separation from stationary points away from the neighborhood as relevant to uniform estimates.
I use the orders for attribution only.
I checked the reduction of the leading term to a tensor product and the normalization below, without auditing the higher terms or other applications.

## A two-dimensional check

In [Lemma 3.2, p. 10](../../../literature/pdf/Tao07.pdf#page=10) and [Lemma 3.3, p. 11](../../../literature/pdf/Tao07.pdf#page=11) the respective leading coefficients contain \(\sqrt{2\pi/|\det Q|}\) and \(\sqrt{2\pi/|\det\nabla^2\phi(x_0)|}\), in addition to the phase and amplitude.
For \(d=2,\ \phi(x)=x_1^2+x_2^2\), take a smooth compactly supported radial amplitude \(a(x)=\psi(|x|^2)\) with \(\psi=1\) near zero.
By polar coordinates and two integrations by parts,
\[
   I_{a,\phi}(\lambda)=\pi\int_0^\infty \psi(t)e^{\mathrm i\lambda t}\,dt
                    =\frac{\mathrm i\pi}{\lambda}+O(\lambda^{-2}).
\]
The Hessian at zero is \(2I_2\) of signature two.
The formula after (12) instead gives \(\mathrm i\sqrt{2\pi}/2\) as coefficient of \(1/\lambda\).
The one after (11) gives \(\mathrm i\sqrt{2\pi}\) when \(Q\) is the matrix of the quadratic form, and the same incorrect value as (12) if one uses the Hessian.
The tensor product step on p. 10 also produces \(\mathrm i\pi\) for a product bump equal to one at zero, by multiplying two copies of the displayed one-dimensional leading term \(e^{\mathrm i\pi/4}\sqrt{\pi}\) on p. 7.
Thus the leading coefficients in this copy fail the test, independently of any asymptotic remainder beyond the stated first order.
The decay exponents survive this comparison.
This finding concerns the linked edition and gives no conclusion about revisions or uninspected higher coefficients.
