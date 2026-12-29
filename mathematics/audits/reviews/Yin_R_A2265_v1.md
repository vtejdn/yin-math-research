---
author: Yin
---

# Independent review of the first exit and the ratios at cyclic poles

## Finding

At 2026-12-29T09:33 UTC I independently checked the full statement and argument of [C2298](../../claims/Yin_C_A2298_v1.md#statement) through its initial decision of 2026-12-29T09:30 UTC, Git blob `dca72625d634c2864d816b90f6e87afa9a92b191`.
I was an isolated reviewing agent outside proof development.
I read the proposal and then its six fixed dependencies at the uses below, without proposer discussion, defenses or prior review findings.
The argument establishes the stated conclusions.

The Laurent separation in C2262 precedes the use of equal pole sets, so it supplies (3) and the formal lift here.
At each surviving root both sides of the denominator have a nonzero vector among the two numerators.
The resulting outer product identity gives the ratios on the two sides with the factor \(\lambda^{-1}\) on the \(xH\) side.
Although C2281 introduces a finitely generated group, its formal ring construction and proof of (5) use only malnormality, the pole conditions and distinctness of the powers of \(\lambda\).
In particular the quotient of sequences by the span of translates uses finite sums even for countable \(G\).
One return to \(M_1\) beyond the recurrence threshold gives a full tail with exponentially many terms at most.

In the block estimate, if the previous restricted product is \(B\) and the next bad projection is \(e\), imposing \(eB=0\) on the input costs at most \(\tau(e)\) by polar decomposition.
For \(k=\lfloor n/m\rfloor\) blocks the logarithmic cost is at most \(k\log C(m)+Jk(Dn+\log k)\), taking the maximum constant over lengths \(m,\ldots,2m-1\).
Uniformity counts scalar coefficients among the bounded factors for each fixed power.
The original integral reductions give exactly this bound on every branch, independently of the varying recurrence denominators.
Appending \(a^{-1}\) costs only \(O_m(n+\log n)\) more with the budget divided among \(k+1\) factors.
Taking the upper limit first and then increasing \(m\) makes the quadratic rate zero.

Conjugating the right labels gives consistent orientations for C2253 by malnormality.
For at most \(C^{n+1}\) terms, \(D>600\log C\) makes the deleted trace strictly smaller than the detection bound eventually.
The detecting spectral projection then meets the good input projection whenever the coefficient supremum is positive.
Equation (4) gives the sign and exponent in (7).
The countably many nonzero field norms exclude only a union of null sets on each positive-dimensional polydisk.
In dimension zero the field embeddings preserve nonvanishing.
The bounded Vandermonde change, continuity of the cleared entries and Cauchy estimates in linear degree give (7) for their polynomial coefficients at every embedding.

Only the original units are needed to select a nonzero coefficient.
The two word orders have the same \(2n+1\) factors up to permutation, so the common clearing gives integral coefficients \(\gamma,\lambda^{n^2}\gamma\).
Their norm bounds force absolute norm one for \(\lambda\).
If \(\lambda\) were nonintegral, equality at a single step of the lattice chain would give a stable full lattice, an impossibility.
Integrality of all intermediate products follows by taking their \(n^2\)-th powers, so the index of \(\gamma\mathcal O_K\) is at least \(2^{n^2}\), contradicting the subquadratic logarithmic bound.

I checked (8) by separate Laurent divisibility off \(H\) and single cancellation on \(H\), and (9) by moving \(P\) past the indicated powers of \(Q\).
In the quotient only ordinary labels act.
The shared-root tests for \(uIw\) and \(uDw\) use \(\lambda z^2\) and \(z^2\), respectively.
For the second test \(fuJ=Jw=0\) removes the error terms and \(uJb=0\) follows from \(uJw=0\).
The selectors restrict \(I,J\) on both sides to \(u,w\), respectively.
Thus \(pDp,rDr\) give the two oppositely oriented ratios of exponent \(n\), with simultaneous zero values contributing nothing.
Absent these coincidences, \(D=(1-p)D(1-r)=0\) in the quotient.
This includes empty pole lists and \(n=1\), and every nonzero coincidence uses distinct roots since \(|\lambda|\ne1\).

Right cancellation preserves missing poles at other roots by the two independent exponents off \(H\) and ordinary division on \(H\).
Rational orbit cancellation therefore preserves the prime order restrictions.
A finite-order automorphism taking one index to another of the same order would force a positive power of \(\lambda\) to equal one.
With all three lists present each has just one possible order, and with an empty list the cited disjoint or nested exclusions apply to the rational multiplier, including reversal and ordinary members.

The cited project results cover their uses.
I treated their established inputs as given and did not re-audit their source proofs.
This finding concerns C2298 alone and leaves the general scaling and determinant questions open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2298_v1.md#statement) | All hypotheses, eventual exclusion, first-exit alternatives, rational orders and prime denominators. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2298_v1.md#argument) | Whole proof including block restrictions, specialization, arithmetic and the quotient calculations. |
| [Finding](#finding) | [C2253](../../claims/Yin_C_A2253_v1.md#decision-reviewed-sparse-cyclic-coefficients) | Oriented coefficient detection, trace threshold and loss at an exponential term count. |
| [Finding](#finding) | [C2255](../../claims/Yin_C_A2255_v1.md#decision-reviewed-malnormal-scaling) | Power basis evaluation, uniform inverse change of basis and polynomial coefficient estimates. |
| [Finding](#finding) | [C2262](../../claims/Yin_C_A2262_v1.md#decision-reviewed-equal-cyclic-poles) | Product congruences, formal lift, integral coordinates and equal pole exclusion. |
| [Finding](#finding) | [C2268](../../claims/Yin_C_A2268_v1.md#decision-reviewed-diagonal-cyclic-poles) | Coprime denominators in one direction, including ordinary members. |
| [Finding](#finding) | [C2271](../../claims/Yin_C_A2271_v1.md#decision-reviewed-nested-poles) | Nested squarefree pole sets for rational scaling in either order. |
| [Finding](#finding) | [C2281](../../claims/Yin_C_A2281_v1.md#decision-reviewed-double-coset-lengths) | Formal inverse ring, cancellation, integral lifts and the recurrence without a length bound. |
