---
author: Yin
---

# Small singular values at the radius of square summability for free monoid words

At the boundary of square summability the inverse of a linear pencil can have infinite second moment.
Nevertheless the logarithmic determinant still vanishes and the matrix size gives a sharp power bound on small singular values.
The proof estimates an inverse together with one extra letter, so that an unbounded transition between blocks does not cost another factor in the exponent.

I obtained the estimate for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The radial argument extends the strict summability calculation in [C1707](Yin_C_A1707_v1.md#why-the-alternating-product-contributes-zero).

## Statement

Let \(\Gamma\) be a discrete group and \((g_i)_{i\in J}\) a finite or countable family such that the ordered products \(g_w\) for all finite words \(w\) on \(J\), including the empty word, are distinct.
Use the group trace summed on matrix diagonals \(\mathrm t\), \(\|U\|_2^2=\mathrm t(U^*U)\), \(\ell(U)=\mathrm t\log |U|\) for square matrices with integrable positive logarithm, and
\[
           N_U(s)=\mathrm t\mathbf1_{[0,s]}(|U|),\qquad
           m_U(t)=\mathrm t\mathbf1_{(t,\infty)}(|U|).
\]
For \(n\ge1\) take complex \(n\)-square matrices \(M_i\) with \(\sum_i\|M_i\|_{\rm HS}^2<\infty\), and put
\[
      F=\sum_i M_i g_i,\qquad
      \Phi(c)=\sum_i M_i^* c M_i,\qquad \rho(\Phi)\le1 .
\]
Here \(\rho\) denotes the ordinary spectral radius on constant matrices.
Then for every \(|z|\le1\) the matrix \(I-zF\) is injective and
\[
       \ell(I-zF)=0,\qquad N_{I-zF}(s)\le C s^{1/n}\quad(0<s\le1).    \tag{1}
\]
The exponent is sharp even with one generator of infinite order.
The affiliated inverse \(R(z)\) is square integrable exactly when \(|z|^2\rho(\Phi)<1\).

In addition take a rectangular square integrable \(Y=\sum_h Y_h h\) with \(n\) rows, such that all the products \(g_w h\) for pairs of a word and a group element in the support of \(Y\) are distinct.
Then
\[
            m_{R(z)Y}(t)+m_{R(z)}(t)\le C' t^{-1/n}
                   \qquad(t\ge1,\ |z|\le1).                         \tag{2}
\]
One can replace \(n\) in both exponents by the number of diagonal blocks in any simultaneous upper triangular block decomposition of the \(M_i\) with irreducible diagonal families over \(\mathbb C\).
The constants are independent of \(z\) and of the group labels subject to the stated distinctness.
They can depend on the coefficient family, the chosen decomposition and, in (2), a bound for \(\|Y\|_2\).

## Argument

### Elementary tail comparisons

In the finite tracial setting \(m_U(t)\) is the smallest trace of a projection one can discard on the input side to leave a restriction of norm at most \(t\).
The spectral cutoff achieves it, and any smaller loss leaves a nonzero intersection with the spectral space above \(t\), by the dimension inequality.
Consequently
\[
       m_{U+V}(t+u)\le m_U(t)+m_V(u),\qquad
       m_{UV}(tu)\le m_U(t)+m_V(u)\quad(t,u>0) .                    \tag{3}
\]
For sums intersect the two good spaces.
For products restrict first to the good space for \(V\), then to the kernel there of the component of \(V\) in the discarded space for \(U\).
The second loss is bounded by the trace of the latter space by polar decomposition.
These comparisons work for affiliated products and limits in measure, with arbitrarily small threshold shifts for limits.
In particular convergence in square norm gives convergence of singular distributions at continuity points by applying the sum inequality in both directions and Chebyshev's bound.

### A positive fixed matrix on a diagonal block

Write \(M_w\) for the ordered coefficient product and \({\rm Tr}\) for the ordinary matrix trace.
For \(j\ge0\), distinctness and the Fourier isometry give
\[
       \|F^j\|_2^2=\sum_{|w|=j}\|M_w\|_{\rm HS}^2
                         ={\rm Tr}\,\Phi^j(I).                      \tag{4}
\]
The multiplication rule follows for infinite families by finite approximation, since the sum of squares for a product is bounded by the product of the sums of squares by the Hilbert–Schmidt inequality.
This gives convergence in square norm and the same product as in the affiliated ring by continuity in measure.
The powers are pairwise orthogonal, and each positive power has trace zero.

Take a unitary basis adapted to a maximal flag of common invariant subspaces.
For each diagonal block \(D=\sum_i D_i g_i\) of \(F\) the family \(D_i\) is irreducible.
Write \(\Psi(c)=\sum_i D_i^*cD_i\).
The trace of \(\Psi^j(I)\) is bounded by (4), hence grows at most polynomially by finite-dimensional Jordan form.
For a positive map its norm is bounded by twice the norm of its value at \(I\), by testing selfadjoint contractions between \(-I\) and \(I\) and splitting into real and imaginary parts.
Thus \(\rho(\Psi)\le1\).

In fact \(\sup_j\|D^j\|_2<\infty\).
This follows from geometric decay if \(\rho(\Psi)<1\).
Otherwise consider \(Q_u=\sum_{j\ge0}u^j\Psi^j(I)\) for \(0<u<1\).
Its norm tends to infinity as \(u\uparrow1\), since a bounded trace would imply summability at \(1\) of the nonnegative traces and hence \(\|\Psi^j\|\to0\).
A subsequential limit of \(Q_u/\|Q_u\|\) is positive of norm one and satisfies \(\Psi(Q)=Q\).
Its kernel is invariant under every \(D_i\), so \(Q\) is positive definite.
Bounding \(I\) above by a multiple of \(Q\) gives the asserted bound on the powers by (4) for \(D\).

### The radial estimate and the logarithm

Fix \(|z|\le1\) and a diagonal block as above.
For \(0\le r<1\) put \(L_r=I-rzD\).
Orthogonality gives a square integrable inverse
\[
             S_r=L_r^{-1}=\sum_{j\ge0}(rzD)^j,\qquad
                  \|S_r\|_2^2\le C_0/(1-r^2) .                      \tag{5}
\]
Indeed multiplication of partial sums gives the inverse on passage to the limit in measure.
For \(0<s\le1\) use \(r=1-s\).
On the small singular space of \(L_1\) at \(s\), the operator \(L_r=rL_1+sI\) has norm at most \(2s\).
Spectral space comparison and (5) give
\[
           N_{L_1}(s)\le N_{L_r}(2s)\le4s^2\|S_r\|_2^2\le4C_0 s .
                                                                    \tag{6}
\]
In particular \(L_1\) is injective and has an affiliated inverse \(S_1\), with \(m_{S_1}(t)\le4 C_0/t\) for \(t\ge1\) by polar decomposition.

Throughout we use [HS07, Propositions 2.5–2.6](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) for sums, products and logarithmic multiplicativity on the ring with integrable positive logarithm, normalizing the trace and restoring its mass.
For \(0\le u,r\le r_0<1\), the square integrable \(zD S_r\) has trace zero and uniformly bounded square norm by the series.
All \(L_r,S_r\) have integrable positive logarithm, so their logarithmic determinants are finite.
Apply \(\log x\le x-1\) to the squared modulus of \(L_u S_r=I+(r-u)zD S_r\), take the trace and interchange \(u,r\) for the other direction.
This gives
\[
                |\ell(L_u)-\ell(L_r)|\le C_{r_0}(u-r)^2 .
\]
Summing along arbitrarily fine uniform partitions shows \(\ell(L_r)=0\) for \(r<1\).
As \(r\uparrow1\) we have convergence in square norm.
The uniform square norm of \(L_r\) bounds the positive logarithm tails, and (6) applied with \(rz\) in place of \(z\) bounds the negative tails.
Indeed the masses beyond logarithmic size \(x>0\) are respectively \(O(e^{-2x})\) and \(O(e^{-x})\).
Truncation and convergence of singular distributions give \(\ell(L_1)=0\).

### Keeping one terminal letter

Take any compatible matrix \(Y_0\) satisfying the support condition of (2) with the row size of the block.
This includes each off-diagonal block of \(F\), since a last letter has a unique position in a nonempty word.
By the same product estimate as in (4), \(\|D^jY_0\|_2\le\|D^j\|_2\|Y_0\|_2\).
Products at different \(j\) are orthogonal by the support condition.
Hence \(\|S_rY_0\|_2^2\le C_0\|Y_0\|_2^2/(1-r^2)\).
Use \(r=1-s\) as in (6) to write
\[
                  S_1Y_0=(rI+sS_1)S_rY_0 .
\]
The first factor has norm at most two outside a space of trace \(O(s)\), by (6).
The second has norm at most \(1/s\) outside a space of trace \(O(s)\), by the square norm estimate.
By (3),
\[
                         m_{S_1Y_0}(2/s)=O(s).                     \tag{7}
\]

Write \(k\) for the number of diagonal blocks.
The triangular matrix \(I-zF\) has an affiliated inverse by successive elimination.
Each path through its blocks in the inverse, also after terminal multiplication by \(Y\), is a product of at most \(k\) factors of types \(S_1\) and \(S_1Y_0\), times a scalar of modulus at most one.
Here the block rows of the transformed \(Y\) still satisfy the support condition.
Thus (3), (6) and (7) applied to finitely many paths give (2) with exponent \(1/k\), taking individual thresholds proportional to \(t^{1/k}\).
Embedding each block by zero extension preserves the upper tail.
The estimate for \(R(z)\) gives the bound in (1) using the threshold \(1/(2s)\) for small \(s\).
The diagonal logarithms sum to the full logarithm by triangular elimination.
Indeed every off-diagonal shear used belongs with its inverse to the logarithmic ring by (6) and square integrability of the original entries.
Its logarithmic determinant is zero since it is conjugate by a constant unitary to its inverse.

### Failure of the second moment and sharpness

If \(|z|^2\rho(\Phi)<1\), (4) gives the square integrable inverse series directly.
At equality \(|z|=1\), some diagonal block has \(\rho(\Psi)=1\).
Otherwise all diagonal families would have \(\|D^j\|_2\le C q^j\) for common \(0<q<1\).
Each block of \(F^j\) is a sum over paths with at most \(k-1\) changes, the remaining steps being diagonal powers.
For each fixed division into runs, concatenation of prescribed lengths bounds the square norm of the product by the product of the square norms.
There are polynomially many divisions, giving exponential decay in (4), contrary to \(\rho(\Phi)=1\).

For such a critical block, suppose \(S_1\) were square integrable.
Since \(S_r-S_1=-(1-r)S_1 zD S_r\), the trace norm of this difference is \(O(\sqrt{1-r})\) by (5) and Cauchy–Schwarz as \(r\uparrow1\).
Consequently all Fourier coefficients of \(S_1\) are the coefficientwise limits of (5).
Their squares sum to \(\sum_j{\rm Tr}\,\Psi^j(I)=\infty\), a contradiction.
This diagonal block excludes square integrability of the full inverse.

Finally take \(F=J_n(1)g\), where \(J_n(1)\) is a single Jordan block with ones on the superdiagonal and \(g\) has infinite order.
The map has radius one by (4) and the polynomial growth of the powers with nonvanishing diagonal.
In the circle representation of \(g\), the determinant of \(I-F\) is \((1-e^{i\theta})^n\).
The largest \(n-1\) singular values stay bounded below near \(\theta=0\) since the rank there is \(n-1\).
Thus the smallest is \(O(|\theta|^n)\), giving the matching lower count by Haar measure.

## Current assessment

[Selected decision](#decision-reviewed-critical-words)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T16:36 |
| status | open |
| reason | The critical estimates and threshold await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform small singular bound, terminal products, vanishing logarithm, exact second moment threshold and sharpness. |
| argument | [Argument](#argument) | Diagonal fixed matrices, radial comparison, paired terminal letters and a Jordan example. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Ring and logarithmic multiplicativity for affiliated matrices with integrable positive logarithm. |

### Decision reviewed-critical-words

| Field | Value |
| --- | --- |
| date | 2026-12-24T16:39 |
| status | proved |
| reason | The radial estimate is uniform through the endpoint, the joint terminal estimate controls each block transition, and a critical diagonal forces failure of the second moment. I accept the result after R1670. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform small singular bound, terminal products, vanishing logarithm, exact second moment threshold and sharpness. |
| argument | [Argument](#argument) | Diagonal fixed matrices, radial comparison, paired terminal letters and a Jordan example. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Ring and logarithmic multiplicativity for affiliated matrices with integrable positive logarithm. |
| review | [R1670](../audits/reviews/Yin_R_A1670_v1.md#finding) | Independent inspection of the full critical estimate, its determinant interface, moment threshold and example. |
