---
author: Yin
---

# Integral minors after summing one difference on each output orbit

In the factor case of [C2804 (3)](Yin_C_A2804_v1.md#a-matrix-factor-and-the-commensurator) for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md), the matrix after division acts injectively even on the permutation representation of the input positions.
One could bound its full coefficient sum by [C2805](Yin_C_A2805_v1.md#statement) and then estimate a finite minor.
We instead modify just one row for each output orbit.
This removes the logarithm of the number of input positions from the loss per position.
The result also measures the cost of a kernel on those positions.

## Statement

Take a subgroup \(H\) of any discrete group \(G\) and an integral group matrix \(V\) with \(k\) rows and \(n\) columns.
In any subset of its rows choose an element \(z_r\) of infinite order for each such row \(r\).
Let \(Y_r=(1-z_r)V_r\) in these rows and \(Y_r=V_r\) in all others.
Suppose the absolute coefficient sum of each row and of each column of **\(Y\)** is at most an integer \(B\ge1\).

Take a nonempty finite set \(D\) of distinct pairs \(d=(b_d,w_d H)\) of input coordinate and left coset, and write \(M=|D|\).
Use the left action on \(G/H\), so a group element \(g\) takes the basis vector at \(wH\) to the one at \(gwH\).
Let
\[
             \mathcal K=\ker\big(V:\mathbb C^D\longrightarrow
                                        \mathbb C[G/H]^k\big)
\]
for the restriction to those input positions.

Take finitely many columns \(W_j\in(\mathbb CG)^n,\ j\in J\), supported on these pairs.
Write \(\bar W_j\in\mathbb C^D\) for the result of summing over each pair.
Assume there are private positions \(d_j\in D\), distinct for \(j\in J\), with
\[
              (\bar W_j)_{d_l}=\delta_{jl},\qquad
              \varepsilon_j=\|YW_j\|_{\ell^1}.
\]
The norm uses all group coefficients after collection, before projection.

For \(d\in D\) take an integer \(T_d\ge1\).
For every chosen row \(r\), every group label \(g\) of \(Y_{r b_d}\), every \(s\in G\) and each \(j\), require
\[
 \#\big\{u\in\mathbb Z:g^{-1}z_r^u s\in w_d H,\quad
                       ((W_j)_{b_d})_{g^{-1}z_r^u s}\ne0\big\}\le T_d .
                                                                          \tag{1}
\]
Put \(q=\dim\operatorname{pr}_{\{d_j:j\in J\}}\mathcal K\).
Discard any \(q\) indices for which the corresponding coordinates determine this projection injectively.
For the remaining indices \(J_0\),
\[
             \boxed{\quad
             \sum_{j\in J_0}\log^+(1/\varepsilon_j)
                       \le C_B\sum_{d\in D}\log(2+T_d).
             \quad}                                                       \tag{2}
\]
Here the summand at zero is infinite, and \(C_B\) is effective.
In particular no indices are discarded if \(V\) has a left inverse over \(\mathbb CG\).
There is no bound required on the coefficients of the \(W_j\) or the size of their supports off the sections in (1).

## Argument

### Rows detecting the kernel

Write \(\bar Y,\bar V\) for the two actions restricted to the sites \(D\).
Each has only finitely many nonzero rows, indexed by output coordinate and coset.
Stack the rows of \(\bar Y\) and, for each chosen row \(r\), one additional row per orbit \(O\) of \(Z=\langle z_r\rangle\) on \(G/H\), obtained by summing the rows of \(\bar V\) at that coordinate over the orbit.
Ignore zero rows.
This stack has kernel exactly \(\mathcal K\).
Indeed \(\bar Y x=0\) says that on the chosen coordinates \(\bar Vx\) is constant on each orbit, and elsewhere it is zero.
An infinite orbit has constant zero by finite support.
On a finite orbit use the extra sum.

Fix a chosen row \(r\), and write \(z=z_r\).
As in [C2805 (1)](Yin_C_A2805_v1.md#statement), group its collected terms in \(Y\) by input column \(b_i\) and right coset \(Zy_i\).
The terms of one group are
\[
                   \sum_l p_{il} z^{m_{il}}y_i,\qquad
                       m_{i1}=0,\qquad \sum_l p_{il}=0.
\]
We take \(y_i\) at an occupied label.
The last equality follows from the factor \(1-z\).
The corresponding coefficient sum in \(V\) is \(-\sum_l p_{il}m_{il}\) by differentiating the Laurent identity at one.
No other cosets occur in \(V_r\), since a nonzero finitely supported sequence on \(\mathbb Z\) has nonzero first difference.

For an orbit \(O\) call \((i,d)\) incident if \(b_i=b_d\) and \(y_i w_d H\in O\).
Write
\[
          N_{rO}=\sum_{(i,d)\ {\rm incident}}T_d,\qquad
          L_{rO}(m)=-\sum_{(i,d)\ {\rm incident}}
                                   \Big(\sum_l p_{il}m_{il}\Big)e_d^* .    \tag{3}
\]
Thus the extra row is \(L_{rO}(m)\), and a given \(d\) belongs to at most \(B\) incidences over all \(r,O\).
We need only pairs \(r,O\) with at least one incidence.

### Small integer replacements on one orbit

Fix \(r,O\), abbreviating \(N_{rO}=N\).
Consider the products in row \(r\) of each \(YW_j\), separately for every right coset \(Zs\) with \(sH\in O\) that occurs before collection.
In one such instance each incident \((i,d)\) uses precisely the input labels \(y_i^{-1}z^u s\) in (1) with \(g=y_i\).
The product exponent is \(m_{il}+u\) and its coefficient is \(p_{il}\) times the corresponding input coefficient.
All products on the coset are included once, since each label of the input in a given coordinate has one site in \(D\).

Use common variables \(m'_{il}\) for the orbit with \(m'_{i1}=0\).
For each instance assign separate variables \(\beta_{idu}\) to the indicated input labels for each incident pair, at most \(N\) variables in that instance.
Require any two terms at the same original product exponent to have equal new exponents
\[
                               m'_{il}+\beta_{idu}.
\]
This homogeneous system has the original solution with \(\beta_{idu}=u\).
Use the spanning tree elimination of [C2805](Yin_C_A2805_v1.md#exponent-equalities-in-one-output) within each instance.
Specifically, each edge equates a difference of two offsets to a difference of two shared variables.
Set one root offset per component to zero and express each offset along the tree path.
Every remaining edge, loops included, imposes an equation on the shared variables with integer coefficients of absolute value at most \(2(N+1)\), by following its tree path and the edge.
These equations suffice, and fixing root offsets costs no constraint because only differences enter.
Once \(m'\) is given, every new product exponent can then be taken of absolute value at most \((2N+1)\|m'\|_\infty\).

Stack the resulting equations on at most \(B\) shared variables.
Their nullspace has a basis of integer solutions of maximum norm at most
\[
                              F=B!\,[2(N+1)]^B.
\]
Indeed use an invertible submatrix of order the rank, and turn on each free coordinate in turn with value the determinant of that submatrix.
Cramer's rule gives the bound including rank zero with the empty determinant.
The rows \(L_{rO}(m')\) for this basis span the original extra row, are integral and have entries of magnitude at most \(B F\).

Furthermore
\[
        |L_{rO}(m')\bar W_j|
           \le (2N+1)F
                \sum_{h:\ hH\in O}\left|((YW_j)_r)_h\right| .           \tag{4}
\]
Indeed, weight each product coefficient by the new product exponent.
The contribution from the offset cancels for each input coefficient since \(\sum_l p_{il}=0\).
What remains over the instances for \(j\) is \(-L_{rO}(m')\bar W_j\) by (3).
At each actual output label all the weights coincide, so one can collect before applying the bound on the weights.
This argument uses equalities of product exponents only where products originally met.

### A minor retaining the private coordinates

Add to the original stack the coordinate rows for the discarded sites \(d_j,\ j\notin J_0\).
Its kernel now vanishes on all private coordinates by the choice of those sites.
Hence its columns at the private coordinates are independent modulo all other columns.
Enlarge the stack by all the replacement rows.
Its kernel is contained in the previous one, so the same independence holds in the enlarged stack.
Extend the private columns there by columns from the other sites to a column basis of size \(p\le M\).
The assertion is empty if \(J_0\) is empty, so take \(p>0\).
On these basis columns choose \(p\) rows giving a nonsingular minor using only rows of \(\bar Y\), discarded coordinate rows and replacements, since the original extra rows are spanned.
This may select up to \(B\) replacements per \(r,O\).

Scale every selected replacement row by dividing by
\[
                    U_{rO}=(B+2N_{rO}+1) B!\,[2(N_{rO}+1)]^B .
\]
The absolute determinant after scaling is at least
\[
                         \exp\left(-B\sum_{r,O}\log U_{rO}\right)          \tag{5}
\]
by integrality before scaling, summing over nonempty incident lists.
Moreover
\[
          \sum_{r,O}\log U_{rO}
             \le C'_B\sum_{r,O}\log(2+N_{rO})
             \le C'_B B \sum_d \log(2+T_d).
\]
The last comparison uses \(2+\sum T_d\le\prod(2+T_d)\) on each nonempty list with multiplicities.

Every column of the selected scaled rows has absolute sum at most \(B+1+B^2\).
Indeed the ordinary action contributes at most \(B\), the coordinate rows at most one, and each incident orbit at most \(B\) by the scaling.
For \(j\in J_0\), applying these rows to \(\bar W_j\) gives a column of absolute sum at most \((B+1)\varepsilon_j\).
The ordinary action just sums coefficients of \(YW_j\) over left cosets, the coordinate rows vanish, and (4) uses disjoint output sets for distinct \(r,O\).

Express the action on \(\bar W_j\) in the column basis of the enlarged stack.
This is possible even before restricting and scaling the rows.
Its private coefficients are precisely the Kronecker values since the kernel vanishes on those coordinates.
For each \(j\in J_0\) with \(\varepsilon_j<1\), replace its private basis column in the scaled minor by this image.
This simultaneous change has determinant one, since each new column differs from the original by a combination of the nonprivate basis columns.
The determinant lower bound thus excludes zero residuals for \(J_0\).
Hadamard's inequality gives an upper bound
\[
                 (B+1+B^2)^M
                  \prod_{j\in J_0:\ \varepsilon_j<1}\varepsilon_j .
\]
Comparing with (5) proves (2).
A left inverse over the group algebra acts as a left inverse in the permutation representation, giving the last assertion.

## Current assessment

[Selected decision](#decision-reviewed-orbit-minors)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T20:19 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Total logarithmic loss for arbitrary finite columns with private cosets and chosen row differences, allowing a projected kernel. |
| argument | [Argument](#argument) | Coset action, orbit sums, integer replacements, enlarged stack and scaled minor. |
| support | [C2805](Yin_C_A2805_v1.md#decision-reviewed-interval-moments) | Grouping the terms of a difference and the elimination of shifts, given explicitly here. |
| support | [C2804](Yin_C_A2804_v1.md#decision-reviewed-commensurator-transfer) | Motivation by the integral factor with a finite left inverse. |

### Decision reviewed-orbit-minors

| Field | Value |
| --- | --- |
| date | 2026-12-31T20:22 |
| status | proved |
| reason | I accept the proof. Choosing the column basis after adding all integer replacements preserves the private coordinates in every substitution. The incidence sum charges each input at most B times and the derivative offsets cancel before any estimate on the input heights. R2796 gives an explicit constant. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Total logarithmic loss for arbitrary finite columns with private cosets and chosen row differences, allowing a projected kernel. |
| argument | [Argument](#argument) | Coset action, orbit sums, integer replacements, enlarged stack and scaled minor. |
| support | [C2805](Yin_C_A2805_v1.md#decision-reviewed-interval-moments) | Grouping the terms of a difference and the elimination of shifts, given explicitly here. |
| support | [C2804](Yin_C_A2804_v1.md#decision-reviewed-commensurator-transfer) | Motivation by the integral factor with a finite left inverse. |
| review | [R2796](../audits/reviews/Yin_R_A2796_v1.md#finding) | Independent review of both sections, with the projected kernel, finite and infinite orbits, all choices of discarded sites and the total logarithmic cost. |
