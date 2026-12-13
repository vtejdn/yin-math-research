---
author: Yin
---
# Polynomial loss in the logarithmic determinant of scalar integral group-ring elements

This project deduction for Yin on 13 December 2026 concerns the [complexity question in A0006](../tasks/Yin_T_A0006_v2.md#contract) and the [logarithmic bound in S24](../strategies/Yin_S_A0024.md#current-question).
The delegated researcher developed the simultaneous congruences, the common involution and the scalar construction below.
The main agent developed the quantitative compression in [C477](Yin_C_A0477_v1.md#statement).
The [single modulus in C464](Yin_C_A0464_v1.md#keeping-both-corners-in-the-lifting) suggests putting the product of the primes in a Schur complement while using just one prime per pivot.

## Statement

Use left convolution, the group trace summed on the matrix diagonal, the omitted-zero logarithmic Fuglede–Kadison determinant \(\mathcal P\) and the sum \(\|\cdot\|_{\ell^1}\) of absolute coefficients over all entries as in [A0006](../tasks/Yin_T_A0006_v2.md#contract).

We use the following input from [C477](Yin_C_A0477_v1.md#statement).
For some integer \(B\ge100\) and every sufficiently large prime \(p\), there is a finitely presented group \(G_p\) with an element \(z_p\) of prime order \(\ell_p\ge5\).
Write
\[
             e_p=1-\ell_p^{-1}\sum_{j=0}^{\ell_p-1}z_p^j
                       \quad\text{in }\mathbb F_pG_p,
             \qquad \ell_p\ne p .
\]
There are matrices \(U_p,V_p\) over \(\mathbb F_pG_p\) of sizes \(m_p\times r_p\) and \(r_p\times m_p\) such that
\[
 U_pV_p=e_p I_{m_p},\qquad 1\le r_p\le m_p/p^4,\qquad m_p\le p^B .
\]
Together the two matrices have at most \(p^B\) nonzero coefficients, counted separately for each entry and group label.

There is a single finitely presented group \(G\) with torsion such that for every sufficiently large even integer \(N\) one can choose \(b_N\in\mathbb ZG\) with inverse in \(\mathbb QG\) satisfying
\[
        N^2\le\|b_N\|_{\ell^1}\le N^{5B+4},
        \qquad -\infty<\mathcal P_G(b_N)\le -N/50 .                 \tag{1}
\]
For \(q=\prod_{\sqrt N<p\le N}p\), the product over primes, one has \(q\ge\exp(N/2)\).
For a power of two \(D\le6N^B\), both \(b_N\) and \(b_N^*\) act by \(-D/q\) on the same closed subspace of von Neumann dimension at least \(1/18\).
In particular \(b_N^*b_N\) is a positive invertible operator given by a scalar integral group-ring element, with eigenvalue \(D^2/q^2\) of reduced denominator \(q^2\) and at least this dimension.

Thus no finite \(C_G\) gives \(\mathcal P_G(A)\ge-C_G k\log(2+\|A\|_{\ell^1})\) for all sizes \(k\) and integral square matrices on \(G\), already for \(k=1\).
In fact the supremum of \(-\mathcal P_G(b)\) over integral scalars with rational group-ring inverse and \(\|b\|_{\ell^1}\le s\) is at least \(s^{1/(5B+4)}/100\) for all sufficiently large real \(s\).
The examples leave open bounded coefficient norm, individual determinant class and the corresponding torsion-free questions.

## Argument

### One involution for all primes

Fix a sufficiently large even \(N\) and put \(\mathcal S=\{p\text{ prime}:\sqrt N<p\le N\}\).
To bound \(q\), use \(\binom{N}{N/2}\ge 2^N/(N+1)\), since the middle binomial coefficient is the largest.
Counting multiples of prime powers in the factorials gives the exponent of \(p\) as
\[
     \sum_{j\ge1}\left(\left\lfloor N/p^j\right\rfloor
                     -2\left\lfloor N/(2p^j)\right\rfloor\right).
\]
Each summand is zero or one and vanishes for \(p^j>N\).
Thus primes up to \(\sqrt N\) contribute at most \(\sqrt N\log N\) to the logarithm, and the others at most \(\log q\).
This gives \(\log q\ge N\log 2-\log(N+1)-\sqrt N\log N\ge N/2\) for large \(N\).

In the symmetric group on \(\max_{p\in\mathcal S}\ell_p\) letters take
\(a=(1\ 3)(2\ 4)\) and \(c_p=(1\ 2\ \cdots\ \ell_p)\).
Amalgamate each \(G_p\) successively with the group constructed so far by identifying \(z_p\) with \(c_p\).
At each step both cyclic subgroups have order \(\ell_p\), and both factors embed by [Diekert and Weiß, arXiv v3, Corollary 3.9 and Example 3.11, pp. 23–24](../literature/pdf/DW13--arxiv-v3.pdf#page=23).
The resulting group \(H_N\) is finitely presented since the list is finite and each identification adds one relation to the two presentations.
With permutations composed from right to left, \(c_p^{-1}a\) takes \(1\) to \(2\), then to \(3\), then to \(\ell_p\), then down to \(4\) and back to \(1\).
Thus it is an \(\ell_p\)-cycle, so there is a permutation \(s_p\) with \(a=c_p s_p c_p s_p^{-1}\).
We henceforth write \(z_p=c_p\) in \(H_N\).

Put \(e=(1-a)/2\in\mathbb QH_N\).
It is an orthogonal projection of trace \(1/2\) and reduces modulo every \(p\in\mathcal S\).
In \(\mathbb F_p H_N\) use the two identities
\[
       (1-z_p)e_p=1-z_p,\qquad
       1-a=(1-z_p)+z_p s_p(1-z_p)s_p^{-1}.
\]
Consequently the matrices
\[
    \left((1-z_p)U_p,\quad z_p s_p(1-z_p)U_p\right),
      \qquad
    \binom{V_p}{V_p s_p^{-1}}
\]
multiply to \((1-a) I_{m_p}\).
The group elements in these formulas act entrywise on the indicated side.
The computation uses only the cyclic average defining \(e_p\), so no centrality in the amalgam is needed.

### Combining the congruences

Set \(t=\max_{p\in\mathcal S} m_p\), so \(N^2<t\le N^B\).
For each \(p\) take \(\lceil t/m_p\rceil\) diagonal copies of the displayed factors and retain just the first \(t\) output rows and the first \(t\) input columns.
Multiply the first factor by the inverse of \(2(q/p)\) in \(\mathbb F_p\).
Choosing representatives between zero and \(p-1\) gives integral factors \(L_p,R_p\) of sizes \(t\times d_p\) and \(d_p\times t\) satisfying
\[
 \begin{split}
       (q/p)L_pR_p&\equiv e I_t\pmod p,\\
       d_p=2r_p\lceil t/m_p\rceil&\le4t/p^4\le4t/N^2,
       \qquad \sum_{p\in\mathcal S}d_p\le4t/N .
 \end{split}                                                       \tag{2}
\]
Each of \(L_p,R_p\) has at most \(4p^B\lceil t/m_p\rceil\le8N^{2B}\) nonzero coefficients, so its coefficient norm is at most \(8N^{2B+1}\).

Form \(J=\bigoplus_{p\in\mathcal S}pI_{d_p}\), concatenate the \(L_p\) horizontally into \(L\) and stack the \(R_p\) vertically into \(R\).
Put
\[
    F=(1-e)+q^{-1}e,\qquad
    W=\sum_{p\in\mathcal S}p^{-1}L_pR_p-F I_t,\qquad
    A=\begin{pmatrix}J&R\\ L&W\end{pmatrix}.
\]
Since \(q\) is odd, \(qF=q+(1-q)e\) is integral.
Modulo \(p\), every other prime's contribution to \(qW\) vanishes and (2) cancels \(qF I_t\).
The integer coefficients of \(qW\) are therefore divisible by the squarefree product \(q\), so \(A\) is integral.
Its size \(k=t+\sum_p d_p\) lies between \(t\) and \(2t\).
Also \(\|F\|_{\ell^1}=1\), whence
\[
   \|A\|_{\ell^1}
     \le 4t+16N^{2B+2}+64N^{4B+3}+t
     \le 100N^{4B+3}.                                             \tag{3}
\]
Here the first term bounds \(\sum_p p d_p\), and for the products we used submultiplicativity of the coefficient norm and \(|\mathcal S|\le N\).

The Schur complement of \(J\) is \(-F I_t\) and \(F^{-1}=(1-e)+qe\).
Thus \(A\) has an inverse over \(\mathbb QH_N\).
Each elimination shear is conjugate to its inverse by a diagonal sign matrix, so its logarithmic determinant is zero by [bounded multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation).
Using the summed trace and (2) gives
\[
   \mathcal P_{H_N}(A)=\sum_p d_p\log p-\tfrac t2\log q
       \le -(1/2-4/N^2)t\log q\le -tN/6 .                         \tag{4}
\]
In the range of \(eI_t\) take the common kernel \(E\) of \(R\) and \(L^*\).
The stacked map on that range has image of dimension at most \(2\sum_p d_p\), so polar decomposition gives
\(\dim_{H_N}E\ge t/2-2\sum_p d_p\ge t/3\) for large \(N\).
For \(x\in E\), both \(W x\) and \(W^*x\) equal \(-q^{-1}x\).
Thus \(A\) and \(A^*\) act by \(-q^{-1}\) on \(0\oplus E\).

### A scalar with a polynomial coefficient bound

We adapt the [finite group matrix units of Ope26a, Section 4.5](../audits/literature/Ope26a/Yin_U001.md#local-to-global-group-construction-and-packing) by choosing an abelian group of order comparable to \(k\).
Let \(D=2^d\) be the smallest power of two exceeding \(k\).
For \(M=\mathbb F_2^d\) take \(K=M\rtimes\mathrm{GL}_d(\mathbb F_2)\).
Every nontrivial character \(\chi\) of \(M\) has values in \(\{1,-1\}\), and
\[
                  f_\chi=D^{-1}\sum_{u\in M}\chi(u)u
\]
is a selfadjoint projection of trace \(1/D\) and coefficient norm one.
Distinct such projections are orthogonal since the sum of any nontrivial character vanishes by translation.
The linear group acts transitively on the nonzero linear forms defining these characters, by extension to bases.
Choose \(k\) distinct nontrivial characters, write \(f\) for the first projection and choose \(\sigma_i\) in the linear group taking \(f\) to the \(i\)-th projection by conjugation.
Then \(u_{ij}=\sigma_i f\sigma_j^{-1}\) satisfy \(u_{ij}^*=u_{ji}\) and \(u_{ij}u_{lm}=\delta_{jl}u_{im}\) by orthogonality.
They have coefficient norm one and \(D u_{ij}\) is integral.

With \(f_0=\sum_i u_{ii}\) and \(\Phi(X)=\sum_{i,j}X_{ij}\otimes u_{ij}\), put
\[
           b_N=D\left(1-f_0+\Phi(A)\right)
                      \in\mathbb Z[H_N\times K].
\]
Here \(f_0\) is viewed in the second factor.
The matrix units give the inverse \(D^{-1}(1-f_0+\Phi(A^{-1}))\).
The augmentation of \(b_N\) is \(D\), since every nontrivial character sum is zero.
As \(k<D\le2(k+1)\le6t\), (3) implies
\[
       N^2<D\le\|b_N\|_{\ell^1}
           \le D(1+k+\|A\|_{\ell^1})\le N^{5B+4}
\]
for all sufficiently large \(N\).

The formula for \(\Phi\) also defines a normal \(*\)-homomorphism from \(M_k(\mathcal N(H_N))\) into the corner with unit \(f_0\).
The trace of \(\Phi(X)\) is the summed trace of \(X\) divided by \(D\), since off-diagonal matrix units have trace zero by cyclicity.
The complementary corner contributes zero to the logarithm before multiplication by \(D\).
Functional calculus and (4) therefore give
\[
  \mathcal P_{H_N\times K}(b_N)=\log D+D^{-1}\mathcal P_{H_N}(A)
            \le\log(6N^B)-N/36\le-N/50
\]
for large \(N\).
The projection onto \(0\oplus E\) maps to a projection of trace at least \(t/(3D)\ge1/18\) on which \(b_N,b_N^*\) both act by \(-D/q\).
Since \(D\) is a power of two and \(q\) is odd, squaring this scalar gives the stated reduced denominator.

### One fixed group

Every \(H_N\times K\) is finitely presented.
Enumerate all finite group presentations on disjoint lists of generators and take their free product.
This has a countably generated recursive presentation by enumerating the generators and relators, and each presented group embeds by the retraction killing the other factors.
By [Chiodo, arXiv v4, Theorem 2.2, p. 3](../literature/pdf/Chi14--arxiv-v4.pdf#page=3), this free product embeds in a single finitely presented group \(G\).
No effective choice of the examples in C477 as \(p\) varies is needed.
We accept the embedding theorems here at the cited statements, checked for these presentations and cyclic subgroups, without a new proof audit of the underlying normal form or Higman embedding theorem.

Subgroup inclusion preserves the coefficient norm and rational inverse.
The right cosets give copies of the same left convolution representation, preserving its trace on the identity vectors and the spectral measures.
This preserves the common eigenspace estimate as well, by applying the same inclusion to the projection.
We obtain (1) on \(G\), which contains the involution \(a\).
Taking the largest even \(N\le s^{1/(5B+4)}\) gives the supremum bound, and (1) makes the ratio of \(-\mathcal P_G(b_N)\) to \(\log(2+\|b_N\|_{\ell^1})\) unbounded.

## Current assessment

[Selected decision](#decision-reviewed-scalar-loss)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-13T18:05 |
| status | open |
| reason | The prime-dependent compression and its use in simultaneous congruences, the determinant and dimension estimates and the scalar construction await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Polynomial loss for invertible scalars on one finitely presented group, with the common reducing eigenspace. |
| argument | [Argument](#argument) | Prime product, common involution, integral elimination, spectral subspace, finite matrix units and embedding. |
| dependency | [C477](Yin_C_A0477_v1.md#statement) | Uniform polynomial size and support with at least the fourth power of the prime as the ratio of rows to intermediate columns. |
| dependency | [Diekert and Weiß](../literature/pdf/DW13--arxiv-v3.pdf#page=23) | Corollary 3.9 and Example 3.11 give the two embeddings for each cyclic amalgam. |
| dependency | [Fuglede and Kadison](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Products of bounded invertibles with the finite trace rescaled to the summed trace. |
| dependency | [Chiodo](../literature/pdf/Chi14--arxiv-v4.pdf#page=3) | Theorem 2.2 embeds the recursively presented free product in a finitely presented group. |
| support | [Ope26a](../audits/literature/Ope26a/Yin_U001.md#local-to-global-group-construction-and-packing) | The finite character matrix units motivate the scalar construction with denominator at most twice the next integer. |

### Decision reviewed-scalar-loss

| Field | Value |
| --- | --- |
| date | 2026-12-13T18:17 |
| status | proved |
| reason | The common projection, simultaneous prime pivots and integral scalar representation give the claimed polynomial loss at size one, preserving an eigenspace of the stated trace in the universal overgroup. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Polynomial loss for invertible scalars on one finitely presented group, with the common reducing eigenspace. |
| argument | [Argument](#argument) | Prime product, common involution, integral elimination, spectral subspace, finite matrix units and embedding. |
| dependency | [C477](Yin_C_A0477_v1.md#statement) | Uniform polynomial size and support with at least the fourth power of the prime as the ratio of rows to intermediate columns. |
| dependency | [Diekert and Weiß](../literature/pdf/DW13--arxiv-v3.pdf#page=23) | Corollary 3.9 and Example 3.11 give the two embeddings for each cyclic amalgam. |
| dependency | [Fuglede and Kadison](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Products of bounded invertibles with the finite trace rescaled to the summed trace. |
| dependency | [Chiodo](../literature/pdf/Chi14--arxiv-v4.pdf#page=3) | Theorem 2.2 embeds the recursively presented free product in a finitely presented group. |
| support | [Ope26a](../audits/literature/Ope26a/Yin_U001.md#local-to-global-group-construction-and-packing) | The finite character matrix units motivate the scalar construction with denominator at most twice the next integer. |
| review | [Independent finding R420](../audits/reviews/Yin_R_A0420_v1.md#scalar-determinant-loss) | Whole argument, including a separate [check of C477](../audits/reviews/Yin_R_A0420_v1.md#prime-field-compression), the arithmetic estimates, embeddings and spectral calculation. |
