---
author: Yin
---

# Independent review of integral matrix ranks after adjoining roots along abelian subgroups

## Whole finding

At 2026-12-12T19:13 UTC I completed the mathematical inspection for Yin of the [working candidate dated 2026-12-12T19:11](../../claims/Yin_C_A0377_v9.md#decision-abelian-adjunctions).
I was a separate review agent and took no part in developing or repairing the proof.
I received the fixed candidate, review assignment and execution conditions without drafts, development discussions, author defenses or prior verdicts on this candidate.
I reconstructed the argument and reported my first findings before consulting the earlier reviews of its inputs.
I checked the new applications throughout and used the cited independent findings only for their unchanged mathematical inputs.

The entire statement follows under its stated hypotheses.
I found no unresolved mathematical gap.
In particular (1) suffices even if \(H\cap\ker q_*\) is strictly smaller than \(H^{d!}\).
The result gives partial answers to [A0001](../../tasks/Yin_T_A0001_v1.md#contract), [A0002](../../tasks/Yin_T_A0002_v1.md#contract) and [A0003](../../tasks/Yin_T_A0003_v3.md#contract).
It leaves the three universal questions open.

### The finite quotient, its kernel and the support

For \(B=B_0\), the map onto \(D=B/H\) agrees on the edge and has index-\(d\) kernel \(K\).
In a kernel word the final product of the \(B\)-letters lies in \(H\).
Writing each intervening partial product as \(b_s h\) absorbs the conjugation by \(h\) into \(A\).
Conversely, distinct successive labels in a reduced word in (3) insert \(b_s^{-1}b_r\notin H\) between nonedge \(A\)-letters.
After any endpoint cancellations these letters still give a reduced word, and the common \(H\) injects.
This proves (3), including \(d=1\) and \(A=H\).

Replacing each copy of \(K\) by this presentation identifies all copies of \(H\) by the same map.
On the resulting finite tree of finitely generated vertices the fold is injective on each vertex and separability in \(A\) supplies each exclusion of v8 (1) with trivial auxiliary group.
Thus v8 gives the three properties for \(K\) and for every finite enlargement \(J\) used here.
For \(G\), a finite cyclic subgroup fixes a vertex of the amalgam tree without inversions, so is trivial.
In the finite-extension sofic model, a returning coset tests a conjugate of the original word and a moving coset precludes a fixed point.
There are finitely many starting cosets and words on any fixed ball, so one model of \(K\) suffices.
This step uses no finite-index ascent of integer ranks.

Left cosets of \(K\) represent the original matrix with entries in \(\mathbb CK\) and multiply its input size by \(d\).
The division ring \(\mathcal D(K)\) is closed under adjoints by adjoint stability of the generators and of inversion.
Its matrix rings are regular by elimination and have proper involution by inclusion in the affiliated matrix algebra.
Taking support projections of Gram matrices thus gives the actual kernel and range projections by uniqueness of relative inverses.
Compression to the identity summand retains precisely the \(K\)-coefficients on group elements, hence gives \(E_K(p)\) by normality.
The same regularity puts its support \(u\) over \(\mathcal D(K)\).
For any edge projection \(f\), faithfulness on the compression by \(1-f\) gives \(p\le f\) exactly when \(u\le f\).
Their least edge majorants therefore agree as in (4).

Each join in \(J\) is the range projection of a concatenation over \(\mathcal D(J)\).
Elimination over this actual division ring gives integer rank since multiplication by affiliated invertible matrices preserves rank by the product inequality in both directions.
The trace is at most \(N\), so there cannot be \(N+1\) successive strict increases starting at the first copy.
At the first equality, permuting the later copies shows that the join already dominates every copy.
It is then invariant under all permutations, so two disjoint lists of \(j\le N+1\) copies give that same join.
Their generated groups intersect in \(H\) by normal form.
Fourier support puts the join over \(H\), and every edge majorant of \(u\) dominates all its copies.
This proves (5) even for zero support.

### The field used at the abelian vertex

Subgroup representations are direct sums over right cosets, preserving supports and traces and reflecting affiliated invertibility.
Thus \(E\) is a field in \(U(H)\).
The fold identifies \(H_0\) with \(H\cap\ker q_*\), and \(J_0\) is normal of finite index in \(J\).
Its division closure is a division ring by subgroup restriction of integer ranks and torsion-freeness.
In the coset representation over \(J_0\), a square matrix singular over \(\mathcal D(J_0)\) retains a nonzero kernel column in \(U(J_0)\).
Consequently every actual inverse in forming \(\mathcal D(J)\) stays over \(\mathcal D(J_0)\).
Choose representatives for \(J/J_0\) extending those for \(H/H_0\), which injects into that quotient.
Decomposition inside \(H\) gives exactly the first column with zeros elsewhere.
For an affiliated difference \(y\) with zero first column, the bounded transform \((1+yy^*)^{-1/2}y\) also has zero first column and kills every right translate of \(\delta_e\).
The multiplier is an affiliated unit, giving uniqueness even for unbounded coefficients.
This proves the forward inclusion and directness in (6), and subgroup inclusions give the reverse inclusion.

The same decomposition over \(H\) in \(B\) makes (7) direct.
The representative products differ from the chosen representatives by units in \(H\subset E\), and commutativity and absence of nonzero nilpotents hold in \(U(B)\).
For each inflated quotient character \(\chi\), a unitary \(d!\)-th root \(\xi\) exists on a basis of the finitely generated free abelian \(B\).
For \(h\in H\) we have \(\xi(h^{d!})=\chi(h)=1\).
Hence (1) makes the diagonal character automorphism fix \(U(H_0)\) pointwise.
It preserves \(E\) by (6) and \(L\) by (7), with the inverse character giving surjectivity.
It may act nontrivially on \(E\).

Multiplying a linear relation by each orthogonal nonzero idempotent proves their independence over \(E\).
A maximal decomposition of the identity thus has at most \(d\) terms, and multiplication by any idempotent either preserves or kills each term by maximality.
These primitive idempotents are permuted even by automorphisms acting nontrivially on scalars.
The \(d!\)-th power fixes them all, so every inflated \(\chi\) fixes every idempotent.
The quotient characters fix \(E\) pointwise and separate \(D\) by its cyclic factors, forcing every fixed element in (7) to have only its identity coefficient.
Thus \(L\) has just the trivial idempotents.
For nonzero \(x\), stabilization gives \(\ker x^r\cap x^rL=0\) for multiplication by a sufficiently high power.
The two ideals sum to \(L\) by dimension and annihilate each other.
The image ideal \(x^rL\) is nonzero since \(x\) is not nilpotent.
If the kernel were nonzero the two components of the identity would be nontrivial idempotents.
It follows that multiplication by \(x\) is bijective, as required.

### The two ranks

Each linearization enforces the new coordinate \(vx_j\) for a product \(uv\), so projection back has a bounded equivariant inverse on kernels.
Polar decomposition preserves the unnormalized dimension.
For the resulting \(m\)-by-\(n\) sum the stacked rows have \(N=n+m\) inputs and their common kernel is the graph of \(Y_1\) on the kernel of the sum.
They have group-ring entries, so the support just recovered applies to this very graph.
Normal form gives freeness over the edge, including the matrix amplification by entrywise expansion.
The kernel projections of the rows restricted by \(Q\) have meet \(p+1-Q\) with full expected support.
In [the two-row proof](../../claims/Yin_C_A0007_v13.md#free-vertex-projections-with-a-common-kernel-of-full-expected-support), adjoining the spectral cut below \(t\) to each projection bounds the new expected meet below by \(t/2\).
The trace deficit of the original join is at most the trace of the cut, which tends to zero.
This justifies applying the trace identity without a spectral gap.
Subtracting \(\operatorname{tr}(1-Q)\) gives precisely (8).

The first two terms are computed over \(\mathcal D(J)\) because \(A\le K\le J\).
The last matrix has entries in \(L\), since \(\mathbb CB\subset L\) and the entries of \(Q\) belong to \(E\).
Invertible elimination there again preserves affiliated rank.
The two computations use the same actual edge operators and subgroup traces, without embedding \(B\) in \(J\) or identifying \(E\) with \(\mathcal D(H)\).
This yields integer nullity, hence integer rank, at every finite rectangular size over \(\mathbb C\).

### Finite quotients and iteration

For any prescribed \(q\), keeping the finite summands of \(B/H'\) retains \(H/H'\) injectively.
Taking a product with a finite quotient of \(B/H\) separating finitely many nonzero classes preserves this injection and gives exactly \(H'\) as kernel on \(H\).
The repeated regular actions restrict to the same number of regular edge orbits.
Relabelling gives a single permutation representation faithful on both finite vertices, so its image induces \(q\) up to the injection of \(q(A)\).
Its kernel acts freely on the tree with finite quotient graph.
In the resulting free group a reduced path on distinct vertices prescribes no conflicting incoming or outgoing arrows for a fixed generator, since a conflict would be an adjacent cancellation.
Completing the partial bijections detects the word.
The core in the finite-vertex amalgam of the resulting finite-index subgroup still misses that word and has finite index.
This proves residual finiteness of the finite-vertex amalgam.

Given a reduced word outside either vertex, a finite product of the separating maps of \(A\) keeps its nonedge \(A\)-syllables outside the edge image, and the preceding choice on \(B\) does the same for its nonedge \(B\)-syllables.
The image word stays outside the designated vertex, including for a single syllable from the other side.
Residual finiteness separates it from each element of that finite vertex simultaneously.
Consequently every separable subgroup of \(A\) stays separable, by separating from \(A\) outside it and inducing the distinguishing quotient inside it.
Extending \(q_*\) preserves its exact kernel on the original subgroup.
This explains why further attachments there need no disjointness assumption.

For finitely generated \(B\), lifting a basis of the free quotient \(B/B_0\) gives the splitting used in the proof.
Each intermediate group has presentation \(A*_H B_j\), so \(B_j\) is separable there and the group is finitely generated.
The centralizing HNN step in v8 applies with that group as the target and the stable letter sent to the identity.
At \(d=1\) a trivial \(q_*\) works, including for \(H=1\).
For arbitrary torsion-free abelian overgroups, separability of every positive power subgroup allows one quotient for each required \(d\) by taking the product over nonidentity classes of the finite \(H/H^{d!}\).
Every element in such a class stays outside the kernel because the chosen representative stays outside the image of \(H^{d!}\).
Finite lists of attachments and finitely generated subgroups containing their incident \(H\)'s give an injective directed system by normal form.
Every finite matrix and every finitely generated subgroup occurs at one stage, which gives rank preservation, torsion-freeness and soficity for the union.
The finite-stage vertex separability and quotient-extension assertions are not needed as conclusions about arbitrary unions.

### Examples, consequences and sources

The [congruence calculation](../../claims/Yin_C_A0377_v1.md#the-original-congruence-double) and its [independent review](Yin_R_A0304_v1.md#whole-proof-finding) give finite generation and the embedding of \(V\) in the torsion-free analytic pro-three group.
Finite reductions separate nonidentity elements, and their regular actions give soficity.
Off the indicated coordinate subgroup some required fixed entry can be distinguished by finite reduction.
On it the varying entries are precisely three times the integer exponents because all pairwise matrix-unit products vanish.
Reduction modulo \(3n\) reads these exponents modulo \(n\), including \(3\mid n\).
Identifying \(b\) with \(t^m\) gives \(d=m\) for every \(m\ge1\).
Adjoining finite subsets of the rational plane to the original lattice exhausts \(\mathbb Q^2\) through finitely generated abelian overgroups.

The torsion-free division criterion gives the domain assertion.
For a finite generating marking, the equalizer and finite-rank calculation of C131 v1 identifies the unrestricted equation with membership in the regular closure.
Its balancing relations telescope through generator inverses, and clearing the two outer legs gives the sign \(sP_e b-aP_e t\).
Outer division recovers the tensor equality in the converse direction.
Scalar kernel projections in the division ring are zero or the identity, so the regular and division closures agree.
This is the asserted equivalence for every affiliated input, with existential fraction and finite-rank witnesses for that same input.

I found adequate source evidence for these uses.
I checked the stated interfaces against the local arguments, source records and the primary-passage checks in the independent [v7](Yin_R_A0304_v7.md#whole-finding) and [v8](Yin_R_A0304_v8.md#whole-finding) findings.
These cover DW13 arXiv v3, pp. 23–26 and 31, for normal forms and tree actions, and LL18 arXiv v3, Theorem 2.3(3), p. 10, for the actual division closure.
I used the [finite-index](Yin_R_A0322_v1.md#whole-finding) and [component](Yin_R_A0333_v1.md#whole-finding) reviews for the unchanged operator representations.
The [JZ19 inspection](../literature/JZ19/Yin_U001.md#jz19-u001) covers matrix regularity, the epic and dominion statements in Propositions 6.1 and 4.2, and the discrete analytic input of Corollary 1.2(4).
The marked limit in v8 retains the sofic approximation hypothesis of Corollary 1.4.
For the [two-row finding](Yin_R_A0020_v13.md#whole-finding) I checked the [general base](../literature/BBL21/Yin_U001.md#general-base-algebra-and-the-a0001-strategy-interface) and [trace calculation](../literature/BBL21/Yin_U001.md#trace-calculation-in-the-preprint) of BBL21 arXiv v2, Theorems 3.2 and 3.5(vii), pp. 6–8.
The invertible expectation forces the two shifts to vanish by bimodularity, using \(X_j-b_j\) in the shifted kernels.
I accept these external statements at their recorded scopes without a new full proof audit of the papers.
The [finite-edge comparison](../../ledger/Yin_L_A0001_v1.md#known-positive-results) concerns SP25, Theorem 1.1, and supplies no infinite-edge input.
I did not assess priority or exhaustiveness of the literature search.
The proof gives neither general finite-index ascent nor the scaling HNN conclusion for unequal three-adic valuations.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole finding](#whole-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole finding](#whole-finding) | [Statement](../../claims/Yin_C_A0377_v9.md#statement) | All finite and arbitrary adjunctions under the respective hypotheses, separability, quotient induction, examples, domains and deletion. |
| [Whole finding](#whole-finding) | [Argument](../../claims/Yin_C_A0377_v9.md#argument) | Whole proof including (1)–(8), the two ambient rank calculations, iteration, union and source boundaries. |
| [Whole finding](#whole-finding) | [Sofic graph theorem](../../claims/Yin_C_A0377_v8.md#decision-reviewed-sofic-ambient) | Folded finite trees, finite-extension sofic model and centralizing HNN extensions over separable subgroups. |
| [Whole finding](#whole-finding) | [Finite graph proof](../../claims/Yin_C_A0377_v7.md#decision-reviewed-auxiliary-quotient) | Tree actions, free kernel, join argument, linearization and rank preservation. |
| [Whole finding](#whole-finding) | [Normal forms](../../claims/Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) | Reduced amalgam words, stabilizers and finite quotient graphs. |
| [Whole finding](#whole-finding) | [Subgroup representation](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Affiliated inclusions, inverses, support projections and ranks. |
| [Whole finding](#whole-finding) | [Finite-index restriction](../../claims/Yin_C_A0382_v2.md#finite-index-descent-does-not-require-normality) | Left coset matrices, identity compression and inversion over the subgroup division ring. |
| [Whole finding](#whole-finding) | [Coset expansion](../../claims/Yin_C_A0382_v8.md#coset-components-of-affiliated-operators) | Unbounded first columns, restriction to the subgroup and directness of (6) and (7). |
| [Whole finding](#whole-finding) | [Regularity](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Regular matrix rings with proper involution and actual relative inverses. |
| [Whole finding](#whole-finding) | [Division criterion](../../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | LL18 for torsion-free groups with complex coefficients and unnormalized matrix trace. |
| [Whole finding](#whole-finding) | [Two-row formula](../../claims/Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) | Common graph, amplified freeness, full expected support and the rank identity. |
| [Whole finding](#whole-finding) | [Congruence vertex](../../claims/Yin_C_A0377_v1.md#statement) | Finite generation, torsion-free analytic inclusion and integral ranks on the level-three subgroup. |
| [Whole finding](#whole-finding) | [Unrestricted equation](../../claims/Yin_C_A0131_v1.md#which-rationality-is-detected) | Both directions for all affiliated inputs under the division-ring hypothesis with a finite generating marking. |
