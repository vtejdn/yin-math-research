---
author: Yin
---

# Convergence of projected systems from affine slopes at affiliated tuples

The affine test
\[
                        r(A)={\rm t}((I+A^*A)^{-1})
\]
is bounded at each fixed input width.
Even for unbounded variables it allows both the coefficients of a system and its tracial realization to vary.
We identify the two rank conditions that permit passage to its projected solutions.

## Statement

### Pointwise tests and graphs

Let \(X_j\) and \(X\) be tuples with the same finite number of entries in affiliated algebras of finite von Neumann algebras with faithful normal tracial states, which may all be different.
Use the summed trace \({\rm t}\) on matrix diagonals.
Assume
\[
                     r(L(X_j))\longrightarrow r(L(X))               \tag{1}
\]
for every fixed square affine pencil of every size, in the indicated letters.
Then (1) holds for rectangular pencils and also with pencils \(L_j\) of fixed shape tending coefficientwise to \(L\) on the left.
In particular
\[
             \limsup_j{\rm t}(\pi_{\ker L_j(X_j)})
                              \le {\rm t}(\pi_{\ker L(X)}) .        \tag{2}
\]

Consider the right affiliated columns
\[
           W_j=\{v:\exists w,\ B_j(X_j)v+C_j(X_j)w=0\},              \tag{3}
\]
where the affine matrices tend coefficientwise to \(B,C\).
Define \(W\) by the limiting data.
Suppose the ranks of both
\[
                            [B_j(X_j)\ \ C_j(X_j)],\quad C_j(X_j)
\]
tend to the corresponding ranks at the limit.
Then the entries of the orthogonal projections onto \(W_j\) converge jointly in star moments to the entries at \(W\), simultaneously for any finite list of systems satisfying these assumptions.

In particular let
\[
             A_j=U_j D_j(X_j)^\dagger V_j,\qquad
             A=U D(X)^{-1} V,                                     \tag{4}
\]
where the constant matrices \(U_j,V_j\) and the square affine pencils \(D_j\) tend coefficientwise to the indicated limits and \(D(X)\) is invertible in the affiliated ring.
Here \(\dagger\) is the inverse between the supports extended by zero.
Then the graph projections of \(A_j\) have joint moment convergence as above, also in finite lists.
One may change \(A_j\) by a matrix of rank \(o(1)\) with these traces.
In particular \(r(A_j)\to r(A)\).

Condition (1) is equivalent to joint moment convergence of the entries of the graph projections of the individual letters.
For uniformly bounded tuples, including \(X\), it is also equivalent to ordinary joint star moment convergence.

## Argument

### Perturbations of graphs

Use the [support and graph identities of C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) throughout.
If two matrices with input width \(b\) differ by rank at most \(\delta\), their graph submodules have intersection of dimension at least \(b-\delta\) by taking common inputs in the kernel of the difference.
Thus the two graph projections differ by rank at most \(2\delta\), using the dimension of their sum minus that of their intersection.
Here dimension is the trace of the corresponding range projection.
The dimension formula follows by adding the two submodules, whose sum map on their direct sum has kernel isomorphic to the intersection.
These operations use direct summands over the affiliated ring.
The two projections have norm at most one, so differences of their fixed entry moments are \(O(\delta)\) by the trace norm estimate and telescoping.

If the matrices differ by a bounded operator of norm at most \(\delta\), the shear with this difference in the lower left block and identity on the diagonal carries one graph to the other.
Both it and its inverse differ from the identity by norm at most \(\delta\).
The graph projections then have distance at most \(2\delta\).
Indeed the norm of the component of a unit vector of either range perpendicular to the other is at most \(\delta\), by the shear or its inverse.
This bounds the two cross products with complementary projections, whose difference gives the projection difference.
The estimates apply in particular to the trace on the input block, which equals \(r\).

Rectangular tests follow by padding with zeros.
For each letter \(x_{j,i}\) its singular laws are tight as \(j\to\infty\), since for \(R>0\)
\[
      \tau_j(1_{(R,\infty)}(|x_{j,i}|))
                    \le2(1-r(x_{j,i}/R))
\]
and the limit of the right side tends to zero as \(R\to\infty\).
Replacing that letter by \(x_{j,i}1_{[0,R]}(|x_{j,i}|)\) changes it by rank bounded by this tail.
The cost to a pencil in rank is at most a fixed dimension factor times the sum of the tails, without any dependence on the coefficients, by subadditivity.
On these truncated letters the effect of replacing \(L_j\) by \(L\) tends to zero in norm for fixed \(R\).
The two graph estimates, then \(R\to\infty\), give convergence for varying \(L_j\).
Taking the tests at \(t L_j\) for each fixed \(t>0\), then increasing \(t\) to infinity on the limiting side, proves (2) by spectral calculus.

### Convergence at kernels of known dimension

Suppose \(H_j\) is a sequence of evaluated affine pencils with converging coefficients and limiting evaluation \(H\), and its kernel dimension converges.
Write \(P_j,P\) for the kernel projections.
For a constant \(G\ge I\) in the input coordinates use the affine test on
\[
                        \binom{\sqrt t H_j}{(G-I)^{1/2}} .
\]
This gives convergence of \({\rm t}((G+tH_j^*H_j)^{-1})\) for fixed \(t>0\).
Put \(K_j=H_j G^{-1/2}\).
The kernel projection \(Q_j\) of \(K_j\) has trace \({\rm t}(P_j)\) because its range is the image of the original kernel under \(G^{1/2}\).
As in [C958, (5)](Yin_C_A0958_v1.md#passing-to-an-exact-equation-at-fixed-index), the difference
\[
  (G+tH_j^*H_j)^{-1}-P_j(P_j G P_j|_{P_j})^{-1}P_j
       =G^{-1/2}\big((I+tK_j^*K_j)^{-1}-Q_j\big)G^{-1/2}
\]
is positive and has trace at most
\(r(\sqrt t K_j)-{\rm t}(P_j)\).
For fixed \(t\) the bound tends to its limiting counterpart by (1) with converging coefficients and the dimension hypothesis.
That counterpart tends to zero as \(t\to\infty\).
Thus the traces of the corner inverses converge.

Using \(G=I+sD\) with \(0\le D\le I\), the [coefficient extraction](Yin_C_A0958_v1.md#passing-to-an-exact-equation-at-fixed-index) gives convergence of
\({\rm t}((P_jD)^a)\) at each positive integer \(a\).
Indeed the power series tails after division by \(s^a\) beyond that order are bounded by the input width times \(s/(1-s)\).
Use induction on \(a\) before decreasing \(s\) to zero.
For finite lists use direct sums, repeating systems as needed, since the rank hypothesis is additive.
The [matrix cycle argument](Yin_C_A0958_v1.md#recovering-all-entries-together) gives joint star moment convergence.
In detail the homogeneous polynomials in \(D\) are of fixed degree and finite dimension.
Evaluation on positive contractions separates them by the Hermitian real form, so a finite subset of these evaluations determines their coefficients.
The convergence therefore applies to arbitrary constant \(D\), including matrix units placed on a cycle through the repeated blocks, which recover each word trace.

### Projection to retained coordinates

In (3) suppress evaluation notation.
The projection of the kernel of \([B_j\ C_j]\) to the \(v\)-coordinates has dimension
\[
             \dim W_j=\dim\ker[B_j\ C_j]-\dim\ker C_j.
\]
Indeed the projection map on that kernel has kernel \(0\oplus\ker C_j\), and its image is the desired summand.
Thus \({\rm t}(P_{W_j})\to{\rm t}(P_W)\).

For fixed \(\delta>0\), let \(T_{j,\delta}\) be the compression to the \(v\)-coordinates of the kernel projection for \([B_j\ \delta^{-1}C_j]\).
The preceding step applies since scaling does not change the dimension.
Also \(0\le T_{j,\delta}\le P_{W_j}\) by the containment of the compressed range.
At the limiting tuple \(T_\delta\) tends in trace norm to \(P_W\) by [the scaled graph of C958](Yin_C_A0958_v1.md#removing-the-auxiliary-variables), applied to \(-C^\dagger B P_W\) on the \(P_W\) summand.
Therefore
\[
       \lim_{\delta\downarrow0}\limsup_j
                \|P_{W_j}-T_{j,\delta}\|_1
             =\lim_{\delta\downarrow0}
                    ({\rm t}(P_W)-{\rm t}(T_\delta))=0 .
\]
Telescoping each fixed product of contractions proves the desired joint assertion.

### An affine denominator

For (4) consider the system with retained coordinates \(v,w\) and witness \(z\),
\[
                  D_j(X_j) z=V_j v,\qquad w=U_j z .
\]
At the limit the witness column matrix has full column rank and the whole equation matrix has full row rank, by the invertibility of \(D(X)\) and the coefficient of \(w\).
Both ranks therefore converge by (2), and the projected space at the limit is the graph of \(A\).
With \(b\) the width of \(V_j\), the projected dimensions tend to \(b\).
For \(v\) in the kernel of \((I-D_j(X_j)D_j(X_j)^\dagger)V_j\) the pair \((v,A_j v)\) belongs to this projected space.
The kernel has dimension \(b-o(1)\), since the coefficient is supported on the final deficiency of \(D_j(X_j)\) of trace tending to zero by (2).
Thus the actual graph and this projection of the solution space differ in their projections by rank \(o(1)\), as in the graph estimate above.
This proves all assertions for (4).

Finally (3) applies to the graph equations for each letter, using the equation \(w-x_i v=0\) with no witnesses, of full row rank throughout.
Conversely let \(R_i=(I+x_i^*x_i)^{-1}\) and \(T_i=x_i R_i\), and similarly at each \(j\).
These are entries of the graph projections by [C837](Yin_C_A0837_v1.md#graph-coordinates).
Joint moments for these bounded contractions give (1) for the new letters \(R_i,T_i\), by polynomial approximation of the inverse on a common compact spectral interval at each fixed pencil.
The original letters are \(T_i R_i^{-1}\) with \(R_i\) invertible in the affiliated algebra at every index and at the limit.
Each fixed affine combination of these letters has the form (4) in the new letters.
Indeed use the upper right inverse block of
\[
                          \begin{pmatrix} I&-T_i\\0&R_i\end{pmatrix}
\]
for each letter, and use direct sums, identity blocks and constant matrices to combine the outputs.
Applying (4) to these bounded inputs proves (1) for the original tuple.
For uniformly bounded inputs the equivalence with joint star moment convergence follows by polynomial approximation in the forward construction of (1) and the same approximation to \(R_i^{-1}\) on a common compact positive interval in the reverse direction.

## Current assessment

[Selected decision](#decision-reviewed-pointwise-graphs)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T14:31 |
| status | open |
| reason | Pass from pointwise tests to varying regular representations before treating cancellation or unbounded coefficient growth. Include arbitrary affiliated inputs in the tracial limit. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Varying affine coefficients with limits, kernel dimension bound, joint projected solutions when the two ranks converge, graph limits for a relative inverse of a square pencil, and the two characterizations of the pointwise topology. |
| argument | [Argument](#argument) | Graph rank and norm estimates, tightness from scalar tests, the corner inverse bound, cycles and projection to retained coordinates, followed by affine realizations on bounded graph entries. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Affiliated support identities, dimension computations, graph entries and the meaning of the input block. |
| dependency | [C958](Yin_C_A0958_v1.md#decision-reviewed-uniform-slopes) | Compression by constant metrics, matrix cycles and the scaled auxiliary graph limit at a fixed tuple. Here the index limit is handled separately by rank convergence. |

### Decision reviewed-pointwise-graphs

| Field | Value |
| --- | --- |
| date | 2026-12-20T14:34 |
| status | proved |
| reason | Each kernel limit uses the convergence of its own dimension. Positivity on the retained projection controls the trace norm error of elimination. A bounded graph chart recovers all affine tests even for unbounded variables. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Varying affine coefficients with limits, kernel dimension bound, joint projected solutions when the two ranks converge, graph limits for a relative inverse of a square pencil, and the two characterizations of the pointwise topology. |
| argument | [Argument](#argument) | Graph rank and norm estimates, tightness from scalar tests, the corner inverse bound, cycles and projection to retained coordinates, followed by affine realizations on bounded graph entries. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Affiliated support identities, dimension computations, graph entries and the meaning of the input block. |
| dependency | [C958](Yin_C_A0958_v1.md#decision-reviewed-uniform-slopes) | Compression by constant metrics, matrix cycles and the scaled auxiliary graph limit at a fixed tuple. Here the index limit is handled separately by rank convergence. |
| review | [R922](../audits/reviews/Yin_R_A0922_v1.md#finding) | The two topology characterizations, tightness, coefficient changes, rank hypotheses, projection estimates and varying affine denominators. |
