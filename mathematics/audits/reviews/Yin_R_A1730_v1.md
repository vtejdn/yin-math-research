---
author: Yin
---

# Exponential rates for the six positive matrix tests

## Finding

At 2026-12-24T20:38 UTC an isolated agent independent of proof development checked the complete [C1770 v1 proposal](../../claims/Yin_C_A1770_v1.md#decision-initial) for Yin.
The agent received the fixed proposal, its mathematical prerequisites at the invoked scope and the applicable rules, without development discussions, defenses or prior findings on the proposal.
The six estimates, unrestricted equivalences and uniformity consequence follow from the stated inputs.
The [initial decision on C1769](../../claims/Yin_C_A1769_v1.md#decision-initial) is open, so adoption requires resolved support for that reduction and expansion.
This finding checks their use here and does not assess Task completion.

### Lower bounds

The branch count is even by the degree sum, so a positive count \(b=2k\) gives exponent \(1/(3k)\).
This restricts the possible rates without asserting attainment of every rate.
Write \(\beta=2/(3b_0)\) for finite \(b_0\).
Below the proposed lower bound the regular norm is eventually below \(4/\sqrt3\) for either choice of norm.
For a nonempty branching remainder, C1768 (4) with \(d=2N\) gives \(2^{-2N/(3b)}/24\le u<2^{-\beta N}/24\), hence \(b<b_0\).
By C1768 (1), \(2^{-l/2}/20\le u\), so \(l>2\beta N+2\log_2(24/20)\).
The case \(u=0\) itself excludes branching.

C1769 excludes all six failures at zero branches.
At each smaller positive count the negation of the first signed condition supplies one finite \(K_b\) valid for every label and group.
The length estimate makes the lower correction coefficient \(\log(1+2a)\) exceed all these constants simultaneously.
For the uniform row one takes the minimum of zero and the finitely many signed lower bounds.
For infinite \(b_0\), C1769 (3) gives the same finiteness of the set of counts and uniform growth of the shortest length at each fixed \(\alpha>0\).

Finiteness of the logarithm and integrality of rank transfer by C1769, using torsion-freeness for cycle ranks.
Square injectivity forces both kernels to vanish by equality of the two support traces, excluding isolated vertices throughout elimination.
For bounded invertibility the leaf and segment pivots are boundedly invertible, and a block diagonal inverse restricts to inverses on the paired summands.
These operations also preserve bounded invertibility in the expansion, where a square input needs no padding.

### Upper bounds and unrestricted tests

At fixed \(b_0\) the size threshold and full norm estimate in C1769 (4) are uniform in the signed data.
Choosing \(K=\log(1+3N)\) separately at each size handles the first row, and \(w=0\) handles the two square injective cases.
The size bound gives \(w\le5b_0/4\), so the upper cost is finite uniformly at each fixed \(N\).
It preserves both individual divergence and infimum \(-\infty\), while the rank shift is integral.
Thus witnesses exist at the asserted upper cap without needing attainment of the infimum defining \(e_N\).

In C1764 one can fix \(r=4\) since \(\lambda+3/32<4/\sqrt3\).
Its invertible equivalence and zero cost for square injective inputs preserve the two restricted negative tests.
Bounded initial complexity bounds the output size and both correction costs in C1764 (2), so an unbounded loss persists at some positive branch count among finitely many after reduction.
Zero padding preserves rank, and the finite direct power step for complex rank applies to both named classes.
C1765 (2) supplies a boundedly invertible witness with negative logarithm in both classes, giving finite \(b_0\) in each of the first three rows since the compressed square witness has \(w=0\).

At fixed \(\alpha\), C1769 (1) and (3) bound the signed size and total absolute coefficient sum independently of \(N\).
An unrestricted uniform bound therefore gives condition 1 and hence condition 2.
Conversely, an unrestricted failure gives finite \(b_0\) in the uniform row, and \(C_{b_0}2^{-\beta N}\le2^{-\alpha N}\) eventually for every \(0<\alpha<\beta\).
The full norm construction then violates condition 2 at every sufficiently large size.

### Source scope

The cited project statements cover the uses above.
The segment elimination in C1763 also confirms the bounded inverse interface, with \(r_e=0\) in C1769 simply retaining an original edge.
I found no missing external theorem in C1770 and used the cited earlier project results at their stated scopes without reauditing their underlying sources.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1770 statement](../../claims/Yin_C_A1770_v1.md#statement) | Both norms, all six thresholds, both classes, unrestricted implications and uniform lower bounds. |
| [Finding](#finding) | [C1770 argument](../../claims/Yin_C_A1770_v1.md#argument) | Whole argument including constants, varying witnesses, bounded inverses and both uniformity implications. |
| [Finding](#finding) | [C1769 statement](../../claims/Yin_C_A1769_v1.md#statement) | Zero branches, size and length bounds, rank, logarithm and expansion at every large size. |
| [Finding](#finding) | [C1769 argument](../../claims/Yin_C_A1769_v1.md#argument) | Invertibility under deletion, compression and restoration without padding for square inputs. |
| [Finding](#finding) | [C1763 elimination](../../claims/Yin_C_A1763_v1.md#elimination-and-mass) | Invertible factors of an odd segment substitution. |
| [Finding](#finding) | [C1768 statement](../../claims/Yin_C_A1768_v1.md#statement) | Regular lower estimates (1) and (4) on the remaining subgraph. |
| [Finding](#finding) | [C1764 statement](../../claims/Yin_C_A1764_v1.md#statement) | Positive tests at fixed subdivision parameter, size, invertible equivalence and bounded costs. |
| [Finding](#finding) | [C1764 rank transfer](../../claims/Yin_C_A1764_v1.md#passing-to-the-restricted-tests) | Zero padding and closure of the two classes under finite direct powers. |
| [Finding](#finding) | [C1765 critical value](../../claims/Yin_C_A1765_v1.md#the-critical-value) | Boundedly invertible negative examples in (2). |
