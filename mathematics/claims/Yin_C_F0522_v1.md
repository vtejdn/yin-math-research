---
author: Yin
---

# Recovering all columns when the directions at the centers are spread

<a id="statement"></a>
## A marked graph test with one direction per center

Use disjoint sets of centers and leaves in \([n]\).
On allowed pairs \(i,l\) between them take independent marks with probabilities at most \(b_n/n\), where \(b_n\to\infty,\ b_n\le\log n\).
For each allowed pair prescribe at most \(n^C\) vectors \(c\in\mathbb C^n\) for fixed \(C\ge1\), before drawing marks.
Write \(g=n/(\log n)^A\) for fixed \(A>0\).
Fix \(d\ge1,\ 0<\theta<1,\ \gamma>0,\ 0<\lambda,\xi<1\).
Use the [regular charts and algebraic degree convention](Yin_C_F0492_v1.md#statement).

There are \(\kappa,\eta,\rho>0\) depending only on the fixed constants, with \(\kappa,\eta\) independent of the chart and the degree constant below, such that except with probability at most \(O(e^{-c' n b_n})\) the following implication holds simultaneously.

* Take a disk \(D\) with \(D^+=n^\gamma D\) in the chart, a real number \(t\), functions \(a_i\) for the centers and \(Y_l\) for all \(l\in[n]\), valued in \(\mathbb C^d\).
  These are polynomial expressions of degree at most \(C_1 n\) on one branch for any fixed \(C_1\), with \(\|Y_l\|_D\le e^g\).
  Take \(U\subseteq[n]\) with \(|U|\le n^\xi\).
* On at least \(\theta n b_n\) distinct marked pairs there is a prescribed \(c\) supported on \(U\) with
\[
             \left\|a_i^{\mathsf T}
                   \left(Y_l-\sum_{v\in U}c_vY_v\right)\right\|_{D^+}
                                                         \le e^{-t}.    \tag{1}
\]
  Both disk norms denote suprema.
* Consider the points of \(D\) at which every complex linear functional of norm one on \(\mathbb C^d\) has modulus at most \(e^{-g/2}\) on fewer than \(\kappa n\) of the \(a_i\).

Apart from a set of relative area \(O(n^{-\rho})\) measured against \(D\), the indicated points are covered by \(O(n^{2\lambda})\) families.
For each family there is a fixed set \(J\) of at least \(\eta n\) leaves and a fixed subspace \(V\subseteq\mathbb C^J\) of dimension at most \(n^{\xi+\lambda}\) such that at every point \(z\) of the family
\[
          \operatorname{dist}\big(((Y_l(z))_j)_{l\in J},V\big)
                              \le e^{-t+10g}\qquad(1\le j\le d).        \tag{2}
\]

A single point with no area loss and one family is also allowed.
All tests other than the prescribed menus, graph and law may be chosen after seeing the marks.
The additional hypothesis relative to the [single combination from arbitrary groups](Yin_C_F0501_v1.md#statement) requires the same direction for all the tested changes at a center.
It is intended for [simultaneous recovery](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg), including pairs formed using one rank-one coefficient.

<a id="count"></a>
## A leaf cannot miss one coordinate too often

Set \(\delta=\theta/8\).
First prove the following property with the required failure bound.
At a single point give the centers arbitrary vectors \(v_i\) satisfying the last hypothesis on the directions, and the leaves arbitrary complex linear functionals \(u_l\) of norm one.
Then fewer than \(\delta n b_n\) marked pairs have
\[
                               |u_l(v_i)|\le e^{-2g}.                  \tag{3}
\]
This is simultaneous over all such data.

To see this, use the [constant fraction word estimate](Yin_C_F0498_v1.md#words) for pairs, with \(k=\lceil\delta n b_n\rceil\) draws, and fixed polynomials \(P=|u_l(v_i)|^2,\ Q=e^{-2g}\) in the real and imaginary parts of the vectors and functionals.
Use \(P=1,\ Q=e^{-2g}\) on pairs not in the prescribed graph, so the weak set there is empty for large \(n\).
The argument of that estimate uses only fixed tests per tuple of bounded degree in \(O(n)\) real variables and \(k/n\to\infty\).
In particular its word count works for these pairs with the same proof.
For clarity, one can encode a pair by the first two positions of a triple, ignoring the third, and use the triple estimate with the parameter dimension a fixed multiple of \(n\).
Test (3) implies the strong condition.
Its weak version requires \(|u_l(v_i)|\le e^{50-g}\le e^{-g/2}\).
Thus by choosing \(\kappa\) sufficiently small, at most \(\kappa n^2\) pairs are weak and at most \(e^{-B k}n^{2k}\) ordered words of pairs can be strong at any such witness, for arbitrarily large fixed \(B\) chosen before \(\kappa\).
The estimate counts the union over witnesses.

Restrict to words with distinct pairs.
The probability of all their marks is at most \((b_n/n)^k\), and a violating marked set supplies at least \(k!\) words.
Thus its probability is at most \((e^{1-B}/\delta)^k\), as required.
Also, every set of at most \(\eta n\) leaves is incident to fewer than \(\delta n b_n\) marks for sufficiently small fixed \(\eta\), with the same type of failure bound.
Use exponential Markov with mean at most \(\eta n b_n\) and a union bound over at most \(2^n\) sets.

<a id="bases"></a>
## Uniform control of inverse matrices

Use [sampling of directions](Yin_C_F0499_v1.md#statement) with one direction per center, the same \(A,\gamma\), threshold \(\delta\) and \(\chi>0\) small enough that
\[
                            3\chi(d+1)<\lambda/8 .
\]
Its direction count condition holds eventually since \(b_n\to\infty\).
Restrict the menus to vectors supported on \(U\), using a union over the at most \(2^n\) possible sets.
Use the sampled list, including the scaled standard columns, of size \(N\le n^{3\chi}\).
At each leaf retain columns by that result's test on \(D\), fixing one witnessing coefficient vector for each retained direction there.
Use the zero vector of coefficients for scaled coordinate columns since \(\|Y_l\|_D\le e^g\).
Every retained column \(v\) thus satisfies
\[
                   \|v^{\mathsf T}(Y_l-\sum_{u\in U} c_u Y_u)\|_D
                                                       \le e^{-t+g}.    \tag{4}
\]

Write \(H_l\) for the maximizing basis matrix at \(z\).
At any point of the direction hypothesis outside relative area \(n^{-\chi/2}\), at least \((\theta-\delta)n b_n\) of the pairs in (1) have
\[
                        \|H_l(z)^{-1}a_i(z)\|<\sqrt d\, e^g .
\]
For each leaf with \(\|H_l(z)^{-1}\|>e^{4g}\), use a top right singular functional of its inverse for \(u_l\), and fill in arbitrary unit functionals on other leaves.
Every such passing pair at one of these leaves satisfies (3) with \(v_i=a_i(z)\), because \(\sqrt d e^{-3g}\le e^{-2g}\).
Hence at least \((\theta-2\delta)n b_n\) pairs pass on leaves with \(\|H_l(z)^{-1}\|\le e^{4g}\).
By the incidence bound these leaves number at least \(\eta n\).

<a id="fixed"></a>
## Fixed leaves and bases on small disks

Use the grid of disks of relative radius \(n^{-\lambda}\) and [local oscillation estimate (5)](Yin_C_F0500_v1.md#oscillation) for all nonzero functions among
\[
                         \det H,\qquad \operatorname{adj}H
\]
over ordered matrices of \(d\) columns from the sampled list.
There are at most \(2N^d\le n^{\lambda/8}\), of degree \(O_d(C_1 n)\).
Off relative area \(O(n^{-\lambda/4})\) on \(D\), at each remaining point every such function's norm is at least \(e^{-g}\) times its supremum in the disk of relative radius \(3n^{-\lambda}\) around the point.
In each grid disk meeting the retained points of the direction hypothesis, choose one such point and fix there a set \(J\) of at least \(\eta n\) leaves and their bases \(H_l\) just obtained.
Use only retained points in \(D\) in that grid disk.
For all of them
\[
                              \|H_l(z)^{-1}\|\le e^{6g}
\]
for the fixed bases by comparing adjugate and determinant with the chosen point.
There are \(O(n^{2\lambda})\) families and the two omitted areas give the stated \(\rho>0\).

For each ordered basis tuple of column indices, each position in that tuple and each \(u\in U\), form a vector indexed by \(J\) of the coefficients \(c_u\) in (4) at that position for leaves using that tuple, zero elsewhere.
Their span \(V\) has dimension at most \(d N^d|U|\).
At a fixed point, stack the \(d\) equations (4) on each leaf and multiply by \(H_l(z)^{-\mathsf T}\).
For all leaves with the same tuple the matrix and the functions \(Y_u(z)\) on the pool are common.
Hence every coordinate of the resulting predictions belongs to \(V\).
Their errors have norm at most \(\sqrt{dn}\,e^{-t+7g}\) over the leaves, giving (2).
At a single point make the same construction there without the grid or oscillation estimates.

## Current assessment

[Selected decision](#decision-all-reviewed)

## Assessment history

### Decision all-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-16T03:23 |
| status | open |
| reason | The sampling bound controls retained directions. Spread at the centers then forces bounded inverses at a positive fraction of the leaves by a second uniform word count. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [All coordinates](#statement) | Simultaneous graph tests on a disk or at a single point. |
| argument | [Marked pairs](#count) | Full proof starting with a uniform comparison for one functional at each leaf. |
| support | [Sampled bases](#bases) | Incidence bound and comparison of individual directions with a full basis. |
| support | [Small disks](#fixed) | Uniform inversion and fixed spaces for all coordinates. |
| dependency | [Regular charts and algebraic degree convention](Yin_C_F0492_v1.md#statement) | Charts and degrees. |
| support | [Single combination from arbitrary groups](Yin_C_F0501_v1.md#statement) | Comparison with variable directions. |
| support | [Simultaneous recovery](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Purpose of the test. |
| dependency | [Constant fraction word estimate](Yin_C_F0498_v1.md#words) | Separated word estimate for a small constant fraction. |
| dependency | [Sampling of directions](Yin_C_F0499_v1.md#statement) | Uniform sampling with fixed edge menus. |
| dependency | [Local oscillation estimate (5)](Yin_C_F0500_v1.md#oscillation) | Local oscillation and grid. |

### Decision all-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-16T03:27 |
| status | proved |
| reason | The second count applies to the same direction on every edge of a center. With bounded inverses on enough leaves the sampled coefficients recover all coordinates in one space. The independent inspection confirms the simultaneous estimates. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [All coordinates](#statement) | Simultaneous graph tests on a disk or at a single point. |
| argument | [Marked pairs](#count) | Full proof starting with a uniform comparison for one functional at each leaf. |
| support | [Sampled bases](#bases) | Incidence bound and comparison of individual directions with a full basis. |
| support | [Small disks](#fixed) | Uniform inversion and fixed spaces for all coordinates. |
| dependency | [Regular charts and algebraic degree convention](Yin_C_F0492_v1.md#statement) | Charts and degrees. |
| support | [Single combination from arbitrary groups](Yin_C_F0501_v1.md#statement) | Comparison with variable directions. |
| support | [Simultaneous recovery](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Purpose of the test. |
| dependency | [Constant fraction word estimate](Yin_C_F0498_v1.md#words) | Separated word estimate for a small constant fraction. |
| dependency | [Sampling of directions](Yin_C_F0499_v1.md#statement) | Uniform sampling with fixed edge menus. |
| dependency | [Local oscillation estimate (5)](Yin_C_F0500_v1.md#oscillation) | Local oscillation and grid. |
| review | [Independent review](../audits/reviews/Yin_R_F0526_v1.md#finding) | Full graph implication, probability, dependence of constants, fixed bases, error and dimension, including a single point. |
