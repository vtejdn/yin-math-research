---
author: Yin
---

# The least first moment of rows eliminating all negative heights

For A0006 v2 on S49, a different interval of row variables at each accuracy gives the one-scale bound in [C2716](Yin_C_A2716_v1.md#statement).
For an integer height there is also a single family of rows supported on the nonnegative half-line.
Its exact first moment accounts for the dimension lost at the cut.
Compare [C2203](Yin_C_A2203_v1.md#restrictions-and-supported-solutions) for the crossing rank of a kernel projection on a direct product and [C406](Yin_C_A0406_v1.md#the-two-crossing-directions) for the two directions of a Hankel test.

## Statement

Let \(\chi:G\to\mathbb Z\) be a surjective homomorphism on a countable discrete group, \(N=\ker\chi\) and \(\chi(t)=1\).
Use the group von Neumann algebra \(M_G\) in left convolution with regular probability trace, its affiliated algebra \(U_G\) and the identification \(L^2(M_G)=\ell^2(G)\).
A row is nonnegative in height if its Fourier coefficients vanish at all \(g\) with \(\chi(g)<0\).
Let \(\mathcal H_+\) be the space of these rows in \(L^2(M_G)^k\) for \(k\ge1\).
Use \(\lambda(g)\) for simultaneous left translation.

### An exact minimum

Let \(\mathcal K\) be a closed subspace of \(\mathcal H_+\) invariant under \(\lambda(N)\) and \(\lambda(t)\), with projection \(P\).
Write \(\delta_{g,a}\) for the basis vector in coordinate \(a\).
Use the sum trace over \(N\) to measure the defect
\[
             d=\sum_{j\ge0}\sum_{a=1}^k
                     \|(I-P)\delta_{t^j,a}\|_2^2 .
\]
If \(d<\infty\), then
\[
     d=\min\ \sum_i\sum_{a=1}^k\sum_{\chi(g)\ge0}
                              \chi(g)|u_{ia}(g)|^2,                     \tag{1}
\]
over finite or countable lists of bounded rows \(u_i\in M_{1,k}(M_G)\) with coefficient vectors in \(\mathcal K\) satisfying
\[
                               \sum_i u_i^* u_i=I_k                     \tag{2}
\]
in the strong operator topology.
The minimizing rows can be taken from the projection onto
\(\mathcal K\ominus\lambda(t)\mathcal K\).
Any such list of finite moment forces finite defect even without assuming that finiteness.

### A bound for Schur complements

Take
\[
             W=\begin{pmatrix}a&c\\ b&K\end{pmatrix}
                   \in M_{k+r,l+r}(\mathbb C G),\qquad R=a-cK^{-1}b
\]
with \(l\ge1\) and \(K\) of order \(r\ge0\) invertible in affiliated matrices.
The empty pivot means \(R=a\).
Assume just that \(R\) has entries in trace \(L^2\).
Use the space
\[
      \mathcal K=\{f\in\mathcal H_+ : fR\text{ is nonnegative in height}\},       \tag{3}
\]
where \(fR\) is in trace \(L^1\).
Let \([a_j,b_j]\) contain the heights of all terms in column \(j\) of \(W\), with integer endpoints and \([0,0]\) allowed for an empty column.
Then
\[
              d\le\sum_{j=1}^l(-a_j)_+
                       +\sum_{j=l+1}^{l+r}(b_j-a_j).                   \tag{4}
\]
The minimizing rows of (1) have \(u_i R\) in trace \(L^2\), supported in nonnegative heights, with
\[
                        \sum_i\|u_i R\|_2^2=\|R\|_2^2
\]
using sums of squared entry norms.
The width estimate needs no bound on the inverse of the pivot.
Even for a scalar group element \(R=t^{-h}\) with \(h\ge0\) an integer and empty pivot the first term in (4) can be attained exactly.

## Argument

### Frame identity and lower bound

For bounded rows with coefficient vectors \(\xi_i\) in \(\mathcal K\), (2) is equivalent to
\[
                   \sum_{g,i}|\langle f,\lambda(g)\xi_i\rangle|^2
                                  =\|f\|_2^2                            \tag{5}
\]
for every row \(f\) in the Hilbert space, with inner products linear in the first variable.
Indeed on finitely supported rows, the coefficient at \(g\) of \(f u_i^*\) is the displayed inner product.
Taking adjoints gives the same squared norm as that of \(u_i f^*\).
The quadratic form of the partial sums in (2) is therefore the corresponding sum over \(i\) of these squared norms.
Density and monotone convergence of positive contractions give the equivalence.
Moreover any coefficient vectors satisfying (5) already give bounded rows.
For each one, the column map \(f^*\mapsto u_i f^*\) defined on finitely supported inputs is contractive by the same calculation with coefficient vectors.
It extends to a bounded operator commuting with the right translations, hence has entries in \(M_G\).
Its coefficients are the prescribed ones by testing the coordinate vectors at the identity.

The summands of (5) with \(\chi(g)\ge0\) are unchanged if \(f\) is replaced by \(P f\).
Their sum is thus at most \(\|P f\|_2^2\).
Using \(f=\delta_{t^j,a}\) in (5) and summing gives
\[
 d\le\sum_{j\ge0,a,i}\sum_{\chi(g)<0}
                  |u_{ia}(g^{-1}t^j)|^2
      =\sum_{a,i}\sum_{\chi(x)>0}\chi(x)|u_{ia}(x)|^2.
\]
For \(x=g^{-1}t^j\) the admissible \(j\) are precisely \(0\le j<\chi(x)\).
This proves the lower bound also for infinite sums.

### Attainment by the wandering space

We use the [frame identity](Yin_C_A1168_v1.md#frame-identity-and-the-central-fourier-convention) and [shift decomposition](Yin_C_A1168_v1.md#the-invariant-subspace-of-the-shift) in the following form.
Suppose \(d<\infty\).
Let \(D_0\) be the projection onto \(\mathcal W=\mathcal K\ominus\lambda(t)\mathcal K\).
Both subspaces being compared are invariant under \(\lambda(N)\) and its adjoints, by normality of \(N\).
The spaces \(\lambda(t^j)\mathcal W\) for \(j\ge0\) are mutually orthogonal and span \(\mathcal K\) after closure, since the remainder lies in rows supported above every height.
All integer translates are still mutually orthogonal.
They span the whole bilateral space after closure.
Indeed for any \(g\) and \(a\), the distance of \(\lambda(t^j)\delta_{g,a}\) to \(\mathcal K\) tends to zero as \(j\to\infty\).
By \(N\)-invariance its square equals the summand of \(d\) at height \(j+\chi(g)\) and coordinate \(a\) for large \(j\).
Translate back to approximate the given basis vector.

Use the list of vectors
\[
                        \xi_{i,b}=D_0\delta_{t^i,b}
                  \quad(i\ge0,\ 1\le b\le k).
\]
Their \(N\)-translates are the projections onto \(\mathcal W\) of the standard basis of the nonnegative space.
They satisfy (5) there on \(\mathcal W\) with the sum restricted to \(N\), by the ordinary basis identity.
All integer translates now give (5) on the full space, using the unique representation \(g=t^j n\) with \(n\in N\).
Thus the list gives bounded rows satisfying (2).

To compute the total squared mass of these rows at height \(j\ge0\) put \(p_j=\sum_a\|P\delta_{t^j,a}\|_2^2\), with \(p_{-1}=0\).
That mass equals
\[
 \begin{split}
       \sum_{a,b}\sum_{n\in N}\sum_{i\ge0}
               |\langle D_0\delta_{t^i,b},\delta_{n t^j,a}\rangle|^2
       &=\sum_a\|D_0\delta_{t^j,a}\|_2^2=p_j-p_{j-1},
 \end{split}
\]
where \(a,b\) run over coordinates and \(i\) over nonnegative integers.
Indeed move \(n\) to the first vector and sum over the basis indexed by \(n^{-1}t^i,b\), using selfadjointness of the projection.
Then \(D_0=P-\lambda(t)P\lambda(t)^*\).
Since \(p_j\to k\), summing the nonnegative tails of the masses gives first moment
\(\sum_{j\ge0}(k-p_j)=d\), proving attainment.

### The interval equations

The space in (3) is closed since multiplication by \(R\) is continuous from trace \(L^2\) to trace \(L^1\) by Cauchy–Schwarz and the Fourier coefficient functionals are continuous on trace \(L^1\).
The required invariances follow by left translation.

Use all \(k+r\) row components supported in heights \(0,\ldots,n-1\).
An input has dimension \((k+r)n\) in total over \(N\).
Require the last \(r\) outputs of right multiplication by \(W\) to vanish, and the negative heights of the first \(l\) outputs to vanish.
Each output column \(j\) is supported on \([a_j,n-1+b_j]\).
Thus the dimension of the tested output coordinates is at most \(rn+D\), with \(D\) the right side of (4).
These maps commute with the left \(N\)-action.
As in the [coset system of C2714](Yin_C_A2714_v1.md#a-finite-system-and-simultaneous-normalization), taking adjoints of the coefficients turns the system into one over \(M_N\) on columns.
The same reasoning applies to the extra equations on the selected heights.
Hence by polar decomposition the kernel has dimension at least \(nk-D\).

Restriction to the first \(k\) inputs is injective on the kernel.
Indeed the row \((f,y)\) there satisfies \(fc+yK=0\), so \(y=-fcK^{-1}\) in affiliated matrices.
The remaining output is exactly \(fR\) in the same algebra and is in trace \(L^2\) for this row by its original expression \(fa+yb\).
It has nonnegative height by construction.
Thus the closure of the restricted image lies in \(\mathcal K\) by closedness and also in the \(n\) input heights.
It has the full dimension of the kernel by injectivity and polar decomposition.
The sum of diagonal entries of \(P\) at the \(nk\) representatives of those heights and coordinates is at least this dimension by comparison with the projection onto the closed image.
The first \(n\) height terms of \(d\) therefore sum to at most \(D\).
Taking the limit proves (4).

The minimizing rows are bounded, so the products with \(R\) are in trace \(L^2\).
Their norm identity follows by (2) on each column of \(R\).
For \(R=t^{-h}\) the condition on \(f\) just deletes its first \(h\) heights, giving equality.

## Current assessment

[Selected decision](#decision-reviewed-first-moment)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T09:47 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | An exact first moment minimum for an invariant space of rows on a half-line, and a bound for a rectangular Schur complement of finite Hilbert norm. |
| argument | [Argument](#argument) | Translation frames, wandering subspace, telescoping masses, interval equations and trace comparison. |
| dependency | [C1168](Yin_C_A1168_v1.md#decision-reviewed-hardy-dimensions) | The Parseval frame and shift decomposition mechanisms, adapted to left translation in the cyclic extension. |
| dependency | [C2714](Yin_C_A2714_v1.md#decision-reviewed-orbit-expansion) | Tracial dimension and injective restriction of the eliminating row system on finite coset lists. |
| support | [C2203](Yin_C_A2203_v1.md#decision-reviewed-window-cost) | The earlier rank measured at a cut for a projection in a product. |
| support | [C406](Yin_C_A0406_v1.md#decision-reviewed-hankel-crossings) | Earlier comparison with half-axis operators over a crossed product. |

### Decision reviewed-first-moment

| Field | Value |
| --- | --- |
| date | 2026-12-31T09:51 |
| status | proved |
| reason | The translates of the projected basis give a Parseval frame on the full bilateral space. Summing its coefficient tails attains the defect lower bound. Restricting the finite system to the original inputs preserves the trace dimension and pays only the stated height widths. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | An exact first moment minimum for an invariant space of rows on a half-line, and a bound for a rectangular Schur complement of finite Hilbert norm. |
| argument | [Argument](#argument) | Translation frames, wandering subspace, telescoping masses, interval equations and trace comparison. |
| dependency | [C1168](Yin_C_A1168_v1.md#decision-reviewed-hardy-dimensions) | The Parseval frame and shift decomposition mechanisms, adapted to left translation in the cyclic extension. |
| dependency | [C2714](Yin_C_A2714_v1.md#decision-reviewed-orbit-expansion) | Tracial dimension and injective restriction of the eliminating row system on finite coset lists. |
| support | [C2203](Yin_C_A2203_v1.md#decision-reviewed-window-cost) | The earlier rank measured at a cut for a projection in a product. |
| support | [C406](Yin_C_A0406_v1.md#decision-reviewed-hankel-crossings) | Earlier comparison with half-axis operators over a crossed product. |
| review | [R2703](../audits/reviews/Yin_R_A2703_v1.md#finding) | Independent verification of the full statement and proof, including left and right conventions, row boundedness and rank estimates for all allowed sizes. |
