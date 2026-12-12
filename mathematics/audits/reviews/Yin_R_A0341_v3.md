---
author: Yin
---

# Independent review of integral ranks in extensions and relative agreement of filtrations

## Whole finding

At 2026-12-12T21:39 UTC I independently reviewed for Yin the [working-tree candidate of 2026-12-12T21:36](../../claims/Yin_C_A0399_v3.md#decision-relative-graph-quotients).
I received the fixed candidate, the review scope and the human research objective.
I had no part in development or repair and read no drafts, development discussion or author defenses.
I reconstructed the argument and its mathematical interfaces and reported my initial finding before consulting earlier project reviews.
I use those findings below for their unchanged inputs only.

The [argument](../../claims/Yin_C_A0399_v3.md#argument) establishes the entire [statement](../../claims/Yin_C_A0399_v3.md#statement).
In particular, the two uses of induction in the graph step establish the needed localizations under individual incidence hypotheses.
The rank induction then needs only torsion-freeness and complex strong Atiyah on the kernel.
I found no unresolved mathematical dependency.

### Classes, actions and coefficients

I compared the definitions of \(\mathcal Q,\mathcal T,P\) in [v2](../../claims/Yin_C_A0399_v2.md#the-classes-of-groups) with the two recursions in v3.
The one-vertex construction includes each stage in its successor.
At a limit the union contains every earlier stage, so the supremum of a set of input stages suffices even for an infinite graph.
The graph and directed union operations of \(\mathcal Q\) carry over to \(\mathcal Q^+\).
The torsion subgroup of an abelian group is a directed union of finite subgroups, and each nontrivial finitely generated subgroup of its torsion-free quotient maps onto \(\mathbb Z\).
Thus \(\mathcal R\) contains all abelian groups and hence all elementary amenable groups by the [definition in Lin93](../literature/Lin93/Yin_U001.md#group-class-and-exact-theorems).
This gives \(\mathcal Q^+\subseteq\mathcal R\) by the common operations.
The finite-index core of a locally indicable subgroup is locally indicable, which puts the initial groups of \(\mathcal T\) in \(\mathcal R\).
The two extension steps of \(\mathcal T\) are instances of construction 3 in \(\mathcal R\).
These inclusions require no equality of the stage indices between hierarchies.

I checked [Diekert and Weiß, arXiv v3, pp. 25–31](../../literature/pdf/DW13--arxiv-v3.pdf#page=25), in particular Remark 3.13(ii), the coset descriptions, the stabilizers and conjugations, Lemma 3.17 and Theorem 3.19.
The presentations apply to actions without inversions, including actions with kernel and infinite quotient graphs.
Restricting to a subgroup gives intersections with the actual stabilizers, with conjugations for changes of representatives.
This proves the graph step of subgroup closure of each \(\mathcal R_\alpha\).
The base classes are subgroup closed, intersections preserve directed covers, and in an extension the restricted kernel and image are subgroups of the two lower-stage groups.
These checks suffice also at limits.
In \(\mathcal Q^+\) both initial classes are torsion-free.
A finite cyclic subgroup acting on the tree preserves a finite orbit hull whose center is a vertex or an edge.
Without inversions it fixes a vertex in either case, so torsion-freeness passes through the graph operation.
It passes through extensions by projection and through directed unions elementwise.

The [actual subgroup inclusions](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) act by identical copies on right cosets.
Thus kernels, meets and spectral supports are preserved, the identity coset gives the same unnormalized trace, and an affiliated unit is detected already on one copy.
This gives subgroup inheritance of (1) and the canonical inclusions of division closures.
I checked [Lück and Linnell, arXiv v3, pp. 9–10](../../literature/pdf/LL18--arxiv-v3.pdf#page=9), Definition 2.2 and Theorem 2.3(3), with \(F=\mathbb C\).
Inversion of the group basis identifies the right and left regular conventions.
Taking adjoints converts \(vA=0\) into \(A^*v^*=0\), preserving the dimension given by the kernel projection trace and ranging over all rectangular sizes.
The division closure is \(D\) in the inclusion diagram and theorem, as also specified by the scalar inverse definition and the [recorded criterion](../../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface).

### Agreement and the amalgam criterion

I checked the [single-incidence theorem of v1](../../claims/Yin_C_A0399_v1.md#the-condition-on-a-single-incidence) with its [independent review](Yin_R_A0341_v1.md#whole-finding).
The value functions for a fixed input over the smallest group are ordered along inclusions and continuous as maxima of finitely many affine functions.
Equality at the extremes yields equality at each intermediate ring.
Uniqueness outside a finite set per ring and input then gives the required agreement.
Transitivity uses the same input viewed in the intermediate von Neumann algebra.
These arguments only combine finitely many exceptional sets at a time.
Trace-preserving isomorphisms of pairs carry the corresponding maximizers to one another.

For the canonical rings in the graph theorem each vertex division ring contains the regular closure of its group algebra, since the inherited involution is proper and the division ring is regular.
The edge rings correspond by conjugation and generation by actual inverses.
Agreement at each incidence gives ranks, then agreement for the embedded vertex and edge groups in the whole group.
The division closure of the vertex rings and letters equals the actual group division closure by the subgroup inclusions and group generation.
Being a division ring, it is also the regular closure of these generators.
The projection support conclusion for each edge now gives precisely (H) of [C398 v1](../../claims/Yin_C_A0398_v1.md#coefficients-and-edge-supports).
I reuse the [independent review of C398](Yin_R_A0340_v1.md#whole-finding) for its localization (1) with these hypotheses.

For the amalgam over \(H\), finite permutations preserve each input from \(M_H\) and fix its unique maximizer over \(D_\Omega\) at each generic parameter.
The normal form separates words outside \(H\) on disjoint lists of copies.
Moving a finite list to infinitely many disjoint lists gives an infinite orbit for every element outside \(H\).
The bounded entries of the maximizer therefore have square-summable Fourier coefficients supported in \(H\).
The intersection in (6) puts these entries in \(D_H\), and \(D_G\) is intermediate.
Conversely, agreement for this one inclusion supplies all incidences on the ray of copies, so the graph theorem and its edge intersection give (6).
This includes \(H=G\), when the orbit argument has no element outside \(H\) to consider.

### Transfer to the group under the ambient rank hypothesis

Throughout the right-to-left implication of (4), the ambient group is assumed torsion-free with (1).
For a finite quotient this supplies the division ring in the [finite-index transfer of v1](../../claims/Yin_C_A0399_v1.md#transfer-from-a-normal-subgroup-of-finite-index).
The two normal inclusions are \(N\lhd G\) and \(B\lhd H\).
The coset block count is \([G:HN][H:B]=[G:N]\), so the trace factors cancel using only agreement for \(B\le N\).
This includes index one.

For a locally indicable quotient, the fold is onto and \(\rho\) restricts to \(\pi\) in each copy.
The ray has trivial stable letters, so the edge \(uH\) has endpoints represented by the same \(u\).
Normality of \(V=\ker\rho\) gives the two stabilizers in (7) by conjugating \(H\cap V=B\) and \(G_j\cap V=N_j\).
All vertex ranks come from \(N\le G\), and all incidences from \(B\le N\).
The graph theorem on the action of \(V\) thus gives both its rank assertion and \(D_V\cap U_B=D_B\) at an identity edge.
Proposition 6.5 of Jaikin-Zapirain and López-Álvarez gives the ranks of \(\Omega\), which is torsion-free by projection to \(Q\) and torsion-freeness of \(V\).
In [C158 v3, (1)](../../claims/Yin_C_A0158_v3.md#statement) substitute \((\Omega,V,H,B)\) for \((G,N,H,B)\).
The kernel and quotient now meet its hypotheses and the identity edge gives its right-hand equality.
This yields the intersection in (6) for the given \(H\), without normality of \(H\).
I reuse [the independent finding on C158 v3](Yin_R_A0172_v3.md#locally-indicable-quotients) for this implication and for its affiliated intersection formula (3).

In the graph step fix \(x\) in \(X\).
For \(a=\rho(u)\) the condition \(u\iota_j(g)u^{-1}\in\Omega_x\) is exactly \(\pi(g)\in a^{-1}Q_xa=L\).
At either endpoint of the chosen edge of \(Y\) the stabilizer pair is thus (9).
The quotient of the larger group by \(N\) is \(L\) by surjectivity of \(\pi\), and the smaller group meets \(N\) in \(B\) since \(N\le\pi^{-1}(L)\).
Its image is \(\pi(H)\cap L\), with no surjectivity onto \(L\) required.
The conjugate \(L\) belongs to the lower stage by isomorphism invariance.
The larger group inherits the rank hypothesis directly from \(G\).
Consequently induction gives agreement at every incidence on \(Y\) for the action of \(\Omega_x\).
The graph theorem first supplies torsion-freeness, ranks and the localization for \(\Omega_x\).

For the second use, the quotient map \(\rho|_{\Omega_x}\) is onto \(Q_x\) with kernel \(V\), and \(\Omega_e=\rho^{-1}(Q_e)\) contains \(V\).
The hypothesis inside the kernel is now the identity inclusion \(V\le V\).
With the just established ranks for \(\Omega_x\), induction gives agreement for (8) at both ends of each edge of \(X\).
The graph theorem on \(X\) supplies torsion-freeness, ranks and the localization for \(\Omega\).
This order avoids any prior appeal to agreement for \(H\le G\) or to a rank assumption on \(\Omega\).

### Intersection by derivations

I checked [the two-action argument in v2](../../claims/Yin_C_A0399_v2.md#construction-1-and-two-tree-actions) and [its independent review](Yin_R_A0341_v2.md#whole-finding).
The derivation construction uses only the two localizations just verified and the vertex extensions.
For a complex derivation the triangular assignment is multiplicative by the Leibniz rule.
On the edge division rings the two triangular maps agree after the prescribed conjugation, since they agree on the group algebras and preserve each successive inverse.
Thus the stable letters and vertex extensions give a map from the graph of rings even for a loop.
A square matrix over \(D_A\) which is singular there has a nonzero kernel column still present over \(U_A\).
Hence each matrix inverted by the localization has triangular image with invertible diagonal \(T\) and inverse off-diagonal entry \(-T^{-1}CT^{-1}\) for off-diagonal block \(C\).
The extension through the localization has both diagonals equal to the identity by generation, and its off-diagonal derivation is unique by the inverse rule.
The [Bergman–Dicks source unit](../literature/BD78/Yin_U001.md#f0001-derivation-extension-20261012), §2.1, (4) and (8), verifies the attribution for this argument.

The outer actions on \(D\otimes_{D_H}D\) have identical scalar actions by centrality and balancing.
The two prescriptions agree on \(\mathbb CH\) by balancing.
With implementer \(m\) on a copy and \(c=ubu^{-1}\), expansion gives
\[
 d(c)=c(umu^{-1})-(umu^{-1})c+d(u)u^{-1}c-cd(u)u^{-1}.
\]
This verifies the sign of the conjugate implementer also when \(m=0\).
Restriction of that inner formula extends to the division ring of each vertex stabilizer of \(\Omega_x\) on \(Y\).
The same bimodule with restricted actions works for every \(D_{\Omega_x}\).
The first localization extends \(d\) there and the second extends it to \(D\), with the edge compatibilities supplied by the preceding argument.

For any \(z\in D\cap U_H\), choose the finite list from one rational expression.
The inverse rule gives \(d(z)=z\otimes1-1\otimes z\) on this expression.
A disjoint permutation fixes \(U_H\) pointwise by the induced subgroup representation and affiliated functional calculus.
The moved expression has derivative zero under the same derivation.
If \(z\notin D_H\), a nontrivial right relation \(a+zb=0\) over \(D_H\) would imply \(b\ne0\) and \(z=-ab^{-1}\).
Right independence therefore gives the stated right linear functional, whose evaluation on the first leg followed by multiplication is balanced.
It sends the two equal tensors to \(1\) and \(0\), a contradiction.
The reverse inclusion follows from subgroup inclusion, completing (6).

### Directed unions, extensions and converse

In a directed union, every preimage \(G'_j\) contains \(N\), so \(H'_j\cap N=B\) and induction applies using subgroup ranks.
The converse part of (6) gives both assertions at each stage.
Every reduced syllable outside \(H'_j\) remains outside \(H\), so the amalgams embed with exact intersection \(H'_j\) with \(H\).
Finite words and directedness give the full union.
Torsion and matrix kernels are detected at one stage, and reflection of units puts each scalar rational expression at one stage.
For \(z\in D_{\Omega'_j}\cap U_H\), the bounded transform has Fourier support in \(\Omega'_j\cap H=H'_j\).
The inverse transform recovers \(z\) in \(U_{H'_j}\) since \(1-F(z)^*F(z)=(1+z^*z)^{-1}\) has full support.
The stage intersection now puts \(z\) in \(D_{H'_j}\subseteq D_H\).
This avoids a stage assumption on an arbitrary input projection in \(M_n(M_H)\).

In construction 3, \(J=\pi^{-1}(Q_1)\) is normal in \(G\) and inherits its rank hypothesis.
The first lower-stage quotient \(J/N\) gives agreement for \(H\cap J\le J\), since the intersection with \(N\) remains \(B\).
This is the kernel hypothesis in the second application with \(G/J\) and \(H\).
No new quotient occurs at a limit.

For the reverse implication, \(H/B\cong\pi(H)\) belongs to \(\mathcal R\) by subgroup closure.
Applying the established forward transfer inside \(H\) to the tested subgroup \(B\) starts with \(B\le B\) and yields agreement for \(B\le H\).
Transitivity with \(H\le G\) gives agreement for \(B\le G\), and only then is the intermediate group \(N\) used.
The case \(N\le H\) starts from \(N\le N\).
If \(B\) is trivial, a complex projection \(p\) maximizes in both rings because the objective equals \((1-t)\operatorname{tr}(W\wedge p)-t\operatorname{tr}(W-(W\wedge p))\), uniquely largest at \(W=p\) for \(0<t<1\).
The equivalence of \(P(G)\) and \(P(N)\) follows by testing every \(H\) in one direction and restricting to each subgroup of \(N\) in the other, with torsion-freeness and ranks inherited.

### Separate rank induction and source verification

The new induction starts with \(N\) torsion-free satisfying (1) and \(Q\in\mathcal Q^+\).
Projection to the torsion-free quotient forces all torsion into \(N\).
I checked [Jaikin-Zapirain and López-Álvarez, arXiv v4, pp. 31–32](../../literature/pdf/JZLA20--arxiv-v4.pdf#page=31), Proposition 6.5, against the [source unit](../literature/JZLA20/Yin_U001.md#atiyah-proof).
Both applications take the field \(\mathbb C\) and a torsion-free normal subgroup satisfying (1), respectively \(V\) in \(\Omega\) and \(N\) in \(G\), with locally indicable quotient.
For each finitely generated subgroup, its intersection with the normal kernel inherits these hypotheses and its image remains locally indicable.
Finite matrix support gives the arbitrary cardinality conclusion.

I checked [Schick, arXiv v4, Definition 1.2 and coefficient convention, p. 2](../../literature/pdf/Sch00--arxiv-v4.pdf#page=2), [Corollary 3.2, p. 8](../../literature/pdf/Sch00--arxiv-v4.pdf#page=8) and the [appended errata, PDF pp. 25–26](../../literature/pdf/Sch00--arxiv-v4.pdf#page=25) against the [source unit](../literature/Sch00/Yin_U001.md#normal-torsion-free-elementary-amenable-extensions).
The full complex field is closed under conjugation, the kernel trace sums the diagonal entries, and the extension has a normal kernel.
The sole finite subgroup of the torsion-free elementary amenable quotient has preimage \(N\).
The application therefore uses exactly Corollary 3.2 and avoids the inconsistent repeated finite-subgroup index in Proposition 3.1.
The restriction to normal extensions in the errata is satisfied.
I accept the established external theorems at the checked statements and applications without a new full audit of their proofs.
I found the source identifications and attributions adequate at these scopes.

At a graph step the rank induction first gives (1) for \(G_x=\pi^{-1}(Q_x)\) using \(N\) and the lower-stage quotient \(Q_x\).
Since \(Q_x\in\mathcal R\), conclusion 2 now applies in \(G_x\) with tested subgroup \(G_e\) containing \(N\).
This gives every incidence before the graph theorem yields ranks for \(G\).
Directed covers pull back to directed covers with the same kernel.
In construction 3 first use the quotient \(Q_1\) to prove ranks for \(J\), then use the torsion-free normal kernel \(J\) and quotient \(Q/Q_1\) to prove them for \(G\).
Both quotient stages decrease, and limits introduce no further case.
This includes the projection \(N\times Q\to Q\) and needs no splitting.

### Consequences and limits

When either side of (4) holds, the intersection and expected support in (5) follow for the single pair by v1.
For the tensor assertion let \(\pi\) be the actual kernel projection of the row \(X\).
It belongs to the matrix ring over \(D_G\) by the matrix support argument of v1.
Faithfulness and bimodularity make \(s(\mathbb E_H(1-\pi))\) the least subgroup projection above \(1-\pi\), so its complement \(q\) is the greatest subgroup projection below \(\pi\).
Its entries lie in \(D_H\) by the support assertion.
Right multiplication of \(Xy=0\) by the relative inverse of the affiliated column gives \(X\operatorname{lp}(y)=0\).
The left support belongs to the matrix ring over \(M_H\), so \(\operatorname{lp}(y)\le q\).
Balancing \(q_{ij}\) from \(qy=y\) across the tensor sign gives the coefficients of \(Xq=0\).
Every kernel tensor has such a finite presentation, with no countability condition.

The [A0001 trace](../../tasks/Yin_T_A0001_v1.md#contract) is used for all positive rectangular sizes.
Embedding the complex group algebra in the actual division ring proves the [A0002 assertion](../../tasks/Yin_T_A0002_v1.md#contract) on the stated groups.
I checked [C131 v1](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) and the [independent inspection of its needed equivalence](Yin_R_A0172_v2.md#whole-finding).
The original C131 decision selected self-review.
Balancing generator differences, including inverses, and clearing the two outer denominators for the same \(u\) give the commutator sum \(sP_e b-aP_e t\) after negating the tuple.
Conversely the finite-rank tensors and cancellation of those outer units give the balanced equality detecting regular closure.
Every scalar in the division ring has kernel projection zero or the identity, so regular and division closures agree.
This proves the [A0003 equivalence](../../tasks/Yin_T_A0003_v3.md#contract) on every finite marking of each finitely generated group covered here, for each affiliated \(u\) including unbounded inputs and with existential fraction and operator witnesses.

For general quotients in \(\mathcal R\), (4) retains the ambient rank premise.
The argument establishes no general rank ascent through nontrivial finite quotients, no reduction of all torsion-free groups to these classes and no completion of the three unrestricted contracts.
I make no priority determination.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole finding](#whole-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole finding](#whole-finding) | [Statement](../../claims/Yin_C_A0399_v3.md#statement) | Both classes, conclusions 1 and 2, all subgroup and matrix quantifiers, special inclusions, direct products, (5), domain and finite-marking assertions. |
| [Whole finding](#whole-finding) | [Argument](../../claims/Yin_C_A0399_v3.md#argument) | Whole proof, both inductions, (6)–(9), the two localizations and derivation extensions, converse, consequences and limits. |
| [Whole finding](#whole-finding) | [Graph filtrations](../../claims/Yin_C_A0399_v1.md#decision-reviewed-graph-filtrations) | Individual incidences, ranks, support and intersection, value comparison, permutations and finite-index transfer. |
| [Whole finding](#whole-finding) | [Iterated graphs](../../claims/Yin_C_A0399_v2.md#decision-reviewed-iterated-graph-filtrations) | Earlier class definitions, tree and normal form arguments, derivations, unions and multiplication with the hypotheses of v3 checked separately. |
| [Whole finding](#whole-finding) | [Graph localization](../../claims/Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Conclusion (1) after verifying (H) for the canonical rings on both actions. |
| [Whole finding](#whole-finding) | [Subgroup intersections](../../claims/Yin_C_A0158_v3.md#decision-reviewed-locally-indicable-quotients) | Equation (1) for the fold kernel and arbitrary subgroup H, and (3) at a directed union. |
| [Whole finding](#whole-finding) | [Subgroup inclusions](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Trace, meets, affiliated units and inclusions of the actual division closures. |
| [Whole finding](#whole-finding) | [Division criterion](../../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | LL18, Theorem 2.3(3), with complex coefficients and the canonical trace for torsion-free groups. |
| [Whole finding](#whole-finding) | [Locally indicable quotient](../literature/JZLA20/Yin_U001.md#atiyah-proof) | Proposition 6.5 for the two normal kernels V and N over the full complex field. |
| [Whole finding](#whole-finding) | [Elementary amenable quotient](../literature/Sch00/Yin_U001.md#normal-torsion-free-elementary-amenable-extensions) | Corollary 3.2 with the corrected normality scope and torsion-free quotient, field and normalization checked. |
| [Whole finding](#whole-finding) | [Tree presentations](../../literature/pdf/DW13--arxiv-v3.pdf#page=25) | Remark 3.13(ii), cosets and incidences, Lemma 3.17 and Theorem 3.19 for actions without inversions including infinite quotient graphs. |
| [Whole finding](#whole-finding) | [Finite-rank criterion](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | All affiliated inputs on every finite marking with existential witnesses, using the scalar kernel projections in the division ring. |
| [Whole finding](#whole-finding) | [Elementary amenable groups](../literature/Lin93/Yin_U001.md#group-class-and-exact-theorems) | Definition for the class inclusion. |
| [Whole finding](#whole-finding) | [Derivation extension](../literature/BD78/Yin_U001.md#f0001-derivation-extension-20261012) | Attribution for the localization and inverse argument verified directly. |
