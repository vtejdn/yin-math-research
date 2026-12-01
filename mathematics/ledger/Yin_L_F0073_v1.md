---
author: Yin
---

# Dimension-free rank bounds for matrix words, graph covers and twisted homology

<a id="comparison"></a>
## A common kernel bound

Let \(Y\) be a tuple of normal \(N\times N\) complex matrices and let \(X\) be a freely independent normal tuple in a tracial von Neumann probability space.
Assume the atomic measure of each \(X_i\) is dominated by the empirical spectral measure of \(Y_i\).
For a rectangular matrix \(P\) of ordinary noncommutative polynomials with \(b\) columns, set \(\kappa_X(P)=b-\operatorname{rk}_\tau P(X)\), using the unnormalized trace on the matrix indices of \(P\).
Zero padding and [ACSY24, Theorem 5.1(1), arXiv v2, pp. 38-39](https://arxiv.org/pdf/2107.11507#page=38) give
\[
 \dim_{\mathbb C}\ker P(Y)\ge\lceil N\kappa_X(P)\rceil.
\]
The same normalized bound holds at every size satisfying the atomic domination.
The [comparison of rank models](Yin_L_F0071_v1.md#rank-models) treats the additional question of finite-dimensional attainment.

<a id="matrix-words"></a>
## Word maps on conjugacy classes

Fix unitary conjugacy classes for \(Y_i\) and choose \(X_i\) with the same marginal laws.
For a square polynomial matrix \(P\) of block size \(b\) and scalar \(\lambda\), let \(\delta=\kappa_X(P-\lambda I_b)\).
The entire image of the product of these classes under \(P\) lies in the translated determinantal variety \(\{M:\operatorname{rank}(M-\lambda I_{bN})\le bN-\lceil N\delta\rceil\}\).
This yields a necessary condition on a prescribed target conjugacy class for a matrix word equation, valid at all amplifications of the same spectral proportions.

For selfadjoint unitary involutions \(U,V\) with \(+1\) eigenspaces of dimensions \(p,q\), put \(m=\min(p,N-p,q,N-q)\).
For free involutions with the same laws, [ACSY24, Theorem 7.1, arXiv v2, p. 53](https://arxiv.org/pdf/2107.11507#page=53) gives the kernel mass \(\max(2t-1,2s-1,0)\) of their additive commutator, where \(t=\max(p,N-p)/N\) and \(s=\max(q,N-q)/N\).
By the kernel comparison and right multiplication by the invertible \(U^{-1}V^{-1}\),
\[
 \operatorname{rank}(UVU^{-1}V^{-1}-I_N)=\operatorname{rank}(UV-VU)\le 2m.
\]
Equality occurs on a direct sum of \(m\) two-dimensional blocks with \(U=\operatorname{diag}(1,-1)\) and \(V=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)\), since their additive commutator is invertible.
On the remaining \(N-2m\) coordinates choose diagonal signs independently to fill \(p-m\) and \(q-m\) positive positions.
Both counts lie between zero and \(N-2m\).
Taking \(U=2E-I\) and \(V=2F-I\) gives the same sharp rank bound for \([E,F]\) when \(E,F\) are orthogonal projections of ranks \(p,q\).

<a id="bell-observables"></a>
## Two pairs of dichotomic observables

Let \(A_0,A_1\) and \(B_0,B_1\) be selfadjoint unitary pairs on local spaces of dimensions \(N_A,N_B\).
Write \(S=A_0\otimes(B_0+B_1)+A_1\otimes(B_0-B_1)\), twice the normalization of the [CHSH operator in WPF09, Eq. (1)](https://arxiv.org/pdf/0905.2998#page=1).
For each pair let \(m_A,m_B\) denote the minimum dimension of its four sign eigenspaces.
Expanding with \([A,B]=AB-BA\) gives \(S^2-4I=-[A_0,A_1]\otimes[B_0,B_1]\).
Taking ranks yields \(\operatorname{rank}(S^2-4I)\le4m_A m_B\).
At least \(N_A N_B-4m_A m_B\) dimensions therefore belong to the combined \(+2\) and \(-2\) eigenspaces of \(S\).
Conjugation by \(A_0\otimes I\) negates \(S^2-4I\), since \(A_0[A_0,A_1]A_0=-[A_0,A_1]\).
The positive and negative spectral subspaces of \(S^2-4I\) therefore have equal dimension.
The spectral subspace where \(|S|>2\) has dimension at most \(2m_A m_B\), a proportion at most \(2(m_A/N_A)(m_B/N_B)\).
Independent use of the preceding equality blocks on both sides attains the rank bound for \(S^2-4I\).

<a id="graph-covers"></a>
## Eigenvalue multiplicity in graph covers

Let \(G\) be a finite simple connected graph, \(T\) its universal cover and \(\mu_T\) the density of states of the adjacency operator, averaged over one lift of each base vertex.
[ACSY24, Proposition 7.6, arXiv v2, p. 58](https://arxiv.org/pdf/2107.11507#page=58) bounds each atom of \(\mu_T\) by the multiplicity of that eigenvalue in \(G\) divided by \(|V(G)|\).
Its proof uses a matrix with free Haar edge unitaries for the universal-cover operator and substitutes the identity for each unitary to obtain the finite adjacency matrix.
The result is attributed there to [Banks, Garza-Vargas and Mukherjee](https://arxiv.org/abs/2008.03318).
For a connected finite cover \(H\to G\) the universal tree and its density of states are the same, since all base vertices have the same number of preimages.
Applying the proposition to \(H\) gives \(\operatorname{mult}_{A(H)}(\lambda)\ge\lceil |V(H)|\,\mu_T(\{\lambda\})\rceil\).
Thus each atom forces a multiplicity growing at least linearly with the number of sheets.

<a id="twisted-homology"></a>
## Twisted homology for a free fundamental group

Let \(K\) be a connected finite CW complex with fundamental group \(F_d\).
Write \(c_j\) for the number of \(j\)-cells and choose lifts giving cellular matrices \(D_j\) over \(\mathbb C F_d\) with \(c_{j-1}\) rows and \(c_j\) columns.
Use compatible module conventions for evaluating these matrices in the left regular representation \(\lambda\) and a unitary representation \(\rho:F_d\to U(N)\).
The left regular generators are free Haar unitaries with atomless marginal laws, so every finite unitary tuple satisfies the marginal comparison.

Each group-ring entry is a sum of Laurent words.
For an occurrence of \(u_i^{-1}\) write the matrix as \(R+e_a A u_i^{-1}B e_b^{\mathsf T}\), isolating the chosen summand of the \((a,b)\) entry.
Enlarge it to \(\left(\begin{smallmatrix}R&-e_a A\\ B e_b^{\mathsf T}&u_i\end{smallmatrix}\right)\).
At either unitary tuple, elimination of the invertible pivot \(u_i\) recovers the original matrix as Schur complement and contributes one to normalized rank.
This reduces the total number of inverse occurrences by one, hence iteration gives a polynomial matrix with equal rank offsets on both sides.
Zero padding and Theorem 5.1 then yield \(\operatorname{rank}_{\mathbb C} D_j(\rho)/N\le\operatorname{rk}_\tau D_j(\lambda)\).
The use of inverses for reverse edges in ACSY24, Proposition 7.6, is another instance of this reduction.

Subtract the two bounds for \(j=q,q+1\) from \(c_q\).
In the finite twisted complex the two ordinary ranks subtract from \(Nc_q\) before normalization.
In the reduced \(L^2\) complex the range projections compute the von Neumann dimensions of the closed ranges.
Consequently
\[
 \frac{\dim_{\mathbb C} H_q(K;\mathbb C^N_\rho)}{N}
 \ge b_q^{(2)}(\widetilde K).
\]
For a bouquet of \(d\ge1\) circles the cellular differential is the row \((\rho(g_i)-I)_i\).
The orthogonal complement of its range is the common invariant subspace of dimension \(h\), so the first twisted Betti number is \((d-1)N+h\).
The regular action has no square-summable invariant vectors, giving \(b_1^{(2)}=d-1\).
The comparison holds for each representation separately.
The same argument applies to \(G=C_{h_1}*\cdots*C_{h_d}\) when \(\rho\) restricts to copies of the regular representation on each cyclic factor.
The canonical cyclic generators then have the same uniform distributions on roots of unity on both sides, and inverse generators are positive powers.
