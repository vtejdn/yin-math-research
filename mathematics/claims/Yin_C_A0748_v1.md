---
author: Yin
---

# Stable finiteness for an HNN extension identifying a subgroup with the graph of a homomorphism

On 16 December 2026 UTC a delegated researcher for Yin investigated [the proposed separation in A0008](../tasks/Yin_T_A0008_v2.md#original-question) along [S46](../strategies/Yin_S_A0046.md#question-and-criterion).
The main researcher supplied the HNN construction and the reduction to an extension by a restricted direct product.
The aim is to retain the stable finiteness tests when passing to a larger group in an embedding argument.
The [method of C701](Yin_C_A0701_v1.md#statement) uses deletion homomorphisms on the kernel of a split extension.
Here the extension may fail to split over its quotient.
We test the group ring on ordered tuples of distinct sites and adjoin projections prescribing the values at any subset of the positions.
Over a nonempty tuple in a single copy we can lift whole matrix rings.
A tuple in a product may miss one or more copies, in which case we lift invertible matrices after taking direct sums and adjoining identities.

## Statement

Let \(D,G\) be discrete groups, \(A\le D\) and \(\theta:A\rightarrow G\) a homomorphism.
Use the HNN extensions
\[
 P=\langle D\times G,s\mid s^{-1}a s=a\theta(a)\ (a\in A)\rangle,
 \qquad
 Q=\langle D,s\mid s^{-1}a s=a\ (a\in A)\rangle .
\]
In the first presentation \(a\theta(a)\) denotes \((a,\theta(a))\).
Write \(I=Q/D\) for the left coset space and \(o=D\).
There is a quotient \(P\rightarrow W\) with free kernel through which the homomorphism \(P\rightarrow Q\) killing \(G\) factors.
The resulting data are
\[
 \begin{gathered}
  1\longrightarrow M=G^{(I)}\longrightarrow W
                \overset{q}{\longrightarrow} Q\longrightarrow 1,\\
  q^{-1}(D)=M\rtimes D,\qquad [D,G_o]=1,\qquad
             wG_xw^{-1}=G_{q(w)x}\quad(w\in W,\ x\in I).
 \end{gathered}                                                     \tag{1}
\]
Here \(M\) is the restricted direct product of copies \(G_x\) of \(G\), and the section on \(D\) and the copy \(G_o\) come from the original base group.
The conclusions below for \(W\) apply to any extension with (1), using \(D\le Q\) and \(I=Q/D\) even if \(Q\) is not given by the displayed presentation.

Use coefficients commuting with group elements.
Stable finiteness of a unital ring means \(UV=I_n\Rightarrow VU=I_n\) in every square matrix size \(n\ge1\).
Use \(K_j\) for algebraic \(K\)-theory, with the nonconnective convention in negative degrees and [the abelianization of the stable general linear group](../literature/pdf/Luc02--book-manuscript.pdf#page=133) in degree one.

**One group.**
Let \(R\) be an associative unital algebra over a field, and allow \(R\) to be noncommutative.
Suppose
\[
 \begin{aligned}
 &R[G^d\times Q]\ \text{is stably finite for all }d\ge0,\\
 &K_1(R[W])\longrightarrow K_1(R[Q])\quad\text{has torsion cokernel}.
 \end{aligned}                                                      \tag{2}
\]
A zeroth power denotes the trivial group.
Then \(R[W]\) and \(R[P]\) are stably finite.
In the second line it suffices that the classes of the images of right-invertible matrices have finite order in the cokernel.
If \(Q\) has a finite subnormal series with free quotients, the first line follows from stable finiteness of \(R[G^d]\) for every \(d\ge1\).
Free groups of arbitrary rank are allowed throughout.

**Finite products.**
Take a nonempty finite list of data as above, denoted by subscripts \(i=1,\ldots,m\), allowing repetitions.
Assume each \(Q_i\) has a finite subnormal series with free quotients.
Fix a field \(k\) and suppose that the ring
\[
                       C=k\left[\prod_{i=1}^m G_i^{d_i}\right]
\]
is stably finite for every \(d_1,\ldots,d_m\ge0\).
For each \(i\) choose an ordered tuple of \(d_i\) distinct members of \(I_i=Q_i/D_i\) and let \(L_i\le Q_i\) be its pointwise stabilizer, with \(L_i=Q_i\) for an empty tuple.
Put \(L=\prod_i L_i\).
Whenever some \(d_i=0\), assume that \(K_1(C[L])\) is generated up to torsion by the classes in [the list (8)](#lifting-when-some-tuples-are-empty).
Explicitly, the list consists of the image of \(K_1(C)\) and the classes of
\[
                   (I_j-e)+e b\qquad
            (j\ge1,\ e^2=e\in M_j(C),\ b\in L),
\]
where \(b\) acts diagonally and the inverse uses \(b^{-1}\).
Generation up to torsion means that the quotient by the generated subgroup is torsion.
One may alternatively use the same list with coefficients \(C[\prod_{d_i>0}L_i]\) and group \(\prod_{d_i=0}Q_i\).

Then \(k[\prod_i W_i]\) and \(k[\prod_i P_i]\) are stably finite.
For \(m=1\) the only generation hypothesis is that \(K_1(k[Q_1])\) is generated up to torsion by scalars and group elements.

**Positive characteristic.**
Let \(k\) have characteristic \(p>0\).
In the product assertion the required generation holds if all negative \(K\)-groups of every indicated \(C\) vanish rationally.
For \(m=1\) no vanishing assumption on the group algebras of powers of \(G_1\) is needed.
In particular, for a single set of data with \(Q\) as in the product assertion we have the following conclusions.

* If \(k[G^d]\) is stably finite for all \(d\ge1\), then \(k[W]\) and \(k[P]\) are stably finite.
* Under [the vanishing assumption (10)](#the-low-degree-input) for \(k[G^d]\) for all \(d\ge1\), the three conditions that \(k[G^m]\), \(k[W^m]\) and \(k[P^m]\), respectively, be stably finite for every \(m\ge1\) are equivalent.

For the HNN quotient \(Q\) under the same hypothesis on its subnormal series, (10) is necessary for generation by the particular list (8) with coefficients \(k[G^d]\) on **all** the indicated tuples in **all** powers.
This necessity concerns that list only.
The argument leaves open the transfer to all powers for arbitrary \(G\) without the additional hypothesis.
No finite generation of any group or injectivity of \(\theta\) is required.

## The free kernel and the site groups

Let \(N\) be the kernel of the quotient map \(P\rightarrow Q\).
Both edge maps for \(P\) are injective because their projections onto \(D\) are the inclusion of \(A\).
We use [Diekert and Weiß, Corollary 3.9](../literature/pdf/DW13--arxiv-v3.pdf#page=23) and [Example 3.12](../literature/pdf/DW13--arxiv-v3.pdf#page=24) for the embeddings of the base groups.
On the [Bass–Serre tree](../literature/pdf/DW13--arxiv-v3.pdf#page=26) for \(P\) the vertices are \(P/(D\times G)\), and a choice of positive edges gives \(P/A\), with the edge at \(u A\) joining the vertices represented by \(u\) and \(us\).
The endpoints are well defined since \(a s=s a\theta(a)\).
The quotient graph by \(N\) has vertices \(Q/D\) and positive edges \(Q/A\) with the corresponding endpoints.
It is the Bass–Serre tree for \(Q\).
The edge stabilizers in \(N\) are trivial since the map to \(Q\) is injective on the edge groups.
The vertex stabilizers in \(N\) are the corresponding conjugates of \(G\).

Use [Lemma 3.17](../literature/pdf/DW13--arxiv-v3.pdf#page=29) and [Theorem 3.19](../literature/pdf/DW13--arxiv-v3.pdf#page=30) on this action without inversions.
Take representatives in a lift of the quotient tree containing the original base vertex, translating the lift by an element of \(N\) if needed.
The spanning tree presentation gives \(N\) as the free product of the copies \(G_x\) at those representatives, indexed by \(x\in I\), with \(G_o=G\).
There is no other free factor, because the quotient graph is a tree.

Let \(B\) be the kernel of the natural map from \(N\) onto the restricted direct product of the \(G_x\).
It is normally generated in \(N\) by commutators between distinct free factors.
Indeed imposing these commutations makes the products of elements at finitely many distinct sites independent of their order and gives the inverse map from the restricted direct product.
Conjugation by an element of \(P\) carries each vertex stabilizer to the stabilizer at the translated vertex.
It therefore permutes these free factors up to conjugation by elements of \(N\), with the permutation induced by \(Q\) on \(I\).
The conjugated commutators still vanish in the restricted direct product, so \(B\) is normal in \(P\).
Since \(B\) intersects every conjugate of each vertex stabilizer in \(N\) trivially, its action on the same tree is free.
Thus \(B\) is free by [Corollary 3.20](../literature/pdf/DW13--arxiv-v3.pdf#page=31).

Take \(W=P/B\).
The map from the copy of \(D\) in the original base to \(Q\) is the base embedding, giving the section in (1), and \(G_o\) still embeds since \(B\cap G_o=1\).
Conjugation by any element of the restricted direct product preserves every site group, so the permutation assertion up to conjugation in \(N\) gives the exact equality of subgroups in (1).

We use [C744 v2, part 1](Yin_C_A0744_v2.md#separated-powers) for the free kernels.
In an extension by a normal free subgroup \(F\), let \(J\) be the augmentation ideal of \(R[F]\).
Its powers have zero intersection by the free product calculation there, using the infinite cyclic groups on the individual basis letters.
Normality makes the powers of the kernel ideal of the quotient map on the whole group ring the extensions of \(J^a\).
They still have zero intersection by coset decomposition.
Thus an idempotent defect \(I_n-VU\) for \(UV=I_n\) that vanishes in the quotient belongs to all such powers and is zero.
This transfers stable finiteness from \(W\) to \(P\), and likewise in separate coordinates of products.

### Subnormal series with free quotients

We verify the first line of (2) under the alternative assumptions on \(Q,G\).
An intermediate term of a subnormal series need not be normal in the whole group.
Write the given series as
\[
           1=Q_0\triangleleft Q_1\triangleleft\cdots
                            \triangleleft Q_a=Q
\]
with each \(Q_i/Q_{i-1}\) free.
Set \(B_0=Q\) and define \(B_{j+1}\) to be the intersection of the kernels of all homomorphisms from \(B_j\) to free groups.
It is characteristic in \(B_j\), since precomposition by an automorphism permutes the maps.
Hence every \(B_j\) is characteristic in \(Q\).
Inductively \(B_j\le Q_{a-j}\) for \(0\le j\le a\), by restricting the quotient map from \(Q_{a-j}\) onto its free quotient at the next step.
Thus \(B_a=1\), and every factor \(B_j/B_{j+1}\) is separated by homomorphisms to free groups.

For any group \(H\) separated in this sense, a finite product of these maps separates any prescribed finite subset.
To show that the augmentation ideal of \(R[H]\) has separated powers, it suffices to check this for a finite direct product of free groups.
Indeed the image of any fixed nonzero group-ring element is nonzero for a product map separating its support, and every such map preserves the augmentation filtration.

Write \(k\) for the field of scalars of \(R\).
For a product of \(u\ge1\) free groups \(F_i\), the algebra \(k[\prod_i F_i]\) is the tensor product of the \(k[F_i]\) over \(k\).
Its augmentation ideal is the sum of the extensions of the separate augmentation ideals \(J_i\), by quotienting out that sum.
For a nonzero tensor sum, choose finite-dimensional subspaces in the factors containing all the components of one expansion.
For sufficiently large \(b\) each subspace meets \(J_i^b\) only in zero, by separation and finite dimension.
The map to the tensor product of the quotients by \(J_i^b\) is injective on the tensor product of those subspaces, by linear algebra over \(k\).
But it kills the power \(u(b-1)+1\) of the augmentation ideal, since at least \(b\) factors must occur in some position.
This proves separation over \(k\) and also over \(R\) by using linearly independent coefficient vectors when tensoring with \(R\) over \(k\).

Now pass from \(G^d\times(Q/B_j)\) to \(G^d\times(Q/B_{j+1})\) in order, starting at \(j=0\).
The kernel in each step is \(B_j/B_{j+1}\), so [the separated powers argument](Yin_C_A0744_v2.md#separated-powers) applies.
For \(d=0\) the initial stable finiteness of \(R\) follows by inclusion in \(R[G]\).
This proves the assertion, including the case of the trivial group \(Q\).
The same reasoning applies to a finite product of the \(Q_i\) in the product assertion, since one can take the series in its factors successively.

## Lifting a matrix after stabilization

We use [Lück, Section 3.1.1, pp. 120–121](../literature/pdf/Luc02--book-manuscript.pdf#page=133) for \(K_1\) with stabilization by identity blocks.
For a surjective unital ring map \(\pi:U\rightarrow V\) let \(H\) be an invertible matrix over \(V\).
If \(b[H]\) is in the image of \(K_1(\pi)\) for some integer \(b\ge1\), then \(\operatorname{diag}(H^{\oplus b},I_l)\) has an invertible lift for some \(l\ge0\).
Indeed the block sum represents \(b[H]\), since block permutation is conjugation and adjacent disjoint diagonal blocks can be multiplied.
Take an invertible matrix over \(U\) representing a preimage class.
After adjoining identity blocks to equalize sizes and stabilize, the two matrices over \(V\) differ by a product of commutators of invertible matrices.
These become elementary products after further stabilization by [the identities in C747](Yin_C_A0747_v1.md#the-two-polynomial-kernels).
For clarity, over any unital ring and for invertible \(X\) put \(D(X)=\operatorname{diag}(X,X^{-1})\).
The product of the upper, lower and upper block unitriangular matrices with respective off-diagonal entries \(X,-X^{-1},X\) is
\[
 J(X)=\begin{pmatrix}0&X\\ -X^{-1}&0\end{pmatrix}.
\]
Each block unitriangular factor is a product of elementary matrices by inserting its off-diagonal entries one at a time.
Then \(D(X)=J(X)J(-I)\), and for invertible \(X,Y\) of equal size
\[
 \operatorname{diag}(XYX^{-1}Y^{-1},I)=D(X)D(Y)D((YX)^{-1}).
\]
Thus all the commutators may be handled at once after stabilization to a common size.
Lift the elementary matrices by lifting their off-diagonal entries through \(\pi\).
The lifted product and the chosen preimage matrix give the assertion.
Any multiple of \(b\) works by further direct sums, and the number of identity positions may be increased freely once the lift exists.

## Representations on ordered tuples

Choose \(v_x\in W\) with \(q(v_x)o=x\), taking \(v_o=1\), and identify \(G\) with \(G_x\) by conjugation by \(v_x\) from \(G_o\).
Projection to the \(o\)-coordinate after writing an element in \(M\rtimes D\) defines a homomorphism \(\pi_o:q^{-1}(D)\rightarrow G\).
Indeed the action of \(D\) fixes \(o\) and is trivial on its copy of \(G\) by (1).
For \(w\in W,\ x\in I\) set
\[
                c(w,x)=\pi_o(v_{q(w)x}^{-1} w v_x).
\]
The element inside \(\pi_o\) maps to the stabilizer \(D\) of \(o\).
Cancellation of the intermediate representative gives
\[
                c(uv,x)=c(u,q(v)x)c(v,x),\qquad c(m,x)=m_x
                                      \quad(m\in M).                 \tag{3}
\]
The second formula uses the chosen identification at \(x\).
In the same identifications conjugation by \(w\) from \(G_x\) to \(G_{q(w)x}\) is conjugation by \(c(w,x)\) in \(G\).
In fact after transport to \(o\) it is conjugation by \(v_{q(w)x}^{-1} w v_x\), and only the \(o\)-coordinate acts on \(G_o\).

Fix a finite set \(S\) of positions.
For every \(T\subseteq S\) let \(\Omega_T\) be the set of injective maps \(z:T\rightarrow I\), with \(z_j=z(j)\).
The empty assignment is the only member of \(\Omega_\varnothing\).
Use \(\mathcal R_T=R[G^T\times Q]\) and the free right \(\mathcal R_T\)-module with basis \(\delta_z,\ z\in\Omega_T\).
Define
\[
          \lambda_T(w)\delta_z=
             \delta_{q(w)z}\big((c(w,z_j))_{j\in T},q(w)\big).        \tag{4}
\]
Here \(Q\) acts by left translation at each position.
Extend to \(R[W]\) by letting coefficients act diagonally on the left.
Equation (3) gives multiplication, and the coefficient operators commute with the group operators.
All these operators have only finitely many nonzero entries in each row and column.
Evaluation at \(\varnothing\) is the quotient map to \(R[Q]\).

The maps \(\lambda_S\), as \(S\) ranges over all finite sets, have zero common kernel.
For a nonzero element choose a group label \(b\in Q\) over which some coefficient is nonzero.
Write the terms over it as \(m w_b\) for a fixed representative \(w_b\) and finitely many distinct \(m\in M\).
Take an ordered output tuple containing the union of their supports and the input tuple obtained from it by \(b^{-1}\).
The \(G^S\)-labels in (4) at this entry are distinct by (3), and other \(Q\)-labels cannot cancel them.
The empty union is allowed.

## Adjoining coordinate projections

Inside the product of the operator rings for all \(T\subseteq S\), take the algebra \(\mathcal A_S\) generated by the families \(\lambda(w)=(\lambda_T(w))_T\), the scalar matrices from \(R\) and the projections defined next.
For \(J\subseteq S\) and \(r\in\Omega_J\), let \(e_{J,r}\) act at \(T\) as zero unless \(J\subseteq T\), and otherwise as the diagonal indicator of \(z|_J=r\).
In particular \(e_{\varnothing,\varnothing}=1\).
Write \(Y_T\) for the component of \(Y\) at \(T\), also for matrices over \(\mathcal A_S\).
An empty \(\Omega_T\) tests no equations, so we skip such components.
We use these projections in the operator algebra without requiring them to lie in the image of the group ring.

Choose a lift \(w_b\in W\) for each \(b\in Q\), with \(w_1=1\).
Every \(Y\in\mathcal A_S\) has a finite sum expression
\[
                       Y=\sum_{J,r,b} e_{J,r}\,\beta_{J,r,b}\,
                                      \lambda(w_b),
                   \qquad \beta_{J,r,b}\in R[G^J].                  \tag{5}
\]
On a component containing \(J\), the coefficient at the projection is inserted at the indicated \(G^J\)-positions, with identity elsewhere in the group label.
On all other components the summand vanishes.
To realize \(e_{J,r}\beta\) in \(\mathcal A_S\), it suffices by linearity to treat a group label \(h\in G^J\).
Take the lamp element \(m_r(h)\in M\) with value \(h_j\) at \(r_j\) for \(j\in J\), trivial elsewhere.
On the prescribed tuples no other position hits one of these sites, by injectivity.
Thus \(e_{J,r}\lambda(m_r(h))\) is the required operator.

To prove (5), move the projections to the left through group elements using
\(\lambda(w)e_{J,r}\lambda(w)^{-1}=e_{J,q(w)r}\).
Two projections multiply to zero if their prescribed assignments do not have a common injective extension, and otherwise to the projection prescribing their union.
After writing \(w=m w_b\) it remains to expand \(\lambda(m)\) for \(m\in M\).
At an output tuple \(z\in\Omega_T\) this diagonal operator has label \((m_{z_j})_{j\in T}\).
Expand the product of the separate coordinate labels as a product of the sums \(1+(m_{z_j}-1)\) in their respective positions.
A term with differences at positions \(J\) vanishes unless all those positions take values in the finite support of \(m\).
Summing over the finitely many injective assignments there gives the claimed form.
Using all \(J\subseteq S\) gives this expression simultaneously on every component \(T\), since only \(J\subseteq T\) contribute at \(T\).

If \(Y_T=0\) for every \(T\) of size less than \(d\), then after collecting coefficients all terms in (5) with \(|J|<d\) vanish.
Indeed argue in increasing order of \(|T|\), evaluating at \(T\).
Once smaller terms are removed only \(J=T\) remains there.
In output row \(r\) and input column \(b^{-1}r\) isolate the coefficient with last label \(b\).
It is \(\beta_{T,r,b}\) multiplied on the right by a single group label, so it determines that coefficient uniquely.
In particular at every \(T\) of size \(d\) only a matrix of finite support remains, meaning finitely many nonzero entries.
These statements hold entrywise in every matrix size.

## Lifting all finite matrices on a nonempty tuple

Fix a nonempty \(T\subseteq S\).
Let \(\mathcal C_T\) consist of matrices of finite support on \(\Omega_T\) with coefficients in \(\mathcal R_T\), subject to the condition that entry \((r,z)\) uses only group labels \((h,b)\) with \(bz=r\).
This condition is closed under multiplication, since the two successive transports of tuples compose in the matrix product.
It holds for every component of every element of \(\mathcal A_S\) by (5), whether or not its support is finite.

There is a ring homomorphism \(\iota_T:\mathcal C_T\rightarrow\mathcal A_S\) whose component at \(T\) recovers the original matrix and whose component at every \(J\) not containing \(T\) vanishes.
We do not require this map to be unital.
We construct it orbit by orbit.
Fix \(z\) in one orbit of \(Q\) on \(\Omega_T\) and let \(L\) be its stabilizer, which fixes each \(z_j\).
The extension (1) splits over \(L\) because \(L\) fixes \(z_j\) for any one \(j\in T\), hence is contained in the corresponding conjugate of \(D\).
Choose a section \(\sigma_0:L\rightarrow W\) by conjugating the section on \(D\) by \(v_{z_j}\) on the lifting side and using \(q(v_{z_j})\) on the quotient side.
We can arrange that the section \(\sigma\) satisfies
\[
              c(\sigma(b),z_j)=1
                     \qquad(b\in L,\ j\in T).                       \tag{6}
\]
Indeed put \(a(b)\in M\) equal to \(c(\sigma_0(b),z_j)\) at \(z_j\), trivial elsewhere.
These functions multiply pointwise by (3), since \(b\in L\) fixes every \(z_j\).
Conjugation by \(\sigma_0(b)\) on these sites is conjugation by \(a(b)\).
Consequently with \(\sigma(b)=a(b)^{-1}\sigma_0(b)\) we have
\[
       \sigma(b)\sigma(b')
        =a(b)^{-1}a(b)a(b')^{-1}a(b)^{-1}\sigma_0(bb')
        =a(bb')^{-1}\sigma_0(bb')=\sigma(bb').
\]
Equation (3) gives (6), so the image of \(\sigma\) centralizes all the copies at the positions of \(z\).

The corner of \(\mathcal C_T\) at \(z\) has coefficient algebra \(R[G^T\times L]\).
Map it to the corner at \(e_{T,z}\) by taking coefficients to their multiples of this projection and using
\[
              (h,b)\longmapsto
                       e_{T,z}\lambda(m_z(h)\sigma(b))e_{T,z}.        \tag{7}
\]
The indicated group operators commute with the projection since they preserve the assigned positions.
Equation (6) makes (7) multiplicative and recovers precisely \((h,b)\) on the component \(T\).

For each \(r\) in the orbit choose \(b_r\in Q\) with \(b_r z=r\), and choose a lift \(u_r\) adjusted on the left by lamps at \(r\) so that \(c(u_r,z_j)=1\) for every \(j\).
This adjustment is possible by (3) using the inverse of each original label at the corresponding output position.
Use identity choices at \(z\).
An allowed label \((h,b)\) in entry \((r,r')\) corresponds to \((h,b_r^{-1} b b_{r'})\) in the corner at \(z\).
Use (7) for this last label, multiplied on the left by \(\lambda(u_r)\) and on the right by \(\lambda(u_{r'})^{-1}\).
This recovers exactly the desired entry on component \(T\), since both transports have trivial \(G^T\)-labels there.
It vanishes on components missing a position in \(T\).
On every component \(\lambda(u_r)e_{T,z}\lambda(u_r)^{-1}=e_{T,r}\).
In products the middle projections at distinct tuple values are orthogonal, and for equal values the middle transports cancel.
This proves multiplicativity between the matrix entries and across different orbits.
Only finite sums are required, so infinite orbits present no difficulty.

## Normalization for one group

Suppose \(UV=I_n\) over \(R[W]\).
At the empty component \(U_\varnothing\) is invertible by (2).
By the second part of (2) and [the lifting argument](#lifting-a-matrix-after-stabilization), take finitely many identical copies of the pair and stabilize with identity blocks so that the resulting \(U_\varnothing\) lifts to an invertible matrix over \(R[W]\).
Multiply \(U\) on the left by the inverse of this lift and \(V\) on the right by the lift.
The new pair still has product equal to the identity and the two empty components are now identities.
The reverse identity for the new pair implies that for the original pair by cancellation of the invertible factors and restriction to one copy.

Pass to \(\mathcal A_S\) for arbitrary finite \(S\).
Inductively assume that the current pair in matrices over this algebra satisfies \(UV=I\) and has identity components at sizes less than \(d\), with \(1\le d\le |S|\).
For \(T\subseteq S\) of size \(d\), apply (5) to \(U-I,V-I\).
The differences \(U_T-I,V_T-I\) are in matrices over \(\mathcal C_T\).
Restrict to a common nonempty finite set of tuple rows and columns containing their supports, including all matrix indices.
Both matrices act as the identity on the complement, without cross terms.
Their product on the finite block is the identity over \(R[G^T\times Q]\), a stably finite ring by (2).
It follows that \(V_T U_T=I\) as well.
Hence the two matrices
\[
                    I+\iota_T(U_T-I),\qquad I+\iota_T(V_T-I)
\]
are mutual inverses, applying the homomorphism entrywise to the differences.
Their components at sets of size at most \(d\) other than \(T\) are identities.
Use the second matrix to multiply \(U\) on the left and the first to multiply \(V\) on the right.
This normalizes component \(T\) without changing the others of size at most \(d\).

After all these finite steps both matrices are identities on every component.
Each step preserves the reverse equality in both directions.
Thus the original reverse equality holds at each finite tuple test, and separation following (4) proves \(VU=I_n\).
This proves the assertion for one group.

## Lifting when some tuples are empty

We prove the finite product assertion.
Use \(W^\circ=\prod_i W_i\), \(Q^\circ=\prod_i Q_i\), the map \(q^\circ=\prod_i q_i\) and the set of sites \(X=\coprod_i I_i\).
Take finite sets of positions \(S_i\) and set \(S=\coprod_i S_i\).
For \(T\subseteq S\) put \(T_i=T\cap S_i\) and \(d_i=|T_i|\).
Now \(\Omega_T\) consists of the injections \(z:T\rightarrow X\) with \(z(T_i)\subseteq I_i\).
Thus the stabilizer of \(z\) in \(Q^\circ\) is exactly the product \(L\) in the statement, with the whole of \(Q_i\) present whenever \(d_i=0\).
The positions stay ordered, so no permutations within a tuple occur in its stabilizer.

Use (3) in each separate factor, taking the label at \(x\in I_i\) from \(w_i\) for \(w=(w_i)\in W^\circ\).
For (4) take coefficient algebras
\[
  C=k\left[\prod_i G_i^{T_i}\right],\qquad
  \mathcal R_T=C[Q^\circ].
\]
The representation is defined in exactly these coefficients because \(Q^\circ\) preserves the sets \(I_i\).
The tests still separate by choosing \(S_i\) large enough to enumerate the required sites in \(I_i\) separately.
The expansion (5) for the corresponding \(\mathcal A_S\) follows by multiplying the separate expansions, now with \(\beta_{J,r,b}\) in \(k[\prod_i G_i^{J\cap S_i}]\).
Isolation of the coefficient at the last label \(b\in Q^\circ\) works in the same way.
In particular the first nonzero components in increasing order of size again have finite support.
Each \(\mathcal R_T\) is stably finite by the hypothesis on \(C\) and [the argument for free quotients](#subnormal-series-with-free-quotients) with \(C\) as coefficients.

The classes required in the statement when some \(d_i=0\) are
\[
 \begin{aligned}
      &\text{the image of } K_1(C)\text{ in }K_1(C[L]),\\
      &[(I_j-e)+e b]\qquad
           (j\ge1,\ e^2=e\in M_j(C),\ b\in L).
 \end{aligned}                                                      \tag{8}
\]
The second line is the action of \(b\) on the summand defined by \(e\), extended by the identity on the complement.
We allow all finitely generated projective modules here, with no hypothesis that \(K_0(C)\) be generated by the free class.

At \(T=\varnothing\) the coefficients are \(C=k\), and \(L=Q^\circ\).
Over \(k\) an idempotent is conjugate to a diagonal matrix with entries zero or one, by taking bases for the image and kernel.
Thus the second line of (8) gives multiples of group classes, and each group class occurs.
The first line uses just scalar units, by Gaussian elimination.
These classes lift along \(k[W^\circ]\rightarrow k[Q^\circ]\), since scalars lift and each group element has a group lift.
Hence the hypothesis on (8) gives the torsion cokernel needed for the initial normalization.

For nonempty \(T\) with every \(d_i>0\), take the product of the sections (6) in its separate coordinates.
This gives (7) for all the coefficients and the whole stabilizer, so the preceding normalization at \(T\) applies unchanged.
We explain the remaining case.

### The corner at one tuple

Fix a nonempty \(T\) with some \(d_i=0\), take \(z\in\Omega_T\), and put \(e_z=e_{T,z}\).
Evaluation on component \(T\) at row and column \(z\) gives a surjective unital homomorphism
\[
                   e_z\mathcal A_S e_z\longrightarrow C[L].         \tag{9}
\]
Indeed the projection restricts that component to one tuple, and only last labels fixing \(z\) occur.
All of \(C\) lifts as a unital subring by using \(e_z\lambda(m_z(h))e_z\) on the group labels \(h\) as in (7).
For each \(b\in L\) choose a lift \(w\in W^\circ\).
Multiply it on the left by the kernel element taking value \(c(w,z_j)^{-1}\) at \(z_j\) for each \(j\in T\), and the trivial value elsewhere.
Denote the adjusted lift by \(\widetilde b\).
It fixes those sites with identity labels by (3), so it centralizes the copies used in \(m_z(h)\).
The element \(e_z\lambda(\widetilde b)e_z\) is a unit of the corner with inverse \(e_z\lambda(\widetilde b^{-1})e_z\), since the group operator commutes with the projection.
Its image in (9) is \(b\), proving surjectivity.
The individual lifts need not form a homomorphism on \(L\).

Every class in (8) lifts to the \(K_1\) of the source of (9).
For the second line lift \(e\) through the subring \(C\) and use the commuting unit just constructed and its inverse.
Thus (9) induces a map on \(K_1\) with torsion cokernel.
No assumption on \(K_1\) of smaller products of the \(W_i\) is needed.

Alternatively write \(L=L_*\times L_{\rm miss}\), grouping the factors with \(d_i>0\) first.
All of \(C[L_*]\) lifts as a unital subring of the corner by (6) and (7) in the occupied coordinates.
The factors of \(L_{\rm miss}\) use disjoint group coordinates, so each element has a lift commuting with this entire subring, by taking identity lifts in the occupied coordinates.
Hence the alternative condition in the statement also suffices.

### Simultaneous stabilization

At \(T\) take the current pair \(U,V\) with \(UV=I_n\) and all lower components identities.
Choose a common finite set of tuples containing the rows and columns of both \(U_T-I\) and \(V_T-I\) by (5).
If this set is empty the component is already normalized.
Otherwise the two finite blocks are mutual inverses by stable finiteness of \(\mathcal R_T\), and each is block diagonal by orbit because every last label takes the column tuple to the row tuple.

In one orbit let \(Y\) denote the nonempty set of selected tuples and take \(z\in Y\).
Use the transports \(u_r\) as after (7) for \(r\in Y\), with images \(b_r\in Q^\circ\).
Their construction only requires individual lifts and the adjustment of the labels on the output tuple.
With \(e_Y=\sum_{r\in Y}e_{T,r}\), the source corner at \(e_Y\) identifies with \(M_{|Y|}(e_z\mathcal A_S e_z)\).
The map from matrices to this corner is
\[
          (a_{rr'})\longmapsto
               \sum_{r,r'\in Y}\lambda(u_r)a_{rr'}\lambda(u_{r'})^{-1}.
\]
It is multiplicative by orthogonality of the projections, and the inverse takes the \((r,r')\)-entry by sandwiching with \(e_z\lambda(u_r)^{-1}\) and \(\lambda(u_{r'})e_z\).
In these coordinates the \(T\)-component map on this corner is the \(|Y|\) by \(|Y|\) amplification of (9).
Indeed a last label \(b\) carrying \(r'\) to \(r\) becomes \(b_r^{-1} b b_{r'}\) in \(L\) and the other labels are unchanged, since the transporting labels at the distinguished tuples are trivial in the site groups.
This identifies the block of \(U_T\) with a matrix of size \(n|Y|\) over \(C[L]\).
Its inverse belongs to the same matrix ring by the label condition for \(V_T\).

By [the lifting argument](#lifting-a-matrix-after-stabilization) applied to (9), this invertible block lifts to an invertible matrix over \(e_z\mathcal A_S e_z\) after taking sufficiently many identical copies and adjoining identity blocks.
The number of copies may be any multiple of a suitable positive integer, and the number of extra identity positions may be increased arbitrarily once a lift exists.
Take a common multiple for the finitely many orbits meeting the chosen set.
Then add the same number \(a\) of outer identity positions for all of them, so that \(a|Y|\) suffices for each.
Reordering the indices causes no restriction, since permutation matrices of the finite indices lift.
These operations on the whole pair \(U,V\) preserve the already normalized components.

Use the displayed identification to view the lifted blocks as units in matrices over the respective \(e_Y\)-corners and take the identity on the complementary projection \(1-\sum_Y e_Y\).
The sum gives an invertible matrix \(H\) over \(\mathcal A_S\), because the corners are orthogonal, and its component at \(T\) is exactly the stabilized \(U_T\).
Its components at the other sets of size at most \(|T|\) are identities, since the projections used to change the identity all require the positions of \(T\).
Replacing \(U,V\) by \(H^{-1}U,VH\) normalizes \(U_T,V_T\).
Continue in increasing order as before.
Finitely many direct sums and stabilizations for any fixed \(S\) do not affect the deduction of the reverse identity on the original \(S\)-test.
Separation now proves stable finiteness of \(k[W^\circ]\).
Going from \(\prod_i W_i\) to \(\prod_i P_i\) uses the free kernel argument in the separate factors.

## The low-degree input

Let \(k\) have characteristic \(p>0\).
For powers of one group the additional hypothesis is
\[
               K_j(k[G^d])\otimes_{\mathbb Z}\mathbb Q=0
                       \qquad(d\ge1,\ j<0).                         \tag{10}
\]
For mixed products replace \(k[G^d]\) by each \(C=k[\prod_i G_i^{d_i}]\) with \(\sum_i d_i>0\).
The [class in C747 v1](Yin_C_A0747_v1.md#statement) contains each \(Q_i\) by [its argument for arbitrary free ranks](Yin_C_A0747_v1.md#free-products-and-field-coefficients).
It contains the product by extension closure and then \(L\) by subgroup closure.
Apply part (ii) there with its \(R=C\), its group equal to \(L\) and its \(\Lambda=\mathbb Q\).
For the empty tuple \(C=k\), and the field calculation there gives generation by the scalar and group classes.
Otherwise the hypothesis is precisely (10) with the indicated coefficients.
The classes in [formula (13)](Yin_C_A0747_v1.md#iterating-the-theorem) are those in (8), allowing every idempotent over \(C\).
The quotient by their span has zero rationalization and is therefore torsion.
If the negative groups vanish after inverting \(p\) alone, a power of \(p\) suffices as multiplier for each class by the same calculation with \(\Lambda=\mathbb Z[1/p]\).
No uniform multiplier is needed.

For a single copy only the field calculation is needed, since every nonempty tuple has the section (6).
For the converse implications on all powers, \(G\) embeds at the base site in \(W\) and in the base group of \(P\).
Stable finiteness descends to these subgroup rings and to their counterparts on each power, by the unital inclusions.
Taking \(k=\mathbb F_p\) for every prime gives the stated transfer for the stable finiteness tests of [A0008](../tasks/Yin_T_A0008_v2.md#original-question), under (10) at each prime for the result on all powers.

For the HNN quotient \(Q\), sending \(s\) to one and \(D\) to zero gives a surjection to \(\mathbb Z\).
Thus [part (iii) of C747 v1](Yin_C_A0747_v1.md#statement) applies when \(Q\) has a finite subnormal series with free quotients.
The ordered tuples there give exactly our stabilizers, since a reordering of the positions to group them by \(I_i\) does not change the pointwise stabilizer and just relabels the copies in \(G^d\).
In particular its [necessity argument in (14)](Yin_C_A0747_v1.md#necessity-for-the-proposed-list-of-generators) uses the tuples with one base site in each of \(d\) factors and \(r\ge2\) empty factors.
The stabilizer \(D^d\times Q^r\) retracts onto \(\mathbb Z^r\), and the iterated Laurent boundary detects degree \(1-r\).
Consequently generation up to torsion by (8) for all powers even just on tuples missing a factor forces (10).
This does not prove necessity of (10) for the alternative list, the actual lifting maps or stable finiteness.

## Source checks and limits

On 16 December 2026 UTC I checked the statements and conventions in [Diekert and Weiß, arXiv:1307.8297v3](../literature/pdf/DW13--arxiv-v3.pdf#page=23).
I use Definition 3.6 and Corollary 3.9 on p. 23 and [Example 3.12 on p. 24](../literature/pdf/DW13--arxiv-v3.pdf#page=24) for the spanning tree presentation and the two HNN base embeddings.
The edge direction here is chosen so that the initial subgroup is \(A\) and its translate across the edge is the graph of \(\theta\) in the first presentation.
The coset and incidence formulas in [Section 3.3, p. 26](../literature/pdf/DW13--arxiv-v3.pdf#page=26) give this action without inversions.
I accept [Lemma 3.17 on p. 29](../literature/pdf/DW13--arxiv-v3.pdf#page=29) and [Theorem 3.19 on p. 30](../literature/pdf/DW13--arxiv-v3.pdf#page=30) for the connected tree with its \(N\)-action, including infinite quotient trees.
For the subgroup \(B\) the stabilizers are trivial, as required in [Corollary 3.20 on p. 31](../literature/pdf/DW13--arxiv-v3.pdf#page=31).
This is a check of the cited results and their application, without a proof audit of Bass–Serre theory.

I checked the degree-one convention in [Lück's book manuscript, Section 3.1.1, printed pp. 120–121, PDF pp. 133–134](../literature/pdf/Luc02--book-manuscript.pdf#page=133).
The project deduction uses identity blocks and the stable abelianization.
The positive-characteristic application also uses [C747 v1, parts (ii) and (iii)](Yin_C_A0747_v1.md#statement) at the hypotheses specified above.
The argument through (9) needs no assembly hypothesis or vanishing in negative degrees.
The method supplies a conditional transfer on all powers and leaves the existence of the separating group in A0008 unresolved.

## Current assessment

[Selected decision](#decision-reviewed-tuple-tests)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T05:01 |
| status | open |
| reason | The argument for stabilization in the finite corners and the application of the low-degree calculation await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The HNN quotient (1), the one-group implication (2), mixed products with either generation assumption, and the positive-characteristic implications and necessity for the specified list. |
| argument | [Free kernel](#the-free-kernel-and-the-site-groups) | The two trees, free product kernel, normal free subgroup, section at the base site, and transfer through a free kernel. |
| argument | [Free quotients](#subnormal-series-with-free-quotients) | Characteristic series, residual separation and separated powers over a coefficient algebra. |
| argument | [Stabilization](#lifting-a-matrix-after-stabilization) | Realizing an integral multiple of a degree-one class by an invertible lift of a stabilized direct sum. |
| argument | [Tuples](#representations-on-ordered-tuples) | The labels (3), the representations (4) and separation. |
| argument | [Projections](#adjoining-coordinate-projections) | Simultaneous expansion (5) and finite support at the first nonzero components. |
| argument | [Matrix lifts](#lifting-all-finite-matrices-on-a-nonempty-tuple) | Adjusted section (6), corner homomorphism (7) and transport on each orbit. |
| argument | [One group](#normalization-for-one-group) | Preservation of the reverse identity and normalization over the algebra of all subsets of a finite set. |
| argument | [Products](#lifting-when-some-tuples-are-empty) | Separate positions in each factor, list (8), the empty tuple and tuples meeting all factors. |
| argument | [Corner](#the-corner-at-one-tuple) | The map (9), commuting lifts of individual elements, and the alternative using the stabilizers at occupied coordinates. |
| argument | [All orbits](#simultaneous-stabilization) | Common copy numbers and outer identity sizes, orthogonal corners, normalization and recovery of the original tests. |
| argument | [Low degrees](#the-low-degree-input) | Application of (10), reverse implications and necessity for generation by (8) on all powers. |
| dependency | [DW13 presentation](../literature/pdf/DW13--arxiv-v3.pdf#page=23) | Definition 3.6, Corollary 3.9 and Example 3.12, pp. 23–24, for HNN groups and presentations using a spanning tree. |
| dependency | [DW13 tree](../literature/pdf/DW13--arxiv-v3.pdf#page=26) | Section 3.3, p. 26, cosets, incidences and left action without inversions. |
| dependency | [DW13 action](../literature/pdf/DW13--arxiv-v3.pdf#page=29) | Lemma 3.17 and Theorem 3.19, pp. 29–30, for representatives lifting the quotient tree and the free product of stabilizers. |
| dependency | [DW13 free subgroup](../literature/pdf/DW13--arxiv-v3.pdf#page=31) | Corollary 3.20 for the kernel of the map from the free product onto the restricted direct product. |
| dependency | [C744 v2](Yin_C_A0744_v2.md#separated-powers) | Part 1 for arbitrary free kernels and transfer for a normal subgroup with separated powers. |
| dependency | [C747 v1](Yin_C_A0747_v1.md#statement) | Parts (ii) and (iii) for positive-characteristic group rings, arbitrary free ranks and both localizations. |
| dependency | [C747 generators](Yin_C_A0747_v1.md#iterating-the-theorem) | Formula (13) with the full coefficient group algebra for the classes in (8). |
| dependency | [C747 fields](Yin_C_A0747_v1.md#free-products-and-field-coefficients) | Membership for arbitrary free ranks and their iterated extensions, and the field calculation at the empty tuple. |
| dependency | [C747 necessity](Yin_C_A0747_v1.md#necessity-for-the-proposed-list-of-generators) | Formula (14) for the retract of the stabilizer with empty factors, detecting every negative degree. |
| support | [C747 elementary matrices](Yin_C_A0747_v1.md#the-two-polynomial-kernels) | Stable commutator identities, verified here for arbitrary unital rings. |
| support | [Luc02](../literature/pdf/Luc02--book-manuscript.pdf#page=133) | Section 3.1.1, printed pp. 120–121, for the convention for the stable general linear group and its abelianization. |
| support | [C701](Yin_C_A0701_v1.md#statement) | The split case with deletion homomorphisms as motivation for the tuple tests. |
| support | [Source checks](#source-checks-and-limits) | Editions, passages, applicability and limits of inspection. |

### Decision reviewed-tuple-tests

| Field | Value |
| --- | --- |
| date | 2026-12-16T05:07 |
| status | proved |
| reason | The orbit calculation lifts finite blocks and stabilizes at all tuples, including those missing some coordinates. The independent review confirms the single-copy and conditional mixed product statements. The equivalence of the generator condition with negative vanishing is used only at its stated scope. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The HNN quotient (1), the one-group implication (2), mixed products with either generation assumption, and the positive-characteristic implications and necessity for the specified list. |
| argument | [Free kernel](#the-free-kernel-and-the-site-groups) | The two trees, free product kernel, normal free subgroup, section at the base site, and transfer through a free kernel. |
| argument | [Free quotients](#subnormal-series-with-free-quotients) | Characteristic series, residual separation and separated powers over a coefficient algebra. |
| argument | [Stabilization](#lifting-a-matrix-after-stabilization) | Realizing an integral multiple of a degree-one class by an invertible lift of a stabilized direct sum. |
| argument | [Tuples](#representations-on-ordered-tuples) | The labels (3), the representations (4) and separation. |
| argument | [Projections](#adjoining-coordinate-projections) | Simultaneous expansion (5) and finite support at the first nonzero components. |
| argument | [Matrix lifts](#lifting-all-finite-matrices-on-a-nonempty-tuple) | Adjusted section (6), corner homomorphism (7) and transport on each orbit. |
| argument | [One group](#normalization-for-one-group) | Preservation of the reverse identity and normalization over the algebra of all subsets of a finite set. |
| argument | [Products](#lifting-when-some-tuples-are-empty) | Separate positions in each factor, list (8), the empty tuple and tuples meeting all factors. |
| argument | [Corner](#the-corner-at-one-tuple) | The map (9), commuting lifts of individual elements, and the alternative using the stabilizers at occupied coordinates. |
| argument | [All orbits](#simultaneous-stabilization) | Common copy numbers and outer identity sizes, orthogonal corners, normalization and recovery of the original tests. |
| argument | [Low degrees](#the-low-degree-input) | Application of (10), reverse implications and necessity for generation by (8) on all powers. |
| dependency | [DW13 presentation](../literature/pdf/DW13--arxiv-v3.pdf#page=23) | Definition 3.6, Corollary 3.9 and Example 3.12, pp. 23–24, for HNN groups and presentations using a spanning tree. |
| dependency | [DW13 tree](../literature/pdf/DW13--arxiv-v3.pdf#page=26) | Section 3.3, p. 26, cosets, incidences and left action without inversions. |
| dependency | [DW13 action](../literature/pdf/DW13--arxiv-v3.pdf#page=29) | Lemma 3.17 and Theorem 3.19, pp. 29–30, for representatives lifting the quotient tree and the free product of stabilizers. |
| dependency | [DW13 free subgroup](../literature/pdf/DW13--arxiv-v3.pdf#page=31) | Corollary 3.20 for the kernel of the map from the free product onto the restricted direct product. |
| dependency | [C744 v2](Yin_C_A0744_v2.md#separated-powers) | Part 1 for arbitrary free kernels and transfer for a normal subgroup with separated powers. |
| dependency | [C747 v1](Yin_C_A0747_v1.md#statement) | Parts (ii) and (iii) for positive-characteristic group rings, arbitrary free ranks and both localizations. |
| dependency | [C747 generators](Yin_C_A0747_v1.md#iterating-the-theorem) | Formula (13) with the full coefficient group algebra for the classes in (8). |
| dependency | [C747 fields](Yin_C_A0747_v1.md#free-products-and-field-coefficients) | Membership for arbitrary free ranks and their iterated extensions, and the field calculation at the empty tuple. |
| dependency | [C747 necessity](Yin_C_A0747_v1.md#necessity-for-the-proposed-list-of-generators) | Formula (14) for the retract of the stabilizer with empty factors, detecting every negative degree. |
| support | [C747 elementary matrices](Yin_C_A0747_v1.md#the-two-polynomial-kernels) | Stable commutator identities, verified here for arbitrary unital rings. |
| support | [Luc02](../literature/pdf/Luc02--book-manuscript.pdf#page=133) | Section 3.1.1, printed pp. 120–121, for the convention for the stable general linear group and its abelianization. |
| support | [C701](Yin_C_A0701_v1.md#statement) | The split case with deletion homomorphisms as motivation for the tuple tests. |
| support | [Source checks](#source-checks-and-limits) | Editions, passages, applicability and limits of inspection. |
| review | [R699](../audits/reviews/Yin_R_A0699_v1.md#finding) | All implications and the necessity for the specified list, with the indicated independent inputs. |
| support | [Coh06](../literature/pdf/Coh06.pdf#page=524) | Whitehead’s lemma, Section 7.10, Exercise 7. |
