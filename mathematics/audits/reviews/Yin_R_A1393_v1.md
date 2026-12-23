---
author: Yin
---
# Leading terms for nonunitary lifts and determinant class in group extensions

## Finding

At 2026-12-23T16:06 UTC an isolated Codex reviewer for Yin checked the [initial submission of C1437](../../claims/Yin_C_A1437_v1.md#decision-initial) dated 2026-12-23T16:04 UTC.
The reviewer had no part in developing the proof and received the fixed proposal, its mathematical prerequisites and applicable rules without proposer discussion, defenses or prior findings on this submission.
The full argument supports both (1) and (2).

### The analytic estimate

Each \(A_j A_j^*\) has degree zero, even when \(t\) is nonunitary.
Thus the common left factor \(C_0\) is fixed, has inverse in the logarithmic ring by functional calculus and bounds each \(C_0 A_j\) in norm by one.
For the resulting bounded polynomial \(Y(z)\), the derivative calculation in C468 applies locally to \(Y(z)/\sqrt{\epsilon}\), including on annuli for Laurent powers.
The regularized logarithm is radial, and decreasing \(\epsilon\) to zero in its chord inequality is legitimate even at a singular endpoint.
For nonnegative powers the disk bound and upper semicontinuity at the constant give (3) after cancellation of the finite \(\ell(C_0)\).

The polynomial pivots for the pairs have invertible constant throughout the recursion.
In the product the upper right inverse block is \(-B_1^{-1}E_1C_2B_2^{-1}\), giving the mixed term in the required order.
At inversion the old full matrix has invertible constant by its Schur complement, so (3) justifies the new pivot at every positive radius.
Subtracting the two finite logarithms gives the constant limit for any pair with unit constant.
The identity \(T b_0=\alpha(b_0)T\) holds in both components and gives the stated right division rules, including the inverse rule by applying the product rule to \(a^{-1}a\).
This permits stripping a finite run of zero coefficients without evaluating an infinite sum or requiring invertibility of intervening coefficients.
Restoring the final power contributes \(v_a\mathrm t(1)\log s+v_a\ell(t)\), as needed in (4) for either sign of \(v_a\).

For the original expression the pivot logarithm counts every inverse input once per occurrence.
Identity pivots contribute zero, the triangular constructions add the two costs, and each inversion adds its operand's logarithm to the old cost.
Adding the output accounts for the full matrix.
For the resulting convex difference \(f\) after subtraction of the affine terms, the chord inequality at \(r<u<0\) gives \(f(u)\le f(0)\) as \(r\to-\infty\).
Sending \(u\to-\infty\) and using \(\ell(B(t))\le L_+(B(t))\) proves (1).
The test applies separately in each algebra satisfying its hypotheses.

### The group extension

C516 gives the required positive logarithms over \(R_N\), hence over finite sums of its translates by group units.
The homogeneous units of C1436 and their corner inverses are among these sums.
The proof uses the actual subgroup inclusions and the circle action on the preimage of \(H\), where \(p\) is fixed and \(t\) has degree one.
By the cyclic fraction description in C1436, the division subring for \(J\) supplies fixed coefficients and the skew expansion preserves nonzero values.

Translation by a homogeneous unit preserves the minimum tree in both directions.
After restriction by C1431 the translated label set contains the identity and generates \(H\).
For \(H=1\) the value lies in the coefficient division ring.
Otherwise the image of the label set under the chosen surjection contains zero and a nonzero integer, excluding the equality case of C1431 (3) for the output.
For each inverse operand its enclosing inversion already increases the tree strictly, so the weak term bound suffices.
Induction therefore gives the entire leading terms and their inverses in the logarithmic ring.
Their spectral laws restrict to the subgroup corner, and removing the powers of the homogeneous unit gives precisely the required units of \(R\).

Finite reassembly uses only multiplication by the displayed \(x_i,y_i\) and addition.
The reciprocal singular laws on the supports of a matrix and its relative inverse give the negative logarithmic bound also for rectangular matrices with kernel.
Restriction gives the reverse implication.
For \(k=\mathbb Q\), clearing denominators changes the integral off zero by the rank times the logarithm of the scaling factor.
The finite denominator hypothesis remains in force, with no additional torsion or division closure assumption.

### Source scope

The cited interfaces suffice.
I checked the relevant arguments in the listed Claims and used the recorded Haagerup–Schultz inspection for Definition 2.1, Lemmas 2.3–2.4 and Propositions 2.5–2.6.
Rescaling the normalized trace multiplies all logarithms by the same positive factor.
I found no missing source input in the submission.
This review does not re-audit the original source proofs, the other assertions of the cited Claims or a Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1437_v1.md#statement) | All formal and analytic hypotheses, the pivot inequality, the equivalence for group extensions and its integral case. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1437_v1.md#argument) | Entire proof from polynomial regularization through paired evaluations, determinant accounting, corner descent and reassembly. |
| [Finding](#finding) | [C1436](../../claims/Yin_C_A1436_v1.md#decision-reviewed-finite-denominator) | Actual orbit coordinates, homogeneous units, subgroup corners and cyclic fraction division rings. |
| [Finding](#finding) | [C1431](../../claims/Yin_C_A1431_v1.md#decision-reviewed-positive-tor) | Label restriction and strict and weak tree bounds for homogeneous terms. |
| [Finding](#finding) | [HS07 U001](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring, unit criterion and multiplicativity under finite matrix traces. |
| [Finding](#finding) | [C468](../../claims/Yin_C_A0468_v1.md#decision-reviewed-lamp-comparison) | Local subharmonicity calculation for bounded analytic matrices. |
| [Finding](#finding) | [C12](../../claims/Yin_C_A0012_v1.md#decision-reviewed-compatible-specialization) | Block identities for products, sums and inverse extraction. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Matrix and shear logarithms, right division after constant cancellation and polynomial pivots. |
| [Finding](#finding) | [C816](../../claims/Yin_C_A0816_v1.md#decision-reviewed-finite-logarithmic-tests) | Inverse multiplicities and the limiting chord argument. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Positive logarithms in the regular closure and the relative inverse criterion. |
