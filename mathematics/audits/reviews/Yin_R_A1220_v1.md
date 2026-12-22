---
author: Yin
---
# Power comparisons and fitting over full matrix algebras

## Finding

At 2026-12-22T10:03 UTC I found that the [argument of C1269 v1](../../claims/Yin_C_A1269_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1269_v1.md#statement) at Git blob `8d438f9f7d045f78638454052e34b43be311bbe8`.
I reviewed the proof for Yin as an isolated agent outside its development.
I formed my initial findings from the claim and its mathematical inputs before consulting assessment tables and previous reviews of those inputs.
No proposer discussion or defense was supplied.
This finding concerns the stated coordinate gauges over \(M_d(\mathbb C)\) and makes no Task completion judgment.

### Comparisons and existence

Direct sums combine the corresponding powers or maxima, and block partial permutations act by ordinary coordinate selection and zero padding.
Right multiplication in the column test and left multiplication in the row test amount to substitution.
The scalar embedding preserves the pencils, central mark tests, units, splitting, coupling and both increment tests.
The \(d\) independent copies give both directions of comparison, including for the maximum and empty vectors.
I checked the scalar triangular coupling and row increment tests of C1268, also covered by [R1219](Yin_R_A1219_v1.md#finding).
They exclude either infinite exponent, force a common finite power in the marked case and force two on each side in the tracial case.

In C1258 v2, Item 1, the empty central matrices give nonnegativity and zero costs, and coupling at zero fixes the other unit.
The sign change is valid for both gauges, and projection and inclusion remove precisely the added zero fitting variables at scale one.
Thus splitting adds whole block marks.
For (1) the affine test works on each ordinary mark coordinate, and the scalar transpose of a central mark matrix contracts each residual row separately for each internal label.
Taking independent infima and weighting by nonnegative coefficients preserves the inequality even for zero weights and \(p<1\).
In a square matrix the two entry weights coincide on the diagonal, the only entries changed in coupling.
The unit has cost \(\sum_j\lambda_j=1\).
Full transposition reverses multiplication and takes the right pencil to the left one.

### Empty fittings and the mixed differences

After subtraction at \(C=0\) the first block row on the right cancels, leaving a term independent of \(X\).
At \(X=-I/2\) a phase change on the first \(d\) ordinary rows kills that term.
Conjugating translation by \(I\) with left multiplication by monomial unitaries gives translation by each such unitary.
Differences of two of them isolate a phased matrix unit of modulus two, and sums of two such coefficients fill the closed disk of radius four.
This proves additivity under stacking with no continuity assumption.
Zero padding and permutation now isolate the ordinary rows, and transposition gives the corresponding column statement.
Comparison of two copies scaled by \(r,s\ge0\) with one scaled by \((r^p+s^p)^{1/p}\) gives the additive equation on each ray, where monotonicity fixes its solution.

In the off-diagonal test, after \(X_{ij}\) is fixed the remaining coordinates of row \(i\) and column \(j\) are disjoint.
Translating the base row in coordinate \(i\) preserves the constraint \(r_j=0\), so telescoping gives additivity in \(t\).
The formula at the zero row interchanges the two indexed arguments, giving additivity in \(s\) as well.
The incompatible dilation factors \(4\) and \(2^p\) eliminate every mixed increment for \(p\ne2\).
The diagonal tests identify the two probability vectors, and matrix units test uniformity and recover each weight.
This also gives the continuous affine inverse and excludes strict pointwise domination.

### All fits

The substituted fitting matrix has independent ordinary columns.
For a single occupied column the lower comparison holds for every mark vector by scaling, including the zero-coordinate case.
For \(p\ge1\) the norming functional and the normalized coefficient vector give admissible opposite mark contractions, including at \(p=1\).
Thus the homogeneity used in both sign tests follows from splitting and monotonicity.
Above two the normalized sign matrix sends the pair \(B+C,B-C\) to \(2^{1/p}B,2^{1/p}C\).
For disjoint column supports the two upper bounds coincide and sum to the forced lower bound, so each is attained.

Below two the complex parallelogram identity and strict subadditivity of the power \(p/2\) give the claimed zero set of \(R_0\).
The normalized sign test in (4) has two equal output costs by negation of the extra rows.
For \(p<1\) the summing row is directly contractive in the \(p\)-power comparison and requires no norming functional.
The separated extra cost equals \(Q(G)\) by deletion of the other rows in one direction and zero substitution in the other.
Continuity of \(H\) follows from the distance inequality, applied to the \(p\)-th power for \(p<1\).
The slack in (5) covers a neighborhood of all normalized axes, the whole sphere if \(d=1\).
If the compact remainder is nonempty, \(R\) has a positive minimum there.
For each pair \(j<k\), the difference of the two row sums includes \(K|t_j+t_k|^p+K|t_j-t_k|^p-2K(|t_j|^p+|t_k|^p)\).
Padding leaves the comparison valid for every fitting vector.
Evaluation on \(e_j\) leaves exactly \(a_j-\epsilon\), so the total loss is \(\epsilon\) and can tend to zero.

### Hilbert and tracial cases

At two, conjugating the test vector turns the transposed row test into the adjoint test, and positive square roots give the required block Gram differences.
I checked the equivalence in C1258 v2 and the unit-mass specialization of C1253 (3), including the exact minimum and the common state in the original coupling, against [R1209 v2](Yin_R_A1209_v2.md#finding) and [R1204](Yin_R_A1204_v1.md#finding).
Summing the state over the diagonal blocks gives (2) and its adjoint version.
Rank-one evaluations recover the trace-one density by polarization, so the inverse is continuous.
Rank-one partial isometries test constancy of its quadratic form on the unit sphere, and complementary positive contractions test equality under domination.
For diagonal densities the completed square separates into the ordinary column minima.

The zero-background bound meets C1186 v2, Item 3, including the positive-bound convention since at \(a=0\) any positive constant suffices by nonnegativity.
I checked that interface with [C1059 (3)–(4)](../../claims/Yin_C_A1059_v1.md#definition-of-the-spectrum-of-finite-systems) and [R1137 v2](Yin_R_A1137_v2.md#finding).
The summed matrix trace over the unique normalized trace is \(d^{-1}\operatorname{Tr}\) on the ordinary matrix.
Consequently the base-two logarithmic determinant has the required unit value, and C1268's two determinant comparisons apply to the flattened rectangular matrices.

### Source attribution

The reviewed blob proves both scalar power estimates locally and omits their literature attribution.
I verified the statement and equality condition in [John Lamperti, *On the isometries of certain function-spaces*, Lemma 2.1, (2.1)](https://msp.org/pjm/1958/8-3/pjm-v8-n3-p09-p.pdf#page=2), pp. 459–460 of the 1958 publication.
For \(\Phi(u)=u^p\), strict concavity of \(\Phi(\sqrt u)\) gives the sign and zero set below two for complex scalars.
Above two the convex inequality at \(z=s+t,\ w=s-t\) gives the factor \(2^{p-1}\) in the upper estimate.
This supplies the missing attribution for the scalar step alone.
I checked C1269's own derivations and did not rely on or independently audit the external proof.
I found no unresolved mathematical dependency.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1269_v1.md#statement) | Both spectra for all stated dimensions and exponents, both fitting formulas, agreement at empty fittings, topology and order. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1269_v1.md#argument) | Whole argument including scalar restriction, existence, block coupling, mixed increments, both lower bounds, Hilbert recognition and tracial uniqueness. |
| [Finding](#finding) | [C1268](../../claims/Yin_C_A1268_v1.md#decision-reviewed-gauge-rigidity) | Power tests, scalar necessity for both spectra, central mark contraction on residual rows and determinant comparisons. |
| [Finding](#finding) | [C1258 v2](../../claims/Yin_C_A1258_v2.md#decision-reviewed-compatible-spaces-and-minimal-valuations) | Definitions 1–3, (9)–(14), unit and zero consequences and equivalent conventions in Item 1. |
| [Finding](#finding) | [C1253](../../claims/Yin_C_A1253_v1.md#decision-reviewed-weights) | Unit-mass identification and both matrix formulas in (3) over a full matrix algebra. |
| [Finding](#finding) | [C1186 v2](../../claims/Yin_C_A1186_v2.md#decision-reviewed-symmetric-spaces-and-valuations) | Quadratic conventions, bounded tracial characterization in Item 3 and trace normalization. |
