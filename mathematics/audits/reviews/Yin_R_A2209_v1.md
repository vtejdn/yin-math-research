---
author: Yin
---

# Review of the stationary formal determinant after reduction

## Finding

At 2026-12-29T04:22 UTC I independently reviewed the whole [initial proposal of C2244 v1](../../claims/Yin_C_A2244_v1.md#decision-initial) for Yin.
I had no role in its development and read the fixed statement and argument followed by the declared inputs at their points of use, in isolation from development discussions, author defenses and prior reviews.
I find the stated conclusions proved at the indicated interfaces.

**Reduction.**
In C2218 the affine transformation \(y\mapsto -(y-1)/c\) of the two laws gives the second identity in (4), and symmetry gives the first.
The summed trace has \(\lambda(1)=k\), consistent with the leading power \(u^k\).
The four commuting factors \(x\pm1\pm T\) give the same normalized product in either pairing, and scaling by \(q\) contributes \(q^k\) for each of the two factors \(W_{q(T^2-1)}(x^2)\).
For a primitive indexed cycle of length \(m\), exactly \(m\) distinct rotations occur even after repetition.
Keeping the repetitions \(j=dr\) gives logarithmic coefficients \(-w^{dr}/(dr)\) at degree \(mdr\).
No element of order \(p\) means every finite \(d\) is a unit after the indicated localization, so coefficient recursion for the root works even for \(p\mid k\).
The argument supplies its own extension of the cyclic count in C2208.

**Orders and the finite obstruction.**
The least minimizing indices in (6) preclude cancellation in the first coefficient attaining the product minimum.
At \(s=0\) the coefficient minima contribute only \(-h\) at infinity, giving total mean pole order \(h/D\).
The normalized extensions in The26b apply to the finite splitting fields and to the chosen Laurent valuation on the compositum.
Neither required square root can lie in \(K(u,H)\), whose Laurent orders at infinity are integral.
Thus each quadratic substitution preserves the degree, and (6) scales the orders by its local degree.
Uniform embeddings of the compositum give the asserted marginals because each distinct conjugate has the same number of extensions and the same inseparable multiplicity.

The two sides of the pullback inequality have mass \(4\sum_b\nu(b)\) over finite points.
Equality and pushforward give the two equally weighted targets even over a double root.
Lifting uniformly to square roots gives a finite symmetric stationary support if any finite order is nonzero, contradicting C2235 with \(a=q\).
At infinity the common second moment and the averaging identity give \(\mathbb E[(Z_{-}-Z_{+})^2]=0\).
Thus every conjugate of the quotient has order zero everywhere, so its monic equation has constant coefficients.
The leading terms give quotient one and fix the sign of the remaining square.

Period two gives period one since \(p\) is odd.
Raising to the order of \(q\) leaves a nonconstant algebraic series fixed by all the substitutions, including reflection.
The images of \(x\) satisfy one polynomial over the field of that series, so the orbit is finite even when \(p\mid k\).
Its integral algebra cannot contain \(1/x\).
Specialization at zero therefore gives a nonempty finite symmetric set in \(K\), and translating before taking both roots gives exactly the forbidden branches of C2235.

**Bounds.**
The nonzero residual has total mean pole order at most \(4(2h/D)\), equal to its total mean zero order by the product of conjugates.
For \(N>k\) the Laurent branch contributes at least \((2N-2k)/D^3\) to the latter, proving (2).
For \(L>k\), substituting \(N=L-k\), \(D=1\) and \(h\le k+d\) gives \(L\le6k+4d\).
The smaller contact orders satisfy the bounds directly.
If successive section spaces coincide, decomposition into next sections puts the common space inside the span of its \(Q\)-th powers, where \(Q\) is the coefficient field size.
Powers of a basis span the latter, so equality follows and the iterated powers of \(F\) satisfy a linear dependence over \(K(t)\), contradicting transcendence.

**Sources and limits.**
I checked the cited interfaces, including the normalization and lack of a separability restriction in The26b, without reauditing the source proofs or the supporting Claims.
The root valuation rule in (6) is the classical Newton polygon calculation.
Its proof here is complete, but the initial proposal gives no separate attribution for it and a precise reference remains to be checked by the author.
This review covers neither the ordinary moment series nor completion of the group problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2244 initial decision](../../claims/Yin_C_A2244_v1.md#decision-initial) | Fixed proposal and selected inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2244_v1.md#statement) | All stated parameters, transcendence, contact, sections and group reductions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2244_v1.md#argument) | Whole proof, including simultaneous orders, finite specialization and the two quantitative consequences. |
| [Finding](#finding) | [C2235](../../claims/Yin_C_A2235_v1.md#decision-reviewed-residue-obstruction) | Finite symmetric closed sets for the two branches at both uses. |
| [Finding](#finding) | [The26b U001](../literature/The26b/Yin_U001.md#finite-extension-valuation) | Normalized extension of discrete orders to finite extensions. |
| [Finding](#finding) | [C2218](../../claims/Yin_C_A2218_v1.md#decision-reviewed-stationary-law) | Single law, parameter and trace normalization. |
| [Finding](#finding) | [C2208](../../claims/Yin_C_A2208_v1.md#all-matrices-and-the-two-formal-series) | Comparison with the earlier cyclic counting and integrality argument. |
