---
author: Yin
---

# Relation pencils, changes of metric and the cycle space of a graph

For [A0009](../tasks/Yin_T_A0009_v1.md#contract) a word relation can be represented by an affine pencil.
An arbitrary choice of its length and internal vertices changes the normal form measured by the analytic potential.
We compute the metric correction explicitly.
A delegated researcher for Yin derived the formulas for bouquets, scaling and Schur complements on 20 December 2026 UTC, and the main agent extended the comparison to a general weighted graph.

## Statement

Use a finite von Neumann algebra \((\mathcal M,\tau)\) with faithful normal tracial state, summed matrix trace \(\mathrm t\), tracial rank \(r\), kernel dimension \(\nu\), and the [regularized and omitted logarithms](Yin_C_A0836_v1.md#inclusions) \(F_\epsilon,P(\cdot)\).
Use the normal map \(B\mapsto\pi_{\ker L^*} B\pi_{\ker L}\) of [C832](Yin_C_A0832_v1.md#a-perturbation-at-the-regularization-scale).
The following identities hold for arbitrary finite sizes.

1. For a [bouquet of relation cycles](#gluing-several-relation-pencils-at-one-vertex) with unitary labels, formulas (1)–(4) give the ranks at all Sylvester points, every regularized potential, the omitted logarithm and the normalized differential in terms of the column of ordered word residuals.
   The [four by four pencil for scaling](#the-two-sided-scaling-pencil) satisfies (5)–(6), including both window laws in a canonical cyclic extension.
2. For a [Schur pencil](#general-gluing-along-a-boundedly-invertible-pivot) with boundedly invertible pivot, formula (7) gives the omitted potential and the effect of normal differentiation after elimination, including the two kernel metrics and the case of divergent omitted logarithm.
3. For any [finite connected weighted graph](#a-weighted-graph) with such labels, eliminating a spanning tree gives (8)–(10).
   The scalar metric on the input depends on total vertex mass.
   At trivial holonomy the output metric is a Gram matrix of cycles, the normal map is the weighted simultaneous word differential and the potential is given by the spanning tree sum.

In the Sylvester statements the algebra contains the entries of all unitary labels and their inverses.
Metric statements use the fixed tracial realization.
The normal map formulas are linear identities and also apply to formal changes in a bimodule over the ambient von Neumann algebra, with fixed scalar weights.

## Argument

### Gluing several relation pencils at one vertex

Here is a quantitative form of compatibility for multiple relations, including the scaling pencil of [L110 v6, Realization III](../ledger/Yin_L_A0110_v6.md#candidate-definitions).
**Definition of the relation pencil.**
At a common vertex attach \(l\ge1\) directed cycles of lengths \(m_1,\ldots,m_l\ge1\), otherwise disjoint.
There are \(N=1+\sum_i(m_i-1)\) vertices.
Give each edge \(e:s\to t\) two unitary \(k\)-square labels \(a_e,b_e\) and use the single rectangular pencil with block rows
\[
             (Lz)_e=a_e z_s-b_e z_t .
\]
For a loop of length one this means \((a_e-b_e)z_s\).
Taking signed generator or constant labels suffices for arbitrary words in unitary letters and their inverses, and keeps the pencil affine.
Let \(w_i\) be the ordered product around cycle \(i\) of the labels \(c_e=a_e^{-1}b_e\), starting from the common vertex.
Use the block column
\[
            Y=\left(\frac{I_k-w_i}{\sqrt{m_i}}\right)_{i=1}^l,
       \qquad P=\pi_{\ker Y},\quad Q=\pi_{\ker Y^*},\quad \nu=\mathrm t(P).
\]
For every normalized Sylvester rank on the complex algebra containing the entries of the labels and their inverses one has
\[
                \rho(L)=k(N-1)+\rho(Y).                             \tag{1}
\]
For the tracial data put \(2\cosh\theta=2+\epsilon^2,\ \theta>0\), and set
\[
 \kappa_i=\frac{\sinh(m_i\theta)}{\sinh\theta},\qquad
 \eta_i^2=2\cosh(m_i\theta)-2,\qquad
 \lambda=\epsilon^2+\sum_i(\eta_i^2/\kappa_i-\epsilon^2).
\]
Then \(\lambda>0\) and
\[
 \begin{split}
 F_\epsilon(L)
    &=\frac k2\sum_i\log\kappa_i+
          \frac12\mathrm t\log\left(\lambda I_k+
                \sum_i\kappa_i^{-1}|I_k-w_i|^2\right),\\
 \nu(L)&=\nu,\qquad
 P(L)=P(Y)+\frac k2\sum_i\log m_i+\frac{\nu}{2}\log N .
 \end{split}                                                      \tag{2}
\]
Here \(P(\cdot)\) with an argument denotes the omitted logarithm.
For a single cycle of length \(m\) this is exactly
\[
        F_\epsilon(L)=F_{\,2\sinh(m\theta/2)}(I_k-w),\qquad
        P(L)=P(I_k-w)+\nu\log m .                                  \tag{3}
\]
For equal lengths with common \(\kappa\), (2) gives the regularized potential at scale \(\sqrt{\kappa\lambda}\) of the unweighted column \((I_k-w_i)_i\), plus \(k(l-1)\log\kappa/2\).

To verify these statements, put \(f=I_k\) at the common vertex and at each subsequent internal vertex use the inverse of the ordered product of \(c_e\)'s up to that vertex.
Let \(D\) be the block diagonal of these \(f\)'s and put \(R=\operatorname{diag}_e((a_e f_s)^{-1})\).
Then \(L'=RLD\) has rows \(z_s-z_t\) along internal steps and \(z_s-w_i z_0\) at the final edge of cycle \(i\), with \(0\) the common vertex.
Both transformations are unitary.
The first \(m_i-1\) equations in each cycle eliminate the internal variables by unit pivots.
The remaining column has entries \(I_k-w_i\), proving (1).

For the regularized logarithm eliminate the internal variables of \(L'^*L'+\epsilon^2 I\).
On cycle \(i\) of length \(m\ge2\) their pivot is the scalar tridiagonal matrix of size \(m-1\) with diagonal \(2\cosh\theta\) and adjacent entries \(-1\), tensored with \(I_k\).
Its leading determinant of size \(j\) is \(\sinh((j+1)\theta)/\sinh\theta\) by the two-step determinant recurrence, starting with \(1,2\cosh\theta\).
Cofactors give endpoint inverse diagonals \(\sinh((m-1)\theta)/\sinh(m\theta)\) and endpoint off-diagonal entry \(1/\kappa_i\).
For \(m=2\) these coincide at the single entry.
The two couplings to the common vertex are \(-I_k\) and \(-w_i\), added on the same row for \(m=2\).
Consequently the contribution of the cycle to the common Schur complement, before the one common \(\epsilon^2 I_k\), is
\[
 \left(2-\frac{2\sinh((m-1)\theta)}{\sinh(m\theta)}\right)I_k
                   -\frac{w_i+w_i^*}{\kappa_i}
      =(\eta_i^2/\kappa_i-\epsilon^2)I_k
                   +\frac{|I_k-w_i|^2}{\kappa_i}.
\]
This holds directly for \(m=1\).
Since \(\eta_i^2/\kappa_i=2\sinh\theta\tanh(m_i\theta/2)\ge\epsilon^2\), the common scalar is positive.
[Trace logarithm splitting for positive pivots](Yin_C_A0836_v1.md#opposite-bounds-from-the-two-windows) now gives (2) at positive scale.
As \(\epsilon\downarrow0\), \(\kappa_i\to m_i\) and \(\lambda/\epsilon^2\to N\).
On \(P\) the remaining operator is exactly \(\lambda P\).
On the complement it lies between \(\lambda I+(1\pm o(1))Y^*Y\) with the two signs giving the corresponding bounds.
Monotonicity and the scalar logarithm limit give the omitted formula, including a divergent negative integral.

There is also an exact correspondence of the normal variations.
Let \(V_0\) repeat an input at all vertices divided by \(\sqrt N\), and let \(W_0\) repeat each output of \(Y\) at its cycle edges divided by \(\sqrt{m_i}\).
Put \(V=DV_0,\ W=R^*W_0\).
The right kernel of \(L'\) consists of constant vectors with value in \(\ker Y\).
Its left kernel has constant coordinates around each cycle by the equations at internal vertices, with the remaining common equation \(Y^*y=0\) in the \(W_0\) coordinates.
Thus
\[
 \pi_{\ker L}=VPV^*,\qquad \pi_{\ker L^*}=WQW^*,\qquad
 W^*\pi_{\ker L^*}\dot L\pi_{\ker L} V
                    =N^{-1/2} Q\dot Y P .                          \tag{4}
\]
Here the labels may have arbitrary first variations, differentiating inverses by \(\frac{d}{ds}(a^{-1})=-a^{-1}\dot a a^{-1}\).
Indeed differentiate \(L'=RLD\) using the algebraic inverse formulas for both gauges.
The derivatives of the outside factors vanish between the two kernels.
Only final rows contribute to \(\dot L'\), so \(W_0^*\dot L' V_0=\dot Y/\sqrt N\).
For unitary paths this is their ordinary derivative.
The same proof in a square-zero extension gives the identity for variations in a bimodule over the ambient von Neumann algebra, with the two-sided multiplications interpreted in that bimodule.
In particular at a tuple satisfying all the relations, the normal map is the simultaneous differential of the ordered words with the displayed metric factors, independent of generator ordering.

### The two-sided scaling pencil

For arbitrary unitaries \(b,u\) take the pencil
\[
  L=\begin{pmatrix}
  1&-b&0&0\\0&u&0&1\\0&0&1&b\\u&0&-b&0
  \end{pmatrix}.
\]
In vertex order \(1,2,4,3\) the edge quotients are \(b,-u^{-1},-b^{-1},b^{-1}u\).
Their product is \(w=bu^{-1}b^{-2}u\), conjugate to \(ubu^{-1}b^{-2}\).
Thus \(I-w\) has the singular law of \(ub-b^2u\), and (3) gives
\[
    F_\epsilon(L)=F_{\epsilon(\epsilon^2+2)\sqrt{\epsilon^2+4}}(ub-b^2u).
                                                                    \tag{5}
\]
If \(ub=b^2u\), the four singular values are \(0,\sqrt2,\sqrt2,2\), each with its scalar multiplicity, since \(L'\) is the cycle incidence matrix.
In particular \(P(L)=\log4\).

Use the [two window conventions of C836](Yin_C_A0836_v1.md#the-ascending-algebra-and-the-two-windows).
The two window laws can be computed completely whenever \(b\) has height zero and \(u\) is the height letter in a canonical cyclic extension satisfying that relation.
In the original column order multiply on the right by
\(\operatorname{diag}(-u^{-1}b^2,-u^{-1},-b,1)\).
The two nonzero entries in each row become opposite unitaries.
Factoring one out on the left gives a scalar incidence matrix.
The two first diagonal input factors have height \(-1\), the others zero.
Only the factor of the first row has height \(-1\).
Thus after transporting the window \([0,n)\) to the scalar incidence matrix, both windows contain \(n-1\) full copies at heights \(1,\ldots,n-1\).
At height zero only columns \(3,4\) occur, and at height \(n\) only columns \(1,2\) occur.
Each of these two-column restrictions has Gram eigenvalues \(1,3\).
For \(T_n\), deleting the first row at height zero has no effect, and at height \(n\) only the first row survives, with single positive singular value \(\sqrt2\).
Hence
\[
 \begin{array}{c|cc}
     & r & P\\ \hline
 T_n & 3n & (n-1)\log4+\tfrac12\log6\\
 W_n & 3n+1 & (n-1)\log4+\log3 .
 \end{array}                                                       \tag{6}
\]
Translating the window does not change any of these traces.

### General gluing along a boundedly invertible pivot

For bounded blocks over a finite tracial von Neumann algebra let
\[
 L=\begin{pmatrix}D&C\\-B&A\end{pmatrix},\qquad
 Y=A+BD^{-1}C,\qquad
 V=\binom{-D^{-1}C}{I},\qquad W=\binom{D^{-*}B^*}{I},
\]
with \(D\) square and boundedly invertible and \(Y\) possibly rectangular.
Write \(P=\pi_{\ker Y}\), \(Q=\pi_{\ker Y^*}\), \(H=PV^*VP|_P\), \(K=QW^*WQ|_Q\), with the original trace restricted to corners.
Both \(H,K\) are bounded below by the corner identity.
The omitted logarithm and the normal map have the exact formulas
\[
 \begin{split}
 P(L)&=P(D)+P(Y)+\tfrac12\mathrm t_P\log H+\tfrac12\mathrm t_Q\log K,\\
 \widehat W^*\dot L\widehat V
    &=K^{-1/2}Q\dot Y P H^{-1/2},
 \qquad
 \widehat V=VP H^{-1/2},\qquad
 \widehat W=WQ K^{-1/2}.
 \end{split}                                                     \tag{7}
\]
The two hats are isometries from the respective kernel spaces onto the right and left kernels of \(L\) by solving the block equations.
The zero corner contributes zero.
The second identity follows from \(W^*\dot L V=\dot Y\) by direct multiplication and the inverse rule.
It applies as well to differentials with values in bimodules over the ambient von Neumann algebra.

To prove the logarithm identity, first let \(X\) be any bounded rectangle, \(P_0=\pi_{\ker X}\), and \(R_s=I+sJ\) a block shear with \(J\) strictly off diagonal in a two-block decomposition and \(J^2=0\).
For \(X_s=XR_s\) and \(Z_s=R_s^{-1}R_s'\), differentiating gives
\[
       \frac d{ds} F_\epsilon(X_s)
       =\Re\mathrm t\!\left[
         Z_s (I-\epsilon^2(X_s^*X_s+\epsilon^2 I)^{-1})\right].
\]
The limit is \(-\Re\mathrm t(Z_s\pi_{\ker X_s})\) since \(Z_s=J\) has trace zero.
It is dominated uniformly in \(0\le s\le1\) by the input width times \(\|J\|\).
On the other hand \(U_s=R_s^{-1}P_0\) maps the original kernel onto the new kernel, \(U_s'=-Z_s U_s\), and the input metric on the original kernel is
\[
                  H_s=U_s^*U_s|_{P_0}
                       =P_0 R_s^{-*}R_s^{-1}P_0|_{P_0}.
\]
Thus \(\pi_{\ker X_s}=U_sH_s^{-1}U_s^*\) and
\(\frac12\frac d{ds}\mathrm t_{P_0}\log H_s=-\Re\mathrm t(Z_s\pi_{\ker X_s})\).
The kernel traces stay constant.
Subtracting the common residue from both endpoint potentials and using dominated convergence on the derivative gives
\[
                     P(XR_1)=P(X)+\tfrac12\mathrm t_{P_0}\log H_1 .
\]
This holds also when \(P(X)=-\infty\), since the regularized difference has a finite limit before removing the residue.
Apply the right shear formula to \(\operatorname{diag}(D,Y)\) with upper block \(D^{-1}C\).
The right kernel metric is \(H\), and the left kernel is unchanged.
Then apply the same formula to the adjoint for the left shear with lower block \(-BD^{-1}\), obtaining \(K\).
The factorization
\[
           L=\begin{pmatrix}I&0\\-BD^{-1}&I\end{pmatrix}
              \begin{pmatrix}D&0\\0&Y\end{pmatrix}
              \begin{pmatrix}I&D^{-1}C\\0&I\end{pmatrix}
\]
finishes (7).
Bounded invertibility is used for the metric and derivative estimates here.
The [rank and graph calculus in C836](Yin_C_A0836_v1.md#uniform-spectral-counts-for-relative-inverses-and-kernel-maps) allows unbounded intermediate inverses independently of (7).

### A weighted graph

Take a finite connected graph, allowing loops and multiple edges, and choose one orientation per edge.
Let \(n\) be its number of vertices, \(o\) a root, \(\mu_v>0\) the vertex masses and \(c_e>0\) the edge weights.
Use
\[
   (Lz)_e=\sqrt{c_e}\left(a_e z_s/\sqrt{\mu_s}-b_e z_t/\sqrt{\mu_t}\right)
              \qquad (e:s\to t)
\]
for unitary \(k\)-square labels in the given matrix algebra.
This uses the difference energy of a graph connection Laplacian, compare [Bandeira, Singer and Spielman, Section 1.3](../literature/pdf/BSS13--arxiv-v2.pdf#page=4) for orthogonal matrices with degree normalization.
Here the weights and masses are independent and the entries may be noncommutative operators.

Choose a spanning tree \(\mathcal T\).
Starting at \(f_o=I_k\), solve \(a_e f_s=b_e f_t\) along tree edges, in either direction.
The \(f_v\) are unitary.
After changing coordinates by \(z_v=f_v z'_v\) and multiplying the edge rows by \((a_e f_s)^{-1}\), the new ratios are identities on the tree and
\[
                      h_e=f_s^{-1}a_e^{-1}b_e f_t
\]
on the other edges.
These are the holonomies, the ordered products around the corresponding fundamental cycles based at \(o\), with inverse ratios on reversed traversals.
Order the tree rows and the nonroot columns first and use the notation of (7) for this transformed matrix.
The tree pivot \(D\) is scalar tensored with \(I_k\).
Order children outward from the root and match each vertex to its parent edge.
This gives a triangular matrix with scalar diagonal entries of absolute value \(\sqrt{c_e/\mu_{\mathrm{child}(e)}}\).
In particular its inverse is bounded.
Solving the tree equations repeats the root coordinate at \(v\) multiplied by \(\sqrt{\mu_v/\mu_o}\).
It follows that
\[
 \begin{split}
   Y_e &=\sqrt{c_e/\mu_o}\,(I_k-h_e)\qquad(e\notin\mathcal T),\\
   \rho(L)&=k(n-1)+\rho(Y),\qquad H=\frac{\sum_v\mu_v}{\mu_o} P,\\
   P(L)&=P(Y)+\frac k2\log\frac{\prod_{e\in\mathcal T}c_e}{\prod_{v\ne o}\mu_v}
        +\frac{\nu(Y)}2\log\frac{\sum_v\mu_v}{\mu_o}
        +\frac12\mathrm t_Q\log K .
 \end{split}                                                       \tag{8}
\]
Here \(P,Q,H,K\) are exactly those of (7), the second line uses ordinary algebraic elimination, and the last uses (7).
For a tree, the residual matrix has no rows and the last term is absent.
These identities include \(n=1\), using empty pivots and empty products when necessary.

At trivial holonomy all \(h_e=I_k\), so \(P,Q\) are the identities on the root and chord coordinates.
The columns of \(W\) in (7) form the cycle basis with identity on the chord coordinates.
Indeed \(L^*W=0\) in the transformed coordinates, and the tree equations for a given chord vector have a unique solution.
For each chord take signed unit flow around its fundamental cycle, multiplying the component on an edge \(j\) by \(\sqrt{c_e/c_j}\) and choosing the sign positive on the chord \(e\).
At a vertex the two incoming signed contributions cancel in the adjoint, after its common vertex mass factor.
This gives the column of \(W\), including a loop supported on just its own chord.
Thus \(K=W^*W\) is their Gram matrix.
Differentiating the tree changes of coordinates contributes zero between the two kernels as for (4).
In the isometric kernel coordinates of (7) the resulting normal map is
\[
                  -K^{-1/2}
                  \left(\frac{\sqrt{c_e}\,\dot h_e}
                                   {\sqrt{\sum_v\mu_v}}\right)_{e\notin\mathcal T}.
                                                                      \tag{9}
\]
Changing tree therefore changes the isometric coordinates of a single map.
No commutation of the derivatives with the edge labels is used.

The omitted logarithm at trivial holonomy is
\[
       P(L)=\frac k2\log\left(
            \frac{\sum_v\mu_v}{\prod_v\mu_v}
            \sum_{\mathcal T'}\prod_{e\in\mathcal T'}c_e\right),         \tag{10}
\]
where the sum is over all spanning trees.
Indeed the transformed matrix is the scalar weighted incidence matrix tensored with \(I_k\).
The product of its nonzero squared scalar singular values is the sum of squared absolute minors of size \(n-1\), by Cauchy–Binet or by taking the squared Hilbert–Schmidt norm of the \((n-1)\)-st exterior power.
In the unweighted incidence matrix such a minor vanishes if its edges contain a cycle, by the signed sum of the cycle rows.
The remaining sets of \(n-1\) edges are trees, and deleting any vertex column gives determinant of absolute value one by the same triangular ordering rooted at that vertex.
Restoring row and column weights and summing over the missing vertex gives (10), the weighted matrix-tree formula in this normalization.
Compare [Lyons, p. 8](../literature/pdf/Lyo03--arxiv-v4.pdf#page=8) for incidence minors and [Remark 5.6, p. 17](../literature/pdf/Lyo03--arxiv-v4.pdf#page=17) for the product of conductances.

## Current assessment

[Selected decision](#decision-reviewed-relation-metrics)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T01:53 |
| status | open |
| reason | The metric corrections, scaling windows and weighted cycles await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Bouquet formulas at all scales, scaling and general Schur formulas, tree elimination and the weighted normal map. |
| argument | [Argument](#argument) | Unitary gauges, tridiagonal elimination, window boundary blocks, shear differentiation and tree and cycle coordinates. |
| dependency | [C836](Yin_C_A0836_v1.md#decision-reviewed-two-windows) | Positive Schur splitting, the two window conventions and the traces of translated height sections. |
| support | [C832](Yin_C_A0832_v1.md#decision-reviewed-normal-logarithm) | The normal map read by the logarithmic Hessian. |
| support | [L110 v6](../ledger/Yin_L_A0110_v6.md#candidate-definitions) | Origin of the scaling pencil. |
| support | [BSS13](../literature/pdf/BSS13--arxiv-v2.pdf#page=4) | Comparison with the connection Laplacian for scalar orthogonal transport, Section 1.3. |

### Decision reviewed-relation-metrics

| Field | Value |
| --- | --- |
| date | 2026-12-20T01:59 |
| status | proved |
| reason | The two kernel metrics account for both singular logarithmic volume and first variations. Tree elimination gives the cycle Gram matrix and the weighted tree sum. The window and regularization conventions were checked in R792. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Bouquet formulas at all scales, scaling and general Schur formulas, tree elimination and the weighted normal map. |
| argument | [Argument](#argument) | Unitary gauges, tridiagonal elimination, window boundary blocks, shear differentiation and tree and cycle coordinates. |
| dependency | [C836](Yin_C_A0836_v1.md#decision-reviewed-two-windows) | Positive Schur splitting, the two window conventions and the traces of translated height sections. |
| support | [C832](Yin_C_A0832_v1.md#decision-reviewed-normal-logarithm) | The normal map read by the logarithmic Hessian. |
| support | [L110 v6](../ledger/Yin_L_A0110_v6.md#candidate-definitions) | Origin of the scaling pencil. |
| support | [BSS13](../literature/pdf/BSS13--arxiv-v2.pdf#page=4) | Comparison with the connection Laplacian for scalar orthogonal transport, Section 1.3. |
| support | [Lyo03](../literature/pdf/Lyo03--arxiv-v4.pdf#page=8) | Incidence minors on p. 8 and weights in [Remark 5.6](../literature/pdf/Lyo03--arxiv-v4.pdf#page=17). |
| review | [R792](../audits/reviews/Yin_R_A0792_v1.md#finding) | Independent review of formulas (1)–(10), all normalizations, degenerate cases and the scope of source comparisons. |
