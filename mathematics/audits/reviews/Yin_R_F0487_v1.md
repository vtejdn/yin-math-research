---
author: Yin
---

# Independent review of the stopped-path left inverses

## Finding

At 2026-12-15T23:52 UTC an isolated Codex reviewer uninvolved in proof development checked the complete [candidate](../../claims/Yin_C_F0483_v1.md#statement) dated 2026-12-15T23:50 UTC.
The reviewer formed the initial findings from the statement, proof and relevant Task conditions without prior review conclusions, development discussion or proposer defenses.
The reviewer then checked the cited ledger proposal for attribution.

All six rows and the eventual lower bound follow under the stated hypotheses.
The events and inverses may differ by row.
The asymptotic assertions use fixed \(d,m,\rho\) and the stated sequence of entry laws.

### Conditional expansion and counting

Conditioning on the diagonals at the given size fixes the measurable choices for each history and preserves independence, centering and second moments of the strict uppers.
The simultaneous pair assumption suffices since the number of sites and pairs at each size is finite.
In (2) the matrix factors multiply in path order, while reversing an edge conjugates its scalar.
The exit rule excludes repetition of that unordered colored edge.
The bound \(\ell+1-k\le n\) with \(k\le3\) makes (3) a finite identity, including the case of no off-diagonal terms.

In each block a different edge set leaves a centered singleton in the cross product.
For the same set, the total degree at branching vertices is at most \(6k\), since each contributes at most three times its excess over two and only the two endpoints can have degree one.
Ordering those incident edges and allowing at most two initial choices elsewhere bounds the traversal count even for parallel colors.
The terminal color of a residual is fixed in a block of \(T\).
Summing the squared operator norms down each color tree gives the factor \(\rho^\ell\), with one further factor \(\rho\) for the residual and at most \(m\) for conversion to squared Hilbert–Schmidt norm.
Multiplication by \(n^{-\ell}\) and the site count gives (4), including its geometric tail.
For (5) the conditional bound is uniform even if choices depend on all the diagonals.
Only the exceptional indicators at distinct marked sites need to factor, and they do since each tests its own diagonal vector.

### Late returns and the first four rows

In the six-color rule only the exit from the first return can have used a color outside the first three by the time of the second return.
Thus at least two colors remain at both returns, and five colors suffice through the first.
With three colors an entirely good prefix reserves a third color at its first return.
With four colors and just one exceptional site, the retained pair covers both its first passage and its next incoming color, even when it was the start.
If the first return lands at a good site, at most three incident edges have been used, leaving the one fresh color needed there.
An entirely good prefix through the second return uses at most three colors.
Consequently a four-color stop at return \(k=1,2,3\) requires at least \(b=2,1,0\) distinct exceptional sites, respectively.
These give the three terms in the second row by (5).
The three-color stops use \((1,1),(2,0)\), and the six- and five-color stops use \((3,0),(2,0)\), respectively.

The failure probability is at most \(4\mathbb E\|B\|_{\rm HS}^2\), and on success \(\|K\|_{\rm HS}\le2\|T\|_{\rm HS}\).
For \(d\ge4\) and bounded \(\Lambda_n\), the second row gives summable failure probabilities.
On success \(s_{\min}(D)<n^{-2}\) forces \(\|K\|_{\rm HS}>n^2\), an event of probability \(O(n^{-3})\).
The tail union bound works in every coupling.

### Lindeberg estimate and two colors

The first-return subsets used here are selected by paths and diagonals alone.
At fixed \(J\), the centered discarded part in the telescoping difference has second moment bounded by the tail second moment.
Orthogonality persists across distinct edge sets.
Fixing the marked colored edge fixes two of the \(\ell\) distinct labels, including when \(\ell=2\).
The resulting tail sum with prefactor \(1/n\) equals \((n-1)/(2n)\) times the sum of the Task's (L-off) averages over colors.

In the fourth trace the endpoint identifications connect all four paths.
After eliminating singletons the patterns with \(e>v\) cost \(O_J(n^{-1})\).
When \(e=v\) each path contains the unique cycle, including a possible pair of parallel edges, so every cycle edge occurs at least four times.
The bounded centered truncations therefore give the claimed \(O_J(\eta^2)\) bound without a pseudovariance assumption.
Taking \(n\) large, then \(\eta\) small, then \(J\) large via (4) gives operator norm decay in probability.
For \(d\ge3\) two choices remain at every new site, so stopping at the first return gives the fifth row.

For two colors this decay applies to \(B_{OO}\).
Without a return, a stop starting in \(E\) requires a different exceptional endpoint, giving \(O(\Lambda_n^2/n)\) in expected squared Hilbert–Schmidt norm.
With a return the bound is \(O(\Lambda_n/n)\).
The \(OE\) block costs \(O(\Lambda_n+\Lambda_n/n)\).
Thus \(N\) is tight in norm and \(H\) vanishes in probability for bounded \(\Lambda_n\).
Since \(N^2=0\), multiplication gives \((I+N)(I-B)=I-(I+N)H\).
On the stated event the inverse norm is at most \(2(1+\|N\|)\), so (4) gives tightness of \(\|K\|_{\rm HS}^2/n\) without an expectation claim.

### Sources and limits

The ledger supplies the three- and seven-color proposal, and F0013 supplies the precise tail condition.
The proof establishes its estimates directly and the review found no unresolved substantive source use.
This review covers the stacked operator only and leaves the determinant conclusions and completion of both Tasks outside its scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0483_v1.md#statement) | Local hypotheses, all six probability and norm conclusions and the eventual singular value bound. |
| [Finding](#finding) | [Proof](../../claims/Yin_C_F0483_v1.md#proof) | Finite expansion, conditional orthogonality, traversal counts, second moments, tails and marked sites. |
| [Finding](#finding) | [Color choices](../../claims/Yin_C_F0483_v1.md#choices) | Path rules and failure estimates in the first four rows. |
| [Finding](#finding) | [First return](../../claims/Yin_C_F0483_v1.md#cycle) | Centered truncation, fourth trace, order of limits and the fifth row. |
| [Finding](#finding) | [Two colors](../../claims/Yin_C_F0483_v1.md#two) | Exceptional blocks, inversion and tightness in the last row. |
| [Finding](#finding) | [Input model](../../tasks/Yin_T_F0013_v2.md#input-model) | Within-size independence and exact normalization of (L-off) in the last two rows. |
| [Finding](#finding) | [Stopped paths](../../ledger/Yin_L_F0080_v12.md#stopped) | Origin of the path expansion and proposed estimates only. |
| [Finding](#finding) | [Pencil objectives](../../tasks/Yin_T_F0013_v2.md#strengthened-conclusions) | Comparison of scope only. |
| [Finding](#finding) | [Polynomial objectives](../../tasks/Yin_T_F0014_v2.md#strengthened-conclusions) | Comparison of scope only. |
