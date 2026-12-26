---
author: Yin
---

# Observations with additional homogeneous layers

<a id="scope"></a>
## Recovering the part seen on the middle block

Working calculation by the main agent for Yin on 2026-12-26 for [Axis B on singular samples](../tasks/Yin_T_F0012_v4.md#axis-b-operators).
The [common prescription under investigation](Yin_D_F0097.md#scope) would still need a comparison of the observed rows on the initial member.
The issue here is the [level-independent recovery from a scalar observation](../claims/Yin_C_F0622_v1.md#statement) when the small drift changes in the two orientations need not be identical on auxiliary blocks.
There is no established application yet.

In the [three-group equations](../claims/Yin_C_F0659_v1.md#slots) a raw middle source eliminates the Gaussian border.
Before the triangular changes the auxiliary variable entering the middle row belongs to the kernel of a fixed denominator equation.
Its site components are therefore in an \(O(k)\)-dimensional physical space independent of level, \(k=\dim\ker Q=o(n)\).
This remains useful even when its size is unbounded.
A change of the middle input by a fixed channel map applied to this variable costs at most those physical components in the final exclusion.
Taking arbitrary level-dependent images by the inverse of the middle pencil would not have this property.

<a id="extension"></a>
## A proposed calculation on the finite row spaces

Use the [finite observation maps](../claims/Yin_C_F0493_v1.md#statement) for the strict middle block, denoting the coefficient maps by \(M_j\), their drift by \(M_0\) and their observation by \(T\).
The proposed step is to append one noisy strict square tuple \(U\) of constant layers at a time in the form
\[
        \widehat M_j=\begin{pmatrix}M_j&C_j\\0&U_j\end{pmatrix},
                        \qquad \widehat T=(T,D).
\]
Here the extra variables should come from the homogeneous equations on the original kernel spaces.
The joint noise kernel of the displayed tuple is the original common noise kernel \(K\) in the first component, since the stacked noises of \(U\) are injective.

For the weighted inequality consider the projections of the two test subspaces to the added component and their intersections with the old component.
Their dimensions add, and the gain on the intersections is governed by the old test.
The projected part has nonnegative gain by the invertible substitution for \(U\).
A possible equality with nonzero projected inputs should be examined on the two graphs with no old intersection.
Strict expansion forces a nonzero projected equality to use all of the added component.
The two projected image spaces have to contain the same noise images.
For graph vectors at the same projected input the difference of each noise image has zero projection.
If the observed image projects injectively this forces their old input difference into \(K\).
The unobserved drift projection then kills the missing part.
The remaining issue is an unobserved graph satisfying
\[
              M_j X+C_j=Y U_j\quad(0\le j\le g),\qquad T X+D=0.
\]

For varying couplings the proposed normalization subtracts the best graph in this linear system and rescales the added unknown by the norm of the remaining coupling.
In coordinates \(x'=x-Xy\) the upper residual becomes the old residual minus \(Y\) times the lower residual.
In coordinates \(y'=\epsilon y\) the lower residual is multiplied by \(\epsilon\).
Thus the amplification of errors depends on bounding the graph maps as the couplings vary.
At exact splitting the graph contribution to the old variable can be omitted if the original \(y\) stays in the indicated level-independent physical space.
One needs to check uniform graph elimination, the finite lift of the coupled shifted equations, and both the sparse forcing and common-space estimates of [the observation calculation](../claims/Yin_C_F0647_v1.md#forcing).
The argument does not yet justify these steps or solve the case of noiseless auxiliary factors.
