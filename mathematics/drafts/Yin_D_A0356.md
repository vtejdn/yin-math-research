---
author: Yin
---

# Rational equations simulating binary choices without separate address inputs

For A0006 along S49 after D354, drop the monomial condition on the actual moves and allow unbounded relative inverses in a finite list of fixed rational formats.
C1362 tests each address by weights with small errors there.
Here only the common input projection \(Q\) is tested, possibly not commuting with the addresses or the ideal letters.
This is the case needed for a lifted system rather than assigned weights.
C2619 and C516 already identify small space in two specified scalar readings with a determinant test.
Use the joint short word errors to obtain a single bounded integral test without summing a separate small singular count per address.

Use actual \(A_i\in M_k(R_{\mathbb Q}(G))\) and bounded ideal \(B_i\) as in D354, normalizing \(A_1=I\) for the known identity or taking it as a tested variable.
Assume (1) on words in the \(A_i,A_i^*\) of length at most \(k+3\), including ideal adjoints.
Consider the relations of unitarity, pair commutation, first letter identity and \((A_i-I)(A_j-I)(A_i-A_j)=0\).
Take the common kernel of the relation rows followed on the right by words of length through \(k\).
Under integral ranks, the sequence of kernels stabilizes by that time, even if it is zero.
Indeed the next one is obtained by requiring each letter and adjoint send the current input back into the previous kernel.
Whenever a strict decrease occurs it costs one unit of summed trace.
One can select at most \(k\) of all the rows in sequence, preserving the final kernel \(p\).
Each rank check uses a bounded template by graph equations.
Otherwise an integral matrix of bounded complexity already has nonintegral rank.

On \(p\) the \(A_i\) reduce to bounded commuting unitaries satisfying the binary relations.
They have at most \(k\) patterns of equality by integral ranks on the kernels after appending the equalities.
Indeed the projections there commute and the trace of each atom is an integer by inclusion-exclusion and the same finite drop argument for arbitrary intersections.
On any such pattern all \(A_i\) equal the identity or the same second letter, since all differences specified unequal have trivial kernel.

Let \(T\) stack just the selected rows.
For \(Q\) as above, \(\|TQ\|_2\le C_k e^{-t}\).
Remove from \(Q\) the right support of the component in the spectral window \((0,e^{-t/2}]\) of \(|T|\), costing its trace once.
This is bounded by the positive count for a single integral test \(M\) of bounded format via C516.
The remaining projection \(Q'\) has \(\|(1-p)Q'\|_2\le C_k e^{-t/2}\).
Every tested word \(w(A)\) acts by a unitary on \(p\) with \(p\) reducing it.
Hence \(\|(1-p)w(B) Q'\|_2^2\le C_k e^{-t}\) by comparison of the two norms on \(p\).
This only uses actual word errors on \(Q\), without moving through any unbounded coefficient outside the exact reducing space.

Use the product of differences choosing one pair per exact pattern on \(p\) as in the row test of D354.
If the prefix differs from every pattern, the ideal product is a power of \(U-I\) up to sign there.
It vanishes in the actual representation on \(p\).
The estimate on the complement and the Haar arcs give \(2(k+1)/D+C_k(1+t)^{2k} e^{-t/(2k+1)}\) plus the one small singular count normalized by \(k\).
The integral test is independent of \(Q\) and \(t\), and its word format independent of \(d\).
At the scales of C1108 any successful simulation of fixed rational formats with trace times depth tending to infinity forces the bounded-format test itself to violate the uniform lower bound or gives a rank failure.
The joint word hypothesis need not follow from a final small residual.
