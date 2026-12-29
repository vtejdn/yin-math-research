---
author: Yin
---

# Matching a regularized Schur complement with its inverse at equal translations

On 29 December 2026 UTC I investigated this operation for Yin under [A0009 v4](../tasks/Yin_T_A0009_v4.md#contract) along [S110](../strategies/Yin_S_A0110.md#route) and [S111](../strategies/Yin_S_A0111.md#route).
It explains why two responses can reveal a fractional rank while their ordinary product carries no information.
This exploratory comparison has no independent review and supplies no premise of the completed argument.

## A diagonal compression

Let \(\Gamma\) be a discrete group with regular trace \(\tau\).
Take a column \(x\) and a matrix \(Y\) over its group von Neumann algebra with \(Z=[Y\ x]\) a contraction.
Write \(e\) for the last coordinate and \(N=j+1\) for the number of columns of \(Z\).
For \(0<t\le1\) let
\[
 S(t)=tI+x^*\frac{t}{YY^*+tI}x,\qquad
 R(t)=t S(t)^{-1}=e^*\frac{t}{Z^*Z+tI}e .
\]
The last equality follows by eliminating \(Y^*Y+tI\) in \(Z^*Z+tI\).
Pair coefficients of equal label in the two scalar convolutions by setting
\[
                   K(t)=\sum_{g\in\Gamma} S(t)_g\overline{R(t)_g}\,g.
\]
Cauchy–Schwarz bounds the coefficient sum norm by \(\|S(t)\|_2\|R(t)\|_2\).
The augmentation equals \(\tau(R(t)^*S(t))=t\), whereas the identity coefficient is \(\tau(S(t))\tau(R(t))\).

The isometry \(D\delta_g=\delta_g\otimes\delta_g\) gives \(K=D^*(S\otimes\overline R)D\), with complex conjugation taken in the group basis.
Consequently \(K\ge0\), and replacing either positive factor by its norm times the identity gives
\[
             \|K\|\le\min\{\|S\|\tau(R),\,\|R\|\tau(S)\}.
\]
For real coefficients, the tensor flip fixes the range of \(D\) pointwise.
Averaging with the flipped expression gives \(K\ge tI\) since \(S\otimes S^{-1}\) and \(S^{-1}\otimes S\) are positive inverses.

## Which words carry a crossing

As \(t\downarrow0\), the two factors converge in trace square norm to \(x^*\pi_{\ker Y^*}x\) and \(e^*\pi_{\ker Z}e\) by spectral calculus.
The bilinear norm bound gives convergence in \(\ell^1(\Gamma)\) for \(K(t)\).
Take the [free columns of C2254 v2](../claims/Yin_C_A2254_v2.md#a-rational-choice-of-columns), with summed input rank \(r\).
For \(r<j\) the [domination estimate](../claims/Yin_C_A2257_v1.md#rank-spectral-gap-and-domination) gives \(x=Yh\) with bounded \(h\), hence \(S(t)\le t(I+h^*h)\).
For \(r>N\) the lower bound on \(Z^*Z\) gives \(R(t)=O(t)\).
In both cases \(\|K(t)\|_1=O(t)\), where the norm denotes the sum of absolute coefficients.

For \(j<r<N\), both limiting traces are positive by the [two limiting return probabilities](../claims/Yin_C_A2257_v1.md#reading-the-range).
The limiting augmentation vanishes.
Thus at least one fixed nonidentity coefficient has nonzero limit.
For a torsion-free group, adjoining a new free letter and conjugating this word by it gives two free generators by the free product normal form.
Weighting their translation Laplacians by the absolute coefficient therefore gives a positive regular lower bound for small \(t\) by the tree estimate in [C2254 v2](../claims/Yin_C_A2254_v2.md#argument).

That argument selects the word only after taking a limit.
It supplies neither an input-independent label nor a lower bound for each individual finite power.
The [two predetermined translations](../claims/Yin_C_A2254_v2.md#statement) remedy both defects through the exact coefficient identities (13)–(14), with the individual signs corrected after [R2220](../audits/reviews/Yin_R_A2220_v1.md#finding).
The [finite criterion](../claims/Yin_C_A2258_v1.md#equivalent-assertions) uses those identities through C2257 and does not require estimating the tail of \(K(t)\).
