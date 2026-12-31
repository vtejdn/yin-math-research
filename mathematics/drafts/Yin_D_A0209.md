---
author: Yin
---

# Rational recombination of the interval outputs without a mean condition

On 30 December 2026 UTC I continued [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route) for Yin.
Use the actual interval vectors \(C,Z,x,V\), the nonzero copied operand and the two succeeding word coordinates in [C2574](../claims/Yin_C_A2574_v1.md#statement).
Instead of a scalar left fraction with bounded numbers of terms on an arbitrary group, allow fully coupled rational expressions with inverses at any fixed sizes.
Restrict the auxiliary group to test the role of the visible input coordinates.

Let \(M=B\times\Lambda\) and \(K\) be subgroups of a common group, with \(\langle u\rangle\times\Lambda\le K\) and \(K\cap M\subseteq F\times\Lambda\), where \(F\) is free on \(u_i=a^i u a^{-i}\) by C2574.
Assume the projection of \(K\cap M\) to \(F\) has abelianized image of dimension at most \(d\) over the rationals.
This holds with a uniform bound when the auxiliary letters only involve the free conjugates, the lamps and an independent extra group, by restricting to their projections and adding \(u\).
Take \(K\) locally indicable.
For the output \(R C+Q Z\) with matrices over \(K\), the different heights for \(a\) stay orthogonal.
At height \(1\) only the endpoint \(-t^j a x E_j\) occurs.
Its copied operand \(v_0\) is supported on \(G'_j\), with norm at least \(c\|x\|_2\).
The \(K\)-cosets indexed by \(aG'_j\) are disjoint since \(F\cap aG'_j a^{-1}\) is trivial.
Thus that coordinate is a copy of the tensor \(t^j E_j\otimes v_0\) for the action of \(K\).

At the \(j\) interior negative heights \(y=l-j\), omit the lower endpoint and any coordinate direction \(u_y\) lying in the indicated abelianized span.
This removes at most \(d+1\) heights.
At the other heights we have \(K\cap a^y B_j a^{-y}=1\), since \(F\) meets the conjugate of the original HNN group there just in \(\langle u_y\rangle\).
The appropriate coordinate of \(Z\) is consequently an exact copy of
\[
             t^l E_j\otimes w-\kappa(u)t^l E_j\otimes v .
\]
Its norm is bounded below by \(c V\) by the variance of \(\kappa\).
Any projection over \(K\) of trace \(\beta\) removes at most \(2\sqrt\beta\|x\|_2\) in norm from this coordinate.
For arbitrary matrix coefficients of full column rank, compressing a small spectral projection to its one output coordinate still gives a range projection of trace at most \(\beta\).
Use [C1597](../claims/Yin_C_A1597_v1.md#statement) for the negative logarithm of the rational matrix.
This excludes output below \(c e^{-C 2^j} V\) when \(R\) is injective, and gives a further factor \(\sqrt j\) when \(Q\) is injective.
This is much larger than the needed \(e^{-c P_j}\) even with division by \(\sqrt j\).
No conditional mean assumption enters, and neither matrix needs a uniform operator norm bound.
Check the case of singular \(R,Q\) with simultaneous column conditions and try to allow additional variables overlapping the shift in the \(a\) direction.

## The second equation permits the shift

Take \(K\) containing \(\langle a,u\rangle\times\Lambda\) with \(K\cap M\) equal to that subgroup.
Write
\[
  \Theta=\sum_{l=0}^j t^l a^{l-j}
       =(1-(ta)^{j+1})(1-ta)^{-1}a^{-j},\qquad
  \delta=(t^{-1}-a)\Theta .
\]
These are rational formulas even if the group labels are allowed to depend on \(j\).
Use the same interval assignment, and allow arbitrary fixed rational matrices \(R,Q\) over \(K\) combining the two open row vectors and the two closed row vectors of (6) in C2571.
The second closed row at a step \(t_{ji}^{-1}\) applied to \(v_0\) sees an isolated term \(b_i^{-1}t^{j-1}v_0 E_j\).
It is orthogonal after \(K\)-translations to the rest of that row, by projecting \(B\) onto the free group on \(a,b_i\).
The remaining heights there have different terminal powers of \(a\).
The stabilizer \(K\cap b_i^{-1}G'_j b_i\) is trivial since \(F\cap H=\langle u\rangle\) and \(b_i u^m b_i^{-1}\) uses the base at scale zero.
For scalar common replacements this already suffices when \(Q\ne0\).

For full matrix mixing take a fresh index for every occurrence of a conjugation.
Arrange the first multiplier of every nonconstant monomial to implement \(z^{-1}\), by the three equations
\[
      v=t_{ji}^{-1}v_0,\qquad v'=u^{-1}v,\qquad v''=t_{ji}v'.
\]
Here \(t_{ji}u t_{ji}^{-1}=z\) at every scale.
For an ordinary \(q\) follow this by the conjugate for \(qz\), and for a bit use \(z p(z^{-1}w z) z^{-1}\).
This keeps the input law unchanged.
The unique index \(i\) of these three rows gives a sector not used by other gates.
The output has three possible portions distinguished in the free projection modulo left translation by powers of \(a\).
If the closed second coefficient in the first of the three rows is nonzero, use the isolated \(b_i^{-1}\) term above.
If the closed second coefficient in the third row is nonzero, use \(b_i u^{-1}t_{ji}^{-1} v_0\) with the appropriate lamp.
The stabilizer is trivial by the HNN normal form, using different letters at zero and at \(j\).
Otherwise only the portion with \(t_{ji}^{-1}\) remains in this sector.
Its coefficient on \(t_{ji}^{-1}v_0 E_j\) is a rational column of bounded formula size using \(\Theta,\delta\).
If that column were zero, testing the whole new operator with just \(\xi_1=\Theta,\eta_1=-\Theta,\xi_2=\Theta u^{-1}\) in the first two rows and all other coordinates zero would give a kernel.
This is excluded for an injective replacement.
The stabilizer for \(t_{ji}^{-1}v_0\) is trivial since \(z\) lies outside the original \(G'_j\).

Any remaining nonzero rational column over \(K\) is injective, with uniformly bounded negative logarithm by C1597.
At input mass \(2^{-j-2}\) it therefore has norm at least \(c e^{-C 2^j}\) relative to \(V\).
One can project away the high tails of \(R,Q\) as well, applying the lower bound after a small rank perturbation and obtaining stability under input perturbations with comparable accuracy.
This gives a direct test on actual vectors without a conditional mean assumption.
