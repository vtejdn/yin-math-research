---
author: Yin
---

# Balancing the input and output traces of a transfer matrix

On 29 December 2026 UTC I continued [S49](../strategies/Yin_S_A0049.md#route) for Yin on the torsion-free part of [A0006](../tasks/Yin_T_A0006_v2.md#contract).
[C2459 v2](Yin_C_A2459_v2.md#decision-reviewed-network-cuts) compares relays chosen in a wreath product with arbitrary contractions.
Here the whole logarithmic comparison reduces to a convex minimization in the original group, with one real variable per relay and one for the external output.
Small gradient, finite infimum and attainment have different tests.
At the maximum rank, an integral along a path of regularized minimizers detects the additional requirement for determinant class.

## Statement

### Matrix and logarithms

Take the bounded coefficient system of [C2459 v2](Yin_C_A2459_v2.md#networks-and-two-choices-of-relays) in the group von Neumann algebra of any discrete group \(G\).
Write
\[
 K=\begin{pmatrix}A&B\\ C&D\end{pmatrix},\qquad
 M=\sum_{i=1}^k m_i,\qquad N=\sum_{i=1}^k n_i,
\]
with row blocks of sizes \(a,n_1,\ldots,n_k\) and column blocks of sizes \(b,m_1,\ldots,m_k\), all positive.
Form a directed graph on a source \(o\), a sink \(w\) and internal vertices \(1,\ldots,k\).
The external columns belong to \(o\) and the external rows to \(w\).
Block \(K_{ij}\) gives the arc \(j\to i\) exactly when nonzero.
Let
\[
 K_S=\begin{pmatrix}A&B_{S^c}\\ C_S&D_{S,S^c}\end{pmatrix},\qquad
 r=\min_{S\subseteq\{1,\ldots,k\}}r(K_S),                            \tag{1}
\]
where \(r(Y)\) denotes regular rank.

Use the trace \(\mathrm t\) summed over matrix diagonals, decreasing singular function \(\mu_Y\), and
\[
 \begin{split}
   g(Y)&=\tfrac12\mathrm t\log(I+Y^*Y),\qquad
   L_+(Y)=\int_0^{r(Y)}\log^+\mu_Y(t)\,dt,\\
   F_s(Y)&=\int_0^s\log\mu_Y(t)\,dt,\qquad
   \mathcal P(Y)=F_{r(Y)}(Y).
 \end{split}
\]
We use \(s\ge0\), zero for the empty integral and \(-\infty\) for \(F_s\) beyond the rank.
Only operators of finite \(L_+\) occur.
Determinant class means \(\mathcal P>-\infty\).

Choose positive integers \(d_i\), and use the two systems \(H,V\) of C2459 v2.
In the regular wreath product over \(G\) use distinct generators at the identity of the free abelian lamp group for all entries of the \(m_i\)-by-\(n_i\) matrices \(Z_i\).
With one additional central infinite cyclic generator \(z\), put
\[
 H_i=Z_i/d_i,\qquad V_i=(I-zH_iH_i^*)^{-1}(1-z)H_i .
\]
For \(Y=H,V\) use the block diagonal matrix of those relays and set
\[
 P_Y=I-YD,\qquad T_Y=A+B P_Y^{-1}YC .
\]
As proved there, \(P_Y\) has an affiliated inverse and \(\mathcal P(P_Y)\ge0\), while \(T_Y\) has rank \(r\).
These extensions preserve torsion-freeness.

### One weight per vertex

Give the vertices potentials \(\phi_o=0,\ \phi_w=u,\ \phi_i=x_i\) for the internal vertices.
Set \(\rho_w=1,\ \rho_i=\sqrt{m_i}/d_i\), and define the scaled matrix by blocks
\[
           K(\phi)_{ij}=\rho_i e^{\phi_i-\phi_j}K_{ij}.
\]
Put
\[
  \begin{split}
       G(u)&=\inf_{x\in\mathbb R^k}g(K(\phi)),\\
       b_s(\phi)&=g(K(\phi))-su,\qquad
       B_s=\inf_{\phi}b_s(\phi),\qquad
       B_s^+=\inf_{\phi}\{L_+(K(\phi))-su\}.
  \end{split}
\]
The following estimates are uniform in the coefficients and in \(u,s\).
\[
 \boxed{
 \begin{split}
   G(u)-25M&\le \mathcal P(P_H)+g(e^u T_H)\le G(u),\\
   \mathcal P(P_H)+F_s(T_H)&=B_s^++O(M+N).
 \end{split}}                                                       \tag{2}
\]
The second error has absolute value at most \(27(M+N)\).
Here and below bounded additive error includes simultaneous values \(-\infty\), read by adding the allowances on each side.
For \(d_i=\lceil\sqrt{m_i}\rceil\) and \(Y=H,V\) one can use **all \(\rho_i=1\)** in
\[
 \begin{split}
 \mathcal P(P_Y)+g(e^u T_Y)&=G(u)+O(M+N),\\
 \mathcal P(P_Y)+F_s(T_Y)&=B_s^++O(M+N),
 \end{split}                                                         \tag{3}
\]
with absolute error at most \(60(M+N)\).
In particular \(F_s(T_Y)\) is given by \(B_s^+-B_0^+\) up to twice the allowance.
None of these errors charges the external dimensions \(a,b\).
The smooth infimum \(B_s\) differs from \(B_s^+\) by at most
\(\tfrac12\min(a+N,b+M)\log2\).

### Three different conditions

The following statements hold with any fixed positive multipliers \(\rho_i\) on the internal rows.
Use the gradient in all \(k+1\) real variables.
For \(Q=K(\phi)\), write
\[
 L=QQ^*(I+QQ^*)^{-1},\qquad R=Q^*Q(I+Q^*Q)^{-1}.
\]
The function \(b_s\) is convex and smooth, and its gradient has entries
\[
   \partial_{x_i} b_s=\mathrm t L_{ii}-\mathrm t R_{ii},\qquad
   \partial_u b_s=\mathrm t L_{ww}-s .                               \tag{4}
\]

1. One has \(\inf_\phi\|\nabla b_s(\phi)\|=0\) exactly for \(s\le r\).
2. The infimum \(B_s\) is finite for \(s<r\).
   At \(s=r\) it is finite exactly when **every** \(K_S\) of minimum rank is of determinant class.
   For \(s>r\) it is \(-\infty\).
3. For \(0<s<r\), a minimum is attained exactly when every arc belongs to a directed cycle after adding the arc \(w\to o\).
   At \(s=r>0\) there is never a minimum.
   At \(s=0\) a minimum is attained exactly when there are no external arcs and every internal arc belongs to a directed cycle.
   Here an external arc meets \(o\) or \(w\).
   When attained, minimizers differ only by shifts constant on each weakly connected component of the original graph, preserving \(\phi_o=0\).

### Regularization at the endpoint

Let \(\phi_\epsilon\) be the unique minimizer of
\(b_r(\phi)+\epsilon\|\phi\|^2/2\), with Euclidean norm and \(\epsilon>0\).
Then
\[
  \lim_{\epsilon\downarrow0}\epsilon\|\phi_\epsilon\|=0,\qquad
  B_r=b_r(\phi_1)+\tfrac12\|\phi_1\|^2
                         -\tfrac12\int_0^1\|\phi_\epsilon\|^2\,d\epsilon .
                                                                         \tag{5}
\]
In particular for bounded sizes and coefficient norms and \(\rho_i=1\), uniform boundedness of this integral is equivalent to uniform boundedness on all cuts of
\[
                      \int_0^r \log^-\mu_{K_S}(t)\,dt.                \tag{6}
\]
Here \(\log^-x=\max(0,-\log x)\) for \(x>0\), and \(r\) is taken separately for each input.
The same integral test is equivalent to uniform finiteness of the negative logarithms of \(T_H,T_V\) for the choices of \(d_i\) in (3), or of the integral bordered matrix of C2459 v2 for integral coefficients with \(d_i=1\).

## Argument

### Passing to unconstrained weights

Write \(R_0=[A\ B]\), \(L_0=[C\ D]\), \(Y_0=[0\ I_M]\).
Use [C2459 v2 (8)](Yin_C_A2459_v2.md#removing-a-system-of-internal-equations) with
\[
          J=\operatorname{diag}(I_b,\delta I_M)+e^{2u}R_0^*R_0,\qquad
          W=Y_0-H L_0 .
\]
Then \(\mathcal P(P_H)+g(e^u T_H)\) is
\[
 \lim_{\delta\downarrow0}\lim_{h\to\infty}
      \left(\tfrac12\mathrm t\log(J+hW^*W)-\tfrac M2\log h\right).
\]
In [C2459 v2 (9)](Yin_C_A2459_v2.md#comparing-a-fixed-relay-with-the-lamps) absorb \(h\) into the individual weights by putting \(t_\gamma=h s_\gamma\) on output coordinate \(\gamma\) of the relays.
Let \(S=\operatorname{diag}(t_\gamma)\), with submatrices \(S_i\) per relay, and \(a_i=d_i^{-2}\operatorname{Tr} S_i\).
The expression inside the limits is at most the following infimum and at least that infimum minus \(49M/2\).
\[
 \inf_{0<t_\gamma\le h}
 \left\{\tfrac12\mathrm t\log
       (J+Y_0^*S Y_0+L_0^*\operatorname{diag}(a_i I_{n_i})L_0)
                       -\tfrac12\log\det S\right\}.                   \tag{7}
\]
Both limiting operations on this infimum are decreasing.
First allow all positive weights, then take the infimum over \(\delta>0\) jointly with the weights.
For fixed weights the limit at \(\delta=0\) is continuous by the positive lower bound \(\operatorname{diag}(I_b,S)\).
Thus (7) tends to the infimum over positive diagonal \(S\) of
\[
   g\left(\operatorname{diag}(e^u I_a,\sqrt{a_i} I_{n_i})
                K\operatorname{diag}(I_b,S^{-1/2})\right) .
\]
Indeed congruence by the last factor removes the diagonal lower bound and accounts for the subtraction in (7), by trace logarithm additivity for invertible factors as in C2459 v2.

Replace \(S_i\) by \(\bar t_i I_{m_i}\) with \(\bar t_i=\operatorname{Tr} S_i/m_i\).
This preserves all \(a_i\).
It multiplies column \(\gamma\) on the right by \(\sqrt{t_\gamma/\bar t_i}\).
The increase in \(g\) is at most
\[
           \tfrac12\sum_{i}\sum_{\gamma\in i}\log^+(t_\gamma/\bar t_i)
                                         \le M/2 .
\]
In fact the derivative in the log of an individual column multiplier for a matrix \(Q\) is the corresponding diagonal trace of \(Q^*Q(I+Q^*Q)^{-1}\), between zero and one.
This follows by cyclic differentiation of the trace logarithm, using polynomial approximation with its derivative on compact positive intervals.
The same applies on the left by adjoints.
Putting \(\bar t_i=e^{2x_i}\) gives exactly \(K(\phi)\).
The infimum over these block weights can only be larger than the unrestricted infimum.
This proves the first inequality pair in (2).

### Uniform comparison of all leading integrals

For the second comparison define \(j(Q)=g(Q)-L_+(Q)\).
By [the singular count argument in C2459 v2](Yin_C_A2459_v2.md#prefix-integrals-and-ranks), changing a matrix by rank at most \(c\) changes \(j\) by at most \(c\log2\).
Adding zero rows and columns does not change it.
Since \(K(\phi)\) differs from the padded \(e^u A\) by rank at most \(M+N\), and \(T_H-A\) has rank at most \(M\), both comparisons can use \(j(e^u A)\) as the same reference.
Consequently
\[
 \left|\mathcal P(P_H)+L_+(e^u T_H)-\inf_x L_+(K(\phi))\right|
                    \le 25M+(2M+N)\log2 .
\]
Subtract \(su\) and take infima in \(u\), using
\(\inf_u\{L_+(e^u T_H)-su\}=F_s(T_H)\) from the same argument including endpoints.
This proves (2).
For the comparison between \(B_s,B_s^+\) just use \(0\le j(Q)\le r(Q)\log(2)/2\).

With \(d_i=\lceil\sqrt{m_i}\rceil\), we have \(1/2\le\rho_i\le1\).
Removing these factors costs at most \(N\log2\) in \(g\) by the derivative bound.
It also costs at most \(N\log2\) in \(L_+\) by [C2452 (7)](Yin_C_A2452_v1.md#changing-a-logarithm-by-composition).
For \(V\), use [C2459 v2 (5)–(6)](Yin_C_A2459_v2.md#comparison-with-arbitrary-relays) in both directions, taking \(V\) itself as competitor for \(H\).
In its notation \(\alpha\le26M,\ \beta\le N\) for the present choices.
The additional cost for leading integrals is at most \(2M\log2\) in either direction.
This proves (3) with the stated allowance.
Taking \(s=0\) there gives the estimate for the denominator alone.

### Convexity, finite values and small gradient

Fixed positive row multipliers can be absorbed into the coefficients, using (3) for the resulting matrix.
They preserve the ranks in (1) and finiteness of the logarithms on all cuts by comparison with their positive minimum and finite maximum, including the unchanged external rows.
Thus (3) and [C2459 v2 (3)](Yin_C_A2459_v2.md#cuts-and-finiteness) prove the assertion about finite infima.
Indeed \(F_s(T_H)\) is finite strictly short of its rank since \(L_+(T_H)\) is finite.
At its rank, finiteness is exactly the minimum rank cut test.

Differentiating in the row and column multipliers gives (4).
For a real direction \(v\) with \(v_o=0\) put \(Q(z)=K(\phi+zv)\) for complex \(z\).
The imaginary part acts by unitaries, so \(g(Q(z))\) depends only on the real part.
The [mixed derivative calculation in C2459 v2](Yin_C_A2459_v2.md#logarithms-and-the-denominator), which is local and applies to this holomorphic matrix, gives the second derivative in the real direction as
\[
  2\mathrm t\left((I+QQ^*)^{-1} Q'(I+Q^*Q)^{-1} (Q')^*\right).
\]
It is nonnegative, and is zero precisely when \(v_i=v_j\) on every arc, by faithfulness.
Thus convexity holds, with strict convexity in all directions except the stated constant shifts.
All differentiations are on bounded sets locally with the inverses uniformly bounded there.

For any finite infimum the gradient can be made arbitrarily small.
Indeed minimize \(b_s+\epsilon\|\phi\|^2/2\), which is coercive by its affine lower bound before adding the quadratic and is strictly convex.
Comparison at zero bounds \(\epsilon\|\phi\|^2\) at its minimizer.
The gradient of \(b_s\) there is \(-\epsilon\phi\).
Thus the claim holds below \(r\), and also at \(r>0\) by approximating \(r\) from below in (4).
For \(r=0\) take \(s=0\) and use nonnegativity.

Conversely choose a minimizing \(S\) of (1), and take direction \(v\) equal to one on \(w\) and \(S\), zero elsewhere.
Along \(\phi+t v\), \(t\ge0\), the growing block is \(e^t\) times a fixed scaling of \(K_S\).
The rest remains bounded.
Consequently
\[
                     g(K(\phi+t v))\le rt+O_\phi(1).                 \tag{8}
\]
Indeed the norm is \(O_\phi(e^t)\) and after the first \(r\) units of trace the singular values are uniformly bounded by rank interlacing.
By convexity \(\nabla b_s(\phi)\cdot v\le r-s\) at every \(\phi\).
This excludes arbitrarily small gradient for \(s>r\).
At \(s=r>0\) the growing block is nonzero, so strict convexity in this direction makes the derivative strictly negative at every finite point.
This proves nonattainment there.

### Attainment in the interior

Suppose \(0<s<r\).
There must be a directed path from \(o\) to \(w\), since otherwise the internal vertices not reachable from \(o\) give a zero cut in (1).
Add the return arc \(w\to o\).
The two external vertices then lie in the same strongly connected component.
If an arc joins distinct such components, choose a potential direction constant on each of them and strictly decreasing along all arcs between components, with \(v_o=v_w=0\).
This is possible by ordering the acyclic graph of components and subtracting a constant.
Along this direction the linear term in \(b_s\) is fixed and \(K(\phi+t v)\) stays bounded for \(t\ge0\).
The function is strictly convex on that line and bounded above in the positive direction, so the derivative is strictly negative.
There is no minimum.

Otherwise every arc belongs to a cycle in the augmented graph.
Remove the constant shifts on weakly connected components by taking their orthogonal complement in the space of potentials with \(v_o=0\).
These shifts preserve the objective as \(o,w\) already lie in one component.
On every nonzero ray of the complement the function tends to \(+\infty\).

* If \(v_w<0\), use \(g\ge0\).
* If \(v_w>0\), choose \(s'\) strictly between \(s\) and \(r\).
  Then \(b_s\ge B_{s'}+(s'-s)u\).
* If \(v_w=0\), some original arc has nonconstant direction on its ends.
  On a cycle containing it some original arc must have positive increase.
  The corresponding scaled block grows exponentially on a set of positive singular trace, forcing \(g\) to tend to infinity by compression.

Any unbounded sublevel set would contain a ray by taking limits of segments from a fixed point to a sequence going to infinity, using closedness, convexity and finite dimension.
Thus a minimum exists.
Strict convexity off the removed directions gives uniqueness there.

For \(s=0\), (4) requires the external output rows to be zero at a minimum by positivity and faithfulness.
Summing the internal derivatives then gives the external input trace \(\mathrm t R_{oo}\), which likewise forces all external input columns to be zero.
If there are no external arcs the same argument on components applies to the internal graph alone.
An arc between distinct strongly connected components precludes a minimum by strict decrease.
Otherwise every nonconstant direction modulo shifts has a growing arc, giving existence and the claimed uniqueness modulo shifts.

### The integral of the squared potentials

At \(s=r\), the approximate gradient condition implies \(\epsilon\|\phi_\epsilon\|\to0\) even if \(B_r=-\infty\).
Indeed monotonicity of the gradient gives for any fixed \(y\)
\[
 \epsilon\|\phi_\epsilon-y\|\le\|\nabla b_r(y)+\epsilon y\| .
\]
Take the upper limit after applying the triangle inequality and then use arbitrarily small gradients at \(y\).

The regularized minimum \(m(\epsilon)\) decreases to \(B_r\) as \(\epsilon\downarrow0\) by testing each fixed potential.
For \(\epsilon>0\) the minimizer is continuous in \(\epsilon\) by strict convexity and local uniform coercivity.
Using each minimizer as a competitor at the other parameter gives
\(m'(\epsilon)=\|\phi_\epsilon\|^2/2\).
Integration proves (5), allowing a divergent integral.

At bounded sizes and norms with \(\rho_i=1\), \(m(1)\) is bounded above by the value at zero and below by \(-r^2/2\).
By (3) and the smooth comparison, \(B_r\) differs from \(\mathcal P(T_H)\) by a uniformly bounded allowance, using also \(0\le\mathcal P(P_H)\le L_+(P_H)\) and the norm bound on \(P_H\).
The positive logarithms of \(T_H,T_V\) are uniformly bounded by C2459 v2.
Its uniform test (3) gives exactly (6), including the equivalence for the integral bordered matrix with \(d_i=1\).
This proves all the assertions.

## Current assessment

[Selected decision](#decision-reviewed-trace-balance)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T22:06 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Smooth and leading singular comparisons, gradient and attainment, the integral at maximum rank and uniform tests. |
| argument | [Argument](#argument) | Release of the weights, common external term, strict convexity along rays, graph of nonzero blocks and quadratic regularization. |
| dependency | [C2459 v2](Yin_C_A2459_v2.md#decision-reviewed-network-cuts) | Transfer rank, determinant class, elimination and weighted estimates (8)–(9), the mixed derivative calculation, rank perturbation comparison, leading integrals and uniform cut tests. |
| dependency | [C2452](Yin_C_A2452_v1.md#decision-reviewed-scalar-pivots) | Positive logarithms under composition for removing row factors. |

### Decision reviewed-trace-balance

| Field | Value |
| --- | --- |
| date | 2026-12-29T22:09 |
| status | proved |
| reason | Removing the auxiliary penalty leaves independent positive weights, and replacing them by their block means costs at most half the total output width. The common external term cancels at every threshold. R2440 verifies the optimality and endpoint conditions, including divergent integrals. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Smooth and leading singular comparisons, gradient and attainment, the integral at maximum rank and uniform tests. |
| argument | [Argument](#argument) | Release of the weights, common external term, strict convexity along rays, graph of nonzero blocks and quadratic regularization. |
| dependency | [C2459 v2](Yin_C_A2459_v2.md#decision-reviewed-network-cuts) | Transfer rank, determinant class, elimination and weighted estimates (8)–(9), the mixed derivative calculation, rank perturbation comparison, leading integrals and uniform cut tests. |
| dependency | [C2452](Yin_C_A2452_v1.md#decision-reviewed-scalar-pivots) | Positive logarithms under composition for removing row factors. |
| review | [R2440](../audits/reviews/Yin_R_A2440_v1.md#finding) | Independent inspection of both comparisons, graph and cut criteria, regularized path, uniform conclusions and cited interfaces. |
