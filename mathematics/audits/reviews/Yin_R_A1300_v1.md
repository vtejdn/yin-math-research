---
author: Yin
---

# Independent review of determinant class and relative logarithmic filtrations in extensions

## Finding

At 2026-12-23T02:03 UTC I independently reviewed for Yin the [C1346 v1 candidate](../../claims/Yin_C_A1346_v1.md#decision-initial) registered at 2026-12-23T01:59 UTC.
I worked in a separate agent context and took no part in proof development or repair.
I received the fixed claim, the review scope, the applicable rules and access to the named mathematical inputs and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract).
I formed my findings before consulting the reviews of unchanged supporting claims.
I received no proposer discussion, defense or earlier review of this claim.

The argument establishes (1)–(3) with the stated hypotheses and all their stated consequences.
I found no unresolved mathematical step.
I checked the single-graph and rank implications of C1345 v2 directly, independently of its separate review.
This finding addresses individual finiteness for the groups specified in the claim and makes no assessment of Task completion.

### Coefficients and the graph input

On the right cosets of a subgroup, left convolution restricts to identical copies of the smaller regular representation.
The identity vector reads the same spectral law, including the mass at zero.
This also preserves polar supports and relative inverses, hence gives the inclusions of the actual regular closures by finite expressions.
In particular a compressed metric on a fixed subgroup trial has the same trace logarithm at each site in either ambient algebra.
For each metric sequence, ultrafilter and parameter, the objectives thus agree on common trials.
Equality of the largest maximizers passes along a chain.
If the largest one in the top lattice lies in the bottom lattice, it is largest also in each intermediate lattice, including at ties.

The coefficient field is \(\mathbb C\) throughout.
An element of finite order \(m>1\) would give a group-ring averaging projection of trace \(1/m\).
Thus integral ranks imply torsion-freeness, and the nullity equals the input size minus the rank.
By the division criterion the actual division closure is then a division ring, also for every subgroup.
It is stable under adjoints by generation and is regular since every nonzero element is invertible.
Conversely the regular closure contains the inverse of each of its affiliated units by relative inversion.
Hence the two closures coincide here, so C399 v3 (4) and C399 v4 concern exactly the same rank maximizers in the relative transfer.
This identification is unnecessary in (3) with torsion.

For [C1345 v2](../../claims/Yin_C_A1345_v2.md#a-single-graph) all vertex labels and scalar coefficients belong to the respective constant regular rings.
Each matrix uses finitely many paths, even in an infinite graph.
The fixed group case of C1344 supplies the finite dimension lists and finite logarithms for the bounded regular matrices at each used vertex and edge.
For the rank implication take \(C_j=I-p+e^{-j}p\) and \(t=[j\alpha]\).
For a fixed trial the scaled negative logarithm tends to the trace of the meet with \(p\) by dominated convergence on the compression of \(p\).
A strict gain for the ordinary objective therefore survives modulo bounded elements.
This identifies the ordinary unique optimizers for generic \(0<\alpha<1\).

I checked the [stack argument](../../claims/Yin_C_A1345_v2.md#subordination-on-a-fixed-list-of-inputs) at these constant inputs.
The [incidence blocks](../../claims/Yin_C_A1287_v1.md#algebras-on-the-inputs) keep the two ends of a loop distinct.
A centered edge step crosses blocks, and an immediate return has a centered vertex coefficient, so the [reduced path rule](../../claims/Yin_C_A0839_v1.md#a-loop-and-a-graph) gives freeness over the base.
The regularization uses [BBL21 (3.7)](../literature/BBL21/Yin_U001.md#upper-half-plane-subordination-without-a-kernel-hypothesis) at positive distance from the spectrum, with the finite trace normalized for the expectation identity.
The inverse expectation exists since \(R\ge(\|T\|+s)^{-1}I\).
In [C1287 (3)](../../claims/Yin_C_A1287_v1.md#the-cost-of-the-shared-inputs), raising the two shifts to \(C\) costs at most \(\mathrm t(C^{-1}(C-sI))\le n\).
The metric has a common upper bound for the fixed stack.
Block signs and agreement at each end give the same C1344 flags after transport to the edge, and private inputs contribute zero to the second rank.
On each interval the two ranks sum to at least \(d(W_t)-\nu\), where \(\nu\) is the fixed kernel trace of the stack.
Subtracting the metric volume in (2) of C1345 therefore gives \([\ell(T+sI)-\nu\log s]\ge0\), using the actual interval lengths before taking classes.
At \(s_j=e^{-j}\) the expression decreases to twice the omitted logarithm.
Divergence to minus infinity would give a strictly negative class.
The auxiliary pivot is [unit triangular](../literature/HS07/Yin_U001.md#bounded-triangular-factorization), and the fixed bounded invertible shears preserve finiteness by [C726 (4)](../../claims/Yin_C_A0726_v1.md#changes-of-metric), even with kernel.
This covers the graph input used here without a separate verdict on general moving coefficients.

### The criterion by copies

On the ray the vertex denominators are identical, and rank agreement holds at both ends by the hypothesis in (3).
C399 v4 (2)–(3) give \(\Lambda(\Omega)=\Lambda(G)\) and \(R_\Omega\cap U_H=R_H\) since \(H\) is an actual edge group.
Logarithmic agreement gives determinant class on the ray by the fixed graph result.
Conversely, once \(\mathrm{DC}(\Omega)\) holds, the denominator just obtained allows C1344 at every parameter over \(\Omega\).
A finite permutation of the copies fixes \(H\) pointwise and hence the metrics, while acting by trace-preserving automorphisms on the trial projections.
It fixes their largest maximizer, including at a crossing.
Moving the indices of a nonempty reduced word outside \(H\) to disjoint lists gives distinct elements by normal form.
Thus the square-summable Fourier coefficients of each bounded projection entry vanish off \(H\), so subgroup expectation fixes the entry.
The intersection above places it in \(R_H\), and restriction through the first copy proves agreement.
This also covers \(H=G\), when there are no words outside \(H\).

### The order of the two transfers

For a fixed quotient \(Q\), (1) is required for every extension with integral ranks on the total group before deriving the reverse implication in (2).
Given \(\mathcal L(B,N)\) for \(B=H\cap N\), the rank implication and C399 v3 (4) give rank agreement for \(H\le G\).
Hence the rank theorem on the ray gives integral ranks on \(\Omega\) before any use of its determinant class.

The fold is onto and \(\pi f\) restricts to \(\pi\) on each copy.
For \(V=\ker(\pi f)\), the lift \(uH\) has endpoints \(uG_i,uG_{i+1}\) with the same representative because all ray edges are tree edges.
Intersecting the stabilizers with the normal \(V\) gives \(uBu^{-1}\le uN_i u^{-1}\) at the first end and the corresponding pair at the other end.
Changes of representatives conjugate these pairs.
Thus every vertex inherits determinant class and integral ranks from \(N\), and every incidence has the assumed agreement.
No normality of \(H\) or faithfulness of the action is required.
C1345 v2 yields \(\mathrm{DC}(V)\).
Now \(\Omega/V\cong Q\), so (1) at this same quotient applies to the new extension and gives \(\mathrm{DC}(\Omega)\).
The converse in (3) supplies \(\mathcal L(H,G)\).

For (1), subgroup inheritance proves necessity.
At finite index \(m\), restriction gives an \(m\)-fold enlargement in both matrix dimensions over \(\mathbb C N\).
Each diagonal coset contributes the same trace of a spectral projection by right translation, multiplying the whole measure and the omitted logarithm by \(m\).
For a locally indicable quotient the division property and determinant class on \(N\) supply both hypotheses of C513, including finiteness on injective square matrices.
Its relative conclusion covers singular rectangular matrices as well.

At a graph successor the action through \(\pi\) has \(G_x/N\cong Q_x\) at the preceding stage, and \(G_x\) inherits integral ranks from \(G\).
The earlier (1) gives determinant class there.
The earlier relative implication applies inside \(G_x\) to \(G_e\), since \(G_e\cap N=N\).
This gives every incidence before C1345 v2 is used on \(G\).
Directed covers pull back to directed covers, and each finite matrix is supported in one member.
In an extension step \(\pi^{-1}(Q_1)\) inherits ranks from \(G\), and the two successive quotients are \(Q_1\) and \(Q/Q_1\), both at the preceding stage.
Limit stages introduce no new groups.
There is no need to realize arbitrary von Neumann metrics at a finite stage.

### Converse, special cases and scope

The subgroup closure of \(\mathcal R\) gives \(H/B\cong\pi(H)\in\mathcal R\).
Inside \(H\), which inherits both group hypotheses, the established relative implication for the tested subgroup \(B\) starts with \(\mathcal L(B,B)\).
Compose \(\mathcal L(B,H)\) with \(\mathcal L(H,G)\) and restrict through \(N\).
This proves necessity in (2) and gives the all-subgroup equivalence by testing every subgroup of \(N\).

The identity inclusion covers \(N\le H\).
For \(B=1\) the rank objective at \(W\) is
\((1-t)d(W\wedge p)-t(d(W)-d(W\wedge p))\).
Its maximum for \(0<t<1\) requires \(W=p\), a scalar projection available in both rings.
C515 applies to the ray of copies of \(N\) with trivial edges, so (3) gives \(\mathcal L(1,N)\).
Finally C399 v3 gives \(\mathcal Q^+\subseteq\mathcal R\) and integral ranks on \(G\) from those on \(N\) for the smaller class.
The trivial kernel satisfies all the initial hypotheses, and the second projection has kernel \(N\) in the product example.
Restricting complex matrices to integral square matrices gives the individual bound of A0006 with exactly its unnormalized trace and kernel convention.
No uniform lower bound follows here.

### Sources and limits

I found the source identifications and applicability adequate at the scopes used.
I checked [Diekert and Weiß, arXiv v3, pp. 25–31](../../literature/pdf/DW13--arxiv-v3.pdf#page=25), including the coset model, stabilizer maps, Lemma 3.17 for infinite graphs and Theorem 3.19 for actions without inversions.
I checked [Lück and Linnell, arXiv v3, pp. 9–10](../../literature/pdf/LL18--arxiv-v3.pdf#page=9), Definition 2.2 and Theorem 2.3(3) for the full complex field.
Group inversion interchanges the regular conventions and taking adjoints converts right row kernels into left column kernels with the same dimension.
I checked [Lück, arXiv v2, Theorem 14.18(4)](../../literature/pdf/Luc22.pdf#page=24) with the corrected spectral convention in Luc22 U1.
I accept these external statements and the cited source units at their checked uses without a new audit of the original proofs.

For the unchanged supporting arguments I checked the relevant coverage of [R1297](Yin_R_A1297_v1.md#finding), [R1238](Yin_R_A1238_v1.md#finding), [R341 v3](Yin_R_A0341_v3.md#whole-finding), [R341 v4](Yin_R_A0341_v4.md#regular-graph-filtrations), [R275](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring), [R456](Yin_R_A0456_v1.md#finding) and [R458](Yin_R_A0458_v1.md#finding).
I reuse those findings only for their original inputs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A1346_v1.md#decision-initial) | Open revision dated 2026-12-23T01:59 UTC and its selected inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1346_v1.md#statement) | Both classes, all hypotheses and quantifiers in (1)–(3), inclusions, direct products and individual integral bounds. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1346_v1.md#argument) | Whole proof, including both directions of the criterion, stabilizers, order of induction, converse and special cases. |
| [Finding](#finding) | [C1344](../../claims/Yin_C_A1344_v1.md#a-finite-flag-and-a-measurement) | Fixed regular projections, all parameters, symmetry, direct sums, measurement and recovery of generic rank optimizers. |
| [Finding](#finding) | [C1345 v2](../../claims/Yin_C_A1345_v2.md#a-single-graph) | Fixed complex single-graph transfer and rank implication for every incidence used. |
| [Finding](#finding) | [C1345 v2 argument](../../claims/Yin_C_A1345_v2.md#argument) | Regularized stack, common flags, kernel term and elimination at the fixed inputs only. |
| [Finding](#finding) | [C399 v3](../../claims/Yin_C_A0399_v3.md#conclusions) | Hierarchies, subgroup closure, both rank conclusions and the tree stabilizers of (7). |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#the-two-operations) | Rank filtration hypothesis, denominator and edge intersection on the ray, and the reduced word permutation argument. |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup representations, traces, spectral supports and affiliated operations. |
| [Finding](#finding) | [Diekert and Weiß](../../literature/pdf/DW13--arxiv-v3.pdf#page=25) | Pages 25–31, normal forms, trees, stabilizers and presentation, including infinite quotient graphs. |
| [Finding](#finding) | [Luc22 U1](../literature/Luc22/Yin_U001.md#transfers-and-finite-group-calculations) | Restriction of singular and rectangular matrices with the full index factor. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#statement) | Locally indicable quotient with division kernel and determinant class over the complex numbers. |
| [Finding](#finding) | [L1](../../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | LL18 Theorem 2.3(3) for the torsion-free groups with integral complex ranks. |
| [Finding](#finding) | [C515](../../claims/Yin_C_A0515_v1.md#statement) | Arbitrary free product of the copies over trivial edges at the full complex field. |
