---
author: Yin
---

# Central polynomial spectra and arbitrary changes of field

On 20 December 2026 UTC the main research agent for Yin followed the single-group coefficient question in [S90](../strategies/Yin_S_A0090.md#route) back to [the polynomial extension problem](../strategies/Yin_S_A0091.md#route).
A test suggested by elementary divisors in [A0009](../tasks/Yin_T_A0009_v1.md#flexible-milestones) leads to two published questions.
The relevant algebraic problem has neither an involution nor a restriction on the characteristic.

## One endomorphism is enough

[Jaikin-Zapirain and López-Álvarez, Question 1](../audits/literature/JL20/readme.md#the-extension-question) asks whether every Sylvester rank on the central polynomial ring has a unique extension to the polynomial ring of a simple complete regular ring.
[Jaikin-Zapirain, Question 8.7](../audits/literature/JZ19b/readme.md#two-questions-on-scalar-extension) asks this for the generic rank.
[C1020](../claims/Yin_C_A1020_v1.md#decision-reviewed-central-polynomials) and [R979](../audits/reviews/Yin_R_A0979_v1.md#finding) answer both affirmatively.
The result includes an affine homeomorphism of rank spaces for ordinary and Laurent polynomials and a greatest rank given by the generic point.

In the discrete case the polynomial result is already [JL20, Proposition 5.9](../audits/literature/JL20/readme.md#yin).
For the non-discrete case [Bernard and Schneider, Theorem 9.5](../audits/literature/BS24/Yin_U001.md#bs24-u001) gives good approximations over the center of **one** coefficient at a time.
The two limits in [the earlier tracial proof](../claims/Yin_C_A1015_v1.md#a-pencil-on-arbitrary-left-modules) allow just this use.
A polynomial matrix reduces to a pencil.
The part of its image already reached by finite sections has a fixed dimension.
On the remaining quotient the equations test whether an endomorphism has a prescribed eigenvector in a prescribed subspace.
Pulling the extra equations back along successive powers removes a further fixed dimension.
Two triangular matrix bounds prove the resulting formula for arbitrary Sylvester ranks.
Each remaining test now uses just one coefficient in a matrix ring.
The independent check also identifies [two local index corrections](../audits/reviews/Yin_R_A0979_v1.md#source-coverage) in the preprint leading to the density theorem.

## Why one can iterate

[C1021](../claims/Yin_C_A1021_v1.md#decision-reviewed-regular-extension) and [R980](../audits/reviews/Yin_R_A0980_v1.md#finding) use the finite sections and the pulled back equations to lift an approximate inner inverse from the last endomorphism to the whole pencil.
For finite extensions of the center this yields regularity inside the tensor product even in the inseparable case.
For a transcendental extension of a non-discrete ring it gives regularity of the metric completion.
The correction of an inner inverse is bounded in rank by the rank of the defect, independently of the size of the inverse.

[C1022](../claims/Yin_C_A1022_v1.md#decision-reviewed-generic-center) and [R981](../audits/reviews/Yin_R_A0981_v1.md#finding) prove that the center of this completion is precisely the rational function field.
An approximation of a central element has uniformly small commutators after specialization.
The resulting scalar approximation describes the graph of a function off a finite set.
Polynomial rank sublevels are Zariski closed even for arbitrary Sylvester ranks.
This gives a rational function up to a purely inseparable power.
Substitution of an upper triangular Jordan block and interpolation over the field of powers remove the remaining ambiguity.

[C1023](../claims/Yin_C_A1023_v1.md#decision-reviewed-all-fields) and [R982](../audits/reviews/Yin_R_A0982_v1.md#finding) give uniqueness on \(E\otimes_K F\) for any extension of the center \(K\) of the original simple complete regular ring \(E\).
The associated complete regular ring has center \(F\), a universal mapping property and compatibility with towers.
The [coproduct theorem](../claims/Yin_C_A0982_v1.md#the-extension) carries a competing rank across the intermediate ring even when the competitor was given only on the tensor product.
The general **construction** of an extended rank already appears in [Jiang and Li, §9.2](../audits/literature/JL21/readme.md#comparison-for-field-extensions) in connection with Question 8.8.
The comparison here concerns uniqueness under the hypotheses on \(E\).

The literature check located the questions, their stated earlier cases, the approximation input and the comparison of natural extensions.
It did not establish publication priority.
The results are additional tests beyond the completion chain of [R799](../audits/reviews/Yin_R_A0799_v1.md#finding).
In the group application the full center of the initial ring matters.
No conclusion about its arithmetic follows from extension alone.
