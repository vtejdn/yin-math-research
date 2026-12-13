---
author: Yin
---
# Polynomial loss per matrix coordinate on one finitely presented torsion-free group

The main agent developed this construction for Yin on 13 December 2026 UTC for the [complexity question in A0006](../tasks/Yin_T_A0006_v2.md#contract) and the [coefficient comparison in S24](../strategies/Yin_S_A0024.md#current-question).
It combines the simultaneous prime pivots in [C478](Yin_C_A0478_v1.md#combining-the-congruences) with the torsion-free [factorizations of C479](Yin_C_A0479_v1.md#statement).
The delegate constructing the latter suggested using the Promislow relator matrix to obtain a scalar on a kernel.
Here tensor powers put that scalar on a proportion tending to one.
The complement is chosen to give an absolutely summable inverse.

## Statement

Let \(U\) be the fixed finitely presented torsion-free group of [C413](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words).
Use left convolution, regular dimension from the sum of the group traces on the matrix diagonal, and \(\mathcal P\) for the logarithmic Fuglede–Kadison determinant omitting zero singular values.
The norm \(\|\cdot\|_{\ell^1}\) sums the absolute values over all entries and group labels.

For every sufficiently large even integer \(N\) let
\[
  q_N=\prod_{\sqrt N<p\le N}p\quad(p\text{ prime}),\qquad
  l=\lfloor(\log_2 N)/16\rfloor,\qquad d=2^l .
\]
There are \(A_N\in M_{k_N}(\mathbb ZU)\) invertible in \(M_{k_N}(\ell^1(U))\) such that
\[
 \begin{split}
        &N^2< k_N\le N^{1242},\qquad
               k_N\le\|A_N\|_{\ell^1}\le N^{10000},\\
        &\frac{\mathcal P_U(A_N)}{k_N\log q_N}\longrightarrow -1,
             \qquad  \mathcal P_U(A_N)\le -k_N N/4 .                \tag{1}
 \end{split}
\]
On a common subspace of dimension at least \(k_N(1-2/d)\) both \(A_N\) and \(A_N^*\) act by \(-d^4/q_N\).
In particular \(A_N^*A_N\) is a positive invertible integral matrix with rational eigenvalue \(d^8/q_N^2\) of reduced denominator \(q_N^2\) on at least this dimension.

Thus even on \(U\) no constant \(C_U\) gives the bound
\(\mathcal P(A)\ge-C_U k\log(2+\|A\|_{\ell^1})\)
in all sizes, and the loss per coordinate is at least \(\|A_N\|_{\ell^1}^{1/10000}/4\) on this family.
This does not settle a fixed-size logarithmic bound on a torsion-free group.
The example gives neither a fractional dimension nor a failure of individual determinant class.

## Argument

### An integral matrix with zero augmentation

Let \(K\) be the torsion-free Promislow group and \(W\in M_2(\mathbb ZK)\) the [matrix in C465, (4)](Yin_C_A0465_v1.md#a-rank-one-matrix-with-augmentation-four-times-the-identity).
It has regular rank one, augmentation \(4I_2\) and coefficient norm at most twelve by its displayed entries.
The group is finitely presented with a free abelian subgroup of rank three and index four.
On \(K^l\) let \(V=W^{\otimes l}\) in size \(d\), using a separate direct factor for each tensor.
The projection onto its closed range is the tensor of the range projections, by density of the algebraic tensor products.
Its trace is consequently one.
Put
\[
            S=V^*V,\qquad y=d^4 I_d-S .
\]
Then \(\dim\ker S=d-1\), \(\|S\|_{\ell^1}\le 12^{2l}\le d^8\), and \(\varepsilon(S)=16^l I_d=d^4 I_d\), where \(\varepsilon\) is augmentation.
Every entry of \(y\) has zero augmentation.
In particular
\[
            y=\sum_{\alpha=1}^J n_\alpha E_{i_\alpha j_\alpha}(1-g_\alpha),
 \qquad   1\ne g_\alpha\in K^l,\quad n_\alpha\in\mathbb Z,\quad
                       J\le 2d^8 .                                  \tag{2}
\]
Use one term per nonidentity label and entry, collecting the terms at the identity by augmentation.
All \(g_\alpha\) have infinite order.

### The same target at many primes

Write \(\mathcal S_N\) for the primes in the displayed product and \(q=q_N\).
We have \(\log q\ge N/2\) for all sufficiently large even \(N\).
Indeed \(\binom N{N/2}\ge 2^N/(N+1)\), and each prime power up to \(N\) contributes at most one to the exponent of its prime in the factorial ratio, by the floor formula.
The primes up to \(\sqrt N\) therefore account for at most \(\sqrt N\log N\) in the logarithm.
Each remaining prime occurs with exponent at most one.

For each \(p\in\mathcal S_N\) use the groups and the pair for \(1-s_p\) of [C479, (1)](Yin_C_A0479_v1.md#statement), writing \(s_p\) for its central infinite cyclic element and \(t_p,r_p\) for the corresponding output and intermediate dimensions.
Take the direct product of these groups with \(K^l\).
For each \(p,\alpha\) adjoin a stable letter sending \(s_p\) to \(g_\alpha\) by conjugation, using just the isomorphism of their infinite cyclic subgroups.
All groups and words survive each step by [HNN normal form](../literature/pdf/DW13--arxiv-v3.pdf#page=24).
The extensions remain torsion-free because a cyclically reduced word with a stable letter has nontrivial reduced positive powers, and every element is conjugate to a cyclically reduced one.
Only finitely many groups and letters are needed for each \(N\).
This gives a finitely presented torsion-free group \(G_N\) containing all the specified subgroups.
Conjugation supplies a factorization of \((1-g_\alpha)I_{t_p}\) over \(\mathbb F_pG_N\) through \(r_p\) coordinates.
We require no commutation of \(g_\alpha\) with the conjugated factors.

Put \(t=\max_p t_p\), so \(N^2<t\le12 N^{1241}\) by \(1\le r_p\le t_p/p^4\).
Take \(\lceil t/t_p\rceil\) diagonal copies of each factorization and select the first \(t\) output rows and input columns.
To implement each term of (2) insert the row and column blocks at \(i_\alpha,j_\alpha\), multiplying the row factor by \(n_\alpha\).
Concatenation of these factorizations gives \(y\otimes I_t\) modulo \(p\).
Multiply the left factor by the inverse of \(q/p\) in \(\mathbb F_p\) and choose representatives between zero and \(p-1\).
We obtain integral \(L_p,R_p\) of sizes \(dt\times b_p\) and \(b_p\times dt\) with
\[
 \begin{split}
    &(q/p)L_pR_p\equiv y\otimes I_t\pmod p,\qquad
          b_p= Jr_p\lceil t/t_p\rceil\le4d^8t/p^4,\\
    &b=\sum_p b_p\le4d^8t/N\le4t/\sqrt N .                         \tag{3}
 \end{split}
\]
The term count of each factor is at most \(2d^8(2t)p^{3714}\) using the total support bound in C479.
Hence each coefficient norm is at most \(N^{4960}\) for large \(N\), by \(d^8\le\sqrt N\), \(t\le12N^{1241}\) and \(p\le N\).

### The integral matrix and its inverse

Define the rational group-ring matrix
\[
             F=\frac{d^4}{q} I_d+(1-1/q)S
                   =S+q^{-1}y .                                    \tag{4}
\]
Here invertibility is asserted in the operator algebra.
It also holds over \(\ell^1(K^l)\).
Indeed \(F\ge(d^4/q)I_d\) and \(\|F\|\le d^4+d^8\).
For \(c>d^4+d^8\) the matrix \(T=I_d-F/c\) has operator norm \(\rho<1\).
The support of \(T^j\) in \(K^l\) has size at most \(C_l(1+j)^{3l}\), with the constant allowed to depend on the fixed support.
To see this use a finite transversal to the normal free abelian subgroup of rank \(3l\).
Multiplying on the right by a support element changes the abelian part of a word in the form \(u r\), with \(r\) a transversal element, by one of a finite list of increments from the transition table for \(r\).
Thus the abelian coordinates are \(O(1+j)\).
Cauchy–Schwarz on the at most \(d^2 C_l(1+j)^{3l}\) coefficients and the bound \((\operatorname{tr}((T^j)^*T^j))^{1/2}\le\sqrt d\,\rho^j\) imply \(\sum_j\|T^j\|_{\ell^1}<\infty\).
The Neumann series gives \(F^{-1}\in M_d(\ell^1(K^l))\).
No uniform bound on this inverse is claimed.

Let \(P=\bigoplus_p pI_{b_p}\), concatenate the \(L_p\) into \(L\) horizontally and the \(R_p\) into \(R\) vertically, and form
\[
          Z=\sum_p p^{-1}L_pR_p-F\otimes I_t,\qquad
          A_N=\begin{pmatrix}P&R\\ L&Z\end{pmatrix}.                 \tag{5}
\]
All coefficients of \(q Z\) are integers.
For each \(p\mid q\), only the \(p\)-term and the \(y\)-term remain on reduction and they cancel by (3).
Since \(q\) is squarefree, \(Z\) is integral.
The Schur complement of \(P\) is \(-F\otimes I_t\), proving invertibility over \(\ell^1(G_N)\) by elementary elimination.
The size \(k_N=dt+b\) satisfies \(N^2<k_N\le N^{1242}\) for all sufficiently large \(N\) by (3).
Each row is nonzero, so the coefficient norm is at least \(k_N\).
The bounds on the factors in (3), \(\|F\|_{\ell^1}\le d^5+d^8\) and \(|\mathcal S_N|\le N\) give
\[
       \|A_N\|_{\ell^1}\le Nb+2N^{4961}+N^{9921}+t(d^5+d^8)
                           \le N^{10000}.
\]

### Logarithm and eigenspace

On the kernel of \(S\) of dimension \(d-1\), \(F\) equals \(d^4/q\).
On its orthogonal complement of dimension one the spectrum lies in \([d^4/q,d^4+d^8]\).
It follows that
\[
 \mathcal P(F)=-(d-1)\log q+O(d\log d+\log q).
\]
The two elimination shears in (5) have determinant one, since each is conjugate to its inverse by a diagonal sign matrix.
By [bounded multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation),
\[
      \mathcal P(A_N)=\sum_p b_p\log p+t\,\mathcal P(F).
\]
The sum is at most \(b\log N\).
Dividing by \(k_N\log q\) and using (3), \(d\to\infty\), and \(\log q\ge N/2\) gives the limit and the asserted inequality in (1).

In \(\ker(S\otimes I_t)\) intersect the kernels of \(R\) and \(L^*\).
The resulting space has dimension at least \((d-1)t-2b\), since the combined map has at most \(2b\) rows.
For large \(N\) this is at least \(k_N(1-2/d)\) by \(3b\le t\).
On the copy of that space with zero component in the first block, both \(A_N\) and \(A_N^*\) act by \(-d^4/q\), by (4) and (5).
The denominator assertion follows from \(q\) odd and \(d\) a power of two.

Finally use the [universal group in C413](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words) to embed each \(G_N\) in the same \(U\).
The right-coset decomposition preserves the trace and every spectral calculation above.
Extension by zero preserves the absolutely summable inverse and the coefficient norm.
This completes the proof.

## Current assessment

[Selected decision](#decision-reviewed-torsion-free-loss)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-13T18:16 |
| status | open |
| reason | The common target and the near-full dimension estimate in the growing-size construction await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Polynomial loss per coordinate, absolute summability of the inverse and the reducing subspace on a fixed torsion-free group. |
| argument | [Argument](#argument) | Tensor powers, cyclic identifications, simultaneous residues, inverse, determinant and dimension estimates. |
| dependency | [C465](Yin_C_A0465_v1.md#a-rank-one-matrix-with-augmentation-four-times-the-identity) | The torsion-free virtually abelian group, the rank of the two-by-two matrix and its augmentation. |
| dependency | [C479](Yin_C_A0479_v1.md#statement) | The factorization for the central binomial in (1), with the dimension and support bounds. |
| dependency | [HNN normal form](../literature/pdf/DW13--arxiv-v3.pdf#page=24) | DW13, arXiv v3, Proposition 3.3, Example 3.12 and Remark 3.13(ii) on base embeddings and reduced powers. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Products and shears on the regular Hilbert space with the summed matrix trace. |
| dependency | [C413](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words) | Inclusion of each finitely presented torsion-free group in the same fixed group. |
| support | [C478](Yin_C_A0478_v1.md#combining-the-congruences) | The prime pivots and the reduction of the integral numerator separately at each prime. |

### Decision reviewed-torsion-free-loss

| Field | Value |
| --- | --- |
| date | 2026-12-13T18:35 |
| status | proved |
| reason | The tensor powers and simultaneous prime pivots give the stated loss and large reducing space, while the virtually abelian subgroup supplies an absolutely summable inverse. The matrix sizes grow. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Polynomial loss per coordinate, absolute summability of the inverse and the reducing subspace on a fixed torsion-free group. |
| argument | [Argument](#argument) | Tensor powers, cyclic identifications, simultaneous residues, inverse, determinant and dimension estimates. |
| dependency | [C465](Yin_C_A0465_v1.md#a-rank-one-matrix-with-augmentation-four-times-the-identity) | The torsion-free virtually abelian group, the rank of the two-by-two matrix and its augmentation. |
| dependency | [C479](Yin_C_A0479_v1.md#statement) | The factorization for the central binomial in (1), with the dimension and support bounds. |
| dependency | [HNN normal form](../literature/pdf/DW13--arxiv-v3.pdf#page=24) | DW13, arXiv v3, Proposition 3.3, Example 3.12 and Remark 3.13(ii) on base embeddings and reduced powers. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Products and shears on the regular Hilbert space with the summed matrix trace. |
| dependency | [C413](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words) | Inclusion of each finitely presented torsion-free group in the same fixed group. |
| support | [C478](Yin_C_A0478_v1.md#combining-the-congruences) | The prime pivots and the reduction of the integral numerator separately at each prime. |
| review | [Independent finding R422](../audits/reviews/Yin_R_A0422_v1.md#torsion-free-polynomial-loss) | Complete proof at the stated scope, including the torsion-free factorization inputs, fixed-group embedding, inverse and spectral estimates. |
