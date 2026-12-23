---
author: Yin
---

# Circuit lengths in the local development of a polygon of groups

<a id="bh99-u001"></a>
## Direction of the inequality in II.12.29

For Yin on 23 December 2026 UTC I checked the [1999 volume](readme.md#yin), [II.5.6 on p. 207](../../../literature/pdf/BH99.pdf#page=230), [II.12.26–27 on p. 388](../../../literature/pdf/BH99.pdf#page=411) and [II.12.29 on pp. 389–390](../../../literature/pdf/BH99.pdf#page=412).
At a corner with group \(W\), incident side groups \(A,B\) and face group \(F\), identify the groups with their images at that corner.
The graph \(\mathcal G\) in II.12.29 has vertices \(W/A\sqcup W/B\) and edges \(W/F\), with \(wF\) joining \(wA\) to \(wB\).
An edge subtends the polygon angle \(\alpha>0\) in the metric link, with the same total length after subdivision.
The girth counts edges in a shortest circuit and is infinite for a forest.

The [first paragraph on p. 390](../../../literature/pdf/BH99.pdf#page=413) prints \(2\pi\ge\alpha\,\mathrm{girth}(\mathcal G)\).
This inequality is reversed.
By II.12.27(2) the relevant link must be CAT(1), and II.5.6 requires every injective circuit to have length at least \(2\pi\).
The resulting criterion is
\[
  \alpha\,\mathrm{girth}(\mathcal G)\ \ge\ 2\pi .
\]
The next paragraph of p. 390 uses this latter direction for a four-cycle and an angle at least \(\pi/2\).
For a strict test take \(W=C_2\times C_2\), let \(A,B\) be the two factors, take \(F=1\) and choose a Euclidean corner of angle \(\pi/3\).
Then the graph is a four-cycle of length \(4\pi/3\), satisfying the printed inequality and failing the link condition.

This is a local error in II.12.29.
I use the coset description there and the two separate criteria above in applying [II.12.28](../../../literature/pdf/BH99.pdf#page=412).
I checked these statements and the implication for the link, without inspecting the full developability proof or later editions.
