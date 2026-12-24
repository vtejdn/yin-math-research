---
author: Yin
---

# Two optimal circulations outside four cyclic markings

## Finding

At 2026-12-24T22:26 UTC I found the full finite statement and argument of [C1787](../../claims/Yin_C_A1787_v1.md#decision-initial) correct.
I reviewed the proposal through its initial decision as an isolated agent with no role in its development.
I read the fixed proof, checked the parity interface in C1785 and verified the Chinese remainder theorem at the scope used below.
I had no proposer discussion, defense or earlier review of this proposal.

### Scores and completions

Generation gives \(\gcd(r,g)=1\), and \(g\) is even since \(d=gh\) with \(h\) odd.
Reversing the \(r\)-arcs works because \((1-X^{-r})(1-X^r f)=(1-X^r)f\).
In the score it multiplies the complex phase by \(-\exp(2\pi i r/d)\) when pulling back to \(f\), since the constant term sums to zero.
This change and swapping the two functions preserve the complemented half turn.

For \(s=L=g(h-1)/2\), the \(s\)-cycles are precisely the classes modulo \(g\).
Summation on those cycles makes the class counts of \(f\) invariant under \(r\), so the total is divisible by \(g\).
Among those sizes the geometric sum bound attains its maximum precisely at the two nearest to \(d/2\), namely \(L\) and \(d-L\).
Both sizes are even, so the half-integral center selects complete pairs of tied scores with a strict drop to the next pair.
For \(f=J_L\), expanding the two interval differences gives the asserted completion \(1-J_r\).
Each class meets both the interval and its complement even at \(r=g,d-g\), so no nonzero classwise constant can be added while preserving binary values.
The complemented half turn preserves the score and gives the unique completion at the other size.

### Multipliers and exceptions

Since \(\gcd((h-1)/2,h)=1\), the normalization fixes a unit modulo \(h\), with unit lifts at every prime power of \(d\).
For a further multiplier taking \(r\) to \(r'\equiv r\bmod h\) with \(\gcd(r',g)=1\), the quotient \(r'/r\) at each prime dividing \(g\) is a unit congruent to one modulo the part of \(h\) there.
At all other primes one suffices.
This proves sufficiency even when \(g,h\) share factors, and necessity follows from fixing \(s\).
Each prime of \(m\) excludes a single class of \(j\), so subtracting the simultaneous solution of the excluded congruences from the allowed indices gives the reduced residues.
As \(m\mid g\), their full periods give gaps at most \(hB(m)\) including the last gap, and equality with the length of the closed target interval suffices.

For \(m=2n\ge6\), the odd numbers \(n\pm2\) are coprime to \(n\).
Together with \(1,m-1\) they give gaps \(n-3,4,n-3,2\), allowing coincident points when \(m=6\).
The trivial bound settles \(g/m\ge3\), and \(2m/3\) settles \(g/m=2\) for \(m\ge6\).
For \(m=2,g=4\), only \(h=3\) remains.
When \(g=m\ge6\) and \(h\ge5\), the gap bound suffices for \(g\ge10\) and for \(g=6,h\ge7\).
When \(h=3\) and \(g=m\ge14\), the proposed \(j=(n\pm2)/3\) is an odd unit, with \(j-1,n-2-j,4\le 2n/3\), and reflection supplies the opposite gaps.
Every entry in the three displayed lists lies in its required interval and is prime to \(g\).
The lists reduce respectively to \((2,1)\), \((2,1,3,4)\) and \((2,1)\) modulo the indicated \(h\).
The omitted class \(c=0\) gives \(k=h\) by coprimality with \(g\).

### Two classes

For \(g=2\), failure of the interval condition after normalization forces \(r=\pm1\).
The odd multiplier \(t\) satisfies \(2t\equiv\pm1\bmod h\), so it is a unit modulo \(2h\) and takes \(h-1\) to \(h-t\).
With the resulting consecutive shifts and \(h\ge5\), the positive scores fill \(J_{h-1}\), with just the two adjacent zeros.
The two disjoint translates in \(e\) give difference \((X^{-2s}-1)J_r\), as required.
Their total size is \(h-1\) when \(s\) generates, and for even \(s\) they occupy \(r-1,r+1\) places in the two parity classes, both strictly between zero and \(h\).
Thus the optimum selecting neither zero has a unique completion, and the exchange gives uniqueness for the optimum selecting both.
Selecting one zero gives odd size, impossible for even \(s\).
For odd \(s\), the half turn acts freely and preserves cyclic order on the \(2r\) nonzero differences in step-\(s\) order.
It therefore rotates this list by \(r\), preserving alternating signs because \(r\) is even, whereas the required differences reverse sign.
This excludes the last possible tie.

### Source and scope

I checked and accept the Chinese remainder step using [The Stacks Project, Lemma 10.15.4(1), Tag 00DT](https://stacks.math.columbia.edu/tag/00DT), online text inspected on 24 December 2026.
The distinct prime powers used at each lifting step generate pairwise comaximal ideals in \(\mathbb Z\), so the simultaneous reductions are surjective.
I checked the statement and the proof of surjectivity at this scope.
The remaining parity in C1785 matches because the images of the two generators generate the cyclic image of order \(d\).
Its logarithmic estimate is not a premise of the finite proof.
The four listed triples are possible exceptions only.
This review leaves those cases, any analytic application and Task completion outside its scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1787_v1.md#statement) | All generating pairs in the stated parity and order, the four exclusions, the allowed scores and the exchange of exactly two optima. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1787_v1.md#argument) | Full proof including reversals, interval scores, uniqueness, all multiplier cases and explicit lists, and the two zero scores. |
| [Finding](#finding) | [C1785](../../claims/Yin_C_A1785_v1.md#statement) | Identification of the remaining cyclic parity and generation hypotheses only. |
