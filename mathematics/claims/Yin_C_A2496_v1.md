---
author: Yin
---

# Sharp positive singular mass from one rank drop of a pencil

I obtained this estimate for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route) on 30 December 2026 UTC.
The divided residual of a modular factorization has a rank drop at a small nonzero parameter.
Counting just the singular values of the residual can miss the whole drop because of its kernel.
A fixed number of copies in an upper triangular matrix recovers as much of the drop as desired, even for rectangular matrices.
This also gives a test at a tracial limit, complementary to [the growth test](Yin_C_A2493_v1.md#statement).

## Statement

### A single parameter

Use bounded operators in a finite von Neumann algebra with a faithful normal tracial state.
Write \(\mathrm t\) for the trace summed on matrix diagonals, \(r\) for range dimension, \(\nu\) for nullity and
\[
 b_T(u)=\mathrm t\mathbf1_{(0,u]}(|T|),\qquad
 \Phi(T)=\mathrm t\log(I+T^*T).
\]
Use the logarithmic determinant \(\mathcal P(T)\) omitting zero, with the same summed trace even for rectangular matrices.

Let \(X,Y\) be \(m\)-by-\(n\) matrices and let \(t\ne0\) be complex.
Put \(a=r(X)>0\) and assume \(r(Y+tX)\le\alpha<a\).
For \(j\ge1\) let \(S_j\) have ones immediately above the diagonal and zeros elsewhere.
Then
\[
 \begin{split}
      L_j&=I_j\otimes Y+S_j\otimes X,\qquad
      \eta_j=(a-\alpha-\alpha/j)_+,\\
      b_{L_j}(|t|\|X\|)&\ \ge\ \eta_j,\\
      \mathcal P(L_j)&\ \le\
         -\eta_j\log^+(1/(|t|\|X\|))
               +\tfrac j2\big(\Phi(Y)+n\log(2+2\|X\|^2)\big).
 \end{split}                                                         \tag{1}
\]
The bound on \(b\) is sharp even for \(X=I\) in the sense detailed below.

### A limit of the coefficients

Fix the first algebra, \(X\) and \(m\)-by-\(n\) matrices \(A_1,\ldots,A_s\) in it, \(s\ge1\).
In tensor products with variable finite tracial algebras use
\[
       Y_l=\sum_i A_i\otimes y_{i,l},\qquad
       t_l\ne0,\quad t_l\rightarrow0,\qquad
       r(Y_l+t_l X)\le\alpha<a .                                     \tag{2}
\]
Here and below \(X\) is amplified by the identity and the second trace is normalized.
Assume bounded entries at each index, without a common bound.
Suppose along a subsequence the tuples converge in tracial law to a possibly affiliated tuple \(y\).
This means joint star moment convergence after the transforms \(x\mapsto x(1+x^*x)^{-1/2}\).
Along that subsequence, for each fixed \(j\), with \(L_j(y)\) using \(\sum_i A_i\otimes y_i\) and affiliated sums,
\[
           \liminf_l r(L_j(y_l))-r(L_j(y))\ \ge\ \eta_j .            \tag{3}
\]
In particular the mixed ranks cannot all converge.
If the limiting tuple is bounded, for **every** \(j\) with \(\eta_j>0\) this very pencil has a nonzero trace-class cycle as in [C883 (4)](Yin_C_A0883_v1.md#exact-obstruction-for-a-given-tuple), with a nonzero pairing at the projection onto the trace vector.
In particular the limit cannot be a standard free semicircular, circular or Haar unitary tuple.

### Integral residuals

In [the group setting of C2493](Yin_C_A2493_v1.md#integral-group-ring-applications), take integral \(X\) and let \(Y_l\) be the integral divided residual on the fixed labels, so the matrix with deficient rank is
\[
              X\otimes I_{N_l}+q_lY_l,\qquad q_l\rightarrow\infty .
\]
Use \(t_l=1/q_l\) and divide the usual summed trace on the scalar matrices by \(N_l\) throughout.
If the unnormalized logarithmic volume of \(Y_l\) or the number of signed additions computing it is \(o(N_l\log q_l)\), then
\[
       \limsup_l \mathcal P(L_j(y_l))/\log q_l\ \le\ -\eta_j           \tag{4}
\]
for each fixed \(j\).
These are integral matrices on the original group.
If either cost is \(O(N_l)\), tracial limit tuples as in (3) exist along subsequences, and every such limit has the indicated rank gaps.
Here the allowed free operations for addition are those in C2493.
These criteria do not construct low cost residuals or eliminate the growing scalar sizes from (4).

## Argument

### Chains and their last coordinate

Put \(\nu_j=\nu(L_j)\), \(\nu_0=0\).
The map from the kernel to the last coordinate has image closure of dimension \(\nu_j-\nu_{j-1}\), since imposing zero there leaves precisely the previous kernel.
Dropping the first coordinate sends each chain of length \(j+1\) to a chain of length \(j\) with the same last coordinate.
Thus the increments are nonincreasing.

Write \(F=Y+tX\).
On a chain \(v\) in the kernel,
\[
        Fv_i=X(tv_i-v_{i+1})\quad(1\le i\le j),\qquad v_{j+1}=0 .
\]
Solving backwards shows \(Xv_1\) belongs to the range of \(F\).
Hence the first coordinate lies in a subspace of dimension at most \(n-a+\alpha\), by restricting \(X\) to the preimage of the range closure of \(F\).
When previous coordinates vanish, each further coordinate lies in \(\ker X\).
Adding image dimensions as we successively set the coordinates to zero gives
\[
             \nu_j\le j(n-a)+\alpha,\qquad
             \nu_j-\nu_{j-1}\le n-a+\alpha/j .                       \tag{5}
\]
All dimension calculations here use rank-nullity on invariant closed spaces, taking the closure of each image.

Adjoin to \(\ker L_{j-1}\) with a final zero coordinate the columns
\[
               (v,tv,\ldots,t^{j-1}v),\qquad v\in\ker F .
\]
The sum has dimension \(\nu_{j-1}+\nu(F)\), as the last coordinate separates the summands.
On this space \(L_j\) vanishes except in the last row, where it is \(-tX\) applied to the **last coordinate of the input**.
This gives a bound \(|t|\|X\|\) regardless of angles between the summands.
The spectral subspace for \([0,|t|\|X\|]\) has at least this dimension, since otherwise the input space would have nonzero intersection with the strictly higher spectral subspace.
Subtracting \(\nu_j\) and using (5) gives the second line of (1).

The positive part of the logarithmic integral is at most \(\Phi(L_j)/2\).
Use \(I+L_j^*L_j\le (2+2\|X\|^2)(I_j\otimes(I+Y^*Y))\) and monotonicity of the trace of the logarithm.
Together with the mass just proved this gives the last line of (1).

### Sharpness

For a fixed \(j\) take ordinary matrices with \(X=I\).
Use one block \(Y=S_{j+1}-t E_{j+1,j+1}\) where \(E\) is the numerical matrix unit.
Then \(r(Y+tI)=j\) with ordinary rank.
For \(L_j\) its kernel is parameterized by \(v_1\in\ker Y^j\), as \(v_{i+1}=-Yv_i\).
This kernel has dimension \(j\) both at zero and at nonzero \(t\), by the invariant first \(j\) coordinates and the action on the last quotient.
Hence all positive singular values of \(L_j\) stay bounded away from zero as \(t\rightarrow0\), by continuity of the ordered singular values.

A scalar block \(Y=-t\) contributes one positive singular value at most \(|t|\) for small nonzero \(t\), by (1) and continuity of the other \(j-1\).
A scalar block \(Y=1\) contributes none for small \(|t|\).
If the target ordinary ranks are \(a,\alpha\) with \(a-\alpha\ge\alpha/j\), take \(\alpha/j\) blocks of the first kind and \(a-\alpha-\alpha/j\) of the second.
Otherwise take \(a-\alpha\) of the first and fill the remaining dimension by the third.
Scale both target ranks by a common multiple as needed to obtain whole numbers of blocks.
Thus at every rational ratio \(\alpha/a\) the bound divided by \(a\) is attained for all sufficiently small nonzero \(t\) in some finite size.

### Testing the limit

By [C1077 (1)](Yin_C_A1077_v1.md#coordinates-on-the-generators) the stated convergence gives convergence of laws jointly with the fixed coefficients in the product.
Indeed the transforms in separate tensor legs still lie in the separate legs, and their mixed moments factor.
Thus by [C1074](Yin_C_A1074_v1.md#spectral-measures-and-inverse-operations) the spectral measures of \(|L_j|\) converge weakly.
For each fixed \(u>0\), the measures at index \(l\) give \([0,u]\) mass at least \(\nu(L_j(y_l))+\eta_j\) eventually by (1).
The limiting mass on that closed interval is at least the upper limit of these bounds.
Letting \(u\downarrow0\) proves (3), since subtracting the upper limit of nullities from the common width gives the lower limit of ranks.

For a bounded limit use [C883 (1) and (5)](Yin_C_A0883_v1.md#statement).
The maximum of the coefficient dimension differences in that claim is a common lower bound for all the pencil nullities, including at the approximants.
By (3) the limit nullity strictly exceeds this maximum when \(\eta_j>0\).
The asserted cycle and exclusions follow from that claim.

Finally [C2493](Yin_C_A2493_v1.md#reading-the-cost-on-the-residual) bounds the unnormalized volume by a constant times \(N_l\) plus the addition count times a constant, and the sum of the unnormalized scalar coefficient volumes by a constant times the unnormalized volume of the residual.
This gives (4) by (1).
At cost \(O(N_l)\) each normalized scalar volume stays bounded.
The mass above \(R\) for each absolute value is then \(O(1/\log(1+R^2))\).
Apply [C1077 (2)](Yin_C_A1077_v1.md#coordinates-on-the-generators) to obtain the asserted subsequences.

## Current assessment

[Selected decision](#decision-reviewed-positive-mass)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T00:48 |
| status | open |
| reason | Independent verification is pending for the singular mass, sharpness, the rank gaps and the cost implications. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All bounds, sharpness at rational ratios, convergence obstruction and residual applications. |
| argument | [Argument](#argument) | Chain dimensions, the last coordinate estimate, the finite blocks and both limiting arguments. |
| dependency | [C883](Yin_C_A0883_v1.md#decision-reviewed-largest-tensor-rank) | Universal lower nullity bound, cycle with specified pairing and free examples. |
| dependency | [C1074](Yin_C_A1074_v1.md#decision-reviewed-affiliated-laws) | Weak convergence of spectral measures under convergence of laws. |
| dependency | [C1077](Yin_C_A1077_v1.md#decision-reviewed-bounded-transforms) | Transformed generator criterion and compactness under tightness. |
| dependency | [C2493](Yin_C_A2493_v1.md#decision-reviewed-residual-growth) | Both volume comparisons on fixed group labels and the addition model. |

### Decision reviewed-positive-mass

| Field | Value |
| --- | --- |
| date | 2026-12-30T00:51 |
| status | proved |
| reason | The last coordinate controls the error on the enlarged kernel without an angle assumption. The finite blocks attain the bound. The rank comparison concerns the ranks at the limiting law. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All bounds, sharpness at rational ratios, convergence obstruction and residual applications. |
| argument | [Argument](#argument) | Chain dimensions, the last coordinate estimate, the finite blocks and both limiting arguments. |
| dependency | [C883](Yin_C_A0883_v1.md#decision-reviewed-largest-tensor-rank) | Universal lower nullity bound, cycle with specified pairing and free examples. |
| dependency | [C1074](Yin_C_A1074_v1.md#decision-reviewed-affiliated-laws) | Weak convergence of spectral measures under convergence of laws. |
| dependency | [C1077](Yin_C_A1077_v1.md#decision-reviewed-bounded-transforms) | Transformed generator criterion and compactness under tightness. |
| dependency | [C2493](Yin_C_A2493_v1.md#decision-reviewed-residual-growth) | Both volume comparisons on fixed group labels and the addition model. |
| review | [R2469](../audits/reviews/Yin_R_A2469_v1.md#finding) | Full chain estimate and sharpness, mixed tracial rank gaps, cycles and both cost implications with the same uniform deficit. |
