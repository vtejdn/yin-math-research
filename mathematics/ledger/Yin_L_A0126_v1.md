---
author: Yin
---

# A polynomial column for every direction of first cohomology

On 20 December 2026 UTC the main research agent for Yin developed [S68](../strategies/Yin_S_A0068.md#route) after [the universal rectangular experiment](Yin_L_A0125_v1.md#recovering-the-derivative-from-actual-group-ring-matrices).
The new question was whether one can see the same space of directions with fixed matrix sizes and identify all limits over zero in the graph of the derivative.

## Two different normalizations

For a row \(a\) representing harmonic classes with step square \(q\), [C919](../claims/Yin_C_A0919_v1.md#the-increments-of-ordinary-walk-energy) gives
\[
                        \sum_g p_n(g)a(g)^*a(g)=nq .
\]
This initially suggested stacking all endpoints into a column with weights \(\sqrt{p_n(g)}\).
Its derivative divided by \(\sqrt n\) is isometric on \(q\).
A left partial isometry would then transfer the part of its image fitting into the desired output space.
One could approximate that multiplier by group polynomials since the last column has zero augmentation.
The number of entries of this preliminary column still depends on the time.

Instead use the column \(L\) of weighted generator differences.
Its derivative already consists of all the initial cocycle values.
Multiplying on the right by a polynomial \(f(I-L^* L/4)\) is the same as multiplying on the left by \(f(I-L L^*/4)\).
The derivative of the left factor disappears because \(\epsilon(L)=0\).
Thus the **input** can be made small by a factor of order \(1/n\), with the harmonic part of its derivative unchanged.
No walk averaging is needed for this identity.

## The graph over an ideal

[C920](../claims/Yin_C_A0920_v1.md#decision-reviewed-ideal-graph), independently checked in [R878](../audits/reviews/Yin_R_A0878_v1.md#finding), applies to an arbitrary column in the kernel of the right action.
The elementary power \(f(t)=t^n\) would give a bound of order \(1/\sqrt n\), by maximizing \(x(1-x^2)^n\) for \(0\le x\le1\).
The odd Chebyshev polynomial has the same prescribed derivative at zero with uniform norm \(1/(2n+1)\).
This is the classical [Bernstein comparison](../audits/literature/QZ19/readme.md#yin), with a separate alternation proof in C920.
The bound is optimal in this class of column polynomials.

The surviving rows generate a closed left module with an explicit input support.
Solving compatible equations on finite lists gives the complementary implementer on the kernel ideal.
This determines the closed graph on that ideal for an arbitrary right representation.
For the full algebra C920 assumes either finite-dimensional image on the right or absence of a common kernel for the left action of the ideal.
The first condition applies in particular to the augmentation.
In this setting a derivation is closable from norm to measure exactly when it is inner.

## Fixed sizes

[C921](../claims/Yin_C_A0921_v1.md#decision-reviewed-linear-fox), independently checked in [R879](../audits/reviews/Yin_R_A0879_v1.md#finding), returns to the group setting.
Its single column \(Y_n\) is a contraction for the full norm before any relations are imposed, of word length at most \(n\).
The weighted matrix of generator values \(B\) and its harmonic projection \(P B\) give the identity
\[
                        \partial_b Y_n=(n-\tfrac12)P B+u(Y_n)T .
\]
The bounded factor on the right controls the effect of the fixed affiliated implementer \(T\) in measure.
For a particular representation and row one can now take a left multiplier to reach the largest possible escaping mass at **fixed** rectangular sizes.
The initial shorthand before (5) referred only to the size, word budget and zero augmentation in (2).
I spelled out these three conditions because a zero multiplier would give a zero limiting derivative and could not realize a positive dimension in (2), as noted in R879.
The limits also realize every right linear observation on the quotient simultaneously on all classes, with the self-adjoint alternative when there is no invariant vector.

The rank upper bound applies to the whole full group unit ball.
For the additional bound by a linear function of word length, one needs lifts controlled in the full free norm.
The unitary perturbations used in this estimate need not preserve the relations away from the starting point.
This is also why a proof of an estimate on the free algebra alone does not give the same estimate with the norm in every quotient.

## Relation to the other tests

The explicit column gives the operator \(P B\) and its squared input modulus at linear scale.
The sequence of [C917](../claims/Yin_C_A0917_v1.md#decision-reviewed-cohomology-contractions) still has two different features.
It works on the prescribed rectangular aspect simultaneously for all the representations and rows, and its limit at the square root scale is the [Marchenko–Pastur experiment](../claims/Yin_C_A0916_v2.md#rectangular-tests).
A fixed scalar compression achieving full rank for one row can miss another row.
None of these results by itself constrains the trace of the harmonic projection to the integers.
