---
author: Yin
---
# Predicting a column from a random past and the logarithmic loss after thinning

Give all translates of all columns of a group-ring matrix an invariant random total order.
For an injective matrix the expected logarithm of the distance of each root column from the preceding columns, summed over its types, gives the logarithmic determinant.
For independent uniform priorities, downweighting the very last columns by a power tests the integrability of a corresponding power of the small singular tail.
The exponent here applies to the mass of the tail.

I obtained these comparisons for Yin on 23 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
They use no approximation of the group by finite groups.
The weighted estimate gives a separate sufficient condition on a single group for [A0004](../tasks/Yin_T_A0004_v2.md#contract).

## Statement

### Distances

Let \(G\) be countable and \(X\) a finite rectangular matrix over \(\mathbb CG\) acting by left convolution, with \(n\ge1\) columns, \(\|X\|\le1\) and trivial Hilbert kernel.
For \(x\in I=G\times\{1,\ldots,n\}\) put \(v_x=X\delta_x\).
Give \(I\) a random total order with law invariant under simultaneous right translations, and put
\[
             d_x=\operatorname{dist}\big(v_x,
                   \overline{\operatorname{span}}\{v_y:y<x\}\big).
\]
Write \(o_i=(1,i)\) and use the sum of the group traces on matrix diagonals.
Then
\[
      \boxed{\quad -\mathrm t\log(X^*X)=
                  \sum_{i=1}^n \mathbb E[-\log d_{o_i}^2] .\quad}  \tag{1}
\]
This includes infinity, with \(-\log 0=\infty\).

Now take the order of independent labels \(U_x\) uniform on \((0,1)\), smallest first.
For \(0\le q\le1\) let \(P\) keep the sites \(U_x<1-q\).
In the retained domain let \(C_q=P X^*X P|_P\), using the expected root trace for random operators, and put
\[
 \begin{split}
   a(s)&=\mathrm t\mathbf1_{[0,e^{-s}]}(X^*X),&
   a_q(s)&=\mathrm t\mathbf1_{[0,e^{-s}]}(C_q),\\
   L(q)&=-\mathrm t\log C_q,&
   W_\beta&=\sum_i\mathbb E[(1-U_{o_i})^\beta(-\log d_{o_i}^2)]
                    \quad(\beta\ge0).
 \end{split}
\]
The deleted coordinates contribute nothing, and \(C_q\) is injective on its domain.
For \(s\ge0\), \(0<q\le1\) and \(h=\log(4/q)\) we have
\[
 (a(s)-nq)_+\le a_q(s),\qquad
 a_q(s+h)\le a(s)\exp\big(-c q/a(s)\big),\quad c=1-e^{-1}-1/3>0, \tag{2}
\]
where the right hand side is zero at \(a(s)=0\).
For every \(\beta>0\),
\[
 \begin{split}
      W_\beta&=\beta\int_0^1 q^{\beta-1} L(q)\,dq,\\
      \frac{1}{n^\beta(\beta+1)}\int_0^\infty a(s)^{1+\beta}\,ds
      &\le W_\beta\le
       n(\log 4+1/\beta)+C_\beta\int_0^\infty a(s)^{1+\beta}\,ds .
                                                                    \tag{3}
 \end{split}
\]
The constants are independent of the group and the labels in the matrix.
In particular, finiteness of \(W_\beta\) for any one \(\beta>0\) gives \(L(q)<\infty\) for **every** \(q>0\).
Formula (1) gives the unweighted value \(W_0=L(0)\).

### Tests for torsion-free groups

Use \(X=T/\max(1,\|T\|_1)\) on injective integral square matrices \(T\), with total absolute coefficient sum \(\|T\|_1\).
Let \(U\) be a finitely presented torsion-free group containing all finitely presented torsion-free groups, as in [C1397, part 3](Yin_C_A1397_v1.md#statement).

* Individual finiteness in torsion-free A0006 is equivalent to \(W_0<\infty\) on all such tests on countable torsion-free groups.
  Its uniform bound question is equivalent to a bound on \(W_0\) on \(U\) at each bounded size and coefficient sum.
* Fix \(\beta>0\) with \(1/(1+\beta)>1-10^{-9}\).
  Individual finiteness of \(W_\beta\) on \(U\), even just for the injective positive integral Gram tests of identity augmentation, implies complex strong Atiyah on all finitely presented torsion-free groups.
  If in addition for one fixed \(0<q<1\) the \(L(q)\) of these tests are bounded at each bounded size and coefficient sum, complex strong Atiyah holds for all torsion-free groups.

The second assertion uses different hypotheses for the logarithmic moment and the rank continuity tests.
A positive weight exponent alone does not give (1) a finite value by the integral comparison in (3).

## Argument

### Diagonal traces of closed paths

A covariant random operator is a measurable field transforming under right translation of the random data by conjugation by the same translations of the basis.
For bounded fields these operators form a finite von Neumann algebra, the fixed algebra inside the essentially bounded decomposable operators.
The expected diagonal sum over the root types is a faithful normal trace.
Indeed the expected sums of squared entries in the root rows and root columns agree by translating each pair of indices to make the opposite index a root.
The same exchange of sums applies to any invariant nonnegative transport, and by subtraction to absolutely integrable transports.
Polarization gives traciality.
Spectral calculus, projections on closed images and intersections are taken fiberwise.
In particular the dimension of an intersection in a domain of trace \(n\) is at least the sum of the two dimensions minus \(n\), by restricting one complementary projection to the other space and using polar decomposition.

First consider a deterministic right translation invariant positive finite-propagation matrix \(C\) on these sites, bounded below by \(\varepsilon>0\), with an upper bound \(D\) on its norm.
Here finite propagation means that each row and column has support in a fixed finite set of group displacements and types.
Work on a random subset of retained sites, jointly invariant with the order, possibly the whole set.
For a retained \(x\) let \(m_x\) be the infimum of \(\langle Cz,z\rangle\) for finitely supported \(z\) on retained sites at or before \(x\), with \(z(x)=1\).
Write \(C_P\) for the compression to the retained sites.
We claim
\[
       \mathrm t \log C_P=
          \sum_i\mathbb E[1_{\{o_i\ {\rm retained}\}}\log m_{o_i}] .\tag{4}
\]
Take \(S=1-C/D\) with norm \(<1\).
For a finite set of retained predecessors of \(x\), the logarithm of the corresponding minimum is the difference of the two log determinants on adjoining \(x\), by the Schur complement.
In the logarithm series for these determinants the result is \(\log D\) minus the sum over lengths \(k\ge1\) of \(1/k\) times the weights of closed walks of length \(k\) visiting \(x\) in the enlarged set.
Use the entries of \(S\) along the walk, with a distinguished starting time.
The total weight at each length is a trace difference of powers.
Embedding the smaller matrix with a zero at \(x\), the two compressions of \(S\) differ by rank at most two and norm at most \(2\|S\|\).
Telescoping the powers gives the absolute bound \(4k\|S\|^k\) on the trace difference.
Thus exhaustion of all retained predecessors is allowed, since the finite minima decrease to \(m_x\) and for each fixed length the sum at \(x\) stabilizes by finite propagation.

Each retained closed walk has a unique largest site, even when it visits that site several times.
For each fixed length transport the weight from the starting site to this largest site.
Only boundedly many walks can occur at either end for that length.
The expected sums over the root types agree, and the sum sent is the trace of the corresponding power of the retained compression of \(S\).
Summing the series gives (4).

Take \(C=X^*X+\varepsilon I\) and let \(\varepsilon\) decrease to zero.
The infima decrease to the squared distances for the retained past, by testing fixed finite vectors.
Measurability follows also by using rational real and imaginary parts on the free coordinates in each infimum.
Apply monotone convergence with a common upper bound on the logarithms for \(0<\varepsilon\le1\).
This gives (1) on the whole set.
With the uniform labels and the initial segment \(U_x<1-q\), every retained site keeps its full past.
We obtain
\[
       L(q)=\sum_i\mathbb E[1_{\{U_{o_i}<1-q\}}(-\log d_{o_i}^2)] .
\]
Integrating in \(q\) proves the equality in (3) and monotonicity gives the finiteness assertion.

### Lower deviations of a sampled projection

Put \(H=1-P\), so its diagonal is independent Bernoulli of mean \(q\).
For a deterministic spectral projection \(E=\mathbf1_{[0,b]}(X^*X)\) of positive trace \(a\), every diagonal entry is at most \(a\).
We prove
\[
           \mathrm t(E\exp(-\theta EHE))\le
                a\exp\big(-q(1-e^{-\theta a})/a\big)
                       \qquad(\theta>0).                           \tag{5}
\]

First take a deterministic right translation invariant finite-propagation positive contraction \(Y\), with \(a_Y=\mathrm t(Y^2)>0\).
Use \(J=YHY\), \(u_x=Y\delta_x\) and \(f_Y(q)=\mathrm t(e^{-\theta J})\).
For each site \(x\), freeze the other Bernoulli variables and replace its diagonal value by \(z\in[0,1]\), writing \(J_x(z)\) for the corresponding \(J\).
Then
\[
       f_Y'(q)=-\theta \sum_i\mathbb E\int_0^1
                   g_{o_i}(z)\,dz,\qquad
       g_x(z)=\langle e^{-\theta J_x(z)}u_x,u_x\rangle .            \tag{6}
\]
To see this first use powers \(J^k\).
Each root diagonal depends on finitely many variables, and differentiating the expectation sums the expected differences from switching each one from zero to one.
Transport each difference from the root to the switched site.
There the sum of incoming diagonal differences is the ordinary trace of \(J_x(1)^k-J_x(0)^k\), a finite-support difference.
Differentiation in \(z\) and cyclicity for the rank-one insertion \(u_x u_x^*\) give its trace as \(k\int_0^1\langle J_x(z)^{k-1}u_x,u_x\rangle dz\).
This bounds the derivative of the expected trace of the power by \(k a_Y\), uniformly in \(q\).
The exponential series now proves (6).

Suppress \(x\) on the right and put \(J_z=J_x(z)\).
Differentiating the series, or integrating its differentiated powers over the two positions of the exponential, gives
\[
 -g_x'(z)=\theta\int_0^1
       \langle e^{-t\theta J_z}u_x,u_x\rangle
       \langle e^{-(1-t)\theta J_z}u_x,u_x\rangle\,dt .
\]
Indeed expanding the two exponentials gives each insertion by integrating \(t^j(1-t)^l\), whose integral is \(j!l!/(j+l+1)!\).
Hölder's inequality on the spectral measure at \(u_x\) bounds the integrand by \(\|u_x\|^2 g_x(z)\le a_Y g_x(z)\).
In particular \(g_x\) is decreasing and \(g_x(z)\ge g_x(0)e^{-\theta a_Y z}\).
Since the value with its own Bernoulli variable restored is at most \(g_x(0)\), (6) gives
\[
       f_Y'(q)\le -\frac{1-e^{-\theta a_Y}}{a_Y}
                     \mathrm t(Y^2 e^{-\theta YHY}).               \tag{7}
\]
Here the last trace is the sum of the expected restored diagonal values, by cyclicity.

Approximate \(E\) strongly by positive contractions \(Y\) polynomial in \(X^*X\).
One can first take continuous ramps equal to one up to \(b\) and decreasing to zero within \(1/j\) above \(b\), then approximate uniformly by real polynomials and rescale into \([0,1]\).
These matrices have finite propagation, and \(a_Y\to a\).
Integrate (7) on any subinterval of \([0,1]\) and take the limit by bounded convergence.
The left side involves differences of \(f_E\), and subtracting the constant \(n-a\) gives the function \(f(q)=\mathrm t(E e^{-\theta EHE})\).
The right side now integrates \(-\lambda f\), with \(\lambda=(1-e^{-\theta a})/a\).
In particular \(f\) decreases.
On each interval of length \(h\) its final value is at most its initial value divided by \(1+\lambda h\).
Equal subdivisions starting at \(f(0)=a\) prove (5).

### From the projection to the compressed spectrum

Take \(b=e^{-s}\) and \(a=a(s)\).
The intersection of \(E\) with \(P\) has dimension at least \(a-nq\) and on it the compressed form is at most \(b\) times the squared norm.
Intersecting with the high spectral space gives the lower bound in (2).
For the upper bound take the spectral space of \(C_q\) at most \(bq/4\).
On its vectors \(w\),
\[
       \|(1-E)w\|^2\le(q/4)\|w\|^2,\qquad
       \|HEw\|^2\le(q/4)\|w\|^2\le(q/3)\|Ew\|^2
\]
since \(Hw=0\).
Thus the image by \(E\) has the original dimension and the form of \(EHE\) on this image is bounded above by \(q/3\).
If \(a=0\) the space is zero.
Otherwise its dimension is at most the mass on \([0,q/3]\) of \(EHE\) within \(E\), bounded by \(e^{\theta q/3} f(q)\).
Take \(\theta=1/a\) in (5).

Since \(L(q)=\int_0^\infty a_q(s)\,ds\), the lower estimate in (3) follows by integrating \((a-nq)_+\) against \(\beta q^{\beta-1}\) and using \(a\le n\).
For the upper estimate the first interval of length \(h=\log(4/q)\) costs at most \(nh\).
For the remaining integral use (2), extend the \(q\) integral of the resulting bound to infinity and substitute \(q=at\) at each positive \(a\).
This gives (3) with \(C_\beta=\int_0^\infty\beta t^{\beta-1}e^{-ct}\,dt\).

### The two levels of testing

The rescaling in the statement changes \(\mathrm t\log |T|\) by an additive constant in absolute value at most \(n\log\max(1,\|T\|_1)\).
Therefore (1) and [C1397, parts 1 and 3](Yin_C_A1397_v1.md#statement) give the first pair of equivalences, using the countable support subgroup for an individual test.

If \(W_\beta<\infty\), (3) and monotonicity of \(a\) give \(a(s)\le C_X s^{-1/(1+\beta)}\) for \(s>0\).
Choosing \(1-10^{-9}<p<1/(1+\beta)\) and integrating the tail against \(ps^{p-1}\) gives the finite logarithmic moment of order \(p\) for \(|T|\) at zero.
This gives the finitely presented assertion by [C1398, (2)](Yin_C_A1398_v1.md#consequences-for-integrality).
Finally (2) gives \(L(q)\ge s(a(s)-nq)_+\).
At a fixed \(q<1\), uniform bounds therefore give the quantile condition of [C1398, part 3](Yin_C_A1398_v1.md#statement) for any fraction strictly between \(q\) and one.
Indeed a fixed small threshold for \(X\) works also for \(T\), and the passage from \(X^*X\) to \(|X|\) just halves the logarithmic variable.
C1398 allows precisely this restriction to positive integral Gram matrices of identity augmentation.
This proves the assertion for all torsion-free groups.

## Current assessment

[Selected decision](#decision-reviewed-random-past)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T13:30 |
| status | open |
| reason | The distance identity, the thinning estimates and their implications await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Invariant orders, independent thinning, the power of the logarithmic tail and the two levels of torsion-free tests. |
| argument | [Argument](#argument) | Closed walks with a distinguished largest site, differentiation by one Bernoulli coordinate, projection estimates and integration. |
| dependency | [C1397](Yin_C_A1397_v1.md#decision-reviewed-injective-reduction) | The two injective tests for torsion-free groups and the fixed finitely presented group for uniform bounds. |
| dependency | [C1398](Yin_C_A1398_v1.md#decision-reviewed-quantile) | The two implications for strong Atiyah using an individual moment and a uniform quantile, including the identity augmentation restriction. |

### Decision reviewed-random-past

| Field | Value |
| --- | --- |
| date | 2026-12-23T13:34 |
| status | proved |
| reason | I accept the proof after R1372. The largest site of a closed walk yields the exact distance identity, and the rank-one change of the sampled projection gives both directions of the weighted comparison. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Invariant orders, independent thinning, the power of the logarithmic tail and the two levels of torsion-free tests. |
| argument | [Argument](#argument) | Closed walks with a distinguished largest site, differentiation by one Bernoulli coordinate, projection estimates and integration. |
| dependency | [C1397](Yin_C_A1397_v1.md#decision-reviewed-injective-reduction) | The two injective tests for torsion-free groups and the fixed finitely presented group for uniform bounds. |
| dependency | [C1398](Yin_C_A1398_v1.md#decision-reviewed-quantile) | The two implications for strong Atiyah using an individual moment and a uniform quantile, including the identity augmentation restriction. |
| review | [R1372](../audits/reviews/Yin_R_A1372_v1.md#finding) | Independent inspection of the order formula, the sampled projection estimate, the integrals and both applications including their prerequisites at the invoked scopes. |
