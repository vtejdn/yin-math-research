---
author: Yin
---

# Finite presentations for the groups enforcing a coloring test

The research delegate investigating finite presentations for Yin developed this construction on 14 December 2026 UTC along [S32](../strategies/Yin_S_A0032.md#mechanism) for [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0004](../tasks/Yin_T_A0004_v1.md#contract).
The main agent and the delegate considered using graph products and a common doubling automorphism.
The [order comparisons of C576](Yin_C_A0576_v1.md#comparison-of-the-central-orders) only require commuting coordinates on a finite set and its translates.
We impose these commutations and use [C585](Yin_C_A0585_v1.md#statement) for the action on the sites.
Doubling must move the subgroup \(2\mathbb Zj\).
We allow its centralizing letter to move as well.

## Statement

Given the index \(e\) of an empty-input Turing machine, a uniform algorithm either reports that the pruned pattern list of [the test below](#the-patterns-and-the-sites) is empty or produces the following data.

1. It produces finite presentations and markings of a group \(\widehat P_e\) and a torsion-free normal subgroup \(\widehat K_e\) of fixed finite index.
   It gives the map onto the finite quotient and words for the subgroup generators, including
   \[
                         \widehat\omega_e:=[x_0,Z(j)] .             \tag{1}
   \]
   This element has infinite order.
   If a word of length \(N\) in the subgroup marking represents \(\widehat\omega_e^a\), then \(|a|\le N\).
2. The word problem of both groups has a uniform deterministic algorithm with running time at most \(c_e(N+1)^d\) for an absolute integer \(d\) and a positive integer \(c_e\) computable from \(e\).
3. In the halting case the algorithm always produces the groups and the pruned rules admit an exact coloring on a nonempty finite set with action of \(\Lambda\) from [C585, (2)](Yin_C_A0585_v1.md#conclusions).
   In the nonhalting case, if the algorithm produces the groups, **every** homomorphism from either group to a sofic group kills (1).
   No restriction on torsion in that group is needed.

Separately, whenever the original [algorithm in C576](Yin_C_A0576_v1.md#statement) produces \(P_e\) and \(P_e'\), every epimorphism from a finitely presented group onto either of these two original groups has a kernel containing a free group of rank two.
In particular neither original group is finitely presented.
The pattern lists for the old and new algorithms need not agree.

## Argument

### The patterns and the sites

Use the fixed group \(\Lambda=F(p,q)\times A_r\) of [C585](Yin_C_A0585_v1.md#conclusions), its finite presentation, its kernel \(\Lambda'\) there and its specified set \(S\) of test letters.
Use the words for these letters in the full marking of \(\Lambda\).
Only the test letters are needed for [the coloring rules](Yin_C_A0585_v1.md#the-coloring-words).
Write \(A\) for the finite color set, \(W\) for the free word ball in these letters and \(\mathcal A\subseteq A^W\) for the list of allowed patterns.

Use the [pruning of C576](Yin_C_A0576_v1.md#the-coloring-data).
For each \(s\in S,\ w,ws\in W,\ i\in A\), if just one of the conditions \(\alpha(ws)=i,\ \alpha(w)=i\) occurs on \(\mathcal A\), delete all patterns satisfying it.
Repeat until no deletion is possible, using the same notation for the surviving list.
Since \(\xi\mapsto s\xi\) is bijective and \(\alpha_{s\xi}(w)=\alpha_\xi(ws)\) for occurring patterns in an exact coloring, they all survive.
This proves the assertion in the halting case by [the exact finite action of C585](Yin_C_A0585_v1.md#an-exact-model-on-a-finite-quotient).
Report the flag and stop if \(\mathcal A\) is now empty.

**Definition.**
Put \(R:=\mathbb Z[1/2]\), \(C:=\{1\}\cup S\) and
\[
  D_*:=Rj,\qquad
  D_g:=\bigoplus_{\alpha\in\mathcal A}R\,g a_\alpha\quad(g\in\Lambda),
  \qquad D:=D_*\oplus\bigoplus_{g\in\Lambda}D_g .
\]
The graph \(\Gamma\) has sites \(\{*\}\sqcup\Lambda\).
The site \(*\) is joined to all others.
Distinct \(g,g'\in\Lambda\) are joined exactly when \(g^{-1}g'\in C^{-1}C\).
Thus all \(gC\) are cliques, and left translation preserves the graph and fixes \(*\).
For a set \(I\) of sites write \(D(I):=\bigoplus_{i\in I}D_i\).
Denote the clique \(\{*\}\cup C\) by \(C_*\).

Put \(a:=\sum_\alpha a_\alpha\).
As in [C576, (3)](Yin_C_A0576_v1.md#the-group-and-its-marking), for each test in the pruning take
\[
  u_{s,w,i}:=\sum_{\alpha(ws)=i}a_\alpha,\qquad
  v_{s,w,i}:=\sum_{\alpha(w)=i}a_\alpha,\qquad
  r_{s,w,i}:=s u_{s,w,i}-v_{s,w,i}.                                 \tag{2}
\]
Let \(\mathcal Z\) consist of \(j\) and the nonzero \(r_{s,w,i}\).
For each nonzero \(r_{s,w,i}\) there is a basis element \(s a_\alpha\) of coefficient one at the site \(s\ne 1\).
Thus we may replace that basis element by this \(r_{s,w,i}\), separately for each test, keeping \(j\) and all the \(a_\beta\).
We can also replace any one \(a_\beta\) by \(a\).
These are integral basis changes on \(D(C_*)\).

### The vertex group

**Definition.**
For an abelian group \(D^\circ\) write \(M(D^\circ):=(D^\circ)^3\oplus D^\circ\), with entries \((u,z)\) for a row of length three and a single coordinate.
Use the additive group of \(M(D_i)\) at each site \(i\).
Let \(N_\Gamma\) be their graph product, the free product subject to the condition that groups on adjacent sites commute.
Put
\[
  L:=\operatorname{SL}_3(\mathbb Z),\qquad
  T:=\mathbb Z^3\rtimes L,\qquad
  V:=N_\Gamma\rtimes(T\times\Lambda).                               \tag{3}
\]
For \(v\) an integral column and \(\ell\in L\), let \((v,\ell)\in T\) act on each site by
\[
                 (u,z)\longmapsto
                       (u\ell^{-1},z-u\ell^{-1}v).                 \tag{4}
\]
This action is conjugation on the row and center subgroup in the [group \(B(D_i)\) of C557](Yin_C_A0557_v1.md#heisenberg-groups-with-several-central-coordinates).
It commutes with the action of \(\Lambda\) by left translation of sites and their basis labels.
Both actions preserve all defining commutations.

Every induced subgraph product embeds by the retraction killing the other sites.
On a clique \(I\) the product is the additive group \(M(D(I))\).
For an additive subgroup \(D^\circ\le D(I)\) the subgroup
\[
                        M(D^\circ)\rtimes T=B(D^\circ)
\]
in \(V\) has the original coordinates of C557.
In detail, \((u,z)(v,\ell)\) in this order represents \((u,v,z+uv)\ell\) in that convention.
Write \(U_i(y),Z(y)\) for the row and last entries, \(V_i(1)\) for the unit columns, as there.
The term center refers to the appropriate \(B(D^\circ)\).
Different nonadjacent site groups need not commute in \(V\).

We use [Antolín and Minasyan, AM15, arXiv v3, Section 2.2, Theorem 2.2 and Section 3, pp. 7–9](../literature/pdf/AM15--arxiv-v3.pdf#page=7).
A word of nonzero site syllables is reduced if two syllables from one site can never be joined by shuffling across intervening sites adjacent to it.
Joining such a pair and deleting zero syllables gives a terminating reduction.
Reduced forms for the same element differ only by shuffles, so their length and support are intrinsic.
These assertions apply to any graph and the site groups used here.
In particular an element belongs to a clique subgroup if and only if its reduced support is contained in that clique.

The graph product \(N_\Gamma\) is torsion-free.
As in [the graph product argument of C531](Yin_C_A0531_v1.md#group-constructions), restrict a word to a finite induced subgraph.
Removing a site decomposes this product as the amalgam of the product on the remaining sites and the product on the link times the removed group, over the link product.
Indeed both factors embed by retraction and the presentations agree.
Induct on the number of sites, using torsion-freeness of each additive group and the [tree action of the amalgam](Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability), in which every finite-order element is conjugate into a vertex group.

### The loops and the doubling automorphism

**Definition.**
Use a multiple HNN extension \(J\) of \(V\).
Each loop \(h\) has the relation \(hgh^{-1}=\theta_h(g)\) for \(g\in B(E_h)\), where the action on \(T\) is trivial and the indicated additive automorphism is applied to the row and center.

* For \(z\in\mathcal Z\), take \(b_z\) on \(E_{b_z}:=Ra+Rz\), sending \(a\) to \(a+z\) and fixing \(z\).
* For \(z\in\mathcal Z,\ \alpha\in\mathcal A\), take \(d_{z,\alpha}\) on \(E_{d_{z,\alpha}}:=Rj+\sum_\beta Ra_\beta+Rz\).
  It doubles \(a_\alpha\) and fixes the other \(a_\beta\), \(j\) and \(z\).
* For each \(i\in\mathbb Z\), take \(x_i\) on \(E_{x_i}:=2^{i+1}\mathbb Zj\) with the identity action.

All these additive subgroups lie on \(C_*\).
For the first two families the subgroups are direct summands over \(R\) by the basis changes after (2).
For \(z=j\) use \(j\) just once in a basis.
The inverse of two belongs to \(R\), so all maps are automorphisms, and (4) makes them compatible with \(T\).

Use the [single HNN normal form](Yin_C_A0377_v3.md#normal-form-source) and the [multiple-loop argument of C557](Yin_C_A0557_v1.md#the-subgroup-of-bounded-index).
Every finite subfamily gives an embedded graph group on \(V\), since further HNN extensions embed their base.
The full group is the increasing union on finite subfamilies.
In particular \(V\) embeds, and a word reduced with at least one loop letter lies outside \(V\).

The map doubling the row and center at every site and fixing \(T\times\Lambda\) gives an automorphism of \(V\) by (4).
It preserves and commutes with both families of dyadic loop maps and sends \(E_{x_i}\) onto \(E_{x_{i+1}}\).
Thus it extends to an automorphism of \(J\) fixing the \(b_z,d_{z,\alpha}\) and sending \(x_i\) to \(x_{i+1}\), with inverse using halving and the backward shift.
Use this as conjugation by \(t\) in
\[
                         \widehat P_e:=J\rtimes\langle t\rangle,
                       \qquad \langle t\rangle\simeq\mathbb Z .      \tag{5}
\]
In particular \(x_i=t^i x_0 t^{-i}\).
No commutation of \(x_0\) with \(t\) is imposed.

### A finite presentation

Take the generators and relators of \(T\times\Lambda\) from [C558 for \(B(0)=T\)](Yin_C_A0558_v1.md#a-finite-presentation-and-the-converse-for-its-quotients) and [C585 for \(\Lambda\)](Yin_C_A0585_v1.md#the-ambient-group-and-its-congruence-kernel), with cross commutations.
Adjoin \(t\), the \(U_i(y),Z(y)\) for \(y=j\) or \(a_\alpha\), and all \(b_z,d_{z,\alpha},x_0\).
Take the following finite relators.

1. For the integral basis entries on \(C_*\) impose all pairwise commutations, expressing an entry on \(s\in S\) by conjugation by the word for \(s\) on the corresponding entry at \(1\).
   Make the \(\Lambda\)-generators fix the entries at \(*\).
   Impose (4) by conjugation on the entries at \(*,1\) for the signed generators of \(T\).
2. Make \(t\) commute with \(T\times\Lambda\) and send each basis entry at \(*,1\) to its square by conjugation.
3. Make every loop letter displayed in the finite marking commute with \(T\), and every loop letter except \(x_0\) commute with \(t\).
   For \(b_z,d_{z,\alpha}\) prescribe their conjugations on \(U_i(y),Z(y)\) for the indicated \(R\)-bases of \(E_h\).
   For \(x_0\) require it to fix \(U_i(2j),Z(2j)\) by conjugation.

Here imposing an identity on all of a finitely generated group uses its generators.
All basis prescriptions in item 3 are integral expressions on the specified clique.
Take the resulting tuple as marking.

These prescriptions present exactly (5).
They hold there and generate the group, since translations and conjugation by powers of \(t^{-1}\) produce the entries on every site with all dyadic denominators.
For the inverse homomorphism, in the group on the finite list define integral entries at each site by translation and the entries at denominator \(2^k\) by conjugating the numerators by \(t^{-k}\).
The choices of words in \(\Lambda\) are immaterial by its presentation and the relations at \(*\).
Increasing the denominator and doubling the numerator preserves the entry by item 2.
Consequently the additive law and all the commutations on any translate of \(C_*\) follow by taking a common denominator and using item 1.
Every graph edge lies in such a translate.
The same reasoning gives (4) at all sites, so these assignments define a homomorphism from \(V\).
For \(b_z,d_{z,\alpha}\) the edge equations extend to all dyadic entries by commuting these letters past \(t^{-k}\).
For \(x_i\) take \(t^ix_0t^{-i}\), which commutes with the entries on \(2^{i+1}\mathbb Zj\) and with \(T\).
This gives a homomorphism from \(J\) and respects the action in (5).
The two homomorphisms are inverse on the generators.

### The subgroup and its presentation

Put
\[
  L':=\ker(L\rightarrow\operatorname{GL}_3(\mathbb F_3)),\qquad
  T':=\mathbb Z^3\rtimes L',\qquad
  E:=(L/L')\times(\Lambda/\Lambda').
\]
The two fixed images have computable finite multiplication tables by closure of their explicit matrix generators.
Project the \(L,\Lambda\) entries to \(E\) and kill all other displayed generators, including \(t\).
This is an epimorphism since the loop and doubling relations preserve both projected entries.
Write
\[
 \widehat K_e:=\ker(\widehat P_e\rightarrow E)=J'\rtimes\langle t\rangle,
 \qquad J':=\ker(J\rightarrow E),\qquad
 V':=N_\Gamma\rtimes(T'\times\Lambda').                             \tag{6}
\]
The equality follows from the semidirect product in (5) and the trivial image of \(t\).
The subgroup \(V'\) is the intersection with \(V\).
Both \(L'\) and \(\Lambda'\) are torsion-free by [C557](Yin_C_A0557_v1.md#the-specified-acting-group) and C585.
Thus \(V'\) is torsion-free.
Every element of finite order in \(J\) is conjugate into \(V\), by restricting to a finite family of loops and using the [tree action](Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability).
Normality now gives torsion-freeness of \(J'\), and projecting (6) to \(\mathbb Z\) gives that of \(\widehat K_e\).

Here is the subgroup presentation algorithm explicitly, with the path convention of [C377 v10](Yin_C_A0377_v10.md#a-presentation-for-the-subgroups-used-below).
Choose representatives \(t_f\) of each \(f\in E\) as words in the \(L,\Lambda\) generators, with \(t_1\) empty.
For each signed generator \(y\) of the finite presentation of \(\widehat P_e\), use a letter \(y_f\) representing
\[
                          t_f y t_{f\bar y}^{-1},                    \tag{7}
\]
where \(\bar y\) is the image in \(E\).
For a word starting at \(f\), replace each letter \(y\) by \(y_g\) at the current position \(g\) and move to \(g\bar y\).
Use as relators the rewritings from every starting point of the given relators and of every cancellation \(yy^{-1}\), and the rewritings of each \(t_f\) starting at \(1\).
All are trivial in the kernel by telescoping.
Every word representing a kernel element lifts from \(1\) back to \(1\), proving generation.
Conversely expand each letter (7) of any subgroup word, with inverses allowed.
Rewriting the expansion from \(1\) recovers the original word modulo the representative and cancellation relations, since every block is a loop and the reverse path rewrites as the inverse.
If its expansion is trivial in \(\widehat P_e\), a product of conjugates of relators and free cancellations reduces the expansion to the identity.
Each conjugated relator rewrites as a conjugate of one of the indicated lifts, because the relator returns to its starting point in \(E\).
Thus the subgroup presentation is exact.
Include (1) as one more generator with the defining relation given by rewriting this word from \(1\).

The element \(Z(j)\) lies outside \(B(2\mathbb Zj)\).
Thus (1) is cyclically reduced with two loop letters, so the reduced form of any nonzero power has \(2|a|\) loop letters.
The number of loop letters in a reduced expression in \(J\) is invariant by [the argument of C578](Yin_C_A0578_v1.md#word-length-and-detection-on-the-kernel).
In the product of two reduced expressions representing inverse elements, each pinch must cross the junction and remove one letter on each side.
Each generator (7) has at most one loop letter before moving \(t\) to the right in (5).
Moving \(t\) preserves the count, as it only changes indices on loop letters.
Including the extra generator (1), a word of length \(N\) thus gives at most \(2N\) loop letters before reduction.
This proves the power bound and infinite order in the statement.

### The polynomial word algorithm

For the subgroup substitute (7) and the word (1).
Let \(n\) be the length in the finite marking of \(\widehat P_e\) after this step, at most a computable multiple of \(N\).
Move all \(t\)'s to the right from left to right, recording the prefix exponent \(i\).
A site entry is scaled by \(2^i\), \(x_0^{\pm1}\) becomes \(x_i^{\pm1}\), and the other letters are unchanged.
If the final exponent is nonzero the word is nontrivial.
Otherwise it remains to reduce in \(J\), with all \(|i|\le n\).

Store each vertex element as a reduced list of graph syllables followed by an element of \(T\) and a word in \(\Lambda\).
For multiplication act on the second list by the first \(T,\Lambda\) entries, using (4) and prefixing the word for the translation to the labels different from \(*\).
Concatenate, reduce by joining syllables as in (3), and multiply the two acting entries.
Equality and adjacency of site labels are decidable by C585, since adjacency for two distinct translation sites uses only membership of their difference in the finite set \(C^{-1}C\).
To test a pinch \(h^{\pm1}g h^{\mp1}\) first require that the \(\Lambda\)-coordinate of the intervening vertex element be trivial and that the graph support be contained in \(C_*\).
Then read the row and center entries in that clique and check membership of all four in \(E_h\).
Use the basis tests following (2), or for \(x_i\) require vanishing off \(j\) and divisibility of the dyadic scalar by \(2^{i+1}\) with integral quotient.
The \(T\)-entry is unrestricted.
On success apply \(\theta_h\) or its inverse to the entries, leave \(T\) unchanged and multiply neighboring vertex elements.
The normal form decides the word after no more pinches are possible.

For the time bound, write \(O_e\) for estimates with a computable constant from the finite data.
There are \(O(n+1)\) vertex multiplications and pinches, apart from searches for the next operation.
Each pinch replaces the tested graph list by at most \(|C_*|\) syllables, each multiplication takes at most the sum of the two list lengths, and every join shortens a list.
Thus all stored lists together have \(O_e(n+1)\) syllables and only \(O_e(n+1)\) joins are needed.
The words in the acting \(\Lambda\)-entries have length at most \(n\), since a pinch requires trivial \(\Lambda\)-entry and creates no acting letter.
A label starts as an original site or is assigned from the fixed clique by a pinch, and can be prefixed at most \(O(n+1)\) times.
Its word therefore has length \(O_e((n+1)^2)\).
The test for membership in \(C^{-1}C\) uses a fixed finite list for each input.

The \(T\)-entries are products of sublists of the original acting generators since pinches preserve those entries.
Their columns, linear matrices and inverse matrices have \(O_e(n+1)\) bits per entry by multiplication of bounded integral affine matrices.
A common power of two clearing the dyadic denominators needs exponent \(O_e(n+1)\).
Initially the exponent is at most \(n\), operations (4) and joins use integral maps, and a pinch uses one of finitely many fixed dyadic linear maps or the identity for \(x_i\).
At each multiplication, join or pinch the maximum numerator bit length grows by \(O_e(n+1)\), by (4), ordinary addition and the fixed basis changes.
This gives \(O_e((n+1)^2)\) bits in total per scalar.
The division test for \(x_i\) uses shifts of at most this order, including for negative \(i\).

These bounds give a common polynomial exponent.
For example one may scan the lists for every operation, testing all pairs and all intervening syllables to find a join, and scan all adjacent loop pairs to find a pinch.
Each such scan uses at most \(O_e((n+1)^4)\) site and coordinate tests, with \(O_e(n+1)\) scans if one performs the next shortening or multiplication as soon as found.
The coordinate tests and updates use polynomial-time integer arithmetic and fixed-size linear maps, and the site tests use the common polynomial of C585 on words of the indicated quadratic length.
Even a sequential scan to locate any entry costs at most the polynomial size of the stored data.
All nesting depths are independent of \(e\).
Bounding the scans by the stated list sizes and each fixed operation by the actual sizes and entries of the finite maps, using the bound in C585, gives a computable \(c_e\).
No bound on the time to construct the finite data from \(e\) is asserted.

### Detection forces a coloring

Suppose a homomorphism from \(\widehat P_e\) to a sofic group detects \(\widehat\omega_e\).
Use a sofic approximation of its countable image, with fixed representatives for the finitely many letters in the tests.
Let \(D_0\) be the integral span of the basis on \(C_*\).
Then \(B(D_0)\) embeds in \(V\) and its image in the sofic group is a quotient of the same finite-rank group as in [C576, (5)–(7)](Yin_C_A0576_v1.md#comparison-of-the-central-orders).
The subgroup and conjugation hypotheses there hold as follows.

* The elements of \(S\) are distinct nonidentity positions by C585.
  Each fixes \(j\) and \(T\), and takes a sum of the \(a_\alpha\) to its indicated translate within the clique.
* The loops \(b_z,d_{z,\alpha}\) prescribe the same conjugations on the individual \(U_i,Z\) coordinates as in C576, and \(x_0\) centralizes \(B(2\mathbb Zj)\).
  The word (1) is the corresponding commutator.
* The image of each \(B(\mathbb Zy)\) compared there and of \(B(D_0)\) has property (T) by [C557](Yin_C_A0557_v1.md#heisenberg-groups-with-several-central-coordinates).
  Conjugations on the displayed generators take the indicated subgroups onto one another even in the image.
  Thus [C556](Yin_C_A0556_v1.md#statement) applies, including the comparison of the possibly different central orders on nested subgroups.

In particular the proof of (5)–(7) in C576 applies before using any relators specific to its acting group.
Writing \(k_\xi(y)\) for the exponent of two in the order of the class of \(Z(y)\) there, the subset \(Y\) defined by \(k_\xi(j)>0\) has relative size at least \(1/2-o(1)\).
Every \(S\)-letter preserves it up to vanishing error.
On \(Y\), except at a vanishing fraction, the unique maximizing index \(\alpha_\xi\) of \(k_\xi(a_\alpha)\) satisfies
\[
           k_\xi(a)=k_\xi(a_{\alpha_\xi})>k_\xi(z)
                           \qquad(z\in\mathcal Z).                  \tag{8}
\]
Indeed the \(d\)-letters exclude positive ties, and the \(b\)-letters exclude a larger value for a residual or \(j\), using the sum rule in this one clique.
For \(\eta\) the image of \(\xi\) under the permutation for \(s\), use \(sa=a+\sum_i r_{s,w,i}\) from (2) and (8) at \(\eta\).
This gives a common maximum at \(\xi,\eta\).
The orders for \(u_{s,w,i}\) at \(\xi\) and \(v_{s,w,i}+r_{s,w,i}\) at \(\eta\) have equal exponents by conjugation.
They reach the maximum precisely for \(i=\alpha_\xi(ws)\) and \(i=\alpha_\eta(w)\), respectively, by [C576, (8)](Yin_C_A0576_v1.md#the-sofic-obstruction).
Hence the two pattern values agree.

Complete the partial \(S\)-permutations on \(Y\) as in C576.
Following finitely many paths in \(W\) shows that the colors \(\alpha_\xi(1)\) have allowed patterns off a vanishing fraction.
The \(B\)-letters of C585 commute with its \(S_r\)-letters in \(\Lambda\) and hence also in the sofic image.
The permutations on \(Y\) therefore satisfy the commutations with vanishing errors.
Each fixed identity word in the image of \(H_r\) fixes a fraction tending to one on \(Y\), and every nonidentity word in that image fixes a fraction tending to zero.
Indeed the losses on restriction and completion vanish for every fixed path, since \(Y\) has relative size bounded below.
The group on these letters is a quotient of \(H_r\) by the actual homomorphism on \(\Lambda\), even though \(S\) need not generate \(\Lambda\).
Thus the [converse of C585](Yin_C_A0585_v1.md#the-converse-on-approximations) forces halting.

Finally if a homomorphism from \(\widehat K_e\) detects (1), intersect its kernel with its finitely many conjugates under \(\widehat P_e\).
The quotient of \(\widehat K_e\) by this intersection embeds in a finite product of the original sofic image.
As in [C578](Yin_C_A0578_v1.md#word-length-and-detection-on-the-kernel), the corresponding quotient of \(\widehat P_e\) is sofic by [the finite extension argument of C555](Yin_C_A0555_v1.md#passing-to-systems-on-torsion-free-groups) and still detects (1).
This proves part 3.

### The original groups cannot be finitely presented

Return only in this section to the original \(\Lambda,S,\mathcal A\) and loops in [C576](Yin_C_A0576_v1.md#the-group-and-its-marking), when that list is nonempty.
The group \(\Lambda\) there is infinite.
Use increasing finite symmetric sets \(F_n\) exhausting it, each containing \(C^{-1}C\) for \(C:=\{1\}\cup S\).
In (3) join distinct translation sites \(g,g'\) exactly when \(g^{-1}g'\in F_n\), keeping the universal site \(*\).
Take the same HNN extension as in C576, using all the \(b_z,d_{z,\alpha}\) and just \(x_0=x\).
There is no \(t\) in this construction.
Write \(P_{e,n}\) for the resulting group.
The edge subgroups embed on \(C_*\) and all their automorphisms remain valid.
Adding the remaining site commutations gives epimorphisms \(P_{e,n}\rightarrow P_e\), since (4) on the direct sum recovers \(B(D)\).
They respect the original finite quotient [C576, (4)](Yin_C_A0576_v1.md#the-word-problem-and-the-finite-quotient) and hence induce epimorphisms \(P_{e,n}'\rightarrow P_e'\) on its kernels.

The old finite marking generates every \(P_{e,n}\).
Indeed conjugation by powers of \(d_{j,\alpha}^{-1}\) supplies the dyadic roots of the entries at \(a_\alpha\), and applying \(b_j\) to the entries at their sum and subtracting gives those at \(j\) with the same denominators.
All these operations take place on a clique.
Translation then generates the other sites.
The same words (7) for the old finite quotient generate all \(P_{e,n}'\).

Every fixed relation in either limiting marking holds eventually on its corresponding approximants.
For \(P_e\) take one full reduction to the identity.
There are only finitely many sites in all the vertex entries and their translates used during the multiplications and pinches.
They form a clique for all large \(n\), since only finitely many differences are involved.
Thus all these calculations still hold in \(P_{e,n}\).
Substituting the old words (7) gives the assertion for \(P_e'\).

For every \(n\), choose \(g\notin F_n\) and one pattern \(\alpha\).
The row entries \(u:=U_1(a_\alpha)\) and \(v:=U_1(g a_\alpha)\) lie in \(P_{e,n}'\) and freely generate a free group of rank two.
Indeed the two site groups generate their free product by retraction, the two entries have infinite order and the vertex group embeds by HNN normal form.
In \(P_e\) these entries commute.
Put \(v_i:=u^i v u^{-i}\) for \(0\le i\le2\).
They freely generate by the intervening nonzero powers of \(u\) in a reduced syllable word.
Consequently \(v_1v_0^{-1}\) and \(v_2v_1^{-1}\) freely generate, as seen also by killing \(v_1\) in that free subgroup.
Both belong to the kernels of the two epimorphisms.

For either limiting group take an epimorphism from a finitely presented group.
Express its generator images in the common marking and use the same words on the approximants.
The finitely many defining relators hold eventually by the preceding calculation.
This gives a factorization through a sufficiently late approximant, with the map to it surjective as well.
Indeed choose a preimage word for every generator of the common marking and include these finitely many equalities in the same eventual test.
Lifting the displayed free generators along this surjection gives free generators in the kernel of the original epimorphism.
Taking the identity map rules out finite presentation.

### Sources and limits

The search of 14 December 2026 UTC covered finite presentations of permutational wreath products, graph products and truncations of commutation relations.
For the last argument compare [de Cornulier, Cor06, arXiv v2, Proposition 2.10, pp. 5–6](../literature/pdf/Cor06--arxiv-v2.pdf#page=5), on a permutational wreath product with infinitely many pair orbits.
I checked the approximation by invariant graphs in case (1).
The sentence after the contradiction on p. 6 includes a negation that reverses the intended conclusion about free subgroups.
The argument above supplies the free pair directly and verifies the HNN relations, the finite-index version and surjectivity to the approximant.
I also checked the reductions, support and induced subgroups in AM15, pp. 7–9, accepting its normal form at statement level.
The coloring implications here take the assertion of C585 as an input.
The argument here leaves soficity of the entire new group in the halting case to a separate proof.

## Current assessment

[Selected decision](#decision-reviewed-finite-coloring-graphs)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T09:21 |
| status | open |
| reason | The presentations, common word bound, negative tests and obstruction for the original groups await review, including the input from C585. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All outputs, both machine implications as stated and the free subgroup in every kernel for the original groups. |
| argument | [Argument](#argument) | Whole argument including (1)–(8), the graph, the shift, both presentations, normal forms and the comparison with C576. |
| dependency | [C585](Yin_C_A0585_v1.md#statement) | Fixed presented group, word problem, congruence kernel, test letters, exact finite action and converse using the subgroup image. |
| dependency | [C576](Yin_C_A0576_v1.md#the-group-and-its-marking) | Original groups, markings, pruning, [central comparisons](Yin_C_A0576_v1.md#comparison-of-the-central-orders) and [pattern extraction](Yin_C_A0576_v1.md#the-sofic-obstruction) before the final choice of acting group. |
| dependency | [C557](Yin_C_A0557_v1.md#heisenberg-groups-with-several-central-coordinates) | Coordinate laws and property (T), [multiple HNN normal form](Yin_C_A0557_v1.md#the-subgroup-of-bounded-index) and [level-three torsion-freeness](Yin_C_A0557_v1.md#the-specified-acting-group). |
| dependency | [C558](Yin_C_A0558_v1.md#a-finite-presentation-and-the-converse-for-its-quotients) | Explicit presentation on the linear group and the integral columns. |
| dependency | [AM15](../literature/pdf/AM15--arxiv-v3.pdf#page=7) | ArXiv v3, Section 2.2, Theorem 2.2 and Section 3 on reduced syllables and their support. |
| dependency | [C556](Yin_C_A0556_v1.md#statement) | Simultaneous order comparisons and the commutator bound on the mass of the selected subset. |
| dependency | [C578](Yin_C_A0578_v1.md#word-length-and-detection-on-the-kernel) | Counting loop letters and passing from a detecting quotient of the kernel to one of the whole group. |
| dependency | [C555](Yin_C_A0555_v1.md#passing-to-systems-on-torsion-free-groups) | Soficity of extensions by finite groups. |
| dependency | [C377 v3](Yin_C_A0377_v3.md#normal-form-source) | HNN normal form and embedded vertex group. |
| dependency | [C377 v5](Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) | Conjugacy of finite-order elements into a vertex group. |
| support | [C531](Yin_C_A0531_v1.md#group-constructions) | Reducing a graph product to a finite induced graph and the amalgam at one site. |
| support | [C377 v10](Yin_C_A0377_v10.md#a-presentation-for-the-subgroups-used-below) | Transport of representatives along paths for the presentation of the kernel. |
| support | [Cor06](../literature/pdf/Cor06--arxiv-v2.pdf#page=5) | ArXiv v2, Proposition 2.10, first case, for comparison with the omitted site commutations. |

### Decision reviewed-finite-coloring-graphs

| Field | Value |
| --- | --- |
| date | 2026-12-14T09:39 |
| status | proved |
| reason | The commutations on translated cliques give the required local equations, and the doubling letter generates all dyadic coordinates. Normal forms prove the polynomial bound and the order comparisons give the obstruction. The larger commutation graphs show why finite presentation fails for the old groups. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All outputs, both machine implications as stated and the free subgroup in every kernel for the original groups. |
| argument | [Argument](#argument) | Whole argument including (1)–(8), the graph, the shift, both presentations, normal forms and the comparison with C576. |
| dependency | [C585](Yin_C_A0585_v1.md#statement) | Fixed presented group, word problem, congruence kernel, test letters, exact finite action and converse using the subgroup image. |
| dependency | [C576](Yin_C_A0576_v1.md#the-group-and-its-marking) | Original groups, markings, pruning, [central comparisons](Yin_C_A0576_v1.md#comparison-of-the-central-orders) and [pattern extraction](Yin_C_A0576_v1.md#the-sofic-obstruction) before the final choice of acting group. |
| dependency | [C557](Yin_C_A0557_v1.md#heisenberg-groups-with-several-central-coordinates) | Coordinate laws and property (T), [multiple HNN normal form](Yin_C_A0557_v1.md#the-subgroup-of-bounded-index) and [level-three torsion-freeness](Yin_C_A0557_v1.md#the-specified-acting-group). |
| dependency | [C558](Yin_C_A0558_v1.md#a-finite-presentation-and-the-converse-for-its-quotients) | Explicit presentation on the linear group and the integral columns. |
| dependency | [AM15](../literature/pdf/AM15--arxiv-v3.pdf#page=7) | ArXiv v3, Section 2.2, Theorem 2.2 and Section 3 on reduced syllables and their support. |
| dependency | [C556](Yin_C_A0556_v1.md#statement) | Simultaneous order comparisons and the commutator bound on the mass of the selected subset. |
| dependency | [C578](Yin_C_A0578_v1.md#word-length-and-detection-on-the-kernel) | Counting loop letters and passing from a detecting quotient of the kernel to one of the whole group. |
| dependency | [C555](Yin_C_A0555_v1.md#passing-to-systems-on-torsion-free-groups) | Soficity of extensions by finite groups. |
| dependency | [C377 v3](Yin_C_A0377_v3.md#normal-form-source) | HNN normal form and embedded vertex group. |
| dependency | [C377 v5](Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) | Conjugacy of finite-order elements into a vertex group. |
| support | [C531](Yin_C_A0531_v1.md#group-constructions) | Reducing a graph product to a finite induced graph and the amalgam at one site. |
| support | [C377 v10](Yin_C_A0377_v10.md#a-presentation-for-the-subgroups-used-below) | Transport of representatives along paths for the presentation of the kernel. |
| support | [Cor06](../literature/pdf/Cor06--arxiv-v2.pdf#page=5) | ArXiv v2, Proposition 2.10, first case, for comparison with the omitted site commutations. |
| support | [Cor06 U001](../audits/literature/Cor06/Yin_U001.md#cor06-u001) | Scope and correction of the first case of Proposition 2.10 in the preprint comparison. |
| review | [Independent finding R532](../audits/reviews/Yin_R_A0532_v1.md#finding) | Complete graph construction, both presentations, detection and complexity, and the free subgroup in the kernel of every finitely presented cover of the earlier groups. |
