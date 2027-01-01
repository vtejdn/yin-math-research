---
author: Yin
---

# Finite index divides the number of outputs of the sparse determinant examples

On 1 January 2027 UTC a parallel investigation for Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) used a permutation module to obstruct extension of the rational cokernel in [C1222 (7)–(9)](Yin_C_A1222_v1.md#connecting-successive-outputs) on the original free product.
I give that obstruction below and extend the method to arbitrary coefficient group embeddings, the identity augmentation, the final pencils and the tree construction.
The key is to test every unitary kernel with finite rows, then apply the algebraic trace theorem to a finite resolution.
The permutation module is used to test exact restriction, while the logarithmic determinant always uses the regular trace summed on matrix diagonals.

## Statement

### Full restriction

Let \(K\le G\) have index \(d<\infty\), with \(G\) torsion-free.
Use representatives \(t_i K\) of the left cosets.
Write \(\Phi_K(Y)\) for the matrix over \(\mathbb CK\) of \(Y\in M_k(\mathbb CG)\) acting by multiplication on the left, in the free right module basis given by the \(t_i\) in each coordinate.
The size is \(kd\).
This gives
\[
                        \mathcal P_K(\Phi_K(Y))=d\mathcal P_G(Y)         \tag{1}
\]
including kernels and the value \(-\infty\).
Indeed the basis identifies the regular Hilbert spaces, and right translations give the same diagonal of each singular spectral projection at every \(t_i\).

For a matrix \(X\) with \(l\) columns over \(\mathbb CH\), put
\[
 E_H(X)=\mathbb CH^{1\times l}/
        \{v:\pi(v)x=0\text{ for every unitary representation }\pi
                             \text{ of }H,\ x\in\ker\pi(X)\}.           \tag{2}
\]
We use left modules and all Hilbert dimensions.
In particular, an invertible group-ring change of columns gives an isomorphism of these modules, a change of rows by an invertible matrix preserves the kernel, and adjoining an identity summand does not change the module.
The same is true of adjoining a summand injective in every unitary representation.

Form a nonempty finite direct sum \(X\) of the following blocks.
For each block use independently a sufficiently large admissible \(P\) of [C1108](Yin_C_A1108_v1.md#parameters-and-the-split-weights), its total number \(n=n(P)\) of outer positions after all repetitions and depth \(r\ge1\) as in C1222.

* Use the sparse \(A_r\) of C1222 (9), its positive identity-augmentation version \(T_r\) in (10), or the balanced pencil \(B_r\) in (11).
  Here the depth \(r\) still counts as just \(n\) outer positions.
* One may also take the Gram matrix \(B^*B\) of any such block \(B\), or use the tree construction
  \[
                 D^*D\otimes I+I\otimes B^*B,
                 \qquad D=(a_{ij})_{1\le i\le u,\,1\le j\le u+1}
  \]
  with the \(a_{ij}\) distinct free generators in a new direct factor, \(u\ge 4\), as in [C2865 (1)](Yin_C_A2865_v1.md#statement).
  These operations can be repeated.
  This includes the tree operation used with the sparse examples in [C2891](Yin_C_A2891_v1.md#statement).

Embed the coefficient groups of these blocks and \(K\) into any common group \(H\).
Different blocks may use different embeddings or the same one.
No independence between the images is required.
If
\[
                         E_H(\Phi_K(Y))\simeq E_H(X),                   \tag{3}
\]
then, indexing the blocks by \(i\),
\[
                  \boxed{\quad d\mid \sum_i n_i .\quad}                \tag{4}
\]
In particular this is necessary for stable equivalence by invertible matrices over the **complex group ring**, without any bound on the coefficients, inverses or supports of those changes.

Let \(N\) be the actual size of \(X\) before any stabilization, and \(\rho=1+20\cdot10^{-9}-10^{-6}\).
Then
\[
        N\ge c\sum_i n_i r_i P_i^\rho,\qquad
        kd+l\ge N\quad\Longrightarrow\quad
        k+\frac{l}{d}\ \ge\ c\,
          \frac{\sum_i n_i r_i P_i^\rho}{\sum_i n_i}                  \tag{5}
\]
under (3), for an absolute \(c>0\).
Thus if the displayed weighted average tends to infinity, full restriction from bounded size is impossible even with \(O(d)\) extra coordinates on the restricted side.
This applies in particular to the direct sums prescribing depths in C1222 (12)–(13) as \(L\to\infty\).

### Separate depths and the original free product

For the unmodified \(A_{r_i}\), replace (3) by isomorphism of the algebraic row cokernels over \(\mathbb CH\), namely the quotients by the left spans of the rows.
Then
\[
                     d\mid\sum_{i:r_i=j} n_i\qquad (j\ge1).            \tag{6}
\]
This holds with arbitrary identity stabilizations, as well as added summands invertible in the group ring.

If all the \(A_{r_i}\) use the same original free product \(K=G_P*G_P\), with the original placement and \(H=K\), already (3) forces \(d=1\).
Here one can mix the copies and depths without preserving any of the displayed direct summands.

These are restrictions on exact algebraic realization.
The size estimate does not cover arbitrary stabilization on the restricted side, and equality of regular singular laws need not supply (3).
The method does not exclude retaining just a small spectral subspace.
Neither of the torsion-free bounds in A0006 v2 is decided.

## Argument

### Detecting rows in unitary representations

For a left group-ring module \(M\), let \(N_u(M)\) be the intersection of kernels of all module maps into unitary Hilbert representations.
Use algebraic module maps, without completing the source.
Write \(N_r(M)\) for the intersection using just the left regular representation, equivalently arbitrary sums of it by testing coordinate projections.
Then (2) is the row cokernel \(M\) divided by \(N_u(M)\), since a map out of \(M\) chooses the images of the basis rows subject to the equations \(\pi(X)x=0\).
Both intersections and the resulting quotients commute with finite direct sums.

They also commute with restriction to a finite index subgroup.
One inclusion for \(N_u\) follows by restricting each target and map.
For the reverse, given a \(K\)-map \(f\) into a unitary \(K\)-representation \(V\), take the \(G\)-map
\[
                  v\longmapsto \sum_{tK\in G/K}
                                 t\otimes f(t^{-1}v)                  \tag{7}
\]
into the induced representation, a Hilbert sum of copies of \(V\) indexed by \(G/K\).
The \(K\)-equivariance makes the terms independent of representatives, and \(G\) permutes these copies by unitary maps.
Using the identity as one representative recovers \(f\) there.
For \(N_r\), the regular representation restricts to copies of the smaller regular representation, and induction of the latter gives the larger one.

For an arbitrary inclusion \(K\le H\), both constructions commute with algebraic induction \(\mathbb CH\otimes_{\mathbb CK}-\).
Indeed a map into a unitary \(H\)-space kills the induced submodule from \(N_u\) by restriction.
Conversely an induced module vector has only finitely many coset components.
For a component detected by a \(K\)-map, induce that map into the Hilbert sum over the cosets.
Its chosen component remains nonzero.
The regular case follows in the same way, and induction preserves kernels and quotients by the free coset decomposition.

Write \(M_G(Y)\) for the row cokernel of \(Y\).
Its restriction to \(K\) is the row cokernel of \(\Phi_K(Y)\).
Indeed for a scalar entry \(y\), the coefficient at \(t_i\) of \(yt_j\) in the right module basis is
\([t_i^{-1}y t_j]_K\), with brackets retaining the group terms in \(K\).
The coefficient at \(t_j^{-1}\) of \(t_i^{-1}y\) in the left module basis \(t_j^{-1}\) is the same.
This proves the assertion and gives
\[
                E_H(\Phi_K(Y))\simeq
              \mathbb CH\otimes_{\mathbb CK}\operatorname{Res}^G_K E_G(Y).
                                                                         \tag{8}
\]

### Divisibility after inducing the restriction

Let \(M\) be a left \(\mathbb CG\)-module and put
\[
             L(M)=\mathbb CH\otimes_{\mathbb CK}\operatorname{Res}^G_K M.
\]
If \(L(M)\) has a finite resolution by finite free modules of alternating rank \(b\), then
\[
                                   d\mid b .                           \tag{9}
\]
Here the free module mapping onto \(L(M)\) has positive sign.
In particular \(M\) is finitely generated in this situation.
Indeed write finitely many generators of \(L(M)\) as finite sums of simple tensors.
The finitely many second factors generate over \(\mathbb CK\), since the quotient by their span induces to zero and the identity coset detects a nonzero quotient.

First suppose \(L(M)\) is free of rank \(b\).
Restrict back to \(K\).
The identity coset and its complement are \(K\)-invariant, so \(\operatorname{Res}^G_K M\) is a direct summand of a free \(\mathbb CK\)-module.
For a finite free cover of \(M\) over \(\mathbb CG\), choose a \(K\)-linear section \(s\) and replace it by
\[
                     \frac1d\sum_{tK\in G/K} t\,s(t^{-1}\cdot).
\]
As in (7) this is a \(G\)-linear section.
Thus \(M\) is represented by a finite matrix idempotent over \(\mathbb CG\), acting on rows from the right.
Its diagonal trace at the identity is an integer by [OpenAI, Corollary 1.2(i)](../audits/literature/Ope26g/Yin_U001.md#ope26g-u001) on this torsion-free **algebraic** group ring.
See the [support proof](../audits/reviews/Yin_R_A0308_v1.md#support-theorem) and [trace deduction](../audits/reviews/Yin_R_A0308_v1.md#torsion-free-consequences) in R308 for the cited edition.
The scalar diagonal trace of the idempotent is unchanged by taking adjoints to switch module conventions, since the trace here equals an ordinary augmented rank.
Restriction multiplies this trace by \(d\) by the basis calculation above, and induction to \(H\) leaves it unchanged.
On \(L(M)\) the trace is \(b\), since applying augmentation to the induced idempotent gives rank \(b\) and its identity trace equals the trace of the free rank \(b\) idempotent.
For the latter equality, an isomorphism of the two images extended by zero on the kernels and its inverse give rectangular matrices with products the two idempotents.
Their identity traces coincide by cyclicity, with no hypothesis on \(H\).
This gives (9) in length zero.

For a longer resolution take a surjection \((\mathbb CG)^q\to M\) with kernel \(J\).
After applying \(L\) this gives a free cover of rank \(dq\) with kernel \(L(J)\).
Let the first free cover in the given resolution have rank \(b_0\) and kernel \(J'\).
The fiber product of the covers splits over each of the two free modules, giving
\[
           L(J)\oplus(\mathbb CH)^{b_0}
                    \simeq J'\oplus(\mathbb CH)^{dq}.
\]
It follows that \(L(J\oplus(\mathbb CG)^{b_0})\) has a shorter resolution of alternating rank
\[
                   b_0-b+dq+(d-1)b_0=d(q+b_0)-b .
\]
Induction proves (9).

### The free pair

Use the notation of C1222 (7) with \(a=\zeta_1,b=\zeta_2\) and now write \(h=2-a-b\).
The letters generate a free group \(\Lambda=\langle a,b\rangle\) of rank two.
Over the original free product, or its image in \(H\), the algebraic row cokernel of \(A_r\) is
\[
                    \big(\mathbb CH/\mathbb CH h^r\big)^n .            \tag{10}
\]
Indeed the defining gates eliminate with unit triangular pivots, the other pivots are invertible scalars or signed identities, and the final output is the \(r\)-th power of a diagonal of nonzero rational multiples of \(h\).
These changes are invertible already over the rational group ring.

In a unitary representation a vector \(x\) killed by \(h\) satisfies \(x=(ax+bx)/2\).
The equality of norms implies \(ax=bx=x\), hence \(h^*x=0\) too.
In particular \(\ker h\) is orthogonal to the range of \(h\) and \(\ker h^r=\ker h\) by descent through the powers.
The unitary quotient in (2) is therefore
\[
                         E_H(A_r)\simeq\mathbb C[H/\Lambda]^n .         \tag{11}
\]
Indeed each coordinate map factors through the class of the identity coset and the permutation module embeds in its unitary Hilbert space.
The trivial module of \(\Lambda\) has a free resolution with ranks \(1,2\), given by the augmentation and the boundary with entries \(a-1,b-1\).
The Cayley tree has no nonzero finite edge cycle, and paths give every vertex difference.
Induction to \(H\) thus gives alternating rank \(-n\) for (11).

For (6) consider, on any module \(M\), the operation
\[
                                 M\longmapsto N_r(N_u(M)) .           \tag{12}
\]
Here the subscript \(r\) on \(N_r\) indicates the regular representation, independently of the depth.
This operation commutes with the restriction and induction in (8).
On one summand of (10), \(N_u\) is the left ideal generated by \(1-a,1-b\) modulo \(\mathbb CH h^r\).
The ideal is free on these generators by the tree calculation, so also on \(1-a,h\).
The quotient is the direct sum of a free module of rank one and \(\mathbb CH/\mathbb CH h^{r-1}\).
The second summand is zero for \(r=1\).
Applying \(N_r\) discards the free summand and keeps the second, since no nonzero regular vector is fixed by the infinite subgroup \(\Lambda\).
Thus (12) decreases all positive depths by one and removes the exhausted summands.
After \(j-1\) iterations take the quotient by \(N_u\) and apply (9) to the resulting induced restriction.
Its alternating rank is \(-\sum_{i:r_i\ge j}n_i\) by (11).
Successive differences give (6).

### The identity augmentation

For the triangle group \(\Gamma\) in [C560](Yin_C_A0560_v1.md#a-relator-matrix-with-unimodular-augmentation) write \(u,v\) in place of its two generators and \(z=uv^{-1}\).
Use \(I_\Gamma=\ker(\mathbb C\Gamma\to\mathbb C)\), the left augmentation ideal.
We need the finite row presentation of \(I_\Gamma\) and one further relation.
By C560 and the [lifted triangle presentation](../audits/literature/Mil75/Yin_U001.md#lifted-triangle-presentation),
\[
 \Gamma=\langle u,v\mid u^2=v^3=z^7=c\rangle ,
 \quad P_j(x)=\sum_{l=0}^{j-1}x^l,\quad
 W_0=\begin{pmatrix}
          P_2(u)&-P_3(v)\\
          -P_7(z)&P_3(v)+P_7(z)z
     \end{pmatrix}.
\]
Here \(c\) denotes the common value, a central generator of infinite order.
The two-relator presentation follows by eliminating \(v^{-1}u\), conjugate to \(z\), with the common value central since both \(u,v\) commute with it.
The quotient by \(c\) is the infinite hyperbolic triangle group.

There is an exact sequence of free left modules ending in the ideal, with \(R=\mathbb C\Gamma\),
\[
       0\longrightarrow R\xrightarrow{(u-1,\ z-1)} R^2
               \xrightarrow{W_0}R^2
               \xrightarrow{(u-1,\ v-1)^{\mathsf T}} I_\Gamma
               \longrightarrow0.                                    \tag{13}
\]
For exactness at the last free module, interpret its elements as finite edge chains of the Cayley graph.
The rows of \(W_0\) are the chains for the differences of paths \(u^2,v^3\) and \(v^3,z^7\), using \(z-1=(u-1)-z(v-1)\).
Any finite cycle is a linear combination of closed paths, by eliminating the edges outside a spanning tree of the finite support component by component.
A closed word is a product of conjugates of the defining relators and their inverses.
The conjugating paths cancel as chains, giving sums of translates of the two rows.
Vertex differences give the full ideal.

If \((f,g)W_0=0\), then \(fP_2(u)=gP_7(z)\).
In the quotient by \(c\) this common value is right invariant under \(u,z\), which generate the infinite quotient.
It must vanish there by finite support.
Thus the common value in \(R\) is \(w(c-1)\), since differences within fibers generate the kernel of that quotient.
The operators of right multiplication by \(P_2(u),P_7(z)\) are injective on finite support, by multiplying further by \(u-1,z-1\) respectively and using the infinite order of \(c\).
It follows that \(f=w(u-1),\ g=w(z-1)\).
These solve the second equation since \((z-u)P_3(v)+(c-1)z=0\).
The first arrow is injective by the infinite order of \(u\).
This proves (13), with alternating rank \(2-2+1=1\) for \(I_\Gamma\).

For matrices \(B,C\) on separate factors, write \(\boxtimes\) for the algebraic tensor product over \(\mathbb C\) with the separate group actions.
Then
\[
 E_{H_1\times H_2}(B^*B\otimes I+I\otimes C^*C)
                       \simeq E_{H_1}(B)\boxtimes E_{H_2}(C).        \tag{14}
\]
Indeed in any unitary representation of the product the two equations hold separately on the kernel by positivity.
Every column in the first index solves the first equation and every column in the second index solves the second.
Thus the relations from either factor vanish on the kernel and the quotient in (2) is a quotient of the right side.
Conversely a nonzero finite tensor sum there is detected by tensor products of the maps given by solutions in the two factors.
To see this, on the finite subspaces spanned by the factors in the sum choose finitely many detecting maps in each variable with zero common kernel, reducing the kernel dimension at each step.
Their direct sums are injective there, and tensoring these maps preserves injectivity on those finite-dimensional spaces.
The tensor product solutions occur in unitary representations of the product, proving (14).
A finite free resolution for this tensor product is obtained by totalizing the tensor of the resolutions with the usual sign \((-1)^i\) on the second differential in first degree \(i\).
Over the field each resolution splits as a complex into homology and contractible pairs.
Tensoring a contractible pair with the other complex still gives a contractible complex, proving exactness in positive degrees and the identification in degree zero.
The alternating ranks multiply.

In C560 (4) at size two set \(S=W^*W,\ W=C_0^{-1}W_0\) with the numerical invertible \(C_0\) there.
The kernel of
\[
       T_r=F^*F+I\otimes S^2(I-S)^2,\qquad
       F=A_r\otimes(I-S)+I\otimes S
\]
in any unitary representation is the simultaneous kernel of \(A_r\otimes I\) and \(I\otimes W_0\).
Indeed the added term forces a kernel vector into the eigenspaces of \(S\) at zero and one, by the spectral theorem.
The factors commute on their separate indices, and \(F\) equals the identity on the latter eigenspace and \(A_r\otimes I\) on the former.
Finally \(\ker S=\ker W_0\).
The row cokernel of \(W_0\) is \(I_\Gamma\) by (13) and embeds into the regular representation, so \(E_\Gamma(W_0)=I_\Gamma\).
By (11), (13) and (14), the quotient for \(T_r\) before any further embedding is therefore
\[
          \mathbb C[(G_P*G_P)/\Lambda]^n\boxtimes I_\Gamma ,
\]
again of alternating rank \(-n\).
The coefficient group embeddings used for the balanced pencil induce this module.
The wire equations in [C1222 (11)](Yin_C_A1222_v1.md#one-fixed-pair-of-generators) eliminate successively with signed group units as pivots, so the resulting \(B_r\) preserves the quotient up to isomorphism.
Each induction preserves the finite free resolution and its ranks by the coset decomposition.

### Tree lifts

Passing to a Gram matrix preserves (2) by equality of the unitary kernels.
For the indicated \(D\) on the free group \(F\) we claim \(E_F(D)\) equals its algebraic row cokernel.
Use the forest and \(DD^*\ge(\sqrt u-\sqrt{u-1})^2 I\) from [C2865](Yin_C_A2865_v1.md#the-two-incidence-estimates).
If a finite row \(v\) kills even the regular kernel, then \(v^*\delta_e=D^*w\) for some square summable row field \(w\).
Indeed \(v\) vanishes on the kernel as an operator, and \(\operatorname{ran}D^*\) is closed and equals the orthogonal complement of that kernel.

In any tree component not meeting the finite support of \(v^*\delta_e\), the field vanishes by the lower bound.
In a component meeting the support, root at a vertex of the support and take any row vertex beyond its maximal distance from the root.
Each such row has \(u\) outward columns.
At each of these columns the sum of the \(u-1\) outward row values is minus the parent row value.
The squared sum of the next row generation is therefore at least \(u/(u-1)\) times the squared modulus of the initial value.
Repeating in the disjoint outward branches contradicts square summability unless that value is zero.
Thus \(w\) is finitely supported, so taking adjoints gives a finite row expression for \(v\) in the rows of \(D\).
Conversely those rows vanish on every unitary kernel.
Their left relation module is zero by the same lower bound on \(D^*\).
Hence the alternating rank of this row cokernel is \((u+1)-u=1\).
Equation (14) now gives the same alternating rank as before the lift.
This proves (4) by (8), (9) and additivity on the direct sum.

### The actual number of circuit coordinates

Use [C1108 (2)](Yin_C_A1108_v1.md#parameters-and-the-split-weights), its [scalar pivots](Yin_C_A1108_v1.md#the-integral-matrix-to-be-computed) and [final repetitions](Yin_C_A1108_v1.md#cost-logarithmic-integral-and-consequences).
The letter \(d\) used as a parameter in that construction has the fixed value \(20\) and is unrelated to our index.
There are \(JT\) copies with \(n=JT n_0\), and every occupied table has \(m_g\ge m_0\) pivots of value \(Q_g\) before multiplication by the positive integer \(D_0\).
The product of the \(Q_g\) is \(Q\), with \(\log Q\asymp P\).
In the augmented square matrix of the sparse circuit \(A_r\) keep all defining gate rows and variables, all scalar pivot rows and variables, and all intermediate output equations and variables.
Equivalently remove just the last \(n\) output equations and the first \(n\) outer input columns.
The determinant of this submatrix has logarithmic absolute value at least
\[
                           2rJT m_0\log Q .
\]
Indeed eliminating the defining gates with their signed unit pivots leaves the retained submatrix of the serial circuit in C1222 (9).
Each stage then gives both sets of scalar pivots \(D_0B_*\), and each intermediate output has pivot \(-I\), by the displayed equations in [C1222](Yin_C_A1222_v1.md#connecting-successive-outputs).
The full matrix has at most three signed terms per row.
For its size \(k_r\), expanding the subdeterminant bounds it in absolute value by the product of the absolute row sums, at most \(3^{k_r}\).
Thus
\[
    \frac{k_r}n\ \ge\ \frac{2r m_0\log Q}{n_0\log3}
             \ \gtrsim\ r P^{1+20\cdot10^{-9}-10^{-6}},
\]
using \(m_0/n_0=2(42(s-1)+1)(16P)^{20}/(R s^{21})\) with \(s=\lfloor P^{1-10^{-9}}\rfloor,\ R=\lfloor P^{10^{-6}}\rfloor\).
The identity augmentation doubles the size, the balanced circuits retain the original input coordinates, and none of the further Gram and tree operations decrease it.
This gives the first assertion of (5), and the rest follows from \(d\le\sum_i n_i\).
In the prescribed lists of C1222 the common \(P\) tends to infinity and every depth is at least one.

### Exclusion on the original free product

Here (11) and restriction give an extension of \(N=\mathbb C[K/\Lambda]^m\) to \(G\), with \(m\ge1\).
Take the first coordinate as \(f:N\to\mathbb C[K/\Lambda]\) and use (7).
Its image is nonzero by projection to the identity coset component, and lies in the finite support subspace \(\mathbb C[G/\Lambda]\).
Each of the \(m\) identity coset generators over \(K\) has \(\Lambda\)-invariant image.
Thus every coset \(x\Lambda\) in these images has finite left \(\Lambda\)-orbit, so
\[
               x\in C=\{y\in G:[\Lambda:\Lambda\cap y\Lambda y^{-1}]
                                            <\infty\}.
\]
Inside \(K\), \(C\cap K=\Lambda\).
Indeed if \(x\notin\Lambda\), strip initial and final syllables belonging to the respective cyclic subgroups of the two free factors by left and right multiplication by \(\Lambda\), preserving the condition.
The resulting nonempty reduced word starts and ends with syllables outside those cyclic subgroups.
Choose the letter \(a\) or \(b\) from the factor opposite the first syllable.
For every positive power of that letter its conjugate by \(x^{-1}\) is reduced and outside \(\Lambda\), contradicting the finite index condition.

The set \(C\) is closed under products, since for \(x,y\in C\) one may restrict a finite-index subgroup of \(\Lambda\) carried into \(\Lambda\) by conjugation by \(x^{-1}\) to the preimage of a finite-index domain for \(y^{-1}\).
Every \(x\in C\) has a positive power in \(K\) and hence in \(\Lambda\), so \(C\) is a group and \([C:\Lambda]\le d\).
Apply (9) to the trivial \(C\)-module with subgroup and comparison group both \(\Lambda\).
The alternating rank is \(1-2=-1\), so \([C:\Lambda]=1\).
Now all the generator images are supported at the identity coset.
Hence the entire nonzero image is supported in \(K/\Lambda\), impossible for a \(G\)-invariant subspace if \(K\ne G\).

This last argument uses the original free factors, unlike the divisibility test.
Compared with the [single augmentation line in C1621](Yin_C_A1621_v1.md#full-restrictions-and-the-spectral-test), the argument with the permutation quotient allows many independent generators.
The tensor calculation keeps the alternating rank even when the triangle operation makes the augmentation nullity zero.
The [prime test of C2814](Yin_C_A2814_v1.md#stable-changes-of-basis) concerns the single central difference and uses integrality at the specified primes for its size bound.
No such integrality of the changes is used here.

## Current assessment

[Selected decision](#decision-reviewed-output-divisibility)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T08:39 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Divisibility and the obstruction to full restriction at bounded size, including independent embeddings, the triangle correction, the balanced pencils, the tree lifts, the separate depths for row cokernels and the original free product. |
| argument | [Argument](#argument) | Detection by unitary targets, induction and restriction of modules, integral algebraic projective trace, the free pair, the triangle resolution, the tree, the pivot minor and the coset argument. |
| dependency | [Ope26g](../audits/literature/Ope26g/Yin_U001.md#ope26g-u001) | Corollary 1.2(i) for the trace of an algebraic matrix idempotent on a torsion-free group, using the inspected support theorem and trace deduction. |
| dependency | [Mil75](../audits/literature/Mil75/Yin_U001.md#lifted-triangle-presentation) | Lemma 3.1 and the infinite triangle quotient. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | Parameters, table sizes, pivot matrix, prime product and repetitions. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | The two free copies, scalar pivots, powers, signed circuit, positive identity augmentation, balanced embeddings and prescribed lists. |
| dependency | [C560](Yin_C_A0560_v1.md#decision-reviewed-identity-augmentation) | The triangle relations and matrices in (2)–(4) at size two. |
| dependency | [C2865](Yin_C_A2865_v1.md#decision-reviewed-signed-lifts) | The incidence forest and the lower bound for the adjoint. |
| support | [C2891](Yin_C_A2891_v1.md#decision-reviewed-carry-limits) | The application of the tree construction to the sparse examples. |
| support | [C1621](Yin_C_A1621_v1.md#decision-reviewed-full-restrictions) | Comparison with the single augmentation line in the full restriction test. |
| support | [C2814](Yin_C_A2814_v1.md#decision-reviewed-all-table-primes) | Comparison with the table-prime restriction for a central difference. |

### Decision reviewed-output-divisibility

| Field | Value |
| --- | --- |
| date | 2027-01-01T08:44 |
| status | proved |
| reason | The independent review verifies the divisibility test for the full group-ring comparison, its preservation by the triangle and tree operations, and the size estimate with the stated restriction on extra coordinates. Separate depths require isomorphic algebraic row cokernels. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Divisibility and the obstruction to full restriction at bounded size, including independent embeddings, the triangle correction, the balanced pencils, the tree lifts, the separate depths for row cokernels and the original free product. |
| argument | [Argument](#argument) | Detection by unitary targets, induction and restriction of modules, integral algebraic projective trace, the free pair, the triangle resolution, the tree, the pivot minor and the coset argument. |
| dependency | [Ope26g](../audits/literature/Ope26g/Yin_U001.md#ope26g-u001) | Corollary 1.2(i) for the trace of an algebraic matrix idempotent on a torsion-free group, using the inspected support theorem and trace deduction. |
| dependency | [Mil75](../audits/literature/Mil75/Yin_U001.md#lifted-triangle-presentation) | Lemma 3.1 and the infinite triangle quotient. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | Parameters, table sizes, pivot matrix, prime product and repetitions. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | The two free copies, scalar pivots, powers, signed circuit, positive identity augmentation, balanced embeddings and prescribed lists. |
| dependency | [C560](Yin_C_A0560_v1.md#decision-reviewed-identity-augmentation) | The triangle relations and matrices in (2)–(4) at size two. |
| dependency | [C2865](Yin_C_A2865_v1.md#decision-reviewed-signed-lifts) | The incidence forest and the lower bound for the adjoint. |
| support | [C2891](Yin_C_A2891_v1.md#decision-reviewed-carry-limits) | The application of the tree construction to the sparse examples. |
| support | [C1621](Yin_C_A1621_v1.md#decision-reviewed-full-restrictions) | Comparison with the single augmentation line in the full restriction test. |
| support | [C2814](Yin_C_A2814_v1.md#decision-reviewed-all-table-primes) | Comparison with the table-prime restriction for a central difference. |
| review | [R2885](../audits/reviews/Yin_R_A2885_v1.md#finding) | Independent review of the full statement and argument, including the trace input, both group embeddings, the original placement and the limits of the size consequence. |
