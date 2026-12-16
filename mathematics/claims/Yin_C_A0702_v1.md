---
author: Yin
---

# Integral complex ranks on the torsion-free hyperlinear groups and their mixed products

A delegated researcher for Yin obtained this argument on 15 December 2026 UTC for [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0007](../tasks/Yin_T_A0007_v4.md#contract), continuing [the torsion-free construction](Yin_C_A0700_v1.md#statement) and [the work on products](../strategies/Yin_S_A0032.md#finite-presentations-and-the-remaining-product-question).
It adds the rank conclusion of [C590](Yin_C_A0590_v1.md#products-wreath-products-and-rational-evaluations) to that particular hyperlinear family.
We keep the same program and its determinant tests.

The subgroup centralized by the new letter in C700 is not separable in the vertex.
Its intersection with the central line consists of the even integers, whereas finite images of that line have odd order.
Removing one cyclic action allows a union of subgroups where the required separation does hold.
The [intersection rings of C382 v9](Yin_C_A0382_v9.md#intersection-and-agreement) let us use that separation inside each subgroup without identifying the intersection with the division closure of the edge group.
For the remaining loops we use a commensuration and the transfer for a fixed subgroup in [C460](Yin_C_A0460_v1.md#transfer-across-amalgamated-products).

## Statement

For a discrete group \(A\), use left convolution, rank equal to the trace of the range projection and the canonical group trace summed on matrix diagonals.
Say that \(A\) has integral ranks when
\[
           \operatorname{rk}_A X\in\mathbb Z\qquad
              (X\in M_{m,n}(\mathbb C A),\ m,n\ge1).
\]
Write \(D(A)\) for the integral determinant bound with zero singular values omitted, in [the convention of C700](Yin_C_A0700_v1.md#statement).

Let \(K(e)\) denote [the kernel in C700, (8)](Yin_C_A0700_v1.md#a-centralizing-letter-and-two-descriptions-of-its-group) for any machine with nonempty pruned list.
Use \(K_i\) for the groups at [the selected indices of C700](Yin_C_A0700_v1.md#the-diagonal-choice), \(W(K_i)\) for its intermediate groups (13) and \(B_i\) for its two-generator groups.
Allow an extra factor \(T\) whose every finite multiplication table embeds in some \(I+3M_d(\mathbb Z_3)\), with \(d\) depending on the table as in [C559](Yin_C_A0559_v1.md#statement).

1. Each \(K(e)\times T\) has integral ranks, even before selecting the indices, with no hypothesis about an exact coloring or \(D(K(e))\).
2. Every nonempty finite direct product of the \(K_i,W(K_i),B_i\), with repetitions and different indices allowed, has integral ranks, also after multiplication by \(T\).
   Each such product satisfies the integral determinant bound, also after multiplication by any sofic group.
   The only determinant tests needed from C700 for this rank assertion are those on mixed products of the \(K_i\), including arbitrary repetitions.

In particular the two-generator finitely presented torsion-free hyperlinear nonsofic example of C700 satisfies the [complex strong Atiyah assertion](../tasks/Yin_T_A0001_v1.md#contract) on all its finite direct powers.
It retains its polynomial word algorithm and the description of the common kernel of all maps to sofic groups as a finite product of free groups.
For each product with integral ranks its affiliated division closure is a division ring by [the criterion in L1](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface).
No assertion of integral ranks on the products with arbitrary sofic factors or on the cyclic lamp constructions is intended.

The argument also gives a [general transfer](#the-intermediate-hnn-extensions).
For countable groups \(P,Y\), suppose \(P\times Y\) has integral ranks and the finite residual of \(P\) contains no nonidentity element with a finite conjugacy class in \(P\).
Then \((P*F_m)\times Y\) has integral ranks, as does \(W(P)\times Y\) of (13) for any given finite marking of \(P\).
Here \(F_m\) is a free group of any finite rank.
These transfers need no determinant hypothesis.

## Argument

### The graph criterion

Write \(M_A=\mathcal N(A)\), \(U_A=L^0(M_A)\) and \(\mathscr D_A\) for the actual division closure of \(\mathbb C A\) in \(U_A\).
For \(A\) with integral ranks this is also the regular closure and its rank closure by [C417](Yin_C_A0417_v1.md#comparing-two-projection-lattices) and the division criterion.
Indeed a division ring closed under the adjoint is regular and its distinct elements have rank distance one.
The condition of integral ranks implies torsion-freeness by averaging a finite cyclic subgroup.
We use [actual inclusions for subgroups](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients), preserving regular ranks and actual inverses.

For \(C\le A\) put \(E_A(C)=\mathscr D_A\cap U_C\).
For a finite matrix projection \(p\) over \(M_C\), let \(p_s^A\) be the largest maximizing projection in its size for
\[
       \operatorname{tr}(p\wedge Y)-s\operatorname{tr}Y,\qquad
                           Y\text{ over }\mathscr D_A,\quad 0<s<1.
\]
We use the following incidence condition.
For each \(p\) as above,
\[
                     p_s^A\text{ is over }M_C
                              \quad\text{for almost all }s.         \tag{1}
\]
Indeed the entries then lie in \(E_A(C)\), so this is precisely agreement with that ring in [C382 v9, (1)](Yin_C_A0382_v9.md#intersection-and-agreement).
At integral ranks, for fixed \(p\) the maximizing projection is unique and constant locally except at finitely many parameters, by the [finite trace argument there](Yin_C_A0382_v9.md#intersecting-the-subgroups-with-agreement).
Thus the almost everywhere condition suffices.
Suppose all vertices have integral ranks, (1) holds at each incidence and each edge identification takes the two intersection rings onto one another.
Then the graph group has integral ranks by [C382 v9, graph conclusion 1](Yin_C_A0382_v9.md#graphs-and-their-two-coefficient-choices).

Here are three ways we will verify the conditions.

* Full equality of filtrations for \(C\le A\) in [C417](Yin_C_A0417_v1.md#conclusions) gives (1) and \(E_A(C)=\mathscr D_C\).
  The latter follows from (3) there.
  Edge isomorphisms therefore identify the rings when both incidences have full equality.
* A separable \(C\) in \(A\) has (1) by C382 v9.
  Separability means that each element outside \(C\) stays outside the image of \(C\) in some finite quotient.
  An edge isomorphism extending to an isomorphism of finite-index subgroups containing the two incident subgroups identifies the intersection rings by [C382 v9, (3)](Yin_C_A0382_v9.md#the-two-graphs-of-division-rings).
  The identity on a single incident subgroup always identifies the rings.
* Suppose \(C\le A_m\le A\) for an increasing sequence with union \(A\), and (1) holds for each \(C\le A_m\).
  Then (1) holds for \(C\le A\).
  Indeed \(\mathscr D_A=\bigcup_m\mathscr D_{A_m}\), since this union is a division ring containing \(\mathbb C A\), and all inverses are actual.
  For fixed \(p\), discard the exceptional parameters for all the \(A_m\) and for \(A\), including any failures of uniqueness.
  Each remaining \(p_s^A\) belongs to a matrix ring over some \(\mathscr D_{A_m}\), so maximizes there as well and is over \(M_C\).
  Also, if \(C\le A'\le A\), (1) holds in \(A'\) and \(A'\le A\) has full equality, then (1) follows immediately in \(A\).

The last two methods do not assert \(E_A(C)=\mathscr D_C\).
We will use agreement with \(\mathscr D_C\) only where proved.

### A graph for the torsion-free kernel

Use the [vertex and loops of C697](Yin_C_A0697_v1.md#the-graph-and-the-scaling) at a machine as in the statement.
Recall the symbols \(R=\mathbb Z[1/2]\), \(L=\mathrm{SL}_3(\mathbb Z)\), \(T_R=R^3\rtimes L\), the action group \(\Lambda\) of [C585](Yin_C_A0585_v1.md#the-ambient-group-and-its-congruence-kernel), the graph product \(N_\Gamma\) of additive site modules and the vertex
\[
             V=\big(N_\Gamma\rtimes(T_R\times\Lambda)\big)
                                      \rtimes\langle t\rangle .
\]
The graph has all sites in \(\Lambda\) and a star adjacent to all others.
For the finite set \(S\) of test letters, the set \(C_*=\{*\}\cup\{1\}\cup S\) is a clique.
The star module is \(M(Rj)=(Rj)^3\oplus Rj\).
In particular \(z=Z(j)\) is a generator of an integral subgroup of the last entry at the star.
The letter \(t\) doubles site rows and halves columns of \(T_R\), preserving last entries and fixing the other acting entries.
Write \(J\) for the group after adjoining all the loops to \(V\).

Let \(L_0,\Lambda_0\) be the two finite-index congruence kernels in [the definition of \(J_0\) in C700](Yin_C_A0700_v1.md#inputs-before-the-machine-is-chosen).
Use \(\Theta=B(\mathbb Z)\), \(z'=Z_\Theta(1)\), \(\Theta_0\) as in [C700, (3)](Yin_C_A0700_v1.md#a-second-central-generator).
For subgroups \(P\le J\), \(D\le\Theta\) containing \(z^2,z'\) respectively, abbreviate their central product by
\[
                   P\circ D=(P\times D)/
                          \langle(z^2,(z')^{-1})\rangle .
\]
These central products embed in \(J\circ\Theta\) since the whole kernel is already in \(P\times D\).
Write
\[
 \begin{split}
       T_R^0&=R^3\rtimes L_0,\qquad
       V_0=\big(N_\Gamma\rtimes(T_R^0\times\Lambda_0)\big)
                                             \rtimes\langle t\rangle,\\
       A&=V_0\circ\Theta_0 .
 \end{split}                                                         \tag{2}
\]
The copy of \(L_0\) in \(T_R^0\) is separate from the linear congruence kernel in \(\Theta_0\).

By the presentations in C697 and C700 the group \(H\) of C700, (5), is a multiple HNN extension on the single vertex \(V\circ\Theta\).
For each original loop \(h=b_u,d_{u,\alpha}\), the incident subgroup is
\((B_R(E_h)\rtimes\langle t\rangle)\circ\Theta\).
For the auxiliary loop \(s_y\) it is \(A_y\circ\Theta\), where \(A_y\) is [C697, (5)](Yin_C_A0697_v1.md#the-loops).
Use the maps there on the first factor and the identity on \(\Theta\).
These give automorphisms of the incident groups since all fix \(z^2\).
There is also a loop \(x\) centralizing \(\Theta\).
Indeed the original and auxiliary relations on \(\Theta\) give its commutation with all of \(J\), and the identified central entries belong to the vertex.
This recovers exactly (3) and (5) of C700.

The finite quotient defining \(K(e)\) is the product of the linear congruence images from \(L,\Theta\) and the image of \(\Lambda\).
It kills the loop letters.
The kernel \(K(e)\) has **one vertex** \(A\).
Its loops are conjugates \(c h c^{-1}\) of the preceding loop letters, with the following subgroups before conjugation by \(c\).

1. For an original loop, take \(c\) in a transversal in \(\Lambda\) of \(\Lambda/\Lambda_0\) and use
   \[
        C_h=\left((M(E_h)\rtimes T_R^0)
                                  \rtimes\langle t\rangle\right)\circ\Theta_0 .
                                                                    \tag{3}
   \]
2. For each auxiliary loop and for \(x\), take \(c\) in the product of that transversal and a transversal in \(L\) of \(L/L_0\).
   The subgroups are respectively \(A_y\circ\Theta_0\) and \(\Theta_0\).

All maps are the indicated restrictions, conjugated by the same \(c\) at both ends.
To verify this description, take representatives in the vertex for the finite quotient as products from the three acting groups.
They can be moved to the right in a word by recording a kernel vertex factor at a vertex step and a conjugated loop at a loop step.
Every \(\Theta\)-representative commutes with every loop, and \(L\)-representatives also commute with the original loops.
The remaining representatives are exactly the choices of \(c\) above.
This proves generation.
Between expanded opposite letters of type \(h\) a pinch requires \(c^{-1}v c'\) to lie in the full incident subgroup for \(v\in A\).
Projection to the finite quotient forces \(c=c'\), since the missing coordinates in the edge image are precisely those chosen in \(c\).
The remaining requirement is membership in the stated conjugated subgroup.
Therefore a reduced word with a loop remains reduced in \(H\), proving the presentation by [the same normal form argument as in C588](Yin_C_A0588_v1.md#two-kernels-of-finite-quotients).

Conjugation by each \(c\) gives an automorphism of \(A\) by normality in \(V\circ\Theta\).
It suffices to establish (1) and compatibility on the listed groups before conjugating.
In the product \(K(e)\times Y\) with an extra group \(Y\), take \(A\times Y\) and the products of all incident subgroups with \(Y\), extending each edge map by the identity on \(Y\).
The presentation gives that product since the loops then commute with \(Y\).

### Ranks on products of the vertices

Take any finite number of vertices (2), allowing different machines and repetitions, and the extra factor \(T\) of the statement.
It suffices throughout to use a finitely generated subgroup of \(T\) containing all the labels of the matrix under test.
Thus all groups below can be taken countable.

First omit \(t\) from each vertex, calling the resulting subgroup \(A^\circ\).
Use \(T_{\mathbb Z}^0=\mathbb Z^3\rtimes L_0\) for the action group in \(\Theta_0\).
The action group of \(A^\circ\) is
\[
                        Q_0=T_R^0\times T_{\mathbb Z}^0\times\Lambda_0 .
\]
Indeed use the semidirect product coordinates of [C697, (2)–(3)](Yin_C_A0697_v1.md#the-vertex) on both sides of the central product.
The star in \(N_\Gamma\) is a direct factor.
Combining it with the row and last entry of \(\Theta_0\) replaces it by the additive group
\[
                 R^3\oplus\mathbb Z^3\oplus R,\qquad
                   (u,u',a),\qquad a=c+2c',                         \tag{4}
\]
where the two old last entries are \(c,c'\).
The kernel on this pair of entries is exactly \(\mathbb Z(2,-1)\).
Here the last entry in the additive site module precedes the column factor, as in C697.
In particular the law at this site is addition, with all columns retained in \(Q_0\).
For \((v,\ell)\in T_R^0\) and \((v',\ell')\in T_{\mathbb Z}^0\) the action on (4) is
\[
 (u,u',a)\longmapsto
     (u\ell^{-1},u'(\ell')^{-1},
         a-u\ell^{-1}v-2u'(\ell')^{-1}v') .                          \tag{5}
\]
The remaining sites are unchanged, with the original \(T_R^0\)-action and the site permutations by \(\Lambda_0\).
Thus \(A^\circ\) is the corresponding graph product of site groups extended by \(Q_0\) as a semidirect product.

For our list of vertices the product of their groups \(Q_0\) and \(T\) has every finite multiplication table embeddable into some \(I+3M_d(\mathbb Z_3)\).
For either column group use
\[
                    (v,\ell)\longmapsto
                    \begin{pmatrix}\ell&3v\\0&1\end{pmatrix}.
\]
This works also for dyadic columns since \(R\subset\mathbb Z_3\).
For \(\Lambda_0\) use the separating representations for the finite list from [C585](Yin_C_A0585_v1.md#the-ambient-group-and-its-congruence-kernel), and take direct sums of all the blocks.
Thus this product is torsion-free, sofic and has integral ranks by [the three-adic table argument of C588](Yin_C_A0588_v1.md#ranks-on-products-of-the-vertices).
There the matrix group input is [Jaikin-Zapirain, Corollary 1.2(4)](../audits/literature/JZ19/Yin_U001.md#torsion-free-p-adic-analytic-pro-p-groups).
One passes to the limit on each finite marking by [C476, part 3](Yin_C_A0476_v1.md#statement), using residual finiteness of the targets.

Now apply [the unipotent representation criterion of C428](Yin_C_A0428_v1.md#actions-on-finite-dimensional-spaces) to the projection of the product of the \(A^\circ\)'s and \(T\) onto the product just considered.
We verify detection with the required rational filtration for each nonidentity element of the kernel.
Choose one vertex where its graph word is nontrivial and act trivially on the other factors.
Send the sites to a finite graph as in [C588](Yin_C_A0588_v1.md#finite-graphs-of-sites), keeping the star and the action group \(Q_0\) and using a finite quotient of \(\Lambda\) on the other sites.
The quotient need only separate the finitely many labels and the adjacency tests in that reduced word.
Such quotients exist by [the finite site argument in C697](Yin_C_A0697_v1.md#passing-to-a-finite-graph).
Adjacent sites map to adjacent or equal sites, so the resulting map on graph groups is a homomorphism, and the chosen reduced word stays reduced.

Use the [truncated rational algebra of C588, (3)](Yin_C_A0588_v1.md#a-finite-algebra-for-the-graph-product) on this finite graph, with the seven rational coordinates of (4) as the new star variables.
That argument uses linearity at a site and independence of the words up to swaps at adjacent sites.
Both hold here.
Explicitly, products of two variables of the same site vanish and variables of adjacent sites commute.
Cut off degrees above the syllable length of the chosen reduced word.
A site vector goes to one plus its linear form, and the top term of the reduced word is the product of the corresponding forms.
Choosing a nonzero coordinate in each gives a surviving word, with coefficient the product of the chosen coefficients since the order of occurrences at each site is fixed.
Thus left multiplication by the resulting unit detects the element on the identity of the algebra.
The action of \(Q_0\) by graded algebra automorphisms gives a representation of the semidirect product by equivariance.

The filtration by degree at least \(b\) has successive quotients with actions factoring through \(Q_0\).
On degree one, the nonstar variables give the tensor product of a four-dimensional representation and a finite permutation representation.
The star variables have an invariant last coordinate line, and by (5) the quotient is the sum of the two three-dimensional row representations.
This gives condition (F) of C428.
Each higher degree is an equivariant quotient of the tensor power of degree one, and degree zero is trivial.
Use the [tensor and quotient properties in C428](Yin_C_A0428_v1.md#operations-on-the-representations).
This verifies the criterion and gives integral ranks for the product with the \(t\)'s omitted.

In each factor \(t\) fixes \(z^2\) by C697 and acts trivially on \(\Theta_0\), so omitting it leaves the kernel of the exponent homomorphism onto \(\mathbb Z\).
Restore these generators successively, acting trivially on other factors.
Integral ranks pass through every such cyclic extension by [C509, (1)](Yin_C_A0509_v1.md#statement).
For a group-ring matrix shift the exponents to a nonnegative interval and take the matrices of the finite sections there.
These have entries in the complex group algebra of the preceding group.
The rank on the extension is a limit of differences of two of their integer ranks.
This gives the required integral ranks on the vertex products with \(T\).
The vertices are residually finite since they embed in the [residually finite central products of C700](Yin_C_A0700_v1.md#a-second-central-generator).

### The centralizing loop and the auxiliary loops

For the three types of edge let \(Y\) be countable and suppose \(A\times Y\) has integral ranks.
In this section no determinant hypothesis on \(Y\) is needed.

#### The subgroup centralized by \(x\)

Here the required incidence is
\[
                        \Theta_0\times Y\le A\times Y .              \tag{6}
\]
It is not separable.
The element \(z\) lies outside \(\Theta_0\) by [C700, (3)–(4)](Yin_C_A0700_v1.md#a-second-central-generator), whereas in every finite image of \(A\) it belongs to the subgroup generated by \(z^2=z'\), by the odd order argument for \(Z(Rj)\) in [C700](Yin_C_A0700_v1.md#the-finite-residual).

Since \((A\times Y)/(A^\circ\times Y)=\mathbb Z\), [C417, (6)](Yin_C_A0417_v1.md#conclusions) gives full equality for \(A^\circ\times Y\le A\times Y\).
Use its amenable quotient case, with tested subgroup equal to the kernel itself.
Inside \(A^\circ\), take a sequence \(A_m\) for \(m\ge0\), restricting the site row and column coordinates in the first factor to \(2^{-m}\mathbb Z\) and the last coordinates to \(2^{-2m}\mathbb Z\).
Keep \(L_0,\Lambda_0\) and all of \(\Theta_0\).
These are subgroups by the column term in [C697, (2)](Yin_C_A0697_v1.md#the-vertex), with the identified subgroup of (2) already present.
Their union is \(A^\circ\).

In \(A_m\) the subgroup \(\Theta_0\) is separable.
Indeed the homomorphism forgetting \(\Theta_0\) and the entire last star entry takes values in \(V/Z(Rj)\), which is residually finite by its inclusion in \(\bar Q(e)\) in [C697](Yin_C_A0697_v1.md#compatibility-on-every-loop).
This separates every element whose first component lies outside the last star line.
In the remaining case we can discard the \(\Theta_0\)-component for this membership test.
For an element on the line written \(Z(rj)\), membership in \(\Theta_0\) is exactly \(r\in2\mathbb Z\).
Delete all sites other than the star and forget \(\Lambda_0\) on the first component.
Scale the remaining row and column by \(2^m\) and the last entry by \(2^{2m}\).
This is a homomorphism into the integral group on the star with its linear action, because the two scalings in the pairing multiply to \(2^{2m}\).
Reduce all those coordinates and the linear matrix modulo \(2^{2m+1}\) and kill \(\Theta_0\).
This is well-defined on the central product because \(z^2\) now maps to the identity.
On the line it kills precisely \(2\mathbb Zj\).
These tests prove separation and also work after multiplying the subgroup and overgroup by \(Y\).

Apply the increasing union observation after (1) to \(\Theta_0\times Y\le A_m\times Y\) and then the full equality for \(A^\circ\times Y\le A\times Y\).
Thus (6) has (1).
The loop uses the identity, so its two intersection rings coincide.

#### The partial doubling of one row

The subgroup \(A_y\circ\Theta_0\) is separable in \(A\).
It contains \(\Theta_0\) and the full last star line.
Modulo these, the test is precisely membership in the image of \(A_y\) in \(V_0/Z(Rj)\).
The proof in [C697, (9) and the corresponding exclusions](Yin_C_A0697_v1.md#compatibility-on-every-loop) gives a finite quotient separating every failure of membership in \(V/Z(Rj)\).
Indeed a failure of support in the indicated clique survives by the deletion retraction.
Inside the clique the zero tests on coordinates and the acting entries survive sufficiently large odd reductions, with the last star entry already unrestricted.
Since \(A_y\) lies in \(V_0\), restricting those finite quotients suffices.
We obtain (1) for the corresponding product with \(Y\).

In this case the automorphism need only extend to subgroups of finite index.
Take
\[
             d=\operatorname{diag}(1/2,1,1),\qquad
             L_1=L_0\cap d^{-1}L_0d,\qquad L_2=d L_1d^{-1}.
\]
Both \(L_1\) and \(L_2\) contain the level-six congruence subgroup of \(L\) and have finite index in \(L_0\).
In the vertex (2) replace the first linear group \(L_0\) by \(L_1\) or \(L_2\).
The resulting two finite-index subgroups are isomorphic by
\[
                  u\longmapsto u d^{-1},\qquad
                  v\longmapsto d v,\qquad
                  \ell\longmapsto d\ell d^{-1},                     \tag{7}
\]
fixing the last entries, \(t,\Lambda_0,\Theta_0\) and the factor \(Y\).
Here \(u\) is a site row in the first factor.
Equation (7) preserves the site group relations and the action in C697, (2), since \(u d^{-1}(d\ell d^{-1})^{-1}d v=u\ell^{-1}v\).
It commutes with the scaling by \(t\), and the identified central entries are fixed.
The inverse uses \(d^{-1}\).

Both subgroups contain the auxiliary edge because its first linear coordinate is trivial.
On its generators in [C697, (5)](Yin_C_A0697_v1.md#the-loops), (7) doubles \(U_1(ry)\) and fixes the column \(V_2\), the pair \(U_3(Rj),V_3(R)\), and \(t\).
This is the required edge action also for \(y=j\).
It therefore identifies the two intersection rings by C382 v9.

### The original loops with an extra direct factor

Assume now \(D(Y^r)\) for every \(r\ge1\).
We prove **full equality** of the filtrations for
\[
                            C_h\times Y\le A\times Y                 \tag{8}
\]
for each original loop, with \(C_h\) as in (3).
Thus the intersection rings are the intrinsic edge division rings, identified by the prescribed edge automorphisms.

#### Retracts with the same extra factor

First let \(G\) be any countable residually finite group and \(B\) a retract.
Then there is full equality for \(B\times Y\le G\times Y\).
Use the [retract proof of C588](Yin_C_A0588_v1.md#filtrations-at-retracts-and-at-the-loop-subgroups).
We explain the replacement of the sofic extra factor in that proof.

Write \(G=D_0\rtimes B\) with \(D_0\) the kernel of the retraction.
Take successive finite images of \(G\) eventually separating each finite set, and write \(D_j\) for the corresponding images of \(D_0\), \(j\ge1\).
Use the maps to \(D_j\rtimes B\) retaining \(B\) itself, with its action on \(D_j\) through the chosen finite image.
After multiplying by \(Y\) these maps preserve every named element of \(B\times Y\) and eventually send each element outside it to an element outside it.
Each approximating inclusion has finite index and hence full equality by [C417, (6)](Yin_C_A0417_v1.md#conclusions).

In a finite amalgam of such groups over the common \(B\times Y\), with repetitions allowed, the product factor \(Y\) commutes with the rest and is retained just once.
The remaining group is
\[
                          \left(*_a D_{j_a}\right)\rtimes B .
\]
It embeds in \(B\times\big(( *_a D_{j_a})\rtimes\Pi\big)\), where \(\Pi\) is the finite joint image of \(B\) in the automorphisms of the selected factors.
Use projection to \(B\) and the finite action in the second coordinate, which preserves the free product kernel.
Thus this remaining group is sofic by the same argument as in C588.
By [C559](Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions) the entire amalgam has \(D\), since \(D(Y)\) holds.
The pure and mixed finite amalgams in the second transfer of [C460](Yin_C_A0460_v1.md#transfer-across-amalgamated-products) consequently have rank convergence by C476, part 3.
Here and below one restricts to each finite list of names in the countable markings.
The membership tests give marked convergence by reduced words as in C460, allowing the two indices in mixed limits to vary independently.
Thus C460 applies and proves the retract assertion.

#### Finite graphs retaining the action group

Take the finite graphs of [C588](Yin_C_A0588_v1.md#finite-graphs-of-sites), using quotients \(\pi_n\colon\Lambda\to\Lambda_n\) separating the sites of \(C_*\) and eventually separating each finite list of site and adjacency tests.
Use residual finiteness of \(\Lambda\) here, with no coloring condition.
Let \(N_n\) be the graph product on these sites, before combining the star with \(\Theta_0\), and set
\[
 \begin{split}
   G_n&=\big((N_n\rtimes T_R^0)\rtimes\langle t\rangle\big)\circ\Theta_0,\\
   A[n]&=G_n\rtimes\Lambda_0 .
 \end{split}                                                         \tag{9}
\]
The action of \(\Lambda_0\) factors through \(\pi_n\), and the acting group itself remains unchanged.
The subgroup \(C_h\) embeds with the same named elements in every \(G_n\) since the clique and its basis are unchanged.
It is a retract there.
Delete sites outside the clique and project the four additive entries of its module onto the direct summand \(E_h\) along a complement.
This projection commutes with the column action, the linear action and \(t\), and fixes the last star line because \(Rj\subseteq E_h\).
Use the identity on the acting groups in \(G_n\) and on \(\Theta_0\).
The resulting map fixes \(C_h\) pointwise.

The groups \(G_n,A[n]\) are residually finite by the finite tests detailed below.
The retract argument gives full equality for \(C_h\times Y\le G_n\times Y\).
Let \(\Lambda_1\) be the kernel of the indicated finite action of \(\Lambda_0\).
Then \(G_n\times\Lambda_1\) has finite index in \(A[n]\).
The coefficient group \(G_n\times Y\) has \(D\) on every direct power by C559, and \(\Lambda_1\) is residually finite.
Apply [C459, (2)](Yin_C_A0459_v1.md#statement) with trivial amenable subgroup of \(\Lambda_1\), then finite-index equality from C417.
Transitivity gives full equality for \(C_h\times Y\le A[n]\times Y\).

The site maps \(A\to A[n]\) are the identity on the named \(C_h\) and eventually retain nonmembership in \(C_h\).
In fact the \(\Lambda_0\)-entry stays the same, and whether the graph part belongs to the clique is eventually unchanged by the reduced syllable argument in C588.
Within the clique membership in \(E_h\) on each of its four entries is unchanged.
The central identification is contained in the edge.
These facts also show that all fixed identity tests stabilize, since equality on the two combined star coordinates is the same at every stage.
They persist after adjoining \(Y\).

#### Common finite tests on the edge

We verify the other hypothesis of the second transfer of C460 by showing that each finite mixed amalgam
\[
                              *_{C_h,\,a} A[n_a]                    \tag{10}
\]
is residually finite.
Besides proving the required rank convergence after adjoining \(Y\), this includes the residual finiteness used for (9).
We need compatible finite quotients on the edge for an arbitrary finite collection of different site graphs.

In the first factor of each central product use [the finite algebra map (10) of C697](Yin_C_A0697_v1.md#a-finite-algebra-and-the-action) retaining the full last star entry, modulo the **same** sufficiently large odd prime \(b\).
Use the corresponding reductions of the column and linear matrix and the same order \(l\) for \(t\), divisible by the multiplicative order of \(2\bmod b\) and large enough for all requested exponent distinctions.
For \(\Lambda_0\) take any finite image refining its action on the sites in that graph and separating its required tests.
The truncation degree in each graph is taken large enough for the prescribed graph words.
The finite algebra construction applies verbatim to these finite graphs, with the column and linear entries restricted to \(T_R^0\).
Its map on a clique has kernel precisely entrywise vanishing modulo \(b\).
In the other factor take ordinary reduction of \(\Theta_0\) modulo \(b\).
Form the central product of the images by dividing by the cyclic group on the image of \((z^2,(z')^{-1})\), as in C700, (3).
Each central generator \(z,z'\) has order \(b\) and the indicated cyclic group meets both factors trivially.

These finite maps separate a prescribed finite list of nonidentity elements.
For the first factor modulo the whole star center the test is still available by deleting the corresponding variable.
For the second factor modulo its center use the reductions of the other entries.
If both projections vanish in the groups before reduction, the element has parameter \(r\in R\) on the last star line, and the final finite image sees exactly \(r\bmod b\).
For a prescribed list of exclusions from \(C_h\) we use that \(C_h\) contains \(\Theta_0\) and the entire star center.
It suffices to keep a nonidentity \(\Lambda_0\)-entry, exclusion from the clique or a nonvanishing complement coordinate for \(E_h\).
These are the [exclusion tests of C697](Yin_C_A0697_v1.md#compatibility-on-every-loop), using the graph algebra retraction for the second test.
All these requirements hold simultaneously for a sufficiently large choice of degrees followed by \(b\) and \(l\).

The induced kernel on \(C_h\) depends only on \(b,l\).
Indeed for a representative \((g,\eta)\), with \(g\) in the first factor of (3) and \(\eta\in\Theta_0\), vanishing means precisely that for some \(r\in\mathbb Z/b\mathbb Z\) the first reduction equals \(Z(2rj)\) and the second equals \((z')^{-r}\).
On \(g\) this tests zero \(t\)-exponent modulo \(l\), identity linear entry and zero column modulo \(b\), and equality of all four clique coordinates, modulo \(b\), to those of \(Z(2rj)\).
There is no \(\Lambda_0\)-entry on this edge.
The two tests are consequently identical in every copy of the named edge, irrespective of the degree cutoff or the ambient graph.

Given any nonidentity reduced word in (10), retain the nonmembership of its nonedge syllables, or the nonidentity of its value on the common edge for an edge-only word.
By the common kernel calculation it maps to a nonidentity word of an amalgam of finite groups over one finite subgroup.
For clarity, that word survives in a finite permutation image.
Follow its path from the identity under left multiplication in the amalgam, starting with the rightmost syllable.
Take the union of the orbits of the visited points under all the finite vertex groups.
This is a finite set with a free action of the finite common subgroup.
Enlarge by free orbits of that subgroup so the total size is divisible by all vertex orders.
For each vertex prescribe its actual action on the union of its orbits of the visited points.
The complement is a union of free common subgroup orbits and has size divisible by the vertex order.
Partition it into sets of that order consisting of whole orbits.
On each such set use a copy of the regular vertex action, identifying the common subgroup orbits equivariantly.
All vertex actions now agree on the common subgroup, and the path still ends away from the identity.
This proves residual finiteness of (10).

After adjoining \(Y\) the amalgams over \(C_h\times Y\) are the products of (10) with \(Y\).
They have \(D\) by C559.
The same reasoning with C476 as for the retract provides all pure and mixed rank limits for C460.
Applying its fixed subgroup transfer proves (8).

### Passing to the full groups

#### Products of the kernels

We have proved the following implication for any countable group \(Y\) and any unflagged \(e\).
Use \(A\) from (2) at that index.
Then
\[
  \left.
  \begin{array}{l}
    A\times Y\text{ has integral ranks},\\
    D(Y^r)\quad(r\ge1)
  \end{array}\right\}
    \quad\Longrightarrow\quad K(e)\times Y\text{ has integral ranks}.       \tag{11}
\]
Indeed all incident subgroups and their products with \(Y\) satisfy (1) with identified intersection rings, so C382 v9 applies to the graph in (2)–(3) with the other loops as specified there.

For \(Y=T\) use the initial restriction to a finitely generated subgroup, the integral vertex ranks and soficity of \(T\) on this restriction.
This proves part 1.
For a list of the selected \(K_i\), start with the corresponding product of vertices and \(T\).
Replace the vertices by the \(K_i\) one at a time.
In (11) the extra group consists of the product of the other factors.
All its powers have \(D\) by [C700, the diagonal tests](Yin_C_A0700_v1.md#the-diagonal-choice) on the \(K_i\), then C559 with the remaining vertices and \(T\) as sofic factors.
If there is no \(K_i\) yet among those factors, the extra group itself is sofic.
Hence (11) proves the mixed assertion for the \(K_i\).

#### The intermediate HNN extensions

The rank argument in [C589](Yin_C_A0589_v1.md#mixed-products-in-the-sofic-case) assumes sofic inputs.
Here is a way to handle the same intermediate group when the input need not be sofic.
For a countable group \(P\), write \(\Delta(P)\) for its subgroup of elements with a finite conjugacy class and \(R_f(P)\) for its finite residual.
Suppose
\[
            \Delta(P)\cap R_f(P)=1,\qquad
                   P\times Y\text{ has integral ranks}.             \tag{12}
\]
Then \((P*F_m)\times Y\) has integral ranks for every finite free rank \(m\).

To check this, for an input \(p\) over \(M_Y\), its maximizing projection in \(P\times Y\) is fixed by conjugation by \(P\).
The input, trace and trial ring are preserved by that conjugation.
Its entries have square-summable Fourier coefficients and are therefore supported on \(\Delta(P)\times Y\).
For a normal subgroup \(P'\) of finite index in \(P\), the subgroup \(P'\times Y\) has full equality of filtrations in \(P\times Y\).
Thus the same generic projection has support in \(P'\times Y\).
One can take a countable family of such \(P'\) with intersection \(R_f(P)\), by separating the elements of its complement one at a time.
Consequently the generic projection is supported on \(Y\) by (12), proving (1) for \(Y\le P\times Y\).
Adjoin \(m\) letters centralizing \(Y\).
The edge maps are identities, so the intersection rings are identified and C382 v9 gives integral ranks.
The presentation is exactly \((P*F_m)\times Y\).

For a marking \(h_1,\ldots,h_m\) of \(P\), now take the intermediate group [C700, (13)](Yin_C_A0700_v1.md#hyperlinearity-through-the-cyclic-constructions).
It has the description
\[
                   W(P)=(P*F_m)\rtimes\langle u\rangle,\qquad
                    u v_i u^{-1}=h_i^{-1}v_i,\qquad
                    u g u^{-1}=g\quad(g\in P).                     \tag{13}
\]
Here \(v_1,\ldots,v_m\) form the free basis.
The substitution fixes \(P\) and has inverse \(v_i\mapsto h_i v_i\), so defines an automorphism.
The displayed relations are equivalent to \(v_i u v_i^{-1}=h_i u\) and commutation of \(u\) with \(P\).
This gives (13) with no further relations.
Consequently \(W(P)\times Y\) has integral ranks under (12) by the cyclic extension argument of C509.

Every \(K_i\) meets the first condition of (12).
Its finite residual is a free group of countably infinite rank, irrespective of the machine outcome, by [C700](Yin_C_A0700_v1.md#passing-to-the-torsion-free-subgroup).
A nonidentity element of that free group has infinitely many distinct conjugates already inside it, by conjugating by distinct free generators outside its finite word.
Now replace designated \(K_i\) factors in the product by \(W(K_i)\) one at a time using (12)–(13).
The remaining product in each step needs no further hypothesis.

#### The two-generator groups

Use [the finite set of coordinates in C700, (14)](Yin_C_A0700_v1.md#hyperlinearity-through-the-cyclic-constructions).
For each \(B_i\) in the desired list take the corresponding number of copies of \(W(K_i)\), with the other requested factors left unchanged.
The resulting product with \(T\) has integral ranks by the preceding argument.
Adjoin the shifting infinite cyclic generators for the different blocks successively.
Each is a cyclic extension covered by C509.
Finally restrict each shifted block to its two-generator subgroup \(B_i\).
This proves all the rank conclusions for finite labels of \(T\), hence for arbitrary \(T\) as in the statement.

The determinant conclusions follow from the same tests of C700 and C559 for an additional sofic factor.
No rank tests have been added to the selection program.

### Scope of the inputs

The order obstruction, the selected determinant bounds, the polynomial-time family and hyperlinearity are used as in C700.
The rank proof needs the vertex calculations and separations in C697, including its finite algebra with and without the last star coordinate.
The only use of residual finiteness of the mixed amalgams is to obtain a common determinant bound after adjoining \(Y\).
The other external results enter through the indicated project arguments at their stated scopes.
In particular neither the three-adic rank theorem nor the argument for the intermediate HNN extension has been applied under an assumption that all hyperlinear groups are sofic.

## Current assessment

[Selected decision](#decision-reviewed-integral-ranks)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-15T23:00 |
| status | open |
| reason | The new edge is not separable in the vertex. Passing to dyadic lattices and then using the intersection rings allows the rank comparison on the chosen groups. This extension of the construction and the direct product argument await review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Integral ranks for unflagged kernels, mixed products of the selected groups, the extra factors and the transfer using finite conjugacy classes. |
| argument | [Argument](#argument) | Intersections on subgroups, presentations, vertex ranks, incidences for every loop, products and limits. |
| argument | [Centralizing and auxiliary loops](#the-centralizing-loop-and-the-auxiliary-loops) | The nonseparable subgroup at (6), the dyadic lattices, separation and the two finite-index maps (7). |
| argument | [Original loops](#the-original-loops-with-an-extra-direct-factor) | Retracts, mixed finite amalgams and transfer of full equality of filtrations. |
| argument | [Products](#passing-to-the-full-groups) | Iteration including all hypotheses on the extra factor, (12) and (13), shifts and restrictions. |
| dependency | [C700](Yin_C_A0700_v1.md#statement) | Kernels, presentations, congruence quotients, finite residual, hyperlinearity, word problem, simultaneous determinant tests and embeddings from (13)–(14) there. |
| dependency | [C697](Yin_C_A0697_v1.md#the-graph-and-the-scaling) | Graph of sites, dyadic edge maps, [finite algebra and exclusions](Yin_C_A0697_v1.md#a-finite-algebra-and-the-action). |
| dependency | [L1](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | Equivalence of integral ranks and the actual division ring condition. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup inclusions and rational coefficients. |
| dependency | [C382 v9](Yin_C_A0382_v9.md#intersection-and-agreement) | Intersection criterion, separability, finite-index isomorphisms and [graphs with these coefficient rings](Yin_C_A0382_v9.md#graphs-and-their-two-coefficient-choices). |
| dependency | [C417](Yin_C_A0417_v1.md#conclusions) | Finite-index and amenable quotient cases, equality and intersections in the rank closures. |
| dependency | [C585](Yin_C_A0585_v1.md#the-ambient-group-and-its-congruence-kernel) | Three-adic tests on the congruence kernel of the acting group. |
| dependency | [C588](Yin_C_A0588_v1.md#ranks-on-products-of-the-vertices) | Congruence kernels of graph groups, product ranks, truncation and the [retract calculation](Yin_C_A0588_v1.md#filtrations-at-retracts-and-at-the-loop-subgroups). |
| dependency | [Jaikin-Zapirain](../audits/literature/JZ19/Yin_U001.md#torsion-free-p-adic-analytic-pro-p-groups) | Corollary 1.2(4) for the three-adic matrix groups used at the vertices. |
| dependency | [C428](Yin_C_A0428_v1.md#actions-on-finite-dimensional-spaces) | Unipotent representations and operations on successive quotients. |
| dependency | [C509](Yin_C_A0509_v1.md#statement) | Integral ranks through an infinite cyclic quotient. |
| dependency | [C559](Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions) | An additional sofic direct factor for the determinant tests. |
| dependency | [C459](Yin_C_A0459_v1.md#statement) | Equality of filtrations on a direct factor under the power hypotheses. |
| dependency | [C460](Yin_C_A0460_v1.md#transfer-across-amalgamated-products) | Fixed subgroup transfer with pure and mixed finite amalgams. |
| dependency | [C476](Yin_C_A0476_v1.md#statement) | Rank convergence in the presence of the determinant bound. |
| support | [C589](Yin_C_A0589_v1.md#mixed-products-in-the-sofic-case) | Earlier comparison for a sofic input to the intermediate construction. |
| support | [C590](Yin_C_A0590_v1.md#products-wreath-products-and-rational-evaluations) | The earlier simultaneous rank requirement. |

### Decision reviewed-integral-ranks

| Field | Value |
| --- | --- |
| date | 2026-12-15T23:13 |
| status | proved |
| reason | The increasing integral lattices separate the subgroup at the centralizing edge. The finite reductions induce common kernels at the original edges, and the product argument uses the tests already imposed on the selected groups. I accept the result with the different hypotheses on extra factors for ranks and determinants. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Integral ranks for unflagged kernels, mixed products of the selected groups, the extra factors and the transfer using finite conjugacy classes. |
| argument | [Argument](#argument) | Intersections on subgroups, presentations, vertex ranks, incidences for every loop, products and limits. |
| argument | [Centralizing and auxiliary loops](#the-centralizing-loop-and-the-auxiliary-loops) | The nonseparable subgroup at (6), the dyadic lattices, separation and the two finite-index maps (7). |
| argument | [Original loops](#the-original-loops-with-an-extra-direct-factor) | Retracts, mixed finite amalgams and transfer of full equality of filtrations. |
| argument | [Products](#passing-to-the-full-groups) | Iteration including all hypotheses on the extra factor, (12) and (13), shifts and restrictions. |
| dependency | [C700](Yin_C_A0700_v1.md#statement) | Kernels, presentations, congruence quotients, finite residual, hyperlinearity, word problem, simultaneous determinant tests and embeddings from (13)–(14) there. |
| dependency | [C697](Yin_C_A0697_v1.md#the-graph-and-the-scaling) | Graph of sites, dyadic edge maps, [finite algebra and exclusions](Yin_C_A0697_v1.md#a-finite-algebra-and-the-action). |
| dependency | [L1](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | Equivalence of integral ranks and the actual division ring condition. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup inclusions and rational coefficients. |
| dependency | [C382 v9](Yin_C_A0382_v9.md#intersection-and-agreement) | Intersection criterion, separability, finite-index isomorphisms and [graphs with these coefficient rings](Yin_C_A0382_v9.md#graphs-and-their-two-coefficient-choices). |
| dependency | [C417](Yin_C_A0417_v1.md#conclusions) | Finite-index and amenable quotient cases, equality and intersections in the rank closures. |
| dependency | [C585](Yin_C_A0585_v1.md#the-ambient-group-and-its-congruence-kernel) | Three-adic tests on the congruence kernel of the acting group. |
| dependency | [C588](Yin_C_A0588_v1.md#ranks-on-products-of-the-vertices) | Congruence kernels of graph groups, product ranks, truncation and the [retract calculation](Yin_C_A0588_v1.md#filtrations-at-retracts-and-at-the-loop-subgroups). |
| dependency | [Jaikin-Zapirain](../audits/literature/JZ19/Yin_U001.md#torsion-free-p-adic-analytic-pro-p-groups) | Corollary 1.2(4) for the three-adic matrix groups used at the vertices. |
| dependency | [C428](Yin_C_A0428_v1.md#actions-on-finite-dimensional-spaces) | Unipotent representations and operations on successive quotients. |
| dependency | [C509](Yin_C_A0509_v1.md#statement) | Integral ranks through an infinite cyclic quotient. |
| dependency | [C559](Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions) | An additional sofic direct factor for the determinant tests. |
| dependency | [C459](Yin_C_A0459_v1.md#statement) | Equality of filtrations on a direct factor under the power hypotheses. |
| dependency | [C460](Yin_C_A0460_v1.md#transfer-across-amalgamated-products) | Fixed subgroup transfer with pure and mixed finite amalgams. |
| dependency | [C476](Yin_C_A0476_v1.md#statement) | Rank convergence in the presence of the determinant bound. |
| support | [C589](Yin_C_A0589_v1.md#mixed-products-in-the-sofic-case) | Earlier comparison for a sofic input to the intermediate construction. |
| support | [C590](Yin_C_A0590_v1.md#products-wreath-products-and-rational-evaluations) | The earlier simultaneous rank requirement. |
| dependency | [Elek and Szabó](../audits/literature/ES05/Yin_U001.md#es05-u001) | Theorem 5 for sofic direct factors when every extra factor is sofic. |
| support | [Diekert and Weiß](../literature/pdf/DW13--arxiv-v3.pdf#page=32) | Lemma 3.23 and Theorem 3.24 for comparison with the finite amalgam step. The argument here preserves a prescribed path. |
| review | [R653](../audits/reviews/Yin_R_A0653_v1.md#finding) | Independent review of every incidence, the products before and after selection, the transfers in (12)–(13) and their source identifications. |
