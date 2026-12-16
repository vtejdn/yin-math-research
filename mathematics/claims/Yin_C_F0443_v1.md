---
author: Yin
---

# Uniform exclusion of a skew phase on compact annuli

<a id="statement"></a>
## Near kernels of a matrix and its transpose

Use [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) with (L-off), (D-trunc) and centered strict upper entries of second absolute moment \(1/n\).
Let \(X=\sum c_\beta W_\beta\), with fixed active complex coefficients of squared moduli summing to one, \(M=X-zI\).
For each size use any one deterministic phase vector \(p\), \(P=\operatorname{diag}(p_i)\), \(|p_i|=1\).
Write
\[
              E=(X^\circ)^{\mathsf T}P+P X^\circ,\qquad
               \mathcal E_n(p)=n^{-1}\mathbb E\|E\|_{\rm HS}^2
\]
with the diagonal removed from \(X\), as in the [marked direction test](Yin_C_F0441_v1.md#statement).

Fix \(0<r\le R<\infty\).
There exists \(\delta>0\) such that for each fixed \(K\ge1\) there exist \(\xi,c>0\) with the following property.
For all large \(n\) with \(\mathcal E_n(p)\le\xi\), with failure probability at most \(e^{-c n}\), there are **no** \(r\le|z|\le R\), \(F\subset[n]\) of size at most \(\delta n\), and vectors \(y,w\in\mathbb C^n\) satisfying, for \(I=F^c\),
\[
 \begin{split}
        &\|y_I\|=1,\qquad
                        \max_{i\in I}|y_i|\le K/\sqrt n,\\
        &\|My\|+\|M^{\mathsf T}w\|+\|w_I-P_I y_I\|\le\xi.                \tag{1}
 \end{split}
\]
The coordinates of both vectors on \(F\) can be arbitrary.
The event is simultaneous in the stated variables for the specified deterministic \(p\).
This strengthens the [paired-kernel argument](Yin_C_F0401_v1.md#paired) for application in [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).

<a id="rows"></a>
## A finite family of conditional tests

Take \(\omega>0\) in the [conditional rectangle test (8)](Yin_C_F0401_v1.md#linear) for \(\lambda=1/4\).
Only its single-size linear estimate is used.
The proof freezes all the diagonals and uses just (L-off), centering, the second moments and independence of the cross entries.
Thus this test imposes no extra diagonal moment condition and works also at deterministic \(z\).
Choose \(0<\delta<\min(\omega/20,1/100)\), before \(K\).

Allow for now any \(F\) of size at most \(2\delta n\), \(I=F^c\), and \(J\subset I\) of size at most \(\delta n\).
Use the subspace
\[
     \mathcal V=\mathbb C^{F\cup J}
               +\operatorname{ran}\big(X_{I,F}\big)
               +\operatorname{ran}\big(P_I^{-1}(X^{\mathsf T})_{I,F}\big)
\]
with zero extension on \(F\) for the last two summands.
Its dimension is at most \(7\delta n\).
For any \(A\subset I\) of size \(\lceil n/4\rceil\), \(B=I\setminus A\), it uses no edges from \(A\) to \(B\).
Take \(\nu=1/(20K^2)\) and obtain \(h>0\) from that test at input threshold \(1/(4\sqrt n)\).
Use a fixed sufficiently fine finite net of spectral levels on the annulus, specified below.
Except with exponentially small probability, simultaneously for all these sets and net points \(z_0\), every \(u\in\mathcal V\) with at least \(\nu n\) coordinates of modulus at least \(1/(4\sqrt n)\) on \(B\) has
\[
                |((X-z_0 I_n)u)_i|>h/\sqrt n
                             \quad\text{on at least } n/8
                                              \text{ sites of }A.      \tag{2}
\]
Absorb the threshold factor into \(h\).
Use the conditional probability estimate separately for each choice and sum over at most \(8^n\) set choices and the finite net.
The space need not be independent of any entries outside the cross.

<a id="clipping"></a>
## Uniform effect of the small skew error

Write \(D_i=X_{ii}\).
For the defect \(E\), let \(J_0\) be the deterministic set of columns in which the sum of the entry variances is greater than \(\sqrt{\xi}\).
Then \(|J_0|\le\sqrt{\xi}\,n\).
For any fixed \(\epsilon,\lambda_0>0\), choosing \(\xi\) sufficiently small, except with probability exponentially small in \(n\), every \(u\) vanishing on \(J_0\) satisfies
\[
               |(E u)_i|\le\epsilon\|u\|/\sqrt n
                                      \quad\text{off }\lambda_0 n
                                                      \text{ sites}.    \tag{3}
\]
This is the [clipping argument for the skew defect](Yin_C_F0401_v1.md#skew) with fixed thresholds.
Indeed in each triangle the centered entries are independent.
For unit inputs off \(J_0\) the sum of expected squares of the triangle output is at most \(\sqrt\xi\), by the column bound and centering.
The supremum of the expected clipped averages at a fixed multiple of \(\epsilon/\sqrt n\) is therefore \(O(\xi^{1/4}/\epsilon)\) by Cauchy–Schwarz.
The [symmetrization and contraction estimate](Yin_C_F0398_v1.md#spread) bounds the remaining expected supremum by \(O(\sqrt\xi/\epsilon)\), since the expected squared Hilbert–Schmidt norm is at most \(n\xi\).
Apply bounded differences over independent rows of each triangle, allowing fixed positive tolerances and summing over both triangles and real and imaginary parts.
This proves (3).
We also use the [ordinary leakage estimate](Yin_C_F0399_v1.md#proof) for \(X^\circ\) and its transpose, simultaneously for all vectors with any fixed allowed exceptional fraction and exponentially small failure.
For the transpose one can conjugate the adjoint estimate.
Finally for any fixed \(\epsilon>0\) the set of sites with \(|D_i|>\epsilon\) has size at most \(\delta n/2\) with the same type of failure, by (D-trunc) and concentration of independent indicators.

<a id="exclusion"></a>
## Comparing both equations at the same level

Suppose (1) holds.
Enlarge \(F\) by \(J_0\) and the sites \(|D_i|>1\), and use \(I\) for its new complement.
Choose the bound on this last exceptional fraction also at most \(1/(16K^2)\), and take \(\sqrt\xi\le\min(\delta/2,1/(16K^2))\).
The new size bound on \(F\) is \(2\delta n\), and \(\|y_I\|^2\ge7/8\) by the original cap.
Write \(v=w_I-P_I y_I,\ \|v\|\le\xi\).
The two equations restricted to \(I\), adding the first after multiplication by \(P_I\) to the second, give
\[
 \begin{split}
                 2zP_I y_I={}& E_{I,I}y_I+
                       2P_I\operatorname{diag}(D_i)_{i\in I}y_I
                   +P_I X_{I,F} y_F+(X^{\mathsf T})_{I,F}w_F\\
                        &+(M^{\mathsf T})_{I,I}v+e,\qquad \|e\|\le\xi .
 \end{split}                                                           \tag{4}
\]
Both spectral terms have the same sign since the second equation uses the transpose.

For any fixed \(0<\tau<1\), after choosing \(\xi\) sufficiently small there is \(J\subset I,\ |J|\le\delta n\), such that the sum of the terms on the right other than the two involving \(F\) has norm at most \(2r\tau\) on \(I\setminus J\).
Indeed apply (3) to \(y_I\) extended by zero, with tolerance \(\epsilon\) and allowed fraction \(\delta/4\).
Remove the sites with \(|D_i|>\epsilon\), at most \(\delta n/2\).
For the \(v\) term on \(I\), use ordinary leakage with allowed fraction \(\delta/4\) and the norm bound \(1+R\) for the diagonal.
The remaining error norm is at most \(3\epsilon+(C_\delta+2+R)\xi\).
Take first \(\epsilon\) and then \(\xi\) sufficiently small.
Dividing (4) by \(2zP_I\) and using the definition of \(\mathcal V\) gives \(u\in\mathcal V\) with \(u_F=y_F\) and \(\|u-y\|\le\tau\).

The vector \(y\) has at least \(n/(2K^2)\) coordinates on \(I\) of modulus at least \(1/(2\sqrt n)\) by its squared norm and cap.
For sufficiently small \(\tau\), \(u\) has at least \(n/(4K^2)\) coordinates there of modulus at least \(1/(4\sqrt n)\), since at most \(16\tau^2 n\) fail the difference test at \(1/(4\sqrt n)\).
Select \(A\) leaving at least \(\nu n\) of them on \(B\).
For a net point \(z_0\) within \(\tau\) of \(z\), on \(I\) use
\[
   (X-z_0 I_n)u= My+X^\circ(u-y)
       +(\operatorname{diag}(D_i)-z_0 I_n)(u-y)+(z-z_0)y .
\]
The second term has coordinate modulus at most \(C_*\tau/\sqrt n\) outside \(n/32\) sites by ordinary leakage.
The other terms together have norm on \(I\) at most \(\xi+(2+R)\tau\).
Take \(\tau\) small enough that \(C_*\tau<h/2\) and, with \(\xi\le\tau\), fewer than \(n/32\) coordinates of this last sum can exceed \(h/(2\sqrt n)\).
Use a finite \(\tau\)-net.
These choices precede the final choice of \(\xi\) in (3) and (4).
This contradicts (2).
All probability costs are exponentially small at the fixed choices.

## Current assessment

[Selected decision](#decision-annulus-reviewed)

## Assessment history

### Decision annulus-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T20:35 |
| status | open |
| reason | The two restricted equations determine the ordinary vector approximately from the exceptional columns. Independent cross rows then test this space uniformly over a finite net. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Skew phase exclusion](#statement) | A fixed phase and small mean defect on an entire annulus, with arbitrary exceptional coordinates. |
| argument | [Conditional rectangle](#rows) | Full proof from choosing the dimension and the conditional testing spaces. |
| support | [Defect estimates](#clipping) | Bounded differences, the sparse deterministic removal and the ordinary leakage bound. |
| support | [Opposite near kernels](#exclusion) | Comparison on the ordinary rows, construction of the witness and contradiction on a net. |
| dependency | [Independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Array model and independence of diagonals. |
| dependency | [Marked direction test](Yin_C_F0441_v1.md#statement) | Definition of the phase energy. |
| support | [Paired-kernel argument](Yin_C_F0401_v1.md#paired) | Earlier formulation of the obstruction at a random level. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scalar planar research scope. |
| dependency | [Conditional rectangle test (8)](Yin_C_F0401_v1.md#linear) | Exponential failure at a deterministic level with an independently determined space. |
| dependency | [Clipping argument for the skew defect](Yin_C_F0401_v1.md#skew) | Clipping argument for the skew defect adapted to a fixed tolerance. |
| dependency | [Symmetrization and contraction estimate](Yin_C_F0398_v1.md#spread) | Symmetrization on the two independent-row triangles separately. |
| dependency | [Ordinary leakage estimate](Yin_C_F0399_v1.md#proof) | Uniform ordinary leakage with fixed exceptional fraction. |

### Decision annulus-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T20:44 |
| status | proved |
| reason | The independent review confirms uniformity in the sample-dependent sites, vectors and spectral parameter with the phase fixed before sampling. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Skew phase exclusion](#statement) | A fixed phase and small mean defect on an entire annulus, with arbitrary exceptional coordinates. |
| argument | [Conditional rectangle](#rows) | Full proof from choosing the dimension and the conditional testing spaces. |
| support | [Defect estimates](#clipping) | Bounded differences, the sparse deterministic removal and the ordinary leakage bound. |
| support | [Opposite near kernels](#exclusion) | Comparison on the ordinary rows, construction of the witness and contradiction on a net. |
| dependency | [Independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Array model and independence of diagonals. |
| dependency | [Marked direction test](Yin_C_F0441_v1.md#statement) | Definition of the phase energy. |
| support | [Paired-kernel argument](Yin_C_F0401_v1.md#paired) | Earlier formulation of the obstruction at a random level. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scalar planar research scope. |
| dependency | [Conditional rectangle test (8)](Yin_C_F0401_v1.md#linear) | Exponential failure at a deterministic level with an independently determined space. |
| dependency | [Clipping argument for the skew defect](Yin_C_F0401_v1.md#skew) | Clipping argument for the skew defect adapted to a fixed tolerance. |
| dependency | [Symmetrization and contraction estimate](Yin_C_F0398_v1.md#spread) | Symmetrization on the two independent-row triangles separately. |
| dependency | [Ordinary leakage estimate](Yin_C_F0399_v1.md#proof) | Uniform ordinary leakage with fixed exceptional fraction. |
| review | [Independent review](../audits/reviews/Yin_R_F0447_v1.md#finding) | Both residual equations, truncation, exceptional columns, the cap, the parameter choices and the exponential failure estimate. |
