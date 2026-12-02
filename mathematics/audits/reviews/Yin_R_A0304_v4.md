---
author: Yin
---

# Independent review of the compatible finite graph theorem

## Review arrangement and inspected inputs

This review was performed for Yin at 2026-12-02T08:16 UTC by a reviewing agent outside the substantive development of C377 v4.
The reviewer had independently reviewed the preceding fixed versions but had not developed or repaired the finite-graph proof.
The earlier fixed statements and review records were present in the context; neither the v2 nor the v3 theorem or review supplies a premise or proof coverage for this finding.
No finite-graph exploration draft, development dialogue, strategy summary or previous verdict about v4 was supplied or consulted.
No substantive repair was supplied.

The new proof input was the frozen [Yin_C_A0377_v4](../../claims/Yin_C_A0377_v4.md), including its entire Statement, Argument, Source and limitation boundary and declared dependency scopes.
The whole chain was checked for an arbitrary finite connected graph, including loops, both edge incidences and arbitrary finite reduced based loops.
The [accepted v1 decision](../../claims/Yin_C_A0377_v1.md#decision-reviewed-analytic-doubles) and [R304 v1](Yin_R_A0304_v1.md#whole-proof-finding) are reused only for the finite-rank free-group embedding, the properties of \(K=I+3M_2(\mathbb Z_3)\), and the left/right regular-rank convention comparison.
The new graph theorem is not inferred from any earlier special-case theorem.
The original [A0001 contract](../../tasks/Yin_T_A0001_v1.md#contract) retains its all-torsion-free-group quantifier.

The [DW13 arXiv v3 original](../../literature/pdf/DW13--arxiv-v3.pdf) was read at pp. 23, 25–27 and 30–31 for the path/tree correspondence, reduced-loop statement, Bass–Serre action, the applicable general tree-action hypotheses and Corollaries 3.20–3.21.
The vertex-coset formulas on p. 26 and the free-action and finite-rank passages on p. 31 were also inspected visually.
The earlier direct reading of the unchanged source definitions and rewriting setup on pp. 20–22 remains applicable.
The [Ols15 primary HTML](https://arxiv.org/html/1502.07052v1#S1) and [v1 PDF](https://arxiv.org/pdf/1502.07052v1), Section 1, equations (1)–(2) and the injectivity calculation on PDF pp. 1–2, were read directly.
The arXiv v1 record gives 25 February 2015, while the rendered PDF title page prints 23 August 2021; the Claim records that distinction accurately without inventing another submission.
The selected [JZ19 source unit](../literature/JZ19/Yin_U001.md#jz19-u001) and its precise analytic-group and marked-rank conventions were checked for this application against the [journal original](../../literature/pdf/JZ19.pdf), printed pp. 467–468 and 470 / PDF pp. 4–5 and 7, read directly again in this review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finite-graph finding](#finite-graph-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finite-graph finding](#finite-graph-finding) | [Exact v4 statement](../../claims/Yin_C_A0377_v4.md#statement) | All finite-graph, whole-map and incidence hypotheses; torsion-freeness, tail separation, image-group properties and every fixed finite complex matrix conclusion. |
| [Finite-graph finding](#finite-graph-finding) | [Complete v4 argument](../../claims/Yin_C_A0377_v4.md#argument) | Every quotient graph and group map, all reduced loops, the specific free kernel and its finite rank, wreath action and cocycle, pullback embedding, target structure and marked-rank passage. |
| [Finite-graph finding](#finite-graph-finding) | [Source and limitation boundary](../../claims/Yin_C_A0377_v4.md#source-and-limitation-boundary) | Exact DW13 inputs, Ols15 attribution and convention difference, accepted JZ19 inputs, source-inspection depth and restrictions of the conclusion. |
| [Finite-graph finding](#finite-graph-finding) | [Declared v1 dependency](../../claims/Yin_C_A0377_v1.md#decision-reviewed-analytic-doubles) | Only the finite-rank free-group embedding, properties of K and left/right regular-rank convention comparison are reused from the accepted decision. |
| [Finite-graph finding](#finite-graph-finding) | [Finite-free-group input](../../claims/Yin_C_A0377_v1.md#free-groups-of-every-finite-rank-embed-in-a-fixed-three-adic-group) | Faithful embedding for the actual finite rank of F_l, including rank zero, and torsion-free compact analytic pro-three properties of K. |
| [Finite-graph finding](#finite-graph-finding) | [Convention comparison](../../claims/Yin_C_A0377_v1.md#from-discrete-image-groups-to-all-complex-regular-ranks) | Only the inverse-letter transpose comparison and unnormalized trace convention; no old image construction or special-case conclusion is substituted for the new proof. |
| [Finite-graph finding](#finite-graph-finding) | [Existing independent v1 finding](Yin_R_A0304_v1.md#whole-proof-finding) | Reuse of the preceding two unchanged local inputs at the older finding's actual scope and limitations. |
| [Finite-graph finding](#finite-graph-finding) | [Declared JZ19 dependency](../literature/JZ19/Yin_U001.md#jz19-u001) | Journal Corollaries 1.2(4) and 1.4 and their discrete-group, subgroup, arbitrary-complex-coefficient and unnormalized-rank conventions. |
| [Finite-graph finding](#finite-graph-finding) | [Analytic-group theorem](../literature/JZ19/Yin_U001.md#torsion-free-p-adic-analytic-pro-p-groups) | Applicability to the full discrete groups underlying E_l and their torsion-free image subgroups, with finite-subgroup least common multiple one. |
| [Finite-graph finding](#finite-graph-finding) | [Marked-rank theorem](../literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | A fixed finite marking, convergence through sofic image groups, arbitrary complex word matrices and the unnormalized rank limit. |
| [Finite-graph finding](#finite-graph-finding) | [Original contract](../../tasks/Yin_T_A0001_v1.md#contract) | Preservation of all original quantifiers and trace normalization; this finite-graph class does not complete the original Task. |

<a id="finite-graph-finding"></a>
## Finding: the stated finite-graph theorem is proved

No unresolved mathematical gap was found in the complete v4 proof, with its precise established external inputs accepted at the recorded scopes.
The argument establishes the whole stated finite-graph theorem, including tail separation of all nonidentity elements and eventual integer ranks for every fixed finite complex matrix.
The following checks give the grounds for this conclusion.

### The whole ambient map and both edge kernels

The fixed maximal tree makes the vertex inclusions and stable symbols in (G5) definite.
Applying the specified homomorphism \(\phi\) to that relation gives conjugacy of the two edge-image maps by the actual \(p_e=\phi(t_e)\).
Normality of \(P_l\) makes membership in its kernel invariant under this conjugation, so the two maps from the same abstract \(H_e\) have exactly the same kernel \(N_{e,l}\).
Their quotient \(H_e/N_{e,l}\) therefore injects at both ends, with image exactly \(q_l\rho_v(\iota_{e,v}(H_e))\) inside the corresponding \(A_{v,l}\).
It is a finite three-group even when the original edge group is not finitely generated.

The resulting graph of groups uses the original finite graph and injective quotient edge maps.
The vertex quotient maps and the unchanged stable symbols respect every relation, including reversal of orientation and all tree relations, and generate the new presentation.
Thus \(\gamma_l\) is the stated surjective whole-group homomorphism.

Sending the new vertices to their actual subgroups of \(Q_l\) and the stable symbols to \(q_l(p_e)\) also respects all these relations.
On tree edges the latter element is the identity because the original stable symbol was the identity.
This verifies \(\pi_l\), its injectivity on each canonical vertex subgroup and the equality \(\pi_l\gamma_l=q_l\phi\).
In particular \(I_l=q_l\phi(\Gamma)\), so \(\phi(\Gamma)\subseteq q_l^{-1}(I_l)\), as later needed for the pullback.
No extra identification between different vertex copies is made merely because their images intersect in \(Q_l\).
The construction genuinely uses the global \(\phi\), not only separate vertex embeddings.

### Every finite reduced based loop survives on a tail

For a subgroup \(H\le P\), the set \(HP_l\) is the inverse image of the subgroup \(q_l(H)\) in the finite discrete quotient, so it is closed.
Cofinality of the decreasing \(P_l\) gives \(\bigcap_l HP_l=\overline H^{\,P}\): membership in every \(HP_l\) says precisely that every basic coset neighborhood meets \(H\).
Thus a vertex element outside a relatively closed incident edge image is outside its finite quotient image at all sufficiently large levels.
The monotonicity follows from the decreasing kernels, so finitely many exclusions can be preserved on one common tail.

Use the based-loop formulation of the original fundamental group, with the fixed maximal tree used to pass to the displayed presentation.
At an adjacent inverse-edge pair of a reduced loop, the intervening vertex coefficient is outside the edge image for that orientation and incidence.
Injectivity of \(\rho_v\) and (G2) make this exactly an exclusion of the preceding type in \(P\).
The induced quotient edge image is the finite image of that same subgroup, by the already checked edge-kernel construction.
All exclusions of the chosen finite loop therefore survive simultaneously.

The quotient loop retains the same edge sequence and has no Britton pinch.
If some other coefficient becomes the identity, it cannot create a new inverse-edge cancellation: any adjacent inverse pair was already among the checked exclusions, and no edges have yet been removed.
DW13 Remark 3.13 gives nontriviality for a nonempty reduced edge sequence, while Proposition 3.7 identifies the based-loop subgroup with the maximal-tree presentation.
The argument thus does not incorrectly treat an arbitrary open tree path as nontrivial after killing tree edges.
At length zero, the vertex label survives because \(\rho_v\) is injective and \(\bigcap_l P_l=1\).
This proves (G9) for every nonidentity element, not merely for generators, individual syllables, a fixed length or a single edge.

### The actual kernel is free and has finite rank

The Bass–Serre tree described on DW13 p. 26 has vertex set given by the disjoint vertex-coset union, with left multiplication action and no edge inversion.
Its vertex stabilizers are exactly conjugates of the corresponding \(A_{v,l}\), and its quotient under \(\Gamma_l\) is the given \(Y\).
If \(uau^{-1}\) lies in \(F_l=\ker\pi_l\), applying \(\pi_l\) and cancelling \(\pi_l(u)\) gives \(\pi_l(a)=1\).
Vertex injectivity forces \(a=1\), so this particular \(F_l\) acts freely.
DW13 Corollary 3.20 applies to precisely this free action without inversion and proves that \(F_l\) is free.

Its index is \(|I_l|\), since \(\pi_l\) is onto \(I_l\).
Choosing finitely many coset representatives shows that each \(\Gamma_l\)-orbit of vertices or edges is the union of at most \(|I_l|\) orbits under \(F_l\).
Because \(Y\) is finite, \(F_l\backslash T_l\) has finitely many vertices and edges.
The free-action identification used in the proof of DW13 Corollary 3.21 makes \(F_l\) the fundamental group of that quotient graph; a spanning tree leaves a finite free basis.
This proves finite rank for the kernel actually used in (G10)–(G17), including rank zero.
No unrelated virtually-free subgroup is substituted, and no torsion-freeness of \(\Gamma_l\) is assumed.
The later finite-generation converse with finitely generated edge groups is not an input here.

### Wreath multiplication and the section cocycle

Applying \(\pi_l\) to \(c_g(q)\) gives \(q\pi_l(g)(q\pi_l(g))^{-1}=1\), so every coordinate belongs to the domain \(F_l\) of the later \(\psi_l\).
For arbitrary, possibly noncommuting \(r,s\in I_l\),
\[
 (\beta_r\beta_s f)(q)=(\beta_s f)(qr)=f(qrs)=(\beta_{rs}f)(q).
\]
The stated action is therefore a left action with exactly the semidirect product law used in the proof.
Direct multiplication in the noncommutative group \(F_l\) cancels the middle section terms and gives
\[
 \begin{aligned}
 c_g(q)c_h(q\pi_l(g))
 &=s_l(q)g\,s_l(q\pi_l(g))^{-1}
   s_l(q\pi_l(g))h\,s_l(q\pi_l(g)\pi_l(h))^{-1}\\
 &=c_{gh}(q).
 \end{aligned}
\]
This establishes multiplicativity of (G13) with no reversal of the quotient order or shift.
If its image is the identity, the quotient coordinate first gives \(g\in F_l\), and the normalized section then gives \(c_g(1)=g\).
Thus the embedding is injective and assumes no splitting of the extension.

Ols15 supplies the correct standard attribution for this extension embedding.
Its quotient-first coordinates and inverse-shift conjugation convention differ from (G11), as the Claim explicitly says.
The project formulas above were checked directly under their own convention; no multiplication rule was borrowed across the two conventions.
The later splitting and metabelian results of Ols15 play no role.

### Pullback and faithful embedding into the new targets

The preimage \(P'_l=q_l^{-1}(I_l)\) is an open, hence also closed, subgroup of \(P\).
It is compact, torsion-free and analytic, and is pro-three by restricting the finite three-group quotients of \(P\).
No normality of \(I_l\) in \(Q_l\), or of \(P'_l\) in \(P\), is needed.
The equality in (G7) puts every pair \((\gamma_l(x),\phi(x))\) in the fiber-product subgroup of (G14), and both coordinates are homomorphisms.
This proves the whole map (G15), even when \(\phi\) kills mixed words.

The finite rank established for the actual \(F_l\) permits exactly the reused v1 embedding \(\psi_l:F_l\to K\).
Applying it pointwise preserves all products and commutes with coordinate permutations.
On the pullback, the acting quotient is \(q_l(p)=\pi_l(g)\), so the verified cocycle identity is precisely the multiplication identity for (G17).
If (G17) is the identity, its second coordinate gives \(p=1\), then \(\pi_l(g)=1\), and its identity coordinate is \(\psi_l(g)\).
Faithfulness of \(\psi_l\) forces \(g=1\).
Thus the fiber-product map is injective; it does not assert an embedding of the potentially torsion-containing \(\Gamma_l\) itself into a torsion-free target.

The composite (G18) is consequently a well-defined homomorphism on all of \(\Gamma\), with every displayed argument of \(\psi_l\) in \(F_l\).
If \(\gamma_l(x)\ne1\), its pair in the pullback is nonidentity and remains nonidentity under (G17).
Together with (G9), this proves the required tail separation, including elements in \(\ker\phi\).
If \(\phi(x)\ne1\), the unchanged second coordinate detects it at every level.

### Topology, finite quotients and torsion

The target manifold is the finite product \(K^{I_l}\times P'_l\).
Its multiplication and inversion are analytic because the action factors through a finite quotient and permutes coordinates, while compactness follows from the finite product.
For \(h\ge l\), the subgroup \(P_h\) lies in \(P_l\subseteq P'_l\), is normal in \(P'_l\), and acts trivially on the base.
The normal congruence subgroup \(K_j\) is preserved by every coordinate permutation.
These facts give exactly the well-defined quotient and normal kernel in (G19).
Both quotient factors are finite three-groups, and the kernels form a product neighborhood basis with trivial intersection.
Hence each \(E_l\) is a compact three-adic analytic pro-three group, without a uniform dimension bound across levels.

A finite-order element of \(E_l\) has trivial projection to \(P'_l\), and then every base coordinate is a finite-order element of the torsion-free \(K\).
It is therefore the identity.
A finite-order element of \(\Gamma\) would be killed by every map into these torsion-free targets, contradicting tail separation unless it were the identity.
This verifies the torsion-freeness deduction in its stated order, without using it prematurely for the intermediate quotient graph groups.

### All complex coefficients, marking and trace

JZ19 Corollary 1.2(4) applies to each entire \(E_l\) as a discrete group.
The source's finite-support convention covers the possibly uncountable ambient group, and its subgroup convention applies to \(\Lambda_l\) because both groups are torsion-free and have finite-subgroup least common multiple one.
The right-coset decomposition of left convolution also verifies the stated rank inheritance and identity-coset trace directly.
Thus every rectangular complex matrix over \(\Lambda_l\) has integer regular rank.
The quotients (G19) restrict to finite quotients separating its elements, proving residual finiteness and the finite local models needed for soficity.

The original finite graph and finite vertex generating sets provide a finite generating set for \(\Gamma\) directly from its presentation.
No edge generating set is required for this sufficient finite-generation argument.
Under the common finite marking, all relations are preserved and each nonrelation survives eventually; taking maxima over a finite word ball gives marked convergence of \(\Lambda_l\) to \(\Gamma\).
This verifies every hypothesis of JZ19 Corollary 1.4 for the new sequence, rather than importing a limit statement from v1.

A fixed finite matrix has a fixed word lift over that marking, with all complex coefficients unchanged.
The corollary yields (G20) for that lift.
Its ranks lie in the same finite integer set from zero to \(\min(m,n)\), so convergence forces eventual equality to an integer.
The unchanged inverse-letter transpose comparison identifies the source right-regular convention with the Claim's left-convolution convention, preserving the sum of diagonal traces.
Thus the kernel dimension is \(n-\operatorname{rk}_\Gamma(M)\), and lies in the claimed set.
The argument includes all matrix sizes and arbitrary complex coefficients; no scalar embedding into a three-adic field is made.
Neither the detection threshold nor the rank-stabilization threshold is claimed to be uniform over all words or matrices.

## Boundaries and accepted-source depth

The proof includes a one-vertex graph with no edges, loops, trivial edge groups, trivial quotient \(I_l\), and rank-zero \(F_l\); the constructions and identity-coordinate tests still apply in these cases.
The necessary finite-rank and finite-marking arguments use finiteness of the graph and finite generation of its vertices, while all original edge groups may be infinitely generated.
The theorem assumes the specified whole ambient map and relative closedness at each incidence.
It does not replace them by independent vertex embeddings, injectivity on mixed words, a single-edge test or merely integer ranks in intermediate groups.

The DW13 normal-form and tree-action results are accepted established inputs after checking their exact statements, applicable hypotheses and the displayed local mechanisms above.
The local use of Corollaries 3.20–3.21 was checked for the specific kernel and finite quotient graph; this is not a new foundational audit of every result behind Theorem 3.19.
Ols15 serves verified attribution, while all convention-dependent wreath identities required for the theorem are proved in the Claim and rechecked here.
The JZ19 corollaries retain the source qualifications and external-proof limits recorded in the source unit; no new whole-paper audit of JZ19 or FL06 is asserted.

The supported result is exactly the compatible finite-graph class stated in v4 and its analytic separating sequence.
It is not a theorem for arbitrary graphs of torsion-free groups and does not resolve the original all-torsion-free-group Task, universal-localization injectivity or exact Tor vanishing.
No structural check, numerical computation or proof-assistant run supplies this mathematical verdict.
