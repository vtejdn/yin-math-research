---
author: Yin
---
# Stable reduction of an integral pencil by logarithmic capacity

## Finding

At 2026-12-30T13:26 UTC, an isolated agent for Yin independently checked the full statement and argument of C2551 v1, including the augmentation consequence.
The reviewer had no part in developing the proof and received the fixed mathematical inputs listed below without prior review findings, development discussion or author defenses.
The argument establishes the stated bound and its consequences.

### Real metrics and rational flags

The determinant normalization in C2540 (2) gives the energy infimum \(n c^{1/n}\) by minimizing over the left change for each fixed right change.
Rescaling the two factors reciprocally makes each determinant have modulus one.
The midpoint in C2541 is real by uniqueness of the positive solution there, and convexity applies because the coefficients are real and the weights in the expansion are nonnegative.
Transposing the changes interchanges the two energy problems.
Thus each Gram sum on a real minimizing sequence has determinant at least \(c\) and trace tending to \(n c^{1/n}\), forcing the asserted common scalar limit.
These steps use only the weak dimension inequality, which ensures positive definiteness on both sides.

In the flag construction of C692, lifting a sublattice of the quotient adds its log volume to that of the preceding primitive lattice.
Choosing a minimizer of largest rank therefore gives strict increase of slopes, with the factor \(1/2\) converting log Gram determinants to log volumes.
The construction needs no height assumption.
For a map of norm at most \(q>0\), the first nonzero induced map from a source step of slope at most \(t\) to a step above \(t+\log q\) would give a rank \(r>0\) image of volume both at most and strictly greater than \(e^{r(t+\log q)}\).
This also checks the use of \(c\ge1\) independently of the free group comparison in C2540.
Indeed \(c<1\) would give a common \(q<1\) on the two unimodular lattices, so nonshrinkage would force each ordered target slope below the corresponding source slope, contradicting equality of their sums.

Shrinking the target for \(x>\tfrac12\log c\) gives the two Gram contractions and log volume \(-x\).
Strict cutoffs follow by taking the union over smaller thresholds.
The integral of the target counting function minus the source counting function is \(x\), so the average of \(P\) over shifts is \(x/w\).
Keeping intermediate empty bands gives \(\sum_j t_j(n_j-m_j)=wP\).
The common kernel in band \(j\), together with all earlier inputs, maps into earlier outputs, giving the bound \(p_{j-1}\).
The analogous difference for reversed adjoint bands is \(p_j\), since a shrinking subspace for the adjoints would give one for the original maps by orthogonal complementation.

### Volumes and indices

For a rational subspace the orthogonal projection of each intersection increment to its flag quotient is injective on the increment modulo the preceding intersection and cannot increase its volume.
The resulting lower bound dominates the projection trace because \(c_i-b_i\ge0\) and the successive slope differences are positive.
Subtracting the kernel bound from the full log volume gives the opposite inequality on the source quotient.
The band starts cancel between equal ranks and the image index can only increase the volume.
Since \(E_Y\ge YY^*\) and \(F_Y\ge Y^*Y\), the losses in the lower bound for the two trace terms are at most \(w(n-S)\) and \(w(R-S)\), respectively.
Consequently
\[
  (\tfrac12-2w)(R-S)\le x+w(n-R-P)\le x.
\]
Here \(R\ge n-P\) follows from the common kernel estimate and \(S\le n\) from Gram compression.

Each intermediate summand embeds by a contraction into its target band and is an orthogonal quotient of its source band.
For their direct sums the sublattice bound follows by successive intersections and projections, and the quotient bound follows by applying the sublattice argument to the dual.
The stacked coisometries have squared Hilbert-Schmidt norm \(R\), while the induced maps retain precisely the positive singular values of the original band maps.
The two common defect bounds give ranks at least \(n-P\) for both \(B\) and \(C\).
In the rectangular volume formula the source kernel volume multiplies the ratio and the projected target volume divides it, also in rank zero with empty product one.
The intermediate volumes cancel, the dimension differences give \(wP\), and the combined cokernel dimension is at most \(6x+2P\).
The singular value upper bound uses \(R-S\le6x\) and \(S\le n\).
Together these give \(\log d\le5x+(1+w)P\le12x\).

### Stable operations and specializations

The Schur complement of \(-U^{-1}\) is \(E+BUC\), with the indicated order of factors.
Integral diagonalization uses separate intermediate row and column bases, so the transformed intermediate block still respects the bands.
Within each band the selected old and intermediate rows match the selected intermediate and old columns, respectively.
This makes the pivot block triangular with identity diagonal after permutation even if either identity is empty.
Clearing it and then the strictly upper bands uses only shears.
At most \(\log_2 d\) nonzero diagonal factors are nonunits, so the residual order is bounded by
\[
 n+R-2(n-P)+\log_2 d\le (18+12/\log 2)x<36x.
\]
The least attainable order is an integer independent of \(x\), giving \(18\log c\) at the endpoint and the empty square for \(c=1\).

All operations precede substitution, and every row and column change remains invertible on the stabilized modules over every unital ring.
Identity summands contribute zero nullity, and the residual order bounds the nullity divided by the matrix substitution size over any field.
In a finite von Neumann algebra the polar part of an invertible coordinate change restricted to a kernel identifies its projection with the new kernel projection, preserving the summed trace.
For regular group substitutions the signed letters are unitary and integral unimodular changes have absolute determinant one.
The bounded shear and multiplicativity formulas in HS07 apply with the normalized matrix trace at each positive order.
Multiplication by that order restores the sum over diagonals, and the empty square contributes zero.
Injectivity survives stabilization and elimination, so this logarithm agrees with the omitted-zero convention even at \(-\infty\).
No invariance of the omitted-zero logarithm for singular inputs follows here.

Over \(\mathbb Q\) the pivot \(p^m I_{2b}\) of C2542 is invertible, and augmentation kills every entry of its Schur complement \(-Y'/p^m\).
The prescribed generator chains retain invertible auxiliary pivots, so the nullity is exactly \(N\).
Thus \(\log c\ge N/18\) for every new nonshrinking pencil preserving that nullity.
Regular injectivity suffices for nonshrinkage since the restriction to any scalar input space injects into the amplification of its coefficient image span, so comparison of trace dimensions gives the required inequality.
The scale here is the original \(N\), which need not be comparable to an arbitrarily enlarged presentation.

### Source coverage and limits

The cited local arguments and the recorded bounded HS07 formula supply the inputs used at these interfaces.
The comparison with C2543 supplies no premise.
This review did not re-audit the original HS07 proof, the construction of the groups in C2542 or the proofs of unrelated assertions in the cited Claims.
The reduction gives no estimate on the residual coefficients or logarithm, so the review leaves the finiteness and uniform lower bounds in A0006 v2 open.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2551 statement](../../claims/Yin_C_A2551_v1.md#statement) | All hypotheses, allowed operations, order bound, substitutions, kernel dimensions and injective logarithm. |
| [Finding](#finding) | [C2551 argument](../../claims/Yin_C_A2551_v1.md#argument) | Whole proof including both volume estimates, elimination and the augmentation obstruction. |
| [Finding](#finding) | [C2540 statement](../../claims/Yin_C_A2540_v1.md#statement) | Weak dimension condition, energy identity, capacity lower bound and regular injectivity implication. |
| [Finding](#finding) | [C2541 metrics](../../claims/Yin_C_A2541_v1.md#choice-of-real-metrics) | Real midpoint and simultaneous Gram limits without rational strictness. |
| [Finding](#finding) | [C2541 slopes](../../claims/Yin_C_A2541_v1.md#ranges-of-lattice-slopes) | Contraction, sublattice and quotient arguments. |
| [Finding](#finding) | [C2541 indices](../../claims/Yin_C_A2541_v1.md#the-signed-sum) | Volume identity (4) and its rectangular extension in C2551. |
| [Finding](#finding) | [C692 flags](../../claims/Yin_C_A0692_v1.md#the-rational-flag-of-a-real-metric) | Rational flag construction and log volume normalization. |
| [Finding](#finding) | [C2542 integral pencils](../../claims/Yin_C_A2542_v1.md#integral-pencils) | Pivot and Schur complement in (8). |
| [Finding](#finding) | [C2542 bounded inverses](../../claims/Yin_C_A2542_v1.md#bounded-inverses-on-the-same-group) | Doubled pivot and augmentation of the new target in (9). |
| [Finding](#finding) | [C2542 generators](../../claims/Yin_C_A2542_v1.md#prescribed-generators) | Nullity through auxiliary equations and permutations. |
| [Finding](#finding) | [HS07 bounded factorization](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Bounded shears, multiplicativity, direct sums and conversion of trace conventions. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Logarithm convention and limits of the reduction for the original questions. |
