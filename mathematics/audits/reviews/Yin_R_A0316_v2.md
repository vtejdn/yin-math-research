---
author: Yin
---

# Independent review of subgroup intersections and evaluation of graph rings

## Separable graph kernel finding

At 2026-12-12T21:36 UTC I independently reviewed for Yin the [working-tree candidate dated 2026-12-12T21:33](../../claims/Yin_C_A0382_v9.md#decision-separable-graph-kernel).
I received the fixed mathematical input, the task scope and the review assignment in a separate context.
I took no part in development or repair and consulted no draft, development discussion or author defense.
I formed my first findings from the statement, proof and necessary mathematical inputs before consulting prior project reviews.
I then checked the cited findings for the unchanged inputs at the scopes below.

The complete [argument](../../claims/Yin_C_A0382_v9.md#argument) establishes the [statement](../../claims/Yin_C_A0382_v9.md#statement), including both proofs of multiplication injectivity at their respective scopes, both graph presentations and every nonzero signed pair of exponents.
I found no unresolved mathematical dependency.

### Intersections and the two multiplication arguments

I checked the application of [LL18, Theorem 2.3(3)](../../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) at the complex torsion-free specialization covered by [R172 v3](Yin_R_A0172_v3.md#locally-indicable-quotients).
With the unnormalized matrix trace, rank and nullity add to the number of input columns.
The resulting division ring is inside the actual affiliated algebra.
On right cosets the [subgroup inclusion](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) repeats the same regular action, so it preserves spectral projections, meets, adjoints and traces and reflects units.
Thus \(D_C\subseteq D_A\), and every nonzero element of \(D_A\cap U_C\) has the same inverse in both rings.
Adjoint stability follows since inversion commutes with taking adjoints and the original group algebras are stable.
In particular \(D_L\) is a division ring for every \(L\le A\) by reflection and inverse closure.

I reused the [independent review of C399 v1](Yin_R_A0341_v1.md#whole-finding) for the maximizers, agreement, finite-index transfer and general graph theorem.
For finite-index \(L\), the kernel \(N\) of the action on \(A/L\) is normal of finite index and \(L\cap N=N\).
The transfer therefore starts with identity agreement in \(N\).
This use requires the assumed division property of \(D_A\).

Fix a projection \(p\) of size \(n\) over \(M_C\).
Away from crossings of the \(n+1\) lines for \(D_A\), one dimension wins on an open interval.
The intercept in that dimension is attained by a unique projection \(W\), so \(W\) wins throughout the interval.
For each \(i\), the same \(p\) lies over \(M_{L_i}\), and agreement with \(D_{L_i}\) at just one point of this interval puts \(W\) over \(D_{L_i}\).
The point may depend on \(i\).
The Fourier vector of each bounded entry is therefore supported on \(\bigcap_iL_i=C\), even for an uncountable family.
The subgroup expectation fixes the entry because the identity vector separates \(M_A\).
Now \(W\) is admissible over \(E_A(C)\), and uniqueness in the larger class gives (1).
For an empty family \(E_A(A)=D_A\).

The support implication in C399 applies to this very pair of rings.
For \(Xy=0\) as in the proof, the matrix kernel projection \(\pi\) is over the division ring by matrix regularity.
Faithfulness and bimodularity make \(s(\mathbb E_C(I-\pi))\) the least subgroup projection above \(I-\pi\).
Its complement \(q\) belongs to \(M_n(E_A(C))\).
Multiplying \(Xy=0\) on the right by the relative inverse of the affiliated column gives \(X\operatorname{lp}(y)=0\), so \(\operatorname{lp}(y)\le q\le\pi\).
Inserting \(qy=y\) in the second tensor factor and moving each \(q_{ij}\) to the right of \(x_i\) gives the coefficients of \(Xq=0\).
This checks the [calculation in C399 v2](../../claims/Yin_C_A0399_v2.md#consequences-for-all-subgroups) directly over the larger balancing ring, with no restriction on the group class from that version.

For the alternative proof, a left basis of the span of the second factors gives unique first coefficients after balancing, so a nonzero tensor leaves a nonzero coefficient.
A one-term relation is impossible since that coefficient is a unit.
In a shortest relation normalized by \(d_1=1\), use the [left coset matrices](../../claims/Yin_C_A0382_v2.md#finite-index-descent-does-not-require-normality) checked in [R322](Yin_R_A0322_v1.md#whole-finding).
For every finite-index \(L\) containing \(C\), the identity column of each \(u_i\) has only its first entry.
Each lower row of the product column is a relation over \(D_L\subseteq D_A\) on a shorter independent sublist, so all those coefficients vanish.
Subtracting the first diagonal block of \(d_i\) as an element of \(D_L\) now gives an affiliated operator with zero first column.
Its kernel projection fixes the identity vector and hence is the identity by separation.
Thus \(d_i\in D_L\) for each such \(L\), including nonnormal ones.
Under separability the bounded transform \(z_i=d_i(1+d_i^*d_i)^{-1/2}\) belongs to \(M_C\) by Fourier support.
Since \(I-z_i^*z_i=(1+d_i^*d_i)^{-1}\) has full support, \(d_i=z_i(I-z_i^*z_i)^{-1/2}\) belongs to \(U_C\).
All first coefficients are now in \(E_A(C)\), contradicting left independence.

### The two evaluations

For \(C\le L\le A\) with \(L\) of finite index, intersecting \(D_A\cap U_L=D_L\) with \(U_C\) gives \(E_A(C)=D_L\cap U_C\).
An isomorphism of the two indicated finite-index groups intertwines regular representations and transports both sides of this last intersection, proving the sufficient condition for (3).

For the general graph only (1) at each incidence and (3) are required in addition to the group hypotheses.
Conjugation by \(t_e\) from incidence 2 to incidence 1 realizes the inverse of (3).
The rings are adjoint-stable division rings containing the respective canonical closures.
The [general criterion](../../claims/Yin_C_A0399_v1.md#the-condition-on-a-single-incidence) therefore gives agreement for the vertices and edges, integral ranks and the stated intersections in the global division ring.
This ring equals \(D_G\) since all generators lie there and their ring contains \(\mathbb CG\).
The graph argument covers arbitrary cardinalities by including finite expressions and the connecting tree paths in a finite subgraph.
A double and a centralizing HNN extension with separable incidence satisfy (3) by the identical coefficient choices.
A nontrivial element of finite order would give a zero product with its cyclic sum after subtracting the identity from that element.
The embedding of \(\mathbb CG\) in \(D_G\) excludes this and gives the domain assertion.

For a finite marking, the [C131 criterion](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) has the independently checked scope in [R172 v2](Yin_R_A0172_v2.md#whole-finding).
The equation with \(sP_e b-aP_e t\) and existential witnesses for the same affiliated input detects the regular closure.
Each scalar kernel projection in the division ring is zero or the identity, so this closure is \(D_G\).
The equivalence holds for each marking and includes unbounded inputs.

The regular closure of the evaluated generators equals their division closure because the latter is a division ring closed under adjoints and the former contains every required inverse.
Thus the expected supports in C399 give (H) on every matrix projection over this closure.
I checked the [C398 conclusions](../../claims/Yin_C_A0398_v1.md#conclusions) against [R340](Yin_R_A0340_v1.md#whole-finding).
They give injectivity, the rectangular inner ranks, localization at all full square matrices, projective factorizations, both Grothendieck group surjections and the stated Tor vanishing for \(S_E\).
These apply without first assuming (H) for \(S_0\) at its smaller edge rings.

Write \(J\) for the ideal generated by (4).
The vertex and letter images in \(S_0/J\) satisfy every relation of \(S_E\).
Conversely the original generators in \(S_E\) satisfy the relations of \(S_0\) and kill \(J\).
The induced maps are inverse on all generators, including the inverse letters.
Since \(\Phi_E\) is injective, \(\ker\Phi_0=J\).
Entrywise passage to this quotient followed by \(\Phi_E\) gives exactly the rank formula for every rectangular matrix.

### One edge inside the entire graph

In (8), the equality \(a_1t_e=t_ea_2\) is precisely the required balance.
The left independence of the \(y_i\) persists inside \(D_G\) since the second vertex embeds there.
The second copy contains the complex scalars, so its left-linear automorphisms of \(D_G\) are complex linear.
The representations are ordinary unital ring maps and need no adjoint condition.
For a nontree edge, \(\ell_{t_e}U\) is invertible and \(\ell_{a_1}\ell_{t_e}U=\ell_{t_e}U\ell_{a_2}\) by left linearity over the second copy of \(B_e\).
Every other relation stays fixed, also for a loop.

For a tree edge the two components concern the spanning tree alone.
On another tree edge the two vertex maps use the same conjugation.
On any nontree edge \(f\) from incidence \(i\) to \(j\), the two sides become \(U_i\ell_{a_1t_f}U_j^{-1}\) and \(U_i\ell_{t_fa_2}U_j^{-1}\).
This includes letters crossing the cut in either direction.
On \(e\), left multiplication by the common copy of \(B_e\) commutes with \(U\) by its left linearity.
Thus the representations exist simultaneously on all generators, even in an infinite graph.

If the element in (8) vanished, its image would vanish on \(1\) in the first case and on \(U(1)\) in the second for every \(U\).
Both evaluations give \(\sum_i x_it_eU(y_i)\).
Multiplying the first basis vector \(y_1\) by two and fixing the rest of an extended left basis changes this value by the nonzero product \(x_1t_ey_1\).
This proves (8) for either coefficient choice independently of injectivity of \(\Phi_0\).

Consequently (5) has exactly the kernel of the quotient imposing the additional \(E_e\)-balances.
For a strict enlargement, \(1,a_2\) are left independent over the second copy of \(F_e\) whenever \(a\in E_e\setminus F_e\).
Thus \(a_1\otimes1-1\otimes a_2\) is nonzero over \(F_e\) and vanishes over \(E_e\).
Its image in \(S_0\) is nonzero by (8), hence has inner rank one as a scalar, but evaluates to zero.
This defeats each of the four tests even at the specified small sizes.
When all edge rings agree the presentations coincide and every test and the localization assertion follow from \(S_E\), including the graph with no edges.

### Scaling and source limits

I checked the [arithmetic input](../../ledger/Yin_L_A0001_v2.md#exact-source-input) and [JZ19, Corollary 1.2(4)](../literature/JZ19/Yin_U001.md#torsion-free-p-adic-analytic-pro-p-groups) with [R293](Yin_R_A0293_v1.md#congruence-vertex-source-applicability).
The embedding of \(V\) in \(I+3M_3(\mathbb Z_3)\) uses the discrete rank of a torsion-free analytic pro-three group.
The successive congruence quotients are elementary abelian and cubing increases the minimum valuation of the deviation from the identity by exactly one, while prime-to-three powers preserve it.
Restriction preserves the finite matrix traces and the finite-subgroup bound one.

Since \(E_{12}^2=0\), the powers of \(b^j\) have exactly the stated entries for all signed \(j\ne0\).
The inverse images of their images under the finite reductions therefore intersect in \(C_j\).
Both \(md\) and \(md^{-1}\) are integral, so conjugation in either direction sends \(I+3m^2X\) of determinant one to an integral matrix congruent to \(I\) modulo three with the same determinant.
This proves both finite indices and the required isomorphism taking \(b^r\) to \(b^s\), including opposite signs.
Each generator of its own cyclic subgroup has Haar spectral measure.
The isomorphism therefore transports measurable functions modulo null sets as stated, carrying the fraction field of one Laurent algebra to the other.

I used only the ordinary HNN normal form in [C377 v4](../../claims/Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop), with [R304 v4](Yin_R_A0304_v4.md#finite-graph-finding) covering DW13, arXiv v3, pp. 23 and 25–26.
Indeed \(t^{-1}xt\) for \(x\in V\setminus C_r\) cannot be in \(V\) since multiplication by an inverse vertex label would leave a reduced word with two letters.
The stated relation gives the reverse inclusion for \(C_r\).
Applying the [affiliated intersection identity](../../claims/Yin_C_A0158_v3.md#subgroup-and-cyclic-coordinates) places the left side of (6) in \(D_V\cap U_{C_r}\), and (3) gives \(t^{-1}E_rt=E_s\subseteq D_V\).
The commensuration for \(1,r\) carries both rings of (7) onto the corresponding rings for \(r\).
This proves the equivalence for every pair, with the [L94 comparison](../../ledger/Yin_L_A0094_v1.md#abstract-semifir-versus-affiliated-closure) precisely at \(r=1,s=2\).

I found the source coverage adequate for these uses.
I relied on the edition-specific inspections cited above and the [published FSP26 source unit](../literature/FSP26/Yin_U001.md#normal-form-and-semifir-chain).
Theorem 3.8 on p. 169 supplies normal forms for individual amalgams and HNN extensions under the specified freeness hypotheses, used here only for comparison with (8).
The ring permanence facts used in C398 occur separately in the proof of Theorem 3.10 on p. 170.
No abstract division embedding supplies the actual rank comparison here.
I accept the established external inputs at their recorded statement and applicability scopes without a new inspection of the original proofs.
The [earlier transvection result](../../claims/Yin_C_A0377_v10.md#statement) already covers the integer ranks in this family.
The present finding leaves (7) undecided and proves no unrestricted conclusion for [A0001](../../tasks/Yin_T_A0001_v1.md#contract), [A0002](../../tasks/Yin_T_A0002_v1.md#contract) or [A0003](../../tasks/Yin_T_A0003_v3.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Separable graph kernel finding](#separable-graph-kernel-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Separable graph kernel finding](#separable-graph-kernel-finding) | [Statement](../../claims/Yin_C_A0382_v9.md#statement) | Both subgroup hypotheses, arbitrary graphs with both incidence assumptions, all ring and rank assertions, and all signed nonzero scaling pairs. |
| [Separable graph kernel finding](#separable-graph-kernel-finding) | [Argument](../../claims/Yin_C_A0382_v9.md#argument) | Whole proof of (1)–(8), including the shortest relation, the two representations, all five equivalences and the scope of (7). |
| [Separable graph kernel finding](#separable-graph-kernel-finding) | [Affiliated subgroups](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Coset action, trace, meets, adjoints, unit reflection and canonical inclusion. |
| [Separable graph kernel finding](#separable-graph-kernel-finding) | [Division criterion](../../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | LL18 Theorem 2.3(3) for complex coefficients and torsion-free groups in the actual regular representation. |
| [Separable graph kernel finding](#separable-graph-kernel-finding) | [Filtrations](../../claims/Yin_C_A0399_v1.md#decision-reviewed-graph-filtrations) | Generic maximizers, finite-index transfer, expected supports, global division ring and intersections for compatible incidence rings. |
| [Separable graph kernel finding](#separable-graph-kernel-finding) | [Multiplication](../../claims/Yin_C_A0399_v2.md#consequences-for-all-subgroups) | Support and balancing calculation with intersection coefficients. |
| [Separable graph kernel finding](#separable-graph-kernel-finding) | [Finite-index descent](../../claims/Yin_C_A0382_v2.md#finite-index-descent-does-not-require-normality) | Left coset matrices, scalar inverse steps and intersection for arbitrary finite-index subgroups. |
| [Separable graph kernel finding](#separable-graph-kernel-finding) | [Graph localization](../../claims/Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Graph conventions and all conclusions (1)–(5) and the division case under (H). |
| [Separable graph kernel finding](#separable-graph-kernel-finding) | [Unrestricted equation](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Every affiliated input on each finite marking when the actual division closure is a division ring. |
| [Separable graph kernel finding](#separable-graph-kernel-finding) | [Arithmetic input](../../ledger/Yin_L_A0001_v2.md#exact-source-input) | JZ19 Corollary 1.2(4) and its specialization to the principal subgroup of level three. |
| [Separable graph kernel finding](#separable-graph-kernel-finding) | [Graph normal form](../../claims/Yin_C_A0377_v4.md#decision-reviewed-compatible-finite-graphs) | Ordinary reduced HNN words and adjacent vertex stabilizers only. |
| [Separable graph kernel finding](#separable-graph-kernel-finding) | [Affiliated intersection](../../claims/Yin_C_A0158_v3.md#subgroup-and-cyclic-coordinates) | Formula (3) for the two conjugate vertex subgroups, with no quotient hypothesis. |
| [Separable graph kernel finding](#separable-graph-kernel-finding) | [Fisher and Sánchez-Peralta](../../literature/pdf/FSP26.pdf#page=17) | Theorem 3.8 on printed p. 169 for comparison only, via the published-edition source inspection. |
