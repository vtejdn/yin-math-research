---
author: Yin
---

# Independent review of ordered exchanges at a second site

## Finding

At 2026-12-26T16:17 UTC an isolated agent for Yin independently checked the full [statement](../../claims/Yin_C_F0630_v1.md#statement) and [argument](../../claims/Yin_C_F0630_v1.md#argument) of the candidate dated 2026-12-26T16:11.
The reviewer had no part in developing the proof and received the fixed candidate, its necessary inputs and the review instructions without prior findings or proposer discussion.

**Verdict.** The argument establishes the stated claims under the hypotheses in each part.
I found no mathematical gap requiring repair.
The almost sure estimate is on the original sample.
The finite return argument requires a bound on the error within the exterior event, and the conclusion for groups uses the positive lower bounds on event probability and density of positive centers together with the bounded alphabet.
The digit example limits an inference from counts alone.
Joint prescription in the two orientations and the first singular direction remain open.

### Adaptive sampling and the interpolation estimate

Fix the constants, a regular compact set, the response data allowed by [the single orientation estimate](../../claims/Yin_C_F0626_v1.md#statement) and a positive tolerance \(\delta\).
The data may depend on the sample but are common to the tested centers, apart from the allowed deletions and edge rows.
At \(t\), removing \(u\) and inserting \(j\) gives \(s\), so the row from \(s\) to \(t\) has weights \(+d_{iu},-d_{ij}\).
The column uses the reversed edge weights.
For data witnessing \(B(t)>\delta\), the sampled bad fraction has mean above \(\delta\) and is at most one, giving probability at least \(\delta/2\) of a fraction at least \(\delta/2\).
Equivalently one can take the existence of a witness for the sampled failures, with a union over the site sets.
At fixed size the orders, supports and deletions give finite choices, and the remaining tests admit the cited real polynomial formulation.
A compact set in a regular chart can be covered by finitely many closed boxes inside that chart.

For \(h=\lfloor\tau n\rfloor\) selected failures with \(k\) exchanges each, the centers avoid all their leaves, even when some leaves are shared.
One can avoid the bounded source sites and take \((1+2k)\tau<\beta/2\) in the [fresh column selection](../../claims/Yin_C_F0626_v1.md#rectangle).
For each fixed selection of indices every exposed edge used for a weight or a retained mark then has both endpoints outside \(J_1\).
Independence of the full unordered edge records leaves the original law on the fresh rectangle.
On the common array tests the selected failures yield relaxed witnesses.
After bounding the sampling probability one keeps those witnesses and the required marks, dropping the other graph and selection restrictions.
The conditional probability estimate for the witnesses uses the fresh law without conditioning on the common tests.

In particular, the leaf matrices in (21) are unchanged when solving for the selected target coordinates.
The fixed channel maps and exposed weights give the same bounded degrees in the old variables, and the gain per selected site in (18) is still \(b-d+1-s_0-M_0-s_1\ge1\).
A deletion pattern adds coordinate rows from a fixed finite list.
Thus the [conditional interpolation count](../../claims/Yin_C_F0626_v1.md#rank) applies for arbitrarily large fixed \(A\), including at the stated precision.
For fixed ordered positions the sampling probability is at most \([C_k(b_n n)^{-k}]^h\) times the product of the indicators of the \(kh\) required marks.
These are distinct edges with joint probability at most \((b_n/n)^{kh}\).
Taking the conditional bound \(e^{-An}\) first, then integrating the indicators and summing the positions, gives at most
\[
 e^{-An} n^{2kh}[C_k(b_n n)^{-k}]^h(b_n/n)^{kh}
 =e^{-An}C_k^h .
\]
This covers independent uniform ordered choices of marked and unmarked tuples and the single exchange allowing a self-loop.
The remaining discrete costs, including at most \(4^n\) site choices, have fixed exponential rate independent of the interpolation degree.
Summability on the common tests, their eventual almost sure validity and countably decreasing tolerances suffice for any coupling across sizes.

### Returning from the same member

Here the graph is fixed before sampling the product of marks.
The exchanged row keeps its degree, so the two endpoints have equal probability, equal transition weights and the same activity at that center.
Qualification is symmetric.
After division by \(p\), imposing score order, excluding equality and dropping failures at the arrival member leave mass at least
\[
 R/2-2/(cn)-\mathbb E[B(t)\mid t\in\mathcal F]\ge r/4
\]
for large \(n\).
The last subtraction uses reversibility after keeping membership of \(t\) alone.
In particular there is no further factor of \(1/p\) on the conditional error.
For a base realizing that average, weights \(1/d_i\) sum to at most \(n\).
The marks of conditional success probability at least \(r/8\) therefore carry weight at least \(rn/8\), giving the claimed mark count.
Each has at least \(rcn/16\) successful leaves, so the proposed draws miss any given set with probability at most \(n^{-4}\).
Taking the base minus its alternative gives the required positive distinguished coefficient.

Given the degree, the other rows and the residual marked set, the removed and reinserted symbols are independent uniform on the same alphabet.
Thus the qualified mass before normalization is the sum of the expected squared conditional label probabilities.
Cauchy–Schwarz bounds it below by \((\sigma np)^2/(nM)\), giving (3).

### Common groups and the primary cube

For an active row the \(2a\) symbols conditional on the residual set are uniform without replacement.
Under independent draws the box inequality applies separately to the indicator of each successful label with repeated symbols excluded within a corner.
The label events for the whole cube are disjoint.
Removing collisions anywhere among the \(2a\) symbols costs \(O_{a,c}(1/n)\).
Jensen's inequality over the conditioning variables and the labels gives the stated \(M^{1-2^a}(\sigma p)^{2^a}\) lower bound up to this loss.
The event that every corner meets the membership and label conditions is invariant under pair swaps, so the base is a score minimum on at least a \(2^{-a}\) fraction of it, including ties.
Each nonempty subcollection of size \(k\) has the reversible marginal law of \(k\) exchanges before these restrictions.
Retaining only arrival membership when charging each rejection costs at most \(p\delta\) per subcollection.
The resulting success probability \(\gamma\) stays bounded below for sufficiently small fixed \(\delta\).

In an active row every complete group in a uniform ordering has the tested marginal law.
The sum of conditional success probabilities over all such groups has expectation at least \(c_1\gamma nb_n/(2a)\) and is bounded by \(2nb_n/a\).
Consequently a positive fraction of the orders and members have at least \(c_1\gamma nb_n/(8a)\) groups with success probability at least \(c_1\gamma/16\).
A uniform tuple from \([n]^a\) is a valid ordered replacement with probability at least \((c/2)^a\) for large \(n\).
The union bound over groups gives a common pool of logarithmic size.
All subcollections work within each retained group.
No simultaneous change across different groups is needed.

In the primary selection, discarding rows of small allowed degree or with few designated marks loses at most \(\alpha\nu nb_n/2\) in expectation.
Conditioning on a single edge being marked bounds the high degree loss by \(O(nb_n e^{-c' b_n})\).
Averaging with the degree cap \(2b_n\) yields a fixed row with success probability at least \(\alpha\nu/6\).
The fraction of designated marks there gives the stated lower bound for the first \(a'\) choices without replacement.
Fixing a label, degree and remaining order by averaging preserves a positive constant.
The conditional law used for the box argument is taken before imposing success, so the exterior marks are still independent of the selected symbols.
The distinct symbol restriction costs \(o(1)\), and a fixed tuple of corners retains constant exterior mass.
For the grouping in F0624, only finitely many strings and bases are possible once the initial number of axes is fixed.

### Dimensions and parameter tests

A star perturbation is a sum of a matrix supported on \(q\) rows and one supported on \(q\) columns.
The common kernel has codimension at most the perturbation rank in each kernel, and passage to the image by the same \(I^*\mathcal D\) can only decrease these codimensions.
Taking \(pq\) copies gives the bounds \(2q,2pq^2,2pq^2\), all below the modulus.
The comparison uses fixed \(O_1\) and a single changed star for each comparison of residues.
For measurable parameter tests the lost mass averaged over exchanges is bounded by the integral of the individual errors against the common parameter law.
Markov's inequality gives \(\delta'/\lambda\).
The two separate tests can yield different responding vectors, whereas (3) of F0624 requires one vector.

### The scope of the digit example

The two normalized entry bounds are \(O(b_n^{-1/2})\) and \(O(n^{-1/2})\) respectively, with strict upper variance \(1/n\) and zero diagonals.
The deterministic candidate gap \(1/\sqrt{b_n(1-p_n)}\) is admissible.
One unrevealed independent second-color edge, with its Hermitian reflection, supplies a full independent uniform digit vector.
Adding the other vectors preserves this law conditionally on the allowed data.
A nonzero difference of two configurations has some coefficient \(1\) or \(-1\), invertible for every modulus.
This gives the displayed collision identity and a summable bound \(m^2\log n\,e^{-c'nb_n}\) for the exceptional second colors.
The degree restriction loses exponentially small mass by independence of the bipartite rows.

The left side of (4) on the actual flips equals \(H(s)\), so every nonempty change from \(s\in\mathcal F\) is rejected at \(t\), even when \(t\) is outside the event.
For a prescribed assignment the nonempty rows use disjoint digits.
One sums over possible values of \(H(t),h_*\) and drops their defining conditions before invoking independence.
Conditioning on those two values could destroy independence.
This justifies (5), even for assignments depending on the old data of each fixed rectangle.
It applies to each prescribed family within the size bound and excludes choosing that family after seeing the fresh digits.

As a check on the conditional interpretation, for fixed \(\delta>0\) the sampling argument with (5) gives \(\mathbb P(B(t)>\delta)\le e^{-An}\) eventually for every fixed \(A>0\).
For almost every sequence of second colors, the conditional mass of these bad members is eventually at most \(e^{-An/2}\) by Markov's inequality and summability.
This is negligible even relative to \(1/m\).
Thus the obstruction persists on restricting to members with small error.
For \(m=\lfloor n^\kappa\rfloor\) the ordinary grid theorem applies with exponent \(B>\max(1,\kappa)\) and its sufficiently large fixed packet lengths.
It supplies actual alternatives before imposing (4).
The order \(n\log n\) concerns the logarithm of the covering family size for polynomial mass.
The example gives no failure of an inverse prescription or of Brown convergence.

**Source scope.** I checked the listed fixed inputs at the uses below, including the conditional estimate inside the proof of F0626.
For its finite tests the [recorded statement of Coste, Theorem 2.6](../literature/Cos00/readme.md#ordered-real-field) covers the real formulas with numerical parameters.
I found no missing substantive source for the new deductions.
This review uses the existing underlying array estimates and source facts at their stated scopes without a new audit of all their proofs or a completion review of F0012.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0630_v1.md#statement) | All stated conclusions under the hypotheses of the individual sections. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0630_v1.md#argument) | Full argument from the original sample estimate through the limits on rare events. |
| [Finding](#finding) | [Average](../../claims/Yin_C_F0630_v1.md#exchange) | Adaptive choices, signed changes, conditional interpolation and fixed tuple lengths. |
| [Finding](#finding) | [Returns](../../claims/Yin_C_F0630_v1.md#returns) | Reversibility, conditional errors, distinguished marks and (2)–(3). |
| [Finding](#finding) | [Groups and primary cube](../../claims/Yin_C_F0630_v1.md#grids) | Fixed positive mass, bounded labels, score order, common pool and exterior probability. |
| [Finding](#finding) | [Dimension tests](../../claims/Yin_C_F0630_v1.md#dimensions) | Single star rank changes, residue modulus and integration over parameters. |
| [Finding](#finding) | [Obstruction](../../claims/Yin_C_F0630_v1.md#obstruction) | Array law, event mass, rejection rule, conditional count (5) and ordinary grid comparison. |
| [Finding](#finding) | [Singular evaluation](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Scope of pseudoinverse evaluation on singular samples. |
| [Finding](#finding) | [Projected system](../../claims/Yin_C_F0624_v1.md#pencil) | Definitions of the three dimensions and the fixed restriction map. |
| [Finding](#finding) | [Joint equations](../../claims/Yin_C_F0624_v1.md#derivative) | Signs, common conditions and the same direction in both orientations. |
| [Finding](#finding) | [Grouping](../../claims/Yin_C_F0624_v1.md#selection) | Finite choices for a fixed number of primary axes. |
| [Finding](#finding) | [Single orientation](../../claims/Yin_C_F0626_v1.md#statement) | Ordinary sites, sources, target, constraints and uniformity. |
| [Finding](#finding) | [Selection convention](../../claims/Yin_C_F0626_v1.md#adaptive) | Measurability of finite failures and admissible witnesses. |
| [Finding](#finding) | [Fresh rectangle](../../claims/Yin_C_F0626_v1.md#rectangle) | Excluded sites, old entries and relaxed conditions. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_F0626_v1.md#rank) | Fixed exponential rate, conditional witness count and discrete costs. |
| [Finding](#finding) | [Precision](../../claims/Yin_C_F0626_v1.md#precision) | Explicit bound with exponent \(128(\log n)^3\). |
| [Finding](#finding) | [Additional rows](../../claims/Yin_C_F0626_v1.md#changes) | Equation (21), available edge data and parameter gain. |
| [Finding](#finding) | [Candidate representation](../../claims/Yin_C_F0441_v1.md#statement) | Single color, edge independence, eligibility and weights. |
| [Finding](#finding) | [Exterior marks](../../claims/Yin_C_F0523_v1.md#packets) | Product law on a fixed bipartite graph. |
| [Finding](#finding) | [Distinguished difference](../../claims/Yin_C_F0523_v1.md#selection) | Sign convention and shared replacement leaves. |
| [Finding](#finding) | [Successful cube](../../claims/Yin_C_F0442_v1.md#statement) | Designations and independence of exterior marks. |
| [Finding](#finding) | [Box inequality](../../claims/Yin_C_F0442_v1.md#box) | Independent pairs of symbols and averaging over exterior data. |
| [Finding](#finding) | [Ordinary grids](../../claims/Yin_C_F0497_v1.md#statement) | Packet convention and existence before the additive test. |
| [Finding](#finding) | [Earlier primary selection](../../claims/Yin_C_F0571_v1.md#primary) | Polynomial lower bound on exterior probability. |
