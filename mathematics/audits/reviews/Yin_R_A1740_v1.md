---
author: Yin
---

# Review of the distance layers in a signed block with two rays

## Finding

On 2026-12-24T21:57 UTC an isolated agent independent of proof development checked the full [proposal](../../claims/Yin_C_A1778_v1.md#decision-initial) of 2026-12-24T21:55 UTC.
The reviewer received the fixed statement and argument without development discussions, defenses or prior findings, then checked the cited statement of C1777 for its role.
The argument establishes the stated dichotomy under the strict norm bound.
No correction is required.

Since \(\lambda=s+s^{-1}>2\), the line inverse has a summable geometric kernel with coefficient \((\lambda-2s)^{-1}=2s\).
The scaling and two incidence factors give \(G_{ij}=2s^{|i-j|}\).
Minimizing the strictly positive quadratic form over the line leaves a positive definite form on the remaining vertices.
The two signs at a double contact give squared incidence norm six when equal and two when opposite.
For two double contacts at center distance one the pairing is \(2(s-s^3)=s\), whereas at distance \(d\ge2\) it is \(-2s^{d+2}\).
Together with the single-contact pairings these values give all the stated restrictions, including the forced negative square at consecutive singles.

In the path argument each eliminated vertex has just one remaining neighbor in the chosen principal matrix, so the next diagonal is \(3-2=1\) and edges to potential successors are unchanged.
Two successors are independent by bipartiteness and would reduce that pivot by \(4/3\).
Starting at every meeting with a contact excludes internal meetings as well as branching.
The two geometric solutions on a path give the stated \(a_l,b_l\), with \(\lvert Q_{xy}\pm b_l\rvert<a_l\) for the applicable sign.
The upper bound in (1) is at most \(2s^l\), including equality at \(l=2\), so strict positivity forces \(L=l+2\) after excluding a direct edge.
For three contacts on one component, the two successive spans minus the outer span would be at least four in every ordering, contradicting \(2b_{\mathrm{middle}}\le2\).

Retaining a third contact therefore leaves its two entries unchanged.
The bound \(\sqrt{a_l}<s^{l-1}\) rules out every nonzero entry at distinct centers of span less than \(L\).
An interior center attaining \(L\) against one end would violate the separation rule at the other end.
Two zero entries would force singles two apart.
For a direct link of span three the separation rules alone exclude interior centers and any single at a double endpoint's center.
For a longer link that single would have forbidden span \(L-1\) to the far end.
These restrictions give uniqueness on each side, and two opposite links at a single would shorten the line by two edges.

If neither of two consecutive singles lies on a link, no other line incidence reaches either of the two square vertices on the line and no link crosses the pair.
Hence either internal line endpoint would separate the graph, leaving exactly the adjacent negative square.
With one link, the extra level is the center of the linked single, which cannot also support a double.
In (3) the open center intervals are disjoint, and the only repeated endpoint contribution is the same double contact.
Thus each intermediate layer contains at most one vertex off the line and must contain one to avoid a cut vertex.
The geodesics supply both required neighbors and parity excludes edges within a layer.

The proof uses no result from C1777.
This review covers the graph implication alone, with no assertion at equality, converse or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1778_v1.md#statement) | All graph, signing, ray and norm hypotheses, the adjacent negative square and the full layer conclusion. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1778_v1.md#argument) | Line elimination, contact restrictions, path pivots and spans, link exclusions, square cases and counting through the final neighbor assertion. |
| [Finding](#finding) | [C1777](../../claims/Yin_C_A1777_v1.md#statement) | Context of the port problem only. No inference from its group-ring conclusions is needed. |
