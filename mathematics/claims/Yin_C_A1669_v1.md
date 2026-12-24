---
author: Yin
---
# Exact sampling and the subcritical spectrum of sums from torsion-free abelian free factors

The rank of a scalar sum of positive operators from distinct torsion-free abelian free factors after independent compression depends only on the support traces and the retention probability.
When at least two summands are present, every strictly subcritical compression has a stretched exponential bound on its low spectrum.
At an interior critical probability the compression remains injective but its inverse diagonal is infinite at every retained site.

I obtained these consequences for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S3](../strategies/Yin_S_A0003.md#route) for [A0004](../tasks/Yin_T_A0004_v2.md#contract).

## Statement

Let \(G=*_{i\in I}H_i\) for a nonempty finite or countable family of countable torsion-free abelian groups.
On distinct factors take nonzero positive contractions \(P_i\in\mathcal N(H_i)\) and put
\[
 K=\sum_{i\in I}\alpha_i P_i,\qquad
 \alpha_i>0,\quad\sum_i\alpha_i\le1,\qquad
 p_i=\tau_i(\operatorname{supp}P_i),\quad
 p=\min(1,\sum_i p_i).
\]
Here support is the orthogonal complement of the kernel.
With \(Y_x\) an independent Bernoulli diagonal of retention probability \(x\), let \(A_x=Y_x K Y_x|_{Y_x}\) and use the unnormalized expected trace \(\mathrm t_{Y_x}\) on the corner.
Then for \(0\le x\le1\)
\[
 \mathrm t_{Y_x}\mathbf1_{\{0\}}(A_x)=(x-p)_+,\qquad
 \operatorname{rk}(K^{1/2}Y_x)=\min(x,p).                          \tag{1}
\]
If there are at least two terms and \(0<x<p\), there are \(c,C,\theta>0\) depending on the data and \(x\) such that
\[
 \mathrm t_{Y_x}\mathbf1_{[0,s]}(A_x)\le C\exp(-c s^{-\theta})
                    \quad(0<s\le1).                                \tag{2}
\]
All positive inverse trace moments are then finite.

If \(p<1\), almost surely \(A_p\) is injective and at every selected site \(g\)
\[
          \lim_{s\downarrow0}\langle(A_p+sI)^{-1}
                                     \delta_g,\delta_g\rangle=\infty. \tag{3}
\]
This assertion includes the case of one term.
In that case (2) need not follow from the argument below.

## Argument

### Adding the support traces

A vector in the kernel of the compressed sum is supported on the selected sites and killed by each support projection, by positivity.
Thus the first quantity in (1) is the nullity function of \(\operatorname{supp} K\) in [C1659](Yin_C_A1659_v1.md#statement).
On each factor [C1668](Yin_C_A1668_v1.md#statement) gives \(f_i(x)=(x-p_i)_+\).
For \(0\le v\le1\) its convex conjugate on the unit interval is \(p_i v\).
If the first group of summands already has nullity \((x-a)_+\), combining it with one new factor gives by [C1659 (2)](Yin_C_A1659_v1.md#statement)
\[
             \max_{0\le v\le1}\{(xv-a)_+-p_i v\}
                       =(x-a-p_i)_+ .
\]
Indeed the maximum of this convex function occurs at an endpoint.
A group of summands can be written as its total weight times a positive contraction.
The result on its subgroup also gives the result in the ambient group since the operator decomposes on right cosets with the same Bernoulli marginal on the root coset.
This proves (1) for finite sums by induction.
For an infinite sum the kernel projections on the selected sites decrease along the finite initial sums to the kernel projection for \(A_x\).
Normality gives the same formula.
Subtracting the nullity from \(x\) gives the rank.

### The two spectral regimes

Given \(0<x<p\) and at least two summands, choose a finite subsum with at least two terms and sum of support traces greater than \(x\).
Split these terms into two nonempty groups.
The resulting free factors are torsion-free since every nonidentity element is conjugate to a nonidentity factor element or a cyclically reduced word of length at least two, whose powers have unbounded length.
The threshold of the subsum is strictly above \(x\) by (1).
The free sum conclusion of [C1664](Yin_C_A1664_v1.md#propagation-to-the-spectrum) gives (2) for the subsum.
Adding positive terms cannot increase the dimension of a low spectral subspace.
Indeed its intersection with the strictly higher spectral subspace for the subsum is zero by quadratic forms.
This proves (2) and the moment assertion by integration.

At \(x=p<1\), (1) and faithfulness give injectivity, and the right derivative of the nullity function is one.
By [C1659 (1)](Yin_C_A1659_v1.md#statement), almost surely the root column of \(\operatorname{supp}K\) is in the closed span of the other selected columns.
Application of \(K^{1/2}\) gives the corresponding assertion for \(K^{1/2}\).
Translate and intersect over the countable set of sites.
At each selected site the reciprocal of the shifted diagonal in (3) is the infimum of
\(\|K^{1/2}w\|^2+s\|w\|^2\) over finite vectors on the selected sites with value one at that site.
This follows by Cauchy-Schwarz for \(A_p+sI\), approximating the normalized inverse column by finite vectors.
As \(s\) decreases to zero the infimum tends to the squared distance to the closed span just obtained, proving (3).

## Current assessment

[Selected decision](#decision-reviewed-abelian-free-sums)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T13:31 |
| status | open |
| reason | The free product argument and its endpoint conclusions await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rank at every retention probability for finite and countable free sums, a subcritical spectral bound for at least two terms and critical divergence of the inverse diagonal. |
| argument | [Argument](#argument) | Compute the convex conjugates of the individual curves, combine finitely many factors at a time, use a subcritical finite subsum and at the threshold use the right derivative. |
| dependency | [C1659](Yin_C_A1659_v1.md#decision-reviewed-free-sum-nullity) | Combination of two factors and the right derivative formula. |
| dependency | [C1664](Yin_C_A1664_v1.md#decision-reviewed-spectral-transfer) | Stretched exponential estimate below the threshold on two factors. |
| dependency | [C1668](Yin_C_A1668_v1.md#decision-reviewed-abelian-sampling) | Exact nullity on each abelian factor. |

### Decision reviewed-abelian-free-sums

| Field | Value |
| --- | --- |
| date | 2026-12-24T13:35 |
| status | proved |
| reason | I accept the proof after independent inspection of the grouping, including weight normalization, the countable limit and the distinction between the critical kernel and the inverse diagonal. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rank at every retention probability for finite and countable free sums, a subcritical spectral bound for at least two terms and critical divergence of the inverse diagonal. |
| argument | [Argument](#argument) | Compute the convex conjugates of the individual curves, combine finitely many factors at a time, use a subcritical finite subsum and at the threshold use the right derivative. |
| dependency | [C1659](Yin_C_A1659_v1.md#decision-reviewed-free-sum-nullity) | Combination of two factors and the right derivative formula. |
| dependency | [C1664](Yin_C_A1664_v1.md#decision-reviewed-spectral-transfer) | Stretched exponential estimate below the threshold on two factors. |
| dependency | [C1668](Yin_C_A1668_v1.md#decision-reviewed-abelian-sampling) | Exact nullity on each abelian factor. |
| review | [R1629](../audits/reviews/Yin_R_A1629_v1.md#finding) | Rank, spectral estimates and the endpoint, including normalization to the two factor conventions. |
