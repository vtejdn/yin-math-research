---
author: Yin
---
# Resolvent and logarithm identities for independent compression on a free product

For a sum from two free factors the regularized dimension of the kernel is the sum of two resolvent traces on the individual support spaces, plus the difference between the retained dimension and the total support dimension.
The weights entering each single factor are independent and are given by the other branch of the coset tree.
The same weights give an exact logarithmic identity, with one correction for the shared site.

I obtained the identities for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).

## Statement

In the two factor setting of [C1658](Yin_C_A1658_v1.md#statement) take \(K=B_1+B_2\), with nonzero positive summands from the respective group von Neumann algebras and \(\|B_1\|+\|B_2\|\le1\).
Let \(R_i=\operatorname{supp}B_i\), \(p_i=\tau_i(R_i)\).
Use independent sites \(Y\) of probability \(0<q\le1\), put \(A=YKY|_Y\), and use unnormalized expected traces on all corners.
For \(s>0\) write
\[
  U_i=U_{g,i}(s),\qquad Z_i=s+U_i,\qquad
  D=s+U_1+U_2
\]
at a fixed site \(g\), using the branch infima of C1658 without the entering bit.
For \(j=3-i\) take the coset of type \(i\) through \(g\), write \(E\) for the retained sites there, and use \(Z_j\) also for the diagonal of incoming weights from side \(j\) at all its sites.
These entries are independent with the stated marginal, independent also of \(E\).
Define on \(E\) and \(R_i\) respectively
\[
    C_i=E(B_i+Z_j)E|_E,\qquad
    X_i=B_i^{1/2} E Z_j^{-1} E B_i^{1/2}|_{R_i}.
\]
Then
\[
 \begin{split}
   M(s):=\mathrm t_Y\big(s(A+sI)^{-1}\big)
       &= q\mathbb E\frac{s}{D}\\
       &=q-p_1-p_2+\sum_{i=1}^2\mathrm t_{R_i}(I+X_i)^{-1},         \tag{1}\\
   \mathrm t_Y\log(A+sI)
       &=\sum_{i=1}^2\mathrm t_{E}\log C_i-q\mathbb E\log D.         \tag{2}
 \end{split}
\]
The two traces on \(E\) are taken on the respective cosets.
In particular at \(q=p_1+p_2\) there is no constant term in the second expression of (1).

## Argument

### Diagonal fractions

The branch minimizations [C1658 (4) and (5)](Yin_C_A1658_v1.md#zero-energy-and-zero-cost-competitors) apply verbatim when \(q=1\), since they only split competitors on disjoint branches.
The same splitting gives the asserted independence even for deterministic retention.
At a selected \(g\) both the inverse of \(A+sI\) and that of \(C_i\) have diagonal \(1/D\), by minimizing the respective forms at root coordinate one.
The entering bit is independent of \(D\).
This gives the first equality of (1) and also
\[
        \mathrm t_E ( Z_j^{1/2} C_i^{-1} Z_j^{1/2})
                          =q\mathbb E \frac{Z_j}{D}.
\]
On \(E\) the operator on the left is \((I+W^*W)^{-1}\) for \(W=B_i^{1/2} E Z_j^{-1/2}:E\to R_i\), and \(WW^*=X_i\).
Subtracting from the identity and using polar decomposition gives
\[
               q-q\mathbb E \frac{Z_j}{D}
                         =p_i-\mathrm t_{R_i}(I+X_i)^{-1}.
\]
Add over \(i\) and use \(Z_1+Z_2=D+s\) to prove (1).

### Integrating the fractions

Each \(U_i\) is concave and nondecreasing in \(s\) as an infimum of affine functions with nonnegative slopes.
It lies in \([0,1]\) by using only the entering coordinate, so it is uniformly Lipschitz on each compact subinterval of the positive axis, independently of the configuration.
This also gives norm Lipschitz control of the incoming diagonals.

For positive \(C,C+\Delta\) with a common strictly positive lower bound and common finite upper bound in a finite trace corner,
\[
       \mathrm t\log(C+\Delta)-\mathrm t\log C
                    =\mathrm t(C^{-1}\Delta)+O(\|\Delta\|^2).
\]
Indeed on the segment expand the logarithm about a scalar larger than the upper bound.
The series and its first derivative converge uniformly, and cyclicity gives derivative \(\mathrm t((C+t\Delta)^{-1}\Delta)\).
The resolvent identity bounds its change by \(O(\|\Delta\|^2)\).

For an increment \(h\) at positive \(s\), use \(\Delta U_i=U_{g,i}(s+h)-U_{g,i}(s)\).
The change in \(\mathrm t_E\log C_i\) is therefore
\[
                   q\mathbb E\frac{h+\Delta U_j}{D}+O(h^2),
\]
using the diagonal fraction and independence from the entering bit.
The change in \(q\mathbb E\log D\) is \(q\mathbb E[(h+\Delta U_1+\Delta U_2)/D]+O(h^2)\).
Subtracting cancels both branch increments and gives the same derivative \(M(s)/s\) as on the left of (2).
As \(s\to\infty\), each trace of a logarithm in (2) and the correction term separately equal \(q\log s+O(1/s)\) by the uniform bounds.
The constant of integration is zero, proving (2).

## Current assessment

[Selected decision](#decision-reviewed-free-compression-traces)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T13:48 |
| status | open |
| reason | The trace normalizations, shared term and extension to full retention await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two exact trace identities for the positive shift, including full retention, without hypotheses on the two rank curves. |
| argument | [Argument](#argument) | Use the incoming diagonal weights to compute both coset traces and cancel their increments in the two logarithms. |
| dependency | [C1658](Yin_C_A1658_v1.md#decision-reviewed-branch-nullity) | Branch infima, independence on a coset and the inverse diagonal. |

### Decision reviewed-free-compression-traces

| Field | Value |
| --- | --- |
| date | 2026-12-24T13:50 |
| status | proved |
| reason | I accept both identities after independent inspection of the corner traces, the common root term, the increments of the logarithms and the full retention case. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two exact trace identities for the positive shift, including full retention, without hypotheses on the two rank curves. |
| argument | [Argument](#argument) | Use the incoming diagonal weights to compute both coset traces and cancel their increments in the two logarithms. |
| dependency | [C1658](Yin_C_A1658_v1.md#decision-reviewed-branch-nullity) | Branch infima, independence on a coset and the inverse diagonal. |
| review | [R1635](../audits/reviews/Yin_R_A1635_v1.md#finding) | All positive shifts, branch independence, root normalizations, cancellations and the constant at infinity. |
