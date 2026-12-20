---
author: Yin
---

# Eigenvalue prescriptions in the logarithmic class

Without a second moment, the integral of the difference of the logarithmic potentials over the plane can be infinite.
The order still determines which eigenvalue limits are possible.
The construction needs a different control of the largest Schur blocks and of the values inserted along the trees.

## Statement

Let \(n_j\to\infty\), \(A_j\in M_{n_j}(\mathbb C)\), and let \(T\) be an affiliated operator with \(\ell(T)=\tau\log(I+|T|)<\infty\) in a von Neumann algebra with a faithful normal tracial state.
Use normalized matrix traces in \(\ell\).
Assume weak convergence of the singular laws of \(zI-A_j\) to those of \(zI-T\) for area almost every \(z\), with \(\ell(A_j)\to\ell(T)\).

For any Borel probability \(\lambda\) on the plane the following conditions are equivalent.

1. \(\int\log^+|w|\,d\lambda(w)<\infty\) and \(U_\lambda\le U_{\mu_T}\) everywhere, using logarithmic potentials and Brown probability.
2. There are deterministic \(B_j\) of the original sizes with \(\ell(B_j-A_j)\to0\) and empirical eigenvalue probabilities tending weakly to \(\lambda\).
3. There are such \(B_j\) also satisfying \(\operatorname{rank}(B_j-A_j)/n_j\to0\).

In condition 2 the empirical eigenvalue probabilities converge also in the moment \(J(\lambda)=\int\log(1+|w|^2)\,d\lambda(w)\).
In condition 3 one may preserve the original limiting upper bound on the operator norms if finite.

The logarithmic restriction on the changes in condition 3 has content.
For cyclic unitaries, if it is dropped while vanishing relative rank is kept, a circle of any prescribed radius \(b>1\) also occurs and violates condition 1.

## Argument

### Necessity

[C952](Yin_C_A0952_v1.md#statement) gives preservation of the translated laws and of the input logarithmic test under condition 2, the positive logarithmic moment on the limiting eigenvalues and the order everywhere.
It also gives convergence in \(J\).
Condition 3 immediately implies condition 2.
In the last example replace the closing entry of the size \(n\) cyclic shift by \(b^n\).
The rank of the change is one, its \(\ell\) tends to \(\log b\), and the characteristic polynomial is \(z^n-b^n\).
The resulting limiting potential at zero is \(\log b>0\), whereas the original Brown limit is uniform on the unit circle, with potential zero there.

### A logarithmic version of the polygon approximation

Let \(\lambda_0,\mu_0\) be any pair as in condition 1 with \(\mu_0\) in place of \(\mu_T\).
We need the approximation by finite mixtures of trees in [C949](Yin_C_A0949_v1.md#two-endpoint-laws), now with the single moment \(\log^+|x|\) in place of \(|x|^2\).
We can also require the vanishing of
\[
          \max_{\rm trees}\frac{d}{k}\big(1+\log(1+M)\big),
                     \qquad M=\max_{\rm vertices\ in\ the\ tree}|a|. \tag{1}
\]
As before \(d\) is the depth and each internal node has \(k\) children, uniform on a regular polygon about the node with a radius allowed to vary.

First we justify the subharmonic comparison needed for separation.
Let \(q\) be subharmonic on the plane with \(q-b\log^+|z|\) bounded, \(b\ge0\).
Then
\[
                            \int q\,d\lambda_0\le\int q\,d\mu_0.   \tag{2}
\]
We give the potential argument to justify the behavior at infinity.
It suffices to treat a smooth \(q\) by nonnegative radial mollification.
The mollifications converge pointwise by the submean inequality and upper semicontinuity.
For radii at most one the remainders after subtracting \(b\log^+|z|\) have a common bound by the bounded change of this last function on unit disks.

Put \(\rho=\Delta q/(2\pi)\), as a measure.
By the [annular formula for circular means](Yin_C_A0852_v1.md#subharmonic-functions-and-circle-means), its mass is \(b\).
Indeed the increment of the mean between radii one and \(R\), divided by \(\log R\), tends to both the total mass and \(b\).
Also
\[
             \int_1^R \big(b-\rho(\{|z|<r\})\big)\frac{dr}{r}
\]
stays bounded by the same growth hypothesis, so \(\int\log^+|z|\,d\rho<\infty\).
Thus \(U_\rho\) is defined and finite everywhere by the locally bounded smooth density and the tail bound.
It is continuous, by truncating the local logarithmic singularity.
Its distributional Laplacian equals \(2\pi\rho\).
The difference \(q-U_\rho\) is harmonic and bounded below, since \(U_\rho(z)\le b\log(1+|z|)+\int\log(1+|w|)\,d\rho(w)\).
It is constant.
For instance smooth the continuous difference once more to obtain smooth harmonic functions with a common lower bound, constant by the harmonic Liouville theorem, and let the smoothing radius decrease.
The harmonic assertion also follows from this argument.
The positive parts of the logarithmic kernels are integrable against both product measures.
The negative parts are then integrable by the representation \(U_\rho=q-\text{constant}\) and the finite integrals of \(q\).
Integrating the potential order against \(\rho\) and using Fubini proves (2).

Now use the [endpoint separation in C949](Yin_C_A0949_v1.md#the-spherical-mean-argument-with-a-bound-on-the-depth-cost).
Fix \(\delta>0\) and require the bound in (1) at most \(\delta\), with \(k\ge\max(3,1/\delta)\).
Take compactly supported continuous tests, constants and \(\log^+|x|\).
If the pair were outside the closure, there would be separating tests \(f,g\) with
\[
          \int f\,d\lambda_0+\int g\,d\mu_0
                      <\inf_{\rm trees}\{f(a_0)+\mathbb E g(a_d)\}.
\]
Write \(g=b\log^+|x|+h\) with \(h\) bounded continuous.
A single step at the origin with arbitrarily large fixed radius and then sufficiently many sides gives \(b\ge0\).

For a radius bound \(L<\infty\), iterate from \(g\) the infimum of circle averages over \(0\le r\le L\), denoting the result at step \(d\) by \(g_{d,L}\).
As in [the angle discretization in C949](Yin_C_A0949_v1.md#keeping-the-branching-number-large), at fixed root \(x\), depth \(d\) and \(L\) one may take \(k\to\infty\) before changing any of these parameters.
All vertices lie within radius \(|x|+dL\), so (1) causes no restriction in that limit.
The infimum on the right is at most \(f(x)+g_{d,L}(x)\).
Each finite iteration is continuous by minimization over a fixed compact interval.
Increasing \(L\) gives the unrestricted iterate \(g_d\) in the limit.
For the latter assertion, induct on \(d\), use the inequality at each fixed radius and pass to the limit in its circle average.
The iterates decrease with \(L\) and are bounded below by \(b\log^+|x|+\inf h\) by subharmonicity of \(\log^+|x|\).
They are bounded above by \(g\) by taking radius zero.

The decreasing limit \(g_\infty\) of the unrestricted iterations is upper semicontinuous and satisfies the submean inequality at every radius, as in C949.
It differs from \(b\log^+|x|\) by a bounded amount.
Apply (2) to this limit and use \(g_\infty\le g\).
Integrating the upper bound \(f(x)+g_\infty(x)\) for the right side against \(\lambda_0\) contradicts strict separation.
The countable tests and slow rounding of C949 and [C950](Yin_C_A0950_v1.md#preparing-the-endpoint-lists-at-the-given-sizes) therefore give the requested approximation, with \(\delta\downarrow0\).
Logarithmic moment bounds imply tightness, and for each fixed mixture the rounding concerns only finitely many labels.
Convergence in the logarithmic moment and weak convergence imply uniform integrability of the logarithms as in [C952](Yin_C_A0952_v1.md#logarithmic-tails-on-both-laws).

### Changing the first grouping

Assume condition 1.
For a finite limiting upper bound on the operator norms, the singular limit at zero is bounded by the same number by [C952](Yin_C_A0952_v1.md#logarithmic-tails-on-both-laws) and faithfulness.
The Brown probability has bounded support by [C944](Yin_C_A0944_v1.md#the-two-classical-limits), and the ordered probability is supported on the same closed bounding disk by circular means, using only the positive logarithm.
The normalized second trace moments converge by the common bound.
Apply [C951](Yin_C_A0951_v1.md#decision-reviewed-original-rank-class), using \(\ell(X)\le\|X\|_2\).

In general start with the matrices \(X_j\) in [C952 (4)](Yin_C_A0952_v1.md#matrix-inputs).
Their empirical eigenvalue probabilities converge to \(\mu_T\) also in \(J\).
Both the log singular values clipped below one and the analogous log eigenvalue moduli are uniformly integrable.
The [atomic cancellation in C951](Yin_C_A0951_v1.md#atoms-that-do-not-have-to-move) uses only the finite positive logarithmic moments.
Leave the atomic part inactive, using frequencies tending to its weights with convergence of the logarithmic moment, and apply the preceding tree approximation to the remaining pair after normalization, if any.
For equality of the two laws just take \(X_j\).

The eigenvalue list of \(X_j\) and the combined inactive and terminal list can be matched with distances tending to zero in probability, by matching in finitely many small cells with null boundaries and discarding the tails by tightness.
The forest part of the assigned original eigenvalues therefore has a nonatomic weak limit with total mass the fraction in the forest.
In particular the disk bound and separation grouping in [C951](Yin_C_A0951_v1.md#first-grouping-by-separation) still hold.

For groups of length \(h\) take the operator norm threshold \(M_h=\exp(h^3)\) in the [separated assignment](Yin_C_A0951_v1.md#assigning-a-nearby-list-inside-a-separated-block).
Fix \(h\) first, choose a positive matching tolerance making the rank-one changes have norm at most \(1/h\), and set aside the positions exceeding that tolerance and the ungrouped positions exactly as in C951.
To control the blocks of high norm, take left and right unit singular vectors for the maximum singular value of each such diagonal block.
The compression between these two orthonormal lists is upper triangular, with those norms on the diagonal, by the ordering in the Schur form.
If there are \(m\) such blocks,
\[
                 M_h^m\le \prod_{i=1}^m s_i(X_j)
                              \le\exp\big(n_j\ell(X_j)\big)
\]
in decreasing singular order, by comparing the absolute determinant of the compression with the product of the largest singular values.
Indeed contraction on either side cannot increase a singular value by the dimension characterization of [C944](Yin_C_A0944_v1.md#removing-boundedness).
Thus the fraction of positions in these blocks is at most \(\ell(X_j)/h^2\).
A sufficiently slow choice \(h\to\infty\) makes the entire exceptional fraction tend to zero.
The retained block changes together have norm at most \(1/h\) and relative rank at most \(1/h\).

Delete the exceptional rows and columns and restore their corresponding terminal scalars as in C951.
This costs vanishing relative rank and vanishing \(\ell\).
To check the latter, for any sequence with uniformly integrable singular logarithms, multiplication on either side by an orthogonal projection of vanishing relative rank has \(\ell\) tending to zero.
Indeed the result has at most that fraction of nonzero singular values, each bounded by the corresponding original one.
The retained small norm change preserves this property by C952, and the logarithmic cost of inserting the exceptional terminal values tends to zero by uniform integrability on the terminal list.
For adding a fixed number of negligible errors use
\[
                        \ell(A+B)\le 2\ell(A)+2\ell(B)
\]
by integrating the singular count estimate for a sum from C952, or by comparing the two tails at half the height.
Thus the resulting \(Y_j\) has \(\ell(Y_j-A_j)\to0\), vanishing relative rank difference and singular laws satisfying the original convergence and logarithmic condition.

### The cost of the second grouping

Use the [global orthogonal compression on each stage](Yin_C_A0950_v1.md#performing-every-collapse-on-the-same-matrix) in a new Schur ordering for \(Y_j\), leaving the inactive diagonal block alone.
If a step changes \(X\) to \(QXQ+\sum_i a_iP_i\) there, the logarithmic cost of the result is at most
\[
                          \ell(X)+n_j^{-1}\sum_i\log(1+|a_i|)
\]
by orthogonality and the singular bound for contractions.
For each tree with \(N\) positions, at most \(N/k\) scalar values are restored at each of its \(d\) stages.
Thus (1) gives a total addition \(o(1)\) after normalization by \(n_j\) and summation over trees, along with a vanishing relative rank cost.
For the resulting \(B_j\), the rank comparison gives the same weak singular limits as \(Y_j\), and
\(\limsup\ell(B_j)\le\lim\ell(Y_j)=\ell(T)\).
Truncating the logarithm gives the reverse lower bound.
This implies uniform integrability of the singular logarithms of \(B_j\) as well.
On the initial support of \(B_j-Y_j\), both operators then have vanishing logarithmic cost by the small projection observation.
On its complement they coincide.
Hence \(\ell(B_j-Y_j)\to0\) and \(\ell(B_j-A_j)\to0\).
The final lists are the roots and inactive eigenvalues, giving the required limit \(\lambda\).
All changes take place on the original sizes and are conjugated back as in C951.

## Current assessment

[Selected decision](#decision-reviewed-log-prescription)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T13:31 |
| status | open |
| reason | Identify whether the two groupings still permit spectral prescriptions without second moments on the original matrix sequence. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The three equivalent conditions in the logarithmic class, convergence of the logarithmic moment, the bounded norm specialization and the unqualified rank counterexample. |
| argument | [Argument](#argument) | Growth and potential representation of a subharmonic minorant, finite radius approximation, logarithmic tree cost, rank-one changes in separated Schur blocks, compressed determinants and the final two tail estimates. |
| dependency | [C952](Yin_C_A0952_v1.md#statement) | Logarithmic tails and order, small changes and selection with vanishing relative rank and norm. |
| dependency | [C949](Yin_C_A0949_v1.md#decision-reviewed-polygon-approximation) | Endpoint separation and finite angle recursion at fixed depth, with the growth and moment adaptations in this claim. |
| dependency | [C950](Yin_C_A0950_v1.md#decision-reviewed-eigenvalue-limits) | Finite size rounding, matched eigenvalue lists and simultaneous compression. |
| dependency | [C951](Yin_C_A0951_v1.md#decision-reviewed-original-rank-class) | Atomic cancellation, quantitative rank-one placement and both groupings. |
| dependency | [C944](Yin_C_A0944_v1.md#decision-reviewed-circle-probability) | Singular cuts and the support of the Brown probability in the bounded case. |
| dependency | [C852](Yin_C_A0852_v1.md#subharmonic-functions-and-circle-means) | Circular means, logarithmic potentials and Riesz masses. |

### Decision reviewed-log-prescription

| Field | Value |
| --- | --- |
| date | 2026-12-20T13:38 |
| status | proved |
| reason | Logarithmic growth suffices for the subharmonic comparison. A determinant of compressed Schur blocks replaces the high norm square estimate, so the two groupings preserve the required logarithmic moment. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The three equivalent conditions in the logarithmic class, convergence of the logarithmic moment, the bounded norm specialization and the unqualified rank counterexample. |
| argument | [Argument](#argument) | Growth and potential representation of a subharmonic minorant, finite radius approximation, logarithmic tree cost, rank-one changes in separated Schur blocks, compressed determinants and the final two tail estimates. |
| dependency | [C952](Yin_C_A0952_v1.md#statement) | Logarithmic tails and order, small changes and selection with vanishing relative rank and norm. |
| dependency | [C949](Yin_C_A0949_v1.md#decision-reviewed-polygon-approximation) | Endpoint separation and finite angle recursion at fixed depth, with the growth and moment adaptations in this claim. |
| dependency | [C950](Yin_C_A0950_v1.md#decision-reviewed-eigenvalue-limits) | Finite size rounding, matched eigenvalue lists and simultaneous compression. |
| dependency | [C951](Yin_C_A0951_v1.md#decision-reviewed-original-rank-class) | Atomic cancellation, quantitative rank-one placement and both groupings. |
| dependency | [C944](Yin_C_A0944_v1.md#decision-reviewed-circle-probability) | Singular cuts and the support of the Brown probability in the bounded case. |
| dependency | [C852](Yin_C_A0852_v1.md#subharmonic-functions-and-circle-means) | Circular means, logarithmic potentials and Riesz masses. |
| dependency | [ABR01, Theorem 3.1](../audits/literature/ABR01/readme.md#yin) | An entire harmonic function bounded below is constant by a constant shift and the theorem in dimension two. |
| review | [R911](../audits/reviews/Yin_R_A0911_v1.md#finding) | The full equivalence including both logarithmic estimates, the case of bounded input norms and the rank-only counterexample. R911 checked the one-sided Liouville input. |
