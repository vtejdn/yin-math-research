---
author: Yin
---

# Effective decay of rank losses along powers

## Finding

At 2026-12-28T12:49 UTC an isolated agent for Yin independently checked the entire statement and argument of the [initial decision of C2196 v1](../../claims/Yin_C_A2196_v1.md#decision-initial).
The reviewer did not participate in developing the proof and received the fixed proposal and necessary dependency texts without development discussions, author defenses or prior review findings.
The argument establishes both equivalences and all the conditional prescriptions, including the simultaneous assertions for one test.

### Realizing the events

The half-rank element of C2189 has initial and final projections dominated by \(b\) and \(1-b\), respectively.
Equality follows from the equal traces, so its relative inverse gives the asserted involution \(H\).
In the return calculation of C1916 the geometric sum on each finite waiting cylinder gives a right inverse there, hence full range support by exhaustion and an affiliated unit by finiteness.
The disjoint terminal cylinders exhaust the marker corner by the unique preceding marker.
Inserting an independent unitary \(u\) therefore leaves \(u^h\) after canceling the return shift on the length-\(h\) cylinder.

For disagreements, \(W^*e_+W\) is the initial disagreement projection times the event that the next disagreement is positive.
The latter event uses only later bits.
Conjugating by \(H\) replaces the initial factor by its complement, so (2) is a projection in the commuting bit algebra even when \(H\) is unbounded.
Stream exchange complements it up to a null tie event.
Disjoint levels give independence, and conjugation by the indicated permutations acts on these events through the original bits.
In particular \(t^{2^i}\) exchanges the two streams of the distinguished pair at level \(i\ge0\).
If \(0<h<N_j\) and \(2^i\) is the highest power of two dividing \(h\), then \(i\le j+1\) and \(t^h\) reverses the prescribed bit at that level in \(E_j\).
This proves disjointness even for \(j=0\), and the \(N_j\) translates exhaust the identity by their traces.

The shifts reach every lamp from the two distinguished copies.
Projection onto the free group of shifts gives torsion-freeness since the lamp sum is torsion-free, and computable index permutations suffice to enumerate the presentation from recursively presented lamps.
C447 and C2174 allow both trivial and infinite cyclic marks with a common word, using enumerable extra relations in the first row.
The two corrected return lengths are \(l,j\) on \(F_lE_j\).
Their variable powers preserve both cylinder partitions, so the order of the mark letters is retained without commuting them.
The difference from the identity has full support for the infinite cyclic mark and zero support otherwise.
This proves (4) by a finite regular expression and allows the first-row embedding in \(U\).

### Nullities and occurrences

Each \(F_l\) has at most one selected period.
On an active sector the shift with the marker removed is nilpotent within a period.
On an inactive sector \(1-tv\) has full rank by the \(v\)-exponent map.
These reducing sectors exhaust the space, including when the periods are unbounded or the table is empty.
The return therefore acts on each selected cylinder by \((tv)^{N_j}\), preserving the cylinder and canceling the base power in the conjugation of \(x\).

Writing \(T=pV\), the two coefficient ranges for \(a=T^*\) and \(b'=Ta\) are orthogonal.
The letters commute with \(T,T^*\), and \(T\) is injective on the range of \(a\).
Consequently the packed equations force \(a\eta=X'a\xi,\ a\zeta=ya\xi,\ a\rho=X'a\zeta=ya\eta\), leaving the four common lift kernels of C2189.
Off the matching index the commutator is nontrivial of infinite order by free product normal form, including zero and negative \(n\).
At a match the entire initial space on that cylinder contributes, of trace \(2^{-l-2}/(2N_j)\) by the separate copy of \(V\).
Summing gives (1) and the upper bound \(1/4\) because no \(l\) is counted twice.

The equations for \(r,w\) solve uniquely in either direction since the return extended by the identity is unitary.
Each direction uses one \(v\), leaving just one \(x\) and one \(y\) in the system.
Separate base graph equations add only the direct sum of their zero fibers after projection onto the old variables.
These dimensions agree in all the product groups.
Clearing base denominators, chaining occurrence copies and taking partial sums preserve the differences and give the claimed signed sparsity.

### Quantifiers

For each even \(l\) a candidate transcript has computable finite checks and a universal check on negative answers.
First halting times and canonical encoding ensure uniqueness, so the graph is co-enumerable and single-valued where defined.
The chosen pairing makes \(j\ge m,l\).
Each proposed total \(0'\)-computable rate thus fails for infinitely many distinct \(j\), with \(N_jd_{N_j}\ge2^{-l-3}\) at accuracy \(2^{-l-4}\).
An integer upper bound \(B>0\) on the weighted values would convert the divergence cutoff for \(B2^k\) into a rate.
For computable rational weights the halting oracle decides existence of a later term below each threshold, also along the subsequence.

Odd indices separately realize the universal enumeration predicate of C2174.
Zero means every pair in the column is eventually excluded, giving the matching \(\Pi^0_2\) upper bound.
Decreasing rational upper approximations would cross any valid strictly positive lower bound precisely at zeros.
Even finitely many exceptions could be corrected by finite constants, contradicting nonenumerability in \(0'\).
The unrestricted prescription for \(\epsilon_n\) gives ratios exceeding \(2^{l+1}\).
Conversely C2195 applies with cyclic \(\Gamma,X\) and one \(x\) occurrence, forcing the integral differences to vanish in both scopes.
C2090 supplies the stated universal deletion interpretation only in the second row.

The six declared project inputs cover the uses checked here.
This review accepts their stated inputs at the indicated interfaces and makes no separate audit of their underlying sources, no attribution survey and no Task completion finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2196_v1.md#statement) | Both scopes, subsequences, exact prescription, simultaneous rate and zero-set obstructions and arbitrary decay comparison. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2196_v1.md#argument) | Whole proof, including affiliated returns, periods, packing, sparsity, trace factors and both coding arguments. |
| [Finding](#finding) | [C2195](../../claims/Yin_C_A2195_v1.md#decision-reviewed-summed-losses) | Cyclic powers, decay and half-unit bound. |
| [Finding](#finding) | [C2189](../../claims/Yin_C_A2189_v1.md#decision-reviewed-two-letters) | Half-rank element, packed equations and graph fibers. |
| [Finding](#finding) | [C447](../../claims/Yin_C_A0447_v1.md#decision-reviewed-rank-jumps) | Pair construction and fixed words for cyclic marks. |
| [Finding](#finding) | [C2174](../../claims/Yin_C_A2174_v1.md#decision-reviewed-injectivity-orbit) | Array, universal embedding, signed sparsity and enumeration predicate. |
| [Finding](#finding) | [C1916](../../claims/Yin_C_A1916_v1.md#decision-reviewed-return-alphabet) | Geometric sum and return on marker cylinders. |
| [Finding](#finding) | [C2090](../../claims/Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Universal equivalence for complete deletion. |
