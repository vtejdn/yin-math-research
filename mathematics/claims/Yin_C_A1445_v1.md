---
author: Yin
---
# Computing ranks from the inverse images of finite subgroups of a quotient

We give a class of quotients for which the rank group of an extension is the sum of those of the inverse images of finite subgroups, provided the latter have a common denominator.
This removes the denominator assumption on the total group from the transfer of determinant class for these extensions.
For a torsion-free quotient in this class the kernel alone supplies the denominator.
The class allows tree actions with unrestricted edge maps and iterations of such actions with elementary amenable quotients.

I developed this argument on 23 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0004](../tasks/Yin_T_A0004_v2.md#contract), [A0003](../tasks/Yin_T_A0003_v3.md#contract) and [A0001](../tasks/Yin_T_A0001_v1.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It combines [C456, (3)](Yin_C_A0456_v1.md#ranks-over-an-elementary-amenable-quotient) with the finite denominator results [C1436](Yin_C_A1436_v1.md#statement), [C1443](Yin_C_A1443_v1.md#statement) and [C1444](Yin_C_A1444_v1.md#statement).

## Statement

### Quotients

Let \(\mathcal F_0\) consist of all locally indicable groups and all elementary amenable groups.
Use increasing stages up to isomorphism.
At the successor of \(\alpha\) allow the following groups \(Q\).

* A fundamental group of a connected graph of groups with injective edge maps and vertex groups in \(\mathcal F_\alpha\).
* A directed union of subgroups in \(\mathcal F_\alpha\).
* A group with a surjection \(q:Q\to P\) such that \(P\in\mathcal F_\alpha\) and
  \[
                 q^{-1}(B)\in\mathcal F_\alpha
                       \quad\text{for every finite subgroup }B\le P .
  \]

Take unions at nonzero limit ordinals and let \(\mathcal F\) consist of all groups occurring at some stage.
There is no finiteness assumption on graphs, groups or families.
In the notation of [C399 v3](Yin_C_A0399_v3.md#two-classes-of-quotients),
\[
                  \mathcal Q^+\subseteq\mathcal F\subseteq\mathcal R .
\]
This class \(\mathcal F\) is closed under subgroups, finite direct products, extensions with elementary amenable kernel and quotient in \(\mathcal F\), and extensions with kernel in \(\mathcal F\) and torsion-free quotient in \(\mathcal F\).
It includes groups acting without inversions on finitely many trees, preserving the individual factors, with every stabilizer of a vertex tuple in \(\mathcal F\).

### The extension

Use [the complex rank group \(\Lambda(J)\) and least denominator \(d(J)\) of C399 v4](Yin_C_A0399_v4.md#rings-rank-groups-and-filtrations), with the regular trace summed over matrix diagonals.
Let
\[
             1\longrightarrow N\longrightarrow G
               \xrightarrow{\pi} Q\longrightarrow 1,\qquad
             Q\in\mathcal F,\qquad G_F=\pi^{-1}F.
\]
There is no splitting hypothesis.
Then \(d(G)<\infty\) if and only if there is a positive integer \(b\) such that \(d(G_F)\mid b\) for all finite subgroups \(F\le Q\), including the trivial subgroup.
When this holds,
\[
            \Lambda(G)=\sum_{F\le Q,\ |F|<\infty}\Lambda(G_F),
            \qquad d(G)=\operatorname{lcm}_{F\le Q,\ |F|<\infty}d(G_F).   \tag{1}
\]
In particular the following statements hold.

1. If \(Q\) is torsion-free and \(d(N)<\infty\), then \(d(G)=d(N)\).
   For general \(Q\in\mathcal F\), if \(d(N)\) and \(\ell(Q)=\operatorname{lcm}_{F\le Q,\ |F|<\infty}|F|\) are finite then \(d(G)\mid d(N)\ell(Q)\).
   If \(G=N\rtimes Q\) this gives \(d(G)=d(N)\ell(Q)\) when the action is trivial, with no assertion of equality for other actions.
2. Whenever the common bound in (1) holds, [C1443](Yin_C_A1443_v1.md#statement) and [C1444](Yin_C_A1444_v1.md#statement) apply.
   In particular complex determinant class for all finite matrices on \(G\) is equivalent to that on \(N\).
   The map \(R_N*Q\to R_G\) is stably flat, and \(D_N=R_N\) implies \(D_G=R_G\), where \(D,R\) denote the actual division and regular closures.
   Both the rank and, in determinant class, logarithmic filtration tests at \(H\le G\) reduce to \(H\cap N\le N\).
3. Every torsion-free \(G\in\mathcal F\) has integer ranks and complex determinant class.
   This gives the integer assertion also for every finite presentation of such a group and the individual assertion of A0006.
   The [equation of A0003](Yin_C_A0131_v1.md#statement) detects division closure membership for every finite marking of such a group.

In part 1 the product formula for a direct product concerns the least denominator even when no individual matrix has rank \(1/d(N)\).

## Argument

### Subgroups and constructions

A single vertex gives monotonicity of the stages.
The elementary amenable groups belong to \(\mathcal R\) by [C399 v3](Yin_C_A0399_v3.md#classes-and-tree-actions).
In the surjection rule, the trivial finite subgroup of \(P\) gives the kernel at the preceding stage.
Thus all operations stay inside \(\mathcal R\).

Each stage of \(\mathcal F\) is closed under subgroups.
At stage zero this is immediate for local indicability.
For elementary amenable groups use the description by finite and abelian groups, extensions and directed unions in C399 v3.
Subgroups at an extension step are extensions of a subgroup of the kernel by a subgroup of the quotient, and subgroups of a directed union are unions of the intersections.
This proves subgroup closure there by the same construction.
At the graph step restrict the tree action, whose stabilizers are subgroups of conjugates of the original stabilizers, and use [the tree presentation](Yin_C_A0399_v3.md#classes-and-tree-actions).
At the union step again intersect with the members.
At the surjection step restrict \(q\) to \(J\le Q\) with image \(q(J)\).
For \(B\le q(J)\) finite the inverse image is \(J\cap q^{-1}B\), so induction applies.
Limit stages preserve the assertion.

If the top quotient \(P\) in the surjection rule is torsion-free, only the kernel is required besides \(P\).
If the kernel is elementary amenable, every inverse image of a finite group is elementary amenable.
In either case take a common stage bound for the set of groups used.
Since the groups of \(\mathcal Q^+\) are torsion-free, induction on their construction gives the first inclusion in the statement.
For \(A,B\in\mathcal F\) use the projection \(A\times B\to B\).
Each finite \(E\le B\) has inverse image \(A\times E\) in \(\mathcal F\) by the elementary amenable kernel \(E\) of its other projection.
This proves the product assertion.
Finally for the tree actions induct on the number of trees.
The stabilizer of a vertex in the first tree acts on the remaining trees with the prescribed tuple stabilizers, so the first tree gives the graph step.

### Rank induction

The [subgroup inclusion of C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) gives necessity and inclusion of the right side in the left of (1).
Assume the common bound.
Write \(L\) for the subgroup of \(\mathbb R\) on the right, so \(L\subseteq b^{-1}\mathbb Z\).
We prove \(\Lambda(G)\subseteq L\) by induction on the stages for \(Q\).
Only subgroups of \(Q\) are used as intermediate tests for \(\pi\), so finite subgroup bounds restrict to each.

If \(Q\) is locally indicable, every finite subgroup is trivial.
Since \(d(N)\mid b\), [C1436, (1)](Yin_C_A1436_v1.md#statement) gives \(d(G)=d(N)\).
If \(Q\) is elementary amenable, [C456, (3)](Yin_C_A0456_v1.md#ranks-over-an-elementary-amenable-quotient) gives exactly (1).
Only the common bound on the inverse images is used in that result.

In the graph case let \(G\) act on the tree through \(Q\).
For every vertex stabilizer \(Q_x\) at the preceding stage, the group \(G_x=\pi^{-1}Q_x\) satisfies \(\Lambda(G_x)\subseteq L\) by induction.
In particular \(d(G_x)\mid b\).
For an incident edge \(e\) we have \(N\le G_e\le G_x\) and \(G_x/N=Q_x\in\mathcal R\).
Thus [C1443, (1)](Yin_C_A1443_v1.md#statement) gives rank agreement at this incidence, using the identity inclusion of \(N\).
By [the graph formula of C399 v4](Yin_C_A0399_v4.md#the-two-operations) we have
\[
                        \Lambda(G)=\sum_{[x]}\Lambda(G_x)\subseteq L
\]
using one vertex per orbit.
The application of C1443 uses only the individual stabilizer denominators just proved.

For a directed union every matrix lies over the preimage of one member, where induction applies.
For the surjection rule, consider \(q\pi:G\to P\).
For each finite \(B\le P\), let \(J_B=\pi^{-1}(q^{-1}B)\).
Induction for the restriction of \(\pi\) gives
\[
                   \Lambda(J_B)=
                     \sum_{F\le q^{-1}B,\ |F|<\infty}\Lambda(G_F)
                              \ \subseteq L .
\]
Thus all the inverse images for \(q\pi\) have the same bound \(b\).
Apply induction to \(q\pi\), obtaining \(\Lambda(G)=\sum_B\Lambda(J_B)\subseteq L\).
Limit ordinals require no further operation.
This proves the group identity in (1), and the least denominator follows since a common denominator for the summands is exactly one for their sum.

### Consequences

For torsion-free \(Q\) the only inverse image used is \(N\).
In general \(d(G_F)\mid |F|d(N)\) when \(d(N)\) is finite by [C399 v4, finite index](Yin_C_A0399_v4.md#the-two-operations).
This proves the bound when also \(\ell(Q)<\infty\).

In the direct product take any finite \(F\le Q\) and its averaging projection \(p_F=|F|^{-1}\sum_{h\in F}h\).
For each finite matrix \(X\) over \(\mathbb CN\), the matrix \(X\otimes p_F\) over the direct product has rank \(\operatorname{rk}(X)/|F|\).
Indeed its range projection is the tensor of the range projection of \(X\) with \(p_F\), and the regular trace is the product trace.
Taking additive groups gives \((|F|d(N))^{-1}\mathbb Z\subseteq\Lambda(G)\).
Taking the least common multiple over \(F\) gives the claimed equality.

Since \(Q\in\mathcal R\), (1) supplies exactly the missing denominator for C1443 and C1444.
Taking \(N=1\) and torsion-free \(Q=G\) gives \(d(G)=1\) and determinant class from the corresponding facts over \(\mathbb C\).
Apply [C131](Yin_C_A0131_v1.md#statement) to the closure equality.
No step infers integer ranks from torsion-freeness for an arbitrary finite extension of a group in the class.

## Current assessment

[Selected decision](#decision-reviewed-finite-preimages)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T16:36 |
| status | open |
| reason | The rank induction and the applications of the quotient and graph results require independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rank group identity from inverse images of finite subgroups for the stated hierarchy, denominator consequences, determinant class, closures and product examples. |
| argument | [Argument](#argument) | Stage and subgroup induction with the surjection rule, incidence comparison on the preimages and the averaging projections in a direct product. |
| dependency | [C456](Yin_C_A0456_v1.md#decision-reviewed-elementary-actions) | Formula (3) for ranks over elementary amenable quotients at the common bound on finite inverse images. |
| dependency | [C1436](Yin_C_A1436_v1.md#decision-reviewed-finite-denominator) | Denominator preservation over a locally indicable quotient. |
| dependency | [C1443](Yin_C_A1443_v1.md#decision-reviewed-quotient-filtrations) | Rank agreement on the stabilizers and the relative closure and stable flatness assertions. |
| dependency | [C1444](Yin_C_A1444_v1.md#decision-reviewed-local-denominators) | Complex determinant class and logarithmic agreement at the resulting denominator. |
| dependency | [C399 v3](Yin_C_A0399_v3.md#decision-reviewed-relative-graph-quotients) | Classes, elementary amenable generation, tree actions and presentations. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Rank group of a graph under incidence agreement and finite-index bounds. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Rank preservation under group inclusions. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Consequence of closure equality on finitely generated groups. |

### Decision reviewed-finite-preimages

| Field | Value |
| --- | --- |
| date | 2026-12-23T16:39 |
| status | proved |
| reason | I accept the proof after R1401. Each graph incidence is compared inside a vertex of known finite denominator, and both uses of the surjection rule are at earlier stages with the same bound. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rank group identity from inverse images of finite subgroups for the stated hierarchy, denominator consequences, determinant class, closures and product examples. |
| argument | [Argument](#argument) | Stage and subgroup induction with the surjection rule, incidence comparison on the preimages and the averaging projections in a direct product. |
| dependency | [C456](Yin_C_A0456_v1.md#decision-reviewed-elementary-actions) | Formula (3) for ranks over elementary amenable quotients at the common bound on finite inverse images. |
| dependency | [C1436](Yin_C_A1436_v1.md#decision-reviewed-finite-denominator) | Denominator preservation over a locally indicable quotient. |
| dependency | [C1443](Yin_C_A1443_v1.md#decision-reviewed-quotient-filtrations) | Rank agreement on the stabilizers and the relative closure and stable flatness assertions. |
| dependency | [C1444](Yin_C_A1444_v1.md#decision-reviewed-local-denominators) | Complex determinant class and logarithmic agreement at the resulting denominator. |
| dependency | [C399 v3](Yin_C_A0399_v3.md#decision-reviewed-relative-graph-quotients) | Classes, elementary amenable generation, tree actions and presentations. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Rank group of a graph under incidence agreement and finite-index bounds. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Rank preservation under group inclusions. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Consequence of closure equality on finitely generated groups. |
| review | [R1401](../audits/reviews/Yin_R_A1401_v1.md#finding) | Independent inspection of the full class, rank formula, product computation and all consequences under the stated hypotheses. |
