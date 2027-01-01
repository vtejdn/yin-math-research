---
author: Yin
---

# Finite row annihilators for amalgams of the marked groups along a tree

For Yin on 1 January 2027 UTC on [S117](../strategies/Yin_S_A0117.md#route) I tested the finite row method of [C2887](Yin_C_A2887_v1.md#statement) when the placements have an infinite subgroup in common.
A variation now gives rows with affiliated coefficients on the edge groups.
We recover finite rows from these by checking a single incident coset at a time.
The obstruction still applies when an edge group projects onto all the individual tensor positions.

## Statement

### The placements

Use the real predecessor problem of [C2532 v2](Yin_C_A2532_v2.md#statement) and the [notation of C2887](Yin_C_A2887_v1.md#the-predecessor-and-a-test-by-finite-rows).
Delete repeated identical embeddings from the three placements of \(P_0^3\) in \(G\).
Call the remaining images \(A_v\), and put \(D=\langle A_v:v\rangle\).
In a vertex \(A_v\) call the three marked direct factors \(P_0\) the positions.
Here \(P_0=\Gamma\times\Gamma\) is the marked direct product of the full lift of the triangle group of signature \((0;2,3,7)\).

Suppose that the \(A_v\) are the vertex groups of a tree of groups with the following properties.

* The natural map of its fundamental group into \(G\) identifies it with \(D\).
  In particular the specified edge groups are identified by their actual inclusions in the two incident vertex groups.
* At **each** end of every edge, its group \(H\) contains at most one of the three positions in that vertex group.
  The two positions not contained can depend on the incidence.
  We impose no index, amenability or finite generation requirement on \(H\).

For \(n=7,8\) let \(P_v\) denote the placed \(S_n\), \(p_v\) its kernel projection and \(p\) the common kernel projection.
For a vertex put \(Z_{v,n}=\{w\in(\mathbb R A_v)^{1\times n}:w p_v=0\}\).
Then multiplication gives
\[
      \bigoplus_v\mathbb R D\otimes_{\mathbb R A_v} Z_{v,n}
           \ \cong\ Z_n=\{w\in(\mathbb R D)^{1\times n}:w p=0\}.         \tag{1}
\]
Consequently \(Z_8\) is finitely generated and deletion of the last entry maps it isomorphically to \(Z_7\).
There is **no** \(T_0\in M_{2m}(\mathbb R G)\) satisfying \(T_0^2=I-C\) for the specified data, irrespective of the rest of the overgroup \(G\).

This covers for example an amalgam of two marked copies over their diagonal \(P_0\) across all three positions with the same marking, as well as over a whole single position.
In the first example the edge projects onto each position but contains none of them.
General placements and the [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) bounds remain open.

## Argument

### Group and operator conventions

Write \(M_F=\mathcal N(F)\), \(U_F=L^0(M_F)\), and \(R_F\) for the actual star-regular closure of \(\mathbb C F\) in \(U_F\).
Use the summed trace \(\mathrm t\) and for \(B\ge0\) let \(s(B)\) be its support projection.
For a subgroup \(H\), \(E_H\) is trace-preserving expectation, retaining the Fourier coefficients in \(H\).
For a projection \(b\), \(s(E_H(b))\) is the least projection over \(M_H\) dominating \(b\).
Indeed the trace pairing with the complementary projection of any proposed upper bound is the same before and after expectation, and its vanishing is equivalent to the required inclusion.
The same reasoning applies to a positive operator in place of \(b\), using its support.

The groups \(A_v=\Gamma^6\) have integral ranks and are virtually locally indicable by [C2884](Yin_C_A2884_v1.md#locally-indicable-preimages-and-the-rank-conclusion).
This also holds for a position by subgroup inclusion.
Thus the vertices are in the hierarchy of [C399 v4](Yin_C_A0399_v4.md#an-iteration-and-its-consequences), with its conclusion 3 applying to every incident subgroup.
Conclusion 1 there gives integer ranks in \(D\), again in the hierarchy.
In particular for \(F\) any of \(D,A_v,P_0\), we have the following facts.

1. Matrices over \(R_F\) have integer ranks by [C399 v4 (8)](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures).
2. For every subgroup \(H\le F\), \(s(E_H(b))\) for a projection \(b\) over \(R_F\) is over \(R_H\), by [C399 v4 (3)](Yin_C_A0399_v4.md#the-two-operations) and conclusion 3.
   This smaller ring is contained in \(R_F\) under subgroup inclusion.

The kernel projections of group-ring matrices belong to these regular closures by relative inversion.
All statements about operators over a subgroup pass to the ambient representation by the decomposition into right cosets.

Recall [the single-placement calculation of C2887](Yin_C_A2887_v1.md#the-row-modules-at-a-single-placement).
In each position the two generators \(x,y\) give
\[
         \alpha=x+y-2,\qquad \beta=x+2y-3,\qquad Z_*=-\alpha\beta^{-1}.
\]
Here \(\alpha,\beta\) are boundedly invertible.
The row \(L_8\) tensoring the three rows \((1,Z_*)\) and the row \(L_7\) deleting its last entry have \(\ker L_n=\ker P_v\).
In particular \(P_v\) has rank one.
The three positions in a vertex commute with each other.

### Restricting the four coefficients in two positions

We will need the inequality
\[
                    \mathrm t\,s(E_H(I-p_v))\ge4                      \tag{2}
\]
for each incident edge group \(H\).
Choose two positions \(P_1,P_2\) neither of which is contained in \(H\).
Write \(Z_1,Z_2\) for their copies of \(Z_*\).
On the four input coordinates in these two positions with the remaining coordinate fixed at index one, even at width seven the row is
\[
                       L=(1,Z_1,Z_2,Z_1 Z_2)
\]
in a suitable order.
Put \(K=H\cap(P_1\times P_2)\).
We show that this row kills no nonzero vector of \(\ell^2(K)^4\).
This suffices for (2).
Indeed \(E_H(L^*L)=E_K(L^*L)\) in the subgroup algebras since \(L\) uses only the chosen positions.
The compression of \(L^*L\) to vectors on \(K\) is the operator \(E_K(L^*L)\) on that subgroup, by taking matrix entries.
Thus it has full support of trace four, also on \(H\).
It is a principal block of \(E_H(L_n^* L_n)\), so the latter has support of trace at least four by polar decomposition of its square root restricted to those coordinates.
Since \(I-p_v=s(L_n^* L_n)\), this proves (2).

First, for every proper subgroup \(K_0<P_0\) the row \((1,Z_*)\) kills no nonzero vector on \(K_0\).
The projection on the range of its adjoint is the range projection of the two-coordinate matrix \(S\) of C2532 v2, so the support of its expectation has integer trace between one and two.
If the trace were one, that support would equal the original projection by domination.
Then the projection would be over \(M_{K_0}\).
Its first entry is \((1+Z_*Z_*^*)^{-1}\) and its second entry in the first row is this first entry times \(Z_*\), so \(Z_*\in M_{K_0}\).
In \(Z_*\beta=-\alpha\) the labels \(1,x,y\) belong to at least two right cosets of \(K_0\), as they generate \(P_0\).
One coset therefore contains a single label with a nonzero coefficient in \(\beta\).
Restricting to that coset and cancelling the label forces \(Z_*\) to be scalar, contradicting independence of \(\alpha,\beta\).
This proves full support and the assertion about the kernel, also on any single right coset by translation.

If the projection of \(K\) to \(P_1\) is proper, write the four-coordinate equation as
\[
                     (f_1+Z_2 f_3)+Z_1(f_2+Z_2 f_4)=0 .
\]
The two parentheses vanish by the one-position assertion applied at every fixed second label, since both first-coordinate supports lie in that proper projected subgroup.
At a fixed first label the original second labels lie in one right coset of \(K\cap P_2\), a proper subgroup by the choice of positions.
The same assertion now forces all four entries to vanish.
Interchange positions if the other projection is proper.

### When both projections of \(K\) are onto

For clarity, we reduce to a common simple quotient.
Let \(N_j=K\cap P_j\).
Surjectivity of the projections makes \(N_j\) normal in \(P_j\), and \((u,v)\in K\) gives a well-defined isomorphism \(uN_1\mapsto vN_2\) by multiplication of pairs.
This identifies the quotients as in the surjective case of Goursat's lemma, [Bauer, Sen and Zvengrowski, BSZ15, Theorem 2.1, pp. 2–3](https://www.sav.sk/journals/uploads/0205123901BaSeZv.pdf#page=2).
Both quotients are nontrivial.
Their common finitely generated group has a nontrivial simple quotient, by taking a maximal proper normal subgroup.
A chain of proper normal subgroups has proper union since the group is finitely generated.
The quotient \(Q\) is nonabelian since \(P_0\) is perfect.
We thus have epimorphisms \(\pi_j:P_j\to Q\) such that \(K\) is contained in the subgroup
\[
             K'=\{(u,v)\in P_1\times P_2:\pi_1(u)=\pi_2(v)\}.
\]
In each \(P_j=\Gamma\times\Gamma\) exactly one factor maps onto \(Q\) and the other is killed, since the two images are commuting normal subgroups.
The center of the surviving factor is killed.
The [two marked generators of C2013](Yin_C_A2013_v1.md#a-perfect-direct-product-on-two-generators) therefore map, up to swapping, to generators \(a,b\) of orders two and three on the first side, and \(c,f\) of orders two and three on the second.
The products \(a b^{\pm1}\) and \(c f^{\pm1}\) have order seven.
Indeed the triangle presentation gives the divisibility assertions for the orders and inversion and conjugation give both mixed products.
Any of these elements being trivial would leave a cyclic quotient.
Write \(A,B,C',F\) for the corresponding cyclic subgroups of \(Q\), respectively.

We test \(L\) by a different row in each position.
The powers \(x^6,y^6\) are central in \(P_0\), by the lifted triangle presentation.
They have infinite order, as do \(x,y\).
Put \(P_6(w)=\sum_{j=0}^5 w^j\) and take
\[
          R=\big((1-y^6)P_6(x),\ (x^6-1)P_6(y)\big).
\]
Then \(R(x-1,y-1)^{\mathsf T}=0\) by telescoping and commutation.
Since \((\alpha,\beta)^{\mathsf T}=B_0(x-1,y-1)^{\mathsf T}\) with
\(B_0=\left(\begin{smallmatrix}1&1\\1&2\end{smallmatrix}\right)\), we have \(R B_0^{-1}=u(1,Z_*)\) for a bounded \(u\) by multiplying the row equation on the right by \(\beta^{-1}\).
Tensor the two such identities.
A nonzero vector supported on \(K\) killed by \(L\) would give a nonzero vector supported on \(K'\) killed by the tensor of the two \(R\)'s, after an invertible constant change of coordinates.
Reorder each pair of input coordinates so the first cyclic sum in that position uses the generator with image of order two.

The left coset of \(K'\) containing \((r,s)\) is labeled by
\(\pi_1(r)\pi_2(s)^{-1}\), since equality of labels is equivalent to membership of the quotient of the two pairs in \(K'\) in the order \((r,s)^{-1}(r',s')\).
Consequently the four coefficients of the tensor row have respective sets of labels
\[
                              AC',\quad AF,\quad BC',\quad BF.          \tag{3}
\]
Every nonempty part of any one coefficient on a single such coset acts injectively.
Indeed each of its two central difference factors stays intact, since the sixth powers map to the identity.
Each difference is injective by infinite order.
The remaining part is a nonempty sum of distinct monomials in two independent infinite cyclic generators, one in each position.
This is injective on their direct product by Fourier transformation, since a nonzero Laurent polynomial vanishes on a set of measure zero on the two-torus by the one-variable assertion and Fubini.
Injectivity on the full group follows by right cosets.
In particular none of the labels in (3) disappears after collection.

We can now successively select a label belonging to only one remaining coefficient.
Restrict the equation to that coset and use injectivity to set its input to zero.
Here are all cases.

* If \(B\ne F\), the four elements \(b^{\pm1}f^{\pm1}\) are distinct by \(B\cap F=\{1\}\).
  None belongs to \(AF\) or \(BC'\), by cancellation and the different orders.
  None is the identity, \(a\) or \(c\), since equality with an involution would make an element of order three a mixed product of order seven.
  At most one is \(ac\).
  This isolates \(BF\).
  Next \(f\) occurs only in \(AF\).
  Indeed \(f\notin B\) and \(f=b^j c\) for \(j=\pm1\) would give \(cf^{-1}=b^{-j}\), impossible by order seven.
  Also \(f=ac\) would give \(cf^{-1}=a\), again impossible.
  Once \(AF\) is removed, \(b\) isolates \(BC'\) since \(b=ac\) would imply \(ab=c\).
  Only \(AC'\) remains.
* If \(B=F\) and \(a\ne c\), use \(ac\) first.
  It cannot be in \(B\) since \(ac=b^j\) for \(j=\pm1\) would give \(c=ab^j\).
  The remaining alternatives in \(AF\) and \(BC'\) would put one of the involutions in \(B\).
  After removing \(AC'\), use \(a\) and \(c\) successively to remove \(AF,BC'\), since the mixed elements have order seven.
  This leaves \(BF\).
* If \(B=F\) and \(a=c\), the products \(ab^{\pm1}\) cannot equal any \(b^{\pm1}a\).
  Otherwise \(a\) would normalize \(B\), contradicting that \(Q\) is nonabelian simple and generated by \(a,b\).
  Thus the two mixed coefficients are isolated first by order seven and then the two others by orders two and three.

This proves injectivity on the prescribed support and finishes (2).

### A variation at each cut

We assume at least two vertices, since a single placement was treated in C2887.
There are at most three vertices.
For an edge \(e\) write \(H_e\) for its subgroup and put
\[
                       Q_e=s(E_{H_e}(p)).
\]
Then \(\mathrm t(Q_e)\ge\mathrm t(p)\ge n-3\) since the vertex equations have rank one.
For an incident vertex \(v\), \(P_v Q_e\ne0\).
Otherwise \(Q_e\le p_v\) and \(I-Q_e\) would dominate \(s(E_{H_e}(I-p_v))\) of trace at least four.
Now \(Q_e\) is over the regular closure of the edge subgroup, since \(p\) is a group-ring kernel projection over \(D\).
Thus the nonzero \(P_v Q_e\) has integer rank and
\[
               \overline{\operatorname{ran}(P_v Q_e)}
                             =\overline{\operatorname{ran}P_v} .      \tag{4}
\]

Work over complex coefficients.
Given a bounded row \(x\) killing \(p\), stack it below the vertex equations in a matrix \(L\).
The last row of the complementary range projection is \(((Y_v)_v,d)\), so
\[
                      \sum_v Y_vP_v+d x=0                             \tag{5}
\]
with \(d\) injective, by [the argument of C2887 (5)](Yin_C_A2887_v1.md#a-derivation-separating-a-single-factor), which uses only equality of the kernels before and after stacking \(x\).

Cut the tree at \(e\) and choose one side \(B\), regarded as a set of vertices.
The group is the amalgam of the two subtree groups over \(H_e\), by the [tree normal form used in C399 v2](Yin_C_A0399_v2.md#inputs-and-the-induction).
Adjoin a symmetry \(s\) of trace zero commuting with \(H_e\), free over \(M_{H_e}\) from \(M_D\), as in [C981 (7)](Yin_C_A0981_v1.md#a-variation-of-one-edge-including-a-tree-edge).
Equivalently take the group \(D*_{H_e}(H_e\times C_2)\) with \(s\) the extra involution.
Then
\[
                        E_D(s y s)=E_{H_e}(y)\qquad(y\in M_D)
\]
by reduced words and trace continuity.
Conjugate just the chosen side by \(\exp(it s)\), fixing the other.
This gives a trace-preserving embedding \(\varphi_t\) of \(M_D\) into the enlarged algebra.
Indeed the two maps agree on \(H_e\).
In a reduced alternating product of group elements outside \(H_e\), expand each intervening exponential into a scalar and a multiple of \(s\).
With no \(s\) the trace vanishes by the original normal form.
Between successive \(s\)'s is a nonempty reduced subword outside \(H_e\), and a term with any \(s\) has zero trace by the enlarged normal form, also with just one occurrence.
Elements in \(H_e\) are unchanged.
This verifies the trace on the group ring and gives the normal embedding by the trace Hilbert representation.
We have \(\varphi_t(p)\to p\) in trace two-norm by approximation by finite sums and preservation of that norm.

Use \(x\) either fixed by this variation or a finite row over \(\mathbb C D\).
Then \(L(t)=\varphi_t(L)\) is norm differentiable at zero.
Subtract the identities \(qL(t)\varphi_t(p)=0=qL\varphi_t(p)\) with \(q\) the original complementary range projection, and divide by \(it\).
Taking the two-norm limit gives the corner identity as in [C981 (9)](Yin_C_A0981_v1.md#saturation-of-the-restricted-image).
Writing \(x'=(1/i)\frac{d}{dt}\varphi_t(x)|_{0}\), its last row reads
\[
                  \left(\sum_{v\in B}Y_v P_v\right)s p=d x' p,
\]
because the other commutator term contains \(P_v p=0\).
Here \(s\) acts diagonally on the intervening coordinates.
If \(x\) is finite, \(x'\) is a finite sum \(\sum_j a_j s b_j\) with \(a_j\) scalar group-ring elements and \(b_j\) group-ring rows, by expanding the derivative on words.
When \(x\) is fixed the sum is empty.
Multiply by the diagonal \(s\) on the right and apply \(E_D\) to obtain
\[
            \left(\sum_{v\in B}Y_v P_v\right) E_{H_e}(p)
                              = d\sum_j a_j E_{H_e}(b_j p).           \tag{6}
\]

### Full support and the edge coefficients

Fix any edge \(e_0\).
Take \(x\) a row over \(M_{H_{e_0}}\) killing \(p\).
For \(e_0\) use each side in turn, and for every other edge take the side away from \(e_0\).
All these variations fix \(x\), so the right side of (6) vanishes.
It follows that the sum on the left before multiplication kills \(Q_e\).
Starting at the leaves away from \(e_0\), this gives \(Y_vP_v=0\) for every vertex.
Indeed once the terms deeper on a side vanish, its remaining term is at the vertex \(v\) incident to \(e\), where (4) applies.
Use the two directions of \(e_0\) for its endpoints.
Thus \(d x=0\), forcing \(x=0\).
Apply this to the rows of \(I-Q_{e_0}\).
This proves
\[
                               Q_e=I\quad\text{for every edge}.        \tag{7}
\]

Now take \(x\) finite over \(\mathbb C D\).
Use the affiliated inverse of \(d\) and set \(u_v=d^{-1}Y_vP_v\), so
\[
             \sum_v u_v=-x,\qquad u_v p_v=0 .
\]
Root the tree at any vertex.
For an edge \(e\) let \(w_e\) be the sum of the \(u_v\) on its side away from the root.
By (6) and (7),
\[
                       w_e=\sum_j a_j E_{H_e}(b_j p)
                                            E_{H_e}(p)^{-1}
                                  \ \in\ (\mathbb C D\,U_{H_e})^{1\times n}. \tag{8}
\]
Only finite sums of products are meant.
Each \(u_v\) is its incoming \(w_e\) minus the sum of the outgoing \(w_e\)'s, using \(-x\) as the incoming term at the root.

For future use, terms on distinct left cosets \(gH\) in a finite sum \(\sum_g g b_g\) with \(b_g\) affiliated over \(H\) can be separated uniquely.
If the sum is zero, multiply on the right by projections in \(M_H\) increasing to the identity that make all the coefficients bounded.
Take the meets of the finitely many spectral cutoffs on their absolute values, whose trace deficits sum to a quantity tending to zero.
Now the Fourier supports are disjoint, hence all the truncated terms vanish.
Taking limits in measure gives the assertion.
The same reasoning on the other side separates right cosets with coefficients on the left.
In particular a finite group-ring element split in this way has finite coefficients on each coset.

### An incident row with only one possibly infinite coefficient

Fix a vertex \(A_v\) and incident edge group \(H\).
Suppose a row over \(U_{A_v}\) kills \(p_v\) and can be written \(u=b+c\), with \(b\) over \(U_H\) and \(c\) over \(\mathbb C A_v\).
We prove that \(b\) is finite over \(\mathbb C H\).
We can use the identities
\[
                            u_I\alpha_j+u_{I\cup\{j\}}\beta_j=0        \tag{9}
\]
whenever the two entries are present, where \(j\notin I\) and entries are indexed by subsets of the three positions.
Indeed the column with these two entries \(\alpha_j,\beta_j\) is killed by \(L_n\), hence has range in \(p_v\).
This reasoning applies to the affiliated row as well.
It follows that the corresponding expression for \(b\) belongs to \(\mathbb C A_v\).

For either chosen position \(j\) not contained in \(H\), the three labels \(1,x_j,y_j\) belong to at least two right cosets of \(H\).
Their coefficient columns in (9) are pairwise independent, namely
\((-2,-3)^{\mathsf T},(1,1)^{\mathsf T},(1,2)^{\mathsf T}\), and sum to zero.
Separate the right cosets as after (8).
If all three are distinct, both entries of \(b\) in (9) are finite.
Otherwise the linear combination for the singleton is finite.
For the remaining labels \(g_1,g_2\), denote the corresponding two linear combinations by \(b',b''\).
Then \(b'+b''\) is finite and \(b'g_1+b''g_2\) is finite.
Right multiplication by \(g_2^{-1}\) and subtraction give
\[
                        b'(h_j-1)\in\mathbb C H,\qquad
                   h_j=g_1g_2^{-1}\in H\cap P_j,\quad h_j\ne1 .
\]
Together with the singleton this gives the same conclusion for each of the two entries of \(b\) in (9).

If an entry \(w\) of \(b\) is paired in both chosen positions, it is therefore finite.
Indeed in the remaining case we have \(w(h_j-1)\in\mathbb C H\) for two independent commuting infinite-order elements \(h_1,h_2\), renumbering the positions.
Then
\[
        w(h_1-1)(h_2-1)\in
                \mathbb C H(h_1-1)\cap\mathbb C H(h_2-1)
                        =\mathbb C H(h_1-1)(h_2-1).
\]
The equality follows by splitting over left cosets of the generated \(\mathbb Z^2\) and using the coprime factors in its Laurent polynomial ring.
Both differences are injective with dense range by the bilateral shift on their orbits, so cancellation in \(U_H\) gives \(w\in\mathbb C H\).

This accounts for all entries at width eight.
At width seven only the full subset is absent.
A remaining entry unpaired in one chosen position is indexed by the two other positions.
It is paired in the other chosen position with an entry indexed by a singleton, already known finite.
Thus (9) gives \(w\beta_j\) finite for the unknown entry.
Since \(\beta_j\) has all three coefficients nonzero, the singleton coset gives \(w\) finite as well.
This proves the stated assertion about \(u\).

### Eliminating the edge coefficients

Use the Bass–Serre tree with vertices the left cosets \(gA_v\) and edges the left cosets \(gH_e\) at the respective types.
An edge \(gH_e\) joins the two vertices \(gA_v\) at its two ends.
This is the [coset description used in C399 v2](Yin_C_A0399_v2.md#inputs-and-the-induction).
In (8) collect the finitely many left cosets of each \(H_e\).
Mark an edge when its coefficient row has an entry outside \(\mathbb C H_e\).
This notion is unchanged by the representative in the coset.

At a vertex \(gA_v\), the contributions of its incident edges with the signs above, together with the coset component of \(-x\) at the root type, give the component of \(u_v\) in that left coset.
Every contribution lies in \(g U_{A_v}\).
Since \(p_v\) is over \(M_{A_v}\), the identity \(u_v p_v=0\) holds on these components separately by the uniqueness following (8).
If any edge is marked, the finite forest consisting of marked edges and their endpoints has a leaf.
At this vertex translate the component back by the inverse of the representative of its unique marked edge.
Only that edge can give a nonfinite coefficient.
The preceding incident row assertion forces that coefficient to be finite, a contradiction.
Hence every \(u_v\) is a finite row.

Now \(-x=\sum_v u_v\) gives the inclusion in the sum of induced annihilators as in C2887, and \(p\le p_v\) gives the reverse inclusion.
For directness suppose \(\sum_v u_v=0\) with finite rows satisfying \(u_v p_v=0\).
Write \(u_v=a_v P_v\) with \(a_v\) bounded, using the gap off the kernel of \(S_n\).
This gap follows from its factorization \(L_n^* P_* L_n\) with \(P_*\) positive boundedly invertible and \(L_n e_1=1\) in C2532 v2.
In the variation above, multiply the deformed vertex equations on \(\varphi_t(p)\) by the **fixed** \(a_v\) and sum.
The zero row relation cancels the undifferentiated terms exactly, just as in (6) with no last row.
It follows that
\[
                         \left(\sum_{v\in B}u_v\right)E_{H_e}(p)=0
\]
for every cut.
By (7) each sum is zero.
Subtracting the outgoing sums from the incoming one, with total sum zero at the root, proves \(u_v=0\) separately.
Induction on each individual vertex module maps injectively by coset decomposition, proving the complex version of (1).
Taking real parts in the decompositions gives the real assertion.

Finally, [C2887](Yin_C_A2887_v1.md#the-row-modules-at-a-single-placement) proves finite generation and the deletion isomorphism at each marked vertex.
Under (1) these maps induce deletion on the full annihilators.
The [parity condition there](Yin_C_A2887_v1.md#why-a-predecessor-forces-odd-parity) excludes (1) of C2887, the proposed real predecessor in \(G\).

## Current assessment

[Selected decision](#decision-reviewed-amalgamated-rows)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T07:03 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Direct decomposition of the finite row annihilators and exclusion in every overgroup for the tree of placements under the stated incidence condition. |
| argument | [Argument](#argument) | Two-position expectation rank, the subdirect case in a common simple quotient, variations along cuts and recovery of finite coset coefficients from the tree. |
| dependency | [C2887](Yin_C_A2887_v1.md#decision-reviewed-finite-rows) | The finite row criterion, single-placement deletion and the real homology obstruction. |
| dependency | [C2532 v2](Yin_C_A2532_v2.md#decision-reviewed-separate-witnesses) | The input matrix, the factorization of the placed matrices and the original predecessor problem. |
| dependency | [C2884](Yin_C_A2884_v1.md#decision-reviewed-support-descent) | Integral ranks and virtual local indicability for the vertices. |
| dependency | [C2013](Yin_C_A2013_v1.md#decision-reviewed-congruence-graph) | The two generators, perfectness, central sixth powers and the lifted triangle presentation. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Integral ranks on the tree, rank groups of regular closures and the support of subgroup expectations. |
| dependency | [C399 v2](Yin_C_A0399_v2.md#decision-reviewed-iterated-graph-filtrations) | Tree action, normal form and the coset description of vertices and edges. |
| dependency | [C981](Yin_C_A0981_v1.md#decision-reviewed-incidence) | The variation with a symmetry commuting with the edge and compression to the original algebra. |

### Decision reviewed-amalgamated-rows

| Field | Value |
| --- | --- |
| date | 2027-01-01T07:09 |
| status | proved |
| reason | The relative support estimate lets the variations separate the vertex equations. Two missing positions at each incidence force the coefficients on every leaf to be finite, so deletion preserves the finite row modules and the homology test excludes a real predecessor. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Direct decomposition of the finite row annihilators and exclusion in every overgroup for the tree of placements under the stated incidence condition. |
| argument | [Argument](#argument) | Two-position expectation rank, the subdirect case in a common simple quotient, variations along cuts and recovery of finite coset coefficients from the tree. |
| dependency | [C2887](Yin_C_A2887_v1.md#decision-reviewed-finite-rows) | The finite row criterion, single-placement deletion and the real homology obstruction. |
| dependency | [C2532 v2](Yin_C_A2532_v2.md#decision-reviewed-separate-witnesses) | The input matrix, the factorization of the placed matrices and the original predecessor problem. |
| dependency | [C2884](Yin_C_A2884_v1.md#decision-reviewed-support-descent) | Integral ranks and virtual local indicability for the vertices. |
| dependency | [C2013](Yin_C_A2013_v1.md#decision-reviewed-congruence-graph) | The two generators, perfectness, central sixth powers and the lifted triangle presentation. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Integral ranks on the tree, rank groups of regular closures and the support of subgroup expectations. |
| dependency | [C399 v2](Yin_C_A0399_v2.md#decision-reviewed-iterated-graph-filtrations) | Tree action, normal form and the coset description of vertices and edges. |
| dependency | [C981](Yin_C_A0981_v1.md#decision-reviewed-incidence) | The variation with a symmetry commuting with the edge and compression to the original algebra. |
| review | [R2877](../audits/reviews/Yin_R_A2877_v1.md#finding) | Both widths, the support estimate including surjective projections, the variation, finite recovery on the tree, directness and the conclusion in every overgroup. |

For the attribution queried in [R2877](../audits/reviews/Yin_R_A2877_v1.md#sources-and-limits), I checked [BSZ15, Theorem 2.1, pp. 2–3](https://www.sav.sk/journals/uploads/0205123901BaSeZv.pdf#page=2).
The two projections there are \(P_j\) and their coordinate kernels in the factors are \(N_j\), giving exactly the isomorphism used here.
The argument by multiplication of pairs is unchanged.
