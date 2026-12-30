---
author: Yin
---
# The two evaluations of the circuit with combined shifts

## Finding

At 2026-12-30T15:57 UTC an isolated agent for Yin independently checked the entire statement and argument of C2570 v1, including the final generalization.
The reviewer had no part in developing the proof and received the fixed mathematical text, the original task contract, the indicated mathematical inputs and applicable rules without prior review findings or development discussions.
The argument establishes (1), the assertions about both linear systems and the claimed obstruction to transfer.
It gives no decision on the torsion-free lower bounds in A0006 v2.

### The circuit and the group

In C1108 (13) the image of the column with bottom coordinate \(I\) under \(D_0K\) has norm at most \(2D_0\,2^{N_{\rm line}}/Q\).
Here \(\log_2 Q\ge j\lfloor P/j\rfloor\), \(N_{\rm line}=o(P)\) and the multiplier \(D_0\) is polynomially bounded.
This gives C1114's depth \(2^{-P/4}\) on \(n\) units of dimension in summed trace.
The weaker power saving in C2570 absorbs the absolute cost constant along the specified multiples of \(2000\).
The acyclic copy equations lift this space with a contractive coordinate inverse, preserve injectivity and allow identity padding to \(D\le 2N\).
The five matchings, the \(2d-1\) routing layers and the two list constructions therefore apply to the same padded matrix.

The two centered symmetries at an address have alternating moments zero by the free product trace.
Thus the product is Haar and \(|B|\) has the sine law of C491, giving the affiliated inverse and a simultaneous cutoff of trace at least \(15/16\).
The first lists use group elements centralizing the fixed address group and \(z\), and the second lists need fix no subgroup.
Projection to the new free factor detects each free list basis even with its data multipliers.
Normal form therefore preserves the required embeddings and torsion-freeness.
The constructions use only finitely many generators for each \(P\).

The three cyclic amalgamations are along infinite cyclic subgroups, and the prescribed permutations satisfy all three identifications.
Cyclic reduction excludes new torsion at each step.
The Promislow relations kill \(4x,4y\) in additive abelianization, so the three generating shifts there have orders dividing \(4h,4m,4T\), respectively.
The subgroups used separately for the two marker heights still have infinite cyclic quotients by the lamp and data factors.

### Markers, kernel and small singular values

Moving the shifts left in the \(l\)-th summand of \(W_0\) imposes the first return after \(l\) steps and the \(l\) second-site tests starting at column zero.
The shifted final event has its first positive return at \(l\) in the opposite direction, including the return at \(h\) when no intermediate marker occurs.
Orthogonality on both sides gives the global projection \(p_1=\sum_l F_l\).
Consequently the four pivots \(U_j,J_j\) have constant coefficient one for the respective cyclic heights, even away from the selected events.

For \(k>1\) marks in a period \(b\), a vector satisfying the return test on the marked space would be fixed by \(V^{b(1-k)}\), impossible in the regular representation.
The second test pair reduces \(\Pi_0\) since \(V_1\) fixes the first sites.
With \(\delta=2^{-h}\) the joint event has trace \(\delta^2(1-\delta)^{m-1}\ge 1/(32m^2)\).
On the sector in \(\Pi_0\) with one marked row, the initial and final supports of \(W_1\) lie at row zero.
Its surviving term has successive conjugates of \(C_1\) in descending order from \(m-1\) to zero, with total shift zero.
These give distinct words for the time strings.
All read labels and their adjoints thus restrict correctly on \(\Pi_1\), which \(S\) preserves.

The tests force every kernel coordinate into that event.
The short orbits give the identity, and on full orbits the last-position cut makes the lower propagation nilpotent.
The returning product cancels the time shifts and gives C1114 (3), injective by the full address similarity, the padded input and the infinite order of \(z\).
The stack, its Gram matrix and the linear system are therefore injective.

The starting strings have trace at least \(c_0/T\) independently of the markers and data.
Each address on the cutoff has trace at least \(15/(16D)\).
The lower solve preserves dimension and the stack norm on the resulting graph is at most \((16d)^d2^{-P/4}\) relative to input norm.
This is a form bound for the Gram matrix at the squared threshold.
Projection onto its lower spectral space is injective there by strict inequality on the complementary space.
Intersecting that spectral space with increasing cutoffs of the auxiliary solve costs vanishing trace, and the bounded graph lifts give the same count for the whole system.
Since \(d\log(2d)=o(P)\) and \(Tm^2\) is at most polynomial in \(1+\log P\), the stated constants can be chosen uniformly.

### The average and the constant coefficient

Each bit has its own equation, so the shared circle is integrated only in single weighted entries.
The estimate \(|g|\le |1-\eta v|\) bounds these entries, and the two geometric expansions give both bit means after weighting, up to the null set \(g=0\).
The row multiplier is an injective contraction with logarithm \(-\log 2\) per weighted row.
Thus \(EX\) retains the lower count, and its negative logarithmic part grows at least as \(c^2P^{9\cdot10^{-10}}(1+\log P)^{-C}\) while its positive part stays bounded.

Rewriting the adjoint resolvent before linearization gives polynomial pivots with logarithms in \([0,\log 2]\) and constant pivots with logarithms \(0\) or \(-\log 2\).
The latter values follow from \(\eta=|1+u|^2/2\) and the circle mean for \(1+u\).
At zero the two resolvent terms specialize to one and zero, so \(f=0,\ f'=1/2\).
This preserves adjunction of the substituted bit values in the Gram formula.
The address pivot becomes \(-1/2\), and \(U_0,U_1,J_0,J_1,z-1\) and their adjoints cost zero by the stated infinite orders or identity values.

The vanished read labels leave the selectors \((1-z)^{-1}\).
In the embedded product with \(z,S\), each surviving \(h_z\) cancels against its selector to give \(-1/2\).
The other selector terms vanish at \(z^{-1}=0\).
C1906's two height comparisons apply because the remaining instruction constants have zero \(S\)-height and all selector inversions cost zero.
The tests increase the Gram form, with both \(1-p_j\) blocks even equal to the identity here.
Inverse accounting hence bounds the specialized system below uniformly.

C513 (2) now applies to the full polynomial matrix since its constant matrix is a logarithmic unit.
Subtracting the uniformly bounded auxiliary logarithm gives the asserted lower bound and injectivity of \(X\).
The same deduction proves the final conditional assertion for other polynomial realizations under its stated bounds.
The fixed formula and individual labels for long powers bound the order and total coefficient sum after clearing denominators, which adds only the order times the logarithm of the denominator.
Thus the divergent averaged loss cannot give the proposed uniform-bound counterexample by this comparison.

**Source scope.**
The fixed inputs identify the results needed at the indicated interfaces, including the Promislow presentation, normal forms and logarithmic ring facts.
I found no missing source for a substantive step in C2570.
I used these inputs at their stated scopes without reauditing the earlier circuit construction or the underlying external literature.
C1079 concerns finite lamps and a kernel projection and serves only as a comparison.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2570 statement](../../claims/Yin_C_A2570_v1.md#statement) | All quantifiers, estimates, bit specialization, shift group, integral realization and transfer consequence. |
| [Finding](#finding) | [C2570 argument](../../claims/Yin_C_A2570_v1.md#argument) | Whole proof, including the unbounded graph comparison, both evaluations and the final conditional extension. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention and comparison with the lower-bound questions only. |
| [Finding](#finding) | [C1108](../../claims/Yin_C_A1108_v1.md#statement) | Torsion-free input, size and gate bounds. |
| [Finding](#finding) | [C1108 (13)](../../claims/Yin_C_A1108_v1.md#the-integral-matrix-to-be-computed) | Schur output used for the small space. |
| [Finding](#finding) | [C1108 repetitions](../../claims/Yin_C_A1108_v1.md#cost-logarithmic-integral-and-consequences) | Multipliers and dimension after repetitions. |
| [Finding](#finding) | [C1114 input](../../claims/Yin_C_A1114_v1.md#effective-small-spaces) | Parameters, depth, dimension and permitted exponents. |
| [Finding](#finding) | [C1114 template](../../claims/Yin_C_A1114_v1.md#an-injective-template) | Short orbits, Schur complement, tests and graph estimate. |
| [Finding](#finding) | [C482 reduction](../../claims/Yin_C_A0482_v1.md#reduction-to-three-terms-in-each-row-and-column) | Copy equations, padding and five matchings. |
| [Finding](#finding) | [C482 lists](../../claims/Yin_C_A0482_v1.md#reading-a-list-of-group-elements-by-binary-addresses) | Free bases and fixed subgroup. |
| [Finding](#finding) | [C482 routing](../../claims/Yin_C_A0482_v1.md#permutations-and-the-number-of-steps) | Number and form of permutation layers. |
| [Finding](#finding) | [C491 addresses](../../claims/Yin_C_A0491_v1.md#a-bit-and-its-two-directions) | Free symmetries, similarity and cutoff. |
| [Finding](#finding) | [C491 instructions](../../claims/Yin_C_A0491_v1.md#a-sequence-of-instructions) | Data group, lists, register products and costs. |
| [Finding](#finding) | [C491 times](../../claims/Yin_C_A0491_v1.md#recording-the-times-by-permutations-of-independent-bits) | Full periods, probability and site count. |
| [Finding](#finding) | [C491 markers](../../claims/Yin_C_A0491_v1.md#reading-the-addresses-with-two-additional-cyclic-shifts) | Probability and word order after combining shifts. |
| [Finding](#finding) | [C491 formulas](../../claims/Yin_C_A0491_v1.md#an-operator-with-fixed-formulas) | Second list and time products on the selected event. |
| [Finding](#finding) | [C491 comparison](../../claims/Yin_C_A0491_v1.md#comparison-of-the-positive-singular-values) | Cutoff estimates and affiliated graph lift. |
| [Finding](#finding) | [C735](../../claims/Yin_C_A0735_v1.md#one-position-per-period) | First-return identity (4)–(5) on both marker spaces. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Ring, units, multiplicativity and cyclic constant coefficients. |
| [Finding](#finding) | [C448](../../claims/Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) | Variational comparison in summed trace. |
| [Finding](#finding) | [C118](../../claims/Yin_C_A0118_v1.md#a-double-over-an-infinite-cyclic-subgroup) | Promislow vertex group and its abelianization. |
| [Finding](#finding) | [C377 v3](../../claims/Yin_C_A0377_v3.md#normal-form-source) | Amalgam and HNN normal forms. |
| [Finding](#finding) | [C347 v3](../../claims/Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | Algebraic auxiliary construction and bounded graph cuts. |
| [Finding](#finding) | [C1906 v2 formulas](../../claims/Yin_C_A1906_v2.md#the-formulas) | Expressions (2)–(7) with the specified replacements and all tests. |
| [Finding](#finding) | [C1906 v2 inverses](../../claims/Yin_C_A1906_v2.md#tracking-the-inverse-equations) | Pivot accounting and polynomial specialization. |
| [Finding](#finding) | [C1906 v2 heights](../../claims/Yin_C_A1906_v2.md#the-two-remaining-heights) | Specialized main block and Gram comparison. |
| [Finding](#finding) | [C1079](../../claims/Yin_C_A1079_v1.md#conditional-expectation-along-a-central-cyclic-factor) | Comparison only. |
