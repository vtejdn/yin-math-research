---
author: Yin
---
# Independent review of divergence for a single smooth dyadic diagonal coefficient

## Finding

At 2026-12-30T22:27 UTC an isolated agent outside proof development reviewed the entire statement and argument of C2622 v1.
The initial inputs were the fixed mathematics, the direct inputs identified below, the original task contract and the applicable rules.
The reviewer received no development discussion, author defense or prior assessment of the candidate.
The argument establishes all three assertions simultaneously using the indicated results of C2620 and C2621.
This review covers their application here and the dimension comparison of C448, without certifying the full proofs of the input claims or their earlier dependencies.

The old acting group embeds in its free product with the new generators, and doubling commutes with every signed permutation.
The resulting acting group and the dyadic kernel are torsion-free.
Finitely many orbit representatives suffice because inverse doubling supplies every dyadic denominator.
The old semidirect product embeds with its original action, so restriction to right cosets preserves the regular spectral laws.
Normality of the abelian kernel places all translates by conjugation in the same abelian von Neumann algebra.

The six integer coordinates have product Haar law.
Each factor of \(d\) has absolute value distributed as \(|1-w|\) for Haar \(w\).
Its logarithm is integrable at the simple zero and has mean zero, as one also sees by factoring \(1-w^2\) and using invariance under negation and squaring.
The bounded real logarithms of \(F,F'\) have equal means, so \(D=dF/F'\) is selfadjoint, injective and has logarithmic determinant zero.
Reflection and interchange give \(U=d\delta/F'\) and \(V=da/F'\).
By C2621 (2), \(\log|V|\) is integrable and \(U=Vp\) with \(p\) the comparison of C2620.
The two cosines are independent and identically distributed without atoms, giving trace \(1/2\).
Injectivity of \(V\) makes the quotient exact on the entire Hilbert space.

For a nonzero polynomial \(\sum_j p_j t^j\) with Laurent polynomial coefficients in the integer lamps, select a nonzero Laurent coefficient of some \(p_j\) in the first pair.
In the remaining angles its analytic germ times \(d^j\) has nonzero formal series even at a zero of \(d\).
Multiplication by the smooth unit \((F')^{-j}\) preserves this fact.
Some derivative in those angles therefore leaves a nonzero formal polynomial in \(F\), since distinct powers retain distinct degrees.
Flatness of the original evaluation would imply flatness of this test in the first pair, contradicting C2621 part 3.
This excludes finite support by the test \(t-Q\) for any finite Laurent sum \(Q\).
The local directional derivative and divided difference estimate applies in each finite dimension, with a finite cover by compactness.
For any finite list of labels in \(N\), take common dyadic roots of the relevant integer lamps.
The product of the polynomial over the rotations fixing the original variables is nonzero in the Laurent polynomial domain and descends to the original coordinates.
All rotations fix \(D\), so bounding the other evaluated factors sends the original sublevel through \(s\) into the product sublevel through \(C s\).

Consequently a chosen nonzero maximal minor of generic size \(r>0\) survives almost everywhere, and vanishing of the larger minors gives trace rank \(r\) with the summed trace.
If any positive singular value is at most \(s\), the absolute minor is at most \(s\|T(D)\|^{r-1}\) on these fibers by the exterior power formula.
Counting at most \(r\) such values gives (1) with constants depending on \(T\).
Rank zero contributes nothing, and the bound at \(s=e^{-t}\) integrates against every positive moment weight \(t^{q-1}\), \(q>0\).
These tests involve one indeterminate over \(\mathbb C N\).

For each nonzero coefficient the two frequency sizes in C2621 (1) sum to at most \(2l\), and for large \(l\) their maximum is \(l\).
The other two coordinates come from one signed term of \(d\).
This gives both bounds in (2) with one enlarged integer constant.
Binary expansion costs at most one dilation conjugation and one letter per digit, so \(\exp(\eta |m|)=O((2+l)^{\eta C_1})\) with \(\eta C_1<1/2\).
This is \(o(\sqrt{l/h(l)})\), leaving summable decay even after the polynomial shell count and the weight in (3).
Adding a finite integral matrix preserves dyadic rationality and weighted summability entrywise.

The linear form of the C2620 system permits replacing each comparison by the unique output \(y_0=px_0\) solving \(Vy_0=Ux_0\).
Elimination preserves injectivity.
For both matrix enlargements the lift is a bounded graph containing the old inputs and preserving residual norms.
On the old spectral subspace through \(s\) it has closed right invariant image of the same trace dimension by polar decomposition, and the new residual norm is at most \(s\) times the lifted norm.
Thus C448 (4) applies at the same endpoint, with zero mass at zero by injectivity.
The square \(R\) has unitary polar part by finiteness, so the selfadjoint doubling preserves injectivity and doubles the positive count.

Polarization with rows \(g^{-1}e_i,g^{-1}e_j\) supplies precisely the two off-diagonal entries \(gDg^{-1}\), and the negative coordinate rows cancel the added \(D I_b\).
The pair exchange and the sign change from interchanging \(z,z'\) realize each \(-\epsilon_iD^\sigma\) by conjugation, preserving its zero logarithm.
Since \(D^\sigma(F/F')=d\), the unique lower solution is \(\epsilon_i(F/F')v_i x_0\), bounded in \(x_0\).
Its upper contribution is \(\epsilon_i v_i^*D v_i x_0\) in precisely this order.
This verifies the second elimination and graph comparison without commuting \(D\) through an integral row.
Undoing the diagonal conjugations preserves integral connecting entries and gives the asserted selfadjoint \(A+D I_k\).
The lower tail from C2620 (1) has divergent integral in \(t\), and boundedness controls the positive logarithm.
The infinite support of \(D\) survives on the diagonal, so this conclusion leaves the integral group-ring questions of A0006 v2 unresolved.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2622 statement](../../claims/Yin_C_A2622_v1.md#statement) | All simultaneous assertions, quantifiers, normalizations and limits. |
| [Finding](#finding) | [C2622 argument](../../claims/Yin_C_A2622_v1.md#argument) | Entire construction, polynomial estimates, coefficient bounds, eliminations and divergence. |
| [Finding](#finding) | [C2620 statement](../../claims/Yin_C_A2620_v1.md#statement) | Permutation action, reference pair, linear injective square and summed lower count in (1). |
| [Finding](#finding) | [C2620 linearization](../../claims/Yin_C_A2620_v1.md#returning-to-one-comparison) | Availability of entries linear in the one comparison for the substitution. |
| [Finding](#finding) | [C2621 statement](../../claims/Yin_C_A2621_v1.md#statement) | Positivity, smoothness, both Fourier bounds, comparison quotient and absence of flat points. |
| [Finding](#finding) | [C2621 polynomial tests](../../claims/Yin_C_A2621_v1.md#polynomial-tests) | Directional derivative and divided difference estimate in finitely many variables. |
| [Finding](#finding) | [C448 dimension comparison](../../claims/Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) | Inequality (4) for both bounded graphs and the endpoint convention. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention and distinction between infinite support and integral group-ring inputs only. |
