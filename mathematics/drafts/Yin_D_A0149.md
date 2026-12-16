---
author: Yin
---

# Line matrices and extensions preserving stable finiteness

On 16 December 2026 UTC a delegated researcher for Yin investigated [A0008, question 2](../tasks/Yin_T_A0008_v2.md#original-question) along [S46](../strategies/Yin_S_A0046.md#question-and-criterion).
The argument uses the factorization in [MD26b, §§4.2–4.3](../literature/pdf/MD26b.pdf#page=10) and the injection of each line graph in [Lemma 5.2](../literature/pdf/MD26b.pdf#page=13).
The rank comparison under investigation requires each block to have an identity matrix as its term of largest degree for a homomorphism to \(\mathbb Z\) on a subgroup supporting that block.
The compression below retains this condition on a subgroup, possibly after taking its product with \(\mathbb Z\).
It does not establish stable finiteness of the ambient group.
The [representation criterion](#stable-finiteness-via-representations-differing-by-finite-rank) and its [integer version](#integer-perturbations-and-arbitrary-coefficient-rings) give other groups on which one can test the proposed converse.
The [test on the incidence group](#a-test-on-the-initial-incidence-group) uses this second mechanism.

The [subgroup of Proposition 7.2](../claims/Yin_C_A0743_v1.md#the-right-factor-of-proposition-72) and the [choice of right legs](../claims/Yin_C_A0743_v1.md#the-subgroups-from-the-legs) are treated in C743 with the walk test of C742.
Here (1) denotes the former projected matrix of width \(\beta\).
For (2) use the right-leg version with \(T\subseteq[r]\), \(t=|T|\), \(b=2(m-|E|)+t|E|<Nt\), and \(H\) the image of the right-leg fundamental group as in C743.
This part retains a variant with one extra cyclic group.
The separate tests via perturbations and integer functions below remain unreviewed.
The general sufficiency of stable finiteness on powers from A0008 is refuted by [C753](../claims/Yin_C_A0753_v1.md#statement).
The tests here concern the specified earlier groups.

## An extra cyclic group on the right legs

Use \(G=G_p\), \(K=\mathbb F_Q\) and write \(E_H:K[G]\rightarrow K[H]\) for deletion of all terms outside \(H\).
This is a bimodule map by the coset decomposition.
Write \(Y=C B'\) with that right factor.
Set \(\Delta'=\operatorname{diag}(g_{iuu})_{i,u}\) and
\[
        A=E_H((\Delta')^{-1}Y)= E_H((\Delta')^{-1}C)B'.       \tag{2}
\]
Its diagonal entries are \(1\).
For \(u\ne v\) the corresponding entry in block \(i\) is either zero or the group element \(a_{uv}=g_{iuu}^{-1}g_{iuv}\in H\).
The latter is the based version of the path \(x_{iuu}^{-1}x_{iuv}\) from \(W_u\) to \(W_v\) in the line graph \(\Theta_i\).
In \(\Theta_i\) give the oriented edge \(x_{iuv}\) weight \(\delta_{uv}\) and the reverse edge the opposite weight.
The path for \(a_{uv}\) has weight \(-1\).

For each \(i\), draw the directed edges \(u\rightarrow v\) with these nonzero off-diagonal entries and work separately on each connected component of the underlying undirected graph.
Fix a root \(o\) and, using a spanning tree, form a path from \(o\) to \(u\), allowing reversed edges with inverse labels.
Write \(h_u\in H\) for the product of its group labels and \(s_u\) for the weight of the corresponding path in \(\Theta_i\).
The intermediate choices of paths to \(W_v\) cancel in the products.
Thus \(h_u a_{uv} h_v^{-1}\) comes from a loop at \(W_o\) in \(\Theta_i\) of weight \(s_u-1-s_v\).
By Lemma 5.2 the weight of loops defines a homomorphism \(d\) on the image of \(\pi_1(\Theta_i,W_o)\) in \(G\), using the chosen path to \(W_o\).
Let \(L\) be the intersection of this image with \(H\).
All the indicated loops have images in \(L\).

Take the direct product \(H\times\langle z\rangle\) with an infinite cyclic group and conjugate \(A\) by the diagonal matrix with entries \(h_u z^{s_u}\) for the respective components.
In a given component every nonzero off-diagonal term now has degree
\[
       (s_u-1-s_v)-(s_u-s_v)=-1
          \quad\text{for}\quad
       L\times\langle z\rangle\rightarrow\mathbb Z,\qquad
          (\ell,z^a)\longmapsto d(\ell)-a.
\]
This homomorphism is onto even for isolated vertices.
After ordering by components, the leading term of every block is the identity.
Conjugation and permutation preserve the width \(b\) in (2).
Restriction of scalars from \(K\) to \(\mathbb F_p\) multiplies the size and width by the same \([K:\mathbb F_p]\) and preserves the asserted degrees by the regular representation of \(K\) on its prime-field vector space.
All the compression statements use only the triangle group before adjoining any shear letters.

## What is lost if one only requires domains in all powers

The domain property for all tensor powers cannot by itself justify stable finiteness.
Here is an algebraic test, including the version in which units generate the algebra.
It does not provide either answer to the group-algebra question.

For a field \(k\) let
\[
 R_k=k\langle a_{ij}, b_{ij}:1\le i,j\le2\rangle/(AB=I_2),
 \qquad A=(a_{ij}),\quad B=(b_{ij}).
\]
This is the universal example of [Cohn, §0.2, Example 2, p. 11](../literature/pdf/Coh06.pdf#page=35), also discussed in [§2.11, pp. 176–177, (1)–(4)](../literature/pdf/Coh06.pdf#page=200).
The following direct argument allows noncommuting domain coefficients and hence arbitrary tensor powers.
Both the presentation and its normal words also make sense over \(\mathbb Z\).

Reduce each \(a_{i2}b_{2j}\) to \(\delta_{ij}-a_{i1}b_{1j}\).
Every step decreases either length or, at equal length, the number of forbidden pairs, since replacement by \(a_{i1}b_{1j}\) creates no new such pair even at the boundary.
Two occurrences in one word are disjoint, and the two replacements commute if applied to these original occurrences.
Induction on the decreasing pair of integers therefore gives a unique reduced linear combination, independent of the first occurrence chosen.
The linear reduction sends every relation multiplied by words on the left and right to zero, and fixes the words without forbidden pairs.
Thus those words form a basis.
In particular \(BA\ne I_2\), and \(A,B\mapsto I_2\) gives an augmentation.

Let \(D\) be any associative unital \(k\)-algebra without zero divisors, with \(D\ne0\).
Use the same normal words with coefficients on the left in \(D\) for \(D\otimes_k R_k\).
For two nonzero elements of maximum word lengths \(m,n\), their product has maximum length \(m+n\).
If one length is zero, this follows by multiplying its nonzero coefficient against a nonzero leading coefficient of the other element.
Otherwise fix a prefix \(P\) of length \(m-1\) and a suffix \(Q\) of length \(n-1\) from a pair of nonzero leading words.
Let \(x_s,y_t\) denote the coefficients of words \(Ps,tQ\) respectively, indexed by single letters and set to zero for words absent from the normal expressions.
The pairs \((s,t)\) with \(x_s y_t\ne0\) form a nonempty Cartesian product because \(D\) has no zero divisors.
At length \(m+n\) only the pair at the join can require reduction.
Every surviving word has the same \(P,Q\), so no other prefix or suffix can interfere.
Vanishing of this whole component would require that all nonzero pairs be of the forms
\[
                   (a_{i1},b_{1j}),\qquad (a_{i2},b_{2j}),
\]
with equal coefficients within each displayed pair of possibilities for fixed \(i,j\).
Indeed the replacement at unchanged length subtracts the coefficient of the second possibility from the first and changes no other coefficient.
A nonzero coefficient would force both possibilities and hence also the unmatched pair \((a_{i1},b_{2j})\), a contradiction.

Inducting from \(D=k\), every algebraic tensor power \(R_k^{\otimes r}\) is a domain and its only units are scalars, by addition of the maximum lengths.
These conclusions apply after every extension of the field since the presentation and the normal words are unchanged.
The failure of direct finiteness of the two by two matrix ring survives every power by the inclusion of the first factor.

### A quotient generated by units

Use a central Laurent variable \(t\) and put \(X=A-I_2,\ Y=B-I_2\).
Inside \(R_{\mathbb Z}((t))^\times\) take the group \(U\) generated by \(t\) and
\[
                  u_{ij}=1+t X_{ij},\qquad v_{ij}=1+t Y_{ij}.
\]
The inverses of these series are their formal geometric expansions.
Every element has a unique expression \(t^a g\) with \(a\in\mathbb Z\) and \(g\) a group element of constant term \(1\) in \(1+tR_{\mathbb Z}[[t]]\).
Indeed all generators except the central \(t\) and its inverse have that form, and the least Laurent exponent detects \(a\).
The additive group of \(R_{\mathbb Z}\) has a translation-invariant total order by the lexicographic comparison of its integer coefficients in a fixed enumeration of the normal words.
On the group of the \(g\)'s compare two different series at their first differing coefficient in that order.
Multiplication on either side by a series with constant term \(1\) leaves the first nonzero coefficient of their difference unchanged.
Ordering first by \(a\) and then by this comparison gives a bi-invariant total order on \(U\).

Coefficient reduction induces a homomorphism
\[
                   k[U]\longrightarrow R_k((t))
\]
for every field \(k\).
Let \(S_k\) be its image.
It contains \(R_k\) by subtracting \(1\) from each displayed generator and multiplying by \(t^{-1}\).
Thus \(M_2(S_k)\) is not directly finite.
The augmentation of \(R_k\) above sends \(S_k\) into \(k[t,t^{-1}]\) because \(X,Y\) map to zero.
Evaluation at \(t=1\) there gives an augmentation of \(S_k\).

The tensor product \(D\otimes_k R_k((t))\) embeds in \((D\otimes_k R_k)((t))\) for any \(k\)-algebra \(D\).
To check injectivity write a finite tensor sum with linearly independent first components and compare coefficients of every Laurent exponent.
Iterating with separate variables gives an embedding of \(S_k^{\otimes r}\) into the iterated Laurent series ring over \(R_k^{\otimes r}\).
Indeed the same coefficient argument applies to a Laurent series in either tensor coordinate and a coefficientwise inclusion induces an inclusion of Laurent series rings.
The latter ring has no zero divisors by multiplying the two initial coefficients at each step.
Thus the domain assertion survives in all powers even for an augmented algebra generated by a group of units.

The quotient map has an explicit nonzero kernel.
In \(k[U]\) use the group elements \(u_{ij},v_{ij},t\) as basis elements and put
\[
       w_{ij}=t(u_{ij}-1+v_{ij}-1)
                   +\sum_{s=1}^2 (u_{is}-1)(v_{sj}-1).
\]
The image is \(t^2(X+Y+XY)_{ij}=0\).
The terms of exponent \(a=1\) include the distinct basis elements \(tu_{ij},tv_{ij}\), each with coefficient \(1\), whereas the product terms have exponent \(a=0\).
Distinctness follows from their first nonconstant coefficients over \(\mathbb Z\).
Hence \(w_{ij}\ne0\) in every characteristic.
This shows exactly where group-basis information is lost.
Neither this quotient nor the universal algebra settles stable finiteness of a diffuse group algebra.

## Stable finiteness via representations differing by finite rank

The following sufficient condition for stable finiteness uses the ordered product in [C701, (6)–(7)](../claims/Yin_C_A0701_v1.md#removing-the-proper-subsets).
The representations here need not be permutation representations, and the extension need not be split.

Let \(k\) be a field and \(q:W\rightarrow G\) a group homomorphism such that \(k[G]\) is stably finite.
Suppose there is a family of pairs of representations on \(k\)-vector spaces \(V_j\),
\[
             \varphi_j:W\rightarrow\mathrm{GL}_k(V_j),\qquad
             \psi_j:G\rightarrow\mathrm{GL}_k(V_j),
\]
such that \(\varphi_j(w)-\psi_j(q(w))\) has finite rank for every \(j,w\) and
\[
             \ker q\cap\bigcap_j\ker\varphi_j=\{1\}.                 \tag{3}
\]
Then \(k[W]\) is stably finite.
For each \(r\ge1\) the same result holds on the \(r\)-th powers, assuming stable finiteness of \(k[G^r]\).
Indeed take \(q^r\) and use direct sums of \(r\) representations on the separate coordinates.
If \(q\) has a group section the converse is immediate by inclusion.

### Matrix argument

Let \(A,B\in M_n(k[W])\) satisfy \(AB=I_n\).
For a finite ordered list of pairs, allowing repetitions, relabel the pairs by \(S=\{1,\ldots,d\}\).
Write \(R_j=\operatorname{End}_k(V_j)\) and \(J_j\) for its ideal of finite-rank maps.
Use the algebraic tensor product
\[
                    R=\left(\bigotimes_{j\in S}R_j\right)\otimes_k k[G].
\]
For \(T\subseteq S\) let \(\Phi_T:k[W]\rightarrow R\) be the ring homomorphism taking a group element \(w\) to
\[
                    \left(\bigotimes_{j\in S}\theta_{j,T}(w)\right)\otimes q(w),
       \qquad
       \theta_{j,T}(w)=
       \begin{cases}
         \varphi_j(w)&j\in T,\\
         \psi_j(q(w))&j\notin T .
       \end{cases}
\]
Denote its values on \(A,B\) by \(A_T,B_T\).
We prove \(B_S A_S=I_n\) by induction on the list length, starting with the map to \(k[G]\) at length zero.
For every proper \(T\), apply the induction hypothesis to the sublist \(T\), then insert the remaining factors by the ring homomorphism
\[
              g\longmapsto
               \left(\bigotimes_{j\notin T}\psi_j(g)\right)\otimes g
\]
on the last factor \(k[G]\) and reorder tensor factors.
Thus \(A_T\) is invertible with inverse \(B_T\).

Order the subsets by increasing cardinality, breaking ties arbitrarily once and for all, and define
\[
      P_T=\prod_{U\subsetneq T}^{\longrightarrow} F_U,\qquad
      F_T=P_T^{-1} A_T.
\]
Every \(P_T\) is invertible, by recursive use of the inverses for proper subsets.
For each \(j\in S\) reduce in tensor coordinate \(j\) modulo \(J_j\), leaving all the other factors unchanged.
Under this map \(A_T\) and \(A_{T\setminus\{j\}}\) have equal images by finite rank of the difference of the two representations.
For \(j\in T\), the image of \(F_T\) is \(I_n\).
Indeed, inducting on \(|T|\), the factors in \(P_T\) indexed by subsets containing \(j\) become identities.
The remaining product in its original order equals \(P_{T\setminus\{j\}} F_{T\setminus\{j\}}=A_{T\setminus\{j\}}\) before reduction.
In particular
\[
            F_S-I_n\in M_n\left(\left(\bigotimes_{j\in S}J_j\right)
                                                 \otimes_k k[G]\right).      \tag{4}
\]
Here the intersection of the coordinate kernels is the displayed tensor product of ideals, as is seen by choosing vector space complements to \(J_j\) in \(R_j\).

In each coordinate \(j\) choose a finite-rank projection \(e_j\in R_j\) which fixes on both sides every \(J_j\)-factor in a fixed finite expansion of (4).
To do so, take a finite-dimensional subspace containing all their images and a complement to the intersection of their kernels, which has finite codimension.
Project onto this finite-dimensional subspace along a complement contained in the common kernel.
We may discard zero representation spaces in the hypotheses.
For nonzero spaces choose the projections nonzero by enlarging their images if necessary.
With \(e=(\bigotimes_j e_j)\otimes 1\) and \(E=eI_n\), we have \(F_S=I_n-E+E F_S E\).
The corner \(E M_n(R)E\) is a finite matrix ring over \(k[G]\) since \(e_j R_j e_j\) is the endomorphism ring of a finite-dimensional vector space.
Now \(F_S\) has right inverse \(B_S P_S\), whose compression gives a right inverse of \(E F_S E\) in that corner.
Stable finiteness makes the compressed inverse two-sided.
Consequently \(F_S\) is invertible in \(M_n(R)\), so \(A_S=P_S F_S\) is invertible too.
This proves the induction.

### Separating coefficients

The maps with \(T=S\), ranging over all lists including the empty list, have joint kernel zero.
For a nonzero finite group-algebra sum choose a nonzero coefficient at \(w_0\) and first select the \(q(w_0)\) coefficient in the last tensor coordinate.
In the resulting finite fiber, for each other \(w\) choose one representation with \(\varphi_j(w_0)\ne\varphi_j(w)\), possible by (3).
A linear functional \(f_w:R_j\rightarrow k\) distinguishes these two matrices.
The function on the fiber
\[
       x\longmapsto
       \prod_{w\ne w_0}
       \frac{f_w(\varphi_j(x))-f_w(\varphi_j(w))}
            {f_w(\varphi_j(w_0))-f_w(\varphi_j(w))}
\]
uses the chosen \(j=j(w)\) separately in each factor.
It equals the indicator of \(w_0\).
Its expansion is a linear combination of tensor tests on sublists, the constant term using the empty list.
If every map annihilated the group-algebra sum, so would this indicator, contradicting the chosen nonzero coefficient.
Applying separation entrywise to \(BA-I_n\) proves stable finiteness.

### Consequences and limits

For any action of \(G\) on any set \(X\) take \(W=\operatorname{Sym}_{\mathrm{fin}}(X)\rtimes G\), with finite-support permutations and the conjugation action.
Use the permutation representation of \(G\) on \(k^{(X)}\) and let \((a,g)\) act by the product of the permutation matrices of \(a\) and \(g\).
The difference has finite rank, and the representation is faithful on the kernel.
This works for every field, including every prime field, and preserves \(\mathrm{SF}_+^\infty\) in both directions.
Likewise, for any action of \(G\) on a \(k\)-space \(V\) one may take any normalized subgroup of \(\mathrm{GL}_k(V)\) whose elements differ from the identity by finite-rank maps, with the conjugation action.
This last application is over the specified field \(k\).
One cannot change the coefficient characteristic without a new representation or an independent argument.

The proof does not identify a rank on \(k[G]\) with any prescribed values on subgroups.
The known diffuseness of the triangle group does not supply the pairs (3).

## Filtered ideals and the size of the tests

In the preceding representation criterion one may replace each endomorphism algebra by a unital \(k\)-algebra \(R_j\), its finite-rank ideal by a two-sided ideal \(J_j\), and the two linear groups by \(R_j^\times\).
Require the two group homomorphisms to differ in \(J_j\) on every \(w\).
Retain (3).
A sufficient hypothesis on each ideal is the following local condition.

For any finite-dimensional subspace \(D\subseteq J_j\) there is a \(k\)-linear injection
\[
           \lambda:D+D^2\longrightarrow M_l(k)
         \quad\text{with}\quad
           \lambda(xy)=\lambda(x)\lambda(y)\qquad(x,y\in D),        \tag{5}
\]
where \(D^2\) is the linear span of those products.
The size \(l\) may depend on \(D\), and the ideal need not have an identity.
No action of \(G\) on this finite matrix algebra is required.

Indeed the matrix argument through (4) and the coefficient separation work without change.
Write \(F_S=I_n+D_0\) and its right inverse \(B_S P_S=I_n+D_1\).
Both differences have entries in \((\bigotimes_j J_j)\otimes_k k[G]\), the first by (4) and the second by \(D_1=-D_0(I_n+D_1)\).
For each \(j\) use (5) with \(D\) containing all its coordinate factors in fixed finite expansions of the two differences.
Apply the tensor product of these injections and the identity on \(k[G]\) to
\[
                      D_0+D_1+D_0 D_1=0.
\]
The product term maps to the product of the images.
After adding identities the resulting right inverse is in size \(n\prod_j l_j\) over \(k[G]\).
Use stable finiteness there and subtract identities in the reverse equality.
The tensor map remains injective on the necessary coefficient spaces since the base is a field.
It gives \(D_1+D_0+D_1 D_0=0\), as required.
This argument includes the general case of infinitely many changed rows or columns when the differences have the indicated algebraic approximations.

### Examples of (5)

* A finite set in a finite-rank ideal is contained in the finite-dimensional corner constructed after (4).
* Any finite-dimensional algebra, including an algebra without identity, embeds into a matrix ring by left multiplication on its unitization.
  Consequently (5) holds whenever every finite subset lies in a subalgebra with a separating family of homomorphisms into finite-dimensional \(k\)-algebras.
  To see this, intersect finitely many kernels until their intersection with \(D+D^2\) is zero, decreasing its dimension at each step.
  The product of these finitely many homomorphisms has the desired restriction.
* In particular it suffices to have a descending filtration by ideals of finite codimension with intersection zero, in the chosen subalgebra or in the entire ideal \(J_j\).
  The filtration need not be invariant under either group action.
  The same argument applies to a separating family of finite-dimensional subquotients of a filtered module whenever the subalgebra acts on all the selected subquotients.
  Detection is essential if only successive quotients are used, since a nonzero operator can take every filtration term into the next.
* For example, on \(k[[t]]\) any algebra of operators preserving all \(t^m k[[t]]\) (\(m\ge1\)) satisfies (5) by the quotients modulo these subspaces.
  Multiplication by \(t\) has infinite rank and induces zero on all successive one-dimensional quotients.
  The longer truncations do detect it.
  A different example is the algebra of block diagonal operators on a direct sum of finite-dimensional spaces, taking the entire algebra as its own ideal.
  Individual block sizes may be unbounded.

### Coefficients and comparison with earlier results

For a field extension \(K/k\), stable finiteness of \(k[G]\) implies stable finiteness of \(K[G]\).
A failure over \(K\) uses only finitely many coefficients and the inverse of one nonzero scalar coefficient of a defect entry.
Quotient the \(k\)-subalgebra they generate by a maximal ideal.
The field quotient is a finite extension of \(k\) by [the finite-type field lemma](../audits/literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras).
The chosen coefficient survives because its inverse was included.
The regular matrices of that finite extension over \(k\) contradict stable finiteness, exactly as in [C587](../claims/Yin_C_A0587_v1.md#the-bordered-test-and-stable-finiteness).
Thus one can work with representation pairs over a common extension field of the same characteristic and descend the conclusion by inclusion.
For \(\mathrm{SF}_+^\infty\) the criterion must apply separately at every prime, but the representations may depend on the prime.
The estimate of matrix size above explains why this argument uses stable finiteness.
Even for a trivial action on a finite set the ambient permutation group contains every given finite group after enlarging that set.
Requiring direct finiteness of \(k[G\times F]\) for all finite groups \(F\) is already equivalent to stable finiteness of \(k[G]\) by [Dykema and Juschenko, Theorem 2.2](../audits/literature/DJ15/readme.md#unaudited-discovery-overview).

The [analytical comparison of C505](../claims/Yin_C_A0505_v1.md#statement) concerns rank closures inside complex affiliated rings for abelian lamps.
The [group criterion of C701](../claims/Yin_C_A0701_v1.md#statement) assumes deletion maps on a group generated by subgroups at sites and uses the rings of finite sets of sites and their pointwise stabilizers.
Here the deletion takes place in representations, and the argument with tensor coefficients uses vector spaces over a field.
For example the finite-support permutations on an infinite set cannot be treated by simply deleting the transpositions involving an unwanted point while retaining all those on two wanted points.
The transpositions \((a\,c)\) and \((b\,c)\) generate \((a\,b)\) when \(a,b,c\) are distinct.
The [twisted convolution ring of Phung](../audits/literature/Phu24/readme.md#unaudited-discovery-overview) and its [fixed-size comparison in C701](../claims/Yin_C_A0701_v1.md#the-case-of-a-finite-perturbation-of-convolution) concern a uniform rule changed on finitely many sites, with finite matrix support of the changes.
They do not require tensor powers of group representations to separate group-algebra coefficients.

### A limitation on new examples

Suppose \(q:W\rightarrow G\) is any homomorphism.
Consider a factorization over a field group algebra of \(W\) of a block diagonal matrix with blocks \(I+Z_i\), of width strictly less than the size.
Assume the terms of \(Z_i\) lie in \(H_i\le W\) with strictly negative values under a homomorphism \(\chi_i:H_i\rightarrow\mathbb Z\).
If every \(\chi_i\) vanishes on \(H_i\cap\ker q\), then applying \(q\) to both factors gives the same kind of factorization over \(G\).
Indeed \(\chi_i\) descends to \(q(H_i)\), so any surviving nonconstant term still has strictly negative degree and cannot cancel the identity.
This always applies if \(\ker q\) is torsion.
Thus the finite-support permutation extension alone cannot produce this obstruction from a group on which the comparison holds.
This observation does not address factorizations through projections whose traces change under \(q\).

## Integer perturbations and arbitrary coefficient rings

Here is a variant allowing an arbitrary associative unital coefficient ring \(R\).
Assume \(R[G]\) is stably finite and take \(\varphi_j,\psi_j\) acting instead by automorphisms of free abelian groups \(\mathbb Z^{(X_j)}\), possibly of infinite rank.
Their matrices are column finite.
Suppose \(\varphi_j(w)-\psi_j(q(w))\) has only finitely many nonzero rows for every \(w\).
Assume the joint separation condition (3) on the integer representations.
Then \(R[W]\) is stably finite.
In particular this applies to finite-support permutations and to any group of automorphisms of a free abelian group differing from the identity on only finitely many output rows, acted on by conjugation through a normalizing representation of \(G\).
In the latter case use the product representation on the semidirect product and its comparison with the action of \(G\).
The number of changed rows may depend on the automorphism, and infinitely many columns can change.

For a list \(S\) use the same formula for \(\Phi_T\), now with the tensor product of the integer operators acting on the free abelian group on \(\prod_{j\in S}X_j\), and with entries multiplied by the last group label in \(R[G]\).
The maps extend to \(R[W]\) by sending coefficients to scalar matrices since group labels and integers commute with coefficients.
Use column-finite matrices over \(R[G]\), with \(n\) copies of the displayed basis for the test of size \(n\).
The insertion of missing \(\psi_j\)'s still works for the finite expressions at hand.
In a fixed row and column of the smaller operator, the zero coefficient at a given group label \(g\) stays zero after tensoring that coefficient with the fixed matrices \(\psi_j(g)\).
Thus the induction proving invertibility for every proper \(T\) is valid.

Each \(F_T\) is a finite expression in the matrices \(A_U,B_U\) with \(U\subseteq T\).
Indeed the inverse of each proper \(F_U\) is \(B_U P_U\).
Replace \(\varphi_j\) by \(\psi_j q\) throughout these expressions for one \(j\in S\).
For the modified representations \(A_T\) equals \(A_{T\setminus\{j\}}\), and \(F_S\) becomes the identity by the same ordered product calculation as for (4).
The difference between the original and modified \(F_S\) has rows supported in a finite set in coordinate \(j\).
To verify this, expand into finitely many products on the separate integer tensor coordinates.
In coordinate \(j\), telescope each difference of products.
Each resulting product contains a factor with finitely many nonzero rows, a property preserved on both sides by multiplication by column-finite matrices.
On the left this uses that each of finitely many columns has finite support.
It follows for all \(j\) that \(F_S-I_n\) is supported on only finitely many rows in total.
After ordering the finite set of rows first, the operator has the form
\[
                        \begin{pmatrix} C & D\\0&I\end{pmatrix}
\]
with \(C\) finite square over \(R[G]\).
The bottom row of its right inverse must be \((0,I)\), so \(C\) has a right inverse and hence an inverse.
The displayed operator is invertible by the triangular formula, giving the induction step without requiring finite support of the columns of the difference taken together.

### Coefficients with additive torsion

Put \(D=I_n-BA\), an idempotent.
By the induction, for an entry \(\sum_w c_w w\) of \(D\) and a fixed \(g\in G\),
\[
             \sum_{q(w)=g} c_w f(w)=0                              \tag{6}
\]
for every integer polynomial \(f\) in individual entries of the matrices \(\varphi_j(w)\).
Indeed a monomial is a matrix entry of a tensor product from a list with repetitions.
The constant term uses the empty list.
On the finite support over \(g\), for each \(w\ne w_0\) choose a matrix entry distinguishing \(w\) and \(w_0\) by (3) and subtract its value at \(w\).
Their product is nonzero at \(w_0\) and vanishes on all the other elements of the support over \(g\).
Thus (6) makes \(c_{w_0}\) an additive torsion element.

Choose a positive integer \(M\) annihilating the finitely many coefficients of \(D\).
For \(p^a\) exactly dividing \(M\), choose an integer \(e_p\) equal to \(1\) modulo \(p^a\) and \(0\) modulo \(M/p^a\).
Then \(D_p=e_p D\) is idempotent since \(M\mid e_p^2-e_p\).
We have \(p^aD_p=0\) and \(D=\sum_{p\mid M} D_p\), and (6) holds for each \(D_p\).

Fix \(p\) and set
\[
         K_s=\{h\in\ker q:\varphi_j(h)\equiv I\bmod p^s
                                  \ \text{for all }j\}\quad(s\ge1).
\]
These are normal subgroups of \(W\) with trivial intersection.
The image of \(D_p\) in \(R[W/K_1]\) is zero.
To prove this fix an entry and a fiber as in (6).
For each other \(K_1\)-coset represented in the fiber support, choose a matrix entry distinguishing it modulo \(p\) from a chosen coset.
The values are constant modulo \(p\) on each coset.
Multiply the differences from the corresponding values at representatives of the other cosets.
The resulting polynomial is a unit modulo \(p\) on the chosen coset and vanishes modulo \(p\) on the others.
Raise it to a multiple of the order of the finite unit group modulo \(p^a\) that is at least \(a\).
This gives the indicator of the chosen coset modulo \(p^a\), so (6) implies the assertion.

### Passing through the congruence layers

Each \(K_s/K_{s+1}\) is an elementary abelian \(p\)-group, possibly of infinite dimension.
Indeed the entries of \((\varphi_j(h)-I)/p^s\) modulo \(p\), over all \(j\), are additive on \(K_s\) by matrix multiplication and their common kernel is \(K_{s+1}\).
Products of these column-finite matrices use finite sums in each entry.

Let \(N\) be any normal elementary abelian \(p\)-subgroup of a group \(L\).
An idempotent matrix \(P\) over \(R[L]\) with \(p^aP=0\) and zero image over \(R[L/N]\) must vanish.
Choose representatives for the cosets \(N x\) and write each entry in those coordinates.
All its coefficients in \(R[N]\) have augmentation zero and are killed by \(p^a\).
They are sums of \(c(h-1)\) with \(h\in N,\ p^a c=0\), by subtracting the coefficient sum at the identity.
Since \(P=P^b\) for every \(b\ge1\), each coset coefficient also has an expression as a sum of
\[
                  c'(h_1-1)\cdots(h_b-1)h',\qquad
                   h_i,h'\in N,\qquad p^a c'=0 .
\]
For this expression move all coset representatives to the right, using normality, and keep the \(R\)-coefficients in their product order.

Fix a finite-dimensional subgroup \(N_0\) containing the support of the coset coefficient in its original expression.
Retract \(N\) linearly onto \(N_0\), applying the resulting group-algebra map only to that coefficient identity in \(R[N]\).
The left side is unchanged.
For \(u=\dim_{\mathbb F_p}N_0\) the augmentation ideal of \(\mathbb F_p[N_0]\) has power \(l=u(p-1)+1\) equal to zero.
Indeed it is generated by \(u\) commuting differences of basis elements from \(1\), each of \(p\)-th power zero, also a special case of [C660](../claims/Yin_C_A0660_v1.md#filtered-regular-matrices).
Consequently every product of \(al\) differences in \(\mathbb Z[N_0]\) belongs to \(p^a\mathbb Z[N_0]\), by grouping consecutive strings of length \(l\).
Taking \(b=al\) therefore kills the right side.
All original coset coefficients vanish, proving the idempotent assertion.

Apply this with \(L=W/K_{s+1}\), \(N=K_s/K_{s+1}\) and \(P\) the image of \(D_p\).
Induction from \(K_1\) proves vanishing in all the quotients.
Since the intersection is trivial, one quotient separates all elements of the finite support, so \(D_p=0\).
This holds for every prime divisor of \(M\), giving \(D=0\).
The proof uses no residual finiteness of an infinite congruence subgroup.
Direct sums again give the assertion on every \(W^r\) assuming stable finiteness of \(R[G^r]\).

## A test on the initial incidence group

Apply the perturbation criterion instead to the finite subgroup comparison in [C644, part 1](../claims/Yin_C_A0644_v1.md#statement).
Keep its given presentation \(N\), prime \(p\), cyclic groups \(L_f\) of order \(\ell\ne p\), line generators \(g_f\), weights \(w_f\ge0\) and threshold \(\beta>0\).
Here \(\beta\) is the threshold of C644, unrelated to the width in (1).
The implication used is that an image in which the sum of weights of the killed lines is strictly less than \(\beta\) fails both \(D\) and \(\mathrm{EF}_p\).

Fix a map \(q:N\rightarrow G\) into a group with \(\mathrm{SF}_+^\infty\), and let \(Z_q=\{f:q(g_f)=1\}\).
For each \(f\in Z_q\) ask whether there are a permutation action \(\psi\) of \(G\) on a set \(X\) and a permutation action \(\varphi\) of \(N\) on the same set such that
\[
           \varphi(x)\psi(q(x))^{-1}\in\operatorname{Sym}_{\mathrm{fin}}(X)
              \quad(x\in N),\qquad \varphi(g_f)\ne1.                \tag{7}
\]
Let \(T\) consist of all lines satisfying this test.
For the same question with integer matrices as above, let \(T_{\mathbb Z}\) use the condition that each difference has finitely many nonzero rows and that the matrix of \(g_f\) is nonidentity.
Permutation matrices show \(T\subseteq T_{\mathbb Z}\).

If
\[
                        \sum_{f\in Z_q\setminus T_{\mathbb Z}}w_f<\beta,       \tag{8}
\]
there is a group with \(\mathrm{SF}_+^\infty\) failing both \(D\) and \(\mathrm{EF}_p\).
Indeed choose one pair for each successful line, a finite family.
Use the joint image \(W\) of \(N\) under \(q\) and all the chosen \(\varphi\)'s.
The maps descend to \(W\) and satisfy (3) there by definition.
The integer perturbation result applies with every prime field to all powers of \(W\).
The lines killed in \(W\) are exactly \(Z_q\setminus T_{\mathbb Z}\), proving the claim by C644.
One may use \(T\) alone in (8) if it already suffices.
There is no requirement that the actions for different lines be the same.
This is a conditional test proposed for groups where a quotient kills enough lines to evade [C652](../claims/Yin_C_A0652_v1.md#statement).

### Finite tests for a given permutation action

Take the generators of the line presentation, writing \(s\) for one of them.
For a fixed \(\psi\), put \(P_s=\psi(q(s))\) and choose finite-support permutations \(c_s\).
Set \(\varphi(s)=c_sP_s\), and for inverse letters put \(c_{s^{-1}}=P_s^{-1}c_s^{-1}P_s\).
For a relator \(s_1\cdots s_m\), set \(u_j=q(s_1\cdots s_{j-1})\).
The exact test is
\[
                     \prod_{j=1}^m \psi(u_j)c_{s_j}\psi(u_j)^{-1}=1             \tag{9}
\]
in the indicated order, since the final permutation of the whole relator under \(\psi q\) is the identity.
Use also \(c_{g_f}\ne1\) for the desired collapsed generator, including it in the finite presentation if necessary.
Each product test is finite because the supports are the translates by \(u_j\) of the respective finite supports.
In particular, for a prescribed common finite set containing the supports of the \(c_s\) for positive letters there are finitely many assignments and finitely many equations.
This does not bound the necessary size of that set.

There is a linear special case for each \(G\)-set \(X\).
Take the action on \(X\times\mathbb F_\ell\) and replace \(P_s\) by its product with the trivial action on the field factor.
Let \(c_s\) add a finitely supported function \(b_s\in\mathbb F_\ell^{(X)}\) to the second coordinate.
Then \(b_{s^{-1}}=-q(s)^{-1}b_s\) and (9) is exactly
\[
                           \sum_j u_j b_{s_j}=0 .
\]
Thus on any fixed finite support one can decide whether \(b_{g_f}\ne0\) is possible by linear algebra.
If \(x\) centralizes \(g_f\), the cocycle identity for \(xg_f=g_fx\) forces \(b_{g_f}\) to be fixed by \(q(x)\), since \(q(g_f)=1\).
Consequently this test cannot work on an action with all \(q(C_N(g_f))\)-orbits infinite.

### Two exclusions for permutation actions

First suppose that for every finite \(Y\subset X\) and finite \(U\subset G\) there is a finite \(G\)-set with an injection of \(Y\cup UY\) intertwining \(y\mapsto uy\) for \(y\in Y,\ u\in U\).
For one solution of (9) use the common support as \(Y\) and in \(U\) include the prefixes in (9) and the extra right factors \(q(s)^{-1}\) in those prefixes for inverse letters.
Transport each \(c_s\) to the injected set, extending by the identity elsewhere.
Every conjugated permutation still has precisely the transported support and the transported values there, so all products (9) remain identities.
The chosen \(g_f\) survives in a finite permutation representation of \(N\).

Second, if \(N\) has [property FW in the sense used in C531](../claims/Yin_C_A0531_v1.md#property-fw-and-torsion), every solution of (7) likewise detects \(g_f\) in a finite quotient.
On \(X\times X\) take the action \((\varphi,\psi q)\).
The diagonal is commensurated by (7), so some invariant subset \(Y\) differs from it in a finite set.
The second coordinates for which the fiber of \(Y\) is a singleton form a cofinite invariant subset for \(\psi q\).
The set of their corresponding first coordinates is cofinite and invariant under \(\varphi\).
Every element of \(\ker q\) fixes this latter set pointwise since it preserves each of the singleton fibers.
The finite complement therefore detects every such element that \(\varphi\) detects.

In either exclusion, if all the detected lines are visible in finite quotients and \(G\) has \(D(G)\), (8) with \(T\) is impossible.
Indeed take the product \(F\) of finitely many detecting finite quotients of \(N\).
Then \(G\times F\) satisfies \(D\) by the finite regular representation on the \(F\)-coordinate, with its matrix trace divided by \(|F|\).
The joint map to \(G\times F\) kills at most the lines of \(Z_q\setminus T\), contradicting C644 if their weight is below \(\beta\).
We have not established property FW for an arbitrary incidence presentation, or constructed data satisfying (8).

## Integer functions testing a collapsed line

There is a description of \(T_{\mathbb Z}\) by finite lists of equations on integer functions on the quotient.
Replace \(G\) by \(q(N)\) for this description, so it is countable.
This does not change \(T_{\mathbb Z}\).
Restriction of \(\psi\) to \(q(N)\) gives one direction.
Conversely, from a representation of \(q(N)\) on a free abelian group \(V\), choose representatives \(t_c\) for the left cosets \(c\in G/q(N)\), using \(1\) on the identity coset.
Let \(g\in G\) carry copy \(c\) of \(V\) in the direct sum to copy \(gc\) by \(\psi(t_{gc}^{-1}g t_c)\).
The representatives cancel in products, defining a representation of \(G\).
On restriction along \(q\), the identity coset and its complement are invariant.
Replace the action on that one copy by \(\varphi\), retaining the action elsewhere.
All the changed rows lie in the identity copy, proving the converse.
Use a finite presentation on letters \(s\) including \(g_f\) and a formal inverse for each generator.
Use positive words for the relators and include both inverse relations for each pair.

Fix \(f\in Z_q\).
The following condition is equivalent to \(f\in T_{\mathbb Z}\) for this target.
Choose a positive integer \(d\), integer \(d\) by \(d\) matrices \(D_s\) and an arbitrary function \(K:G\rightarrow M_d(\mathbb Z)\).
For a relator \(r=s_1\cdots s_m\) let \(u_j=q(s_1\cdots s_{j-1})\) as in (9).
Define an \(m\) by \(m\) array of \(d\) by \(d\) blocks \(C_{ij}\) by expanding over all increasing nonempty subsequences of positions.
More precisely, for \(i=i_1<\cdots<i_l=j\) add to \(C_{ij}\) the term
\[
           D_{s_{i_1}} K(u_{i_1}^{-1}u_{i_2})D_{s_{i_2}}\cdots
                        K(u_{i_{l-1}}^{-1}u_{i_l})D_{s_{i_l}}.
\]
Use \(D_{s_i}\) for the singleton and zero for \(i>j\).
Require
\[
 \begin{aligned}
       \sum_{i,j=1}^m K(xu_i) C_{ij} K(u_j^{-1}y)&=0
                       &&(x,y\in G,\ \text{every relator}),\\
       K(1)D_{g_f}K(1)&\ne0 . &&
 \end{aligned}                                                       \tag{10}
\]

To prove necessity let \(V\) be the free abelian group of a given pair of representations.
Factoring the finitely many finite-row differences gives
\[
          \varphi(s)=(I+A D_s B)\psi(q(s)),\qquad
          A:\mathbb Z^d\rightarrow V,\quad B:V\rightarrow\mathbb Z^d .
\]
Indeed factor each \(\varphi(s)\psi(q(s))^{-1}-I\) through the free group on its nonzero rows and use the direct sum of those groups with the appropriate block selectors \(D_s\).
Include also an extra column of \(A\) and an extra row of \(B\) testing a nonzero entry of \(\varphi(g_f)-I\), extending the \(D_s\) by zeros.
Put \(K(g)=B\psi(g)A\).
Multiplying along a relator and using \(q(r)=1\) gives
\[
                    \varphi(r)-I=
                 \sum_{i,j}\psi(u_i)A C_{ij} B\psi(u_j^{-1}).           \tag{11}
\]
Indeed in each nonconstant term of the expansion the intermediate factors are \(B\psi(u_i^{-1}u_j)A\) for successive selected positions \(i,j\).
Multiplication on the left by \(B\psi(x)\) and on the right by \(\psi(y)A\) now gives the first line of (10).
The extra row and column give the second.

Conversely, let \(V\) be the additive subgroup of \((\mathbb Z^d)^G\) generated by all right translates of the columns of \(K\).
Let \((\psi(g)v)(x)=v(xg)\), \((A c)(x)=K(x)c\), and \(Bv=v(1)\).
These give \(B\psi(g)A=K(g)\).
The group \(V\) is countable and free abelian.
For the latter fact see the statement on countable subgroups in [Blass and Irwin, §1, first page](../literature/pdf/BI01--author.pdf#page=1).
Here is a direct proof.
Enumerate the generators and intersect \(V\) with the rational span of the first \(n\) in the vector space of all functions \(G\rightarrow\mathbb Q^d\).
Each intersection embeds in a finite product of copies of \(\mathbb Z\) by choosing finitely many coordinate evaluations that separate this finite-dimensional span.
It is therefore finitely generated free abelian, by successively projecting onto single coordinates and splitting off a generator of every nonzero image in \(\mathbb Z\).
Consecutive intersections have quotient embedding in a rational space of dimension at most one.
It is finitely generated and hence zero or infinite cyclic by clearing denominators.
Consequently these inclusions split, and their union is free.

Use the displayed formula for \(\varphi(s)\) as a definition of endomorphisms of \(V\).
By (10) the right side of (11) vanishes after testing on all generators \(\psi(y)A c\) and evaluating all coordinates \(B\psi(x)\).
These tests separate the elements of \(V\), so all relators hold.
In particular the two inverse relations ensure that the endomorphisms are automorphisms.
Each generator difference has image in the finitely generated image of \(A\) and therefore has only finitely many nonzero rows in a free basis.
The condition persists under multiplication by the column-finite argument above.
The second line of (10) detects \(g_f\).

### Reduction to systems of linear equations

The discrete choices of \(d,D_s\) and the finitely many \(K(1),K(u_i^{-1}u_j)\) determine the matrices \(C=(C_{ij})\) and the nonvanishing test.
For each relator choose two rational subspaces \(U\) of row vectors and \(V'\) of column vectors of length \(md\) with \(U C V'=0\).
Impose the conditions
\[
 \begin{aligned}
     \text{each row of }[K(xu_1)\ \cdots\ K(xu_m)]&\text{ lies in }U
                                   &&(x\in G),\\
     \text{each column of }[K(u_j^{-1}y)]_{1\le j\le m}&\text{ lies in }V'
                                   &&(y\in G),
 \end{aligned}
\]
where the second matrix is stacked vertically.
These conditions are linear after clearing denominators in defining equations for the subspaces.
They imply (10), and conversely (10) gives such subspaces by taking the spans of all the indicated rows and columns.
Thus this is an exact union of tests with finitely many specified values and finitely many left and right translation equations for integer functions.
The functions need not have finite support.
There is no assertion of a finite decision procedure for the infinite systems.

If \(K\) modulo a prime \(l\) factors through a finite quotient of \(G\) and \(K(1)D_{g_f}K(1)\) remains nonzero modulo \(l\), then \(g_f\) survives in a finite quotient of \(N\).
Indeed run the construction directly with functions over \(\mathbb F_l\) on that finite quotient of \(G\).
The relator equations still hold, and the translates of the columns now span a finite-dimensional vector space over a finite field.
In particular a solution detecting a line invisible in all finite quotients cannot use \(K\) factoring through a finite quotient even modulo one prime avoiding a chosen nonzero entry of the test matrix.

### A closure obstruction for finite group quotients

Suppose that an integer solution of (10) detects \(g_f\) and that every finite quotient of \(N\) kills \(g_f\).
For each prime \(l\) avoiding a chosen nonzero entry of \(K(1)D_{g_f}K(1)\), put \(k=\mathbb F_l\).
Then in the bimodule \(B_0=M_d(k[G])\) with entrywise left and right \(k[G]\)-actions there is a sum \(L_0+R_0\) of a finitely generated left submodule and a finitely generated right submodule for which
\[
        L_0+R_0\ \subsetneq
        \bigcap_{\pi:G\twoheadrightarrow F,\ F\ \mathrm{finite}}
           \big(L_0+R_0+\ker M_d(k[\pi])\big).                        \tag{12}
\]
Here \(B_0\) is free of rank \(d^2\) on each side.

Reduce the solution modulo \(l\) and take the actual spans \(U,V'\) over \(k\) of the row and column vectors in the linear test for each relator.
They still satisfy \(U C V'=0\).
Pair the matrix function with \(B_0\) by evaluating the entry \(K_{ab}(g)\) on the elementary matrix with \(g\) at \((a,b)\).
The equations for the rows at \(x=1\) give finitely many elements of \(B_0\) required to pair to zero, using bases of the annihilators of the row spans.
Their left translates give the equations at every \(x\), so let \(L_0\) be their left span.
The equations for the columns at \(y=1\) similarly generate \(R_0\) on the right.
The given function thus annihilates \(L_0+R_0\).
Let \(E\) be the finite-dimensional span of the elementary matrices recording all the prescribed values at \(1\) and at \(u_i^{-1}u_j\).
Write \(\lambda\) for the restriction of the pairing to \(E\).

Intersect the subspaces on the right of (12) with \(E\).
This family is directed downwards since two finite quotient maps have a common refinement given by their joint image.
By finite dimension their intersection equals one of them, obtained by minimizing dimension.
If the inclusion in (12) were equality, \(\lambda\) would vanish on this minimal subspace.
It would therefore define a linear functional on the image of \(E\) modulo the corresponding \(L_0+R_0+\ker M_d(k[\pi])\).
Extend it to the whole quotient vector space.
The resulting matrix function agrees with every prescribed value, satisfies all the row and column conditions and factors through \(F\).
Since all prescribed intermediate values agree, the \(C_{ij}\) stay fixed, so the resulting function satisfies (10) over \(k\).
This gives the excluded finite quotient detection and proves (12).
The obstruction concerns an additive sum of two one-sided submodules that need not be a two-sided ideal.

### A sufficient variant with rational entries

For obtaining stable finiteness over all prime fields, a further sufficient condition allows rational entries in \(K,D_s\) in (10).
For each prime \(p\) suppose that all entries of
\[
           K(g_0)D_{s_1}K(g_1)\cdots D_{s_b}K(g_b)
                \qquad(b\ge0,\ g_i\in G,\ s_i\text{ letters})         \tag{13}
\]
have \(p\)-adic valuations bounded below by a finite constant depending only on \(p\).
We include zero with valuation \(+\infty\).
The uniformity in \(b\) concerns the action of the perturbed generators on the additive subgroup below.
Bounds on the entries of \(K\) alone have not justified that step.

Take the \(\mathbb Z\)-span \(V\) of the columns of the functions given by (13) with \(g_0\) replaced by \(xg_0\), in the space of \(\mathbb Q^d\)-valued functions of \(x\).
It is invariant under the right translations \(\psi(g)\) and under every \(A D_s B\) defined as in (11), now first using rational vector spaces.
Indeed the latter operator adds the factor \(K(x)D_s\) on the left of the column evaluated at \(1\).
Every column in (13) is a rational linear combination of translates of columns of \(K\).
Therefore the relator tests on those translates still suffice to prove the representation identities.
The automorphisms \(\varphi(s)\) preserve \(V\) in both directions by the inverse letters.
The nonzero test in (10) detects \(g_f\) on \(V\).

For every \(p\), we have \(\bigcap_{a\ge1}p^a V=0\) by evaluating coordinates and using (13).
The difference of the two actions on \(V/pV\) has finite rank for every generator.
Indeed its image lifts into a subgroup of \(V\) of rational rank at most \(d\), by the factorization through \(A\).
A family of elements independent modulo \(pV\) is linearly independent over \(\mathbb Q\), since a rational relation gives a primitive integral relation with some coefficient nonzero modulo \(p\).
The finite-rank property extends to products.

Take a finite collection of these pairs and the joint image \(W\) as in the proof of (8).
Let \(K_a\) denote the kernel of \(q\) on \(W\) intersected with the kernels of all the actions \(\varphi\) on the corresponding \(V/p^aV\).
The finite-rank criterion gives stable finiteness of \(\mathbb F_p[W/K_1]\).
The groups \(K_a/K_{a+1}\) are elementary abelian by the same calculation as for the integer matrices, now using the additive maps
\[
           v\longmapsto p^{-a}(\varphi(h)v-v)\bmod pV
                 \qquad(h\in K_a).
\]
Division here is unique in the torsion-free additive group \(V\), and the maps factor through \(V/pV\).
The intersection of the \(K_a\)'s is trivial.
The idempotent argument for the congruence layers therefore applies over \(\mathbb F_p\) with exponent one for coefficient torsion.
It applies on every power by using \(K_a^r\) on \(W^r\).
This proves the conclusion of (8) if the chosen lines admit (10) and (13) with rational entries, without asserting an integral realization or a result for arbitrary coefficient rings in this variant.

### Scope of the search

On 16 December 2026 UTC the search concerned stable finiteness of group algebras for diffuse, unique-product and left-orderable groups, division embeddings for graphs of groups, and finite-rank perturbations and finitary group extensions.
It used the local claims and source inspections cited above, the public repository discovery result for this round, and external searches with these terms and the references of MD26b.
[MD26b, §§7.2–7.3](../literature/pdf/MD26b.pdf#page=19) distinguishes the Linnell obstruction on \(G_p\) from division-ring nonembeddability after adjoining generators.
[Theorem 2.6 of Fisher, Gardam and Sánchez-Peralta, arXiv:2611.34571v1, p. 5](../literature/pdf/FGS26.pdf#page=5) concerns a graph of locally indicable groups with the prescribed division embeddings on the vertices.
Such a splitting has not been supplied for the triangle group or the indicated subgroups.
The [bounded readings on wreath products](../audits/literature/BFF24/readme.md#unaudited-discovery-overview) and finite changes of a convolution rule concern different objects as explained above.
The search did not supply the required stable finiteness or a failure of it on a power of \(G_p\) or \(P_T\).
The retained calculations separate a sufficient criterion from these remaining applications.
