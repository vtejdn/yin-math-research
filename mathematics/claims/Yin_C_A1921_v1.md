---
author: Yin
---

# Matrix multiplication at the sites of a smallest fractional kernel

On 26 December 2026 UTC a delegated researcher for Yin investigated [A0001](../tasks/Yin_T_A0001_v1.md#contract) along [S72](../strategies/Yin_S_A0072.md#route) and [S99](../strategies/Yin_S_A0099.md#route).
That investigation produced the two changes of coordinates, the Hilbert–Schmidt estimate and a test for removing the multiplicity in the coefficient algebra.
I checked this calculation and added the restriction on all smaller projective realizations and the finite-rank assertion for a common change of coordinates.
For a smallest fractional matrix of size at least two it gives a spectral gap on a family of matrix entries with several displacements.
The input and output coordinates can be translated independently.
The method uses the algebra of products of Fourier coefficients around closed paths, together with the expansion of a row annihilating the full kernel.
The unresolved issue is cancellation between different choices of the translations.

## Statement

Use the left regular representation of a discrete torsion-free group \(G\), \(\mathcal H=\ell^2(G)\), \(M=\mathcal N(G)\) and \(\mathrm t=\operatorname{Tr}_n\otimes\tau_G\), summing the diagonal traces.
Suppose \(B\) has noninteger rank and the least sum of its sizes among all such matrices over \(\mathbb CG\) on this group.
By [C892](Yin_C_A0892_v1.md#minimality-and-supported-compressions) it is square of size \(n\), and its full kernel projection \(P\) has trace \(0<a<1\).
Assume \(n\ge2\).

Let \(S,T\) be any fixed invertible matrices over \(\mathbb CG\) whose inverses are over the same ring.
For \(W\in\ell^2(G,M_n(\mathbb C))\) use the ordinary Hilbert–Schmidt norm on the fibers, and let \(M_W\) act on \(\mathcal H^n\) by multiplication at each site.
Then
\[
  \|(I-P)T M_W S^{-1}P\|_{\rm HS}
       \ge c(B,S,T)\|W\|_2,\qquad c(B,S,T)>0.                    \tag{1}
\]
The norm on the left uses the usual trace on the Hilbert space.
For \(S=\operatorname{diag}(\lambda_{s_j})\) and \(T=\operatorname{diag}(\lambda_{t_i})\) the entry from \((j,s_jx)\) to \((i,t_ix)\) is \(W_{ij}(x)\) before compression.
The allowed displacements \(t_i s_j^{-1}\) need not coincide.
In particular the test includes every simple bipartite forest of entries with one group label on each edge, by assigning the vertex labels successively along the forest.
More generally this assignment works exactly when every closed walk has identity label, with reverse traversals inverted and path products taken on the left.

For scalar multiplication at zero displacement the comparison is [C1893](Yin_C_A1893_v1.md#statement), [C1895](Yin_C_A1895_v1.md#the-full-kernel) and the stronger minimality estimate [C1899 (9)](Yin_C_A1899_v1.md#approximation-by-finite-rank).
The constant here depends on the system and both changes of variables.
There is no uniformity over markings or template sizes.

If \(S=T\), for every matrix field \(W\in c_0(G,M_n(\mathbb C))\) we also have
\[
  \operatorname{rank}_{\mathbb C}\big((I-P)S M_W S^{-1}P\big)<\infty
              \quad\Longleftrightarrow\quad
                      |\operatorname{supp} W|<\infty .                \tag{2a}
\]
Here \(c_0\) means that only finitely many sites have norm above any fixed positive threshold.
There is no square summability assumption in (2a).
We allow \(n=1\) in (2a), treating it separately as in the scalar calculation of [C1899](Yin_C_A1899_v1.md#counting-the-nonzero-rows).

In the notation of [the coefficient algebra below](#a-subgroup-from-the-products-of-coefficients), the multiplicity \(m\) in (3) is the smallest positive degree of a unitary projective representation of \(H\) with the indicated multiplier.
In particular a multiplier removable by changing the phases requires \(m=1\).

## Argument

### Balance after changing coordinates

For \(R=S,T\), first pass to \(R^{-1}\operatorname{ran}P=\ker(BR)\).
Its projection \(E\) has trace \(a\), since a bounded invertible module map preserves dimension by polar decomposition.
The matrix \(BR\) is again a smallest fractional witness.
By C892 the intersection of \(\operatorname{ran}E\) with any proper constant coordinate subspace tensored with \(\mathcal H\) is zero.

There is a positive invertible scalar matrix \(D_R\) such that the projection onto \(D_R\operatorname{ran}E\) has Fourier coefficient \(aI_n/n\) at the identity.
To see this minimize
\[
     f(C)=\mathrm t\log(ECE|_{\operatorname{ran}E})
     \quad(C>0,\ C\in M_n(\mathbb C),\ \det C=1).
\]
Use the corner trace without renormalization.
For a rank-one scalar projection \(p\), \(EpE\) has zero kernel in the corner, by the intersection assertion applied to \(I-p\).
Given \(0<\epsilon<a/n\), the trace of the corner spectrum in \([0,\delta]\) is below \(\epsilon\) uniformly in \(p\) for some \(0<\delta<1\).
Indeed for each \(p\) choose a continuous cutoff equal to one near zero with trace below \(\epsilon\), use continuity in \(p\) for this cutoff and take a finite subcover.

Write \(L=\|C\|\ge1\) and choose \(p\) on a top eigenline.
Then \(ECE\ge L EpE\) and \(ECE\ge L^{1-n}E\).
The trace of the corner spectrum of \(ECE\) below \(L\delta\) is at most \(\epsilon\), since its subspace has zero intersection with the spectral subspace of \(EpE\) above \(\delta\).
For \(L\) sufficiently large,
\[
 f(C)\ge(a-\epsilon)\log(L\delta)+\epsilon(1-n)\log L
       \longrightarrow+\infty .
\]
The sublevel sets are therefore bounded and closed in the space of Hermitian matrices, since a positive semidefinite limit with determinant one is positive definite.
Compactness gives a minimum.
Write its argument as \(C=D_R^2\).
Differentiate along \(D_R\exp(tH)D_R\) for every traceless Hermitian scalar \(H\).
The derivative of the traced logarithm at an invertible positive corner element \(X\) in direction \(Y\) is \(\mathrm t(X^{-1}Y)\).
Indeed the integral of the derivative of \(-(X+uI)^{-1}\) for \(0<u<\infty\) converges in norm by the positive lower bound and \(O(u^{-2})\) decay.
Inside the trace this gives the integral of \(\mathrm t((X+uI)^{-2}Y)\), as stated.
Hence
\[
       0=\mathrm t\big(H D_R E(E D_R^2 E)^{-1} E D_R\big).
\]
The inverse is in the corner.
The factor after \(H\) is the range projection of \(D_R E\) by the formula for a closed range.
Testing all such \(H\) gives the claimed identity coefficient because its trace is \(a\).

Set \(F_R=D_R R^{-1}\) and write \(P_1,P_2\) for the projections onto \(F_S\operatorname{ran}P,F_T\operatorname{ran}P\), respectively.
Both are balanced as above and both are full kernels of smallest fractional matrices.
For \(Z=T M_W S^{-1}\) and \(V(x)=D_T W(x)D_S^{-1}\) we have
\[
 (I-P_2)M_V P_1=(I-P_2)F_T(I-P)ZP F_S^{-1}P_1 .                 \tag{2}
\]
Indeed \(F_T Z F_S^{-1}=M_V\), \((I-P_2)F_TP=0\) and \(P F_S^{-1}P_1=F_S^{-1}P_1\).
Since \(\|V\|_2\) is comparable to \(\|W\|_2\), it suffices to obtain the gap for the left side in terms of \(V\).
Balancing before the independent translations would give no such justification for the two identity coefficients.

### A subgroup from the products of coefficients

Let \(A_g\) be the Fourier coefficients of \(P_1\), so its block at \((x,y)\) is \(A_{xy^{-1}}\).
For each \(g\) let \(\mathcal A_g\) be the span of all finite products \(A_{g_1}\cdots A_{g_k}\) with \(g_1\cdots g_k=g\), including the empty product for \(g=e\).
We have
\[
  \mathcal A_g^*=\mathcal A_{g^{-1}},\qquad
  \mathcal A_g\mathcal A_h\subseteq\mathcal A_{gh}.
\]
The family acts irreducibly.
Indeed a proper nonzero reducing space for all \(A_g\) would split \(P_1\) into two parts in proper coordinate spaces, both zero by C892.
Any common invariant subspace is reducing since the family is closed under adjoints.

Take a decomposition of \(I_n\) into orthogonal minimal projections \(e_1,\ldots,e_d\) in \(\mathcal A_e\), and set \(p=e_1\).
For each \(i\) some \(e_i\mathcal A_{g_i}p\) is nonzero, since the span of the images of the range of \(p\) under all the products is nonzero and invariant.
For any nonzero element \(v\) of this space the products \(v^*v\) and \(vv^*\) are positive multiples of \(p\) and \(e_i\) by minimality.
The multiples coincide by the operator norm.
We may therefore choose \(v_i\in e_i\mathcal A_{g_i}p\) with \(v_i^*v_i=p,\ v_i v_i^*=e_i\), taking \(g_1=e,\ v_1=p\).
All these projections have the same ordinary rank \(m\), with \(n=dm\).

Put
\[
               H=\{h\in G:p\mathcal A_h p\ne0\}.
\]
For \(h\in H\) this corner is a line spanned by a unitary \(U_h\) on \(p\mathbb C^n\).
The normalization follows as for \(v_i\), and multiplying any other element on the left by \(U_h^*\) gives a multiple of \(p\).
Products of these unitaries and their adjoints show that \(H\) is a subgroup.

It is important that \(H\) contains the support of a **finite nonzero annihilating row** after another change of representatives.
Use the unitary \(J\) taking a tuple of \(p\mathbb C^n\)-valued functions \((\xi_i)\) to \(\sum_i v_i\lambda_{g_i}\xi_i\).
After choosing a basis of \(p\mathbb C^n\), this is a group-ring unitary of size \(n\).
The coefficient at \(h\) of block \(ij\) of \(P'=J^*P_1J\) equals
\[
       v_i^* A_{g_i h g_j^{-1}} v_j\in p\mathcal A_h p.           \tag{3}
\]
It vanishes outside \(H\).
Thus \(P'\) preserves each right coset of \(H\).
This second change of representatives is only for locating the subgroup.
It need not preserve balance.

The matrix \(B'=B F_S^{-1}J\) has full kernel projection \(P'\) and is again minimal.
Take a nonzero row of \(B'\) and split its terms according to left cosets \(uH\).
Each part annihilates \(P'\), since on input supported on \(H\) the outputs of the parts lie in orthogonal cosets and the assertion then extends by right translations.
Multiplying one nonzero part by \(u^{-1}\) gives the promised row with finite nonempty support \(K\subseteq H\).
The expansion of [C910 (3)](Yin_C_A0910_v1.md#one-row) applies to this row and \(B'\), giving
\[
                  |K F|\ge 2|F|\quad(F\subset G\text{ finite}).    \tag{4}
\]
Only the minimal matrix with \(n\ge2\) is used here.
All preceding changes of its input variables are invertible over \(\mathbb CG\).

### Almost intertwining forces almost invariant mass

Suppose that the gap on the left of (2) fails.
Take a sequence of fields \(V\) with \(\|V\|_2=1\) and \(\|(I-P_2)M_V P_1\|_{\rm HS}\to0\), suppressing the sequence index.
Both \(\|M_V P_1\|_{\rm HS}^2\) and \(\|P_2 M_V\|_{\rm HS}^2\) equal \(a/n\) by the balanced identity coefficients.
Subtracting the common squared norm of \(P_2 M_V P_1\) gives equal squared norms for the two opposite corners.
Consequently
\[
 \|M_V P_1-P_2 M_V\|_{\rm HS}\to0,\qquad
 \|M_V^* P_2-P_1 M_V^*\|_{\rm HS}\to0 .
\]
Let \(L_g\) denote the coefficients of \(P_2\).
For each fixed \(g\) the arrays
\[
 V(x) A_g-L_g V(g^{-1}x),\qquad V(x)^* L_g-A_g V(g^{-1}x)^*
\]
tend to zero in \(\ell^2\) by taking the blocks with \(y=g^{-1}x\).
Writing \(N(x)=V(x)^*V(x)\), multiply the first error on the left by \(V(x)^*\) and the second on the right by \(V(g^{-1}x)\), and add.
By Cauchy–Schwarz, for each fixed \(g\) we obtain
\[
     \sum_x\|N(x)A_g-A_g N(g^{-1}x)\|_1\to0,                       \tag{5}
\]
with trace norm on the matrices.
By telescoping fixed products, followed by linearity, (5) holds with any \(C\in\mathcal A_g\) in place of \(A_g\).
The order of the shifted indices is \((g_1\cdots g_k)^{-1}x\).

The matrices \(\sum_x N(x)\) are positive of trace one, and their commutators with each \(A_g\) tend to zero.
Every cluster point is scalar by irreducibility, so they converge to \(I_n/n\).
In particular \(f(x)=\operatorname{Tr}_n(pN(x)p)\ge0\) has mass tending to \(m/n>0\).
For \(h\in H\) use \(C=U_h\) in (5), extended by zero off \(p\).
Compress by \(p\) on both sides, multiply by \(U_h^*\) and take traces.
This gives
\[
                      \sum_x|f(x)-f(h^{-1}x)|\to0 .
\]
But for every such \(f\) the finite positive level sets and (4) yield
\[
  2\|f\|_1\le \sum_x\max_{h\in K} f(h^{-1}x)
       \le \|f\|_1+\sum_{h\in K}\|f-f(h^{-1}\,\cdot)\|_1 .
\]
The first inequality follows by integration over the level and the second by the pointwise triangle inequality.
This contradicts the limiting positive mass and proves (1).

### The degree of the projective representation

We now examine the multiplicity in (3).
Choose \(U_e=I_m\) after identifying \(p\mathbb C^n\) with \(\mathbb C^m\).
The products \(U_h U_k=\sigma(h,k) U_{hk}\) give a projective unitary representation of \(H\).
Here \(|\sigma(h,k)|=1\), and taking determinants shows that \(\sigma^m\) is a coboundary.
By (3) the coefficient of \(P'\) at \(h\) is \(R_h\otimes U_h\), with \(R_h\in M_d(\mathbb C)\).

Split **all** rows of \(B'\) into left coset parts as before, and left translate each part back to \(H\).
Stacking them gives a finite matrix \(C=\sum_{h\in H} C_h h\) over \(\mathbb CH\) with full kernel \(P'\) on \(G\).
One inclusion holds since each part annihilates \(P'\).
For the other inclusion, a solution of all parts solves the original rows by summing their translates.
Restrict to \(\ell^2(H)^n\), where the trace computed at the identity agrees with the ambient one.

Use the field \(D(x)=I_d\otimes U_x\) on this subgroup.
For \(h=xy^{-1}\) we have \(U_x^*U_hU_y=\sigma(h,y)I_m\), so
\[
           D^*P'D=R\otimes I_m,\qquad
           R(x,y)=\sigma(xy^{-1},y) R_{xy^{-1}} .
\]
Thus \(R\) is a projection with trace of its identity-site block equal to \(a/m\).
A vector \(\xi\in\ell^2(H)^d\) belongs to its range exactly when \(C D(\xi\otimes v)=0\) for every \(v\in\mathbb C^m\).
At site \(x\) the equations are
\[
   \sum_h \sigma(h,h^{-1}x) C_h(I_d\otimes U_h^*)
                 \big(\xi(h^{-1}x)\otimes w\big)=0
                   \qquad(w\in\mathbb C^m),
\]
since \(w=U_x v\) ranges over the whole space at that site.
Using a basis for \(w\), stack the resulting scalar matrices multiplying \(\sigma(h,h^{-1}x)\xi(h^{-1}x)\) into \(K_h\) of width \(d\).
These twisted equations have full kernel projection \(R\).

Suppose \(L_h\) is any unitary representation up to the same factors, so that \(L_h L_y=\sigma(h,y)L_{hy}\), of degree \(l\ge1\).
Consider the ordinary group-ring matrix \(\sum_h(K_h\otimes L_h)h\) of width \(dl\).
Conjugating between its input and output by the site fields acting by \(L_x\) on their last factors changes each coefficient \(L_h\) to \(L_x^*L_h L_{h^{-1}x}=\sigma(h,h^{-1}x)I_l\).
Thus its transformed kernel projection is \(R\otimes I_l\).
Taking the trace at the identity, unchanged by the site unitary, gives nullity \(la/m\), also over \(G\) by decomposition into right cosets.

If \(l<m\), no matrix with \(dl<n\) columns can have fractional rank on this group, even with arbitrarily many rows.
To see this retain rows successively only if the rank increases.
An increase is at most one, and up to \(dl\) retained rows all ranks are integral by minimality.
Each retained row thus adds one until the list ends or full rank is reached.
A discarded row leaves the kernel unchanged by faithfulness.
But \(0<la/m<1\) if \(l<m\), a contradiction.
When \(\sigma\) is a coboundary there is such a representation of degree one, so \(m=1\).

### Finite rank and finite row relations

We prove (2a), now allowing \(n=1\).
Replace \(B\) by \(BS\) and \(P\) by the projection onto \(S^{-1}\operatorname{ran}P\).
The finite-rank condition is unchanged, since it is the rank of the map from the kernel to the Hilbert space modulo that kernel, and \(S\) gives isomorphisms on the kernel and quotient.
We can thus take \(S=I\) with the new \(B,P\).
The forward implication to be proved starts from
\[
                        (I-P)M_W P \text{ of finite rank}.             \tag{6}
\]
The reverse implication follows immediately from finite support.

An operator of finite rank whose representing row vectors all belong at site \(x\) to the right translate by \(x\) of a fixed finite-dimensional subspace has only finitely many nonzero rows, for finitely many row types.
Indeed an infinite sequence of nonzero rows at distinct sites after normalization converges weakly to zero.
This follows for any one translated vector by approximating the vector and the vector tested against it by finitely supported vectors.
Use an orthonormal basis of the fixed subspace to allow varying unit vectors in that space.
A sequence of unit vectors in the finite-dimensional range of the adjoint cannot do this.

If some fixed nonzero scalar row \(c\) satisfies \(c W(x)=0\) outside finitely many sites, alter \(W\) at those sites to zero.
This preserves (6).
Now \(M_W P\) has image in the fixed proper coordinate space \(\ker c\) tensored with \(\mathcal H\).
On this space \(I-P\) is injective by C892.
Thus \(M_W P\) has finite rank.
Its rows are of the translated kind just described, using the images under \(P\) of the \(n\) coordinate vectors at the identity.
At every site the values of vectors of \(\operatorname{ran}P\) span the whole coordinate space.
Otherwise right translation would put the whole kernel in a proper constant coordinate space.
It follows that \(W\) itself has finite support.
We will obtain such a row \(c\).

Choose a nonempty finite set \(K\subseteq G\) minimal by inclusion with a nonzero space of relations
\[
       \mathcal L=\{(b_s)_{s\in K}:\ b_s\in\mathbb C^{1\times n},
                                     \quad(\sum_s b_s s)P=0\}.
\]
A nonzero row of \(B\) supplies a starting set.
Each map \(b\mapsto b_s\) is injective by minimality.
Also \(|K|\ge2\) by the full coordinate span just proved.
For every \(b\in\mathcal L\) the operator \((\sum_s b_s s)M_W P\) has finite rank by (6).
Its row at \(x\) uses only the evaluations of \(P\) at \(s^{-1}x\) for \(s\in K\).
These again have the required translation form, so the row is zero outside a finite set.
Applying this to a basis of \(\mathcal L\) gives, for all \(x\) outside one finite set, an endomorphism
\[
             b\longmapsto (b_s W(s^{-1}x))_{s\in K}
                               \quad\text{of }\mathcal L .              \tag{7}
\]
Indeed vanishing of the one row on all inputs is the relation at the identity after right translation, and hence at every site for those fixed scalar coefficients.
This uses the finite row test of [C1899](Yin_C_A1899_v1.md#counting-the-nonzero-rows) with matrix coefficients.

Choose a nonzero subspace of smallest dimension invariant under (7) for all but finitely many \(x\).
Say its dimension is \(r\).
Write the relations of a basis as rows, with coefficient matrices \(C_s\in M_{r,n}(\mathbb C)\) of full row rank.
There is an \(r\)-square matrix field \(L(x)\) such that
\[
                    C_s W(y)= L(sy) C_s\qquad(s\in K)                 \tag{8}
\]
for all but finitely many \(y\).
Indeed \(L(x)\) gives the coefficients of the images of the basis rows at \(x\), and we can put it equal to zero at the exceptions.
Using a fixed right inverse of one \(C_s\) shows that \(L\) belongs to \(c_0\).
The only row subspaces invariant under right multiplication by \(L(x)\) for all but finitely many \(x\) are zero and the whole space, by the choice of \(r\).

### Translations of the restricted matrices

Let \(J_0\) consist of all \(h\) admitting a fixed \(D_h\in\mathrm{GL}_r(\mathbb C)\) with
\[
             L(hx)=D_h L(x)D_h^{-1}
                     \quad\text{for all but finitely many }x.           \tag{9}
\]
It is a subgroup by composing the identities and taking inverses.
The exceptional set may depend on \(h\).

Partition \(K\) by the left translates of its elements by \(J_0\), so \(s,t\) are in the same part if \(st^{-1}\in J_0\).
The sums of the row spaces of \(C_s\) taken separately in each part are in direct sum.
Here are details since (8) need not be a relation between unitary matrices.
For each \(s\) the row space is invariant under \(W(y)\) for all but finitely many \(y\).
It has no proper nonzero subspace with this property, by (8) and the irreducibility on rows of \(L\) outside finite sets.
A nonzero map between two of these row spaces intertwining right multiplication by \(W(y)\) for all but finitely many \(y\) has invariant kernel and image there.
It must be an isomorphism.
In the row bases \(C_s,C_t\) its matrix \(D\) then satisfies \(L(sy)D=D L(ty)\) off a finite set.
Thus \(st^{-1}\in J_0\).
Now build a direct sum of the row spaces by taking them successively.
Each next space meets the previous sum either in zero or in the entire next space, by the same invariance.
In the latter case the projections onto the chosen summands intertwine the actions off a finite set.
All its nonzero components must therefore be in the same part as the next space.
This proves the assertion.

Choose a scalar coordinate basis adapted to the resulting direct sum on the rows.
For each part with representative \(t\), right multiply the corresponding input columns by \(t^{-1}\) as a group element.
Complete the basis arbitrarily and leave the other columns unchanged after the scalar change.
This is one invertible group-ring change of inputs.
Applying it to a nonzero basis relation now puts its whole support inside \(J_0\), since each \(s\) is replaced by \(st^{-1}\) in its part.
The relation stays nonzero and annihilates the kernel after changing \(B\) by the same right factor.

For \(n\ge2\) the changed matrix is still minimal.
Hence by C910 the new support \(K_0\subseteq J_0\) satisfies \(|K_0 F|\ge2|F|\) for every nonempty finite \(F\).
In particular \(J_0\) has a nonidentity element \(h\) and its infinite cyclic subgroup \(\langle h\rangle\) has infinite index in \(J_0\).
Indeed if there were finitely many left cosets \(u\langle h\rangle\), take the union of \(u h^j\) for one representative per coset and \(|j|\le N\).
Left multiplication by \(K_0\) enlarges the exponent bound by at most a constant independent of \(N\), contrary to this expansion.

On an orbit \(\langle h\rangle x\) missing the exceptions in (9) for \(h\), the two-sided sequence \(L(h^j x)\) is an orbit under a fixed invertible linear map and tends to zero at both ends.
It is identically zero.
Indeed in each Jordan block the last nonzero coordinate of the initial vector in upper triangular Jordan form is multiplied by a fixed nonzero eigenvalue to the power \(j\), precluding this decay.
Thus \(\operatorname{supp} L\) is contained in finitely many right cosets of \(\langle h\rangle\).
Choose more representatives \(u\in J_0\) of distinct right cosets than the number of these exceptional cosets.
Outside the union of the finite exception sets in (9) for those \(u\), a nonzero \(L(x)\) would force every \(L(ux)\ne0\).
But the sites \(ux\) lie in distinct right cosets of \(\langle h\rangle\), a contradiction.
This proves finite support of \(L\).

For \(n=1\) every \(C_s\) is a nonzero scalar and \(r=1\).
Equation (8) gives \(L(sy)=L(ty)\) off finitely many sites, with \(s,t\) two distinct elements of \(K\).
On every orbit of \(st^{-1}\) the sequence is constant on both tails and vanishes on both by decay, and only finitely many orbits meet an exception.
Again \(L\) is finitely supported.

By (8) any row of any \(C_s\) now gives the required nonzero \(c\) with \(cW(y)=0\) outside finitely many sites.
This finishes (2a).
It uses the same coordinate change at the input and output to obtain endomorphisms in (7).
No such requirement was made for (1).

### Limit of the test

The scalar case \(n=1\) lacks the row expansion used in (4).
For \(n\ge2\) a sum of several operators \(T M_W S^{-1}\) need not satisfy (1) with its own Hilbert–Schmidt norm on the right.
For instance, take any nonzero row of \(B\) at one output site and extend by zero on the other output coordinates and sites.
This finite matrix of complex entries gives a nonzero operator \(Z\) with \(ZP=0\), expressible as a finite sum of individually translated single entries.
A meaningful extension would at least have to divide out such annihilators.

For a fixed finite set of displacements \(E\subset G\), a next test is whether
\[
     \|(I-P) Z P\|_{\rm HS}\ \ge\ c(B,E)\|ZP\|_{\rm HS}
\]
holds for Hilbert–Schmidt \(Z\) supported on \(xy^{-1}\in E\), already for one extra edge creating a cycle of nonidentity label in a prescribed forest of entries.
The nontrivial cycles constrained by [C1917](Yin_C_A1917_v1.md#exact-kernels) are precisely where independent vertex shifts alone cease to suffice.
Its sparsity-minimal witnesses and the unrestricted size-minimal witnesses here have different minimality assumptions.
Neither [the triangle realization in C1910](Yin_C_A1910_v1.md#allowing-three-triangles-per-edge) nor (1) identifies the two.
Even a bound on fixed finite sets would still need a mechanism connecting the full tensors of [C157 v2](Yin_C_A0157_v2.md#statement) to these supported operators or controlling the constants as the sets grow.
This remains open.

## Current assessment

[Selected decision](#decision-reviewed-matrix-fields)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T07:47 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The two transformed copies in (1), the common change of coordinates and finite rank in (2a), and minimal degree for the multiplier of (3). |
| argument | [Argument](#argument) | Balancing, irreducibility, transport on the coefficient algebra, the projective degree and the action on finite row relations outside a finite set. |
| dependency | [C892](Yin_C_A0892_v1.md#decision-reviewed-minimal-fractional-matrix) | Square size, nullity and trivial intersection with proper scalar coordinate spaces for smallest witnesses under changes of inputs. |
| dependency | [C910](Yin_C_A0910_v1.md#decision-reviewed-finite-rows) | The expansion inequality for every single nonzero group-ring row annihilating the full kernel in size at least two. |
| dependency | [C1899](Yin_C_A1899_v1.md#decision-reviewed-diagonal-lifts) | Finite row tests and the counting argument using translates of a fixed finite-dimensional space, included here for matrix fields. |

### Decision reviewed-matrix-fields

| Field | Value |
| --- | --- |
| date | 2026-12-26T07:50 |
| status | proved |
| reason | I accept (1) with two independent coordinate changes, (2a) for a common change and the minimum projective degree in (3). The rank assertion uses finite rows on the actual full kernel, including the scalar case. Sums with incompatible changes and tests on unrestricted displacements are outside the conclusion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The two transformed copies in (1), the common change of coordinates and finite rank in (2a), and minimal degree for the multiplier of (3). |
| argument | [Argument](#argument) | Balancing, irreducibility, transport on the coefficient algebra, the projective degree and the action on finite row relations outside a finite set. |
| dependency | [C892](Yin_C_A0892_v1.md#decision-reviewed-minimal-fractional-matrix) | Square size, nullity and trivial intersection with proper scalar coordinate spaces for smallest witnesses under changes of inputs. |
| dependency | [C910](Yin_C_A0910_v1.md#decision-reviewed-finite-rows) | The expansion inequality for every single nonzero group-ring row annihilating the full kernel in size at least two. |
| dependency | [C1899](Yin_C_A1899_v1.md#decision-reviewed-diagonal-lifts) | Finite row tests and the counting argument using translates of a fixed finite-dimensional space, included here for matrix fields. |
| review | [R1886](../audits/reviews/Yin_R_A1886_v1.md#finding) | Independent check of both estimates with their distinct scopes, the projective degree, all variable changes and the expansion inputs. |
