---
author: Yin
---

# Reducing the singular part to one group label per nonperiodic orbit

After separating the periodic words, only cycles whose label product is the identity can leave zero coordinates on a torsion-free group.
The interaction between those coordinates is an affine pencil with at most one label per nonperiodic orbit.
It determines the rank, the logarithmic integral up to bounded error and whether the Moore–Penrose inverse lies in the division closure.

I obtained the reduction for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract), with consequences for [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract).
The input is the [polynomial equivalence of C1716](Yin_C_A1716_v1.md#statement).

## Statement

Let \(\Gamma\) be torsion-free, \(\mathbb F\subseteq\mathbb C\) a subfield, and
\[
           T=A_0-\sum_i A_i g_i,\qquad
           A_i\in M_n(\mathbb F),\quad A_0\ \text{invertible},\quad
           g_i\in\Gamma .
\]
For \(M_i=A_0^{-1}A_i\) assume subexponential growth as in C1716 and \(m<\infty\) nonperiodic orbits.
Use the summed trace \(\mathrm t\), \(\operatorname{rk}T=\mathrm t\mathbf1_{(0,\infty)}(|T|)\), and let \(\mathcal P\) integrate the logarithm on strictly positive singular values with that trace, also for rectangular matrices.
Write \(D_\Gamma\) for the division closure of \(\mathbb C\Gamma\) in the affiliated ring and \(T^\dagger\) for the affiliated Moore–Penrose inverse.

There exist nonnegative integers \(h_1,h_2\) and a rectangular pencil
\[
                 Z=Z_0+\sum_{\alpha=1}^m Z_\alpha v_\alpha,\qquad
                Z_\alpha\in M_{h_1,h_2}(\mathbb F),\quad v_\alpha\in\Gamma
\]
with the following properties.
The sizes and coefficients depend only on the original coefficient list and on which periodic label products equal the identity.
Each \(v_\alpha\) is a group word in the labels.
For a uniform finite \(K\) depending on the original coefficients,
\[
 \begin{split}
       \operatorname{rk}T &= n-h_1-h_2+\operatorname{rk}Z ,\\
           \mathcal P(Z)-K&\le\mathcal P(T)\le\mathcal P(Z)+K ,\\
      T^\dagger\ \text{has entries in }D_\Gamma
           &\iff Z^\dagger\ \text{has entries in }D_\Gamma .        \tag{1}
 \end{split}
\]
The logarithmic inequalities allow simultaneous negative divergence.
Empty blocks have rank and logarithmic integral zero.

More precisely \(T\) is stably equivalent, by matrices over \(\mathbb F\Gamma\) with inverses there and uniformly bounded norms in both directions, to
\[
          B=\begin{pmatrix}
              Q_1&0&U&V\\
              0&0&W&Z\\
              0&0&Q_2&0\\
              0&0&0&0
            \end{pmatrix}.                                        \tag{2}
\]
The zero diagonal blocks have sizes \(h_1,h_2\) in that order.
Each \(Q_b\) is a direct sum of identities and blocks \(I-Hu\) with \(H\) an invertible constant matrix and \(u\ne e\) in \(\Gamma\).
Let \(d_b\) be the total dimension of the latter blocks on side \(b\).
Then
\[
                      h_1+h_2+d_1+d_2\le n .                       \tag{3}
\]

## Argument

### Gauging the periodic parts

Use [C1716 (1)](Yin_C_A1716_v1.md#statement) after left multiplication by \(A_0^{-1}\).
On each periodic orbit use the same starting position for both sides.
At that position assign group element \(e\), and propagate around the directed cycle, multiplying by each successive edge label on the left until the closing step.
Apply the diagonal change of basis given by these group elements on both sides, including the same choices at positions where one space has dimension zero.
Every edge label becomes the identity, except at the closing step where it becomes the cycle product \(u\).
The terms of \(Y\) have exactly the same property by their prescribed positions.
Each crossing term still has a single label since it starts and ends at specified positions.

Work separately on the two diagonal blocks.
On an orbit with \(u=e\) they are constant matrices, so constant row and column changes over \(\mathbb F\) put them into identity and zero blocks.
On an orbit with \(u\ne e\) eliminate the successive identity pivots within each cycle, as in [C1713](Yin_C_A1713_v1.md#eliminating-a-cycle).
The same substitution works for rectangular edge maps between spaces of different sizes, including zero, since the pivot is the identity on the space of the eliminated variable.
It leaves \(I-Hu\) at the starting position with \(H\) the composition of constant edge maps.
Split \(H\) into its nilpotent part and its invertible part over \(\mathbb F\) by the stable kernel and image.
For the nilpotent part the finite inverse series reduces the block to an identity.
All these operations and their inverses are uniformly bounded on the group labels.

Put the zero coordinates last on each side.
Only orbits with \(u=e\) supplied zero coordinates, and all their changes after gauging were constant.
Between two such spaces \(Y\) contributes only constant coefficients.
The crossing terms contribute at most one group label each, with constant rectangular coefficients after projection and the indicated changes.
This proves (2) with the asserted form of \(Z\).

### Bounding dimensions before stabilization

In the polynomial equivalence of C1716 substitute one commuting variable \(x\) for every letter.
Taking determinants changes the answer by a nonzero constant since the changes are polynomially invertible.
Both pencils equal the identity at zero.
Thus
\[
           \det(I-x\sum_i M_i)=\prod_{\gamma,b}
                               \det(I-x^{p_\gamma}H_{\gamma,b}),
\]
where \(\gamma\) runs through the periodic orbits, \(p_\gamma\) is the cycle length and \(H_{\gamma,b}\) the constant return on side \(b\) before splitting off its nilpotent part.
This follows by the same successive identity eliminations.
The degree of a factor is \(p_\gamma\) times the dimension of the invertible part of the return.
That dimension bounds the contribution to \(h_b\) if \(u=e\), by eliminating with labels one and taking the kernel of \(I-H_{\gamma,b}\).
Otherwise it is exactly the contribution to \(d_b\).
The left hand side has degree at most \(n\), proving (3).

### Rank and logarithm

Every \(u\ne e\) has Haar spectral law since all its nonzero powers have trace zero.
Thus \(I-Hu\) is invertible in the affiliated ring and its inverse has entries in \(D_\Gamma\) by the adjugate formula.
The determinant polynomial has constant term one and only finitely many zeros, with locally integrable logarithm on the circle.
The trace of the absolute logarithm of the block is finite, by integrating the sum of the singular logarithms and using boundedness for the positive part.
These bounds are uniform since there are finitely many constant block choices.

Clear \(U,V\) by the first block column using \(Q_1^{-1}\), then \(W\) by the third block row using \(Q_2^{-1}\).
These shears over \(D_\Gamma\) leave \(Z\) unchanged.
Their entries and those of their inverses have uniformly bounded positive logarithmic integrals.
Indeed multiplication by a uniformly bounded matrix costs at most a constant change of threshold in the upper tail and finite sums are estimated by summing tails at divided thresholds, as in [C1710 (3)](Yin_C_A1710_v1.md#elementary-tail-comparisons).
Polar decomposition gives uniform bounds for the negative parts as well.

Apart from \(Q_1,Q_2\), the cleared matrix is \(Z\) padded by zero rows and columns up to size \(h_1+h_2\).
Invertible affiliated changes preserve rank by the product rank inequality in both directions.
Subtracting the rank of the identities added to \(T\) and accounting for any identities added to \(B\) proves the rank formula.
By [C1192 (3)](Yin_C_A1192_v1.md#a-bound-for-changing-coordinates), the absolute integral distance between rearranged logarithms with kernels placed at zero is uniformly bounded under each change.
Identity summands contribute zero logarithm and the integrals of \(Q_1,Q_2\) are uniformly bounded, proving the logarithmic assertion.

### Inner inverses

Here are details ensuring that the use of nonunitary changes does not require the Moore–Penrose inverse to transform as an ordinary inverse.
The ring \(D_\Gamma\) is closed under adjoints by minimality.
A square matrix over it invertible in the affiliated matrix ring has inverse over \(D_\Gamma\).
To see this by induction on size, multiply first by the adjoint on the left.
In the resulting Gram matrix the first diagonal entry is invertible in the affiliated ring since the first column \(c\) has a left inverse and \(c^*c\) has the same kernel as \(c\).
Its scalar inverse belongs to \(D_\Gamma\), so elimination leaves an invertible smaller matrix over \(D_\Gamma\).
This gives the inverse of the Gram matrix and hence the original inverse.

For a rectangular matrix \(A\) over \(D_\Gamma\), the existence of \(G\) over \(D_\Gamma\) with \(AGA=A\) is equivalent to \(A^\dagger\) having entries there.
Indeed for any square idempotent \(E\) over \(D_\Gamma\) the range projection is
\[
             P_E=E(E+E^*-I)^{-1}.
\]
The selfadjoint denominator \(H=E+E^*-I\) has \(H^2=I+(E-E^*)^*(E-E^*)\ge I\).
From \(HE=E^*H=E^*E\) one gets \(P_E=P_E^*\), \(P_E E=E\) and \(E P_E=P_E\).
This proves the formula and membership over \(D_\Gamma\).
Now \(P_{AG}\) projects onto the closed range of \(A\), and \(P_{(GA)^*}\) onto its initial space, since \(AG\) has the same range support and \(GA\) the same kernel as \(A\).
Thus
\[
                         A^\dagger=P_{(GA)^*}G P_{AG}.
\]
Multiplying by \(A\) on the left and right gives the corresponding support projections, verifying the formula in the affiliated ring.
The converse uses \(G=A^\dagger\).

Existence of such an inner inverse is preserved in both directions by invertible changes over \(D_\Gamma\), and by adjoining or deleting identity summands and zero rows and columns, by block multiplication.
The cleared matrix has the invertible \(Q_1,Q_2\) and the padded \(Z\).
This proves the last equivalence of (1).

## Current assessment

[Selected decision](#decision-reviewed-crossing-pencil)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T16:56 |
| status | open |
| reason | The three transfers and the dimension estimate await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A residual affine pencil with one label per nonperiodic orbit, exact rank shift, logarithmic comparison, division closure equivalence and dimension bound. |
| argument | [Argument](#argument) | Common periodic gauge, degree bound, elimination and operator range projections. |
| dependency | [C1716](Yin_C_A1716_v1.md#decision-reviewed-orbit-separation) | Stable polynomial form and support of its crossing maps. |
| dependency | [C1713](Yin_C_A1713_v1.md#decision-reviewed-cycle-determinant) | Identity pivot elimination of a cycle, extended here to varying dimensions. |
| dependency | [C1710](Yin_C_A1710_v1.md#decision-reviewed-critical-words) | Elementary tail comparisons (3). |
| dependency | [C1192](Yin_C_A1192_v1.md#decision-reviewed-unit-intervals) | Integral comparison (3) for changes of coordinates including a kernel. |

### Decision reviewed-crossing-pencil

| Field | Value |
| --- | --- |
| date | 2026-12-24T16:59 |
| status | proved |
| reason | The cycle products leave only constant singular coordinates, and each crossing has one source and target. The determinant degree bounds the dimensions before stabilization. R1677 checks the rank, logarithm and inner inverse transfers. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A residual affine pencil with one label per nonperiodic orbit, exact rank shift, logarithmic comparison, division closure equivalence and dimension bound. |
| argument | [Argument](#argument) | Common periodic gauge, degree bound, elimination and operator range projections. |
| dependency | [C1716](Yin_C_A1716_v1.md#decision-reviewed-orbit-separation) | Stable polynomial form and support of its crossing maps. |
| dependency | [C1713](Yin_C_A1713_v1.md#decision-reviewed-cycle-determinant) | Identity pivot elimination of a cycle, extended here to varying dimensions. |
| dependency | [C1710](Yin_C_A1710_v1.md#decision-reviewed-critical-words) | Elementary tail comparisons (3). |
| dependency | [C1192](Yin_C_A1192_v1.md#decision-reviewed-unit-intervals) | Integral comparison (3) for changes of coordinates including a kernel. |
| review | [R1677](../audits/reviews/Yin_R_A1677_v1.md#finding) | Independent inspection of the full stable form, dimension bound, transfers and invoked interfaces. |
