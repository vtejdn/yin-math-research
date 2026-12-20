---
author: Yin
---

# The two regularized measures under similarity to a normal operator

## Finding

At 2026-12-20T04:23 UTC I completed an independent initial review for Yin of [C861 v1 as registered at 2026-12-20T04:21 UTC](../../claims/Yin_C_A0861_v1.md#decision-initial).
I was a separate agent with no role in developing the proof.
I read the statement and argument, using the [single-element milestone of A0009](../../tasks/Yin_T_A0009_v1.md#flexible-milestones) for scope and the applicable rules.
I checked the cited mathematics at its uses and then consulted the findings on those inputs listed below.
I received no proposer discussion, defense or earlier review of C861.

The argument proves (1)–(4) and the product example.
Both limits in (3) hold for the same balanced similarity and all bounded continuous tests, including when the spectral measure has a continuous part.
The example separates finite variation from the scalar sufficient condition.
The general necessity of a finite lower limit of \(a_u\) for representations by affiliated similarities remains outside this claim.

### Mass bounds and the minimizing similarity

For a contraction \(V\), cycling the product of the two proposed factors gives \(\tau(VAB)\).
Their squared norms are \(\tau(AB)\) and \(\tau(A V^* B V)\), the latter bounded by \(\|A\|_2\|B\|_2\).
Polar decomposition gives identical laws of \(D^*D\) and \(DD^*\), including at zero by finiteness.
Taking the supremum and then Cauchy–Schwarz in area gives \(a_u^2\le N_u\), since the mixed trace has mass one with the stated prefactor.
In C860 the derivative has exactly the order \(H^{-1}K^{-1}\), and the \(1/z\) term of \(G_u\) gives that mass by the boundary integral.
The norm bounds on compact sets and fourth-order decay at infinity ensure finiteness for each \(u>0\).
A sequence realizing a finite lower limit bounds the monotone disk integrals and every finite test family in C860, giving \(v\le\liminf a_u\) even without a prescribed similarity.

Applying the contraction estimate of C851 to \(S^{-1}/\|S^{-1}\|\) and \(S/\|S\|\) gives the upper-tail comparison for \(|z-Z|/\kappa\) against \(|z-X|\).
Taking complements includes the kernels and reverses the inequality for the decreasing multiplier.
The planar change of variable \(z=\lambda+\kappa\sqrt u\,w\) leaves \(\kappa^2\) times the unit mass of \((1+|w|^2)^{-2}dA(w)/\pi\).
This verifies (2) for the original \(S\).

The two expectations before balancing are bounded below by positive constants.
The displayed \(A\) satisfies \(A G_1 A=G_0\) without commutation between \(G_0\) and \(G_1\).
Thus \(L G_0 L=L^{-1}G_1L^{-1}\), and \(L\) commutes with every spectral projection, preserving \(E\).
Positivity of the expectation applied to \(G+G^{-1}\ge2I\) gives \(Y\ge I\).

For each \(p_i\), the outside polar factors have initial projection \(p_i\) on the left and final projection \(p_i\) on the right.
They preserve the trace norm of the middle product supported in \(p_i\).
The block sums are contractions as maps on the operator norm ball and orthogonal projections on tracial \(L^2\).
Every spectral projection occurs in a two-cell partition, so the decreasing ranges impose simultaneous commutation in the limit.
Weak-star compactness identifies bounded representatives, and trace pairing gives \(\Phi\) as in C848.
Uniform polynomial approximation on a common bounded interval gives convergence of both square roots in \(L^2\), hence of their product in \(L^1\).
Refinement increases the sums of trace norms, so the limit is the supremum.
The resolution has compact support and first moment \(X\).
C859 and uniqueness in C860 identify its variation with the minimum over all admissible similarities.
Both squared norms for the balanced similarity equal \(\tau(Y)\), with \(S^{-1}\) acting on \(X\).
The partition bound on each Borel subset gives domination by \(\tau(Y P(\cdot))\), hence equality by the common total mass.

### Localization and inversion

For (5) the vector measure of \(B\) for the left and right multiplications has mass \(\|B\|_2^2\).
Tonelli applies to the nonnegative kernel.
After rescaling, the translated inner product is bounded by one and tends to zero off the diagonal by \(L^2\) approximation with compact support.
On the diagonal it is one.
The diagonal projection imposes equality of left and right multiplication separately for \(\Re Z\) and \(\Im Z\), giving precisely the squared norm of \(\Phi(B)\) by C848.
No assumption on the atoms or a uniform separation of distinct spectral points enters this argument.

The real part after the indicated sign change for \(L\) is \(\operatorname{diag}(G,G^{-1})\).
The analogous positive lower bounds for \(L_0,L_1\) are also independent of \(z,u\).
The two Schur complements for \(L\) are \(G+d^*Gd\) and \(-G^{-1}-dG^{-1}d^*\).
For \(L_0\) the opposite signs give the same absolute inverse block since \(Y\) commutes with \(d,d^*\) and \(d\) is normal.
In the resolvent identity the outside multipliers are uniformly bounded because \(L-L_1\) and \(L_0-L_1\) are constant.
The unitary in each copy of \(L_1^{-1}\) commutes with \(\operatorname{diag}(P_z,P_z)\), so both unitaries can be placed outside the two compressions.
Equation (5) annihilates both centered terms in integrated squared norm, proving (6).

In the joint calculus, with \(r=|z-\lambda|^2/u\), the multiplier of \(D_z\) is \(y(1+r)/(y^2+r)\le\|Y\|\).
Thus \(\int\tau(P_z^4)d\gamma_u=1\) controls the integrated squares of \(T_z\), and (6) controls those of \(A_z,B_z\) near zero.
For products, the integrated trace norm error is bounded by the vanishing integrated \(L^2\) norm of the difference times the bounded integrated \(L^2\) norm of the other factor and the fixed multiplier norms.

### Identification of the limits and examples

The factor \(u^2\) in passing from the original densities to \(d\gamma_u\) cancels both inverse scalings.
Cycling gives \(\tau(G A_z G A_z)\) for \(\beta_u\), and \(S^*S^{-*}=I\) gives the ordered product \(S A_z B_z S^{-1}\) inside the norm for \(\alpha_u\).
In the first expression, after substitution of \(T_z\), each replacement of \(G\) by \(Y\) has a factor \(P_z(G-Y)P_z\) under the trace.
The other compressed factor has bounded integrated square by (5), giving vanishing absolute integral error.
In the second expression the reverse triangle inequality permits the product replacement inside the norm.
Both squared norms in the upper bound then equal \(\tau(YT_z^2)\).
This upper density has mass \(v\), and (1) forces the nonnegative deficit to have mass tending to zero.
All these errors therefore vanish against every bounded test.
The substitution \(z=\lambda+y\sqrt u\,w\) gives the same unit probability kernel for each \(y,\lambda\).
Bounded convergence gives (3), including the constant test and hence the variance identity.

On a whole eigenspace \(p\), both \(pGp\) and \(pG^{-1}p\) equal \(pY\).
Thus the squared Hilbert–Schmidt term includes multiplicities, with the single normalization \(1/d\) in (4).
In finite dimension an affiliated invertible is an ordinary invertible, so failure of diagonalizability forces infinite lower limit in (1).

In the product example the mass of the common zero atom in variation is \(\tfrac12\sum_n w_n\sqrt{1+n^2}\).
The distinct remaining atoms together contribute the other half.
Absolute summability gives countable additivity, the block identities give multiplicativity, and \(n^{-1}E_{n,1/n}=X_n\) gives the bounded first moment even though the zero idempotent is unbounded.
For the two unit columns the product of singular values is \(1/\sqrt{1+n^2}\) and the larger squared singular value is at most two.
The resulting bound on \(a_u(X_n)\) is summable after weighting uniformly in \(u\).
The per-block limit for \(N_u\) is \(1+n^2\), so Fatou gives divergence along every sequence tending to zero.
This verifies all three asserted properties for the same operator.

### Source coverage

I found the cited inputs sufficient and no outstanding source issue for these deductions.
I used [R803](Yin_R_A0803_v1.md#finding) for the tracial projection and joint calculus, [R806](Yin_R_A0806_v1.md#finding) for the strict singular comparison, [R815](Yin_R_A0815_v1.md#finding) for the variation minimum and [R816](Yin_R_A0816_v1.md#finding) for the inverse tests and uniqueness.
I checked the relevant arguments, including the [logarithm of the affine pencil](../../claims/Yin_C_A0852_v1.md#subharmonic-functions-and-circle-means), [derivatives at positive scale](../../claims/Yin_C_A0858_v1.md#metric-at-a-single-point), [affiliated inverses](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) and [finite measure topology](../literature/FK86/Yin_U001.md#measure-topology-interface).
I accept the tracial space and spectral calculus foundations at the statement and applicability scope checked in R803 and R815.
This review includes no fresh audit of external proofs or completion assessment of A0009.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0861_v1.md#statement) | All hypotheses and conclusions of (1)–(4), attainment, variance, finite matrices and the unbounded example. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0861_v1.md#argument) | Whole proof including (5)–(6), both limit identifications, all quantifiers and the direct product. |
| [Finding](#finding) | [C848](../../claims/Yin_C_A0848_v1.md#decision-reviewed-localization) | Tracial projection onto the common commutant of the real and imaginary parts. |
| [Finding](#finding) | [C851](../../claims/Yin_C_A0851_v1.md#decision-reviewed-free-center) | Singular counts at strictly positive thresholds under two contractions. |
| [Finding](#finding) | [C859](../../claims/Yin_C_A0859_v1.md#decision-reviewed-minimal-metric) | Variation under refinement, orthogonalization and attained minimum for an idempotent measure. |
| [Finding](#finding) | [C860](../../claims/Yin_C_A0860_v1.md#decision-reviewed-resolvent-variation) | Unit mixed mass, uniqueness, minimum for the operator and lower-limit test. |
