---
author: Yin
---
# Substitution with dependence over the center of the coefficient algebra

A tensor variable in the polynomial determinant inequality can be replaced by an operator commuting with the coefficient algebra if the scalar potential tests hold on its central parts.
For several variables the factorization of mixed moments is needed only conditionally over that algebra.
This permits correlation of each variable with the shared center.

I obtained the result on 24 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It uses [C1529](Yin_C_A1529_v1.md#statement) to keep the arithmetic estimates on the whole group.

## Statement

Let \(M=\mathcal N(H)\) for a discrete group satisfying \(\mathcal P_H(X)\ge0\) for all square integral group matrices.
Use a trace preserving unital inclusion of \(M\) into a von Neumann algebra \(A\) with faithful normal tracial state \(\tau\).
Write \(E_M\) for the trace preserving conditional expectation.
Take bounded \(T_1,\ldots,T_b\), \(b\ge1\), in \(A\) commuting with \(M\).
Suppose the algebras \(N_i=W^*(T_i)\) commute with one another for different indices, and
\[
           E_M(a_1\cdots a_b)=\prod_i E_M(a_i)
                             \qquad(a_i\in N_i).                      \tag{1}
\]
For a single variable this adds no condition.

For each coordinate take fixed finite tests and weights as in [C1525](Yin_C_A1525_v1.md#statement) and [C1527](Yin_C_A1527_v1.md#statement), including infinity for any unused weight.
Thus the polynomial coefficients are Gaussian integers.
Use the functions \(k_s\) in those claims, with \(k_\infty=0\).
Suppose for each \(i\), all nonzero projections \(p\in Z(M)\) and all \(w\in\mathbb C\),
\[
     \frac{\ell_{pAp}\big(p(T_i-wI)\big)}{\tau(p)}
                \ \ge\ \sum_{s\in S_i}\theta_{i,s} k_s(w)-c_i,
                                      \qquad c_i\ge0 ,                \tag{2}
\]
where \(\ell\) is the full logarithm with inherited trace.
For every rectangular Gaussian integer group matrix polynomial \(P\) over \(H\) of degrees at most \(d_i\) in the central variables one has
\[
  \operatorname{rk}P(T)=\rho:=\max_{z\in\mathbb C^b}\operatorname{rk}P(z),
  \qquad
  \mathcal P(P(T))\ge-\rho\sum_i d_i c_i .                             \tag{3}
\]
Use traces summed over matrix diagonals, with \(\mathcal P\) omitting zero singular values.
In particular the zero cost tests preserve nonnegativity even when the coefficient algebra has nontrivial center.

## Argument

### Products over a finite central partition

Let \((p_j)_j\) be a finite partition of the identity by nonzero projections in \(Z(M)\).
Set \(r_j=\tau(p_j)\).
Write \(M_j=p_j M\), and use normalized trace \(\tau_j=\tau/r_j\) on \(p_j A p_j\).
For each \(j\) form a separate tensor product with coefficient algebra \(M_j\) and independent copies of \(p_j N_i\), with product of the normalized traces.
Use the compressed images of the \(T_i\) in their respective tensor positions.
Take the direct sum of these models with weights \(r_j\).
The model retains the original trace on \(M\), and on each summand the tuple has product Brown law
\[
                            \nu_j=\bigotimes_i \mu_{ji},
\]
where \(\mu_{ji}\) is the Brown probability of \(p_j T_i\) for the normalized trace.
Indeed the individual projections in separate positions have product trace at their meet in [C1510](Yin_C_A1510_v1.md#statement).
By [HS07](../audits/literature/HS07/Yin_U002.md#hs07-u002) condition (2) gives the common potential tests on the \(\mu_{ji}\).
Each law is compactly supported and atomless by boundedness and finiteness of the lower bound at every point.

Let \(\rho_j\) be the maximum scalar rank of \(p_j P(z)\) using the inherited trace.
By [C1512](Yin_C_A1512_v1.md#statement) these ranks are attained in their respective tensor models and at a common independent Haar evaluation \(A_0=P(u)\) over \(H\times\mathbb Z^b\).
Indeed each product law gives zero mass to proper polynomial zero sets, by conditioning on successive coordinates.
In particular \(\sum_j\rho_j=\rho\).
For omitted logarithms [C1521 (2)](Yin_C_A1521_v1.md#statement) on each normalized summand, with trace weights restored, bounds the model value below by the value for the same direct sum using normal coordinates \(Z\) of laws \(\nu_j\).
It suffices to prove the cost bound for this latter value.
We can assume \(\rho>0\).

### Keeping the section inequalities before splitting the trace

Use the construction of [C1525](Yin_C_A1525_v1.md#removing-the-corner) with \(A_0=V|A_0|\) and \(e=V^*V\).
For an integer \(m\ge1\) set
\[
       B(z,w)=A_0^*\big(P(z)P^\sharp(w)\big)^m P(z)A_0^*,\qquad
       D(z,w)=B(z,w)V ,
\]
where the coefficients of \(P^\sharp\) are the adjoints of those of \(P\).
The corner \(e\) has trace \(\rho\), and \(p_j e\) has trace \(\rho_j\).
Its compression \(p_j D\) has full generic rank on \(p_j e\) as in C1525 by the substitution \(z=u,\ w=u^*\).
The same holds for \(D\) on \(e\).
Use the central projections from \(M\) also in the tensor extension by \(u\).

Write
\[
                 F_j(z,w)=\ell_{p_j e}\big(p_j D(z,w)\big),\qquad
                 F=\sum_j F_j=\ell_e(D(z,w)).
\]
Use zero for a zero corner.
By [C1521](Yin_C_A1521_v1.md#testing-integral-directions) the required slice conditions hold for \(F_j\) with mass bounds \(\rho_j(m+1)d_i,\rho_j m d_i\) in the two sets of variables.
For each summand take the product law \(\nu_j\otimes\bar\nu_j\), where the bar denotes coordinatewise complex conjugation of the law.
These laws have common tests, using conjugated polynomials for the reflected coordinates.

The hypotheses on the directional means of the sum \(F\) now follow on the original corner by the [integral direction construction in C1525](Yin_C_A1525_v1.md#realizing-one-integral-direction) with [C1527](Yin_C_A1527_v1.md#integral-directions).
To specify the scope of that construction, \(B\) has Gaussian integer group coefficients over \(H\times\mathbb Z^b\), a group satisfying the determinant inequality by [C1515](Yin_C_A1515_v1.md#integrality-of-the-sections).
It has fixed supports \(B=eBVV^*\).
For each test tuple and direction the multiplication matrices with negative powers cleared give Gaussian integral sections over a further central free abelian extension.
The fixed copies of \(V\) preserve their positive singular laws.
The section estimate on the amplified corner yields the nonnegative time-zero value and the directional slope inequality on \(F\).
No assertion of integrality after multiplication by any \(p_j\) is used.

By C1529,
\[
   \sum_j\int F_j\,d(\nu_j\otimes\bar\nu_j)
                     \ge -(2m+1)\rho\sum_i d_i c_i .                  \tag{4}
\]
On each summand realize the normal tuples independently with these two laws, also independent of the enlarged coefficients.
Each corner logarithm is finite by (4) and boundedness.
The associated product \(B\) has rank \(\rho_j\) with inherited trace, equal to the rank of every factor by C1512.
The two variable factors have identical positive singular laws on that summand.
By the [equal-rank product bound of C1523](Yin_C_A1523_v1.md#products-of-equal-rank), the left side of (4) is at most
\[
                        2\mathcal P(A_0)+(2m+1)\mathcal P(P(Z))
\]
in the weighted direct sum.
This excludes negative divergence of either term.
Divide by \(2m+1\) and let \(m\) tend to infinity.
This proves both parts of (3) in each partition model.

### Passage to the original trace

For \(a_i\in N_i\) write \(b_i=E_M(a_i)\), which belongs to \(Z(M)\) by the bimodule property and commutation.
Recall that the expectation is the orthogonal projection in trace square norm on bounded inputs.
Indeed projecting a self-adjoint element bounded between \(-L I\) and \(L I\) gives the same bounds by pairing with its spectral projections in \(M\), and the projection commutes with the left and right actions of \(M\).
The same construction for the finite algebra spanned by the \(p_j\) gives
\[
                       b_i'=\sum_j\tau_j(p_j a_i)p_j .
\]
This is also the projection of \(b_i\) onto that algebra.
As the central partitions are refined these converge to \(b_i\) in trace square norm by simple function approximation of the real and imaginary parts in the center.
They have norm bounded by \(\|a_i\|\).

For \(a\in M\), the partition model trace of the product with factors \(a,a_1,\ldots,a_b\) is \(\tau(a\prod_i b_i')\).
By telescoping and Cauchy-Schwarz it tends to \(\tau(a\prod_i b_i)=\tau(aa_1\cdots a_b)\) by (1).
Every word in the coefficients, variables and adjoints can be put in this order using the commutation hypotheses.
Thus the moments of the absolute square of the evaluation converge.
One may take a sequence of nested partitions approximating the countably many elements needed in these moments, refining for finitely many at a time.
Uniform norm bounds give weak convergence of the singular laws on a common compact interval.

The limiting law has mass at zero at least that in the models by weak convergence.
For \(0<\epsilon<1\) the model masses on \((0,\epsilon]\) are bounded by \(C/|\log\epsilon|\) for a fixed \(C\), since the cost bound and the uniform norm and trace bounds control the entire negative logarithm there.
Taking continuity thresholds down to zero shows equality of the masses at zero and proves the rank assertion.
For the logarithm, clip from below at \(\log\epsilon\) and subtract the kernel contribution.
This increases the model values and passes to the limit at fixed \(\epsilon\).
Decrease \(\epsilon\) to zero to obtain (3).

## Current assessment

[Selected decision](#decision-reviewed-central-tests)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T01:16 |
| status | open |
| reason | The partition models, unsplit arithmetic tests and passage to the limit await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Generic rank and the polynomial determinant inequality under conditional independence over the coefficient algebra and common central potential tests. |
| argument | [Argument](#argument) | Use finite central partitions, retain arithmetic control on the aggregate trace and pass the estimates to the original law by moments and a uniform bound near zero. |
| dependency | [C1510](Yin_C_A1510_v1.md#decision-reviewed-joint-flags) | Product Brown laws in the partition models. |
| dependency | [C1512](Yin_C_A1512_v1.md#decision-reviewed-tensor-ranks) | Ranks on each part and the original corner. |
| dependency | [C1515](Yin_C_A1515_v1.md#decision-reviewed-square-test) | Cyclic permanence. |
| dependency | [C1521](Yin_C_A1521_v1.md#decision-reviewed-directional-sections) | Normal comparison and potential slices. |
| dependency | [C1523](Yin_C_A1523_v1.md#decision-reviewed-alternating-products) | Equal-rank product inequality. |
| dependency | [C1525](Yin_C_A1525_v1.md#decision-reviewed-polynomial-tests) | Integral directions for the fixed corner and alternating products. |
| dependency | [C1527](Yin_C_A1527_v1.md#decision-reviewed-nonmonic-tests) | Directions with additional polynomial tests. |
| dependency | [C1529](Yin_C_A1529_v1.md#decision-initial) | Aggregate integration with differing product laws. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Brown potentials for normalized corner traces. |

### Decision reviewed-central-tests

| Field | Value |
| --- | --- |
| date | 2026-12-24T01:19 |
| status | proved |
| reason | I accept (3) after checking the trace weights, section test on the whole group and convergence for the conditional products with the separate inspection. The aggregate estimate has also passed independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Generic rank and the polynomial determinant inequality under conditional independence over the coefficient algebra and common central potential tests. |
| argument | [Argument](#argument) | Use finite central partitions, retain arithmetic control on the aggregate trace and pass the estimates to the original law by moments and a uniform bound near zero. |
| dependency | [C1510](Yin_C_A1510_v1.md#decision-reviewed-joint-flags) | Product Brown laws in the partition models. |
| dependency | [C1512](Yin_C_A1512_v1.md#decision-reviewed-tensor-ranks) | Ranks on each part and the original corner. |
| dependency | [C1515](Yin_C_A1515_v1.md#decision-reviewed-square-test) | Cyclic permanence. |
| dependency | [C1521](Yin_C_A1521_v1.md#decision-reviewed-directional-sections) | Normal comparison and potential slices. |
| dependency | [C1523](Yin_C_A1523_v1.md#decision-reviewed-alternating-products) | Equal-rank product inequality. |
| dependency | [C1525](Yin_C_A1525_v1.md#decision-reviewed-polynomial-tests) | Integral directions for the fixed corner and alternating products. |
| dependency | [C1527](Yin_C_A1527_v1.md#decision-reviewed-nonmonic-tests) | Directions with additional polynomial tests. |
| dependency | [C1529](Yin_C_A1529_v1.md#decision-reviewed-summed-means) | Aggregate integration with differing product laws. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Brown potentials for normalized corner traces. |
| review | [R1489](../audits/reviews/Yin_R_A1489_v1.md#finding) | Independent inspection of the full partition argument and application of the aggregate estimate. |
