---
author: Yin
---

# Which subgroup equations are decided by short words?

On 31 December 2026 UTC I continued A0006 v2 on S49.
C2734 treats the distance of a bounded rational expression to the subgroup algebra.
To pass through another inverse, test whether \(a x=b\) has a solution on \(H\), even when the map on the whole group need not be bounded below.

## A conditional lower bound

For \(a\in M_{p,k}(\mathcal N(G))\), \(b\in M_{p,1}(\mathcal N(G))\) write
\[
  A=E_H(a^*a),\qquad f=A^{-1}E_H(a^*b),\qquad d=b-af,\qquad W=E_H(d^*d).
\]
Assume that \(A\ge\lambda I>0\).
Use \(l\) free copies over the subgroup.
The sum of centered copies of \(a^*a-A\) has norm at most twice the norm of the centered variable times \(\sqrt l\), by splitting into initial letters of the copies.
Thus \(S_l=\sum a_i^*a_i\ge l\lambda/2\) for large \(l\).
Minimize the sum of residual squares over the whole amalgam, giving
\[
 R_l=\sum d_i^*d_i-(\sum a_i^*d_i)^*S_l^{-1}(\sum a_i^*d_i).
\]
The cross terms in the expectation of the square of the centered sum vanish over \(H\).
It follows that
\[
   (1-2\|a\|^2/(l\lambda))W\le E_H(R_l)/l\le W .
\]
This should give a common negative logarithm bound for \(W\) under C2731 (1), first on finitely generated \(H\) and then on all subgroups.
The estimate using the trace of \(W\) should detect exact solvability by finitely many membership tests.
The remaining issue is the singular spectrum of \(A\) when the lower bound is dropped.
For elementary polynomial entries look first at coset restrictions as in C1937 and C2319.
