---
author: Yin
---

# Recovering the logarithmic determinant by fixing coefficients at a single site

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route) and [S110](../strategies/Yin_S_A0110.md#route) we can test the loss by rational comparisons of finite Gram determinants.
We prescribe the input only at the identity, even when the input has several coordinates.
A matrix of minimum costs varies monotonically with the fraction of linear constraints.
Integrating the logarithm of its determinant gives the exact loss.

## Statement

### A path of positive numerical matrices

Let \(H\) be any discrete group and \(0\le X\le I\) an injective \(k\)-square matrix over its group von Neumann algebra, \(k\ge1\).
Use left convolution, the numerical matrix \(E X=[X]_e\) of identity coefficients and the summed trace \(\mathrm t=\operatorname{Tr}_k E\).
Numerical matrices act at every group point.
For \(0<b<1\) set \(\beta=b/(1-b)\).
There is a unique positive definite numerical matrix \(U_b\) solving
\[
           E\big((X+\beta U_b)^{-1}\big)=(1-b)U_b^{-1}.               \tag{1}
\]
It is continuous and nondecreasing in the positive semidefinite order, with \(U_b\le EX\le I\).
In the extended sense,
\[
           \boxed{\quad -\mathrm t\log X
                          =\int_0^1-\log\det U_b\,db .\quad}           \tag{2}
\]
For \(k=1\), \(\beta U_b=x_X(1-b)\) in the convention of [C1694](Yin_C_A1694_v1.md#statement).
Compare the scalar logarithm calculation in [C1695](Yin_C_A1695_v1.md#argument).
Here there is no assumption that the expected resolvent is scalar.

### The cost at the identity

Use \(m\ge2\) copies \(H_i\) of \(H\) in their free product \(\Gamma\), indexed by \(1\le i\le m\), and the corresponding copies \(X_i\).
Take any numerical orthogonal projection \(P\) of size \(m\) with all diagonal entries \(1-b\).
At each \(g\in\Gamma\) require the list of values of \(v_1,\ldots,v_m\in(\mathbb C\Gamma)^k\) to lie in \(\operatorname{ran}P\otimes\mathbb C^k\).
For \(z\in\mathbb C^k\),
\[
   \inf_{v_1(e)=z}\sum_i\langle X_i v_i,v_i\rangle
                       =\frac{z^*U_b z}{1-b}.                         \tag{3}
\]
In particular only the common diagonal matters.

### Integer witnesses

Let \(A\in M_k(\mathbb ZH)\), choose an integer \(c\ge\max(1,\|A\|_{\ell^1})\) bounding the total absolute coefficient sum, and use
\[
          X=A^*A/c^2+\pi_{\ker A},\qquad
          L=\operatorname{rk}(A)\log c-\mathcal P_H(A).
\]
Here \(\mathcal P\) integrates the logarithm of the strictly positive singular values in summed trace.
Take \(P\) rational.
Use \(k\) admissible lists as in (3) with integral coefficients and let \(R\) have their vectors \(v_1(e)\) as columns, requiring \(\det R\ne0\).
For each list use arbitrary \(w_i\in(\mathbb Z\Gamma)^k\).
Write \(G\) for the ordinary coefficient Gram matrix of the \(k\) columns formed by stacking, for each list, all the pairs
\[
                     \left(A_i v_i,\ c(v_i-A_i^* w_i)\right)
                             \qquad(1\le i\le m),
\]
where \(A_i\) is the copy on \(H_i\).
When \(A\) is injective the second members of the pairs can be omitted throughout.
Then
\[
       D(b):=\inf\frac{(1-b)^k\det G}{c^{2k}|\det R|^2}
                   =\det U_b\in(0,1],\qquad
       h(b):=\tfrac12\log(1/\det U_b).                                 \tag{4}
\]
The infimum ranges over the indicated finite lists and auxiliary columns.

For \(m=2^n\) and \(b=r/m\), \(1\le r<m\), we may project off the first \(r\) rows of a Walsh matrix with first row all ones.
Thus a nested list of rational constraints suffices.
We have
\[
  \boxed{\quad
     L=\lim_{n\to\infty}\frac1{2^n}
                   \sum_{r=1}^{2^n-1}h(r/2^n),\qquad
     \tfrac12\sum_{j\ge1}2^{-j}h(2^{-j})\le L
                          \le\sum_{j\ge1}2^{-j}h(2^{-j}) .
  \quad}                                                               \tag{5}
\]
The limit is increasing in the weak sense.
For a lower witness to any strict threshold below \(L\) one may use a single \(m\) in the limit formula with finite integral choices in (4) at each index.
The dyadic series needs only the zero-sum condition \(\sum_i v_i=0\).
There each list consists of successive differences of \(m-1\) slots with zero end values, as in [C2765](Yin_C_A2765_v1.md#the-interval-and-its-one-constraint).
All groups required in (4) can be taken inside \(H*\mathbb Z\).

The exact limit in (5) uses \(h\) throughout.
In just the two series inequalities one may use factors \(1/2\) and \(k\), respectively, and replace \(h\) by the single-list quantity
\[
      \sup\log^+\frac{c\|v_1(e)\|}
              {\sqrt{(1-b)\sum_i(\|A_i v_i\|^2+c^2\|v_i-A_i^* w_i\|^2)}} ,
                       \qquad v_1(e)\ne0 .                              \tag{6}
\]
Consequently the finite tests apply both individually and uniformly at fixed \(k,c\), also for singular \(A\).
No bound on the number of group labels within an individual slot is imposed.

## Argument

### Solving the matrix equation

For numerical \(T>0\) put
\[
            U(T)=\big(E((X+T)^{-1})\big)^{-1}-T,\qquad
            U_\infty=EX .
\]
Let \(Jz\) be supported at the identity with value \(z\).
The infimum over \(\xi(e)=z\) of
\[
        \langle X\xi,\xi\rangle
                       +\sum_{g\ne e}\xi(g)^* T\xi(g)                  \tag{7}
\]
is \(z^* U(T)z\).
Indeed adding \(z^*Tz\) gives the form of \(X+T\), minimized by
\[
                (X+T)^{-1}J\big(E((X+T)^{-1})\big)^{-1}z .
\]
This has the required value at the identity since \(J^*YJ=EY\), and is orthogonal in that form to the variations vanishing there.
One can approximate the minimizing vector by finite truncations retaining the identity.

This proves \(0<U(T)\le U_\infty\), using injectivity at the minimizer and testing \(Jz\) for the upper bound.
It also proves that \(U\) is nondecreasing in \(T\).
For \(a>1\), testing at the minimizer for \(T\) gives
\[
                           U(aT)<aU(T)
\]
in the positive definite sense, since the first term of (7) is strictly positive when \(z\ne0\).

Starting at \(V_0=U_\infty\) iterate \(V_{n+1}=U(\beta V_n)\).
The sequence decreases.
Since \(X\) is injective, \(sE((X+sI)^{-1})\to0\) in numerical norm as \(s\downarrow0\), by spectral integration on the \(k\) coordinate vectors.
Thus for small \(s>0\) we have \(\beta U(sI)\ge sI\).
It follows by induction from \(U_\infty\ge U(sI)\) that \(\beta V_n\ge sI\).
The positive definite limit satisfies \(U_b=U(\beta U_b)\), which expands to (1).

If two positive definite solutions \(V,W\) have least scale \(a\) with \(V\le aW\) greater than one, then \(V\le U(a\beta W)<aW\), impossible.
Interchanging them gives uniqueness.
The iterations give monotonicity in \(b\).
On any compact interior interval all solutions are bounded above and bounded away from zero, so continuity follows by taking subsequential limits and using uniqueness.

### Integrating along the path

Set \(T_b=\beta U_b\).
For \(T>0\) put \(F(b,T)=b\log\det T-\mathrm t\log(X+T)\), \(f(b)=F(b,T_b)\).
The derivative in the numerical Hermitian direction \(B\) is
\[
            \operatorname{Tr}_k\big((b T^{-1}-E((X+T)^{-1}))B\big).
\]
For the tracial logarithm this follows by differentiating the resolvent integral
\(\log Y=\int_0^\infty((1+s)^{-1}I-(Y+sI)^{-1})\,ds\) at \(Y=X+T\).
The differentiated integrand is bounded by \(\|B\|/(\lambda_{\min}(T)+s)^2\) there, and under the trace the two resolvents combine by cyclicity.
The derivative vanishes at \(T_b\) by (1).

Consequently for \(0<a<d<1\)
\[
                     f(d)-f(a)=\int_a^d\log\det T_b\,db .              \tag{8}
\]
Indeed on each subinterval \([x,y]\) change \(T_x\) to \(T_y\) first at \(x\), then change \(x\) to \(y\).
The first change is bounded in absolute value by a constant times \(\|T_y-T_x\|^2\), by the vanishing derivative and the resolvent identity on this compact range.
These errors sum to zero in the limit since the maximum increment tends to zero and the sum of the norms is at most \(\operatorname{Tr}_k(T_d-T_a)\) by monotonicity.
The second changes give the right Riemann sums.

As \(b\uparrow1\), \(T_b\) is between fixed positive scalar multiples of \(\beta I\).
Therefore \((1-b)\log\det T_b\to0\) and
\[
       0\le \mathrm t\log(X+T_b)-\log\det T_b
                            \le k\log(1+1/\lambda_{\min}(T_b))\to0
\]
by order of the logarithm, so \(f(1-)=0\).
At zero, \(T_b\le\beta I\) and
\(\mathrm t\log(X+T_b)\to\mathrm t\log X\) by comparison with \(X\) and \(X+\beta I\), using scalar regularization and monotone convergence.
Equation (8) gives a limit \(f(0+)\) finite or \(+\infty\), since \(\log\det T_b\le0\) near zero.
If \(-\mathrm t\log X<\infty\) this limit is finite by \(f(b)\le-\mathrm t\log X\) near zero.
Whenever \(f(0+)\) is finite, (8) makes \(-\log\det T_b\) integrable near zero.
There \(0\le-b\log\det T_b\le\int_0^b-\log\det T_s\,ds\to0\).
This gives \(f(0+)=-\mathrm t\log X\) in all cases.
Finally \(\log\det T_b=k\log\beta+\log\det U_b\) and \(\int_0^1\log\beta\,db=0\), proving (2).

### Splitting a column at the root

Use the graph with sites \(g\in\Gamma\) and right cosets \(H_i g\) labelled by their factor \(i\), with incidence given by membership.
It is connected by generation, and a cycle without repetitions would give a product of nonidentity syllables from successively distinct factors equal to the identity.
Thus it is a tree, also when the factors are trivial.
By right translation the cost of each coset of type \(i\) is the form of \(X\) on the values of \(v_i\) there.
The site constraint relates only the incidence values at that site.

At a site with value \(z\) fixed on one incidence \(i\), let each other incidence cost its squared norm for a common matrix \(V>0\).
The minimum cost on these others is \(\beta z^*Vz\).
Indeed the full list of minimum norm is
\[
                      \frac{Pe_i}{1-b}\otimes z ,
\]
where \(e_i\) is the numerical coordinate vector.
It has the prescribed value and is orthogonal in the weighted norm to all admissible differences vanishing at \(i\).
Its full cost is \(z^*Vz/(1-b)\).

Root at the identity site.
If a child coset allows no further sites with nonzero values, its cost matrix on the incoming value is \(V_0\).
If child cosets one generation down cost \(V_n\), at each other site of the current coset their minimum combined cost is given by \(\beta V_n\) on the incidence shared with the current coset.
By (7) the cost at the current coset is therefore \(V_{n+1}\).
The branch costs here are infima over finitely supported lists at the permitted depths.
The lower estimates hold on all such lists.
For the upper estimates truncate a near minimizer of (7) retaining its prescribed value, use the displayed site lists at the finitely many remaining nonzero entries, then approximate on their disjoint child branches, setting unused entries to zero.
Every finitely supported list lies at a finite depth.
Taking the limit and applying the full site cost at the root proves (3).

### Ordinary Grams and dyadic sums

On the kernel of \(A\) our \(X\) is the identity and on the orthogonal complement it is \(A^*A/c^2\).
Thus it is an injective contraction with \(-\mathrm t\log X=2L\).
The free copies can be taken on the \(m\) conjugate factors in C2765 (2), and torsion-freeness is preserved for torsion-free \(H\).
For fixed lists the infimum of \(\|v_i-A_i^*w_i\|^2\) over Hilbert columns \(w_i\) is \(\|\pi_{\ker A_i}v_i\|^2\), by the closure of the range.
Consequently (3) on every linear combination gives
\[
                     c^{-2}G\ge R^*U_bR/(1-b).
\]
This gives one direction of (4) and positivity of every denominator in (6).

For the other direction start with \(R=I\) over the reals.
Choose near minimizers one column at a time, first for (3), then for the residual.
Real parts suffice because all operators and constraints preserve reality and the prescribed values are real.
The positive semidefinite difference in the last display has trace tending to zero, hence tends to zero in norm.
The choices can have finite support and rational coefficients by truncating the auxiliary columns and approximating at the finitely many sites in the rational solution spaces, keeping the root values fixed.
These spaces admit rational bases and a rational particular solution by elimination.
Clearing denominators scales \(G\) and \(R\) compatibly in (4), proving the equality.
For a single list the same approximation with variable nonzero root value gives \(\tfrac12\log(1/\lambda_{\min}(U_b))\) in (6), since \(U_b\) is real by the iteration.
This lies between \(h(b)/k\) and \(h(b)\).

The Walsh matrices starting with \((1)\) and replacing \(W\) by \(\left(\begin{smallmatrix}W&W\\W&-W\end{smallmatrix}\right)\) have orthogonal rows of squared norm \(m\) at size \(m\), all entries of modulus one.
Projecting off \(r\) rows therefore has the stated rationality and diagonal.
Equation (2) gives \(L=\int_0^1 h(b)\,db\).
The function is nonnegative, nonincreasing and continuous on the interior.
Use zero at the endpoint one for the dyadic right sums, which increase to the integral by monotone convergence.
The upper estimates by rational values for \(D(b)\) in (4) at finitely many indices can approximate each positive infimum arbitrarily closely, proving the witness assertion.
Bounding the integral over each \([2^{-j},2^{1-j}]\) by its left value times its length gives the upper series bound.
The right values on \([2^{-j-1},2^{-j}]\) give the lower bound.
This proves (5) and the asserted comparison using (6).

## Current assessment

[Selected decision](#decision-reviewed-site-integral)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T15:37 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The matrix path (1), extended integral (2), site formula (3) and integral tests (4)–(6), including singular matrices. |
| argument | [Argument](#argument) | Positive fixed point, stationary tracial logarithm with both endpoint limits, tree minimization for a common projection diagonal, Gram approximation and dyadic integration. |
| dependency | [C2765](Yin_C_A2765_v1.md#decision-reviewed-height-count) | Realization of the free copies in one extra infinite cyclic free factor, preservation of torsion-freeness and the difference representation. |
| support | [C2763](Yin_C_A2763_v1.md#decision-reviewed-root-recursion) | Precedent for the scalar branch minimization under a prescribed root value. |
| support | [C1694](Yin_C_A1694_v1.md#decision-reviewed-schur-interval) | Convention for the scalar inverse variable in the comparison following (2). |
| support | [C1695](Yin_C_A1695_v1.md#decision-reviewed-logarithmic-pivots) | Scalar inverse-variable logarithm calculation for comparison. |

### Decision reviewed-site-integral

| Field | Value |
| --- | --- |
| date | 2026-12-31T15:41 |
| status | proved |
| reason | The matrix minimization and both endpoint limits hold in summed trace, even for infinite loss. I made the definition of h on the whole interval explicit and clarified that (6) replaces it only in the two inequalities. The exact dyadic limit still requires the determinant. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The matrix path (1), extended integral (2), site formula (3) and integral tests (4)–(6), including singular matrices. |
| argument | [Argument](#argument) | Positive fixed point, stationary tracial logarithm with both endpoint limits, tree minimization for a common projection diagonal, Gram approximation and dyadic integration. |
| dependency | [C2765](Yin_C_A2765_v1.md#decision-reviewed-height-count) | Realization of the free copies in one extra infinite cyclic free factor, preservation of torsion-freeness and the difference representation. |
| support | [C2763](Yin_C_A2763_v1.md#decision-reviewed-root-recursion) | Precedent for the scalar branch minimization under a prescribed root value. |
| support | [C1694](Yin_C_A1694_v1.md#decision-reviewed-schur-interval) | Convention for the scalar inverse variable in the comparison following (2). |
| support | [C1695](Yin_C_A1695_v1.md#decision-reviewed-logarithmic-pivots) | Scalar inverse-variable logarithm calculation for comparison. |
| review | [R2752](../audits/reviews/Yin_R_A2752_v1.md#finding) | Isolated independent verification of (1)–(5) and the two series bounds using (6), including a check of the distinction in size two. |
