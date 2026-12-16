---
author: Yin
---

# Ordered grids in marked stars with one common set of leaves

## Finding

At 2026-12-16T01:25 UTC an isolated Codex reviewer outside proof development independently checked the complete [ordered grid argument](../../claims/Yin_C_F0497_v1.md#fiber) of the [candidate](../../claims/Yin_C_F0497_v1.md#decision-ordered-candidate).
The reviewer received the candidate and inspected the cited mathematical context and applicable rules without prior review conclusions, development discussions or proposer defenses.
The proof establishes the statement for all sufficiently large \(n\) with the indicated successive choices of constants.

For each earlier pattern, deleting the current \(k\) base entries leaves at most \(n^{a+f-k}\) conditioning atoms.
Those below the mass threshold cost at most \(n^{-2}\) in total for that pattern, and dividing (3) by the threshold gives the claimed conditional point bound.
The record and pattern determine all earlier replacements once the base is supplied.
Every packet word in this conditional support therefore preserves the entire preceding grid with its score comparison to the base containing that word.
Choosing a word of weakly higher base score gives the comparison to the original base by transitivity.
This works for each single packet choice in the current part, even when earlier draws depended on that packet.

Fixing \(h\) positions produces a cell of mass at least \(n^{-\gamma-(1-\gamma)h}\) and at most \(n^{A+2-h}\) in the original conditional law.
Thus the prescribed \(k\) leaves at least two free positions.
The small marginal test loses at most \(n^{-\gamma}\), and inclusive tails handle ties under both cell laws, averaging the conditional test over \(j\).
All packets are tested under the same initial history distribution for the part, so their losses add by a union bound.
For \(r\ge1\) other free positions the first draw gives any specified values probability at most \(n^{1+2\gamma-(1-\gamma)(r+1)}\le n^{-(1-4\gamma)r}\).
The second draw costs only the tail factor \(n^\gamma\) against the cell bound, including when the distinguished position is specified.
Conditional independence of the draws gives (2) for the new coordinates before discarding collisions.
Only symbols in the same position can collide, and each such collision has probability at most \(n^{-(1-4\gamma)}\).

Each extended history has a unique prefix.
The loss in the exponent of (3) is at most \(4\gamma f'\le8\gamma k_pL_p\), so the threshold for \(k_p\) uses only \(\gamma,A_0\) and earlier lengths and counts.
All lengths and counts are fixed before \(n\) grows.
For a base with survival probability at least \(1/2\), the most likely surviving pattern has joint mass with survival at least \(1/(2M)\) given the base, where \(M\) bounds the number of patterns.
For prescribed entries of this pattern, impose the pattern and entries successively on the unnormalized draws.
The conditional projection bounds multiply because they hold for every prefix, and all discards only reduce mass.
The final normalization therefore costs at most \(2M\), uniformly over words, scores and groups.

The stars have disjoint edge sets.
Equal mark probabilities and uniform row orderings give uniform ordered injections after fixing the other rows, the degree and all positions outside the group.
There are at least \((cn/2)^a\) injections eventually.
If the joint probability of failure and membership in \(\mathcal F\) on this fiber were at least \(n^{-B-3}\), selecting a label and a suitable partition would leave at least \((c/(2a))^a n^{a-2B-3}\) failing words.
This exceeds \(n^{a-A_0}\), contradicting the existence of an admissible base within that family.
Summing over at most \(n^2\) groups gives the unconditional exceptional probability claimed.

For two independent records with \(t\) shared symbols the joint inclusion probability is \(p_*^{2f-t}\).
Summing the overlap bounds from (2) gives relative variance \(O(n^{-\eta})\) with \(\eta=\xi/2-4\gamma>0\).
More than \(2/\eta\) independent trials suffice for all groups, and the expected union size is \(O(n^{\xi/2})\).
The same union can thus serve the entire outcome within the size bound.
The fixed positions cancel, leaving the distinguished leaf with coefficient \(+1\) and at most \(2k_p-1\) distinct further symbols in the union.

**Sources and scope.**
The argument supplies the counting, conditional laws and second moment estimates directly.
The earlier project results identify methods and context, with no additional theorem needed from them or unresolved external source use.
For additive images of the changes, the choices in each part form one finite set, so the width conclusion would apply to every pair in the selected part under its separate dimension and polynomial hypotheses.
This review establishes neither those hypotheses in a matrix application nor Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Ordered grids](../../claims/Yin_C_F0497_v1.md#statement) | Full hypotheses, successive constants, all groups, scores, labels and common set. |
| [Finding](#finding) | [History law](../../claims/Yin_C_F0497_v1.md#fiber) | Entire argument from the word construction through the final difference. |
| [Finding](#finding) | [Packet choices](../../claims/Yin_C_F0497_v1.md#cell) | Conditional cells, grid induction, record bounds and final normalization. |
| [Finding](#finding) | [All groups](../../claims/Yin_C_F0497_v1.md#base) | Conditional counting of failing injections with one label. |
| [Finding](#finding) | [Common leaves](../../claims/Yin_C_F0497_v1.md#pool) | Overlaps, trial union and signed difference. |
| [Finding](#finding) | [Ordered alternatives](../../claims/Yin_C_F0471_v1.md#statement) | Comparison with ordered scores only. |
| [Finding](#finding) | [Common pool](../../claims/Yin_C_F0430_v1.md#moves) | Origin of cell and trial arguments, checked directly in the new proof. |
| [Finding](#finding) | [Earlier grids](../../claims/Yin_C_F0442_v1.md#statement) | Comparison with binary choices only. |
| [Finding](#finding) | [Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Intended almost-sure problem only. |
| [Finding](#finding) | [Width estimate](../../claims/Yin_C_F0496_v1.md#statement) | Conditional use for sets of additive images only. |
