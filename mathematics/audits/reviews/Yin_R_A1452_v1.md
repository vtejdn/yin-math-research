---
author: Yin
---
# Optimal matchings for three distinct cyclic residues

## Finding

At 2026-12-23T22:38 UTC I independently checked the full [C1493 v1 proposal](../../claims/Yin_C_A1493_v1.md#decision-initial) of 2026-12-23T22:36 UTC for Yin.
The argument establishes both logarithmic bounds and the existence of a unique optimum after a suitable unit change when no pair difference generates.
I found no gap, including in the exceptional cases.

I worked as a separate agent outside proof development, with the fixed proposal, its mathematical prerequisites, applicable instructions and neutral references.
I saw no proposer discussion, defense or previous finding on this proposal.
I formed my findings from the claim and the invoked arguments before consulting the reviews of those prerequisites and checking attribution.
This finding covers the claim and its interfaces only.

### Keeping exactly the optimal edges

Every constant shift gives a perfect matching, and distinct residues make each existing score \(W_{kj}\) unambiguous after reindexing.
Switching a simple cycle changes the score by its total length.
Thus each cycle using an edge outside the optimal union has strictly negative length.
One can choose the common increment below the minimum loss per such edge over these finitely many cycles, with no restriction if there are none.
Appending an arrow to a longest path and removing any resulting cycle proves the potential inequality, strict off the union.
For each optimal matching the nonnegative slacks sum to zero because its rows exhaust the potentials and its score equals the fixed optimum.
This also permits the entire graph to survive in the case of ties.

The hypothesis includes a nonzero additive eigenvector in C1492 (2).
The rational conjugation action on the finite-dimensional character space allows the unit changes in C1492 without changing \(H\).
In its cocycle construction a dependence of the three score vectors would force \(D\) to be a multiple of \(\lambda-1\) on the generators and hence to vanish on \(N\).
Thus all prescribed scores occur up to a common term in each column.
The subtracted potential depends only on the matched row type, fixed by right translation by \(H\).
The common additive change of levels survives, so [C1418 (3)](../../claims/Yin_C_A1418_v1.md#keeping-only-terms-at-equal-levels) applies on the countable group \(H\) without an order assumption.

The induced trace counts \(d\) translates of the same regular diagonal.
After subtracting \(d\log t\) on both sides, the integrands on singular values \(s\) decrease to \(2\log s\) from \(\log(s^2+1/t)\), bounded above for \(t\ge1\) on both bounded spectra.
Division by two gives (1) even with extended values.
For a unique optimum the retained matrix has diagonal Gram with \(|a_i|^2\) repeated \(m_i\) times and \(\sum_i m_i=d\).
This gives both inequalities in (2).

### The unit count

Translating the shifts gives a bijection on rows preserving the scores attached to the original labels and columns.
The odd case uses C1492's unit count and its strict comparisons on the three intervals.
The shifted intervals partition the rows, and moving the two cuts inward by \(3/8\) at the angular threshold keeps each sample strictly in its assigned sector.
Hence every competing permutation loses in at least one column and gains in none.

For even \(d\), any prime common to two difference gcds would divide both generating residues.
Both parities occur, so exactly one pair has even difference.
With the chosen \(g,o\), the number \(o/2-\epsilon\) is odd and coprime to \(o/2\), giving a unit modulo \(o\).
The third point in the prescribed open interval has distance less than \(d/2\) from the second in increasing order and less than \(d/2\) back to zero.
As \(h\) runs through the lifts of \(h_0\), the points \(hb\) form a progression of \(g\) points spaced by \(o\) because \((b,g)=1\).
The denominator of \(L\) after reduction is even, so the open interval contains at least \(\lfloor L\rfloor\) consecutive indices.
For each prime dividing \(g\) but not \(o\), exactly one class of indices makes \(hb\), equivalently \(h\), vanish modulo that prime.

Writing \(P=\prod_p(1-1/p)\) over these \(l\) primes, the inclusion-exclusion bound for \(l\ge3\) satisfies
\[
 \lfloor L\rfloor P-(2^l-1)>gP/6-2^l
 \ \ge\ 8\cdot 6^{l-3}-2^l\ \ge\ 0 .
\]
The strict first inequality handles \(l=3\).
For \(l=2\), \(o=6\) gives \(L\ge35/6\), and otherwise \(o\ge10\) gives \(L\ge 3\cdot15/10\).
Three consecutive indices suffice.
For \(l\le1\) a failure to have two guaranteed indices requires \(g<12\) if \(o=6\), with \(9\) excluded by coprimality with the other odd gcd \(3\).
For \(o\ge10\) it requires \(g=5\), forcing \(6\mid o\) and leaving only \(o=18\) by the stated estimates.

### Small orders

At \(o=6\) the moduli \(6,2g\) have gcd two in the remaining cases, so the two odd unit prescriptions agree on their overlap.
For \(g=7,11\) the gaps are respectively \((15,20,7)\) and \((27,28,11)\).
At \(d=90\), \(b/3\) is invertible modulo \(30\).
The targets \(57,51\) reduce to \(3,15\) modulo \(18\), and after division by three give units \(19,17\) modulo \(30\).
The resulting congruences agree modulo six, with gap triples \((35,22,33)\) and \((35,16,39)\).

At order thirty the translation and multiplication give \(5,2,0\) in the original displayed order.
The shift two score is realized by \(v=-i e^{\pi i/30}\) and never vanishes at a sample.
Its positive half occupies rows \(2\) through \(16\).
The forced shift five on columns \(15,16,20,21,25,26\) occupies \(20,21,25,26,0,1\).
All remaining columns must use the identity and do so bijectively.
Thus the upper bound obtained by summing positive scores is attained exactly once.

### Source scope

For the finite assignment step I checked Dlask and Savchynskyy, [*Relative-Interior Solution for (Incomplete) Linear Assignment Problem with Applications to Quadratic Assignment Problem*, §2.1, Corollary 1, p. 4](https://cmp.felk.cvut.cz/~dlaskto2/papers/Dlask-Savchynskyy-2023.pdf#page=4).
Their assignment problem on two finite sets of equal size applies with the given allowed pairs, costs \(-W_{kj}\) and dual variables \(p_j-W_{jj}\) and \(-p_k\).
For a dual optimum in the relative interior of the optimal face, the tight pairs are exactly those occurring in some optimal assignment.
This attributes the strict complementarity property proved directly by the cycle argument.
I used [R1450's source checks](Yin_R_A1450_v1.md#source-scope) for the cyclotomic action and simultaneous classes at distinct primes, and [R1374](Yin_R_A1374_v1.md#finding) for the underlying distance comparison in C1418.
I found no unresolved source dependency in these uses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1493_v1.md#statement) | All hypotheses, both logarithmic estimates and existence of a unique optimum when no pair difference generates. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1493_v1.md#argument) | Whole proof including strict edge selection, the induced logarithmic limit, unit count and all small markings. |
| [Finding](#finding) | [C1492 v1](../../claims/Yin_C_A1492_v1.md#decision-reviewed-odd-abelian-covers) | Eigencharacter and unit changes, unrestricted score realization, induced trace, odd order rotation and the strict interval permutation. |
| [Finding](#finding) | [C1418 v1](../../claims/Yin_C_A1418_v1.md#decision-reviewed-ordered-matchings) | Equal-level comparison (3) after the change of row potentials on the cyclic kernel. |
