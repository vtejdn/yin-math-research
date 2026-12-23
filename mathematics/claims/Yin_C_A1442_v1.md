---
author: Yin
---
# Relative stable flatness and derivations for an extension across a tree

For \(N\lhd G\), start with the regular closure of the kernel and adjoin the group elements.
We describe when the resulting intermediate ring maps stably flatly to the regular closure of the whole group.
The graph calculation requires stable flatness at the stabilizers and agreement at the incidences.
No universal localization property at the stabilizers is required.

I developed this argument on 23 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract), along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It prepares the argument with permuted copies at finite rank denominator.
It extends the [graph comparison in C664](Yin_C_A0664_v1.md#stable-flatness-on-subgroups) to relative crossed products.

## Statement

Use complex group algebras and their actual division and \(*\)-regular closures \(D_G,R_G\) in the affiliated algebra \(U_G\).
Write \(d(G)\) for the least common denominator of all finite matrix ranks over \(\mathbb C G\), or infinity if none exists.
Use [rank agreement in C399 v4](Yin_C_A0399_v4.md#rings-rank-groups-and-filtrations).
For \(N\lhd G\) put
\[
          B(G,N)=\sum_{g\in G}R_N g=R_N*(G/N)\subseteq R_G .
\]
This crossed product is embedded by disjoint cosets as in [C1436](Yin_C_A1436_v1.md#matrix-units-on-an-orbit), independently of the rank denominator.
Call the inclusion \(B(G,N)\to R_G\) stably flat if multiplication gives an isomorphism on the self-tensor and the positive self-Tor groups vanish, as in [NR01](../audits/literature/NR01/Yin_U001.md#higher-tor-boundary).

1. If this inclusion is stably flat, every complex derivation on \(\mathbb C G\) into an \(R_G\)-bimodule with identical scalar actions extends uniquely to \(R_G\) provided its restriction to \(\mathbb C N\) extends to \(R_N\).
2. Let \(G\) act without inversions on a tree, with \(N\) acting trivially.
   Suppose each vertex stabilizer has finite rank denominator and rank agreement holds at every incidence.
   If \(B(L,N)\to R_L\) is stably flat for every vertex and edge stabilizer \(L\), then \(B(G,N)\to R_G\) is stably flat.
   No common denominator over the vertices is required.
3. Suppose \(N\le K\) are both normal in \(G\).
   If \(B(K,N)\to R_K\) and \(B(G,K)\to R_G\) are stably flat, so is \(B(G,N)\to R_G\).
   Stable flatness also passes to a directed union of intermediate groups containing \(N\) with this same kernel.

For use in the proof, call a ring map with the self-tensor multiplication isomorphism an epimorphism.
Indeed for any two homomorphisms \(f,g\) out of the target agreeing on the source, applying \(a\otimes b\mapsto f(a)g(b)\) to \(x\otimes1=1\otimes x\) gives equality.
By [Jaikin-Zapirain, Proposition 6.1](../audits/literature/JZ19/Yin_U001.md#epic-rank-linearization), every group algebra here maps epimorphically to its regular closure.
This assertion includes every intermediate group and is independent of \(D_G=R_G\).

## Argument

### Derivations

We first check a general fact for a complex algebra map \(B\to T\).
If \(T\otimes_B T=T\) by multiplication and \(\operatorname{Tor}_1^B(T,T)=0\), every complex derivation on \(B\) with values in a \(T\)-bimodule extends uniquely to \(T\).
For \(C=B,T\) put
\[
                  I_C=\ker(C\otimes_{\mathbb C} C\to C)
\]
using outer actions.
The universal derivation \(c\mapsto c\otimes1-1\otimes c\) represents such derivations by bimodule maps from \(I_C\).
In fact the map for a derivation \(\delta\) is
\(\sum a_i\otimes b_i\mapsto\sum\delta(a_i)b_i\), left linear because \(\sum a_i b_i=0\).
The universal differences generate \(I_C\) on the right, giving uniqueness.

Tensor the defining sequence of \(I_B\) on the left with \(T\), using splitting as left \(B\)-modules.
Then tensor the resulting sequence on the right with \(T\) over \(B\), where injectivity on the left follows by the stated first Tor vanishing.
The resulting sequence identifies
\[
                        T\otimes_B I_B\otimes_B T=I_T
\]
since the last map is multiplication to \(T\otimes_B T=T\).
It takes the differences for \(B\) to the same differences in \(T\).
Extending bimodule maps by outer multiplication proves the fact.

Realize the given derivation on \(\mathbb C G\) by the triangular homomorphism
\[
           g\longmapsto
           \begin{pmatrix}g&\delta(g)\\0&g\end{pmatrix}
\]
with diagonal ring \(R_G\) and the given bimodule in the upper corner.
Use the same form for the extension on \(R_N\).
The conjugation relations with the triangular images of \(g\) hold on \(R_N\), since the two homomorphisms from \(R_N\) being compared agree on \(\mathbb C N\) and that inclusion is epic.
The twisting factors from a choice of lifts already belong to \(N\).
Thus the assignments define a homomorphism on \(B(G,N)\) by the crossed product rules.
Its diagonal maps are the given inclusions.
Use the general fact with \(T=R_G\) for the off-diagonal entry.
This proves part 1, with uniqueness also following from the epimorphism on the entire group algebra.

### The two graph rings

For part 2 use the [graph presentation from the tree action](Yin_C_A0399_v3.md#classes-and-tree-actions), including for infinite quotient graphs.
Use the [edge convention of C398](Yin_C_A0398_v1.md#coefficients-and-edge-supports), with stable letters \(t_e\), conjugating the second incidence to the first, and equal to one on a maximal tree.
Abbreviate \(B(G,N)\) to \(B\) and the stabilizer rings \(B(L,N)\) to \(B_L\).
Let \(T\) denote the graph ring of the \(R_L\).
By [C399 v4, conclusion 1](Yin_C_A0399_v4.md#the-two-operations) it embeds in \(R_G\) and [C398, (1) and (5)](Yin_C_A0398_v1.md#conclusions) apply to \(T\to R_G\).

The graph ring of the \(B_L\) is \(B\).
Use the representatives of stabilizers in \(G\) given by the presentation, so \(N\) occurs in every vertex and edge.
The maps at the two ends of an edge are transported by conjugation as for the group rings.
The group relations and the actual coefficient conjugations give the map to \(B\).
Conversely in the graph ring one has all group elements by the group presentation.
There is one common copy of the coefficients \(R_N\) along the maximal tree, since the incident copies are identified there.
Every group element acts on these coefficients by its actual conjugation.
This holds for vertex elements by the definition of \(B_L\) and for the remaining letters by the relations on the edge coefficients, which include \(R_N\).
Also the images of \(N\) itself agree.
These are exactly the crossed product relations, so the inverse map follows on the generators.
This proves the assertion and identifies the morphism to \(T\) on all letters.
The ring \(B\) is free on both sides over \(B_L\) by the cosets of \(L/N\) in \(G/N\).

For every right and left \(R_L\)-module \(V,W\) the stabilizer hypothesis gives
\[
           V\otimes_{B_L}W\simeq V\otimes_{R_L}W,\qquad
           \operatorname{Tor}^{B_L}_j(V,W)=0\quad(j>0).
\]
Indeed \(R_L\) is semisimple Artinian by [C399 v4](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures), using subgroup restriction for edges.
The statements for \(R_L\) on both sides pass to direct sums and direct summands, which include all the indicated modules.

Apply the [split bimodule sequence of C398, (8)](Yin_C_A0398_v1.md#a-flat-resolution-for-graph-rings) to \(B\).
Its exactness and left splitting use only the graph presentation before invoking regularity.
Tensor on the left over \(B\) by the right module \(R_G\).
The first two terms are sums over edges and vertices of \(R_G\otimes_{B_L} B\), with the first action at an edge transported as in that sequence.
Each has vanishing positive Tor over \(B\) against \(R_G\).
Indeed induce a free resolution over \(B_L\), using left freeness of \(B\), and use the calculation just proved.
The two restricted modules at an edge extend to its \(R_L\) by the respective incidence maps.

The Tor sequence thus computes the first self-Tor of \(R_G\) over \(B\) as the kernel of the incidence map with terms \(R_G\otimes_{R_L}R_G\), the ordinary tensor as its cokernel, and gives zero in all higher degrees.
The incidence map for an edge from the second copy to the first is
\[
           a\otimes b\longmapsto
           (a\otimes t_e b)_{v_1}-(a t_e\otimes b)_{v_2}.
\]
It is unchanged by passing to the indicated balancing over \(R_L\).
This is precisely the computation over \(T\) by the same graph sequence, whose induced terms after the first tensor are flat by regularity of the vertex and edge rings.
The kernel is zero and multiplication on the cokernel gives \(R_G\) by C398.
This proves part 2.

### Towers and unions

For part 3 put \(B=B(G,N)\), \(A=B(K,N)\), \(T=B(G,K)\).
Multiplication gives
\[
                        R_K\otimes_A B\simeq T
\]
as left \(R_K\), right \(B\) bimodules.
Indeed lifts from \(G/K\) form a left \(A\)-basis of \(B\) and a left \(R_K\)-basis of \(T\).
Inducing a free right resolution of \(R_K\) over \(A\) therefore gives
\[
                  \operatorname{Tor}^B_j(T,T)
                     \simeq\operatorname{Tor}^A_j(R_K,T).
\]
Since \(T\) is free over \(R_K\) on the left, the hypothesis at \(K\) gives vanishing in positive degrees and the multiplication isomorphism in degree zero.
This proves stable flatness of \(B\to T\).

For completeness stable flatness composes.
For a stably flat \(B\to T\), tensor a free right \(B\)-resolution of \(T\) with \(T\) on the right.
The result, augmented by multiplication, is a split exact complex of right \(T\)-modules by successively splitting surjections onto projectives starting at \(T\).
Tensoring it over \(T\) with any left \(T\)-module \(W\) proves
\[
               \operatorname{Tor}^B_j(T,W)=0\quad(j>0),\qquad
                                 T\otimes_B W=W.
\]
Use a free right \(T\)-resolution of any right \(T\)-module \(V\).
Every term has the same positive vanishing against \(W\) over \(B\).
Thus the homology after tensoring over \(B\) computes \(\operatorname{Tor}^B_j(V,W)\) by the long exact sequences at successive kernels.
Explicitly each step reduces degrees above one by one, and in degree one gives the kernel after tensoring the next syzygy inclusion, which equals homology by right exactness.
The complex is the one tensoring over \(T\) by the degree-zero identity.
Take \(V=W=R_G\) and use stable flatness over \(T\).

Finally \(B(G,N)\) and \(R_G\) are the respective directed unions for the indicated intermediate groups.
Each regular expression uses finitely many group elements and the operations are preserved by actual inclusion.
Use the ordinary two-sided bar complexes over \(\mathbb C\), as in [C1430](Yin_C_A1430_v1.md#resolution-and-change-of-labels).
They are directed unions of the corresponding complexes, since each tensor is finite and inclusions are injective over the field.
Every cycle, boundary and multiplication identity is thus tested at a stage, proving the last assertion.

## Current assessment

[Selected decision](#decision-reviewed-relative-flatness)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T16:24 |
| status | open |
| reason | The graph comparison, derivation extension and permanence claims require independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Extension of derivations and passage of relative stable flatness through a tree action with incidence agreement, a normal tower and a directed union. |
| argument | [Argument](#argument) | Universal differences, the triangular map on a crossed product, comparison of the two graph resolutions, induction from an intermediate group and the bar union. |
| dependency | [JZ19, U001](../audits/literature/JZ19/Yin_U001.md#epic-rank-linearization) | Proposition 6.1 for epimorphisms onto regular closures in the ring category. |
| dependency | [C1436](Yin_C_A1436_v1.md#decision-reviewed-finite-denominator) | Disjoint coset argument for the embedded intermediate crossed product. |
| dependency | [C399 v3](Yin_C_A0399_v3.md#decision-reviewed-relative-graph-quotients) | Tree presentations and transports of the stabilizers. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Semisimple stabilizer rings and graph conclusions under incidence agreement. |
| dependency | [C398](Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Split graph sequence, localization of the graph of regular closures and the self-Tor computation. |
| dependency | [C1430](Yin_C_A1430_v1.md#decision-reviewed-bar-heights) | Bar complexes over a field. |
| support | [C664](Yin_C_A0664_v1.md#decision-reviewed-vertex-products) | Earlier comparison of two tree resolutions. |
| support | [NR01, U001](../audits/literature/NR01/Yin_U001.md#higher-tor-boundary) | Stable flatness convention. |

### Decision reviewed-relative-flatness

| Field | Value |
| --- | --- |
| date | 2026-12-23T16:28 |
| status | proved |
| reason | I accept the proof after R1398. The homomorphisms from regular closures are compared in the ring category, and the graph calculation changes the balancing without changing the boundary map. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Extension of derivations and passage of relative stable flatness through a tree action with incidence agreement, a normal tower and a directed union. |
| argument | [Argument](#argument) | Universal differences, the triangular map on a crossed product, comparison of the two graph resolutions, induction from an intermediate group and the bar union. |
| dependency | [JZ19, U001](../audits/literature/JZ19/Yin_U001.md#epic-rank-linearization) | Proposition 6.1 for epimorphisms onto regular closures in the ring category. |
| dependency | [C1436](Yin_C_A1436_v1.md#decision-reviewed-finite-denominator) | Disjoint coset argument for the embedded intermediate crossed product. |
| dependency | [C399 v3](Yin_C_A0399_v3.md#decision-reviewed-relative-graph-quotients) | Tree presentations and transports of the stabilizers. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Semisimple stabilizer rings and graph conclusions under incidence agreement. |
| dependency | [C398](Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Split graph sequence, localization of the graph of regular closures and the self-Tor computation. |
| dependency | [C1430](Yin_C_A1430_v1.md#decision-reviewed-bar-heights) | Bar complexes over a field. |
| support | [C664](Yin_C_A0664_v1.md#decision-reviewed-vertex-products) | Earlier comparison of two tree resolutions. |
| support | [NR01, U001](../audits/literature/NR01/Yin_U001.md#higher-tor-boundary) | Stable flatness convention. |
| review | [R1398](../audits/reviews/Yin_R_A1398_v1.md#finding) | Independent inspection of the full derivation, tree, tower and union proofs at the indicated input scopes. |
