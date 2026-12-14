---
author: Yin
---

# Independent review of integer weights for interpolation on punctured lines

## Finding

At 2026-12-14T13:48 UTC I independently reviewed for Yin the entire [C613 v1 candidate](../../claims/Yin_C_A0613_v1.md#decision-initial) of 2026-12-14T13:43 UTC.
Its unfiltered Git blob hash was `f7496e4509bc51f220bea9da6de749f028f39a8f`.
I worked in a separate agent context and took no part in developing the proof.
I received the locator, hash and scope without development dialogue, author defenses or prior findings on the candidate.
I formed my findings from the candidate, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the mathematical inputs and the source passages below before consulting supporting reviews and a format example.

The proof establishes (2), its simultaneous equality example for the rank bound and the first product bound, (4) with the stated extensions and (5) with the matching order for polynomially bounded weights.
The matching family has \(C=1\) and runs over sufficiently large powers of two.
The lower bound allows every fixed \(C>0\).
The count charges the lists separately at each index, before collection or integral lifting.
It gives no lower bound for the resulting coefficient norm and leaves the fixed-size torsion-free logarithmic question open.

### Rank and divisibility

The quotient map \(M_n(\mathbb Q)\to M_n(\mathbb Q)/D\) restricts on the diagonal space to a map of rank \(r\).
Its kernel therefore supplies \(n-r\) independent coefficient rows, which stay independent over \(\mathbb C\).
Multiplying the coordinate relation by \(Y_k\) and summing gives both factorizations in (6) with the indicated order of the scalar matrices.
The direct sum of the \(Y_j\) has dense range by full rank and faithfulness, and the scalar map following it is onto.
In the other product let \(P\) project onto the closure of the range of the middle operator and let \(L\) denote the left factor.
The entire range lies in the range of \(LP\), whose right support is dominated by \(P\).
The two supports of \(LP\) have equal summed traces by polar decomposition, so \((n-r)R\le\sum_{l\in B}\rho_l\).
Taking the floor uses integrality of \(n-r\) alone, including \(n=r\).

For each fixed \(i\), (1) expresses \(E_{ii}\) modulo \(q\) on the coordinate pairs \((k,j)\).
The basis columns and the \(r\) appended units are independent by the choice of \(J\).
On rows of a nonzero maximal minor, each lifted combination of all the original columns still belongs to the rational span of the basis columns.
Subtracting those combinations leaves the determinant unchanged and exhibits an integer factor \(q\) in each appended column.
This proves divisibility by \(q^r\) even if some rational basis coefficients have denominators sharing a factor with \(q\).
Expanding the original unit columns deletes all rows \((j,j)\) for \(j\in J\).
Orthogonalization of the remaining square minor bounds its absolute determinant by the product of column lengths, each bounded by the corresponding length in (2).
The argument includes \(r=0\), when no rows are deleted.
In the example \(D\) is spanned by \(E_{11}+qE_{21}\) and \(E_{22}\), so \(r=1\).
The first linear combination of the \(Y_k\) vanishes and the second has rank one.
The surviving columns are orthogonal with lengths \(q,1\).

### The two ranks for the geometry

In C607 the directions exclude a triangle of lines by the Vandermonde determinant, and two distinct points determine at most one line.
The grid trials on a fixed line are independent because all three coordinate maps are bijections and the three sets are sampled independently.
The union estimate holds from \(Q=10^8\) onward since \(3\log Q-Q/64000\) is already below \(-1400\) there and decreases.
The grid incidence count gives at least \(k\) neighbors for every \(k\) lines, so distinct marks exist and each point loses at most one incidence.
The remaining degree is at least \(4R^2\), giving the two rectangles with both side lengths at least \(R\).

The shifted coordinates in C607 (4) determine exactly one label for each pair of legs at fixed tips.
Thus each rectangle contributes one outer product over the integral group ring, proving rank at most two for each point sum.
At each tip the side lengths make the map on links locally injective, so a reduced link circuit or a reduced path between distinct germs of one label projects to a nonempty closed walk without internal reversal.
It contains a cycle of length at least eight.
The resulting angular bound is \(2\pi\), also the minimum circuit length at an apex.
Subdivision preserves the old angular links and adds only circles or unions of semicircles with shared endpoints.
The universal cover has finitely many Euclidean shapes, straight sides and zero face curvature.
The geometric results recorded below therefore give a complete \(\mathrm{CAT}(0)\) cover in which each reduced path of one label lifts to a geodesic.
The label graph injects on fundamental groups.
The tree of row zero and column zero gives the loops of C607 (5) in exactly the stated order, freely for each fixed \(i\).

The row and column multipliers normalize the first row and column to ones, so the two subtractions leave \(1\oplus Z\).
Right cosets of \(F_i\) reduce injectivity of \(Z\) to its action on the free subgroup.
The character unitary conjugates each left translation by \(h\) to \(\chi(h)\lambda(h)\) and fixes every identity vector used in the summed trace.
Left multiplication by the inverse diagonal translations then gives diagonal entries \(z-e_{iuu}^{-1}\) and off-diagonal entries independent of \(z\).
The kernels for distinct \(z\) have equal trace dimension and their finite sums are algebraically direct by the polynomial separation in the proof.
The addition map on the external direct sum is bounded, equivariant and injective.
Polar decomposition bounds the sum of the kernel dimensions by \(R-1\) even without a closed image or orthogonality of those kernels.
Arbitrarily many parameters force their common dimension to vanish, giving injectivity at \(z=1\) by faithfulness.
The square matrix \(Y_i\) has rank \(R\) as required.

### The counts and their range

Taking \(c_l\) to be the incidence column at \(z\) gives (1) entry by entry from (3).
In (2) the sum of ranks is at most \(2w\), and replacing each norm product by its maximum with one allows all omitted indices, including zero vectors, to be restored in the logarithmic sum.
This proves (4) even if its left side is nonpositive.
Transposition exchanges the two positions of the weights.
For a common list and pairwise coprime moduli \(q_i\) of product \(q\), the integer \(q/q_i\) times its inverse modulo \(q_i\) selects just the \(i\)-th residue.
Adding the left coordinates with these multipliers solves the simultaneous equations.
In a coefficient ring the integer entries are central, so one can absorb the multipliers before applying the additive map, which respects all integer multiples and takes the diagonal unit to one.

With \(w=O(p^6)\) the subtracted term in (4) is \(O(p^5)\) while \(n\asymp p^6\).
For polynomial entries the right side is \(O(w\log p)\).
For the varying geometries each norm product is bounded by \(X^{C+4}\) since \(d_z\le X^2\) and \(n\le X^6\).
Moving the floor term to the right and using \(R\gg X\) and \(n\gg X^6\) gives the individual bounds preceding (5).
Their constants are uniform in the index, and \(\sum_a w^{(a)}\log q_a\le(\sum_a w^{(a)})\log q\) needs no coprimality.

In C480 each prime power contributes at most one to the valuation of the central binomial coefficient, so primes at most \(\sqrt X\) account for at most \(\sqrt X\log X\) of its logarithm.
The remaining primes contribute at least \(X/2\) eventually.
The dyadic upper bound in C608 gives \(\vartheta(X/16)\le X(\log 2)/8\), leaving more than \(X/3\) in the chosen interval.
Thus \(\lfloor\kappa X/\log X\rfloor\) primes are available for the fixed \(0<\kappa<1/3\) of C608, with \(\log q\sim\kappa X\).
Each product of two interpolation coordinates has degree below \(p^2-1\) on a line, so its full sum vanishes by characteristic \(p\) and rescaling of the positive powers.
Deleting the distinct mark gives the signed matrix unit because \(f(a_k)\) is coordinate vector \(k\).
Projection to the coefficient of \(1\) in the basis \(1,\omega\) of \(\mathbb F_{p^2}\) takes the two left vectors from \(-f(z)\) and \(-\omega f(z)\), with the two right coordinate vectors represented in \([0,p-1]\).
The sign and the count \(2p^6\) per prime therefore give (3) and a total of order \(X^7/\log X\).

### Sources and limits

I checked the original passages in AP18, Mec19, OP22 and Hal35 listed below.
I accept the polar decomposition and geometric results at the level of statements and applicability, without auditing their general proofs.
For rectangular operators one can place the operator in an off-diagonal corner of the finite matrix algebra over the group von Neumann algebra and use the same summed trace on both supports.
The column estimate and matching criterion are proved locally, with the cited passages supplying attribution.
I compared the C607 and C608 inputs with R557 and R558 and verified that removing the appended decisions and restoring the initial selectors reproduces both reviewed candidate hashes.
I reused R557 for the earlier attribution of the triangle and interpolation constructions.
I found no unresolved source issue for these uses.
The later group extensions and integral lifts are unnecessary here.
I did not review completion of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0613_v1.md#decision-initial) | Open decision of 2026-12-14T13:43 UTC and its inputs at the revision above. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0613_v1.md#statement) | All hypotheses and conclusions of (1)–(5), both sides, coefficient extensions, simultaneous equalities and matching order. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0613_v1.md#argument) | Whole proof including (6), the restricted minor, the two ranks, all modulus choices and the two counts. |
| [Finding](#finding) | [C607 v1](../../claims/Yin_C_A0607_v1.md#decision-reviewed-three-dimensional-lines) | Marks and degrees, free basis (5), integral version of (6) and punctured line sums preceding (7), also checked in [R557](Yin_R_A0557_v1.md#finding). |
| [Finding](#finding) | [C608 v1](../../claims/Yin_C_A0608_v1.md#decision-reviewed-short-integral-lifts) | Dyadic prime selection and product size as in [R558](Yin_R_A0558_v1.md#finding). |
| [Finding](#finding) | [C480 v1](../../claims/Yin_C_A0480_v1.md#the-same-target-at-many-primes) | Central binomial estimate used in C608, also checked in [R422](Yin_R_A0422_v1.md#torsion-free-polynomial-loss). |
| [Finding](#finding) | [C584 v1](../../claims/Yin_C_A0584_v1.md#the-row-norms-and-modular-relations) | Motivation for the divisible minor, with no use of the approximation or ordered group results. |
| [Finding](#finding) | [AP18](../../literature/pdf/AP18.pdf#page=39) | Anantharaman and Popa, undated author draft, pp. 33–34, Proposition 2.2.4 and preceding support conventions for bounded operators. |
| [Finding](#finding) | [Mec19](../../literature/pdf/Mec19.pdf#page=58) | Meckes, 27 April 2019, p. 58, Hadamard's column bound immediately before Theorem 6.14. |
| [Finding](#finding) | [OP22](../../literature/pdf/OP22.pdf#page=2) | Osajda and Przytycki, published edition, pp. 1–4, completeness, Theorem E, Theorems 2.1–2.2 and the link interpretation of the angle in C607. |
| [Finding](#finding) | [Hal35](../../literature/pdf/Hal35.pdf#page=2) | Hall, Theorem 1, p. 27, matching criterion for the grid points in C607. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Summed trace and the distinction between interpolation counts and the determinant questions. |
