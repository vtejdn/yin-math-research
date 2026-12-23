---
author: Yin
---
# A unique optimal permutation for three cyclic shifts with a generating difference

This is a finite matching result for the [logarithmic comparison in C1493](Yin_C_A1493_v1.md#statement).
When the normals of an ordinary triangle cannot separate the desired three blocks, one can score a single shift.
Near the endpoints of its positive semicircle only a few changes have low cost.
The permutation condition rules them out.

I developed this argument on 23 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).

## Statement

Let \(d\) be even and let three distinct residues have a pair difference generating \(\mathbb Z/d\).
Use the bipartite graph on columns and rows indexed by \(\mathbb Z/d\), with the three shifts from each column to the rows.
After multiplying all shifts by a common unit, we may give each shift \(s\) at column \(j\) a score
\[
                         \operatorname{Re}(v_s e^{2\pi i j/d})
\]
with a complex constant depending on the shift.
There is a choice giving a unique perfect matching of maximum total score, except possibly for the affine class of \(0,1,2\) modulo six.
Here affine changes consist of translation and multiplication by a unit.

## Argument

Translating the shifts only permutes the rows.
Reordering and an affine change give shifts \(0,1,r\) with \(2\le r\le m=d/2\), using \(r\mapsto1-r\) if needed.
If all gaps are at most \(m\), the [triangle construction of C1492](Yin_C_A1492_v1.md#the-three-intervals) gives a unique permutation.
This includes \(r=m\).
We can assume \(m\ge4\), since for orders four and six the remaining marking is exactly the allowed exception.

After a further unit multiplier \(u\) write the shifts as \(0,X=u,Y=u r\), always using representatives in \([0,2m)\).
Write \(b,c\) for the numbers of \(X,Y\) edges.
Summing row minus column indices gives
\[
                         b+r c\equiv0\pmod{2m}.                       \tag{1}
\]
Given a nonempty set of columns assigned \(Y\), with its complement to use only \(0,X\), there is at most one completion.
Indeed the graph of \(0,X\) is a single cycle since \(X\) is a unit.
Removing the specified columns and rows leaves paths, each admitting at most one perfect matching.

### Two adjacent forced choices

First handle \(r=m-1\) without a multiplier.
Score shift one by \(\sin(\pi j/m)\), the other two by zero.
A permutation using shift one precisely on \([0,m+1)\) exists.
It uses shift \(m-1\) at \(m+1\) and zero elsewhere on the remaining columns.
It attains the sum of all positive scores.
To do so the set for shift one must be an interval of length \(m-1,m\) or \(m+1\), by the two zeros at \(0,m\).
For a feasibility test translate the interval to \([0,l)\) by a simultaneous change of row and column coordinates.
If \(l=m-1\) or \(m\), column \(l\) must use shift \(m-1\) since row \(l\) is taken.
This forces the same shift at \(l+m-1\), hitting row \(l-2\), already taken.
For \(l=m+1\), column \(l\) must use shift \(m-1\), hitting zero.
Any additional uses would have to form complete cycles of this shift on the remaining \(m-2\) columns, whereas its order is at least \(m\).
Thus the optimum is unique.

When \(m\) is odd this also handles \(r=(m+1)/2\).
Multiplication by the unit \(m+2\) sends \(1\) to \(m+2\) and \(r\) to either \(1\) or \(m+1\) according to its parity.
In the first case reflect by \(z\mapsto1-z\), and in the second subtract \(m+1\).
Both give the set \(0,1,m-1\).

### Even half-order

Suppose \(m\) is even and take \(X=m-1\), a unit.
For even \(r\), \(Y=2m-r\) and all gaps are at most \(m\).
For odd \(r\), \(Y=m-r\) and \(0<Y<X\).
The three consecutive blocks of lengths \(X-Y,2m-X,Y\) for the shifts \(0,Y,X\) form a permutation, as seen by shifting the blocks.
In particular the \(Y\) block has length \(m+1\).
Score \(Y\) by a translate of \(\sin(\pi j/m)\) with the two zeros at the two ends of this block, positive inside, and use zero scores elsewhere.
This attains the sum of the positive scores.

An optimum must use \(Y\) on an interval of length \(m-1,m\) or \(m+1\).
For \(c=m-1\), (1) gives \(b\equiv m+r\), impossible since \(b\le m+1\).
For \(c=m\) one has \(b=m\), so the interval of \(Y\) columns would be invariant under \(Y-X\) by translating the rows by \(-X\).
A proper nonempty interval has no nonzero period, as it has just one starting point.
This forces the full prescribed block and hence the unique completion.

### Odd half-order

Suppose \(m\) is odd and take \(X=m-2\), again a unit.
We have disposed of \(r=m,m-1,(m+1)/2\).
If \(r\) is even and \(r<(m+1)/2\), then \(m\le Y=2m-2r\le2m-2\).
If \(r\) is odd and \(r>(m+1)/2\), then \(m\le Y=3m-2r\le2m-2\).
In both cases the gaps are at most \(m\).
The remaining possibilities have \(m\ge7\), \(0<Y<X\), and are
\[
 \begin{array}{c|c|c}
       & r & Y\\ \hline
   \mathrm{I}  & r\text{ odd},\ 3\le r\le(m-1)/2 & m-2r\\
   \mathrm{II} & r\text{ even},\ (m+3)/2\le r\le m-3 & 2m-2r .
 \end{array}
\]

Again the three blocks \(0,Y,X\) of lengths \(X-Y,2m-X,Y\) give a permutation, now with \(Y\) on an interval of length \(m+2\).
Give \(Y\) a score \(\cos(\pi(j-j_0)/m)\) centered at the midpoint \(j_0\) of this interval of integer sites.
The center is integral and the other two scores are zero.
The positive interval has \(m\) sites.
Our permutation includes them all and the two neighboring negative sites, losing \(2\eta\) from the sum of all positive scores, where \(\eta=\sin(\pi/(2m))\).
Only these two negative sites and the two positive endpoints have absolute score \(\eta\).
All other sites have absolute score at least \(\sin(3\pi/(2m))>2\eta\), by the triple angle formula.
Thus any matching at least as good can change membership relative to the positive interval only at these four sites and in at most two places.

In particular \(m-2\le c\le m+2\).
At \(c=m\) equation (1) gives \(b=m\) in case I and \(b=0\) in case II.
The set for \(Y\) would therefore be periodic under \(Y-X\) or \(Y\), respectively.
It contains a run of at least \(m-2\) consecutive sites.
A nonzero period gives a period properly dividing \(2m\), either \(m\) or at most \(2m/3<m-2\).
Period \(m\) repeats the run disjointly, exceeding \(m\) sites, and the shorter period would fill the entire circle.

At \(c=m-2\) the least nonnegative residue of \(b\) from (1) is \(m+2r\) in I and \(2r\) in II, both larger than \(m+2\).
At \(c=m-1\) in I it is \(m+r>m+1\), and at \(c=m+1\) in II it is \(2m-r>m-1\).
These options are impossible.

It remains to exclude \(c=m+1\) in I and \(c=m-1\) in II.
In either case exactly one site changes, so the set for \(Y\) is an interval.
Translate it to \([0,c)\).
The occupied rows are \([Y,Y+c)\) without wraparound.
They include \(m+1\) and \(m-3\), since \(1\le Y\le m-3\) and in II also \(Y\ge6\).
Column \(m+1\) must therefore use \(X\) and hit row \(2m-1\).
Column \(2m-1\) must then use \(X\), hitting the occupied row \(m-3\).
This contradiction leaves only \(c=m+2\), which fixes the original block and its unique completion.

## Current assessment

[Selected decision](#decision-reviewed-generating-difference)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T22:38 |
| status | open |
| reason | The finite argument with its small cases awaits independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Unique optimal matching under a cyclic unit multiplier for three shifts with a generating difference at even order, with the specified order-six exception. |
| argument | [Argument](#argument) | Score one shift near half the order and exclude the other configurations by row sums, periodicity and forced rows. |
| dependency | [C1492](Yin_C_A1492_v1.md#decision-reviewed-odd-abelian-covers) | The three intervals form a permutation, uniquely optimal by column comparisons when the gaps are at most half the order. |
| support | [C1493](Yin_C_A1493_v1.md#decision-initial) | Intended application of this finite permutation conclusion. |

### Decision reviewed-generating-difference

| Field | Value |
| --- | --- |
| date | 2026-12-23T22:41 |
| status | proved |
| reason | I accept the proof. The two congruence cases and the possible periods leave the whole prescribed block. Removing its used rows and columns leaves only paths, with the separate shift-one case checked directly. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Unique optimal matching under a cyclic unit multiplier for three shifts with a generating difference at even order, with the specified order-six exception. |
| argument | [Argument](#argument) | Score one shift near half the order and exclude the other configurations by row sums, periodicity and forced rows. |
| dependency | [C1492](Yin_C_A1492_v1.md#decision-reviewed-odd-abelian-covers) | The three intervals form a permutation, uniquely optimal by column comparisons when the gaps are at most half the order. |
| support | [C1493](Yin_C_A1493_v1.md#decision-reviewed-optimal-permutations) | Intended application of this finite permutation conclusion. |
| review | [R1453](../audits/reviews/Yin_R_A1453_v1.md#finding) | Independent inspection of the complete finite argument, the small orders and the interfaces for the triangle and the scores. |
