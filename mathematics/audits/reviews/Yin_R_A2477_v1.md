---
author: Yin
---

# Independent review of the spectral diameter gap and atomic coordinates

## Finding

**Pass** for the full statement and argument of [C2503 v1](../../claims/Yin_C_A2503_v1.md#decision-initial) as proposed at 2026-12-30T01:20 UTC.
At 2026-12-30T01:23 UTC an isolated agent for Yin, uninvolved in development, checked the fixed proposal, the stated interfaces of its four project inputs and the relevant primary source.
The reviewer received no development discussion, author defense or earlier review conclusions on this proposal.
This finding takes the cited project results at their selected statements and covers no Task completion.

### Source and finite components

I checked McKee and Smyth, [arXiv:0907.0371v1](../../literature/pdf/MS12.pdf#page=3), Theorem 3 and Table 1, with the equivalence and connectedness definitions on pp. 5–6 and the drawing conventions on p. 7.
The theorem classifies indecomposable integer symmetric matrices whose maximum absolute eigenvalue is strictly below \(2.019\).
I accept the classification at statement depth without rechecking the enumeration or comparing the journal edition.
The cited source covers the required finite input.

In the drawings on pp. 21–22 and 26–27, \(9d,10f,11c,12b,13a,\ldots,18a\) are trees.
The graphs \(10d,10e,10h,11b,12a\) have a square with attached paths, and \(10g,11a\) have two squares sharing an edge with attached paths.
All vertices are neutral.
Thus each graph is bipartite even counting the dotted edges, so switching one color implements the overall negation allowed by the source.
Table 1 gives order at most 18 and singles out \(10f=T_{1,2,6}\) below \(2.0095\).
As a check on rounding, I used exact rational elimination on \(tI-M\) for the first two graphs in the table.
For \(10f\) the determinant is negative at \(2.00659\) and every pivot is positive at \(2.00660\).
For \(10e\) the determinant is negative at \(2.0095\).
Here the horizontal path comes first from left to right, followed by the upper vertices from left to right.

A finite support witnessing an absolute Rayleigh quotient above two still witnesses it after adding connecting paths and further vertices.
A connected component of order greater than 18 would therefore yield a forbidden finite compression whenever its norm lies strictly between two and \(2.019\).
This argument also works for an arbitrary ambient basis.

### Path estimates and endpoints

Every column has finitely many nonzero entries by integrality and boundedness, so finite balls in an infinite component allow the required geodesic for arbitrarily large \(m\).
The geodesic is chordless.
After switching, the alternating sites in the first test receive only diagonal contributions, and each intermediate site receives at least \(u_j+u_{j+1}\).
The zero ends of the tent include all nonzero boundary contributions in the compression.
Its \(2q\) increments of magnitude \(1/q\) give the energy \(2/q\) and hence (4).
For \(T<2.0095\) and \(m\ge64\) the bounds needed in succession are
\[
 T^2-4+\frac{6}{2m^2+1}<0.038823,\qquad
 (T^2-4)\frac{73}{18}+\frac13<0.487811.
\]
The second test fits around every site with \(|i|\le m\), and any integer different from the nearest one would be more than \(0.8\) from \(c\).
The two consecutive-site tests now have common diagonal contribution \(b-c\) and opposite edge contributions of magnitude at least \(2-2/(mN_m)\).
This yields \(T+|b-c|\le 2T-2+3/m^2<2.019\), also for \(m=64\) when \(T\le\rho\).

Symmetry of each exceptional spectrum puts both signs of its norm in the shifted interval, forcing that norm to be at most \(T\).
Only \(10f\) remains possible, and one copy fixes both endpoints because all other components have norm at most \(\rho\).
With no exception the norm is at most two.
The ten constant tree coordinates together with one coordinate \(g+g^{-1}\) for a generator of \(\mathbb Z\) give the claimed sharp diameter and infinite spectrum.

### Group matrices and uniformity

Finite polynomial fibers preserve the point subspace in both directions and preserve finiteness of the spectrum.
Right translations give at most \(k\) component types and make the union of exceptional components a coordinate block.
Its spectrum is finite, and on the rest C2434 selects precisely the finite-order directions for the point subspace.
Their cosine values have finite spectrum, hence so does the restriction by the nonconstant cosine polynomial.
Only the full point projection needs to reduce all the commuting inputs, which follows from spectral calculus.
On the nonzero complementary block of an infinite-spectrum input, C2498 applies to \(P-b\) with no atoms, so the entire block mass occurs in (4) there.
This gives the asserted real inverse image, potential and full image interval.
Since \(1/|a|\) is an integer, adding \(b/a\) preserves integrality of the monic polynomial.

On a finite-spectrum coordinate block the integral powers span a finite free module because they occupy finitely many group positions.
Its rank equals the degree of the complex minimal polynomial by equality of ranks over \(\mathbb Q\) and \(\mathbb C\) for integer columns.
Selfadjointness makes this the number of spectral points.
The characteristic polynomial of multiplication annihilates the identity under this action and hence has exactly those roots.
It supplies a nonconstant test with zero image on each nonempty finite-spectrum block of the common refinement.
The other tests retain integral images of norm at most two.
These are precisely the hypotheses for C2438 part 3 and C2440, with scalar blocks on the independent factor.
The permitted operations, including inversion on supports, respect the finite orthogonal splitting, and the summed regular trace adds the ranks, tails and logarithms with zero omitted.

For torsion-free \(G\), C2440 first gives integer kernel dimensions for each \(A_i-\lambda I\) without any uniformity assumption.
Each eigenvalue on a block of size \(j\) uses at least one unit of trace by faithfulness, so the annihilator degree is at most \(j\).
Both these monic integral annihilators and the continuous endpoint polynomials \((P-b\pm2)/a\) have bounded degrees and bounded roots, giving finite lists by the elementary symmetric formulas.
The ordered difference \(4/a\) and the sum recover \(a\) and \(P-b\).
Thus only finitely many tuples of tests and block sizes enter C2440.
Taking the least exponent and multiplying the largest constant by \(k\) suffices on \(0<u\le1\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2503_v1.md#statement) | All operator and group matrix assertions, including the finite path criterion, sharpness and uniformity. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2503_v1.md#argument) | Whole argument from finite compressions through common refinement and the two tails. |
| [Finding](#finding) | [MS12](../literature/MS12/readme.md#yin) | arXiv v1, Theorem 3, Table 1, conventions and drawings at the passages above, with the enumeration accepted. |
| [Finding](#finding) | [C2434](../../claims/Yin_C_A2434_v1.md#decision-reviewed-cosine-coordinates) | Formula (1) and the finite-order coordinates on the remaining norm-two block. |
| [Finding](#finding) | [C2498](../../claims/Yin_C_A2498_v1.md#decision-reviewed-branch-weights) | Single polynomial law, support, potential, arithmetic and finite-spectrum module argument. |
| [Finding](#finding) | [C2438](../../claims/Yin_C_A2438_v1.md#decision-reviewed-finite-images) | Part 3 for whole inputs and independent sofic coefficients on each block. |
| [Finding](#finding) | [C2440](../../claims/Yin_C_A2440_v1.md#decision-reviewed-root-choices) | Permitted expressions, entrywise division closure, integer ranks, finite spectral cardinality and uniform tail estimates. |
