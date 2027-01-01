---
author: Yin
---

# Comparing a restricted form to a reference in the subgroup algebra

Along S49 for A0006 v2 separate the subgroup step from the gap estimate in D351.
The coset condition needed from C2075 (2) is only the order \(X\le r E_H X\).
This permits a comparison without any trace error, even with arbitrary kernels.

In a finite tracial algebra let \(E\) project onto a von Neumann subalgebra and \(0\le W\le Q\) be bounded with \(Q,V=E W\) boundedly invertible and \(W\le r V\), \(r\ge1\).
Then
\[
  \mathrm t\log V-\mathrm t\log Q\le 102r\,\mathrm t g(Q),\qquad
  g(x)=\log((1+x)/(2\sqrt{x})).
\]
Indeed \(N_V(t)\le 2r N_Q(t/2)\) for strict upper tails.
On the corner \(V>t\), normalize \(W\) by \(V^{-1/2}\) with expectation one, norm at most \(r\), and use the space above \(1/2\) as in C2770 (7).
For \(p=\mathbf1_{(0,8]}(V)\), \(q=I-p\),
\[
 \mathrm t(p\log V)\le\mathrm t(p(W-I))\le
 \mathrm t(p((Q\wedge 8I)-I))+8r N_Q(8).
\]
To see this compress further to \(p\wedge \mathbf1_{(0,8]}(Q)\), losing at most \(N_Q(8)\) in trace.
On this part \(W\le Q\) gives the comparison and \(pWp\le8rp\) pays for the remainder.
Dropping the complement of the clipped linear term costs at most \(\mathrm t q\).
Now
\[
 \min(x,8)-1-\log x\le18g(x),\qquad
 \mathbf1_{x>4}\le 5g(x),\qquad
 \mathbf1_{x>4}(1+\log(2x))\le22g(x)
\]
by derivatives, \(g(4)=\log(5/4)\ge1/5\) and \(\log x\le2g(x)+\log4\).
The trace of \(q(I+\log V)\) costs at most \(44r\mathrm t g(Q)\) by the tail estimate.
The total is \(18+40r+44r\le102r\).

Apply this after congruence by \(D^{-1/2}\) for \(D\) in the target algebra.
Use \(Q\) from \(X+\pi_{\ker X}+\epsilon I\), \(W\) from \(X+\pi_{\ker E X}+\epsilon I\), since \(\pi_{\ker E X}\le\pi_{\ker X}\).
Then \(V\) comes from \(E X+\pi_{\ker E X}+\epsilon I\).
The same works without either correction, proving a cutoff bound.
When the gap of D351 holds for an action with fixed algebra included in the target algebra, the right side is bounded by the generator costs, decreasing weakly when \(\epsilon I\) is added to both arguments.
Letting \(\epsilon\downarrow0\) gives the omitted-zero estimate with coefficient one on the restricted logarithm.
For conjugations by generators the target can be the subgroup of finite conjugacy classes, hence amenable.
Check both determinant questions on the actual integral matrices in that case.

Use \(X=A^*A\) without dividing by the coefficient norm.
The signed comparison then contains no rank difference or term in the upper norm.
The smaller integral Gram has nonnegative omitted-zero trace log in the sofic case.
Only the converse bound on the displacements needs the norm, and it follows by upper bounding the arithmetic mean by \(c^2I\).
