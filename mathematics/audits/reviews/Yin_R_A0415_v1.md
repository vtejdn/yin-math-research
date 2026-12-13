---
author: Yin
---
# Independent review of the integral determinant bound for Schur complements

## Finding

I reviewed the entire [initial candidate](../../claims/Yin_C_A0474_v1.md#decision-initial) for Yin at 2026-12-13T17:51 UTC.
The unfiltered Git blob was `b1a0003c26ad2c9be26b7d5d803dc21fad7f4ccc`, with the open decision dated 2026-12-13T17:48 UTC.
I worked in a separate agent context and took no part in developing the argument.
I received the fixed input and review assignment without development dialogue, defenses or prior verdicts.
I formed my findings from the candidate, the original question and the mathematical inputs before consulting S17 for provenance or reading earlier project reviews.
I relied on no previous project proof verdict.

**The argument proves the full statement of C474**, including singular matrices and the entire family of indicated fractions.
The hypothesis is the [sum-trace bound on \(G\)](../../tasks/Yin_T_A0007_v1.md#original-question) in all matrix sizes.
Whether this bound forces the modular defect ideal to vanish or implies soficity remains outside the proof.

### Realizations and quantifiers

Every rational group-ring inverse in (1) gives a bounded two-sided inverse under left convolution, since both matrices have finitely supported entries.
The adjoint realization has pivot \(P^*\) of the same cost by polar decomposition.
Integral changes of output rows or input columns leave the pivot unchanged, and addition uses a direct sum of pivots.
For the product, the column obtained by applying the inverse pivot to the final block column has entries \(P^{-1}QX'\) and \((P')^{-1}Q'\).
Multiplying this column on the left by \(\begin{pmatrix}U&VU'\end{pmatrix}\) and subtracting the result from \(VV'\) gives \(VX'-UP^{-1}QX'=XX'\).
The new pivot is triangular with invertible diagonal, so its logarithm is the sum of the two costs.

The inclusions and projections selecting blocks of \(d\) coordinates are integral.
Thus each fixed expression for \(B=A^*A\) uses only a fixed finite number of pivots with repetitions, regardless of their individual sizes.
On the common sequence their costs sum to \(c_d=o(d)\).
Even an infinite family requires only one such sequence for the finitely many generators occurring in the chosen matrix.

### Kernel and change of metric

The two reducing subspaces of the chain are the \(l\) copies of \(\ker B_d\) and the \(l\) copies of its orthogonal complement.
On the first, the backward shift has initial projection onto coordinates \(2,\ldots,l\) and kernel the first coordinate.
Its omitted-zero logarithm is zero even for \(l=1\).
On the second, the last equation and then each preceding equation force the corresponding vector to vanish by injectivity.
Here the ordinary logarithm agrees with the omitted-zero one, even if the range is not closed.
Triangular factorization with inherited trace therefore gives \(l\mathcal P(B_d)=ld\mathcal P(B)\).
If either subspace is zero its contribution vanishes without normalizing a zero corner.

I rechecked the [metric identity](../../claims/Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric) on the support of \(W\).
Polar decomposition identifies that support with the range projection \(q\), so ordinary multiplicativity on the support gives the extra term \(H_q(D)\) for \(DW\).
For \(f=1-q\), the inverse of the second Schur pivot of \(D^*D\) is \(f(D^*D)^{-1}f\) in the \(f\)-corner.
The sum of the two pivot logarithms is zero for a shear, hence \(H_q(D)=H_f(D^{-*})\).
The compression \(f(D^*D)^{-1}f\) lies between \(\|D\|^{-2}f\) and \(\|D^{-1}\|^2f\).
Taking adjoints gives the corresponding bound for right multiplication.
The corrections are finite, so both operations preserve the value \(-\infty\).

Left multiplication by an invertible preserves the kernel, and right multiplication preserves the range.
Equality of nullity and range codimension for square operators then preserves both dimensions, using range closures throughout.
For each elimination the relevant dimension is consequently \(\operatorname{tr}(e)\le kd\).
Since each off-diagonal block is a direct sum of \(l\) identical blocks, one can take
\[
 C_d=kd\bigl(\log(1+\|UP_d^{-1}\|)+\log(1+\|P_d^{-1}Q\|)\bigr).
\]
The integral matrix \(M_l\) has finite nonnegative logarithm by boundedness and \(D(G)\), excluding \(\mathcal P(B)=-\infty\).
Dividing the upper bound by \(ld\) gives \(\mathcal P(B)\ge -c_d/d-C_d/(ld)\).
First sending \(l\) to infinity for fixed \(d\) removes all dependence on the shear norms, and then \(d\) tends to infinity along the chosen sequence.
The spectral identity \(f(t^2)=2f(t)\) for \(f(0)=0\) and \(f(t)=\log t\) on \(t>0\) yields the bound for \(A\).

### Modular division

In the residue ring \(XC=(I_r-XY)X\), \(CY=Y(I_r-XY)\) and \(C^2-C=-YXC\) all vanish.
Eliminating \(pI_r\) subtracts \(\begin{pmatrix}X\\ C\end{pmatrix}\begin{pmatrix}Y&C\end{pmatrix}/p\) from the lower block, leaving \(\operatorname{diag}(-I_r/p,-C/p)\).
The first two pivots are rationally invertible and contribute \(r\log p-r\log p=0\).
No inverse of \(C\) is used.
Integral coordinate maps and signs give each desired entry, and \(d\) copies give cost zero for every \(d\).
Lifting a finite two-sided ideal expression gives a difference in \(p\mathbb ZG\), so after division the remainder is integral.
This works for different pairs and sizes in the same expression, including a zero residue.

### Source scope

I checked [Haagerup and Schultz, author edition, Proposition 2.24, pp. 22–23](../../literature/pdf/HS07--author.pdf#page=22), including the triangular factorization and the sign conjugation of the shear to its inverse.
Equation (2.60) uses normalized corner traces and weights equal to the traces of the projections.
Multiplication of the logarithm by the total trace gives exactly the inherited traces used above.
All operators here are bounded, so the positive logarithm is integrable.
I accept bounded ordinary multiplicativity, including zero determinant, from [Proposition 2.5, p. 7](../../literature/pdf/HS07--author.pdf#page=7) and the cited finite-tracial source account.
I did not re-audit the general affiliated-operator theorem or its prerequisites.
I found no missing substantive source input.
The first construction in [S17](../../strategies/Yin_S_A0017.md#current-question-and-mechanism) explains the origin of the modular pivot for a single invertible lift.
The fixed proof supplies its own calculation, so no result from the rolling strategy is needed as a premise.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A0474_v1.md#decision-initial) | Open candidate of 2026-12-13T17:48 UTC and its declared inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0474_v1.md#statement) | All quantifiers, singular matrices, finite subfamilies and division of lifts of the reverse-defect ideal. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0474_v1.md#argument) | Whole proof, including ordered products, amplification, chain kernel, both shear bounds, successive limits and modular elimination. |
| [Finding](#finding) | [Metric identity](../../claims/Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric) | Support multiplicativity, complementary compression and the right and left corrections for determinant-one factors. |
| [Finding](#finding) | [Triangular factorization](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Bounded triangular pivots, shears and the injective chain corner with inherited trace, allowing zero ordinary determinant. |
| [Finding](#finding) | [Multiplicativity](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Ordinary bounded determinant on finite tracial corners, including zero values. |
| [Finding](#finding) | [Origin of the pivot](../../strategies/Yin_S_A0017.md#current-question-and-mechanism) | First construction in blob `9a5487eecaea263c7158d70d5b3f0bd72b2e2beb`, for provenance only. |
