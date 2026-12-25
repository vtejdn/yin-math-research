---
author: Yin
---

# Independent review of the coefficient classification for two nilpotent paths

## Finding

On 2026-12-25T05:58 UTC I found the full statement and argument of [C1880 v1](../../claims/Yin_C_A1880_v1.md#decision-initial) correct at the indicated inputs.
I reviewed the proposal in isolation as an agent outside its development, starting with the fixed text through its initial decision and then checking the mathematical prerequisites and the three contracts at the points of use.
I received no development discussion, defense or earlier review of this proposal.
For C1879 v1 I checked the argument through its initial decision directly, without relying on a subsequent assessment.

### The shared edges

Truncated inversion is triangular with diagonal coefficient \(-1\) even in the free algebra.
The inverse \(1+z\) gives precisely the two alternating lists, including the case \(a=b=1\) with no free coordinates.
Chosen edges in consecutive slots are at least three positions apart, and every departure on a cycle precedes every arrival.
The private edges at the two joins continue the respective shared runs while the other incident cycle edges have opposite type.
This preserves partial permutations and the prescribed length bounds even for terms from an index to itself.
A walk of length \(L\) uses \(L-2\) private edges between existing endpoints and adds \(L-3\) sites, giving (4).

Deleting the retained sites breaks every directed cycle, and no monochromatic shortcut can bypass a deleted site.
The triangular solution on a run multiplies on the left by the corresponding inverse coefficient because the recurrence uses \(D_U D_U^{-1}\).
At the last join the existing cycle input enters one step from the end, so its multiplier is exactly one.
The private label contributes \(-w\) once, and the closing subtraction reverses this sign without changing the order of the variables.
These checks also cover adjacent runs separated by just one edge and the allowed complex weights.

### The geometric case

In C1879 the two lifts agree since \(Qe=P^*e\).
The first blocks \(C^{-1/2}\) in the two triangular changes each contribute \(-\mathrm t_e\log(C)/2\), giving a combined correction of \(+\mathrm t_e\log C\) on the complement.
The normalization by the cycle lengths cancels their logarithms in the summed trace.
The path and cycle count for \(I-PQ\) transfers with factor four and unchanged nullity.
For the sharp estimate the trace of each compressed walk is bounded in modulus by the scalar weight times the smallest visited projection trace, including loops.
Integrating over the principal submatrices therefore gives the stated direction after the negative coefficients in the logarithm series.
Contracting the old vertices in each closed walk leaves no bridge among the distinct edge occurrences.
Replacing one edge of a fixed tree at a time gives \(k+1\) choices for \(k\) new vertices, and the disjoint edge lists make the product bound valid.
The shift example realizes equality.

In C1880 an alternating walk meeting a private edge has length at most three.
Thus outside the even cycles of length \(l/2\), the graph of \(PQ\) has at most one edge per component.
The lifts fill both parities with ones and give Gram matrix \(lI_s\), hence logarithm \(s\log l\).
The gap before the two outer multipliers is at least \(\min(1/2,2\sin(2\pi/l))\), independent of the private path lengths.

### Loss and changes of test

With one square or the sum of all real squares the evaluated factor \(\lambda\) is nonzero on the asserted domain.
The bound of three terms per row and column in C1620 gives \(N\asymp M\) for each construction.
The graph map has left inverse \(E^*\), and on the low subspace of \(B\) its image satisfies \(\|TJv\|\le|\lambda|h\|Jv\|\).
Projection to the indicated low subspace of \(T\) is injective there, preserving the trace inequality even at the endpoint.
Both operators are invertible, so zero contributes nothing.
The logarithm changes by \(M\log|\lambda|\), and the finite elimination factors preserve absolute summability at each exponential weight.
An upper bound on \(\log|\lambda|\) is absorbed by both \(cM^\theta\) and \(cM^\gamma\) for large \(M\).
This yields a common positive \(\eta\) in (2) on bounded real coefficient sets even when \(\lambda\) approaches zero.

At bounded integral input size and coefficient sum the triangular inverse and both changes of basis have uniformly bounded norms and inverse norms.
C1192 thus controls the integral distance of the logarithms even at simultaneous divergence.
The converse coefficient bound and the marking-independent construction preserve the fixed-size and template quantifiers.
Padding changes nullity only by the added zero columns, and C779 applies across the finitely presented torsion-free class.
For complex weights the kernel graph and its inverse restriction are bounded below on their respective kernels, so both Gram inverses in C1876 are legitimate.
C137 applies with all column counts on the fixed group.
The reductions establish equivalences, and the growing sizes in (2) leave the fixed-size torsion-free question undecided.

The cited project results supply the required statements with matching traces and hypotheses.
I found no missing source for the deductions in C1880.
I checked the interfaces of the established inputs, without repeating their full proofs or auditing the original external literature.
This review covers no Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1880 statement](../../claims/Yin_C_A1880_v1.md#statement) | All coefficient choices, uniformity, free polynomial realization, size, kernels, gap, weights and three tests. |
| [Finding](#finding) | [C1880 argument](../../claims/Yin_C_A1880_v1.md#argument) | Entire proof through the initial proposal, including the ordered recurrence and both directions of the reductions. |
| [Finding](#finding) | [C1879](../../claims/Yin_C_A1879_v1.md#decision-initial) | Geometric estimates, sharpness, common kernel, Gram contribution and gap comparison checked directly. |
| [Finding](#finding) | [C1876](../../claims/Yin_C_A1876_v1.md#decision-reviewed-polynomial-splitting) | Both graph projection formulas at a nonzero scalar factor. |
| [Finding](#finding) | [C1878](../../claims/Yin_C_A1878_v1.md#decision-reviewed-small-coefficient) | Graph comparison of positive small singular subspaces. |
| [Finding](#finding) | [C1620](../../claims/Yin_C_A1620_v1.md#decision-reviewed-weighted-inverses) | Fixed group, row and column counts, weighted inverses and both bounds in (2) at the specified exponents. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Full logarithms of triangular changes and multiplicativity on the injective blocks. |
| [Finding](#finding) | [C1192](../../claims/Yin_C_A1192_v1.md#decision-reviewed-unit-intervals) | Estimate (3) with the kernel assigned logarithmic value zero. |
| [Finding](#finding) | [C779](../../claims/Yin_C_A0779_v1.md#decision-reviewed-corner-transfer) | Integral versus complex tests throughout the finitely presented torsion-free class. |
| [Finding](#finding) | [C137](../../claims/Yin_C_A0137_v1.md#decision-two-vanishing-tests) | All matrix kernel projections and complete deletion on the fixed finitely generated group. |
