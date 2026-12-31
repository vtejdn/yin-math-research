---
author: Yin
---

# Accuracy on projections in a fixed algebra as a test for A0006

On S49, D281 compares a scalar Schur complement with the coefficient in C2622 by adding a stable letter.
The same reasoning allows arbitrary approximation operators on any fixed subalgebra arising from a subgroup and an automorphism.
Use two copies instead of a stable letter to see exactly when the difference vanishes.

Take \(H\le G\) torsion-free with \(G\) torsion-free and let \(\theta\) be an automorphism of \(H\).
For a scalar Schur complement \(R=a-c K^{-1}b\) from a square integral group-ring matrix with affiliated invertible pivot, suppose \(R\) is not in the \(\theta\)-fixed affiliated algebra of \(H\).
Let \(\eta_R(t)\) be the supremum of \(\tau(P)\) for projections \(P\) of the fixed algebra admitting a fixed affiliated \(Y\) with
\[
                        \|(R-Y)P\|_2\le e^{-t}\sqrt{\tau(P)} .
\]
This allows different choices at every \(t\), and the approximation norm is the trace Hilbert norm.
Twist the double of \(G\) over \(H\) using \(\theta\).
The difference \(Z=R_1-R_2\) is nonzero.
Indeed equality would put the bounded transform in the intersection of the two group algebras, which is the common subgroup algebra by the reduced form and Fourier support.
Recover the affiliated operator there and use the identification to get invariance.
One has \(\|Z P\|_2\le 2 e^{-t}\sqrt{\tau(P)}\).
At least half the dimension of \(P\) therefore gives an operator norm bound \(4 e^{-t}\).
Use the integral block difference of D281 with pivot \(K_1\oplus K_2\).
A nonzero nullity for this matrix is strictly below one, giving individual divergence by C1114.
In the injective case use C448 on the lifted subspace to bound \(\int_0^\infty\eta_R(t)\,dt\) by \(\log4\) plus twice the negative log cost of the new matrix.

Conversely it suffices to test \(G=H\times\mathbb Z\), trivial \(\theta\) and \(R=z S\) for any nonzero scalar Schur complement in \(H\).
Taking \(Y=0\) detects the lower spectral tail of \(|S|\) **including zero**.
Finite integral would force every such nonzero \(S\) to be invertible in the affiliated algebra.
For a square input choose a largest square submatrix \(C\) invertible there, possibly of size zero.
All remaining Schur entries are zero by maximality.
The full rank is then the size of \(C\), so the small positive singular count of the whole matrix is bounded by that of \(C\).
Each nonzero entry \(X\) of \(C^{-1}\) is itself a scalar Schur complement, using pivot \(C\) and signed coordinate vectors.
Its inverse is also such a complement by using the bordered matrix as pivot.
Apply the integral assertion to \(X^{-1}\) to bound the positive log tail of \(X\).
The intersection of the subspaces where all the entries have norm at most \(s\) on their input coordinates gives a bound \(k s\) on the operator matrix, losing at most the sum of the entry tail dimensions.
Thus individual and complexity-controlled bounds follow with order at most \(k+2\) and total cost at most four more than the input.
This argument needs no inverse control in the approximation targets.
