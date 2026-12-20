---
author: Yin
---

# Rank transport through a quotient for affiliated cocycles

## Finding

At 2026-12-20T11:25 UTC I independently reviewed the full [statement](../../claims/Yin_C_A0934_v1.md#statement) and [argument](../../claims/Yin_C_A0934_v1.md#argument) of C934 v1 as [registered at 2026-12-20T11:21 UTC](../../claims/Yin_C_A0934_v1.md#decision-initial).
I was the isolated reviewing agent for Yin and took no part in proof development.
I received the fixed claim, its mathematical inputs, the applicable framework rules and the human scope, with the three Task contracts available for comparison.
I checked the argument and its inputs, including C933 while still open, before comparing my findings with the separate reviews of the dependencies.
I received no proposer discussion, author defenses or previous findings on C934.

**Mathematical assessment.**
The proof establishes (1), the two equivalences in (2) with their separate hypotheses, and (3) with the stated quantifiers and applications.
I found no unresolved mathematical step.
The extension at rank completion has the uniqueness specified in C933 among rank-preserving algebra maps.
This result concerns rank compatibility in [A0009](../../tasks/Yin_T_A0009_v1.md#contract).
It supplies no general integrality or denominator bound for [A0004](../../tasks/Yin_T_A0004_v2.md#contract) or [A0005](../../tasks/Yin_T_A0005_v1.md#contract).
I assessed no Task completion.

### Finite windows

For \(n\) inputs and \(m\) outputs the [coset decomposition](../../claims/Yin_C_A0421_v1.md#amenable-actions-with-operator-coefficients) gives \(n|F|\) inputs and \(m|SF|\) outputs over the stabilizer.
The source block has coefficient \(\alpha_{g_{sh}^{-1}}(b_s)\) in \(B\) and group element \(g_{sh}^{-1}s g_h\) in \(K\).
For a bounded matrix the embedded window kernel lies in the global kernel, and the closed range of the window matrix lies in the closed global range.
The corresponding compressed positive contractions therefore dominate the two window projections.
Testing diagonal entries on \(u_{g_h}\) gives the global trace by traciality.
Subtracting the kernel bound from \(n|F|\) gives the lower bound in (4), while the output compression gives the upper bound.
The calculation applies separately with the target unitaries.

Cutting the upper tail of an affiliated coefficient changes its rank distance by at most the trace of that tail, tending to zero.
At fixed \(F\) only finitely many copies of each error enter, and conjugation by group unitaries preserves rank.
This proves (4) for the actual source and target matrices without requiring that truncations lie in \(B\) or that \(f\) preserve them.
For the comparison itself use the original coefficients.
Since \(z_{g_{sh}}=v_{g_{sh}}d_{sh}\), the product \(d_{sh}z_{g_{sh}}^{-1}\) equals \(v_{g_{sh}}^{-1}\).
Also \(v_{g_h}d_h=z_{g_h}\).
These equalities give exactly the two diagonal factors of the displayed block identity, even when several terms contribute to one block.
They are affiliated units over the target stabilizer algebra, repeated on the \(m\) output and \(n\) input coordinates respectively.
Thus the two window ranks coincide by \(\mathsf R(K)\).

The ratio of total translation error to size is a weighted average over nonempty orbit pieces.
On a piece with ratio at most \(\epsilon\), the identity in \(S\) gives \(1\le |SF|/|F|\le 1+\epsilon\).
The common window rank and (4) bound each global rank by \(1+\epsilon\) times the other, including when one vanishes.
The stabilizer can change with \(\epsilon\).

### The graph and fold inputs

I checked [C933](../../claims/Yin_C_A0933_v1.md#argument) at all its uses and compared the unchanged argument with [R891](Yin_R_A0891_v1.md#finding).
A common bounded left denominator reduces finite sums to the bounded star algebra for [C922](../../claims/Yin_C_A0922_v1.md#dimension-and-transport-of-systems).
The denominator remains a unit, so the extension covers the original coefficients.
Rank Cauchy implies measure Cauchy, and the [tail estimate](../../claims/Yin_C_A0766_v1.md#families-of-affiliated-matrices) bounds the trace above \(\epsilon\) of the limiting modulus by the lower limit of the approximating ranks.
Together with [measure completeness](../literature/FK86/Yin_U001.md#measure-topology-interface) this gives rank convergence.
The resulting extensions agree on subgroups by uniqueness and trace preservation.
Conjugation uses \(u_g\) on the source and left multiplication by \(z_g\) on target ranges.
The latter preserves dimensions and intersections by invertibility, even for an element outside the subgroup being tested.

In the [graph argument](../../claims/Yin_C_A0933_v1.md#one-cut-and-the-two-rows) the HNN free model uses the ordinary unitary \(v_g\).
The extra diagonal factor \(c_g^{-1}\) belongs to the affiliated coefficient algebra and changes the second row map to the one using \(z_g^{-1}\).
Consequently both rows induce the same map on the diagonal edge algebra.
The [two-row identity](../../claims/Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) applies after clearing each row, and adjoining the selected input as a determined coordinate gives [C399 v4 (11)](../../claims/Yin_C_A0399_v4.md#cutting-a-graph).
The [transported ranges](../../claims/Yin_C_A0932_v1.md#the-image-lattice) preserve the two unrestricted kernels as subspaces.
Both incidence comparisons give the same source edge trials in C933 (9).
At full input the source bound is an equality, so some maximizing source trial transfers both intersections and the subtracted edge dimension to the target.
This gives the reverse bound before any use of rank extension on the new group.
Subtracting the zero-visible kernel on both sides gives the comparison for projected systems.
[Rank approximation by range projections](../../claims/Yin_C_A0417_v1.md#operations-and-limits) permits finite subgraphs containing the tested vertex and each particular system, even for infinite graphs.

In the [fold test](../../claims/Yin_C_A0933_v1.md#the-fold) the group unitaries remain indexed by the amalgam.
The largest source optimizer for a target input over \(H\) is fixed by finite permutations of copies.
Every reduced word outside \(H\) has infinitely many distinct translates, so square summability forces its coefficient to vanish.
The source comparison and [C421 (7)](../../claims/Yin_C_A0421_v1.md#tracial-forms-of-the-projection-and-copy-arguments) then put the optimizer over \(B[H]\).
The intermediate maximum over one copy gives the target comparison without assuming orthogonal complements in the image lattice.

### Order of induction

I checked the [stage recursion](../../claims/Yin_C_A0411_v1.md#ranks-subgroups-and-quotient-classes) and subgroup argument with [R353](Yin_R_A0353_v1.md#amenable-actions).
Restriction preserves the action condition, intersects tree stabilizers with the subgroup, and replaces the extension by its restricted kernel and image.
Thus each stage is subgroup closed, including unions at limits.
[C421, comparison 1](../../claims/Yin_C_A0421_v1.md#two-comparisons), checked with [R363](Yin_R_A0363_v1.md#crossed-product-filtrations), has precisely the source coefficient and ambient algebras here.
It proves the first line of (2) without a rank assumption.

At a successor stage, (1) is proved first for all actions, coefficients and cocycles.
The action step only needs earlier stabilizer ranks.
For a graph quotient, every edge and incident vertex stabilizer contains \(D\), so the earlier vertex comparison starts with \(D\le D\) in both lattices.
The [tree presentation](../../claims/Yin_C_A0399_v3.md#classes-and-tree-actions) permits this action with kernel.
The extension step uses the two earlier quotient groups successively.
Restriction gives the reverse rank implication, and the trivial quotient and limits require no new comparison.

For the forward implication of the second line of (2), a vertex \(aG_j\) and an incident edge \(aH\) in the ray give stabilizers in \(D'\) conjugate by \(a\) to \(D_j\) and \(H\cap D\) in that copy, since \(r(a)^{-1}Dr(a)=D\).
The pulled-back maps transfer on these pairs before \(\mathsf R(\Omega)\) is known.
C933 (3) now gives \(\mathsf R(D')\).
The surjection to \(G/D\) has kernel \(D'\), so (1) at the current stage applies to the folded data.
Only now does C933 (4) give \(\mathsf F_1(H,G)\), with \(\mathsf R(G)\) and the source comparison already available.

Conversely \(H/(H\cap D)\) embeds in \(G/D\), so the forward result just proved applies on \(H\) from the identity inclusion.
Transitivity gives agreement from \(H\cap D\) to \(G\).
For each fixed smaller input the maxima for \(D\) lie between equal endpoint values.
[C933 (5)–(6)](../../claims/Yin_C_A0933_v1.md#comparing-the-values) therefore give agreement almost everywhere for that input in each lattice.
This argument needs neither a common exceptional set for all inputs nor an implication from the target comparison alone.
For \(D\) trivial the starting rank assertion is exactly the hypothesis on \(f\).

### Applications and sources

The product embedding \(b\mapsto b\otimes I\) preserves the trace of each support.
The twists on the other tensor factor commute with its image.
Thus (3) tests exactly (1) at fixed \(M\), including arbitrary finite rectangular lists.
Factoring through an allowed quotient gives the trivial twist on its kernel.
For a unitary restriction every surviving identity-degree word in a moment of the squared modulus has internal product \(I\).
The compact spectral laws for bounded coefficients consequently agree, including at zero.
Rank truncation and the two invertible changes on the input and output sizes justify the affiliated and similarity cases.
In [C931 (2)](../../claims/Yin_C_A0931_v1.md#a-compact-test) an invariant flag probability on \(D\) makes the variation zero for every weighted list.
I checked the independent affiliated coefficient scope and the sufficient conditions with [R889](Yin_R_A0889_v1.md#finding).

I found the source coverage adequate.
I checked the extracted first page of [Boschheidgen and Jaikin-Zapirain, arXiv:2201.03268v2, Conjecture 2](../../literature/pdf/BJZ24--arxiv-v2.pdf#page=1).
With scalar coefficients, summing the \(d\) internal diagonals gives exactly their factor \(d\).
This is a comparison only.
I used [R341 v3](Yin_R_A0341_v3.md#classes-actions-and-coefficients) for the verified tree presentation with arbitrary stabilizers and [R363](Yin_R_A0363_v1.md#source-coverage-and-limits) for the tracial crossed product in arbitrary cardinality.
I accepted the established inputs at the scopes recorded there and in [R891](Yin_R_A0891_v1.md#source-assessment), without re-auditing the original external proofs.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0934_v1.md#statement) | All coefficient and quotient hypotheses, both rank and filtration equivalences, rank-preserving extension and the applications with their stated traces and quantifiers. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0934_v1.md#argument) | Whole argument including affiliated windows, both directions in (1)–(2), order of the graph and fold steps and all cases of (3). |
| [Finding](#finding) | [C933](../../claims/Yin_C_A0933_v1.md#statement) | Rank extension and restriction, conjugation, graph theorem, maximum comparison and fold test. |
| [Finding](#finding) | [C421](../../claims/Yin_C_A0421_v1.md#decision-reviewed-crossed-product-filtrations) | Original comparison 1, subgroup inclusions, source graph and intersection, tracial coset spaces and compressions. |
| [Finding](#finding) | [C411](../../claims/Yin_C_A0411_v1.md#passage-through-the-quotient-hierarchy) | Definition of the class and subgroup closure at each ordinal stage. |
| [Finding](#finding) | [C399 v3](../../claims/Yin_C_A0399_v3.md#classes-and-tree-actions) | Tree actions, vertex and edge stabilizers, incidences and graph presentations for actions with kernel. |
| [Finding](#finding) | [C931](../../claims/Yin_C_A0931_v1.md#decision-reviewed-flag-variation) | Complete flag comparison for arbitrary independent affiliated coefficients and its sufficient hypotheses. |
| [Finding](#finding) | [BJZ24](../../literature/pdf/BJZ24--arxiv-v2.pdf#page=1) | Conjecture 2 on page 1 and the internal trace scale. |
