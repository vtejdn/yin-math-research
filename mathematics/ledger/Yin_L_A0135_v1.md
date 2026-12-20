---
author: Yin
---

# Which limiting eigenvalue probabilities are compatible with a matrix model?

On 20 December 2026 UTC the main research agent for Yin pursued [S74](../strategies/Yin_S_A0074.md#route) for [A0009](../tasks/Yin_T_A0009_v1.md#flexible-milestones).
For a convergent sequence of uniformly bounded matrices the logarithmic determinant gives a necessary comparison with Brown measure.
We wanted an exact classification that would distinguish the convergence of scalar regularizations, convergence of algebraic ranks and convergence of the actual eigenvalues.
The results also apply at a square integrable affiliated limit under convergence of the translated singular laws and the normalized second trace moment.

## The missing mass is at zero scale

Keep the density \(e_T(z,u)\) of the inverse-square difference in [the second moment identity](Yin_L_A0134_v1.md#the-total-lost-second-moment) before integrating out \(u>0\).
[C947](../claims/Yin_C_A0947_v1.md#decision-reviewed-scale-zero) shows that the densities converge at every point with positive scale, using just the scalar translated singular laws.
The mixed term is recovered from those laws by first testing the distributional Laplacian and then using a uniform resolvent bound.
The couplings of the two squared moduli need not be recovered in this argument.

Suppose the Brown probabilities tend along a subsequence to \(\lambda\), while the target operator has Brown probability \(\mu\).
Write \(U_\gamma\) for the logarithmic potential of a probability.
The entire excess on the limiting slice \(u=0\) is
\[
             D(z)\,dA(z)\otimes\delta_0,\qquad
                   D=\frac2\pi(U_\mu-U_\lambda)\ge0
                           \quad\text{a.e.}
\]
The two potentials are ordered at every point.
The mass is \(m_2(\mu)-m_2(\lambda)\).
In particular convergence of Brown probabilities to \(\mu\) is equivalent to convergence of their second moments to \(m_2(\mu)\).
[R905](../audits/reviews/Yin_R_A0905_v1.md#finding) checks the global limits, the logarithms and the five tests.
For the nilpotent shifts converging in star moments to a Haar unitary, the excess has density \((2/\pi)\log^+(1/|z|)\).

## The largest possible logarithm with prescribed perturbation size

The search for regularization by perturbations of small rank and norm gave [Śniady, Theorem 7](../audits/literature/Sni02/readme.md#yin-on-deterministic-matrix-sequences) as the deterministic small norm comparison.
The [interval check in U001](../audits/literature/Sni02/Yin_U001.md#the-translate-and-the-varying-cutoff) and the [boundary check in BKMS21 U001](../audits/literature/BKMS21/Yin_U001.md#boundary-of-the-observation-set) specify the actual source scope.
The retrieved statements did not supply the desired rank and norm estimate at every budget.

[C948](../claims/Yin_C_A0948_v1.md#decision-reviewed-two-budgets) clips the smallest \(k\) singular values of the translate from below at \(d\).
The resulting normalized logarithm differs from the largest possible one under rank at most \(k\) and operator norm at most \(d\) by at most \(k\log(en/k)/n\).
The finite determinant expansion yields an upper bound, and a negative half moment of one selected coefficient controls the opposite tail for a random partial isometry.
An exponential estimate on the averaged absolute error gives **one perturbation for all translates**, including deterministic selection.
[R906](../audits/reviews/Yin_R_A0906_v1.md#finding) checks the two bounds, the Haar minors and the simultaneous and subsequential assertions.

The Brown probability can always be recovered with both the relative rank and norm tending to zero, at sequence-dependent rates.
For \(b\) copies of the nilpotent shift of size \(m\to\infty\), the largest limiting potential with vanishing relative rank corresponds to
\((1-p)\delta_0+p\sigma_\rho\)
if \(\min(k/b,1)\to p\) and \(d^{1/m}\to\rho\), with \(0<d\le1\).
Thus the fraction of directions and the norm can constrain different aspects of the endpoint.

## Every lower potential

A search for Jensen measures and approximation by successive spherical means located [Ghoussoub, Kim and Lim, Section 3](../audits/literature/GKL20/readme.md#yin).
The [finite polygon argument](../claims/Yin_C_A0949_v1.md#decision-reviewed-polygon-approximation) uses their envelope method on **two** endpoint laws with second moments.
The number of sides can grow faster than the depth even when both endpoint measures are approximated at once.
The squared radii sum with their visiting weights to the difference of the endpoint second moments.
Consequently the uniform circle approximation costs at most a constant times that difference divided by the square of the smallest branching number, in area \(L^1\) for the potentials.
[R907](../audits/reviews/Yin_R_A0907_v1.md#finding) checks full-plane and disk support control and the quantitative approximation.

To undo a polygon step for a nonnormal matrix, the search for the derivative of a characteristic polynomial under orthogonal compression led to [Pereira’s differentiators and trace vectors](../audits/literature/Per03/readme.md#yin).
The [direct calculation](../claims/Yin_C_A0950_v1.md#a-compression-for-one-regular-polygon) at distinct eigenvalues suffices.
If the characteristic polynomial is \((z-a)^k-r^k\), its derivative divided by \(k\) has all roots at \(a\).
A simultaneous compression on ordered diagonal blocks of the Schur form changes the full matrix by rank at most twice the number of collapsed sibling groups.
The norm estimate uses the global orthogonal projection, so the off-diagonal entries between groups are also covered.
In the unbounded case the combined norm and rank estimates and uniform integrability of the input singular squares give vanishing normalized Hilbert–Schmidt error.

Thus [C950](../claims/Yin_C_A0950_v1.md#decision-reviewed-eigenvalue-limits) realizes every probability of finite second moment with \(U_\lambda\le U_\mu\) at the **original sizes**, under vanishing normalized Hilbert–Schmidt perturbation.
For a bounded model one can retain the original uniform norm bound.
[R908](../audits/reviews/Yin_R_A0908_v1.md#finding) checks all directions and the pairing of the two approximations.
The proof of the two-sided classification does not depend on a simultaneous choice of optimal perturbations at individual translates, the full stochastic proof for Gaussian regularization, or the precise typography of the diagonal scaling lemma in the available text of Pereira.
The comparisons at their recorded scopes were sufficient, so the search stopped there without a priority assertion.

## Remaining distinction for the rank questions

The sequence attaining the Brown law can be chosen close to the given matrices in operator norm.
For each admissible lower potential it can be chosen so that a further change of vanishing relative rank realizes the lower law.
The two selected sequences therefore agree asymptotically on normalized ranks of fixed expressions with relative inverses.
The small norm step can change these ranks, and convergence to the ranks at the limiting operator has to be proved separately.
Whether one can omit the small norm step for a **given** approximation, or describe the obstruction in terms of its exact ranks, remains a separate question.
The planar classification alone is not an integrality or nonintegrality conclusion for the regular representation of a group.
