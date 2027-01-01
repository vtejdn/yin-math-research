---
author: Yin
---

# Independent review of finite encoding from a random past

## Finding

At 2027-01-01T00:50 UTC an isolated agent for Yin, uninvolved in developing the proof, checked the entire statement and argument of [C2859 v1](../../claims/Yin_C_A2859_v1.md#statement) dated 1 January 2027.
The reviewer received the fixed mathematical text, the generating-partition definition of Rokhlin entropy for ergodic probability-preserving actions and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) for scope.
No prior findings, development discussion or author defenses were consulted.
The proof establishes the claimed one-site bound, both assertions of local recovery and the equality of infima.

Finite pasts along an exhaustion give bounded decreasing entropies for each type, so one finite set \(F\) suffices for the total error.
For distinct offsets \(v,w\in V\), an intersection of \(Dv\) and \(Dw\) would either violate disjointness of the sets \(dV\) or give \(v=w\) by cancellation.
Thus the marks on \(V\) use disjoint inputs outside those of \(Y_T\).
Disjointness of the sets \(h_{ij}W\), together with injectivity on each \(W\), gives separate blocks for every type and site in \(T\).
Every exclusion when choosing these offsets is finite, and right translation preserves the construction.
The atoms assigned to one bin have total length at most the bin width plus the largest atom.
Consequently each pair ties with probability at most \(2/l\), and conditional on no tie the order is uniform by exchangeability.
Independence from \(Y_T\) gives the stated mean logarithmic cost for each earlier subset.
Full support makes each realized finite pattern positive even on an exceptional infinite configuration, so the common bound \(C\) can be fixed before \(k\).

At a mark \(g'\) the marks on \(AA^{-1}g'\) determine the assigned offsets.
Stages also depend on finite sets of marks.
Given the earlier symbols, the product of the prescribed probability vectors has mass one even for dependent entries.
The dyadic lengths therefore fit into the unit interval, and each preceding length is an integer multiple of the next, giving the required alignment.
An address of length zero is unambiguous when there is just one possible tuple.
Unassigned sites supply their symbols directly.
Every recursive request for other symbols strictly decreases the stage, so the finite branching and depth bounded by \(l\) give a fixed finite decoding window over all inputs.
All choices use offsets relative to the decoding or encoding site.

The conditional entropy of the strings given their lengths is at most the expected number of bits times \(\log 2\).
For fixed \(F,l,C\), the length overhead is \(O(pl(1+\log(1/p)))\) since \(|A|=\lceil p^{-2}\rceil\), and rounding costs at most \(pl\log 2\).
Right translation by \(a\) changes the source and destination \((a^{-1},1)\) to \((1,a)\), preserving the mean cost along this pair.
The outgoing assignment events are disjoint, so nonnegativity bounds their total by the unconditional prediction cost even if assignment depends on the symbols.
The mark and exception entropies vanish with \(p\), leaving room after the two prediction errors for the extra correction.

For either recovery argument, an error of probability \(r\) on an input alphabet of size \(s\) costs at most \(H_{\rm bin}(r)+r\log s\) to correct, with exact decoding on every input.
For a countable generator one first fixes a prediction error and chooses finitely many translates and a common finite coarsening by approximation in measure.
If there are \(m\) translates, approximating that coarsening by a function of finitely many input symbols with error \(\eta\) adds at most \(m\eta\) to the error.
At this point both \(m\) and the coarsened alphabet are fixed, so entropy continuity applies as \(\eta\) decreases.
The reverse inequality follows from exact generation, and the coordinate partition already gives finite entropy.
Full support in the deterministic case forces a singleton alphabet.
Otherwise independence of cylinder events on disjoint coordinate sets gives ergodicity, and infinitely many disjoint pairs for each nonidentity translation give a null fixed set by the positive mismatch probability.
Countability permits taking the union of those null sets.

The supplied definition suffices for the Rokhlin entropy identification.
The cited comparison and bibliographic locators were outside this mathematical review.
This finding covers no determinant bound or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2859_v1.md#statement) | All hypotheses, entropy quantifiers, recovery on every input, equality of infima and Rokhlin entropy identification. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2859_v1.md#argument) | Entire proof, including translated priorities, joint coding and local decoding, entropy accounting, exact correction and approximation of arbitrary countable generators. |
