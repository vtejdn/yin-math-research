---
author: Yin
---

# Exponential growth of the scalar matrices of a cheap divided residual

I obtained this restriction for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route) on 30 December 2026 UTC.
[C2492](Yin_C_A2492_v1.md#statement) forces large commutators.
We can use just the arithmetic part of that argument on many small subquotients, without any commutation.
The denominators incurred in passing to the subquotients are charged to a single determinant of vectors obtained from short words.
This gives a test for the cost of computing the divided residual directly.

## Statement

### Growth outside a subspace

Let \(X,A_1,\ldots,A_s\) be fixed rectangular matrices of one shape over a finite von Neumann algebra with a faithful normal tracial state.
Use trace rank \(r\) with traces summed over matrix indices, and set
\[
 a=r(X)>0,\qquad
 B=X\otimes I_N+q\sum_{i=1}^s A_i\otimes Y_i,\qquad
 Y_i\in M_N(\mathbb Z),\qquad q\ge2                                   \tag{1}
\]
with \(N,s,q\) positive integers.
Write \(\Phi(T)=\mathrm t\log(I+T^*T)\) with the appropriate summed trace and let \(L=\sum_i\Phi(Y_i)\).
For a vector \(v\in\mathbb C^N\) let
\[
        F_j(v)=\operatorname{span}_{\mathbb C}
                   \{Y_w v: |w|\le j\},
\]
using all words in the \(s\) matrices including the empty word.
For a subspace \(D\) use \(h_j(v,D)=\dim((D+F_j(v))/D)\).

Fix \(0<\alpha<a\), a real number \(1<\lambda<a/\alpha\) and a positive integer \(R\).
There are \(\epsilon,c>0\) and \(q_0\) independent of the matrices \(Y_i\) and their size, with the following property.
Suppose
\[
                  q\ge q_0,\qquad r(B)\le\alpha N,\qquad
                  L\le\epsilon N\log q .                            \tag{2}
\]
For every complex subspace \(Z\) of dimension at most \(\epsilon N\), there is a rational subspace \(D\subseteq\mathbb C^N\) of codimension at least \(cN\) such that **every** \(v\in\mathbb Z^N\setminus D\) with \(\|v\|_2\le q^\epsilon\) satisfies
\[
 \begin{split}
 h_j(v,D+Z)&=h_j(v,D) &&(0\le j\le R),\\
 h_{j+1}(v,D)&>\lambda h_j(v,D) &&(0\le j<R).
 \end{split}                                                         \tag{3}
\]
In particular at least \(cN\) distinct coordinate vectors have this growth, simultaneously for the chosen \(Z\).
The constants \(\epsilon,q_0\) can depend on \(R\).
One can take \(c\) independent of \(R\).

Suppose all matrices \(Y_w\) with \(|w|\le R\) lie, modulo maps into one such \(Z\), in the span of at most \(\lambda^R\) arbitrary complex matrices.
Then under the first two conditions in (2) we must have
\[
                              L>\epsilon N\log q .                  \tag{4}
\]
Indeed applying the spanning list to any one of the indicated coordinate vectors contradicts (3).
Thus for \(q\to\infty,\ r(B)\le\alpha N,\ L=o(N\log q)\), the word spaces grow at least as \((a/\alpha)^R\) in the following precise sense.
For each fixed \(R\), in any normalized rank ultraproduct along a nonprincipal ultrafilter, their span over the ultraproduct field of complex scalars has dimension at least \((a/\alpha)^R\).
For this assertion represent a basis by a sublist of words.
Representing the linear combinations at each index gives errors whose images together span dimension \(o(N)\) along the ultrafilter, since the word list is finite.
Apply (4) for every \(\lambda<a/\alpha\) greater than one.

### Integral group-ring applications

For a fixed discrete group and a fixed finite set of labels use (1) with \(A_i\) distinct numerical matrix units times group labels, meaning distinct pairs, and with \(X\) a group-ring matrix.
Then \(Y=\sum_i A_i\otimes Y_i\) is the divided residual in \(B=X\otimes I_N+qY\).
In (2) one may replace \(L\) by \(\Phi(Y)\) or by the number of signed binary additions computing \(Y\), decreasing \(\epsilon\) and increasing \(q_0\) if necessary.
Allow free copies, zero and arbitrary unitary left multipliers, also in a finite trace preserving extension as in [C2488](Yin_C_A2488_v1.md#fixed-supports-and-increasing-widths).

For example take integral lifts of either fixed-support factorization of [C2484](Yin_C_A2484_v1.md#statement) or [C2487](Yin_C_A2487_v1.md#statement) with width ratio \(\beta<1\), and set \(B=UV\) for the lifted factors.
The label set for \(Y\) is fixed on such supports.
Here \(a\) is the size of the fixed diagonal target, \(r(B)\le\beta aN\), and \(q=p^m\) with the construction parameters held fixed.
For any \(1<\lambda<1/\beta\) and each fixed \(R\), either the conclusion (3) holds or direct computation of \(Y\) costs at least order \(mN\) additions.
In particular a uniform subexponential dimension bound for the word spaces, even allowing rank errors \(o(N)\) for each fixed word, forces this cost.
The price result of [C2488](Yin_C_A2488_v1.md#decision-reviewed-factor-cost) for the two factors does not require the growth restriction.

The result leaves open whether the scalar matrices with the required expansion can yield cheap residuals or a torsion-free violation at fixed size.

## Argument

### Bounded pieces with a denominator

Choose \(0<\delta<a\) with \((a-\delta)/\lambda>\alpha\).
Write
\[
                        M=\sum_{j=0}^R s^j .
\]
There is a positive integer \(P\) such that, for \(1\le h\le b\le M\), for the coordinate inclusion \(J:\mathbb C^h\to\mathbb C^b\) into the first \(h\) positions and for any integral \(b\)-by-\(h\) matrices \(Z_i\),
\[
  \frac{q}{\gcd(q,d)}>P\quad\Longrightarrow\quad
  r\left(X\otimes J+\frac qd\sum_i A_i\otimes Z_i\right)
                              \ge (a-\delta)h\qquad (d\ge1).          \tag{5}
\]
Here \(d\) is integral.
Indeed, for each fixed shape use [C128](Yin_C_A0128_v1.md#statement) on the polynomial in all scalar slots, with constant term \(X\otimes J\) of rank \(ah\).
The rank sublevel at \((a-\delta)h\) is Zariski closed and misses zero.
Choose a scalar polynomial vanishing there with constant term one.
The [clearing argument in C2492 (9)](Yin_C_A2492_v1.md#an-integer-controlling-a-scalar-test) applies with the reduced numerator in place of \(q\).
In detail use the multiplication matrices for the coefficients after restriction to a rational function field.
Clear them by the fixed polynomial in that argument and also multiply by the reduced denominator to the degree of the scalar test.
The constant contribution is the fixed clearing polynomial times this power of the reduced denominator times the identity.
At any prime whose exponent in the reduced numerator exceeds its exponent in the content of the clearing polynomial, the reduced denominator is a unit.
Dividing by the power in the content and reducing at that prime leaves a nonzero scalar polynomial times the identity.
Thus vanishing requires the reduced numerator to divide the fixed content.
Take the maximum content over the finitely many shapes.

### Choosing the pieces

Fix \(Z\) and a bound \(H\ge1\) on the Euclidean norms of the integer seeds.
Starting with \(D=0\), enlarge \(D\) as long as one of the following moves is possible with a seed \(v\notin D\) of norm at most \(H\).

* If \((D+F_R(v))\cap Z\) strictly contains \(D\cap Z\), replace \(D\) by \(D+F_R(v)\).
* If for some \(0\le j<R\) we have \(h_{j+1}(v,D)\le\lambda h_j(v,D)\), replace \(D\) by \(D+F_{j+1}(v)\).

Either choice is allowed when both are available.
Every step increases dimension and preserves rationality, meaning a basis of rational vectors exists.
Moves of the first type have total increase at most \(M\dim Z\), since the intersections with \(Z\) are nested.
At termination both conclusions of (3) hold with this bound \(H\).
Indeed the difference \(h_j(v,D)-h_j(v,D+Z)\) equals
\(\dim((D+F_j(v))\cap Z)-\dim(D\cap Z)\).

Write the resulting flag as \(0=D_0\subsetneq D_1\subsetneq\cdots\subsetneq D_u=D\).
For a step from \(D_{t-1}\) to \(D_t\) put \(b_t=\dim(D_t/D_{t-1})\).
Choose \(b_t\) columns from the indicated \(Y_w v\) forming a basis modulo \(D_{t-1}\).
For the second type begin with \(h_t'=h_j(v,D_{t-1})\) columns from \(F_j(v)\) forming a basis of its image there.
The \(Y_i\)-images of these first columns lie in \(D_t\), and \(h_t'\ge b_t/\lambda\).

Let \(d_t\) be the index of the selected \(b_t\) columns in the quotient lattice
\[
          (D_t\cap\mathbb Z^N)/(D_{t-1}\cap\mathbb Z^N).
\]
The lattice has rank \(b_t\) and one may use an integral basis of \(\mathbb Z^N\) adapted to the flag.
Indeed each nonzero rational space contains a primitive integer vector, which can be made the first basis vector by integer Euclidean operations.
Apply this first in the smallest nonzero space and continue on the projected flag in the remaining coordinates.
Thus \(d_t\) is the absolute determinant of the diagonal block of selected columns in an adapted basis.
This index formula follows also by triangularizing the block with integer row operations and reducing coordinates successively modulo the diagonal entries.

On a step of the second type restrict the inputs to the first \(h_t'\) columns in this choice, tensoring with the operator input coordinates.
Project the outputs in \(D_t\) to \(D_t/D_{t-1}\).
In the selected quotient basis the identity on the scalar factor gives \(J\).
Each \(Y_i\) gives a matrix with denominators dividing \(d_t\), by the cofactor formula applied to that diagonal block.
Hence (5) gives trace rank at least \((a-\delta)h_t'\) if \(q>P d_t\).
These lower bounds add.
Indeed, all earlier chosen input pieces used in the estimate have outputs in \(D_{t-1}\).
Projecting the accumulated image closure to the quotient gives a dimension gain at least the rank just computed, by rank-nullity.
Equivalently this uses the lower bound by diagonal ranks of a rectangular block triangular matrix as in [C2492](Yin_C_A2492_v1.md#from-the-diagonal-to-regular-rank).
We never need \(Y_iD_{t-1}\subseteq D_{t-1}\).
Only the selected interior input columns are used.

### The total cost of the indices

Complete the selected columns by standard coordinate vectors to an invertible integer matrix \(C\).
In an adapted integral basis its determinant factors through all the diagonal blocks and a nonsingular integer block for the remaining columns.
Consequently
\[
        \sum_{t=1}^u\log d_t
            \le\log|\det C|
            \le N\log H+\tfrac12 R M L .                            \tag{6}
\]
For the last bound group the selected columns by their word \(w\).
The volume of their full list, including the completion, is at most the product of the volumes in the separate groups, by successive orthogonal projections.
For a group of \(l\) columns with the same word, the initial volume is at most \(H^l\).
Applying \(Y_i\) to all of them increases volume by a factor at most \(\exp(\Phi(Y_i)/2)\), since the norm on the \(l\)-th exterior power is the product of the largest \(l\) singular values, bounded by the product of \(\sqrt{1+\sigma^2}\) over all singular values.
This follows by taking the exterior powers in a singular value decomposition.
There are at most \(M\) groups of words of length at most \(R\).
The completion contributes at most one.

For \(q>P\) the total dimension used on steps with \(q\le P d_t\) is at most \(M\sum_t\log d_t/\log(q/P)\).
The estimates on the retained pieces therefore give
\[
 \frac{\dim D}{N}
   \le \frac{\lambda}{a-\delta}\frac{r(B)}N
        + M\frac{\dim Z}N
        +\frac{M}{\log(q/P)}
                  \left(\log H+\frac{R M L}{2N}\right).              \tag{7}
\]
Take \(q_0\ge2\) large enough for \(\log(q/P)\ge(\log q)/2\), and set \(H=q^\epsilon\).
Since \(\lambda\alpha/(a-\delta)<1\), we may take
\(c=(1-\lambda\alpha/(a-\delta))/2\) and then \(\epsilon>0\) small enough that the last two terms sum to at most \(c\) under (2) and the assumption on \(Z\).
This proves (3) and hence (4).

### Reading the cost on the residual

In the group-ring case write \(Y=\sum_{g\in L_0}C_g g\) with \(L_0\) the fixed nonempty label set.
By the [one-site estimate in C2488](Yin_C_A2488_v1.md#the-two-upper-bounds-on-height) with the trivial subgroup,
\[
            \log\det\big(I+\sum_g C_g^*C_g\big)\le |L_0|\Phi_G(Y).
\]
Here the restriction to one input site is exactly the vertical stack of the coefficient blocks.
Each \(Y_i\) is a compression of this stack, so \(\Phi(Y_i)\) is at most the left side by singular value comparison.
Thus \(L\le s|L_0|\Phi_G(Y)\).
For \(l\) additions and \(k_0 N\) output coordinates, with fixed \(k_0\), [C2488 (9)](Yin_C_A2488_v1.md#size-of-the-two-factors) gives
\[
                       \Phi_G(Y)\le l\log5+k_0N\log2 .
\]
This proves the asserted substitutions.
For the two examples the rank is at most the width of the intermediate factor, and the fixed target has full rank since all its diagonal differences are along infinite cyclic orbits.
This gives the stated choices and completes the proof.

## Current assessment

[Selected decision](#decision-reviewed-residual-growth)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T00:33 |
| status | open |
| reason | Independent verification is pending for the subquotient rank, the total index bound, the growth outside a subspace and its consequences. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All short seeds, arbitrary small exceptional images, word space dimension in the rank limit, volume and circuit consequences. |
| argument | [Argument](#argument) | Clearing rational denominators, choosing the flag, summing ranks, the common determinant and the residual cost. |
| dependency | [C128](Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Zariski closed sublevels for bounded operator matrices with commuting scalar parameters. |
| dependency | [C2492](Yin_C_A2492_v1.md#decision-reviewed-common-flag) | Clearing in (9) with an additional reduced denominator here, and rank addition for triangular matrices. |
| dependency | [C2488](Yin_C_A2488_v1.md#decision-reviewed-factor-cost) | The single-site volume bound in (2) and the signed addition bound (9) for the residual. |
| dependency | [C2484](Yin_C_A2484_v1.md#decision-reviewed-fixed-labels) | Fixed supports, sizes and infinite-order central difference in the application. |
| dependency | [C2487](Yin_C_A2487_v1.md#decision-reviewed-diffuse-rank) | Fixed supports, sizes and infinite-order diagonal differences in the application. |

### Decision reviewed-residual-growth

| Field | Value |
| --- | --- |
| date | 2026-12-30T00:37 |
| status | proved |
| reason | The flag argument controls all lattice indices with one determinant. It gives simultaneous expansion on short seeds even modulo small images, and the rank limit and circuit consequences at each fixed radius. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All short seeds, arbitrary small exceptional images, word space dimension in the rank limit, volume and circuit consequences. |
| argument | [Argument](#argument) | Clearing rational denominators, choosing the flag, summing ranks, the common determinant and the residual cost. |
| dependency | [C128](Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Zariski closed sublevels for bounded operator matrices with commuting scalar parameters. |
| dependency | [C2492](Yin_C_A2492_v1.md#decision-reviewed-common-flag) | Clearing in (9) with an additional reduced denominator here, and rank addition for triangular matrices. |
| dependency | [C2488](Yin_C_A2488_v1.md#decision-reviewed-factor-cost) | The single-site volume bound in (2) and the signed addition bound (9) for the residual. |
| dependency | [C2484](Yin_C_A2484_v1.md#decision-reviewed-fixed-labels) | Fixed supports, sizes and infinite-order central difference in the application. |
| dependency | [C2487](Yin_C_A2487_v1.md#decision-reviewed-diffuse-rank) | Fixed supports, sizes and infinite-order diagonal differences in the application. |
| review | [R2466](../audits/reviews/Yin_R_A2466_v1.md#finding) | All subquotient and growth estimates, arithmetic, quantifiers, normalized rank limit and both fixed-support applications. |
