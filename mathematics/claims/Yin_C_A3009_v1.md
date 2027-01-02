---
author: Yin
---

# How the dimension of the weights affects the loss for small overlaps

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), I considered on 2 January 2027 UTC the operator weights of [C3007](Yin_C_A3007_v1.md#positive-operator-weights) when the letters differ from the identity on small subspaces.
The spectral estimate of [C3008](Yin_C_A3008_v1.md#a-bound-for-positive-operator-weights) does not distinguish dimensions of the weights.
Here the leading loss for weights of size at most \(d\) can be attained using just \(d+1\) letters when that many are available.
The estimate follows by counting the excess trace of a sum of projections in the complement of a single column.

## Statement

### Loss for weights of bounded dimension

Use \(C_i,T_i,E(C;T)\) as in C3007, with probability traces \(\tau,\sigma\) in the two finite von Neumann algebras and \(\sum_{i=1}^m T_i=I\), \(m\ge2\).
Suppose \(P_i\) are projections in the first algebra and
\[
           0\le I-C_i\le P_i,\qquad
           \alpha=\max_{i\ne j}\|P_iP_j\|,\qquad
           \gamma=(m-1)\alpha<1 .
\]
As in C3007 we require each \(C_i\) to be boundedly invertible.
Set
\[
      a=\min_{i\ne j}\tau(P_iP_j),\qquad b=\max_{i\ne j}\tau(P_iP_j).
\]
These are nonnegative by cyclicity.
For \(d\ge1\) an integer let \(E_d(C)\) be the supremum of \(E(C;T)\) over ordinary matrix weights of common size at most \(d\), with probability trace.
Let \(E_\infty(C)\) allow weights in all the tracial algebras of C3007.
Put \(s=\min(m,d+1)\), using \(s=m\) at infinity.
If \(P_i C_i P_i\le\epsilon P_i\) with \(0\le\epsilon\le1\), then
\[
 \boxed{
     \frac{s a}{4(1+\gamma)}
            \left(\frac{1-\epsilon}{1+(s-1)\epsilon}\right)^2
            \le E_d(C)\le \frac{s b}{4(1-\gamma)} .}                  \tag{1}
\]
The lower bound holds already at the \(s\) coordinate projections compressed to coordinate sum zero on any \(s\) selected letters, and zero weights on the other letters.
The upper bound needs no improvement on \(\epsilon=1\).
In particular, when \(a>0,\ b/a\to1,\ \gamma+m\epsilon\to0\), the asymptotic value is \(sa/4\) with relative error tending to zero uniformly in \(d\), including infinity.

### A bound using only the weights

For \(\|T_i\|<1\) put \(Z_i=T_i(I-T_i)^{-1}\).
In ordinary size \(d\), or with \(d=\infty\) in the general case,
\[
                 \sum_{i\ne j}\sigma(Z_i Z_j)\le \min(m,d+1).         \tag{2}
\]
If all \(\|T_i\|\le\rho<1\), the left side is also at most \(1/(1-\rho)\).
For sizes at most \(d\) the bound in (2) is attained at the very weights in (1).

## Argument

### The complement of the column of square roots

Use the column \(Q=(T_i^{1/2})_i\), the projection \(P=I-QQ^*\) and the injections \(\iota_i\) into the \(m\)-fold sum, as in the [block compression of C3007](Yin_C_A3007_v1.md#recovering-the-normalized-matrix-by-compression).
Use \(\mathrm t\) for the trace summed on this \(m\)-fold index with all original traces normalized.
For \(\|T_i\|<1\) the columns
\[
                  U_i=P\iota_i(I-T_i)^{-1/2}
\]
are isometries because \(\iota_i^*P\iota_i=I-T_i\).
Their pair products off the diagonal are \(-Z_i^{1/2}Z_j^{1/2}\).
Set
\[
        A=\sum_i U_i U_i^*
               =P\operatorname{diag}\big((I-T_i)^{-1}\big)P .
\]
Then \(P\le A\le mP\), since the inverses dominate the identity and each range projection is supported on \(P\).
Also \(\mathrm t A=m\) while \(\mathrm t P=m-1\).
Thus \(A-P\ge0\) has trace one and
\[
       \sum_{i\ne j}\sigma(Z_i Z_j)
           =\mathrm t(A^2)-\mathrm t A
           =\mathrm t(A(A-P))\le\|A\| .
\]
The first equality uses cyclicity and the isometry of each column.
In ordinary size \(d\), the ordinary unnormalized trace of \(A-P\) is \(d\).
Hence \(\|A\|\le 1+d\).
This gives (2), and the bound in terms of \(\rho\) follows directly from the diagonal formula for \(A\).

### The trace of the square

Write \(D_i=I-C_i\).
It is supported on \(P_i\) since the form vanishes on the orthogonal complement.
In particular \(C_i\) commutes with \(P_i\).
Use \(G,H\) in [C3007 (4)–(5)](Yin_C_A3007_v1.md#factoring-out-the-separate-spectral-laws).
The off-diagonal entries of \(G\) are
\[
           D_i^{1/2}D_j^{1/2}=D_i^{1/2}P_iP_jD_j^{1/2}
\]
and have norm at most \(\alpha\).
Thus \(\|G-I\|\le\gamma\) by summing the off-diagonal quadratic form and using \(2xy\le x^2+y^2\) for the norms of the vector components.
The compression in C3007 gives \(\|H-I\|\le\gamma\).
Put \(X=H-I\).
By the identity diagonal and C3007 (5),
\[
       \mathrm t X=0,\qquad
       \frac{\mathrm t X^2}{4(1+\gamma)}\le E(C;T)
          =\tfrac12\mathrm t(X-\log(I+X))
                          \le\frac{\mathrm t X^2}{4(1-\gamma)} .       \tag{3}
\]
Indeed \(x-\log(1+x)=x^2\int_0^1t/(1+tx)\,dt\).

Define
\[
                  B_i=(D_i\otimes T_i)(I-D_i\otimes T_i)^{-1}.
\]
The off-diagonal entries of \(X\) are \(-B_i^{1/2}B_j^{1/2}\) in that order.
This uses commutation only between \(D_i\otimes T_i\) and its own functions in each outer factor.
Consequently
\[
                  \mathrm t X^2=\sum_{i\ne j}(\tau\otimes\sigma)(B_iB_j).
                                                                         \tag{4}
\]
If all weights have norm less than one, \(B_i\le P_i\otimes Z_i\) by scalar calculus on the two tensor factors.
The trace of a product of two positive operators is nondecreasing in each one separately.
Thus (4) is at most \(b\sum_{i\ne j}\sigma(Z_i Z_j)\).
Combine (2) and (3) for the upper bound.
For arbitrary weights replace \(T_i\) by \((1-u)T_i+(u/m)I\) and send \(u\downarrow0\).
There is norm convergence in all the original volumes, also after taking log since the letters have a common strictly positive lower bound.
This proves the upper bound with possible norm-one weights.

### Attaining the constant

Use \(s\) selected letters and on these take \(T_i=U^*e_{ii}U\) with \(U\) an isometry onto coordinate sum zero in dimension \(s\).
Each weight is \((s-1)/s\) times a rank-one projection \(Q_i\) on the space of dimension \(s-1\).
The diagonal of \(UU^*\) gives the length factor and its off-diagonal entries give normalized inner products \(-1/(s-1)\) between the corresponding unit vectors.
Then
\[
        Z_i=(s-1)Q_i,\qquad
        B_i=(s-1)D_i(I+(s-1)C_i)^{-1}\otimes Q_i .
\]
All unused terms are zero.
For \(i\ne j\) selected we have \(\sigma(Z_i Z_j)=1/(s-1)\), giving equality in (2) at the allowed size \(s-1\).
On \(P_i\) the first-factor function \(D_i(I+(s-1)C_i)^{-1}\) is at least \((1-\epsilon)/(1+(s-1)\epsilon)\).
Thus (4) is at least
\[
                     sa\left(\frac{1-\epsilon}{1+(s-1)\epsilon}\right)^2 .
\]
The first inequality of (3) proves (1), and the ratio assertion follows since \(s\le m\).

## Current assessment

[Selected decision](#decision-reviewed-weight-dimension)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T03:01 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Dimension-dependent upper and lower bounds on the extra log loss for small overlaps, including the leading constant in the stated limit. Sharp bound for the weight expression over sizes through the given dimension. |
| argument | [Argument](#argument) | Trace one on the complement of the column, quadratic estimate for the normalized block comparison and evaluation on compressed coordinate projections. |
| dependency | [C3007](Yin_C_A3007_v1.md#decision-reviewed-operator-weights) | Definition of the excess, block normalization, identity for its trace logarithm and isometric compression. |
| support | [C3008](Yin_C_A3008_v1.md#decision-reviewed-correlations) | Comparison with the previous restriction to one trace unit. |

### Decision reviewed-weight-dimension

| Field | Value |
| --- | --- |
| date | 2027-01-02T03:06 |
| status | proved |
| reason | The sum of projections exceeds its supporting projection by a positive operator of trace one. This gives the sharp constant for the weight expression, while the logarithmic loss has the stated uniform leading term under the small overlap conditions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Dimension-dependent upper and lower bounds on the extra log loss for small overlaps, including the leading constant in the stated limit. Sharp bound for the weight expression over sizes through the given dimension. |
| argument | [Argument](#argument) | Trace one on the complement of the column, quadratic estimate for the normalized block comparison and evaluation on compressed coordinate projections. |
| dependency | [C3007](Yin_C_A3007_v1.md#decision-reviewed-operator-weights) | Definition of the excess, block normalization, identity for its trace logarithm and isometric compression. |
| support | [C3008](Yin_C_A3008_v1.md#decision-reviewed-correlations) | Comparison with the previous restriction to one trace unit. |
| review | [R3003](../audits/reviews/Yin_R_A3003_v1.md#finding) | Independent verification of the full statement and argument, including the dimension convention, the limiting weights, both bounds and their distinct attainment assertions. |
