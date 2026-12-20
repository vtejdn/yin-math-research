---
author: Yin
---
# Yin on the cone of positive operators with square integrable logarithm

<a id="bhl21-u001"></a>
## Finite trace and metric

Use the [second arXiv version](readme.md#yin-edition).
Take a von Neumann algebra with a faithful normal tracial state.
For the standing separability convention and its applicability see [the scope check below](#separability-in-the-applications).
All units below have inverses in the affiliated algebra, with the convention on [pp. 9–10](../../../literature/pdf/BHL21--arxiv-v2.pdf#page=9).
Write
\[
  \mathscr G=\{g\in L^0(\mathcal M)^\times:\log|g|\in L^2(\mathcal M)\},
  \qquad \mathscr P=\{A\in\mathscr G:A\ge0\}.
\]
[Theorem 4.1, pp. 29–31](../../../literature/pdf/BHL21--arxiv-v2.pdf#page=29) makes \(\mathscr G\) a group stable under adjoint.
The norm of the logarithm of the modulus is unchanged by adjoint or inversion.
[Definition 8 and Theorem 5.10, pp. 40–41](../../../literature/pdf/BHL21--arxiv-v2.pdf#page=40) give the metric
\[
         d(A,B)=\|\log(B^{-1/2}AB^{-1/2})\|_2
\]
on \(\mathscr P\), with an isometric action \(g\cdot A=gAg^*\).
[Corollaries 5.15–5.16, p. 48](../../../literature/pdf/BHL21--arxiv-v2.pdf#page=48) give completeness and the CAT(0) property.
In particular for \(M\) a midpoint of \(A,B\), comparison with a Euclidean triangle gives
\[
           d(M,C)^2\le \tfrac12 d(A,C)^2+\tfrac12 d(B,C)^2
                                         -\tfrac14 d(A,B)^2 .
\]
These are the accepted external conclusions for A0009.

## Verification of the passage to unbounded operators

The main research agent for Yin inspected these statements and the proof steps on pp. 29–34 and 40–48 on 20 December 2026 UTC, including page images for (4) and (7).
Use the bounded cone on [p. 32](../../../literature/pdf/BHL21--arxiv-v2.pdf#page=32) with bounded inverse.
The identification with all bounded members of \(\mathscr P\) immediately after Definition 8 on p. 40 omits this qualification.
For example \(t\) on \((0,1)\) with Lebesgue measure has square integrable logarithm and unbounded inverse.
The truncations in the proof have both bounds.

There are local slips in the [tail integral (4), p. 42](../../../literature/pdf/BHL21--arxiv-v2.pdf#page=42) and the [domination on p. 43](../../../literature/pdf/BHL21--arxiv-v2.pdf#page=43).
For \(\lambda>0\) put \(T_D(\lambda)=\tau(1_{(e^\lambda,\infty)}(|D|))\).
For \(D=B^{-1/2}AB^{-1/2}\) the integral is
\[
               d(A,B)^2=2\int_0^\infty \lambda
                                (T_D(\lambda)+T_{D^{-1}}(\lambda))\,d\lambda.
\]
It computes the square, as follows by integrating the two tails of \(\log D\).
In (7) the negative exponents printed on the right do not give the asserted integrable majorant.
The same product estimate as for (6) gives positive exponents for both terms.
Indeed [Proposition 4.3, p. 30](../../../literature/pdf/BHL21--arxiv-v2.pdf#page=30) bounds a product tail at the product threshold by the sum of factor tails.
Apply it to \(B^{1/2}A^{-1}B^{1/2}\) with thresholds \(e^{\lambda/4},e^{\lambda/2},e^{\lambda/4}\).
The resulting bound is \(2T_B(\lambda/2)+T_{A^{-1}}(\lambda/2)\).
This has finite integral with weight \(\lambda\).
The analogous bound for \(D\) uses \(B^{-1}, A\).
Both bounds work unchanged for all simultaneous spectral truncations into \([1/n,n]\).
The same two-factor inequality applied to \(gh\) and \(h^{-1}g^{-1}\) proves the group assertion.

For clarity, these estimates already suffice for the required extension.
Truncations and their inverse square roots converge in measure by scalar calculus.
Use [continuity of multiplication](../FK86/Yin_U001.md#measure-topology-interface) and [Proposition 5.7, p. 37](../../../literature/pdf/BHL21--arxiv-v2.pdf#page=37) for tail convergence off the atoms.
Thus simultaneous truncation preserves distances in the limit by dominated convergence on the positive half-line.
From [Lemma 5.2 and Theorem 5.3, p. 34](../../../literature/pdf/BHL21--arxiv-v2.pdf#page=34) we obtain symmetry, the triangle inequality and
\(d(A,B)\ge\|\log A-\log B\|_2\).
Every element is a metric limit of bounded truncations, since a truncation commutes with the original element.
Congruence preserves the distance directly since \((gBg^*)^{-1/2}g B^{1/2}\) is unitary and conjugates \(D\) to the corresponding relative operator after congruence.
Here its products with its adjoint in either order are the identity in the affiliated algebra, implying boundedness.

If \(A_j\) is Cauchy, then \(\log A_j\) converges in \(L^2\) to a self-adjoint \(Z\).
By Proposition 5.7 the exponentials converge in measure to \(e^Z\).
For fixed \(i\), apply the same proposition to \(A_i^{-1/2} A_j A_i^{-1/2}\) and use lower semicontinuity of the integral of the nonnegative function \((\log t)^2\), with value \(+\infty\) at zero.
It follows that \(d(e^Z,A_i)\le\liminf_j d(A_j,A_i)\).
This proves completeness without requiring a uniform bound on the exponentials.
The CAT(0) conclusion now follows by completion as in Corollary 5.16.

This check accepts the bounded geometry, the cited product inequality and the spectral continuity results at their stated scopes.
It does not audit the entire article or require the multiplicative ergodic theorem.
The local corrections above concern the inspected preprint alone.

## Separability in the applications

A further check on 20 December 2026 UTC identified a standing assumption on [p. 24, beginning of Section 3](../../../literature/pdf/BHL21--arxiv-v2.pdf#page=24).
The original article works on a separable Hilbert space.
The finite-trace theorems above are accepted as source statements with that convention.
The initial description of the source scope omitted this assumption.
For finite tuples in their generated tracial algebra the convention holds directly, as in [C862](../../../claims/Yin_C_A0862_v1.md#the-exceptional-commutants).

For use in an ambient finite algebra of arbitrary size, each finite or countable list of affiliated operators belongs to the affiliated algebra of a countably generated von Neumann subalgebra.
Take the bounded polar factors and the bounded spectral truncations at positive integers, with the unit.
The complex span of star words in this countable list is dense in the tracial Hilbert space of that subalgebra, since an orthogonal vector gives a normal functional vanishing on an ultraweakly dense algebra.
Thus the subalgebra has a faithful normal representation on a separable Hilbert space, as in [AP18, Proposition 2.6.7, printed p. 48](../../../literature/pdf/AP18.pdf#page=54).
The inclusion extends by truncation and continuity in measure to a homomorphism of affiliated algebras.
The restricted trace gives exactly the same spectral probabilities, convergence in measure and distances.

This checks the use of Theorem 4.1, the metric inequalities, isometry and Proposition 5.7 on their finite or sequential inputs.
A Cauchy sequence lies in one such subalgebra and its limit there is a limit in the ambient distance.
For two points choose a midpoint in the smaller cone.
Adjoin any third point and work in the countably generated subalgebra containing all four points.
The midpoint is still a midpoint by the distance equalities and satisfies the same comparison inequality there.
Thus the same midpoint works against every point of the ambient cone.
These checks suffice for the bounded orbit calculation in [C864](../../../claims/Yin_C_A0864_v1.md#the-logarithm-bound), where the orbit itself can be uncountable.
No separability of that entire orbit is asserted.

## Continuous functions in measure

In the further check of [Proposition 5.7(3)–(4), pp. 37–38](../../../literature/pdf/BHL21--arxiv-v2.pdf#page=37) for [C872](../../../claims/Yin_C_A0872_v1.md#decision-reviewed-resolvent-center), the tail probability below \(\epsilon\) gives \(2R\sqrt{\epsilon}\) in the final bound of (3).
Each tail norm is the square root of an integral bounded by \(R^2\epsilon\).
The estimate tends to zero and gives the same conclusion for continuous functional calculus in (4).
[R828](../../reviews/Yin_R_A0828_v1.md#passage-to-the-limit-and-source-scope) records the independent scope check.
