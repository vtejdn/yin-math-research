---
author: Yin
---

# A lower bound for the logarithmic integral of the largest singular values from row supports

A delegated researcher for Yin developed this project deduction on 14 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S25](../strategies/Yin_S_A0025.md#route).
In the [simultaneous prime construction](Yin_C_A0480_v1.md#statement) an integral matrix acts by a very small rational scalar on a proportion of the space tending to one.
We ask how much of this subspace a sparse matrix can retain, allowing the group, the eigenspace and the size to vary.
For an integral matrix on any group a certain initial part of the decreasing singular value function has a nonnegative logarithmic integral.
The length of this part yields a restriction even for approximate eigenvalues.
The estimate need not reach the bottom of the positive singular spectrum.

## Statement

Let \(B\ne0\) be a finite rectangular matrix over \(\mathbb CG\) for any discrete group \(G\), with \(n\) columns.
Use left convolution, the group trace \(\tau\) and its sum \(\operatorname{Tr}\) on matrix diagonals.
For \(0<t<n\) put
\[
   \mu_t(B)=\inf\{u\ge0:\operatorname{Tr}\mathbf1_{(u,\infty)}(|B|)\le t\},
   \qquad
   J_B(a)=\int_0^a\log\mu_t(B)\,dt\quad(0<a\le n).
\]
Here \(\log 0=-\infty\).
At \(a=\operatorname{rk}B=\operatorname{Tr}\mathbf1_{(0,\infty)}(|B|)\) this gives exactly the [omitted-zero integral of A0006](../tasks/Yin_T_A0006_v2.md#contract).
We use the distribution and singular number conventions in [Fack and Kosaki, Definitions 1.3, 2.1 and Proposition 2.2, pp. 272–274](../literature/pdf/FK86.pdf#page=5), with the trace on the input for a rectangular matrix.
Indeed the right-continuous distribution tail in the definition gives \(\mu_t(B)>u\) precisely for \(t\) below that tail at \(u\), so the decreasing function has the singular value distribution.

Write \(m_{ij}=|\operatorname{supp}B_{ij}|\), \(s_i=\sum_j m_{ij}\), \(S(B)=\sum_i s_i\), after collecting coefficients.
A term counts once for its row, column and group label, regardless of magnitude.
Assume each nonzero coefficient has modulus at least \(\delta>0\).
Let \(k\) be the number of nonzero columns and \(h=\max_i s_i\).
Put
\[
        R_0(B)=\sum_{j:\,B_{\cdot j}\ne0}
               \frac{1}{\min_{i:\,m_{ij}>0}s_i}.
\]

### The part of the spectrum covered by the estimate

For any ordering of the rows, let \(J_i\) be the columns with their first nonzero entry in row \(i\) in this order.
For every \(i\) with \(J_i\ne\varnothing\) choose a nonempty \(K_i\subseteq J_i\) and strictly positive weights \(\theta_{ij}\) on \(K_i\) summing to one.
Set
\[
 \begin{split}
       S_{ij}&=\tau(B_{ij}^*B_{ij}),\qquad
       a_i=\left(\sum_{j\in K_i}\theta_{ij}m_{ij}\right)^{-1},
       \qquad R=\sum_i a_i ,
 \end{split}
\]
omitting rows with \(J_i=\varnothing\) in this and subsequent sums over the selected rows.
Then
\[
   J_B(R)\ \ge\
       \frac12\sum_i a_i\sum_{j\in K_i}
                       \theta_{ij}\log\frac{S_{ij}}{\theta_{ij}}
       \ \ge\ R\log\delta .                                         \tag{1}
\]
In particular \(\operatorname{rk}B\ge R\) and \(J_B(a)\ge a\log\delta\) for \(0<a\le R\).

One can take \(R\ge R_0(B)\), and
\[
         R_0(B)\ge\frac{k}{h},\qquad
         R_0(B)\ge\frac{(\operatorname{rk}B)^2}{S(B)} .
                                                                    \tag{2}
\]
For a square matrix with nonzero diagonal entries one has
\[
            R_0(B)\ge\sum_{i=1}^n\frac1{s_i}\ge\frac{n^2}{S(B)} .
\]
Thus for integral matrices the original lower bound zero holds on every initial interval covered by (1), including the entire positive spectrum if \(R=\operatorname{rk}B\).

### Concentration and logarithmic loss

Use any \(a\in(0,R]\) and \(M\ge\max(\delta,\|B\|)\).
For \(0<u<\delta\) write \(r=\operatorname{Tr}\mathbf1_{(u,\infty)}(|B|)\).
Then
\[
      (a-r)_+\log(\delta/u)\le r\log(M/\delta),
      \qquad
      r\ge a\frac{\log(\delta/u)}{\log(M/u)} .                        \tag{3}
\]
In particular, for an integral \(B\) if the proportion of directions with singular values greater than \(u<1\) is at most \(\epsilon<a/n\), then
\[
                    \log(1/u)\le
                      \frac{\epsilon}{a/n-\epsilon}\log M
                       \qquad(M\ge\max(1,\|B\|)).
\]
The remaining singular values can be zero.
For an integral square \(A\) and \(\lambda\notin\mathbb Z\), apply (3) directly to \(B=A-\lambda I_n\) with \(\delta=\min(1,\operatorname{dist}(\lambda,\mathbb Z))\).
In particular, if \(A\) acts by \(\lambda\) on a subspace of dimension at least \((1-\epsilon)n\), then
\[
                      S(A)\ge n(\epsilon^{-1}-1)
                            \qquad(0<\epsilon<1).                    \tag{4}
\]
For subspace assertions take closed right invariant subspaces, with dimensions measured by the trace of the projections onto them.

There is also a bound at the scale of a small nonzero eigenvalue.
Suppose \(\|(A-\lambda I_n)\xi\|\le v\|\xi\|\) throughout a subspace of dimension at least \((1-\epsilon)n\), with \(0\le v<|\lambda|\), \(u=|\lambda|+v<1\) and \(0<\epsilon<1\).
Then
\[
          S(A)\ \ge\
             \frac{(1-\epsilon)^2 n}{\epsilon}
                    \frac{\log(1/u)}{\log(M/u)}
                      \qquad(M\ge\max(1,\|A\|)).                    \tag{5}
\]
See [several simultaneous spectral tests](#several-simultaneous-spectral-tests) for the corresponding restriction at finitely many distinct nonintegral rational values, including nonnormal matrices.
The [examples and applications](#examples-and-applications) give equality cases and the resulting restrictions on preserving the large eigenspaces of C480 and C485.

## Argument

### One row

For a single entry \(Y\) with \(m\) terms, the estimate \(\operatorname{rk}Y\ge1/m\) is [Thom, Theorem 9, pp. 8–9](../literature/pdf/Tho15.pdf#page=9).
We use the norm comparison in its proof to obtain a logarithmic estimate for a row of entries.

Suppress the row index and write \(Y=(Y_j)_{j\in K}\) with \(Y_j\ne0\), \(m_j=|\operatorname{supp}Y_j|\), \(S_j=\tau(Y_j^*Y_j)\) and \(a=(\sum_j\theta_j m_j)^{-1}\).
Let \(Z=YY^*=\sum_j Y_jY_j^*\).
Use its distribution for the trace \(\tau\) of mass one.
The positive singular values of \(Y\) are the square roots of the positive spectral values of \(Z\), with the same trace weights by polar decomposition.
We shall show
\[
        \int_0^a \log\mu_t(Y)\,dt
                  \ge\frac{a}{2}\sum_j\theta_j\log(S_j/\theta_j).     \tag{6}
\]
Here \(a\le1\), so using the output distribution and adding zero mass on the input side if needed gives the same integral.

Partition \([0,\|Z\|]\) into finitely many intervals of positive length, including zero in the first interval.
For each spectral projection \(E\) of such an interval with \(p_E=\tau(E)>0\) let \(b_E>0\) be the upper endpoint and set
\[
       x_{Ej}=\frac{\tau(EY_jY_j^*)}{p_E S_j},
       \qquad q_E=\sum_j\theta_j x_{Ej}.
\]
In fact \(0\le x_{Ej}\le m_j\), since the norm of \(Y_j\) is at most its sum of absolute coefficients, bounded by \(\sqrt{m_j S_j}\) by Cauchy–Schwarz.
Also \(\sum_E p_E x_{Ej}=1\).
It follows that \(0\le a q_E\le1\), \(\sum_E p_E q_E=1\) and
\[
                 b_E\ge\frac{\tau(EZ)}{p_E}=\sum_j S_j x_{Ej}.
\]
For \(q_E>0\) write the last sum as \(q_E\) times the average of \(S_j/\theta_j\) with weights \(\theta_j x_{Ej}/q_E\).
Concavity of the logarithm gives
\[
          q_E\log b_E
             \ge q_E\log q_E
                     +\sum_j\theta_j x_{Ej}\log(S_j/\theta_j).
\]
The same inequality holds for \(q_E=0\) with \(0\log0=0\).
Summing with weights \(p_E\) and using \(x\log x\ge x-1\) gives
\[
                  \sum_E p_E\,a q_E\log b_E
                           \ge a\sum_j\theta_j\log(S_j/\theta_j).
\]
The left side uses a fraction \(a q_E\) of each interval mass and has total selected mass \(a\).
It is therefore at most the integral over the largest \(a\) units of mass of the logarithms of the upper endpoints, by moving any selected mass below the cutoff to unselected mass above it.
Use nested dyadic subdivisions.
The upper endpoints evaluated on the decreasing rearrangement of \(Z\) decrease pointwise to that rearrangement.
Apply monotone convergence to the differences from the initial constant logarithm.
This gives (6) after dividing by two, also proving that the integral down to \(a\) is finite.

### A triangular restriction

For the order in (1), retain the selected rows and group the columns in their respective sets \(K_i\).
Earlier rows vanish on later column sets, so this is a block lower triangular restriction of \(B\) with rectangular diagonal rows \(Y_i=(B_{ij})_{j\in K_i}\).
To apply the triangular determinant formula we cut these rows to maps between projection ranges.

Fix \(0<c<1\).
Since (6) gives \(\operatorname{rk}Y_i\ge a_i\), the largest \(c a_i\) units of singular value mass of \(Y_i\) are bounded away from zero.
Indeed the masses above positive thresholds increase to the rank as the thresholds decrease to zero.
Use the finite tracial extension by the tensor factor \(L^\infty([0,1])\) with Lebesgue measure, embedding every operator as constant.
This leaves all the original spectral measures unchanged.
Let \(P_i\) in the input block select these largest \(c a_i\) units for \(|Y_i|\).
More explicitly use the spectral projection strictly above the cutoff \(\mu_{c a_i}(Y_i)\) and the needed fraction of its level projection, tensoring the latter with an interval indicator.
The trace above the cutoff is at most \(c a_i\) and that at or above it is at least \(c a_i\) by the distribution formula.

For the polar part \(U_i\) of \(Y_i\) let \(V_i=U_iP_i\), mapping the chosen input into the corresponding row.
Compress the input by \(P=\bigoplus_i P_i\) and on the output apply \(\bigoplus_i V_i^*\).
The resulting operator \(T\) on the \(P\)-corner is lower triangular with boundedly invertible diagonal \(P_i|Y_i|P_i\) in each of its corners.
It is boundedly invertible there by finite triangular elimination.
By the [bounded triangular determinant formula of Haagerup and Schultz, Proposition 2.24](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization),
\[
                 \operatorname{Tr}\log|T|
                    =\sum_i\int_0^{c a_i}\log\mu_t(Y_i)\,dt .
\]
Indeed reverse the block order to use the upper triangular formula.
Normalize the trace of the whole corner by \(cR\) and each diagonal trace by \(c a_i\).
The weights \(a_i/R\) give the displayed equality on returning to the original trace.

For \(0<t<cR\) one has \(\mu_t(T)\le\mu_t(B)\).
In fact on the spectral subspace of \(|T|\) above a threshold \(u\ge0\), embedded in the original input in the tracial extension, \(\|B\xi\|\ge\|T\xi\|>u\|\xi\|\) for every nonzero vector.
Projection onto the spectral subspace of \(|B|\) above \(u\) is injective there, so polar decomposition bounds its dimension as in [C448, (4)](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold).
Thus
\[
        J_B(cR)\ge\sum_i\int_0^{c a_i}\log\mu_t(Y_i)\,dt
             \ge\frac c2\sum_i a_i\sum_{j\in K_i}
                                   \theta_{ij}\log(S_{ij}/\theta_{ij}).
\]
The second inequality uses (6) and the fact that the mean of a decreasing function on an initial interval can only increase when that interval shrinks.
Let \(c\uparrow1\), using monotone convergence after subtracting the logarithm from an upper bound.
This proves the first inequality of (1).
The second follows from \(S_{ij}\ge\delta^2\) and \(\theta_{ij}\le1\).
The rank assertion and all shorter initial intervals follow as claimed.

### The length and the concentration estimates

Order the rows by increasing \(s_i\), skipping empty rows.
Take \(K_i=J_i\) and uniform weights.
Then \(a_i=|J_i|/\sum_{j\in J_i}m_{ij}\ge |J_i|/s_i\).
This charges each nonzero column at its least row count, giving \(R\ge R_0(B)\).
The first inequality of (2) follows immediately.
In the finite graph of nonzero entries with row and column vertices, a largest matching has size \(l\ge\operatorname{rk}B\) by [the finite covering argument of C512](Yin_C_A0512_v1.md#two-finite-matching-facts).
Only the zero pattern is needed for that argument.
Each matched column contributes at least the reciprocal of its matched row count, and these rows are distinct.
Hence \(R_0(B)\ge l^2/S(B)\) by Cauchy–Schwarz.
Use the diagonal matching for the stated square case.

If \(r<a\), then
\[
             a\log\delta\le J_B(a)\le r\log M+(a-r)\log u .
\]
Rearrangement proves (3), which is automatic for \(r\ge a\).
The estimate at proportion \(\epsilon\) follows since \(r/(a-r)\) is increasing there for \(r<a\).

For (4), \(A-\lambda I_n\) has every diagonal entry nonzero, at most \(S(A)+n\) terms and rank at most \(\epsilon n\).
Apply (2) and the diagonal bound to get \(n^2/(S(A)+n)\le\epsilon n\).
For (5), on the given subspace the norm of \(A\xi\) lies between \((|\lambda|-v)\|\xi\|\) and \(u\|\xi\|\).
Consequently \(\operatorname{rk}A\ge(1-\epsilon)n\) by polar decomposition and \(\operatorname{Tr}\mathbf1_{(u,\infty)}(|A|)\le\epsilon n\) by [C448, (4)](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold).
Use (3) for \(A\) with \(a=R_0(A)\), \(\delta=1\) and then (2).

### Several simultaneous spectral tests

Let \(A\in M_n(\mathbb ZG)\) have at most \(h\ge1\) terms per row.
For distinct nonintegral rationals \(\lambda_1,\ldots,\lambda_d\), \(d\ge1\), let
\[
       m_i(v)=\operatorname{Tr}\mathbf1_{[0,v]}(|A-\lambda_i I_n|),
       \qquad H=1+h+\cdots+h^d .
\]
Then
\[
                       \sum_i m_i(0)\le n(1-1/H).                    \tag{7}
\]
For this exact bound one can even take distinct complex numbers outside the algebraic integers.

For a quantitative version at rational values choose \(P(x)=\prod_i(q_i x-p_i)\) where \(\lambda_i=p_i/q_i\) with integer \(p_i,q_i\), \(q_i>0\).
Use \(M\ge\max(1,\|A\|)\) and \(|f|_M=\sum_j|f_j|M^j\) for polynomials \(f(x)=\sum_j f_j x^j\).
Define
\[
 \begin{aligned}
   L_i(x)&=\prod_{j\ne i}\frac{x-\lambda_j}{\lambda_i-\lambda_j},
   &D_j f(x)&=\frac{f(x)-f(\lambda_j)}{x-\lambda_j},\\
   C_0^2&=\sum_i |L_i|_M^2,
   &C_1^2&=\sum_{i,j}|D_j L_i|_M^2,\qquad
   C_2^2=\sum_j |D_j P|_M^2 .
 \end{aligned}
\]
Take nonnegative square roots.
For \(v>0\) with \(v C_1<1\) and \(w=v C_0 C_2/(1-v C_1)<1\) one has
\[
         \sum_i m_i(v)\le
              n-\frac nH\frac{\log(1/w)}{\log(|P|_M/w)} .           \tag{8}
\]
Thus fixed \(h,d,M,\lambda_i\) exclude concentration of the entire dimension in these approximate eigenspaces at arbitrarily small scales, uniformly in \(n\) and the group.

To prove this, the integral \(P(A)\) has at most \(H\) terms per row, by expanding powers.
No column can vanish.
In fact if a polynomial with all roots outside the algebraic integers annihilates a coordinate vector supported at the group identity, its cyclic span under \(A\) is finite-dimensional, supported in a finite set and invariant.
Compress \(A\) to the finitely many coordinate and group positions supporting a basis of that span.
This is an integer matrix and agrees with \(A\) on the span, so an eigenvalue on the nonzero invariant span is both a root of the polynomial and a root of a monic integer characteristic polynomial.
This is impossible.
Consequently (2) gives rank at least \(n/H\).
For complex parameters use the polynomial \(\prod_i(x-\lambda_i)\) for this same rank conclusion.

For \(\xi_j\) in the spectral subspace defining \(m_j(v)\) and \(\xi=\sum_j\xi_j\), write \(b^2=\sum_j\|\xi_j\|^2\).
The polynomial identity defining \(D_j\) gives
\[
     \|f(A)\xi_j-f(\lambda_j)\xi_j\|
                         \le v |D_jf|_M\|\xi_j\|.
\]
Apply it to \(L_i\), sum in \(j\), and use Cauchy–Schwarz followed by the Hilbert space norm on the list indexed by \(i\).
Since \(L_i(\lambda_j)\) equals the Kronecker delta, this gives
\[
                 b\le C_0\|\xi\|+v C_1 b .
\]
Thus the summation map on the direct sum of these subspaces is bounded below for \(v C_1<1\).
Its closed image has dimension \(\sum_j m_j(v)\) by polar decomposition.
At \(v=0\) this image lies in \(\ker P(A)\), proving (7).
For (8) we have \(\|P(A)\xi\|\le v C_2 b\le w\|\xi\|\) on the image.
Now \(\|P(A)\|\le |P|_M\), and \(|P|_M\ge1\).
Use [C448, (4)](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) and (3) for \(P(A)\) with \(a=n/H\), \(\delta=1\).
The dependence on the separations and denominators in (8) is explicit.

### Examples and applications

For a scalar sum of all elements of a finite group of order \(h\), the rank is \(1/h\), since dividing by \(h\) gives the projection onto the constants.
Using any number of copies on the diagonal realizes \(R_0=k/h=\operatorname{rk}B\).
Thus the length \(k/h\) cannot be increased in general.
Equality in the first bound of (1) holds for a single row of \(k\) group elements with uniform weights, since \(YY^*=k\).
The identity matrix gives equality in the second.
For the integral matrix
\[
                       B=\begin{pmatrix}1&b\\0&1\end{pmatrix}
                          \qquad(b\in\mathbb Z,\ b\ne0)
\]
start with the last row, giving \(R=2\).
Its two singular values are \(M=\|B\|>1\) and \(1/M\).
This gives equality in (3) for \(a=2,\delta=1,u=1/M,r=1\).

For the matrix \(B_N\) of size \(t\) in [C485](Yin_C_A0485_v1.md#integrality-and-spectral-bounds), put \(m=\lfloor\sqrt N\rfloor\).
The rank bound \(2t/p^4\) there for each prime contribution gives
\[
          \operatorname{rk}(B_N+q^{-1}I_t)
              \le 2t\sum_{l>m} l^{-4}\le\frac{2t}{3m^3},
\]
by integration, with \(q\ge\exp(N/2)\) the [product of the selected primes](Yin_C_A0478_v1.md#one-involution-for-all-primes).
Therefore any integral matrix \(A\) of size \(t\) on any group retaining this eigenvalue on dimension at least \(t(1-2/(3m^3))\) has
\[
                         S(A)\ge t(3m^3/2-1)
\]
by (4).
Even a subspace of dimension \(t(1-O(N^{-3/2}))\) on which \(\|(A+q^{-1}I_t)\xi\|\le(2q)^{-1}\|\xi\|\) requires \(S(A)\ge c t N^{3/2}\) for some \(c>0\) and large \(N\) when \(\log\max(1,\|A\|)=O(N)\).
Indeed (5) applies with \(u=3/(2q)\), so the logarithm ratio stays bounded below by a positive constant.
In particular one can allow a perturbation of rank \(O(tN^{-3/2})\) and another of norm at most \(1/(2q)\) in any common overgroup, provided the resulting matrix is integral and has the stated norm bound.
Intersect the original eigenspace with the kernel of the first perturbation, losing at most its rank.

For [C480](Yin_C_A0480_v1.md#decision-reviewed-torsion-free-loss), the eigenvalue \(-d^4/q_N\) is nonintegral for large \(N\) since \(d\) is a power of two and \(q_N>1\) is odd.
Preserving dimension \(k_N(1-2/d)\) requires at least \(k_N(d/2-1)\) terms by (4).
The same order of growth is necessary by (5) for an error of at most half the absolute eigenvalue on this dimension, when the new operator norm has logarithm bounded above by \(O(N)\).
Indeed \(\log q_N\ge N/2\) and \(\log d=O(\log N)\).

These applications allow changes of all the coefficient labels.
They bound the number of terms after expansion.
The [circuit criterion of C482](Yin_C_A0482_v1.md#statement) counts additions, which can reuse previously computed values.
For example \(\prod_{j=0}^{l-1}(1+g^{2^j})\) for \(g\) of infinite order uses \(l\) such gates and has \(2^l\) terms.
No lower bound of order \(tN^{3/2}\) on arbitrary circuit size follows from the term count alone.
Nor does (1) control the logarithm on \(R<t<\operatorname{rk}B\) when this interval is nonempty.

## Source scope

The search on 14 December 2026 UTC concerned uncertainty principles for group rings, von Neumann dimension, row supports and logarithmic bounds for singular values.
The [published paper of Andreas Thom](../literature/pdf/Tho15.pdf#page=9), Theorem 9 and its proof (3)–(5) on printed pp. 8–9, PDF pp. 9–10, gives the scalar support and rank comparison for arbitrary groups.
The scalar norm estimate above is included directly.
For the singular number convention the [published Fack–Kosaki text](../literature/pdf/FK86.pdf#page=5), printed pp. 272–274, PDF pp. 5–7, was checked at Definition 1.3, Definition 2.1 and the distribution formula of Proposition 2.2, including the weak inequality in the cutoff.
These readings supply attribution and conventions.
The use of the triangular determinant theorem is confined to the bounded case in the [existing source inspection](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization).

## Current assessment

[Selected decision](#decision-reviewed-initial-logarithms)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T00:21 |
| status | open |
| reason | The weighted row estimate, triangular restriction, concentration bounds and applications await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Integral on the largest singular values, concentration restrictions, several approximate eigenvalues, equality cases and applications. |
| argument | [Argument](#argument) | Whole argument including (1)–(8), the finite spectral partitions, the rectangular cuts, the interpolation constants and the coefficient counts. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Bounded triangular logarithm with normalized corner weights, used on the selected subspace and rescaled to the summed trace. |
| dependency | [C448](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) | Spectral subspace comparison at a nonnegative threshold, including the finite tracial version. |
| dependency | [C512](Yin_C_A0512_v1.md#two-finite-matching-facts) | Rank bounded by the maximum matching size for the finite graph of nonzero entries, with no lamp hypotheses needed. |
| dependency | [C485](Yin_C_A0485_v1.md#integrality-and-spectral-bounds) | Rank at most twice the size divided by the fourth power of the prime for each contribution and the scalar on the common kernel. |
| dependency | [C478](Yin_C_A0478_v1.md#one-involution-for-all-primes) | Lower bound on the logarithm of the prime product used in both examples. |
| dependency | [C480](Yin_C_A0480_v1.md#decision-reviewed-torsion-free-loss) | Eigenvalue, dimension, power of two and prime product bound in the torsion-free construction. |
| support | [C482](Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Circuit cost compared with the support after expansion. |
| support | [Tho15, Theorem 9](../literature/pdf/Tho15.pdf#page=9) | Communications in Mathematics 23 (2015), pp. 8–9, scalar rank bound and norm comparison. |
| support | [FK86](../literature/pdf/FK86.pdf#page=5) | Definitions 1.3 and 2.1, Proposition 2.2 on pp. 272–274, for the singular number convention. |

### Decision reviewed-initial-logarithms

| Field | Value |
| --- | --- |
| date | 2026-12-14T00:36 |
| status | proved |
| reason | The scalar norm estimate and weighted logarithm control the selected rows. Cutting their polar decompositions gives a triangular restriction and the asserted initial integral, including the sparse restrictions on approximate eigenspaces. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Integral on the largest singular values, concentration restrictions, several approximate eigenvalues, equality cases and applications. |
| argument | [Argument](#argument) | Whole argument including (1)–(8), the finite spectral partitions, the rectangular cuts, the interpolation constants and the coefficient counts. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Bounded triangular logarithm with normalized corner weights, used on the selected subspace and rescaled to the summed trace. |
| dependency | [C448](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) | Spectral subspace comparison at a nonnegative threshold, including the finite tracial version. |
| dependency | [C512](Yin_C_A0512_v1.md#two-finite-matching-facts) | Rank bounded by the maximum matching size for the finite graph of nonzero entries, with no lamp hypotheses needed. |
| dependency | [C485](Yin_C_A0485_v1.md#integrality-and-spectral-bounds) | Rank at most twice the size divided by the fourth power of the prime for each contribution and the scalar on the common kernel. |
| dependency | [C478](Yin_C_A0478_v1.md#one-involution-for-all-primes) | Lower bound on the logarithm of the prime product used in both examples. |
| dependency | [C480](Yin_C_A0480_v1.md#decision-reviewed-torsion-free-loss) | Eigenvalue, dimension, power of two and prime product bound in the torsion-free construction. |
| support | [C482](Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Circuit cost compared with the support after expansion. |
| support | [Tho15, Theorem 9](../literature/pdf/Tho15.pdf#page=9) | Communications in Mathematics 23 (2015), pp. 8–9, scalar rank bound and norm comparison. |
| support | [FK86](../literature/pdf/FK86.pdf#page=5) | Definitions 1.3 and 2.1, Proposition 2.2 on pp. 272–274, for the singular number convention. |
| review | [Independent finding R467](../audits/reviews/Yin_R_A0467_v1.md#finding) | The row and matrix inequalities, several spectral tests and the quantitative applications with their individual normalizations. |
