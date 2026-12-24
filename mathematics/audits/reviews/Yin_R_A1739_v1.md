---
author: Yin
---

# Independent review of the two coefficient ratios at the first signed norm scale

## Finding

At 2026-12-24T21:44 UTC I independently checked the full [C1777 v1 proposal](../../claims/Yin_C_A1777_v1.md#decision-initial) for Yin.
The argument passes conditional on the [statement of C1776 v1](../../claims/Yin_C_A1776_v1.md#statement) through its initial decision.
I had no role in developing the proof and received the fixed proposal, its required mathematical inputs and the review instructions in isolation.
I formed the finding without proposer discussion, defenses or prior verdicts on C1777.
I checked the cited interfaces, including the accepted scope of the earlier structural and cyclic results, and assumed C1776 without reviewing its proof.

The hypotheses agree with C1775, including the strict size bound.
On a cyclic component the tree translations of C1762 leave a constant or one-variable integral symbol with the original trace.
Its generic rank is its almost everywhere rank and the sum of squared maximal minor moduli has nonnegative mean logarithm for positive rank.
This part of C1762 needs no small-norm threshold once cyclicity is known.
Zero blocks contribute nothing.
Consequently either obstruction persists on the unique noncyclic block, and the other blocks contribute at most their combined vertex count times \(\log 3\).
Taking the adjoint preserves both the positive singular law and the label product of each walk, since reversing the edge convention also inverts its label.

If the exceptional label needs to move, deleting its bridge leaves two pieces in the attachment.
A constant change of coordinates on the piece towards the chosen port, except at that port, moves the label to the unique attachment edge there.
This gives the old generator or its inverse, with disjoint row and column positions for the two attachments.
The central columns are independent since their Gram matrices are \(2I\) for \(H\) and \(3I\) for \(D,W\).
Extending a nonsingular central minor by pivots in its Schur complement keeps the required central rows and columns.
C1776 forces \(uz-vw\ne0\) for this minor, since the alternative of integer rank and nonnegative logarithm has already been excluded.

The difference between the two numbers of matched ports of an attachment is fixed by the internal column and row counts.
In \(D,W\) the central columns consume at least three distinct central rows.
Thus one fixed attachment uses no port in any matching, excluding its variable and contradicting the nonzero coefficient determinant.
In \(H\) each variable must occur with both exponents.
For mixed pairs this forces zero imbalance in each attachment.
After ordering the pairs diagonally, the shuffles of the equal row and column lists have identical signs.
The residual central determinants in the order \(1,x,y,xy\) are \(-2,-1,1,1\).
For the pairing by sides exactly one port is used on each side.
The row and column shuffles depend separately on the two choices, and the remaining entries in that order are \(1,1,1,-1\).
Each table acquires only separate factors for the two exponents.
A vanishing factor would make an entire row or column of the table zero.
Hence all four coefficients survive, the factors cancel in \(uz/(vw)\), and the ratios are \(2\) and \(-1\), respectively.
The ordered term is \(zab\) by the stated C1776 comparison.

Testing coordinate vectors on both sides gives a sum of squares below five at each vertex, hence at most four edge choices there.
After fixing the matched edges outside the four disjoint stretches, the free vertices lie on subpaths of the two connecting paths.
Degree two precludes extra edges, and each subpath has at most one perfect matching, including after deleting vertices for the minor.
This gives the stronger coefficient bound \(4^{d-4t+2000}\).
For \(d=2N\) and \(t=\lfloor N/2\rfloor-k\), it suffices to take \(2^k\ge 3\sqrt2 C+C^2\).
For \(t=\lfloor\alpha N\rfloor-3\) one has \(\|B\|^2-9/2\le8\,2^{-\alpha N}\le2^{-t}\), and \(6t-3000>2N\) eventually for \(\alpha>1/3\).
The two stated height bounds follow, with no obstructing block eventually when \(\alpha>1/2\).
The excess \(d-4t+2004\) is at least four when needed, so it also absorbs a constant in a lower bound linear in logarithmic height.

With generic rank \(r\) on the noncyclic block, \(j\) is \(r-1\) plus the other ranks.
Adding the cyclic logarithms to the C1776 inequalities gives (3), including simultaneous negative divergence.
In the square injective case the total rank exhausts both dimensions, forcing every block to exhaust both of its dimensions.
The upper rank bound of C1776 then forces \(r\) to equal the block size, and its comparison gives scalar rank one and equality of the two logarithms.
Dividing out a common factor \(g>0\) subtracts \(\rho(T)\log g\) from the scalar logarithm and preserves rank and negative divergence.

I found no missing source at the invoked scope.
The polynomial mean formula used in C1762 is identified in [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure).
The review establishes the reduction subject to the stated input and makes no assertion that either obstruction occurs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1777_v1.md#statement) | All hypotheses, central graph, ratios, heights, rank and logarithm conclusions, square cases and conditional loss bound. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1777_v1.md#argument) | Whole argument including both matching tables, the path count, estimates and the spectral comparison conditional on C1776. |
| [Finding](#finding) | [C1774 v2](../../claims/Yin_C_A1774_v2.md#decision-reviewed-four-ports) | Central matrices, port positions, signs and independence of columns. |
| [Finding](#finding) | [C1775](../../claims/Yin_C_A1775_v1.md#decision-reviewed-two-returns) | Unique noncyclic block, two separated labels, attachment incidences and disjoint stretches at the stated depth. |
| [Finding](#finding) | [C1776](../../claims/Yin_C_A1776_v1.md#decision-initial) | Statement only, assumed for any nonzero maximal minor, including the ordered scalar, rank bound, divergence and injective equality. |
| [Finding](#finding) | [C1762](../../claims/Yin_C_A1762_v1.md#decision-reviewed-norm-threshold) | Translation, trace and integral Laurent calculation on already cyclic blocks. |
