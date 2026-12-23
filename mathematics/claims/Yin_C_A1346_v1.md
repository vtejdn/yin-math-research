---
author: Yin
---

# Determinant class for extensions by iterated graphs and for subgroups of the extension

Let a normal subgroup have determinant class on all complex matrices.
We prove the same for an extension with integral ranks when the quotient can be built from finite and locally indicable groups by graphs, directed unions and extensions.
For the torsion-free construction from locally indicable and torsion-free elementary amenable quotients, integrality at the normal subgroup alone suffices.
All the graphs in this statement allow arbitrary injective edge homomorphisms.

I developed this result on 23 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It uses [C1345](Yin_C_A1345_v2.md#a-single-graph) at a graph step and [C399 v3](Yin_C_A0399_v3.md#conclusions) to handle the rank and ring questions independently of the logarithms.
The extra conclusion for subgroups concerns the logarithmic filtrations at arbitrary positive metrics over their von Neumann algebras.

## Statement

### Quotients

Use the following two classes of [C399 v3](Yin_C_A0399_v3.md#two-classes-of-quotients).

* \(\mathcal R\) starts with the locally indicable groups and the finite groups.
* \(\mathcal Q^+\) starts with the locally indicable groups and the torsion-free elementary amenable groups.

In each case close under fundamental groups of connected graphs of groups with injective edge maps, directed unions of subgroups and extensions.
There are no restrictions on cardinalities.
A group is locally indicable when each nontrivial finitely generated subgroup maps onto the infinite cyclic group.
One has \(\mathcal Q^+\subseteq\mathcal R\).

Use discrete groups, their left regular representations and group traces summed on matrix diagonals.
Use complex coefficients throughout.
Integral ranks means that every finite matrix has integer rank as measured by the trace of its range projection.
For a group \(J\), \(\mathrm{DC}(J)\) means that for every finite matrix over \(\mathbb C J\) the trace integral of the logarithm on its **positive** singular values is finite.
For a subgroup \(H\le J\) write \(\mathcal L(H,J)\) for [agreement of the logarithmic filtrations](Yin_C_A1345_v2.md#a-single-graph) whenever the conditions there on \(J\) hold.

### Transfer

Let
\[
               1\longrightarrow N\longrightarrow G
                    \xrightarrow{\pi} Q\longrightarrow 1
\]
be exact with \(Q\in\mathcal R\).
Assume \(G\) has integral ranks.

1. Then
   \[
                         \mathrm{DC}(G)\ \Longleftrightarrow\
                         \mathrm{DC}(N).                            \tag{1}
   \]
2. When these properties hold, for every \(H\le G\) one has
   \[
              \mathcal L(H,G)\ \Longleftrightarrow\
                             \mathcal L(H\cap N,N).                 \tag{2}
   \]
   This gives agreement whenever \(N\le H\) or \(H\cap N=\{1\}\).
   In particular imposing agreement at all subgroups makes no additional demand in passing from the kernel to the group.

If \(Q\in\mathcal Q^+\), in both assertions one may assume just that \(N\) has integral ranks, and \(G\) then has integral ranks too.
In particular **every member of \(\mathcal Q^+\)** has integral ranks, determinant class on all complex matrices and agreement for every subgroup.
Also \(N\times Q\) has integral ranks and determinant class when \(N\) has these properties and \(Q\in\mathcal Q^+\).
All the determinant conclusions imply the individual integral bound of A0006.
There is no assertion of a uniform bound as the matrices or groups vary.

### A criterion by copies

More generally let \(G\) have complex determinant class and a common denominator for the complex matrix ranks, allowing torsion, and let \(H\le G\).
Assume agreement of the [rank filtrations of C399 v4](Yin_C_A0399_v4.md#rings-rank-groups-and-filtrations) for this inclusion.
With \(\Omega=*_{H,\,i\ge1}G_i\), copies of \(G\) joined by the identity on \(H\), we have
\[
                  \mathcal L(H,G)
                     \quad\Longleftrightarrow\quad
                               \mathrm{DC}(\Omega).                 \tag{3}
\]
Thus one can check the logarithmic condition using only matrices over group rings.

## Argument

### Passing to the copies and back

Use the [actual subgroup inclusions](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).
Right cosets preserve the regular ranks and spectral measures, and inclusions preserve the actual regular closures, including relative inverses.
Write \(R_J\) for the \(*\)-regular closure of \(\mathbb C J\) in \(U_J=L^0(\mathcal N(J))\).
Both the denominator hypothesis and determinant class pass to subgroups.
The condition \(\mathcal L\) is invariant under isomorphisms of pairs.
It is transitive, and \(\mathcal L(A,C)\) implies \(\mathcal L(A,B)\) when \(A\le B\le C\).
Indeed for metrics over \(A\) the objective in [C1344 (1)](Yin_C_A1344_v1.md#a-finite-flag-and-a-measurement) is unchanged by these inclusions.
If the largest maximizer in the biggest lattice belongs to the smallest, it is also the largest maximizer on every intermediate lattice.

For (3) use the graph on a ray with a copy at each vertex and one edge \(H\) between consecutive copies.
The forward implication follows by [C1345 v2](Yin_C_A1345_v2.md#a-single-graph).
Under just the rank agreement hypothesis [C399 v4, conclusion 1](Yin_C_A0399_v4.md#the-two-operations) gives a common rank denominator on \(\Omega\), with the same least denominator as \(G\), and
\[
                            R_\Omega\cap U_H=R_H .
\]
Thus when \(\mathrm{DC}(\Omega)\) holds we can maximize over \(R_\Omega\).
Every finite permutation of the copies preserves the trial lattice, dimensions and logarithmic volumes at metrics over \(H\), including the classes in the ordered group.
By C1344 each largest maximizer is fixed.
Every element of \(\Omega\setminus H\) has infinite orbit under these permutations by [the reduced word argument of C399 v4](Yin_C_A0399_v4.md#the-iteration).
The square-summable Fourier coefficients of each projection entry must vanish on all such orbits.
This puts the projection over \(R_H\) by the displayed intersection.
Restriction to one copy proves (3).

### Deducing the relative statement once the extension is known

Assume (1) has been proved for **all** extensions with a particular quotient \(Q\in\mathcal R\) and integral ranks on the total group.
We show the right-to-left implication of (2) for that quotient.
Assume the hypotheses of (2) and put \(B=H\cap N\).
By [C1345 v2](Yin_C_A1345_v2.md#a-single-graph), \(\mathcal L(B,N)\) implies rank agreement for \(B\le N\).
Every group with integral ranks is torsion-free since averaging over a cyclic subgroup of finite order \(m\) gives a projection of trace \(1/m\).
Thus the [relative rank result of C399 v3 (4)](Yin_C_A0399_v3.md#conclusions) gives rank agreement for \(H\le G\).
Applying the rank theorem on the ray as above gives **integral ranks** for \(\Omega\).

Let \(f:\Omega\to G\) be the fold, identical on the copies, and take \(V=\ker(\pi f)\).
In the tree of the ray presentation use the action of \(V\).
As in [C399 v3 (7)](Yin_C_A0399_v3.md#from-agreement-in-the-kernel-to-agreement-in-the-group), at a lift \(uH\) of an edge with endpoint \(uG_i\) the stabilizers are
\[
           V\cap uHu^{-1}=uBu^{-1},\qquad
           V\cap uG_i u^{-1}=uN_i u^{-1}
\]
with \(N_i\) the corresponding copy.
These equalities follow by normality and \(\pi f|_{G_i}=\pi\) in the indicated identification.
The graph presentation from the tree action therefore has determinant class on every vertex, with integral ranks, and logarithmic agreement at every incidence.
Here and below we use the [tree presentation in C399 v3](Yin_C_A0399_v3.md#classes-and-tree-actions), from [Diekert and Weiß, arXiv v3, pp. 25–31](../literature/pdf/DW13--arxiv-v3.pdf#page=25), including actions without inversions on infinite trees and their stabilizers.
By C1345 v2 we obtain \(\mathrm{DC}(V)\).
Apply (1) for the given quotient to \(\Omega/V\cong Q\).
This gives \(\mathrm{DC}(\Omega)\), hence \(\mathcal L(H,G)\) by (3).

### Induction on the quotient

Induct on the stages defining \(\mathcal R\) in C399 v3.
At each stage first prove (1) for every quotient there, and then use the preceding argument for the right-to-left implication of (2) at that stage.
It suffices in (1) to pass from \(N\) to \(G\).

For a finite quotient use [finite-index restriction](../audits/literature/Luc22/Yin_U001.md#transfers-and-finite-group-calculations), which multiplies the full spectral trace by the index and gives a matrix over the subgroup ring.
For a locally indicable quotient apply [C513](Yin_C_A0513_v1.md#statement).
Indeed integral ranks on \(G\) give them on \(N\), so the division closure of \(\mathbb C N\) is a division ring by the [torsion-free criterion](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface).
These arguments start the induction.

Suppose \(Q\) is a graph group from the preceding stage.
Let \(G\) act on its tree through \(\pi\).
For an incidence at a vertex \(x\) on an edge \(e\), we have
\[
                    N\le G_e=\pi^{-1}(Q_e)
                          \le G_x=\pi^{-1}(Q_x).
\]
The groups \(G_x\) have integral ranks by inclusion, and determinant class by induction since \(Q_x\) belongs to the preceding stage.
For \(G_e\le G_x\) apply the already proved right-to-left implication of (2) at \(Q_x\), using \(\mathcal L(N,N)\).
This verifies logarithmic agreement at every incidence.
C1345 v2 now gives \(\mathrm{DC}(G)\).

For a directed union use the preimages of its members, which inherit integral ranks.
Apply induction there and use finite support for each matrix.
For a normal subgroup \(Q_1\) with both \(Q_1,Q/Q_1\) in the preceding stage first apply induction to \(\pi^{-1}(Q_1)\) over \(N\) and then to \(G\) over \(\pi^{-1}(Q_1)\).
At a limit ordinal all the quotients already occur in earlier stages.
This proves (1) and the desired implication of (2) throughout \(\mathcal R\).

### The converse and the smaller class

If \(\mathcal L(H,G)\) holds, use \(B\lhd H\) with quotient \(\pi(H)\in\mathcal R\), by [subgroup closure in C399 v3](Yin_C_A0399_v3.md#classes-and-tree-actions).
The implication just proved applied to the tested subgroup \(B\) gives \(\mathcal L(B,H)\) from \(\mathcal L(B,B)\).
Transitivity gives \(\mathcal L(B,G)\), hence \(\mathcal L(B,N)\) by restriction.
This proves (2).
For the special cases, agreement for \(N\le N\) is automatic.
For \(1\le N\) the rank agreement follows since each scalar input projection \(p\) over \(\mathbb C\) already belongs to both lattices and maximizes uniquely at \(0<t<1\).
Indeed the objective is at most \((1-t)d(p)\), with equality requiring containment both ways.
The free product of the copies of \(N\) has complex determinant class by [C515](Yin_C_A0515_v1.md#statement), so (3) gives \(\mathcal L(1,N)\).

Finally for \(Q\in\mathcal Q^+\), [C399 v3, conclusion 1](Yin_C_A0399_v3.md#conclusions) supplies integral ranks for \(G\) from integral ranks for \(N\).
The subgroup and quotient classes used there are exactly those here.
Take \(N\) trivial for the assertion about the class itself, or use the second projection of \(N\times Q\) for the product assertion.

## Current assessment

[Selected decision](#decision-reviewed-logarithmic-extensions)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T01:59 |
| status | open |
| reason | The extension theorem and relative equivalence await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(3), both quotient classes, all inclusions and products. |
| argument | [Argument](#argument) | Criterion by permutations, induction, relative equivalence and special cases. |
| dependency | [C1344](Yin_C_A1344_v1.md#a-finite-flag-and-a-measurement) | Largest maximizer and invariance for the ordered metric objective. |
| dependency | [C1345 v2](Yin_C_A1345_v2.md#a-single-graph) | Determinant class on a graph from incidence agreement, implication for rank filtrations. |
| dependency | [C399 v3](Yin_C_A0399_v3.md#conclusions) | Classes, tree and incidence descriptions, subgroup closure, rank transfer and relative rank agreement. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#the-two-operations) | Common denominator, ring intersection and the permutation argument on copies. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup inclusions. |
| dependency | [Diekert and Weiß](../literature/pdf/DW13--arxiv-v3.pdf#page=25) | Pages 25–31, tree presentation and stabilizers as used in C399 v3. |
| dependency | [Luc22 U1](../audits/literature/Luc22/Yin_U001.md#transfers-and-finite-group-calculations) | Finite-index change of trace. |
| dependency | [C513](Yin_C_A0513_v1.md#statement) | Complex determinant class for locally indicable quotients at division kernels. |
| dependency | [L1](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | Equivalence of the division property and integral ranks on torsion-free groups. |
| dependency | [C515](Yin_C_A0515_v1.md#statement) | Complex determinant class for the free product over the trivial group. |

### Decision reviewed-logarithmic-extensions

| Field | Value |
| --- | --- |
| date | 2026-12-23T02:04 |
| status | proved |
| reason | I accept (1)–(3) with the stated rank hypotheses. The graph application uses the transfer at the preceding quotient stages, and the criterion by copies uses extension at the same quotient only after (1) is established for all kernels. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(3), both quotient classes, all inclusions and products. |
| argument | [Argument](#argument) | Criterion by permutations, induction, relative equivalence and special cases. |
| dependency | [C1344](Yin_C_A1344_v1.md#a-finite-flag-and-a-measurement) | Largest maximizer and invariance for the ordered metric objective. |
| dependency | [C1345 v2](Yin_C_A1345_v2.md#a-single-graph) | Determinant class on a graph from incidence agreement, implication for rank filtrations. |
| dependency | [C399 v3](Yin_C_A0399_v3.md#conclusions) | Classes, tree and incidence descriptions, subgroup closure, rank transfer and relative rank agreement. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#the-two-operations) | Common denominator, ring intersection and the permutation argument on copies. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup inclusions. |
| dependency | [Diekert and Weiß](../literature/pdf/DW13--arxiv-v3.pdf#page=25) | Pages 25–31, tree presentation and stabilizers as used in C399 v3. |
| dependency | [Luc22 U1](../audits/literature/Luc22/Yin_U001.md#transfers-and-finite-group-calculations) | Finite-index change of trace. |
| dependency | [C513](Yin_C_A0513_v1.md#statement) | Complex determinant class for locally indicable quotients at division kernels. |
| dependency | [L1](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | Equivalence of the division property and integral ranks on torsion-free groups. |
| dependency | [C515](Yin_C_A0515_v1.md#statement) | Complex determinant class for the free product over the trivial group. |
| review | [R1300](../audits/reviews/Yin_R_A1300_v1.md#finding) | Independent verification of the full statement and proof, including both rank interfaces, the normal kernel of the folded map and the scope of the quotient hierarchy. |
