---
author: Yin
---

# Review of uniform finiteness for balanced products of projected relations

## Finding

At 2026-12-29T07:23 UTC I independently reviewed for Yin the entire [initial proposal of C2282 v1](../../claims/Yin_C_A2282_v1.md#decision-initial).
I was a separate agent outside proof development, with the fixed proposal, the indicated dependency texts, the review instructions and the applicable rules.
I received no earlier findings, development discussion or author defense.
I found the argument sufficient for the full statement, including the uniform positive tolerance and the group consequences.
This review checks the use of each declared input at its stated scope and does not re-audit the underlying sources or decide Task completion.

### The polynomial column argument

Over the regular ring the kernel of addition on two finitely generated submodules is a summand of their direct sum because the image is finitely generated projective.
Thus their intersection is finitely generated and the dimension identity used in (4) applies.
For fixed \(J\subseteq B\) of finite type, taking the supremum over \(I\subseteq A\cap V_m\) bounds \(d(J)-d(J\cap A)\) by the difference of the two section dimensions once \(V_m\) contains \(J\).
Approximating \(B\cap V_m\) from inside gives the reverse bound after passage to the limit.
This also works if \(c(A)\) is infinite, so invariance of the right side under isomorphisms of pairs really does imply finiteness for the restricted image.
The same intersection identity bounds the codimension of an intersection by the sum of the two codimensions.
Consequently one can restrict both maps at every composition, and the changes in the two codimensions cancel.

The rank difference for an augmented system measures the selector on the original kernel, so forgotten witnesses do not contribute to the difference.
For degree below \(m\), evaluation on \(m+l_0\) points is injective on the outputs, whereas evaluation on \(m\) points allows arbitrary input values including all witness coordinates.
The resulting lower bound for each image is \(mp^+-(m+l_0)p=mq-l_0p\).
Pointwise injectivity away from the exceptional set proves injectivity for polynomial pairs even when witnesses are nonunique.
Reversal negates the codimension difference and coefficient automorphisms preserve it.
The balanced product therefore has value zero on its restricted domain, incompatible with the value \(q\) of the restricted shift.

### Specialization and uniformity

The composed relation can be retained using separate witnesses and matching intermediate coordinates, so all ranks in (2) are polynomial matrix tests, including the last selector with coefficient \(-\lambda\).
Minimality of the closed set containing infinitely many chosen points forces only finitely many of them in each proper closed sublevel.
This gives simultaneous convergence to the individual suprema even for differences of ranks.
At zero error faithfulness on the split kernels and complements makes both projections bijective.
The countable field needs only the defining equations of the variety and exceptional sets.
Injectivity of each specialized field embedding avoids every exceptional set, and the common scalar basis change splits witnesses as well as both external columns.
The multiplier remains \(tI_{nD}\), so the shift obstruction applies.

For fixed shapes the quotient by vanishing rank carries all the same finite rank tests by entrywise bounds and ultralimits.
Coordinatewise inner inverses give regularity, and the automorphisms and their inverses preserve the ideal.
Distinct choices at any two fixed positions in the growing lists have scalar difference of rank one eventually.
The resulting infinitely many distinct exact multipliers therefore lie in the same central uncountable algebraically closed field for a single set of systems.
This establishes the uniform quantifiers with the prescribed trace normalization.

### Expressions and group consequences

The two support equations for a relative inverse in C837 operate on affiliated columns, so the graph construction also permits fixed unbounded inputs.
For a singular approximation \(B\), reversal of its graph still yields all pairs \((Bu,HBH^{-1}u)\) in the word.
The graph defects cost at most \(2\delta\), and subtracting the identity for the comparison unit costs at most another \(2\delta\).
The multipliers for \(P,Q\) are respectively \(e^{-cb},e^{ca}\), independent of the nonzero scalar multiple.
Finiteness bounds each integer separately.

For group labels the rank invariance applies to the enlarged polynomial system with conjugate slots independent.
This avoids requiring a field automorphism to commute with complex conjugation.
The finite invariant set contains every conjugate and cannot contain a transcendental orbit.
At zero error the noninteger-rank case gives the stronger tail in C1114.
In the integer-rank case each nonzero scalar in the regular closure has rank one by the projected graph formula.
Eliminating over this division ring preserves the ranks of the selector augmentations after extension, so the recovered invertible transfers have exactly the given graphs.
The internal linear systems for ordinary inverses are square with unique solutions at the chosen specialization.
Fullness of the transfers then gives fullness of the whole blocks, as required by C2222 for the integral tail.
This use of the tail implication requires exact equality and supplies no torsion-free example.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2282_v1.md#statement) | All quantifiers, fixed data, expression consequences, degree bound and exact integral implication. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2282_v1.md#argument) | Entire proof from finite codimensions through the two group cases. |
| [Finding](#finding) | [C982](../../claims/Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Rank differences for selectors on kernels and images with witnesses. |
| [Finding](#finding) | [C1022](../../claims/Yin_C_A1022_v1.md#decision-reviewed-generic-center) | Closed rank sublevels over the central field, also in the quotient ring. |
| [Finding](#finding) | [C972](../../claims/Yin_C_A0972_v1.md#decision-reviewed-pointwise-uniformity) | Finite section comparison, with the interpolation bounds checked directly. |
| [Finding](#finding) | [C2222](../../claims/Yin_C_A2222_v1.md#decision-reviewed-balanced-products) | Scalar specialization, composition of full systems and exact torsion-free tail implication. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Affiliated graph equations, relative inverses and generation of the regular closure. |
| [Finding](#finding) | [C1025](../../claims/Yin_C_A1025_v1.md#decision-reviewed-single-group-field) | Coefficient automorphisms preserving all group matrix ranks. |
| [Finding](#finding) | [C1114](../../claims/Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Torsion-free matrix tail under failure of integer rank. |
