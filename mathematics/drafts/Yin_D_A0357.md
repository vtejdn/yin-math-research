---
author: Yin
---

# Two tests for the loss of inverse columns

For A0006 along S49 use C2782 on \(A M\), with \(M\) a row of integral multiplier blocks \(M_i\), and trial \(Z\) stacked over the respective subgroups.
The kernel inclusion gives \(q_A M=q_A M q_{AM}\) with \(q_A=A^\dagger A\).
Allow any compatible \(x\) on the support of \(A\).
Since \(A M Z=A x-A(x-MZ)\), C2782 (3) bounds
\[
  J_T(x)\le C\big(\log B+J_T(Ax)+J_T(x-MZ)+J_T(A_0^\dagger)\big).
\]
Here \(A_0\) is the transferred integral matrix over the last subgroup.
Allow measure closure of the multiplier sum at fixed \(M\) and fixed group list by continuity at finite height.
For an inverse column \(x\), the \(Ax\) term vanishes.
Take the infimum over all lists with fixed format bounds and a last subgroup having a locally indicable subgroup of bounded index.
The distance up to the logarithm of the multiplier coefficient sum detects precisely the loss at the same cutoff, even varying overgroups.
C1311 allows one to detect the whole loss with any single column of a minimal failure.
In particular two arbitrary such subgroups can be used without any hypothesis on how they generate the ambient group.

Use also the interval deficit of C2517 v2 for this new class of trials \(M Z+E\) of arbitrary finite width, \(\|E\|\le u\).
With \(a\) the deficit before infimization,
\(D_{B u/t}(A M Z)\le a+mt^2\)
by discarding singular values above \(u\) of the tested output.
Thus (2) of C2782 bounds the upper tail of the input after the kernel is removed at \(B^C u/t^{2l+2}\).
The comparison on the remaining output interval gives
\[
 b_A(t^{2l+2}/(B^C u))\le C\left(a+mt^2+b_{A_0}(t)+\sum_W b_W(t)\right).
\]
Use \(u=e^v,t=e^{-v}\) and integrate to height \(T\), or let \(T\to\infty\).
In this case the trials can change separately at every \(u\) with the subgroups and multipliers fixed, as the same auxiliary tests hold throughout.
The cases permit arbitrary kernels and changes to a finite number of input blocks, without inferring an area estimate from a pointwise supremum of changing subgroup tails.
