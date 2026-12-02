---
author: Yin
---

# Compatible finite graphs of groups in a three-adic analytic ambient group

This version extends the finite-quotient mechanism to a finite graph with a specified compatible ambient homomorphism.
The accepted [double](Yin_C_A0377_v1.md#decision-reviewed-analytic-doubles), [amalgam](Yin_C_A0377_v2.md#decision-reviewed-compatible-amalgams) and [HNN](Yin_C_A0377_v3.md#decision-reviewed-compatible-hnn) statements retain their exact scopes.
The [independent whole review](../audits/reviews/Yin_R_A0304_v4.md#finite-graph-finding) supports the new graph argument and the exact source interfaces identified below.

## Statement

Let \(\mathcal G\) be a graph of groups over a finite connected graph \(Y\), with finitely generated vertex groups \(A_v\) and injective edge maps.
Fix a maximal tree and the corresponding canonical vertex inclusions in its fundamental group \(\Gamma=\pi_1(\mathcal G)\).
Suppose there is a specified homomorphism
\[
                         \phi:\Gamma\longrightarrow P,          \tag{G1}
\]
where \(P\) is a torsion-free compact three-adic analytic pro-three group.
Assume that \(\phi\) is injective on each canonical vertex subgroup.
For each incidence of an edge group \(H_e\) at a vertex \(v\), with edge map \(\iota_{e,v}:H_e\to A_v\), require
\[
 \phi(A_v)\cap
 \overline{\phi(\iota_{e,v}(H_e))}^{\,P}
                  =\phi(\iota_{e,v}(H_e)).                       \tag{G2}
\]
Both incidences, including both ends of a loop, are subject to (G2).

Then \(\Gamma\) is torsion-free and has complex strong Atiyah.
Explicitly, for all \(m,n\ge1\) and \(M\in M_{m,n}(\mathbb C\Gamma)\), acting by left convolution,
\[
 (\operatorname{Tr}_n\otimes\tau_\Gamma)(p_{\ker M})
                 \in\{0,1,\ldots,n\},\qquad \operatorname{Tr}_n(I_n)=n.
                                                                    \tag{G3}
\]
More precisely, there are homomorphisms \(\eta_l:\Gamma\to E_l\) to torsion-free compact three-adic analytic pro-three groups such that every nonidentity element of \(\Gamma\) has nonidentity image for every sufficiently large \(l\).
Their discrete image groups \(\Lambda_l=\eta_l(\Gamma)\) have complex strong Atiyah and are sofic.
For every fixed finite complex matrix \(M\), its coefficient-preserving images \(M_l\) satisfy
\[
             \operatorname{rk}_{\Lambda_l}(M_l)
                   =\operatorname{rk}_\Gamma(M)\in\mathbb Z
                  \quad\text{for all sufficiently large }l.       \tag{G4}
\]
Here regular rank is \(n\) minus the kernel dimension in (G3).
The threshold in (G4) may depend on \(M\).

The edge groups need not be finitely generated.
The homomorphism \(\phi\) may have a kernel on mixed words.
Its existence as a map on the whole fundamental group is a hypothesis; separate vertex embeddings into \(P\) do not replace it.
No universal-localization, Tor-vanishing or arbitrary-graph conclusion is asserted.

## Argument

### Quotient graphs and the equality of edge kernels

Choose a decreasing cofinal sequence \(P_l\) of open normal subgroups of \(P\), with trivial intersection, and write \(q_l:P\to Q_l=P/P_l\).
Such a sequence exists because a compact three-adic analytic group has a countable neighborhood basis, and a pro-three group has a basis of open normal subgroups with finite three-group quotients.

For an oriented edge \(e\), write \(o(e)\) and \(t(e)\) for its initial and terminal vertices.
Use one abstract edge group \(H_e=H_{\bar e}\), with maps
\(\iota_e:H_e\to A_{o(e)}\) and \(\iota_{\bar e}:H_e\to A_{t(e)}\).
Our presentation convention is
\[
 t_e^{-1}\iota_e(h)t_e=\iota_{\bar e}(h),\qquad
 t_{\bar e}=t_e^{-1},\qquad t_e=1\ \text{on the chosen tree}.       \tag{G5}
\]
Put \(p_e=\phi(t_e)\), and let \(\rho_v=\phi|_{A_v}\).
The relations in \(\Gamma\) give
\[
 p_e^{-1}\rho_{o(e)}(\iota_e(h))p_e
                 =\rho_{t(e)}(\iota_{\bar e}(h)).
\]
Since \(P_l\) is normal in \(P\), the two homomorphisms
\(q_l\rho_{o(e)}\iota_e\) and \(q_l\rho_{t(e)}\iota_{\bar e}\) have the same kernel \(N_{e,l}\).
Consequently the finite group
\[
 H_{e,l}=H_e/N_{e,l}
\]
embeds at both ends in the finite vertex groups
\[
                         A_{v,l}=q_l\rho_v(A_v).
\]
Use these groups and induced edge maps on the same underlying graph \(Y\).
Denote the resulting fundamental group by \(\Gamma_l\), with the same maximal tree and presentation convention.
The vertex quotient maps and the unchanged stable symbols induce a surjective homomorphism
\[
                         \gamma_l:\Gamma\longrightarrow\Gamma_l. \tag{G6}
\]
Indeed they respect all edge relations, and their images generate the quotient presentation.

Map each vertex group \(A_{v,l}\) to its actual subgroup of \(Q_l\), and each stable symbol \(t_e\) to \(q_l(p_e)\).
These assignments respect (G5), including the tree relations since \(p_e=1\) on the tree.
They define a homomorphism
\[
 \pi_l:\Gamma_l\longrightarrow I_l\le Q_l,\qquad
 I_l=\pi_l(\Gamma_l),\qquad
                   \pi_l\gamma_l=q_l\phi.                       \tag{G7}
\]
The map \(\pi_l\) is surjective onto the finite three-group \(I_l\) and is injective on each vertex group.
Distinct vertex groups are not being identified inside \(\Gamma_l\) merely because their images intersect in \(Q_l\).
No intersection condition beyond the prescribed graph-of-groups edge maps is used.

### Tail preservation of every finite reduced loop

If \(A\le P\), \(H\le A\) and \(A\cap\overline H^{\,P}=H\), then for every \(a\in A\setminus H\),
\[
                         q_l(a)\notin q_l(H)                    \tag{G8}
\]
for every sufficiently large \(l\).
Otherwise membership at arbitrarily large levels, and the decreasing sequence, imply \(a\in HP_l\) for every \(l\).
But
\(\bigcap_l HP_l=\overline H^{\,P}\): the inclusion from right to left follows because \(HP_l\) is closed and contains \(H\), and the reverse inclusion follows because every neighborhood \(aP_l\) then meets \(H\).
This contradicts relative closedness.
A finite collection of exclusions (G8) holds simultaneously on one common tail.

Represent a nonidentity \(g\in\Gamma\) by a Britton-reduced loop at a fixed base vertex:
\[
                         a_0e_1a_1\cdots e_ka_k .
\]
This is a loop in the path-group description; the maximal-tree presentation represents the same element.
At each adjacent inverse-edge pair, the intervening vertex label is outside the edge image that would permit the corresponding pinch.
There are only finitely many such exclusions.
Condition (G2), (G8), and injectivity of each \(\rho_v\) preserve all of them at every sufficiently large level.
The image loop in the quotient graph then remains Britton-reduced with the same edge sequence.
If \(k>0\), that nonempty reduced edge sequence represents a nonidentity element of \(\Gamma_l\).
If \(k=0\), the label is a nonidentity element of the base vertex group and its image is nonidentity for all sufficiently large \(l\), since \(\rho_v\) is injective and \(\bigcap_l P_l=1\).
Thus
\[
 g\ne1\quad\Longrightarrow\quad
                    \gamma_l(g)\ne1\text{ for all sufficiently large }l.
                                                                    \tag{G9}
\]
In particular every finite set of nonidentity elements survives at one common tail.

The normal-form input is [DW13, v3, Proposition 3.7 and Corollary 3.9](../literature/pdf/DW13--arxiv-v3.pdf#page=23), printed/PDF p. 23, for the path and tree presentations and canonical vertex inclusions, and [Remark 3.13(ii)](../literature/pdf/DW13--arxiv-v3.pdf#page=25), printed/PDF p. 25, for preservation of a nonempty Britton-reduced edge sequence.
The argument above applies this input to all finite reduced loops, rather than only to individual vertex syllables.

### The specified finite-index kernel is free of finite rank

Put \(F_l=\ker\pi_l\).
On the canonical Bass--Serre tree \(T_l\) of \(\Gamma_l\), the vertex stabilizers are the conjugates of the groups \(A_{v,l}\), and the action has no edge inversion.
These facts follow directly from the vertex-coset description in [DW13, v3, Section 3.3](../literature/pdf/DW13--arxiv-v3.pdf#page=26), printed/PDF p. 26.

For \(u\in\Gamma_l\) and \(a\in A_{v,l}\), membership \(uau^{-1}\in F_l\) implies
\(\pi_l(u)\pi_l(a)\pi_l(u)^{-1}=1\).
Injectivity of \(\pi_l|_{A_{v,l}}\) gives \(a=1\).
Thus \(F_l\) acts freely on \(T_l\) without edge inversion.
By [DW13, Corollary 3.20](../literature/pdf/DW13--arxiv-v3.pdf#page=31), it is a free group.

Moreover \([\Gamma_l:F_l]=|I_l|<\infty\), and \(\Gamma_l\backslash T_l=Y\) is finite.
Each \(\Gamma_l\)-orbit splits into at most \(|I_l|\) orbits under \(F_l\), so the graph \(F_l\backslash T_l\) is finite.
The free-action description identifies \(F_l\) with the fundamental group of this quotient graph; a spanning tree leaves finitely many edges giving a finite free basis.
This is also the mechanism in the proof of [DW13, Corollary 3.21](../literature/pdf/DW13--arxiv-v3.pdf#page=31).
It proves finite rank for the particular kernel \(F_l\), not merely the existence of some unrelated finite-index free subgroup.
The group \(\Gamma_l\) itself need not be finite or torsion-free.

### A wreath embedding with a fixed action convention

The following construction is the standard Kaluzhnin--Krasner embedding, with the base coordinate written first.
Choose a section \(s_l:I_l\to\Gamma_l\) of \(\pi_l\), normalized by \(s_l(1)=1\).
For \(g\in\Gamma_l\) and \(q\in I_l\), define
\[
 c_g(q)=s_l(q)\,g\,s_l(q\pi_l(g))^{-1}\in F_l.                   \tag{G10}
\]
Membership in \(F_l\) follows by applying \(\pi_l\) to the three factors.
For any group \(B\), let \(I_l\) act on \(B^{I_l}\), with pointwise multiplication, by
\[
                       (\beta_r f)(q)=f(qr).                  \tag{G11}
\]
This is a left action: \(\beta_r(\beta_s f)(q)=f(qrs)=\beta_{rs}f(q)\).
Use the semidirect-product convention
\[
                  (f,r)(h,s)=(f\,\beta_r(h),rs).
\]
A direct cancellation of the adjacent section factors gives
\[
                       c_{gh}(q)=c_g(q)c_h(q\pi_l(g)).         \tag{G12}
\]
Therefore
\[
          \kappa_l:\Gamma_l\longrightarrow F_l^{I_l}\rtimes I_l,
          \qquad g\longmapsto(c_g,\pi_l(g))                    \tag{G13}
\]
is a homomorphism over \(I_l\).
If its image is the identity, then \(\pi_l(g)=1\) and \(c_g(1)=g\), so it is injective.
No splitting of \(\pi_l\) is assumed.

For source attribution, [Ols15, arXiv:1502.07052v1, Section 1, equations (1)--(2)](https://arxiv.org/html/1502.07052v1#S1) gives the complete wreath embedding using quotient-first coordinates and its own inverse-shift convention.
Equations (G10)--(G13) provide the needed construction and proof in the convention used here.
They are not obtained by mixing that source's product convention with (G11).

### Pullback to the original ambient group

Set
\[
 P'_l=q_l^{-1}(I_l),\qquad
 \widehat\Gamma_l=
 \{(g,p)\in\Gamma_l\times P'_l:\pi_l(g)=q_l(p)\}.                \tag{G14}
\]
The group \(P'_l\) is an open subgroup of \(P\), hence is torsion-free, compact, three-adic analytic and pro-three.
By (G7) there is a whole-group homomorphism
\[
             \Gamma\longrightarrow\widehat\Gamma_l,\qquad
                   x\longmapsto(\gamma_l(x),\phi(x)).          \tag{G15}
\]
The finite-rank free-group construction in [accepted C377 v1](Yin_C_A0377_v1.md#free-groups-of-every-finite-rank-embed-in-a-fixed-three-adic-group) gives an injective homomorphism
\[
                \psi_l:F_l\longrightarrow K=I+3M_2(\mathbb Z_3).
\]
For rank zero this is the unique map from the trivial group.
That accepted input also establishes that \(K\) is torsion-free, compact, three-adic analytic and pro-three.

Let \(P'_l\) act on \(K^{I_l}\) through \(q_l\) and (G11), and put
\[
                         E_l=K^{I_l}\rtimes P'_l.              \tag{G16}
\]
Define
\[
 \widehat\kappa_l:\widehat\Gamma_l\longrightarrow E_l,\qquad
 (g,p)\longmapsto\bigl((\psi_l(c_g(q)))_{q\in I_l},p\bigr).       \tag{G17}
\]
Equation (G12) and the equality \(\pi_l(g)=q_l(p)\) prove multiplicativity with exactly the action in (G16).
Applying \(\psi_l\) coordinatewise respects multiplication and all coordinate permutations.
If the image in (G17) is the identity, then \(p=1\), hence \(\pi_l(g)=1\), and its identity coordinate is \(\psi_l(c_g(1))=\psi_l(g)\).
Injectivity of \(\psi_l\) gives \(g=1\).
Thus (G17) is injective.

The required map is (G15) followed by (G17):
\[
 \eta_l(x)=
 \left(
   \bigl(\psi_l(s_l(q)\gamma_l(x)s_l(q\pi_l\gamma_l(x))^{-1})\bigr)_{q\in I_l},
   \phi(x)
 \right).                                                       \tag{G18}
\]
Every occurrence of \(\psi_l\) has an argument in \(F_l\) by (G10).
Equation (G9) and injectivity of (G17) imply the claimed tail separation.
The second coordinate also detects any \(x\) with \(\phi(x)\ne1\) at every level.
This construction does not require the mixed-word kernel of \(\phi\) to vanish.

### The targets are torsion-free compact analytic pro-three groups

The manifold of \(E_l\) is the finite product \(K^{I_l}\times P'_l\), which is compact.
The action depends only on the finite quotient \(q_l(p)\), so it is locally constant in \(p\); coordinate permutations are analytic.
Multiplication and inversion in the semidirect product are therefore analytic in these product charts.

For \(j\ge1\), put \(K_j=I+3^jM_2(\mathbb Z_3)\).
For \(h\ge l\), we have \(P_h\subset P_l\subset P'_l\), and the coordinate action of \(P_h\) is trivial.
The quotient map
\[
 E_l\longrightarrow
                   (K/K_j)^{I_l}\rtimes(P'_l/P_h)               \tag{G19}
\]
is well defined, with normal kernel \(K_j^{I_l}\rtimes P_h\).
Its quotient is a finite three-group.
These kernels form a neighborhood basis at the identity and have trivial intersection, so \(E_l\) is pro-three.

A finite-order element \((z,p)\in E_l\) projects to a finite-order element of \(P'_l\), hence \(p=1\).
Every coordinate of \(z\) then has finite order in \(K\), hence is the identity.
Thus \(E_l\) is torsion-free.
If \(x\in\Gamma\) had finite order, every \(\eta_l(x)\) would be the identity; tail separation forces \(x=1\).
This proves torsion-freeness of \(\Gamma\) without any assumption that the finite-vertex groups in \(\Gamma_l\) are torsion-free.

### All complex coefficients and regular ranks

By the accepted [JZ19 analytic pro-p input](../audits/literature/JZ19/Yin_U001.md#torsion-free-p-adic-analytic-pro-p-groups), journal Corollary 1.2(4), printed p. 468 / PDF p. 5, the underlying discrete group of each \(E_l\) has complex strong Atiyah.
Its subgroup convention applies to \(\Lambda_l=\eta_l(\Gamma)\), with finite-subgroup least common multiple one on both sides.
Equivalently, subgroup regular-rank inheritance follows by decomposing \(\ell^2(E_l)\) into right cosets of \(\Lambda_l\); the identity-coset trace agrees with the trace for \(\Lambda_l\).
Thus all finite complex matrices over \(\Lambda_l\) have integer regular rank.

The finite quotients (G19) separate the elements of \(\Lambda_l\), so \(\Lambda_l\) is residually finite and sofic.
Indeed every finite set of nonidentity marked words survives in a common finite quotient, whose regular action gives the corresponding exact finite local model.

The group \(\Gamma\) is finitely generated by the union of finite vertex generating sets and the finitely many stable symbols outside the chosen tree.
No finite generation of an edge group is needed for this assertion.
Fix this finite marking and give \(\Lambda_l\) its image marking.
All relations of \(\Gamma\) hold in each \(\Lambda_l\), and tail separation preserves every nonidentity marked word at every sufficiently large level.
Hence \(\Lambda_l\) converges to \(\Gamma\) as a marked group.

[JZ19, Corollary 1.4](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions), journal printed p. 470 / PDF p. 7, applies to this sequence because every \(\Lambda_l\) is sofic.
For a fixed matrix \(M\), choose finite words for the elements in its support and keep every complex coefficient unchanged.
It gives
\[
              \operatorname{rk}_{\Lambda_l}(M_l)
                         \longrightarrow\operatorname{rk}_\Gamma(M). \tag{G20}
\]
Each rank on the left belongs to the fixed finite set
\(\{0,\ldots,\min(m,n)\}\).
A convergent sequence in this finite set is eventually constant, proving (G4) and then (G3).
The left-convolution and source right-regular conventions agree under the inverse-letter transpose comparison already checked in the [accepted v1 rank passage](Yin_C_A0377_v1.md#from-discrete-image-groups-to-all-complex-regular-ranks), with the unnormalized trace unchanged.

These are complex regular ranks of discrete image groups, not ranks of the finite three-adic matrices defining \(K\).
Only group elements are mapped; no scalar embedding \(\mathbb C\to\mathbb Q_3\) is used.
There is no uniform detection level or dimension asserted for all words or all matrices.

## Source and limitation boundary

The normal-form and tree inputs were read directly in the retained [DW13 arXiv v3](../literature/pdf/DW13--arxiv-v3.pdf), revised 16 March 2022: printed/PDF pp. 23, 25--26 and 31, at the exact propositions and corollaries cited above.
The finite-rank conclusion uses the specific kernel of the vertex-injective quotient map, with the free-action and finite-quotient-graph arguments written here.
The source statements and their displayed local proofs were checked for this application; this is not a new audit of all foundations used by the source's Theorem 3.19.

The inspected Ols15 input is only Section 1's extension embedding and injectivity calculation, on printed/PDF pp. 1--2, also available in the linked primary HTML.
The arXiv record identifies the 2015 submission, while the rendered PDF title page prints 23 August 2021; the latter is not treated as a separately verified submission.
The later splitting and metabelian results and the original Kaluzhnin--Krasner paper were not inspected.
The project proof supplies every convention-dependent identity needed here.

The analytic input is the accepted JZ19 source unit at Corollaries 1.2(4) and 1.4, with the same discrete-group, subgroup, arbitrary-complex-coefficient and unnormalized-rank conventions used in C377 v1.
Only the finite-free-group embedding and the stated convention comparison are reused from the accepted project proof; no earlier special-case theorem is presumed to imply this finite-graph extension.

Without the whole map (G1), separate vertex embeddings need not give equal edge kernels in the chosen finite quotients.
Without (G2), the exclusions in a reduced loop need not survive those quotients.
These are limits of the present construction, not asserted necessary conditions for strong Atiyah.
The result does not resolve the [original all-torsion-free-groups contract](../tasks/Yin_T_A0001_v1.md#contract).

## Assessment history

### Decision candidate-compatible-finite-graphs

| Field | Value |
| --- | --- |
| date | 2026-12-02T08:08 |
| status | open |
| reason | The complete finite-graph quotient, reduced-loop separation, specific free kernel, wreath pullback and complex-rank passage are fixed for independent whole-proof review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite connected graphs with the specified whole ambient map and incident relative closedness, torsion-freeness, a tail-separating analytic image sequence and all complex regular ranks. |
| argument | [Argument](#argument) | Equal edge kernels, preservation of every finite reduced loop, the specific finite-rank free kernel, the complete action/cocycle convention, pullback embedding, target structure and marked-rank convergence. |
| dependency | [Accepted analytic-double input](Yin_C_A0377_v1.md#decision-reviewed-analytic-doubles) | Only the proved embedding of every finite-rank free group in K=I+3M2(Z3), the structural properties of K and the exact left/right regular-rank convention comparison. |
| dependency | [JZ19 source unit](../audits/literature/JZ19/Yin_U001.md#jz19-u001) | Journal Corollary 1.2(4) and subgroup conventions for the discrete target and image groups, and Corollary 1.4 for arbitrary complex coefficients through sofic marked groups. |
| support | [Source and limitation boundary](#source-and-limitation-boundary) | Exact DW13 normal-form and free-tree inputs, Ols15 attribution with the required identities supplied here, source-inspection depth and restrictions of the conclusion. |

### Decision reviewed-compatible-finite-graphs

| Field | Value |
| --- | --- |
| date | 2026-12-02T08:21 |
| status | proved |
| reason | Independent whole-proof inspection verifies the finite quotient graphs, all reduced-loop tails, the specific finite-rank free kernels, wreath pullbacks and complete complex regular-rank conclusions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All specified compatible finite graphs, each incidence condition, torsion-freeness, analytic tail separation and all finite complex matrix ranks. |
| argument | [Argument](#argument) | Whole quotient, normal-form, tree-kernel, cocycle, pullback, analytic-target and marked-rank argument. |
| dependency | [Accepted v1 input](Yin_C_A0377_v1.md#decision-reviewed-analytic-doubles) | Only the finite-rank free-group embedding, properties of K and left/right regular-rank convention comparison. |
| dependency | [JZ19 source unit](../audits/literature/JZ19/Yin_U001.md#jz19-u001) | Exact journal Corollaries 1.2(4) and 1.4 with the discrete-group, subgroup, arbitrary-complex and unnormalized-rank conventions. |
| support | [Source and limitation boundary](#source-and-limitation-boundary) | Exact DW13 inputs, Ols15 attribution with directly checked conventions, accepted source depth and limits of the theorem. |
| review | [Independent finite-graph finding](../audits/reviews/Yin_R_A0304_v4.md#finite-graph-finding) | Entire statement and proof, all declared inputs and their actual scopes, including the original all-group contract boundary. |

## Current assessment

[Selected decision](#decision-reviewed-compatible-finite-graphs)
