---
author: Yin
---

# Independent review of finite overgroups preserving a chain of commensurability classes

## Finding

At 2026-12-15T21:27 UTC I independently reviewed for Yin the [statement](../../claims/Yin_C_A0689_v1.md#statement) and [entire argument](../../claims/Yin_C_A0689_v1.md#argument) of C689 v1 at Git blob `e64c57ca305f5df3e9e5227bd2e4efbba1acae54`.
I worked in a separate context with no role in the development or repair of the proof.
I received the fixed candidate, review scope and applicable rules without drafts, development discussions, author defenses or previous verdicts on the candidate.
I formed and reported my initial findings from the candidate and its mathematical inputs before consulting the earlier independent findings on those inputs.
I then checked their relationships, bindings and applicability and verified the additional primary-source locator for the abelian structure theorem.

The proof establishes (2)–(6) with the stated hypotheses and quantifiers.
I found no unresolved mathematical dependency.
The definitions in [C640 (1)–(3)](../../claims/Yin_C_A0640_v1.md#rings-and-trace-groups) agree with [A0005](../../tasks/Yin_T_A0005_v1.md#contract) and [A0001](../../tasks/Yin_T_A0001_v1.md#contract) on complex coefficients, left convolution, canonical trace and unnormalized matrix trace for all finite rectangular matrices.
The sharp conclusion concerns the specified chains and the cases where the index calculation removes the extra factor.
The two unrestricted Tasks remain outside this finding's completion scope.

### The tree for a finitely generated subgroup

The intersection of the endpoint stabilizers fixes the midpoint and has index at most two in its stabilizer.
Subdivision thus preserves the given class, and replacing \(H\) by \(L_v\) also preserves commensuration by \(J\).
The finite-index generating argument can use the coset rewriting in [C412](../../claims/Yin_C_A0412_v1.md#the-fourier-support-of-a-central-projection).
Generator paths and their translates give the invariant subtree with finite quotient, including for a nonfaithful action.
At each vertex the oriented edge orbits are finite in number, and the index of the intersection with the opposite stabilizer bounds the size of each orbit.
Finitely many vertex orbits then give bounded valence.

If the invariant subtree \(Y_0\) is finite, then \(H\) has finite index in \(J\).
If \(Y_0\) is infinite, it has arbitrarily long paths since its balls are finite.
Moving their middle vertices into a finite set and successively passing to constant finite subpaths yields a line.
Two different lines give three unbounded directions at the end of their intersection or at an endpoint of the path joining them.
In the unique-line case the kernel \(N_0\) has index at most two in each line vertex stabilizer.
The image \(L/N_0\) is infinite since the line has finitely many vertex orbits.
Normality in \(L\) gives finitely many \(J\)-conjugates of \(N_0\), all in the required class, so their intersection \(N\) has finite index in \(N_0\).
The infinite subgroup \(L/N_0\) of the isometries of a simplicial line contains a cyclic translation subgroup of index at most two.
Lifting its generator through the finite kernel \(N_0/N\) gives a cyclic subgroup of finite index in \(J/N\).
Taking its core gives the normal infinite cyclic subgroup in the proof.

For the left coset representatives, reindexing the first part of the sum for \(b(gh)\) by \(\pi_h\) gives \(b(g)\).
The second part gives \(\epsilon(g)b(h)\) since \(\epsilon\) is trivial on the cyclic subgroup.
Here \(\pi_t\) is the identity and \(a_i(t)=\epsilon(r_i)\), so \(b(t)=a\).
Point stabilizers intersect \(\langle t\rangle\) trivially and have order at most \(a\).
This works at midpoints too, giving the required class after pullback and subdivision.

In the branching case a single branching orbit is cobounded by the finite quotient.
The symmetric generating set connects the cosets in \(X\), and commensuration gives finite balls by the stated neighbor count.
Writing \(j=ls\) with \(s\) in a fixed finite set gives \(d_X(jH,lH)=d_X(sH,H)\), bounding the distance to the \(L\)-orbit.
The orbit bijection is \(L\)-equivariant, so bounded pairs reduce to finite balls about one base point in each direction.
Projecting the vertices of a geodesic to the orbit within distance \(D\) gives steps of length at most \(2D+1\).
This gives both linear estimates and bounded errors for the composites of the extensions, using nearest vertices also on edge interiors.

I checked [Mosher, Sageev and Whyte, arXiv v2, Theorem 1 and Remark, pp. 118–119](../../literature/pdf/MSW03--arxiv-v2.pdf#page=4) and [§§3.1–3.2, pp. 128–129](../../literature/pdf/MSW03--arxiv-v2.pdf#page=14).
The formal definition on p. 128 permits the uniformly bounded composition error obtained by replacing \(v'u\) by the identity inside \(ujv'uhv'\).
The identity map convention of the introduction can also be enforced by replacing \(uv'\) at the group identity, a bounded change.
All constants are uniform because the action on \(X\) is isometric, and for every \(y\) the orbit of \(v'(y)\) covers the vertices of \(X\).
The input tree has bounded valence and is bushy, \(J\) is finitely generated, and the theorem requires no properness.
I accept its isometric action and quasiconjugacy in the direction \(Z\to Y_0\) at this scope.
Postcomposition with \(v'\) preserves uniform coarse equivariance by the same bound on \(v'u\).

I checked the simplicial replacement in [C441](../../claims/Yin_C_A0441_v1.md#groups-quasi-isometric-to-a-product-of-two-bushy-trees) with [R383](Yin_R_A0383_v1.md#tree-geometry).
Bushiness bounds the gaps along a chain of valence-two vertices by considering its middle points.
After suppression and subdivision each new vertex is an old vertex or an old edge midpoint, so bounded sets contain finitely many new vertices.
For \(B=J_z\), equivariance bounds \(Bf(z)\), hence \(BH/H\) by the triangle inequality.
Conversely \(H\) fixes its own coset, so \(f(Hz)\) is bounded and the lower quasi-isometry estimate bounds \(Hz\).
The two finite orbit sizes are precisely \([B:B\cap H]\) and \([H:B\cap H]\).
This verifies the required commensurability even when the original stabilizer is infinitely generated.

### Graph induction and traces

For \(r=0\) the bound on finite subgroup orders supplies the uniform pair bound in [C670](../../claims/Yin_C_A0670_v1.md#statement).
I reuse [R621](Yin_R_A0621_v1.md#finding) for that result including the two projective surjections for an arbitrary finite-index overgroup.
Projective duality interchanges left and right versions compatibly with extension of scalars on finite projectives.
For C670 and C640 I reproduced the respective reviewed blob hashes in memory by restoring the initial decision selection and omitting only the subsequent adoption decision.
The last pair involves no requirement on adjacent stabilizers.
For example the free group on \(a,b\) has free product trees for the cyclic factors from the bases \((a,b)\) and \((ab,ab^2)\).
The second pair is a basis by the substitutions \(b=(ab)^{-1}(ab^2)\) and \(a=(ab)b^{-1}\).
The four distinct directions in the abelianization give trivial intersections across trees, and edge stabilizers are trivial while vertex stabilizers are infinite on both trees.

I checked [Diekert and Weiß, arXiv v3, Theorem 3.19, pp. 30–31](../../literature/pdf/DW13--arxiv-v3.pdf#page=30) with [C399 v2](../../claims/Yin_C_A0399_v2.md#inputs-and-the-induction) and [R341 v2](Yin_R_A0341_v2.md#whole-finding).
The connected trees after subdivision give precisely the graph presentations with injective edge maps, allowing kernels and infinite quotient graphs.
I use [C399 v4](../../claims/Yin_C_A0399_v4.md#an-iteration-and-its-consequences) with [R341 v4](Yin_R_A0341_v4.md#regular-graph-filtrations) for subgroup closure, both operations and the finite-denominator consequences.
Two graph steps from finite pair stabilizers give membership of \(K_r\) in \(\mathcal B\).
Commensurable groups enter this hierarchy through the common subgroup followed by finite extension.
All higher graph steps and the final finite extension therefore give membership of \(G\) before any denominator conclusion.

For finitely generated \(J\le G\), the subgroup \(L=K\cap J\) has finite index and \(K_1\cap J\) is commensurated by \(J\).
Intersecting commensurable subgroups with a fixed subgroup can only lower the two indices relative to their common intersection.
Thus each resulting \(B\) has \(B\cap K_1\) of finite index, and conjugation by \(b\in B\) carries each \(B\cap K_i\) to \(B\cap bK_i b^{-1}\).
The restricted actions give exactly the chain of length \(r-1\), including the unrestricted pair when \(r=1\).
Induction gives \(d(B)=\ell(B)\mid\ell(G)\) and \(I(B)=K_0(D_B)\).
Membership and finite denominator now supply agreement at every incidence, allowing [C399 v4 (2)](../../claims/Yin_C_A0399_v4.md#the-two-operations).
Each finite subgroup fixes a vertex by the invariant center of its finite orbit hull and absence of inversions.
Consequently the least common multiple of the vertex denominators is \(\ell(J)\).
The same graph result supplies condition (H) for the actual regular closures in [C398 (4)](../../claims/Yin_C_A0398_v1.md#conclusions), checked with [R340](Yin_R_A0340_v1.md#whole-finding).
Both projective maps there are onto, so transitivity of scalar extension gives \(I(J)=K_0(D_J)\).

Right cosets preserve matrix nullities and every finite matrix occurs at a finitely generated stage.
The averaging projections give the reverse denominator divisibility since ranks and nullities generate the same group.
Thus \(d(G)=\ell(G)\), and C399 v4 gives the actual semisimple closure and matrix size one in the torsion-free case.
Only finitely many expressions are needed for an idempotent over \(D_G\), and subgroup inclusion reflects their unit tests and the idempotent equation.
Its class therefore comes from a single \(D_J\), proving projective induction for arbitrary \(G\) in (2).
The finite group maps factor through \(K_0(\mathbb CG)\), giving the asserted surjection from that group.

I checked [Knebusch, Linnell and Schick, Definition 1.2](../../literature/pdf/KLS17.pdf#page=3) and [Theorem 3.7, pp. 670–671](../../literature/pdf/KLS17.pdf#page=12) with [the projective implication](../literature/KLS17/Yin_U001.md#the-projective-formulation-with-its-full-hypothesis), [C640](../../claims/Yin_C_A0640_v1.md#from-ordinary-projective-induction-to-the-sharp-denominator) and [R590](Yin_R_A0590_v1.md#finding).
Condition (2) there holds over \(\mathbb C\) with the actual division closure semisimple Artinian and the integral finite-subgroup map onto.
In particular the kernel of an \(m\)-by-\(n\) matrix over this ring is a projective summand whose scalar extension to affiliated operators is still the kernel by splitting.
The induced finite-group classes contribute sums of traces of scalar minimal projections.
This proves condition (4) for all rectangular sizes without the disputed \(G_0\) step or the incorrect last dimension formula on p. 671.

### The central support and transfer

A central idempotent commutes with its range projection and hence equals it.
Its Fourier coefficients are constant on conjugacy classes, forcing support in \(\Delta\) by square summability.
The all-subgroup intersection in C399 v4 (3) places it in \(R_\Delta\), so finite expressions place it in \(R_W\) for one finitely generated \(W\le\Delta\).
It remains central there, \(d(W)\mid d(G)\), and every element of \(W\) has finite conjugacy class in \(W\).
The finite intersection of the generators' centralizers shows \(Z(W)\) has finite index and coset rewriting makes it finitely generated.
For the structure theorem invoked in the candidate I checked [Hungerford, II §2, Theorem 2.1, p. 76](../../literature/pdf/Hun74.pdf#page=102).
In its finite sum of cyclic groups an infinite-order central power has a nonzero coordinate in an infinite cyclic summand.
Sending that coordinate's generator to an element of infinite order in the circle yields the desired character.
The identity coset in the finite induced representation carries this character on restriction, so the original element is detected.
I checked [C412 (2)–(3)](../../claims/Yin_C_A0412_v1.md#finite-dimensional-unitary-representations) with [R354](Yin_R_A0354_v1.md#comparison-of-block-ranks).
Applied to \(W\) the detection assertion gives support in its torsion subgroup, contained in the finite normal \(T\) of \(G\).
This proves (5) without any assumption about representations of the whole \(G\) detecting those elements.

For \(T\le L\le G\) with \([G:L]=m<\infty\), every primitive central idempotent \(e\) of \(D_G\) therefore belongs to \(\mathbb CL\).
On each right \(D_L\)-summand \(g_iD_L\) of \(D_G\), left multiplication by \(e\) acts by \(g_i x\mapsto g_i e x\).
Thus the [coset representation](../../claims/Yin_C_A0399_v4.md#coset-matrices-and-finite-index) preserves block support even for nonnormal \(L\).
Each diagonal coset contributes the same trace by right translation, giving precisely the factor \(m\) after scalar extension back to \(D_G\).
Within the block, \(K_0\) is infinite cyclic and a minimal ideal has strictly positive trace.
Equality of traces there implies equality with \(m[q]\), and transitivity puts the extended class in \(I(G)\) whenever \(I(L)=K_0(D_L)\).
Splitting by central projections and taking range projections of matrix idempotents covers all generators, proving (6).

### Families, permutations and limits

For (3) the finite \(\ell(G)\) and finite-index conditions of (1) remain in force.
Each \(G_{\mathcal F}\) is a stabilizer of a tuple of classes and contains \(K\), so (2) applies inside it.
Finite-index transfer gives \(d(G)\mid m_{\mathcal F}\ell(G_{\mathcal F})\), supplying finiteness before the use of (5).
For \(t\in T\), the subgroup \(C_G(t)\cap K_i\) has finite index in \(K_i\) and equals its conjugate by \(t\), hence has finite index in \(tK_i t^{-1}\) as well.
This gives \(T\le G_{\mathcal F}\) for every chain.
Even for an infinite family its indices generate an ideal of \(\mathbb Z\) with positive generator \(c\), a finite integral combination of indices.
Applying (6) to that combination gives the first inclusion in (3).
Each \(m_{\mathcal F}\ell(G_{\mathcal F})\) divides \(m_{\mathcal F}\ell(G)\), giving the last divisibility on taking gcds.
The stated prime condition is equivalent to \(c=1\), which restores both full induction and the sharp denominator.

In the permutation kernel a subdivided tuple stabilizer acts on the endpoint sets separately, so the index cost is at most \(2^l\).
Finite subgroups of \(K\) fix subdivided tuples, and passing to \(G\) increases their order bound by a factor of at most \([G:K]\).
On a locally finite tree any two vertices are in finite spheres about one another, so the two stabilizers have finite orbits on one another's vertices.
Only the selected \(l-2\) factors need this commensurability property.
Normality of \(K\) and intersection of the successive stabilizers put each ordered-list stabilizer inside \(G_{\mathcal F}\).
The resulting indices divide the corresponding orbit sizes, whose sum over orbit representatives is \(l!/2\), including the single empty list when \(l=2\).
For \(l=3\) the bound leaves at most a factor of three and an invariant first class gives index one.
An orbit of size three alone does not establish a denominator increase.

In the semidirect product example the first class is fixed and old tuple stabilizers have order at most two.
Every finite-index subgroup contains a copy of \(\mathbb Z^3\) by taking powers in the three free factors.
Commuting elliptic generators admit a common fixed vertex by projection onto the earlier common fixed subtree.
Otherwise the [axis calculation used in C441](../../claims/Yin_C_A0441_v1.md#argument) and [proved in C424](../../claims/Yin_C_A0424_v1.md#grouping-the-denominators) gives a preserved line on which every commuting element acts by translations.
Taking the zero map in each fixed-vertex case, the two integer shift maps have common kernel of rank at least one, contradicting finite pair stabilizers.
This verifies the comparison of hypotheses with C670.

I found the recognized source inputs adequate at the stated scopes, including the structure theorem located above.
I accepted the established external theorems at their checked statements and uses without a full review of their original proofs.
The earlier independent findings are used only for the unchanged upstream results identified here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C689 v1 statement](../../claims/Yin_C_A0689_v1.md#statement) | Common conventions, definitions, hypotheses and all three assertions. |
| [Finding](#finding) | [A chain](../../claims/Yin_C_A0689_v1.md#a-chain) | All lengths including zero, unrestricted terminal pair, ring, projective, scalar and center-valued conclusions. |
| [Finding](#finding) | [Combining different chains](../../claims/Yin_C_A0689_v1.md#combining-different-chains) | Arbitrary nonempty family, individual commensurators, both bounds and the prime condition. |
| [Finding](#finding) | [Permutations of trees](../../claims/Yin_C_A0689_v1.md#permutations-of-trees) | Selected factors, ordered orbits, denominator bound, two and three factors and the preserved-class case. |
| [Finding](#finding) | [C689 v1 argument](../../claims/Yin_C_A0689_v1.md#argument) | Whole proof including tree recovery, graph induction, passage to all subgroups, central support, transfer, arithmetic and example. |
| [Finding](#finding) | [C670 v1](../../claims/Yin_C_A0670_v1.md#statement) | Base case for every finite-index subgroup with bounded finite pair stabilizers. |
| [Finding](#finding) | [Mosher, Sageev and Whyte](../../literature/pdf/MSW03--arxiv-v2.pdf#page=4) | Theorem 1 and Remark, pp. 118–119, with definitions on pp. 128–129 and no properness assumption. |
| [Finding](#finding) | [C441 v1](../../claims/Yin_C_A0441_v1.md#groups-quasi-isometric-to-a-product-of-two-bushy-trees) | Equivariant simplicial replacement of a bushy tree. |
| [Finding](#finding) | [C441 axes](../../claims/Yin_C_A0441_v1.md#argument) | Displacement, uniqueness of the translation axis and the centralizer action in the example. |
| [Finding](#finding) | [C399 v2](../../claims/Yin_C_A0399_v2.md#inputs-and-the-induction) | Tree presentation under Diekert and Weiß, Theorem 3.19. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#the-two-operations) | Hierarchy, subgroup and graph assertions, denominators, actual closures, finite expressions and coset maps. |
| [Finding](#finding) | [C398 v1](../../claims/Yin_C_A0398_v1.md#conclusions) | Both projective surjections in (4) with the incidence support hypothesis. |
| [Finding](#finding) | [C412 v1](../../claims/Yin_C_A0412_v1.md#finite-dimensional-unitary-representations) | Finiteness of the torsion subgroup of the finite conjugacy center and the detection criterion on \(W\). |
| [Finding](#finding) | [Hungerford](../../literature/pdf/Hun74.pdf#page=102) | II §2, Theorem 2.1 for the infinite cyclic coordinate of a central power. |
| [Finding](#finding) | [C640 v1](../../claims/Yin_C_A0640_v1.md#rings-and-trace-groups) | Definitions (1)–(3), projective conventions and the application of induction to traces. |
| [Finding](#finding) | [KLS17](../literature/KLS17/Yin_U001.md#the-projective-formulation-with-its-full-hypothesis) | Theorem 3.7, condition (2) to (4), with semisimplicity, full projective induction and rectangular kernel dimensions. |
