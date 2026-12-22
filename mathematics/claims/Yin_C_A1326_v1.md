---
author: Yin
---

# Excluding the trivial trace by a rank calculation before any logarithm at zero

In the division ring test of [C1325](Yin_C_A1325_v1.md#statement), even the part involving regularized logarithms may seem to require control on an unbounded denominator \(1/(1-g)\).
When the group contains the Promislow group, a single scalar exclusion suffices to determine **every regularized logarithm**.
The group ring is then faithfully represented, and its regular rank is at most the division rank.
A strict inequality forces arbitrarily large ratios in the product test at a fixed matrix.
No rational matrix rank integrality or determinant-class assertion is used in this implication.

I developed this sharpening on 22 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It uses [the rank-one relator matrix in C465](Yin_C_A0465_v1.md#a-rank-one-matrix-with-augmentation-four-times-the-identity) simultaneously over the abstract division ring, on the regular representation and at augmentation.

## Statement

Let \(\Gamma\) be torsion-free with two conjugacy classes, containing the Promislow group.
Use a group embedding into the unitaries of a division ring \(D\) as in [C1324](Yin_C_A1324_v1.md#scalar-classes), with its involution and the nonvanishing of one plus every sum of hermitian squares.
Use that claim's rationalized classes and preorder \(V,C,\le\), and \(e_2=[2]\).
Assume just
\[
                            -e_2\notin C.                            \tag{1}
\]
Equivalently there is **no** identity
\[
          1=2^m\prod_i\left(1+\sum_j u_{ij}^*u_{ij}\right)
                             \prod_l[a_l,b_l],\qquad m\ge1            \tag{2}
\]
with the conventions of [C1325 (1)](Yin_C_A1325_v1.md#a-product-identity).

For every rectangular \(A\) over \(\mathbb Q\Gamma\), \(t>0\) rational and \(z_t=[A^*A+tI]\),
\[
 \begin{split}
        \sup\{q\in\mathbb Q:q e_2\le z_t\}
             &=\inf\{q\in\mathbb Q:z_t\le q e_2\}\\
             &=\frac{\mathrm t\log(A^*A+tI)}{\log2},
            \qquad
          \operatorname{rk}_\Gamma A\le\operatorname{rk}_D A .       \tag{3}
 \end{split}
\]
Here \(\mathrm t\) denotes the summed regular trace.
In particular the representation is injective on the rational group ring.

If \(A\) is square invertible over \(D\) and \(a\in D^\times\) represents its Dieudonné determinant, then
\[
           \lambda_D(a^{-1})\ \ge\
           \lim_{t\downarrow0}\sup\{q\in\mathbb Q:q e_2\le -z_t\}
                 =-\frac{\mathrm t\log(A^*A)}{\log2}.                \tag{4}
\]
The right side counts the kernel and can equal \(+\infty\).
Thus the extra factor \(1-g\) in [C1325 (4)](Yin_C_A1325_v1.md#one-group) can be omitted for these \(\Gamma\), both in the sufficient test and in the equality on a generated division ring satisfying that claim's condition 2.
In the reduced sufficient test include the identity matrix so that (1) follows.

For the countable \(\Gamma_*\) of [C1325](Yin_C_A1325_v1.md#all-torsion-free-groups) the subgroup hypothesis holds automatically.
There is also a consequence just of (1) for \(\Gamma_*\).
If this group has one embedding as above satisfying (1), every torsion-free group has a faithful embedding of its rational group ring in a division ring with the same conditions on involution and (1), with the upper rank comparison in (3) and both equalities on regularizations.
One does not need (1) separately on an uncountable list of marked groups.

## Argument

### The mixture at a positive parameter

Equivalence of (1) and the exclusion of (2) follows by [clearing denominators and torsion](Yin_C_A1325_v1.md#extracting-a-positive-functional-at-one-element).
There is a positive functional as in [C1324 (2)](Yin_C_A1324_v1.md#scalar-classes) on \(V_b\).
Indeed start on the span of \(e_2\) by (1), and extend to the elements bounded above and below by that line as in C1325.
For any symmetric \(z\in V_b\) one may prescribe as its value either order endpoint
\[
               (\log2)\inf\{q\in\mathbb Q:z\le q e_2\},\quad
               (\log2)\sup\{q\in\mathbb Q:q e_2\le z\}.
\]
Use that argument first on the span of \(e_2,z\), with \(-z\) for the second choice, and symmetrize.

For any such functional the mixture of [C1324 (3)](Yin_C_A1324_v1.md#the-values-on-the-group) has some weight \(\alpha\in[0,1]\) on augmentation.
Before setting that weight to zero, repeat [the kernel compression there](Yin_C_A1324_v1.md#rank-and-the-unregularized-logarithm).
For each \(A\) of width \(n\), compress a scalar upper bound \(K\) of \(A^*A\) to the complement of the kernel projection over \(D\).
With \(r=\operatorname{rk}_D A\) this gives
\[
           \chi(z_t)\le r\log(K+t)+(n-r)\log t .
\]
This comparison uses only \(V_b\) at each positive \(t\), with no use of C1324 (4).
Dividing by \(\log t<0\) and passing to the limit at zero along rationals yields
\[
            (1-\alpha)\operatorname{rk}_\Gamma A
                      +\alpha\operatorname{rk}_{\mathbb Q}\epsilon(A)
                     \le\operatorname{rk}_D A .                     \tag{5}
\]
Indeed the ratios in the two logarithmic traces converge to their nullities by bounded convergence.
Here \(\epsilon\) is augmentation.

Take the generators \(a_0,b_0\) of the Promislow subgroup and the \(2\)-square matrix \(W\) in [C465 (4)](Yin_C_A0465_v1.md#a-rank-one-matrix-with-augmentation-four-times-the-identity).
Its properties used here are
\[
              (a_0-1,\ b_0-1)W=0,\qquad
              \epsilon(W)=4I_2,\qquad \operatorname{rk}_\Gamma W=1 .
\]
The rank over \(D\) is at most one by the first relation, since the group map is injective.
The regular rank follows from the same relation and the nonzero product of two injective binomials in the first entry as checked in C465.
Thus (5) gives \(1+\alpha\le1\).
Every functional under consideration has only the regular component.
Apply this to both endpoints of \(z_t\) to get (3), including the rank inequality by (5).
Faithfulness follows because a group ring element of regular rank zero vanishes.

For full \(A\) we have \([(a^{-1})^*a^{-1}]=-[A^*A]\ge-z_t\) by [C1324 (7)](Yin_C_A1324_v1.md#positive-matrices-and-bounded-matrices).
The order expression for \(\lambda_D\) in C1325 and the negative of the upper endpoint in (3) give (4) by decreasing \(t\) to zero.
Finiteness from above for each full test forces regular injectivity and finite logarithm.
Using full minors as in [C1325](Yin_C_A1325_v1.md#ranks-finiteness-and-the-generated-division-ring) gives rank equality and determinant class.
In the generated ring under those conclusions the actual logarithm on its units provides the opposite inequality by C1325 (8), applied now at \(a^{-1}\) without the extra binomial.

### Passing to arbitrary groups

The [Promislow presentation](Yin_C_A0465_v1.md#a-rank-one-matrix-with-augmentation-four-times-the-identity) is finite and torsion-free, hence its group embeds in \(U\).
Let \(J\) be any torsion-free group.
Every finite set of multiplication and inequality conditions from \(J\) is realized in \(U\), by taking the universal torsion-free quotient with these finitely many generators and equations as in [C413](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words).
It maps onto the corresponding subgroup of \(J\), hence preserves the required inequalities, and is recursively presented.
Order the finite conditions by inclusion, and take an ultrafilter containing the tails of this directed set.
Extend the assignments arbitrarily to maps on \(J\).
They induce an embedding \(J\to\Gamma_*^{\mathcal U}\), using the ordinary algebraic ultrapower.
Here one can obtain the ultrafilter by maximizing the filter generated by the tails, since any set not in a maximal proper filter has its complement there.

The ultrapower embeds in the unitaries of \(D^{\mathcal U}\), a division ring by coordinatewise inversion on the set of nonzero entries.
Any violation of the nonvanishing hypothesis or any fixed instance of (2) in this division ring would hold at a common coordinate, which is impossible.
The group ultrapower is torsion-free, and any two nonidentity elements are conjugate by choosing conjugators coordinatewise on their common set of nonidentity values.
It contains the constant Promislow subgroup.
Apply (3) there and restrict to \(J\) by [the subgroup decomposition](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).
This proves all the assertions.

The argument does not force the reverse rank inequality from (1).
In particular, excluding a single product shape at the scalar \(1\) and bounding the ratios at every required inverse remain distinct problems.

## Current assessment

[Selected decision](#decision-reviewed-regularizations)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T23:12 |
| status | open |
| reason | The rank obstruction to the trivial component and the transfer under a single product exclusion await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(4), faithfulness, the full tests with no extra binomial and arbitrary torsion-free groups. |
| argument | [Argument](#argument) | Mixture, (5), Promislow subgroup, class endpoints, transfer via an algebraic ultrapower. |
| dependency | [C1324 slopes](Yin_C_A1324_v1.md#the-values-on-the-group) | Mixture before (4), for functionals on the bounded subspace alone. |
| dependency | [C1324 comparison](Yin_C_A1324_v1.md#rank-and-the-unregularized-logarithm) | Kernel compression at a positive parameter, keeping both trace components. |
| dependency | [C1325 cone](Yin_C_A1325_v1.md#extracting-a-positive-functional-at-one-element) | Rational cone expression and extension attaining either endpoint. |
| dependency | [C1325 ranks](Yin_C_A1325_v1.md#ranks-finiteness-and-the-generated-division-ring) | Full minors, generated division ring and reverse inequality from the actual logarithm. |
| dependency | [C465](Yin_C_A0465_v1.md#a-rank-one-matrix-with-augmentation-four-times-the-identity) | Equation (4) and the two ranks of the relator matrix. |
| dependency | [C413](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words) | Universal group and finite patterns at arbitrary finite marking sizes. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Restricting regular rank and positive logarithms to a subgroup. |

### Decision reviewed-regularizations

| Field | Value |
| --- | --- |
| date | 2026-12-22T23:25 |
| status | proved |
| reason | I accept the independent check of both order endpoints, the rank comparison, exclusion of the augmentation component and transfer by an algebraic ultrapower. The integer product exclusion on its own still leaves the lower rank bound and logarithms at zero open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(4), faithfulness, the full tests with no extra binomial and arbitrary torsion-free groups. |
| argument | [Argument](#argument) | Mixture, (5), Promislow subgroup, class endpoints, transfer via an algebraic ultrapower. |
| dependency | [C1324 slopes](Yin_C_A1324_v1.md#the-values-on-the-group) | Mixture before (4), for functionals on the bounded subspace alone. |
| dependency | [C1324 comparison](Yin_C_A1324_v1.md#rank-and-the-unregularized-logarithm) | Kernel compression at a positive parameter, keeping both trace components. |
| dependency | [C1325 cone](Yin_C_A1325_v1.md#extracting-a-positive-functional-at-one-element) | Rational cone expression and extension attaining either endpoint. |
| dependency | [C1325 ranks](Yin_C_A1325_v1.md#ranks-finiteness-and-the-generated-division-ring) | Full minors, generated division ring and reverse inequality from the actual logarithm. |
| dependency | [C465](Yin_C_A0465_v1.md#a-rank-one-matrix-with-augmentation-four-times-the-identity) | Equation (4) and the two ranks of the relator matrix. |
| dependency | [C413](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words) | Universal group and finite patterns at arbitrary finite marking sizes. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Restricting regular rank and positive logarithms to a subgroup. |
| review | [R1279](../audits/reviews/Yin_R_A1279_v1.md#finding) | Full independent review including C465, the extended-real comparison, generated division ring and arbitrary cardinality. |
