---
author: Yin
---

# Adjoining free letters in rank while preserving the ambient C*-algebra

On 20 December 2026 UTC the main research agent for Yin tested [S80](../strategies/Yin_S_A0080.md#route) for [A0009](../tasks/Yin_T_A0009_v1.md#orientation-and-flexible-milestones).
A tuple can change the ranks of affine matrices discontinuously even if it stays close in norm.
The following describes the largest simultaneous change accessible within a factor.

## The coefficient quantifier

Fix a countable list of affiliated coefficients in a diffuse tracial von Neumann algebra and let \(E\) be the rank closure of its complex unital star-regular closure.
[C975](../claims/Yin_C_A0975_v1.md#decision-reviewed-simultaneous-maxima) and [R933](../audits/reviews/Yin_R_A0933_v1.md#finding) give dense countable intersections of open sets maximizing all polynomial matrix ranks over \(E\).
This holds for selfadjoint and unrestricted tuples in norm or measure and for unitaries in either topology.
The polynomial itself can be chosen after the maximizing tuple.
For \(p\) scalar slots at most \(p\) of the real perturbation parameters need to be deleted to retain algebraic independence over the coefficient field.
Decomposing the perturbation into small rank directions first makes the rank cost of these deletions arbitrarily small.

## The value and the closures

For \(T=Y_0+\sum Y_i(I_b\otimes X_i)\) and \(Y=[Y_0\ \cdots\ Y_g]\) the maximum in a factor is
\[
           \min_{V\subseteq\mathbb C^b}
              b-\dim V+\operatorname{rk}(Y e_V^{\oplus(g+1)}).
\]
Here \(e_V\) denotes the orthogonal projection onto \(V\).
[C976](../claims/Yin_C_A0976_v1.md#decision-reviewed-free-factor-rank) and [R934](../audits/reviews/Yin_R_A0934_v1.md#finding) prove the same formula for free semicirculars or free Haar letters free from **any** coefficient algebra with faithful normal tracial state.
In both proofs first variation sends the kernel into the image, and repeating the variation on a compression gives a minimizing subspace.

[C977](../claims/Yin_C_A0977_v1.md#decision-reviewed-internal-free-ranks) and [R935](../audits/reviews/Yin_R_A0935_v1.md#finding) identify this as the greatest Sylvester matrix rank on the indicated coproduct extending the prescribed ranks on the coefficient algebra.
The possible rank values generate the same additive group as the coefficient ranks.
For new selfadjoints or unitaries in a factor the substitution identifies both the actual star-regular closures and their rank completions, fixing the old coefficients in the chosen algebra.
With scalar coefficients the positive letters realize the free field and have maximal \(\Delta\).
A new unitary can still lie arbitrarily close to the identity, so its first moment can be arbitrarily close to one.

## Preserving generation

[C978](../claims/Yin_C_A0978_v1.md#decision-reviewed-preserved-generation) and [R936](../audits/reviews/Yin_R_A0936_v1.md#finding) allow one to require that the new tuple generates the same unital C*-algebra, even relative to another fixed subset.
Use a partition of unity by operator Lipschitz cutoffs of a polynomial in the old generators, choosing small represented supports.
A local contraction then recovers the old tuple inside the new C*-algebra.
One can impose the maxima in countably many specified diffuse representations at once.

[C979](../claims/Yin_C_A0979_v1.md#decision-reviewed-continuum) and [R937](../audits/reviews/Yin_R_A0937_v1.md#finding) give continuum many such tuples whose distinct coordinates taken together have all the joint maxima.
In a diffuse algebra even with center the additive quotient by \(E\) contains free left and right \(E\)-modules of rank continuum.
In particular, for a countable group \(H\) with \(\mathcal N(H)\) a factor of type \(\mathrm{II}_1\), one can realize the canonical ranks of adjoining continuum many free group generators inside \(L^0(\mathcal N(H))\), fixing the old group elements.

[C980](../claims/Yin_C_A0980_v1.md#decision-reviewed-random-generators) and [R938](../audits/reviews/Yin_R_A0938_v1.md#finding) give one compactly supported law of perturbations preserving generation throughout the support.
For **each** diffuse representation, fixed translates, countable coefficient list and number of independent samples, the joint maximal ranks hold almost surely.
The exceptional set may depend on those later data.
It must in general depend on the shifts, since one can cancel a realized perturbation by choosing a shift afterwards.

The next distinction arises when the new letters must come from a prescribed subalgebra and therefore commute with its relative commutant.
The available directions may then satisfy additional polynomial identities with coefficients from the ambient algebra.
