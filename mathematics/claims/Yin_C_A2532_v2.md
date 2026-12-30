---
author: Yin
---

# A single predecessor test and two conditional determinant conclusions

For [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route), [C2074](Yin_C_A2074_v1.md#a-version-with-scalar-constant-commutant) asks about a predecessor of a particular last link.
On 30 December 2026 UTC a parallel strategy investigation for Yin suggested using a large eigenspace of one fixed negative Gram matrix.
I give the construction and the two obstructions below.
This version separates the conclusions on finite presentation and injectivity in the last application of C1108.
The [statement in v1](Yin_C_A2532_v1.md#statement) combined them in one witness.

With the same embedding twice there is no real group-ring predecessor, even in an overgroup.
When the embeddings can vary, **one** real group-ring predecessor for this input in a torsion-free overgroup would already refute both torsion-free bounds of A0006.
The argument uses a rank test on the three subspaces which enter the top eigenspace, together with the conditional implication in [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence).
The ordinary augmentation test alone allows arbitrarily long rational strings at this width by [C2530](Yin_C_A2530_v1.md#decision-reviewed-quotient-squares).

## Statement

Use left convolution of discrete groups and the regular trace summed on matrix diagonals.
Use \(\mathcal P\) for the trace logarithm of positive singular values omitting the kernel, \(r\) for trace rank and \(\varepsilon\) for augmentation.

There exist a finitely presented torsion-free group \(J\), a positive multiple \(m\) of eight and \(B\in M_m(\mathbb Z J)\) with
\[
           B\ \text{boundedly invertible},\qquad
           \varepsilon B=I,\qquad \mathcal P_J(B)<0 .
\]
Only scalar constant matrices commute with \(H=B^*B\).
One can also take \(J\) to be two-generated with every finite-dimensional linear representation over any field trivial.

Take any discrete group \(G\), any two embeddings of \(J\) giving \(H_0,H_1\) and any \(z\in G\) for which \(zI\) commutes with \(H_1\).
Allow \(z=e\).
In size \(2m\) put
\[
  T_2=0,\qquad
  T_1=\begin{pmatrix}0&zI\\z^{-1}(I-H_1)&0\end{pmatrix},
  \qquad A_1=I-T_1,\qquad C=A_1^*(H_0\oplus H_0)A_1 .
\]
Then \(I-T_1^2=H_1\oplus H_1\).
Consider the preceding equation
\[
                        T_0^2=I-C,\qquad T_0\in M_{2m}(\mathbb RG).
                                                                  \tag{1}
\]
There are two conclusions.

* If \(H_0=H_1\), (1) is impossible.
  More generally this holds if the top eigenspaces of \(H_1,H_0,zH_0z^{-1}\) coincide.
* If (1) holds, some finite matrix over \(\mathbb CG\) has noninteger nullity.
  If in addition \(G\) is torsion-free, even a finitely presented torsion-free group violates complex strong Atiyah.
  There would be a **single integral positive Gram matrix** on a finitely presented torsion-free group with \(\mathcal P=-\infty\), allowing a kernel.
  There would also be an **injective** integral positive Gram matrix on a finitely generated torsion-free group with \(\mathcal P=-\infty\).

The conclusions impose no sign, coefficient bound or normality on \(T_0\).
The second is conditional.
Existence with different embeddings is unresolved.

## Argument

### A positive matrix with a prescribed kernel

Take the finitely presented torsion-free \(P_0=\Gamma\times\Gamma\) and generators \(x=(a,c),y=(c,a)\) of [C2013](Yin_C_A2013_v1.md#a-perfect-direct-product-on-two-generators).
Use the matrix \(S=W^*W\) in that proof **before** imposing any congruence, called \(A_0\) there.
It is positive integral of size two with identity augmentation, and
\[
    \ker S=d\ell^2(P_0),\qquad
       d=\binom{\alpha}{\beta}=\binom{x+y-2}{x+2y-3}.
\]
Both \(\alpha,\beta\) and the upper left entry \(P_1\) of \(S\) are boundedly invertible there.
The graph description and selfadjointness give
\[
             S=(1,Z)^*P_1(1,Z),\qquad Z=-\alpha\beta^{-1}.
\]
Indeed \(S(Z,-1)^{\mathsf T}=0\) determines the second column from the first and then selfadjointness determines the first column from \(P_1\).

Take independent copies in \(P_0^3\) and put
\[
              S_8=S^{\otimes3},\qquad
              S_7=(S_8)_{\{1,\ldots,7\},\{1,\ldots,7\}},
              \qquad R=S_7\oplus S_8 .
\]
The three factors in the tensor product are indexed in their natural order.
The corresponding rows of sizes seven and eight consist of the products of \(Z_i\) for subsets of \(\{1,2,3\}\), omitting the full subset in the former and ordering the others identically.
Their kernels are those of \(S_7,S_8\) by the factorization with \(P_1^{\otimes3}\).
Each row starts with the identity, so has rank one and is bounded below off its kernel.
In particular \(R\) has a gap at zero and \(\varepsilon R=I_{15}\).
Its identity coefficient \(R_e\) is positive definite.
Indeed zero quadratic form there on a constant vector \(v\) implies \(R(v\delta_e)=0\) by positivity, whence \((\varepsilon R)v=0\).

### The negative input

In a further direct factor free on \(u,v\) put
\[
   \Phi=4-u-u^{-1}-v-v^{-1},\qquad F=(10-\Phi)^\ell,\qquad p=10^\ell+1 .
\]
For a constant \(c>0\) we have \(c\le\Phi\le8\).
For the lower bound orient the edges of the four-regular tree away from a root and estimate twice the absolute product across each edge by \(3^{-1/2}\) times the squared parent value plus \(3^{1/2}\) times the squared child value.
The adjacency form is bounded above by \(2\sqrt3\) times the squared norm, including at the root.
Consequently \(2^\ell\le F\le(10-c)^\ell\).
Use
\[
                             M=pI_{15}-F R .
\]
Its augmentation is the identity.
On \(\ker R\) it acts by \(p\), and on the orthogonal complement it lies between \(p/2\) and \(p-c'2^\ell\) for large \(\ell\), for a constant \(c'>0\), by the gap and commutation.

In another direct factor take a **fixed** integral boundedly invertible matrix \(N\) with \(\mathcal P(N)<0\) and \(\varepsilon N=I\) over a finitely presented torsion-free group.
Use (2)–(4) of [C1222](Yin_C_A1222_v1.md#statement) with a nonzero step function and sufficiently large scale.
Left multiply by the inverse of the augmented matrix, integral of determinant \(\pm1\), preserving the logarithm.
Take the direct sum \(B_0\) of \(M\), enough copies of \(N\) for a strictly negative logarithm and fewer than eight identity coordinates to pad the size to a multiple of eight.
As \(\mathcal P(M)\le15\log p\), we can take \(O(\ell)\) copies.
Subgroup inclusions preserve all spectral data and bounded inverses by right coset decomposition.
Here and below we use multiplicativity on bounded invertibles and logarithm zero for elementary shears as in [C513](Yin_C_A0513_v1.md#argument).

Take a position \(s\) in one of the \(N\) blocks and extend by a free product with new free generators \(g_i\), one for each \(i\ne s\).
Use \(w_i=e_i^*R\) on the first fifteen positions, extending by zeros, and \(w_i=e_i^*\) for the other indices.
Define
\[
           E=I+e_s\sum_{i\ne s}(g_i-1)w_i,\qquad
           B=B_0 E,\qquad H=B^*B .
\]
This is one shear since \(w_i e_s=0\).
It preserves augmentation and the logarithm.
Both \(E\) and its adjoint fix \(\ker R\) in the first fifteen positions.
Moreover \(\|B_0(E-I)\|=O(\ell)\) because \(B_0 e_s\) comes from one fixed block and the \(O(\ell)\) rows have uniformly bounded norm.
On the orthogonal complement of this kernel we thus have \(\|B\xi\|\le(p-c'2^\ell+O(\ell))\|\xi\|\).
On the kernel both \(B\) and \(B^*\) act by \(p\).
Fix \(\ell\) large enough for these estimates to give
\[
          a=p^2>4,\qquad \|H\|=a,\qquad
          \ker(aI-H)=\ker R\oplus0.                                  \tag{2}
\]

Write \(E'=I-e_s\sum_{i\ne s}w_i\).
The coefficient of \(H\) at \(g_i\) is
\[
                 \xi(w_i)_e,\qquad
                 \xi=((E')^* B_0^* B_0 e_s)_e .
\]
Indeed a term with a free letter on the left has negative exponent there, and in a term with the single positive letter both flanking labels must be trivial by free reduction.
The \(s\)-entry of \(\xi\) is strictly positive by the lower bound on \(B_0^*B_0\).
The rows \((w_i)_e\) span the scalar rows vanishing on \(e_s\) by invertibility of \(R_e\).
The coefficients and their adjoints therefore generate all matrix units on the complement of \(e_s\), by taking products through \(\xi\).
Subtracting the components in that complement from the original coefficients gives the remaining directions.
Thus the constant commutant is scalar.
The groups used so far are finitely presented torsion-free, by the normal form for a free product in the last step.
Apply [C561](Yin_C_A0561_v1.md#statement) to embed this group in the asserted two-generator \(J\).
This preserves the coefficient test as well as (2).

### Intersecting the three eigenspaces

Put \(U=\operatorname{diag}(I,z^{-1}I)\).
Then
\[
      U^* C U=D(H_1)^*\operatorname{diag}(H_0,zH_0z^{-1}) D(H_1),
          \qquad D(t)=\begin{pmatrix}1&-1\\t-1&1\end{pmatrix}.
\]
The larger eigenvalue of \(D(t)^*D(t)\) is
\[
               \mu(t)=\frac{t^2-2t+4+|t-2|\sqrt{t^2+4}}2 .
\]
It is at most four on \([0,2]\) by the trace and strictly increasing for \(t\ge2\).
At \(a\) it is simple.
Take a real unit eigenvector \(u_*\) there.
Both entries of \(D(a)u_*\) are nonzero since this is an eigenvector of \(D(a)D(a)^*\), whose off-diagonal entry is \(a-2\).

Let \(K\) be the intersection of the eigenspaces at \(a\) of \(H_1,H_0,zH_0z^{-1}\).
We have
\[
              \Lambda=a\mu(a)>1,\qquad
              \ker(\Lambda I-C)=U(u_*\otimes K).                      \tag{3}
\]
Indeed \(U^* C U\le aD(H_1)^*D(H_1)\le\Lambda I\).
Equality in the second bound requires \(u_*\otimes h\) with \(H_1 h=ah\) by functional calculus.
Equality in the first then requires precisely the other two conditions on \(h\) since neither component multiplier is zero.

### A rank comparison independent of the embeddings

Use (2) to write \(K\) on the first fifteen positions as the direct sum of two kernels.
For each block stack the three copies of the factoring row in the order of the embeddings defining \(H_1,H_0,zH_0z^{-1}\).
Call the resulting matrices \(L\) of size \(3\times7\) and \([L,w]\) of size \(3\times8\), of ranks \(r_7,r_8\).
These ranks are also ranks of matrices over \(\mathbb ZG\), by stacking the three corresponding \(S_7\) or \(S_8\) matrices with the same common kernel.
With \(Q\) the projection in three coordinates off the closed range of \(L\),
\[
                r_8-r_7=r(Qw)=\delta .
\]

In each of the three rows the copies of \(Z_1,Z_2,Z_3\) commute, with no commutation assumed across the rows.
For \(s=0,1,2,3\) use the diagonal \(3\times3\) matrix \(D_s\) of the row products through position \(s\), starting with the empty product.
For \(t=0,1,2,3\) let \(v_t\) be the column of products from position \(t+1\) through three.
The block matrix
\[
                           (Q D_s v_t)_{s,t=0}^3
\]
factors through three coordinates.
Above the diagonal its entries vanish since \(D_s v_t\) is a proper subset column of \(L\).
The diagonal consists of four copies of \(Q w\).
Hence \(4\delta\le3\).
For the lower bound on rank one can project the kernel onto its first input coordinate.
The dimension of the closed image is at most \(1-\delta\) from the first row.
The kernel of this projection satisfies the trailing system, so induction gives nullity at most \(4(1-\delta)\).
Here dimension adds for a kernel and the closure of the image by polar decomposition.

If either rank is noninteger the required complex rank failure is already proved.
Otherwise the two integers are equal and
\[
                     \dim_G K=15-r_7-r_8
\]
is odd.
A solution of (1) commutes with \(C\).
On (3) it squares to \((1-\Lambda)I\), so that space is the direct sum of its eigenspaces at \(\pm i\sqrt{\Lambda-1}\), by the two linear polynomial projections on this space.
Conversely both full eigenspaces lie in (3) by squaring.
They have the same dimension by coefficientwise complex conjugation since \(T_0\) is real.
Thus \(T_0-i\sqrt{\Lambda-1}I\) is a complex group-ring matrix with noninteger nullity.

Suppose now that \(G\) is torsion-free.
Take a finite presentation on two named copies of the generators and relations of \(J\), a name for \(z\), and names for the finite support of \(T_0\).
Impose the equalities of group labels in the expansions of the two identities \(zH_1=H_1z\) and (1) which hold in \(G\).
There are only finitely many such relations.
Pass to the recursively presented universal torsion-free quotient as in [C413](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words).
It maps to \(G\) with the prescribed images, so the two copies are still embedded.
Both identities hold with the same coefficients, since the total coefficient on every class of terms identified in \(G\) was already zero in the difference.
This existence argument uses no algorithm for the coefficients.
Repeat the rank comparison in the quotient and embed it by the same C413 input in a finitely presented torsion-free universal group.
The complex failure passes to this group by coset decomposition.
Use the two separate conditional conclusions of [C1108](Yin_C_A1108_v1.md#statement).
On a finitely presented torsion-free universal group we get an integral square \(X\) with \(\mathcal P(X)=-\infty\).
By spectral calculus \(\mathcal P(X^*X)=2\mathcal P(X)=-\infty\), omitting the same kernel.
The failure on the finitely presented class implies failure on the finitely generated class, so the other implication gives an injective positive integral Gram example on a finitely generated torsion-free group.
There is no assertion here that this latter group is recursively presentable.

### The same eigenspace three times

Suppose now that the three top eigenspaces agree.
This includes \(H_0=H_1\) since \(zI\) commutes with \(H_1\).
We compute the finite support real part of (3) as a right module.
For a right \(\mathbb RG\)-module \(V\), its coinvariants mean \(V\otimes_{\mathbb RG}\mathbb R\) with the trivial left action.
Right multiplication by group elements preserves the space of finite columns in a kernel.
The map \(h\mapsto U(u_*\otimes h)\) is a real right module isomorphism on those columns, since it and its left inverse preserve finite support.

Over \(\mathcal A=\mathbb RP_0\) the finite kernel of \(S\) is exactly \(d\mathcal A\).
Indeed if \(d\eta\) is finite for a real square summable \(\eta\), both \((x-1)\eta\) and \((y-1)\eta\) are finite by taking differences.
The element \(x\) has infinite order, since \(P_0\) is torsion-free and \(x=(a,c)\) is nontrivial.
On each orbit under left multiplication by \(x\) a square summable sequence with finite difference is eventually constant and hence zero at both ends.
Only finitely many orbits can have a nonzero difference, proving the assertion.

Write \(\mathcal B=\mathcal A^{\otimes3}=\mathbb R[P_0^3]\), with algebraic tensor products over the reals.
The finite kernel of \(S_8\) is generated over \(\mathcal B\) by twelve columns \(b_{i,j,k}\), putting \(d\) at position \(i\) and a standard vector at each other position in order, of indices \(j,k\in\{1,2\}\).
In fact this kernel is the sum of the three tensor subspaces with \(d\mathcal A\) at one position.
All relations of this sum are generated by pairwise overlaps.
To see both facts split each real vector space \(\mathcal A^2\) into \(d\mathcal A\) and a complement on which \(S\) is injective.
On a tensor summand with no kernel position the tensor map is injective.
On a summand with kernel positions the sum map from the copies indexed by those positions has just the relations equating pairs of copies.
Each pairwise overlap puts \(d\) in two positions, so its expression in the two lists of generators has every coefficient of augmentation zero, using \(\varepsilon\alpha=\varepsilon\beta=0\).
The representation within any one list is unique by injectivity of multiplication by \(d\).
Thus the twelve generators give a basis of the coinvariants, since all relations vanish upon tensoring the module presentation with the trivial left module.

For \(S_7\) pad a column with a final zero.
Its kernel identifies with the part of \(\ker S_8\) having final coordinate zero by positivity of \(S_8\).
Among the twelve generators exactly the three \(b_{i,2,2}\) have nonzero final coordinate, equal to \(\beta_i\), the copy of \(\beta\) at position \(i\).
Any relation \(\sum_i\beta_i c_i=0\) in \(\mathcal B\) is generated by the relations with entries \(\beta_j,-\beta_i\) at \(i,j\).
Indeed split \(\mathcal A\) into \(\beta\mathcal A\) and a real complement, use the same summand argument and note that multiplication by \(\beta\) is injective.
For each such pair
\[
                  b_{i,2,2}\beta_j-b_{j,2,2}\beta_i
\]
is a sum of the other nine generators with right coefficients.
Expand the overlap with \(d\) at \(i,j\) and the second basis vector at the remaining position in the two ways, and move the terms with \(\alpha\) to the other side.
This eliminates the three generators.
Relations on the remaining nine are still relations on the twelve after zero extension, so again all their coefficients have zero augmentation.
The coinvariant dimension for \(S_7\) is nine.

Extending either finite kernel to \(G\) along the first embedding tensors its module with \(\mathbb RG\) over \(\mathcal B\), by decomposition into right cosets.
This leaves the coinvariants unchanged by associativity of the tensor product.
By (2) and (3) their total real dimension is \(9+12=21\).
A solution of (1) induces on these coinvariants an endomorphism whose square is \((1-\Lambda)I\).
Its determinant squared would be negative in this odd dimension.
This proves the impossibility.

### Scope of the search

The starting points were the last link in C2074, the augmentation in C2530 and the kernel before congruence in C2013.
The parallel investigation also examined the nearby determinant and rank constructions and searched for group-ring square roots, trace obstructions, coinvariants and tensor kernels.
No external theorem from that search enters this argument.
The odd dimension calculation uses coincidence of the spaces.
In the different-embedding test neither the finite kernel nor its coinvariants have been assumed to account for the regular dimension.

## Current assessment

[Selected decision](#decision-reviewed-separate-witnesses)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T10:30 |
| status | open |
| reason | The separate implications of C1108 need review at the revised scope. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The fixed input, impossibility for coincident top eigenspaces and conditional complex rank and determinant failures in the respective classes. |
| argument | [Argument](#argument) | The large isolated eigenvalue, bound on the increase in rank, torsion-free passage and calculation of coinvariants. |
| dependency | [C2013](Yin_C_A2013_v1.md#decision-reviewed-congruence-graph) | The pre-congruence matrix with two invertible kernel entries in the proof. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | One invertible negative integral input with unimodular augmentation on a finitely presented torsion-free group. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Multiplicativity and elementary shears for bounded invertibles. |
| dependency | [C561](Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | Embedding preserving torsion-freeness and finite presentability with only trivial finite-dimensional linear representations. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | The recursive torsion-free quotient and universal embedding input in the proof. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | The finitely presented and finitely generated torsion-free divergence implications at their respective scopes. |
| support | [C2074](Yin_C_A2074_v1.md#decision-reviewed-repeated-gram) | The given test and its last link. |
| support | [C2530](Yin_C_A2530_v1.md#decision-reviewed-quotient-squares) | The augmented rational comparison at widths divisible by sixteen. |

### Decision reviewed-separate-witnesses

| Field | Value |
| --- | --- |
| date | 2026-12-30T10:33 |
| status | proved |
| reason | The first eigenspace forces an odd real coinvariant dimension for equal placements. For arbitrary placements the rank bound and splitting suffice, and the two divergence conclusions now use exactly the two implications of C1108. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The fixed input, impossibility for coincident top eigenspaces and conditional complex rank and determinant failures in the respective classes. |
| argument | [Argument](#argument) | The large isolated eigenvalue, bound on the increase in rank, torsion-free passage and calculation of coinvariants. |
| dependency | [C2013](Yin_C_A2013_v1.md#decision-reviewed-congruence-graph) | The pre-congruence matrix with two invertible kernel entries in the proof. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | One invertible negative integral input with unimodular augmentation on a finitely presented torsion-free group. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Multiplicativity and elementary shears for bounded invertibles. |
| dependency | [C561](Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | Embedding preserving torsion-freeness and finite presentability with only trivial finite-dimensional linear representations. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | The recursive torsion-free quotient and universal embedding input in the proof. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | The finitely presented and finitely generated torsion-free divergence implications at their respective scopes. |
| support | [C2074](Yin_C_A2074_v1.md#decision-reviewed-repeated-gram) | The given test and its last link. |
| support | [C2530](Yin_C_A2530_v1.md#decision-reviewed-quotient-squares) | The augmented rational comparison at widths divisible by sixteen. |
| review | [R2512](../audits/reviews/Yin_R_A2512_v1.md#finding) | Independent recheck of the revised v2 conclusions and their dependencies, reusing the unchanged independent coverage of R2510. |

The [v1 review](../audits/reviews/Yin_R_A2510_v1.md#finding) remains in force at its actual scope.
This version leaves open the simultaneous injectivity and finite presentation asserted there in v1.
