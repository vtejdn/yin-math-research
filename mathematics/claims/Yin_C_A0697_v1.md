---
author: Yin
---

# Finite presentations for the hyperlinear nonsofic determinant examples

On 15 December 2026 UTC the main researcher for Yin suggested enlarging the column group in [C696](Yin_C_A0696_v1.md#statement) to dyadic columns, using one scaling that fixes the center, and using extra HNN letters to impose the mixed commutations.
The main researcher supplied the mixed commutator calculation with the elementary linear action.
The main and delegated researchers both proposed including a third pair at the central site in each auxiliary edge.
The delegated researcher developed the construction and proof below for [A0007](../tasks/Yin_T_A0007_v4.md#contract).
It also uses the [graph of sites in C586](Yin_C_A0586_v1.md#the-patterns-and-the-sites) and the [finite graph algebra in C588](Yin_C_A0588_v1.md#a-finite-algebra-for-the-graph-product).

## Statement

All the conclusions in the statement of [C696](Yin_C_A0696_v1.md#statement) can be achieved with **finite presentations**, computed uniformly from the index in the family.
In particular there is a finitely presented hyperlinear nonsofic group \(Q\) with deterministic polynomial-time word problem, a central Prüfer \(2\)-subgroup and a residually finite cover \(J\) such that
\[
        Q=J/Z(2\mathbb Zj),\qquad S(Q)=Z(Rj)/Z(2\mathbb Zj),
           \qquad R=\mathbb Z[1/2],                                  \tag{1}
\]
where \(Z:Rj\to J\) is a central embedding and \(S(Q)\) is the intersection of kernels of all homomorphisms from \(Q\) to sofic groups.
The cover modulo the entire line \(Z(Rj)\) is residually finite.
For every finite direct power of \(Q\), even after multiplication by any sofic group, the logarithmic Fuglede–Kadison determinant of every integral square group matrix is nonnegative, with zeros omitted, left convolution, canonical trace and its sum over the diagonal.
We use \(D\) for this determinant property.

The family has a common polynomial exponent for the word algorithms, with computable constants depending on the machine index.
Finite-image monomial representations of the free group on a marking approximate the lifted regular trace of each group, giving unitary models in normalized Hilbert–Schmidt distance.
The mixed products, cyclic wreath operations, sofic extra factors and the three-way equivalence with halting from C696 apply.
In particular the bound holds after any finite sequence of nonempty finite direct products and operations \(H\mapsto C^{(H)}\rtimes H\) for cyclic \(C\) on the family, followed by multiplication by any sofic group.
Before the last multiplication the groups have \(\mathrm{EF}\) and \(\mathrm{SF}_+\) in [the sense of A0008](../tasks/Yin_T_A0008_v2.md#contract).
We use different groups from C696 and check each input for the diagonal choice on this new family.

## Argument

### The graph and the scaling

Use the [coloring data and pruning of C696](Yin_C_A0696_v1.md#the-coloring-data), with the fixed \(\Lambda\) of [C585](Yin_C_A0585_v1.md#conclusions).
As there, report a flag for an empty pruned list.
Otherwise retain \(S,\mathcal A,a_\alpha,j,a,r_{s,w,i},\mathcal Z\), the additive module \(D\) and the edge modules \(E_h\) with maps \(\theta_h\) of [C696, (3)–(4)](Yin_C_A0696_v1.md#the-central-line-at-the-vertex-and-at-the-edges).
In particular **each** \(E_h\) contains \(Rj\), with the identity action on it.
The distinguished \(j\) in the formulas denotes a module generator, independent of the word labels of the machine.

#### The vertex

Take the graph \(\Gamma\) with sites \(\{*\}\sqcup\Lambda\), where \(*\) is joined to every other vertex.
Put \(C=\{1\}\cup S\).
Two different translation sites \(g,g'\) are adjacent if and only if \(g^{-1}g'\in C^{-1}C\).
Every edge between translation sites lies in a left translate of \(C\).
The set \(C_*=\{*\}\cup C\) is a clique.
Decompose the module as
\[
                  D=D_*\oplus\bigoplus_{g\in\Lambda}D_g,\qquad
               D_*=Rj,\qquad D_g=\bigoplus_\alpha R\,g a_\alpha .
\]
For any \(R\)-submodule \(D'\) write \(M(D')=(D')^3\oplus D'\), with entries \((u,z)\) consisting of a row and a last entry.
Use the additive group of \(M(D_i)\) at site \(i\) and write \(N_\Gamma\) for their graph product.
This is the free product with commutations between groups at adjacent sites.
In particular the group on \(C_*\) is the additive group of \(M(D(C_*))\), writing \(D(I)\) for the direct sum on a set of sites \(I\).
Deleting the other sites gives a retraction.

Use
\[
             L=\operatorname{SL}_3(\mathbb Z),\qquad
             T_R=R^3\rtimes L,\qquad V_R=N_\Gamma\rtimes(T_R\times\Lambda).
\]
For \(v\in R^3\) a column and \(\ell\in L\), the action of \((v,\ell)\) on each site is
\[
                         (u,z)\longmapsto
                      (u\ell^{-1},z-u\ell^{-1}v).                    \tag{2}
\]
It is the action of [C586, (4)](Yin_C_A0586_v1.md#the-vertex-group) extended to dyadic columns.
Each action is linear over \(R\), preserves the graph relations and commutes with the site translations by \(\Lambda\).
Write \(U_i(y),Z(y)\) for the row and last entries at a site, and \(V_i(b)\) for the column direction in \(T_R\).
We use \([g,h]=ghg^{-1}h^{-1}\).
Thus
\[
                 [U_i(y),V_k(b)]=
                    \begin{cases}Z(by)&i=k,\\1&i\ne k.\end{cases}    \tag{3}
\]
On a clique we use additive notation for sums of the site parameters.
For \(E\le D(C_*)\) an \(R\)-submodule put \(B_R(E)=M(E)\rtimes T_R\).
Its subgroup with integral columns agrees with \(B(E)\) used in C696, where \((u,z)(v,\ell)\) here has last Heisenberg entry \(z+uv\) in the coordinates there.

Use an infinite cyclic generator \(t\) acting on \(V_R\) by
\[
       U_i(y)\longmapsto U_i(2y),\qquad
       V_i(b)\longmapsto V_i(b/2),\qquad Z(y)\longmapsto Z(y),
                   \qquad \ell\longmapsto\ell,\quad g\longmapsto g
                          \quad(\ell\in L,\ g\in\Lambda).            \tag{4}
\]
This preserves (2) since \(2u\ell^{-1}(v/2)=u\ell^{-1}v\), and gives an automorphism with the reverse scalings as inverse.
Our vertex group is \(V=V_R\rtimes\langle t\rangle\).

#### The loops

For each original \(h=b_z,d_{z,\alpha}\), use the loop on \(B_R(E_h)\rtimes\langle t\rangle\) with the given \(\theta_h\) on the row and last entries, fixing \(T_R\) and \(t\).
The edge prescriptions of C696 are \(R\)-linear, hence compatible with (2) and (4).

Use one more letter \(s_y\) for every \(y\in\{j\}\cup\{a_\alpha\}\).
The edge subgroup is
\[
 \begin{split}
     A_y
        &=\left(
             U_1(Ry)\times V_2(R)\times
             \langle U_3(Rj),V_3(R)\rangle
           \right)\rtimes\langle t\rangle,\\
      s_y U_1(r y)s_y^{-1}&=U_1(2r y).
 \end{split}                                                         \tag{5}
\]
The letter fixes the other two factors and \(t\).
In the third factor the notation denotes the full dyadic Heisenberg group with center \(Z(Rj)\).
The factors commute and form a direct product by (2)–(3) and their distinct row and column coordinates, also for \(y=j\).
The prescribed map is an automorphism by (4).
In particular every \(A_y\) is solvable, and it is generated by
\[
                   U_1(y),\ V_2(1),\ U_3(j),\ V_3(1),\ t.
\]
Indeed conjugations by powers of \(t\) supply all row and column denominators, and (3) supplies the indicated center.

Let \(J_e\) be the multiple HNN extension of \(V\) with these two families of loops.
The vertex embeds by the [normal form of C586](Yin_C_A0586_v1.md#the-loops-and-the-doubling-automorphism).
By (4) and the inclusion of the third pair in (5), \(Z(Rj)\) is central in \(J_e\).
Take the two quotients
\[
                Q(e)=J_e/Z(2\mathbb Zj),\qquad
                \bar Q(e)=J_e/Z(Rj).                                \tag{6}
\]
Both are the corresponding graphs with the vertex and all edge groups divided by the specified central subgroup, since all loops fix it.
The image of \(Z(j)\) in \(Q(e)\) has order two.

### A finite presentation

We prove finite presentability of \(J_e\).
Then \(Q(e)\) is obtained by adding the one relation \([U_3(j),V_3(1)]^2=1\).
We use the HNN presentation of the whole group to derive the mixed commutations in the vertex.
This does not require finite presentability of the vertex in isolation.

#### The finite list

Take finite presentations of \(L,\Lambda\) as in [C586](Yin_C_A0586_v1.md#a-finite-presentation), with cross commutations, and adjoin \(t\) commuting with both.
Adjoin \(U_i(y)\) for \(y=j\) or any \(a_\alpha\), \(V_i(1)\) for \(1\le i\le3\), and all the loop letters.
In this finite list a row at site \(g\) with basis \(g a_\alpha\) denotes the conjugate by \(g\) of the row at \(a_\alpha\).
Here and below words for the elements of \(S\) are the ones computed in C585.

1. Make \(\Lambda\) commute with the columns and with each \(U_i(j)\).
   Use (4) on the row generators by setting \(t U_i(y)t^{-1}=U_i(y)^2\) and on the columns by setting \(t^{-1}V_i(1)t=V_i(1)^2\).
   Prescribe conjugation by signed generators of \(L\) on integral row and column generators using \(u\mapsto u\ell^{-1}\) and \(v\mapsto\ell v\).
2. Impose pairwise commutations on all the integral row generators of \(C_*\), and separately between the three column generators.
   For each \(y\in\{j\}\cup\{a_\alpha\}\) impose
   \([U_1(y),V_2(1)]=1\).
3. Impose the action of \(s_y\) on the displayed five generators of \(A_y\), doubling the first and fixing the rest as in (5).
4. For each original \(h\) impose its action on \(t\), the generators of \(L\), the \(V_i(1)\), and \(U_i(y)\) for the integral basis of \(E_h\) specified in C696.
   It fixes the first three types, and sends \(U_i(y)\) to the row for \(\theta_h y\), which is an integral combination on the clique.

This is a finite list, computable from the given data.
The listed generators generate \(J_e\) by (3) and (4), translations and the vertex decomposition.
All relations hold there.
To prove the converse let \(\mathcal J\) be the group on this list.

#### Mixed commutations at all levels

In \(\mathcal J\), use \(t^{-m}U_i(y)^a t^m\) and \(t^m V_i(1)^a t^{-m}\) for the row and column entries of parameter \(a/2^m\), \(a\in\mathbb Z\), \(m\ge0\).
The relations in item 1 show that the words are independent of the chosen denominator.
Each family in one direction is additive by passing to a common denominator.
All rows on any translate of the clique commute by item 2 and a common downward scaling of the rows.
The same reasoning with the reverse scaling gives commutation of all columns.
The actions of \(L\) and \(\Lambda\) hold on these dyadic entries, since both commute with \(t\) and the displayed formulas hold on integral generators.
In particular translation defines every basis position and leaves the star entries fixed.

For a fixed \(y\) as in item 3, \(s_y\) doubles every parameter of \(U_1(Ry)\) by commutation with \(t\).
Its inverse halves every parameter, since every such entry is the double of another.
It fixes \(V_2(1)\).
Conjugating the last commutation of item 2 by all powers of \(s_y\) now gives
\[
                        [U_1(2^a y),V_2(1)]=1\qquad (a\in\mathbb Z).
\]
Conjugate by \(t^m\) to obtain the exponents \(a+m,-m\) on the row and column respectively.
They can be chosen independently, and integer powers then give arbitrary dyadic parameters.
Signed permutation matrices of determinant one in \(L\) move this pair to any ordered pair of distinct indices, with possible signs absorbed into the parameters.
Translations and the row commutations give
\[
                      [U_i(r y),V_k(b)]=1
                    \qquad(i\ne k,\ r,b\in R)                       \tag{7}
\]
for every basis position \(y\).
Thus the independent rescaling in (5) is only needed on the pair of indices \(1,2\).

#### Recovering the center

For a fixed basis position \(y\) write
\[
           C_i(r,b)=[U_i(r y),V_i(b)],\qquad
           N_i=\langle U_i(Ry),V_i(R)\rangle .
\]
Distinct \(N_i\) commute by (7) and the row and column commutations.
For \(i\ne k\), conjugating \([U_i(r y),V_k(b)]=1\) by \(\ell=I+E_{ik}\in L\) gives
\[
          [U_i(r y) U_k(-r y),\, V_i(b)V_k(b)]=1,\qquad
                          C_i(r,b)=C_k(-r,b)^{-1}.                  \tag{8}
\]
The right equality uses only commutation between the two subgroups.
The common element lies in both, hence commutes with each, and it also commutes with the remaining \(N_l\).
Thus each \(C_i(r,b)\) is central in \(N_i\).
The commutator is consequently additive separately in \(r,b\), by the two commutator product identities with central values.
In particular (8) makes \(C_i(r,b)\) independent of \(i\).

For \(r=a/2^m\) and \(b=c/2^l\) the common value satisfies
\[
              C_i(r,b)=C_i(2^{-m},2^{-l})^{ac}
                       =C_i(2^{-m-l},1)^{ac}=C_i(rb,1).
\]
Here one transfers \(2^l\) from the first to the second entry by separate additivity, so no uniqueness of roots in \(\mathcal J\) is assumed.
Define \(Z(r y)=C_i(r,1)\).
It commutes with all columns by the \(N_i\) calculation.
It also commutes with every row \(U_k(s y')\) on the same or an adjacent site.
Indeed use \(i\ne k\) in its expression as a commutator, so both entries in that expression commute with the row by (7) and the row commutations.
It follows that the \(Z\)-entries on such sites commute with each other too.
They extend additively over the basis at each site.

The element \(t\) fixes \(Z(r y)\) since the two scalings in its commutator cancel.
Translation acts on the site and basis labels as prescribed.
For \(\ell\in L\), the transformed row \(r e_i^*\ell^{-1}\) and column \(\ell e_i\) give the same commutator because their pairing is \(r\).
Indeed the commutator of any such row and column factors over the matching indices by (7) and centrality on the fixed site, and the factors multiply by addition of the products of the entries.
This proves invariance under \(L\).
The same formulas show that conjugation by a column sends the last entry to \(z-uv\), precisely (2).
Therefore the site groups \(M(D_i)\), the commutations between neighbors, the two acting groups and the action of \(t\) all have their prescribed relations in \(\mathcal J\).
This gives a homomorphism from the vertex \(V\) to \(\mathcal J\).

The indicated generators of each \(A_y\) generate the whole edge, as already verified in \(V\).
The original edge \(B_R(E_h)\rtimes\langle t\rangle\) is generated by the list of item 4, using (4) to obtain all row and column entries and (3) for its center.
Thus items 3 and 4 suffice for the full edge equations in \(\mathcal J\).
This gives a homomorphism \(J_e\to\mathcal J\) inverse on generators to the original map.
It proves that the finite lists present \(J_e\) and, after adding the specified relation, \(Q(e)\).

### Word algorithms

We give the algorithm on \(Q(e)\).
For \(J_e,\bar Q(e)\) change only the test on the last coordinate at the star.
The normal form in the base still uses the graph product, since the subgroup killed at the star is central there.
One can therefore use a quotient of the single star group and keep every other site group.
Represent the star coordinates by dyadic lifts.
Use [the syllable normal form of C586](Yin_C_A0586_v1.md#the-vertex-group) for the graph product.
In the source used there, [Antolín and Minasyan, arXiv v3, Section 2.2 and Theorem 2.2, pp. 7–8](../literature/pdf/AM15--arxiv-v3.pdf#page=7), we checked the operations and theorem at statement level for general vertex groups.
In particular two syllables at the same site can be joined if all intervening sites are neighbors, and reduction detects the identity and the support of a word.

Store a vertex element as a reduced list of graph syllables followed by \((v,\ell)\), a \(\Lambda\)-word and a power of \(t\), in that order.
Multiply using (2) and (4), translating the labels and multiplying the acting entries.
In testing a pinch the \(\Lambda\)-coordinate must be trivial for every loop.
For an original loop require support within \(C_*\) and membership of the row and last entries in \(E_h\).
Use the basis tests after (3) of C696.
There is no restriction on the other acting entries.
For an auxiliary loop \(s_y\) require \(\ell=I\) and
\[
           v\in R e_2+R e_3,\qquad
           u\in (Ry)e_1^*+(Rj)e_3^*,\qquad z\in Rj.                 \tag{9}
\]
Here the support must lie in the star and the site of \(y\), allowing just the star if \(y=j\).
Those sites form a clique, so the entries can be read additively.
These are exactly the conditions in (5), since the extra products from the third pair contribute only to the same star coordinate.
The power of \(t\) is unrestricted.
The tests on the last entries are independent of their lifts because each edge contains the entire star center.
On a successful pinch apply the given edge automorphism or its inverse, preserving the acting coordinates.
The inverse in (5) halves just the indicated first entry.
After all possible pinches, a remaining loop letter detects nonidentity, and a final vertex element is decided by the stored normal form.

For a polynomial time bound use the [accounting of C586](Yin_C_A0586_v1.md#the-polynomial-word-algorithm).
For an input of length \(N\) the number of multiplications and pinches apart from searches is \(O(N+1)\), and a pinch replaces the graph part by at most \(|C_*|\) syllables.
There are \(O_e(N+1)\) stored syllables and joins, with a constant computable from the machine.
The \(\Lambda\)-words in the acting entries have length at most \(N\), since a pinch requires a trivial such entry and produces no acting letter there.
Position labels have length \(O_e((N+1)^2)\) because only a bounded list of new positions is introduced at a pinch and each translation can prefix at most \(N\) letters.
The C585 algorithm tests their equality and membership of their differences in \(C^{-1}C\).
The \(t\)-exponents have absolute values at most \(N\), and the linear entries and their inverses have \(O_e(N+1)\) bits from products of sublists of the original generators.
The column entries are sums of at most \(N\) terms obtained by a linear matrix and a power of two of exponent of absolute value at most \(N\) applied to a generator.
Indeed pinches preserve the transformed column, linear and scaling entries.
Thus a common denominator of exponent \(O_e(N+1)\) and numerators of \(O_e(N+1)\) bits suffice for the columns.
For the graph entries each update uses fixed dyadic linear maps or (2) and (4) with those acting entries.
The products in the last coordinate involve only a row and an acting column.
Even allowing a fresh \(O_e(N+1)\) increase in numerator bits and denominator exponent at each update gives \(O_e((N+1)^2)\) bits.
The star congruence test just checks divisibility of a dyadic number by \(2\) with integral quotient.
Polynomially many scans of the lists and pairs of syllables, each using polynomial time integer and label operations, now give a common polynomial exponent.
All constants can be computed from the finite data.
This is a bound for the word algorithm after the machine-dependent preparation.

### Finite vertex images before taking the cyclic quotient

We prove that \(J_e\) and \(\bar Q(e)\) are residually finite.
For the latter use the graph with the last entry of the star deleted.
At that site the action of the columns on the surviving row is trivial, as follows from (2) after the deletion.
In both cases we will preserve the tests of an arbitrary finite list of reduced HNN words.

#### Passing to a finite graph

Choose a finite image \(\Lambda_1\) separating \(C\), all the positions appearing in the graph syllables of the tested words, and their equality and adjacency relations together with \(C\).
For adjacency it suffices to compare each difference with the finitely many elements of \(C^{-1}C\).
Also retain every tested nonidentity \(\Lambda\)-entry.
This is possible since \(\Lambda\) is residually finite.
Use the finite graph on \(\{*\}\sqcup\Lambda_1\) with adjacency given by the image of \(C\).
The site map gives a graph product homomorphism, since adjacent sites map to adjacent or equal sites and the site groups are abelian.
It is equivariant for the original action through the finite image.
The retained lists stay reduced, and containment of support in each tested clique is preserved.
The original edge modules map isomorphically to the corresponding modules on the clique because \(C\) is separated, and (9) is unchanged.
The acting entries other than \(\Lambda\) have not yet been reduced.
In particular the prescribed vertex nonidentities and excluded pinches are still detected.

#### A finite algebra and the action

For this fixed finite graph use the [construction of C588, (3)](Yin_C_A0588_v1.md#a-finite-algebra-for-the-graph-product).
We spell out the two changes, the star deletion and reduction modulo an arbitrary sufficiently large odd number, since they will allow control of the central characters.
Take an odd integer \(b>1\).
Over \(F=\mathbb Z/b\mathbb Z\) use the unital associative algebra with a variable for every scalar basis coordinate at each site, omitting the last coordinate at the star only for \(\bar Q(e)\).
Variables at adjacent sites commute, any product of two at the same site vanishes and all words of length greater than \(k\) vanish.
Use \(k\ge1\) at least the largest tested graph syllable length.
The additive basis is given by the empty word and the classes of monomials of length at most \(k\) modulo shuffles of neighboring sites, excluding those with a representative containing two consecutive variables of one site.
Indeed identifying monomials by shuffles gives a free module on the classes and the remaining relations kill whole classes.
This uses no assumption that \(F\) is a field.
The algebra is finite.

For a site vector \(x\) let \(x_b\) be its linear form after reduction of its dyadic coordinates modulo \(b\).
Use
\[
                            x\longmapsto 1+x_b .                     \tag{10}
\]
This respects addition at one site and commutation between neighbors, and gives a homomorphism into the units of the algebra.
A tested nonempty reduced word \(x_1\cdots x_l\) has degree \(l\) term \((x_1)_b\cdots(x_l)_b\).
Choose one nonzero dyadic entry at each syllable before reduction.
The corresponding monomial survives the prohibitions since joining two occurrences of the same site would contradict reducedness.
There is only one choice yielding its class, since the relative order of occurrences at each site is unchanged by shuffles.
Its coefficient is the reduction of a fixed nonzero dyadic product, hence nonzero for every sufficiently large odd \(b\).
On a clique, the degree one term reads exactly the reduced coordinates.
In particular the kernel there is precisely entrywise vanishing modulo \(b\), since vanishing of the individual reductions maps each site to the identity.
Deleting variables outside a chosen subset gives an algebra retraction intertwining the graph product deletion with (10).

The finite group \(\Lambda_1\), the reductions of \((v,\ell)\) modulo \(b\), and the scaling generator \(t\) act on this finite algebra by the indicated permutations of sites and linear changes at each site.
Indeed these changes and their inverses preserve all three sets of relations.
Use the image of \(T_R\) on reducing the column and linear matrix modulo \(b\), and for \(t\) use a finite cyclic quotient of order divisible by the multiplicative order of \(2\bmod b\) and larger than the absolute values of all tested exponents.
The action of this cyclic group scales the reduced columns by the inverse of two, fixes the linear matrices and acts on site rows by doubling, as required in (4).
Use the resulting finite semidirect product, retaining the acting coordinates themselves.
The map of the vertex group to this group is a homomorphism by (2), (4) and (10).

#### Compatibility on every loop

On the original edge cliques the zero test is entrywise reduction, with the indicated star deletion for \(\bar Q(e)\).
Each \(E_h\) in the finite graph is still a dyadic direct summand, contains \(Rj\), and has an automorphism preserving this line pointwise.
Thus the kernels of reduction restricted to the edge are invariant under \(\theta_h\) in both directions.
For the last entry off the star in \(\bar Q(e)\), this is exactly the test modulo \(bE_h+Rj\).
On an auxiliary edge the reduced coordinates satisfy the same conditions (9) in the finite modules.
Doubling the indicated first row parameter is invertible modulo \(b\), and all other coordinates are unchanged.
All acting coordinates of the edges are fixed by their loop maps.
These checks induce isomorphisms on the finite edge images in the finite vertex group.

We also need each prescribed vertex exclusion to survive.
For a tested clique, if the graph part \(x\) is outside the clique product, let \(\rho\) be deletion onto that product.
Include a reduced word for \(x\rho(x)^{-1}\ne1\) in the list for (10), increasing \(k\) before choosing \(b\).
Its nonidentity image proves that the image of \(x\) is not in the clique image, by the algebra retraction.
Inside the clique, any failure of the original edge coordinate tests or of (9) is retained by all sufficiently large odd reductions.
Use a nonzero component on the free complement in the original case, or the prescribed zero entries in (9).
The omission of the last star coordinate loses no such test since every edge contains \(Z(Rj)\).
A nontrivial \(\Lambda\)-entry is already detected.
For an auxiliary edge also retain a nonidentity linear entry or nonzero first column entry whenever these are needed for exclusion.
The column here refers to the vector \(v\) in (2).
All these are finitely many conditions.
The same reductions and the chosen order of the scaling generator keep terminal nonidentity vertex words nontrivial.

Consequently mapping to the multiple HNN extension of the finite vertex image preserves the required reduced words.
The [finite path argument of C577](Yin_C_A0577_v1.md#the-permutation-model) separates them in a finite image and can keep the entire finite vertex group injective.
This proves both residual finiteness assertions.
Moreover on the cover the image of \(Z(Rj)\) can be taken to be \(\mathbb Z/b\mathbb Z\) by ordinary reduction for every sufficiently large odd \(b\).
This follows from (10) on the single star coordinate and the final injection of the finite vertex group.

#### Hyperlinearity

Use the [character construction of C696](Yin_C_A0696_v1.md#hyperlinearity-with-the-central-character-specified) on this cover and its quotient by the whole star center.
The preceding proof gives exactly the two required finite images at \(b_n=2^{2n}+1\), including the deletion of all of \(Z(Rj)\) in the first image.
Thus (7) of C696 gives finite-image monomial models for \(Q(e)\) and proves hyperlinearity.
Equivalently one can use [Thom, Remark 3.5, p. 205](../literature/pdf/Tho10.pdf#page=11) on the central quotient of the residually finite cover, as checked there.

### The two implications involving soficity

#### Detecting the involution

Suppose \(Q(e)\) maps to a sofic group with \(Z(j)\) surviving.
In the clique \(C_*\) take the integral span \(D_0\) of the basis on all those sites.
The image of \(B(D_0)\), using integral columns, is a quotient of the same group as in [the order comparison of C696](Yin_C_A0696_v1.md#a-sofic-image-detecting-the-involution-forces-halting).
Every \(\Lambda\)-test letter fixes \(j\) and the integral acting entries and takes the relevant sums at site \(1\) to their translates within the clique.
The original loops prescribe exactly the same conjugations of the smaller groups \(B(\mathbb Z y)\) inside the image of \(B(D_0)\).
This suffices for [C556](Yin_C_A0556_v1.md#statement) because all these images have property (T) as in C696.
In particular \(k_\xi(j)=1\) with probability tending to one.
No hypothesis about the remaining columns or additional loops is used in the test.
Hence the comparisons (8)–(9) of C696 give the coloring, and [C585](Yin_C_A0585_v1.md#conclusions) gives halting.

On \(J_e\), scaling **both** the row and last entries by two, fixing columns, \(L,\Lambda,t\) and all loop letters, is an automorphism.
This scaling is different from (4).
It commutes with (2) and (4) and preserves both the original and the auxiliary edges with their respective maps.
For the auxiliary edges the third Heisenberg pair has its row and center both doubled while its column is fixed, as required by (3).
Halving gives the inverse on the cover.
The induced epimorphism of \(Q(e)\) has kernel generated by the involution, and the kernels of its powers exhaust \(Z(Rj)/Z(2\mathbb Zj)\).
Thus the [common kernel argument in C696](Yin_C_A0696_v1.md#the-common-kernel-in-the-nonhalting-case) gives (1) for nonhalting machines, using residual finiteness of \(\bar Q(e)\).

#### Exact colorings with integral columns

For the forward implication assume an exact coloring on a nonempty finite \(\Lambda\)-set \(X\).
We first omit all auxiliary loops and the scaling letter \(t\), and take integral columns.
Specifically let \(P_0\) have vertex
\[
           (N_\Gamma/Z(2\mathbb Zj))\rtimes(T_{\mathbb Z}\times\Lambda),
             \qquad T_{\mathbb Z}=\mathbb Z^3\rtimes L ,
\]
where \(Z(2\mathbb Zj)\) lies at the star.
Use just the original loops, with incident groups \(B(E_h)/Z(2\mathbb Zj)\) and the same maps on the additive entries.
We verify soficity by combining the [two reductions of C696](Yin_C_A0696_v1.md#two-reductions-with-different-roles) with the [finite graph argument in C588](Yin_C_A0588_v1.md#the-finite-coloring-and-edge-images).

As in C696 choose finite images \(\Lambda_n\) through which the coloring action factors, separating the required finite lists of positions, their incidences and the positions \(1,S\).
Replace the graph by the finite graph on \(\{*\}\sqcup\Lambda_n\), keeping the acting group \(\Lambda\) through that action.
The maps to these groups separate each finite table eventually.
Indeed the tests for reduced syllables and their containment in the original clique are unchanged, as in the proof for (10).
The quotient on the star last coordinate is identical at every step.
The kernel of the projection of the new group onto \(\Lambda_n\) has vertex
\[
               \big((N_n/Z(2\mathbb Zj))\rtimes T_{\mathbb Z}\big)
                                \times\Lambda_0,
                 \qquad \Lambda_0=\ker(\Lambda\to\Lambda_n),
\]
where \(N_n\) denotes the new graph product before the central quotient.
Its loops are the translates \(f=c h c^{-1}\) and its incident groups are the translates on \(E_f=c E_{h,n}\), with maps \(\theta_f=c\theta_h c^{-1}\).
This is the kernel calculation of [C588](Yin_C_A0588_v1.md#two-kernels-of-finite-quotients).
The only change in that normal form argument is the star relation, which belongs to every edge and hence leaves the pinch tests on lifts unchanged.

Use \(P\) of C696 (10) on the additive module \(D_n\) of the finite graph, with the same indicator functions.
Let \(M_f\) and \(\Omega\) be the triangular maps and finite right Følner sets in the [coloring calculation](Yin_C_A0696_v1.md#the-coloring-states).
For the internal transitions \(m\mapsto m'=mM_f^{-1}\) we have
\(m'P\theta_f(y)=mP(y)\) for \(y\in E_f\).
Choose finitely many test words with reductions and retain their needed paths as there.
Choose the lattice \(D^{(q)}\) of denominator \(2^q\) containing all required entries of the graph syllables and both sides of the pinches.
It gives a subgroup of the vertex, because all columns here are integral.
The graph product on the smaller site groups embeds by the same syllable normal form.

For state \(m\) take the following two maps on the graph part of this subgroup, described on lifts.

1. Delete the last star coordinate and use (10) modulo a large odd prime \(b\).
   This retains all row coordinates at the star.
2. Sum the site vectors in the additive group \(M(D^{(q)})\) and apply \(mP\) in each of the four slots, reducing the entries modulo the additive subgroup \(2\mathbb Z^{2|X|}\) as in (12) of C696.

Both are homomorphisms on the graph product and both kill \(Z(2\mathbb Zj)\).
The first has the action (2) through reduction modulo \(b\).
The second has a finite additive image since all involved linear maps are fixed on a finite-rank lattice, and is equivariant under (2) with integral columns by additivity in the four slots.
Consequently we can reduce \(T_{\mathbb Z}\) modulo a common multiple of \(b\) and the exponents of all the second images, enlarged to preserve any required nonidentity tests of acting entries.
Take a fixed finite quotient of \(\Lambda_0\) separating its required tests.
Use these actions and the two maps together, taking the finite vertex image at each state.

On an edge clique the first kernel test is exactly reduction of each row entry modulo \(bD_n\), and of the last entry modulo \(bD_n+Rj\), by the clique calculation for (10).
The kernels on \(E_f\) before the lattice cut are \(bE_f\) and \(bE_f+Rj\), respectively.
Both are preserved in both directions.
For the second map the two values are equal across the state transition.
Thus the [edge kernel calculation of C696, (13)](Yin_C_A0696_v1.md#two-reductions-with-different-roles) applies to the lattice cut \(E_f\cap D^{(q)}\cap\theta_f^{-1}(D^{(q)})\) and its image, with the central quotient.
A vertex word of nontrivial image after deleting the last star coordinate is detected by (10) or the acting entries.
If the deletion kills the whole word it consists only of a last star entry, and any nonidentity one is detected by the second map since \(mP(j)=(0,\mathbf 1)\).
For exclusion from the edge clique use the deletion retraction argument after (10).
It applies also after killing the last star coordinate because the star belongs to every edge clique.
Inside a clique the nonzero component on a free complement of \(E_f\) is retained by the first reduction, since \(Rj\subseteq E_f\).
This also proves all required translated edge exclusions.
Take the degree cutoff and the odd prime to cover the finite lists simultaneously.

For exclusions with nonidentity acting coordinates use the separating image of the relevant entry, in particular the finite image of \(\Lambda_0\).
The finite images and edge isomorphisms therefore satisfy both hypotheses in the [permutation approximation of C696](Yin_C_A0696_v1.md#the-permutation-approximation).
Using a multiple HNN extension of their finite product for internal transitions and its finite permutation image on the required paths gives the same multiplication and separation tests.
This proves soficity of the kernel.
Passing to the finite extension by \(\Lambda_n\) and then taking the finite tables separated by the successive graph maps gives soficity of \(P_0\), exactly as there.

#### Restoring the dyadic columns and the extra loops

Let \(P_R\) be defined as \(P_0\) with columns in \(R^3\), still without \(t\) or any auxiliary loops.
The map \(P_0\to P_R\) is injective.
Indeed the enlarged incident groups meet the old vertex in exactly the original incident groups since the column coordinate is unrestricted in each of the two constructions.
Thus a reduced word stays reduced.
The action (4), fixing the original loop letters, defines an automorphism \(\beta\) of \(P_R\) since it fixes the star center and commutes with the edge maps.
Then
\[
                  \beta^{-1}(P_0)\subseteq P_0,\qquad
                  P_R=\bigcup_{l\ge0}\beta^l(P_0).
\]
To see the equality, move any fixed finite list of column entries to the integral lattice by applying \(\beta^{-l}\) for sufficiently large \(l\).
All row entries are dyadic already and stay dyadic.
Thus \(P_R\) is sofic by restriction of finite tests to one subgroup in the union.
Adjoining \(t\) with the original loops as above gives exactly \(P_R\rtimes_\beta\mathbb Z\), since the extra edge relation is commutation of \(t\) with each original loop letter.
This group is sofic by [the cyclic extension argument of C555](Yin_C_A0555_v1.md#two-generators-suffice).
For instance it embeds in the unrestricted wreath product by the shift using coordinates \(\beta^{-k}(g)\) at \(k\in\mathbb Z\).

Finally adjoin the auxiliary loops successively.
Each incident group is the image of \(A_y\) after division by \(Z(2\mathbb Zj)\).
It is solvable by (5), hence amenable.
For clarity we give the general HNN implication used here.
Given a sofic group \(P\) with an isomorphism of two amenable subgroups, the group with letter \(s\) satisfying \(s a s^{-1}=\theta(a)\) is a semidirect product by \(\mathbb Z\) with kernel generated by the copies \(s^l P s^{-l}\) for \(l\in\mathbb Z\).
That kernel is the group on a line of copies \(P_l\), with \(a\in P_{l+1}\) identified with \(\theta(a)\in P_l\) along the specified edge.
Indeed shifting the indices defines an automorphism of the line group, and adjoining this shift gives inverse presentations to the HNN presentation by \(g\in P_l\mapsto s^l g s^{-l}\) and the inclusion at \(l=0\).
The line group is the increasing union of the groups on finite intervals by the normal form for amalgamated products.
Each is sofic by repeated use of [Elek and Szabó, arXiv:1010.3424v2, Theorem 1, p. 2](../literature/pdf/ES10--arxiv-v2.pdf#page=2) on arbitrary amenable amalgams of sofic groups.
We checked that statement on 15 December 2026 UTC and use it at statement level for these countable groups.
The line argument also follows the [kernel calculation in Collins and Dykema](../audits/literature/CD11/Yin_U001.md#kernel-mechanism-and-limits), whose stated HNN corollary assumes monotileable amenability.
The cyclic extension gives the HNN conclusion.
All the incident maps in the present induction remain embeddings, since the base embeds at each step.
This completes the proof that \(Q(e)\) is sofic whenever an exact coloring exists.

### The selected groups

The only machine-dependent inputs used in the [diagonal choice of C696](Yin_C_A0696_v1.md#a-single-choice-imposing-the-integral-bounds) are the effective flag test and word algorithms, the exclusion of a flag and soficity in the halting case, and the converse from a sofic image detecting the involution.
All hold here.
Use the same program construction with the present \(Q(e)\) in every test, including all finite mixed direct products and the indicated cyclic wreath operations.
If the semidecision accepted at the code of the diagonal program, all its associated machines would halt.
The preceding argument would then give no flags and soficity of every starting group, hence no determinant failure anywhere in the tested list, a contradiction.
Therefore the construction supplies the stated family of finite presentations.
Every member has the claimed finite-image unitary models and every group in the tested list satisfies \(D\).
The same product argument as in C696 gives \(D\) with any additional sofic factor.
The list before that last product contains every cyclic wreath product required in the [two evaluations in C587](Yin_C_A0587_v1.md#two-evaluations-of-an-inverse), giving the asserted evaluation and stable finiteness conclusions as in C696.
For any explicit nonhalting index, (1) follows from the detection implication and the doubling epimorphism.
In particular the group is hyperlinear and nonsofic.

In every member of the family the indicated central group contains elements of every order \(2^n\), \(n\ge1\).
The proof gives neither a general determinant inequality on all hyperlinear groups nor an image of either previously specified dyadic group preserving the involution of that group.

## Current assessment

[Selected decision](#decision-reviewed-finite-presentations)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-15T22:25 |
| status | open |
| reason | The graph product and two independent scalings give a finite list of relations while retaining all diagonal tests. The proof and its inputs await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite presentations, all the clauses of C696 for this new family, evaluation and stable finiteness. |
| argument | [Argument](#argument) | Vertex, loops, finite presentation, word problem, finite models, common kernel, both implications on soficity and the diagonal choice. |
| argument | [Finite presentation](#a-finite-presentation) | Mixed commutators at all dyadic levels, central entries and sufficiency of the finite lists. |
| argument | [Selected groups](#the-selected-groups) | Choice of the programs and all asserted determinant and modular conclusions. |
| dependency | [C696](Yin_C_A0696_v1.md#statement) | Conclusion to be strengthened, machine data, edge modules and maps, order comparison, central characters, coloring, edge kernels and [simultaneous tests](Yin_C_A0696_v1.md#a-single-choice-imposing-the-integral-bounds) with all their indicated inputs. |
| dependency | [C585](Yin_C_A0585_v1.md#conclusions) | Fixed group, complexity, coloring implications and flag test as in C696. |
| dependency | [C586](Yin_C_A0586_v1.md#the-patterns-and-the-sites) | Graph of sites, normal forms, [starting presentations](Yin_C_A0586_v1.md#a-finite-presentation) and [word algorithm](Yin_C_A0586_v1.md#the-polynomial-word-algorithm). |
| dependency | [Antolín and Minasyan](../literature/pdf/AM15--arxiv-v3.pdf#page=7) | Section 2.2, Theorem 2.2 on reduced words of graph products. |
| dependency | [C588](Yin_C_A0588_v1.md#a-finite-algebra-for-the-graph-product) | Finite algebra, [kernel presentation](Yin_C_A0588_v1.md#two-kernels-of-finite-quotients) and edge images. |
| dependency | [C577](Yin_C_A0577_v1.md#the-permutation-model) | Finite permutation action separating prescribed paths with injection of the finite vertex group. |
| dependency | [C556](Yin_C_A0556_v1.md#statement) | Simultaneous laws on the property (T) images. |
| dependency | [C555](Yin_C_A0555_v1.md#two-generators-suffice) | Shift action and cyclic extension for sofic groups. |
| dependency | [Elek and Szabó](../literature/pdf/ES10--arxiv-v2.pdf#page=2) | Theorem 1 on amalgamation over an amenable subgroup. |
| dependency | [C587](Yin_C_A0587_v1.md#two-evaluations-of-an-inverse) | Two evaluations and stable finiteness. |
| support | [Thom](../literature/pdf/Tho10.pdf#page=11) | Central quotient comparison in Remark 3.5. |
| support | [Collins and Dykema](../audits/literature/CD11/Yin_U001.md#kernel-mechanism-and-limits) | Kernel method, with the original scope of the HNN corollary. |

### Decision reviewed-finite-presentations

| Field | Value |
| --- | --- |
| date | 2026-12-15T22:38 |
| status | proved |
| reason | The two scalings and the additional amenable edge groups make the presentation finite without changing the order comparisons. The finite presentations apply to the starting groups and the covers. The other constructions have precisely the determinant or residual finiteness assertions specified in the argument. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite presentations, all the clauses of C696 for this new family, evaluation and stable finiteness. |
| argument | [Argument](#argument) | Vertex, loops, finite presentation, word problem, finite models, common kernel, both implications on soficity and the diagonal choice. |
| argument | [Finite presentation](#a-finite-presentation) | Mixed commutators at all dyadic levels, central entries and sufficiency of the finite lists. |
| argument | [Selected groups](#the-selected-groups) | Choice of the programs and all asserted determinant and modular conclusions. |
| dependency | [C696](Yin_C_A0696_v1.md#statement) | Conclusion to be strengthened, machine data, edge modules and maps, order comparison, central characters, coloring, edge kernels and [simultaneous tests](Yin_C_A0696_v1.md#a-single-choice-imposing-the-integral-bounds) with all their indicated inputs. |
| dependency | [C585](Yin_C_A0585_v1.md#conclusions) | Fixed group, complexity, coloring implications and flag test as in C696. |
| dependency | [C586](Yin_C_A0586_v1.md#the-patterns-and-the-sites) | Graph of sites, normal forms, [starting presentations](Yin_C_A0586_v1.md#a-finite-presentation) and [word algorithm](Yin_C_A0586_v1.md#the-polynomial-word-algorithm). |
| dependency | [Antolín and Minasyan](../literature/pdf/AM15--arxiv-v3.pdf#page=7) | Section 2.2, Theorem 2.2 on reduced words of graph products. |
| dependency | [C588](Yin_C_A0588_v1.md#a-finite-algebra-for-the-graph-product) | Finite algebra, [kernel presentation](Yin_C_A0588_v1.md#two-kernels-of-finite-quotients) and edge images. |
| dependency | [C577](Yin_C_A0577_v1.md#the-permutation-model) | Finite permutation action separating prescribed paths with injection of the finite vertex group. |
| dependency | [C556](Yin_C_A0556_v1.md#statement) | Simultaneous laws on the property (T) images. |
| dependency | [C555](Yin_C_A0555_v1.md#two-generators-suffice) | Shift action and cyclic extension for sofic groups. |
| dependency | [Elek and Szabó](../literature/pdf/ES10--arxiv-v2.pdf#page=2) | Theorem 1 on amalgamation over an amenable subgroup. |
| dependency | [C587](Yin_C_A0587_v1.md#two-evaluations-of-an-inverse) | Two evaluations and stable finiteness. |
| support | [Thom](../literature/pdf/Tho10.pdf#page=11) | Central quotient comparison in Remark 3.5. |
| support | [Collins and Dykema](../audits/literature/CD11/Yin_U001.md#kernel-mechanism-and-limits) | Kernel method, with the original scope of the HNN corollary. |
| dependency | [C590 on fields](Yin_C_A0590_v1.md#evaluation-at-every-prime) | The characteristic-zero part of the stable finiteness consequence uses the embedding of a finitely generated field in the complex numbers. This is also the field input selected in C696. |
| support | [Ozawa](../literature/pdf/Oza04.pdf#page=23) | Proposition 7.1 for general countable groups. |
| support | [Pestov](../literature/pdf/Pes08.pdf#page=20) | Theorem 8.5 for general countable groups. The [Rădulescu comparison](../literature/pdf/Rad08.pdf#page=4) alone assumes infinite nonidentity conjugacy classes. |
| review | [R648](../audits/reviews/Yin_R_A0648_v1.md#finding) | Independent review of the fixed proposal, full new construction, both directions of the soficity test, all diagonal consequences and the scope of the inputs. |
