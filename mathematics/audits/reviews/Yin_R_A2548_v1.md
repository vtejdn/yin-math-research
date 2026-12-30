---
author: Yin
---
# Conditional covariance at distant sites in an integer Gaussian field

## Finding

At 2026-12-30T15:53 UTC an isolated agent for Yin independently checked the entire statement and argument of C2569 v1.
The reviewer took no part in development and received the fixed mathematics, the A0006 v2 contract and the specified direct inputs without development discussions or earlier findings.
The proof establishes (1)–(3), the column and class reductions, and the stated limits of the stationary extension.
I found no mathematical gap.

**Finite comparisons and means.**
The two lattice vectors can be recovered uniquely from their sum and difference in a common class modulo twice the lattice.
Putting the second shift equal to zero gives the required squared norm \(f(w)\), so the logarithmic Hessian comparison indeed gives \(C_F(w)\ge Q_F\).
The sums over cosets converge even for unequal ranks by the Gaussian sum on the larger lattice.
In the overlap integral the perpendicular variables contribute the same Gaussian factor in the shift as in (4).
Moving one derivative to each factor gives \(|\partial_v^2 f(w)|\le -\partial_v^2 f(0)\le 2\pi/t^2\) for each unit direction \(v\).
Thus \(g-f\) has Hessian bounded above by \(4\pi I/t^2\), giving the stated gradient estimate.
The positive lower bound for \(f(w)\) at each fixed \(w,t\) then gives norm convergence of the means.
The lower Hessian bound for \(\log f\) yields \(\|\mu_F(m a_x)\|\le |m|L\).
Consequently the mean term of (6) converges in trace norm, dominated on \([a,b]\) by a constant times \(\sum_m m^2 e^{-\pi m^2\sigma^2/b^2}\).

**Order of limits.**
The derivative in (6) gives the full trace integral as a difference of logarithms, bounded by \(\log\theta(b/\sigma)\) for every order.
This also dominates the integral over the retained output window, even if its finite cardinality has no integrable bound.
For each order, strong convergence suffices inside that window.
Taking expectations and then exhausting the output gives (7) by monotone convergence, with zero contribution from the limiting trace class mean term.
The canonical limits over all finite subsets make equivariance of the chosen exhaustions unnecessary.
The finite Gram determinant ratio gives the lower limit for \(J_x(S_x,b)/b\) by inclusion, and the perpendicular bound gives the matching upper limit.
Applying C1414 to \(A/L\) divides both logarithms of squared quantities by two in (8).

**Trace estimates.**
For every finite ordered list the past at the next site contains the preceding past with its site adjoined.
This bounds the total received diagonal by that of \(Q_{\mathcal I}\).
The product lattice bounds and the lower block of the range projection give exactly the minimum in (9), with zero lower block at \(\lambda=0\).
The theta identity in (5) controls both integrable tails in (11).
At \(d>0\) the corrected logarithm has derivative \(2u q(1-q)\) and an integrable lower bound given by its value at \(u=0\).
Injectivity excludes an atom at zero, so monotone convergence proves the lower estimate even at infinite loss.

For (12) the positive spectral subspace below the cutoff lies, after polar decomposition, in the retained input space.
Its injection into the corresponding low subspace of \(|A|\) bounds its trace by \(2D_\lambda/s^2\).
The complementary estimate follows by tracing the spectral inequality against \(W_S\), without a commutation assumption.
In (13), \(Q_S\xi=0\) and compression to \(P_S\) bounds \(W_{S+x}\) there by \(W_S\).
Off the two exceptional events the inverse squared distance and conditioning on the omitted root cost factors \(s^{1/2}/L^2\) and \(s^{1/2}\), respectively.
Integration gives \(4D_\lambda\) from the distance event and \(4D_\lambda\) from (12).
The other terms cost at most \((2+40+40)k\).
Combining the small widths with \(-\mathrm t\log|A|\) adds at most \(D_\lambda+k\log 2\), as required.

**Consequences and limits.**
For one column C2559 places the supremum between \(D/k\) and \(D\) with \(D=2(k\log c-\mathcal P(B))\).
By the lower estimate in (3), a bound on \(\mathcal E_{\lambda_j}(B)\) along one sequence \(\lambda_j\downarrow0\) suffices to bound the score.
Rounding \(c\) up increases the score by at most \(2\log 2\).
C1397 at subgroup order one transfers each test separately to the entire torsion-free class, including kernels, with no prior rank hypothesis.
This leaves the torsion-free bounds in A0006 open.
C1222 forces a positive integrated contribution on some compact interval even for each sufficiently small fixed penalty in its examples.
No single width is thereby singled out.
C1114 forces divergence with torsion, while orthogonal columns give identical conditional covariances under the indicated shifts.

In the stationary case \(T=B^*\) gives \(TT^*+\lambda^2 I=A^*A\) in C2005.
The independent priorities preserve joint stationarity, and each periodic example has a positive lower bound at zero penalty.
The common upper bound limits the positive logarithm to \(2\log c\) for the two types.
Thus the periodic and ergodic losses have the claimed consequences with the expected root trace.
The signs vary with the site, so these examples do not decide the group-ring question.

**Source scope.**
I checked the uses of the listed fixed inputs without re-auditing their full dependency chains.
C2569 identifies the finite Gaussian method of Regev and Stephens-Davidowitz and proves all necessary comparisons locally.
This review did not independently verify the external edition, its locators or the reported search history.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2569 statement](../../claims/Yin_C_A2569_v1.md#statement) | All hypotheses, quantifiers, limits, bounds and consequences. |
| [Finding](#finding) | [C2569 argument](../../claims/Yin_C_A2569_v1.md#argument) | Whole proof, direct interfaces, stationary fields and examples. |
| [Finding](#finding) | [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Omitted-zero convention, class and uniformity questions only. |
| [Finding](#finding) | [C2520 shift](../../claims/Yin_C_A2520_v1.md#the-cost-of-a-shift) | Gaussian overlap and Fourier normalization. |
| [Finding](#finding) | [C1414 distances](../../claims/Yin_C_A1414_v1.md#distances) | Rectangular contraction and summed input trace in (8). |
| [Finding](#finding) | [C1414 trace](../../claims/Yin_C_A1414_v1.md#diagonal-traces-of-closed-paths) | Stationary transport, cyclicity and projection dimensions. |
| [Finding](#finding) | [C2559 statement](../../claims/Yin_C_A2559_v1.md#statement) | Injective one-column score with trace energy. |
| [Finding](#finding) | [C1397 statement](../../claims/Yin_C_A1397_v1.md#statement) | Parts 1–2 at trivial finite subgroup. |
| [Finding](#finding) | [C1222 consequences](../../claims/Yin_C_A1222_v1.md#consequences) | Boundedly invertible torsion-free examples of growing size. |
| [Finding](#finding) | [C1114 statement](../../claims/Yin_C_A1114_v1.md#statement) | Injective scalar with divergent logarithm on a group with torsion. |
| [Finding](#finding) | [C2005 information](../../claims/Yin_C_A2005_v1.md#what-the-capacity-of-an-integer-part-controls) | Comparison to the information observable in (5). |
| [Finding](#finding) | [C2005 distances](../../claims/Yin_C_A2005_v1.md#fixed-displacements-and-periodically-varying-signs) | Expected logarithmic distance with the adjoint substitution. |
| [Finding](#finding) | [C2005 periodic fields](../../claims/Yin_C_A2005_v1.md#keeping-every-absolute-coefficient-fixed) | Fixed absolute coefficients, two types and finite inverse bounds per period. |
| [Finding](#finding) | [C2005 ergodic field](../../claims/Yin_C_A2005_v1.md#one-stationary-field) | Injectivity of both operators and divergent expected negative logarithm. |
