---
author: Yin
---

# An explicit finite integer vector for the bottom of a sum of squares

For Yin on 1 January 2027 UTC along [S49](../strategies/Yin_S_A0049.md#route) for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) I looked for fixed vectors in the coefficient test of [C2925](../claims/Yin_C_A2925_v1.md#statement).
Instead of the free compression column of [C1693](../claims/Yin_C_A1693_v1.md#statement) and [C1950 (8)](../claims/Yin_C_A1950_v1.md#conditional-resolvents), shift the scalar squared sums of the successive powers into free copies.
The lower bound for free projections in [C1342 (6)](../claims/Yin_C_A1342_v1.md#the-bottom-of-a-sum-of-free-projections) then applies.

Use \(T=T_m\) of [C2923](../claims/Yin_C_A2923_v1.md#statement) in either convention over \(J\), \(l=k^2+1\).
Over \(J*\langle v\rangle\) with an infinite cyclic free factor, define integral positive scalars
\[
  W_j=\sum_{a,b}(T^j)_{ab}^*(T^j)_{ab},\qquad S_0=l,\quad
  S_n=m^2 v S_{n-1}v^{-1}+W_n .
\]
Then for a computable integer \(C=C(k,b)\) one has \(\|T\|\le m+C\) by the triangle inequality after removing \(m\) times the diagonal projection.
Use \(U_n=l(n+1)(m+C)^{2n}\), \(h_n=\lceil U_n/m^{2n}\rceil\), \(\xi_n=(2U_n-S_n)^{h_n}\) in the integral group ring.
This is nonzero since \(l m^{2n}\le S_n\le U_n\).
The positive rational
\[
          R_n=\frac{\langle \xi_n,S_n\xi_n\rangle}{\|\xi_n\|_2^2}
\]
computed by squared integer sums satisfies
\[
      \lim (\min\sigma(S_n))^{1/(2n)}
       =\lim R_n^{1/(2n)}=\max(m,\rho(T)).
\]
The same is true with the trace of \(S_n^{-1}\) inverted.
At \(E(B)\le m\), \(R_n/m^{2n}\le\exp(C'\sqrt{n\log(n+2)})\).
At \(E(B)\le m^{1-\varepsilon}\) replace the logarithmic bound by \(C'_\varepsilon\log^2(n+2)\).
Thus no free search for dyadic vectors is needed, at the price of an extension and longer words.

For the proof put \(M_j=(T^j)^*T^j\).
If \(W_j\le t\) on a spectral subspace, its \(l\) direct copies give a compression of \(M_j\) bounded by \(lt\) using \(M_j\le l\operatorname{diag}((M_j)_{ii})\).
Hence \(\tau\mathbf1_{>t}W_j\ge l^{-1}\mathrm t\mathbf1_{>lt}M_j\).
Conversely \(\tau\mathbf1_{>lt} W_j\le l\mathrm t\mathbf1_{>t}M_j\) by adding the diagonal blocks and comparing compressions.
For \(m<a<\rho\) there is a uniform positive lower bound for the mass of \(W_j\) above \(a^{2j}/l\) eventually by [C1505](../claims/Yin_C_A1505_v1.md#statement).
Use a fixed sufficiently large number of final indices \(j\le n\) and their free projections to get \(S_n\ge c_a a^{2n}\).
The baseline \(l m^{2n}\) covers the other case.

For any \(r>\max(m,\rho)\) a fixed positive moment order in C2923 bounds the sum of the upper tails of \(W_j/m^{2j}\) at \((r/m)^{2n}\) by a quantity tending to zero, using an intermediate radius.
This gives a spectral upper bound on a subspace of probability at least half for \(S_n\) by intersecting the low subspaces after shifting and adding.
At \(E\le m\) use the positive moment bound (6) of C2925 with \(p=\sqrt{\log(n+2)/n}\), or (9) there with \(w=\log(n+2)/n\) and \(p=c/\log(en/\log(n+2))\) under slack, treating small indices separately.
This gives the upper bounds with probability at least half and hence also the stated estimate for the reciprocal trace of the inverse.
For any such level \(t\le U_n\), \(R_n\le t+2m^{2n}/e\).
Indeed the weight at \(x\ge t\) relative to its value at \(t\) is at most \(\exp(-(x-t)/m^{2n})\).
The denominator divided by that same value is at least half.
This proves the estimates for the prescribed vector.

### Uniformity at each input's own outer radius

Let \(R=\max(\rho,m),\ w_0=R-m\).
The identity used in C2925 (8) generalizes to
\[
  h_{w_0}(x)-h_w(x)\ge
  \frac{(w-w_0)x}{(w+x^2)(w_0+x^2+x)}\ge\frac{w-w_0}{1+b^2} h_w(x)^2 .
\]
Hence at \(w=w_0+k^2(1+b^2)p+1/n\) the moment proof gives
\[
                 \mathrm t|T^n/R^n|^p\le(n+2)^C e^{Cnp^2}.
\]
It remains to lower bound mass above \(r=R e^{-\delta}>m\).
The disk of radius \(a=m\delta/4\) about \(s=R e^{-\delta/2}\) lies between \(r\) and \(R\) for \(0<\delta\le1\).
On its center the harmonic function \(\Phi(z-m)-\log|z|\) is at least \(\delta/2\).
By the exterior potential formula C2922 (8) the circular mean of the positive part is exactly the Brown integral of \(\log^+(|z|/t)\) at circle radius \(t\), hence decreasing in \(t\).
Integrate over this disk and compare with its containing annulus \(s-a\le |z|\le s+a\).
The Brown integral at \(r\) is at least \(a\delta/(8s)\ge c\delta^2\).
By C1505 (6), \(\mathrm t\log^+(|T^j|/r^j)\ge c j\delta^2\).
For \(n/2\le j\le n\), \(\delta\ge A\sqrt{\log(n+2)/n}\), the upper moment estimate at \(p=c'\delta\) bounds the tail integral beyond \(2j\delta\) by \((j+2)^C e^{-c''j\delta^2}/p\), at most half the lower bound for sufficiently large \(A\).
The singular mass above \(r^j\) is therefore at least \(c'''\delta\) uniformly.
Take \(O(1/\delta)\) final free projections for the lower bound on \(\min\sigma S_n\), or remove \(1/d\) by taking \(\delta\ge C'/d\).
The two conclusions are a uniform error \(O(\sqrt{n\log(n+2)})\) in the logarithms of the three scalar quantities from \(2n\log R\) and lower error \(O(\sqrt{n\log(n+2)}+n/d)\) for \(\log^+ D_{n,d}\) from \(n\log(R/m)\).
For the latter the upper error is \(O(\sqrt{ns})\) with \(s\) as in C2925.
