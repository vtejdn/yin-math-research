---
author: Yin
---

# Independent review of the layer size needed to approximate three permutations

## Finding

At 2026-12-14T14:26 UTC I independently reviewed for Yin the entire [C617 v1 candidate](../../claims/Yin_C_A0617_v1.md#decision-initial) of 2026-12-14T14:23 UTC.
Its unfiltered Git blob hash was `e6947751ad0e2b4867d52720abf2f32cf05e1f5a`.
I worked in a separate agent context and took no part in developing or repairing the proof.
I received the locator, hash and scope without the development dialogue, author defenses or prior findings on the candidate.
I formed and reported my initial findings from the candidate, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the mathematical inputs and the original source passage before consulting project reviews and a format example.

The proof establishes (3) under (1), the finite search for all sufficiently large sizes and the matching order for direct representations using the layers of C616.
Two choices in the statement matter throughout.
Each initial input follows one chosen path per list, even when two paths meet.
Each occupied position of the target bears its full multiplicity times a single unitary after summing the three permutation matrices.

### Missing positions and both errors

The injection at the output gives at most one row per path, hence at most \(h\) allowed rows per column.
For each fixed target permutation \(\pi\), injectivity of \(\pi\) gives the outgoing degree bound \(h+3\) on every induced subgraph of the missing inputs.
After forgetting directions, a subgraph on \(s\) vertices has at most \((h+3)s\) edges.
The greedy deletion thus costs at most \(2h+7\) vertices per retained vertex.
Independence excludes both orders of each off-diagonal position from the allowed set and the target support.
The diagonal has zero comparison entries, and the multiplicities give \(Z^*Z\ge I\).

I checked the support conventions and Proposition 2.2.4 in the [undated Anantharaman–Popa draft](../../literature/pdf/AP18.pdf#page=39), printed pp. 33–34, PDF pp. 39–40.
I accept this input at the level of statement and applicability without a separate audit of the source proof.
The partial isometry in the polar decomposition belongs to the block algebra, so traciality gives equal traces for the right support and the projection onto the closure of the range.
Column restriction can only shrink the latter, and row restriction can only enlarge the kernel in the restricted domain.
This proves the rank comparison with the summed matrix trace.
On the kernel projection \(P\) of \(R'\) we have \(ZP=E'P\).
Taking traces in \(PZ^*ZP\ge P\) and using \(E'P(E')^*\le E'(E')^*\) gives
\[
  \lvert T'\rvert-\operatorname{rk}R'
       \le \|E'\|_2^2\le\|E\|_2^2,
\]
where restricting the rows and columns discards only nonnegative entry contributions.
This bounds the missing inputs separately for each permutation and gives (4) with coincidences counted repeatedly.
The bound holds for every choice of the algebra and entries since its conclusion depends only on positions.

### Counting and finite search

For (5) there are at most \(2^{3n}\) exception patterns, at most \(n^{\eta n}\) assignments on the exceptions and at most \(h^{3n}\) assignments elsewhere.
Enlarging the allowed set to all chosen destinations preserves the necessary inequality (4).
When all lists are empty the two injections give a partial matching, and disjoint fresh addresses for unmatched inputs and outputs realize any such matching.
This case needs no bound on \(D\) and includes all possible realizations for \(\gamma=0\).

With a nonempty layer the bound on \(Dd\) gives \(d=d_0+O(\log d_0)\), and the sum of all layer widths is \(O(d_0^2)\).
The lengths, widths and affine maps together therefore cost \(O_h(d_0^4)=o(nd_0)\) bits, including singular maps.
The two common injections cost at most \(2nd\) bits.
For a width at most \(d\) one uses \(\log_2 m_{\alpha j}\le\log_2 d\).
For larger widths the decreasing ratio \((\log_2 u)/u\) gives the stated estimate once \(d_0\ge3\).
With \(n\le D\) these inequalities allow at most \(\gamma nd_0\) further bits for all path choices.
The partial matchings also fit the resulting bound on the number of sets.
Division by \((n!)^3\) subtracts \(3nd_0+O(n)\) bits, leaving the exponent in (3) with the claimed uniformity.

In the example \(\eta=51/200\), so even \(2/3+\eta<1\).
The rational cutoff is at least \(3L_n/5\) by the rounding directions and eventually at most \(2L_n/3\) by its limiting ratio.
The same count bounds all triples meeting (4) for at least one set at that cutoff, irrespective of operator realizability.
The nonempty cases have bounded integer parameters and finite map and path choices.
Together with the partial matchings this gives a terminating search by testing (4) alone.
I checked the existence and termination argument without running the enumeration.

### Direct representations and limits

Each weighted product in C616 has at most one destination per input, including when some weights vanish.
Translations are affine, and the common relabelings are covered by the two injections.
Thus \(4DMJ\ge8Dt\max(d,m)=(8/5)K\), giving a strict lower bound \(4L_n/5\) for the selected matrices.
Conversely, identity padding preserves the degree bound three with multiplicity.
Each edge conflicts with at most four others, and each color extends to a permutation with zero added weights.
Alternating colors on the even cycles of paired inputs and outputs splits each routing into two smaller permutations in the same bit order.
Among the resulting \(2d-1\) layers, each block of at most \(b\) layers changes at most \(b\) specified bits and therefore gives at most \(2^b\) possible displacements.
Putting weights in the first block preserves the desired columns after restriction.
Since \(D\le2n\), \(M\le8d\) and \(J\le6d/b\), this gives \(4DMJ\le384nd^2/b=O(L_n)\).

For the original scalar matrices the absolute value of the lowest nonzero coefficient of the characteristic polynomial of \(A^*A\) is the product of its positive eigenvalues.
It is a positive integer, so half its logarithm is nonnegative even for singular matrices.
This review establishes no lower bound for arbitrary regular expressions or constructions comparing only singular counts.
It does not assess novelty or completion of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0617_v1.md#decision-initial) | The open decision of 2026-12-14T14:23 UTC and all selected inputs at their actual uses. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0617_v1.md#statement) | All quantifiers in (1)–(3), simultaneous operator choices, finite search, matching order and limits. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0617_v1.md#argument) | Whole proof including (4)–(5), compression, both errors, counting, empty lists, rational cutoff, direct representations and scalar determinants. |
| [Finding](#finding) | [AP18](../../literature/pdf/AP18.pdf#page=39) | Undated draft, pp. 33–34, Proposition 2.2.4 and preceding support conventions for bounded operators in matrix corners. |
| [Finding](#finding) | [C616](../../claims/Yin_C_A0616_v1.md#grouping-binary-switches) | Grouped permutations at the parameters of (1), also checked in [R566](Yin_R_A0566_v1.md#finding). |
| [Finding](#finding) | [C616 statement](../../claims/Yin_C_A0616_v1.md#statement) | Five weighted products in (2) and the prescribed factor \(4DMJ\) in (1). |
| [Finding](#finding) | [C482 coloring](../../claims/Yin_C_A0482_v1.md#reduction-to-three-terms-in-each-row-and-column) | Sparse case with identity padding and completion of five matchings. |
| [Finding](#finding) | [C482 routing](../../claims/Yin_C_A0482_v1.md#permutations-and-the-number-of-steps) | Local induction for the bit order and switch count, with the Leiserson attribution checked in [R424](Yin_R_A0424_v1.md#fixed-word-matrix-finding). |
| [Finding](#finding) | [C570](../../claims/Yin_C_A0570_v1.md#counting-lists-and-permutations) | Earlier counting question for individual tables, used only for context. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Summed trace, omitted zero and the limits of the scalar test. |
