---
author: Yin
---

# Uniform logarithmic and spectral comparison from separate affine tests

## Finding

At 2026-12-25T00:19 UTC I independently checked the full [C1809 proposal](../../claims/Yin_C_A1809_v1.md#decision-initial) for Yin.
I had no role in proof development.
I read the fixed submission and then the mathematical inputs at their cited scope in an isolated context, without development dialogue, defenses or earlier findings on this submission.
The statement and proof pass with \(C=2\), including the assertion on polar sets.
This finding covers the Claim alone.

### Transfer and rank

At a single replacement the unchanged summands have a common law by expansion into centered words.
Centering over \(M_h(B)\) centers each entry, so the same expansion proves the required freeness with the replaced summand, even after symmetrizing the affine expression.
The reduced word trace proves the marked group example with scalar base.
In C1808 the finite trace may be the sum of the \(h\) diagonal traces.
Conjugating by \(Q^{-1/2}\) and shifting by a base element keep every entry in the allowed class without increasing \(h\).
Thus the common \(\mathrm t\log Q\) cancels and the interpolation and positive mass bounds apply separately.
The fallback \(f_i=N\) suffices since the entire mass is \(h\le N\).

Scaling introduces only a common additive constant.
For the off-diagonal dilation the two Gram laws differ only at zero, leaving error \(e/2\) for the rectangular \(J_s\).
On each bounded spectrum the quotient by \(\tfrac12\log s\) in the trace converges boundedly to the kernel indicator as \(s\downarrow0\).
The graph witnesses can be nonunique, but \(J_xP\) is onto on affiliated columns, so \(J_yP\) has exactly the image of \(X\).
Its kernel inside \(P\) is the common kernel of \(D,J_y\), verifying the rank subtraction.
Full rank for a square argument gives both supports equal to the identity, which justifies the successive domain checks.

### Spectral counts

In (5) the second pivot equation determines the first unknown independently of the first right side.
Thus the inverse has zero upper left corner and the Schur correction vanishes.
The stated shear cancels both halves of \(Q_{22}\), and the remaining two supports have equal trace with no pivot kernel.
This gives precisely \(\operatorname{rank}D\) positive mass, also when the support vanishes.
C1805 applies to each invertible affiliated change extended by the identity.
For \(J_xP\) one first discards the zero summand on its kernel and identifies its initial support with the whole input by the polar isometry.
The positive masses of the two compressions are therefore \(\mu_X((r,\infty))\) and \(p(X-rI)\), respectively.
Rank cancellation costs no error, and finite mass gives the other endpoint conventions by limits and complements.

### Logarithms and Brown measures

Each doubled rectangular term in the two-scale formula costs at most \(e\).
The two inequalities with error \(2e\) survive the infimum and supremum even at infinity.
Scaling and halving give error \(e\) for finite \(J_s\), and bounded inputs admit the decreasing full logarithm limit.
For (6) the ratio is bounded away from zero at each allowed angle, including at the spectral endpoint infinity.
After factoring out the larger radius, the absolute logarithm is bounded by a constant depending on \(c\) plus \(\lvert\log|\sin(\theta/2)|\rvert\), uniformly in \(v\).
Hence angular integration is legitimate even with two divergent positive logarithms.
Subtracting the two means and halving costs \(e\) for clipping.
Monotone convergence for each part, with the common zero term removed for the negative part, gives the claimed simultaneous finiteness and at most \(2e\) for the finite signed difference.
All scales, angles and shifts occupy coefficient slots in finitely many fixed systems, so the size choice is uniform.

Normalizing the matrix trace in HS07 and multiplying back gives the potential and mass with the same factor.
The potential bound gives (4) with coefficient \(e/(2\pi)\).
On each fixed circle the angular estimate adds at most a constant to \(\log(1+|w|)\), integrable for both measures.
Consequently one may compare the two circle averages at every center, obtaining (7) even at common singularities.
If the minimum energies stayed bounded, weak convergence along a subsequence would bound every fixed continuous truncation at the limit, contradicting polarity by monotone convergence.
The first variation gives the lower bound on \(K\) and equality on the minimizing support.
For \(y\) nearest to \(w\) on that support, \(k_n(z,w)\le k_n(z,y)+\log 2\) throughout the support, giving the required global upper bound.
Outside \(K\) positive distance bounds the numerator independently of \(n\).
Bounded convergence against each measure after division by \(I_n\) therefore proves equality on compact subsets, sufficient by inner regularity.

### Sources

I found no missing source input at the stated scope.
I checked the cited project arguments at their uses and accepted the HS07 results through the recorded source inspections, without reauditing the original proofs.
Saf10 fixes the energy convention and BV93 supplies the scalar polynomial comparison only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1809_v1.md#statement) | All hypotheses, marked group example, sizes, domains, ranks, logarithms, spectral bounds and Brown measure assertions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1809_v1.md#argument) | Whole proof through (7), compact approximation, uniform size and constant. |
| [Finding](#finding) | [C1808](../../claims/Yin_C_A1808_v1.md#decision-reviewed-free-interpolation) | Interpolation (1), real part under congruence and positive mass transfer for the amplified base. |
| [Finding](#finding) | [C1753](../../claims/Yin_C_A1753_v1.md#decision-reviewed-sparse-difference) | Affiliated graph equations and regularization (2) with extended limits. |
| [Finding](#finding) | [C1805](../../claims/Yin_C_A1805_v1.md#decision-reviewed-spectral-phase) | Affiliated congruence (3) on supports and for the pivot. |
| [Finding](#finding) | [HS07 U1](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Scalar shifts of operators with integrable positive logarithm. |
| [Finding](#finding) | [HS07 U2](../literature/HS07/Yin_U002.md#hs07-u002) | Theorem 2.7, potential, Laplacian and logarithmic tail after trace rescaling. |
| [Finding](#finding) | [Saf10](../literature/Saf10/readme.md) | Compact finite-energy criterion for polarity. |
| [Finding](#finding) | [BV93](../literature/BV93/readme.md#yin) | Theorem 4.11 as a scalar comparison. |
