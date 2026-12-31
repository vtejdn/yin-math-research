---
author: Yin
---

# Compressing the spectral projection to independent coordinates

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route), test all dispersed columns in the realization of C2575 by the Fourier coefficients of a single orthogonal projection.
The local input is the independence of the coordinates there and in C2583.
No external estimate is needed for the distinct coordinate argument.

## At most one retained coefficient per entry

Let \(K=H^P,\ G=K\rtimes P\), \(F\subset P\) finite of size \(N\), with representatives \(w_x\) at the distinct sites and \(W=(w_x)_{x\in F}\).
Start with a scalar projection \(Q\) in the group von Neumann algebra of \(G\) of trace \(q\).
The positive contraction
\[
        T_{xy}=\mathbb E_{H_e}(w_x^{-1} Q w_y)
\]
has trace \(Nq\).
The coefficients are those of \(Q\) on the sets \(w_x H_e w_y^{-1}\).
For a fixed displacement \(p=xy^{-1}\) these sets are coordinate lines in \(Kp\) with distinct variable coordinates \(x\).
The incidence graph of lines and points is a forest.
In any cycle each coordinate could change at most once around the cycle and so could never change.
Thus one can keep at most one point of each line so every occurrence of every other point is counted at most once among the discarded positions.
Root each tree at a point and keep the parent point at each line.
For \(p=1\) use the identity.
Removing the diagonal entries \(qI\), the remaining part of \(T\) is the sum of an array with at most one Fourier coefficient per off-diagonal entry and an error of squared trace norm at most \(q-q^2\).
The first array has squared trace norm at most \(N(q-q^2)\).

For a trace rank \(D\) projection \(R\) on the inputs over \(H\), define
\[
                M(R)=\sum_{x\ne y}\sup_h |\widehat R_{xy}(h)|^2 .
\]
Then
\[
              \mathrm t(TR)\le qD+
                         \sqrt{q(1-q)}\,(\sqrt{N M(R)}+\sqrt D).
\]
For \(Q\) the low singular projection of an injective \(Y\) and \(R\) carried by vectors with small output under \(Y W\), the left side is at least \(D\) minus the squared leakage.
So \(M(R)=O(D^2/N)\) at \(D\ge1\) gives \(q\) bounded below, independent of \(D/N\).
At fixed coefficient bound on nonzero integral scalars, this forces a nonzero operator with kernel on a torsion-free marked limit, hence individual divergence by C1114.
With \(D\to\infty\) and \(M(R)=o(D^2/N)\) the estimate forces \(q\to1\), impossible already by the second and zeroth moments.
For matrices of order \(k\) replace the diagonal term by its constant \(k\)-by-\(k\) compression and use the normalized or summed mass consistently.

## Building spread into a deep circuit

Append a long chain of bounded-degree rational unitary gates, evaluated forward from distinguished coordinates of the trial vectors.
On each block of four, use the normalized Walsh matrix with entries \(\pm1/2\) and fresh distinct free labels as diagonal unitaries between successive Walsh matrices.
By counting reduced free words, the maximum Fourier coefficient of a product between layers at distance \(r\) is at most \(2^{-r}\).
Use independent letters across layers, common within copies of a block if desired.
For the normalized subspace of \(D\) columns on \(d\) successive layers the matrix between two layers is \(1/d\) times the unitary product, block diagonal.
Hence \(M(R)\le C D/d\) with \(N=O(Dd)\).
Each equation is integral after multiplying by two.
The additional log cost is \(O(Dd)\), which can be absorbed in the loss of C1222.
Start with its signed system before the triangle and Gram operations, using \(D=n\) original coordinates and enough repeated stages so the system size per column dominates \(P\).
First double those coordinates \(C P\) times to dominate the intermediate values bounded by \(e^{O(P)}\) per stage.
All doubling rows together contribute only \(O(1)\) after scaling relative to a whole final layer, so their effect on the projection has squared trace norm \(O(D/d)\).
The earlier large loss is unchanged, and the same projection test can now use just the assigned inputs with no holonomy or equations on the eventual output.
The next check is whether this is compatible with all the prescribed logarithmic scales and with a fixed set of coefficient labels.

## A different obstruction via a single denominator

Before using the projection estimate on a modified circuit, one can test that circuit without the independent-coordinate hypothesis.
Take the fixed matrix \(U=\operatorname{diag}(g_1,g_2)\left(\begin{smallmatrix}3&4\\4&-3\end{smallmatrix}\right)/5\) over two free letters.
With \(d\) successive powers the individual Fourier coefficients of \(U^j\) have modulus at most \((4/5)^j\).
No new generators at different times are necessary.
Modulo five the numerator has rank one in the numerical factor and the highest denominator term in the last layer gives a binomial in the two row labels followed by a power of a fixed two-term free group operator.
On a torsion-free group the binomial cannot have a nontrivial finite annihilator when the two labels differ.
Thus a modular argument may exclude this circuit for another reason.

The simplest replacement is just one extra equation \(p v=x\), with \(p\) prime coprime to all current denominators, and \(x\) an original retained input.
In the triangle version this adds the value \((a-1)/p\) on one row.
If the trial polynomial \(X\) satisfies \(Y X\in R h^m\) with \(h=2-\zeta_1-\zeta_2\), clear the factor \(p\) and reduce modulo \(p\).
Right division by \(h^m\) preserves the localized coefficients by the free difference formula of C2006, or just by nonvanishing modulo \(p\) on the free group.
If \(Y\) is primitive at \(p\), the left side becomes \(Yw(a-1)\) with at most \(2K\) terms and is nonzero by infinite order.
The right side has at least \(2^{m-1}\) terms if nonzero by longest words, a contradiction at unbounded \(m\).

More importantly, this does not even need exact divisibility.
For the modified column \(Y X\) project coefficients to the first block of the expansion in C2006 (7).
Only that block and the extra row survive after taking sums over the \(\Lambda\)-cosets.
The coefficient budget on the first block has subexponential denominator.
For the full divisibility argument, all tests up to a fixed \(m_0\) with \(2^{m_0-1}>2K\) also have subexponential denominator.
Hence sufficiently small output would imply exact divisibility through \(m_0\), already impossible.
One can even choose \(p\) dividing earlier denominators by inserting a higher power \(p^r\) on the extra input, with \(r\) depending on the cost through the first \(m_0\) stages.
A more economical dyadic arrangement uses consecutive halving equations whose last value alone has the highest power.
The number of extra variables needed is at most linear in that bit cost.
The transfer hypothesis (1) of C2006 then fails even though the determinant loss remains, as long as the extra rows are charged correctly.
This is a way of forcing failure of that proposed transfer, not of disproving the lower bounds themselves.

## Two extra rows suffice on the actual cubic matrices

In C1484 the biadjacency \(C_g\) is invertible modulo two, and \(\det D_g=2\det C_g/3\).
Thus the common denominator \(9|\det D_g|\) of C2006 outside the odd prime product has valuation exactly one at two.
Add the equations \(2y=x,\ 2z=y\) to a single retained row \(x\) after all the cubic operations.
The input entries there are \(a-1,(a-1)/2,(a-1)/4\).
The full determinant changes by \(2\log 2\) and this uses only two extra rows and columns.
Modulo two after multiplication by four, the only nonzero contribution from an integral primitive scalar \(Y\) is \(Yw(a-1)\), with \(w\) the last representative.
The contradiction applies to arbitrary translations, even with repeated representatives.
It also works for an original nonprimitive scalar by first removing the common factor of two.
This gives an unconditional obstruction to the full inverse test at bounded support size on the modified high-loss family.
No impossibility for its unmodified version follows from the added rows.

## The estimate outside a wreath product

For arbitrary \(H\le G\) it suffices to be able to mark at most \(a\) coefficients in each off-diagonal entry corresponding to \(w_x H w_y^{-1}\), so each nonidentity group element occurs in at most \(b\) unmarked positions over the whole matrix, with no markings on the diagonal.
Then the same argument gives the error
\[
               \sqrt{q(1-q)}\,(\sqrt{a N M(R)}+\sqrt{b D}).
\]
In the independent case \(a=b=1\) works, by rooting the incidence forest through the identity on the diagonal component.
For the chain of unitary matrices the trial projection can be tested using only the actual final layers if the earlier scaling errors are small.
A normalized vector on the layers has unit coordinates from the input Hilbert space and squared trace \(D\).
Dropping the geometrically smaller doubling rows costs \(O(D/d)\) in squared trace, sufficient because to force a positive limiting atom we need only \(o(D)\) in the leakage for thresholds tending to zero.
Thus the obstruction need not use the exact coefficients of any earlier or later gates and it allows errors much larger than the precision of the modular argument.

## Uniform inverse growth beyond bounded support

For the two extra rows any integral row \(Z\) of width \(N+2\) works provided its last entry is nonzero modulo two.
The total support across the row may be \(\exp(o(\sqrt L))\), with no coefficient bound.
Take \(m_0\) the first exponent with \(2^{m_0-1}\) strictly exceeding twice this total.
The comparison with C2006 uses clusters of radius \(M\le L^{O(1)}|\operatorname{supp}Z|\), hence loss \(m_0\log M=o(L)\).
Also \(m_0\log Q=o(L)\).
Thus \(Z\widetilde V\) has norm at least \(e^{-o(L)}\) and \(\|Z\widetilde B^{-1}\|_2\ge e^{L/2-o(L)}\) by multiplying with the original small output.
This includes \(Z=YW\) with arbitrary group labels in the row \(W\) after removing the common factor of two from \(Y\).
The same reasoning gives an explicit lower bound in the term count even when it is exponentially large in \(\sqrt L\) with a small constant.
It also yields a necessary condition on the unmodified matrix for every prime, by reducing the leading part of each trial column modulo a prime after clearing its exact denominator there.
