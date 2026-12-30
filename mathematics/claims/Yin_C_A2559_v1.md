---
author: Yin
---

# Exact tests by integral columns with an additive cost for their energy

A strategy delegate for Yin developed the one-column residual, polynomial tests and inverse rounding comparison on 30 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route).
I identified the optimal value for each number of columns and checked the comparisons with [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).
The energy in [C2558 (5)](Yin_C_A2558_v1.md#the-energy-of-an-integral-column) is outside the trace logarithm.
Here the coefficient charged per column on the logarithm of that energy is one.

## Statement

Let \(B\in M_k(\mathbb ZG)\) for any discrete group \(G\).
Use left convolution, regular trace \(\tau\) and its sum \(\mathrm t_j\) on \(j\) diagonal entries.
For a matrix \(Y\) write \(\|Y\|_2^2=\mathrm t(Y^*Y)\) with the appropriate summed trace.
Choose an integer \(c\ge\max(1,\|B\|_{\ell^1})\) and set
\[
  H=B^*B/c^2,\quad P=\mathbf1_{\{0\}}(H),\quad K=H+P,\quad J=-\log K,
  \qquad D=\mathrm t_k J=2\big((k-\mathrm t_k P)\log c-\mathcal P_G(B)\big).
\]
Here \(\mathcal P_G\) integrates the logarithm against the positive singular spectrum, omitting zero, and \(J\ge0\) is allowed to be unbounded.
Use increasing bounded spectral truncations for its traces.

For \(1\le r\le k\) and integral \(k\)-by-\(r\) group matrices \(z,w\) put
\[
  Q=z^*Hz+(z-B^*w)^*(z-B^*w),\qquad
  L_E(r)=\sup_{z,w}\big\{\mathrm t_r\log(I+z^*z)-r\log(1+E)\big\}
\]
with \(E=\|Q\|\) or \(E=\mathrm t_r Q/r=(c^{-2}\|Bz\|_2^2+\|z-B^*w\|_2^2)/r\).
When \(B\) is injective one can omit the residual and use \(z\) alone.

For \(T\in M_{k-r,r}(\mathbb QG)\) let \(V_T=\binom{I_r}{T}(I_r+T^*T)^{-1/2}\).
Then
\[
    \boxed{\quad
     \frac{rD}{k}\ \le\
         L_{\|Q\|}(r)=L_{\mathrm t_r Q/r}(r)
                  =\sup_T\mathrm t_r(V_T^*J V_T)
            \ \le\ D .
    \quad}                                                         \tag{1}
\]
In particular \(L_E(k)=D\).
For \(B=I_k\) the lower bound is an equality at every \(r\).
The one-column version gives the individual and uniform equivalences on any group or family in the original problem, with no rank hypothesis or extension of the group.
For upper bounds on these supremums the score need only be tested on a prescribed sequence of columns given below, with the upper energy charge there.
For injective inputs and one column, dropping the normalization by \(c^2\) costs at most \(2\log c\) in the score and replacing \(1+E\) by \(2+E\) costs at most \(\log 2\).
Thus the distinction from C2558 (5) for \(A=B^*B\) is the bounded **additive** allowance above the logarithm of the energy.

For the estimate with an unspecified multiplicative constant in C2558 (5), the two norms are equivalent as uniform tests of the indicated class of positive matrices.
The same is true on its boundedly invertible subclass.
For boundedly invertible inputs a consequence is the inverse rounding estimate (3) below.

## Argument

### Upper bound by graph projections

We have \(PB^*=0\), hence \(z^*Kz\le Q\) by projecting the residual onto \(P\).
The normalized scalar Jensen inequality and the operator norm bound both give
\[
                   r\log(1+E)\ge\mathrm t_r\log(I+z^*Kz).
\]
Put \(W=z(I+z^*z)^{-1/2}\), a contraction.
By [bounded multiplicativity](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization), the difference
\[
     \mathrm t_r\log(I+z^*z)-\mathrm t_r\log(I+z^*Kz)
                    =-\mathrm t_r\log(I-W^*W+W^*KW)
\]
is at most \(\mathrm t_r(W^*J W)\) by [C2558 (6)](Yin_C_A2558_v1.md#logarithmic-compression).
Indeed first substitute \(\max(K,\delta I)\) by spectral calculus, with \(0<\delta<1\), and then let \(\delta\downarrow0\).
The left hand side is continuous in this substitution and the right hand side tends increasingly to the indicated trace.
If \(p\) projects onto the closed range of \(z\), then \(WW^*\le p\), so for \(J_l=\min(J,l I)\)
\[
                     \mathrm t_r(W^*J_l W)\le \mathrm t_k(J_l p).
\]

These estimates hold also for real group ring matrices.
We may first perturb the top square block \(z_0\) of \(z\) by arbitrarily small real scalar multiples of the identity to make it injective.
In fact the eigenspaces of \(z_0\) for distinct real eigenvalues form an algebraic direct sum on every finite list, by the Vandermonde identity.
Their traces sum to at most \(r\), by the injective addition map from the Hilbert space direct sum of that list.
Only countably many parameters can have a nontrivial kernel.
We keep \(w\) fixed and use continuity of the original score on returning to \(z\).

For injective \(z_0\), write \(z_1\) for the other rows.
For \(s>0\) put
\[
           T_s=z_1(z_0^*z_0+s I)^{-1} z_0^*,\qquad
           p_s=V_{T_s}V_{T_s}^* .
\]
Then \(T_s z_0\to z_1\) strongly by the spectral theorem.
The distance from \(z\xi\) to the graph is bounded by \(\|(z_1-T_s z_0)\xi\|\).
Consequently \(p_s p\to p\) strongly by density in the closed range.
Since \(\mathrm t_k p_s=\mathrm t_k p=r\), this gives \(\|p_s-p\|_2\to0\) by expanding the square.
Each \(T_s\) is a norm limit of rational group matrices, by polynomial approximation of the scalar resolvent with rational coefficients.
The graph formula gives norm convergence of the corresponding projections.
Thus \(\mathrm t_k(J_l p)\le\sup_T\mathrm t_r(V_T^*J V_T)\) at each \(l\).
Increasing \(l\), then removing the preliminary perturbation of \(z_0\), proves the upper comparison to the graph supremum.
That supremum is at most \(D\) since all \(V_T\) are isometries.

### Integral tests approaching the optimum

Here is a prescribed sequence for the converse.
For \(N\ge1\) set
\[
 \begin{split}
 f_N(x)&=1+\big(1-(1-x)^N\big)
                \sum_{j=1}^N4^{-j}\binom{2j}{j}(1-x)^j,\\
 g_N(x)&=1-x f_N(x)^2,\qquad
 p_N(x)=(f_N(x)-g_N(x))/x .
 \end{split}
\]
Both \(f_N(0)\) and \(g_N(0)\) equal one, so \(p_N\) is a polynomial.
The binomial series gives \(1\le f_N(x)\uparrow x^{-1/2}\) on \(0<x\le1\).
Consequently \(x f_N(x)^2+g_N(x)^2\le1\) throughout \([0,1]\), since \(u+(1-u)^2\le1\) on this interval.
Here the factor \(1-(1-x)^N\) increases to one for \(x>0\), and at zero \(f_N=g_N=1\).
Thus the positive \(\log(f_N(H)^2)\) increase to \(J\), including the value zero on \(P\).

Fix a graph isometry \(V_T\).
Use rational group matrices \(V'\) converging to \(V_T\) in norm, available by polynomial approximation of the inverse square root.
Fix \(N\) and a sufficiently close \(V'\), so \(V'^*V'\) has a positive lower bound.
Take
\[
             z=d f_N(H)V',\qquad w=(d/c^2) B p_N(H)V'
\]
with \(d\) an arbitrary positive integer multiple of a common denominator.
Then \(z-B^*w=d g_N(H)V'\).
It follows that \(Q\le d^2 V'^*V'\), also if the residual is omitted in the injective case.
Take \(d\to\infty\) through those multiples.
The lower limit of the score is at least
\[
          \mathrm t_r\log\big(V'^* f_N(H)^2 V'\big)-r\log\|V'\|^2
\]
since \(f_N(H)\ge I\) and the two terms in \(2r\log d\) cancel.
Taking \(V'\to V_T\), and using logarithmic compression between the isometry and its adjoint, gives a lower bound of
\(\mathrm t_r(V_T^*\log(f_N(H)^2)V_T)\).
Increase \(N\) and take the supremum over \(T\).
This proves the two equalities in (1).

For the first inequality we can work with an explicit finite list at each \(N\).
Take \(V'\) to be each inclusion of \(r\) distinct coordinates, and take \(d=16^N c^{8N+2}\).
These choices give integral matrices because the degrees of \(f_N,p_N\) are at most \(4N\) and their coefficient denominators divide \(16^N\).
Even charging \(r\log(1+d^2)\) instead of \(r\log(1+E)\), the score is at least
\[
        \mathrm t_r\big(V'^*\log(f_N(H)^2)V'\big)-r\log(1+d^{-2})
\]
by dropping the identity next to \(z^*z\) and compressing the logarithm.
Averaging over the inclusions and letting \(N\to\infty\) gives \(rD/k\).
If \(D\) is infinite this tends to infinity too.
Consequently a common upper bound on this prescribed sequence of scores suffices for an upper bound on \(D\), including on any specified family.
For \(B=I_k\), \(J=2(\log c)I_k\) and every graph gives the same value \(rD/k\).

The residual follows the idea of [C1203](Yin_C_A1203_v1.md#two-finite-lists-of-columns) without a frame condition.
[C1690](Yin_C_A1690_v1.md#statement) and [C1692](Yin_C_A1692_v1.md#statement) make a relative logarithm almost scalar using copies and free letters.
[C1691](Yin_C_A1691_v1.md#statement) gives a continuous choice controlling the individual Schur pivots.
[C2021](Yin_C_A2021_v1.md#statement) uses the rate of products of free pivots on repeated inputs.
For (1) with one column the scalar trace suffices on the original group at the expense of the factor \(k\).
The difference from [the homogeneous test](Yin_C_A2558_v1.md#the-energy-of-an-integral-column) is that the energy remains outside the trace logarithm and the coefficient on its logarithm is fixed.
[C2550](Yin_C_A2550_v1.md#statement) bounds the size of the reduced positive matrix in its third test from the identity determinant of the input, whose order can be arbitrary.
It supplies no bound on the auxiliary coefficient denominators in this argument.

### What the estimate with a multiplicative constant implies

For [C2558 (5)](Yin_C_A2558_v1.md#the-energy-of-an-integral-column) with an unspecified coefficient, the trace and operator norm versions are **equivalent** over the entire class, with unchanged order.
It even suffices to prove the operator version on squares of positive integral matrices of the class under consideration, injective or boundedly invertible, respectively.
Indeed for the original \(A\) of norm and coefficient sum at most \(c\), the integral column \(Az\) satisfies
\[
        \|z^*A^2 z\|=\|Az\|^2
        \le\|Az\|_{\ell^1}^2\le\|Az\|_2^4
        \le c^2\tau(z^*Az)^2 .
\]
The coefficient sum of \(A^2\) is at most \(c^2\).
Apply the operator version there and absorb the square and constant into the coefficient multiplying \(\log(2+\tau(z^*Az))\).
The other direction uses \(\tau(z^*Az)\le\|z^*Az\|\).
This argument loses the coefficient one of (1).

Assume the inequality in C2558 (5) at the fixed pair \(k,c^2\).
Take \(B\) as above, now boundedly invertible over a torsion-free group, and \(A=B^*B\).
For any integral square \(F\) of size \(k\) put \(s=\|BF\|_2\).
The coefficient sum of \(BF\) is at most \(s^2\) by integrality.
Thus each column \(z\) of \(F\) satisfies \(\|z^*Az\|\le s^4\).
Using subadditivity over the columns gives
\[
               \mathrm t\log(I+FF^*)\le k C(k,c^2)\log(2+s^4).
\]
Here for positive \(U,V\) one factors out \(I+U\) from \(I+U+V\) and moves the remaining logarithm to \(I+V^{1/2}(I+U)^{-1}V^{1/2}\le I+V\).
For any boundedly invertible \(Y\in M_k(\mathcal N(G))\) with \(\mathcal P_G(Y)=\mathrm t\log|Y|\ge0\), set \(R=B^{-1}Y-F\).
The order bound
\[
 (B^{-1}Y)(B^{-1}Y)^*\le 2FF^*+2RR^*
\]
and the same subadditivity give
\[
 -2\mathcal P_G(B)
 \le k\log 2+k C(k,c^2)\log(2+s^4)+\mathrm t\log(I+RR^*).              \tag{2}
\]
The left side uses multiplicativity and the sign on \(Y\).
For \(Y=qU\) with any unitary \(U\) and real \(q\ge1\) this implies
\[
 -\mathcal P_G(B)\le C'(k,c)\log\big(2+q+\operatorname{dist}_2(q B^{-1}U,M_k(\mathbb ZG))\big).      \tag{3}
\]
Indeed \(s\le q\sqrt k+c\|R\|_2\), and \(\mathrm t\log(I+RR^*)\le k\log(1+\|R\|_2^2/k)\).
Take the infimum over \(F\).
For real coefficients the squared distance is the sum of squared distances to the nearest integer, since a square summable sequence has only finitely many coefficients of modulus at least one half.

Consequently C2558 (5) implies uniformity for boundedly invertible inputs whose inverses, after a bounded scalar dilation at least one and a right unitary change, can be rounded with uniformly bounded squared error.
This includes inverses over the rational group ring with a bounded common denominator.
Even an unbounded sequence of losses \(L=-\mathcal P_G(B)\to\infty\) with \(\log(2+q+\operatorname{dist}_2)=o(L)\) would refute C2558 (5).
Formula (2) also allows errors large in Hilbert norm if their logarithms remain small and the rounded products stay short.

More generally, under C2558 (5) the inferred bound in (2) also applies with arbitrary finite width for the integral \(F\), replacing its coefficient \(k C(k,c^2)\) by a constant depending only on \(k,c\) and taking \(Y\) with \(YY^*\) boundedly invertible and \(\mathrm t_k\log(YY^*)\ge0\).
Indeed the left side in the determinant comparison uses only \(B^{-1}YY^*(B^{-1})^*\).
For the term with \(FF^*\) use [C2558 (1)](Yin_C_A2558_v1.md#a-choice-inside-the-group) with denominator one and \(A=B^*B\).
For \(F\ne0\) the resulting integral column has \(\tau(z^*Az)\le 2(2k+5)s^2\), and
\[
    \mathrm t_k\log(I+FF^*)\le
       2(2k+5) C(k,c^2)\log\big(2+4(2k+5)^2s^4\big)
\]
by integrality of \(Bz\) and the operator energy estimate applied to \(z\).
The zero matrix needs no compression.

These rounding consequences assume the inequality with a multiplicative constant.
The explicit tests above use cancellation of the full denominator with coefficient one.
With a coefficient greater than one the surplus charge on \(\log(1+d^2)\) can grow linearly in \(N\).
Neither construction gives a bound for that surplus, nor a proof of either original torsion-free assertion.

## Current assessment

[Selected decision](#decision-reviewed-graph-energies)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T14:41 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact supremums for all column counts with either energy, tests at prescribed denominators, both original questions on arbitrary families, comparison with a multiplicative constant and inverse rounding. |
| argument | [Argument](#argument) | Graph projections, approximation of the closed range, the binomial tests, upper charges, (1)–(3) and extension of the rounding bound to arbitrary width. |
| dependency | [C2558](Yin_C_A2558_v1.md#decision-reviewed-integral-column) | The two energy costs, contraction inequality (6), subadditivity and signed translation estimate (1) on an arbitrary number of columns. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Bounded multiplicativity for the normalizations and the inverse comparison. |
| support | [C1203](Yin_C_A1203_v1.md#decision-reviewed-integral-frames) | Prior use of a residual for the kernel. |
| support | [C1690](Yin_C_A1690_v1.md#decision-reviewed-norm-approximation) | Comparison with almost scalar relative logarithms. |
| support | [C1691](Yin_C_A1691_v1.md#decision-reviewed-continuous-pivots) | Comparison with continuous choices for the relative logarithm. |
| support | [C1692](Yin_C_A1692_v1.md#decision-reviewed-universal-shears) | Comparison with integral polynomial shears. |
| support | [C2021](Yin_C_A2021_v1.md#decision-reviewed-free-pivot-norms) | Comparison with the exponential rates on repeated inputs. |
| support | [C2550](Yin_C_A2550_v1.md#decision-reviewed-identity-determinant) | The independent reduction using the identity determinant. |

### Decision reviewed-graph-energies

| Field | Value |
| --- | --- |
| date | 2026-12-30T14:47 |
| status | proved |
| reason | I checked the graph approximation, recovery on the kernel complement and both rounding bounds. I accept R2538. I clarified the two background citations as indicated there. The bound of C2550 concerns the reduced matrix, and C1691 controls Schur pivots. Neither comparison is used in the proof. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact supremums for all column counts with either energy, tests at prescribed denominators, both original questions on arbitrary families, comparison with a multiplicative constant and inverse rounding. |
| argument | [Argument](#argument) | Graph projections, approximation of the closed range, the binomial tests, upper charges, (1)–(3) and extension of the rounding bound to arbitrary width. |
| dependency | [C2558](Yin_C_A2558_v1.md#decision-reviewed-integral-column) | The two energy costs, contraction inequality (6), subadditivity and signed translation estimate (1) on an arbitrary number of columns. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Bounded multiplicativity for the normalizations and the inverse comparison. |
| support | [C1203](Yin_C_A1203_v1.md#decision-reviewed-integral-frames) | Prior use of a residual for the kernel. |
| support | [C1690](Yin_C_A1690_v1.md#decision-reviewed-norm-approximation) | Comparison with almost scalar relative logarithms. |
| support | [C1691](Yin_C_A1691_v1.md#decision-reviewed-continuous-pivots) | Comparison with the continuous construction for individual Schur pivots. |
| support | [C1692](Yin_C_A1692_v1.md#decision-reviewed-universal-shears) | Comparison with integral polynomial shears. |
| support | [C2021](Yin_C_A2021_v1.md#decision-reviewed-free-pivot-norms) | Comparison with the exponential rates on repeated inputs. |
| support | [C2550](Yin_C_A2550_v1.md#decision-reviewed-identity-determinant) | The independent reduction using the identity determinant. |
| review | [R2538](../audits/reviews/Yin_R_A2538_v1.md#finding) | Independent review of the complete statement and argument, all column counts and norms and the role of the two comparison citations. |
