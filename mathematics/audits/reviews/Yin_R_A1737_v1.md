---
author: Yin
---

# Independent review of the two connections and the sharp norm exponent

## Finding

At 2026-12-24T21:38 UTC I checked the full statement and argument of [C1775 v1 through its initial decision](../../claims/Yin_C_A1775_v1.md#decision-initial), including the square examples.
I was an isolated reviewing agent with no role in developing the proof.
I received the fixed proposal and consulted its mathematical inputs at the uses below, without proposer discussion, defenses or prior findings on the submission.
The proof passes conditional on the [statement of C1774 v2](../../claims/Yin_C_A1774_v2.md#statement).
I found no further gap or required correction.
I did not inspect the proof of that input or assess completion of either Task.

### The cuts and the port hypotheses

A coefficient of modulus at least two together with any other incident coefficient costs at least five in squared norm, by testing a coordinate on the appropriate side.
Thus the noncyclic block has only signs.
The spanning tree translations of C1762 give exactly the closed walk group at the root, since each remaining label is realized by a walk using the tree.
The connected signed cover is simple, the right action is free and preserves both sides, and the block norm bounds its adjacency norm.
The group is infinite and cannot be virtually cyclic by the torsion-free case in C1368.
For \(k=6\) the size threshold of C1766 is \(6t-420\), so at most five cuts suffice, each with at least \(t-100\) interior vertices.
The seven excluded length intervals are disjoint and meeting all seven would cost at least \(7(t-421)>d\) vertices.
Cutting every chain of length at least \(h+5\) includes all the necessary cuts.
Finite lifts force trivial closed walk labels by torsion-freeness, which justifies using a single ordinary copy of each node.

At a node with at least three retained incidences, the two stubs for an omitted loop are distinct.
The two leads for a retained loop start in different lifted chains, since the loop joins different lifts of the node.
The five unused edges at the far end of each lead suffice for the induced compression, and its squared norm is bounded by \(9/2+2^{-h}\).
The original degrees persist on the node, so a port of degree below three would be a leaf isolated by cutting its only chain.
An uncut chain has length less than \(h-20\), and no stub is a degree-two vertex.
These checks supply the hypotheses of C1774 v2, including for repeated ports.
None of the four-port cores listed there has a leaf, so there is no stub in the equality case.

### Interaction and counting

The induced tree on three leads cannot use a stub.
On the continued tree the signed geometric vector has squared norm \(1+3\sum_{j\ge1}2^{-j}=4\).
The center and interior equations use \(3s=s+s^{-1}\).
Restriction loses precisely the three boundary terms restored in (3), with multiplicity, and the chosen value has modulus between \(s^2\) and one.
Any further incidence contributes a nonnegative term.

Substituting the interpolation into the two endpoint equations gives (4), with \(s^{-1}-s=s\).
Each interpolated value has modulus at most \(2(s^j+s^{m-j})\), giving the bound of 16 on the sum of its squares over the interior.
The two node vectors and at most eight chains thus cost at most 136 in squared norm.
For a unique connection the relative sign gives a positive term at least \(s^{l+1}/2\), and each used incidence loses at most \(s2^{-m}/(1-2^{-m})\).
All other mixed terms vanish.
The spectral upper bound and \(h\le t\) imply \(s^l\le 2(136+16)2^{-h}/s<500\cdot2^{-h}\), sufficient for (5).

Pruning and suppression preserve the walk products up to base change.
After replacing equal oriented products by representatives and deleting trivial loops, the edges off a spanning tree still generate the group in tree coordinates.
There must be at least two such edges, hence at least \(n+1\) classes for \(n\) surviving branch vertices.
In a class consisting of a single original chain, a second chain between the same lifted nodes would survive directly between the same branch vertices with the same oriented product.
For a loop, reversing a distinct lift of the same chain could give the same endpoints only for a label of order two.
Thus the single-chain count is at least \(2h-19\) interior vertices by (5), and a class using more chains costs at least \(2(h+4)\).
Three classes would violate the strict size bound.

Consequently one branch vertex survives, with two loops occupying all four incidences.
No pruned tree can attach there, and the two returning paths have disjoint interiors even after assigning the trees and omitted loops to their attachment nodes.
The single-chain count exceeds \(2(t-500)\), while a path of several chains has separate end chains each supplying at least \(t-500\) vertices.
Cutting one interior edge per return leaves tree connections between ordinary nodes, so translations fixing the central graph can concentrate the two products on those edges.
Two noncyclic components would already need \(8t-4000>d\) vertices.

### Square bounds and cyclic blocks

For \(t=\lceil N/2\rceil+501\) the required vertex count exceeds \(2N\) and the upper size restriction holds.
Rationalizing at the squared threshold gives a uniform positive multiple of \(2^{-N/2}\).
C1761 excludes the noncyclic case at its own threshold for each of the finitely many remaining sizes.
For fixed \(\alpha>1/3\), \(6\lfloor\alpha N\rfloor-3018>2N\) eventually and \(2\lambda+1<8\) suffices when squaring the norm bound.
Below (2) all blocks are constant or cyclic after translation.
The calculation of generic rank and logarithm via integral Laurent minors in C1762 then applies without any exponent bound or trace division, including the zero block.

The two even lengths can be \(N-1,N-1\) for odd \(N\) and \(N-2,N\) for even \(N\).
With opposite choices of the endpoint side these add \(N-2\) vertices on each side of \(H\).
Closing each path through \(H\) realizes its assigned label, so the two labels generate the closed walk group even if they satisfy relations.
Unitary transport on each path preserves endpoint norms, and the Dirichlet interior form at \(\lambda>2\) is strictly negative, so interpolation gives the maximum for fixed endpoints.
The four diagonal terms cancel the upper bound from \(\|H\|=\sqrt2=\lambda-s\).
The remaining positive terms are bounded by \(s^{m+1}/(1-s^{2m})\) times the squared norms of each endpoint pair, uniformly \(O(s^N)\) since \(m\ge N-2\).
Bipartite symmetry gives the operator norm bound in every unitary representation.

The five cited mathematical interfaces account for the substantive inputs I identified.
I found no missing source attribution in this deduction and relied on the accepted cyclic calculation at its recorded scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1775_v1.md#statement) | All structural, norm, rank and logarithm assertions, conditional on C1774 v2. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1775_v1.md#argument) | Entire deduction from the cited inputs, including the count, constants and full norm examples. |
| [Finding](#finding) | [C1766](../../claims/Yin_C_A1766_v1.md#decision-reviewed-long-chains) | Cut hypotheses, quotient size and lengths for six steps. |
| [Finding](#finding) | [C1774 v2](../../claims/Yin_C_A1774_v2.md#statement) | Conditional use of the three-lead tree, degree bound and equality list only. |
| [Finding](#finding) | [C1762](../../claims/Yin_C_A1762_v1.md#decision-reviewed-norm-threshold) | Connected cover and the rank and logarithm calculation for cyclic or trivial blocks. |
| [Finding](#finding) | [C1368](../../claims/Yin_C_A1368_v1.md#decision-reviewed-cyclic-edges) | Torsion-free virtually cyclic groups in the virtually cyclic vertex argument. |
| [Finding](#finding) | [C1761](../../claims/Yin_C_A1761_v1.md#decision-reviewed-branching-bound) | Finite-index cyclic conclusion at the small-size threshold. |
