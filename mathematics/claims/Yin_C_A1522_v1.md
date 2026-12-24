---
author: Yin
---
# A sum of degree costs for several independent signed pairs

For matrix polynomials in several signed sums of group elements from independent factors, the degree losses in the omitted-zero logarithm add.
A single auxiliary Haar evaluation covers arbitrary rectangular inputs, including fractional rank, over a group satisfying the determinant inequality.
The auxiliary cost disappears for full minors or for sofic coefficient groups.

I obtained the estimates on 24 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
They use [C1521](Yin_C_A1521_v1.md#directional-test) for all coordinates at once and extend [C1518](Yin_C_A1518_v1.md#statement).

## Statement

Let \(H\) be a discrete group.
Take commuting bounded \(T_1,\ldots,T_b\) in a von Neumann algebra with a faithful normal tracial state, independently tensored with \(\mathcal N(H)\).
Assume their joint Brown probability is a product \(\bigotimes_i\mu_i\).
For each \(i\) assume a finite set \(S_i\subset\mathbb Z[i]\), positive weights of sum one and \(c_i\ge0\) satisfy
\[
  \int\log|z-w|\,d\mu_i(z)\ge
       \sum_{a\in S_i}\theta_{i,a}\log^\#|w-a|-c_i
                      \qquad(w\in\mathbb C),                         \tag{1}
\]
where \(\log^\#0=0\) and \(\log^\#\) agrees with \(\log\) elsewhere.
Use left convolution, regular trace and traces summed over matrix diagonals.
Let \(P\) be a rectangular polynomial matrix over the group ring of \(H\) with Gaussian integer coefficients, in central variables of degrees at most \(d_i\).
Write
\[
       \rho=\max_{z\in\mathbb C^b}\operatorname{rk}P(z),\qquad
       C=\sum_{i=1}^b d_i c_i,\qquad
       L=\max(1,\text{total absolute coefficient sum of }P).
\]
Write \(u=(u_1,\ldots,u_b)\) for the Haar coordinates from the standard generators of the direct factor \(\mathbb Z^b\) in \(H\times\mathbb Z^b\).
Then
\[
             \operatorname{rk}P(T)=\rho
                           =\operatorname{rk}P(u).                    \tag{2}
\]
If \(\mathcal P_H(X)\ge0\) for all square integral group matrices, then with \(\mathcal P\) omitting zero singular values,
\[
      \mathcal P(P(T))\ge-\rho C-2\mathcal P(P(u))
                         \ge-\rho C-2\rho\log L .                    \tag{3}
\]
Under this determinant hypothesis, if some square submatrix of size \(\rho\) has full rank at a scalar point, then
\[
                         \mathcal P(P(T))\ge-\rho C.                 \tag{4}
\]
For integral \(P\) the submatrix condition holds whenever the rational division closure of \(\mathbb QH\) is a division ring.

Estimate (4) also holds when \(H\) is sofic, without the submatrix condition.
For this conclusion it suffices that the finitely generated subgroup of \(H\) supporting the coefficients admits permutation approximations in the regular trace.

### Group inputs

In particular, take \(T_j=\epsilon_j x_j+\eta_j y_j\) with signs in \(\{1,-1\}\) in separate direct factors \(Q_j\), where \(1,x_j,y_j\) are distinct and \(Q_j=\langle x_j,y_j\rangle\) satisfies any of the torsion-free hypotheses of [C1517](Yin_C_A1517_v1.md#statement).
These include having an infinite image in the planar isometry group.
Then \(C=(\sum_j d_j)\log2\) works in (3) and (4).
The matrix is evaluated on \(H\times\prod_j Q_j\) or any group containing that direct product.
No determinant assumption is made on any \(Q_j\).
Taking \(H\) torsion-free gives torsion-free direct products.

## Argument

### One compression for all directions

By (1) the logarithmic potentials are finite everywhere, so each marginal has no atoms.
Both the product of these laws and product Haar probability give mass zero to each proper polynomial zero set, by induction in the number of variables.
Equation (2) follows by [C1512](Yin_C_A1512_v1.md#statement).
Zero rank means the polynomial matrix is identically zero, so suppose \(\rho>0\).

Assume the determinant inequality for \(H\).
It passes successively to \(H\times\mathbb Z^b\) by [C1515](Yin_C_A1515_v1.md#integrality-of-the-sections), the normal cyclic case of [Schick's Theorem 1.21](../literature/pdf/Sch01--arxiv-v2.pdf#page=6) with its [erratum](../literature/pdf/Sch01--arxiv-v2.pdf#page=27).
The cyclic argument in C1515 gives this case directly.
It also passes to rectangular Gaussian integer matrices by the two real blocks in [C1518](Yin_C_A1518_v1.md#argument).

Write \(A=P(u)=V|A|\) and \(e=V^*V\).
For \(B(z)=A^*P(z)A^*\) we have maximum rank \(\rho\), since the substitution \(u\) commutes with the coefficients and \(B(u)=A^*AA^*\) has rank \(\rho\).
Use the upper bound for evaluation ranks in C1512 and the factorization through \(A^*\).
The square polynomial \(D(z)=B(z)V\) on \(e\) therefore has full generic rank in its corner of trace \(\rho\).

In [C1521 (3)](Yin_C_A1521_v1.md#directional-test) for \(D\), use fresh Haar coordinates independent of \(u\).
Every section has the same positive singular values in law as the corresponding section for \(B\), by multiplication by the fixed partial isometry as in [C1515](Yin_C_A1515_v1.md#choosing-the-square-corner).
All the latter sections are Gaussian integral over \(H\times\mathbb Z^{2b}\), even after shifting by the test centers.
Thus (4) of C1521 holds with \(l=0\) for the entire grid and all integral directions.
Its conclusion gives
\[
        -\rho C\le \ell_e(D(T))
           =2\mathcal P(A)+\ell_e(V^*P(T)e).
\]
Here \(\ell_e\) is the full logarithm on \(e\) with inherited trace.
We used the multiplicativity of [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms).
Since \(P(T)\) has rank \(\rho\), its omitted-zero logarithm dominates the logarithm on this corner by singular comparison under compression.
Together with the norm bound \(\|A\|\le L\), this proves (3).

If a square submatrix of size \(\rho\) has full rank at a point, apply the directional test to that submatrix directly.
Its sections are Gaussian integral over \(H\times\mathbb Z^b\).
Its full logarithm at \(T\) is at least \(-\rho C\), giving (4) by the same compression comparison.
For integral coefficients and a rational division ring as in the statement, ranks at rational points are integers by elimination.
A real point of rank \(\rho\) exists by C1512 with a product of interval laws.
The rank is lower semicontinuous, so the integer ranks of nearby rational points must attain \(\rho\).
Elimination over the division ring at such a point supplies the required invertible submatrix.

### Permutation approximations

Restrict to the subgroup supporting the coefficients, which preserves the traces and singular laws by right cosets.
In the sofic case the [permutation trace criterion of Balci and Skandalis](../audits/literature/BS15/Yin_U001.md#bs15-u001) gives permutations for its finitely many generators for which the normalized traces of all words converge to the regular trace.
Use fixed lifts of the finitely many coefficients to words in these generators.
This gives Gaussian integer matrix polynomials \(P_n\) by evaluating the lifted coefficients on the permutation matrices of order \(k_n\).
Every coefficient has uniformly bounded norm by the common word representation.
In the finite models divide all matrix traces by \(k_n\).

The singular laws of \(P_n(u)\) converge weakly to the singular law of \(P(u)\), and those of \(P_n(T)\) to the law of \(P(T)\).
In each case expand moments of the absolute square.
Each trace is a finite linear combination of normalized word traces times fixed moments in the independent tensor factor.
The uniform norm bounds give weak convergence on compact intervals.

Let \(\rho_n\) be the maximum scalar rank of \(P_n\) divided by \(k_n\).
By (2) these are also the normalized ranks at \(u\) and \(T\).
The matrices \(P_n(u)\) are Gaussian integral over \(\mathbb Z^b\) and have nonnegative omitted-zero logarithms by the cyclic permanence and realification above, starting with the trivial group.
For integer matrices over the trivial group this follows from the integer product of the positive squared singular values given by the Gram characteristic polynomial.
Thus the integrals of the negative logarithm on the positive singular values are uniformly bounded by those of the positive logarithm, which are bounded by the common norm and input trace.
The mass on \((0,\epsilon]\) is consequently \(O(1/|\log\epsilon|)\) for \(0<\epsilon<1\).
Together with weak convergence at \(u\) this gives convergence of the zero masses, by taking continuity thresholds decreasing to zero.
Hence \(\rho_n\to\rho\).

For each \(P_n\) the coefficient group is trivial, and a full scalar minor exists by ordinary matrix rank.
Apply (4) already proved and divide by \(k_n\).
At \(T\) the normalized omitted-zero logarithm is at least \(-\rho_n C\).
The kernel masses converge by the rank statement just obtained.
Clip the logarithm from below at \(\log\epsilon\) and subtract its contribution on the kernel.
This only increases the integral, and now the limit in \(n\) follows from weak convergence and convergence of the kernel masses.
Let \(\epsilon\downarrow0\) to prove (4).

Finally, the direct factors give product joint Brown law by [C1510](Yin_C_A1510_v1.md#statement), since the individual projections in separate factors have product trace at their meet.
The scalar comparisons in [C1517](Yin_C_A1517_v1.md#statement) have Gaussian integer points and cost \(\log2\).
This gives the group application, including ambient inclusions by the same coset decomposition.

## Current assessment

[Selected decision](#decision-reviewed-degree-costs)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T00:44 |
| status | open |
| reason | The common corner, scalar hypotheses, integral sections and approximation statement await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Additive multidegree bound for independent substitutions over determinant-inequality groups, with an improved bound for a full minor or permutation approximations. |
| argument | [Argument](#argument) | Apply the directional tests on a single corner and transfer the full minor estimate from finite coefficients by convergence of the Haar ranks. |
| dependency | [C1510](Yin_C_A1510_v1.md#decision-reviewed-joint-flags) | Product joint Brown laws for separate tensor positions. |
| dependency | [C1512](Yin_C_A1512_v1.md#decision-reviewed-tensor-ranks) | Diffuse tensor evaluation and upper bound for generic rank. |
| dependency | [C1515](Yin_C_A1515_v1.md#decision-reviewed-square-test) | Cyclic permanence, square compression and singular comparison. |
| dependency | [C1517](Yin_C_A1517_v1.md#decision-reviewed-signed-points) | Gaussian integer tests for signed pairs at cost log two. |
| dependency | [C1518](Yin_C_A1518_v1.md#decision-reviewed-signed-polynomials) | Gaussian integer reduction to two integral blocks. |
| dependency | [C1521](Yin_C_A1521_v1.md#decision-initial) | Common test bound in all integral directions. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Multiplicativity on the support. |
| dependency | [BS15 U001](../audits/literature/BS15/Yin_U001.md#bs15-u001) | Permutation trace criterion for a free presentation of a sofic group. |
| support | [Schick](../literature/pdf/Sch01--arxiv-v2.pdf#page=6) | Theorem 1.21 for attribution of cyclic permanence with the corrected normality condition. |

### Decision reviewed-degree-costs

| Field | Value |
| --- | --- |
| date | 2026-12-24T00:51 |
| status | proved |
| reason | I accept the bounds after checking the two independent Haar tuples, rank convergence from the small singular values at Haar inputs and the transfer at the original inputs with the separate review. The directional test has since passed its own inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Additive multidegree bound for independent substitutions over determinant-inequality groups, with an improved bound for a full minor or permutation approximations. |
| argument | [Argument](#argument) | Apply the directional tests on a single corner and transfer the full minor estimate from finite coefficients by convergence of the Haar ranks. |
| dependency | [C1510](Yin_C_A1510_v1.md#decision-reviewed-joint-flags) | Product joint Brown laws for separate tensor positions. |
| dependency | [C1512](Yin_C_A1512_v1.md#decision-reviewed-tensor-ranks) | Diffuse tensor evaluation and upper bound for generic rank. |
| dependency | [C1515](Yin_C_A1515_v1.md#decision-reviewed-square-test) | Cyclic permanence, square compression and singular comparison. |
| dependency | [C1517](Yin_C_A1517_v1.md#decision-reviewed-signed-points) | Gaussian integer tests for signed pairs at cost log two. |
| dependency | [C1518](Yin_C_A1518_v1.md#decision-reviewed-signed-polynomials) | Gaussian integer reduction to two integral blocks. |
| dependency | [C1521](Yin_C_A1521_v1.md#decision-reviewed-directional-sections) | Common test bound in all integral directions. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Multiplicativity on the support. |
| dependency | [BS15 U001](../audits/literature/BS15/Yin_U001.md#bs15-u001) | Permutation trace criterion for a free presentation of a sofic group. |
| support | [Schick](../literature/pdf/Sch01--arxiv-v2.pdf#page=6) | Theorem 1.21 for attribution of cyclic permanence with the corrected normality condition. |
| review | [R1481](../audits/reviews/Yin_R_A1481_v1.md#finding) | Independent inspection of (2) through (4), the real and rational points, permutation models and signed inputs. |
