---
author: Yin
---

# Independent review of descent to amenable subgroups of sofic groups

## Sofic descent

At 2026-12-13T07:59 UTC I independently reviewed for Yin the [worktree candidate of 2026-12-13T07:53](../../claims/Yin_C_A0454_v1.md#decision-sofic-descent).
I received the fixed claim, the research objective and a list of questions about the proof in a separate context.
I had no part in development or repair and read no draft, development dialogue or proposer defense.
I reconstructed the argument and reported my first findings before consulting the earlier project reviews of its inputs.
I then checked the cited primary passages and compared the unchanged inputs with the findings identified below.

The [argument](../../claims/Yin_C_A0454_v1.md#argument) establishes the entire [statement](../../claims/Yin_C_A0454_v1.md#statement).
In particular (1) holds without restrictions on torsion or cardinality, and the return to the original regular rings in (2) uses the separate edge hypotheses.
I found no unresolved mathematical dependency.

### Fixed systems and two copies

I checked [Jaikin-Zapirain, journal pp. 469–470](../../literature/pdf/JZ19.pdf#page=6) against the [rank conventions](../literature/JZ19/Yin_U001.md#rank-and-approximation-definitions).
For any finite marking used here define the right action of each free generator \(a\) by \(x\cdot a:=\pi_i(a)^{-1}x\).
The word and fixed point tests give the defining condition on every fixed ball by a finite union bound.
On the group, inversion of the basis takes left translation by \(g\) to right translation by \(g^{-1}\).
Transpose the array of coefficients and invert each word, retaining the complex scalars.
The finite right action then gives exactly the left word model on columns.
Any change of representatives with the same group value changes a fixed matrix by normalized rank \(o(1)\).
Theorem 1.3 gives (3) for the resulting fixed rectangular matrices, with division by \(N_i\) alone.
For countable \(G\), exhausting the multiplication and separation tests and repeating finite models gives the required sequence even for finite groups.
Right cosets preserve the trace, supports and relative inverses in each [subgroup inclusion](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients), the general observation in [R275](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring).

I checked [the coordinate equations](../../claims/Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) with [R172 v2](Yin_R_A0172_v2.md#whole-finding).
In \(y=x^*w,\ x^*(xy-v)=0\), the first equation puts \(y\) on the initial support and the second specifies \(xy\) on the range support.
This realizes the relative inverse, including the zero case.
For the kernel projection \(K\) of a system \(Ax=0\), \(LK\) maps the affiliated columns onto its left support module by relative inversion.
The trace of that support is \(\nu(A)-\nu\binom{A}{L}\) by polar decomposition.
For two systems the common outputs under the constraint \(L_1x_1=L_2x_2\) give exactly the intersection of these modules by choosing the two lifts separately.
This is the module of the meet, since its columns are fixed by both projections.
No closedness of either Hilbert space image is required.
The kernel of the difference of projections splits into their common range and their common kernel.
This gives the distance formula and its convergence also when the systems come from different copies in an overgroup.

For [the spectral powers](../../claims/Yin_C_A0449_v1.md#approximation-in-the-marked-topology), I used only the trace identity checked in [R391](Yin_R_A0391_v1.md#products-with-the-limit).
If \(U_i:=I-A_i^*A_i/D\), then \(U_iK_i=K_i\) and \(\|U_i^k-K_i\|_{2,i}^2=\operatorname{tr}_i U_i^{2k}-\nu_i(A_i)\).
For \(B_i:=LK_iL^*\) the corresponding error for \(I-(I-B_i)^k\) is \(\operatorname{tr}_i(I-B_i)^{2k}-\operatorname{tr}_i(I-P_i)\).
Both errors tend to zero in the order of first taking the limit in \(i\), then increasing \(k\), by the two dimension calculations and spectral calculus.
The first approximation gives convergence of the moments needed for the second by telescoping with uniformly bounded factors.
This also gives the mixed traces with fixed permutations.

I used [C417](../../claims/Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) with [R359](Yin_R_A0359_v1.md#rank-filtrations) for continuity of relative inverses and supports, the comparison of maxima, the test by copies, amenable actions, graph conclusions and the abelian calculation.
In particular left supports of matrix approximants give the required regular projections.
The finite triangular list of distances in (4) controls every fixed index \(k\) once the running index exceeds \(k\).
Since \(\|P-Q\|\le1\) for projections, \(\|P-Q\|_2^2\le d(P,Q)\).
Approximating on both sides by the same fixed \(k\) thus gives (5).
For (7), the limsup along any successful double model is at most
\[
  2d(P,P^{(k)})+
    d\big(P^{(k)}_{\mathrm{left}},P^{(k)}_{\mathrm{right}}\big)
  \le 4d(P,P^{(k)}).
\]
The two copies of \(P\) coincide by normal inclusion of the subgroup algebra.
Only fixed systems enter (3) before \(k\) tends to infinity.

### Labelled blocks and simultaneous matching

Inverting the candidate lists changes the pair at \(1,h\) to \(F_j,h^{-1}F_j\).
On the event of distinct labels on the original union, symmetry gives equal probabilities for each location of the minimum.
The union has at most \(2|F_j|\) elements, so the probability of a tie is at most \(2|F_j|^2/q_j\).
This gives the stated bound with the overlap ratio of [C422, (9)](../../claims/Yin_C_A0422_v1.md#passing-between-sets-and-partitions), as checked in [R364](Yin_R_A0364_v1.md#invariant-partitions).
The right translation of all locations preserves the ordering of the candidate positions.
This rule uses Følner sets only in \(H\).

For a fixed list of \(m\) label positions, a neighborhood overlaps at most \(m^2\) neighborhoods by bijectivity.
The variance of every pattern frequency is therefore \(O(m^2/N_i)\), with the correct mean in the limit by distinctness.
There are countably many tests for each fixed \(j\), so finite simultaneous choices and a diagonal selection suffice.
Even at an erroneous model point the selected position is unique, and an anchor and position determine at most one point.
Thus the fibers really partition the model, including when their anchors lie elsewhere.
Each shape test at an anchor involves only finitely many products and label positions.
The finitely many zero-frequency shapes occupy \(o(N_i)\) points, and each positive shape has a number of blocks tending to infinity.

For \(h\in H\), agreement of the anchors gives the change of position \(f\mapsto hf\) on the good neighborhoods.
The partial change commutes with every shape permutation, so the error for commutation is bounded by the exceptional fraction at \(x\) plus that at \(Sx\).
For \(g\notin H\), a step within a block requires coincidence at its anchor of the words \(gf,f'\) for some pair in \(F_j\).
Each such coincidence has frequency tending to zero, and each anchor accounts for at most \(|F_j|\) points.

For an alternating cycle of length \(\ell\), every intermediate point is uniform for each fixed matching because the starting point is uniform and the maps are bijective.
Thus the exceptional shapes and the steps within a block cost \(o(1)\) in total.
For the remaining collision estimate expose only the past queries, without conditioning on future success or on absence of these exceptional events.
At a fresh query the unused target blocks of its shape are equiprobable in either direction.
If \(b\) is the smallest positive-shape block count, there are at least \(b-\ell\) choices.
For \(m\) previously marked blocks on the target side at most \(m\) choices hit them directly.
At most \(m|F_j|\) further choices can land in them after the next group step, since each available block offers one specified point and that step is bijective.
The bound tends to zero for fixed \(j,\ell\).
The initial step leaves its own block outside the exceptional events.
Induction now keeps the next query fresh, and the last crossing avoids the marked starting block.
This proves the claimed expectation estimate.

The [normal form](../../claims/Yin_C_A0377_v3.md#normal-form-source) reduces the remaining fixed-point tests to one vertex or these cycles.
I reused [R304 v3](Yin_R_A0304_v3.md#compatible-hnn-finding) for the Diekert–Weiß v3 source and vertex injections.
Each reduction uses only finitely many relations and normalized Hamming distance is bi-invariant.
This also controls the multiplication tests for chosen word representatives.
If (8) fails, there is a positive displacement threshold exceeded for arbitrarily large \(j\) and, for each such \(j\), arbitrarily large \(i\).
One can thus meet the finite tests at each stage while retaining the displacement.
The witness \(S_0\) can be fixed before drawing \(S\).
Both \(S\) and \(S_0S\) are uniform, so the expected sum of fixed-point fractions for the two matchings tends to zero for each fixed list of alternating tests and each fixed \(j\).
The subgroup errors are uniform in the matching and vanish as \(j\) increases.
The simultaneous choices therefore give two double approximations on the same subsequence.
The displacement of \(S_0=(S_0S)S^{-1}\) is at most the sum of the other two displacements by isometry, contradicting (7).
For \(G=H\) the alternating tests are empty and the same argument applies.

### Repeated projections and the lamp representation

I checked [Polishchuk and Ryan, arXiv v1, pp. 6–7](../../literature/pdf/PR26--arxiv-v1.pdf#page=6), including the proof of Theorem 3.1 and Corollary 3.3.
Their symmetric distance \(\delta\) is \(N_i d_i\) here and is twice the one-sided defect on a single orbit.
The average symmetric distance is submodular by the intersection inequality, so the join of any two minimizers minimizes.
The maximal dimension minimizer is therefore unique and invariant.
Its distance to \(p\) equals its average distance, bounded by the value at \(p\), also for a singleton orbit.
This proves the weaker bound used here directly.

Within one shape, permutation invariance makes diagonal blocks equal and off-diagonal blocks equal.
All components from this shape to other shapes annihilate its sum-zero space by invariance under the source permutations alone.
The difference of the two common blocks therefore acts there as an orthogonal projection on the multiplicity factor once \(b_T\ge2\).
Replacing the remaining part changes rank by at most the dimension of the constant directions plus that of the exceptional shapes.
After division by \(N_i\) this vanishes for fixed \(j\), proving (9).

For the wreath product the chosen finite lamp set contains every required conjugate of a multiplier's lamp support.
Left multiplication above each retained position permutes all lamp choices, so the boundary estimate in the acting group proves amenability.
Writing group elements as \(xa\) makes \(h\) send \(x\) to \(hx\) and a lamp at \(y\) act through the character at \(x^{-1}y\).
Inverting the character indices thus gives \(y^{-1}x\).
For position \(f\) at \(x\), all tests for the same block use labels at \(t^{-1}f'f^{-1}x\) with \(t,f'\in F_j\).
Finite character expansions give their diagonal indicators in the group ring, and translating by \(f'f^{-1}\) then implements the required entry.
The resulting operator is the orthogonal sum on the actual partition in each fiber.
The expected diagonal at the identity gives the group trace by integration of nontrivial characters.

At fixed \(j\) the finitely many projection blocks have a common norm-convergent subsequence.
Every trace of a fixed word with subgroup matrices uses finitely many tests of the labels and endpoints, so converges along that subsequence.
To pass to \(P\), splitting the squared error against \(P,I-P\) proves the clamp inequality even for noncommuting \(A,P\).
Uniform polynomial approximation on the common coefficient interval gives the bound two on all models by using literal adjoints.
For each fixed expression the group-relation errors have vanishing rank and bounded norm, so (5) controls its error against \(P_i\).
Telescoping gives the mixed moments of the two projections.
For their difference \(Z\), the polynomials \(I-(I-Z^2)^k\) increase to its support since \(\|Z\|\le1\).
Each trace is bounded by the rank in the model.
Taking the liminf before the supremum over \(k\) gives (10), avoiding any assumption of rank continuity for norm limits.

### Descent and graph consequences

The regular action of each amenable lamp group \(B\) has trivial stabilizers, so C417 part 3 supplies equality for \(H\le B\).
Its value functions agree at every parameter by continuity, including \(1/2\) even if optimizers tie.
The infimum over projections in \(E_H\) is thus bounded above by each \(\operatorname{rk}_B(P-V)\).
That infimum is independent of \(j\) and of the extracted subsequence, so (8)–(10) force it to vanish.
Rank closure gives the assertion for \(P\).
The graph projection of an affiliated \(x\) has first column \((a,xa)^{\mathsf T}\) with \(a:=(I+x^*x)^{-1}\) an affiliated unit.
The right product \((xa)a^{-1}\) recovers \(x\) in \(E_H\).

For arbitrary cardinality the countably many labels in the approximants and Fourier supports of the bounded graph entries suffice.
The subgroup expectation fixes each such entry, and the ranks of approximations are unchanged on restriction.
Splitting a Følner set into right cosets and averaging the sum of the boundary ratios for a finite test gives amenability of the smaller subgroup.
For torsion-free abelian \(H\), each nonzero group-ring element has full support by the Laurent polynomial test on a finitely generated subgroup.
Its fraction field is regular and rank discrete, giving \(E_H\) exactly.
This strengthens the [field assertion](../../claims/Yin_C_A0452_v1.md#statement) reviewed in [R394](Yin_R_A0394_v1.md#haar-measure-on-commuting-projections).

For a countable base the double construction can be repeated over the same \(H\).
Normal form embeds every smaller finite collection of copies and preserves reduced syllables under enlargement from \(G_0\) over \(G_0\cap H\) to \(G\) over \(H\).
Thus each finitely generated subgroup of the amalgam \(\Omega\) of countably many copies sits in such a sofic subamalgam, including for uncountable \(G\).
Consequently \(\Omega\) is sofic and the proved intersection applies to \(H\le\Omega\).
This gives precisely the hypothesis of C417 part 1 for the original pair, yielding the filtration comparison, expected supports and algebraic tensor injection.

Every incidence in the stated graph now qualifies, including both maps at an HNN edge.
C417 part 2 applies to arbitrary connected graphs and returns to the original regular rings when each edge ring is rank closed.
A finite denominator gives the required positive rank gap separately at each edge.
For torsion-free vertices with integral nullities this gap is one by subgroup inheritance, and \(\sum_v\Lambda(G_v)=\mathbb Z\).
A finite cyclic subgroup fixes a vertex by taking the center of its finite orbit hull on the tree without inversions.
I used [R341 v3](Yin_R_A0341_v3.md#whole-finding) for the [tree conventions](../../claims/Yin_C_A0399_v3.md#classes-and-tree-actions) and [Lück and Linnell, Theorem 2.3(3)](../../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) with complex coefficients.
The actual division closure is then a division ring, yielding the domain assertion and equality with the regular closure also on the indicated finitely generated subgroups.
For [C131](../../claims/Yin_C_A0131_v1.md#which-rationality-is-detected) I used the [independent verification in R172 v2](Yin_R_A0172_v2.md#free-factors-sources-and-limits).
The unrestricted equation detects regular closure for each affiliated input with existential witnesses for that same input, so it detects division closure in these cases.
These conclusions leave the universal contracts of [A0001](../../tasks/Yin_T_A0001_v1.md#contract), [A0002](../../tasks/Yin_T_A0002_v1.md#contract) and [A0003](../../tasks/Yin_T_A0003_v3.md#contract) open.

### Source coverage

The sources are adequate for the stated uses.
I accept JZ19 Theorem 1.3 at the checked scope, retaining the [journal inspection](../literature/JZ19/Yin_U001.md#jz19-u001), its [constant-function qualifications](../literature/JZ19/Yin_U001.md#constant-function-defect) and the [distinct-parameter completion](../literature/JZ19/Yin_U001.md#lemma-910-2-completion) with [R3](Yin_R_A0003_v1.md#whole-argument-finding).
The proof uses the fixed-matrix theorem only.
I checked [Elek and Szabó, arXiv v2, Theorem 1, p. 2](../../literature/pdf/ES10--arxiv-v2.pdf#page=2) for the attribution of soficity over arbitrary amenable subgroups.
The simultaneous matching assertion was checked directly above.
I reused the other indicated source inspections at their original depths and did not repeat whole external proof audits or investigate priority.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Sofic descent](#sofic-descent) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Sofic descent](#sofic-descent) | [Statement](../../claims/Yin_C_A0454_v1.md#statement) | All group and matrix quantifiers in (1), the field equality, the graph assertions and the conditional conclusions in (2). |
| [Sofic descent](#sofic-descent) | [Argument](../../claims/Yin_C_A0454_v1.md#argument) | Whole proof, (3)–(10), simultaneous models, subgroup descent, arbitrary cardinalities and graph applications. |
| [Sofic descent](#sofic-descent) | [Sofic rank approximation](../literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | Theorem 1.3 for every fixed complex system, including the two copies and changes of word representatives. |
| [Sofic descent](#sofic-descent) | [Coordinate images](../../claims/Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) | Relative inverse equations, images and intersections in affiliated modules. |
| [Sofic descent](#sofic-descent) | [Rank closure and graphs](../../claims/Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Projection approximation, distance and maximizers, copies, amenable actions, graph conclusions and the Laurent polynomial calculation. |
| [Sofic descent](#sofic-descent) | [Subgroup inclusion](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Trace, supports, rank and actual affiliated inverses. |
| [Sofic descent](#sofic-descent) | [Normal forms](../../claims/Yin_C_A0377_v3.md#normal-form-source) | Amalgam reductions, embeddings and unrestricted cardinality. |
| [Sofic descent](#sofic-descent) | [Finite orbit](../../literature/pdf/PR26--arxiv-v1.pdf#page=6) | Theorem 3.1 and Corollary 3.3, symmetric distance and minimization in the finite-dimensional case. |
| [Sofic descent](#sofic-descent) | [Spectral powers](../../claims/Yin_C_A0449_v1.md#approximation-in-the-marked-topology) | Identity (6) and its use for kernel and image projections with normalized model traces. |
| [Sofic descent](#sofic-descent) | [Tree action](../../claims/Yin_C_A0399_v3.md#classes-and-tree-actions) | Torsion and vertex stabilizers for arbitrary graphs. |
| [Sofic descent](#sofic-descent) | [Division criterion](../../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | Integral ranks for complex matrices on torsion-free groups and the actual division ring. |
| [Sofic descent](#sofic-descent) | [Unrestricted equation](../../claims/Yin_C_A0131_v1.md#which-rationality-is-detected) | All affiliated inputs with the stated existential witnesses for finite markings. |
| [Sofic descent](#sofic-descent) | [Soficity of amalgams](../../literature/pdf/ES10--arxiv-v2.pdf#page=2) | Theorem 1 for arbitrary amenable amalgamation as attribution. |
| [Sofic descent](#sofic-descent) | [Sampling](../../claims/Yin_C_A0422_v1.md#passing-between-sets-and-partitions) | The overlap ratio (9) and the separate finite-label tie bound. |
| [Sofic descent](#sofic-descent) | [Abelian field](../../claims/Yin_C_A0452_v1.md#statement) | The earlier field assertion as a comparison only. |
