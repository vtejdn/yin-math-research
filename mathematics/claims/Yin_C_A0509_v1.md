---
author: Yin
---

# Lower bounds for omitted-zero logarithms in an infinite cyclic extension

A delegated researcher for Yin developed this argument on 13 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S23](../strategies/Yin_S_A0023.md#route).
The [cyclic extension argument in L98](../ledger/Yin_L_A0098_v1.md#cyclic-extensions) used a division ring and injective matrices.
Here a projection on a finite interval supplies a new lowest coefficient even when the original matrix and both end coefficients are singular.
The resulting comparison also gives a sufficient condition when the ranks have no common denominator.

## Statement

Let \(G=K\rtimes\langle t\rangle\) with \(t\) of infinite order and \(\alpha=\operatorname{Ad}_t\) on \(K\).
Use left convolution and the group trace summed on matrix diagonals, denoted by \(\operatorname{tr}\) over either group.
For a bounded rectangular matrix \(X\) write \(\operatorname{rk}X\) for the trace of its range projection and \(\mathcal P(X)\) for the integral of \(\log s\) over the positive singular values in the [omitted-zero convention](../audits/literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant).
Use \(\mathcal P(0)=0\).
The matrix is of determinant class if \(\mathcal P(X)>-\infty\).

Take
\[
 T=\sum_{j=0}^w a_j t^j,\qquad
 a_j\in M_{m,k}(\mathcal N(K)),\qquad
 r=\operatorname{rk}_G T,\qquad M=\max(1,\|T\|).
\]
Here \(m,k\ge1\), \(w\ge0\), and set \(a_j=0\) outside the displayed interval.
Right multiplication by a power of \(t\) brings any finite interval of heights to this form without changing singular values.

For \(n\ge1\) use the same interval \(1-n,\ldots,0\) for the block rows \(b\) and block columns \(i\) of the \(mn\)-by-\(kn\) matrix over \(\mathcal N(K)\)
\[
 A_n=\big(\alpha^{-b}(a_{b-i})\big)_{b,i}
       =\begin{pmatrix}D_n\\B_n\end{pmatrix},
 \qquad B_n=(a_{-i})_i .
\]
Thus \(D_n\) consists of all block rows except the last, and has no rows for \(n=1\).
Put
\[
 \rho_0=0,\quad \rho_n=\operatorname{rk}_K A_n,\quad
 Y_n=B_n\pi_{\ker D_n},\quad H_n=Y_nY_n^*,\quad r_n=\operatorname{rk}_K Y_n.
\]

Then \(H_n\) increases to a strong limit \(0\le H\le M^2 I_m\) and
\[
 r_n=\rho_n-\rho_{n-1}\uparrow r=\operatorname{rk}_K H,
 \qquad \sum_{n\ge1}(r-r_n)\le wr.                              \tag{1}
\]
The following estimates allow \(-\infty\).
\[
 \begin{split}
 \mathcal P_G(T)&\ge\mathcal P_K(H^{1/2})
                       \ge\limsup_{n\to\infty}\mathcal P_K(Y_n),\\
 \mathcal P_K(Y_n)&\ge\mathcal P_K(A_n)-\rho_{n-1}\log M .
 \end{split}                                                     \tag{2}
\]
If \(r_n=r\) for one \(n\), then already
\[
       \mathcal P_G(T)\ \ge\ \mathcal P_K(Y_n)
                    \ \ge\ \mathcal P_K(A_n)-\rho_{n-1}\log M .    \tag{3}
\]

### Transfer to group extensions

Suppose every square integral matrix over \(K\) is of determinant class.
If all integral matrices over \(K\) have ranks in \(d^{-1}\mathbb Z\) for one positive integer \(d\), both properties pass to \(G\) with the same \(d\).
In fact for a single integral \(T\) it suffices that the \(\rho_n\) lie on this grid.
Then any \(n>dwr\) works in (3).

More generally let \(Z\) be a unital von Neumann subalgebra of the center of \(\mathcal N(K)\) fixed pointwise by \(G\).
For \(J=K,G\) define the rank with values in \(Z\) by applying trace-preserving expectation onto \(Z\) to the range projection and summing the diagonal entries.
The same transfer holds if the ranks over \(K\) have spectra in \(d^{-1}\mathbb Z\) in this sense, with \(n>dw\min(m,k)\) sufficient in (3).
For example with trivial action on \(K=\bigoplus_{\mathbb N}C_2\) take \(Z=\mathcal N(K)\).
Fourier transform computes these ranks pointwise as integers, while the sums over finite subgroups of order \(2^l\) have scalar ranks \(2^{-l}\) by averaging.

Consequently these properties pass from \(K\) to any extension with quotient admitting a finite subnormal series of torsion-free abelian factors, provided the chosen \(Z\) stays central in the extension.
This includes [Chen's quotient \(\Gamma_p\)](../audits/literature/Che26/Yin_U001.md#embeddings-in-the-fixed-group).
In the scalar case a finite factor of order \(h\) can also be admitted at any step by multiplying the current denominator by \(h\).

In particular the hypotheses in [L98](../ledger/Yin_L_A0098_v1.md#cyclic-extensions) suffice for determinant class on **all** integral matrices and the scalar grid \(d=1\) when the quotient has a finite series of torsion-free abelian factors.
The hypotheses here also allow, for example, any nontrivial finite \(K\), whose rational group ring has zero divisors.

Without a rank hypothesis, if an integral \(T\) fails determinant class upstairs while all integral matrices over \(K\) are of determinant class, then
\[
    r_n<r\quad\text{for every }n,\qquad
    \mathcal P_K(Y_n)\longrightarrow-\infty,\qquad
    \mathcal P_K(H^{1/2})=-\infty .                              \tag{4}
\]
Each individual \(\mathcal P_K(Y_n)\) is finite.
The assertion applies to either orientation of the height.
These estimates leave open whether the indicated failure of determinant class can occur for the group trace.

## Argument

### Ranks on the interval

Write an input at height \(i\) as \(t^i\xi_i\) with \(\xi_i\in\ell^2(K)^k\).
Writing the contribution at height \(b\) with the factor \(t^b\) on the left gives the coefficient \(t^{-b}a_{b-i}t^b=\alpha^{-b}(a_{b-i})\).
This gives \(A_n\) by compression.
In particular \(\|B_n\|\le\|A_n\|\le M\).
The last input column of \(D_n\) vanishes, and the remaining matrix is \(\alpha(A_{n-1})\) when \(n>1\).
Since \(\ker A_n\subseteq\ker D_n\), the initial projection of \(Y_n\) is
\[
                  Q_n=\pi_{\ker D_n}-\pi_{\ker A_n}.
\]
It has trace \(\rho_n-\rho_{n-1}\).
Extending a column on the interval by zero at the new left endpoint maps \(\ker D_n\) into \(\ker D_{n+1}\) and preserves its last output.
Comparison of the two projections onto these nested subspaces, followed by multiplication by \(B_{n+1}\) and its adjoint, gives \(H_n\le H_{n+1}\).
The asserted strong limit exists and its support is the join of the supports.

For the next rank estimate we can work simultaneously on each central cut \(e\in Z\), using \(\operatorname{tr}(e\,\cdot)\).
Write \(r(e),\rho_n(e),r_n(e)\) for the corresponding traces of the range projections.
All preceding calculations apply on the cut since \(\alpha(e)=e\).
We claim
\[
            (n-w)_+ r(e)\le\rho_n(e)\le n r(e).                    \tag{5}
\]
Use the [finite coset compression argument](Yin_C_A0134_v1.md#finite-coset-matrices).
The compression of a global matrix projection to any one height has the same diagonal trace on the cut as the global projection, since the identity vector at that height is a right translate and \(e\) commutes with \(t\).
Restrict \(T\) to \(N\) consecutive input heights with all outputs retained.
Its kernel lies in the full kernel, so its kernel projection is dominated by the compression of the global kernel projection.
Its image lies in the full closed image and is supported on \(N+w\) heights, so its range projection is dominated by the corresponding compression of the global range projection.
Its rank on the cut is thus between \(N r(e)\) and \((N+w)r(e)\).
Restricting to the first \(n-w\) input heights of \(A_n\) for \(n>w\) retains all outputs, giving the lower bound in (5).
Also \(\rho_N(e)\le (N+w)r(e)\) by discarding outputs.
Since \(r_n(e)\) increases and is the increment of \(\rho_n(e)\), it is at most \(\lim_{N\to\infty}\rho_N(e)/N=r(e)\).
Summing gives the upper bound in (5).
Taking \(e=I\) proves (1).

### The leading coefficient and its cost

For any rectangular \(X\) write
\[
       V_\epsilon(X)=\operatorname{tr}\log(I+XX^*/\epsilon),
       \qquad s_\epsilon(X)=
          \operatorname{tr}\big(X^*X(\epsilon I+X^*X)^{-1}\big)
       \qquad(\epsilon>0).
\]
Then \(s_\epsilon(X)\to\operatorname{rk}X\) as \(\epsilon\downarrow0\).
The positive spectral laws of \(XX^*\) and \(X^*X\) agree by polar decomposition, and
\[
  2\mathcal P(X)
     =\lim_{\epsilon\downarrow0}
          \big(V_\epsilon(X)+(\operatorname{rk}X)\log\epsilon\big) .  \tag{6}
\]
Indeed the expression in parentheses integrates \(\log(s^2+\epsilon)\) over the positive singular values alone.

Lift the columns of \(Q_n\) into the extension by putting
\[
         C_n=[\,t^i I_k\,]_{i=1-n}^{0}Q_n .
\]
In this row there is one block for each height \(1-n,\ldots,0\).
All negative heights in \(TC_n\) vanish because \(D_nQ_n=0\).
The height-zero coefficient is \(B_nQ_n=Y_n\).
Moreover
\[
                       \operatorname{tr}(C_nC_n^*)=r_n .           \tag{7}
\]
Indeed \(Q_n^2=Q_n=Q_n^*\), the terms from distinct heights have zero trace, and the diagonal terms give the trace of \(Q_n\) by unitary conjugation.

We obtain
\[
  V_\epsilon(Y_n)\ \le\ V_\epsilon(TC_n)
            \ \le\ V_\epsilon(T)+r_n-s_\epsilon(T).                \tag{8}
\]
For the first inequality multiply height \(j\) in \(TC_n\) by \(z^j\).
This gives an analytic polynomial \(P(z)\) with \(P(0)=Y_n\), and all boundary values have the same singular-value law by the character action on the group basis.
Apply the disk mean inequality to \(V_\epsilon(P(z))\).
Its subharmonicity follows from the [rectangular calculation in C468](Yin_C_A0468_v1.md#a-local-logarithmic-comparison) applied to \(P(z)/\sqrt\epsilon\).
The coefficient at zero has the same trace law over \(K\) and \(G\) by the right coset decomposition.

For the second inequality use the segment from \(S=\epsilon I+TT^*\) to \(S+W=\epsilon I+TC_nC_n^*T^*\).
The trace of the logarithm along the segment has first derivative \(\operatorname{tr}((S+uW)^{-1}W)\) by the resolvent integral and cyclicity.
Its second derivative is minus the trace of the square of the selfadjoint matrix \((S+uW)^{-1/2}W(S+uW)^{-1/2}\).
Bounding the increment by the first derivative at zero gives
\[
 V_\epsilon(TC_n)-V_\epsilon(T)
       \le\operatorname{tr}\big((C_nC_n^*-I)T^*S^{-1}T\big)
       \le r_n-s_\epsilon(T),
\]
since \(T^*S^{-1}T=T^*T(\epsilon I+T^*T)^{-1}\) is a positive contraction and (7) holds.

First let \(n\to\infty\) in (8) at fixed \(\epsilon\).
The left side tends to \(V_\epsilon(H^{1/2})\) by bounded strong convergence and continuous functional calculus.
Using (1), add \(r\log\epsilon\) and apply (6) to obtain the first inequality of (2).
For the second, for each fixed \(\epsilon\) use
\[
 2\mathcal P_K(Y_n)\le V_\epsilon(Y_n)+r_n\log\epsilon .
\]
Take the upper limit in \(n\) and then let \(\epsilon\downarrow0\).
When \(r_n=r\) already, (8) and (6) directly give the first inequality in (3).

### Comparing positive singular values

The restriction of \(A_n\) to \(Q_n\) equals \(Y_n\) on this subspace with zero rows added.
Also \(Q_n\le I-\pi_{\ker A_n}\).
Consequently for \(0<x\le M\),
\[
 \operatorname{tr}\mathbf1_{(0,x)}(|Y_n|)
       \le \operatorname{tr}\mathbf1_{(0,x)}(|A_n|).
\]
Indeed the subspace on the left lies in the initial space of \(A_n\) and meets its spectral subspace for \([x,\infty)\) trivially by the norm comparison.
Apply the dimension formula inside the initial space.
Integration against \(dx/x\) gives
\[
 r_n\log M-\mathcal P_K(Y_n)
                 \le \rho_n\log M-\mathcal P_K(A_n),
\]
which finishes (2) and (3).

### Stabilization and iteration

An integral rectangular matrix has the same positive singular values after padding by zeros to a square.
Thus under determinant class on \(K\), (2) gives finiteness for every \(Y_n\).
If the \(\rho_n\) lie in \(d^{-1}\mathbb Z\), the increasing \(r_n\) reach their limit in that grid.
While \(r_n<r\), (1) gives \(n/d\le wr\).

For the version over \(Z\), the ranks of the \(Y_n\) with values in \(Z\) are differences of the corresponding ranks of \(A_n,A_{n-1}\), by the identity on every central cut.
They increase to the rank of \(T\) with values in \(Z\), by (5) on every cut and normality.
If the ranks of the \(A_n\) have spectra in the indicated grid, so do their differences and the monotone limit of those differences.
Indeed the differences take values in the fixed finite set \(d^{-1}\mathbb Z\cap[0,\min(m,k)]\) in the abelian algebra.
The polynomial vanishing exactly on that set still vanishes at the bounded strong limit.
If there is any strict deficit at stage \(n\), on some nonzero cut \(e\) each of the first \(n\) deficits is at least \(e/d\).
Then (5) gives \(n\operatorname{tr}(e)/d\le wr(e)\le w\min(m,k)\operatorname{tr}(e)\).
This proves the stated threshold.

At a directed union the coefficients of a finite matrix lie in a single subgroup.
Right cosets preserve the spectral law and the rank on every central cut from \(Z\) when the subgroups contain \(K\).
Every torsion-free abelian quotient is the directed union of its finitely generated free abelian subgroups.
Their preimages are successive infinite cyclic extensions with the same \(Z,d\), proving the iteration claim.
For a finite quotient restrict to the subgroup using all \(h\) cosets.
The resulting integral matrix over the subgroup has rank and omitted-zero logarithm multiplied by \(h\), by the equal diagonal traces on all cosets as in [Lück's finite-index formula](../audits/literature/Luc22/Yin_U001.md#transfers-and-finite-group-calculations).

If the division closure of \(\mathbb QK\) inside the affiliated ring is a division ring, Gaussian elimination computes the affiliated rank of each integral matrix as an integer \(q\).
Indeed the row and column transformations remain invertible in affiliated matrices, preserving [module dimensions](Yin_C_A0453_v1.md#conventions-on-modules-and-traces).
When \(q>0\), the successive pivot rows and columns give an injective \(q\)-square submatrix \(U\) of the original matrix.
This follows inductively by eliminating the first pivot in the selected submatrix, which leaves precisely the submatrix selected in the Schur complement.
For each \(x>0\) the spectral subspace of \(|U|\) for \([x,\infty)\), embedded in the chosen input coordinates, has trivial intersection with the spectral subspace of the full absolute value for \([0,x)\).
Indeed the full output norm dominates that of the selected rows.
Since both matrices have rank \(q\), subtraction gives the upper bound on the positive small singular-value mass of the full matrix by that of \(U\).
Thus the injective determinant class hypothesis of L98 suffices.
For a finite \(K\), finite-dimensional spectral calculus gives the conclusion directly with \(d=|K|\).
A nonidentity element \(g\) of order \(h\) gives the zero product of the nonzero elements \(1-g\) and \(\sum_{j=0}^{h-1}g^j\).

Finally (4) follows from (2) and (3).
In particular no uniform estimate on the \(Y_n\) follows here just from the individual finite logarithms on \(K\).

## Current assessment

[Selected decision](#decision-reviewed-cyclic-logarithm)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-13T22:50 |
| status | open |
| reason | The finite interval argument, logarithmic estimates and transfer to extensions await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1) through (4), the scalar and central rank conditions, both height orientations and iteration. |
| argument | [Argument](#argument) | Compressed ranks, projection lift, regularized trace inequalities, comparison on the initial space and transfer. |
| dependency | [C468](Yin_C_A0468_v1.md#a-local-logarithmic-comparison) | Subharmonicity of the rectangular regularized trace logarithm, used for the analytic polynomial in (8). |
| dependency | [C453](Yin_C_A0453_v1.md#conventions-on-modules-and-traces) | Affiliated module dimensions under invertible changes of coordinates in the comparison with L98. |
| dependency | [Che26](../audits/literature/Che26/Yin_U001.md#embeddings-in-the-fixed-group) | The three torsion-free abelian factors in the example of the quotient. |
| support | [C134](Yin_C_A0134_v1.md#finite-coset-matrices) | Finite coset compression argument adapted here to include all central cuts. |
| support | [Luc22](../audits/literature/Luc22/Yin_U001.md#transfers-and-finite-group-calculations) | Attribution for the finite-index comparison by restriction to all cosets. |
| support | [L98](../ledger/Yin_L_A0098_v1.md#cyclic-extensions) | Earlier transfer for division rings and injective matrices. |

### Decision reviewed-cyclic-logarithm

| Field | Value |
| --- | --- |
| date | 2026-12-13T23:05 |
| status | proved |
| reason | The last outputs of the finite intervals increase to the full rank in the stated sense. A uniform grid forces stabilization, and character averaging and trace concavity then control the logarithm even for singular matrices. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1) through (4), the scalar and central rank conditions, both height orientations and iteration. |
| argument | [Argument](#argument) | Compressed ranks, projection lift, regularized trace inequalities, comparison on the initial space and transfer. |
| dependency | [C468](Yin_C_A0468_v1.md#a-local-logarithmic-comparison) | Subharmonicity of the rectangular regularized trace logarithm, used for the analytic polynomial in (8). |
| dependency | [C453](Yin_C_A0453_v1.md#conventions-on-modules-and-traces) | Affiliated module dimensions under invertible changes of coordinates in the comparison with L98. |
| dependency | [Che26](../audits/literature/Che26/Yin_U001.md#embeddings-in-the-fixed-group) | The three torsion-free abelian factors in the example of the quotient. |
| support | [C134](Yin_C_A0134_v1.md#finite-coset-matrices) | Finite coset compression argument adapted here to include all central cuts. |
| support | [Luc22](../audits/literature/Luc22/Yin_U001.md#transfers-and-finite-group-calculations) | Attribution for the finite-index comparison by restriction to all cosets. |
| support | [L98](../ledger/Yin_L_A0098_v1.md#cyclic-extensions) | Earlier transfer for division rings and injective matrices. |
| review | [Independent finding R452](../audits/reviews/Yin_R_A0452_v1.md#finding) | The full comparison, rank grids including central cuts, iteration, singular rectangular inputs and the precise limitations without stabilization. |
