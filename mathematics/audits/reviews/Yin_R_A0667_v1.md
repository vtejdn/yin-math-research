---
author: Yin
---

# Independent review of the finite-index comparison and graphs with virtually abelian edges

## Finding

At 2026-12-16T01:07 UTC I completed the independent mathematical inspection for Yin of the [initial C716 v1](../../claims/Yin_C_A0716_v1.md#decision-initial), Git blob `ea261c432d07c8652f48169a97074d3daf33e1ff`.
I worked in a separate agent context and took no part in development or repair.
I received the fixed proposal, scope and contract versions without drafts, development discussion, defenses or prior verdicts.
I formed and reported my initial findings from the proposal, contracts, necessary mathematical inputs and primary sources before consulting earlier independent findings.
I then compared the versioned bindings and arguments at the uses below, including the separate review of C724.

**The proof establishes parts 1–3 under their respective hypotheses.**
The equivalence at finite index is unconditional.
The virtually abelian application uses the determinant bound on the ambient group of the incidence.
Zero padding to a square preserves the positive singular values with their multiplicities, so the omitted-zero convention agrees with the square tests of C724 and C711.
I found no unresolved mathematical dependency.
This finding makes no Task completion assessment.

### Compression and the two implications

Use [C399 v4 with R341 v4](Yin_R_A0341_v4.md#finite-index-in-both-directions) for the left coset representation.
On the summand \(r_i\ell^2(K)\) the map to \(r_j\ell^2(K)\) induced by \(h\) has entry \(r_j^{-1}hr_i\) when the cosets match.
After right multiplication by \(r_i^{-1}\) this equals \(r_j^{-1}h\).
There is exactly one such column per row, and \(u^*u=s^{-1}\sum_i r_i r_i^{-1}=1\).
Normality extends (2) to all bounded inputs, and diagonal amplification gives the identity in every finite size.
Taking adjoints at a projection yields \(\rho(p)e=e\rho(p)=upu^*\).

By [C417 with R359](Yin_R_A0359_v1.md#rank-limits-and-extrema) a largest maximizer exists even at a tie.
The reflection in C716 preserves the trial lattice, trace and input, so it fixes this largest maximizer \(W\).
Thus \(W\) reduces \(e\), and the meet with \(\rho(p)\) splits along the same two ranges.
The maps \(X\mapsto uXu^*\) and \(Y\mapsto u^*Yu\) are inverse order isomorphisms between the smaller trial lattice and the trials under \(e\).
On the ambient projections they preserve meets, and cyclicity gives \(\operatorname{tr}(uXu^*)=\operatorname{tr}(X)\) with the diagonal sum convention.
With \((1-e)W(1-e)\) fixed, any improvement in the smaller size would improve \(W\), and every maximizer in that size lifts to a maximizer below \(W\).
Hence \(u^*Wu\) is the largest maximizer at \(p\).

For each fixed \(p\) apply agreement for \(K\le V\) to \(\rho(p)\) over \(M_K\).
Outside the exceptional set for this one input the entries of \(W\) lie in \(E_K\), so the compression is over \(E_H\).
It then dominates all maximizers over \(E_H\) since it attains the ambient value there.
In reverse the core \(N\) is the kernel of the permutation action on the finite coset set.
The action on \(H/N\) is amenable with every stabilizer \(N\le K\), so [C417 part 3](Yin_R_A0359_v1.md#amenable-actions-and-the-quotient-hierarchy) starts from \(N\le N\) and gives agreement for \(K\le H\).
Transitivity gives the reverse implication, including index one.

For an abelian \(K\) of finite index in \(H\), [C724 with R675](Yin_R_A0675_v1.md#finding) gives agreement for \(K\le V\) under \(D(V)\) alone.
Its proof places the optimizing projection over the rank closure of an amenable subgroup containing \(K\) by the center comparison.
It allows torsion and arbitrary cardinality.
The proof of C724 uses neither the finite-index equivalence nor any graph conclusion of C716.
C417 (3) then supplies the expected supports in every size, the intersection in the affiliated ring and injectivity of algebraic tensor multiplication.

### Graphs and denominators

The incidence tests give [C417 part 2 with R359](Yin_R_A0359_v1.md#graphs-copies-and-the-kernel-test) for both ends of each edge, including loops.
The evaluated graph on \(E_V,E_H\) contains \(\mathbb CG\) and lies in the regular ring \(E_G\).
Thus its regular closure \(R'\) contains \(R_G\) and is dense in \(E_G\) in rank.
The transferred edge comparison gives (H) of [C398 with R340](Yin_R_A0340_v1.md#whole-finding) for every matrix projection over \(R'\).
This gives injectivity, the two localization descriptions, stable factorization, maximal rank, the projective minimum, both surjections on projective classes and vanishing of every positive Tor over the graph ring for a right and a left \(R'\)-module.
For infinite graphs the transfer uses finite connected subgraphs for actual regular expressions before taking rank limits.
If each \(E_H=R_H\), the same support test holds for projections over \(R_G\) with the original vertex and edge rings.
That evaluated graph lies in \(R_G\) and contains \(\mathbb CG\), so its regular closure is \(R_G\).
This is precisely the case of C417 (5).

For one virtually abelian edge, [Hungerford II.2.1, p. 76](../../literature/pdf/Hun74.pdf#page=102) gives \(B\simeq\mathbb Z^r\oplus T\) for the finitely generated support subgroup in the abelian part.
Here \(T\) is finite and \(|T|\mid\ell(H)\).
For a nonzero matrix in the Fourier model for \(\mathbb Z^r\), a nonzero minor of largest size is nonzero almost everywhere by successive one-variable root counts and integration.
All larger minors vanish identically, giving constant integer rank almost everywhere.
The zero matrix has rank zero and \(r=0\) gives ordinary complex matrix rank.
The trace sums in the two coset representations multiply nullities by \(|T|\) and \(s\) respectively, while inclusion preserves nullity by right cosets.
Thus \(\Lambda(H)\subseteq(s\ell(H))^{-1}\mathbb Z\).
As it contains \(1\), this gives a finite denominator and the rank gap of C417 on \(R_H\).
Each edge may use its own \(\ell(H)\).
Finite denominator at each vertex also suffices by subgroup inclusion.

If the least common multiple \(d\) of the vertex denominators is finite, take a finite vertex list realizing each maximal prime power, using one vertex if \(d=1\).
The integers \(d/d(V)\) on that list have gcd one, so their Bézout combination gives \(1/d\) in the sum of the lattices after division by \(d\).
Conversely containment of the sum in \(m^{-1}\mathbb Z\) forces every summand containing \(1\) to have finite denominator dividing \(m\).
This checks both infinite cases in (1).

[C711 part 2 with R662](Yin_R_A0662_v1.md#central-dimensions-abelian-cuts-and-roots) supplies the central support conclusion under the single vertex bound.
With finite \(d(V)\) the finite-order elements with finite conjugacy class form a finite group, so the central block projections belong to the complex group ring.
This is the use of [C451 (3) with R393](Yin_R_A0393_v1.md#denominators-blocks-and-deletion) after support is known.
It requires no determinant estimate on direct powers here.
C417 (5) transfers \(D_V=R_V\) to \(D_G=R_G\) even when \(d(G)=\infty\).

The original C131 v1 assessment used self-review.
I checked the equivalence used here against the [independent verification in R172 v2](Yin_R_A0172_v2.md#free-factors-sources-and-limits) and [JZ19, Propositions 4.1–4.2 and 6.1](../literature/JZ19/Yin_U001.md#epic-rank-linearization).
Epicity and the dominion of the regular closure give the tensor equalizer.
Balancing generator differences, clearing both outside legs and negating the finite-rank tuple gives the sign \(sP_e b-aP_e t\).
Conversely balancing the finite-rank tensors and cancelling the two outside units recovers that equalizer for the same \(u\).
Thus the unrestricted equation detects \(D_G\) on the stated finitely generated torsion-free groups for each finite marking and every affiliated \(u\), with existential witnesses depending on \(u\).

The [Bass–Serre tree](../../literature/pdf/DW13--arxiv-v3.pdf#page=26) has vertices given by cosets of the vertex groups and the action has no inversions.
The finite orbit hull argument therefore puts each finite subgroup in a conjugate vertex group.
The reverse divisibility follows by inclusion, giving the asserted least common multiple even for infinite graphs.
The trace \(1/|F|\) of the averaging projection is the nullity of its complement.
Thus vertex strong Atiyah gives \(d(V)=\ell(V)\) when \(\ell(G)<\infty\), which also bounds the orders of finite subgroups of every edge group.
Equation (1) now gives the target lattice for all rectangular matrices, with the integer lattice for torsion-free vertices.
For the projective assertion, composing the surjections of [C398 (4)](Yin_R_A0340_v1.md#projective-modules-and-homology) with the assumed vertex inductions gives the finite-subgroup inductions into \(R_G\) by associativity.
Each class uses a finite sum and no bound on \(\ell(G)\) is needed here.

### Other incidences and sources

For an amenable action the first comparison applies at every \(H\cap V_x\le V_x\).
For a normal subgroup it applies at \(H\cap N\le N\), which suffices by C417 (6) in \(\mathcal A\).
With \(V\) torsion-free and \(d(V)=1\), the subgroup \(N\) has denominator one too, so both comparisons coincide with the finite-denominator ones in [C411 (4) with R353](Yin_R_A0353_v1.md#the-two-quotient-inductions) for \(\mathcal A^+\).
[C454 with R396](Yin_R_A0396_v1.md#sofic-descent) applies at a sofic vertex and amenable edge.
For finite \(H\), \(p\) is an admissible trial over both rings and the objective is at most \((1-t)\operatorname{tr}(W\wedge p)\le(1-t)\operatorname{tr}p\).
Equality in both inequalities forces \(W=p\).
All these comparisons may be mixed, retaining the separate requirements for the actual regular rings and for equality of closures.

I matched the reviewed C724 blob `f443a02e06b937f51c7c15abbc22af8574e85054` directly.
After adoption I reproduced it by removing the new decision, resetting the selector and restoring the earlier introductory description of the frequency groups.
The clarification that these groups are finitely generated preserves the statement and proof.
Restoring the initial selector and omitting later decisions with LF endings reproduced the C695 and C711 review hashes, after also restoring the former C399 link in the C711 tree argument.
The locator change leaves that argument unchanged.
I reused the other independent findings at their checked physical versions and scopes.

I verified and accept the indicated Hungerford decomposition, [III.3.11(ii), p. 140](../../literature/pdf/Hun74.pdf#page=166) for Bézout in the principal ideal ring of integers and Diekert and Weiß, arXiv v3, §3.3, pp. 25–26 for the tree description.
I used [R662's Fourier source checks](Yin_R_A0662_v1.md#source-coverage) for the dual torus with Haar probability.
I checked [Sánchez-Peralta, arXiv v2, Theorems 1.1–1.2 and Corollary 1.3](../../literature/pdf/SP25--arxiv-v2.pdf#page=2) and reused the [published theorem comparison in R341 v1](Yin_R_A0341_v1.md#consequences-and-source-limits).
The comparison concerns countable fundamental groups, finite edges, a finite least common multiple and the respective vertex Atiyah hypotheses.
[C695 with R646](Yin_R_A0646_v1.md#finding) uses the bound on each free product with \(\mathbb Z\) and detection of each amenable edge in a sofic quotient.
Both comparisons supply context only.
C716 gives no determinant conclusion on \(G\).
I found no substantive attribution gap at these uses and made no full audit of the external proofs or priority assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0716_v1.md#decision-initial) | Fixed proposal and inputs at the specified blob. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0716_v1.md#statement) | All three parts, both coefficient choices, matrix sizes, groups, denominators, induction and deletion. |
| [Finding](#finding) | [Compression](../../claims/Yin_C_A0716_v1.md#an-isometric-column-on-the-cosets) | Complete proof of (2), block maximization, both implications and abelian application. |
| [Finding](#finding) | [Graphs](../../claims/Yin_C_A0716_v1.md#edge-rings-and-the-resulting-ranks) | Complete graph argument, edge lattice, (1), projectives and consequences for all three contracts. |
| [Finding](#finding) | [Other incidences](../../claims/Yin_C_A0716_v1.md#more-general-incidences) | All alternatives, combinations, preserved assumptions and comparison limits. |
| [Finding](#finding) | [C724](../../claims/Yin_C_A0724_v1.md#statement) | Complex comparison for an arbitrary abelian subgroup under the single ambient determinant bound. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#conclusions) | Parts 1–3, (3)–(6), both graph rings, actions and quotients. |
| [Finding](#finding) | [C417 maxima](../../claims/Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice) | Largest trials, comparison almost everywhere per input and transitivity. |
| [Finding](#finding) | [C417 operations](../../claims/Yin_C_A0417_v1.md#operations-and-limits) | Rank gap, regularity and subgroup inclusions. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#coset-matrices-and-finite-index) | Left coset representation and index factor at arbitrary finite index. |
| [Finding](#finding) | [C398](../../claims/Yin_C_A0398_v1.md#conclusions) | Parts 1–3 under (H) for both sets of coefficients, including both projective surjections and the module scope of (5). |
| [Finding](#finding) | [C711](../../claims/Yin_C_A0711_v1.md#statement) | Part 2 under the single-group determinant bound. |
| [Finding](#finding) | [C711 tree argument](../../claims/Yin_C_A0711_v1.md#a-consequence-for-all-comparisons-on-an-amalgam) | Finite subgroups and denominator calculation only. |
| [Finding](#finding) | [C451](../../claims/Yin_C_A0451_v1.md#statement) | (3) via the already established support conclusion. |
| [Finding](#finding) | [C131 v1](../../claims/Yin_C_A0131_v1.md#which-rationality-is-detected) | All affiliated inputs with existential witnesses when the closures coincide. |
| [Finding](#finding) | [C411](../../claims/Yin_C_A0411_v1.md#conclusions) | Larger quotient hierarchy in (4) at denominator one under torsion-freeness. |
| [Finding](#finding) | [C454](../../claims/Yin_C_A0454_v1.md#statement) | Sofic ambient and amenable subgroup comparison. |
| [Finding](#finding) | [C695](../../claims/Yin_C_A0695_v1.md#statement) | Comparison only with the hypotheses of (1). |
| [Finding](#finding) | [Hungerford](../../literature/pdf/Hun74.pdf#page=102) | II.2.1 for the free abelian summand of finite index. |
| [Finding](#finding) | [Bézout](../literature/Hun74/Yin_U006.md#hun74-principal-ideals) | III.3.11(ii) for a finite list of integers. |
| [Finding](#finding) | [Diekert and Weiß](../../literature/pdf/DW13--arxiv-v3.pdf#page=26) | Cosets and action without inversions. |
| [Finding](#finding) | [Sánchez-Peralta](../../literature/pdf/SP25--arxiv-v2.pdf#page=2) | Theorems 1.1–1.2 and Corollary 1.3 for comparison only. |
| [Finding](#finding) | [A0005 v1](../../tasks/Yin_T_A0005_v1.md#contract) | Sharp lattice for the specified graphs with bounded torsion. |
| [Finding](#finding) | [A0001 v1](../../tasks/Yin_T_A0001_v1.md#contract) | Integrality for the stated torsion-free specialization. |
| [Finding](#finding) | [A0003 v3](../../tasks/Yin_T_A0003_v3.md#contract) | Unrestricted equation for the stated finitely generated torsion-free class. |
