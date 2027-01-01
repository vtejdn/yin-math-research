---
author: Yin
---

# Comparing a changed small spectral space in integrated trace

For A0006 v2 along S49 let \(P\) be any positive injective contraction in \(M_k(\mathcal N(G))\), with summed trace and identity coefficient at least \(\delta I\).
Take a distribution on a finite list of group automorphisms and write \(M\) for the corresponding average on \(\ell^2(G\setminus\{e\})\).
Let \(0<r\le1\) and for each map \(a\) assume \(J((aP)^{1/2}P^{-r/2})<\infty\), where \(J\) integrates the positive logarithm under the summed trace.

Write \(p_t=\mathbf1_{[0,e^{-t}]}(P)\).
The cost bounds
\[
           \int_0^\infty \mathrm t(p_t(I-a p_{rt}))\,dt
                 \le C_r(k+J((aP)^{1/2}P^{-r/2})).
\]
Indeed use \(A=P^r,B=aP,D=A+B\).
For \(p_s(A),p_s(D)\) the difference of the integrated traces is bounded by the relative logarithm of \(D\) against \(A\), via (3) of C2770 and a scalar cutoff comparison.
In the reverse direction
\(\int_0^\infty \mathrm t(p_s(D)(I-p_s(A)))\,ds\le k\)
since \(D\ge A\); one can use \(I-p_s(A)\le e^s A\) and integrate \(e^s D p_s(D)\) spectrally.
The same is true with \(B\).
Use the triangle inequality for \(p_s(A)(I-p_s(B))\) through \(p_s(D)\), then \(s=rt\).
The estimate iterates on products of automorphisms by inserting successive projections at the rescaled parameters.

For a fixed length \(n\), average the word estimates and compare the overlap
\(\int_0^T\mathrm t(p_t M^n p_{r^n t})\,dt\) with the full integral.
On the identity label the overlap costs at most \(1-\delta/2\) of the integral after an initial interval, because \(E_e p_s\le (1-\delta)/(1-e^{-s}) I\).
Off the identity Cauchy–Schwarz costs at most \(\|M^n\|r^{-n/2}\) times the integral.
Thus a spectral radius strictly below \(\sqrt r\) suffices for finiteness and quantitative transfer.
For \(r=1\) the resulting criterion is symmetric at the level of finiteness.
At \(r=1/2\) the average of just two letters has a lower radius bound \(1/\sqrt2\) for permutation inputs, explaining the critical regime of C2773.
A third expanding direction would change the comparison.
