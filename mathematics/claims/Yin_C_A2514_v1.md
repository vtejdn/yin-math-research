---
author: Yin
---

# Growing inverse approximations for the free trinomial

On 30 December 2026 UTC I tested the first [growing frame comparison](../strategies/Yin_S_E0002.md#next-discriminating-step-and-decision-conditions) for Yin as a delegated researcher on [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The change in the full log determinant per translate stays bounded below by a positive constant on every finite-dimensional space capturing a fixed fraction of the diagonal of the inverse on average, even with arbitrary overlap of translates.
Restricting the subtraction to the original coordinates gives a different determinant ratio whose refinement cost is summable.
The missing step for this latter test is to bound the sum of its arithmetic costs.

## Statement

Take \(G=F_2=\langle a,b\rangle\), \(T_0=X=1+a+b\), \(E=1\), \(H=XX^*\), and write
\[
  t=1/s,\qquad A_t=H+t=R_s,\qquad M(s-1)=sA_t,\qquad
  g(t)=\tau(A_t^{-1}),\qquad
  \delta(t)=\tau\log A_t-\tau\log A_{t/2}.
\]
The group ring acts by left convolution on \(\ell^2(G)\), and \(\tau\) is the group trace.
The notation \(M\) follows [L169, Proposition 1](../ledger/Yin_L_A0169_v1.md#subordination-collapse-to-g).
Here \(1\le H+1\le10\) suffices and we use no near-orthogonality assumption from that proposition.

Let \(F\) be any finite nonempty subset of \(G\), \(W\) any finite-dimensional subspace of \(\ell^2(G)\), and let \(A[W]\) denote orthogonal compression with \(\pi_W\) the orthogonal projection.
For \(t>0\) suppose
\[
  \frac1{|F|}\sum_{f\in F}\langle\pi_W\delta_f,A_t[W]^{-1}\pi_W\delta_f\rangle
               \ge\eta g(t),\qquad 0<\eta\le1.
\]
Then
\[
 \frac{\log\det A_t[W]-\log\det A_{t/2}[W]}{|F|}
           \ge\frac{\eta^2}{288(1+64/\eta^2)}.
\]
The trace difference satisfies \(\delta(t)=O(\sqrt t)\) as \(t\downarrow0\).
If \(W\) contains \(\ell^2(F)\), using \(A_t[W]-(t/2)\pi_F\) in the second determinant gives a normalized difference between \(\eta\delta(t)/2\) and \(\delta(t)\), where \(\pi_F\) is the corresponding coordinate projection.

The rational spaces of (5) below meet the hypothesis with \(\eta=1/2\) at each dyadic scale.
Equations (3)–(6) give their accuracy and the different limit for the scalar Schur complement at a single site.
The refinement charge (10)–(11) grows at least linearly in the number of powers added per translate and the lattice index is one.
In the comparison restricted to \(F\) the refinement errors (14) are summable.

## Argument

### The row and the trace increment

Use [C2170 v2, the tree calculation](../claims/Yin_C_A2170_v2.md#carry-floor-exact-kesten-mckay-tree-evaluation-on-f_2-and-c1114-torsion-blindness) with both free generators inverted.
In the free product of three groups of order two, with generators \(s_1,s_2,s_3\), identify \(a=s_2s_1\) and \(b=s_3s_1\).
Thus \(X=(s_1+s_2+s_3)s_1\), and \(H\) is the square of the adjacency operator restricted to the even vertices of the trivalent tree.
Write \(d\) for tree distance with edges given by left multiplication.
The formula there gives
\[
  g(t)=\frac{4}{t+3\sqrt{t^2+8t}},\qquad
  |\langle\delta_h,A_t^{-1}\delta_f\rangle|
     \le g(t)2^{-d(f,h)/2}.
  \tag{1}
\]
Indeed the imaginary part of the tree resolvent at \(i\sqrt t\) is \(-\sqrt t\) times the inverse of the shifted square, and each edge has multiplier of modulus less than \(2^{-1/2}\).
In particular \(t g(t)\rightarrow0\), so \(H\) has zero kernel by faithfulness, and \(X\) is injective by equality of the traces of its initial and final projections.
By the same tree calculation \(\tau\log H=\log(4/3)=2\mathcal P_G(X)\).
We have
\[
 \delta(t)=\int_{t/2}^t g(u)\,du
   =\frac{2\sqrt2}{3}(1-2^{-1/2})\sqrt t+O(t).
 \tag{2}
\]
Equivalently the derivative of \(-\tau\log R_{1+c}\) is \(\tau(M(c)^{-1})/(1+c)\).
With \(\psi(c)=\tau((1+cH(H+1)^{-1})^{-1})\) as in [C2170 v2](../claims/Yin_C_A2170_v2.md#statement), this derivative equals \((\psi(c)-(1+c)^{-1})/c\) for \(c>0\), since \((1+cH(H+1)^{-1})^{-1}=(H+1)M(c)^{-1}\).

### A rational flag and its accuracy

For \(n\ge1\) and finite nonempty \(F\subset G\), take
\[
 W_n(F)=\operatorname{span}_{\mathbb C}\{H^j\delta_f:0\le j<n,\ f\in F\},
 \qquad U_n=W_n(\{e\}).
\]
These are rational subspaces with \(W_n(F)=\sum_{f\in F}U_nf\).
Put
\[
 D_n(t)=\det A_t[U_n],\qquad
 g_n(t)=\langle\delta_e,A_t[U_n]^{-1}\delta_e\rangle,\qquad
 \cosh\theta(t)=1+t/4,\quad\theta(t)>0.
\]
Use the normalized indicators of the spheres of radii \(0,2,\ldots,2n-2\).
They span \(U_n\) since the highest sphere coefficient of \(H^j\delta_e\) is one and all coefficients are radial.
The tree adjacency on consecutive normalized spheres has first off-diagonal \(\sqrt3\) and subsequent off-diagonals \(\sqrt2\), by the numbers of children.
Squaring before compression gives diagonal \(3,4,4,\ldots\) and off-diagonal \(\sqrt6,2,2,\ldots\) for \(H[U_n]\).
For \(\theta=\theta(t)\) the trailing block of length \(j\le n-1\) in \(A_t[U_n]\) has determinant \(2^j\sinh((j+1)\theta)/\sinh\theta\), by expansion with recurrence coefficients \(4+t,-4\) and initial values \(1,4+t\).
Consequently the root Schur complement and full determinant are
\[
 \begin{split}
 S_n(t)=g_n(t)^{-1}
  &=3+t-3\frac{\sinh((n-1)\theta)}{\sinh(n\theta)}
   =t/4+3\sinh\theta\,\coth(n\theta),\\
 D_n(t)&=2^{n-1}\big(3\cosh(n\theta)+\tanh(\theta/2)\sinh(n\theta)\big).
 \end{split}
 \tag{3}
\]
For \(n=1\) the subtracted term vanishes.
The limiting Schur complement is \(g(t)^{-1}=t/4+3\sinh\theta\).
Writing \(q=e^{-2n\theta}\) and \(a_t=\tanh(\theta/2)/3\) gives
\[
 q\le 1-\frac{g_n(t)}{g(t)}
 =\frac{2q}{1+q+a_t(1-q)}\le 2q.
 \tag{4}
\]

The difference \(1-g_n(t)/g(t)\) in (4) is the squared relative error in the energy norm \(\|v\|_{A_t}^2=\langle v,A_t v\rangle\) of the best approximation in \(U_n\) to \(A_t^{-1}\delta_e\).
Indeed the energy projection is \(A_t[U_n]^{-1}\delta_e\), its squared energy is \(g_n(t)\), and the original squared energy is \(g(t)\).
Scaling both vectors by \(t\) gives the same relative error for \(M(s-1)^{-1}\delta_e\).
For rational \(t\) the projection has rational coefficients in the integral Krylov basis by the normal equations.
Translation and enlargement to \(W_n(F)\) can only decrease this error at each \(f\in F\).

At \(t_k=2^{-k}\), \(k\ge0\), choose
\[
 n_k=\left\lceil \frac{k+1}{\theta(t_k/2)}\right\rceil .
 \tag{5}
\]
The one-center dimensions increase strictly since \(\theta(t_k/2)<1\) and decreases with \(k\).
The relative squared error is at most \(2e^{-2(k+1)}\) at both endpoints and throughout the interval \([t_k/2,t_k]\).
Conversely (4) forces \(n\theta(t)\ge\tfrac12\log(1/\epsilon)\) for squared error at most \(\epsilon<1\).
Thus \(n\) of order \(1/\sqrt t\) is already needed at fixed relative accuracy, since \(\theta(t)\sim\sqrt{t/2}\).

### The full determinant change

Put
\[
 d_t(W)=\log\det A_t[W]-\log\det A_{t/2}[W].
\]
For \(t=t_k,\ n=n_k\), equation (3) gives
\[
 \begin{split}
 d_t(U_n)&=n(\theta(t)-\theta(t/2))+O(\sqrt t+e^{-2(k+1)})
              \sim(\sqrt2-1)(k+1),\\
 \log S_n(t)-\log S_n(t/2)&=\tfrac12\log2+O(\sqrt t+e^{-2(k+1)}).
 \end{split}
 \tag{6}
\]
Indeed the factor after \(2^{n-1}\) in \(D_n\) is
\((3/2)e^{n\theta}(1+a_t+(1-a_t)e^{-2n\theta})\).
The second line follows from (1) and (4).
Neither change has the order of (2).
Dividing the first change by \(n\) gives a summable quantity, but \(\log D_n(t)/n\rightarrow\log2\), whereas \(\tau\log A_t\rightarrow\log(4/3)\).
In fact the integral sphere indicators \(V\) of \(U_n\) have \(V[V^*V]_1^{-1}V^*\) equal to the sum of their convolution squares divided by their respective cardinalities.
For \(n>1\) these nonnegative coefficients include positive ones off the identity, unchanged by translating the block on the right.
Thus these blocks alone fail the tightness condition of [C1203 (5)](../claims/Yin_C_A1203_v1.md#the-rank-losses-at-the-primes).
We use \(W_n(F)\) as ambient approximation spaces and do not identify their volumes with the tight frame infimum in [C1894 (1)](../claims/Yin_C_A1894_v1.md#a-necessary-cost-for-a-family-of-translates).

#### A bound independent of overlap

For any finite-dimensional \(W\) put \(p_f=\pi_W\delta_f\) and
\[
 g_{W,f}(t)=\langle p_f,A_t[W]^{-1}p_f\rangle.
\]
If \(0<\eta\le1\) and \(\sum_{f\in F}g_{W,f}(t)\ge\eta |F|g(t)\), then
\[
 \frac{d_t(W)}{|F|}
    \ge\frac{\eta^2}{288(1+64/\eta^2)}.
 \tag{7}
\]
This covers every \(W_n(F)\) in (5) with \(\eta=1/2\).
It also covers spaces retaining only the translated approximate solutions \(A_{t_i}[U_{n_i}]^{-1}\delta_e\) at the successive scales \(0\le i\le k\), since the last of these has the required energy error at \(t_k\).

To prove (7), write \(B=A_t^{1/2}W\), \(b_f=A_t^{-1/2}\delta_f/\sqrt{g(t)}\) and let \(Q\) be the sum of the ordinary rank-one operators \(b_f b_f^*\) on the coefficient Hilbert space.
If \(J:W\rightarrow\ell^2(G)\) denotes inclusion, then \(A_t^{1/2}J A_t[W]^{-1/2}\) is an isometry onto \(B\).
Taking its adjoint on \(b_f\) shows
\[
 \sum_f\|\pi_B b_f\|^2=\frac{\sum_f g_{W,f}(t)}{g(t)}\ge\eta |F|.
\]
By (1),
\[
 \|Q\|_{\mathrm{HS}}^2
  =\sum_{f,h\in F}|\langle b_h,b_f\rangle|^2
  \le\sum_{f,h\in F}2^{-d(f,h)}
  \le9|F|.
 \tag{8}
\]
For the last inequality root the tree at \(e\).
For distance \(2j\), classify the path by the number \(i\) of initial edges going towards the root.
If \(i\ge j\), each starting vertex has at most \((3/2)2^{2j-i}\) possible endpoints by unique ascent and at most two children away from the root, with three at the root.
If \(i<j\), count from the other endpoint.
Hence there are at most \((2j+1)(3/2)2^j|F|\) ordered pairs at this distance.
Summing with weight \(4^{-j}\) gives (8).

Let \(L=64/\eta^2\) and \(\pi=\mathbf1_{[0,Lt]}(H)\).
For \(\lambda>Lt\), \((\lambda+t)^{-1}\le2(\lambda+Lt)^{-1}\), so
\[
 \|(I-\pi)b_f\|^2\le2g(Lt)/g(t)\le 2/\sqrt L
\]
by (1).
The squared triangle inequality now gives
\[
 \eta |F|\le2\operatorname{Tr}(\pi\pi_B\pi Q)+4|F|/\sqrt L.
\]
Here \(\operatorname{Tr}\) is the usual trace on the coefficient Hilbert space.
Since \(0\le\pi\pi_B\pi\le I\), Hilbert–Schmidt Cauchy–Schwarz and (8) yield
\(\operatorname{Tr}(\pi_B\pi)\ge\eta^2|F|/144\).
By the isometry above and the spectral lower bound on \(\pi\),
\[
 d_t(W)
  =-\log\det(I_W-(t/2)A_t[W]^{-1})
  \ge\tfrac12\operatorname{Tr}(\pi_B tA_t^{-1})
  \ge\frac{\operatorname{Tr}(\pi_B\pi)}{2(1+L)}.
\]
This proves (7) for arbitrary \(F\) and even without rationality or nesting.

### Charging new directions

For \(m>n\) formula (3) gives
\[
 \log\det A_u[U_m]-\log\det A_u[U_n]
   \ge (m-n)\log2 \qquad(u\ge0).
 \tag{9}
\]
This **increases** the unnormalized volume.
For general \(F\) we measure the refinement also in the units of the upper comparison \(K=10\) of [C1894 (3)](../claims/Yin_C_A1894_v1.md#a-necessary-cost-for-a-family-of-translates).
Set \(C_u(W)=(\dim W)\log K-\log\det A_u[W]\).
For rational \(W\) of finite support, \(C_0(W)-|F|\log K\) is exactly the right side there for a single row.
For \(W\subset W'\), the determinant ratio for \(A_u\) on \(W'\) and \(W\) is the determinant of the Schur complement on \(W'\ominus W\), bounded above there by \(9+u\).
Consequently
\[
 C_u(W')-C_u(W)
  \ge(\dim W'-\dim W)\log(20/19)
       \qquad(0\le u\le1/2).
 \tag{10}
\]
At \(u=0\) the finite compressions remain positive definite by injectivity.
For \(u>0\) the Schur complement is also bounded below by \(u\) by minimization over \(W\).
Every fixed \(K\) with \(H+1\le K\) gives the same conclusion with \(\log(K/(K-1/2))\) in (10), since \(H+u\le K-1/2\).

In the minimal tree spanning \(F\), at least \(|F|/2\) vertices of \(F\) have a free incident edge outside that tree.
Indeed its number of vertices of degree three equals its number of leaves minus two if \(|F|>1\), and all leaves belong to \(F\).
At a singleton all edges are free.
From each such \(f\) follow a free edge to distance \(2j\) for \(j\ge1\).
This vertex has distance greater than \(2j\) from every other center.
Its coefficient in \(H^j\delta_f\) is one, and it vanishes in the other columns of degree \(j\) and all lower degrees.
It follows that
\[
 \dim W_m(F)-\dim W_n(F)\ge(m-n)|F|/2.
 \tag{11}
\]
Thus (10) charges at least \((m-n)\log(20/19)/2\) per translate at \(u=t/2\).
In these units the two charges add, since
\[
 C_{t/2}(W')-C_t(W)=d_t(W)+C_{t/2}(W')-C_{t/2}(W).
\]

There is no compensating lattice index in this example.
For any rational finite support space \(W\), \(X^*\) maps its integer lattice onto the integer lattice of \(X^*W\).
Indeed \(X^*=1+a^{-1}+b^{-1}\) acts injectively on finitely supported columns modulo every prime, by looking at maximal height under \(a,b\mapsto1\).
If \(X^*v\) is integral for \(v\in W\) rational with least positive common denominator \(d_0>1\), reducing \(d_0 v\) modulo a prime dividing \(d_0\) contradicts this injectivity.
Every integral image vector has a rational preimage by rational linear algebra.
Thus the index in C1894 is one, and the discriminant ratio in its displayed right side equals \(1/\det H[W]\).
For instance \(D_n(0)=3\cdot2^{n-1}\).

### Subtracting only on the original coordinates

Suppose \(W\) contains \(\ell^2(F)\).
Write \(J_F:\ell^2(F)\rightarrow W\) for inclusion, \(\pi_F=J_FJ_F^*\) and \(G_{t,W}=J_F^*A_t[W]^{-1}J_F\).
The restricted subtraction gives
\[
 b_t(W,F)
   =\frac1{|F|}\log\frac{\det A_t[W]}
                {\det(A_t[W]-(t/2)\pi_F)}
   =-\frac1{|F|}\log\det(I_F-(t/2)G_{t,W}).
 \tag{12}
\]
The second equality follows by factoring out \(A_t[W]\) and exchanging the two rectangular factors in the determinant.
For \(F=\{e\}\) and \(W=U_n\) this measures \(-\log(1-tg_n(t)/2)\), distinct from the log ratio of two Schur complements in (6).
For the same inverse hypothesis as (7),
\[
 \frac{\eta t}{2}g(t)\le b_t(W,F)\le\delta(t)
              \le t g(t)\le \frac2\eta b_t(W,F).
 \tag{13}
\]
The first bound uses \(-\log(1-x)\ge x\).
For the second, \(G_{t,W}\) is dominated by the compression of \(A_t^{-1}\) to \(\ell^2(F)\) by the energy projection formula.
The function \(x\mapsto-\log(1-tx/2)\) is increasing and convex on \([0,1/t]\).
Apply scalar Jensen to the spectral measure of \(A_t^{-1}\) at each unit eigenvector of \(G_{t,W}\) and sum.
The normalized sum of the resulting functional calculus readings equals (2) by translation invariance.
Finally \(g(t/2)\le2g(t)\) gives the third bound.

For \(W\subset W'\), energy projection gives \(G_{u,W}\le G_{u,W'}\le u^{-1}I_F\).
Differentiate the negative log determinant in (12) along the segment joining these two matrices.
The inverse of the matrix inside the determinant is bounded by two, so
\[
 0\le b_u(W',F)-b_u(W,F)
 \le\frac{u}{|F|}\operatorname{Tr}(G_{u,W'}-G_{u,W})
 \le u\big(g(u)-g_n(u)\big)
 \tag{14}
\]
whenever \(W_n(F)\subset W\).
In particular at \(u=t_k/2\) the last term is at most \(2e^{-2(k+1)}u g(u)\) for \(n=n_k\).
Since \(u g(u)\le1\), this refinement bound is summable uniformly in \(F\).
In the present example (2) and (13) give summability also for the restricted changes themselves.
By (7) and (13), the extra log determinant change per translate \(d_t(W)/|F|-b_t(W,F)\) in passing from \(A_t[W]-(t/2)\pi_F\) to \(A_{t/2}[W]\) stays bounded away from zero as \(t\downarrow0\) at fixed \(\eta>0\).
Thus the restricted changes do not telescope the full Gram determinants with a summable discarded remainder.

For dyadic \(s=1/t\) and an integral basis of \(W\), the two forms in (12) after multiplication by \(2s\) are the Gram forms of \(2sH+2\) and \(2sH+2-\pi_F\) on this basis.
Their entries are integral because the coordinate projection preserves the ambient integer lattice.
The common basis determinant cancels, and [C1203, prime weights](../claims/Yin_C_A1203_v1.md#computing-the-prime-weights) expresses (12) by the differences of the prime-power losses divided by \(|F|\).
This identity by itself gives no upper bound for the sum over scales.
Even for \(E=1\), (13) would require such a bound to obtain determinant-class finiteness by this test without already using the trace decay.
The [fixed-ball observation in E6](../claims/Yin_C_E0006_v1.md#marked-and-uniform-observations) does not compare the increasing supports in (5).
The obstruction proved here concerns charging the full positive changes per translate and the specified refinement costs.
It leaves open estimates using cancellations between scales or a direct arithmetic bound for (12).

## Current assessment

[Selected decision](#decision-reviewed-free-trinomial)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T06:21 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Loss per translate on arbitrary finite-dimensional approximations, the coordinate restriction, the rational spaces and the two refinement estimates. |
| argument | [Argument](#argument) | Tree computation, energy projection, uniform overlap bound, new directions, lattice index and restricted determinant formula through (14). |
| dependency | [C2170 v2](Yin_C_A2170_v2.md#decision-reviewed-markov-wreath-profiles) | Radial resolvent and trace logarithm of the square of the tree adjacency. |
| dependency | [C1203](Yin_C_A1203_v1.md#decision-reviewed-integral-frames) | Prime weights of a finite integral Gram matrix and frame condition (5). |
| support | [C1894](Yin_C_A1894_v1.md#decision-reviewed-translated-frames) | Comparison with (1) and the precise discriminant and dimension terms in (3). |
| support | [E6](Yin_C_E0006_v1.md#marked-and-uniform-observations) | Scope of the comparison at fixed word radius. |

### Decision reviewed-free-trinomial

| Field | Value |
| --- | --- |
| date | 2026-12-30T06:28 |
| status | proved |
| reason | The tree estimate handles arbitrary overlap of the translated centers. The lower bound concerns the entire compressed determinant, while coordinate subtraction has the size of the trace increment. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Loss per translate on arbitrary finite-dimensional approximations, the coordinate restriction, the rational spaces and the two refinement estimates. |
| argument | [Argument](#argument) | Tree computation, energy projection, uniform overlap bound, new directions, lattice index and restricted determinant formula through (14). |
| dependency | [C2170 v2](Yin_C_A2170_v2.md#decision-reviewed-markov-wreath-profiles) | Radial resolvent and trace logarithm of the square of the tree adjacency. |
| dependency | [C1203](Yin_C_A1203_v1.md#decision-reviewed-integral-frames) | Prime weights of a finite integral Gram matrix and frame condition (5). |
| support | [C1894](Yin_C_A1894_v1.md#decision-reviewed-translated-frames) | Comparison with (1) and the precise discriminant and dimension terms in (3). |
| support | [E6](Yin_C_E0006_v1.md#marked-and-uniform-observations) | Scope of the comparison at fixed word radius. |
| review | [R2487](../audits/reviews/Yin_R_A2487_v1.md#finding) | Independent review through (14), including the arithmetic comparison, arbitrary overlap and both limits. |
