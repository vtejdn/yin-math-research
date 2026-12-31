---
author: Yin
---

# Sparse elimination for a local Schur complement approximation

For A0006 v2 on S49, D281 suggests reading the single smooth coefficient \(D\) of C2622 by the Schur complement of an integral matrix on a torsion-free overgroup.
D282 supplies a route to estimates with frequencies changing at arbitrary speeds.
The proposed exclusion need only count terms in each left coset of the abelian subgroup separately.
It is enough even to have a single nonnegligible coset estimate.

For \(A\) torsion-free abelian containing \(L=\mathbb Z^6\), write \(P=P_E\) for a measurable set \(E\subset\widehat A\).
Allow arbitrary overgroups and \(R\) affiliated with
\[
                            \|(R-D)P\|\le e^{-T}.
\]
Suppose \(u,h\in L^2\) in the group trace with \(u\ne0,\ u R=h\) as affiliated elements.
The Hilbert norm of \((u D-h)P\) is at most \(\|u\|_2 e^{-T}\), without any bound on the operator norm of \(u\).
If \(u_g,h_g\) are the Fourier functions in each left coset \(gA\), the squared norm equals the sum of \(\int_E |u_g D-h_g|^2\).
A uniform power bound from D282 for vectors \((1,D)\) implies
\[
     \int_E |u_g D-h_g|^2
             \ge c\,\mu(E)^{1+2/\gamma}(\|u_g\|_2^2+\|h_g\|_2^2)
\]
whenever each of these two functions uses at most \(m\) terms.
Thus it is enough that a fixed positive fraction of the mass lie on such cosets.
In particular it suffices to have uniform term counts in each coset separately, with **no** bound on the total support or number of cosets, including infinite support.
This excludes the suggested transfer even when there is no nonzero finite group ring row eliminating the auxiliary block.
For example \(c=1-a,\ K=2-b\) over \(L\times F(a,b)\) in D281 has \(K^{-1}\in\ell^1(\langle b\rangle)\), with at most one term per \(L\)-coset.
Products with the other finite entries keep bounded term count per coset, so \(u=1\) works.

## Error in trace Hilbert norm and two canonical rows

For the trace Hilbert error \(\|(R-D)P\|_2\le e^{-T}\sqrt{\mu(E)}\) the same test works with bounded \(u\) at cost \(\|u\|\).
Taking \(U=(1+RR^*)^{-1}\), the two pairs
\[
                        (U,U R),\qquad (R^* U,R^* U R)
\]
are bounded rows with \(u_i R=h_i\).
The block matrix having these rows is the orthogonal projection onto the graph of \(R^*\), with trace one.
The sum of their squared trace Hilbert norms is exactly one and all entries are contractions.
The fraction of the total mass on sparse cosets must be small even without an a priori finite row.
For each paired sparse approximation one can use the triangle inequality to allow a trace Hilbert error in the Fourier functions, thus also testing near concentration at bounded term count per coset.
The same reasoning applies to a row \((u,v)\) eliminating \((c,K)^{\mathsf T}\), by setting \(h=u a+v b\).
For a uniform bound without an operator norm of \(u\) one can use the stronger initial operator norm approximation, or the trace Hilbert approximation with just one significant coset via the trace \(L^1\) inequality.

## Arbitrarily large inverse entries

For \(R=a-c K^{-1}b\), suppose the entries of \(c,K\) are over a subgroup \(B\), where \(B\cap A=1\) and \(B\cap x A x^{-1}=1\) for the finitely many output positions \(x\) in \(a,b\).
Then \(c K^{-1}\) is affiliated over \(B\), and its left spectral cuts \(u\) in the algebra of \(B\) can be taken with \(\tau(u)\ge1/2\) and \(u c K^{-1}\) bounded.
Thus \(h=u R\) is bounded and its support lies in the union of the right cosets \(B x\).
Each intersects any \(g A\) in at most one element, as follows by comparing \(b_1 x,b_2 x\) there.
The projection \(u\) itself has at most one term per \(gA\).
This gives a uniform exclusion even at the trace Hilbert error, with no bound on the inverse.
The group restriction is needed only for a finite sum of affiliated coefficients on those right cosets.

## Two portions of the torus

Under the hypothesis of D281 with the weaker trace Hilbert error on \(E\), \(R\) cannot be invariant in \(U_L\) under the first-coordinate reflection.
Otherwise the difference \(D-D^\iota\) would have trace Hilbert norm at most \(2 e^{-T}\sqrt{\mu(E)}\) there.
On the active region of C2621 the logarithm of its modulus is integrable.
By Chebyshev and the vanishing tail of that integrable logarithm the measure there times \(T\) tends to zero.
On the region where \(D\) is invariant use \(Y=D\) times the region indicator in C2710.
The test (1) there at \(T/2\) retains the measure of that portion since \(T\) times the measure diverges.
Hence the suggested realization would violate uniformity by C2710.
