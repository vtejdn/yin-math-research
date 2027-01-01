---
author: Yin
---

# Normalization in the fixed algebra and the logarithmic defect

On A0006 v2 along S49, combine the directed overlap of C2777 with the conditional normalization of C1926 and the coset separation of C2770.
Let a finite set of group automorphisms have a spectral gap on the orthogonal complement of the fixed vectors for the generated action on \(\ell^2(G)\).
Let \(N\) be the fixed von Neumann algebra, including matrices as needed, and \(H\) the subgroup of labels with finite orbit.
Then \(N\subset M_k(\mathcal N(H))\) by square summability, and the same gap holds for the sum on matrix entries.

For a positive boundedly invertible \(P\), set \(D=m_N(P)\) and \(Q=D^{-1/2}P D^{-1/2}\).
Then \(S=Q/(I+Q)\) and \(I-S=f(Q^{-1})\) have expectation \(I/2\) by C1926.
The quantity \(\Delta(P,a)=\mathrm t\log(P+aP)-\mathrm t\log P\) is unchanged by congruence by the fixed \(D^{-1/2}\) and by simultaneous inversion, by multiplicativity.
Moreover
\[
  \Delta(S,a)
       =\mathrm t\log(I+(aS)^{1/2}(I+Q^{-1})(aS)^{1/2})
       \le k\log2+\Delta(Q,a)
\]
by order, exchanging the two Gram products, and \(aS\le aQ\).
Apply (6) of C2777 to \(S\) and \(I-S\).
For \(t\ge\log4\), \(E_N p_t(S)\le2I/3\), so the total trace is at most three times the squared distance to the fixed vectors.
Integrate the gap inequality to bound both logarithms of \(Q\) by a constant times \(k+\sum\Delta(P,a)\).

If \(P=A^*A+\epsilon I\) for any contractive finite group-ring \(A\), the coset estimate in C2770 now bounds \(J((E_H P)^{1/2}D^{-1/2})\).
Indeed apply it to the stack \((A,\sqrt\epsilon I)^{\rm column}D^{-1/2}\), whose absolute value is \(Q^{1/2}\).
Consequently
\[
  0\le \mathrm t\log(E_H P)-\mathrm t\log P
      \le C\big(k+\sum_a \Delta(P,a)\big)
\]
uniformly as \(\epsilon\downarrow0\).
For proper logarithmic row modules the least splitting subgroup is therefore inside \(H\) if the action preserves the module.
For inner conjugations this forces a finite-index subgroup of the acting group to centralize the finitely generated least splitting subgroup.

The same argument for \(P=A^*A+\pi_{\ker A}+\epsilon I\) permits arbitrary kernels.
Set \(Z=E_H(A^*A)\), and let \(p_0\) be its kernel projection.
Then \(p_0\le\pi_{\ker A}\), so \(p_0D^{-1/2}\) has controlled positive logarithm because \(\pi_{\ker A}D^{-1/2}\) does.
Stack this, the coset parts of \(A D^{-1/2}\) and \(\sqrt\epsilon D^{-1/2}\), separating the cosets only on the finite part.
This yields the same upper comparison with \(Z+p_0+\epsilon I\), hence a coefficient one transfer of the negative logarithm off zero.
This loses no common inverse bound and \(H\) need not have finite index.

Use the cost \(\Delta(P,a)=\mathrm t\log(I+Z_a^* Z_a)\) with \(Z_a=(aP)^{1/2}P^{-1/2}\).
This works for any positive affiliated unit, even without logarithmic integrability on either side.
Congruence by an affiliated unit in the fixed algebra only changes \(Z_a\) by unitaries, by the polar factor of the change in each square root.
Inversion of \(P\) exchanges the cost of \(a\) with that of \(a^{-1}\), since the new operator is the adjoint of the old one for \(a^{-1}\), after applying \(a\).
Use a finite symmetric set of maps.
The proof for \(S\) uses the identity
\[
  Z_a(S) Z_a(S)^*=aS+(I+aQ)^{-1/2} Z_a(Q) Z_a(Q)^*(I+aQ)^{-1/2}
\]
in the affiliated algebra.
Thus both logarithms of \(Q\) are controlled.
Every automorphism fixing the fixed algebra pointwise has bounded cost in terms of these original costs by the product rule applied to \((aQ)^{1/2}Q^{-1/2}\).
This includes all conjugations by unitaries of the relative commutant.
The group-ring specialization at the finite cutoff uses just boundedly invertible \(P\) and unchanged spectral gap.

## Removing the trace error

For positive affiliated units put
\[
  H(X)=\mathrm t\log\cosh(\log|X|),\qquad h(P,R)=H(R^{1/2}P^{-1/2}).
\]
With \(B=(P+R)^{-1/2}(P-R)(P+R)^{-1/2}\), this is \(-\tfrac12\mathrm t\log(I-B^2)\).
This expression decreases upon adding the same positive operator to both inputs, by a contraction on both sides.
It is invariant under simultaneous congruence and may be infinite.
For bounded inputs compare the increment of \(h(P+xI,R+xI)\) by the arithmetic and harmonic means of the inverses.
For \(A=(P+xI)^{-1}\), \(B'=(R+xI)^{-1}\) the negative derivative is
\(\tfrac12\mathrm t((A-B')(A+B')^{-1}(A-B'))\ge (x/4)\|A-B'\|_2^2\).
Consequently
\[
 \int_\mathbb R\| f(e^{-s}P)-f(e^{-s}R)\|_2^2\,ds\le 4h(P,R).
\]
Approximate general inputs simultaneously by congruence with \((I+\epsilon(P+R))^{-1/2}\) and use Fatou.

Use the same conditional normalization \(Q\), with \(u_s=f(e^{-s}Q)\), \(g_s=E_N u_s\).
On \(s\ge0\), \(b_s=f(e^{-s})\), \(w_s=\mathrm t(g_s-b_s I)\) satisfies
\(w'_s\le -\tfrac12\tanh(s/2)w_s+\|u_s-g_s\|_2^2\)
since \(b_s I\le g_s\le I/2\) by convexity after the change at zero.
Integrate with factor \(\cosh(s/2)\).
The same for the inverse gives the negative half-line of the variance.
Thus \(2h(I,Q)\le\pi\int_\mathbb R\|u_s-g_s\|_2^2 ds\), and the gap bounds \(h(I,Q)\) by \(2\pi\sum h(P,aP)/\lambda\).
The product threshold at square roots gives \(H(XY)\le4H(X)+4H(Y)\) also by applying it to the inverse.

Apply this to \(P=X^*X\) for the shear \(X=\left(\begin{smallmatrix}1&2Z\\0&1\end{smallmatrix}\right)\).
The displacement cost is exactly \(\mathrm t\log(I+|aZ-Z|^2)\), by the two scalar singular values.
If \(D=m_N(P)\) in the amplified algebra put \(2Z_0=D_{11}^{-1}D_{12}\).
The involution \(R=\left(\begin{smallmatrix}1&4Z_0\\0&-1\end{smallmatrix}\right)\) is unitary for \(D\).
Therefore \(H(XRX^{-1})\le 8h(I,Q)\) bounds \(\mathrm t\log(I+4|Z-Z_0|^2)\) without a term depending only on the trace.
The normalization can be kept for every subgroup of the full pointwise stabilizer of \(N\).
