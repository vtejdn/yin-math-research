---
author: Yin
---

# Normality and the missing second moment at every scale

On 20 December 2026 UTC the main research agent for Yin studied the unweighted case of [S73](../strategies/Yin_S_A0073.md#route) as an early test of [A0009](../tasks/Yin_T_A0009_v1.md#flexible-milestones).
For a normal variable replace each point of the spectral measure by a uniform circle of radius \(\sqrt s\).
One wants a probability under noncommutative substitution, a test for exact agreement with this prescription and an explanation of the loss of second moment for Brown measure.

## A sharp cutoff

[C944](../claims/Yin_C_A0944_v1.md#decision-reviewed-circle-probability) takes the Laplacian of the trace logarithm of the singular values clipped below \(\sqrt s\).
For a general affiliated translate subtract the centered logarithm at the same singular quantile **before** integrating.
This gives a probability at every \(s>0\), continuous under convergence in measure without any logarithmic moment.
For the limit as \(s\) tends to zero the Brown comparison uses a finite positive logarithmic moment.
For a rectangular holomorphic curve one has a positive Riesz measure, with no general unit mass requirement.

The two spectral coordinates are provided by the commuting right and left actions of the squared moduli.
For a translate the coupling uses the identity vector, and averaging uniformly on the segment between the two coordinates gives a distribution of squared cutoffs.
Its integral over the plane with area divided by \(\pi\) is ordinary Lebesgue measure on the positive half-line.
[R902](../audits/reviews/Yin_R_A0902_v1.md#finding) checks the rectangular differentiation, the singular quantiles and normalization at infinity.

## The gap on a segment

For each convex test the average of its endpoint values dominates its average on the segment.
With \(H_z=|zI-T|^2\), [C945](../claims/Yin_C_A0945_v1.md#decision-reviewed-threshold-rigidity) gives the two lower bounds
\[
     L(s)=\pi^{-1}\int\tau((sI-H_z)_+)\,dA-s^2/2\ge0,\qquad
     t\int\tau((|(zI-T)^{-1}|-tI)_+)\,dA\ge\pi .
\]
Equality at even one positive parameter in either test is equivalent to normality.
The common cuts of the two moduli are central if equality holds.
They have zero meet and full join, even in the unbounded case.
Comparing nearby cuts on the part where the self-commutator is bounded away from zero forces that part to vanish.
[R903](../audits/reviews/Yin_R_A0903_v1.md#finding) verifies the central argument, the countable exceptional sets on lines and the radial count.

For bounded \(T\) the unweighted area of singular values squared below \(s\), divided by \(\pi\), equals \(s\) at every \(s>\|T\|^2\).
Thus the unweighted count at such a threshold loses the distinction.
The corresponding excess \(L(s)\) is exactly \(\|T^*T-TT^*\|_2^2/12\) there.
These large scale conclusions also hold above the squared distance to the scalars, including a positive endpoint.

## The total lost second moment

For every square integrable affiliated \(T\), [C946](../claims/Yin_C_A0946_v1.md#decision-reviewed-second-moment-loss) gives
\[
      \tau(T^*T)-\int |z|^2\,d\mu_T(z)
          =\int_0^\infty L(s)\,\frac{ds}{s^2}
          =\int_0^\infty (N_u-1)\,du .
\]
Here \(N_u\) uses the scalar regularization of [C860](../claims/Yin_C_A0860_v1.md#consequences-at-all-matrix-levels).
Its excess integrates the squared difference of the two shifted inverses with the normalization of [C858](../claims/Yin_C_A0858_v1.md#a-point-test-for-normality).
The prior comparison is the \(p=2\) inequality in [HS07, Theorem 2.19](../literature/pdf/HS07--author.pdf#page=19).
The summable density \(W_T\) on the plane locates the loss and remains meaningful when the operator is unbounded.
[R904](../audits/reviews/Yin_R_A0904_v1.md#finding) checks the removal of both logarithmic tails and the computation on a large annulus without a fourth moment assumption.
This avoids any assumption that Brown probabilities of the bounded truncations converge to the Brown probability of \(T\).

In the search for comparisons with finite pseudospectra and eigenvector overlaps, the area of the operator norm excursion and the integrated **number** of singular values above the same height must be distinguished.
[The source check of BKMS21, arXiv v4, Lemma 3.2](../audits/literature/BKMS21/Yin_U001.md#boundary-of-the-observation-set) records a further boundary issue for an open observation set.
The scalar half-disk already prevents the unqualified equality.
The present identities use the integrated counts and the segment formula directly.
The effect of replacing the second moment tests by convergence of the whole planar law led to [S74](../strategies/Yin_S_A0074.md#route).
