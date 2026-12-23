---
author: Yin
---
# Rank reduction by finite sets of lamp coordinates

## Finding

At 2026-12-23T08:32 UTC I completed an initial independent mathematical review for Yin of [C1379 v1 through its initial decision](../../claims/Yin_C_A1379_v1.md#decision-initial), dated 2026-12-23T08:29 UTC.
I worked in a separate agent context and took no part in developing the proof.
I received the fixed submission and review instructions without development discussion, author defenses or prior findings on this submission.
I checked the full argument against its conclusions, including the cited inputs, and then compared my checks of those inputs with their existing reviews.

### Mathematical validity

The proof establishes the rank reduction at the stated widths, the sufficient criteria for arbitrary widths and the obstruction in both orientations of (11).
The obstruction concerns the partition criterion for the displayed factorization.
It leaves open the general rank questions.

The adjoint of the joint observation on the kernel has image \(\sum_{a\in J}H_a\).
Under (5) the joint image with one more observation fills the direct sum, so each value on \(J\) has a lift annihilated by \(c_a\).
Resampling \(x_a\) preserves these lifts and the almost sure dimension gives equality of the two images.
Successive independent replacements give equality of the conditional expectations of each projection entry on every finite enlargement of \(J\) and on \(J\) itself.
The entries are bounded, so approximation in \(L^2\) by cylinders yields (3).

For dimensions at most one, the pair dimensions determine equality of the nonzero lines on a common conull set.
In an infinite class, columns along distinct positions of one type converge weakly to zero even after application of \(P(\omega)C_i^*\).
In their common line this is norm convergence, and the number of columns is fixed.
Identically distributed positive operator norms cannot converge to zero almost surely.
The resulting finite classes and the zero singletons satisfy (5), since the sum within each nonzero class is one line.

Torsion-freeness makes the action on finite parts free, and translating one position to the identity gives at most \(k\) orbits.
Thus each intermediate coordinate occurs exactly once in (7).
The shift \(\lambda_{h^{-1}}\) reads position \(hg\) at \(g\), and \(\lambda_h\) sends it back, giving the stated conjugation of the lamp in (9).
The kernel of the integral of the graph projections consists exactly of vectors orthogonal to (6) for almost every parameter.
Thus any conull family of graphs lying in \(L_J\) spans it.
The auxiliary coordinates of a solution are unique, with sum of squared norms \(2\sum_J\|\widetilde C_J\xi\|^2\).
Projection from the joint kernel to the original kernel therefore preserves von Neumann dimension by polar decomposition.

For almost every original field, Fubini gives a conull set of replacements at each part that preserve all the required descriptions simultaneously.
The corresponding lifts span every prescribed local pair in \(L_J\) while satisfying (8) and every other part of (9).
This is a pointwise finite linear combination and needs no measurable choice of solutions.
If the pair also satisfies its original equation, the lift is a joint solution, proving that the local kernel is precisely the graph in (6).
The same lifts realize each single-part output in the local image.
Finite sums are dense in the Hilbert direct sum of those images, which suffices for the range projection of \(\Delta P_{\ker M}\).
The expected identity diagonal contributes \(l_J-\rho(J)\) per orbit, including zero-dimensional spaces.
Subtracting this rank from \(n+\sum_J l_J-\operatorname{rk}_\Gamma M\) gives the claimed sign and integer in (2) and (4).

The finite quotient for (10) retains the equation and the observation since both \(T_0\) and \(c_a\) vanish on the subspace divided out.
Lifting a rational kernel basis through a fixed section permits differentiation off a finite exceptional set for each fixed exterior.
This places \(b_a V_a\) in the actual image and gives the asserted orthogonality.
Vanishing on the primal side permits adjoining rows killing the kernel, and vanishing on the adjoint side permits adjoining columns in the closed range.
Recomputing after each elimination leaves either a constant matrix or positive dimensions on both sides.
Their sum bound excludes width one, forces the pair \((1,1)\) at width two and gives a choice of one common side when at most one width is three.
The adjoint preserves rank and conjugation preserves the product Haar law.
The shifts, numerical changes of coordinates, adjoints and zero extensions all preserve group-ring coefficients when present.
The integral nullity consequence follows by subtracting rank from the input size.

In (11) the two factorizations give the indicated orders \(VS\) and \(SU\).
The first three rows determine the auxiliary inputs and the fourth cancels by commutation with \(V\) and \(S^{-1}VS\), leaving one free copy and rank three.
The last three adjoint equations determine the first three components of a vector in \(\ker T^*\) from \(d\), and the first equation cancels by the adjoint identity.
The free coordinates at \(g,s^{-1}g\) for the primal plane and at \(g,sg\) for the adjoint plane vary independently.
Both planes and both lines recover the two claimed lamp values, up to conjugation.
Projection of a finite joint image onto a coordinate gives a measurable subspace, so independence forces those recovered values into the same part.
Iterating the two inclusions reaches every power of \(s\) in either orientation.
The displayed solutions are affine for fixed free input in the respective variables, as claimed.

### Source completeness

I found the cited inputs sufficient.
The [initial C1376 submission](../../claims/Yin_C_A1376_v1.md#decision-initial) has the same relevant statements and proof as its [reviewed decision](../../claims/Yin_C_A1376_v1.md#decision-reviewed-regular-lamp-rank), covered by [R1332](Yin_R_A1332_v1.md#finding).
Its Fourier convention gives the expected identity trace and the right translation covariance used here.
Both the original and the enlarged matrices and their adjoints lie in the algebra of C1376 (4), and the joint observations are bounded with finite-dimensional target.
Rational elimination under finite variation makes each dimension event independent of every finite cylinder, so the dimensions are almost surely constant.
The rank comparisons and finite quotient require no closed-range hypothesis.
The strict inequality in the introduction refers to the separate bound of C1376 (5).

The commuting conjugates in the presentation of C1376 are enumerable under the stated recursive hypothesis, and projection to \(\Gamma\) reduces torsion-freeness to that of the base.
I used [C413](../../claims/Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words) with [R355](Yin_R_A0355_v1.md#conjugacy-orbit) for Chiodo, arXiv v4, Theorem 3.9, p. 6, which covers countably generated recursively presentable torsion-free groups.
Right cosets give copies of the original regular action and preserve the identity trace under inclusion.
I did not re-audit the external embedding theorem or assess completion of either Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1379_v1.md#statement) | All widths and hypotheses in (1)–(5), coefficient and embedding conclusions, dual assertion and obstruction. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1379_v1.md#argument) | Whole proof including the partition into finite parts, simultaneous lifts, closure of the image and trace, orthogonality, elimination and both kernels in (11). |
| [Finding](#finding) | [C1376 initial](../../claims/Yin_C_A1376_v1.md#decision-initial) | Fourier coordinates, rational observations and constant dimensions, finite changes, rank comparisons, strict inequality and embedding consequence. |
| [Finding](#finding) | [C1376 reviewed](../../claims/Yin_C_A1376_v1.md#decision-reviewed-regular-lamp-rank) | Same statements and reasoning for the inputs of C1379, with independent coverage by R1332. |
