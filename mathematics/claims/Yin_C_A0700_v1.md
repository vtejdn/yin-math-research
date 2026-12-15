---
author: Yin
---

# Torsion-free hyperlinear nonsofic groups with the determinant bound

On 15 December 2026 UTC a delegated researcher for Yin constructed the lift below for [A0007](../tasks/Yin_T_A0007_v4.md#contract), continuing the investigation of [central extensions](../strategies/Yin_S_A0022.md#scope-after-the-determinant-converse) and [finite unitary models](../strategies/Yin_S_A0038.md#exact-tests-with-joint-finite-image).
It uses the coloring mechanism of [C696](Yin_C_A0696_v1.md#statement) and the finite presentations of [C697](Yin_C_A0697_v1.md#statement).
The main researcher asked for the torsion-free construction, its behavior on halting machines and the consequences for two generators and mixed products.

The involution of the central quotient will be lifted to an element \(z\) of infinite order central in the covering group.
We identify its square with a central generator of a second Kazhdan group.
A new letter commutes with the latter group.
The commutator of the new letter with \(z\) now has infinite order, while [the comparison of C556](Yin_C_A0556_v1.md#statement) still gives a set of positive relative size on which the exponent of two for \(z\) is positive.
The same identification gives an embedding that detects all the new words when the central quotient is sofic.

## Statement

Write \(S(B)\) for the intersection of kernels of all homomorphisms from \(B\) to sofic groups, and \(R_f(B)\) for the corresponding intersection for finite groups.
Use the [definitions of hyperlinearity and \(D\) in A0007](../tasks/Yin_T_A0007_v4.md#upgraded-question).
In particular \(D\) means nonnegativity of the logarithmic Fuglede–Kadison determinant on every square integral group-ring matrix, in left convolution with the canonical trace summed on the diagonal and zeros omitted in the singular integral.

There exists a **two-generator finitely presented torsion-free hyperlinear nonsofic group** with polynomial-time word problem, satisfying \(D\) on every finite direct power and its product with any sofic group.
One can arrange \(S(B)=R_f(B)\) to be a nonempty finite direct product of free groups of countably infinite rank.
Without the two-generator requirement the common kernel can be a single free group of countably infinite rank, and the group can be a quotient of a torsion-free sofic group by an infinite cyclic central subgroup.

More precisely, for an effective enumeration of empty-input Turing machines \(M_i\), one can compute a family of two-generator finite presentations \(B_i=\langle a,b\mid\cdots\rangle\) with the following properties.

1. Every \(B_i\) is torsion-free and hyperlinear.
   One deterministic word algorithm works in polynomial time in the binary length of \(i\) plus the explicit input word length.
   The markings converge effectively to one two-marked torsion-free sofic group in which the word (1) below has infinite order.
2. The fixed word
   \[
                          w=[b^{-1}a b,a],\qquad [g,h]=ghg^{-1}h^{-1}   \tag{1}
   \]
   has infinite order and dies in every finite quotient of each \(B_i\).
   We have
   \[
       M_i\text{ halts}\quad\Longleftrightarrow\quad B_i\text{ is sofic}
          \quad\Longleftrightarrow\quad
             w\text{ survives in a sofic quotient of }B_i .           \tag{2}
   \]
   The finite residual \(R_f(B_i)\) is a nonempty finite direct product of free groups of countably infinite rank.
   It agrees with \(S(B_i)\) at every nonhalting index.
3. Use any members of the family, with repetitions, to form groups by finitely many nonempty finite direct products and operations \(G\mapsto C\wr G\) for finite cyclic or infinite cyclic \(C\).
   Here \(C\wr G=C^{(G)}\rtimes G\) is the restricted wreath product with left translation of sites.
   All resulting groups satisfy \(D\), including after multiplication by any additional sofic group.

In particular neither nonsoficity nor vanishing of the fixed word in every sofic quotient can be recognized by a semidecision even on this family of torsion-free hyperlinear groups with the stated determinant bounds.
For nonhalting indices the groups do not embed in metric ultraproducts of finite unitary subgroups for normalized Hilbert–Schmidt distance, or in the corresponding finite projective unitary ultraproducts.
The determinant conclusion concerns the selected groups and imposes no general permanence assumption on central quotients.

## Argument

### Inputs before the machine is chosen

Use the construction of [C697](Yin_C_A0697_v1.md#the-graph-and-the-scaling), the finite presentation version of C696, on an arbitrary machine \(M_e\).
We specify the required inputs, since the diagonal program below will include new determinant tests.
When the pruned list is empty we record the same flag as there.
Halting precludes that flag.
In every other case we have the following data.

* There is a finitely presented residually finite group \(J=J_e\) and a central line \(Z(Rj)\), \(R=\mathbb Z[1/2]\), with \(Z\) injective.
  Write \(z=Z(j)\), \(z_k=Z(2^{-k}j)\) for \(k\ge0\), so \(z_0=z\).
  Put \(Q=J/\langle z^2\rangle\) and \(\bar Q=J/Z(Rj)\).
  The group \(\bar Q\) is residually finite, and \(J\) has finite images reducing the central line exactly modulo any sufficiently large odd integer.
  These assertions are [the finite vertex and loop calculations](Yin_C_A0697_v1.md#compatibility-on-every-loop).
* The presentations of \(J,Q\) and word algorithms are effective, with a common polynomial exponent and computable constants as in [the word algorithms there](Yin_C_A0697_v1.md#word-algorithms).
  The normal form in \(J\) also tests membership in \(Z(Rj)\) and reads its dyadic parameter with polynomially many bits, by testing that all the other entries vanish.
* In the machine halting case the **whole** \(Q\) is sofic by [the exact coloring implication](Yin_C_A0697_v1.md#exact-colorings-with-integral-columns).
  For all the machines the finite list of Kazhdan subgroups and conjugations used in [the obstruction of C696](Yin_C_A0696_v1.md#a-sofic-image-detecting-the-involution-forces-halting) is present on the cover, in the sense specified below.
  No determinant bound for \(Q\) is needed as an input.

We will also use a normal subgroup \(J_0\) of finite index in \(J\).
Project to the finite images modulo three of \(L=\operatorname{SL}_3(\mathbb Z)\) and \(\Lambda\) from [C586, (6)](Yin_C_A0586_v1.md#the-subgroup-and-its-presentation), with all graph entries, columns, scalings and loop letters sent to \(1\).
The auxiliary edge maps as well as the original ones in C697 preserve these projections.
Let \(J_0\) be the kernel.
Then \(J_0/Z(Rj)\) is torsion-free.
Indeed in the vertex modulo the central line the graph product has torsion-free abelian site groups, with just the last star coordinate deleted.
It is torsion-free by [the site removal argument of C586](Yin_C_A0586_v1.md#the-vertex-group).
The congruence kernels in \(L,\Lambda\) are torsion-free by the same inputs as in C586.
Adjoining the dyadic columns and the cyclic scaling preserves torsion-freeness by successive projections.
In the graph of groups every finite-order element is conjugate into a vertex group by the [tree action used in C586](Yin_C_A0586_v1.md#the-subgroup-and-its-presentation).
Normality of the kernel thus gives the assertion.
In particular \(J_0\) is also torsion-free.

### A second central generator

Use a separate copy
\[
                        \Theta=B(\mathbb Z),\qquad z'=Z_\Theta(1)
\]
of [the Heisenberg group with linear action in C557](Yin_C_A0557_v1.md#heisenberg-groups-with-several-central-coordinates).
To recall, its nilpotent part has integral rows \(u\) of length three, integral columns \(v\) of length three and an integer last coordinate \(c\), with law
\[
      (u,v,c)(u',v',c')=(u+u',v+v',c+c'+uv').
\]
The acting group \(\operatorname{SL}_3(\mathbb Z)\) sends \((u,v,c)\) to \((u\ell^{-1},\ell v,c)\).
The element \(z'\) is the last coordinate generator.
This group is finitely generated and has property (T) by C557, with the [finite presentation of C558](Yin_C_A0558_v1.md#a-finite-presentation-and-the-converse-for-its-quotients).
Matrix and coordinate multiplication give polynomial-time tests of equality and membership in the central line, with the exponent computed in binary.
Indeed the matrices of any subword and their inverses have entries of at most linear bit length in the word length.
The rows and columns are sums of linearly many such vectors, and the last coordinate adds at most quadratically many pairings.
Both \(\Theta\) and \(\Theta/\langle z'\rangle\) are residually finite by reducing the displayed coordinates modulo integers, dropping the last coordinate in the quotient.
Let \(\Theta_0\) be the kernel of reduction modulo three of its linear coordinate.
Then \(\Theta_0/\langle z'\rangle\) is torsion-free since its kernel over the torsion-free linear congruence subgroup is free abelian.

Use the central product
\[
              P=(J\times\Theta)/\langle(z^2,(z')^{-1})\rangle .
                                                                        \tag{3}
\]
The two factors inject because \(z,z'\) have infinite order.
We identify them with their images.
They commute with each other and their intersection is \(\langle z^2\rangle=\langle z'\rangle\).
In particular there is an exact sequence
\[
              1\longrightarrow\Theta\longrightarrow P
                  \xrightarrow{\pi} Q\longrightarrow1 ,
                    \qquad \pi(g h)=g\bmod\langle z^2\rangle
                       \quad(g\in J,\ h\in\Theta).                  \tag{4}
\]
The homomorphism
\[
               P\longrightarrow\bar Q\times(\Theta/\langle z'\rangle)
\]
has kernel \(Z(Rj)\), because a pair in the kernel has \(g=Z(rj)\), \(h=(z')^n\) and represents \(Z((r+2n)j)\) in \(P\).
The subgroup \(P_0\) given by the image of \(J_0\times\Theta_0\) is normal of finite index in \(P\).
It is torsion-free by this kernel calculation and the two torsion-free quotients proved above.

The group \(P\) is residually finite.
It remains only to separate a nonidentity \(Z(rj)\) in the kernel just computed.
Choose a large odd integer \(b\) for which \(r\bmod b\ne0\).
Take the finite image of \(J\) retaining the central line modulo \(b\) and the image of \(\Theta\) under ordinary reduction modulo \(b\), retaining \(z'\) of order \(b\).
Form the quotient of their direct product by the cyclic group generated by the image of \((z^2,(z')^{-1})\).
The latter cyclic group is central and meets the first factor trivially, since an exponent making its second coordinate trivial is a multiple of \(b\).
Thus the finite image still detects \(Z(rj)\).
This proves the assertion, including the compatibility of the two reductions in (3).

A finite presentation for \(P\) uses the two given presentations, all cross commutations and \(z^2=z'\).
For the word algorithm first form the two coordinate words.
If one lies outside its indicated central line the element is nontrivial.
Otherwise the test is \(r+2n=0\) as above.
The bit bounds just proved and the algorithms for \(J\) give a polynomial bound with a common exponent and computable constants.

### A centralizing letter and two descriptions of its group

Put
\[
     H=\langle P,x\mid xh x^{-1}=h\ (h\in\Theta)\rangle ,
                         \qquad w_0=[x,z].                            \tag{5}
\]
Only the chosen finite generating set of \(\Theta\) has to occur in the added relations.
The group is an HNN extension identifying the same subgroup by the identity.
There is an embedding
\[
              H\longrightarrow (Q*\langle x\rangle)\times P,\qquad
              g\longmapsto(\pi(g),g)\quad(g\in P),\qquad
              x\longmapsto(x,1).                                    \tag{6}
\]
Indeed let \(F(Q)\) be the free group with one generator \(X_q\) for each element \(q\in Q\).
Use the action \(g\cdot X_q=X_{\pi(g)q}\).
Then
\[
                       H=F(Q)\rtimes P .
\]
In one direction send \(x\) to \(X_1\) and use the identity on \(P\).
The inverse sends \(X_q\) to \(g x g^{-1}\) for any \(g\) with \(\pi(g)=q\).
It is well-defined by (4) and (5), and is equivariant under \(P\).
The two maps are inverse on generators.
The same calculation gives \(Q*\langle x\rangle=F(Q)\rtimes Q\) using the identity epimorphism on \(Q\).
Thus (6) is injective, keeping the free kernel in the first factor and the other coordinate in the second.
In particular
\[
                     w_0=X_1 X_{\pi(z)}^{-1}
\]
is a cyclically reduced nonidentity word in \(F(Q)\) since \(\pi(z)\) has order two.
It has infinite order.

If \(M_e\) halts, \(Q\) is sofic and so is \(Q*\langle x\rangle\) by [Elek and Szabó, Theorem 1 at the trivial subgroup](../literature/pdf/ES10--arxiv-v2.pdf#page=2) as used in [C659](Yin_C_A0659_v1.md#free-products-and-amalgamation).
The other factor \(P\) is residually finite.
Hence the whole \(H\) is sofic in this case.
Here and below finite products of sofic groups are sofic by products of permutation models, and subgroups inherit soficity by restricting tests.
Equation (6) also gives the word algorithm for \(H\).
Its first coordinate is tested by free product reduction with the algorithm for \(Q\), its second by the preceding algorithm for \(P\).
No length increase is necessary when merging neighboring syllables of one factor beyond concatenating their existing words.
There are polynomially many tests on polynomial length words, with a common exponent.

For hyperlinearity without a coloring, set
\[
            U=\langle J,x\mid x z^2 x^{-1}=z^2\rangle .
\]
Then \(z^2\) is central in \(U\) and
\[
                      H=(U\times\Theta)/
                              \langle(z^2,(z')^{-1})\rangle .        \tag{7}
\]
This follows by comparing presentations, since \(x\) commutes with every member of \(\Theta\) and its commutation with \(z^2=z'\) already follows in (5).
The element \(z^2\) retains infinite order in \(U\) by the retraction onto \(J\).
The group \(U\) is sofic, by [the cyclic HNN consequence of Collins and Dykema](../audits/literature/CD11/Yin_U001.md#hnn-soficity) on the residually finite base \(J\) with associated subgroup \(\langle z^2\rangle\).
Thus \(U\times\Theta\) is sofic and in particular hyperlinear by the permutation matrices.
The quotient in (7) is hyperlinear by [Thom, Remark 3.5, p. 205](../literature/pdf/Tho10.pdf#page=11).
We use precisely the central quotient assertion checked in [C696](Yin_C_A0696_v1.md#hyperlinearity-with-the-central-character-specified).
The covering group used at this step is only required to be hyperlinear.
No residual finiteness of \(U\) is asserted.

Let
\[
                      K=\ker(H\to P/P_0)
                         =F(Q)\rtimes P_0 .                           \tag{8}
\]
This normal subgroup of finite index is torsion-free by the freeness of \(F(Q)\) and the torsion-freeness of \(P_0\).
It contains \(w_0\).
It is itself a quotient of a torsion-free sofic group by an infinite cyclic central subgroup.
Indeed take \(U_0=\ker(U\to J/J_0)\), killing \(x\) in the map.
The image of \(U_0\times\Theta_0\) in (7) is exactly \(K\), since \(P/P_0\) is the direct product of the two congruence images.
Its kernel is the same infinite cyclic subgroup.
Every torsion element of \(U\) is conjugate into \(J\) by the tree action, so \(U_0\) is torsion-free by normality and torsion-freeness of \(J_0\).
The second factor \(\Theta_0\) is also torsion-free by its torsion-free central line and quotient.
This proves the covering assertion.

The quotient in (8) and its table are effective from the given congruence images.
The [representative rewriting in C586, (7)](Yin_C_A0586_v1.md#the-subgroup-and-its-presentation) produces a finite presentation for \(K\) and words in the generators of \(H\) for its marking.
Use \(w_0\) as the first generator by adjoining its defining word rewritten with these representatives.
Substituting the marking into the word algorithm for \(H\) yields a polynomial bound for \(K\), with a common exponent and a constant computable before any simulation of \(M_e\).

### The two common kernels of the lift

#### The finite residual

Write \(A=Z(Rj)/\langle z^2\rangle\le Q\), so \(\bar Q=Q/A\).
Consider the map
\[
               H\longrightarrow(\bar Q*\langle x\rangle)\times P     \tag{9}
\]
induced by (6).
Its kernel \(N\) lies in \(F(Q)\) and is exactly the kernel of the free group epimorphism
\[
                 F(Q)\longrightarrow F(\bar Q),\qquad
                            X_q\longmapsto X_{q A}.
\]
It is the normal closure in \(H\) of all \([x,Z(rj)]\), \(r\in R\).
Indeed killing these commutators identifies \(X_1\) and \(X_a\) for \(a\in A\), and conjugating by \(P\) identifies \(X_q\) and \(X_{qa}\) for all \(q\).
These are precisely the generator identifications presenting \(F(\bar Q)\).

The target of (9) is residually finite.
For the free product, first map the \(\bar Q\)-factor to a finite group retaining the finitely many nontrivial \(\bar Q\)-syllables in any given reduced word.
The free product of the finite image with \(\langle x\rangle\) is an HNN extension over the trivial subgroup of the finite image, so [the finite path argument of C577](Yin_C_A0577_v1.md#the-permutation-model) finishes the separation.
Thus \(R_f(H)\subseteq N\).
Conversely in any finite image the central line \(Z(Rj)\) of the factor \(J\) has cyclic image of odd order.
Indeed its image is finite abelian with surjective squaring, and a finite list of representatives lies in the cyclic group on some \(z_k\) before taking the image.
The image of \(z^2\) generates the entire image of the line, since each \(z_k^{2^{k+1}}=z^2\).
Consequently \(x\), which commutes with \(z^2=z'\), commutes with the image of the whole line.
This proves \(N=R_f(H)\) for every machine under consideration.

The subgroup \(N\) is free by [the free tree criterion and subgroup conclusion in Diekert and Weiß, Corollary 3.20, p. 31](../literature/pdf/DW13--arxiv-v3.pdf#page=31), using the Cayley tree of \(F(Q)\).
It has countably infinite rank.
It is countable and contains \(X_1 X_a^{-1}\) for every \(1\ne a\in A\).
Their images in the abelianization of \(F(Q)\) are linearly independent since the \(a\)-coordinates are distinct.
Thus the rank cannot be finite.

#### The commutator test at every dyadic level

Suppose \(M_e\) does not halt and fix any homomorphism \(\phi:H\to G\) into a sofic group.
We show by induction on \(k\ge0\) that
\[
                             \phi([x,z_k])=1 .                       \tag{10}
\]
For \(k=0\) put \(T_k=\Theta\).
For \(k\ge1\) put \(T_k=\langle\Theta,z_{k-1}\rangle\).
Then \(T_k\) is a finite extension of \(\Theta\) since \(z_{k-1}^{2^k}=z^2=z'\) and \(z_{k-1}\) commutes with \(\Theta\).
For every \(k\), \(z_k^2\in T_k\).
For \(k=0\) the relation in (5) gives \(\phi(x)\) centralizing \(\phi(T_k)\).
For \(k\ge1\) this follows by the induction hypothesis.

Use the integral span \(D_0\) of the basis on the clique \(C_*\) of [C697](Yin_C_A0697_v1.md#the-vertex).
Let
\[
                 \Delta_k=\langle B(2^{-k}D_0),\,\Theta\rangle\le P.
\]
Use the integral column subgroup for this \(B\).
Then \(T_k\le\Delta_k\) and \(z_k\in Z(\Delta_k)\).
The latter uses the entire central line on the cover.
The group \(\Delta_k\) is a quotient of the direct product of the two indicated groups, since they commute in \(P\).
Both have property (T) by C557, so \(\Delta_k\), \(T_k\) and their images have property (T).
For the finite product, almost invariant unit vectors approach the invariant subspace of each factor by property (T) on the orthogonal complement.
The corresponding projections commute since each invariant subspace is preserved by the other factor, giving nonzero common invariants.
For the finite extension \(T_k\), project to the \(\Theta\)-invariants and average over the finite quotient.
The nearly invariant vectors then still have norm tending to one.
Quotients use pullback of representations.

If (10) fails, [C556, (3)](Yin_C_A0556_v1.md#statement) applies in the sofic image to the pair \(\phi(T_k)\le\phi(\Delta_k)\), the central element \(\phi(z_k)\) of the larger group and the centralizing letter \(\phi(x)\).
In a sofic approximation of the image, write \(k_\xi(y)\) for the exponent of two in the finite component order of \(\phi(Z(2^{-k}y))\) in the larger test group at a uniform vertex \(\xi\).
Here \(k\) is fixed and only the vertex varies.
Then on a common subsequence
\[
                      \Pr[\xi\in Y]\ge\tfrac12-o(1),\qquad
                              Y=\{\xi:k_\xi(j)>0\}.                  \tag{11}
\]

We explain why all comparisons for the colors are unchanged even though \(z_k\) need not have order two.
The central coordinate groups for \(B(2^{-k}D_0)\) used in the test commute with \(\Theta\).
Thus the required sums are central in \(\Delta_k\).
The smaller Kazhdan groups \(B(2^{-k}\mathbb Z y)\) of the individual comparisons lie inside \(\Delta_k\).
Whenever a test letter sends \(y\) to \(y'\) as in [C696, (8)](Yin_C_A0696_v1.md#a-sofic-image-detecting-the-involution-forces-halting), it also sends \(2^{-k} y\) to \(2^{-k} y'\), on both row and center entries and with unchanged integral columns and linear matrices.
This follows from the dyadic linear edge maps and the site permutations.
Therefore [C556, (1)–(2)](Yin_C_A0556_v1.md#statement) gives the same simultaneous comparisons in the common larger group.
There is no need to identify the finite component orders separately for images of the two factors in (3).

Specifically put \(p_\alpha=k_\xi(a_\alpha)\).
The inverse permutation for \(d_{u,\alpha}\), for \(u\) one of the vectors in \(\mathcal Z\) of C696, lowers \(p_\alpha\) to \(\max(0,p_\alpha-1)\) while keeping \(k_\xi(u)\) and the other \(p_\beta\) unchanged, up to \(o(1)\) exceptions.
Comparing \(p_\alpha<M\) with \(M=\max(1,k_\xi(u))\) or \(\max(1,p_\beta)\), \(\beta\ne\alpha\), excludes positive ties up to \(o(1)\) as in C696.
For \(a=\sum_\alpha a_\alpha\) the maximum is then \(k_\xi(a)\).
The comparison under \(b_u\), fixing \(u\) and sending \(a\) to \(a+u\), excludes \(k_\xi(a+u)=k_\xi(u)>0\) since equality of \(k_\xi(a)\) and \(k_\xi(u)\) at a positive value was already excluded.
The sum rule therefore gives on \(Y\), except at vanishing relative weight, a unique maximizing pattern \(\alpha_\xi\) with
\[
                          p_{\alpha_\xi}=k_\xi(a)>k_\xi(u)
                                      \quad(u\in\mathcal Z).
\]
Here one uses \(u=j\) first to get a positive maximum.
Choose an arbitrary surviving pattern at exceptional vertices.
Each letter \(s\) in the coloring test preserves \(Y\) up to vanishing weight since it fixes \(j\) and transports the smaller Kazhdan group on that label.
For \(\eta=\tau_s\xi\) the sum of the residuals \(r_{s,w,i}\) over the colors \(i\) is \(sa-a\).
Their exponents are below the maximum at \(\eta\).
Hence \(k_\xi(a)=k_\eta(sa)=k_\eta(a)\).
The equality
\[
            k_\xi(u_{s,w,i})=k_\eta(v_{s,w,i}+r_{s,w,i})
\]
then gives \(\alpha_\xi(ws)=\alpha_\eta(w)\) by the unique maximum on each side.

Complete the partial permutations on \(Y\), one for each test letter, as in [C586, the detection argument](Yin_C_A0586_v1.md#detection-forces-a-coloring).
The relative size in (11) keeps the exceptional proportions vanishing.
For any fixed finite word, the new permutations agree with the original ones on \(Y\) off vanishing relative weight, by following the finitely many steps and using the same property for inverse permutations.
The colors \(\alpha_\xi(1)\) thus give allowed patterns off vanishing weight.
The commutations of the two factors of \(\Lambda\) still hold approximately, and every fixed word of the indicated \(H_r\) has fixed fraction tending to one or zero according as it is or is not the identity in its image.
This last assertion follows by restriction from the original sofic approximation, again using (11).
Consequently [the converse in C585](Yin_C_A0585_v1.md#conclusions) gives halting, a contradiction.
This proves (10) at each fixed \(k\).
The sequence and subsequence used for one \(k\) need not work for the others.

The \(z_k\) generate \(Z(Rj)\), so (10) proves \(N\subseteq S(H)\).
Since \(S(H)\subseteq R_f(H)\), we have equality for every nonhalting index.

#### Passing to the torsion-free subgroup

The group \(N\) lies in \(K\) by (8).
For a homomorphism from \(K\) to a finite group, the core of its kernel in \(H\) has finite index in \(H\).
Thus its kernel contains \(N\).
Conversely (9) restricts to \(K\), so \(R_f(K)=N\).
Likewise, for any sofic image of \(K\), intersect the kernel of its map with its finitely many conjugates by representatives of \(H/K\).
The quotient of \(K\) by this intersection embeds into a finite product of the indicated sofic group.
The corresponding quotient of \(H\) is sofic by [the finite extension argument of C555](Yin_C_A0555_v1.md#passing-to-systems-on-torsion-free-groups).
For nonhalting machines this proves \(N\subseteq S(K)\), and hence
\[
                           S(K)=R_f(K)=N\cong F_\infty               \tag{12}
\]
where \(F_\infty\) has countably infinite rank.
Here the nontrivial element \(w_0\in N\) witnesses nonsoficity.
For halting indices \(K\) itself is sofic by (6).

### Two generators

We apply [C589](Yin_C_A0589_v1.md#statement) with the positions of [C590, (4)](Yin_C_A0590_v1.md#making-the-word-uniform).
We verify the additional hyperlinearity and common kernel assertions and specify why the uniform word algorithm applies.

#### Hyperlinearity through the cyclic constructions

We use [C647](Yin_C_A0647_v1.md#embeddings-for-amalgamated-products) for hyperlinearity of countable amalgams over an infinite cyclic subgroup.
Increasing unions preserve hyperlinearity by testing each finite list in one member, and finite direct products by tensoring unitary models, since normalized traces multiply and product errors are at most the sum of the factor errors in normalized Hilbert–Schmidt norm.

For a hyperlinear countable group \(G\) and an automorphism \(\alpha\), \(G\rtimes_\alpha\mathbb Z\) is hyperlinear.
To check this, write the generator as \(t\), and take any finite multiplication and trace test.
For an interval \(\{0,\ldots,l-1\}\) let \(S\) be the cyclic shift on block coordinates, taking the block at \(j\) to \(j+1\bmod l\).
Choose unitary models \(\rho\) of \(G\), fixing the identity, with arbitrarily small errors on all the finitely many required translates of entries and products for this fixed \(l\).
Use
\[
             g t^k\longmapsto
                 \operatorname{diag}_{0\le j<l}
                    \rho(\alpha^{-j}(g))\,S^k .
\]
In multiplying \(g t^k\) by \(h t^r\) there is the desired product test for \(\alpha^{-j}(g)\) and \(\alpha^{k-j}(h)\) except on blocks where \(j-k\) leaves the interval.
The latter fraction tends to zero with \(l\) and contributes at most four times that fraction to the squared norm error.
A nonzero tested shift has trace zero for \(l\) sufficiently large, and a nonidentity \(g\) at zero shift has small trace by the tests for the translates.
Choosing \(l\) first and then \(\rho\) proves the assertion.
Consequently a cyclic HNN extension identifying two infinite cyclic subgroups of a hyperlinear group is hyperlinear by the [line-of-copies proof in C697](Yin_C_A0697_v1.md#restoring-the-dyadic-columns-and-the-extra-loops), using C647 on finite intervals and the argument just given on the shift.

Let \(h_1=w_0,h_2,\ldots,h_m\) be the prepared marking of \(K\).
Use
\[
     W(K)=
        \langle K\times\langle u\rangle,v_1,\ldots,v_m
              \mid v_j u v_j^{-1}=h_j u\ (1\le j\le m)\rangle ,
                     \qquad \langle u\rangle\cong\mathbb Z .        \tag{13}
\]
It is a multiple HNN extension over cyclic subgroups, since the exponent of \(u\) is one on each image generator.
Thus \(W(K)\) is hyperlinear.
Use an integer \(d\) at least the number of generators and the computable constant in the input word bound, with its precise choice below.
Set
\[
 \begin{split}
   l&=2(m+1),\qquad L=2l^2+1,\qquad P_*=100(d+1),\\
   p_1&=0,\qquad p_2=1,\qquad
   p_{j+2}=P_*(Lj+j^2)\quad(1\le j\le l-2),\\
   M&=4p_l+1,\qquad I=\mathbb Z/M\mathbb Z .
 \end{split}                                                         \tag{14}
\]
In \(W(K)^I\) place \(u,v_1,\ldots,v_m\) twice in that order at the \(p_j\), giving the element \(a\).
Let \(b\) have infinite order and shift the coordinates, sending the entry at \(i\) to \(i+1\).
Take
\[
                   B=\langle a,b\rangle\le
                        W(K)^I\rtimes\langle b\rangle .
\]
This is hyperlinear by the preceding results and subgroup restriction.
It is torsion-free by [the same construction of C589](Yin_C_A0589_v1.md#a-finite-cyclic-set-of-coordinates).
Indeed a finite-order element of \(W(K)\) is conjugate into its torsion-free base and projection to the shift then gives the assertion.

The nonzero ordered differences of the positions in (14) are distinct modulo \(M\), as checked in C590.
Thus the commutator of \(b^{-p_{j+1}}a b^{p_{j+1}}\) with \(a\) is supported at zero with value \([v_j,u]=h_j\).
This gives a copy of \(K\) at that position, and (1) is \(w_0\) in this copy.
In particular (1) has infinite order.
The projection of \(B\cap W(K)^I\) to any pair of distinct coordinates is onto.
For each letter in the list and each first coordinate there are two translates placing the letter there, and at most one also occupies the second coordinate by the difference property.
Thus each letter can be placed with the identity in the other coordinate, in either direction.
The [algorithm in C589](Yin_C_A0589_v1.md#a-finite-cyclic-set-of-coordinates) gives a finite presentation on \(a,b\).
The external input there is [Bridson, Howie, Miller and Short, arXiv:1205.6175v1, Theorem 3.7, p. 15](../literature/pdf/BHMS13--arxiv-v1.pdf#page=15).
We checked its statement for this application.
Its inputs are the finite presentations of all copies of \(W(K)\) and the tuples for the translates of \(a\).
The projections generate subgroups of index one as just proved.
The algorithm outputs a presentation for the subgroup generated by the translates on that generating set.
Adjoining \(b\) for the cyclic action and eliminating the translate generators yields the asserted presentation.
No estimate on the time to produce this presentation is needed.

#### The common kernels in the two-generator construction

Put \(N_W=\ker(W(K)\to W(K/N))\), keeping the marking and stable letters of (13) on the quotient.
It is the normal closure in \(W(K)\) of \(N\) by the displayed presentation.
The group \(K/N\) is residually finite by (9), so \(W(K/N)\) is residually finite by [C589](Yin_C_A0589_v1.md#images-of-the-embedded-group).
It follows that \(N_W=R_f(W(K))\) since any homomorphism to a finite group kills \(N\) on restricting to \(K\).
At a nonhalting index the same reasoning with (12) proves \(S(W(K))=N_W\).

The action of \(N_W\) on the tree of (13) has trivial edge stabilizers.
Indeed every incident infinite cyclic subgroup injects after passage to \(W(K/N)\), since the generator has \(u\)-exponent one in the base.
Vertex stabilizers are conjugates of \(N\) since the map on the base has kernel exactly \(N\).
By [Diekert and Weiß, arXiv:1307.8297v3, Theorem 3.19, p. 30](../literature/pdf/DW13--arxiv-v3.pdf#page=30) this action on a tree without inversions identifies \(N_W\) with the fundamental group of the associated graph of groups.
We checked the statement and the free-action corollary on pp. 30–31 for these applications.
With trivial edge groups the maximal-tree presentation exhibits \(N_W\) as a free product of its vertex groups and a free group.
It is therefore free and has countably infinite rank, since at least one free factor is \(N\) of countably infinite rank and the group is countable.

Mapping each coordinate of \(W(K)^I\) to \(W(K/N)\) and retaining the shift gives a homomorphism of \(B\) to a residually finite group.
For residual finiteness of the ambient shifted product use a finite cyclic quotient of the shift detecting any required nonzero exponent and with order divisible by \(M\), and apply the same separating finite quotient on every base coordinate.
The kernel on \(B\) is \(B\cap N_W^I\).
It contains the entire subgroup \(N_W^I\) in the ambient group.
In fact \(B\) contains each single-coordinate copy of \(N\) by the embedding of \(K\) and translations.
Each coordinate projection of the base of \(B\) is onto \(W(K)\).
Conjugating those single-coordinate copies by the base of \(B\) thus generates every single-coordinate \(N_W\), and \(I\) is finite.
The same reasoning shows that every finite image of \(B\) kills all of \(N_W^I\), since it kills the single-coordinate \(N\)'s.
At a nonhalting index the same holds for all sofic images.
We obtain
\[
             R_f(B)=N_W^I\cong (F_\infty)^M,\qquad
                  S(B)=R_f(B)\quad\text{in the nonhalting case}.    \tag{15}
\]
In the halting case the whole \(B\) is sofic by (6) and [C589](Yin_C_A0589_v1.md#images-of-the-embedded-group), with the same argument for (14) by [C590](Yin_C_A0590_v1.md#making-the-word-uniform).

At a nonhalting index (12) and (15) exclude embeddings of \(K\) and \(B\) in the stated metric ultraproducts of finite unitary or finite projective unitary groups, by [C658, the abelian kernel conclusion](Yin_C_A0658_v1.md#a-homomorphism-to-a-sofic-group).
Indeed both common kernels contain a nonabelian free group.
This is compatible with hyperlinearity from (7), where the cover was only proved sofic.

### Uniform algorithms and simultaneous determinant tests

#### The size of the marking

Use the [preparation-time construction of C590](Yin_C_A0590_v1.md#making-the-word-uniform) exactly at its finite input hypotheses.
For any program number \(x\) and machine index \(i\) let \(e(x,i)\) be the index of the empty-input machine simulating program \(x\) on \((x,i)\).
Run the terminating preparation above on \(e(x,i)\), with the flag test of C697.
In case of a flag use an infinite cyclic group with its generator provisionally in place of \(K\), retaining the flag as a separate outcome.
The output of this preparation includes the finite presentation, word algorithm and marking of the torsion-free input with first letter of infinite order.
The polynomial exponent is common and the constant is computable by the preceding proofs.
The construction is on program codes only, without waiting for the machine \(M_{e(x,i)}\) to halt.

In (14) take \(d\) to be the exact running time of a fixed deterministic implementation of that preparation, including writing the list and the word algorithm constant in unary and a delay of at least \(i+1\).
Thus \(d\ge m\) and dominates that constant.
This does not include computing (14) or the subsequent finite presentation on two letters.
The conditions of [the short word and convergence proof of C590](Yin_C_A0590_v1.md#the-two-visible-letters-on-short-words) are met, giving the group \(B(x,i)\) effectively.

In detail, for lengths \(N<d\), the two positions \(0,1\) and their translates by shifts of absolute value at most \(N\) are isolated from all the other positions, whose translates are likewise separated from one another except at equal translations of the same starting position.
The subgroup on \(u,v_1\) in (13) is always the same
\[
                        W_*=\langle u,v\mid [u,vuv^{-1}]=1\rangle
\]
by the infinite order of \(h_1\) and HNN normal form, as in C590.
Use the marked group \(B_*\) in the restricted wreath product of \(W_*\) by \(\mathbb Z\), with \(a\) having only \(u\) at zero and \(v\) at one, and \(b\) shifting.
If the test word has zero shift and is trivial on those two original positions and their translates, each translate of \(a\) has zero exponent sum by the homomorphism \(W_*\to\mathbb Z\) with \(u\mapsto1,\ v\mapsto0\), applied at the corresponding translated position.
Thus all other isolated contributions also vanish.
This gives exactly the same identity test as in \(B_*\).
It gives effective marked convergence for fixed \(x\) as \(i\to\infty\), since \(d\ge i+1\).
The limit is torsion-free and sofic by the calculation in C590, and (1) equals the infinite order commutator \([v,u]\) at zero in this limit.

For a uniform word algorithm simulate the preparation for \(N\) steps.
If unfinished use this same test in \(B_*\).
Otherwise \(d,m\) and the input polynomial constant are at most \(N\), so \(M\) in (14) is polynomially bounded in \(N+1\).
The [coordinate and pinch algorithms of C589](Yin_C_A0589_v1.md#making-each-generator-a-commutator) then use polynomially many queries on words of length at most \(N^2+N\) to the prepared input.
The interpreter and the truncated simulation have polynomial overhead as in C590, including the binary lengths of \(x,i\).
This gives the required single polynomial bound.
The output of the separate finite presentation algorithm need not fit this time bound.

#### The diagonal choice

As in [C696, the simultaneous test](Yin_C_A0696_v1.md#a-single-choice-imposing-the-integral-bounds), define a semidecision \(\mathcal E(x)\) for the disjunction of the following two conditions.

* The preparation for some \(e(x,i)\) has a flag.
* Some group in the following list from unflagged inputs fails \(D\).
  Start with all \(Q,H,K,W(K)\) and \(B(x,i)\) just constructed for the indices \(e(x,i)\), and close under finitely many nonempty finite direct products and restricted wreath products by cyclic lamps on the left.

The groups in the list have computable markings and word tests by the construction, by the coordinate algorithm on products and by the finite lists of lamp values on wreath products.
Thus one can enumerate the matrices and [the rational polynomial upper tests of C466](Yin_C_A0466_v1.md#a-rational-logarithm-approximation).
A strictly negative logarithmic determinant of an integral matrix, including value \(-\infty\), is equivalent to failure of some test on the Gram matrix since the polynomials decrease to the logarithm with zero omitted.
All the exact rational tests are decidable by the word algorithms.
Dovetail over the list, the tests and the flag computations.
This verifies semidecidability without using a theorem about arbitrary products of groups satisfying \(D\).

Let \(d_*\) be the program number for the program that on input \((x,i)\) runs \(M_i\) and \(\mathcal E(x)\) in parallel and halts upon the first termination.
Then
\[
           M_{e(d_*,i)}\text{ halts}
                  \quad\Longleftrightarrow\quad
                    M_i\text{ halts or }\mathcal E(d_*)\text{ holds}.
\]
If \(\mathcal E(d_*)\) held, all these machines would halt.
No flag would occur.
Each of the starting groups \(Q\) would be sofic by C697, each \(H\) and \(K\) by (6) and restriction, and each \(W(K)\) and \(B(d_*,i)\) by C589.
All finite products and cyclic wreath operations preserve soficity by the [argument in C590](Yin_C_A0590_v1.md#simultaneous-tests-with-finite-presentations).
Hence the [sofic determinant theorem](../audits/literature/ES05/Yin_U001.md#es05-u001) precludes the second condition as well.
This contradiction proves \(\mathcal E(d_*)\) is false.

Take \(B_i=B(d_*,i)\).
The determinant assertions, including the assertions on all the corresponding \(K\)'s, now follow from the failure of the second condition and [C559 for a further sofic factor](Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions).
We included the new tests on \(H,K,W(K),B(x,i)\) explicitly.
The argument requires no general permanence assertion for wreath products or central quotients of groups satisfying \(D\).
Since \(x=d_*\) is fixed, the uniform algorithm has the complexity asserted in the statement.
Taking any explicit machine with an infinite loop gives the two single-group conclusions.

At the selected indices halting of the machine fed to the coloring group is equivalent to halting of \(M_i\).
This proves (2) by the soficity conclusion and (15).
The recognition assertion follows since either indicated recognition procedure would semidecide nonhalting on empty input, which is impossible by [the diagonal argument of C495](Yin_C_A0495_v1.md#the-sofic-radical-is-not-computably-enumerable).
For any group in the tested list before the extra sofic factor, the same [rational evaluation and stable finiteness consequences of C587](Yin_C_A0587_v1.md#quantitative-comparison-and-consequences) apply as in C696, using the available cyclic lamps and [C590 for characteristic zero](Yin_C_A0590_v1.md#evaluation-at-every-prime).

### Source and scope

On 15 December 2026 UTC we checked the cited tree statements in Diekert and Weiß, arXiv:1307.8297v3, pp. 30–31, and the algorithm statement of Bridson, Howie, Miller and Short, arXiv:1205.6175v1, p. 15.
Their conclusions are used at statement level.
The other external inputs are used at the scopes of the indicated upstream arguments.
A web and arXiv search concerning torsion-free hyperlinear nonsofic groups and the determinant bound returned the separate torsion-free nonsofic and dyadic hyperlinear constructions.
We did not identify this simultaneous conclusion in that search.
We make no priority claim.

The argument gives examples in the hyperlinear class with \(D\), including torsion-free examples without finite unitary models.
It does not decide the general implication in A0007 or assert integral complex ranks for this family.

## Current assessment

[Selected decision](#decision-reviewed-torsion-free-hyperlinear-family)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-15T22:39 |
| status | open |
| reason | The central product and a centralizing letter lift the order comparisons to an infinite-order obstruction. The kernel calculation and effective diagonal selection on the new groups await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two-generator torsion-free hyperlinear groups with the bound on all finite powers, the single free kernel variant, fixed word, finite presentation, algorithm, limit, sofic quotients, finite residual and simultaneous tests. |
| argument | [Argument](#argument) | Construction, both descriptions of the lift, hyperlinearity, the two residuals, finite presentations, word tests and diagonal argument. |
| argument | [Commutators](#the-commutator-test-at-every-dyadic-level) | The positive proportion needed at each level, order comparison, recovery of the coloring and centralization of the entire line in sofic images. |
| argument | [Two generators](#two-generators) | Hyperlinearity through amalgams, products and shift, and the precise direct product of free kernels. |
| argument | [Uniformity](#uniform-algorithms-and-simultaneous-determinant-tests) | Preparation bounds, effective convergence, recognition and all determinant tests. |
| argument | [Scope](#source-and-scope) | Source editions, search scope and limits of the example. |
| dependency | [C697](Yin_C_A0697_v1.md#the-graph-and-the-scaling) | Cover, central quotients, odd finite images, graph presentation, word algorithm, soficity for exact colorings and the line of copies. |
| dependency | [C696](Yin_C_A0696_v1.md#a-sofic-image-detecting-the-involution-forces-halting) | Color comparisons, central quotient scope and [simultaneous semidecision](Yin_C_A0696_v1.md#a-single-choice-imposing-the-integral-bounds). |
| dependency | [C585](Yin_C_A0585_v1.md#conclusions) | Halting from the approximate coloring of the specified actions. |
| dependency | [C586](Yin_C_A0586_v1.md#the-subgroup-and-its-presentation) | Congruence subgroups, torsion, finite-index rewriting and [restriction to a positive fraction](Yin_C_A0586_v1.md#detection-forces-a-coloring). |
| dependency | [C557](Yin_C_A0557_v1.md#heisenberg-groups-with-several-central-coordinates) | Property (T) and finite presentation of the integral groups. |
| dependency | [C558](Yin_C_A0558_v1.md#a-finite-presentation-and-the-converse-for-its-quotients) | Property (T) and finite presentation of the integral groups. |
| dependency | [C556](Yin_C_A0556_v1.md#statement) | Simultaneous laws on powers, sums and transports, and (3) for the subset with even order. |
| dependency | [C555](Yin_C_A0555_v1.md#passing-to-systems-on-torsion-free-groups) | Soficity for finite extensions. |
| dependency | [C577](Yin_C_A0577_v1.md#the-permutation-model) | Residual finiteness for the trivial-edge extension of a finite group. |
| dependency | [Elek and Szabó](../literature/pdf/ES10--arxiv-v2.pdf#page=2) | Theorem 1 for the trivial edge and Corollary 3.6 for the infinite cyclic HNN. |
| dependency | [Collins and Dykema](../audits/literature/CD11/Yin_U001.md#hnn-soficity) | Theorem 1 for the trivial edge and Corollary 3.6 for the infinite cyclic HNN. |
| dependency | [Thom](../literature/pdf/Tho10.pdf#page=11) | Remark 3.5, central quotient of the hyperlinear direct product in (7). |
| dependency | [Diekert and Weiß](../literature/pdf/DW13--arxiv-v3.pdf#page=30) | Theorem 3.19 and Corollary 3.20 for the two free kernel computations. |
| dependency | [C647](Yin_C_A0647_v1.md#embeddings-for-amalgamated-products) | Hyperlinear amalgamation over an infinite cyclic group. |
| dependency | [C589](Yin_C_A0589_v1.md#statement) | Repeated positions, effective presentation by Theorem 3.7, residual finiteness, soficity and the coordinate word algorithm. |
| dependency | [Bridson, Howie, Miller and Short](../literature/pdf/BHMS13--arxiv-v1.pdf#page=15) | Repeated positions, effective presentation by Theorem 3.7, residual finiteness, soficity and the coordinate word algorithm. |
| dependency | [C590](Yin_C_A0590_v1.md#making-the-word-uniform) | Positions, short words, limit, algorithms, product tests and [characteristic zero](Yin_C_A0590_v1.md#evaluation-at-every-prime). |
| dependency | [C658](Yin_C_A0658_v1.md#a-homomorphism-to-a-sofic-group) | Abelian kernel for maps to sofic groups from finite unitary and projective unitary metric ultraproducts. |
| dependency | [C466](Yin_C_A0466_v1.md#a-rational-logarithm-approximation) | Rational polynomial tests and the sofic determinant theorem including singular matrices. |
| dependency | [ES05](../audits/literature/ES05/Yin_U001.md#es05-u001) | Rational polynomial tests and the sofic determinant theorem including singular matrices. |
| dependency | [C559](Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions) | Product with any sofic group after the effective tests. |
| dependency | [C495](Yin_C_A0495_v1.md#the-sofic-radical-is-not-computably-enumerable) | Nonhalting cannot be semidecided. |
| dependency | [C587](Yin_C_A0587_v1.md#quantitative-comparison-and-consequences) | Evaluation and modular stable finiteness. |
| support | [C659](Yin_C_A0659_v1.md#free-products-and-amalgamation) | Earlier comparison at a trivial edge. |

### Decision reviewed-torsion-free-hyperlinear-family

| Field | Value |
| --- | --- |
| date | 2026-12-15T22:59 |
| status | proved |
| reason | The centralizing letter gives a nontrivial word of infinite order, and the dyadic comparisons identify the entire kernel on the nonhalting examples. I accept all the conclusions with the simultaneous tests on the specified groups. For the input in R651 the four adjacent pairs of dependency rows with identical scopes in the initial decision each had one row, with the two targets joined by the word and. Splitting those cells preserves the proof and its inputs. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two-generator torsion-free hyperlinear groups with the bound on all finite powers, the single free kernel variant, fixed word, finite presentation, algorithm, limit, sofic quotients, finite residual and simultaneous tests. |
| argument | [Argument](#argument) | Construction, both descriptions of the lift, hyperlinearity, the two residuals, finite presentations, word tests and diagonal argument. |
| argument | [Commutators](#the-commutator-test-at-every-dyadic-level) | The positive proportion needed at each level, order comparison, recovery of the coloring and centralization of the entire line in sofic images. |
| argument | [Two generators](#two-generators) | Hyperlinearity through amalgams, products and shift, and the precise direct product of free kernels. |
| argument | [Uniformity](#uniform-algorithms-and-simultaneous-determinant-tests) | Preparation bounds, effective convergence, recognition and all determinant tests. |
| argument | [Scope](#source-and-scope) | Source editions, search scope and limits of the example. |
| dependency | [C697](Yin_C_A0697_v1.md#the-graph-and-the-scaling) | Cover, central quotients, odd finite images, graph presentation, word algorithm, soficity for exact colorings and the line of copies. |
| dependency | [C696](Yin_C_A0696_v1.md#a-sofic-image-detecting-the-involution-forces-halting) | Color comparisons, central quotient scope and [simultaneous semidecision](Yin_C_A0696_v1.md#a-single-choice-imposing-the-integral-bounds). |
| dependency | [C585](Yin_C_A0585_v1.md#conclusions) | Halting from the approximate coloring of the specified actions. |
| dependency | [C586](Yin_C_A0586_v1.md#the-subgroup-and-its-presentation) | Congruence subgroups, torsion, finite-index rewriting and [restriction to a positive fraction](Yin_C_A0586_v1.md#detection-forces-a-coloring). |
| dependency | [C557](Yin_C_A0557_v1.md#heisenberg-groups-with-several-central-coordinates) | Property (T) of the integral groups. |
| dependency | [C558](Yin_C_A0558_v1.md#a-finite-presentation-and-the-converse-for-its-quotients) | Finite presentation of the integral groups. |
| dependency | [C556](Yin_C_A0556_v1.md#statement) | Simultaneous laws on powers, sums and transports, and (3) for the subset with even order. |
| dependency | [C555](Yin_C_A0555_v1.md#passing-to-systems-on-torsion-free-groups) | Soficity for finite extensions. |
| dependency | [C577](Yin_C_A0577_v1.md#the-permutation-model) | Residual finiteness for the trivial-edge extension of a finite group. |
| dependency | [Elek and Szabó](../literature/pdf/ES10--arxiv-v2.pdf#page=2) | Theorem 1 for the trivial edge. |
| dependency | [Collins and Dykema](../audits/literature/CD11/Yin_U001.md#hnn-soficity) | Corollary 3.6 for the infinite cyclic HNN. |
| dependency | [Thom](../literature/pdf/Tho10.pdf#page=11) | Remark 3.5, central quotient of the hyperlinear direct product in (7). |
| dependency | [Diekert and Weiß](../literature/pdf/DW13--arxiv-v3.pdf#page=30) | Theorem 3.19 and Corollary 3.20 for the two free kernel computations. |
| dependency | [C647](Yin_C_A0647_v1.md#embeddings-for-amalgamated-products) | Hyperlinear amalgamation over an infinite cyclic group. |
| dependency | [C589](Yin_C_A0589_v1.md#statement) | Repeated positions, effective presentation, residual finiteness, soficity and the coordinate word algorithm. |
| dependency | [Bridson, Howie, Miller and Short](../literature/pdf/BHMS13--arxiv-v1.pdf#page=15) | Effective presentation by Theorem 3.7. |
| dependency | [C590](Yin_C_A0590_v1.md#making-the-word-uniform) | Positions, short words, limit, algorithms, product tests and [characteristic zero](Yin_C_A0590_v1.md#evaluation-at-every-prime). |
| dependency | [C658](Yin_C_A0658_v1.md#a-homomorphism-to-a-sofic-group) | Abelian kernel for maps to sofic groups from finite unitary and projective unitary metric ultraproducts. |
| dependency | [C466](Yin_C_A0466_v1.md#a-rational-logarithm-approximation) | Rational polynomial tests. |
| dependency | [ES05](../audits/literature/ES05/Yin_U001.md#es05-u001) | Sofic determinant theorem including singular matrices. |
| dependency | [C559](Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions) | Product with any sofic group after the effective tests. |
| dependency | [C495](Yin_C_A0495_v1.md#the-sofic-radical-is-not-computably-enumerable) | Nonhalting cannot be semidecided. |
| dependency | [C587](Yin_C_A0587_v1.md#quantitative-comparison-and-consequences) | Evaluation and modular stable finiteness. |
| support | [C659](Yin_C_A0659_v1.md#free-products-and-amalgamation) | Earlier comparison at a trivial edge. |
| support | [Brude and Sasyk](../literature/pdf/BS22b--arxiv.pdf#page=1) | Corollary 1.2 and [Example 2.3(4)](../literature/pdf/BS22b--arxiv.pdf#page=3) for the known extension property in the case of a cyclic quotient. |
| support | [Chakraborty and Flores](../literature/pdf/CF26.pdf#page=22) | Proposition 5.16 for the trivial multiplier, with the [vertex and edge conventions](../audits/literature/CF26/Yin_U001.md#amalgamated-products-and-hnn-extensions) in the comparison to Corollary 5.17. |
| support | [Fima and Freslon](../literature/pdf/FF14--arxiv.pdf#page=36) | Corollary 6.10(1) with [Example 6.5](../literature/pdf/FF14--arxiv.pdf#page=34) for the hyperlinear HNN result over an infinite cyclic subgroup. A direct argument is given here. |
| support | [Gruenberg's theorem as recorded by Dey](../audits/reviews/Yin_R_A0501_v1.md#the-specified-acting-group-and-source-limits) | Theorem (7.1) for the free product of residually finite groups, also proved here in the case used in (9). |
| review | [R651](../audits/reviews/Yin_R_A0651_v1.md#finding) | Independent review of the entire proposal, including zero and positive characteristics, fixed word, kernels, algorithms and stated scope of the product tests. |
