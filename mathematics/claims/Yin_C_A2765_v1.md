---
author: Yin
---

# One free difference and the number of occupied heights

For A0006 v2 on S49 and S110 we reduce the integral column test of [C2762](Yin_C_A2762_v1.md#integral-tests) to a single extra group label.
We measure just the number of different heights in the input.
Inside one height there is no bound on the number of group labels or on their word lengths.
The thresholds now give a first power of the logarithmic gain at each multiplicity.

## Statement

### A fixed integral comparison

Let \(H\) be any discrete group and \(A\in M_k(\mathbb ZH)\), \(k\ge1\).
Use left convolution and the regular probability trace summed over the matrix diagonals.
Let \(\mathcal P_H(A)\) integrate \(\log\) over strictly positive singular values, omitting zero.
Take an integer \(c\ge\max(1,\|A\|_{\ell^1})\), bounding the total absolute coefficient sum, fixed throughout each uniform comparison.
In \(G=H*\langle u\rangle\) with \(u\) a free infinite cyclic generator use the homomorphism to \(\mathbb Z\) with \(H\) at height zero and \(u\) at height one.

For an integer \(m\ge2\) take two columns \(y,w\in(\mathbb ZG)^k\) with \(y\ne0\).
Use ordinary Euclidean coefficient norms.
Require that the support of \(y\) meet at most \(m-1\) different heights.
Write \(d y=(1-u)y\) entrywise and put
\[
           g_m=\sup_{y,w}\log^+
                    \frac{c\|y\|_2}{
           \big(\|A d y\|_2^2+c^2\|d y-A^* w\|_2^2\big)^{1/2}}.      \tag{1}
\]
For injective \(A\) one may instead omit the residual term and \(w\).
One gets the same supremum by requiring
\[
        y=\sum_{i=0}^{m-2}u^i y_i,\qquad
        w=\sum_{i=0}^{m-1}u^i w_i,\qquad
        y_i,w_i\in(\mathbb Z H_{[m]})^k,\qquad
        H_{[m]}=\langle u^{-i}H u^i:0\le i<m\rangle .                \tag{2}
\]
Thus only the finite interval of conjugates in (2) is needed.

### Bounds

Every denominator in (1) is nonzero and \(g_m<\infty\) for each fixed input and \(m\).
With effective factors depending only on \(k\),
\[
 \boxed{\quad
     1+\operatorname{rk}(A)\log c-\mathcal P_H(A)
         \ \asymp_k\ 1+\sum_{j\ge1} 2^{-j} g_{2^j}
         \ \asymp_k\ 1+\sum_{m\ge2} \frac{g_m}{m^2} .
 \quad}                                                               \tag{3}
\]
In particular these are equivalent tests for both lower bounds on any group or family of groups.
One can use finite sums choosing one pair of integral columns per selected multiplicity.
The free extension preserves torsion-freeness by cyclic reduction.

A gain at least \(\epsilon m\) for a fixed \(\epsilon>0\) at arbitrarily large multiplicities for one input suffices for individual divergence.
For uniform failure it suffices to realize arbitrarily large multiples of \(m\) at fixed \(k,c\).
There is no assertion of a uniform bound even for a fixed \(m\) in (1).

## Argument

### The interval and its one constraint

Write \(\pi=\pi_{\ker A}\), \(X=(A^*A/c^2+\pi)^{1/2}\).
By C2762 (3) this is a real injective contraction with
\[
           -\mathrm t\log X=\operatorname{rk}(A)\log c-\mathcal P_H(A).
\]
Use subgroup inclusion by right coset decomposition.
The term \(\|d y-A^* w\|_2^2\) has infimum \(\|\pi d y\|_2^2\) over all Hilbert columns \(w\), since \((\ker A)^\perp=\overline{\operatorname{ran}A^*}\).
The denominator divided by \(c\) therefore bounds \(\|X d y\|_2\) from above.
This norm is positive for \(y\ne0\), since \(u\) has infinite order.

It follows as in C2762 (4) that \(g_m\) equals the supremum of \(\log^+(\|y\|/\|X d y\|)\) on Hilbert columns subject to the same height condition.
Indeed strict comparisons pass to real and imaginary parts by selecting a nonzero part with no higher squared output to input ratio.
Use real finite approximations for that part within the allowed heights, and for the auxiliary column in the residual, followed by simultaneous rational approximation and clearing of denominators.
For injective \(A\) the residual infimum is zero.

Different runs of consecutive occupied heights have disjoint output heights after \(d\), and \(X\) preserves the heights.
Consequently one run has output to input ratio no larger than that of the whole column.
Shift on the right so it starts at zero and allow zero slots to complete the \(m-1\) inputs.
For these slots write \(y=\sum_{i=0}^{m-2}u^i y_i\) with \(y_i\) over the height kernel.
The output slots of \(d y\) are
\[
               v_i=y_i-y_{i-1}\quad(0\le i<m),\qquad
                          y_{-1}=y_{m-1}=0 .
\]
They satisfy \(\sum_i v_i=0\), and every such list comes from the unique input given by partial sums.
With \(v\) denoting the list, the triangle inequality and Cauchy–Schwarz give
\[
                           \|v\|\le2\|y\|,\qquad
                           \|y\|\le m\|v\| .                         \tag{4}
\]
The output of \(X d y\) has squared norm \(\sum_i\|X_i v_i\|^2\), where \(X_i\) is the copy of \(X\) on \(H_i=u^{-i}H u^i\).

These copies lie over \(H_{[m]}\).
Splitting all slots by right cosets of \(H_{[m]}\) in the height kernel, we can again take one part with no larger ratio and right translate to \(H_{[m]}\).
For the residual one need use only the \(m\) output slots and that same subgroup in each, since \(u^{-i}A^*u^i\) acts separately there.
The approximation argument now gives (2).
By free product normal form the \(H_i\) freely generate their free product.
Indeed between consecutive nontrivial syllables from different \(H_i\) remains a nonzero power of \(u\) in the original group presentation.

### Two thresholds

Put \(p(t)=\mathrm t\mathbf1_{[0,e^{-t}]}(X)\) and let \(P_i\) be the corresponding spectral projection of \(X_i\).
If \(m p(t)>k\), the map summing \(m\) columns has nonzero kernel on the direct sum of the ranges of the \(P_i\).
Indeed the trace of the input projection is \(m p(t)\) while that of the final support is at most \(k\).
Take any nonzero list in that kernel.
Then \(\|X d y\|\le e^{-t}\|v\|\le 2e^{-t}\|y\|\), proving
\[
                        g_m\ge t-\log2\qquad (m p(t)>k).             \tag{5}
\]

For the other direction, in \(\ell^2(H_{[m]})^k\) let \(Q_i\) keep the words starting in a nonidentity syllable of \(H_i\).
These projections have pairwise orthogonal ranges.
Every right coset of \(H_i\) contains exactly one word outside that set, by removing the initial syllable if present.
Thus \((I-Q_i)P_i(I-Q_i)\) on that complement is a direct sum of copies of the numerical identity coefficient of \(P_i\).
Its norm is at most the ordinary trace of that coefficient, namely \(p(t)\).
For \(\xi_i=P_i\xi_i\) this gives
\[
               \|(I-Q_i)\xi_i\|^2\le p(t)\|\xi_i\|^2 .
\]
Hence when \(m p(t)\le1/16\),
\[
 \left\|\sum_i\xi_i\right\|
   \ge\left(\sqrt{1-p(t)}-\sqrt{m p(t)}\right)
                              \left(\sum_i\|\xi_i\|^2\right)^{1/2}
   \ge\tfrac12 \left(\sum_i\|\xi_i\|^2\right)^{1/2}.                  \tag{6}
\]
Here the first term uses the orthogonal ranges of the \(Q_i\), and the second estimates the sum of the discarded parts by Cauchy–Schwarz.

For a zero-sum list \(v\), put \(\xi_i=P_i v_i,\ \eta_i=(I-P_i)v_i\).
Equation (6) and \(\sum_i\xi_i=-\sum_i\eta_i\) give \(\|\xi\|\le 2\sqrt m\|\eta\|\).
So \(\|v\|\le3\sqrt m\|\eta\|\) and
\[
           \|X d y\|\ge e^{-t}\|\eta\|
                             \ge e^{-t}\|y\|/(3m^{3/2}).
\]
In particular
\[
                g_m\le t+\log(3m^{3/2})\qquad (m p(t)\le1/16).       \tag{7}
\]
Since \(X\) is injective, this gives finiteness at each \(m\).

### Summing the gains

Write \(b(v)=\int_0^\infty\mathbf1_{\{p(t)>v\}}\,dt\) for \(v>0\).
It is nonincreasing and finite.
By (5)–(7) and monotonicity of \(p\),
\[
           b(k/m)-\log2\le g_m\le b(1/(16m))+\log(3m^{3/2}).
\]
The lower estimate uses times strictly below \(b(k/m)\) when this is positive, and the upper uses times strictly above \(b(1/(16m))\).
No assumption on atoms is needed.
Set \(D=-\mathrm t\log X=\int_0^k b(v)\,dv\), by spectral integration.
For dyadic \(m\ge2\) use the disjoint interiors of \([k/m,2k/m]\) and separately of \([1/(32m),1/(16m)]\).
They give
\[
     D\le k\sum_{j\ge1}2^{-j} b(k/2^j),\qquad
     \sum_{j\ge1}2^{-j} b(1/(16\cdot2^j))\le32D .
\]
Summing the logarithmic corrections costs an absolute constant by the geometric series.
This proves the first comparison of (3).
The second follows by comparing \(g_m\) with the two endpoint values on each dyadic block by monotonicity, also bounding the relative change in the denominators on that block.
Each supremum can be approached separately in a finite sum.
These comparisons and the bounded correction \(0\le\operatorname{rk}(A)\log c\le k\log c\) give the assertions on both lower bounds.
Rounding \(m\) up to the next dyadic integer proves the two sufficient failure tests.

## Current assessment

[Selected decision](#decision-reviewed-height-count)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T15:27 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The test by one difference and occupied height count, reduction (2), and the two comparisons (3), including kernel removal and failure criteria. |
| argument | [Argument](#argument) | Free product decomposition of the layers, the single linear constraint, two spectral thresholds and the two dyadic integrations. |
| dependency | [C2762](Yin_C_A2762_v1.md#decision-reviewed-depth-gains) | Injective contraction with the kernel filled, (3), and the argument for the integral column tests in (4). |
| support | [C1203](Yin_C_A1203_v1.md#decision-reviewed-integral-frames) | Finite column residual accounting for the projection onto the kernel. |

### Decision reviewed-height-count

| Field | Value |
| --- | --- |
| date | 2026-12-31T15:33 |
| status | proved |
| reason | The fixed interval reduction, kernel correction and two trace thresholds give the claimed uniform comparison, including the case of zero rank. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The test by one difference and occupied height count, reduction (2), and the two comparisons (3), including kernel removal and failure criteria. |
| argument | [Argument](#argument) | Free product decomposition of the layers, the single linear constraint, two spectral thresholds and the two dyadic integrations. |
| dependency | [C2762](Yin_C_A2762_v1.md#decision-reviewed-depth-gains) | Injective contraction with the kernel filled, (3), and the argument for the integral column tests in (4). |
| support | [C1203](Yin_C_A1203_v1.md#decision-reviewed-integral-frames) | Finite column residual accounting for the projection onto the kernel. |
| review | [R2751](../audits/reviews/Yin_R_A2751_v1.md#finding) | Isolated independent review of the full statement and argument, constants and sufficient failure tests. |
