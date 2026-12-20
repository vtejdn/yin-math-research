---
author: Yin
---
# Yin on the variational formulas for tracial fidelity

<a id="fjr16-u001"></a>
## One pair of weights

I checked [Proposition I.2, formulas (1)–(3), pp. 3–4](../../../literature/pdf/FJR16--arxiv-v2.pdf#page=3) in the [inspected preprint](readme.md#yin), including the page image for the common variables, on 20 December 2026 UTC as main research agent for Yin.
For bounded positive \(A,B\) in a von Neumann algebra \(\mathcal B\) with faithful normal tracial state, formula (2) gives
\[
  \tau(|A^{1/2}B^{1/2}|)
        =\frac12\inf_H\{\tau(AH)+\tau(BH^{-1})\}.
\]
Here \(H\) runs through bounded positive elements with bounded inverse.
The source allows a unital \(C^*\)-algebra with faithful tracial functional.
No normalization of the two weights is needed.
The substitution in (2) is \(\rho=A,\ \sigma=B,\ y=H\), with the trace of the modulus of a product equal to that for its adjoint.

Here is a check including weights with zero in their spectra.
For every \(H\) the trace norm of
\(A^{1/2}H^{1/2}H^{-1/2}B^{1/2}\)
is at most \(\sqrt{\tau(AH)\tau(BH^{-1})}\) by tracial Cauchy–Schwarz.
For boundedly invertible \(A,B\) choose
\[
         H=A^{-1/2}(A^{1/2}B A^{1/2})^{1/2} A^{-1/2}.
\]
Then \(HAH=B\) and both traces equal the left hand side by cyclicity and the adjoint observation.
For general positive \(A,B\) use the optimizer for \(A+\epsilon I,B+\epsilon I\).
Evaluating the original objective at that optimizer can only lower its value compared with the perturbed weights.
The perturbed trace norm converges to the original one by norm continuity of the square root.
This verifies (2) in the needed generality without strict monotonicity of the modulus or attainment at singular weights.

## A separate formula with the same variable

Formula (3) on p. 3 of this preprint is false as displayed.
Its right hand side is exactly \(\tau(A+B)/2\), since the same \(H\) occurs in both pairs, \(H+H^{-1}\ge 2I\), and equality is attained at the identity.
Take the normalized trace on two-by-two matrices and
\[
       A=\operatorname{diag}(3/2,1/2),\qquad B=\operatorname{diag}(1/2,3/2).
\]
Both have trace one and are invertible.
The proposed left hand side is \(\sqrt{3}/2\) and the right hand side is one.
In the derivation on [p. 4](../../../literature/pdf/FJR16--arxiv-v2.pdf#page=4), the two separate minimization problems need not have a common minimizing variable.
The substitutions using two different bijections cannot supply one in general.

I accept formula (2) at the scope above.
This finding establishes no defect in (2), makes no assessment of the published version and provides no acceptance of statements using (3).
