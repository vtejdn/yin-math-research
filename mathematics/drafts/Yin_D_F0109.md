---
author: Yin
---

# Testing directions of change when the angle depends on the pair

<a id="scope"></a>
## Three-point supports with no dense family of parallel differences

For [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) the [two-drive comparison](../claims/Yin_C_F0713_v1.md#statement) tests the two normalized directions at the primary center.
Here is a test of the distinction from [one common direction on a positive proportion](../claims/Yin_C_F0712_v1.md#statement), and a separate test where the first comparison also lacks its hypotheses.
These are working arguments.

Use the [three-point construction](../claims/Yin_C_F0712_v1.md#example) for the first letter with the same two positive coefficients \(\alpha=e^{-n^2}\) and \(\beta=\sqrt{1-\alpha^2}\), now imposing (5) there at **every** quadruple \(i<j<l<r\).
There is no prescribed cross cut.
Use zero diagonals, an independent skew symmetric second letter and the realization with the two repeated blocks and \(Q=x_2\) there.
For the first letter the real normalized pairs have covariance \(I_2/n\), with bounded raw components, so they meet the entry hypotheses of the two-drive test.
The two opposite scalar factors of the numerator away from the last channel include a nonconstant type on which only this letter is active.
In particular a common-direction test on one marked letter per type has to use this letter.

At each size choose the rotations before the coefficients \(\alpha,\beta\) are applied to the two coordinates, with each angle fixed before sampling.
As in that example every last edge of a quadruple has only finitely many forbidden angles, since the nonzero scaling induces a bijection on lines.
Denote by \(G\) any set of upper positions at which, after one common diagonal gauge, a difference of two support points lies along a single line common to the set.
Use the directed graph from smaller to larger index as a bipartite graph on two copies of \([n]\).
Two rows cannot share two columns in \(G\).
Indeed the row indices must precede both columns, and the four directions would violate the excluded equation because the phases of the gauge cancel.
Let \(d_l\) be the number of rows at column \(l\) and \(m=|G|\).
It follows that
\[
             \frac{m^2}{n}-m
              \le\sum_l d_l(d_l-1)\le n(n-1).
\]
Thus \(m=O(n^{3/2})\) uniformly over gauges and lines.
This rules out a fixed positive proportion.
The argument only uses the supports of the actual upper entries.
Any alternative representation with positive conditional variance along a common direction with nonzero physical image would exhibit just such a line on its admissible pairs.
The [distance to product laws](../claims/Yin_C_F0711_v1.md#example) is also unaffected by these changes of angle.

<a id="line"></a>
## A rank-one covariance at the same physical size of the real part

Instead take a single fair sign \(\xi_{il}\) at each upper position of the changing letter, independently, and let
\[
       W_{il}=(\alpha+{\rm i}\beta)\xi_{il}/\sqrt n,\qquad i<l.
\]
Use the Hermitian reflection and zero diagonal again.
The two normalized real components of this upper vector coincide.
The paired direction bound (4) of [the primary record construction](../claims/Yin_C_F0713_v1.md#records) then fails on every row in these coordinates.

There is also no deterministic common diagonal gauge producing a representation of this letter satisfying the component hypotheses of the two-drive test.
In fact if both coefficients are nonzero, the map to the entry plane from the two real components is injective.
A centered two-point law in its image has real covariance of rank one in these coordinates, contradicting (1) at every position.
With a single nonzero coefficient the support line after the gauge must be real or purely imaginary on every edge, with the same line throughout a size.
Writing \(\theta=\arg(\alpha+{\rm i}\beta)\) and \(\psi_i\) for the gauge angles would give \(\theta+\psi_i-\psi_l=d\bmod\pi\) for all \(i<l\), with \(d=0\) or \(\pi/2\).
Adding the equalities for \(i<j\) and \(j<l\) and subtracting the one for \(i<l\) gives \(\theta=d\bmod\pi\), impossible.

The [triangular combination test](../claims/Yin_C_F0714_v1.md#statement) concerns general auxiliary coefficients.
For the actual scalar letter the two signed components enter the physical channels as real multiples of the same matrix on the forward orientation.
Their reflected signs differ on the reverse orientation.
It remains to check whether the particular products needed between these channels admit a recovery bound in this last example.
A failure for arbitrary auxiliary coefficients alone does not answer this question.

<a id="triangular"></a>
## The spectra of the two tests can be treated separately

The distinction between the two methods above does not by itself separate the spectral limits.
In fact the [particular output](../claims/Yin_C_F0709_v1.md#example) is upper triangular in the channel index even on singular sizes.
Its diagonal has \(r\) copies of \(W_1\), \(r-1\) copies of \(-W_1\) and one copy of \(-W_1-W_2^\dagger\).
All three are selfadjoint.
The determinant of a finite upper triangular block matrix is the product of those of the diagonal blocks, including at a spectral shift.
Thus [selfadjoint spectral convergence](../claims/Yin_C_F0477_v1.md#arrays) gives almost sure weak convergence of these probabilities under every coupling to
\[
  \frac{r}{2r}\mu_{s_1}+\frac{r-1}{2r}\mu_{-s_1}
                            +\frac1{2r}\mu_{-s_1-s_2^{-1}} .
\]
The three measures here are the spectral laws in the free model.

One can identify this mixture without an extra formula for affiliated triangular determinants.
Use the same realization on independent real symmetric letters with fair strict upper signs scaled by \(1/\sqrt n\) and zero diagonal.
Its free evaluation is unchanged.
The preceding selfadjoint argument gives the same deterministic limit there, while [the finite diagonal theorem](../claims/Yin_C_F0703_v2.md#statement) with positive signs and zero corrections gives weak convergence in probability to the Brown measure.
Uniqueness of the limit in probability identifies the two.
This reasoning applies to any fixed realization with freely injective denominator whose Moore–Penrose output has a fixed upper triangular block decomposition with selfadjoint diagonal expressions on every Hermitian tuple.
Thus the two examples above distinguish observation methods even though their spectral limits follow from the same argument.
For an obstruction to spectral convergence one should retain an actual nonnormal diagonal block after finite triangular decomposition on the singular samples.
