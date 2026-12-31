---
author: Yin
---

# Internal word lengths and the cost of transferring all the arithmetic gates

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md), the unrestricted number of extra variables in [C2804](Yin_C_A2804_v1.md#columns-with-private-positions) includes the values of every intermediate gate.
Here these can all be included with a bounded internal word length.
We compare the number of input positions with the logarithmic depth retained after a first difference is removed.

## Statement

Take the data group \(H\) and matrices \(X,W\) in [C2801 (1) and (2)](Yin_C_A2801_v1.md#statement) for prescribed weights with fixed \(C_0\).
Use as letters all the edges of the triangle construction and the central generator \(\zeta\), allowing inverses.
The signed circuit of the asserted cost can be taken so that, **on the column matrix \(W\)**, the original inputs and every intermediate and final value have all their group labels of word length at most two.

Use any discrete overgroup \(G\) of \(H\).
In the notation of [C2807](Yin_C_A2807_v1.md#statement), use an integral matrix \(Y\) with row and column sums of absolute coefficients at most \(B\), with any indicated rows factored there.
Use \(M\) sites \(d=(b_d,w_d H)\) and columns \(W_j\) with private positions.
Assume their residuals obey
\[
                \|YW_j\|_{\ell^1}\le e^{-cP},\qquad c>0,
\]
and their labels in site \(d\) lie in \(w_d\) times the ball of radius \(L_d\) in \(H\).
Use \(q\) from C2807 for the matrix **after** removing the specified differences.
Then
\[
                P(|J|-q)\le C_{B,c}\sum_d\log(2+L_d).                    \tag{1}
\]
In particular one can take \(L_d=2\) for any combination with scalar coefficients of rows of the above gate values, before placing it by \(e_{b_d}w_d\).
Neither the number of summands nor the scalar heights enter (1).
The private position hypothesis still applies.

### Consequences for a common output

In particular suppose \(G\) is torsion-free and use the simultaneous equations of C2804 (4) with injective \(Y^{(0)}\), all \(k\) rows used, \(z=\zeta,\ a=D_0/Q\), and row and column sums of absolute coefficients at most \(B\).
Use the same placement and length assumptions as in (1).
These include the equal-weight placements with arbitrary additional gate values.
Use the normalized \(Y,A\) of C2804.
On the branch \(Y=(1-z)V,\ VA=AV=I\) we have
\[
           \boxed{\quad \frac{P|J|}{M}\le
                         \frac{C_B}{M}\sum_d\log(2+L_d) .\quad}           \tag{2}
\]
Thus keeping a nonvanishing proportion of all original columns at the position count \(M=O(n P^{1-10^{-9}})\) of the signed circuit in C2801, with \(n\) the original number of columns and \(B\) fixed, requires the geometric mean of \(2+L_d\) to be at least \(\exp(c'P^{10^{-9}})\) for some \(c'>0\).
Using only the original gates and arbitrary scalar combinations gives \(M\ge c_B P|J|\).

Suppose also \(Z=\langle z\rangle\) is normal in its commensurator \(C\) in \(G\) and \(C/Z\) is torsion-free.
Then (2) holds or there is a torsion-free counterexample to **individual** finiteness in A0006, provided either \(k=1\) or \([C:H]<\infty\) and \(|J|>(k-1)[C:H]\).
The estimates themselves need neither a quotient group with kernel \(H\) nor a determinant bound on a quotient.

## Argument

### Group letters in the circuit

Use the construction in [C2801](Yin_C_A2801_v1.md#costs-and-the-final-columns), retaining separate computations of the summands in [C1108 (13)](Yin_C_A1108_v1.md#the-integral-matrix-to-be-computed).
A circuit for a scalar matrix can use just scalar operations.
Even if translations were included in such a circuit, setting them to the identity gives its augmentation with the same scalar matrix and no additional cost.
Use each batch on the specified arrays of the same role across copies, as in the circuit estimates.
Consequently these operations preserve every common support bound on the inputs, including when batches or transposes are used.
Integer shifts of array indices in the scalar kernels have no cost in group letters.

In one copy let \(V_g\) denote the upper right input block for a table as in C1108, distinct from the divided matrix in (2).
Every label in \(V_g\) is a point edge \(b\), since the operation before and the stack after the point translation are scalar.
Removed lines use row selections with the same property.
Thus the top inputs of the column matrix \(\binom{-B_*^{-1}V_{\rm tables}}{I}\), using the vertical concatenation of these blocks, have length at most one.
The bottom inputs use the identity.

On the top inputs the pivot is scalar, and each left block \(U_g\) uses only an inverse point edge \(a^{-1}\) in addition to scalar operations.
On the bottom inputs the upper blocks use \(b\).
For the lower right block \(Z\) in C1108, the [scalar middle term](Yin_C_A1108_v1.md#circuit-conventions-and-the-scalar-middle-matrix) uses \(b\) followed by \(a^{-1}\).
The correction involving \(\zeta-1\) uses at most \(\zeta\) and a diagonal line edge.
Each [diagonal line computation](Yin_C_A1108_v1.md#computing-the-diagonal-lines) of the divided arrays uses just the one diagonal edge.
For the [off-diagonal computations](Yin_C_A1108_v1.md#organizing-all-off-diagonal-terms), the only translations are the right auxiliary edge and the inverse of the left one in [C1110 (2)](Yin_C_A1110_v1.md#statement).
In particular its middle matrix acts by scalar additions on the translated inputs.
The left and right routing arrays are scalar and each summand starts afresh on the bottom inputs, as in the [batching and final cost](Yin_C_A1108_v1.md#cost-logarithmic-integral-and-consequences).
Common multipliers and the final additions use no further group edges.
This proves the asserted support bound throughout without changing the cost estimates.

### Counting the sections

For each \(d\), use [C2806 (2)](Yin_C_A2806_v1.md#statement) with the internal ball of radius \(L_d\), replacing its \(y\) by the individual group label of the tested entry and its \(z\) by the chosen row element.
The data group has radius at most two and weight bound one there.
In particular [C1108 (7)](Yin_C_A1108_v1.md#triangles-and-interpolation) uses a grid indicator for \(\delta_z\).
This gives a common choice \(T_d=\lceil C(1+L_d)^2\rceil\) in C2807 (1) with an absolute constant.
Hence \(\log(2+T_d)\le C'\log(2+L_d)\).
Use C2807 (2) with the private coordinates in the statement.
Each term retained there is at least \(cP\), proving (1).

In the common-output case the diagonal normalization multiplies each row by a group element.
It preserves the required coefficient bounds on the rows, columns and individual residuals.
Their norms are \(2D_0/Q\), exponentially small in \(P\) since \(D_0\) is polynomially bounded and
\[
           \log Q\ge (P/\log_2 P-1)\log P.
\]
Use [C2804 (1) and (3)](Yin_C_A2804_v1.md#a-matrix-factor-and-the-commensurator) on the stated branch.
Taking the difference in every row, the divided matrix has a left inverse over the rational group algebra.
Thus \(q=0\) in (1), proving (2).
For \(|J|\ge c_0 n\) and \(M\le C n P^{1-10^{-9}}\) its left side is at least \((c_0/C)P^{10^{-9}}\).
Taking the exponential of the lower bound on the mean logarithm gives the assertion.
For the gate values alone the right side is bounded by a constant depending on \(B\).
Finally the [rank alternatives of C2804](Yin_C_A2804_v1.md#columns-with-private-positions) give the last conclusion.

## Current assessment

[Selected decision](#decision-reviewed-internal-labels)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T20:22 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All internal labels at the given circuit cost, projected kernel and common-output obstruction with arbitrary extra rows. |
| argument | [Argument](#argument) | Gate decomposition, cyclic counts inside each occupied coset, private coordinates and rank cases. |
| dependency | [C2801](Yin_C_A2801_v1.md#decision-reviewed-prescribed-weights) | Circuit with prescribed weights on the given simultaneous inputs. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | Point rows, diagonal correction, computational partition and batches, including (7), (10) through (13) and (22). |
| dependency | [C1110](Yin_C_A1110_v1.md#decision-reviewed-recovery) | Two auxiliary translations separated by a scalar matrix in (2). |
| dependency | [C2806](Yin_C_A2806_v1.md#decision-reviewed-uniform-powers) | Bound on cyclic sections in the actual groups. |
| dependency | [C2807](Yin_C_A2807_v1.md#decision-reviewed-orbit-minors) | Finite integral minor estimate (2) with possible projected kernel. |
| dependency | [C2804](Yin_C_A2804_v1.md#decision-reviewed-commensurator-transfer) | Normalized inverse identities and rank alternatives. |

### Decision reviewed-internal-labels

| Field | Value |
| --- | --- |
| date | 2026-12-31T20:26 |
| status | proved |
| reason | I accept the proof. The scalar arrays preserve the indicated support before any cancellation of terms from other copies. The check of (7) of C1108 also confirms the face weight bound. The projected kernel in (1) is for the divided action, which is injective in (2) by the actual group-ring inverse. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All internal labels at the given circuit cost, projected kernel and common-output obstruction with arbitrary extra rows. |
| argument | [Argument](#argument) | Gate decomposition, cyclic counts inside each occupied coset, private coordinates and rank cases. |
| dependency | [C2801](Yin_C_A2801_v1.md#decision-reviewed-prescribed-weights) | Circuit with prescribed weights on the given simultaneous inputs. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | Point rows, diagonal correction, computational partition and batches, including (7), (10) through (13) and (22). |
| dependency | [C1110](Yin_C_A1110_v1.md#decision-reviewed-recovery) | Two auxiliary translations separated by a scalar matrix in (2). |
| dependency | [C2806](Yin_C_A2806_v1.md#decision-reviewed-uniform-powers) | Bound on cyclic sections in the actual groups. |
| dependency | [C2807](Yin_C_A2807_v1.md#decision-reviewed-orbit-minors) | Finite integral minor estimate (2) with possible projected kernel. |
| dependency | [C2804](Yin_C_A2804_v1.md#decision-reviewed-commensurator-transfer) | Normalized inverse identities and rank alternatives. |
| review | [R2797](../audits/reviews/Yin_R_A2797_v1.md#finding) | Independent review of the circuit, the cyclic section comparison and the full conditional bounds and alternatives. |
