---
author: Yin
---

# Exact correction of one group list on its full base

For A0006 on S49, the label spread test in C2787 need not see any labels when \(L_0=L\).
Instead assume a shared input as in C1574 and write the exact output equation between base variables \(X,Z\) as
\[
  Y=\sum_{u,v}h f_u x f_v^{-1}h^{-1}P_u Q_v Z=X .
\]
Use the complementary, position-dependent \(P_u\) of C2787.
Each \(Q_v\) can be any product of up to \(l\) gates of fixed rational formats on \(H\), including arbitrary relative inverses.
The input \(Z\) and target \(X\) are over the whole base \(B=H\times G\times L\times F\).
Put \(y_v=g_v c_v\in B\) and \(R_v=T_{i,v_i}\cdots T_{1,v_1}\) for a prefix of length \(i\), with \(R_\varnothing=I\).
The exact equation is equivalent to the following rows on the pair of unknowns,
\[
   T_{i,1-v_i} R_v X=0\quad(1\le i\le d),\qquad
                  R_v X-y_v Q_v Z=0\quad(|v|=d).
\]
Indeed zero wrong terms force the child states to be \(T_{i,b}\) applied to their common parent.
Conversely these equations give a consistent tree whose mismatching coset terms vanish.

Under a rank grid on the complex regular closure of \(H\), use C883.
Normalize each row on the left by the inverse of one plus the sum of its coefficient Grams on the output side.
The free variables \(y_v\) commute with the coefficients.
The common kernel of the rows is determined by boundedly many of them by the rank formula.
On this kernel only boundedly many \(Q_v Z\) can be nonzero, since their freely indexed coefficient images in the horizontal rank formula are in distinct row slots.
In particular arbitrary replacements of all remaining labels are harmless on the exact corrected pair.

For an arbitrary trial use C2787 (4) and (5).
The discrepancies of a state from the prescribed gate applied to its parent are combinations of the two wrong errors and the gate applied to their sum.
Unfold along any selected path, obtaining its row residual as an affiliated linear map on the original coset errors.
The map has controlled positive logarithm from the individual gates, by composing a sequence of state updates with identities on the later residuals, using C1312.
A bounded number of selected paths costs \(O(d)\) gate uses.
Normalizing these rows on the left costs nothing more.
The negative integral of the selected normalized stack is bounded by the losses of finitely many integral systems of size and coefficient sum \(O(d+l)\) over \(H\), by C1577 followed by C516, precisely as in C2786, since only boundedly many paths and labels occur.
The correction of \((X,Z)\) on the orthogonal complement of the full kernel is therefore a fixed affiliated map of controlled positive logarithm on the original coset residuals.
This gives a bound for the negative logarithm of the full coefficient stack over the base without any uniform positive cost on all products.
No label separation or sign away from \(H\) is needed.
The exact kernel can also be retained using a bounded list of original labels plus equations over \(H\).
This permits a subsequent test for many calls with a single residual, and identifies the point where inputs outside the base could invalidate the argument.
