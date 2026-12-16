---
author: Yin
---

# Independent review of the reduction to the common kernel of sofic images

## Finding

At 2026-12-16T01:38 UTC I independently reviewed for Yin the [initial C728 v1 proposal](../../claims/Yin_C_A0728_v1.md#decision-initial), Git blob `e8ae33dcc36b7f229b7eb44aaff04591b22a6485`.
I worked in a separate agent context and took no part in development or repair.
I received the fixed proposal, scope and five Task versions without drafts, development discussion, proposer defenses or prior verdicts.
I formed and reported my first findings from the mathematics and applicable rules before consulting the independent findings on the supporting proofs.
I then checked the source passages and the applicability of those findings at the uses below.

**The proof establishes all three parts and the examples under the stated hypotheses.**
I understand \(K\) throughout as a conjugation-stable **subfield** of \(\mathbb C\), as in the reference to coefficient fields and C725.
The determinant test concerns every square integral matrix on the indicated group with zero omitted, with the canonical group trace summed on the diagonal.
I found no remaining mathematical gap at this scope.

### The product

For countable \(B,Q\), use [C727 with R678](Yin_R_A0678_v1.md#finding) with subgroup \(B\times A\), first projection to \(B\) and second projection onto \(A\).
The pair is injective and the first projection on the kernel of the second identifies the tested inclusion with \(B\le B\).
The matrices are unitaries over \(\mathbb ZB\).
They restrict exactly to C727 (2) using the same sofic permutations restricted to \(A\).
The limit also gives the regular trace on words involving adjoints, since the model of an inverse agrees with the inverse permutation outside a vanishing fraction by multiplication at the identity.
For a fixed word the product of its \(B\)-labels is exact.
Unless it is the identity every diagonal coefficient contributes zero to the trace.
Otherwise the trace is the fixed fraction of the permutation word, tending to one or zero according as the word in \(Q\) is trivial or nontrivial.
Repetitions allow growing sizes even for finite \(Q\).
Only the site count divides the trace, so the joint integral tests in C727 use \(D(B)\) in amplified matrix sizes on the same group.
In particular there is no need to assume the power bounds in the [original C459 statement](../../claims/Yin_C_A0459_v1.md#statement).

I checked the [countable reduction of C459 with R401](Yin_R_A0401_v1.md#direct-products-cardinalities-and-graph-groups) using the [amalgam criterion of C417 with R359](Yin_R_A0359_v1.md#graphs-copies-and-the-kernel-test).
For \(z\in E_\Omega\cap U_{B\times A}\) in that amalgam, its graph projection lies over \(E_\Omega\) by regularity and over \(M_{B\times A}\) by boundedness.
Each entry has countable Fourier support by square summability, and rank approximants in the actual regular closure together use countably many finite words.
The coordinates of both lists therefore fit in countable \(B_0,Q_0\).
With \(A_0=A\cap Q_0\), each smaller vertex meets the large edge group in \(B_0\times A_0\).
Reduced syllables outside the smaller edge thus stay outside the larger edge, so the smaller amalgam embeds.
The same regular expressions and distances work there by preservation of relative inverses and trace under subgroup inclusion.
The subgroup expectation fixes the graph entries by their Fourier supports.
Hence the graph is over both the smaller rank closure and \(M_{B_0\times A_0}\).

Restriction to \(B_0\) preserves the singular distribution of each integral test by right cosets, and the permutation tests restrict to \(Q_0\).
For a finite test set in \(A_0\), the sum of the boundary sizes over its elements splits over right cosets of \(A_0\) in \(A\).
Some nonempty part has boundary sum per point at most the original ratio, which can be made arbitrarily small.
Right translation back gives the subgroup test.
The countable comparison and C417 (2) now put the graph entries in \(E_{B_0\times A_0}\).
The first column is \((a,za)^{\mathsf T}\), where \(a=(1+z^*z)^{-1}\) is an affiliated unit.
The relative inverse of \(a\) recovers \(z=(za)a^{-1}\) in \(E_{B\times A}\).
The reverse inclusion is automatic, so C417 (2) gives (4) in arbitrary cardinality.

For \(A\) equal to the image of \(H\) in \(Q\), (4) equates the two ambient maxima for every input over \(M_H\), in every finite size.
I used the [value criterion](../../claims/Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice) with [R359](Yin_R_A0359_v1.md#rank-limits-and-extrema).
The exceptional null set for the optimizer may depend on the input.
The quotient of \(B\times A\) by \(B\) is amenable, so [C417 (6)](Yin_R_A0359_v1.md#amenable-actions-and-the-quotient-hierarchy) gives both directions of part 2.
If \(H\) also projects onto \(B\), its lifts conjugate \(N=H\cap B\) onto itself, proving normality in \(B\).
Two lifts of an element of \(A\) have first coordinates differing by \(N\).
Multiplication of lifts gives a homomorphism \(A\to B/N\), surjective by the hypothesis.
Thus \(B/N\) is amenable and C417 (6) reduces the comparison for \(N\le B\) to \(N\le N\).

### The original ambient group and the fields

Put \(L=H\cap\ker\pi\).
For the embedding \(g\mapsto(g,\pi(g))\), the image of \(H\) meets the first factor in \(L\times\{1\}\).
By part 2 the comparison for \(L\le G\) gives the comparison for the image of \(H\) in \(G\times Q\).
The maximum over the image of \(G\) lies between the equal extrema, and the isomorphism with \(G\) identifies the traces, inputs and trial rings.
Conversely \(L\lhd H\) and \(H/L\) is amenable, so C417 (6) gives comparison for \(L\le H\) starting from \(L\le L\).
Transitivity with \(H\le G\) proves the reverse implication.
The ambient group for \(L\) in (1) is \(G\) throughout, even when \(H\subseteq S(G)\) and the universal choice returns the same problem.

For a finite test in \(G/S(G)\), choose finitely many homomorphisms detecting all required nonidentity differences.
Each factors through this quotient.
On the product of the model sets the multiplication error is at most the sum of the coordinate errors, and every required nonidentity fixed fraction is bounded by that of one detecting coordinate.
This is the [finite test of C704](../../claims/Yin_C_A0704_v1.md#a-sofic-quotient) checked in [R655](Yin_R_A0655_v1.md#regular-actions-finite-lamps-and-quotients).
The trivial quotient also qualifies.
An amenable subgroup has amenable image by pulling back functions along the surjection onto the image.
Only that image condition enters (1).

For a virtually abelian intersection I used [C716 with R667](Yin_R_A0667_v1.md#compression-and-the-two-implications), including the [C724 comparison with R675](Yin_R_A0675_v1.md#complex-coefficients-and-maximizers) on an abelian subgroup of finite index.
This uses \(D(G)\) alone and allows torsion.
By [C476 part 2 with R418](Yin_R_A0418_v1.md#finite-extensions-and-inverses), restricting the identity and any \(\sigma\in\operatorname{Aut}(\mathbb C/K)\) to the matrix coefficient field gives the required rank equality.
Thus [C725 part 2 with R676](Yin_R_A0676_v1.md#transport-fixed-points-and-the-subgroup) applies to each affirmative complex comparison in part 1.
It gives comparison for every input over \(M_H\), the intersection in \(U_H\), expected support in every finite size and injective multiplication on the algebraic tensor product.
This does not require transporting the adjoint by a discontinuous field automorphism.

### Graphs and examples

Apply part 1 inside the vertex at **each** incidence, including both maps at every loop.
This is exactly the hypothesis for [C417 part 2](../../claims/Yin_C_A0417_v1.md#conclusions) with R359, including infinite graphs.
The graph on the rank closures has target the regular closure of its evaluated image, dense in \(E_J\).
Passing to the original regular rings and (3) uses rank closedness at each edge.
When a vertex has finite rank denominator, restriction bounds the incident subgroup denominator by that same lattice and C417 gives this closedness.
By [C711 part 2 with R662](Yin_R_A0662_v1.md#central-dimensions-abelian-cuts-and-roots), finite denominator and \(D(V)\) give \(D_V=R_V\) through the central support conclusion.
No common denominator is required for the implication to \(D_J=R_J\).

The hull of a finite orbit in the Bass–Serre tree is a finite invariant subtree whose center is a vertex or an edge with fixed endpoints.
Hence \(\ell(J)=\operatorname{lcm}_V\ell(V)\).
With bounded finite subgroup orders in \(J\), vertex strong Atiyah gives finite denominators at the vertices and (3) puts every nullity in \(\ell(J)^{-1}\mathbb Z\).
The trace of a finite subgroup average is the nullity of its complement and equals the reciprocal of the subgroup order, giving the sharp lattice as in [R667](Yin_R_A0667_v1.md#graphs-and-denominators).
Torsion-free vertices imply torsion-freeness by the same tree argument, and integral vertex ranks give integral ranks for every finite rectangular matrix.
When \(D_J=R_J\) and \(J\) is finitely generated and torsion-free, [C131 v1](../../claims/Yin_C_A0131_v1.md#statement) gives deletion for every affiliated input, with both fractions and the finite-rank witnesses chosen for that same input.
I checked this use against [R172 v2](Yin_R_A0172_v2.md#free-factors-sources-and-limits), which independently verifies the equivalence originally self-reviewed in C131.

For the selected finite products, [C702 with R653](Yin_R_A0653_v1.md#iteration-and-the-finite-conjugacy-class-condition) gives both integrality and \(D\), including mixed indices and repetitions.
The empty product, if allowed, is trivial.
Composing the coordinate maps with finite quotients puts \(S\) inside the product of the finite residuals.
By [C700 with R651](Yin_R_A0651_v1.md#two-generators-and-their-kernels) those residuals are finite products of free groups even for halting indices.
Choosing a nonhalting index gives an eligible finitely presented torsion-free hyperlinear nonsofic vertex already with one factor.

An amenable subgroup of a free group acts freely without inversions on the ambient free group's Cayley tree and is free, with one orientation of each non-tree edge of the quotient giving a basis after the spanning tree is chosen.
Two basis elements would give a copy of \(F_2\).
On its four-regular tree a nonempty finite set of \(m\) vertices has at most \(m-1\) internal edges, hence at least \(2m+2\) outgoing edges.
This contradicts the Følner condition for the two generators and their inverses.
Thus every projection of \(H\cap S\) to a free factor is cyclic or trivial, so every commutator has all coordinates trivial.
For [C697 with R648](Yin_R_A0648_v1.md#finding), the central quotient gives an abelian common kernel and the determinant bound holds.
The central Prüfer subgroup has elements of unbounded finite order, precluding finite rank denominator by the same averaging projections.
The comparison nevertheless holds for every amenable subgroup.

### Source coverage and limits

I checked [Elek and Szabó, arXiv:math/0408400v2, Definition 1.2 and the following paragraph, pp. 2–3](../../literature/pdf/ES05.pdf#page=2) for the permutation tests and attribution of closure under products and subgroups.
I checked [Diekert and Weiß, arXiv:1307.8297v3, Remark 3.13(ii) and §3.3, pp. 25–26](../../literature/pdf/DW13--arxiv-v3.pdf#page=25) for reduced paths, vertex cosets and the action without inversions, and [Corollary 3.20, p. 31](../../literature/pdf/DW13--arxiv-v3.pdf#page=31) for the subgroup theorem without a finite-rank restriction.
In the 23 February 2007 draft of Bekka, de la Harpe and Valette I checked [Proposition G.2.2(i) and Example G.2.4(ii), pp. 451–452](../../literature/pdf/BHV08--draft-2007.pdf#page=457), [Corollaries G.3.4–5, p. 457](../../literature/pdf/BHV08--draft-2007.pdf#page=463) and [Theorem G.5.1, p. 466](../../literature/pdf/BHV08--draft-2007.pdf#page=472).
Every discrete group is locally compact, its subgroups are closed and compact tests are finite.
I accept the stated tree and Følner inputs at those scopes.
The quotient, subgroup and nonamenability statements also identify known conclusions proved directly in the proposal.
I did not re-audit the complete external proofs or assess priority.

I matched C727 directly to the R678 blob and reproduced the initial blobs in R655, R667, R676, R418, R653 and R648 by restoring the original selectors and omitting later decisions in memory.
For R662, R651 and R675 the additional restorations were respectively the former C399 link in the tree argument, four pairs of dependency cells originally joined in one row each, and the introduction's wording about finite groups subsequently clarified to finitely generated groups.
These changes leave the mathematics used here intact.
I used the dated independent findings for C417 and C459 only at the unchanged arguments identified above.

The graph and deletion consequences address the specified cases of [A0005 v1](../../tasks/Yin_T_A0005_v1.md#contract), [A0001 v1](../../tasks/Yin_T_A0001_v1.md#contract) and [A0003 v3](../../tasks/Yin_T_A0003_v3.md#contract).
The comparison supplies no determinant bound on the resulting graph group, universal hyperlinear implication in [A0007 v4](../../tasks/Yin_T_A0007_v4.md#contract) or general product or characterization theorem in [A0008 v2](../../tasks/Yin_T_A0008_v2.md#contract).
This review concerns C728 alone and makes no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0728_v1.md#decision-initial) | Fixed proposal dated 2026-12-16T01:34 UTC and its selected inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0728_v1.md#statement) | All hypotheses and conclusions, arbitrary cardinalities, both directions, coefficient subfields, graph hypotheses and examples. |
| [Finding](#finding) | [Product](../../claims/Yin_C_A0728_v1.md#a-product-with-a-sofic-group) | All of (4), word traces, countable reduction, value comparison and the surjective projection case. |
| [Finding](#finding) | [Kernel](../../claims/Yin_C_A0728_v1.md#the-kernel-in-the-original-group) | Both implications of (1), the common kernel, virtually abelian case and all of (2). |
| [Finding](#finding) | [Graphs](../../claims/Yin_C_A0728_v1.md#graphs-and-examples) | Both choices of coefficients, (3), sharp denominator, deletion, selected products and central Prüfer examples. |
| [Finding](#finding) | [C727](../../claims/Yin_C_A0727_v1.md#statement) | Exact models (2), arbitrary extra group letters, limit of regular word traces and group conclusion under the single-group bound. |
| [Finding](#finding) | [C459](../../claims/Yin_C_A0459_v1.md#direct-products-and-graphs) | Countable reduction and quotient arguments after the new countable comparison. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#conclusions) | Parts 1–3, amalgam test (2), graph alternatives (4)–(5) and amenable quotient case of (6). |
| [Finding](#finding) | [C417 maxima](../../claims/Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice) | Equality of values, intermediate groups, transitivity and graph recovery. |
| [Finding](#finding) | [C704](../../claims/Yin_C_A0704_v1.md#a-sofic-quotient) | Finite detecting families and product permutations for the common quotient. |
| [Finding](#finding) | [C716](../../claims/Yin_C_A0716_v1.md#statement) | Virtually abelian comparison and graph consequences after checking the actual edge hypotheses. |
| [Finding](#finding) | [C724](../../claims/Yin_C_A0724_v1.md#statement) | Abelian case underlying C716 including torsion. |
| [Finding](#finding) | [C725](../../claims/Yin_C_A0725_v1.md#statement) | Part 2 for each conjugation-stable subfield, all matrix projections and the algebraic tensor product. |
| [Finding](#finding) | [C476](../../claims/Yin_C_A0476_v1.md#statement) | Part 2 for the identity and a field automorphism on complex matrix coefficients. |
| [Finding](#finding) | [C711](../../claims/Yin_C_A0711_v1.md#statement) | Part 2 at finite vertex denominator using only the vertex determinant bound. |
| [Finding](#finding) | [C131 v1](../../claims/Yin_C_A0131_v1.md#statement) | Unrestricted equation for each affiliated input when division and regular closures agree. |
| [Finding](#finding) | [C700](../../claims/Yin_C_A0700_v1.md#statement) | Finite residuals for all selected indices and the nonhalting examples. |
| [Finding](#finding) | [C702](../../claims/Yin_C_A0702_v1.md#statement) | Part 2 for products of the selected two-generator groups with repetitions. |
| [Finding](#finding) | [C697](../../claims/Yin_C_A0697_v1.md#statement) | Central Prüfer kernel in (1) and the single-group bound. |
| [Finding](#finding) | [Elek and Szabó](../../literature/pdf/ES05.pdf#page=2) | Definition 1.2 and product and subgroup passage on pp. 2–3. |
| [Finding](#finding) | [Diekert and Weiß](../../literature/pdf/DW13--arxiv-v3.pdf#page=25) | Remark 3.13(ii), §3.3 and Corollary 3.20 on pp. 25–26 and 31. |
| [Finding](#finding) | [Bekka, de la Harpe and Valette](../../literature/pdf/BHV08--draft-2007.pdf#page=457) | Proposition G.2.2(i), Example G.2.4(ii), Corollaries G.3.4–5 and Theorem G.5.1 for discrete groups. |
