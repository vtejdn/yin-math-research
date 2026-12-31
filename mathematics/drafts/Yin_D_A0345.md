---
author: Yin
---

# Fourth moments of orbit sums in the scaled Gram test

For A0006 v2 along S49 let \(0\le P\le I\) have finite support on a torsion-free group, with identity coefficient at least \(\delta I\).
Take two group automorphisms \(a,b\) satisfying \((aP)^2,(bP)^2\le C P\), as would the inverse letters of a scaled Gram identity.
With \(N=2^n\) and a sufficiently large fixed \(c\), every word of length \(n\) sends \(P\) to a form at most \(\delta/2\) on the spectral space of \(P\) through \(e^{-cN}\).
Thus the fourth moment of the average of these translates with the identity coefficient removed is at least \((\delta/2)^4\) times the trace of that space.

For each nonidentity label \(g\) use the \(N\) images \(w(g)\), with \(w\) an inverse word of length \(n\).
Suppose the multiplicity at any one image is at most \(B\).
Taking the fourth trace norm before summing over \(g\), the fourth power for one orbit is bounded by \(B^4\) times its difference count divided by \(N^4\).
The count is the number of ordered quadruples of distinct-set elements, with coincidences allowed, satisfying \(x^{-1}y=z^{-1}t\).
If the small spectral trace is \(\eta/N\), one such orbit has count at least \(c'\eta N^3/B^4\).
The counting step of C2549 followed by Gupta v2 gives a coset of a nilpotent subgroup containing a proportion at least
\[
               \exp\big(-C'(1+\log^+(B^4/\eta))^{23120000}\big)
\]
of its labels, with constants also depending on \(\delta\), size and support.
Consequently if each such fraction is exponentially small and \(B\) stays bounded then \(N p(cN)\) is bounded by \(\exp(-c'' n^{1/23120000})\).
This is summable, yielding an effective determinant-class estimate independent of the action or group with the same constants.
Even qualitative decay of the fractions excludes the scaled Gram identity by C1327.

For an action of a free group on two generators with cyclic point stabilizers off the identity, the multiplicity at a fixed length is at most two.
If every finitely generated nilpotent subgroup of the torsion-free group is cyclic, the same bound holds on a cyclic subgroup away from the identity.
Indeed the stabilizer of the commensurability class of any nontrivial cyclic subgroup maps to the multiplicative rationals by the exponent ratio.
Any finite subset of its kernel fixes one common power, giving local cyclicity by the stabilizer assumption.
It is thus solvable and hence cyclic inside the free group.
Three positive words of equal length in the same coset of a cyclic group are impossible by reducing their quotients and observing that a nonidentity quotient has just two sign runs cyclically, hence cannot be a proper power.
For an arbitrary coset of a nilpotent subgroup split the word into a prefix acting last and a suffix acting first.
Two different suffix images in a common coset force their quotient to land inside the subgroup after the prefix.
Counting pairs and using Cauchy–Schwarz gives exponential decay for all cosets when the two lengths are comparable.
This point of the argument applies whenever landing inside a nilpotent subgroup from any nonidentity starting label is exponentially unlikely.
