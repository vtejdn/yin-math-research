---
author: Yin
---
# Independent review of the density of large coordinate intersections

## Finding

At 2026-12-13T19:58 UTC I independently reviewed for Yin the entire [open candidate C486](../../claims/Yin_C_A0486_v1.md#decision-initial) dated 2026-12-13T19:55 UTC, unfiltered Git blob `b269b2e5e184b3db480e5b3156d9a53835641904`.
I was a separate Codex reviewer with no role in developing the proof.
I received the fixed input, the scope and the source locators without the development discussion, author defenses or prior review conclusions.
I formed my findings from the candidate, the original question and the mathematical inputs before consulting [R425](Yin_R_A0425_v1.md#finding) and [R426](Yin_R_A0426_v1.md#finding) for the unchanged upstream proofs and an unrelated review for formatting.

The argument establishes both bounds in (1) and the successive limits in (2).
The expectation bound can be vacuous at small admissible ranks.
The positive density conclusion concerns fixed cardinality thresholds as the rank increases.
It gives no positive relative size inside the cells and leaves the soficity question in [A0007](../../tasks/Yin_T_A0007_v1.md#contract) open.

### Models and pairwise estimates

The proof of [C483, part 4](../../claims/Yin_C_A0483_v1.md#component-estimates-under-soficity) starts with soficity of \(H_m\) alone.
All word tests, the limiting representation and the variance estimate there use just this stage.
The full hypothesis on \(H\) suffices to supply those tests for every stage by restriction.
The commuting coordinate images are quotients of the same finitely generated Kazhdan group by the same kernel.
The four rows of C483 (4) cover every ordered label pair at distinct indices, so the product permutations represent a conjugate copy of \(K\) up to vanishing Hamming error.
The combined image is a quotient of \(K\times K\), hence Kazhdan by the commuting fixed-space projections and pullback.
Repeated generator images can use one representative since the associated permutations agree up to vanishing error.
The nontrivial image of the finitely presented \(P\) in \(K\) would map trivially into any LEF quotient by the relator prefix argument.
It cannot then lie in a finite kernel because \(P\) has no nontrivial finite quotient.
These facts give all the hypotheses of [C484 (1)](../../claims/Yin_C_A0484_v1.md#consequences-for-two-commuting-actions), including for the original partitions after combined edits.

In the expanding case the three product estimates in [C484 (8)](../../claims/Yin_C_A0484_v1.md#intersections-in-a-common-expanding-model) hold without any conditioning.
Indeed, for the first and diagonal labels, simultaneous transport of their count table preserves the diagonal label and permutes the first label up to \(o(|V|)\) errors.
Normalizing the rows costs at most twice the total absolute count error in the size-weighted mean.
The row histogram is also invariant up to vanishing mean error under the first system, hence under the second by the product identity.
Combined expansion gives the product law, and the same argument applies to the other two tables.
Each factor-two failure costs at least half the observed count in absolute error.
Since the two intersections with \(D\) contain \(v\), the resulting inequalities give
\[
 d_0\ge \frac{v_0}{2\min(a_0,b_0)}
       \ge \frac{\max(a_0,b_0)}{4k_0}.
\]

### Transfer to a combined component

If the bad event in (4) has mass at least \(p>0\), combined components with conditional mass at least \(p/2\) have total weight at least \(p/2\).
In each old system the total mass outside the largest combined part of each cell is negligible by the crossing-edge estimate.
For a slowly vanishing \(\epsilon\), the old cells with less than \(1-\epsilon\) of their mass in their largest combined part have negligible total mass.
Discard these cells and the points outside the largest parts of the remaining cells.
Thus selection within that positive weight retains all three containment estimates, the edits, commutations and increasing finite lists of word tests with vanishing errors.

For the selected component \(W\), old cells with at least \(1-\epsilon\) of their mass there have total outside mass at most \(\epsilon |W|/(1-\epsilon)\) in each system.
Bounded degrees therefore control the boundary term in the reverse coloring of old cells by new labels.
The two largest-color estimates give mutual matches with total symmetric difference \(o(|W|)\), including this outside mass.
Consequently each matched size differs by a factor at most two except on \(o(|W|)\) points.
Among successfully matched vertices, each new pair corresponds to a unique old pair.
Every additional vertex of its new intersection is exceptional for a matching and can affect at most \(J\) old vertices on the event.
With \(J\) fixed this loses \(o(|W|)\) points.
Writing primes for new sizes, the retained event would satisfy
\[
 k'_0\le J,\qquad
 d'_0\le 2d_0<\frac{\max(a_0,b_0)}{8J}
                 \le\frac{\max(a'_0,b'_0)}{4J},
\]
contradicting the expanding estimate on a positive fraction.

### Moving thresholds and concentration

For fixed \(T>0\) the mean varies continuously from zero to one as the threshold increases, since each model is finite and all sizes are positive.
Transport by the conjugating word matches the coordinate and diagonal cells in both directions up to total error \(o(|V_n|)\).
Weighting by source size gives a ratio tending to one in probability.
The log differences therefore tend to zero in probability, and the common Lipschitz bound \(1/T\) and range \([0,1]\) give (5) for any chosen thresholds.
On the small-intersection event, (4) bounds \(X_D\) by the smaller coordinate value plus \(\log(16J)/T\) outside negligible errors.
That smaller value equals the product when one value is one.
Otherwise both log sizes exceed \(u_n\), so \(\log d_0\le u_n+T\) implies \(d_0\le e^T\min(a_0,b_0)\).
By (3) with fixed \(L=e^T\), the intersection of this exceptional event with \(k_0\le J\) has vanishing unconditional probability.

Each first label occurs \(2(m-1)\) times, so the average left side of (6) in expectation is \(1/2+o(1)\).
Charging one for the complementary event \(k_0>J\) costs exactly \(\mathbb E Z_n\) after averaging over pairs.
Adding the missing nonnegative products gives the factor \((2m)^2/(4m(m-1))=m/(m-1)\).
The second moment of \(F_n\) has upper limit at most \(1/4+v_m\) by C483 (3).
Taking \(n\) to infinity before \(T\) gives the claimed lower bound since \(1/2-m/(4(m-1))=1/4-1/(4(m-1))\).

For a permutation matching both partitions off \(r\) vertices, the transported count table has absolute error sum at most \(2r\).
Each threshold crossing uses at least one unit of this error and has at most \(J\) successfully transported vertices.
The test can thus change on at most \((1+2J)r\) points.
This applies to each coordinate generator, using its own edited cells and commutation for every other label.
It gives \(B\)-invariance in the limit.
For a Nielsen move only a fraction \((4m-6)/(m(m-1))\le4/m\) of the pairs touch the two indices, so the normalized \(L^2\) displacement is at most \(4/m+o(1)\).

Along the variance subsequence the centered translates are uniformly bounded and mean zero.
The word tests make left translation preserve their limiting Gram matrix, and the ambient Poincaré inequality of C483 passes from each finite linear combination to the completion.
This excludes invariant vectors there.
Pulling back to \(N_m(G)\) permits the compressed gap on the \(B\)-fixed vector, whose squared norm is the variance limit.
The gap is positive already at \(m=46\), and the unnormalized symmetric energy is bounded by \(\tfrac12\,4m(m-1)(4/m)^2=32(m-1)/m\).
For fixed \(\delta>0\) and all sufficiently large \(m\), the mean eventually exceeds \(1/4-\delta/2\) as \(n\) increases.
On \(Z_n<1/4-\delta\) the squared deviation is then at least \(\delta^2/4\).
The upper limit of this probability is bounded by \(4/\delta^2\) times the variance bound, which tends to zero with \(m\).
The argument requires no uniform rate in \(n\) across ranks.

### Source coverage

Restoring the initial selector and removing the later decision in C483 reproduces the candidate blob inspected in R425.
The C484 input had unfiltered Git blob `425c8df0ded2e24dc325547efc93b2ee31269de7`, exactly the candidate inspected in R426.
I used those findings for the upstream quotient construction, spectral input and coloring criterion and checked the interfaces above.
I checked AT26, arXiv:2608.05362v1, Definitions 2.1–2.2 and Theorem 2.5 on pp. 3–4, including the labeled edits on the same vertices and fixed singleton leftovers.
I also checked KT26, arXiv:2608.06222v3, Lemmas 2.4–2.5 and their proofs on pp. 4–5 for multigraphs with multiplicities.
I accept these inputs at the stated scopes and found no missing substantive source input.
I did not re-audit the proof of the labeled decomposition or the full external proofs underlying C483 and C484.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0486_v1.md#statement) | All expanding models and coordinate decompositions at fixed rank, fixed cardinality threshold, both bounds and successive limits. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0486_v1.md#argument) | Whole proof including the combined component, both size tests, threshold averaging, variance and concentration. |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A0486_v1.md#decision-initial) | Open candidate and declared dependencies at the inspected revision. |
| [Finding](#finding) | [C483](../../claims/Yin_C_A0483_v1.md#decision-reviewed-nielsen-quotient) | Coordinate images, conjugation, compressed gap and fixed-stage variance proof with moving Lipschitz functions. |
| [Finding](#finding) | [C484](../../claims/Yin_C_A0484_v1.md#statement) | Finite-kernel obstruction and (1) for the original three systems with combined edits. |
| [Finding](#finding) | [Pair laws](../../claims/Yin_C_A0484_v1.md#intersections-in-a-common-expanding-model) | Unconditional use of (8) on the connected expanding models. |
| [Finding](#finding) | [Component selection](../../claims/Yin_C_A0484_v1.md#passing-to-an-expanding-combined-component) | Relative containment, mutual matching and bounded intersection transfer. |
| [Finding](#finding) | [AT26](../../literature/pdf/AT26.pdf#page=4) | Theorem 2.5 for the diagonal, combined graph and restrictions to selected components. |
| [Finding](#finding) | [KT26](../../literature/pdf/KT26--arxiv-v3.pdf#page=4) | Lemmas 2.4–2.5 used through C483 and C484 for largest colors and histogram estimates. |
| [Finding](#finding) | [R425](Yin_R_A0425_v1.md#finding) | Unchanged upstream construction and spectral input of C483. |
| [Finding](#finding) | [R426](Yin_R_A0426_v1.md#finding) | Unchanged coloring criterion and diagonal obstruction of C484. |
