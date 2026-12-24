---
author: Yin
---
# A random diagonal operator for the full logarithmic spectrum with exponentially small error tails

Orthogonalize the columns in the [entry order of C1649](Yin_C_A1649_v1.md#statement) and give the resulting basis vectors the entry times as eigenvalues.
The resulting selfadjoint operator differs from the negative logarithm of the positive output Gram operator by a centered error of variance \(\pi^2/3\).
Even when the logarithm is not integrable, the trace tail of the absolute error is bounded by an absolute constant times \(e^{-t}\) per unit of rank.
The exponent is sharp.

I obtained the estimates for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The argument uses a separate comparison between a spectral coupling and the difference of two operators.
The operators need not commute.

## Statement

### A difference bound in a finite algebra

Let \(X,Y\) be selfadjoint affiliated operators for a finite von Neumann algebra with faithful normal finite trace \(\tau\).
Use the spectral coupling \(\omega\) of total mass \(\tau(1)\) specified by
\[
           \int f(u)g(v)\,d\omega(u,v)=\tau(f(X)g(Y))
\]
for bounded Borel functions.
Suppose \(\int |u-v|^2\,d\omega<\infty\), without separate integrability assumptions on \(X,Y\).
In the affiliated algebra put \(D=X-Y\).
Then
\[
 \begin{split}
        \tau(|D|^2)&=\int |u-v|^2\,d\omega,\\
        \boxed{\quad\tau\big((|D|-R)_+^2\big)
           \le4\int (|u-v|-R)_+^2\,d\omega\quad} &\qquad (R\ge0),       \tag{1}\\
        \tau(|D|^p)&\le4\int |u-v|^p\,d\omega\qquad(p>2).
 \end{split}
\]

### Diagonalizing up to an integrable error

Use a uniformly bounded stationary operator \(T\) given in a background on any countable group, with finitely many input and output types and expected summed trace \(\mathrm t\).
Work on its output support \(Q\), of trace \(r>0\).
Use the entry times \(Z_i\) and orthonormal basis \(v_i\) of [C1649 (1)](Yin_C_A1649_v1.md#a-basis-indexed-by-time).
Take the selfadjoint operators
\[
         S=-\log(TT^*|_Q),\qquad
         Vv_i=Z_i v_i\quad (Z_i<\infty),
\]
using the spectral domains.
Write \(\mathcal E\) for conditional expectation onto the background operators and \(\lambda\) for the logistic law with distribution function \(1/(1+e^{-t})\).
For each bounded Borel \(f\),
\[
                \mathcal E[f(V)]=\int f(S+tQ)\,d\lambda(t).          \tag{2}
\]
For \(D=V-S\),
\[
 \begin{split}
        \mathcal E[D]&=0,\qquad
        \mathcal E[D^2]=\tfrac{\pi^2}{3}Q,\\
        \mathrm t\mathbf1_{(t,\infty)}(|D|)
             &\le4e^2 r e^{-t}\qquad(t\ge0).                       \tag{3}
 \end{split}
\]
The same tail bound holds for \(f(V)-f(S)\) for any real \(1\)-Lipschitz function \(f\).
In particular normalized exponential moments of the absolute error are bounded for every exponent below one.
The exponent in (3) cannot be increased uniformly, even for the identity operator.

For each \(b>0\) one may instead orthogonalize using \((TT^*)^{b/2}\) and divide its entry times by \(b\).
For this new diagonal operator the conclusions (2)–(3) hold with noise divided by \(b\), variance divided by \(b^2\) and \(e^{-t}\) replaced by \(e^{-bt}\).
This gives arbitrarily small errors in every finite trace \(L^p\) norm.
The basis in this rescaled construction can depend on \(b\).

## Argument

### Passing from a scalar difference to an operator

As in [the spectral coupling of C1476](Yin_C_A1476_v1.md#a-coupling-of-the-two-spectra), existence of the measure follows by compactifying each real line with the two infinities, using the masses \(\tau(P_i Q_j)\) for pairs of spectral projections in finite partitions, and taking a weak limit as the mesh tends to zero.
Both marginals give zero mass to the added endpoints.
This gives the formula for continuous functions on the compactification, then for bounded Borel functions by bounded monotone approximation and the monotone class theorem.

On finite sums of products of bounded Borel functions use the linear map
\[
           \mathcal J(f(u)g(v))=f(X)g(Y).
\]
It extends to an isometry of \(L^2(\omega)\) into \(L^2(\tau)\).
Indeed the mixed inner products agree by traciality, moving the factors of \(Y\) together and the factors of \(X\) together.
Rectangle indicators span a dense subspace by finite measure approximation.
In particular for \(c_l(t)=\max(-l,\min(t,l))\),
\[
            c_l(X)-c_l(Y)=\mathcal J(c_l(u)-c_l(v))
                   \ \longrightarrow\ \mathcal J(u-v)
                                      \quad\text{in }L^2.
\]
Use dominated convergence with the assumed square integrability of the difference.
The left side converges in measure to the affiliated difference, since both truncations discard only spectral sets of trace tending to zero, as in [C1504](Yin_C_A1504_v1.md#truncating-the-positive-logarithm).
Trace square convergence implies convergence in measure by Chebyshev.
This identifies \(D\) and gives the equality of second moments.

Fix \(R>0\).
Let \(q_R\) be the continuous odd function of period \(4R\) equal to \(t\) on \([-R,R]\) and to \(2R-t\) on \([R,3R]\).
It is \(1\)-Lipschitz and
\[
 q_R(t)=\frac{8R}{\pi^2}\sum_{j=0}^\infty
      \frac{(-1)^j}{(2j+1)^2}
                     \sin\frac{(2j+1)\pi t}{2R}.                   \tag{4}
\]
Integration on the two linear pieces in \([0,2R]\) gives these sine coefficients and vanishing even coefficients.
The series converges absolutely and represents the function by uniqueness of Fourier coefficients, which follows by density of trigonometric polynomials in the continuous periodic functions.
At \(t=R\) all terms are positive, so the sum of absolute coefficients is \(R\).
For every real \(a\), \(\mathcal J(\sin(a(u-v)))\) has norm at most one by the two exponentials, each sent to a product of unitaries.
Thus
\[
               B=\mathcal J(q_R(u-v)),\qquad \|B\|\le R
\]
by norm convergence of the series, agreeing with its trace square limit.
On the central interval the error vanishes, and outside it the Lipschitz bound gives \(|t-q_R(t)|\le2(|t|-R)_+\).

For any operator of norm at most \(R\) the trace square distance to \(D\) is at least the trace square norm of \(H=(|D|-R)_+\).
Indeed with \(U\) the polar factor of \(D\), pair \(D-B\) with \(UH\).
The real part of this pairing is at least \(\tau(H|D|)-R\tau(H)=\tau(H^2)\).
Use Cauchy–Schwarz and \(\|UH\|_2=\|H\|_2\).
Consequently
\[
           \tau(H^2)\le\|D-B\|_2^2
              =\int|u-v-q_R(u-v)|^2\,d\omega .
\]
This proves (1), including zero by the second moment equality.
For \(p>2\) integrate against \(R^{p-3}\,dR\) on the positive half line.
Each squared positive part for a scalar absolute value \(a\) integrates to \(a^p\int_0^1(1-s)^2s^{p-3}\,ds\), proving the last inequality.

### The logarithm and the diagonal random operator

The spectral projections of \(V\) are the corresponding sums of the basis projections, measurable and covariant.
For the indicator of \((-\infty,x]\), (2) is exactly [C1649 (1)](Yin_C_A1649_v1.md#a-basis-indexed-by-time), by spectral calculus.
The bounded Borel assertion follows by the monotone class theorem.
In particular the coupling of \(V,S\) in the enlarged trace is the image of \(d\rho(s)\,d\lambda(y)\) by \((s,y)\mapsto(s+y,s)\), where \(\rho\) is the trace measure of \(S\) on \(Q\).
In fact testing against functions of \(S\) through (2) proves this first on products of bounded functions.

The logistic variable \(y\) has mean zero by symmetry and
\[
  \int y^2\,d\lambda(y)=4\int_0^\infty \frac{t}{1+e^t}\,dt
                  =4\sum_{j\ge1}(-1)^{j-1}/j^2=\pi^2/3 .
\]
The termwise integrals are absolutely summable.
The odd reciprocal square sum is \(\pi^2/8\) by (4) at \(R\), determining the whole sum by factoring out the even terms.
Thus the square integrability hypothesis of (1) holds.

To see the operator moment identities in (3), take \(D_l=c_l(V)-c_l(S)\).
For \(j=1,2\), (2) and the bimodule property give
\[
      \mathcal E[D_l^j]=
             \int (c_l(S+yQ)-c_l(S))^j\,d\lambda(y).
\]
For \(j=2\) expand the two cross terms separately before using (2).
Here conditional expectation of bounded fields is given by conditioning matrix elements on the background.
It acts as a trace norm contraction by duality against bounded background fields, so extends to integrable fields.
By the trace square convergence shown above, \(D_l\to D\) in trace norm and \(D_l^2\to D^2\) in trace norm by Cauchy–Schwarz.
On the right use \(|c_l(s+y)-c_l(s)|\le |y|\) and dominated convergence.
This proves the two identities without taking a conditional expectation of \(V\) or \(S\) separately.

The scalar bound
\[
     \int (|y|-R)_+^2\,d\lambda(y)
         =\int_0^\infty 2u\,\frac{2}{1+e^{R+u}}\,du
         \le 4e^{-R}
\]
and (1) give \(\mathrm t((|D|-R)_+^2)\le16r e^{-R}\).
For \(t\ge2\) take \(R=t-2\) and use Chebyshev at distance two.
For \(t<2\) use the total mass.
For \(f(V),f(S)\) the spectral coupling is the pushforward applying \(f\) to both coordinates.
The corresponding scalar distance is bounded by \(|y|\), giving the same estimate.
Integrating the tail proves the exponential moment bound.
For \(T=I\) the operator \(S\) is zero, so the normalized tail is exactly \(2/(1+e^t)\).

Finally the new bounded input operator \((TT^*)^{b/2}\) has the same output support and logarithm of its output Gram matrix with sign reversed equal to \(b S\).
After dividing the eigenvalues by \(b\) this gives the stated changes of scale, with the Lipschitz bound obtained by applying the original result to \(t\mapsto b f(t/b)\).
The finite trace moment conclusion follows by integrating the rescaled tail.

## Current assessment

[Selected decision](#decision-reviewed-diagonal-logarithm)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T12:10 |
| status | open |
| reason | The noncommuting cutoff, the affiliated difference, conditional moments and exponential tail estimate await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Transfer of squared tail bounds for a spectral coupling and a random diagonal representation of the logarithm with centered error and optimal exponential rate. |
| argument | [Argument](#argument) | Trace square isometry, a triangular wave cutoff and the conditional laws and moments of the time operator. |
| dependency | [C1476](Yin_C_A1476_v1.md#decision-reviewed-positive-mass) | Spectral coupling by finite partitions. |
| dependency | [C1504](Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Convergence of affiliated truncations and sums in measure. |
| dependency | [C1649](Yin_C_A1649_v1.md#decision-reviewed-entry-times) | Normalized basis and expected time projections. |

### Decision reviewed-diagonal-logarithm

| Field | Value |
| --- | --- |
| date | 2026-12-24T12:13 |
| status | proved |
| reason | I accept the proof after independent inspection of the spectral coupling, the bounded Fourier approximant, the square-integrable affiliated difference and the sharp tail exponent. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Transfer of squared tail bounds for a spectral coupling and a random diagonal representation of the logarithm with centered error and optimal exponential rate. |
| argument | [Argument](#argument) | Trace square isometry, a triangular wave cutoff and the conditional laws and moments of the time operator. |
| dependency | [C1476](Yin_C_A1476_v1.md#decision-reviewed-positive-mass) | Spectral coupling by finite partitions. |
| dependency | [C1504](Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Convergence of affiliated truncations and sums in measure. |
| dependency | [C1649](Yin_C_A1649_v1.md#decision-reviewed-entry-times) | Normalized basis and expected time projections. |
| review | [R1610](../audits/reviews/Yin_R_A1610_v1.md#finding) | Independent inspection of the full statement and proof, including conditional moments, the Lipschitz comparison, sharpness and rescaling. |
