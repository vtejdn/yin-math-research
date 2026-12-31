---
author: Yin
---

# Mixing all input coordinates at a free letter

For A0006 v2 on S110 and S49, the scalar construction of D331 extends to an arbitrary matrix at the original number of inputs.
The trace of a small spectral projection need not be spread across all coordinates.
It suffices to route each child edge through a different signed permutation so the sum of the diagonal readings is a scalar times the identity, even with one edge omitted up to a constant.

For \(k\) inputs take \(h\) the least power of two at least \(k\).
The \(kh\) signed permutations given by a cyclic shift and the first \(k\) columns of the \(h\)-square Hadamard sign array act on every numerical matrix by averaged conjugation to the scalar diagonal mean.
Use each twice with opposite signs.
Set \(l=2kh\).
Use \(l\) independent free letters and the identity edge, with respective positive weights \(q\) and one.
The sum \(P\) has augmentation \(I\) and is congruent to it modulo \(q\).
The same weights for the tree work with \(x_0=lq^2/x\) and \(x^2=l(l-1)q^4/(lq^2-1)\) on the other types.
In D331's upper construction assign outgoing value \(w_i U_i y\) to the coset of label \(i\), where \(U_i\) is the corresponding signed permutation.
At each \(h'\in H\) apply \(U_k^*\) to the desired child output in type \(k\).
The sum of energies removed by the projection is now at least a constant times its trace per generation, for every input vector, even with the parent edge omitted.
In the lower bound apply the adjoint permutation before averaging in the reading at the incoming position.
Normalize the diagonal of the spectral inverse to \(I\) by the numerical inverse of \(I-R_{11}\).
The square error of this reading is \(O(\mathrm t R)\) since the off-identity coefficients in all columns together have total squared norm at most this trace.
The scaled row on the immediate children has norm one and disjoint supports, using the same scalar weights as before.

For an arbitrary integral matrix \(A\), let \(X^2=A^*A/c^2+\pi_{\ker A}\) with \(c\ge\max(1,\|A\|_{\ell^1})\).
Use the depth test for \(XP\) on finite integer columns \(y\).
The squared norm on the left equals the infimum of \(\|APy\|_2^2/c^2+\|Py-A^*w\|_2^2\) over finite real \(w\).
Since \(A\) uses only labels of \(H\), use \(w\) on the output cosets of sites of the same maximal depth, with no growth in depth there.
Strict thresholds allow rational approximation of both columns and simultaneous clearing of denominators, since the low projection preserves real vectors.
Thus no rank assumption, kernel oracle or bound on output gap is needed.
The integral of the capped ratio of depth in the logarithm to the least tree depth should give both the individual and uniform tests with explicit comparisons.
This also gives a threshold for counterexamples using only the number of free letters along a path and arbitrary finite data within \(H\).
