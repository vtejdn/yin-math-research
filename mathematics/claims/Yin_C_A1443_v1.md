---
author: Yin
---
# Subgroup filtrations and stable flatness over iterated graph quotients

For extensions whose quotient is built from finite and locally indicable groups, agreement of rank filtrations for a subgroup can be tested inside the kernel.
A finite rank denominator on the whole group suffices.
The proof extends derivations across a crossed product over the regular closure of the kernel.
This avoids a division hypothesis at each use of a locally indicable quotient.

I developed this argument on 23 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract), along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It extends [C399 v3, (4)](Yin_C_A0399_v3.md#conclusions) using [C399 v4](Yin_C_A0399_v4.md#the-two-operations) and [C1442](Yin_C_A1442_v1.md#statement).

## Statement

Take the [class \(\mathcal R\) of C399 v3](Yin_C_A0399_v3.md#two-classes-of-quotients).
Start with finite and locally indicable groups, closing under fundamental groups of connected graphs of groups with injective edge maps, directed unions of subgroups and extensions.
Use complex coefficients, the regular representations and group traces summed on matrix diagonals.
Use [the rings \(D_J,R_J\), least rank denominator \(d(J)\) and rank agreement of C399 v4](Yin_C_A0399_v4.md#rings-rank-groups-and-filtrations).
In particular \(D_J\) is the division closure, which need not be a division ring.

Suppose
\[
           1\longrightarrow N\longrightarrow G
                \xrightarrow{\pi} Q\longrightarrow 1,\qquad
           Q\in\mathcal R,\qquad d(G)<\infty .
\]
Then the following assertions hold.

1. \(B(G,N)=R_N*Q\longrightarrow R_G\) is [stably flat](Yin_C_A1442_v1.md#statement), and \(D_N=R_N\) implies \(D_G=R_G\).
2. For every \(H\le G\),
   \[
        \text{rank agreement for }H\le G
              \quad\Longleftrightarrow\quad
        \text{rank agreement for }H\cap N\le N.                       \tag{1}
   \]
   In particular the left side holds if \(N\le H\) or \(H\cap N=1\).

Consequently for any \(G\in\mathcal R\) of finite rank denominator, the map \(\mathbb C G\to R_G\) is stably flat, \(D_G=R_G\), and every subgroup has rank agreement.
The closure equality gives the [unrestricted criterion in A0003](Yin_C_A0131_v1.md#statement) for each finite marking when \(G\) is finitely generated.
None of these conclusions asserts that the finite denominator equals one in the torsion-free case.

## Argument

### Passing to the copies at a fixed quotient

We first give an implication for a fixed \(Q\).
Assume stable flatness in part 1 has been proved for **all** extensions with this quotient and finite rank denominator on the total group.
Let \(H\le G\) and put \(K=H\cap N\).
Suppose rank agreement holds for \(K\le N\).
Consider the amalgam and maps
\[
             \Omega=*_{H,\,i\ge1}G_i,\qquad
             f:\Omega\to G,\quad \rho=\pi f,\qquad V=\ker\rho ,
\]
where the copies \(G_i\) of \(G\) agree on \(H\) and \(f\) is the identity on the copies under the indicated identifications.
We claim that
\[
          d(\Omega)<\infty\quad\Longrightarrow\quad
                              \text{rank agreement for }H\le G .        \tag{2}
\]
Finiteness on \(\Omega\) will be checked separately when applying (2), without assuming its conclusion.

Use the graph presentation on a ray and the [tree and stabilizer conventions of C399 v3](Yin_C_A0399_v3.md#classes-and-tree-actions).
Write \(Y\) for its Bass–Serre tree.
For the action of \(V\) on \(Y\) the incidence at a lift \(uH\) of an edge with endpoint \(uG_i\) is
\[
                            u K u^{-1}\ \le\ u N_i u^{-1},              \tag{3}
\]
where \(N_i\) is the copy of \(N\).
This follows by normality and holds for both endpoints.
All incidences therefore have rank agreement.
The vertex groups have finite denominator by [subgroup restriction](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).
By [C399 v4, conclusion 1](Yin_C_A0399_v4.md#the-two-operations), \(d(V)=d(N)\) and \(R_V\) is the [localization of C398](Yin_C_A0398_v1.md#conclusions) of the graph of regular closures for this action.


Assume now \(d(\Omega)<\infty\).
Put \(T=R_\Omega\) and use the bimodule \(M=T\otimes_{R_H}T\) with outer actions.
For a finite set \(I\) of indices define a complex derivation \(\delta\) from \(\mathbb C\Omega\) to \(M\) by using
\[
                     x\longmapsto x\otimes1-1\otimes x
\]
on the copies indexed by \(I\) and zero on all other copies.
The maps agree on \(\mathbb C H\).
The corresponding upper triangular homomorphisms with diagonal entries the given inclusions therefore glue by the group presentation.

We show that the restriction to \(\mathbb C V\) extends to \(R_V\).
On \(uG_i u^{-1}\) the derivation is inner.
Indeed if on \(G_i\) it is \(x\mapsto x m-m x\), the conjugate uses
\[
                          u m u^{-1}-\delta(u)u^{-1}
\]
by the product rule.
Thus each vertex in the graph for \(V\) has an extension to its regular ring by the same inner formula, using (3).
Keep the triangular images of the stable letters.
For each edge the two homomorphisms out of its regular ring, with one transported by the triangular letter, agree on the group algebra by the original homomorphism on \(\mathbb C V\).
They agree on the whole regular ring by [Jaikin-Zapirain, Proposition 6.1](../audits/literature/JZ19/Yin_U001.md#epic-rank-linearization).
Hence we have a homomorphism from the graph of regular rings to the triangular ring with diagonal ring \(T\) and upper corner \(M\).
Every matrix inverted in the localization for \(R_V\) maps to a block upper triangular matrix whose two diagonal blocks are invertible in matrices over \(T\), since their inverses already lie over \(R_V\).
This gives an extension to \(R_V\), with the original inclusions on the diagonals by uniqueness in localization.
Its upper entry gives the desired derivation.
Apply the assumed stable flatness to \(V\lhd\Omega\) and then [C1442, part 1](Yin_C_A1442_v1.md#statement).
This extends \(\delta\) to \(T\).

Take \(x\in T\cap U_H\).
Choose \(I\) containing every index needed by one finite regular expression for \(x\).
On the regular closure of the subgroup generated by these copies, \(\delta\) is the displayed inner derivation with \(m=1\otimes1\).
This follows by comparing triangular homomorphisms by the same ring epimorphism property, using actual inclusion of subgroup regular closures.
Thus \(\delta(x)=x\otimes1-1\otimes x\).
But a finite permutation moving \(I\) off itself fixes \(U_H\) pointwise and gives an expression for \(x\) on copies where \(\delta\) vanishes.
The same comparison gives \(\delta(x)=0\).
Since \(d(H)<\infty\), \(R_H\) is [semisimple Artinian](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures).
Take a right \(R_H\)-linear retraction \(T\to R_H\) and apply it in the first factor of the tensor equality.
This proves
\[
                              R_\Omega\cap U_H=R_H .                     \tag{4}
\]

For each input projection over the group von Neumann algebra of \(H\), the maximizing projection over \(T\) at a generic parameter is fixed by all finite permutations of copies by uniqueness.
Each element of \(\Omega\setminus H\) has infinite orbit, since the nonempty list of copy indices in reduced form can be moved onto infinitely many disjoint sets.
Here we use the [amalgam normal form as in C399 v2](Yin_C_A0399_v2.md#inputs-and-the-induction).
Square summability of the Fourier coefficients thus places every entry in the von Neumann algebra of \(H\).
By (4) they belong to \(R_H\).
The maximum is attained there and hence at the intermediate copy of \(G\) by the same projection.
This proves (2).

### Induction on the quotient

We prove part 1 and the implication from right to left in (1) at each stage of the hierarchy.
Each stage is closed under subgroups by [C399 v3](Yin_C_A0399_v3.md#classes-and-tree-actions).
Throughout, rank denominators on subgroups divide a given finite denominator by preservation of matrix traces and ranks.

For finite \(Q\), [C399 v4, finite index](Yin_C_A0399_v4.md#coset-matrices-and-finite-index) gives \(B(G,N)=R_G\) by the coset expansion and proves both remaining assertions.
For locally indicable \(Q\), [C1436](Yin_C_A1436_v1.md#statement) gives part 1.
With the hypothesis on \(K\le N\) used in (2), we already have \(d(V)=d(N)\).
The same result gives \(d(\Omega)=d(V)<\infty\), so (2) applies.

**Graph step.**
Let \(Q\) act without inversions on a tree \(X\) with vertex stabilizers at the preceding stage.
Let \(G\) act through \(\pi\).
The preimages of vertex and edge stabilizers have finite rank denominators and contain \(N\).
At each incidence \(G_e\le G_x\) we have agreement by induction over \(G_x/N=Q_x\), since \(G_e\cap N=N\).
All stabilizers have the relative stable flatness of part 1 by induction.
Hence [C1442, part 2](Yin_C_A1442_v1.md#statement) gives the asserted stable flatness for \(G\).
If \(D_N=R_N\), then \(D_{G_x}=R_{G_x}\) for each vertex by induction.
The graph assertion of C399 v4 gives \(D_G=R_G\).
Thus part 1 has been proved for all the indicated extensions before using (2).

For the implication in (1), assume agreement for \(K\le N\) and use the groups and tree \(Y\) from (2).
As in [C399 v3, (8)–(9)](Yin_C_A0399_v3.md#from-agreement-in-the-kernel-to-agreement-in-the-group), let \(\Omega\) act on \(X\) through \(\rho\).
For \(x\) a vertex of \(X\), first use the action of \(\Omega_x\) on \(Y\).
At an edge \(uH\) of \(Y\) with endpoint \(uG_i\), set \(a=\rho(u)\) and \(L=a^{-1}Q_x a\).
The incidence
\[
              \Omega_x\cap uHu^{-1}\ \le\ \Omega_x\cap uG_i u^{-1}
\]
identifies with
\[
                         H\cap\pi^{-1}L\ \le\ \pi^{-1}L .               \tag{5}
\]
Indeed the element corresponding to \(g\in G_i\) fixes \(x\) after conjugation by \(u\) exactly when \(a\pi(g)a^{-1}\in Q_x\).
The ambient group in (5) has denominator dividing \(d(G)\).
Its quotient by \(N\) is at the preceding stage, and the subgroup on the left meets \(N\) in \(K\).
Hence there is agreement by induction.
The same reasoning applies at both endpoints of every edge, and every vertex stabilizer on \(Y\) has the stated denominator bound.
C399 v4 on \(Y\) gives \(d(\Omega_x)\mid d(G)\).

Next at an incidence \(\Omega_e\le\Omega_x\) on \(X\) we have \(V\le\Omega_e\) and \(\Omega_x/V=Q_x\).
The denominator just proved now permits induction on this extension.
The identity inclusion \(V\le V\) gives agreement at the incidence on \(X\).
C399 v4 on \(X\) gives \(d(\Omega)\mid d(G)\), and (2) applies.

**Unions and extensions.**
For \(Q=\bigcup_j Q_j\) directed, put \(G_j=\pi^{-1}Q_j\), \(H_j=H\cap G_j\).
Relative stable flatness passes to the union by C1442, part 3.
The closure implication follows since regular expressions have finite support in group elements and the division closures are nested by actual inclusion.
For (1), if \(K\le N\) has agreement, each \(H_j\le G_j\) has agreement by induction.
The amalgams \(\Omega_j=*_{H_j,\,i\ge1}(G_j)_i\) embed in \(\Omega\) by [normal form](Yin_C_A0399_v2.md#construction-2-and-directed-unions), since a syllable outside \(H_j\) in \(G_j\) remains outside \(H\).
They form a directed union equal to \(\Omega\).
By the graph assertion \(d(\Omega_j)=d(G_j)\mid d(G)\).
Each matrix over \(\mathbb C\Omega\) occurs at a stage, so \(d(\Omega)\mid d(G)\) and (2) applies.

For a normal subgroup \(Q_1\lhd Q\) with \(Q_1,Q/Q_1\) at the preceding stage, let \(J=\pi^{-1}Q_1\).
Compose the two relative stable flatness assertions for \(N\lhd J\) and \(J\lhd G\) by C1442, part 3.
The two closure implications also compose.
Given agreement for \(K\le N\), apply induction first for \(H\cap J\le J\), then for \(H\le G\).
Limit ordinals require no further step.

### The reverse implication

By the implication already proved, \(K\le H\) has agreement, applied to the kernel \(K\) of \(H\to\pi(H)\) and the identity \(K\le K\).
Here \(\pi(H)\le Q\) belongs to the class and \(d(H)<\infty\).
Hence agreement for \(H\le G\) gives agreement for \(K\le G\), and then for \(K\le N\) by [transitivity and restriction of the maxima](Yin_C_A0399_v4.md#filtrations-with-finitely-many-possible-traces).

When \(N\le H\) the right side of (1) is the identity inclusion.
When \(K=1\) the scalar input projection \(p\) itself is the unique maximizer for \(0<t<1\), since the loss at \(W\) is
\[
            (1-t)\operatorname{tr}(p-p\wedge W)
                       +t\operatorname{tr}(W-p\wedge W).
\]
Taking \(N=1\) gives the assertions for \(G\in\mathcal R\), using [C131](Yin_C_A0131_v1.md#statement) for the equation in A0003.

## Current assessment

[Selected decision](#decision-reviewed-quotient-filtrations)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T16:30 |
| status | open |
| reason | The independent denominator argument for the copies and the use of the two derivation extensions require inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Relative stable flatness, closure ascent and both directions of subgroup rank agreement over the full quotient hierarchy with finite total denominator. |
| argument | [Argument](#argument) | Derivations on copies extended through the kernel graph and the quotient, the two tree actions, unions, towers and descent to the intersection. |
| dependency | [C1442](Yin_C_A1442_v1.md#decision-reviewed-relative-flatness) | Derivation extension and passage of relative stable flatness across a tree, tower and union. |
| dependency | [C1436](Yin_C_A1436_v1.md#decision-reviewed-finite-denominator) | Locally indicable case including denominator equality for the amalgam over the kernel of the folded map. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Discrete filtrations, semisimplicity, incidence theorem, rank group formulas, closure ascent and finite index. |
| dependency | [C398](Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Universal localization of the graph of regular rings for the action of the folded kernel. |
| dependency | [C399 v3](Yin_C_A0399_v3.md#decision-reviewed-relative-graph-quotients) | Hierarchy, subgroup and tree facts, and the two actions for the incidence calculation. |
| dependency | [C399 v2](Yin_C_A0399_v2.md#decision-reviewed-iterated-graph-filtrations) | Normal form and directed inclusions of the amalgams. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Actual subgroup inclusions and preservation of ranks and affiliated operations. |
| dependency | [JZ19, U001](../audits/literature/JZ19/Yin_U001.md#epic-rank-linearization) | Proposition 6.1 for uniqueness of triangular homomorphisms from regular closures. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Consequence of closure equality for the unrestricted equation. |

### Decision reviewed-quotient-filtrations

| Field | Value |
| --- | --- |
| date | 2026-12-23T16:33 |
| status | proved |
| reason | I accept the proof after R1399. The two tree actions establish a denominator bound for the copies before their permutations are used, and the triangular maps extend first over the kernel and then over the total ring. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Relative stable flatness, closure ascent and both directions of subgroup rank agreement over the full quotient hierarchy with finite total denominator. |
| argument | [Argument](#argument) | Derivations on copies extended through the kernel graph and the quotient, the two tree actions, unions, towers and descent to the intersection. |
| dependency | [C1442](Yin_C_A1442_v1.md#decision-reviewed-relative-flatness) | Derivation extension and passage of relative stable flatness across a tree, tower and union. |
| dependency | [C1436](Yin_C_A1436_v1.md#decision-reviewed-finite-denominator) | Locally indicable case including denominator equality for the amalgam over the kernel of the folded map. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Discrete filtrations, semisimplicity, incidence theorem, rank group formulas, closure ascent and finite index. |
| dependency | [C398](Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Universal localization of the graph of regular rings for the action of the folded kernel. |
| dependency | [C399 v3](Yin_C_A0399_v3.md#decision-reviewed-relative-graph-quotients) | Hierarchy, subgroup and tree facts, and the two actions for the incidence calculation. |
| dependency | [C399 v2](Yin_C_A0399_v2.md#decision-reviewed-iterated-graph-filtrations) | Normal form and directed inclusions of the amalgams. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Actual subgroup inclusions and preservation of ranks and affiliated operations. |
| dependency | [JZ19, U001](../audits/literature/JZ19/Yin_U001.md#epic-rank-linearization) | Proposition 6.1 for uniqueness of triangular homomorphisms from regular closures. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Consequence of closure equality for the unrestricted equation. |
| review | [R1399](../audits/reviews/Yin_R_A1399_v1.md#finding) | Independent inspection of the full statement and argument including the order of the quotient induction and the cited ring and graph inputs. |
