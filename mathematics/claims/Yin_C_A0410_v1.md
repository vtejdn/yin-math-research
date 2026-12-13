---
author: Yin
---

# Torsion-free groups exchanging two regular trees and the limits of quotient tests

For the [complex Atiyah question](../tasks/Yin_T_A0001_v1.md#contract), the [finite tests in C407](../claims/Yin_C_A0407_v1.md#finite-tests-on-the-vertex-groups) suggest mapping a group that exchanges two trees to groups with odd rank denominator.
We construct examples in which every grading-preserving test of odd degree and odd target denominator must already be faithful on the group.
This obstruction persists after passage to any subgroup of odd finite index.
It does not decide which of the two possible denominators occurs.

## Statement

### Construction

Let \(q\equiv3\pmod4\) be an odd prime power and put \(c=-1,\ \tau=1/2\) in \(\mathbb F_q\).
The element \(c\) is a nonsquare since \(\mathbb F_q^\times\) has order \(q-1\) not divisible by four.
Write \(L=\mathbb F_q[Z]\) with \(Z^2=c\), \(\bar x=x^q\) and \(N(x)=x\bar x\).
Thus \(\bar Z=-Z\).
Use the [quaternion algebra of Stix and Vdovina, §3.1](../literature/pdf/SV17--arxiv-v1.pdf#page=10) over \(k=\mathbb F_q(t)\),
\[
             \mathcal D=k\langle Z,F\rangle/
                 (Z^2-c,\ F^2-t(t-1),\ ZF+FZ).
\]
For \(x\in L\) put \(r_x=(tZ+xF)Z\).
As in [Definition 15](../literature/pdf/SV17--arxiv-v1.pdf#page=14), take two sets of projective classes in \(\mathcal D^\times/k^\times\),
\[
      A=\{a_\xi=[r_\xi]:N(\xi)=1\},\qquad
      B=\{b_\eta=[r_\eta]:N(\eta)=-1\}.
\]
Thus \(\Gamma=\langle A,B\rangle\) is the group \(\Gamma_\tau\) of [Definition 19](../literature/pdf/SV17--arxiv-v1.pdf#page=15), since \(-c=1\) and \(c\tau/(1-\tau)=-1\).

Choose \(\zeta\in L\) with \(N(\zeta)=-1\).
Indeed the sets of squares including zero and of numbers \(-1-y^2\) each have size \((q+1)/2\) in \(\mathbb F_q\), so there are \(x,y\) with \(x^2+y^2=-1\).
Then \(\zeta=x+yZ\) works.
The assignments
\[
           \beta(a_\xi)=b_{\zeta\bar\xi},\qquad
           \beta(b_\eta)=a_{\zeta\bar\eta}
 \tag{1}
\]
define an automorphism of order four.
Let \(s\) generate a cyclic group of order four, acting on \(\Gamma\) by \(\beta\).
Write \(P=\mathbb F_2^2\) with basis \(e_1,e_2\), and let \(s\) act on \(P\) by interchanging them.
The homomorphism \(\pi:\Gamma\to P\) sends \(A\) to \(e_1\) and \(B\) to \(e_2\).
Use the quotient map
\[
 \begin{aligned}
 \Pi:\Gamma\rtimes\langle s\rangle&\longrightarrow P\rtimes\langle s\rangle,\\
                      \gamma s^i&\longmapsto(\pi(\gamma),s^i)
 \end{aligned}
\]
and put
\[
    z=(e_1,s),\qquad
    G=\Pi^{-1}(\langle z\rangle),\qquad
    \Gamma_0=\ker\pi .
 \tag{2}
\]
In particular \(G/\Gamma_0=\langle z\rangle\cong C_4\).
Let \(\epsilon:G\to C_2\) send \(\gamma s^i\) to \(i\bmod 2\).
For \(q=3\) one may take \(\zeta=1+Z\), giving the example on two trees of degree four.

### Conclusions

1. \(G\) is torsion-free and acts simply transitively on the vertices of \(T_{q+1}\times T_{q+1}\), where \(T_{q+1}\) is the regular tree of degree \(q+1\).
   The action is by individual isomorphisms of factors and the permutation \(\epsilon\).
   The \(q+1\) elements \(a_\xi s\) generate \(G\).
2. Every subgroup of finite index in \(G\) has finite abelianization and is just infinite, meaning it is infinite and all its nontrivial normal subgroups have finite index.
3. For every \(J\le G\) of odd finite index,
   \[
             \epsilon(J)=C_2,\qquad d(J)=d(G)\in\{1,2\},
   \]
   using the rank denominator of [C399 v4](../claims/Yin_C_A0399_v4.md#rings-rank-groups-and-filtrations).
   Let \(Q\) be a discrete group with \(d(Q)\) finite and odd, equipped with a homomorphism onto \(C_2\) of kernel \(N\).
   Set \(R_Q\) equal to the actual \(*\)-regular closure of \(\mathbb CQ\) in \(L^0(\mathcal N(Q))\), and similarly for \(R_N\).
   Fix \(u\in Q\setminus N\) and an odd integer \(b\ge1\).
   For every unital complex algebra homomorphism
   \[
       \rho:\mathbb CJ\longrightarrow M_b(R_Q),\qquad
       \rho(g)\in M_b(R_N) u^{\epsilon(g)}\quad(g\in J),
    \tag{3}
   \]
   the restriction \(J\to{\rm GL}_b(R_Q)\) is injective.
   This does not require the vertex matrices of C407 to be inverted.
   In particular any group homomorphism \(J\to Q\) over \(C_2\) is injective.
   For an arbitrary map (3) we assert no injectivity on the group algebra.

## Argument

### The relations and the exchange of factors

Use the [componentwise action of Stix and Vdovina, §4.1](../literature/pdf/SV17--arxiv-v1.pdf#page=18) and the [identification of neighbors in Proposition 26](../literature/pdf/SV17--arxiv-v1.pdf#page=20).
We rederive the simple transitivity and torsion-freeness of [Theorem 28](../literature/pdf/SV17--arxiv-v1.pdf#page=21) to separate these statements from the displayed relations in the source.
Let \(o\) be their distinguished vertex.
Order the factors as \(T_\infty,T_\tau\), so \(A\) and \(B\) take \(o\) bijectively to the neighbors in the first and second coordinates respectively.
Each set has size \(q+1\) by [Lemma 16](../literature/pdf/SV17--arxiv-v1.pdf#page=14).
It follows that \(\Gamma\) acts transitively on the vertices.
Indeed the orbit contains all neighbors of each of its vertices and the product graph is connected.
The parities of the two displacements of \(o\) give the homomorphism \(\pi\), since each tree automorphism preserves or interchanges the two parts of its bipartition.

We verify (1) directly on the quaternionic relations.
For \(x\in L\) one has \(Fx=\bar xF\), whence
\[
          r_x r_y
           = c^2 t^2-c x\bar y\, t(t-1)-c(x+y)tZF.
 \tag{4}
\]
In particular \(r_x r_{-x}\) is a nonzero central scalar for the labels used here.
Thus taking the inverse negates a label.
For \(\xi,\mu\) of norm \(1\) and \(\eta,\lambda\) of norm \(-1\) one obtains
\[
 a_\xi b_\eta=b_\lambda a_\mu
   \quad\Longleftrightarrow\quad
 \xi+\eta=\lambda+\mu,\qquad \xi\bar\eta=\lambda\bar\mu .
 \tag{5}
\]
Indeed neither sum vanishes since the norms are different.
In the decomposition \(\mathcal D=L(t)\oplus L(t)ZF\) the second components in (4) force any projective ratio to be in \(L\cap k=\mathbb F_q\).
Evaluating the first components at \(t=1\) then forces that ratio to be \(1\).
Comparison gives (5) and substitution gives its converse.
This is the calculation of [Proposition 22, (3.8)–(3.9)](../literature/pdf/SV17--arxiv-v1.pdf#page=16) in the present parameters.

In particular no \(a_\xi\) commutes with any \(b_\eta\).
Otherwise \(\xi\bar\eta=\eta\bar\xi\) gives \(\eta/\xi\in\mathbb F_q^\times\).
Its norm would be a square, contradicting \(N(\eta)/N(\xi)=-1\).

The cancellations and the mixed relations (5) suffice for all words.
To interchange \(b_\lambda a_\mu\) put \(w=\lambda+\mu\) and take
\[
            \xi=\bar\mu\, w/\bar w,\qquad
            \eta=\bar\lambda\, w/\bar w.
\]
These have the required norms and satisfy (5), since \(\xi+\eta=w\) and \(\xi\bar\eta=\bar\mu\lambda\).
Reordering adjacent letters of types \(BA\) into \(AB\) consequently puts every word in the form of a word in \(A\) followed by a word in \(B\).
Cancel adjacent inverse pairs within each part.
A nonempty reduced word in \(A\) gives a path without immediate reversals in the first tree, so its endpoint differs from the starting vertex in that coordinate.
The subsequent \(B\)-word cannot change this coordinate.
If only the \(B\)-word remains, the same statement applies in the second coordinate.
Thus any word fixing \(o\) reduces to the empty word.
This proves simple transitivity as well as completeness of the indicated relations.
The vertex graph is now identified with the Cayley graph, with neighbors given by right multiplication by the two sets.
In particular every vertex at distance one in each coordinate is reached by an element \(a_\xi b_\eta\).

We record also why \(\Gamma\) has no torsion.
A finite-order automorphism of a tree fixes a vertex or interchanges the endpoints of an edge.
Indeed the convex hull of a finite orbit is a finite invariant subtree, which reduces to a vertex or an edge by successively removing all leaves.
An automorphism of odd order therefore fixes a vertex.
An odd order element of \(\Gamma\) fixes a tuple and is trivial.
Any nontrivial torsion would now give an involution.
Choose a tuple with displacement at most one in each coordinate under that involution, using fixed vertices or endpoints of interchanged edges.
Conjugate it in \(\Gamma\) to have that displacement at \(o\).
The resulting element is in \(A\), in \(B\) or of the form \(a_\xi b_\eta\) by simple transitivity.
The first two cases have infinite order by the reduced path argument, since inverse labels are distinct.
In the last case \(a_\xi b_\eta=b_{-\eta}a_{-\xi}\) would imply \(\xi+\eta=-\eta-\xi\) by (5), impossible in odd characteristic since the sum is nonzero.

The label map \(x\mapsto\zeta\bar x\) exchanges the two norms and preserves negation.
It conjugates both sums in (5) and multiplies them by \(\zeta\).
It conjugates both products there and multiplies them by \(-1\).
After exchanging the two sides of the mixed relation, these are exactly its required identities.
This proves that (1) defines an endomorphism.
Its square negates each label, so it has order four since the generators have infinite order.
The use of an exchange at \(\tau=1-\tau\) is suggested by [Proposition 38](../literature/pdf/SV17--arxiv-v1.pdf#page=27).
The conjugation of labels in (1) ensures the indicated square.

The permutation \(g o\mapsto\beta(g)o\) of the vertices exchanges the two edge directions and fixes \(o\).
Such a graph automorphism is given by isomorphisms between the two trees followed by a swap.
Indeed a component of the graph using only one direction is a whole coordinate slice, so the two output coordinates depend only on the opposite input coordinates.
The inverse has the same property and adjacency is preserved in each direction.
Conjugating left multiplication by \(g\) with this permutation gives left multiplication by \(\beta(g)\).
This realizes \(s\) in the required action of the semidirect product.
It also shows that \(\pi\beta\) is \(\pi\) followed by the swap on \(P\), verifying the quotient in (2).

### Vertices and torsion

The four powers \(z^i,\ 0\le i<4\), have respective \(P\)-coordinates
\[
                    0,\ e_1,\ e_1+e_2,\ e_2 .
\]
They exhaust \(P\) once.
For every \(\gamma\in\Gamma\) there is therefore exactly one \(i\) modulo four with \(\gamma s^i\in G\).
Since \(s\) fixes \(o\), simple transitivity of \(\Gamma\) gives simple transitivity of \(G\).
The elements taking the base vertex to neighbors in the two sets of directions are \(a_\xi s\) and \(b_\eta s^{-1}\).
The second set is exactly the inverses of the first by (1).
The subgroup they generate reaches all neighbors of \(o\), hence all neighbors of each vertex it reaches by translation, so it is transitive by connectedness.
The vertex stabilizer is trivial, hence this subgroup equals \(G\).

Every finite cyclic subgroup of \(G\) injects into \(G/\Gamma_0\) because \(\Gamma_0\le\Gamma\) is torsion-free.
Thus any nontrivial torsion gives an involution \(w=\gamma s^2\) with \(\pi(\gamma)=e_1+e_2\).
The element \(s^2\) acts componentwise and fixes \(o\), so \(w\) exchanges the two parts of the bipartition in each tree.
An involution of a tree doing this interchanges the endpoints of some edge.
Indeed the path from a vertex to its image has odd length and the involution reverses it, interchanging the endpoints of the middle edge.
Choose independently one endpoint in each tree, obtaining a tuple \(v\) with displacement \((1,1)\) under \(w\).

Choose \(r\in\Gamma\) with \(r v=o\).
Then
\[
      r w r^{-1}=\gamma' s^2,\qquad
      \gamma'=r\gamma\beta^2(r^{-1}),\qquad
      \pi(\gamma')=\pi(\gamma).
\]
The last equality uses that \(\beta^2\) acts trivially on \(P\).
In particular this conjugation preserves the coset required in (2), although we did not assume \(r\in G\).
The vertex \(\gamma'o\) has displacement \((1,1)\) from \(o\), so \(\gamma'=a_\xi b_\eta\) for suitable labels.
Squaring the conjugate now yields
\[
             1=\gamma'\beta^2(\gamma')
                       =a_\xi b_\eta a_\xi^{-1}b_\eta^{-1},
\]
contradicting (5).
This proves torsion-freeness.

### Finite-index subgroups

Use the following two conclusions of [Stix and Vdovina, Proposition 41](../literature/pdf/SV17--arxiv-v1.pdf#page=28).
Every nontrivial normal subgroup of \(\Gamma\) has finite index in \(\Gamma\), and every finite-index subgroup of \(\Gamma\) has finite abelianization.
The latter property passes to every finite-index subgroup \(U\) of \(G\) since \(U\cap\Gamma_0\) has finite index in both \(\Gamma\) and \(U\).
Its image in the abelianization of \(U\) is finite and has finite index there.
We give a separate proof for the normal subgroup assertion at finite index.

First, \(\Gamma\) embeds into \({\rm PGL}_2(L(t))\).
An explicit splitting, for comparison with the [first splitting in Lemma 9](../literature/pdf/SV17--arxiv-v1.pdf#page=10), sends
\[
 a\in L(t)\longmapsto
     \begin{pmatrix}a&0\\0&\bar a\end{pmatrix},\qquad
 F\longmapsto
     \begin{pmatrix}0&t(t-1)\\1&0\end{pmatrix},
\]
where the bar fixes \(t\).
These matrices satisfy the relations of \(\mathcal D\).
The diagonal and off-diagonal entries recover the two coefficients in \(L(t)\oplus L(t)F\), and the elements represented by scalars are precisely \(k\).
This gives the claimed embedding on projective units.

Over the algebraic closure, a nonidentity element of \(\Gamma\) has two distinct eigenlines in this representation.
Otherwise a representative up to scalar is unipotent, of finite order in positive characteristic, contradicting torsion-freeness.
The eigenvalue ratio has infinite order for the same reason.
Every projective element commuting with it fixes both eigenlines individually, since an interchange would invert the ratio without changing it.
Its centralizer therefore lies in the diagonal subgroup in this basis and is abelian.

Let \(W\) be any subgroup of finite index in \(\Gamma\).
It has no nontrivial abelian normal subgroup.
Indeed, for such a subgroup choose a nonidentity element.
All other nonidentity elements in the subgroup have exactly its two eigenlines, since they are diagonal in this basis with distinct eigenvalues.
Normality then makes \(W\) preserve the unordered pair.
A subgroup of index at most two fixes both lines individually and is abelian.
It is infinite, contradicting finite abelianization at every finite index in \(\Gamma\).
Now any two nontrivial normal subgroups of \(W\) intersect nontrivially.
Otherwise their commutators vanish, so the second subgroup lies in the abelian centralizer of any nonidentity element of the first.

Take \(U\le G\) of finite index, and a nontrivial normal subgroup \(V\) of \(U\).
Take the intersection \(W\) of the conjugates of \(U\cap\Gamma_0\) by \(\Gamma\).
It is a finite-index normal subgroup of \(\Gamma\), since \(U\cap\Gamma_0\) has finite index in \(\Gamma\).
It also has finite index in \(U\) because it has finite index in \(\Gamma_0\), which has finite index in \(G\).
Thus \(V\cap W\) is nontrivial since \(V\) is infinite.
It is normal in \(W\), and all its conjugates by \(\Gamma\) are nontrivial normal subgroups of \(W\).
There are at most \([\Gamma:W]\) such conjugates.
Their intersection is nontrivial by induction using the preceding paragraph.
It is normal in \(\Gamma\), hence of finite index there by Proposition 41.
This intersection lies in \(V\), so \(V\) has finite index in \(U\), as required.

### The graded representations

Put \(K=\ker\epsilon\).
It acts componentwise and freely on vertex pairs.
The [tree and finite-index bounds in C399 v4](../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) give \(d(K)=1\) and \(d(G)\mid2\).
A subgroup \(J\le G\) of odd finite index cannot lie in \(K\), so \(\epsilon(J)=C_2\).
The same finite-index bounds give \(d(J)\mid d(G)\) and \(d(G)\mid [G:J]d(J)\), hence equality.

Suppose the restriction to \(J\) of a map in (3) has nontrivial kernel.
The normal subgroup assertion gives a finite image.
Take \(g\in J\) with \(\epsilon(g)=1\).
Then \(X=\rho(g)\) has finite order.
The sign character of \(Q/N\) defines an automorphism \(\sigma\) of \(R_Q\) preserving actual matrix ranks.
Indeed conjugation by the diagonal unitary of the sign character on \(\ell^2(Q)\) implements the character twist, fixes the vector at the identity and hence preserves the trace.
It preserves the affiliated operations and the regular closure, fixing \(R_N\) pointwise since it fixes \(\mathbb CN\) and commutes with relative inversion.
Thus \(\sigma(X)=-X\).

Choose an even multiple \(l\) of the order of \(X\).
For the complex \(l\)-th roots of unity set
\[
            e_\lambda=\frac1l\sum_{j=0}^{l-1}\lambda^{-j}X^j .
\]
By the geometric sums these are algebraically orthogonal idempotents over \(R_Q\) with sum \(I_b\).
Their ranks add to \(b\) because their images on affiliated columns form a direct sum equal to the full module.
By [the dimension groups of regular closures](../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) each rank is a multiple of \(1/d(Q)\).
The twist exchanges \(e_\lambda\) and \(e_{-\lambda}\), so their ranks agree.
As the roots occur in disjoint pairs, \(b\,d(Q)\) is even, a contradiction.
For an ordinary group homomorphism over \(C_2\), use its complex linear extension and \(b=1\).

### Source scope and the remaining question

This project construction of 2026-12-12 UTC uses the two equal-valency tree actions in [Stix and Vdovina, arXiv:1304.5549v1](../literature/pdf/SV17--arxiv-v1.pdf#page=1).
The search concerned torsion-free lattices exchanging tree factors, square complexes and the scope of quotient tests for the strong Atiyah conjecture.
We checked the quaternion presentation, labels, mixed product comparison, action, exchange and normal subgroup statements at the passages cited above.
We use the componentwise action in §4.1, the sizes in Lemma 16, the neighbors in Proposition 26 and both assertions about \(\Gamma\) in Proposition 41 as established inputs.
The proof of Proposition 41 invokes the rank two normal subgroup theorem, with the finite central case removed by torsion-freeness.
Its assertion about all finite-index subgroups is the abelianization assertion.
The transfer of the normal subgroup conclusion here was proved separately.

For the mixed products our derivation uses the quaternion representatives.
In the source, [Corollary 23 and its proof](../literature/pdf/SV17--arxiv-v1.pdf#page=17) use the difference of the two input labels in the local permutation, whereas the presentation displayed in [Theorem 28](../literature/pdf/SV17--arxiv-v1.pdf#page=21) uses a sum for the parameters \(\xi,\lambda\).
The sum gives an incorrect relation for the stated labels already at \(q=3,\ \xi=1,\ \lambda=1+Z\).
In fact \(w=\lambda+\xi=-1+Z\) gives \(w^{1-q}=w/\bar w=-Z\).
Putting \(\eta=\bar\lambda(-Z)=-1-Z,\ \mu=\bar\xi(-Z)=-Z\) as in that display yields \(\xi+\eta=-Z\) but \(\lambda+\mu=1\), violating (5).
Using the difference \(\lambda-\xi=Z\) instead gives \(\eta=-1+Z,\ \mu=-1\), which satisfies both equations in (5).
We do not use the disputed parameter formula.
The mixed relations, their completeness and the action conclusions used here were verified separately above.
This discrepancy concerns the inspected arXiv v1 display.
We have not compared the corresponding display in the published edition.
The source inspection does not include a full proof audit or a priority claim.

In this family a nonzero character to \(\mathbb Z\) cannot be obtained even after passage to finite index.
The ordinary group homomorphism test with odd target denominator cannot use a proper quotient of an odd-index subgroup.
An embedding into such a target would already yield \(d(J)=1\) by subgroup restriction.
The matrix version of the test would require a representation faithful on the group, with no conclusion here about its existence or the invertibility of its vertex matrices.
Neither a counterexample nor integrality for \(G\) follows.

## Assessment history

### Decision tree-exchange-family

| Field | Value |
| --- | --- |
| date | 2026-12-12T23:52 |
| status | open |
| reason | The family, the finite-index argument and the obstruction for graded representations await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Construction (1)–(2) for all indicated prime powers and the three conclusions including the odd-index and matrix cases. |
| argument | [Candidate proof](#argument) | Mixed relations, geometric action and torsion, normal subgroups at finite index, and the rank argument with the sign character. |
| dependency | [Stix and Vdovina, quaternionic groups](../literature/pdf/SV17--arxiv-v1.pdf#page=10) | Sections 3.1 and 3.3, Definitions 15 and 19 and Lemma 16 on pp. 10–15, for the quaternion algebra, actual projective labels and their sizes. |
| dependency | [Stix and Vdovina, action](../literature/pdf/SV17--arxiv-v1.pdf#page=18) | Section 4.1 and Proposition 26 on pp. 18–20, for the componentwise action and the two sets of neighbors of the distinguished vertex. |
| dependency | [Stix and Vdovina, normal subgroups](../literature/pdf/SV17--arxiv-v1.pdf#page=28) | Proposition 41 for the normal subgroups of the original arithmetic lattice and finite abelianization of every finite-index subgroup. |
| dependency | [Rank denominators](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Product actions and restriction at finite index for the two possible denominators, and ranks of idempotents over the target regular closure. |
| support | [Stix and Vdovina, products](../literature/pdf/SV17--arxiv-v1.pdf#page=16) | Proposition 22, (3.8)–(3.9) and Corollary 23, for comparison with the mixed product calculations and the sign discrepancy. |
| support | [Stix and Vdovina, simple transitivity](../literature/pdf/SV17--arxiv-v1.pdf#page=21) | Attribution for the original lattice action and torsion statements of Theorem 28, proved separately here without using the displayed presentation. |
| support | [Stix and Vdovina, exchange](../literature/pdf/SV17--arxiv-v1.pdf#page=27) | Proposition 38 and the exchange of factors suggesting the modified automorphism (1). |
| support | [Finite tests](Yin_C_A0407_v1.md#finite-tests-on-the-vertex-groups) | Scope of the representation and quotient tests motivating the example, with no reliance on their proof. |

### Decision reviewed-tree-exchange-family

| Field | Value |
| --- | --- |
| date | 2026-12-13T00:18 |
| status | proved |
| reason | The independent review verifies the action, torsion-freeness, normal subgroup transfer and obstruction for odd tests. It checks the parameter discrepancy in the arXiv v1 display and the argument independent of that display. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Construction (1)–(2) for all indicated prime powers and the three conclusions including the odd-index and matrix cases. |
| argument | [Candidate proof](#argument) | Mixed relations, geometric action and torsion, normal subgroups at finite index, and the rank argument with the sign character. |
| dependency | [Stix and Vdovina, quaternionic groups](../literature/pdf/SV17--arxiv-v1.pdf#page=10) | Sections 3.1 and 3.3, Definitions 15 and 19 and Lemma 16 on pp. 10–15, for the quaternion algebra, actual projective labels and their sizes. |
| dependency | [Stix and Vdovina, action](../literature/pdf/SV17--arxiv-v1.pdf#page=18) | Section 4.1 and Proposition 26 on pp. 18–20, for the componentwise action and the two sets of neighbors of the distinguished vertex. |
| dependency | [Stix and Vdovina, normal subgroups](../literature/pdf/SV17--arxiv-v1.pdf#page=28) | Proposition 41 for the normal subgroups of the original arithmetic lattice and finite abelianization of every finite-index subgroup. |
| dependency | [Rank denominators](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Product actions and restriction at finite index for the two possible denominators, and ranks of idempotents over the target regular closure. |
| support | [Stix and Vdovina, products](../literature/pdf/SV17--arxiv-v1.pdf#page=16) | Proposition 22, (3.8)–(3.9) and Corollary 23, for comparison with the mixed product calculations and the sign discrepancy. |
| support | [Stix and Vdovina, simple transitivity](../literature/pdf/SV17--arxiv-v1.pdf#page=21) | Attribution for the original lattice action and torsion statements of Theorem 28, proved separately here without using the displayed presentation. |
| support | [Stix and Vdovina, exchange](../literature/pdf/SV17--arxiv-v1.pdf#page=27) | Proposition 38 and the exchange of factors suggesting the modified automorphism (1). |
| support | [Finite tests](Yin_C_A0407_v1.md#finite-tests-on-the-vertex-groups) | Scope of the representation and quotient tests motivating the example, with no reliance on their proof. |
| review | [Whole independent finding](../audits/reviews/Yin_R_A0352_v1.md#tree-exchange-family) | All three conclusions, all prime powers and choices of the norm label, the finite-index transfer and the group-level faithfulness statement. |

## Current assessment

[Selected decision](#decision-reviewed-tree-exchange-family)
