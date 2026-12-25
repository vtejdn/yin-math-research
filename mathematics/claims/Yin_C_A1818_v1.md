---
author: Yin
---

# Sharp resolvent bounds for free Haar pencils with a positive direction

A positive direction in a list of selfadjoint coefficients can replace positivity of the individual coefficients.
When the direction dominates the identity, the small singular mass is at most linear in the threshold.
At each positive scale an explicit sharp bound for the trace of the resolvent depends only on the sum of the coefficient ranks.
The equality examples include projections with scalar sum, even when they do not commute.
An injective direction with no spectral gap also gives a determinant estimate.

I derived the estimates on 25 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
They complement [the positive coefficient formula of C1817](Yin_C_A1817_v1.md#statement) using a direct calculation on the tree as in [C1743](Yin_C_A1743_v1.md#diagonal-and-neighboring-entries).
No dimension condition on the coefficient algebra is needed.

## Statement

Let \((M,\tau)\) be a von Neumann algebra with a faithful normal tracial state.
Let \(a_1,\ldots,a_d\in M\), \(d\ge1\), be a list invariant under adjoints up to permutation and phases.
Thus \(a_i^*=\omega_i a_{\pi(i)}\) with \(|\omega_i|=1\) and \(\pi\) a permutation.
This includes selfadjoint lists.
Use the product state with the free group trace, still written \(\tau\), and set
\[
  H=\sum_i a_i\otimes u_i,\qquad
  k=\sum_i \tau(\mathbf1_{(0,\infty)}(|a_i|)),\qquad
  S=\operatorname{Re}\sum_i z_i a_i,\quad |z_i|\le1 ,
\]
where the \(u_i\) are the regular free generators and \(z_i\) are scalars.
Suppose \(S\) is positive and injective.
Write \(\ell=\tau\log\) including zero at \(-\infty\).

Then \(H\) is injective, \(k\ge1\), and for all \(s>0\)
\[
 \begin{split}
   \tau\mathbf1_{[0,s]}(|H|)
      &\le 2s\,\tau\left(s(s^2 I+H^* H)^{-1}\right)
                    \le 2\tau\min(I,ds S^{-1}/2),                         \tag{1}\\
   \ell(|H|)&\ge \ell(S)-\frac{k}{2}h(1/k),\qquad
                  h(x)=-x\log x-(1-x)\log(1-x).                          \tag{2}
 \end{split}
\]
Use continuous endpoint values in \(h\) and spectral calculus in (1).
In particular power estimates for \(S\) of exponent less than one transfer with the same exponent, and any finite positive logarithmic moment at zero transfers as well.

If \(S\ge I\), there is the sharper estimate
\[
  \boxed{\quad \tau\left(s(s^2 I+H^*H)^{-1}\right)
       \le g_k(s)=
       \frac{(2-k)s+\sqrt{k^2s^2+4(k-1)}}{2(1+s^2)} .\quad}                \tag{3}
\]
Thus \(\tau\mathbf1_{[0,s]}(|H|)\le k s\).
With \(p=(1-sg_k(s))/k\),
\[
     \tfrac12\ell(s^2 I+H^*H)
                \ge -\log g_k(s)+\tfrac k2\log(1-p).                    \tag{4}
\]
Equalities hold in (2)–(4) if \(a_i=e_i/k\) for any projections \(e_i\) with \(\sum_i e_i=kI\) and \(z_i=1\).
In particular this gives sharpness for every positive integer \(k\) and also, for example, for \(k=3/2\) by using the three lines in the plane at angles \(0,\pi/3,2\pi/3\).
The linear order of the mass estimate is necessary already for \(k=2\), since \((u_1+u_2)/2\) has singular law \(|1+z|/2\) for uniform \(z\) on the circle.

## Argument

### One identity per edge type

Use the selfadjoint operator
\[
           D=\begin{pmatrix}0&H\\H^*&0\end{pmatrix}
\]
and its inverse problem at \(sI+iD\).
In the two copies of the free group the edges of type \(i\) join a right site \(w\) to the left site \(u_i w\), carrying \(a_i\) from right to left and \(a_i^*\) in reverse.
The underlying graph is a union of trees since a nonbacktracking walk gives a reduced word.
Right translations identify the rooted trees on each side.

Write \(G,V\) for the left and right root diagonal entries of the inverse.
They are the expectations onto \(M\) of \(s(s^2 I+HH^*)^{-1}\) and \(s(s^2 I+H^*H)^{-1}\), by the two by two inverse formula.
In fact \(G=V\).
The adjoint list condition gives the same law over \(M\) for \(H,H^*\) by permutation, inversion and phase changes of the free generators, all preserving the group trace by the reduced word rule.
All root entries, also on subtrees, belong to \(M\) by norm approximation of the inverse by polynomials in the selfadjoint adjacency.
They are positive boundedly invertible, since on either side the root compression of \(D(s^2 I+D^2)^{-1}\) vanishes by bipartiteness, and \(s(s^2 I+D^2)^{-1}\ge s(s^2+\|D\|^2)^{-1}I\).
The argument applies equally to each deleted tree.

Let \(L_i^{-1},R_i^{-1}\) be the left and right root entries on cutting the incident edge of type \(i\).
Schur complementation gives
\[
  \begin{split}
      G^{-1}&=sI+\sum_j a_j R_j^{-1}a_j^*
                  =L_i+a_i R_i^{-1}a_i^*,\\
      V^{-1}&=sI+\sum_j a_j^* L_j^{-1}a_j
                  =R_i+a_i^* L_i^{-1}a_i .
  \end{split}                                                         \tag{5}
\]
Indeed the other branches are disjoint after removing a root and each pair of off-diagonal entries contains the imaginary unit twice.
In particular \(L_i,R_i\ge sI\).
For
\[
             P_i=G^{1/2}a_i R_i^{-1}a_i^* G^{1/2}
\]
we have \(0\le P_i<I\) and its support has trace equal to the rank of \(a_i\), since the extra factors are invertible.
Moreover
\[
  \sum_i P_i=I-sG,\qquad
  P_i-P_i^2=G^{1/2}a_i V a_i^*G^{1/2}
                      =(G^{1/2}a_iG^{1/2})(G^{1/2}a_iG^{1/2})^*.       \tag{6}
\]
Here \(V=R_i^{-1}-R_i^{-1}a_i^*G a_i R_i^{-1}\) follows by the inverse formula in (5).

### The two comparisons

Write \(g=\tau G\).
Since \(P_i-P_i^2\le I/4\), (6) gives
\[
          G^{1/2} S G^{1/2}\le(d/2)I,\qquad G\le s^{-1}I .
\]
Hence \(G^{-1}\ge (2/d) S\), so
\(sg\le\tau\min(I,ds S^{-1}/2)\).
For clarity, the spectral mass of \(G^{-1}\) below any threshold is no larger than that for \(2S/d\), by intersection with the opposite spectral subspace.
Integrate the bounded decreasing function \(v\mapsto\min(1,s/v)\).
The first inequality of (1) is the scalar comparison at singular values at most \(s\).
The right side tends to zero as \(s\downarrow0\), proving injectivity.
Rank subadditivity now gives \(k\ge1\).
The moment assertions follow since \(\tau\min(I,ds S^{-1}/2)\) is the probability of \(v w\le ds/2\) for independent \(v\) with the law of \(S\) and \(w\) uniform on \((0,1)\).
Use \(\mathbb E w^{-\alpha}<\infty\) for \(0<\alpha<1\) for the power bound, or integrate the tail using the finite moments of \(-\log w\).

On taking traces in (6) we also have
\[
  \tau(GS)\le\sum_i\tau\sqrt{P_i-P_i^2}
                      \le \sqrt{(1-sg)(k-1+sg)}.                     \tag{7}
\]
Indeed the absolute trace of each scaled coefficient is bounded by the trace of its absolute value by polar decomposition.
Then apply Cauchy–Schwarz to the square roots of \(P_i\) and of its complement inside its support, summing over \(i\).
If \(S\ge I\) the left side dominates \(g\).
Solving this quadratic inequality gives (3), since \(g_k(s)\) is the positive root of
\[
                g_k(s)^2=(1-sg_k(s))(k-1+sg_k(s)).
\]
In particular \(g_k(s)\le k/2\) as the two factors sum to \(k\).
This gives the linear bound.

### Integrating the sharp comparison

Let \(J_k(s)\) be the right side of (4).
We have
\[
      0<p<1/k,\qquad
      g_k(s)=k\sqrt{p(1-p)},\qquad s=\frac{1-kp}{k\sqrt{p(1-p)}} .
\]
Indeed \(0<sg_k(s)<1\) follows from the quadratic equation and strict positivity.
Consequently \(J_k'(s)=g_k(s)\) by differentiation,
\(J_k(s)-\log s\to0\) at infinity and \(J_k(s)\to-kh(1/k)/2\) at zero.
For \(k=1\) this also follows from \(J_1(s)=\tfrac12\log(1+s^2)\).
The derivative of the left side of (4) is \(g\) by spectral calculus, and that side has the same asymptote at infinity.
This proves (4) for \(S\ge I\).

For (2) assume \(\ell(S)>-\infty\), the other case being immediate.
For \(0<\delta\le1\) put \(W=(S+\delta I)^{-1/2}\) and use new coefficients \(W a_i W\).
They preserve the adjoint condition and ranks, and their direction is \(S_\delta=S(S+\delta I)^{-1}\).
Write \(H_\delta=W H W\) suppressing tensor identities, and \(G_\delta,g_\delta\) for the corresponding quantities at \(s\).
As \(G_\delta\le s^{-1}I\),
\[
         0\le g_\delta-\tau(G_\delta S_\delta)
                             \le s^{-1}\tau(I-S_\delta)\longrightarrow0 .
\]
Every limit point of \(g_\delta\) as \(\delta\downarrow0\) thus satisfies the same quadratic inequality by (7), giving \(\limsup g_\delta(s)\le g_k(s)\).

For each \(b>0\) the functions \(g_\delta(s)\) are dominated on \((0,b)\) by the integrable function
\[
           s^{-1}\tau\min(I,(ds/2)(I+S^{-1})) .
\]
This follows from (1), since \(S_\delta^{-1}=I+\delta S^{-1}\).
Integrability follows from the scalar integral
\(\int_0^b \min(1,sx)\,ds/s\le1+\log^+(bx)\) and the assumption on \(S\).
Integrating down from \(b\), using \(\frac12\ell(b^2 I+H_\delta^*H_\delta)\ge\log b\), therefore yields
\[
      \liminf_{\delta\downarrow0}\ell(|H_\delta|)
              \ge\log b-\int_0^b g_k(s)\,ds .
\]
Here one may apply the reverse Fatou inequality on any sequence tending to zero.
By [bounded multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) the left side equals \(\ell(|H|)-\ell(S)\), since \(\ell(S+\delta I)\downarrow\ell(S)\).
Letting \(b\to\infty\) gives (2).

### Attaining the bounds

For the indicated projections and coefficients, the solution in (5) is
\[
          G=V=g_k(s)I,\qquad L_i=R_i=g_k(s)^{-1}(I-p e_i).
\]
Indeed \(a_i R_i^{-1}a_i^*=p e_i/g_k(s)\) by \(g_k(s)^2=k^2 p(1-p)\).
The sum and both equations follow from \(\sum e_i=kI\).
These equations for the deleted entries have at most one positive invertible solution.
In fact each \(L_i\) is \(sI\) plus the sum of contributions using \(R_j^{-1}\) for \(j\ne i\), and similarly on the other side.
If two lists bound each other in order up to the least simultaneous factor \(\lambda>1\), inversion preserves that pair of comparisons.
The equations then improve each bound from \(\lambda\) times the opposite entry by subtracting \((\lambda-1)sI\).
All entries are bounded and there are finitely many, so a smaller factor works, a contradiction.
This proves (3) with equality, hence also the two integrated equalities since \(S=I\).
For the three lines the sum of the three real orthogonal projections is \(3I/2\) by their two by two entries.

## Current assessment

[Selected decision](#decision-reviewed-sharp-resolvent)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T00:56 |
| status | open |
| reason | The trace comparison, determinant integration and equality cases await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Small singular mass, sharp trace resolvent and logarithmic estimates for pencils with adjoint symmetry and an injective positive direction. |
| argument | [Argument](#argument) | Use both root inverses of a weighted tree, their identity on a single edge and normalization at an arbitrary injective positive direction. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Congruence by the regularized direction. |
| support | [C1743](Yin_C_A1743_v1.md#decision-reviewed-edge-quotient) | Tree inverse computation for comparison. |
| support | [C1817](Yin_C_A1817_v1.md#decision-initial) | Related positive coefficient comparison, not used in the proof. |

### Decision reviewed-sharp-resolvent

| Field | Value |
| --- | --- |
| date | 2026-12-25T01:00 |
| status | proved |
| reason | I accept the proof. The two diagonal inverse entries coincide by the adjoint symmetry, so a single projection calculation controls the positive direction. The trace bound integrates after regularizing the direction and is attained by the stated projection lists. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Small singular mass, sharp trace resolvent and logarithmic estimates for pencils with adjoint symmetry and an injective positive direction. |
| argument | [Argument](#argument) | Use both root inverses of a weighted tree, their identity on a single edge and normalization at an arbitrary injective positive direction. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Congruence by the regularized direction. |
| support | [C1743](Yin_C_A1743_v1.md#decision-reviewed-edge-quotient) | Tree inverse computation for comparison. |
| support | [C1817](Yin_C_A1817_v1.md#decision-reviewed-haar-variational) | Related positive coefficient comparison, not used in the proof. |
| review | [R1781](../audits/reviews/Yin_R_A1781_v1.md#finding) | Independent review of the tree equations, support and moment assertions, the sharp resolvent and determinant comparisons and all examples. |
