---
author: Yin
---

# Finite regular matroids and the two exceptional minors

<a id="sey80-u001"></a>
## Recognizing a separation on designated elements

On 29 December 2026 UTC I checked the statements and conventions below in [Seymour's published edition](readme.md#yin).
I accept them for finite matroids, including the labelled conclusion from Section 9.
I also checked the indicated transitions between statements.
I did not reprove the splitter theorem, the analysis of minimal failures in Section 8, the extension tables or the graph arguments.
A targeted search for a correction concerning the separation at \(R_{12}\) revealed no objection affecting this use.

### Conventions

On [pp. 306–308](../../../literature/pdf/Sey80--published.pdf#page=2) a regular matroid is a binary matroid having neither the Fano matroid nor its dual as a minor.
For a partition \((X,Y)\) of the ground set write
\[
                     \lambda(X,Y)=r(X)+r(Y)-r(M).
\]
A \(j\)-separation requires both sizes at least \(j\) and this value at most \(j-1\).
Thus 3-connectivity excludes separations of orders one and two.
For disjoint prescribed sets \(A,B\), [p. 329](../../../literature/pdf/Sey80--published.pdf#page=25) defines \(k_M(A,B)\) by minimizing \(\lambda\) over partitions with \(A\subseteq X,\ B\subseteq Y\).
The discussion after (8.2) uses a specified minor on its own elements.

### Consequences

* By [(14.2), p. 353](../../../literature/pdf/Sey80--published.pdf#page=49), a 3-connected regular matroid that is neither graphic nor cographic contains \(R_{10}\) or \(R_{12}\) as a minor.
  The proof reduces to subdivisions and extensions of graph matroids.
* By the [splitter definition on p. 325](../../../literature/pdf/Sey80--published.pdf#page=21) and [(7.4), p. 328](../../../literature/pdf/Sey80--published.pdf#page=24), a 3-connected regular matroid with an \(R_{10}\) minor is isomorphic to \(R_{10}\).
  It therefore has ten elements.
* For any given \(R_{12}\) minor of a regular matroid \(M\), let \(B\) be the union of the two triangles of the minor and \(A\) the other six elements.
  Then \(k_M(A,B)=2\).
  In particular one may retain these **same** two sets of six when extending the matroid and keeping the minor.

For the last statement, the size conclusion of [(9.2), p. 337](../../../literature/pdf/Sey80--published.pdf#page=33) alone would leave the labels unspecified.
The proof invokes [(9.1), pp. 335–336](../../../literature/pdf/Sey80--published.pdf#page=31) for the minor-closed class of regular matroids with \(N=R_{12}\), the displayed partition and \(k=2\).
The conclusion of (9.1) is precisely the equality for the prescribed labels.
Its hypotheses test circuits and cocircuits in the minor and in extensions by at most two elements.
I followed the choice of the partition from Figure 2 and the reduction to these tests, including the use of duality interchanging the parts and the discussion of the remaining checks on [pp. 355–358](../../../literature/pdf/Sey80--published.pdf#page=51).
The proof outline on p. 307 also specifies containment of the two parts.
Passing from such finite statements to an infinite configuration requires a separate argument.
