---
author: Yin
---

# Independent review of graph groups over a sofic group and restricted permutation products

## Whole finding

At 2026-12-12T18:50 UTC a separate agent for Yin reviewed the entire [working candidate dated 2026-12-12T18:47](../../claims/Yin_C_A0377_v8.md#decision-sofic-ambient).
I took no part in development or repair.
I received the fixed candidate, review instructions and execution conditions, without drafts, development discussions, author defenses or previous verdicts on this candidate.
I formed my findings from the contracts, statement, argument and mathematical inputs before consulting the independent reviews of the two supporting claims.
I checked both new applications of the finite permutation result and the changed hypotheses throughout the graph argument.

I found no unresolved mathematical gap in the graph assertion, its examples and consequences, or (2).
The result requires the stated hypotheses on \(P\), and the graph construction retains a single finite auxiliary image.
It gives partial answers to [A0001](../../tasks/Yin_T_A0001_v1.md#contract), [A0002](../../tasks/Yin_T_A0002_v1.md#contract) and [A0003](../../tasks/Yin_T_A0003_v3.md#contract).
It leaves the three universal questions open.

### Detection and simultaneous embeddings

After restriction to \(\phi(\Gamma)\), every separating homomorphism in (1) still works for its chosen incidence and element.
The finite products retain each exclusion once its factor appears, including exclusions detected by \(\rho\) alone.
All edge kernels agree in the two orientations by conjugacy in \(Q_l\times F\).
In a reduced based loop of positive edge length only finitely many inverse-edge pinches have to be excluded.
Thus its nonempty edge sequence survives on a tail.
An element of \(K\) with nonidentity \(\phi\)-image already survives in the acting coordinate.
Every other nonidentity element of \(K\) has positive reduced length by vertex injectivity, and its image at level \(l\) lies in \(L_l\).
This argument works even with an empty list of exclusions.
It requires no separation of arbitrary vertex elements by the \(q_l\).

The original vertex stabilizers are torsion-free, and a finite cyclic subgroup fixes a vertex by taking the center of the finite hull of an orbit in the tree without inversions.
At each finite level \(L_l\) misses every conjugate vertex stabilizer and has finite index, hence acts freely with finite quotient graph.
This gives precisely the finite-rank free kernel needed here.
Surjectivity of \(\gamma_l\) identifies \(K_l\) with the kernel of the \(F\)-coordinate, so \(\gamma_l(A_0)\) embeds under the remaining projection \(p_l\).
The right multiplier in v7 (6) is unique, and cancellation gives \(c_{gh}(x)=c_g(x)c_h(xp_l(g))\), also off \(p_l(K_l)\) since that complement is invariant under right shifts by the image.
This agrees with the left action on functions induced by \(u\cdot x=xq_l(u)^{-1}\).
The cocycle is trivial on \(\gamma_l(A_0)\) and evaluates to \(g\) at the identity for \(g\in L_l\).
Hence the two diagonal homomorphisms are injective and agree on the entire intersection \(A_0\).

Each word in the diagonal generators has the same acting element at all levels.
For a finite prefix, embedding each \(L_l\) in one free group by its basis and using that embedding on every coordinate of \(Q_l\) respects the permutation action.
The disjoint union is finite and invariant component by component.
Thus C393 applies with one acting group, including when some kernels are trivial.
The finite marking exists by finite index and finite vertex generation.
Each nonidentity word is detected in one coordinate and hence in every subsequent prefix.
The prefix groups give soficity and integral ranks at the limit as explained below.
Torsion-freeness follows coordinatewise.

### Ranks in the ambient graph and at its vertices

I checked the reused steps of [v7](../../claims/Yin_C_A0377_v7.md#argument) against the new embeddings, using its [independent review](Yin_R_A0304_v7.md#whole-finding) for the unchanged inputs.
Subgroup representations are direct sums over right cosets, preserving supports, inverses and the trace at the identity.
Consequently \(D(K)\) and \(D(M)\) are division rings by the torsion-free division criterion.
The normal finite-index hypothesis gives semisimplicity of \(D(\Gamma)\) by LL18, Lemma 2.9.
Matrix regularity and uniqueness of relative inverses in the affiliated ring put actual kernel and range projections and finite joins in the corresponding matrix rings.
The \(d\) left cosets of \(K\) represent entries over \(D(K)\), since a matrix singular over that division ring would retain a nonzero kernel column in the affiliated ring.
Each diagonal coset trace of a projection equals its identity trace by right translation.
The represented rank is integral and equals \(d\) times the original rank.

The cosets of \(A_0\) in \(A\) inject into \(\Gamma/K\).
Expanding first in \(A\) and comparing the identity columns over \(K\) therefore gives exactly the coefficients in \(D(K)\cap U(A_0)\) of v7 (9).
For an affiliated difference \(y\) with zero column, the bounded transform \((1+yy^*)^{-1/2}y\) also has zero column and kills the identity vector, proving uniqueness.
Normality and spectral calculus extend the agreement of the two embeddings to \(U(A_0)\).
The image of a vertex matrix under \(\beta\) thus lies over \(D(M)\) by applying \(\alpha\) to its coefficients, giving integer rank by division-ring elimination.
This never requires an intersection formula for arbitrary subgroup division closures.

Joining copies along an incidence preserves the entire image of \(\rho\) and every new incidence inherits (1).
There cannot be \(dN+1\) successive strict increases of joins of trace at most \(N\).
After the first equality, permuting later copies gives domination of every copy.
The full join can then be taken on two disjoint lists, whose generated groups intersect in \(C\) by normal form.
Fourier support puts it over \(\mathcal N(C)\).
Faithfulness and bimodularity identify it with the least edge projection dominating the original projection.
For \(a\ge0\), vanishing of the compression to \(1-q\) is equivalent to \(s(a)\le q\), giving the same argument for positive diagonal blocks.
Successive enlargements keep the preceding coefficients and denominator.

In v7 (11) the meet of the two full-space kernel projections after restriction is \(e+1-Q\), with full expected support even at \(Q=0\).
The [free projection argument](../../claims/Yin_C_A0007_v13.md#free-vertex-projections-with-a-common-kernel-of-full-expected-support) adjoins the spectral cut below \(t\) to both projections, making the expectation of the meet at least \(t/2\).
The shifts in BBL21 vanish by bimodularity at that invertible expectation.
Its trace formula gives full join, and the original trace deficit tends to zero with the trace of the cut.
Subtracting the extra kernel trace and identifying the bounded graph with the original kernel gives (11).
Linearizing a product adds a determined coordinate \(vx_j\), preserving kernel dimension by polar decomposition.

At a tree edge the two restricted rows use smaller selected subgraphs, with the same recovered \(Q\) permitted on both sides.
At a nontree edge Ueda's model uses \(t^{-1}C_1t=C_2\), so the second factor has matrix unit \(t e_{12}\) and the two diagonal expectations are exactly those used in the proof.
The first restricted row uses the smaller subgraph.
Conjugating the second restriction gives \(Q_1\) and \(tQ_2t^{-1}\) over the first incident subgroup in one enlargement.
The vertex calculation gives both block traces and the second rank.
The initial single corner contributes \(n_0\) extra kernel dimensions under the unnormalized trace.
All induction calls reduce the selected edge count independently of ambient growth.

The resulting division ring contains \(\mathbb C\Gamma\), and its scalar kernel projections are zero or the identity.
The [finite-rank criterion](../../claims/Yin_C_A0131_v1.md#which-rationality-is-detected) therefore identifies the unrestricted equation with membership in \(D(\Gamma)\) for every affiliated input, with the same existential fraction witnesses and any finite generating marking.
The fold and the trivial stable-letter images preserve both inclusions of each separable subgroup, exactly giving (1) with \(F=1\) for the displayed examples and any finite number of loops.

### Sofic models and the infinite set

I checked [C393](../../claims/Yin_C_A0393_v1.md#argument) and reused its [independent finding](Yin_R_A0334_v1.md#finding) at the unchanged finite-action scope.
In particular the degree-zero division ring forces divisibility of filtered left dimensions by the order of the finite action image.
The \(m_0\)-th forward difference eventually counts occupied components, forcing all components in a nonzero ideal and ruling out a nonzero annihilator by projection away from the identity component.
At the minimum weight and maximal ordinary degree, a quadratic choice would exceed the sum of the two maximal degrees.
Thus the leading moment product retains the permutation and the cocycle in their given order.
The normal extension with torsion-free nilpotent quotient supplies actual affiliated fractions before left and right Ore clearing.
Using the same separating map on all coordinates then gives the finite-action assertion, including free groups by the signed syllable coefficient in the truncated expansion.

For finite-index ascent of soficity the inverse of the permutation for \(a\) uses the inverse word from the preceding coset \(x\bar a^{-1}\).
The successive factors lie in \(K\), and their product telescopes in \(\Gamma\) to \(s(x)w s(x\bar w)^{-1}\).
For a fixed ball, all resulting words for all initial cosets lie in one finite ball of \(K\).
At a good model point their fixed-point tests are simultaneous.
A moving coset precludes fixation, and a returning coset tests a conjugate of the original word.
This proves the assertion without requiring exact relations in the finite models.

In (2) restriction to the subgroup \(P_0\) replaces each stabilizer \(J\) by \(P_0\cap J\).
An element of \(P_0\) outside that intersection is separated even from the image of \(J\) by the original map.
Finitely many supports and values suffice, and the restricted base on the selected orbits contains every word in the chosen generators.
Distinct points \(xJ,yJ\) in a given orbit are separated by testing \(x^{-1}y\), and distinct orbits stay disjoint.
Every coordinate contribution in a marked word is translated by its acting prefix, including for inverse letters.
Injectivity on these finitely many positions preserves all equalities of positions and the ordered product within each one.
Thus the marked subgroups have exactly the desired identity tests through the chosen radius, even for nonabelian \(H\).
No map multiplying together arbitrary colliding coordinates is needed.
The empty base gives \(P\), and residual finiteness of \(P\) gives both soficity by finite regular actions and separability of the trivial stabilizer for the regular action.

### Sources and limits

I checked JZ19, journal pp. 466–470, directly, including the rendered fixed-point condition on p. 469 and Corollary 1.4 on p. 470.
Agreement on successively larger word balls gives marked convergence and allows the sofic tests to be transferred from a sufficiently late group.
In both limit applications the approximating groups are sofic and each matrix lifts to one fixed complex word matrix.
Inversion on the group basis and transposition give the right-multiplication convention without conjugating coefficients or changing the diagonal trace sum.
Convergence of these integer ranks forces integrality of the limit.
The finite quotient step is also a special case of the amenable-extension permanence recalled in [CD11, p. 101](../../literature/pdf/CD11.pdf#page=1), used here for attribution only.

I checked the [constant-function qualifications](../literature/JZ19/Yin_U001.md#constant-function-defect) and the [distinct-parameter completion](../../claims/Yin_C_A0002_v1.md#argument) with its [review](Yin_R_A0003_v1.md#whole-argument-finding).
Nonzero constants contribute no zeros, and infinitely many distinct constants already stay distinct at each place.
The bounded cutoff maps into the full tensor product give the centralizer bound for the distinct eigenvalues actually summed.
The [historical citation question](../literature/JZ19/Yin_U001.md#exact-rank-to-length) does not leave the mathematical extension formula unsupported.
For the unchanged inputs I used the cited reviews and source records at their inspected editions, including the [BBL21 trace calculation](../literature/BBL21/Yin_U001.md#trace-calculation-in-the-preprint) with \(X_j-b_j\) and the normality restriction in [corrected Sch00](../literature/Sch00/Yin_U001.md#correction-and-application-boundaries).
I accept the established external statements at these scopes.
I found adequate source evidence for the proof inputs and did not re-audit the complete external papers or their foundations.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole finding](#whole-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole finding](#whole-finding) | [Statement](../../claims/Yin_C_A0377_v8.md#statement) | All finite graphs under (1), examples, torsion-freeness, soficity, complex ranks, domain and deletion consequences, and (2) with the stated separability and finite-set hypotheses. |
| [Whole finding](#whole-finding) | [Argument](../../claims/Yin_C_A0377_v8.md#argument) | Whole proof including both marked limits, diagonal acting group, compatible embeddings, induction in enlarged graphs, finite-index models and ordered coordinate products. |
| [Whole finding](#whole-finding) | [Graph proof](../../claims/Yin_C_A0377_v7.md#decision-reviewed-auxiliary-quotient) | Quotient graphs, equations (4)–(11) with the changed inputs, subgroup ranks, both induction steps and implications for the domain and unrestricted equation. |
| [Whole finding](#whole-finding) | [Finite permutation products](../../claims/Yin_C_A0393_v1.md#decision-reviewed-permutation-products) | Assertion 2 for the finite disjoint unions carrying free groups and the finite images of the selected orbits with the common base group. |
| [Whole finding](#whole-finding) | [Sofic limits](../literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | Finite right-action tests, subgroup and matrix normalization and Corollary 1.4 for fixed complex word matrices in sofic marked approximations. |
