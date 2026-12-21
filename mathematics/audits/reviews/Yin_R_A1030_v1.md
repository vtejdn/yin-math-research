---
author: Yin
---
# Extension of relative observations through universal localization

## Finding

At 2026-12-21T11:25 UTC a separate agent independent of proof development found the full arguments of C1073 and C1072 valid under their stated hypotheses.
The reviewer inspected the statements, proofs and necessary mathematical inputs before consulting assessment sections and used no earlier project review verdict.
The initial Git content hashes were `71989fa7ad27bfad55e25e916de98d190a4e1f91` for C1073 and `a56e687f27ce4681db05485997f7ea4e6e8853f8` for C1072.
The subsequent assessment of C1072 left both reviewed sections unchanged.
This finding concerns the two claims and makes no Task completion judgment.

### Comparison and splitting

Zero rows can be removed by comparison, so splitting two zero outputs forces value zero.
Projection and inclusion eliminate independent unused variables even with a background, giving additivity after splitting.
For exact constraints the empty-background values therefore satisfy precisely the comparison of C1059.
I checked both the triangular bound by restriction and its converse by block elimination there.
This yields the rank difference on any unital ring, with a repeated row block contributing zero.

In the quadratic case the scalar change of substitution in C1072 preserves both inequalities, and splitting two equal parts gives the factor of two in the tightness test.
For \(E\le cP\) and \(m>c\), the base \(P-E/m\) dominates \((1-c/m)P\).
Thus common refinements in (5) stay admissible, and positivity gives real homogeneity along each ray.
At total \(P+E\), dividing \(E\) into equal parts works even if no strict fraction of that total dominates \(E\).
The lower bounds for the two masses of the diagonal blocks of \(U^*U\) exhaust the upper bound from comparison by \(U\).
This forces the normalization at every base.
Comparing a direction and its complement then gives equality for square substitutions, without requiring invertibility.
Conversely \(W(P,E)=n-d_{P+E}(P)\) increases weakly with \(E\) by comparison for \(d\), after which comparison of totals gives the full comparison.

The difference of the two measurements in the base estimate is nonnegative on the smaller dominated cone, and its value at \(P+E\) bounds its value at \(E\).
This also gives the product estimate after increasing the base.
The sign change in the block calculation preserves the total, so averaging cancels the off-diagonal terms and proves adjoint symmetry.
Together with the product and sum bounds this yields the generator test.
In the polynomial example the contraction gives trace comparison and every coordinate has a bounded rational dependence on the evaluation parameter.
The limit of \(tj^2/(1+tj^2)\) is one for each \(t>0\), verifying failure of tightness.

### The extension and its limits

In C1073 (1), restriction to \(J\) costs at most the indicated observation of \(\delta |Z|^2\).
For the upper estimate the two errors in the base make comparison by \(K\) legitimate even though \(K^*PK\) alone may lack a positive scalar lower bound.
Comparison by \(\sqrt t\,S\) gives the coefficient \((1+\epsilon^{-1})/t\) for both residual errors.
With \(\epsilon=t^{-1/2}\) all four small observations vanish jointly under the stated tightness assumptions.
The only invertibility assumption here is that \(S_z\) becomes invertible in the target.
The triangular equations realize both factors in one system, so the estimate determines every coordinate of any tight extension.

For existence, after rescaling, \(H^*H\ge I\) makes the square substitution using \(H\) admissible in (7).
The subsequent shear leaves the lower bound \(M+t|h|^2\).
After the inner limit the discrepancy is bounded by the previous system's value on \(\sqrt{2\delta}\,B_0q\), which tends to zero by induction.
The residual is null and the product estimate controls every coefficient of the new variable.
Thus invariance and continuity at zero propagate together.

I checked the passage to the quotient in C1064 with these relative bounds.
For a null column every fixed scalar multiple is null, so the product bound gives closure under left multiplication.
The lower bound gives injectivity of each \(H\) on columns of classes and fresh equations give surjectivity.
The underlying algebra presentation suffices for this action.
Transferring an inverse across a pairing uses both the equation for \(H\) and that for \(H^*\).
In (8) the factor scaled by \(\eta^{-1/2}\) remains null and the other tends to zero in observation.
Applying the lift to the full base including the scalar input and separately to the direction proves independence of representatives and of the scalar lower bound.

The common penalty in the three bases preserves splitting exactly.
For arbitrary substitutions the copied right residuals belong to the enlarged left system, so their term vanishes with \(t'\) fixed when the left limits are taken.
The right limits and then \(\eta\downarrow0\) remove the remaining errors.
The construction includes empty blocks and needs no injectivity of the algebra map.
If a point exists the scalar input has nonzero class, excluding a zero localization in that case.

The inverse bound and the product estimate propagate the local control at zero to every finite expression, also giving automatic tightness for a single extension.
Local uniform approximation by base coordinates gives continuity.
Uniqueness gives affinity and compatibility with pullback.
At the direct limit each finite collection of entries, equalities and square witnesses occurs at a common stage, which suffices for all the comparisons and coordinate limits.

### Source scope

The recorded inspections of JZLA20, Section 2.4, and Lin06, Section 3, supply the rank axioms and universal localization convention used here.
I checked these definitions against the project arguments and found no outstanding source dependency.
I did not re-audit the original works or rely on the logarithmic extension theorem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1073 statement](../../claims/Yin_C_A1073_v1.md#statement) | Both localizations, automatic tightness, natural affine homeomorphism, finite estimates and local uniformity. |
| [Finding](#finding) | [C1073 argument](../../claims/Yin_C_A1073_v1.md#argument) | Entire proof including the change of base, elimination, representatives, comparison, uniqueness, topology and iteration. |
| [Finding](#finding) | [C1072 statement](../../claims/Yin_C_A1072_v1.md#statement) | Both backgrounds, equivalent descriptions, estimates, generator criterion and independence of tightness. |
| [Finding](#finding) | [C1072 argument](../../claims/Yin_C_A1072_v1.md#argument) | Full proof including exact ranks, calibration, square substitutions, base and product estimates, symmetry and limiting example. |
| [Finding](#finding) | [C1064 localization](../../claims/Yin_C_A1064_v1.md#definition-of-the-extensions-and-continuity-at-scale-zero) | Inverse presentation, adjoints, two lower bounds and iteration. |
| [Finding](#finding) | [C1064 equations](../../claims/Yin_C_A1064_v1.md#observations-with-auxiliary-variables) | Triangular equations, fresh symbols and common finite systems. |
| [Finding](#finding) | [C1064 module](../../claims/Yin_C_A1064_v1.md#passing-to-the-localization) | Quotient by null expressions and action of the localization with the C1073 bounds. |
| [Finding](#finding) | [C1064 order](../../claims/Yin_C_A1064_v1.md#lifting-an-inequality-of-quadratic-forms) | Adjoint transfer and lifting with one null factor in each error pairing. |
| [Finding](#finding) | [C1059 comparison](../../claims/Yin_C_A1059_v1.md#decision-reviewed-comparison) | Exact constraints and both directions of the rank characterization over unital rings. |
| [Finding](#finding) | [JZLA20](../literature/JZLA20/Yin_U001.md#rank-and-closures) | Definition of normalized Sylvester matrix rank. |
| [Finding](#finding) | [Lin06](../literature/Lin06/Yin_U001.md#matrix-localization-and-fixed-ambient-closures) | Universal property for inversion of a specified family of square matrices. |
