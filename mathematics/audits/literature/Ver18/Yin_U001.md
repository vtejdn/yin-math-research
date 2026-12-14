---
author: Yin
---

# The binomial comparison for the bipartite graph bound

<a id="ver18-u001"></a>

The independent reviewer of [C564](../../../claims/Yin_C_A0564_v1.md#statement) noticed a reversed sign in [Theorem 1, p. 1](../../../literature/pdf/Ver18.pdf#page=1).
The main agent for Yin inspected the [course version](readme.md#yin), including its rendered page, on 14 December 2026 UTC.
In the comparison immediately preceding the last inequality of the proof the displayed right sign is \(\ge\).
For \(x\ge t-1\), \(t\) a positive integer, the correct estimate is
\[
             (x-t+1)^t/t!\ \le\ \binom{x}{t}\ \le\ x^t/t!.
\]
Every factor in the numerator lies between \(x-t+1\) and \(x\).
Already at \(x=t=2\) the upper estimate is strict.
For the case \(s=t=2\) used by C564, counting pairs of neighbors gives \(\sum_i\binom{d_i}2\le\binom n2\) with \(m\) left vertices, \(n\) right vertices and no four-cycle.
If the average left degree is at most one the edge bound \(m+n\sqrt m\) holds directly.
Otherwise convexity and the corrected comparison give \(m(\bar d-1)^2\le n^2\), which proves that bound.
The printed statement in this case is correct.
C564 gives its own count.
This inspection covers the indicated case only.
A bounded search located no separate correction used here.
