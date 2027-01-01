---
author: Yin
---

# Applying orbit sums to every gate of the prescribed circuit

For A0006 v2 on S49, the original inputs and every intermediate coordinate can be computed with internal word lengths at most two on the simultaneous column matrix in C2801 (2).
Use the scalar circuits in C1108, replacing any unnecessary translations inside a scalar computation by the identity via the augmentation.
In the top rows of \(W\) all terms are point edges \(b\), since \(V_g\) uses only scalar operations after the right translation, even on the correction rows.
In \(XW\), typing the inputs by top and bottom, \(B_*\) acts by scalars on the top and the lower left block adds an inverse point edge \(a^{-1}\).
The right blocks operate on the identity.
Use \(b\) for the upper right, \(b\) then \(a^{-1}\) in the scalar middle term, one line label on the diagonal, and \(\zeta\) and a line edge in the correction.
In the off-diagonal circuit C1110 (2) there is one auxiliary edge on each side of the integer matrix and no other translation.
Thus even when the arithmetic batches mix inputs, every gate only sums paths using at most two letters in total with the input label.

Consequently the section counts per assigned pair in D379 are uniformly bounded by D378 for these gate values, even with arbitrary scalar recombinations of all of them.
More generally, for internal word lengths \(L_d\), (2) of the orbit argument gives
\[
             P (|J|-q)\le C_B \sum_d \log(2+L_d)
\]
for the residuals in C2801.
In particular at bounded row and column cost, bounded internal labels, and \(M=o(P|J|)\), nearly all private positions remain independent in the projection of the kernel of the divided action.
If the factor of C2804 is present there is no such kernel.
This applies to the actual equal weights in every overgroup with no normality condition.
