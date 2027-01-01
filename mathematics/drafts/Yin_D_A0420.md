---
author: Yin
---

# Replacing growing Gram pairs by an ordinary matrix above a fixed positive group-ring element

For A0006 v2 on S49, the two-place comparison suggests imposing one common denominator power and using a single ordinary matrix with fixed sums of entries.
The comparison of two unrestricted Gram matrices in C2868 permits a common increase in valuation within each pair that does not change the slope.
In the following construction the input Gram matrix is exactly the identity, and a single sequence of dyadic orthogonal matrices attains all continuous concave spectral tests.

Work over the free product of the original group with a rank two free group.
For a positive integral convolution \(A=TT^*\) of size \(k\), take \(d\) direct copies with \(N=kd\ge5\).
For a finite ordinary positive matrix \(Z\) on finitely many sites \((i,x)\), collect its entry at \((i,x),(j,y)\) at the group label \(xy^{-1}\) and matrix position \(i,j\).
Require the sum to be \(A^{\oplus d}\).
A rank one ordinary term gives a positive column square of regular rank at most one with exactly the same trace.
Consequently the first \(j\) eigenvalues of \(Z\) sum to at most the integral of the largest \(j\) trace units of \(A^{\oplus d}\).
There is equality of total masses.
This gives a lower bound for all sums of increasing concave functions vanishing at zero.

To attain the vector of unit interval averages, split the spectrum in the factor into descending commuting projections of trace one.
The real comparison needed here follows from ordinary factor comparison by taking a nonzero real part or imaginary part of an intertwining corner, then polar decomposition and maximality.
The free cyclic factor supplies real projections of any specified trace in a scalar corner through symmetric arcs.
A real orthogonal matrix of the group von Neumann algebra can therefore move the coordinate projections onto the chosen ones.
It has a real bounded skew logarithm, pairing two equal halves of the minus one eigenspace and using the principal branch elsewhere.
The exponential of each off-diagonal skew part can be approximated in trace norm of order two by group-coordinate plane rotations using finite Fourier sums and the exponential product formula.
In a product approximation to the full exponential push all intervening diagonal unitary factors to the right, where they preserve each column energy.
No norm density assertion is needed.
Signed permutations and the reflection in the orthogonal complement of the vector with entries \(1/2\) at four positions suffice for all real plane rotations in closure.
Indeed two signed vectors of this kind with scalar product \(1/4\) generate an irrational rotation on their plane, and sign averaging isolates any one nonzero entry pair of the skew generator.

The coefficient columns of \(T^{\oplus d} U\) for these finite orthogonal words \(U\) give a positive lift by their sum of ordinary outer products.
The diagonal of their coefficient Gram matrix approaches the spectral block averages.
Scalar Jensen in an eigenbasis gives the opposite inequality for every concave test.
In the injective case the limit of ordinary Gram log determinants, divided by twice the direct multiplicity, gives the original omitted-zero integral.
In the singular case first use \(\log(1+t x)\), subtract the rank times \(\log t\), then take an infimum in \(t>0\).
The input denominators are powers of two.
This route leaves open how to control the centered log losses of all words using torsion-freeness.

## A stronger restriction on the finite places

Use \(H\) from C2865 and \(T=H\), enlarging the group by a free product if needed.
For any dyadic word clear the least common power \(2^\ell\) in its entries, and let \(2^{\ell_i}\) be the least denominator in column \(i\).
The separately cleared column is primitive since it has an odd entry and squared norm \(4^{\ell_i}\).
The corresponding output column under \(H\) remains primitive.
Indeed any finite column set of \(H\) has an integral left inverse on the finitely many output positions touched by its columns, by selfadjointness and the right inverse in C2865.
Free extension by right cosets and direct sums preserve this.

Now take \(4^\ell\) direct copies.
Mix just the copies of each column \(i\), in batches of \(4^{\ell-\ell_i}\), by the tensor power of a four by four sign matrix divided by two, using the reflection above.
At denominator \(2^\ell\) each new column contains copies of the separately cleared column with independent signs in disjoint direct summands.
Both input and output are primitive, and the column energies are unchanged.
Translate the columns separately to make the coefficient supports pairwise disjoint on each side.
Both ordinary integer matrices now have only unit Smith factors at every prime, and the output Gram is diagonal.
This realizes the same infimum since the approximation argument uses the column energies.
The two matrices have constant ratio of Frobenius norms independent of the word and amplification.
The unscaled heights themselves grow with the number of copies and the common denominator.
This is a way of applying the two-site prices on native finite arrays with the entire finite-place part fixed.
