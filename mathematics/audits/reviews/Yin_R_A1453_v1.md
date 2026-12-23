---
author: Yin
---
# Optimal matchings for three shifts with a generating difference

## Finding

I independently checked the full finite argument of [C1494 through its initial decision](../../claims/Yin_C_A1494_v1.md#decision-initial) at 2026-12-23T22:40 UTC.
I worked in a separate agent context without participation in the proof, using the fixed proposal, its cited mathematical interfaces and the applicable rules.
I received no development discussion, defense or earlier review of this proposal.
The stated existence and uniqueness conclusion holds with the indicated exception left open.

Translation permutes rows with the columns fixed, so the scores transfer back after normalizing a generating pair to \(0,1\).
Reflection interchanges that pair and takes the third residue into \([2,m]\).
For shifts \(0,a,b\) with \(0<a<b<2m\), the block lengths \(b-a,2m-b,a\) give disjoint row intervals covering the circle.
In C1492's construction a gap of length \(m\) is unique if present, and shortening it by \(3/4\) leaves each neighboring gap at most \(m-1+3/8\).
The cuts cross no sample and the two bounding normals give a strict vertex maximum in each column.
This includes order four and the normalized marking \(0,1,3\) at order six.
Only \(0,1,2\) remains there.

For \(r=m-1\) and \(m\ge4\), the shorter runs of ones force a collision at row \(l-2\ge1\).
The longest run forces the return to zero, leaving fewer than \(2m/\gcd(2m,m-1)\) columns for any further cycle.
For odd \(m\), multiplying \((m+1)/2\) by the unit \(m+2\) gives \(1\) or \(m+1\) as claimed, and both affine reductions recover this case.

The multipliers \(m-1\) for even \(m\) and \(m-2\) for odd \(m\) are units since their common divisors with \(2m\) divide two and four respectively and are odd.
I checked the resulting gap ranges and the block lengths in both parities.
For even \(m\) and odd \(r\), the two free endpoints give exactly the three possible sizes.
At \(c=m-1\) the required \(b=m+r\) exceeds the available columns, and at \(c=m\) invariance under \(Y-X\) contradicts the unique interval start.

In the remaining cases with odd \(m\ge7\), the next absolute score is \((3-4\eta^2)\eta>2\eta\).
At most two sites can change membership, all at the ends of the positive interval or just outside it, leaving a run of length at least \(m-2\).
At \(c=m\) its repetition by period \(m\) already exceeds the prescribed size, while every smaller divisor period fills the circle.
Reducing \(-rc\) modulo \(2m\) at \(c=m-2\) gives \(m+2r\) in I and \(2r\) in II, each between \(m+3\) and \(2m-1\).
The residues \(m+r\) at \(m-1\) in I and \(2m-r\) at \(m+1\) in II likewise exceed capacity.
Each remaining one-site change gives an interval with \(1\le Y\le m-6\) in I or \(6\le Y\le m-3\) in II.
Its occupied rows contain \(m+1,m-3\) without wrapping, so the forced steps from columns \(m+1,2m-1\) collide as asserted.
In both parities the full block fixes a nonempty set of \(Y\) edges, breaking the single cycle of the other shifts into paths with at most one completion.

The scores all have C1493's allowed form, and its general comparison accepts the same unit change.
That comparison is an intended application and supplies no premise here.
I found no missing source for the finite proof.
This finding covers neither the logarithmic comparison itself nor Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1494_v1.md#statement) | All even orders with a generating pair difference, permitted scores and the affine exception modulo six. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1494_v1.md#argument) | Full normalization, small orders, forced choices, both parity cases, score bounds and uniqueness of completion. |
| [Finding](#finding) | [C1492, three intervals](../../claims/Yin_C_A1492_v1.md#the-three-intervals) | Block permutation for arbitrary distinct shifts at even order and strict column maxima when the gaps are at most half the order. |
| [Finding](#finding) | [C1493, statement](../../claims/Yin_C_A1493_v1.md#statement) | Compatibility of the multiplier and score convention with the intended application only. |
