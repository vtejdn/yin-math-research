---
author: Yin
---

# Existing complex Atiyah coverage for the congruence vertices

Date: 2026-12-02.
This source-applicability finding was prepared and self-checked for Yin by the assigned research agent.
The [independent applicability review](../audits/reviews/Yin_R_A0293_v1.md#congruence-vertex-source-applicability) checks the complete local mathematical application and its stated limits; it does not re-audit the external theorems or the historical literature search.

## Question and scope

The question is whether the matrices over \(\mathbb C\Gamma(6)\) retained at the endpoint in [C170 v4](../claims/Yin_C_A0170_v4.md#statement) have an unresolved integrality problem.
They do not: the needed vertex theorem is an application of an already retained source.
This is a source-applicability correction to the research allocation, not a new Atiyah theorem or a conclusion about the cyclic double.
The [original synthesis](Yin_L_A0001_v1.md#known-positive-results) already lists the relevant class.

Let
\[
 V=\Gamma(3)=\ker(\mathrm{SL}_3(\mathbb Z)\to\mathrm{SL}_3(\mathbb F_3)),
 \qquad N=\Gamma(6)\le V,
 \qquad G=V_1*_{\langle b\rangle}V_2,
 \quad b=I+3E_{12}.
\]
The statements below concern every finite rectangular matrix over \(\mathbb CV\) or \(\mathbb CN\), with arbitrary complex coefficients and the unnormalized matrix trace.
They use no assumption that the coefficient field is algebraic, no finite-index ascent, and no proposed rank continuity at a singular endpoint.

## Exact source input

The journal edition of JZ19, Corollary 1.2(4), printed p. 468 / PDF p. 5, gives complex-coefficient strong Atiyah for torsion-free \(p\)-adic analytic pro-\(p\) groups.
The [source supplement](../audits/literature/JZ19/Yin_U001.md#torsion-free-p-adic-analytic-pro-p-groups) fixes the discrete-group and subgroup conventions needed here.
The input is accepted at that statement scope, with the existing JZ19 audit's proof limits; the cited FL06 foundation has not been re-audited here.

## The containing pro-three group

Use the larger ambient group
\[
 K=I+3M_3(\mathbb Z_3)\subset\mathrm{GL}_3(\mathbb Z_3),
 \qquad K_r=I+3^rM_3(\mathbb Z_3)\quad(r\ge1).
\]
The determinant of each such matrix is congruent to one modulo three, so it is invertible over \(\mathbb Z_3\).
Matrix multiplication and inversion make \(K\) a group.
It is a compact open subset of \(\mathrm{GL}_3(\mathbb Q_3)\), with the nine matrix entries as analytic coordinates; multiplication is polynomial and inversion is analytic there.
Thus \(K\) is a three-adic analytic group.

The map
\[
 K_r/K_{r+1}\longrightarrow (M_3(\mathbb F_3),+),
 \qquad I+3^rA\longmapsto A\pmod3,
\]
is an isomorphism: the product correction \(3^{2r}AB\) vanishes modulo \(3^{r+1}\), and every residue matrix occurs.
Each \(K_r\) is normal in \(K\), and entrywise completeness identifies \(K\) with \(\varprojlim_r K/K_r\).
The successive quotients show that every finite quotient in this presentation is a three-group, so \(K\) is pro-three.

To check torsion-freeness directly, write a nonidentity element as
\[
 x=I+3^rA,\qquad r\ge1,\qquad A\not\equiv0\pmod3.
\]
Here \(r\) is the minimum three-adic valuation of the entries of \(x-I\).
The exact identity
\[
 x^3=I+3^{r+1}\bigl(A+3^rA^2+3^{2r-1}A^3\bigr)
\]
shows that the minimum valuation of the entries of \(x^3-I\) is exactly \(r+1\), because the bracket is \(A\) modulo three.
For every positive integer \(l\) prime to three, the binomial expansion gives \(x^l=I+3^rA_l\) with \(A_l\equiv lA\not\equiv0\pmod3\).
Writing any positive integer as \(3^kl\), repeated cubing gives a finite valuation \(r+k\) for \(x^{3^kl}-I\).
No positive power of \(x\) is the identity.
Consequently \(K\) is torsion-free.

The entrywise injection \(\mathbb Z\hookrightarrow\mathbb Z_3\) embeds \(V\) into \(K\), since its matrices are the identity modulo three.
It also embeds \(N\), which is a subgroup of \(V\).
No assertion that \(V\) is closed, discrete in the three-adic topology, or equal to \(K\) is required.
No density, uniformity, dimension-eight special-linear chart or strong-approximation theorem is required.

## Consequences in the actual regular representation

Apply the cited corollary to the underlying discrete group of \(K\).
For any finitely supported matrix over \(\mathbb CV\), compute its rank inside the finitely generated subgroup containing its support, as in the source convention.
The same subgroup and matrix compute its rank in \(V\) and in \(K\).
All groups are torsion-free, so the common least common multiple of finite-subgroup orders is one.
Hence
\[
 SA_{\mathbb C}(V),\qquad SA_{\mathbb C}(N).
\]
The source's right-multiplication convention gives the same assertion as the Task's left-convolution convention: basis inversion interchanges the left and right regular actions, with the inverse-letter transpose of a finite matrix, preserving the unnormalized trace and finite-support coefficient class.

By the [established strong-Atiyah/division-closure interface](Yin_L_A0001_v1.md#formulation-and-algebraic-interface), the actual division closures \(D_V\subset U(V)\) and \(D_N\subset U(N)\) are division rings.
This identifies their actual analytic ranks; it is stronger than an abstract embedding of their group algebras in a separate division ring.
Every nonzero scalar in either group algebra is an actual affiliated unit.

Subgroup induction preserves these ranks inside the double \(G\): left convolution on each right coset \(Nt\) is a copy of the operator over \(N\), and the canonical trace is evaluated in the identity coset.
For every \(X\in M_n(\mathbb CN)\), therefore,
\[
 \dim_G\ker X=\dim_N\ker X\in\{0,1,\ldots,n\}.
\]
The identity in C170 v4 then gives
\[
 \operatorname{rk}_G M_X(0)=n+\operatorname{rk}_N X\in\{n,n+1,\ldots,2n\}.
\]
The exact value may still require calculating \(X\), and punctured invertibility does not determine it.
Nevertheless its integrality is already known for this entire endpoint family.
The earlier diagonal-kernel identity and small-singular-value lower bound remain valid as stated.
They show failure of endpoint rank preservation, not a remaining integrality test on a new unknown vertex group.

## Remaining double obstruction

The conclusion for \(V\) does not identify the division closure of \(\mathbb CG\) as a division ring.
The natural map sending both copies of \(V\) identically into \(K\) is not an embedding of the amalgam: for \(a=I+9E_{13}\notin\langle b\rangle\), the reduced word \(a_1a_2^{-1}\) is nonidentity in \(G\), but this map kills it.
The source theorem cannot be applied to \(G\) through that map.
No other faithful realization of \(G\) in a covered group is supplied here.

The [C370 v4 conditional localization argument](../claims/Yin_C_A0370_v4.md#consequence-for-the-research-route) separates three inputs: vertex division, vertex universal-localization identifications, and a compatible actual global division/localization identification.
Only the first is supplied by the application above.
Strong Atiyah identifies the actual vertex division closure as a division ring; it does not by itself prove injectivity of the abstract universal localization map at all analytically invertible matrices.
In particular, this application supplies neither the global comparison nor the desired first self-Tor vanishing in the cyclic-edge route.
The separate [infinite-edge obligation](Yin_L_A0001_v1.md#infinite-edge-probe) remains in force.

The later [analytic-double theorem](../claims/Yin_C_A0377_v1.md#decision-reviewed-analytic-doubles), independently checked in [R304](../audits/reviews/Yin_R_A0304_v1.md#whole-proof-finding), supplies the missing whole-group integrality by a separate finite-coset construction.
Its conclusion and the standard torsion-free division-closure interface give the actual global division property.
This does not enlarge the vertex-source argument above or supply its missing universal-localization identifications.
Repeating a construction whose only retained unknown matrix lies entirely in \(\mathbb CN\) supplies no further integrality coverage; the entire selected double is now covered by that separate theorem.

## Literature-search boundary

On 2026-12-02, local searches for three-adic analytic, Iwasawa, Harris and congruence coverage led back to the existing JZ19 synthesis and retained journal edition.
The relevant journal statement and rank conventions were read directly, and the elementary embedding and torsion check above complete their application.
No full-proof audit of the newly identified underlying literature is claimed.

The published BLLS14 original was also inspected at Theorem 1.1, Definition 1.2, Theorem 2.1 and the final rank identity on printed pp. 312--315 and 320 / PDF pp. 2--5 and 10.
It treats ordinary rational and characteristic-\(p\) tower ranks through completed group algebras and gives a quantitative convergence theorem.
Those statements alone are not substituted for complex-coefficient rank comparison.
FL06 was identified from JZ19's introductory attribution and bibliography on printed pp. 468 and 536; its original proof was not inspected.
Both confirmed works were added to the shared bibliography.
The present application stops at the stronger direct complex-coefficient corollary already available in JZ19, rather than duplicating a coefficient-change argument.
