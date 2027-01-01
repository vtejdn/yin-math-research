---
author: Yin
---

# Cyclicity of the residual directions in one row

On S49 for A0006 v2, if the proposed equal weights in D372 are used, a single output row would have to support many columns with the same scalar multiplier.
Let \(F\) be an affiliated column over a torsion-free group with \(X_i=F(1-h_i)\in(\mathbb QG)^n\) for a finite nonempty family of nonidentity \(h_i\).
Assume \(F\) is not finite.
By C2797 (1) applied to its different finite lists of cosets of \(\langle h_i\rangle\), their intersection \(L\) is infinite cyclic.
The subgroup \(K=\langle h_i\rangle\) centralizes \(L\).
For \(l\) generating \(L\), \(A=F(1-l)\) is finite.
Its projection to the right orbit space \(G/L\) is nonzero, since vanishing of the coefficient sums would permit division by \(1-l\) with finite support.
From \(A(1-h_i)=X_i(1-l)\) it follows that this finite vector is invariant under every \(h_i\) acting on the right, so \(K/L\) is finite by freeness.
The torsion-free group \(K\) is thus cyclic.
This also follows by the transfer homomorphism to \(L\), which on \(L\) is multiplication by the index and has trivial kernel.
For \(K=\langle t\rangle\), the nonzero exponents \(h_i=t^{b_i}\) have greatest common divisor one, so \(F(1-t)\) is a finite integral combination of translates of the \(X_i\).
All \(X_i\) are the same finite column multiplied on the right by geometric sums.
Their projections to \(G/\langle h_i\rangle\) consist of \(|b_i|\) copies of the profile on \(G/K\), with simultaneous sign if \(b_i<0\).

For placements of C2799 with residual \(Y W_j=a e_r w'_j(1-\zeta)\xi_j\), \(h_j=w'_j\zeta (w'_j)^{-1}\), \(F=aY^\dagger e_r\).
The private identity term ensures the projected profile is nonzero since the right \(\zeta\)-orbit stays in that one \(H\)-coset.
Can profiles or support constraints force many output rows even for the new weights?
A right translate of a profile gives equality of the positions carrying each specified value up to the \(|b_i|\) multiplicities.
This imposes restrictions on how all missing positions would have to be supplied by added gates.

## Distinguishing equal weights by counting reductions

For raw columns of C2801 with \(a_b=1\), no added rows and all assigned pairs distinct as in C2799, every row on a column has just one group label or vanishes.
The nonidentity rows have nonpositive coefficients because the table representatives, sheet kernels and interpolated rows in \(V\) are nonnegative.
There is just one positive coefficient, the private identity.
Allow residual \(Y W_i=a e_r g_i(1-\eta_i)\) with \(\eta_i\) any nonidentity element of the original group \(H\).
Each right \(\eta_i\)-orbit thus sees at most one term, since it stays in its own coordinate and \(H\)-coset.
In the preceding profile formula a single positive coefficient forces \(|b_i|=1\).
The resulting normalized columns at a common output row are right translates up to sign.

Compare two such columns in one copy with the same \(u,b',l\), having initial indices \(b_1<b_2\).
Use the mod \(p\) support of \(Q W_i\).
Only the table containing \(p\) survives.
At every \(t\), and each of the \(y\in[16P]^{20}\), only the sheet \(l-pu\) is used.
The surviving coefficient is nonzero exactly for
\[
           c_t f(t-b_i)\prod_{h=1}^{20} f(y_h-b'_h)\ne0\bmod p .
\]
The number of permitted \(y\)'s is at least \((p-2s)^{20}\), already from \([p]^{20}\).
Among \(t<s\) exactly one position survives.
Above that interval the possible sites are \(t\ge s+b_i\), subject to \(p\nmid c_t\).
For \(s\le t<2s\) all \(c_t\) are nonzero integers.
Indeed differentiating \((1-X)C(X)\) gives \(-s\binom{M+s}{s}X^{s-1}(1-X)^M\), so successive changes \(c_t-c_{t-1}\) alternate with rapidly increasing absolute values for \(s\le t<2s\).
Their bit bounds are \(O(s)\), so choose one of the primes of \(Q\) not dividing \(c_{s+b_1}\).
The difference in main counts is at least \((p-2s)^{20}\), too large for the entire \(O(SP^9)\) extra width to offset.
Thus at most \(k\) different values of \(b\) fit at each fixed \(u,b',l\) and copy.
The position count of C2799 still applies with this local multiplicity.
For its nonvanishing range buy one prime per table only if the corresponding coefficient is nonzero there, or instead average over all primes using that each \(c_t\) in the indicated initial interval is missed by a vanishing fraction of primes.

For the occupied-position count use \(2s\le t<3s\).
The derivative argument still works since \(M=84(s-1)+1\), so all the differences there have strictly increasing magnitude relative to the preceding terms.
Each of these \(c_t\) misses only \(O(s/\log P)=o(P/\log P)\) of the chosen primes as nonzero reductions.
Select one prime per table uniformly for the count, or use at each \(t\) a separate prime from each of the \(\gg P^{0.1}/\log P\) tables where some prime sees \(c_t\).
The slot fixes \(t\), so the latter choice preserves the same multiplicity estimate.
This distinction from C2799 needs no bound on the complexity of \(Y\).
For a bounded integer \(Y\) the absence of auxiliary positions mixing tables is already prohibitive by the denominator of just one output.
Include this simpler test and distinguish it from the row bound.
Allow extra positions whose \(Q\)-scaled reductions have at most \(o(P^{20})\) nonzero terms per prime per column, provided the positive counts on private orbits stay controlled.
More generally, any proposed solution exchanging two \(b\)'s with the same sign of exponents and the same number of positive projected coefficients must pay for their difference in the extra reductions.
