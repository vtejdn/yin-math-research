---
author: Yin
---
# Rank and omitted-zero logarithm for independent lamps shifted by a free group

Independent lamps can impose their full combined rank on a single scalar input even when all translates of their kernel projections commute.
The shift group here is free and each lamp uses two differences of shifts.
The negative part of the system's omitted-zero logarithm is at most the sum of the negative parts of the individual logarithms.
When the sum of the ranks is at most one, the individual logarithms enter an exact additive formula.

I developed this construction for Yin on 24 December 2026 UTC under [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
The rank calculation uses a tree of equations in the [regular orbit coordinates of C1376](Yin_C_A1376_v1.md#fourier-coordinates-and-rank-comparisons).
The application to projection recovery uses the [operator inputs of C429](Yin_C_A0429_v1.md#conventions-and-inputs), without access to the individual letters defining each lamp.

## Statement

Let \(n\ge1\), let \(K_i\) be countable discrete groups and take arbitrary bounded \(x_i\in\mathcal N(K_i)\) for \(1\le i\le n\).
Use the restricted wreath product
\[
   \Gamma=F(a_1,b_1,\ldots,a_n,b_n),\qquad
   W=\left(\prod_{i=1}^n K_i\right)\wr\Gamma
     =\left(\bigoplus_{g\in\Gamma}\prod_{i=1}^n K_i\right)\rtimes\Gamma ,
\]
where the free group acts by left translation.
Use left convolution, with the \(x_i\) in their respective factors at the identity site.
Use the group trace \(\tau\), summed over matrix diagonals, and actual inverses in \(L^0(\mathcal N(W))\) and its matrix rings.
Write \(\nu\) and \(\operatorname{rk}\) for the traces of the kernel and closed range projections.
For a bounded rectangular matrix \(A\) put
\[
        \mathcal P(A)=\int_{(0,\infty)}\log t\,d\mu_{|A|}(t)
\]
with the spectral measure for the summed trace, so \(\mathcal P(0)=0\).
Put
\[
    P_i=\pi_{\ker x_i},\quad p_i=\tau(P_i),\quad
    r_i=1-p_i,\quad s=\sum_{i=1}^n r_i.
\]

On inputs \((u_1,\ldots,u_n,\xi)\) define the \(2n\)-by-\((n+1)\) matrix \(B(x)\) by its output coordinates
\[
       B(x)_i=(1-a_i)u_i-(1-b_i)\xi,\qquad
       B(x)_{n+i}=x_i u_i \qquad(1\le i\le n).
\]
Let \(C=B(1-P_1,\ldots,1-P_n)\) and \(Q=\pi_{\overline{\operatorname{ran} C}}\).
Then
\[
 \begin{split}
     \nu B(x)&=(1-s)_+,\qquad
     \operatorname{rk}B(x)=\operatorname{rk}C=n+\min(1,s),\\
     \operatorname{rk}\begin{pmatrix}x_1 T_1\\ \vdots\\x_n T_n\end{pmatrix}
       &=\min(1,s),\qquad T_i=(1-a_i)^{-1}(1-b_i).
 \end{split}                                                        \tag{1}
\]
For \(r_i>0\) set \(w_i=\tau(Q_{n+i,n+i})/r_i\).
The estimates are
\[
 \begin{split}
    1/\sqrt5\le w_i\le1\quad &(r_i>0),\qquad
    0\le\mathcal P(C)\le \tfrac{n+1}{2}\log 5,\\
    \mathcal P(B(x))&\ge\mathcal P(C)+\sum_{i:r_i>0}w_i\mathcal P(x_i)
                   \ge\sum_i\min(0,\mathcal P(x_i)).
 \end{split}                                                        \tag{2}
\]
If \(s\le1\) there is an identity, allowing \(-\infty\),
\[
                 \mathcal P(B(x))=\mathcal P(C)+\sum_i\mathcal P(x_i).
                                                                        \tag{3}
\]
In particular at fixed \(n\) uniform lower bounds for the lamps give a uniform lower bound for the system.
For \(s\le1\) the system has finite logarithm exactly when all lamps do.
Integral lamps give an integral square matrix after padding by zero columns, without changing the logarithm, and its coefficient \(\ell^1\)-norm is at most \(4n+\sum_i\|x_i\|_{\ell^1}\).
If every \(K_i\) is torsion-free so is \(W\).
No order or finite quotient of any \(K_i\) is required.

When \(s=1\), \(B=B(x)\) has an affiliated-invertible Gram matrix and
\[
      B(B^*B)^{-1}B^*
        =\operatorname{diag}\big(I_n,\pi_{\overline{\operatorname{ran}x_1}},
                           \ldots,\pi_{\overline{\operatorname{ran}x_n}}\big).
                                                                        \tag{4}
\]
Thus these projections are rational in the \(x_i\), their adjoints and the shifts and inverse shifts, using only actual scalar inverses and rational constants.
In particular \(n\) independent copies of a positive lamp of rank \(1/n\) suffice to recover its kernel projection in this overgroup.

## Argument

### A random tree of equations

The [subgroup representations](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) preserve the spectral projections and traces of the lamps.
The last \(n\) equations of \(B(x)\) and \(C\) impose the same constraints \(u_i=P_i u_i\).
The translates of all \(P_i\) commute and those at distinct pairs of a site and an index are independent under the product trace.
A product of these projections followed by a nonidentity shift has trace zero by the wreath product coordinates.
Thus we may compute the kernel dimension of \(C\) on random copies of \(\ell^2(\Gamma)\), with usual left shifts and \(P_i\) acting diagonally by independent Bernoulli variables of means \(p_i\) at the vertices \(g\in\Gamma\).
Indeed, commuting the shifts to the right in any word shows that the expected diagonal at the identity gives precisely the group trace.
This suffices for spectral measures by bounded polynomial approximation, and for kernel projections by taking the limit of \((I+j C^*C)^{-1}\) as \(j\rightarrow\infty\).

Keep every column \(\xi(g)\), and keep \(u_i(g)\) exactly when its Bernoulli variable is one.
Write \(Z\) for the first \(n\) rows on these retained columns.
Before deletion, the row vertex of type \(i\) at \(g\) has neighbors
\[
                 u_i(g),\quad u_i(a_i^{-1}g),\quad
                       \xi(g),\quad \xi(b_i^{-1}g).
\]
The edges within a single site form a tree joining all its vertices.
Contracting these trees leaves the Cayley tree of the displayed free generators.
Consequently the original graph is a tree, and deleting columns leaves a forest.
All coefficients on its edges are signs, which can be removed by changing signs successively at vertices along the unique paths from a root.

Call a retained column active if some square-summable vector in \(\ker Z\) is nonzero there.
Call a row active if it neighbors an active column.
Column activity is measurable by positivity of the corresponding kernel projection diagonal, using the zero constraints on discarded columns.
Row activity is then measurable as well.
These sets are equivariant for right translations of the indices with the corresponding relabelling of the Bernoulli variables.

Restrict \(Z\) to active columns and active rows.
Extension by zero identifies its kernel with the original kernel, since every excluded row vanishes on the active columns.
Its adjoint is injective.
Indeed, let \(v\) be a kernel vector of the restriction and \(w\) a vector in its adjoint kernel.
Cut an edge joining an active column \(c\) to a row \(j\).
Sum the row equations for \(v\), multiplied by the conjugate entries of \(w\), over the component of \(j\) after the cut, using the equations before the cut.
Absolute convergence follows from bounded degrees and Cauchy–Schwarz.
All columns in that component cancel by the adjoint equations, leaving just \(\pm v(c)\overline{w(j)}=0\).
Choose \(v(c)\ne0\) and conclude that \(w(j)=0\).
This works at every active row.

For any equivariant measurable field of partial isometries between the column and row spaces, the expected sums of the identity diagonals of its two support projections agree.
In fact the first sum expands into the expected squared moduli of the entries from the identity to all sites \(g\), summed over both types of indices.
Right translation by \(g^{-1}\) changes these in law to the entries from \(g^{-1}\) to the identity, giving the other sum by Tonelli's theorem.
Apply this to the polar partial isometry of the restriction, extended by zero, which is measurable and equivariant by spectral approximation.
Its final projection is the active row projection and its initial projection is the active column projection minus the kernel projection.
Writing \(L,U_i,R_i\) for the probabilities of activity of a \(\xi\) column, a \(u_i\) column and a row of type \(i\), respectively, we obtain
\[
                         \nu C=L+\sum_i(U_i-R_i).                      \tag{5}
\]

### The probability comparison

Cut a column-to-row edge in the tree before random deletions.
Call the incoming branch successful at the row when the column survives and on its side of the cut there is a square-summable solution with that column value one.
As for activity, this event is measured by the kernel projection of the equations on that side.
It depends only on the variables there.
The incoming branches at a row are independent.

To satisfy a row with a given nonzero value at one neighboring column, some other incoming branch must be successful.
Conversely, scale a solution from any such branch and put zero on the other branches.
At a column one must satisfy all incident rows, except the cut row for a branch event.
These choices on disjoint branches can be joined since there are only finitely many neighbors.
In particular a row is active exactly when at least two incoming branches succeed.

Fix a row type \(i\) and abbreviate \(p=p_i,\ q=1-p,\ U=U_i,\ R=R_i\).
Let \(u\) be the success probability from a \(u_i\) column and \(1-t\) that from a \(\xi\) column at this row.
The two edges of each kind have the same probabilities since their rooted branches have the same tree of vertex types and the same independent deletion laws.
Indeed each vertex has fixed neighbor counts of every type and we have removed one neighbor of the same type in the two branches.
Signs do not affect success.
The other row at a \(u_i\) column and the cut row at a \(\xi\) column give respectively
\[
             u=p[1-(1-u)t^2],\qquad L=(1-t)[1-t(1-u)^2].
\]
Using both rows at a \(u_i\) column and excluding zero or one success at a row gives
\[
 \begin{split}
       U&=p[1-(1-u)t^2]^2,\\
       R&=1-(1-u)^2t^2-2u(1-u)t^2-2(1-t)(1-u)^2t .
 \end{split}
\]
For \(p<1\) substitute \(1-u=q/(1-pt^2)\) and collect terms to get
\[
              R-U-qL=
        \frac{pqt(1-t)^2[p(1+t+t^2)+t]}{(1-pt^2)^2}\ge0 .
\]
For \(p=1\), if \(t<1\) then \(u=1\) and \(R=U=1\), while \(t=1\) gives \(R=U=u^2\).
Thus (5) gives \(\nu C\le(1-s)L\le(1-s)_+\).
Conversely the allowed columns have total trace \(1+\sum_i p_i\) and the first \(n\) rows can cost at most \(n\) in dimension.
This proves the nullity and rank of \(B(x)\) in (1).
Differences \(1-a_i,1-b_i\) are affiliated units because the shifts have infinite order, so their fixed vectors on the regular space vanish.
Eliminating the diagonal pivots \(1-a_i\) in the affiliated ring leaves the column of \(x_i T_i\) and proves the remaining rank formula.

### The logarithm of the projection model

We adapt the [finite integral determinant estimate in C429](Yin_C_A0429_v1.md#a-bound-for-the-one-atom-model) to \(C\) alone.
The free group has finite quotients separating every prescribed ball.
Indeed extend the partial left translations of its free generators on a large ball to permutations of that ball.
Every nontrivial reduced word of length at most the radius moves the identity, since its successive suffixes stay in the ball.
Taking the ball of twice the desired radius separates the required elements in the finite group generated by these permutations.

On the regular action of each such finite group use independent Bernoulli diagonal entries with the same means.
Form the resulting integer matrix for \(C\) and normalize the spectral measure of its Gram matrix by the group size.
The expectations of these measures converge in moments to the spectral measure of \(C^*C\).
Each fixed moment uses just finitely many words, and all equalities of sites visited in those words and all return tests eventually agree with the free group.
The operator norms of the matrices for \(C\) are bounded by \(5n\) by summing the bounds for their entries, so this gives weak convergence on a common compact interval.

In each finite model the product of nonzero Gram eigenvalues is a positive integer, by the lowest nonzero coefficient of the characteristic polynomial up to sign.
For \(0<\epsilon<1\), use the continuous majorant of the logarithm with value zero at zero that equals \(\log t\) above \(\epsilon\) and is linear from zero to \(\log\epsilon\) below it.
Its integral is nonnegative in every model, hence in the limit.
These majorants decrease to the logarithm with zero omitted as \(\epsilon\downarrow0\).
This proves \(\mathcal P(C)\ge0\).
The positive Gram spectrum has mass \(m=n+\min(1,s)\) and first moment \(4n+s\) by the trace of the squared entries.
Concavity gives
\[
        \mathcal P(C)\le\tfrac m2\log((4n+s)/m)\le\tfrac{n+1}2\log 5.
\]

### From projections to the given lamps

Put \(D=\operatorname{diag}(I_n,x_1,\ldots,x_n)\) and \(E=\operatorname{diag}(I_n,1-P_1,\ldots,1-P_n)\).
Then \(B(x)=DC,\ Q\le E\), and \(D\) is injective on \(E\).
As in [C1532 on matching supports](Yin_C_A1532_v1.md#logarithms-on-moving-subspaces), we have
\[
                  \mathcal P(B(x))=\mathcal P(C)+\mathcal P(DQ).      \tag{6}
\]
Indeed \(C\) maps its initial support onto a dense subspace of \(Q\), and \(DQ\) maps \(Q\) injectively onto a dense subspace of its final support.
Identify the first and last spaces with \(Q\) by the polar isometries.
Apply [bounded determinant multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) on this corner and rescale its normalized trace.
The bounded theorem includes determinant zero, and the first summand is finite.

For \(\epsilon>0\) put \(H=D^*D+\epsilon E\) in the corner \(E\).
With logarithms taken on the indicated corners,
\[
                   \log_Q(QHQ)\ \ge\ Q(\log_E H)Q .                   \tag{7}
\]
Indeed for \(v\ge0\), compressing \((H+vE)^{-1}\) to \(Q\) gives at least the inverse of \(QHQ+vQ\), by eliminating the complementary block and subtracting a positive term before inversion.
Integrate this inequality using
\(\log t=\int_0^\infty((1+v)^{-1}-(t+v)^{-1})\,dv\).
This proves the needed compression directly, as in the [argument of C1532](Yin_C_A1532_v1.md#logarithms-on-moving-subspaces).

The trace-preserving expectation of \(Q_{n+i,n+i}\) onto the origin \(K_i\) algebra lies in the span of \(1,P_i\).
Indeed \(Q\) belongs to the matrix algebra generated in the von Neumann sense by the shifts and the \(P_i\).
For words, a nonidentity net shift gives zero expectation, and with identity net shift all lamp factors apart from this one are replaced by their traces.
The assertion follows by normality and finite dimensionality of the span.
Since \(Q\le E\), this expectation is \(w_i(1-P_i)\) for \(r_i>0\), and zero otherwise.
In particular \(w_i\le1\).

For the lower bound take the \(i\)-th column \(Y\) of \(C\).
For \(\delta>0\) one has \(Q\ge Y(Y^*Y+\delta)^{-1}Y^*\) by polar decomposition, and
\[
                  Y^*Y=2-a_i-a_i^{-1}+1-P_i\le3-a_i-a_i^{-1}.
\]
Compress to coordinate \(n+i\), use order reversal of inversion and let \(\delta\downarrow0\).
This gives
\[
           Q_{n+i,n+i}\ge (1-P_i)(3-a_i-a_i^{-1})^{-1}(1-P_i).
\]
The inverse on the right has trace \(1/\sqrt5\), by integrating \((3-2\cos t)^{-1}\) against normalized circle measure, or by substituting \(\tan(t/2)\).
Its expectation onto the origin lamp is scalar since each nonzero power of \(a_i\) has zero expectation there.
This proves the lower bound on \(w_i\).

Take the trace in (7) and divide by two.
On the right the first \(n\) coordinates contribute at most \(n\log(1+\epsilon)/2\), tending to zero.
Each remaining coordinate with \(r_i>0\) contributes exactly
\[
            \tfrac{w_i}2\,\tau\!\left(
                \log_{1-P_i}(x_i^*x_i+\epsilon(1-P_i))\right).
\]
Let \(\epsilon\downarrow0\) using monotone convergence with bounded upper parts.
The left side tends to \(\mathcal P(DQ)\) since \(DQ\) is injective on \(Q\).
This and (6) give (2).
If \(s\le1\), then \(\tau Q=n+s=\tau E\), so \(Q=E\) by faithfulness and \(DQ=D\).
Equation (6) now yields (3).

### Rational recovery at total rank one

For \(s=1\), (1) gives injectivity of \(B\), hence invertibility of \(B^*B\) in affiliated matrices.
By polar decomposition the left side of (4) is the closed range projection.
It lies under the right side of (4) and both have trace \(n+1\), giving equality.
The [Gram elimination of C132](Yin_C_A0132_v1.md#argument) applies since every leading principal block is the Gram matrix of injective columns of \(B\).
Inverting these blocks successively uses actual scalar Schur complement inverses and preserves the rational coefficients.
For a positive lamp the complement of the closed range projection is its kernel projection.
This proves the recovery assertion.
The integrality and norm claims follow by counting terms in the rows, and torsion-freeness follows first in the direct sum and then in its extension by \(\Gamma\).

## Current assessment

[Selected decision](#decision-reviewed-independent-lamps)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T08:27 |
| status | open |
| reason | The tree calculation, the logarithm estimates and the rational recovery formula await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact rank for independent lamps, a weighted lower bound and an additive identity for the omitted-zero logarithm, and rational recovery at total rank one. |
| argument | [Argument](#argument) | Active vertices and a branch probability inequality compute the rank, finite integer models and compression control the logarithm, and Gram elimination recovers the projections. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Subgroup inclusions preserve spectral supports, traces and affiliated operations. |
| dependency | [FK52 U001](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded determinant multiplicativity on a finite tracial corner including determinant zero in (6). |
| dependency | [C132](Yin_C_A0132_v1.md#decision-maximal-fiber) | Scalar Gram elimination for the actual inverse in (4). |
| support | [C1376](Yin_C_A1376_v1.md#decision-reviewed-regular-lamp-rank) | Regular orbit coordinates adapted here to independent Bernoulli projections. |
| support | [C429](Yin_C_A0429_v1.md#decision-reviewed-recovery-in-overgroups) | Operator inputs and the finite integral determinant estimate adapted to the projection model. |
| support | [C1532](Yin_C_A1532_v1.md#decision-reviewed-boundary-logarithm) | Matching supports and the resolvent proof of logarithmic compression, given here also for a possibly divergent limit. |
| support | [HP03 U001](../audits/literature/HP03/Yin_U001.md#hp03-u001) | Attribution for operator Jensen compression, established directly in (7). |

### Decision reviewed-independent-lamps

| Field | Value |
| --- | --- |
| date | 2026-12-24T08:35 |
| status | proved |
| reason | I accept the tree calculation and the projection model. Restriction to the active vertices gives an exact dimension balance. The trace of each diagonal range block controls its own lamp cost, and at total rank one equality of the range supports recovers the projections. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact rank for independent lamps, a weighted lower bound and an additive identity for the omitted-zero logarithm, and rational recovery at total rank one. |
| argument | [Argument](#argument) | Active vertices and a branch probability inequality compute the rank, finite integer models and compression control the logarithm, and Gram elimination recovers the projections. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Subgroup inclusions preserve spectral supports, traces and affiliated operations. |
| dependency | [FK52 U001](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded determinant multiplicativity on a finite tracial corner including determinant zero in (6). |
| dependency | [C132](Yin_C_A0132_v1.md#decision-maximal-fiber) | Scalar Gram elimination for the actual inverse in (4). |
| support | [C1376](Yin_C_A1376_v1.md#decision-reviewed-regular-lamp-rank) | Regular orbit coordinates adapted here to independent Bernoulli projections. |
| support | [C429](Yin_C_A0429_v1.md#decision-reviewed-recovery-in-overgroups) | Operator inputs and the finite integral determinant estimate adapted to the projection model. |
| support | [C1532](Yin_C_A1532_v1.md#decision-reviewed-boundary-logarithm) | Matching supports and the resolvent proof of logarithmic compression, given here also for a possibly divergent limit. |
| support | [HP03 U001](../audits/literature/HP03/Yin_U001.md#hp03-u001) | Attribution for operator Jensen compression, established directly in (7). |
| review | [R1570](../audits/reviews/Yin_R_A1570_v1.md#finding) | Independent verification of the random tree and all endpoint cases, finite integral comparison, weight bounds, omitted-zero identity and projection recovery. |
