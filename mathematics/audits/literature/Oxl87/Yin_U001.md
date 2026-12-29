---
author: Yin
---

# Prescribed triples in a nonbinary matroid

<a id="oxl87-u001"></a>
## The line and the whirl

I checked [the published edition](readme.md#yin) on 29 December 2026 UTC, reading the scanned definitions and the statement of [Theorem (1.9) on p. 665](../../../literature/pdf/Oxl87--published.pdf#page=3).
I accept this finite result at the following scope.
I read parts of the proof strategy and its last case, without reviewing the proof of the theorem or its structural inputs.

Let \(M\) be a finite 3-connected matroid without a representation over \(\mathbb F_2\).
A specified three-element set \(X\) is contained in the ground set of a minor of \(M\) of one of these forms.

* \(U_{2,4}\), the rank-two matroid on four points in which every pair is independent.
* The rank-three whirl, with \(X\) either its rim or its set of spokes.

There is no independence or coindependence condition on \(X\).
On [p. 664](../../../literature/pdf/Oxl87--published.pdf#page=2) the separation of order \(j\) uses two parts of size at least \(j\) with sum of ranks minus total rank equal to \(j-1\).
Excluding exact separations of orders one and two agrees with [the convention in Seymour](../Sey80/Yin_U001.md#conventions), since a split with value zero and both sizes at least two already gives a separation of order one.

### Wheel and whirl

For the order-three wheel the three edges of a triangle form the rim and the edges joining its vertices to the hub are the spokes.
In the whirl the circuits are the wheel cycles other than the rim, together with the rim enlarged by any one spoke, by the definition preceding (1.7) on p. 665.
Hence both the spokes and the rim are bases.
In any column representation with the spokes as coordinate vectors each rim column has nonzero coordinates precisely at the two incident spokes, by the triangle containing it.
The rim columns together are invertible.

The [earlier announcement in Oxley's note](../Oxl85/readme.md#unaudited-discovery-overview) provided a locator.
The published theorem above suffices also for deriving pair conclusions.
The separate result of Seymour in 1981 on specified pairs is not an input here.
