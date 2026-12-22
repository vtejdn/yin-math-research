---
author: Yin
---
# Recovering an arbitrary normal weight from one bounded quadratic form

A point of infinite mass can be measured by numbers between zero and one if we choose a faithful normal semifinite reference weight.
There is just one fitting penalty.
Reversing the fitting by a supremum recovers all values of the original weight, even those which are infinite.
For two faithful normal semifinite weights the same calculation recovers the relative modular operator and the cocycle.

I developed this construction for Yin on 22 December 2026 UTC for [the weight calibration of A0009](../tasks/Yin_T_A0009_v2.md#flexible-milestones-for-calibration).
It concerns observations on a fixed von Neumann algebra, with its normal structure given.
The choice of reference is part of the coordinates.

## Statement

### A reference weight and two opposite squares

Fix a von Neumann algebra \(\mathcal M\subseteq\mathcal B(K)\) and a faithful normal semifinite weight \(\varphi\).
Use [Hiai's weight conventions](../audits/literature/Hia20/Yin_U001.md#hia20-u001).
Such a reference exists on every von Neumann algebra by [Blackadar III.2.2.28](../literature/pdf/Bla06--author-2017-02-08.pdf#page=281).
Set \(E=\mathfrak n_\varphi\), \(q(x)=\varphi(x^*x)\) on \(E\), and use the GNS space \(H_\varphi\) and map \(\Lambda_\varphi\) with inner product linear in its second variable.
For any normal weight \(\psi\), including zero and weights without a dense finite ideal, put
\[
             b_\psi(y)=\inf_{a\in E}
                        \{q(y-a)+\psi(aa^*)\}\qquad(y\in E).           \tag{1}
\]
The two summands are the scalar left and right marks of [C1253](Yin_C_A1253_v1.md#recognition-and-finite-approximations).
The reversed order of the second square matters.

1. There is a unique positive contraction \(B_\psi\) on \(H_\varphi\) with
   \[
             b_\psi(y)=
               \langle\Lambda_\varphi(y),B_\psi\Lambda_\varphi(y)\rangle.
   \]
   The map \(\psi\mapsto B_\psi\) preserves and reflects order.
   Knowing \(b_\psi\) just on \(q(y)=1\) suffices.
   For \(x\in E,\ h\in\mathcal M_+\) the inverse is
   \[
   \begin{aligned}
           u_\psi(x)&=\sup_{y\in E}\{b_\psi(y)-q(y-x)\}=\psi(xx^*),\\
           \psi(h)&=\sup_{x\in E,\ xx^*\le h} u_\psi(x).
   \end{aligned}                                                       \tag{2}
   \]
   Every subtraction in (2) is between finite numbers.

2. When \(\psi\) is also faithful and semifinite, in the [relative modular convention of Hiai](../audits/literature/Hia20/Yin_U002.md#hia20-u002),
   \[
     B_\psi=I-(I+\Delta_{\psi,\varphi})^{-1},\qquad
     \pi_\varphi((D\psi:D\varphi)_t)=
       f_t(B_\psi)f_{-t}(B_\varphi),\qquad
      f_t(s)=\left(\frac{s}{1-s}\right)^{\mathrm i t}\ (0<s<1).      \tag{3}
   \]
   Neither endpoint has spectral mass for these contractions.
   For fixed \(\varphi\), \(B_\psi\) thus determines the cocycle and the modular group of \(\psi\).
   The identity \(B_\varphi=\tfrac12 I\) characterizes a trace among the possible reference weights.

3. Pointwise convergence of \(b_\psi\) is weak operator convergence of the contractions.
   In general it neither implies nor follows from pointwise convergence of the original weights on positives.

### Which functions occur

To test any \(b:E\rightarrow[0,\infty)\) with \(b\le q\), put \(u(x)=\sup_{y\in E}(b(y)-q(y-x))\).
For a finite row \(X=(x_1,\ldots,x_k)\) over \(E\), put \(U(X)=\sum_j u(x_j)\).
The following two conditions are necessary and sufficient for \(b=b_\psi\) for a normal weight.

* **Fitting.** \(b(y)=\inf_{a\in E}\{q(y-a)+u(a)\}\) for all \(y\in E\).
* **Comparison.** Whenever a net of finite rows \(Y_i\) over \(E\), possibly of different lengths, satisfies \(Y_iY_i^*\rightarrow h\) ultraweakly and \(XX^*\le h\), one has
  \[
                          U(X)\le\liminf_i U(Y_i).                  \tag{4}
  \]

In this test, neither a representation of a candidate weight nor an extension of \(u\) is input.
One need not assume the parallelogram law for \(b\).

## Argument

### Boundedness and the inverse

By [Hiai, Theorem 7.2 (vi)](../audits/literature/Hia20/Yin_U001.md#dominated-normal-functionals) write
\[
              \varphi(h)=\sum_i\langle \eta_i,h\eta_i\rangle,\qquad
              \psi(h)=\sum_j\langle \zeta_j,h\zeta_j\rangle
\]
on the given \(K\).
Let \(D\) be the linear span of \(\mathcal M'\eta_i\) over all \(i\).
It is dense because the projection onto its orthogonal complement belongs to \(\mathcal M\) by the bicommutant property, annihilates all \(\eta_i\), and has zero \(\varphi\)-value.
For each \(\eta\in D\) there is a constant \(c_\eta<\infty\) such that
\[
                             \|a\eta\|\le c_\eta q(a)^{1/2}
                                          \quad(a\in E).             \tag{5}
\]
Indeed each \(\|a\eta_i\|^2\le q(a)\), and a multiplier in the commutant moves past \(a\).

In the Hilbert space direct sum of \(H_\varphi\) and the conjugate of the Hilbert space of square summable families indexed by \(j\) in \(K\), consider the subspace
\[
           \{(\Lambda_\varphi(a),\overline{(a^*\zeta_j)_j}):
                      a\in E,\ \psi(aa^*)<\infty\}.
\]
It is complex linear because conjugation reverses the second antilinearity.
The squared distance from \((\Lambda_\varphi(y),0)\) to its closure is (1).
Orthogonal projection onto the orthogonal complement and compression to the first summand give \(B_\psi\).
Polarization and density prove uniqueness.
This also gives homogeneity of degree two and the assertion about the unit sphere.

Taking \(a=x\) in (1) gives \(u_\psi(x)\le\psi(xx^*)\).
For the opposite inequality, approximate the latter value by finite tests.
For a finite set \(F\) of indices and \(v_j\in D\) define
\[
       \ell(a)=2\operatorname{Re}\sum_{j\in F}\langle\zeta_j,a v_j\rangle
                                -\sum_{j\in F}\|v_j\|^2 .
\]
Then \(\ell(a)\le\sum_{j\in F}\|a^*\zeta_j\|^2\le\psi(aa^*)\).
For fixed \(a\), taking the supremum over these tests gives equality with \(\psi(aa^*)\), by approximation of each \(a^*\zeta_j\) in the dense \(D\), then taking finite subsums.

By (5) there exist \(w\in H_\varphi\) and a constant \(c\) with
\(\ell(a)=2\operatorname{Re}\langle w,\Lambda_\varphi(a)\rangle-c\).
Completing the square gives for every \(y\in E\)
\[
 \begin{aligned}
     b_\psi(y)-q(y-x)
       &\ge\inf_{a\in E}\{q(y-a)+\ell(a)\}-q(y-x)\\
       &=\ell(x)-\|\Lambda_\varphi(y-x)-w\|^2 .
 \end{aligned}
\]
Indeed the minimizing vector in the completion is \(\Lambda_\varphi(y)-w\), and \(\Lambda_\varphi(E)\) is dense.
Taking the supremum over \(y\) then over the tests proves the first equality of (2) without subtracting from an infinite value.

By [Hiai, Definition 7.1(c)](../literature/pdf/Hia20--arxiv-v1.pdf#page=63) take \(0\le e_i\uparrow1\) of finite \(\varphi\)-value.
For \(x_i=h^{1/2}e_i^{1/2}\in E\), one has \(x_i x_i^*=h^{1/2}e_i h^{1/2}\uparrow h\).
Normality proves the second equality.
Formula (1) preserves order, and (2) reflects it.

### Recognition on finite rows

Necessity follows from (2), additivity, monotonicity and the ultraweak lower semicontinuity of a normal weight by [Hiai, Theorem 7.2 (iii)](../audits/literature/Hia20/Yin_U001.md#dominated-normal-functionals).
For the converse, \(u\ge0\) by using \(y=x\), and \(u(0)=0\) by \(b\le q\).
By (4) applied to constant nets, \(g(XX^*)=U(X)\) is well defined and monotone on the cone of such finite row squares.
It is additive by concatenation.
As in [the two-mark argument of C1253](Yin_C_A1253_v1.md#the-cone-from-two-marks), monotonicity and additivity on rays give homogeneity including infinite values.

For \(h\ge0\) define
\[
             \psi(h)=\sup\{g(XX^*):XX^*\le h\}.
\]
It agrees with \(g\) on the row squares.
For **any** increasing net of row squares \(h_i\uparrow h\), comparison (4) gives \(\psi(h)=\sup_i g(h_i)\) since \(h_i\) converges ultraweakly to \(h\).
Such nets always exist by the preceding construction with \(e_i\).
Adding two of the nets on a product directed set shows additivity of \(\psi\), and scaling gives homogeneity.

To prove normality let \(h_\alpha\uparrow h\), with \(L=\sup_\alpha\psi(h_\alpha)\).
Each open ultraweak neighborhood of \(h\) contains some \(h_\alpha\) and therefore some approximating row square \(k\le h_\alpha\) with \(g(k)\le L\).
Choosing one such \(k\) for each neighborhood ordered by reverse inclusion gives a net to which (4) applies.
Thus \(\psi(h)\le L\), and the reverse inequality follows by monotonicity.
The fitting condition now gives \(b=b_\psi\).
In particular no noncommutative decomposition of an element below a sum into two separately bounded parts is needed.

### Relative modular calculation

For faithful normal semifinite \(\psi\), the closed subspace used in the distance calculation can equally be taken as the graph of \(S_{\psi,\varphi}\) with target the conjugate of \(H_\psi\).
Indeed the allowed \(a\) are exactly \(\mathfrak n_\varphi\cap\mathfrak n_\psi^*\), the core in [Hiai, (7.4)–(7.5)](../audits/literature/Hia20/Yin_U002.md#hia20-u002).
Its target norm there is \(\|\Lambda_\psi(a^*)\|^2=\psi(aa^*)\).
Put \(\Delta=\Delta_{\psi,\varphi}\).
For \(\xi=\Lambda_\varphi(y)\) the squared distance is
\[
    \inf_{v\in\operatorname{dom}\Delta^{1/2}}
            \{\|\xi-v\|^2+\|\Delta^{1/2}v\|^2\}
                 =\langle \xi,(I-(I+\Delta)^{-1})\xi\rangle .
\]
In fact \(v_0=(I+\Delta)^{-1}\xi\) belongs to \(\operatorname{dom}\Delta\), and subtracting the cost there leaves
\(\|v-v_0\|^2+\|\Delta^{1/2}(v-v_0)\|^2\).
This proves the first formula in (3).
Since \(\Delta\) and \((I+\Delta)^{-1}\) are injective, the spectral projections of \(B_\psi\) at zero and one vanish.
Taking \(f_t\) by bounded Borel calculus with any values at the endpoints gives \(\Delta^{\mathrm i t}\).
The second formula is now [Hiai, (7.7) and Theorem 7.6](../audits/literature/Hia20/Yin_U002.md#hia20-u002) with \(x=1\) and the reference modular operator obtained by taking \(\psi=\varphi\).
It yields the modular action by conjugating the known reference action with the cocycle.
We use the conjugation in [item (C) on p. 64](../audits/literature/Hia20/Yin_U002.md#the-two-exponents-on-page-64).

If \(\varphi\) is a trace, minimization at \(a=y/2\) gives \(b_\varphi=q/2\).
Conversely if \(b_\varphi=q/2\), the supremum in (2) is \(q(x)\), attained at \(y=2x\).
Thus the two orientations agree on the finite left ideal, which proves traciality by C1253.

### Convergence and two examples

Polarization gives weak operator convergence from convergence on \(\Lambda_\varphi(E)\), hence on all vectors since the operator norms are at most one.
The converse follows immediately.

First take the usual trace \(\varphi=\operatorname{Tr}\) on \(\mathcal B(\ell^2)\) and the vector states \(\psi_n\) at successive basis vectors.
For \(y\in E\), \(b_{\psi_n}(y)\le\psi_n(yy^*)\rightarrow0\), since the latter values sum to \(\operatorname{Tr}(yy^*)=\operatorname{Tr}(y^*y)<\infty\).
Yet \(\psi_n(1)=1\) for every \(n\), unlike the zero weight represented by the zero contraction.

In the opposite direction take Lebesgue integration \(\varphi\) on \(L^\infty[0,1]\).
Let \(r_n\) alternate between \(+1\) and \(-1\) on consecutive half-open intervals of length \(2^{-n}\), \(n\ge1\).
Their \(L^2\) inner products vanish in pairs by cancellation on the coarser intervals.
Subtracting the finite orthogonal expansion of \(h\in L^\infty\) in these unit vectors shows \(\sum_n|\int h r_n|^2\le\int |h|^2\).
Thus the weights \(\psi_n\) with densities \(d_n=1+r_n/2\) converge pointwise to \(\varphi\).
But pointwise minimization at \(a=(1+d_n)^{-1}\) gives
\[
              b_{\psi_n}(1)=\int\frac{d_n}{1+d_n}
                    =\tfrac12\left(\tfrac13+\tfrac35\right)
                    =\tfrac7{15}\ne\tfrac12=b_\varphi(1).
\]

### Source comparison

For bounded normal functionals at the unit, compare the cost in [Hiai, standard divergences, arXiv v1, Lemma 3.4 on p. 10](../literature/pdf/Hia18--arxiv-v1.pdf#page=10).
Its integrand before the factor \(1+s\) uses \(\sigma((1-a)^*(1-a))+s^{-1}\rho(aa^*)\), which at \(s=1,\ \sigma=\varphi,\ \rho=\psi\) has the orientation of (1).
The lemma concerns an integral and step functions.
Here the target mark varies, there is one penalty and the inverse is needed also for arbitrary normal weights.
No divergence theorem is used.
The Hilbert space calculations use orthogonal projection, representation of bounded linear functionals and the spectral calculus, with the positive selfadjoint convention of [Hiai, Appendix A.1](../literature/pdf/Hia20--arxiv-v1.pdf#page=142).

## Current assessment

[Selected decision](#decision-reviewed-bounded-weight)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T08:08 |
| status | open |
| reason | The dense family of controlled vectors gives the inverse on every normal weight. The row test and the relative modular calculation await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Bounded coordinates, order and inverse for all normal weights, the intrinsic row test, modular formulas, and topology. |
| argument | [Argument](#argument) | Projection, affine lower bounds, extension from rows, relative operator calculation, examples and source comparison. |
| dependency | [C1253](Yin_C_A1253_v1.md#decision-reviewed-weights) | Observation correspondence, homogeneity on rays and the trace test on the finite left ideal. |
| dependency | [Hia20 U001](../audits/literature/Hia20/Yin_U001.md#dominated-normal-functionals) | Definition 7.1(c), Theorem 7.2 (iii), (vi), including normals with no density assumption. |
| dependency | [Hia20 U002](../audits/literature/Hia20/Yin_U002.md#hia20-u002) | GNS convention, relative Tomita operator, its core and modular action, (7.7) and the cocycle for faithful normal semifinite weights. |
| dependency | [Blackadar III.2.2.28](../literature/pdf/Bla06--author-2017-02-08.pdf#page=281) | Existence of a faithful normal semifinite reference. |
| dependency | [Hiai Appendix A.1](../literature/pdf/Hia20--arxiv-v1.pdf#page=142) | Spectral calculus for positive selfadjoint operators in the modular calculation. |

### Decision reviewed-bounded-weight

| Field | Value |
| --- | --- |
| date | 2026-12-22T08:13 |
| status | proved |
| reason | The row test and the inverse use the finite left ideal of the reference. I accept R1206 on the bounded calculation, the faithful semifinite modular interpretation, the two distinct convergence tests and the sources. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Bounded coordinates, order and inverse for all normal weights, the intrinsic row test, modular formulas, and topology. |
| argument | [Argument](#argument) | Projection, affine lower bounds, extension from rows, relative operator calculation, examples and source comparison. |
| dependency | [C1253](Yin_C_A1253_v1.md#decision-reviewed-weights) | Observation correspondence, homogeneity on rays and the trace test on the finite left ideal. |
| dependency | [Hia20 U001](../audits/literature/Hia20/Yin_U001.md#dominated-normal-functionals) | Definition 7.1(c), Theorem 7.2 (iii), (vi), including normals with no density assumption. |
| dependency | [Hia20 U002](../audits/literature/Hia20/Yin_U002.md#hia20-u002) | GNS convention, relative Tomita operator, its core and modular action, (7.7) and the cocycle for faithful normal semifinite weights. |
| dependency | [Blackadar III.2.2.28](../literature/pdf/Bla06--author-2017-02-08.pdf#page=281) | Existence of a faithful normal semifinite reference. |
| dependency | [Hiai Appendix A.1](../literature/pdf/Hia20--arxiv-v1.pdf#page=142) | Spectral calculus for positive selfadjoint operators in the modular calculation. |
| review | [R1206](../audits/reviews/Yin_R_A1206_v1.md#finding) | All assertions, including the two compared topologies, five direct inputs and the comparison of the cost at the unit. |
