---
author: Yin
---

# Compact vanishing with a continuous scalar character

<a id="am13-u001"></a>
## A complex line as coefficients

Use [arXiv v4](readme.md#yin).
[Theorem A, p. 7](../../../literature/pdf/AM13--arxiv-v4.pdf#page=7) assumes a locally compact second countable group and a Fréchet module.
For compact \(K\) it gives \(H^p_{\mathrm m}(K,M)=0\) in every degree \(p>0\).
A closed subgroup of a compact metrizable group is compact and second countable.
The additive group \(\mathbb C\), with a continuous scalar character acting by multiplication, is a two-dimensional real Fréchet module.
The same applies to the inverse character.
These are the only coefficients for which the compact vanishing is invoked directly.

I accept the compact conclusion at statement and applicability depth and checked the following shorter deduction from [Proposition 33, pp. 14–15](../../../literature/pdf/AM13--arxiv-v4.pdf#page=14).
The proposition supplies a locally totally bounded representative of a measurable class.
Its induction lifts through the quotient of the measurable function module by the embedded coefficient module, with compact sets covered by compact lifts.
For the dimension shift the isomorphism with cohomology in degree one less needs \(p\ge2\).
At \(p=1\) one takes the cokernel on invariants, as in [Austin (17)–(18), p. 30](../../../literature/pdf/Aus13--arxiv-v5.pdf#page=30).
The displayed shift on p. 14 should be read with this qualification.
The induction uses degree one as a separate base case.
I did not re-audit the general comparison theorem or its references on regularity and lifting.

For compact \(K\) the resulting cocycle \(\psi\) is bounded on \(K^p\), so the following integral exists for almost all tuples with respect to normalized Haar measure.
In the [inhomogeneous convention](../Aus13/Yin_U001.md#aus13-u001) put
\[
      \kappa(g_1,\ldots,g_{p-1})
         =(-1)^p\int_K\psi(g_1,\ldots,g_{p-1},s)\,ds .
\]
Integrate \(d\psi(g_1,\ldots,g_p,s)=0\) in \(s\).
The term with \(g_p s\) gives the integral with last argument \(s\) by left invariance.
The terms involving \(s\) therefore sum to \((-1)^p d\kappa\), leaving \((-1)^{p+1}\psi\) as the last term.
This gives \(d\kappa=\psi\) almost everywhere, including at \(p=1\).
In the more general averaging computation on [p. 18](../../../literature/pdf/AM13--arxiv-v4.pdf#page=18), the first integral of the expanded \(d\kappa\) has \(\psi(h)\) where the definition above it uses the bump function \(\eta(h)\).
The compact calculation here needs no such weight and uses boundedness only after choosing the representative.
