---
author: Yin
---
# Removing the cost of the rectangular compression

An alternating product with two sets of variables gives the degree bound of [C1522 (4)](Yin_C_A1522_v1.md#statement) for every coefficient group satisfying the determinant inequality.
The two outside factors that select the square corner occur only once, whatever the length of the product.
The rank test uses the same Haar tuple twice with opposite exponents.

I obtained the bound on 24 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It does not use a permutation approximation or any rank discreteness.

## Statement

Let \(H\) be a discrete group satisfying \(\mathcal P_H(X)\ge0\) for each square integral group matrix.
Use regular traces summed on matrix diagonals, \(\ell\) for the full logarithm of the absolute value and \(\mathcal P\) for the logarithm omitting zero singular values.
Take a rectangular Gaussian integer group matrix polynomial \(P\) over \(H\) in \(b\ge1\) central variables of respective degrees at most \(d_i\).
Write
\[
                        \rho=\max_{z\in\mathbb C^b}\operatorname{rk}P(z).
\]
Take commuting bounded \(T_i\) in an independent tensor factor with faithful normal tracial state, of joint Brown probability \(\nu=\bigotimes_i\mu_i\).
Suppose each marginal satisfies the finite scalar tests [C1522 (1)](Yin_C_A1522_v1.md#statement) at Gaussian integer points with cost \(c_i\).
Then
\[
             \operatorname{rk}P(T)=\rho,\qquad
             \mathcal P(P(T))\ge-\rho\sum_{i=1}^b d_i c_i .           \tag{1}
\]
In particular the independent signed pairs of [C1522](Yin_C_A1522_v1.md#group-inputs) satisfy (1) with all \(c_i=\log2\), with no full minor hypothesis.

## Argument

### Products of equal rank

For any two bounded composable rectangular matrices over a common finite tracial algebra,
\[
   \operatorname{rk}X=\operatorname{rk}Y=\operatorname{rk}(XY)=r
     \quad\Longrightarrow\quad
       \mathcal P(XY)\le\mathcal P(X)+\mathcal P(Y).                   \tag{2}
\]
To see this, write \(X=U|X|\), \(Y=V|Y|\), with initial supports \(p,q\).
The contraction \(pVq\) from \(q\) to \(p\) has rank \(r\) by the factorization of \(XY\) through it.
Both supports have trace \(r\), so its polar part identifies \(q\) with \(p\).
Use this identification to transport \(|X|\) to \(q\) and drop the outer partial isometry in \(XY\).
The positive singular law is that of the product on \(q\) of the transported \(|X|\), \(|pVq|\) and \(|Y|\) restricted to \(q\).
The product has full rank there.
Logarithmic multiplicativity by [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) gives (2) since the middle logarithm is nonpositive.
This includes divergent negative parts, and the zero rank case is immediate.
For any finite product of rank \(r\) whose factors all have rank \(r\), every nonempty consecutive subproduct has rank \(r\) by factorization, so (2) applies repeatedly.

### Two sets of variables

By the scalar tests all marginals are atomless.
[C1512](Yin_C_A1512_v1.md#statement) gives the rank in (1), and the same rank for independent Haar coordinates \(u\) from the central direct factor in \(H\times\mathbb Z^b\).
Assume \(\rho>0\), since the zero case follows at once.
Set \(A=P(u)=V|A|\), \(e=V^*V\) and \(f=VV^*\).
For \(P(z)=\sum_\alpha P_\alpha z^\alpha\) set
\[
                P^\sharp(w)=\sum_\alpha P_\alpha^* w^\alpha .
\]
For \(m\ge1\) consider the polynomials
\[
       B_m(z,w)=A^*\big(P(z)P^\sharp(w)\big)^m P(z)A^*,\qquad
       D_m(z,w)=B_m(z,w)V .
\]
Here \(B_m=eB_m f\) has Gaussian integer group coefficients over \(H\times\mathbb Z^b\), and \(D_m\) is square in the corner \(e\) of trace \(\rho\).
Its generic rank there is \(\rho\).
Indeed the substitution \(z=u,\ w=u^*\) commutes with the coefficients, including \(V\), by centrality.
It gives \(|A|^{2m+3}\) on \(e\).
Use the universal rank bound of C1512 in the corner after normalizing its trace.

### Testing and dividing by the length

First use two independent normal tuples \(Z,W\) with respective laws \(\nu,\bar\nu\), where the bar denotes pushforward by coordinatewise conjugation.
They can be taken as coordinates on the product probability space, separately tensored with the coefficient algebra.
The reflected scalar tests have the same costs and conjugated test points by changing variables.
Write \(C=\sum_i d_i c_i\).
The degrees in \(z_i,w_i\) are bounded by \((m+1)d_i,md_i\), respectively.
By [C1521 (5)](Yin_C_A1521_v1.md#directional-test),
\[
                       \ell_e(D_m(Z,W))\ge-(2m+1)\rho C.             \tag{3}
\]
Indeed use fresh central Haar coordinates in those sections.
The sections of \(B_m\) are Gaussian integral over \(H\times\mathbb Z^{3b}\) since the centers are Gaussian integers.
Their omitted-zero logarithms are nonnegative by cyclic permanence and realification as in [C1522](Yin_C_A1522_v1.md#one-compression-for-all-directions), which uses [C1515](Yin_C_A1515_v1.md#integrality-of-the-sections) and [C1518](Yin_C_A1518_v1.md#argument).
Right multiplication by the fixed diagonal copies of \(V\) preserves the positive singular laws and gives the sections of \(D_m\) on their corners.
Thus the directional hypothesis holds with lower bound zero.

The product \(B_m(Z,W)\) has rank \(\rho\) by (3), and its omitted-zero logarithm equals the full corner logarithm in (3).
The factors \(A^*, P(Z), P^\sharp(W)\) all have rank \(\rho\) by C1512.
The last two have the same positive singular law since \(P^\sharp(W)=P(\bar W)^*\) and \(\bar W\) has law \(\nu\).
Hence (2) gives
\[
             -(2m+1)\rho C
                  \le 2\mathcal P(A)+(2m+1)\mathcal P(P(Z)).
\]
All logarithms on the right are bounded above independently of \(m\), and the inequality excludes either being minus infinity.
Divide by \(2m+1\) and pass to infinity.
Finally [C1521 (2)](Yin_C_A1521_v1.md#statement) gives \(\mathcal P(P(T))\ge\mathcal P(P(Z))\) by equality of the ranks, proving (1).
The signed pair assertion follows from [C1517](Yin_C_A1517_v1.md#statement).

## Current assessment

[Selected decision](#decision-reviewed-alternating-products)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T00:50 |
| status | open |
| reason | The rank test, the equal-rank product inequality and the limit in the alternating products await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Degree bound with no auxiliary logarithm for arbitrary rectangular polynomials and coefficient groups satisfying the determinant inequality. |
| argument | [Argument](#argument) | Apply the directional test to alternating products in two normal tuples, verify full rank by a common Haar substitution and divide the product comparison by the length. |
| dependency | [C1512](Yin_C_A1512_v1.md#decision-reviewed-tensor-ranks) | Ranks of the original and normal substitutions and the upper bound on the corner. |
| dependency | [C1515](Yin_C_A1515_v1.md#decision-reviewed-square-test) | Cyclic permanence of the determinant bound. |
| dependency | [C1517](Yin_C_A1517_v1.md#decision-reviewed-signed-points) | Scalar tests for signed pairs. |
| dependency | [C1518](Yin_C_A1518_v1.md#decision-reviewed-signed-polynomials) | Gaussian integer blocks. |
| dependency | [C1521](Yin_C_A1521_v1.md#decision-reviewed-directional-sections) | Directional section test in the corner and comparison with normal variables. |
| support | [C1522](Yin_C_A1522_v1.md#decision-initial) | Prior bound and section construction under the same scalar hypotheses. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic multiplicativity on the identified supports. |

### Decision reviewed-alternating-products

| Field | Value |
| --- | --- |
| date | 2026-12-24T00:53 |
| status | proved |
| reason | I accept (1) after checking the support contraction in (2), the dependent substitution proving generic rank and the two independent normal tuples giving identical singular contributions in the separate inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Degree bound with no auxiliary logarithm for arbitrary rectangular polynomials and coefficient groups satisfying the determinant inequality. |
| argument | [Argument](#argument) | Apply the directional test to alternating products in two normal tuples, verify full rank by a common Haar substitution and divide the product comparison by the length. |
| dependency | [C1512](Yin_C_A1512_v1.md#decision-reviewed-tensor-ranks) | Ranks of the original and normal substitutions and the upper bound on the corner. |
| dependency | [C1515](Yin_C_A1515_v1.md#decision-reviewed-square-test) | Cyclic permanence of the determinant bound. |
| dependency | [C1517](Yin_C_A1517_v1.md#decision-reviewed-signed-points) | Scalar tests for signed pairs. |
| dependency | [C1518](Yin_C_A1518_v1.md#decision-reviewed-signed-polynomials) | Gaussian integer blocks. |
| dependency | [C1521](Yin_C_A1521_v1.md#decision-reviewed-directional-sections) | Directional section test in the corner and comparison with normal variables. |
| support | [C1522](Yin_C_A1522_v1.md#decision-reviewed-degree-costs) | Prior bound and section construction under the same scalar hypotheses. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic multiplicativity on the identified supports. |
| review | [R1482](../audits/reviews/Yin_R_A1482_v1.md#finding) | Independent inspection of the full alternating product argument, degree costs and signed pair application. |
