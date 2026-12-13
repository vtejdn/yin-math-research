---
author: Yin
---

# Finite extensions of groups acting freely on pairs of tree vertices

The [finite-extension problem](../strategies/Yin_S_A0001.md#current-allocation) for [complex strong Atiyah](../tasks/Yin_T_A0001_v1.md#contract) admits a geometric test in [C439](Yin_C_A0439_v1.md#statement).
It suffices that conjugation preserve one commensurability class of vertex stabilizers or permute the two classes.
Here we remove that assumption for cocompact actions and two classes of possibly noncocompact actions.
The rank conclusions use the [reviewed decision in C439](Yin_C_A0439_v1.md#decision-reviewed-tree-exchange) and its [independent review](../audits/reviews/Yin_R_A0381_v1.md#tree-exchange).
The deductions below were obtained for Yin on 13 December 2026 UTC in a delegated investigation.

## Statement

Let \(G\) be torsion-free with a finite-index subgroup \(K\) acting componentwise by simplicial automorphisms on two nonempty locally finite trees \(T_1,T_2\).
Assume the stabilizer in \(K\) of every vertex pair is trivial.
Subdivide once to remove inversions.
Each new pair stabilizer acts faithfully on the finite sets of old endpoints of the two coordinates, so torsion-freeness makes it trivial.
Write \(H_i=K_{x_i}\) for the stabilizer of one vertex \(x_i\in T_i\), and \([H_i]\) for its commensurability class.
All the stabilizers from the same tree are commensurable since the orbit of any given vertex under another vertex's stabilizer lies in a finite sphere.

Each of the following hypotheses suffices for \(d(G)=1\) with the [unnormalized matrix trace of C399](Yin_C_A0399_v4.md#rings-rank-groups-and-filtrations).

1. The action of \(K\) on the product is cocompact.
2. At least one \(H_i\) is finitely generated.
3. For some \(i\) there is \(a\in K\setminus\{1\}\) such that
   \[
      \forall h\in H_i\quad\exists m,n\ge 1\qquad [a^m,h^n]=1.       \tag{1}
   \]
   In particular this holds if the action on one tree or on a nonempty \(K\)-invariant subtree of it has nontrivial kernel.

There are also two [extensions to arbitrary simplicial trees](#arbitrary-simplicial-trees).
In particular, local finiteness of both trees may be dropped if a nontrivial finitely generated subgroup of \(K\) fixes a vertex on one tree and is commensurated by \(K\).
The subgroup may be smaller than the full vertex stabilizer.
Alternatively, for arbitrary trees with all stabilizers on each individual tree commensurable, conditions 2 and 3 each still suffice for the rank conclusion.

No action of \(G\) on the trees is assumed.
We also obtain \(d(G)=1\) for every torsion-free finitely generated group quasi-isometric to a product of two bounded valence bushy trees.
For the original componentwise group \(K\) acting on locally finite trees, we show that in the cocompact case the class of a bushy coordinate stabilizer is preserved when there is just one bushy coordinate, and the two classes are permuted if both coordinates are bushy.
The [exception for two lines](#two-lines) shows why such a conclusion can fail for prescribed factors.
When exactly one of the two stabilizers is finitely generated, [its class is fixed](#one-finitely-generated-stabilizer) by every automorphism of \(K\).

## Argument

Replace \(K\) by its normal core in \(G\) if necessary.
The kernel of the permutation action on the finite coset space has finite index and lies in \(K\).
Cocompactness passes to this subgroup, as does finite generation of any specified stabilizer by the finite-index generator calculation below.
In (1) use a positive power of \(a\) in the core and restrict the quantifier over \(h\) to the smaller stabilizer.
For the rank conclusions we may therefore take \(K\) normal.
The assertions about abstract automorphisms use the original \(K\) itself, without passing to the core.

### The cocompact case

An elliptic element fixes a vertex, and every other element translates on its unique axis, by the [tree calculation in C424](Yin_C_A0424_v1.md#grouping-the-denominators) checked in [R366](../audits/reviews/Yin_R_A0366_v1.md#cyclic-denominators).
Every nonzero power of a translation has the same axis.
For each coordinate put
\[
   E_i=\{b\in K:b\text{ is elliptic on }T_i\}
      =\{b\in K:b^n\in H_i\text{ for some }n\ge1\}.                 \tag{2}
\]
Indeed a fixed vertex gives a finite orbit of \(x_i\), and a translation has no periodic point.
The sets \(E_i\) are invariant under conjugation by \(K\) and intersect only at the identity.

Suppose that the product has finitely many \(K\)-orbits of vertex pairs, equivalently that the action is cocompact.
Each tree separately has finitely many vertex orbits and hence bounded valence.
Moreover, the \(H_i\)-orbits on the other tree are exactly the intersections of the \(K\)-orbits with the slice at \(x_i\), omitting empty intersections.
The action of \(H_i\) on the other tree is free on vertices and cocompact.
In particular \(H_i\) is finitely generated.
Indeed, for a free vertex action with an \(R\)-dense orbit \(Lx\) on a locally finite tree, the finitely many elements moving \(x\) by at most \(2R+1\) generate \(L\).
Approximate the successive vertices on the path from \(x\) to \(gx\) by orbit points, keeping both endpoints and multiplying the group increments.

If one tree is finite, each of its vertex stabilizers has finite index in \(K\), so its class is fixed by all automorphisms and C439 applies.
The stabilizers in the other tree are then finite by the trivial pair stabilizers, so their class is fixed as well.
Otherwise each tree contains a line.
For instance the opposite stabilizer is infinite by freeness and cocompactness on that tree, and every nonidentity element of the stabilizer translates there.
A tree with only two ends has a unique line, preserved by \(K\), and lies at bounded distance from it by the finite number of vertex orbits.
In a tree with at least three ends there is a vertex with at least three unbounded complementary components.
Every point is a bounded distance from the orbit of this vertex.
Such a tree is bushy.

#### Recovering the stabilizers of the bushy factors

We allow an isomorphism \(\theta:L\to L'\) between two groups with actions as in the cocompact case, possibly on different products \(X\) and \(X'\).
Fix base vertex pairs \(x,x'\).
The map on orbits \(gx\mapsto\theta(g)x'\) extends to a quasi-isometry \(f:X\to X'\).
In fact, choose a point of the orbit within fixed distance \(R\) of each argument, choosing that argument itself on the orbit, then apply the map on orbits.
Points distance at most one apart use group increments moving \(x\) by at most \(2R+1\).
There are only finitely many such increments by local finiteness and trivial pair stabilizers, so their images move \(x'\) by a uniformly bounded distance.
Subdivision of any geodesic into steps of length at most one gives the coarse Lipschitz bound.
The construction for \(\theta^{-1}\) gives a coarse inverse with the same kind of bound.

Apply Kapovich, Kleiner and Leeb, [Theorem B, author version dated 3 October 1996, pp. 2–3](../literature/pdf/KKL98--author.pdf#page=2), with the geometric realizations and Euclidean product metric.
The bushy factors have coarse type I in [Definitions 3.3 and 3.5, p. 9](../literature/pdf/KKL98--author.pdf#page=9).
Indeed they are periodic hyperbolic spaces with at least three boundary points, as in the example there.
Directly, every asymptotic cone is a geodesic tree since triangles are tripods.
At each sequence of points use uniformly nearby vertices with three infinite branches and take arbitrarily long legs on these branches at the rescaling lengths.
This gives infinite rays in at least three directions at every cone point, so segments can be extended in both directions and branching occurs everywhere.
The remaining product of bounded and two-ended factors has cones isometric to Euclidean space of dimension the number of two-ended factors, by the bounded distances to lines.
Use a point for an empty remaining product.

The theorem gives a bijection \(\sigma\) of the bushy factors and quasi-isometries \(f_i:T_i\to T'_{\sigma(i)}\) such that
\[
     d\big(\pi'_{\sigma(i)} f(z),f_i(\pi_i z)\big)\le D
                     \qquad (z\in X).                               \tag{3}
\]
Here \(\pi_i,\pi'_{\sigma(i)}\) are the coordinate projections.
We use only these projections, as required by Remark 1.4 when a line is present.
For \(g\in L_{x_i}\), (3) at \(x\) and \(gx\) bounds the distance from \(\theta(g)x'_{\sigma(i)}\) to \(x'_{\sigma(i)}\) by \(2D\).
The orbit is finite, so the intersection of \(\theta(L_{x_i})\) and \(L'_{x'_{\sigma(i)}}\) has finite index in the former.
Conversely if \(\theta(g)\) fixes \(x'_{\sigma(i)}\), then \(d(f_i(gx_i),f_i(x_i))\le 2D\).
The quasi-isometric lower bound gives a uniform bound on \(d(gx_i,x_i)\), so the intersection also has finite index in the latter.
Thus \(\theta\) carries the stabilizer classes for the bushy factors to their corresponding classes.
Applying this to any automorphism gives the assertions about those classes, including in the presence of a bounded factor.
With \(L=L'=K\), conjugation preserves one class if there is just one bushy factor and preserves the unordered pair if there are two.
Hence C439 applies in both cases.

#### Two lines

When both factors are two-ended, choose the two unique lines.
The subgroup of \(K\) preserving both orientations has index at most four and injects into the integer translations of the two lines, since an element fixing them pointwise fixes a vertex pair.
Hence \(G\) is virtually abelian.
Use [C399 v3, conclusion 1](Yin_C_A0399_v3.md#conclusions) with trivial kernel and torsion-free elementary amenable quotient \(G\), taking the normal core of the abelian subgroup.

The two original classes need not satisfy either condition of C439 here.
In the [Klein bottle group](Yin_C_A0129_v1.md#a-torsion-free-calibration-for-multiplicative-commutators)
\[
       G=\langle u,v\mid vuv^{-1}=u^{-1}\rangle=\mathbb Z\rtimes\mathbb Z
\]
the subgroup \(K=\langle v^2,u\rangle\cong\mathbb Z^2\) has index two.
The semidirect product is torsion-free by projection to the second infinite cyclic group and then restriction to the first.
Use \(v^2u,v^2u^2\) as independent unit translations along the two coordinates, a basis since their exponent vectors have determinant one.
The two stabilizer classes correspond to the rational lines of slopes \(1,2\) in the coordinates \((v^2,u)\).
Conjugation by \(v\) sends them to slopes \(-1,-2\).
This refutes automatic preservation for a prescribed pair of lines while leaving the rank conclusion intact.

### One finitely generated stabilizer

We use two elementary observations.
For a finite-index subgroup of a finitely generated group, fix right coset representatives including the identity.
For a word in the subgroup, let \(r_j\) represent the coset of the prefix of length \(j\).
Writing the word as the product of \(r_{j-1}s_jr_j^{-1}\) exhibits a generating set in the subgroup, finite since the letters \(s_j\) come from a finite symmetric generating set.
Conversely, adjoining finitely many representatives generates the overgroup from the subgroup.
Thus finite generation is unchanged under commensurability.

If a nontrivial group \(B\) acts freely on the vertices of a tree without inversions, let \(U(B)\) be the convex hull of its translation axes.
This subtree lies in every nonempty \(B\)-invariant subtree, since the paths between iterates of any point under a translation contain arbitrarily long intervals of its axis in both directions.
Passing to a finite-index subgroup preserves the set of axes by taking positive powers.
Thus any group commensurating \(B\) in the acting group preserves \(U(B)\).
If \(B\) is finitely generated, take the union of the \(B\)-translates of the finite paths from a base vertex to its images by generators.
This is a nonempty connected invariant subtree with finite quotient, and \(U(B)\) is a \(B\)-invariant subtree of it.
Hence \(B\) acts cocompactly on \(U(B)\).
If \(B\le L\), \(L\) acts freely on the vertices and \(L\) preserves \(U(B)\), then \([L:B]<\infty\) in this finitely generated case.
Indeed the \(L\)-orbit of a vertex in \(U(B)\) is a copy of \(L\) on which \(B\) has only finitely many orbits.

Suppose \(H_1\) is finitely generated.
If either stabilizer is trivial, that class is fixed and [C439](Yin_C_A0439_v1.md#statement) applies.
In the case of exactly one finitely generated stabilizer, a trivial one is necessarily that stabilizer and its class is fixed by all automorphisms.
Otherwise \(H_1\) acts freely on \(T_2\), and \(U_2=U(H_1)\) is \(K\)-invariant.
For every finitely generated \(L\le K\) containing \(H_1\), form a connected \(L\)-invariant subtree \(S\subset T_1\) containing \(x_1\) with finite quotient by the same generator paths.
At each vertex of \(S\) its stabilizer in \(L\) is commensurable with \(H_1=L_{x_1}\) and therefore acts cocompactly on \(U_2\).
Taking representatives for the finitely many \(L\)-orbits in \(S\) now shows \(L\) acts cocompactly on \(S\times U_2\).

For any matrix over \(\mathbb CG\), let \(G_0\) be generated by \(H_1\) and the finite union of the supports of the matrix entries.
Then \(L=K\cap G_0\) is normal of finite index in \(G_0\), finitely generated and contains \(H_1\).
Apply the cocompact case to \(L\trianglelefteq G_0\).
The [right-coset decomposition](../tasks/Yin_T_A0001_v1.md#reduction-to-finitely-generated-groups) identifies the kernel dimensions over \(G_0\) and \(G\).
This proves the assertion even for infinitely generated \(K\).

There is a stronger statement about the original classes.
If \(H_2\) is also finitely generated and nontrivial, the same argument with both axis hulls gives a cocompact \(K\)-action on \(U(H_2)\times U_2\).
Indeed \(H_2\) acts cocompactly on the first subtree and each first-coordinate stabilizer acts cocompactly on the second.
Thus all the preceding conclusions concerning classes hold, including the exception for two lines.

If \(H_1\) is nontrivial and finitely generated while \(H_2\) is infinitely generated, **every** abstract automorphism \(\theta\) of \(K\) fixes \([H_1]\).
Choose \(x_2\in U_2\), which changes neither the class nor finite generation.
Choose two noncommuting elements \(b,c\in H_2\).
They exist since a nontrivial abelian group acting freely on a tree preserves the axis of any of its nonidentity elements and embeds in its integer translations.
Take \(L\) generated by \(H_1,b,c\) and their inverse images under \(\theta\), so both \(L\) and \(L'=\theta(L)\) contain \(H_1,b,c\).
On both sides use the cocompact products just constructed.
Both first trees are bushy, since \(b,c\) act freely there and cannot preserve the same line.
In fact, a line preserved by the subgroup they generate would force an injection into integer shifts, since a reflection would fix a vertex in the subdivided tree.
Equation (3) gives either \(\theta(H_1)\sim H_1\) or \(\theta(H_1)\sim L'\cap H_2\), where \(\sim\) denotes commensurability.
In the latter case \(J=\theta(H_1)\cap H_2\) is nontrivial and finitely generated, having finite index in \(\theta(H_1)\).
It is commensurated by \(K\) as an intersection of commensurated subgroups.
Now \(H_2\) acts freely on \(T_1\) and preserves \(U(J)\), whence \([H_2:J]<\infty\), a contradiction.

### Commuting powers without finite generation

Suppose (1) holds for \(i=1\).
The preceding cases allow us to assume both stabilizers are infinitely generated, hence nonabelian by the axis argument.
Neither coordinate admits a \(K\)-invariant line or a \(K\)-invariant end.
Indeed the opposite stabilizer acts freely on that tree.
If it preserved an end, each element would act by an integer shift sufficiently far along a ray to that end, since the ray and its image eventually coincide up to a shift.
The shift is a homomorphism, and its kernel fixes vertices, so it would be injective.
The argument for a line is as above.

#### Recognizing one or two sets of elliptic elements

By (2), any \(e\in E_1\) has a power in \(H_1\).
Hence \(e\) commutes up to positive powers with \(a\), meaning that \([a^m,e^n]=1\) for suitable \(m,n\ge 1\).
Since \(E_1\) is conjugation invariant in \(K\), the same holds with \(a\) replaced by every \(K\)-conjugate of \(a\).
Write \(\gamma\) for the action on \(K\) by conjugation by any element of \(G\).
Thus every element of \(\gamma(E_1)\) commutes up to positive powers with every \(K\)-conjugate of \(\gamma(a)\).

Choose a tree \(T_j\) on which \(\gamma(a)\) translates, possible since the pair stabilizers are trivial.
If \(b\in\gamma(E_1)\) also translated there, its axis would equal the axis of every \(K\)-conjugate of \(\gamma(a)\).
Indeed commuting translations preserve each other's axes, and a translation preserving a line has that line as its unique axis.
Passing to positive powers does not change those axes.
This would give a \(K\)-invariant line.
Consequently \(\gamma(E_1)\subseteq E_j\).
Since \(E_1\ne\{1\}\) and \(E_1\cap E_2=\{1\}\), \(\gamma(a)\) translates on exactly one tree.
Taking \(\gamma\) to be the identity gives \(a\in E_2\).

If \(\gamma(E_1)\subseteq E_1\), the inclusion is equality, since some positive power of \(\gamma\) is inner in \(K\).
In every other case we have \(\gamma(E_1)\subseteq E_2\) and \(\gamma(a)\in E_1\).
The inverse automorphism also belongs to this second case, so \(a\in\gamma(E_1)\).
It follows that there is at most one image of \(E_1\) distinct from \(E_1\).
In fact if \(\gamma(E_1),\delta(E_1)\) are both different from \(E_1\), they both contain \(a\).
Thus \(E_1\cap\gamma^{-1}\delta(E_1)\) contains the nonidentity element \(\gamma^{-1}(a)\), which forces \(\gamma^{-1}\delta(E_1)=E_1\).

#### From elliptic elements to vertex stabilizers

For either coordinate, every \(K\)-commensurated subgroup \(B\) consisting of elliptic elements on that tree fixes a vertex.
Here is a direct proof allowing arbitrary \(B\).
For an elliptic element \(b\) and any vertex \(p\), the closest vertex to \(p\) fixed by \(b\) is the midpoint of the path from \(p\) to \(bp\).
Indeed the two segments from that closest point to \(p\) and to \(bp\) have distinct first edges unless \(bp=p\), by minimality of the distance.
For \(b,c\in B\) choose a vertex \(p\) fixed by \(bc\).
Since \(cp=b^{-1}p\), the midpoint just described is fixed by both \(b\) and \(c\).

Fix a root and project it to the fixed subtree of each \(b\in B\).
Any two projections lie on the path from the root to a common fixed vertex for the pair, hence are ordered by distance along a common path.
If the distances are bounded the farthest projection belongs to every fixed subtree by convexity.
Otherwise the paths to these projections exhaust a ray, and every \(b\) fixes the tail starting at its projection by the same convexity argument.
In this unbounded case \(B\) preserves exactly one end.
Indeed preserving two ends would give a line fixed pointwise by every elliptic element fixing both ends.
Every finite-index subgroup still has no fixed vertex, since a finite orbit would give \(B\) a fixed vertex at the center of the finite spanning tree, using absence of inversions.
It therefore preserves the same unique end.
Commensuration now makes this end \(K\)-invariant, a contradiction.

It follows that if \(\gamma(E_1)=E_1\), then \(\gamma(H_1)\sim H_1\).
Indeed \(\gamma(H_1)\) fixes a vertex of \(T_1\), so its intersection with \(H_1\) has finite index in \(\gamma(H_1)\).
Apply the same argument to \(\gamma^{-1}\) for the other index.
Thus the rule \(\gamma(E_1)\mapsto[\gamma(H_1)]\) is well defined and equivariant.

When there is only one image, C439 applies with the original trees.
Otherwise choose \(\delta\) from the second case.
Use two copies of \(T_1\), with actions \(k\mapsto\rho_1(k)\) and \(k\mapsto\rho_1(\delta^{-1}(k))\) for the original action \(\rho_1\).
Their elliptic sets \(E_1,\delta(E_1)\) meet only at \(1\), since \(\delta(E_1)\subseteq E_2\).
Thus the new pair stabilizers are trivial, and conjugation by \(G\) preserves the unordered pair \(\{[H_1],[\delta(H_1)]\}\).
Again [C439](Yin_C_A0439_v1.md#statement) applies.
This argument needs no identification of \([\delta(H_1)]\) with the original \([H_2]\).

#### Nontrivial kernels and an example

If \(N\ne\{1\}\) is the kernel on \(T_2\), choose \(1\ne a\in N\).
For \(h\in H_1\), all the conjugates \(h^r a h^{-r}\) belong to \(N\) and move \(x_1\) the same distance as \(a\).
Only finitely many such elements exist because the sphere is finite and \(N\) acts freely on \(T_1\).
Thus a positive power of \(h\) commutes with \(a\), giving (1) with \(m=1\).
The same reasoning applies to a nontrivial kernel on a \(K\)-invariant subtree of \(T_2\), since fixing any vertex there suffices to make the action of that kernel on \(T_1\) free.

For a finitely generated noncocompact example, let \(F=\langle s,t\rangle\) be free of rank two and let \(\chi:F\to\mathbb Z\) send \(s\) to \(1\) and \(t\) to \(0\).
Use the action on two Cayley trees of
\[
        K=\{(u,v)\in F\times F:\chi(u)=\chi(v)\}.
\]
The elements \(s^j t s^{-j}\), \(j\in\mathbb Z\), generate \(\ker\chi\) by collecting all powers of \(s\) to the right in a word.
They freely generate it, since after adjacent equal indices are combined into nonzero powers, distinct successive indices leave nonzero intervening powers of \(s\).
Thus \(K\) is generated by \((s,s),(t,1),(1,t)\), while both vertex stabilizers are copies of this infinitely generated kernel.
Both coordinate actions have nontrivial kernels.
The difference of the two \(\chi\)-values takes every integer on vertex pairs and is constant on \(K\)-orbits, excluding cocompactness.

### Arbitrary simplicial trees

Drop local finiteness of the two original trees, keeping the finite-index condition, torsion-freeness and trivial vertex pair stabilizers.
Again subdivide once.
We use the following elementary test on a subtree preserved by a group \(L\) acting without inversions.
If there are finitely many edge orbits and the stabilizers at the endpoints of every edge are commensurable, then the subtree is locally finite.
Indeed, each of the finitely many oriented edge orbits gives at most one orbit of outgoing edges at a fixed vertex \(v\) under \(L_v\).
The stabilizer of such an edge \(vw\) is \(L_v\cap L_w\) of finite index in \(L_v\).

First suppose that \(K\) commensurates a nontrivial finitely generated subgroup \(B\) fixing a vertex \(x\) on the first tree.
When passing to the normal core intersect \(B\) with that core.
This keeps a nontrivial finitely generated subgroup since \(B\) is infinite, and commensuration by the core follows by intersection.
The subgroup \(B\) acts freely on the second tree.
As above \(U=U(B)\) is \(K\)-invariant and \(B\) acts cocompactly on it with finitely many edge orbits.
It is locally finite by the test just proved, since vertex stabilizers in \(B\) are trivial.

For a finite subset \(F\) of \(G\) put \(G_0=\langle F,B\rangle\) and \(L=K\cap G_0\).
Then \(L\) is finitely generated, contains \(B\) and acts on the convex hull \(S\) of \(Lx\) with finitely many vertex and edge orbits by the generator paths from \(x\).
For any \(v\in S\) choose \(l,r\in L\) with \(v\in[lx,rx]\), allowing a singleton path.
The subgroup
\[
        B_v=B\cap lBl^{-1}\cap rBr^{-1}
\]
has finite index in \(B\) and fixes \(v\) because it fixes both endpoints.
It acts cocompactly on \(U\).
Since \(L_v\) acts freely there, one \(L_v\)-orbit in \(U\) gives \([L_v:B_v]<\infty\).
Thus every \(L_v\) is commensurable with \(B\), and \(S\) too is locally finite.
The action of \(L\) on \(S\times U\) is cocompact by the finite number of first-coordinate orbits and the cocompactness of their stabilizers on \(U\).
Apply the cocompact case to \(L\trianglelefteq G_0\) and use the coset argument with \(F\) the union of the matrix supports.
Here \(B\ne\{1\}\) is essential to forming the nonempty axis hull in this proof.

Second, suppose all vertex stabilizers in each tree separately are commensurable.
Then either the finite generation condition 2, including a trivial stabilizer, or the commuting powers condition 3 still suffices.
This commensurability persists on subdivision since an old edge stabilizer contains the intersection of its endpoint stabilizers with index at most two.
It also persists after restriction to every subgroup by intersection.
For a finite set \(F\) as above enlarge \(F\) by the generators of the specified stabilizer in case 2 or by the witness \(a\) in case 3, using the core as above.
Take \(G_0=\langle F\rangle\) and \(L=K\cap G_0\).
The convex hulls of \(Lx_i\) have finitely many edge orbits and are locally finite by the test.
The stabilizers at \(x_i\) are \(L\cap H_i\), and the chosen finite generating set or the witness with (1) still works for the restricted actions.
The locally finite case for \(L\trianglelefteq G_0\) gives the result.

### Groups quasi-isometric to a product of two bushy trees

Let \(G\) be a finitely generated torsion-free group with a word metric and a quasi-isometry \(q:G\to X\) to the product of two bounded valence bushy trees.
By [Kleiner and Leeb, arXiv v1, Theorem 1.6 and Corollary 1.7, pp. 3–4](../literature/pdf/KL09--arxiv-v1.pdf#page=3), we may replace the trees to obtain a discrete cocompact isometric action.
Two features of this conclusion matter here.

First, in [Definition 1.1 and Theorem 1.2, pp. 1–2](../literature/pdf/KL09--arxiv-v1.pdf#page=1), preservation of product structure allows permutations.
The proof of Theorem 1.6 treats a transitive orbit of factors by inducing an isometric action of one stabilizer and takes products for distinct orbits.
In the induced action, representatives \(r_s\) of the left cosets of the stabilizer \(P\) identify the copies of its tree.
The element \(g\) carries the copy for \(s\) to that for \(gs\) by the isometry of \(r_{gs}^{-1}gr_s\in P\).
These maps compose exactly, so the resulting action uses individual isometries of factors and a permutation.

Second, for a coarse inverse \(p\) of \(q\), the quasi-action \(z\mapsto q(gp(z))\) is cobounded and has only finitely many \(g\) moving a given point a bounded distance, by the quasi-isometric lower bound and finite word balls.
Restriction to each factor stabilizer is still cobounded on \(X\), since a finite-index subgroup is coarsely dense in \(G\) and any right translate by a fixed element stays a bounded distance away.
The product decomposition up to bounded error then gives coboundedness on the stabilized factor, as required by Theorem 1.6.
Under the resulting quasi-conjugacy \(F:X\to X'\), the distance between \(F(q(gp(z)))\) and \(g F(z)\) is bounded uniformly in \(g,z\).
If \(g\) fixes \(y\in X'\), it moves \(F(z)\) by at most \(2d(F(z),y)\).
The lower bound for \(F\) therefore bounds the displacement of \(z\) in the original quasi-action, so only finitely many \(g\) can fix \(y\).

If needed, forget the subdivisions of the metric trees by using all points of valence different from two as vertices and joining successive ones by edges.
Bushiness excludes an infinite ray of valence-two vertices, and the original trees have bounded valence.
This gives locally finite simplicial trees and respects every factor isometry, including exchanges.
The new vertex pair stabilizers are finite by the point stabilizer argument.
Apply [C439](Yin_C_A0439_v1.md#statement).

### Sources and remaining scope

On 13 December 2026 UTC, searches on product rigidity for tree lattices, quasi-actions on bounded valence bushy trees and commensurated elliptic subgroups led to the three sources below.
The local finite-extension and tree results supplied the rank implication and the axis calculation.
The product splitting and realization results were needed to recover the original stabilizer classes and handle groups specified only up to quasi-isometry, respectively.

* We use [KKL98, Theorem B](../literature/pdf/KKL98--author.pdf#page=2) for the projection conclusion (3) after the hypotheses checked above.
  The delegated investigation inspected the statement, Remark 1.4, the relevant definitions and examples on pp. 8–9 and the proof outline in §6 of the author's 1996 version.
  The proof of the splitting theorem was not audited.
* We use [KL09, Theorem 1.6 and Corollary 1.7](../literature/pdf/KL09--arxiv-v1.pdf#page=3) for the realization on two possibly different trees.
  The delegated investigation inspected the statements, permutation convention and reduction by induction on pp. 1–4 of arXiv:0801.3093v1.
  The construction and the individual factor rigidity theorems were not audited.
* The conclusion for commensurated elliptic subgroups agrees with [Le Boudec and Wesolek, arXiv:1604.04162v3, Proposition 4.2, p. 14](../literature/pdf/LBW19--arxiv-v3.pdf#page=14).
  They assume a minimal action of general type and allow an arbitrary commensurated subgroup, which must stabilize a vertex or edge or itself act with two translations having disjoint endpoint sets.
  The delegated investigation checked this statement and the corresponding first part of the proof for comparison.
  The direct proof here uses only absence of a common invariant end and the subdivision, and does not rely on that proposition.

These inputs settle the stated cases.
For an unrestricted finite extension in the locally finite setting, a remaining case has both stabilizers infinitely generated, faithful action on each invariant subtree, and for each \(i\) and every \(1\ne a\in K\) some \(h\in H_i\) with no commuting positive powers of \(a\) and \(h\).
The argument has no assertion of nonintegrality in that case, nor any requirement that an arbitrary torsion-free group admit such a finite-index action.

## Assessment history

### Decision tree-geometry

| Field | Value |
| --- | --- |
| date | 2026-12-13T05:45 |
| status | open |
| reason | These extensions of the two-tree theorem and the applicable geometric rigidity results await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Cocompact pairs, a finitely generated stabilizer, commuting powers, nontrivial kernels, arbitrary trees under the stated conditions, automorphism tests and the quasi-isometric class. |
| argument | [Proof](#argument) | All reductions (1)–(3), degenerate factors, both examples, the change of action and the geometric inputs. |
| dependency | [Two trees](Yin_C_A0439_v1.md#decision-reviewed-tree-exchange) | The action and finite-index conclusions for either one preserved class or one permuted pair. |
| dependency | [Product splitting](../literature/pdf/KKL98--author.pdf#page=2) | Author version of 3 October 1996, Theorem B and Remark 1.4 on pp. 2–3 and coarse type I on p. 9. |
| dependency | [Quasi-actions](../literature/pdf/KL09--arxiv-v1.pdf#page=3) | ArXiv v1, Definition 1.1, Theorems 1.2 and 1.6 and Corollary 1.7 on pp. 1–4, including permutation and coboundedness. |
| dependency | [Tree geometry](Yin_C_A0424_v1.md#grouping-the-denominators) | Axes of translations and positive powers for actions without inversions. |
| dependency | [Elementary amenable groups](Yin_C_A0399_v3.md#conclusions) | Conclusion 1 with trivial kernel for the two-line case. |
| support | [Commensurated subgroups](../literature/pdf/LBW19--arxiv-v3.pdf#page=14) | ArXiv v3, Proposition 4.2 for comparison with the direct argument for elliptic subgroups. |
| support | [Line example](Yin_C_A0129_v1.md#a-torsion-free-calibration-for-multiplicative-commutators) | The Klein bottle group for the example, with the relevant verifications repeated here. |

### Decision reviewed-tree-geometry

| Field | Value |
| --- | --- |
| date | 2026-12-13T06:17 |
| status | proved |
| reason | The independent review verifies the geometric tests, degenerate cases and extensions to noncocompact actions, with the splitting and realization results at their stated scopes. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Cocompact pairs, a finitely generated stabilizer, commuting powers, nontrivial kernels, arbitrary trees under the stated conditions, automorphism tests and the quasi-isometric class. |
| argument | [Proof](#argument) | All reductions (1)–(3), degenerate factors, both examples, the change of action and the geometric inputs. |
| dependency | [Two trees](Yin_C_A0439_v1.md#decision-reviewed-tree-exchange) | The action and finite-index conclusions for either one preserved class or one permuted pair. |
| dependency | [Product splitting](../literature/pdf/KKL98--author.pdf#page=2) | Author version of 3 October 1996, Theorem B and Remark 1.4 on pp. 2–3 and coarse type I on p. 9. |
| dependency | [Quasi-actions](../literature/pdf/KL09--arxiv-v1.pdf#page=3) | ArXiv v1, Definition 1.1, Theorems 1.2 and 1.6 and Corollary 1.7 on pp. 1–4, including permutation and coboundedness. |
| dependency | [Tree geometry](Yin_C_A0424_v1.md#grouping-the-denominators) | Axes of translations and positive powers for actions without inversions. |
| dependency | [Elementary amenable groups](Yin_C_A0399_v3.md#conclusions) | Conclusion 1 with trivial kernel for the two-line case. |
| support | [Commensurated subgroups](../literature/pdf/LBW19--arxiv-v3.pdf#page=14) | ArXiv v3, Proposition 4.2 for comparison with the direct argument for elliptic subgroups. |
| support | [Line example](Yin_C_A0129_v1.md#a-torsion-free-calibration-for-multiplicative-commutators) | The Klein bottle group for the example, with the relevant verifications repeated here. |
| review | [Whole independent finding](../audits/reviews/Yin_R_A0383_v1.md#tree-geometry) | The entire proof and all inputs including the commensurability arguments, examples and the two rigidity results. |

## Current assessment

[Selected decision](#decision-reviewed-tree-geometry)
