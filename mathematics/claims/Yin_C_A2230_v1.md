---
author: Yin
---

# A sharp threshold for differences of the height coefficients on the original group

A delegated strategy researcher for Yin on 29 December 2026 UTC proposed cycling right translations on the graph of [C2210](Yin_C_A2210_v1.md#an-exact-example-for-every-square-matrix) and supplied the critical tail argument and smooth model.
I extended the estimate to arbitrary lists of group elements and obtained the sharp order of the finite-scale error already on integral graph equations.
This is a test on the original group for [A0006](../tasks/Yin_T_A0006_v2.md#contract) and the associated rank questions.
The generators and the matrix need no change for the upper estimate.

## Statement

### Displacements

Let \(J\) be a countable group and \(S\) any positive contraction of size \(k\) over \(LJ\).
Use the summed trace \(\mathrm t\).
Write
\[
  R_n=\tfrac14 (I-S)^2 S^{n-1},\qquad H_j=\{2^j,\ldots,2^{j+1}-1\},
   \quad j\ge1 .
\]
For \(S=T^2\), \(T=(I-A^*A)(I+A^*A)^{-1}\), these are \(R_n=V_n^*V_n\), where \(V_n\) is the lower left block of the kernel projection at height \(n\) in C2210 (2).
Define for group elements \(h_n\)
\[
 \begin{split}
   A_j&=\sum_{n\in H_j} n\log_2 n\, R_n,\\
   D_j&=\sum_{n\in H_j} n\log_2 n\,
                        \mathrm t((1-h_n)^* R_n(1-h_n)).
 \end{split}
\]
Take nondecreasing positive integers \(M_j\).
For each dyadic integer \(N=1,2,4,\dots\) choose a list of \(m_N=\min(M_N,2^N)\) distinct elements of \(J\), whenever such lists exist.
Use the same list throughout \(N\le j<2N\).
On \(H_j\) cycle through the list in order, restarting at the first element.
For example one may take the powers \(1,\ldots,m_N\) of any infinite order element, with the cyclic subgroup allowed to change at every \(N\).

There is an absolute \(C\) such that, for every \(L\ge1\),
\[
 \begin{split}
 D_j&\le4\mathrm t(A_j),\\
 \sum_{j=1}^L\mathrm t(A_j)
    &\le 48\sum_{j=1}^L D_j+Ck\left(1+\sum_{j=1}^L\frac1{M_j}\right).
                                                                    \tag{1}
 \end{split}
\]
The bound at each finite cutoff needs the lists only up to that cutoff.

When \(\sum_j 1/M_j<\infty\), on nontrivial torsion-free bases one may test both logarithmic bounds of A0006 by upper bounds for \(\sum_j D_j\) on integral square inputs \(A\).
This holds for any choice of lists or by taking their infimum, including under the restriction to powers.
Uniformity is at fixed matrix size and total absolute coefficient bound for a fixed sequence \(M_j\).
For example \(M_j=\lceil j(\log(2+j))^{1+\epsilon}\rceil\) works for every \(\epsilon>0\).

For \(M_j=\lceil j^\beta\rceil\), \(0<\beta\le1\), one still has
\[
    \mathrm t(S^{2^L}\mathbf1_{[0,1)}(S))\le
           C_\beta L^{-\beta}\Big(k+\sum_{j\ge1}D_j\Big).             \tag{2}
\]
Already the finiteness of the right-hand factor in parentheses for **some** such lists for each injective positive integral Gram input on each nontrivial torsion-free base implies [A0001](../tasks/Yin_T_A0001_v1.md#contract) when \(\beta>1-10^{-9}\).
On finitely presented torsion-free bases it implies [A0004](../tasks/Yin_T_A0004_v2.md#contract).
The general implication includes universal deletion in [A0003](../tasks/Yin_T_A0003_v3.md#contract).

### Sharpness on one cyclic group

Let \(J=\langle g\rangle\cong\mathbb Z\), \(k=1\).
In this paragraph allow all choices \(h_n=g^{d_n}\) with \(|d_n|\le M_j\) at \(n\in H_j\), without any cycling rule.
Use the pointwise supremum in the Fourier variable \(\theta\) **before** integration, replacing the squared difference multiplier by
\[
                       \max_{|d|\le M_j}|1-e^{id\theta}|^2 .
\]
Denote the corresponding sum at level \(j\) by \(D_j^+\).

For any fixed \(B>0\) the supremum of
\[
                    \sum_{j=1}^L(\mathrm t(A_j)-B D_j^+)             \tag{3}
\]
over graphs of strictly positive rational Laurent polynomials \(A\) is at least \(c_B\sum_{j=1}^L 1/M_j-C_B\) for constants \(c_B>0,C_B<\infty\).
For \(B\ge48\) this matches the order of the possible error in (1) when that series diverges.
Furthermore if \(\sum_j1/M_j=\infty\), there is a sequence of such graphs with \(\sum_j \mathrm t(A_j)\) unbounded and \(\sum_j D_j^+\) uniformly bounded, now summing over **all** heights.
These are kernel projections of integral rows of width one on \(\mathbb Z^2\) by clearing the denominator in the graph equations.

In the same divergent case a single injective convolution \(A\) on \(\mathbb Z\) with smooth nonnegative Fourier multiplier on the circle has \(\sum_j\mathrm t(A_j)=\infty\) with \(\sum_j D_j^+<\infty\).
Its law has no atoms and its Fourier coefficients are summable with every polynomial weight.
These obstructions concern a uniform additive constant independent of the graph coefficients, or a single smooth input.
The sequence of integral rows allows growing coefficient sums, and gives no conclusion against either bound for integral \(A\) in A0006.

## Argument

### Upper bounds

The operators \(R_n\) are decreasing and \(\sum_{n\ge1} nR_n\le I/4\) by the geometric series.
For the list of length \(m=m_N\) let \(F\) be the arithmetic mean of its left translations and let \(e_N\) be the spectral projection of \(\operatorname{Re}F\) above \(1/2\), repeated in each coordinate.
By orthogonality the scalar squared Hilbert norm of \(F\) is \(1/m\), so \(\mathrm t(e_N)\le4k/m\).
The full list average of \((1-h)(1-h)^*\) is \(2(I-\operatorname{Re}F)\ge I-e_N\).
Since \(2^j\ge m\), the completed cycles cover at least half the block.
Dropping the rest, then using monotonicity inside the trace gives
\[
           D_j\ge\tfrac12 j4^j\,\mathrm t(R_{2^{j+1}}(I-e_N)).
\]
There is no commutation hypothesis on the selected elements.
On the other hand
\(A_{j+1}\le8(j+2)4^j R_{2^{j+1}}\le24j4^jR_{2^{j+1}}\).
Thus
\[
       \mathrm t(A_{j+1})\le48D_j+\mathrm t(e_N A_{j+1}),\qquad
       \sum_{N\le j<2N}\mathrm t(e_N A_{j+1})
                      \le (2N+1)k/m_N.                              \tag{4}
\]
The second inequality uses \(\sum nR_n\le I/4\).
The dyadic sum of \(N2^{-N}\) is finite and \(N/M_N\) for \(N\ge2\) is at most twice the sum of \(1/M_j\) on \(N/2<j\le N\).
This and \(A_1\le I/2\) prove the second bound of (1).
The first follows from \(\|1-h\|\le2\).

For the height graph the formula for \(R_n\) and
\[
        \sum_{n>l}(n-l)\,\mathrm t(R_n)=
                 \tfrac14\mathrm t(S^l\mathbf1_{[0,1)}(S))           \tag{5}
\]
are the [geometric calculation of C2210](Yin_C_A2210_v1.md#an-exact-example-for-every-square-matrix), also immediate for any \(S\) by spectral calculus.
The weights \(n\log_2 n\) for \(n\ge2\) are comparable to \(\sum_{l<n}(n-l)/l\).
Thus the logarithmic assertions with summable reciprocal lengths follow from C2210 (3) and (1).
The trivial base can be omitted since at bounded sizes and coefficient sums it has only finitely many integral inputs.

For (2), four times the left side of (5) with \(l=2^L\) is bounded by \(4\sum_{j\ge L}\mathrm t(A_j)/j\).
Use (4), summing with reciprocal weights.
The first term costs at most \(48\sum_j D_j/L\) before the factor four.
For \(L\ge2\) the errors are at most a constant times \(k\sum_{N\ge L/4}1/m_N\) over dyadic \(N\), hence at most \(C_\beta kL^{-\beta}\).
For \(L=1\) use the trivial trace bound.
If the corresponding rank assertion failed, choose \(1-\beta<\gamma<10^{-9}\) and use [C1396](Yin_C_A1396_v1.md#statement) with trivial finite central subgroup.
For its injective positive integral Gram input, the mass on \((0,2^{-L}]\) is at least \(aL^{-1+\gamma}\) for all large \(L\).
There \(S^{2^L}\ge1/2\) eventually by the formula for \(T\), and \(S<1\).
This contradicts (2).
The group ranges are those of C1396 and the deletion assertion uses [C2090](Yin_C_A2090_v1.md#statement).

### Concentration on the circle

Use angle in \([-\pi,\pi]\) with normalized Lebesgue measure and write
\[
           r_n(s)=\tfrac14(1-s)^2 s^{n-1},\qquad
           F(s)=\sum_{n\ge1} n\log_2 n\, r_n(s).
\]
On a layer
\[
                   e^{-2^{-l}}\le s\le e^{-2^{-l-1}},\qquad l\ge1,
\]
one has \(F(s)\le C(l+1)\).
Indeed \(4nr_n(s)\) is a probability of mean \((1+s)/(1-s)\), so apply Jensen to \(\log_2\).
The terms in \(H_l\) alone give a lower bound \(c l\) because \(1-s\) is comparable to \(2^{-l}\) and \(s^{n-1}\ge e^{-2}\) there.
The contribution of \(n\ge 2^{2l}\) is bounded by an absolute constant.
For instance on \(H_j\), \(j\ge2l\), it is at most \(C(j+1)4^{j-l}\exp(-2^{j-l-2})\), summable uniformly since \(j-l\ge l\).
The same last bound up to a factor four applies with the maximal differences.

For the finite cutoff take \(0<\alpha\le1\) small enough that \(B\alpha^2\le1/2\), and set \(\rho_l=\alpha/M_{2l}\) for \(1\le l\le L\), \(\rho_{L+1}=0\).
On \(\rho_{l+1}<|\theta|\le\rho_l\) take \(s=e^{-2^{-l}}\), and \(s=e^{-1}\) outside.
For \(n<2^{2l}\) the maximal multiplier there is at most \(\alpha^2\) by \(|1-e^{ix}|\le |x|\).
Hence the integrand of (3) on the layer is at least \(c l/2-C B\), since \(H_l\) is included in the partial sum and lies below the cutoff \(2^{2l}\).
Outside the layers it is bounded below by \(-4B F(e^{-1})\).
Integration and summation by parts give a lower bound \(c'\sum_{l\le L}\rho_l-C' B\).
By monotonicity \(\sum_{j\le L}1/M_j\le1+2\sum_{l\le L}1/M_{2l}\), proving the required order.

### A smooth example at infinitely many scales

Suppose now that \(\sum_j1/M_j=\infty\).
Put
\[
      B_l=\min(M_{2l},l^2),\qquad
      u_l=(1+\sum_{i\le l}1/B_i)^{-1},\qquad
      \rho_l=u_l/B_l .
\]
Then \(\sum_l\rho_l=\infty\) and \(\sum_l u_l^2\rho_l<\infty\), by comparison of the sums with the integrals of \((1+x)^{-1}\) and \((1+x)^{-3}\) using increments \(1/B_l\le1\).
The increments have infinite sum by the finite cutoff comparison.
These radii strictly decrease to zero, with
\[
             \rho_l-\rho_{l+1}\ge
               \frac{u_l u_{l+1}}{B_{l+1}^2}\ge c(l+1)^{-6}.
\]
Take \(s(\rho_l)=e^{-2^{-l}}\), \(s(0)=1\), \(s(\pi)=e^{-1}\).
Interpolate strictly decreasing on each interval by rescaling a smooth increasing step with all derivatives of positive order zero at the endpoints, for example the normalized integral of \(\exp(-1/(x(1-x)))\) on the unit interval.
Extend evenly and periodically.
All positive order derivatives tend to zero at zero by the spacing bound and the \(O(2^{-l})\) change on each interval.
Use the same interpolation directly on the values
\[
                   A=\sqrt{(1-\sqrt{s})/(1+\sqrt{s})}
\]
at the given endpoints to obtain the smooth convolution required in the statement.
More precisely we use the resulting interpolated \(A\) and put \(s=((1-A^2)/(1+A^2))^2\) between endpoints.
The same layer bounds apply and the change in \(A\) is \(O(2^{-l/2})\), sufficient for smoothness by the same spacing bound.
It is positive except at zero and strictly increases on \([0,\pi]\), proving injectivity and absence of atoms.
Smoothness gives the asserted Fourier summability by integration by parts.

The lower bound \(cl\) on each layer gives divergence since
\(\sum_l l(\rho_l-\rho_{l+1})=\sum_l\rho_l\)
by summing nonnegative tails.
On layers with \(M_{2l}\le l^2\), differences below \(2^{2l}\) cost at most \(u_l^2\) times the untested sum.
Their integrated cost is bounded by a constant times
\[
       \sum_l(l+1)u_l^2(\rho_l-\rho_{l+1})\le2\sum_l u_l^2\rho_l ,
\]
using monotonicity of \(u_l\) and summation by parts.
Among \(N\le l<2N\) with \(N\) dyadic, the exceptional layers with \(M_{2l}>l^2\) have combined width at most \(N^{-2}\), by the first exceptional radius if any.
Even the untested sums there cost at most \(C/N\) after integration.
The uniform high tail estimate and the bounded contribution outside \(\rho_1\) prove finiteness of the maximal tested sum.

### Integral graph equations

Each finite layer model above gives a real even \(A\) by the displayed scalar formula, bounded above by a number strictly below one and away from zero.
For the smooth example one can first replace \(s\) by \(\min(s,e^{-2^{-l}})\), \(l\to\infty\), flattening the central arc.
The untested sums tend to infinity in the sense of lower limits by Fatou.
The tested sums remain bounded uniformly.
Indeed outside that arc the estimate is unchanged.
On the central arc use the layer-\(l\) bound with width \(2\rho_l\).
For a nonexceptional \(l\) the low part costs at most \(C(l+1)u_l^2\rho_l\le C'\), since \(u_l\le B_l/l\) by monotonicity of \(B_l\).
For an exceptional \(l\) the unweighted width is at most \(2/l^2\).
The high part costs a bounded amount in either case.

For any of these fixed positive models first smooth the finitely many jumps, if present, on intervals of arbitrarily small measure while retaining the same compact range inside \((0,1)\) for \(A\).
Approximate the resulting real even continuous function uniformly by polynomials in \(\cos\theta\) with rational coefficients.
For instance approximate on \([-1,1]\) by Bernstein polynomials after an affine rescaling and approximate the finitely many coefficients by rationals.
Such approximations can keep a slightly larger compact range in \((0,1)\).
On this range the series with and without maximal differences converge uniformly by geometric decay.
Thus both integrals, including the all-height values when needed, can be matched to any fixed positive accuracy.
Finally, writing such a Laurent polynomial as \(A=P/d\) with integral \(P\) and integer \(d\ge1\), use the row
\[
       [-(Dz+C),\,D+Cz],\qquad D=d^2+P^*P,\quad C=d^2-P^*P
\]
with a new central generator \(z\).
The common scalar factor leaves the graph and its projection unchanged.
This proves all the sharpness statements.

## Current assessment

[Selected decision](#decision-reviewed-height-displacements)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T02:56 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Arbitrary lists, threshold, rank implication, finite error order and smooth and integral graph limitations. |
| argument | [Argument](#argument) | Projection estimate, dyadic blocks, power tail comparison, circle layers, interpolation and approximation. |
| dependency | [C2210](Yin_C_A2210_v1.md#decision-reviewed-logarithmic-crossing) | Height coefficients, geometric tails and exact omitted logarithmic integral. |
| dependency | [C1396](Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | Heavy tail with finite presentation or finite generation from a rank failure. |
| dependency | [C2090](Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Equivalence of the general rank and deletion failures. |

### Decision reviewed-height-displacements

| Field | Value |
| --- | --- |
| date | 2026-12-29T02:59 |
| status | proved |
| reason | Summing each exceptional projection across its whole range gives the reciprocal-length threshold. R2195 checks the rank consequence, matching lower estimates and the distinction between a smooth Fourier multiplier and integral equations with growing coefficient sums. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Arbitrary lists, threshold, rank implication, finite error order and smooth and integral graph limitations. |
| argument | [Argument](#argument) | Projection estimate, dyadic blocks, power tail comparison, circle layers, interpolation and approximation. |
| dependency | [C2210](Yin_C_A2210_v1.md#decision-reviewed-logarithmic-crossing) | Height coefficients, geometric tails and exact omitted logarithmic integral. |
| dependency | [C1396](Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | Heavy tail with finite presentation or finite generation from a rank failure. |
| dependency | [C2090](Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Equivalence of the general rank and deletion failures. |
| review | [R2195](../audits/reviews/Yin_R_A2195_v1.md#finding) | Independent inspection of both directions, circle constructions and all declared interfaces. |
