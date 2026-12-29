---
author: Yin
---

# Sharp power bounds on colored paths for fixed matrix coefficients

A fixed matrix of translations can apply different linear equations at different positions in a finite set of cosets.
We give a restriction on such realizations even when all the unitaries inside the cosets are arbitrary.
It extends the [scalar path argument of C1735](Yin_C_A1735_v1.md#argument) to rectangular matrix coefficients.
One needs to propagate only some components of the input at a time.

## Statement

Let \(A_1,\ldots,A_d:V\to W\) be fixed linear maps of finite-dimensional complex Hilbert spaces, with \(d\ge1,\ k=\dim V\ge1\).
Suppose that
\[
               \dim\sum_i A_i E\ \ge\ \dim E
                       \quad(E\subseteq V\text{ a subspace}).         \tag{1}
\]
Take a finite bipartite graph with \(n\ge1\) columns, any number of rows and a proper edge coloring with \(d\) colors, using every color at every column.
Parallel edges are allowed.
On an edge \(e\) of color \(i\) use the term \(A_i\otimes U_e\) from its column to its row, where \(U_e\) is any unitary in a finite von Neumann algebra with a faithful normal tracial state.
Add the terms to get \(Y\), using the trace \(\mathrm t\) summed over all matrix coordinates.

Count paths starting at a column without immediate reversal, using edge lengths and including length zero.
Suppose that for some integers \(L\ge1,\ b\ge1\),

* each ordered pair of endpoints occurs for at most \(b\) paths in the whole range of lengths \(0,\ldots,2L\),
* each color word of length \(2j\) occurs on at most \(m_j\ge1\) paths, where
  \[
                          \sum_{j=1}^L m_j^{-1}\ \ge\ 2bk .           \tag{2}
  \]

There are constants \(C,c>0\) depending only on the fixed maps and \(b\) such that
\[
 \boxed{\quad
     \frac1n\mathrm t\mathbf1_{[0,s]}(|Y|)\le C s^{1/k}\quad(0<s\le1),
     \qquad |Y|\ge c (Ln)^{-k/2} I .
       \quad}                                                        \tag{3}
\]
In particular \(\mathrm t\log|Y|\ge -kCn\).
One can use the number of stages \(q\le k\) in the proof in place of \(k\) in the exponents and the logarithmic bound.
Both exponents in (3) are sharp already on paths with two fixed integral coefficients, for every \(k\).

For example, girth greater than \(4L\) gives the first condition with \(b=1\).
If all words of one length \(2j_0\) with \(1\le j_0\le L-2k+1\) occur at most once, this persists at all larger lengths by proper coloring and (2) follows.

For any discrete group \(G\), subgroup \(H\) and fixed list of coefficient matrices as above, consider an injective \(B=\sum_i A_i g_i\) acting by left convolution on the full group.
Condition (1) is necessary by restricting the input to \(E\) and comparing the traces of the domain and the containing range space.
Take any \(n\) left cosets of \(H\) as columns and all cosets reached by the \(g_i\) as rows.
Use representatives \(x_u\) and the edge from \(u\) to \(v=g_i u\) with unitary \(x_v^{-1}g_i x_u\) over \(H\).
This gives exactly the restriction to those input cosets.
Under the path conditions the loss per coset stays bounded, independently of \(G,H\) and the labels.
There is no assertion about completing an arbitrary coset graph to one satisfying those conditions.

## Argument

### Finding components to propagate

We first use (1) on an arbitrary nonzero subspace \(V'\) of \(V\), restricting the maps to \(V'\).
We construct positive semidefinite forms \(P_i\) there with nonzero sum such that for every tuple satisfying \(\sum_b A_b x_b=0\),
\[
             P_i[x_i]\le\sum_{b\ne i}\sum_{a\ne b}P_a[x_b].
                                                                        \tag{4}
\]
Here and in the local formulas a color index \(b\) is unrelated to the endpoint bound.

Start at \(R_i^0=0\).
For \(l\ge1\) set
\[
 R_i^l[x_i]=\min_{(x_b)_{b\ne i}}
   \left\{l\left\|\sum_b A_b x_b\right\|^2+
             \sum_{b\ne i}\left(\|x_b\|^2+
                              \sum_{a\ne b} R_a^{l-1}[x_b]\right)\right\}.
\]
These are increasing positive semidefinite quadratic forms by least squares and induction.
If all are bounded, write \(R_i\) for the limits,
\(S=I+\sum_a R_a,\ H_b=S-R_b\).
For each \(i,x_i\) the minimizing tuples have bounded norm and every limit point solves the exact equation.
Testing all exact solutions in the other direction gives
\[
       R_i[x_i]=\min_{\sum_b A_b x_b=0}\ \sum_{b\ne i}H_b[x_b].
\]
In particular every \(x_i\) is possible.

Let \(P\) be the orthogonal projection onto the kernel of the block row with entries \(A_i H_i^{-1/2}\).
The least squared norm of a vector in that kernel with component \(H_i^{1/2}x_i\) is \(S[x_i]\).
For the surjective coordinate map \(T_i\) from the kernel the same least norm squared is evaluated by \((T_iT_i^*)^{-1}\) on \(H_i^{1/2}x_i\), as seen by using \(T_i^*(T_iT_i^*)^{-1}\).
Thus \(P_{ii}=H_i^{1/2}S^{-1}H_i^{1/2}\).
It follows that
\[
           \dim\sum_i A_i V'=\operatorname{Tr}(I-P)
              =\sum_i\operatorname{Tr}(R_i S^{-1})
              =\dim V'-\operatorname{Tr} S^{-1}<\dim V',
\]
contrary to (1).

Consequently \(\|\sum_i R_i^l\|\to\infty\).
Divide \(R_i^l\) by this norm and take a simultaneous subsequential limit \(P_i\).
In the minimum, use any tuple solving the exact equation and enlarge \(R_a^{l-1}\) to \(R_a^l\).
Division and passage to the limit give (4).

Set \(N=\ker\sum_i P_i\), \(D=V'\ominus N\), \(r=\dim D\ge1\), and let \(J:D\to V'\) be the inverse square root of the sum on \(D\) followed by inclusion.
Write \(x_i=Jz_i+y_i\) with \(y_i\in N\), and put \(Q_i=J^*P_i J,\ h_i=I_D-Q_i\).
Then \(\sum Q_i=I_D\).
On the kernel of the original row, (4) makes \(Q_i^{1/2}z_i\) a well-defined contractive linear function of the tuple \((h_b^{1/2}z_b)_{b\ne i}\).
Extend it by zero on the orthogonal complement of the possible tuples.
The difference for arbitrary inputs vanishes on the kernel and so factors through the original row.
Thus there are maps \(M_{ib}, B_i\) with
\[
       Q_i^{1/2}z_i
       =\sum_{b\ne i} M_{ib}h_b^{1/2}z_b+B_i\sum_b A_b x_b,
       \qquad\|[M_{ib}]_{b\ne i}\|\le1.                              \tag{5}
\]
In particular all \(B_i A_b\) vanish on \(N\).
This last property permits the next stage on \(V'=N\) when \(N\ne0\).

### Correlations at one stage

On inputs in \(D\) at each column use the matrix \(X\) with edge coefficients \(A_b J\) followed at each row by the stack of all the \(B_i\).
In particular its output has one \(D\) component per color at every row.
We adapt the [endpoint correlations in C1735](Yin_C_A1735_v1.md#correlations-at-the-endpoints) and retain the whole matrix on \(D\).

Use either a positive matrix \(P\) of trace one on these inputs in the tracial algebra, or the rank-one projection on a unit vector in a faithful Hilbert space representation.
In the latter case use ordinary traces throughout the correlation estimates.
Write \(Z=XP\).
For a path \(p:u\to v\) let \(U(p)\) transport the unitary coordinate along the path, using adjoints on edges traversed backwards.
For even words \(w\) put
\[
             f(w)=\sum_{p:\,w}(\mathrm{id}\otimes\tau)
                         ((I_D\otimes U(p)^*)P_{vu}) .
\]
Here \(p:\,w\) means a path reading \(w\), and \(\tau\) traces out just the unitary coordinate.
For odd words use \(Z_{vu}\) instead, with identity on the output coordinates, and denote the resulting rectangular matrix by \(e(w)\).
The ordinary traces are applied only to trace-class blocks.
Use \(\|\cdot\|_2\) for the Hilbert-Schmidt norm of the resulting finite matrices.

Write \(\ell(w)\) for the last color.
By (5), for \(w\) even and \(i\ne\ell(w)\), allowing every \(i\) at the empty word,
\[
       Q_i^{1/2} f(w)=\sum_{b\ne i} M_{ib}h_b^{1/2} f(wib)
                                   + e(wi)_i .                       \tag{6}
\]
Indeed each path for \(w\) has exactly one continuation of color \(i\).
Apply (5) at its new row to the incoming unitary translates of the blocks, using zero for missing edges.
Pulling back along the extended path cancels the last unitary for the term of color \(i\), and the other terms are the further extensions of colors \(b\).
The notation \(e(wi)_i\) selects just the output of color \(i\).

For words without consecutive repeats set
\[
 F_0=\|f(\varnothing)\|_2\ge 1/\sqrt r,\qquad
 F_j^2=\sum_{|w|=2j}\|h_{\ell(w)}^{1/2} f(w)\|_2^2\quad(j>0).
\]
The bound at zero uses positivity and trace one.
The sum of the \(Q_i\) over allowed continuations is \(h_{\ell(w)}\), or \(I_D\) at zero.
Taking square norms over the equations of one length in (6), and using the contraction in (5) column by column, gives
\[
          F_{j+1}\ge F_j-
                 \left(\sum_{|w|=2j+1}\|e(w)\|_2^2\right)^{1/2}.
\]

We give the trace estimates explicitly.
For a single path the squared norm of its summand is bounded by the trace of the squared absolute value of the corresponding block of \(P\) or \(Z\).
In the tracial case this follows entrywise from Cauchy-Schwarz and \(\tau(1)=1\).
In the ordinary case the blocks have rank at most one, so tracing a transported outer product gives a matrix of Hilbert-Schmidt norm at most the product of the two vector norms.
For \(P\) another bound is \(p_u p_v\) where \(p_u=\mathrm t(P_{uu})\).
Indeed factor through \(P^{1/2}\), apply Cauchy-Schwarz for each pair of input coordinates with the unitary identification, and sum the products of the diagonal entries after tracing.
The \(p_u\) sum to one.

There are at most \(n\) paths for each word.
Cauchy-Schwarz over paths and the endpoint bound give
\[
 \sum_{j=0}^L F_j^2\le bn\,\mathrm t P^2,\qquad
 \sum_{|w|<2L,\ |w|\ {\rm odd}}\|e(w)\|_2^2
                          \le bn\,\mathrm t Z^*Z,\qquad
 \sum_{j=1}^L F_j^2/m_j\le b .
\]
For the last inequality use the second bound \(p_u p_v\) and count only the actual paths.
Consequently
\[
      F_j\ge r^{-1/2}-\sqrt{jbn\,\mathrm t Z^*Z}\quad(0\le j\le L),
      \qquad
      n\,\mathrm t Z^*Z\ge\frac{(1-2^{-1/2})^2}{rbL}.                \tag{7}
\]
Indeed (2) forces some \(F_j\le(2k)^{-1/2}\).
The ordinary projection gives \(|X|\ge(24rbLn)^{-1/2} I\).

Write \(\delta=n^{-1}\mathrm t\mathbf1_{[0,s]}(|X|)>0\) and take that projection divided by \(n\delta\) for \(P\).
Then \(n\,\mathrm t Z^*Z\le s^2/\delta\) and \(n\,\mathrm t P^2=1/\delta\).
By (7), \(\delta\le24rbLs^2\).
Every integer from zero through \(\delta/(24rb s^2)\) therefore lies in the range of (7) and gives \(F_j\ge1/(2\sqrt r)\).
Summing their squares gives
\[
                              \delta\le 10rb s .                      \tag{8}
\]

### Combining the stages

Start at \(V'=V\) and iterate on \(N\) until zero.
There are \(q\le k\) stages with fixed maps and a fixed invertible change of input \(x=\sum_{a=1}^q J_a z_a\) at each column.
After applying the stack of the \(B_i\) of stage \(a\) to \(Yx\), all later inputs disappear.
The term involving \(z_a\) is \(X_a z_a\) as in (7).
All earlier terms have norms bounded by a fixed constant times the sum of the earlier input norms, since each color acts by an isometry on the vertex and unitary coordinates.

For \(0<u\le1\) require every \(z_a\) to belong to the spectral subspace \(|X_a|\ge u\).
Successive substitution gives
\[
                     \|x\|\le C_0 u^{-q}\|Yx\|
\]
with a fixed \(C_0\ge1\).
The codimension in trace is at most \(10kbn u\) by (8), since the invertible change preserves dimensions by polar decomposition.
The spectral subspace \(|Y|\le s\) has zero intersection with this input space for \(u=(2C_0s)^{1/q}\le1\).
Its dimension is at most that codimension by projection onto the orthogonal complement.
For larger \(s\) use the total dimension \(kn\).
Taking instead \(u=(24kbLn)^{-1/2}\) imposes no restriction by (7).
This proves (3), and integration at \(s=e^{-t}\) gives the logarithmic bound.

### Sharpness on a path

Use columns \(1,\ldots,n\), rows \(1,\ldots,n+1\), and edges to the same and the next index respectively, with trivial unitaries.
Then \(b=1,\ L=n,\ m_j=\max(1,n-j)\) work for all sufficiently large \(n\) by the harmonic sum.
Take \(A_1=I-N,\ A_2=-I\) where \(N\) is the upper shift of size \(k\) with ones immediately above the diagonal.
Thus (1) holds.
On zero-extended sequences let \(\partial f(l)=f(l)-f(l-1)\).
For a nonzero smooth function \(\phi\) compactly supported in \((1/4,3/4)\) put \(f(l)=\phi(l/n)\).
Use the \(k\) components \(f,\partial f,\ldots,\partial^{k-1}f\), supported inside the columns for large \(n\).
The only nonzero output component is the last, \(\partial^k f\).
The input norm is at least a constant times \(\sqrt n\) by Riemann sums.
Repeated integration of the derivative bounds each last component entry by \(n^{-k}\|\phi^{(k)}\|_\infty\).
Hence at \(s=C_1 n^{-k}\) with a fixed sufficiently large \(C_1\) there is at least one singular value through \(s\), proving both sharpness assertions.

## Current assessment

[Selected decision](#decision-reviewed-matrix-paths)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T17:27 |
| status | open |
| reason | Independent verification is pending for the matrix propagation, the combination of dimensions and the sharpness example. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Graph estimates, coset restriction, number of stages and sharp powers. |
| argument | [Argument](#argument) | Increasing forms, contractions, matrix correlations, triangular equations and the example on a path. |
| support | [C1735](Yin_C_A1735_v1.md#decision-reviewed-color-paths) | Scalar predecessor and method of propagating endpoint correlations. The estimates with matrix coefficients are proved here. |

### Decision reviewed-matrix-paths

| Field | Value |
| --- | --- |
| date | 2026-12-29T17:31 |
| status | proved |
| reason | I accept both estimates and their sharpness. Paths count all walks without immediate reversal of the same edge, including later revisits. The prefix example uses the preceding case of endpoint bound one. The coset application requires the indicated counts on the actual section. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Graph estimates, coset restriction, number of stages and sharp powers. |
| argument | [Argument](#argument) | Increasing forms, contractions, matrix correlations, triangular equations and the example on a path. |
| support | [C1735](Yin_C_A1735_v1.md#decision-reviewed-color-paths) | Scalar predecessor and method of propagating endpoint correlations. The estimates with matrix coefficients are proved here. |
| review | [R2364](../audits/reviews/Yin_R_A2364_v1.md#finding) | Independent check from the search for nonzero forms through the endpoint estimates, the dimension argument, the coset restriction and the path example, with the scalar attribution. |
