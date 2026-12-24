---
author: Yin
---
# Matrix rational substitution and the joint projections of scalar outputs

## Finding

At 2026-12-24T00:14 UTC an isolated agent for Yin independently checked the full [C1511 proposal](../../claims/Yin_C_A1511_v1.md#decision-initial) of 2026-12-24T00:12 UTC.
The reviewer had no part in developing the proof and received the proposal and its mathematical inputs without development discussions, defenses or prior findings on this proposal.
The argument establishes (1)–(3), the inverse test and the claimed limitation on (2), given the [statement of C1510](../../claims/Yin_C_A1510_v1.md#statement).
That statement was supplied as a premise at its initial decision.
Its proof and the resolution of that open dependency lie outside this finding.

### Substitution and inverse tests

Modulo \(\mathcal I\), each \(Q_i\) is the difference of a commuting input and a central element.
Consequently the \(Q_i\) commute there with one another and with all inputs, including the diagonal functions.
The commutant of the images of the \(Q_i\) in the quotient pulls back to \(\mathcal B\), so \(\mathcal I\subseteq\mathcal B\) and those images are central in \(\mathcal B/\mathcal I\).
This proves the two-sided ideal assertion.
C1508 gives triangular inverse closure at every matrix size, after which commutation in the quotient passes to inverses.
In a matrix difference over \(\mathcal J\) only finitely many indices occur.
Removing the term over \(\mathcal I\) by C1508 (2) leaves terms \(Q_i I_d Z_i\) with both \(Z_i\) and each remaining sum over \(\mathcal B\).
Thus both commutators required in C1508 (3) vanish modulo the amplified ideal at every removal.
Under normalized trace \(Q_i I_d\) has Brown probability \(\delta_0\).
Returning to summed trace multiplies both measures and both full logarithms by \(d\).

For diagonal coefficients, the joint spectral law gives the integral of the sum of the singular logarithms after any scalar shift, including \(-\infty\) at singularities.
The positive logarithm of the matrix norm is bounded by a dimension constant plus the sum of the positive logarithms of the entries.
This controls the positive logarithmic moments of the eigenvalues and the positive part of the shifted potential locally in the shift.
The negative part for each root has planar integral bounded by \(\int_{|w|<1}-\log|w|\,d^2w\), uniformly in the root.
The Laplacian therefore gives the integrated eigenvalue measure with multiplicity.
Equality of Brown measures also gives equality of the potentials at zero by HS07.

The full logarithm is finite exactly for units of the logarithmic ring.
On the diagonal a positive-measure singular set gives a kernel projection of positive trace.
Otherwise the fiberwise inverse is the unique affiliated inverse, and membership in the logarithmic ring is equivalent to membership for each entry.
This includes failure by a divergent negative logarithm even with trivial kernel.
At each successful inversion the difference of the inverses is a product of the original difference with inverse factors, up to sign.
Together with rectangular multiplication and block extraction this preserves congruence up to the first failed inversion.

### Singular logarithms and the example

Zero padding preserves the positive singular values with their summed trace.
The adjoint polar isometry of the padded scalar matrix extends from the final support to a unitary because the two complementary dimensions agree.
The specified choice of successive nonzero projected vectors is Borel on each rank stratum, including rank zero.
Its entries thus supply allowed diagonal coefficients, without taking any adjoint of an operator input.
Left multiplication by the chosen unitary preserves the operator absolute value and turns the scalar matrix into its absolute value.
Equation (1) and C1505 (6) at exponent one give the asserted inequality for each \(t>0\).

After division by \(\log(1/t)\), the bound \(1+\log^+u\) is integrable on both finite singular laws for \(t<e^{-1}\).
The limit counts precisely the positive supports.
Equal ranks allow the same subtraction on both sides, leaving \(\max(\log u,\log t)\) on \(u>0\) and zero at \(u=0\).
Monotone convergence on the negative parts permits either omitted-zero integral to diverge downward.
In the example the triangular diagonal gives Brown probability \(\delta_0\), while the absolute value has diagonal \(0,e^{-1/u}\).
The ranks are \(1/2\) and zero, and the proposed unconditional inequality would require \(-\tfrac12\int_0^1du/u\ge0\).

### Scalar outputs

Intertwining by a repeated affiliated operator passes through each rectangular product and square inverse.
Applying this first to the inputs and then to the outputs proves mutual commutation.
For \(p=P(A)\) an invertible matrix preserving the repeated range module of \(p\) maps it onto itself by equality of the support traces and faithfulness.
Compression therefore respects products and gives the compressed logarithmic inverse at every step.
There are no extra diagonal coefficients to transport to the compressed flags.
Using C1510 in the normalized nonzero corner and restoring its trace gives \((s_j)_*(\nu|_A)\) by (1).
For \(A=s_j^{-1}(B)\) this is the restriction to \(B\), and triangular additivity gives the other restriction, including the trivial endpoint corners.
C1505 thus identifies each coordinate projection.

In (3) one can take Borel representatives by assigning constants on the common Borel null set of failures.
Arbitrary values there are understood modulo null sets, since \(P\) agrees on Borel sets equal almost everywhere by the meet identity, equality of traces and faithfulness.
This also gives the unique interpretation on the completion if a chosen representative is non-Borel.
The two projection assignments agree on coordinate cylinders and preserve countable meets and joins.
Cylinders include their complements, so closure under countable intersections and unions generates the product Borel sets by De Morgan's laws.
This gives agreement everywhere without assuming orthogonal complements or prior membership of the pullback in \(W^*(S)\).
Taking traces gives the joint probability.

### Source scope

The cited source units supply the needed identifications and applicability checks.
HS07 Lemma 2.3 and Propositions 2.5–2.6 apply to the logarithmic ring in finite amplifications.
Theorem 2.7 and Proposition 2.24 give the potential and the invariant-corner decomposition with the stated trace weights.
CDSZ20 Theorem 11.2 supplies the comparison for bounded commuting tuples and scalar functions holomorphic near the character spectrum.
The argument uses no extension of that comparison to the present matrix expressions.
I found no missing source input at this scope and did not re-audit the original source proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1511 statement](../../claims/Yin_C_A1511_v1.md#statement) | All admissible inputs, successive inverse tests, (1)–(3) and necessity of the rank proviso for the general bound. |
| [Finding](#finding) | [C1511 argument](../../claims/Yin_C_A1511_v1.md#argument) | Whole proof including the matrix ideal, logarithmic potentials, polar factors, limiting comparisons, example and joint projection formula. |
| [Finding](#finding) | [C1508](../../claims/Yin_C_A1508_v1.md#decision-reviewed-triangular-ideal) | Inverse closure, diagonal centrality, amplified ideal and (2)–(3) for removal of terms. |
| [Finding](#finding) | [C1510](../../claims/Yin_C_A1510_v1.md#decision-initial) | Statement only as premise for the common flags, diagonal law, remainders, restrictions and joint projection identities. |
| [Finding](#finding) | [C1505](../../claims/Yin_C_A1505_v1.md#decision-reviewed-inverse-gram) | Equation (6) at exponent one and uniqueness of the single-operator splitting. |
| [Finding](#finding) | [HS07 U001](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Matrix membership and full logarithm criterion for inversion. |
| [Finding](#finding) | [HS07 U002](../literature/HS07/Yin_U002.md#hs07-u002) | Pointwise Brown potentials, summed traces and additivity on invariant corners. |
| [Finding](#finding) | [CDSZ20 U001](../literature/CDSZ20/Yin_U001.md#cdsz20-u001) | Scope of the bounded scalar holomorphic comparison only. |
