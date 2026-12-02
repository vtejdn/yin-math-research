---
author: Yin
---
# Soficity, abstract division, and a covered subgroup in the scaling HNN extension

<a id="scope"></a>
## New coverage and retained boundary

Keep the actual group and elements of [L88 v1](Yin_L_A0088_v1.md):
\[
 V:=\Gamma(3)\le\mathrm{SL}_3(\mathbb Z),\qquad
 b:=I+3E_{12},\qquad c:=I+3E_{13},
\]
\[
 G_{\mathrm{sc}}:=\langle V,t\mid t^{-1}bt=b^2\rangle,\qquad
 r:=tbt^{-1},\qquad w:=[r,c].
                                                               \tag{1}
\]
The commutator convention is \([x,y]:=xyx^{-1}y^{-1}\).
The [independent v1 finding](../audits/reviews/Yin_R_A0313_v1.md#separation-obstruction-finding) supports its torsion-freeness, \(w\ne1\), and the fact that every homomorphism to a residually finite group kills \(w\).
Those fixed proofs and their review are not changed here.

This 2 December 2026 investigation adds three positive conclusions.

- \(G_{\mathrm{sc}}\) is sofic.
- There is an injective homomorphism from \(\mathbb C[G_{\mathrm{sc}}]\) to an abstract division ring; hence \(\mathbb C[G_{\mathrm{sc}}]\) has no nonzero zero divisors.
- The actual subgroup
  \[
                 K:=\langle r,c\rangle
                   \cong\langle r,c\mid[r^2,c]=1\rangle
                   \cong F_2\rtimes\mathbb Z                 \tag{2}
  \]
  has complex strong Atiyah, with the cyclic generator swapping the two free generators.
  Every finite complex matrix supported in \(K\) consequently has integer canonical regular rank, also when evaluated inside \(G_{\mathrm{sc}}\).

The second conclusion verifies the [A0002 assertion](../tasks/Yin_T_A0002_v1.md#contract) for this particular group.
It does not identify the abstract division ring with the actual division closure
\[
             \mathcal D_{G_{\mathrm{sc}}}
                 :=\operatorname{Div}_{U(G_{\mathrm{sc}})}
                                   (\mathbb C[G_{\mathrm{sc}}]).
\]
Complex strong Atiyah for the whole \(G_{\mathrm{sc}}\), and the relevant actual-closure conclusions of A0003, are not established by these inputs.
The original universal Task contracts remain open.

The source applications and subgroup proof below were developed and self-checked for Yin.
The complete additions were independently checked in [R313 v2](../audits/reviews/Yin_R_A0313_v2.md#positive-comparison-finding).
The v1 review concerns its separation obstruction and is not extended to this new coverage.

<a id="source-inputs"></a>
## Exact inputs and inspection depth

The [congruence-vertex result](Yin_L_A0001_v2.md#consequences-in-the-actual-regular-representation), with its [independent applicability review](../audits/reviews/Yin_R_A0293_v1.md#congruence-vertex-source-applicability), gives complex strong Atiyah for \(V\).
Its actual embedding in \(I+3M_3(\mathbb Z_3)\), the JZ19 source statement, and the subgroup rank convention are already retained there.
This is the only arithmetic vertex premise needed for the new abstract embedding.

[CD11, Corollary 3.6](../audits/literature/CD11/Yin_U001.md#hnn-soficity), printed p. 114 / PDF p. 14 of its journal edition, gives soficity for an HNN extension of a sofic base over a monotileably amenable subgroup with an injective edge homomorphism.
Its source relation is \(t^{-1}ht=\theta(h)\).
The exact corollary and its proof were read in the original for this application.
The [source unit](../audits/literature/CD11/Yin_U001.md#cd11-u001) retains the selected proof inspection, the local endpoint-index correction, and the external amalgamation and amenable-extension limits.

[FSP26, Corollary 3.12](../audits/literature/FSP26/Yin_U001.md#fsp26-u001), printed p. 171 / PDF p. 19 of the published 41-page edition, supplies an abstract division-ring embedding for the fundamental group algebra of a graph with torsion-free strong-Atiyah vertex groups.
Take \(k=\mathbb C\).
The original corollary, its proof, Definition 3.6, Proposition 3.9 and Theorem 3.10 were read, with the necessary Linnell and fixed-ambient division-closure definitions.
The [source inspection](../audits/literature/FSP26/Yin_U001.md#normal-form-and-semifir-chain) distinguishes this accepted published theorem from a full audit of its Cohn/Bergman foundations and the source's abbreviated HNN induction.

[Sch00, Corollary 3.2](../audits/literature/Sch00/Yin_U001.md#normal-torsion-free-elementary-amenable-extensions), in the corrected arXiv v4 on printed/PDF p. 8, preserves strong Atiyah for a genuine normal torsion-free kernel with torsion-free elementary amenable quotient.
Its coefficient field must be closed under complex conjugation, which permits \(\mathbb C\).
The original coefficient convention on p. 2 and the corollary on p. 8 were read.
The [source unit](../audits/literature/Sch00/Yin_U001.md#correction-and-application-boundaries) retains the corrected normal-extension scope and the actual proof-inspection limits.

These established external results are accepted at the indicated hypotheses.
This is not a new independent full-source audit.
The normal forms used below are the same arbitrary-group amalgam and HNN interfaces already adopted in v1.

<a id="soficity"></a>
## Soficity of the whole HNN group

The reductions of \(V\) modulo \(3^n\) have finite image and separate its actual integer matrices.
For any finite set of nonidentity vertex elements, choose one \(n\) large enough to keep all their images nonidentity.
The regular action of that finite quotient is multiplicative everywhere and separates the chosen finite set.
These actions give the sofic premise for \(V\).

The subgroup \(\langle b\rangle\) is infinite cyclic, since
\[
                         b^m=I+3mE_{12}.
\]
It is monotileably amenable: the integer intervals \(\{0,\ldots,N-1\}\) tile \(\mathbb Z\) by translations in \(N\mathbb Z\), and their relative boundary under each fixed finite set of translations tends to zero as \(N\) increases.
The map
\[
          \theta:\langle b\rangle\longrightarrow V,\qquad
                             b^m\longmapsto b^{2m}
\]
is injective.
Its HNN relation is exactly (1).
CD11 Corollary 3.6 therefore proves that \(G_{\mathrm{sc}}\) is sofic.

This does not contradict the nontrivial finite residual proved in v1.
Sofic approximations are approximately multiplicative finite permutation models, not necessarily homomorphisms from the whole group to finite targets.
No residually finite image separation or integer-rank approximating groups are supplied by this application.

<a id="abstract-division"></a>
## The original complex group algebra embeds in an abstract division ring

View (1) as the fundamental group of a graph with one vertex \(V\) and one loop edge \(\mathbb Z\).
The two edge maps send its abstract generator to \(b\) and \(b^2\).
They are injective, the vertex is torsion-free, and \(V\) has complex strong Atiyah by the retained vertex result.
These are exactly the relevant hypotheses of FSP26 Corollary 3.12.
Consequently
\[
                      \mathbb C[G_{\mathrm{sc}}]\hookrightarrow E
                                                               \tag{3}
\]
for a division ring \(E\).
If \(AB=0\) in the original group algebra and \(A\ne0\), its image in \(E\) is invertible, so the image of \(B\) is zero.
Injectivity gives \(B=0\).
Thus the conclusion concerns all finite complex factors in this actual group algebra.

The algebraic compatibility underlying the corollary differs from the failed topological incidence condition of v1.
In the vertex division ring \(D(V)\), the two cyclic edge closures are the commutative fields
\[
                              \mathbb C(b),\qquad\mathbb C(b^2).
\]
The element \(b\) has infinite order, so its Laurent group algebra has no polynomial relation, and these fields are the division closures of the respective Laurent subalgebras.
As division rings over the same abstract edge algebra \(\mathbb C[u,u^{-1}]\), they are identified by sending the first copy of \(b\) to the second copy of \(b^2\).
The vertex Linnell property gives the required left-linear independence of the actual right coset transversals over each edge field.
This is the \(D\)-compatibility used by FSP26.
It does not require either cyclic subgroup to be relatively closed in a pro-prime topology, and the proper inclusion \(\langle b^2\rangle<\langle b\rangle\) causes no failure of this abstract edge-field isomorphism.

The corollary's normal-form and semifir construction produces (3).
It does not give a homomorphism identifying \(E\) with \(\mathcal D_{G_{\mathrm{sc}}}\) inside the actual affiliated algebra.
In particular the integer ranks computed over \(E\) are not identified here with canonical von Neumann regular ranks.
Soficity adds no such equality in either cited conclusion.
Absence of nonzero finitely supported annihilators alone does not determine the Hilbert-space kernel dimension of a nonzero convolution operator.
Thus (3) settles this group's scalar zero-divisor assertion while leaving the whole-group canonical-rank question separate.

<a id="actual-small-subgroup"></a>
## The actual subgroup generated by the residual-word labels

The matrix entries give
\[
 b^m c^n=I+3mE_{12}+3nE_{13}\quad(m,n\in\mathbb Z).
\]
Therefore \(A:=\langle b,c\rangle\) is the embedded free abelian group of rank two.
The HNN relation implies
\[
                        r^2=t b^2t^{-1}=b.                  \tag{4}
\]
In particular \(r\) has infinite order.

Consider the abstract amalgam
\[
       B:=\langle b,c\mid[b,c]=1\rangle
                *_{\langle b\rangle=\langle s^2\rangle}
                  \langle s\rangle.                         \tag{5}
\]
The canonical map \(B\to G_{\mathrm{sc}}\) sends the first factor to the actual \(A\) and \(s\) to \(r\).
It is well-defined by (4), with image \(K=\langle r,c\rangle\).

To prove injectivity, take an amalgam-reduced word that uses both factors.
Its nonedge powers of \(s\) are \(s^{2q+1}\), and its intervening nonedge \(A\)-letters have the form \(b^m c^n\) with \(n\ne0\).
Replace each such power by
\[
                      r^{2q+1}=t b^{2q+1}t^{-1}.             \tag{6}
\]
Within each block, the subword \(t b^{2q+1}t^{-1}\) cannot pinch: the odd power is outside \(\langle b^2\rangle\).
Between two such blocks, the subword \(t^{-1}(b^mc^n)t\) cannot pinch: the \(13\)-entry shows that \(b^mc^n\notin\langle b\rangle\) when \(n\ne0\).
Endpoint factors introduce no additional opposite-sign stable-letter pair.
The resulting HNN word has positive stable-letter length and is Britton-reduced, hence nonidentity.
A nontrivial word lying in one factor remains nontrivial by the vertex embedding or the infinite order of \(r\).
Thus the map (5) is injective.

Eliminating \(b\) from the presentation of (5) by \(b=s^2\), and renaming \(s\) as \(r\), now gives the actual subgroup identification
\[
                        K\cong\langle r,c\mid[r^2,c]=1\rangle.
                                                               \tag{7}
\]
It is not a quotient description inferred from one visible relation.

<a id="free-by-cyclic"></a>
## Explicit free-by-cyclic identification

Let \(F:=F(u,v)\) be the free group of rank two and let \(\alpha\) interchange \(u,v\).
Form
\[
 J:=F\rtimes_\alpha\langle q\rangle,\qquad
        quq^{-1}=v,\qquad qvq^{-1}=u,\qquad\langle q\rangle\cong\mathbb Z.
\]
There are mutually inverse homomorphisms
\[
 K\longrightarrow J,\qquad r\longmapsto q,\quad c\longmapsto u,
\]
\[
 J\longrightarrow K,\qquad
 q\longmapsto r,\quad u\longmapsto c,\quad v\longmapsto rcr^{-1}.
                                                               \tag{8}
\]
For the first map, \(\alpha^2=\mathrm{id}\) gives \([q^2,u]=1\), so (7) is respected.
For the second, the first conjugation relation is its definition, and the second maps to
\(r^2cr^{-2}=c\), which is exactly (7).
The composites fix \(r,c\) in one direction and \(q,u,v\) in the other.
This proves (8) and the last isomorphism in (2).

The quotient is the infinite cyclic group generated by \(q\), not the group of order two.
Only its action on the free kernel has order two.
The exponent map \(J\to\mathbb Z\), \(q\mapsto1,u,v\mapsto0\), has the genuine normal kernel \(F(u,v)\).
Under (8) the residual word has the explicit free-kernel value
\[
                              w=[r,c]\longmapsto vu^{-1}\ne1.
                                                               \tag{9}
\]

<a id="small-subgroup-ranks"></a>
## Canonical regular-rank coverage for all matrices over this subgroup

The free kernel \(F_2\) has complex strong Atiyah.
For a precise retained input, the [free-group construction in C377 v5](../claims/Yin_C_A0377_v5.md#every-finite-rank-free-group-embeds-in-this-congruence-group) embeds every finite-rank free group in a torsion-free analytic pro-prime group, and its [JZ19 interface](../audits/literature/JZ19/Yin_U001.md#torsion-free-p-adic-analytic-pro-p-groups) supplies arbitrary complex coefficients and subgroup inheritance.
The present use requires only the rank-two free group.

Apply Sch00 Corollary 3.2 to the exact normal extension
\[
                           1\longrightarrow F_2
                             \longrightarrow K
                             \longrightarrow\mathbb Z
                             \longrightarrow1.
\]
Its kernel is torsion-free and has complex strong Atiyah.
Its quotient is torsion-free elementary amenable, and the coefficient field \(\mathbb C\) is closed under conjugation.
Therefore \(K\) has complex strong Atiyah.
This is a genuine normal-extension application; no nonnormal amenable coset space or unsupported finite-index ascent is being used.

For every \(M\in M_{m,n}(\mathbb C[K])\), the subgroup and ambient canonical kernel dimensions agree:
\[
       (\operatorname{Tr}_n\otimes\tau_{G_{\mathrm{sc}}})(p_{\ker M})
       =(\operatorname{Tr}_n\otimes\tau_K)(p_{\ker M})
                           \in\{0,\ldots,n\}.                \tag{10}
\]
Indeed left convolution by \(K\) preserves each right coset \(Kx\).
On its Hilbert space it is a copy of the operator on \(\ell^2(K)\).
The kernel projection is the direct sum of those copies, and the canonical diagonal coefficient is evaluated in the identity coset.
The matrix trace is the sum of those \(n\) diagonal coefficients, without normalization by \(n\).
The regular rank, equal to \(n\) minus this dimension, is therefore an integer too.

This covers every finite matrix whose entries are arbitrary finite complex sums of words in \(r,c\), including all finite matrices built only from \(w=[r,c]\).
It does not require a finite quotient of \(K\) to extend to a homomorphism from the whole \(G_{\mathrm{sc}}\).
Thus the finite-residual behavior of \(w\) in the larger group is compatible with complete canonical-rank integrality on the subgroup it helps generate.

<a id="research-consequence"></a>
## Consequence for the three tasks

The scaling HNN group remains a valid obstruction to whole-group separating maps into residually finite targets.
Its nontrivial word \(w\) demonstrates that methodological limitation.
It is not an available zero-divisor counterexample: FSP26 already supplies an abstract division-ring embedding of its whole complex group algebra.
Nor can a matrix over the two-generator subgroup \(K\) furnish a noninteger canonical rank.

Both the original arithmetic vertex \(V\) and the actual subgroup \(K\) have complete complex canonical-rank coverage.
Any remaining matrix proposed for the A0001 question in this HNN group must use support not confined to either of those subgroups.
That necessary condition is not evidence that such a matrix has noninteger rank.
Soficity supplies an additional approximation class, but no integer-rank approximants or equality of the abstract division rank and the canonical regular rank have been proved here.

The remaining whole-group issue is precisely the canonical rank or actual affiliated-closure comparison.
The new source applications settle this group's A0002 assertion and remove the \(r,c,w\)-only family from A0001 counterexample testing.
They do not resolve A0001 or A0003 for the whole HNN group, and do not resolve any of the three universal Task contracts.
