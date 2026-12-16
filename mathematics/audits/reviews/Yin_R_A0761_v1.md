---
author: Yin
---

# Independent review of the spectral loss and nullity jump on the original letters

## Finding

At 2026-12-16T16:59 UTC I independently reviewed the [C809 v1 candidate](../../claims/Yin_C_A0809_v1.md#decision-initial) for Yin at Git blob `a8dee73b93e020efed6d2c06011fec711f5f63c3`.
I worked in an isolated agent context with no role in development or repair.
I inspected the statement, proof and necessary mathematical inputs and reported my first findings before reading the assessment or prior project reviews.
I then checked the selected dependencies against the relevant parts of [R757](Yin_R_A0757_v1.md#finding), [R459](Yin_R_A0459_v1.md#finding), [R341 v4](Yin_R_A0341_v4.md#regular-graph-filtrations) and [R724](Yin_R_A0724_v1.md#single-relation).

The argument establishes both bounds in (2), the jump in (3) and both integrality refinements.
It supplies necessary consequences of (1) without constructing an unbounded family or resolving the three Task contracts.
For the square templates in [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract), padding \(M\) with zero rows or columns preserves every positive singular value with its trace multiplicity.

### Kernels and the limit

In the ambient affiliated algebra \(U\), the inverse equations for a scalar \(A\) put the output in \(A^*U\) and prescribe its image under \(A\) on the final support.
They therefore encode the relative inverse even at zero.
Composition and clearing denominators give one system for all markings.
The coordinate map on a kernel has initial and final supports of equal trace, so the auxiliary kernel contributes \(h\) in each copy, including \(h=0\) with no auxiliary variables.
The free inputs after setting the output to zero have dimension \(1-p\).
The paired system instead leaves dimension \(1-r\), giving (5) and (6).
Right cosets preserve the traces and the affiliated operations.

In C805 a collision of the two kinds of coordinates gives a segment or inverse segment reaching \(wH\).
Hence each relator shorter than \(L\) has zero total exponent in \(b\).
If \(L\) were infinite, adjoining a central infinite cyclic factor \(t\) and replacing \(b\) by \(bt\) would preserve all relations.
The unitary \(a\) commutes with the polar factor of \(D\) and the spectral projections of \(|D|\), giving \(wDa=bwD\).
The bilateral shift gives full support for \(1-t\).
The two ranks for \(wD\) thus differ by \(\delta\), and replacing it by \(P\) costs at most \(\delta/8\) at either marking.
This excludes infinite distance.

At the enlarged limit every fixed relator has zero exponent in \(b\), giving the character for each phase.
Conjugation by this character fixes \(P\) and \(a\).
The Fourier transform on \(m\) copies turns the phase term into a cyclic shift whose corner has rank \(p\).
After its deletion the triangular kernel has dimension at most \(m(1-p)\) by successive coordinate projections, giving \(mr+p\ge mp\).
This argument works on affiliated columns without a boundedness assumption on \(P\).

For each fixed word matrix \(V\) and \(d\) above a uniform squared norm bound, the moments of \(1-V^*V/d\) converge at each fixed exponent and decrease to the nullity as the exponent increases.
This proves upper semicontinuity without an integrality assumption.
Along the extracted subsequence it gives \(2\Delta h\ge r-\bar r\) from \(Y_1\).
Substituting \(r\ge p=\bar p+\Delta h-\Delta z\) yields the claimed jump of at least \(\bar p-\bar r\ge13\bar\delta/16\).
Integral original ranks force \(p_i=1\) by (5) and positivity, giving \(7/8\) even if \(\delta_i\) tends to zero.
Integral limiting ranks round this positive jump up to one since the converging integer nullities stabilize.
Integral enlarged ranks already give \(p_i=1\) and \(r_i=0\) by restriction and (6).

### Finite distance

The dimension costs in (8) sum to \(r+(h+1-p+\beta)+(h+\alpha)+2\alpha\).
The last two residual projections exclude zero and each has trace \(\alpha\) by polar decomposition.
No independence of these conditions is needed since the trace of the image of the stacked maps is at most the sum of the target traces.

The products \(X^\dagger B\) and \(X^\dagger Ba\) are closed on their natural domains because their right factors are bounded.
The high spectral tails of their absolute values have arbitrarily small trace.
Cutting the common input by both constraints therefore preserves a nonzero intersection under the strict reverse of (8).
On this intersection the output coordinate of \(-X^\dagger B\) agrees with its affiliated closure \(P\), since every input has a graph lift and every kernel vector of \(X\) has zero output.
The two products place \(x,ax\) in the respective domains of \(P\), so the affiliated kernel equation agrees with the pointwise equality \(Pax=bPx\).

For a unit vector in the intersection the residual bound gives \(\lVert y_j-Px_j\rVert\le t/c\), since \(X^\dagger\) vanishes on the zero spectral space and has norm at most \(1/c\) above the cut.
Combining the difference and sum bounds gives \(\lVert y_j\rVert\le2t/c\).
The two remaining inverse estimates then bound the full norm by
\[
       3B_0t/c^2+4B_0^2t/c^3+2t/c
       \le 3/(16B_0)+1/4+1/(8B_0^2)<1 .
\]
This proves (8), including any atom at the threshold.

The degree \(2m\) polynomial uses words of length at most \(4lm<L\).
Changing the sign of \(b\) therefore preserves its trace.
For the squared Chebyshev test the denominator before squaring is at least \(((B_0+t)/(B_0-t))^m/2\), giving the stated exponential error.
When \(c\le1\) the choice of \(C_0\) ensures \(L\ge8l+2\) and \(t<B_0\).
The error is bounded by \(4q(\delta/2)^{C_0/(4lB_0)}\), at most \(\delta/8\) for a single sufficiently large \(C_0\).
Subtracting (8) now leaves \(3\alpha+\beta\ge9\delta/16\).
For \(c>1\), including the short distances, the enlarged threshold captures all of the positive mass of \(X\), which is at least one.
For a threshold \(u<1\), integration on \((0,u]\) gives a negative part of at least \(-(\delta/2)\log u\).
This lower bound holds trivially for \(u\ge1\), and the positive part has a uniform upper bound.
The factor \(\delta\log\log(2/\delta)\) stays bounded down to zero, and divergence of the negative part is allowed.

### Sources

I accept the affiliated ring and relative inverse conventions for finite matrices from the [recorded inspection of JZ19](../literature/JZ19/Yin_U001.md#regular-closure-definitions), GAFA 29 (2019), §§3–4, pp. 476–481, in particular Propositions 3.2 and 3.4.
The positive definite involution permits the matrix operations here, with rectangular blocks placed in square matrices.
I reused that journal inspection without reauditing the original proofs.
The [subgroup inclusion](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients), [rank inequalities](../../claims/Yin_C_A0417_v1.md#operations-and-limits) and [Chebyshev calculation](../../claims/Yin_C_A0349_v1.md#the-size-of-a-positive-regular-gap) apply at the scopes checked above.
I found no unresolved source issue in these uses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0809_v1.md#decision-initial) | Exact statement, argument and dependency selection. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0809_v1.md#statement) | All data in (1), the uniform spectral and integral bounds in (2), the limit in (3) and both integrality refinements. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0809_v1.md#argument) | Entire proof, including the kernel identities, character and Fourier argument, domains and codimensions in (8), threshold choices and omitted-zero integral. |
| [Finding](#finding) | [C805](../../claims/Yin_C_A0805_v1.md#decision-reviewed-distant-cosets) | Finite distance, disjoint coordinates, the intertwining identity for an affiliated coefficient and the polynomial estimate. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Fixed graph equations on affiliated columns with arbitrary auxiliary lifts. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Coordinate projections, auxiliary nullity and trace additivity in (8). |
| [Finding](#finding) | [C772](../../claims/Yin_C_A0772_v1.md#integer-ranks-before-imposing-the-relation) | Moment argument for (4) under convergence of word traces. |
