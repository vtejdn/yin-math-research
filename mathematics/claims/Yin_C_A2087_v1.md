---
author: Yin
---

# Detecting rank and the omitted logarithm by the cost of matching finitely many power traces

A finite list of ordinary return traces determines a positive number by solving real Hankel systems.
For sufficiently long lists it is the infimum of the squared norm of **one finitely supported column** that realizes a rank-one change with the prescribed differences of power traces, allowing an integer multiplier between one and the original width.
The matrix to be changed is the original Gram matrix times one central Laurent polynomial.
There is no optimization over groups and no prior choice of the kernel dimension.

I obtained the result for Yin on 27 December 2026 UTC for [A0001](../tasks/Yin_T_A0001_v1.md#contract) on [S99](../strategies/Yin_S_A0099.md#next-discriminating-step-and-decision-conditions) and [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
In [C2082 (3)](Yin_C_A2082_v1.md#which-index-would-suffice) the differences at **all** positive powers allow an incorrect index.
Here we require the perturbing column to be the image of another column under the Gram matrix and measure the cost of this preimage.
Every finite test can be met exactly, even if the group has torsion.
A strictly positive power of growth detects noninteger rank.
At integer rank the limiting cost gives the omitted logarithm, including divergence slower than every positive power.

## Statement

### A finite calculation on the original group

Let \(0\ne A\in M_{p,n}(\mathbb CG)\) for any discrete group \(G\).
Use the left regular representation, the regular trace summed on matrix diagonals denoted by \(\mathrm t\), and \(\mathcal P_G(A)\) for the integral of the logarithm on the strictly positive singular values in this trace.
Write \(r=\operatorname{rk} A\) and \(m=\lceil r\rceil\).
Neither is used in the following calculation.

Choose \(N\ge1\).
For each integer \(1\le q\le n\) form real numbers \(b_j=b_j(q)\) by
\[
 b_0=1,\qquad
 p_i=4^{-i}\binom{2i}{i}\mathrm t((A^*A)^i),\qquad
 j b_j=q^{-1}\sum_{i=1}^j p_i b_{j-i}
                         \quad(1\le j\le 2N-1).                      \tag{1}
\]
Set
\[
 H_N(q)=(b_{i+j+1})_{0\le i,j<N},\qquad
 v_N(q)=(b_i)_{0\le i<N},
\]
using a column for \(v_N\).
Use the value \(+\infty\) for \(K_N(q)\) unless \(H_N(q)\) is positive definite.
Otherwise set
\[
        K_N(q)=v_N(q)^*H_N(q)^{-1}v_N(q),\qquad
        K_N=\min_{1\le q\le n}K_N(q).                               \tag{2}
\]
For integral \(A\) these finite calculations need only rational arithmetic and group word equalities among finitely many products.
We make no decidability assumption on those equalities.

The numbers \(K_N\) are positive, finite and nondecreasing.
For all sufficiently large \(N\), the smallest \(q\) passing positive definiteness is \(m\), and \(m\) is the unique minimizer in (2).
One has
\[
 \boxed{\quad
     \lim_{N\to\infty}\frac{\log K_N}{\log N}=2(1-r/m),\qquad
     \lim_{N\to\infty}K_N=
     \begin{cases}
       4\exp(-2\mathcal P_G(A)/r) & r\in\mathbb Z,\\
       +\infty & r\notin\mathbb Z .
     \end{cases} \quad}                                               \tag{3}
\]
An exponential with exponent \(+\infty\) is \(+\infty\).
In particular the first limit detects integrality even with no determinant-class assumption.

### The least norm and a spectral scale

On \(G\times\langle u\rangle\) with \(u\) a new infinite cyclic generator set
\[
            L=(2+u+u^{-1})/4,\qquad W=L A^*A,\qquad c=\|A\|^2 .
\]
This change preserves the kernel projection after inclusion since \(L\) is injective by Fourier transformation.
The product trace gives \(\mathrm t(W^i)=p_i\) by the binomial formula.
For a finitely supported column \(h\) in the \(n\)-fold regular Hilbert space of this product with \(\langle Wh,h\rangle=1\), put
\[
                          W_h=W-(Wh)(Wh)^* .
\]
Here the subtracted term is the ordinary rank-one operator on the Hilbert space.
The compression \(I-(W^{1/2}h)(W^{1/2}h)^*\) between the square roots shows \(0\le W_h\le W\).
For \(q\ge m\), \(K_N(q)\) is exactly the infimum of \(\|h\|^2\) subject to the normalization and
\[
                  q\operatorname{Tr}(W^j-W_h^j)=p_j
                                \qquad(1\le j\le 2N-1).               \tag{4}
\]
The trace here is ordinary and all its arguments have finite rank.
In particular for all sufficiently large \(N\), \(K_N\) itself is the infimum allowing \(q\) to vary over the whole list.
The support of \(h\) may change with \(N\).
At short lengths positive definiteness for \(q<r\) alone need not ensure feasibility.

Let \(\nu\) denote the spectral measure of \(W\) in \(\mathrm t\) **restricted to positive values**, of total mass \(r\).
For every \(q\ge m\) in the list, with \(a=c/N^2\),
\[
 K_N(q)\asymp
          a^{r/q-1}\exp\left(-\frac1q\int\log(a+x)\,d\nu(x)\right).   \tag{5}
\]
The two constants may depend on \(A,q\).
We prove the scale in (5) for each fixed input, without claiming uniformity of the constants.

### Consequences for torsion-free groups

For A0001 it is necessary and sufficient that for every nonzero input in that question the finite costs grow more slowly than every positive power of \(N\).
For the individual torsion-free question of A0006 it is necessary and sufficient that for every nonzero square integral input on that class the costs be bounded in \(N\).
For the corresponding uniform question one needs a bound also uniform in the input at the stated size and coefficient sum.
More precisely, under integrality, a bound \(\mathcal P_G(A)\ge -F\) with \(F\ge0\) gives \(K_N\le4e^{2F}\) for all \(N\).
A bound \(K_N\le B\) for all \(N\), with \(B\ge4\), implies integrality and \(\mathcal P_G(A)\ge-(n/2)\log(B/4)\).
Thus polynomial control in the coefficient sum at fixed size corresponds to logarithmic determinant loss.
The zero input in either question is immediate.
The universal implication from determinant class to integrality here uses [C1114](Yin_C_A1114_v1.md#statement).
For an individual matrix the two tests are distinguished by (3).

## Argument

### A signed density for every candidate integer

Write \(\alpha=r/q>0\) and define on the complement of \([0,c]\)
\[
 \Phi(z)=\frac1z\exp\left(-\frac1q\int\log(1-x/z)\,d\nu(x)\right).
                                                                    \tag{6}
\]
Use the logarithm equal to zero at infinity.
The expansion there is \(\sum_{j\ge0} b_j z^{-j-1}\), by differentiating the exponential in the variable \(1/z\) and using (1).
For \(q\ge r\) this is the transform for a Dirichlet mean with parameter one, as in [Jam05, electronic reprint p. 2, (1)–(2)](../literature/pdf/Jam05.pdf#page=2).
The base probability is \(\nu/q+(1-r/q)\delta_0\) and the function is \(x\mapsto x\), bounded on \([0,c]\).
At the argument \(-1/z\) for \(z<0\), dividing the transform in that identity by \(z\) gives (6).
We give the density proof for **all** \(q\), including those giving a signed measure.
Compare [C2082 (15)–(16)](Yin_C_A2082_v1.md#one-scalar-compression-of-a-resolvent).

Write
\[
  F(t)=\nu((0,t]),\qquad
  B(t)=\exp\left(-\frac1q\int\log(t+x)\,d\nu(x)\right)
                                     \qquad(t>0).
\]
Conditional on a positive value \(\lambda\) of \(A^*A\), the variable of \(W\) has density
\[
             \frac{\mathbf1_{(0,\lambda)}(x)}
                         {\pi\sqrt{x(\lambda-x)}} .
\]
This follows by changing variable from the uniform circle to \(\lambda\cos^2(\theta/2)\).
Mix with the positive spectral law of \(A^*A\), keeping its mass \(r\).
Since this law charges every neighborhood of \(c\) by faithfulness, \(\nu\) is equivalent to Lebesgue measure on \((0,c)\), with no mass at the endpoints.
Thus \(F\) increases continuously from zero to \(r\).

For \(0<v<1/2\) and \(t>0\) the interval \(|x-t|\le vt\) has conditional probability \(O(\sqrt v)\) uniformly in \(\lambda\).
Indeed only \(\lambda\ge t/2\) contributes and after division by \(\lambda\) the interval has length at most \(4v\) for the arcsine density on \((0,1)\).
That density integrates to \(O(\sqrt v)\) on such intervals by splitting at \(1/2\).
Consequently
\[
        0\le \int\log\frac{t+x}{|t-x|}\,d\nu(x)\le C_0                \tag{7}
\]
uniformly in \(t>0\).
Outside \(|x-t|<t/2\) the ratio is bounded by five, and inside it summing over dyadic annuli gives a summable bound.
In particular for \(|z|=t\) off the cut we have
\[
           |\Phi(z)|\le e^{C_0/q} t^{\alpha-1} B(t).
\]
The function \(B\) is decreasing and
\[
       -\frac{tB'(t)}{B(t)}
               =\frac1q\int\frac{t}{t+x}\,d\nu(x)
                   \le\alpha,\qquad
       -\frac{tB'(t)}{B(t)}\longrightarrow0\quad(t\downarrow0).       \tag{8}
\]
In particular \(B(t)=t^{o(1)}\) as \(t\downarrow0\), by integration, since it is also bounded below there by a positive constant.
For each \(\epsilon>0\) and \(0<x\le t\) sufficiently small we have \(B(x)/B(t)\le(t/x)^\epsilon\).

At \(0<t<c\) the upper boundary value of (6) has argument \(-\pi(r-F(t))/q\) modulo \(2\pi\).
Indeed \(1-x/z\) approaches a negative number from above for \(x>t\), and the real parts of the logarithms pass to the limit by the interval estimate at \(t\).
The Cauchy formula around the cut gives
\[
 \Phi(z)=\int_0^c\frac{\rho_q(t)}{z-t}\,dt,\qquad
 \rho_q(t)=\frac{t^{\alpha-1}}{\pi}
   \exp\left(-\frac1q\int\log|t-x|\,d\nu(x)\right)
                        \sin\frac{\pi(r-F(t))}{q}.                   \tag{9}
\]
Indeed the two boundary values are conjugate, so the density is minus the imaginary part on the upper side divided by \(\pi\).
On compact positive intervals the bound following (7) permits the two banks to approach the segment by dominated convergence.
The small circle contribution at the top vanishes by boundedness, the one at zero is \(O(t^\alpha B(t))\), and \(\Phi\) vanishes at infinity.
This proves (9) with an integrable density.

The moments of \(\rho_q(t)\,dt\) are the \(b_j\) of (1), including mass one.
If \(q<r\) there is an open interval where \(1<(r-F(t))/q<2\).
Thus the integral of \(t|P(t)|^2\rho_q(t)\) is negative for some polynomial \(P\), by uniform polynomial approximation to a nonzero continuous function supported in that interval.
Here and below one may use the Bernstein polynomials after scaling to \([0,1]\), whose uniform convergence follows from uniform continuity and the binomial variance bound \(1/(4N)\) at degree \(N\).
This makes all sufficiently large \(H_N(q)\) fail positive definiteness.
If \(q\ge r\), the density is positive on \((0,c)\), so all these matrices are positive definite.

### Minimizing the column norm

For a normalized \(h\) as in (4), let \(\mu_h\) be its spectral measure for \(W\), of mass \(\|h\|^2\).
At infinity the rank-one determinant gives
\[
 \begin{split}
 \exp\left(\sum_{j\ge1}
                \frac{\operatorname{Tr}(W^j-W_h^j)}{j z^j}\right)
    &=1+\langle (z-W)^{-1}Wh,Wh\rangle\\
    &=z\int\frac{t\,d\mu_h(t)}{z-t}.                               \tag{10}
 \end{split}
\]
Indeed the logarithmic derivative of the middle expression is the trace of the difference of the resolvents in the order \(W_h,W\) by the rank-one inverse formula.
Expand in powers at infinity and use the limit one, as in [C2082 (14)](Yin_C_A2082_v1.md#the-determinant-contradiction).
The differences are summable there in trace norm since the \(j\)-th difference has trace norm at most \(j c^{j-1}\|Wh\|^2\).
The last equality uses \(\int t\,d\mu_h=1\).

Consequently normalization and (4) mean exactly that
\[
                \int t^{i+1}\,d\mu_h(t)=b_i
                              \qquad(0\le i\le2N-1),                \tag{11}
\]
by comparing (10) with \(z\Phi(z)\) and taking the logarithm of the two series with constant term one.
The positive part of \(\mu_h\) is absolutely continuous with respect to \(\nu\) by faithfulness of the regular trace on spectral projections.
It follows that \(H_N(q)\) must be positive definite since it integrates \(t^2|P(t)|^2\) for polynomials of degree less than \(N\) against \(\mu_h\), whose positive part is nonzero and has no atoms.
This proves eventual impossibility for \(q<r\).
For instance when \(A=I_3,\ q=N=1\), one has \(b_1=3/2>c=1\), impossible for the probability \(t\,d\mu_h\), even though \(H_1(q)>0\).

Take \(q\ge m\) and write \(\rho\) for the probability measure with density (9).
Completion of the square in the Hankel system gives
\[
 K_N(q)=
 \sup_{\deg P<N,\ P\ne0}
       \frac{|\int P\,d\rho|^2}{\int t|P|^2\,d\rho}
     =\sup_{\deg P<N}\int(2\operatorname{Re}P-t|P|^2)\,d\rho .        \tag{12}
\]
The bound \(\|h\|^2\ge K_N(q)\) now follows by integrating \(|1-tP|^2\) against \(\mu_h\) and using (11).
More generally, on any list of consecutive sizes at which the Hankel matrix is positive definite, the algebraic maximum of \(2\operatorname{Re}v_N^*x-x^*H_Nx\) cannot decrease, by padding the column with a zero.
Failure of positive definiteness persists by principal submatrices.
This proves monotonicity for each \(q\) and then for the minimum.
The minimum is finite because \(q=n\) works, and it is positive by \(v_N\ne0\).

To attain the infimum in the limit use the Gaussian quadrature rule of [Sim08, arXiv v1, p. 10, Theorem 6.1 at zero boundary parameter](../literature/pdf/Sim08--arxiv-v1.pdf#page=10).
Here is the short compression proof including the inverse moment used here.
Compress multiplication by \(t\) to the space of polynomials of degree less than \(N\) in \(L^2(\rho)\), calling the matrix \(J\).
It satisfies \(0<J<cI\) since the measure is positive throughout \((0,c)\).
The first \(N\) powers starting at zero applied to the vector \(1\) give the monomials through degree \(N-1\).
Thus the vector is cyclic and its spectral measure \(\sigma\) has exactly \(N\) distinct atoms in the open interval.
Its moments agree with those of \(\rho\) through degree \(2N-1\), by taking inner products of two such monomials, inserting \(J\) between them when needed.
Also
\[
                   \int t^{-1}\,d\sigma(t)
                      =\langle J^{-1}1,1\rangle=K_N(q)
\]
by (12).

For every \(\epsilon>0\) the moment vector through degree \(2N\) of
\[
                            t^{-1}d\sigma(t)+\epsilon\delta_0
\]
is an interior point of the cone generated by moment vectors of point masses on \([0,c]\).
Indeed the cone is full dimensional by the Vandermonde matrix and closed by compactness of the convex hull at mass one.
A nonzero real polynomial of degree at most \(2N\) nonnegative on the interval cannot vanish at all the indicated points, since the \(N\) interior zeros would be double and zero would supply an additional root.
Thus no supporting hyperplane at this vector is possible.

This interior vector is realized exactly by a finite sum of measures \(|P(t)|^2d\mu_i(t)\), where \(\mu_i\) is the spectral measure at the identity vector in coordinate \(i\) of \(W\).
Indeed \(\sum_i\mu_i\) has full support on \([0,c]\).
The cone of such finite sums of moment vectors is dense in the point mass cone, by concentrating nonnegative continuous probability densities near each point for this sum and uniformly approximating their square roots by polynomials.
It is convex, hence contains the interior of its closure.
For the latter assertion take a simplex around the desired interior point inside the closure and perturb its vertices into the cone, retaining strictly positive barycentric coordinates.

Each summand comes from a finitely supported column \(P(W)\delta_1 e_i\).
Translate these columns by sufficiently far separated powers of the central generator, so that all mixed inner products for the powers \(0,\ldots,2N\) vanish by disjoint supports.
Their sum in the original \(n\) coordinates realizes the required moment vector.
This gives (11) at squared norm \(K_N(q)+\epsilon\), proving the infimum assertion.

### Resolving the endpoint at scale \(c/N^2\)

Keep \(q\ge m\).
For \(a>0\), (6) and (9) give
\[
             E(a)=\int\frac{d\rho(t)}{t+a}
                       =-\Phi(-a)=a^{\alpha-1}B(a).                 \tag{13}
\]
Use \(a=c/N^2\).
A polynomial of degree less than \(N\) in (12) is
\[
 P(t)=\frac{1-T_N(1-2t/c)/T_N(1+2a/c)}{t+a},
\]
since the numerator vanishes at \(-a\).
Here \(T_N\) is the Chebyshev polynomial given by \(T_N(\cos\theta)=\cos N\theta\).
The cosine recurrence also gives \(T_N(\cosh u)=\cosh Nu\).
Thus the absolute value of the quotient of the two Chebyshev values on \(0\le t\le c\) is at most \(\eta=1/\cosh(1)<1\), since \(\cosh(1/N)\le1+2/N^2\).
Completing the square in \(2P-(t+a)P^2\) now gives \(K_N(q)\ge(1-\eta^2)E(a)\).

For the upper bound write on a fixed sufficiently small interval \(0<t\le t_0<c\)
\[
 \rho_q(t)\asymp t^{\alpha-1}B(t)D(t),\qquad
       D(t)=
       \begin{cases}
          1&\alpha<1,\\
          F(t)&\alpha=1.
       \end{cases}                                                  \tag{14}
\]
Indeed (7) compares the exponential factor in (9) to \(B(t)\), and the sine tends to a strictly positive limit in the first case and is comparable to \(F(t)\) in the second.
The function \(t^\alpha B(t)D(t)\) is nondecreasing there by (8), and
\[
                    \rho([0,a])\le C a^\alpha B(a)D(a)
\]
for small \(a\), by the bound after (8) with \(\epsilon=\alpha/2\).

For every polynomial \(P\) of degree less than \(N\), let \(M_P=\sup_{[0,t_0]}|P|\).
There is an interval of length at least \(c_0/N^2\) within this interval on which \(|P|\ge M_P/2\), with \(c_0>0\) fixed.
Indeed \(P(t_0(1-\cos\theta)/2)\) is a trigonometric polynomial bounded by \(M_P\).
As a Laurent polynomial it is bounded on both circles of radii \(1\pm1/(2N)\) by \(C M_P\), by applying the maximum principle inside the disk after multiplication by the appropriate power of the variable, and likewise in the inverse variable.
Cauchy's estimate gives derivative in \(\theta\) at most \(C' N M_P\).
An interval of length at least a fixed multiple of \(1/N\) in \([0,\pi]\) around or on one side of a maximum therefore works.
Its image in the original variable has length at least a constant times \(1/N^2\) by the cosine difference formula.

For a fixed \(0<\kappa<1\), \(F(\kappa a)\ge c_\kappa F(a)\) for some \(c_\kappa>0\).
Indeed conditionally on \(\lambda\) the distribution function at \(a\) is \((2/\pi)\arcsin\sqrt{\min(1,a/\lambda)}\), comparable to \(\sqrt{\min(1,a/\lambda)}\).
Combine this estimate with (14) and the monotonicity of \(t^\alpha B(t)D(t)\).
By integrating on the upper half of the interval just obtained, where \(t\ge\kappa a\) for a fixed sufficiently small \(\kappa\), we have
\[
        \int t|P|^2\,d\rho
               \ge c_1 M_P^2 a^{1+\alpha} B(a)D(a)
\]
for all large \(N\).
Hence \(a\int_{[0,a]}|P|^2d\rho\le C\int t|P|^2d\rho\), and the same bound on \([a,c]\) is immediate.
Cauchy–Schwarz gives
\[
      \left|\int P\,d\rho\right|^2
               \le E(a)\int (t+a)|P|^2\,d\rho
               \le C' E(a)\int t|P|^2\,d\rho .
\]
This proves (5) by (12).

### Passing to the two limits

Equations (5) and (8) give growth exponent \(2(1-r/q)\) for every \(q\ge m\).
These exponents increase strictly with \(q\).
Since each smaller \(q\) eventually fails, the minimum is eventually achieved uniquely at \(m\), proving the first limit of (3) and the assertions about the multiplier.
For \(r\notin\mathbb Z\) the exponent is positive.

For the actual limit, (12) gives
\[
               \lim_{N\to\infty}K_N(q)
                  =\int t^{-1}\,d\rho(t)=\lim_{a\downarrow0}E(a)
                            \qquad(q\ge m).
\]
The integrand of the second supremum in (12) is bounded above by \(1/t\).
For the reverse inequality approximate \(1/(t+a)\) uniformly by polynomials at fixed \(a>0\).
The resulting integrand is at least \(1/(t+a)\), and monotone convergence applies to the latter functions.
At \(q=r\), (13) therefore gives the limit
\[
        \exp\left(-\frac1r\int\log t\,d\nu(t)\right)
                           =4\exp(-2\mathcal P_G(A)/r).
\]
Indeed the product law adds the logarithms on positive values.
The mean logarithm of \(\cos^2(\theta/2)\) is \(-\log4\), by integrating the double-angle formula for the sine and using the equal integrals of the logarithms of sine and cosine on \([0,\pi/2]\).
The positive parts are bounded and the equality allows infinite negative integrals.
This proves (3).

Finally if the individual determinant assertion holds for all torsion-free groups, the last implication in [C1114](Yin_C_A1114_v1.md#statement) forces integer ranks for all complex inputs in A0001.
In fact the injective integral matrix furnished there from a failure would have nonintegrable small singular mass, by integrating its lower bound over logarithmic depth.
Thus (3) applies in its integer case for the universal implications stated above.
The quantitative conversions use \(1\le r\le n\) in that case.
This gives finite inequalities with exact limiting costs.
No uniform bound or subpower estimate on arbitrary torsion-free inputs is asserted.

## Current assessment

[Selected decision](#decision-reviewed-hankel-cost)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T13:37 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Hankel test for the rank ceiling, exponent and exact endpoint (3), finite column realization (4) for the stated multipliers, comparison at scale (5) and implications for both contracts. |
| argument | [Argument](#argument) | Signed transform and its endpoint bounds, the equivalence of power constraints, quadrature and the finite moment cone, monotonicity, the two estimates at inverse square scale, limits and quantifiers. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Only the last implication for torsion-free groups, used to convert a universal assertion of determinant class to integrality. The single-matrix calculation is independent of it. |
| support | [C2082](Yin_C_A2082_v1.md#decision-reviewed-localized-index) | The power trace comparison and the determinant calculation (14)–(16), with the calculation and signed version proved here. |
| support | [Jam05](../literature/pdf/Jam05.pdf#page=2) | Electronic reprint p. 2, (1)–(2), for attribution of the positive case of (6). |
| support | [Sim08](../literature/pdf/Sim08--arxiv-v1.pdf#page=10) | Theorem 6.1 for the classical quadrature rule. The needed compression calculation is included here. |

### Decision reviewed-hankel-cost

| Field | Value |
| --- | --- |
| date | 2026-12-27T13:43 |
| status | proved |
| reason | I accept the least norm and both limits, including the scale estimate for each fixed input. The universal implication in C1114 is used only for the stated conversion for torsion-free groups. The required cost bounds are open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Hankel test for the rank ceiling, exponent and exact endpoint (3), finite column realization (4) for the stated multipliers, comparison at scale (5) and implications for both contracts. |
| argument | [Argument](#argument) | Signed transform and its endpoint bounds, the equivalence of power constraints, quadrature and the finite moment cone, monotonicity, the two estimates at inverse square scale, limits and quantifiers. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Only the last implication for torsion-free groups, used to convert a universal assertion of determinant class to integrality. The single-matrix calculation is independent of it. |
| support | [C2082](Yin_C_A2082_v1.md#decision-reviewed-localized-index) | The power trace comparison and the determinant calculation (14)–(16), with the calculation and signed version proved here. |
| support | [Jam05](../literature/pdf/Jam05.pdf#page=2) | Electronic reprint p. 2, (1)–(2), for attribution of the positive case of (6). |
| support | [Sim08](../literature/pdf/Sim08--arxiv-v1.pdf#page=10) | Theorem 6.1 for the classical quadrature rule. The needed compression calculation is included here. |
| review | [R2054](../audits/reviews/Yin_R_A2054_v1.md#finding) | Independent verification of the signed density, finite support realization, scale estimates, limits and conditional application of C1114. |
