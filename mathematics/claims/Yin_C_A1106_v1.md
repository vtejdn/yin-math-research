---
author: Yin
---

# One spectral resolution for all weighted rank losses

Given a space of columns, project the rows onto a variable subspace and charge for the rank that remains.
The projections giving the greatest loss at every price form a spectral resolution.
The same spectral law minimizes every convex trace of a positive operator obtained by rescaling the rows.
One iteration recovers the law and the original optimizing projections, even for an inclusion of finite von Neumann algebras with continuous ranges of dimensions.

I developed this result on 21 December 2026 UTC for [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract).
It applies the comparison between metric and exact observations of [A0009](Yin_C_A1078_v1.md#definition) to [twisted columns](Yin_C_A1102_v1.md#statement) and to [incidence matrices](Yin_C_A0981_v1.md#incidence-matrices).
The variation argument comes from [C1102](Yin_C_A1102_v1.md#varying-the-left-multiplier).
For related finite-dimensional optimization compare [the complex subspace problem in C408](Yin_C_A0408_v1.md#statement) and [Hirai and Sakabe on two-sided operator scaling](../audits/literature/HS26b/readme.md#unaudited-discovery-overview), especially Section 4.2.
We give a direct proof here for an action on a projection by one algebra.

## Statement

Let \((M,\tau)\), \((N,\sigma)\) be finite von Neumann algebras with faithful normal finite traces, \(\tau(1)=1\).
Let \(\Phi:M\rightarrow N\) be a normal unital \(*\)-homomorphism with \(\sigma\Phi=r\tau\), \(0<r<\infty\), and let \(T:N\rightarrow M\) be its trace adjoint,
\[
                 \tau(xT(y))=\sigma(\Phi(x)y).
\]
Thus \(T\) is \(r\) times the trace-preserving conditional expectation for the normalized traces, after identifying \(M\) with its image.
Use \(\operatorname{lp}\) and \(\operatorname{rp}\) for the range and initial projections.
Fix a projection \(P\in N\), \(w=\sigma(P)\).
For projections \(p\in M\) and \(t\in\mathbb R\) put
\[
           u(p)=\sigma(\operatorname{lp}(\Phi(p)P)),\qquad
           b(t)=\sup_p\{t\tau(p)-u(p)\}.
\]
For \(a\in M^\times\), the bounded invertible group, set
\[
            P_a=\operatorname{lp}(\Phi(a)P),\qquad X_a=T(P_a).
\]

### Optimal law and optimal projections

There is a unique \(0\le Z\le r\) in \(M\) such that at every \(t\) the smallest and largest maximizing projections are respectively
\[
        \mathbf1_{(-\infty,t)}(Z),\qquad
        \mathbf1_{(-\infty,t]}(Z).
\]
In particular \(\tau Z=w\).
One has
\[
   \boxed{\quad b(t)=\tau((t-Z)_+)=
                 \inf_{a\in M^\times}\tau((t-X_a)_+).\quad}         \tag{1}
\]
For every continuous convex function \(g\) on \([0,r]\),
\[
                     \tau(g(Z))=\inf_{a\in M^\times}\tau(g(X_a)).
                                                                    \tag{2}
\]
The following iteration works for all \(g,t\) simultaneously.

### An iteration with bounded inverses

Choose an integer \(R\ge\max\{1,r\}\) and put
\[
 \begin{gathered}
     a_0=1,\quad s_j=\frac1{2R(j+1)},\quad S_n=\sum_{j<n}s_j,\qquad
     P_j=P_{a_j},\qquad X_j=X_{a_j},\\
                 a_{j+1}=(1-s_j X_j)a_j .
 \end{gathered}                                                     \tag{3}
\]
The \(P_j\) can be computed without \(a_j\) by setting \(W_j=1-s_j\Phi(X_j)\) and taking
\[
        P_{j+1}=W_j P_j(P_j W_j^2 P_j+1-P_j)^{-1} P_j W_j .
\]
The middle inverse has norm at most four.
Then
\[
 \begin{split}
        &\tau(g(X_n))\longrightarrow\tau(g(Z))
                     &&\text{for every continuous }g:[0,r]\rightarrow\mathbb R,\\
        &-\frac{\log|a_n|}{S_n}\longrightarrow Z
                     &&\text{in }L^2(M,\tau).                      \tag{4}
 \end{split}
\]
In (1) the functions of \(t\) for \(X_n\) converge uniformly on the whole line.
In particular the inequalities \(u(p)\ge w\tau(p)\) for every \(p\) are equivalent to \(X_n\rightarrow w\) in trace \(L^2\).
They are also equivalent to \(Z=w\).

### Passing to a larger algebra

Suppose both tracial algebras embed normally with their traces in another such pair, with the same unit in each inclusion.
Assume the larger homomorphism and its trace adjoint agree on the original algebras with \(\Phi,T\), respectively.
Then \(b\) and \(Z\) are unchanged, including the two extreme optimal projections at every price.
This holds in particular in every finite iterated tracial ultrapower.
The following two [applications](#twists-and-incidence-matrices) are included.

* For a twisted column as in C1102 of full initial support the cuts have \(w=1\).
  The infimum ratio \(c_F\) and maximum deficit \(\delta_F\) there are respectively the bottom of the spectrum of \(Z\) and \(\tau((1-Z)_+)\), both computable from cuts in the original algebra.
* For a tracial graph incidence matrix in [C981 (1)](Yin_C_A0981_v1.md#incidence-matrices) with total input width \(B>0\), take the row spaces of the separate vertex matrices as specified below.
  One has \(r=2\) and the original nullity with summed trace is \(B\tau((1-Z)_+)\).
  The two spectral cuts at one recover both extreme families of optimizing edge projections.

## Argument

### The maximizing projections

We use [the trace pairing of C839](Yin_C_A0839_v1.md#gluing-the-tracial-data) and the [finite tracial spectral calculus](../audits/literature/AP18/readme.md#central-spectral-variables).
In particular \(0\le X_a\le r\) and \(\tau(X_a)=w\).
Write
\[
                  u(p)=w-\sigma(P\wedge\Phi(1-p)).
\]
This follows by taking the kernel on \(P\).
The trace of a projection is modular on its lattice, by the dimension formula for the projection of one subspace off another.
Normality of \(\Phi\) preserves the lattice operations.
Meet with \(P\) followed by trace is supermodular, since meets are preserved and the join of the intersections is contained in the intersection with the join.
Thus \(u\) is submodular and for \(p\le q\)
\[
                 0\le u(q)-u(p)\le r\tau(q-p).
\]
Consequently the [maximization argument of C417](Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice) applies.
The loss from the supremum at a finite join is at most the sum of the losses.
Taking decreasing tail joins of trials with summable losses gives a maximizer, using continuity on monotone sequences.
The maximizing projections are closed under finite joins and meets.
Taking a sequence approaching the supremal trace and forming the join gives the largest one.
The smallest is obtained dually.

For \(s<t\) every maximizer at \(s\) lies under every maximizer at \(t\).
Indeed testing their meet at \(s\) and their join at \(t\) improves the sum by at least \(t-s\) times the trace of the part of the former off the meet.
Write \(p_t\) for the largest maximizer.
Monotone continuity now gives \(p_t=\bigwedge_{s>t}p_s\) and identifies \(\bigvee_{s<t}p_s\) as the smallest maximizer.
We have \(p_t=0\) for \(t<0\) and \(p_t=1\) for \(t\ge r\).
Thus the \(p_t\) are the spectral family of the unique \(Z\) in the statement, equivalently \(Z=\int_0^r(1-p_t)\,dt\).

Comparing the two optimizing values yields
\[
           \tau(p_s)\le\frac{b(t)-b(s)}{t-s}\le\tau(p_t).
\]
Summing along partitions of \([0,t]\) for \(t>0\) gives \(b(t)=\int_0^t\tau(p_s)\,ds=\tau((t-Z)_+)\).
For \(t<0\) both sides vanish.
Hence \(\tau Z=w\) by \(t\ge r\), and
\[
                      u(p_t)=\tau(p_t Z).                           \tag{5}
\]

### The same cuts in an ultrapower

We first show directly that a tracial ultrapower cannot increase the optimal value.
This step will give uniform information about small positive singular values without assuming any estimate of a distribution near zero.

Use [the tracial quotient of AP18](../audits/literature/AP18/readme.md#tracial-ultraproducts) with a free ultrafilter on the positive integers.
Denote the first and second ultrapowers by superscripts \(1,2\) in this paragraph.
The homomorphism and trace adjoint act coordinatewise.
They are bounded on trace \(L^2\), and the pairing and trace scaling pass to the quotient.
The homomorphism is normal by trace preservation after normalization.
The projection \(P\) is constant.

For a pair of projections \(p,e\) in the respective algebras consider the conditions
\[
                    e\le P,\qquad \Phi(p)e=0 .
\]
For fixed \(p\), the largest possible \(\sigma(e)\) is \(w-u(p)\).
Every pair of traces of feasible projections in the second ultrapower is exactly realized by some feasible pair in the first.
Indeed projections lift to projection sequences by positive contractive lifts and cutting at \(1/2\), since the distance of \(x\in[0,1]\) to the nearer endpoint is at most \(2x(1-x)\).
Lift twice.
For each \(k\) choose an outer index and then an inner one so the traces are within \(1/k\) of the prescribed ones and both \((1-P)e,\Phi(p)e\) have trace \(L^2\)-norm less than \(1/k\).
This is possible by the iterated ultralimit with finitely many tests.
These choices give the required pair in the first ultrapower.
The two ultrapowers therefore have equal optimal values and equal largest traces of maximizing projections.

Take the largest maximizer \(p=[p_n]\) in the first ultrapower.
Both embeddings into the second, constant in the outer index and constant in the inner index, preserve all the data used in \(u\).
Their images of \(p\) are both largest maximizers by the preceding equality of traces and faithfulness.
Thus
\[
                  \lim_{n\rightarrow\omega}\lim_{m\rightarrow\omega}
                            \|p_n-p_m\|_2^2=0 .
\]
The sequence represents a constant element.
Indeed in the trace Hilbert space take its weak ultralimit \(\xi\).
Expansion of the squared difference gives \(\lim_{n\rightarrow\omega}\|p_n\|_2^2=\|\xi\|_2^2\), hence convergence to \(\xi\) in norm along the ultrafilter.
The original algebra contains this limit because its operator unit ball is closed in trace \(L^2\), as also follows by taking a weak operator cluster point in the trace representation.
It is a projection by the embedding.
This proves the assertion for the largest maximizer and the value for each \(t\), and hence also for the smallest by left limits.

### The convex lower bound on all ranks

Let \(z:(0,1)\rightarrow[0,r]\) be the increasing quantile function of \(Z\), taking \(z(s)=\inf\{t:\tau(p_t)\ge s\}\).
Then \(|\{s:z(s)\le t\}|=\tau(p_t)\).
Put
\[
        l(x)=\int_0^x z(s)\,ds=\sup_t\{tx-b(t)\},\qquad 0\le x\le1.
\]
Indeed \(tx-b(t)\le l(x)\) by the positive-part formula, with equality at \(t=z(x)\) in the interior, and the endpoints use \(0,r\).
Thus \(l\) is continuous, \(l(1)=w\), and \(u(p)\ge l(\tau p)\) both originally and in the ultrapower.

For every \(\eta>0\) there is an \(\epsilon\in(0,1)\) with
\[
             \sigma\mathbf1_{[\epsilon,1]}(P\Phi(p)P)
                                  \ge l(\tau p)-\eta                 \tag{6}
\]
for all \(p\).
Otherwise take a sequence of violating projections for \(\epsilon=1/n\).
In the ultrapower every continuous test on \([0,1]\) valued in \([0,1]\) and vanishing near zero has integral against the compressed law at most \(l(\tau p)-\eta\) for the resulting projection \(p\).
Increasing such tests to the support indicator contradicts the preceding rank bound.

For \(a\in M^\times\), put \(p'=\operatorname{lp}((a^*)^{-1}p)\).
It has trace \(\tau p\) and
\[
          \tau(p' X_a)\le\sigma(\operatorname{lp}(\Phi(p')P_a))=u(p).
                                                                    \tag{7}
\]
For the inequality compress \(\Phi(p')\) by \(P_a\) and use that a positive contraction is bounded by its support.
For the equality, projecting the image of \(\Phi(a)P\) onto \(\Phi(p')\) gives the rank of \(\Phi(p'a)P\).
The initial support of \(p'a\) is \(p\), so this is \(u(p)\).
Consequently
\[
             \tau((t-X_a)_+)\ge t\tau(p')-\tau(p'X_a)\ge t\tau p-u(p).
\]
The lower bound \(b(t)\) follows.
Since the first moments are both \(w\), this also gives
\[
              \tau(X_a^2)-\tau(Z^2)
                 =2\int_0^r\big(\tau((t-X_a)_+)-b(t)\big)\,dt\ge0.   \tag{8}
\]

### Logarithmic variation

If \(P=0\) all conclusions follow directly, so suppose \(P\ne0\).
Use the logarithm in the corner \(PNP\) to define
\[
       B(a)=\tfrac12\sigma\log(P\Phi(a^*a)P),\qquad H_a=\log|a|.
\]
For every \(\eta>0\) we claim
\[
          B(a)\ge-\|Z\|_2\|H_a\|_2-2\eta\|H_a\|-C_\eta w,           \tag{9}
\]
using trace \(L^2\)-norm on \(M\).
Here \(C_\eta=-\tfrac12\log\epsilon\) with (6).
This is the quantile argument in [C1102 (9)–(11)](Yin_C_A1102_v1.md#varying-the-left-multiplier).
In detail let \(D=\|H_a\|,\ x_t=\tau(\mathbf1_{[t,\infty)}(H_a))\).
For \(p=\mathbf1_{[t,\infty)}(H_a)\) use \(P\Phi(a^*a)P\ge e^{2t}P\Phi(p)P\).
The spectral space of \(P\Phi(p)P\) at and above \(\epsilon\) meets the spectral space of the left side strictly below \(e^{2t}\epsilon\) trivially.
Thus (6) gives spectral mass at least \(l(x_t)-\eta\) for half the logarithm at and above \(t-C_\eta\).
Integrating for \(-D\le t\le D\), with half the logarithm bounded below by \(-D\), gives
\[
        B(a)\ge-(D+C_\eta)w+\int_{-D}^D l(x_t)\,dt-2\eta D .
\]
For the decreasing quantile \(y\) of \(H_a\), one has \(|\{s:y(s)\ge t\}|=x_t\).
By the integral formula for \(l\), the middle integral is \(Dw+\int_0^1 z(s)y(s)\,ds\).
This gives (9) by Cauchy–Schwarz.

We recall the bounded variations needed here, with traces as in the statement.
Along \(a(t)=e^{tY}a\) for bounded selfadjoint \(Y\in M\), write \(P(t)=P_{a(t)}\).
Then
\[
 \begin{split}
   \frac{d}{dt}B(a(t))&=\tau(Y T(P(t))),\\
   \frac{d^2}{dt^2}B(a(t))&=
     2\sigma(P(t)\Phi(Y)(1-P(t))\Phi(Y)P(t))\in[0,2w\|Y\|^2],\\
   \frac{d}{dt}\tau H_{a(t)}&=\tau Y,\qquad
   \|H_{a(t)}\|_2\le\|H_a\|_2+t\|Y\|_2\quad(t\ge0).                \tag{10}
 \end{split}
\]
Indeed the proof of [C1102 (12)](Yin_C_A1102_v1.md#varying-the-left-multiplier) uses just cyclicity, the pairing and the range projection formula.
Writing \(L=\Phi(a(t))P\), differentiation of \(P(t)=L(L^*L)^{-1}L^*\) with inverse on \(P\) gives the two off-diagonal parts of \(\Phi(Y)\) relative to \(P(t)\).
The derivative of the trace of the logarithm pairs the inverse with the derivative, by a local power series about a scalar and cyclicity.
The same reasoning gives \(2\tau(Y U H_{a(t)}U^*)\) for the derivative of \(\tau(H_{a(t)}^2)\), with \(U\) the unitary polar factor of \(a(t)\).
Apply Cauchy–Schwarz to the derivative of \((\|H_{a(t)}\|_2^2+\alpha)^{1/2}\) and let \(\alpha\downarrow0\).
These formulas also apply to any projection in \(M\) in place of \(P\) with the identity homomorphism and trace \(\tau\).

### The rational iteration

The projection formula in the statement uses \(1/2\le W_j\le1\), so its inverse estimate follows at once.
All constants in the following norm remainders can depend on \(r,R\).
Put \(Y_j=\log(1-s_j X_j)=-s_j X_j+O(s_j^2)\) in operator norm.
The Taylor estimate is uniform by \(s_j r\le1/2\).
By (10),
\[
 \begin{split}
         B(a_n)&=-\sum_{j<n}s_j\tau(X_j^2)+O(1),\\
         \tau H_{a_n}&=-w S_n+O(1),\qquad \|H_{a_n}\|\le r S_n+O(1),\\
         \|H_{a_n}\|_2&\le\sum_{j<n}s_j\|X_j\|_2+O(1).             \tag{11}
 \end{split}
\]
Use summability of the squares and the product bounds on \(a_n,a_n^{-1}\) for the operator norm.

Moreover the sequence \(m_j=\tau(X_j^2)\) converges.
Writing \(D_j=\Phi(X_j)\), the inverse formula for the projection gives
\[
 P_{j+1}=P_j-s_j\big((1-P_j)D_j P_j+P_j D_j(1-P_j)\big)+O(s_j^2).
\]
Indeed the inverse expands as \(1+2s_jP_jD_jP_j+O(s_j^2)\) by the uniform inverse bound and multiplication.
The pairing therefore gives
\[
             m_{j+1}-m_j=-4s_j\sigma(P_jD_j(1-P_j)D_jP_j)+O(s_j^2).
\]
The positive increments are summable and the sequence is bounded below.
For \(m=\lim m_j\), divide (9) with (11) by \(S_n\rightarrow\infty\), use convergence of the weighted means of \(m_j,\sqrt{m_j}\), and then let \(\eta\downarrow0\).
The result is \(m\le\|Z\|_2\sqrt m\).
Hence \(m=\tau(Z^2)\) by (8).

The nonnegative differences in (8) are uniformly Lipschitz and vanish off \([0,r]\).
Their integrals tend to zero, so they tend uniformly to zero.
This proves (1), and gives convergence of the integrals of all continuous piecewise linear functions by the representation as affine functions plus linear combinations of \((t-x)_+\).
For convex piecewise linear functions these coefficients are nonnegative.
Uniform interpolation on the interval proves (2) and the first assertion of (4).
Also \(u(p)\ge w\tau p\) for all \(p\) means \(b(w)=0\), equivalently \(Z=w\) by the mean.
By the second moments this is equivalent to \(X_n\rightarrow w\) in trace \(L^2\).

### Recovering the projections in the original coordinates

For \(p\in M\) let
\[
             D_p(a)=\tfrac12\tau\log\big(p(a^*a)^{-1}p\big)
\]
in the \(p\)-corner, with zero used for \(p=0\).
This is the function in (10) for the identity inclusion, initial projection \(p\) and multiplier \((a^*)^{-1}\).
Convexity along \(e^{-tH_a}\), using the derivative at zero, gives
\[
                          -\tau(p H_a)\le D_p(a).
\]
In each step of (3) the multiplier \((a_j^*)^{-1}\) changes by left multiplication by \(e^{-Y_j}\).
Using (10) at this multiplier and (7), we obtain
\[
 \begin{split}
    D_p(a_{j+1})-D_p(a_j)
       &= s_j\,\tau\big(X_j\operatorname{lp}((a_j^*)^{-1}p)\big)+O(s_j^2)\\
       &\le s_j u(p)+O(s_j^2),
 \end{split}
\]
uniformly in \(p\).
Thus for \(L_n=-H_{a_n}/S_n\), \(n\ge1\),
\[
          \tau(p L_n)\le u(p)+O(1/S_n),\qquad
          \tau L_n=w+O(1/S_n).
\]
Take \(p=p_t\) and use (5).
Integration against \(dt\) on \([0,r]\) gives
\[
      \liminf_n\tau(ZL_n)\ge\int_0^r \tau((1-p_t)Z)\,dt=\tau(Z^2).
\]
From (11) and the convergence of \(m_j\), \(\limsup_n\|L_n\|_2\le\|Z\|_2\).
Expanding the squared distance proves the second assertion in (4).

The entire iteration uses only the homomorphism, trace adjoint and operations preserved by the given embeddings, including functional calculus on positive invertibles.
In the larger pair the normalized logarithms in (4) are the same, so the resulting operator and both its spectral cuts are unchanged.
This proves the assertion about extensions.
For the ultrapowers, the earlier direct proof of invariance supplied (6) before using the iteration.

### Twists and incidence matrices

For C1102 take \(N=M_r(M)\) with summed trace and \(P=\operatorname{lp}(F)\).
The initial support of \(F\) is one since it has a nonzero division-ring coefficient.
The initial and range support formulas give exactly \(u(p)=u_F(p)\), also for unbounded \(F\).
The trace adjoint is the one in [C1102 (4)](Yin_C_A1102_v1.md#the-exchange-of-the-two-positions).
The value \(c_F\) is the largest \(t\) with \(b(t)=0\), hence the bottom of the spectrum by faithfulness.
The deficit is \(b(1)\).
Both comparisons use the same \(b\) even after iteration of ultrapowers.

For the incidence formula write
\[
        M=\bigoplus_e M_{b_e}(D_e),\qquad
        N=\bigoplus_v M_{d_v}(M_v)
\]
in [the notation of C981](Yin_C_A0981_v1.md#incidence-matrices).
Here \(d_v\) is the sum of input widths at the incidences at \(v\), counting loops twice.
Drop zero sizes.
Use summed traces divided by \(B=\sum b_e\) in both algebras.
Place the two images of each input block on the diagonal at its two incidences, giving \(\Phi\) with \(r=2\).
The trace adjoint sums the two corresponding diagonal compressions after trace-preserving conditional expectation back to the edge.
At each vertex concatenate the incident blocks \(A_e,B_e\) of C981, each at its indicated end, into one row of blocks, and let \(P_v\) be its initial projection.
Take \(P=\bigoplus_v P_v\).
The rank after restricting that row to the incidence projections is the trace of the join of the individual images.
It is also the rank of \(P_v\) times the diagonal restriction, since the row is injective on its initial support as an affiliated map.
Thus \(B(\tau(p)-u(p))\) is precisely the objective in C981 (2).
[C981 (3)](Yin_C_A0981_v1.md#the-two-extreme-optimizers) and (1) prove the formula and identify the optimal families.

In this description a projection onto a row space can itself be obtained from [the solution spaces of C1076](Yin_C_A1076_v1.md#statement) by complementing the kernel.
Once \(P\) and the two maps are given, (3) uses only bounded operations and uniformly bounded inverses for the projections.
No claim of a uniform rate or of membership of the limiting projections in a division closure follows.

## Current assessment

[Selected decision](#decision-reviewed-optimal-law)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T15:24 |
| status | open |
| reason | The law, recovery of both extreme cuts, invariance under extensions and applications await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All finite tracial inclusions, simultaneous convex minima, both iterative limits, both extremizers, extensions, twists and incidence matrices. |
| argument | [Argument](#argument) | Lattice, double ultrapower, uniform cut, trace variation, rational iteration, original coordinates and applications. |
| dependency | [C417](Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Dimension formula and lattice optimization for projection intersections. |
| dependency | [C839](Yin_C_A0839_v1.md#decision-reviewed-reduced-graph-law) | Existence, positivity and trace pairing for the conditional expectation. |
| dependency | [AP18, §5.4](../audits/literature/AP18/readme.md#tracial-ultraproducts) | Tracial quotient, limiting traces and projection lifts by a fixed cut. |
| dependency | [AP18, §§2.2 and 7.2](../audits/literature/AP18/readme.md#central-spectral-variables) | Bounded spectral calculus and polar data in a finite tracial algebra. |
| dependency | [C1102](Yin_C_A1102_v1.md#decision-reviewed-alternating-chains) | Trace adjoint and cuts for unitary twists, quantile bound and bounded variations. |
| dependency | [C981](Yin_C_A0981_v1.md#decision-reviewed-incidence) | Nullity formula in the original edge and vertex algebras. |
| support | [C1076](Yin_C_A1076_v1.md#statement) | Recovery of kernel projections by solution spaces. |
| support | [C1078](Yin_C_A1078_v1.md#definition) | Distinction between rank and quadratic observations. |
| support | [C408](Yin_C_A0408_v1.md#statement) | Comparison to subspace optimization for automorphism actions. |
| support | [HS26b](../audits/literature/HS26b/readme.md#unaudited-discovery-overview) | Finite-dimensional two-sided scaling comparison in Section 4.2 of arXiv v4 only. |

### Decision reviewed-optimal-law

| Field | Value |
| --- | --- |
| date | 2026-12-21T15:30 |
| status | proved |
| reason | One spectral family gives both extreme optimizers and one iteration recovers its law and the operator in the original coordinates. Independent inspection confirms the double ultrapower step, the two limits, extension invariance and both applications. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All finite tracial inclusions, simultaneous convex minima, both iterative limits, both extremizers, extensions, twists and incidence matrices. |
| argument | [Argument](#argument) | Lattice, double ultrapower, uniform cut, trace variation, rational iteration, original coordinates and applications. |
| dependency | [C417](Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Dimension formula and lattice optimization for projection intersections. |
| dependency | [C839](Yin_C_A0839_v1.md#decision-reviewed-reduced-graph-law) | Existence, positivity and trace pairing for the conditional expectation. |
| dependency | [AP18, §5.4](../audits/literature/AP18/readme.md#tracial-ultraproducts) | Tracial quotient, limiting traces and projection lifts by a fixed cut. |
| dependency | [AP18, §§2.2 and 7.2](../audits/literature/AP18/readme.md#central-spectral-variables) | Bounded spectral calculus and polar data in a finite tracial algebra. |
| dependency | [C1102](Yin_C_A1102_v1.md#decision-reviewed-alternating-chains) | Trace adjoint and cuts for unitary twists, quantile bound and bounded variations. |
| dependency | [C981](Yin_C_A0981_v1.md#decision-reviewed-incidence) | Nullity formula in the original edge and vertex algebras. |
| support | [C1076](Yin_C_A1076_v1.md#statement) | Recovery of kernel projections by solution spaces. |
| support | [C1078](Yin_C_A1078_v1.md#definition) | Distinction between rank and quadratic observations. |
| support | [C408](Yin_C_A0408_v1.md#statement) | Comparison to subspace optimization for automorphism actions. |
| support | [HS26b](../audits/literature/HS26b/readme.md#unaudited-discovery-overview) | Finite-dimensional two-sided scaling comparison in Section 4.2 of arXiv v4 only. |
| review | [R1063](../audits/reviews/Yin_R_A1063_v1.md#finding) | All quantifiers and proofs, both applications, and every listed mathematical dependency and comparison. |
