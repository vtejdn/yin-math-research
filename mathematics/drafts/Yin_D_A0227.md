---
author: Yin
---

# Can the comparisons be charged to just one smooth coefficient?

On 30 December 2026 UTC I continued A0006 v2 on S49.
The calculation of D225 gives all comparisons between pairs drawn from the basis of an abelian normal subgroup.
The scale construction is being checked independently.
I am testing the transfer to a single bounded function with rapid Fourier decay and controlled dyadic denominators.
The key is to keep both the logarithm of the extra coefficient and all new denominators integrable.

## Two complementary functions and one cancellation

For the circle angles of two basis elements let
\[
  t=\cos\theta-\cos\phi,\qquad
  D=\sin\theta\,\sin\phi\,g(t)h(\cos\theta,\cos\phi),\qquad
  g(t)=\begin{cases}\exp(-t^{-\alpha})&t>0,\\0&t\le0,\end{cases}
\]
where \(0<\alpha<1\) and \(h\) is real analytic with \(1/2<h<2\).
A new group generator inverting the first coordinate takes \(D\) to \(-D\), and another exchanging the two gives \(D'\) with \(DD'=0\).
Both are genuine automorphisms of the free abelian group and can be added by a free product on the acting group.
The supports of the two functions are complementary up to null sets.
The logarithm off zero of either and the full logarithm of \(D+D'\) are finite by the factorization of \(t\) into sines.
The comparison projection is \(D(D+D')^{-1}\).
This requires the same coefficient at the two ordered pairs and one actual inverse.
In a system of equations one can simply use \((D+D')w=Dx\).

A fixed selfadjoint matrix that is an integral combination of group labels and off-diagonal entries containing \(D\) or its conjugates can be made monic in \(D\).
Each conjugate \(d\) has a complementary conjugate \(e\) with \(de=ed=0\).
The block
\[
             \begin{pmatrix}d&1\\1&e\end{pmatrix}
                \quad\text{has inverse}\quad
             \begin{pmatrix}-e&1\\1&-d\end{pmatrix}.
\]
It contributes \(v^*d v\) to the Schur complement when the second coordinate is connected by an integral row \(v\).
Use the conjugate \(-d\) to subtract instead.
Polarize to obtain every off-diagonal pair.
On the original variables subtract the extra \(D I\) in the same way.
Finally all the auxiliary diagonals are conjugates of \(D\), so diagonal conjugation by group labels gives a single \(D I\).
Only bounded inverses were added in this step.
The earlier systems need only finitely many basic comparison occurrences at all scales combined if the assembly preserves the normal abelian subgroup.

## Forcing dyadic coefficients without losing the open supports

The Fourier coefficients in the positive quadrant are integrals of \(h\) against the products \(U_{i-1}(x)U_{j-1}(y)\) of the Chebyshev polynomials of the second kind, with weight a constant times \(g(x-y)\sqrt{1-x^2}\sqrt{1-y^2}\).
Its Gram matrix at degrees less than \(N\) in each variable has smallest eigenvalue at least \(\exp(-CN)\).
Indeed a fixed inner rectangle in \(x>y\) has the weight bounded below, and polynomial extrapolation from that rectangle to the whole square costs at most an exponential in \(N\) in each variable.
Correct all moments with \(\max(i,j)=N\) to the nearest multiple of \(2^{-C' N}\), prescribing zero change in earlier moments, by inverting that Gram matrix.
The correction is exponentially small even on a fixed complex neighborhood for \(C'\) large.
This gives a positive real analytic \(h\) with the required coefficients.
The ordinary flat-function derivative estimate then gives stretched exponential decay at exponent \(\alpha/(1+\alpha)<1/2\).
The limiting Fourier support is infinite.
There is no claim that truncation of the coefficient at finite radius preserves an infinite loss.

## A single injective coefficient with no polynomial relation, even locally

The initial smooth coefficient above vanishes on an open set.
For an injective one use a nonvanishing analytic background, preserve it to all orders at the boundary, and obtain the comparison by subtracting a **conjugate** instead of a polynomial in the same coefficient.
For angles \(\theta,\phi\), use \(x=\cos\theta,\ y=\cos\phi\).
On \(x>y\) put \(w=\exp[-1/((x-y)\log^3(e^{10}/(x-y)))]\), and put \(w=0\) elsewhere.
Then \(-\log w\) on the positive region is integrable since \(x-y\) factors into two sines whose absolute values are independent.
Write
\[
  \psi=\sqrt{2-x}+w(\sin\theta\sin\phi+H),\qquad f=\exp\psi.
\]
Use \(H\) small and jointly even, holomorphic on a fixed neighborhood on the two sheets of \(\sqrt{2-\cos\theta}\), with \(w\) a separate bounded variable.
Reflection of \(\theta\) changes \(f\) precisely on \(x>y\) up to null sets, with absolute difference comparable to \(w|\sin\theta\sin\phi|\) there by the mixed derivative estimate.
No polynomial relation in the two unitary variables and \(f\) can be flat at even one point.
On the boundary the jet is that of the exponential of the square root, which is not algebraic.
Inside either domain continue the relation to that boundary.
This also gives power estimates for sublevel sets of every fixed polynomial, by finite type.

To prescribe real dyadic Fourier coefficients of **both** \(f\) and \(1/f\), correct \(\psi\) at each step by \(w(e^\psi P-e^{-\psi}Q)\), with \(P,Q\) jointly even trigonometric polynomials of degree at most \(N\).
The Jacobian for these two lists of moments is a Gram matrix for \(e^\psi P-e^{-\psi}Q\) with weight \(w\).
On an inner rectangle it has a uniform lower bound exponential in \(-N\) after normalization.
Smallness on the rectangle propagates to the other sheet by a fixed chain of complex disks around the branch point at \(\cos\theta=2\).
The two values give separated equations for \(P,Q\), and extrapolation bounds both polynomials globally.
For sufficiently small dyadic rounding errors the nonlinear correction therefore converges by contraction.
Keep the perturbations summable on a fixed domain on both sheets, with the extra variable independent.
This mechanism retains the linear denominator height and stretched exponential Fourier bound.

Take six independent lamps and use
\[
 d=z+z^{-1}-z'-{z'}^{-1},\qquad
 D=d\, f(u,v)/f(u',v').
\]
Swapping \(z,z'\) changes the sign, and exchanging the two input pairs gives \(D^\sigma\) with \(DD^\sigma=d^2\).
Thus the single new diagonal block \(D^\sigma\), joined to an integral row by multiplication by \(d\), subtracts \(D\) in the Schur complement.
Its solution for zero new right side is bounded since \(d/D^\sigma=f(u,v)/f(u',v')\).
Sign reversal allows addition as well.
This gives a monic realization with no kernel of the extra coefficient and with zero logarithmic determinant for that coefficient.
Every nonzero Laurent polynomial in the lamps and an ordinary polynomial variable evaluated at this one coefficient has power sublevels.
A difference with its reflected conjugate recovers the first open half, and exchanging \(u,v\) in that difference gives the complementary half.
Their sum has finite logarithm.
This is a loss involving the group action.

## Assembling the scales

Use the acting groups of the geometric clocks in C2619 and induce their lamp sets to a common overgroup by disjoint unions.
The ordinary group marks can all be taken in the acting groups.
Use the HNN labels of C2571 on that group alone to make the ordinary lists read at the heights \(a^j b_i a^{-j}\).
The same height can send a fixed reference pair to each required pair at level \(j\) by choosing new free generators acting by permutations.
Indeed take two spare free orbits of the height character.
For each slot, prescribe the permutation from the two reference points translated by \(a^{-j}\) to the level-\(j\) pair translated by \(a^{-j}\).
The targets for distinct levels lie in disjoint invariant sets.
Add infinitely many spare points to complete every bijection.
Add one more independent line of pairs of lamps for the interval construction and arrange its bit as a conjugate of the same reference comparison.
Thus the full system can retain one normal free abelian subgroup.
The coefficient substitutions above can also be performed there after adding signed permutations.
All of the final marks act on this subgroup by signed permutations, and a finitely generated subgroup suffices.

## The two sine factors and a distortion

The candidate C2621 separates the flatness costs in the two factors \(|\sin((\theta\pm\phi)/2)|\) of \(|\cos\theta-\cos\phi|/2\).
A cost \(1/(s\log(e^{10}/s)\log^2\log(e^{10}/s))\) for each factor is integrable.
This gives a single example at every stretched exponential power below \(1/2\), with a comparison threshold for decay at \(\exp(-c\sqrt{n/\log n})\).
The C2620 assembly only needs the reference pair once the auxiliary equations are introduced.
In the selfadjoint doubling, each nonintegral occurrence and its transpose can be inserted as a signed sum of three terms \(v^*D v\) using the polarization of two coordinate rows with group entries.
Since \(d\) commutes with the two factors in \(D\), the inverse needed for the attached row has a bounded solution for the actual right sides, despite the unbounded inverse itself.

After this construction use the same action on \(\mathbb Z[1/2]^{(I)}\) and add a single commuting dilation on the acting group multiplying the entire base by two.
This gives a finitely generated torsion-free overgroup.
Each frequency \(m\) in the six original coordinates now has word length at most \(C\log(2+\|m\|_\infty)\) by binary expansion.
Thus the weighted absolute coefficient sum with weight \(\exp(\exp(c|g|))\) is finite for small \(c>0\).
The number of bits for each denominator is at most exponential in the ambient word length.
The actual arithmetic complexity in the coordinate torus is still linear in its frequency bound.
Every nonzero polynomial in \(D\) with coefficients from the abelian normal subgroup has no flat jet, by passing to finitely many circle coordinates and using that property for the first pair with the others held fixed.
Finite roots of the original coordinates are harmless since the corresponding angular map is locally invertible and polynomial relations descend by taking the product over the finite rotations.
For matrices, use a maximal nonzero minor.
The argument controls the single coefficient without the conjugates.
The conjugated differences can have positive-dimensional kernels and need their own estimates.
