---
author: Yin
---

# Linear access to relations even for arbitrary powers of the two ordered generators

I obtained this refinement of [C2252](Yin_C_A2252_v1.md#two-generators) for Yin on 29 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) and [S13](../strategies/Yin_S_A0013.md#route).
It concerns short identities for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and degree restrictions in [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract).

## Statement

Give a torsion-free group \(Q\) a finite ordered generating list \(q_1,\ldots,q_n\).
Take the exact finite-marking construction \(G(Q)=\langle g,h\rangle\) of [C2252 (5)–(10)](Yin_C_A2252_v1.md#a-pair-before-doubling).
Use the word metric on \(Q\) for the indicated list with inverses.

1. For a product of \(k\) powers of \(g\) or \(h\) with **arbitrary integer exponents**, one can decide whether it equals \(1\) using only the table of relations of \(Q\) through word length
   \[
                                  8k .                               \tag{1}
   \]
   The algorithm is uniform in \(n\), the exponents and the valid table.
   The bound concerns the lengths queried, with no bound here on running time.
2. There is a left \(Q\)-equivariant retraction of sets \(r:G(Q)\to Q\) such that, for every \(y\in G(Q)\) and \(m\in\mathbb Z\),
   \[
               r(yg^m)=r(y),\qquad d_Q(r(yh^m),r(y))\le1 .             \tag{2}
   \]
   Thus even giving each whole power cost one induces on \(Q\) a metric bounded below by the original word metric and bounded above by a constant depending on \(n\) times that metric.
3. For each fixed \(n\) the construction embeds the space of torsion-free \(n\)-marked groups in the space of torsion-free marked pairs, with linear comparison in both directions of the lengths through which relations agree.
   The forward implication controls all products in (1) at once.
   For instance, for a matrix polynomial supported on words of at most \(k\) such powers, all Gram moments through \(N\) agree when the inputs agree on relations through length \(16kN\), using the same coefficients and words in the two evaluations.
4. The two word problems have the same Turing degree.
   This degree assertion extends to countable inputs with a numbered generating list using the preliminary embedding of C2252.
   Thus for **each** degree the three universal assertions of [C2099 (1)](Yin_C_A2099_v1.md#statement) have their same truth value on restricting to pairs in C2252, either at that degree or with that degree as an upper bound.
   These are integrality of all complex group-ring ranks, equality \(D_G=R_G\), and the rank residues forming a group.
   Here the degree comparison refers to the unrestricted torsion-free class there, with no amenability or soficity restriction.
   The further fixed group testing universal deletion in C2252 may have degree \(0'\) with every complex group-ring rank individually computable in that degree.

## Argument

### Word and membership tests with the marks killed

Use the notation of C2252 throughout.
In this section **all groups are barred**, so the \(q_j\)'s are killed while \(T\) stays free.
We omit bars here only.
We need actual membership algorithms before comparing the numbers of visits to vertices.
Use free products, the [normal-form interfaces](Yin_C_A0377_v3.md#normal-form-source) and the [tree of an amalgam](Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability).
For \(V=A*_C B\) the tree has vertices \(xA,xB\) and edges \(xC\) between them.
A finite path can be reduced by cancelling successive reversed edges using the edge tests, obtaining the unique geodesic between its endpoints.

In \(P\) and \(P'\) use [the algorithms of C561](Yin_C_A0561_v1.md#word-tests) for equality and powers of the generators and of \(c,c'\).
Thus membership with expressions in \(C\) in each vertex follows by reading the free product form of the column of C2252 (5).
The leading exponent modulo \(M\) gives the first start, the label is tested as a loop power or the indicated directed step, and from its terminal end one adds the intervening exponent to find the next start.
The final exponent must return to residue zero.
Pure powers are tested by divisibility by \(M\).
The same algorithm modulo \(d\) works for \(K_A,K_B\) using the combined pieces of [C2252 (7)](Yin_C_A2252_v1.md#the-two-subgroups).
At \(0,-1\) arbitrary \(P\) or \(P'\) labels are allowed, on \(\{2,3,4\}\) there are only the directed paths with prescribed nontrivial powers for distinct ends, and the extra loops in \(K_A\) have cyclic labels in the free group \(T\).
The descriptions in C2252 give both necessity and reconstruction.
In particular the word problem of \(V\) is decidable.

We will use the following three product membership tests with factors returned.
\[
      K_B b^{-\epsilon}C\quad\text{in } B\quad(\epsilon=0,1),
            \qquad A_0 C,\quad A_0 K_A\quad\text{in } A .             \tag{3}
\]

* In the first product absorb an initial \(C_0\) part of the last factor into \(K_B\) using \(b^{-\epsilon}C_0 b^\epsilon\le K_B\).
  The remaining word is empty or starts with \(b^i(c')^m b^{-i}\) from the last family, \(m\ne0\), with no preceding pure power.
  In the latter case its first \(P'\) syllable survives.
  Indeed the \(b\) exponent just before it cannot be zero since \(i-\epsilon\) avoids all possible final residues of \(K_B\), including zero.
  Try every \(P'\) syllable of the input and every last-family index \(i\), prefixing the suffix from that syllable by \(b^i\) to test it in \(C\).
  For each successful suffix \(s\) test the input multiplied on the right by \(s^{-1}b^\epsilon\) in \(K_B\).
  Include \(s=1\).
* In the other products expand in \(A=A_0*T\).
  Test first for membership in \(A_0\).
  Otherwise the first \(T\) syllable of the second factor survives multiplication on the left by \(A_0\).
  Before this syllable the old pieces and pure powers can be absorbed in \(A_0\).
  What remains starts with \(a^i\) for one of the extra loops of \(C\), or \(a^i,a^{i-1}\) in the \(K_A\) test, followed by that first \(T\) syllable.
  In the latter case choose the displayed representatives, absorbing multiples of \(d\) on the left.
  The nonzero intervening exponents in the combined form ensure distinct extra syllables remain separated in \(A_0*T\).
  Thus prefix that suffix in each indicated way, test in the second subgroup and check that removing it leaves an element of \(A_0\).

All successful decompositions are checked by multiplication, so these finite searches suffice.

### Locating a common edge

Let \(X_A\) be the union of the \(T_A\) translates of the two edges \(b^{-\epsilon}C\), \(\epsilon=0,1\), including endpoints.
They share the vertex \(B\).
Define \(X_B\) by using \(T_B\) and \(a^{-\eta}C\), \(\eta=0,1\), with central vertex \(A\).
Both unions are connected subtrees, since each subgroup is generated by elements fixing vertices of its indicated two edges and the union of successive translates along a generator word is connected.

In \(X_A\) the stabilizer in \(T_A\) of \(B\) is \(K_B\).
The two vertices \(b^{-\epsilon}A\) are in distinct \(T_A\)-orbits and have stabilizers \(b^{-\epsilon}A_0 b^\epsilon\).
Indeed if \(b^\epsilon t b^{-\eta}\in A\) for \(t\in T_A\), use the reduced expression in [C2252 after (8)](Yin_C_A2252_v1.md#the-two-subgroups).
Two or more internal \(A_0\setminus C_0\) letters are impossible by reduction.
With one, both outer factors in \(B\) after shifting must belong to \(C\).
By (8) both shifts equal that of the one letter, and the outer factors belong to \(C_0\).
With none use (8) directly.
The parallel statements for \(X_B\) have central stabilizer \(K_A\) and outer stabilizers \(a^{-\eta}B a^\eta\), by the left-column test there.

Consequently one can trace any given geodesic starting from the center inside either subtree, returning the vertex representatives and translating subgroup elements.
In \(X_A\) the incident edges at \(B\) are \(k b^{-\epsilon}C\), \(k\in K_B\), tested by (3).
At \(b^{-\epsilon}A\) they are \(b^{-\epsilon}z C\), \(z\in A_0\), tested by \(A_0 C\).
At a translate first undo the recorded translation.
These same tests supply the next translation, for example \(b^{-\epsilon}z b^\epsilon\in T_A\) after the outer vertex.
In \(X_B\) use \(K_A a^{-\eta}C=K_A a^{-\eta}\) and all the edges at the outer \(B\) vertices.
By connectedness a vertex beyond a failed step cannot lie in that subtree on this geodesic.
This already decides membership in \(T_A\) by tracing from \(B\) to \(xB\) and, if the endpoint is \(t B\) with \(t\in T_A\), testing \(t^{-1}x\) in \(K_B\).
It gives \(T_B\) membership in the same way.

We also need to decide \(x\in T_A T_B\).
This is equivalent to \(X_A\) and \(xX_B\) having a common edge.
Indeed the possible products from a common edge lie in
\[
                        T_A b^{-\epsilon} C a^\eta T_B=T_A T_B ,
\]
using \(a^{-\eta}Ca^\eta\le K_A\), \(b^{-\epsilon}a^\eta b^\epsilon\in T_A\) and \(b\in T_B\).
The reverse follows already with \(\epsilon=\eta=0\).
To find an intersection trace the geodesic from \(B\) to \(xA\) inside the first tree, and in reverse inside the second.
If the subtrees meet, some vertex of intersection lies on this path, since the paths from the two endpoints to any shared vertex branch from it at a common vertex.
A shared \(B\)-type vertex gives a shared edge since the second subtree has its full star.
At a shared \(A\)-type vertex write the two representatives as
\[
                           t b^{-\epsilon} A=x s A,\qquad
                                 t\in T_A,\quad s\in T_B .
\]
They have a common incident edge precisely if
\[
                         b^\epsilon t^{-1}x s\in A_0 K_A .
\]
In fact the first star has representatives \(t b^{-\epsilon}z\) for \(z\in A_0\), and the second \(x s k a^{-\eta}\) for \(k\in K_A\).
In comparing them use \(C a^\eta\subseteq a^\eta K_A\) and \(a^\eta\in A_0\), with \(\eta=0\) sufficient in reverse.
This is the last test of (3).
If a shared edge exists anywhere, the path from a shared vertex to that edge lies in both subtrees, so this procedure detects one.
Representatives or direct enumeration with the word test give factors in every positive case.

It follows that \(J=V*_{T_B} V\) has decidable word problem and one can decide membership in \(H=\langle T_A^{(1)},T_A^{(2)}\rangle\).
Indeed for a reduced word with at least two vertex factors in \(J\), the first factor must be in \(T_A T_B\).
Write it as \(t s\) in that product, keep \(t\) and pass \(s\) to the next factor.
Repeat, requiring the last adjusted factor to belong to \(T_A\).
Necessity follows because a reduced expression in the two \(T_A\)'s differs from the given one by transfers in \(T_B\) at junctions.
Any two choices of transfer differ on the left by an element of \(T_A\cap T_B\), which can be absorbed on the next side.
Sufficiency follows by multiplication.
For an element in one vertex use \(H\cap V^{(i)}=T_A^{(i)}\), also by reduced expressions.
All algorithms here include the empty marking.

### Counting visits instead of expanded lengths

Restore the bars on the groups with the marks killed.
At each of the three amalgams the projection to the barred amalgam is injective on the edge group and maps it onto the corresponding edge group, by [C2252 (5)–(9)](Yin_C_A2252_v1.md#the-two-subgroups) and [the verification for \(H\)](Yin_C_A2252_v1.md#two-successive-doubles).
Thus to test membership of an element of a vertex in the edge, project and use the barred algorithms.
On success lift the edge word by its given generators and compare with the original element in the **unbarred** vertex.
There is just one possible lift as an element of the edge.
Only the final comparison in the vertex needs further unbarred tests.

Use the following count at each stage.
Suppose the input is a product of \(l\) blocks, each expanded in the amalgam as vertex letters whose images give a reduced alternating expression in the barred amalgam.
A single vertex letter is allowed, and an empty block can be dropped.
More generally we only need the property that within a block the walk in the barred tree visits each vertex at most once.
For a vertex letter \(x\) in vertex group \(D\) with preceding product \(w\), the walk runs from the midpoint of the edge \(\bar w\bar C\) to the midpoint of \(\bar w\bar x\bar C\) via \(\bar w\bar D\), using \(\bar C\) here for the current barred edge group.
A reduced alternating expression with letters outside the edge gives a geodesic.
An outer letter belonging to the edge simply makes a return to the same midpoint through the outer vertex.
That vertex is still visited only once when the other letters are outside the edge, or when just the two outer letters at opposite vertices remain.

Group adjacent letters from the same vertex group into a single list.
Remove an internal list whenever its value lies in the edge, joining the two neighboring lists with one transferred edge element.
Use the actual unbarred tests above.
If no internal removal is possible and at least three lists remain, the element is nonidentity by normal form.
For two remaining lists test membership of both in the edge and compare their values there.
For one, use the vertex identity test.
Each current list contains original vertex letters all visiting the same vertex in the barred tree.
This holds initially, and crossing a removed list has the effect of an edge element, so the two neighboring visits on the same side are at the same vertex.
In particular there are at most \(l\) such original letters per list.
Between two consecutive ones in the list there is at most one transferred edge element, since a removal inserts a single transfer and keeps both boundary letters.
Thus **every** unbarred vertex word to be tested has at most \(2l\) factors consisting of original letters and arbitrary edge elements.
This includes the extra inverse lift in the final comparison.

Apply this count from the top down.

* At \(G=J*_H J\) a power \(g^m=v^m a^m\) uses the alternating word in \(b_2 b_1^{-1}\) or its inverse for \(v^m\), with \(a^m\) absorbed at its last letter since \(a\in H\).
  The word stays reduced in \(\bar G\) since \(b\notin\bar H\) in the barred construction.
  A power \(h^m\) is a single letter in the first \(J\).
  Drop zero powers.
  We need word tests in \(J\) on at most \(2k\) blocks, each a power of \(h\), a \(b^{\pm1}\) possibly followed by a power of \(a\), or an arbitrary element of \(H\).
* At \(J=V*_{T_B} V\) use the analogous expansion \(h^m=u^m b^m\), with \(a\notin\bar T_B\) and \(b\in T_B\).
  Each \(b^{\pm1}a^m\) is in one \(V\).
  For an \(H\) element the two \(T_A\)'s give a reduced word staying reduced in \(\bar J\) by C2252 (6).
  Such words can be obtained by reducing in the barred subgroups and lifting, since \(H\simeq\bar H\).
  Now the tests in \(V\) use at most \(4k\) blocks from \(T_A,T_B\), powers of \(a\), and \(b^{\pm1}a^m\).
* At \(V=A*_C B\) the last two types are already single letters or products in the indicated order, omitting a trivial power when necessary.
  The \(T_A,T_B\) words have the forms of [C2252 after (8)](Yin_C_A2252_v1.md#the-two-subgroups), with all internal letters staying outside the edge in \(\bar V\).
  One may obtain them by the reductions in the barred groups and lift them as just explained.
  The \(A\) letters from \(T_A\) belong to \(A_0\).
  Those from \(T_B\) are of the form \(a^\epsilon z a^{-\eta}\) for \(z\in K_A\) and \(\epsilon,\eta\in\{0,1\}\), allowing missing shifts.
  The \(B\) tests use no \(Q\).
  There remain tests in \(A\) of products of at most \(8k\) factors from \(A_0\), the displayed shifted \(K_A\) elements, or \(C\subseteq K_A\).

For this last step write
\[
  A=Q*\bar A=
      \left(*_{z\in\bar A} Q_z\right)\rtimes\bar A,\qquad
                  Q_z=zQz^{-1}.
\]
This follows by collecting the \(\bar A\) factors on the right, with distinct consecutive indices giving a reduced free product word after expanding the conjugates.
Within each of the last \(8k\) factors one can arrange that **each index occurs at most once**, with just a single \(q_j^{\pm1}\) there.
For \(A_0\) there are no occurrences.
For \(K_A\) take the combined form of C2252 before (7) by computing it in \(\bar K_A\) and lifting by the pieces.
Allow the extra powers at the ends.
The only marks occur in powers of \(q_j t_j\).
On projecting to \(\bar A=(P*T)*\langle a\rangle\), a positive power records indices just before each step \(t_j\), and a negative one just after each step \(t_j^{-1}\).
These indices within a run are distinct.
Between any two runs there is at least one nonzero power of \(a\), and all intervening internal syllables stay nontrivial in the barred form.
Hence no two indices in distinct runs coincide by free product normal form.
The extra end shifts do not change this argument.
Multiplication by the earlier projected factors just translates all indices of the given factor.

It follows that in free product reduction at any single index \(z\) there are at most \(8k\) marked letters available in total, even if cancellations bring several runs together.
Every test in that copy of \(Q\) is therefore covered by (1).
The construction and all searches that use the barred groups are independent of the word problem of \(Q\).
This proves the asserted uniform algorithm.

### A retraction on the underlying metric spaces

Fold \(G\to J\to V\), fixing the first copy and sending \(g,h\) to \(a,b\).
Map \(A\) to the unrestricted wreath product
\[
                            Q^{\bar V}\rtimes\bar V
\]
with action \((xF)(z)=F(x^{-1}z)\).
Send \(\bar A\) to its copy in \(\bar V\) with trivial function part, and \(q\in Q\) to the function equal to \(q\) at \(1\) and to \(1\) elsewhere, with trivial group part.
For each positively oriented basis row of (5) in C2252 let \(s\) be its barred image and \(D_s\) its function part on the \(A\) side.
This function is trivial except for rows with label \(q_j t_j\), when it takes the value \(q_j\) at \(a^i\) for the corresponding index \(i\) and is trivial elsewhere.

Choose \(F\in Q^{\bar V}\) so that
\[
                      F(z) F(s^{-1}z)^{-1}=D_s(z)                    \tag{4}
\]
for every row and every \(z\).
Indeed the edges \(s^{-1}z\to z\) form a forest since the rows freely generate \(\bar C\), with components the orbits \(\bar C z\).
In each component at most one edge has nonidentity right side, since \(a^i,a^{i'}\) for different such rows cannot belong to the same orbit by the pure-power test modulo \(M\).
Set \(F=1\) on components with none.
On a component with one such edge use \(1\) on its initial side and \(q_j\) on its terminal side after removing that edge.

Map \(y\in B\) to \((F,1)(1,y)(F,1)^{-1}\).
Equation (4) gives agreement on the entire edge, hence a homomorphism on \(V\).
For \(b^m\) its function part \(F(z) F(b^{-m}z)^{-1}\) always has length at most one in \(Q\).
If \(M\mid m\), the function is trivial by the row for \(c=b^M\).
Otherwise both values cannot be nonidentity, since that would give
\[
                        b^m\in\bar C a^{i-i'}\bar C
\]
for some two indicated indices, possibly equal.
As \(b^m\in B\), this forces \(a^{i-i'}\in B\cap\bar A=\bar C\), then \(b^m\in\bar C\), contradicting the pure-power test in \(B\).

For an input \(y\in G\) take the value at \(1\) of the function part of its image.
This gives the retraction and left equivariance by the formula on \(Q\).
The multiplication rule evaluates the next function at the inverse of the current group part, giving precisely (2).
It yields the metric lower bound by following a path of powers.
The fixed recovery words of C2252 give the upper bound.

### Markings and degrees

Use the usual topology given by agreement on finite word relations.
If \(L_n\ge1\) bounds the lengths of the recovery words of C2252, agreement of output relations through \(L_n j\) implies agreement of input relations through \(j\).
The other direction follows from (1), even for the unbounded exponents stated there.
Each trace of a Gram power through \(N\) tests identity of products with at most \(2kN\) powers, proving the moment assertion.
The two algorithms give both word problem reductions.
For a numbered input first apply [C2095 v2 (1)](Yin_C_A2095_v2.md#an-embedding-preserving-the-monoid), which preserves the degree.

For each of the degree classes in the statement, any failure of the rank monoid condition persists by C2252 (3), and on the constructed group also forces \(D_G\ne R_G\).
Any failure of integrality likewise persists.
Thus [C2099 (1)](Yin_C_A2099_v1.md#statement) gives all three restricted tests.
Finally take the group of [C2095 v2 (2)](Yin_C_A2095_v2.md#two-tests-for-the-universal-assertions) as input.
Its degree is \(0'\) and the monoid is unchanged.
Every output rank differs by an integer from some input rank and so is individually computable in that degree.
This last observation does not give a uniform choice of the input rank or integer.

## Current assessment

[Selected decision](#decision-reviewed-power-blocks)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T05:31 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Linear relation bound for arbitrary powers, metric retraction, marked spaces, Gram moments and word problem degree assertions. |
| argument | [Argument](#argument) | Three product tests, subtrees, reductions with visit counts, wreath product and consequences. |
| dependency | [C2252](Yin_C_A2252_v1.md#decision-reviewed-two-actions) | Exact construction, subgroups and their reductions, projections and rank monoid. |
| dependency | [C561](Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | Algorithms in the auxiliary groups and parsing of the original columns. |
| dependency | [Normal forms](Yin_C_A0377_v3.md#normal-form-source) | Amalgam reductions, embeddings and junction transfers. |
| dependency | [Tree action](Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) | Amalgam tree with vertex and edge cosets. |
| dependency | [C2095 v2](Yin_C_A2095_v2.md#decision-reviewed-numbered-embedding) | Degree of the numbered embedding and the fixed monoid test. |
| dependency | [C2099](Yin_C_A2099_v1.md#decision-reviewed-prescribed-degrees) | Equivalence of the three universal assertions with the indicated degree restrictions. |

### Decision reviewed-power-blocks

| Field | Value |
| --- | --- |
| date | 2026-12-29T05:34 |
| status | proved |
| reason | I accept (1)–(4) and the consequences after R2223. In the first double expansion of \(h^m=u^m b^m\) take the final \(b^m\) as the outer edge letter on the side opposite the last letter of \(u^m\). Then the visit count applies also at negative exponents. The relation bound controls input lengths and the retraction controls distances. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Linear relation bound for arbitrary powers, metric retraction, marked spaces, Gram moments and word problem degree assertions. |
| argument | [Argument](#argument) | Three product tests, subtrees, reductions with visit counts, wreath product and consequences. |
| dependency | [C2252](Yin_C_A2252_v1.md#decision-reviewed-two-actions) | Exact construction, subgroups and their reductions, projections and rank monoid. |
| dependency | [C561](Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | Algorithms in the auxiliary groups and parsing of the original columns. |
| dependency | [Normal forms](Yin_C_A0377_v3.md#normal-form-source) | Amalgam reductions, embeddings and junction transfers. |
| dependency | [Tree action](Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) | Amalgam tree with vertex and edge cosets. |
| dependency | [C2095 v2](Yin_C_A2095_v2.md#decision-reviewed-numbered-embedding) | Degree of the numbered embedding and the fixed monoid test. |
| dependency | [C2099](Yin_C_A2099_v1.md#decision-reviewed-prescribed-degrees) | Equivalence of the three universal assertions with the indicated degree restrictions. |
| review | [R2223](../audits/reviews/Yin_R_A2223_v1.md#finding) | Independent inspection of all four assertions and the direct dependencies, including the product membership and visit counts. |
