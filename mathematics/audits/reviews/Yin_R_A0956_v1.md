---
author: Yin
---
# Sylvester ranks on the two-arrow algebra over an arbitrary field

## Finding

At 2026-12-20T17:53 UTC an isolated agent acting for Yin independently checked the full [statement](../../claims/Yin_C_A0998_v1.md#statement) and [argument](../../claims/Yin_C_A0998_v1.md#argument) in the [initial registration](../../claims/Yin_C_A0998_v1.md#decision-initial) of 2026-12-20T17:50 UTC.
The reviewer had no part in developing the proof.
The initial inputs were the assigned claim, its mathematical dependencies and comparisons, the applicable rules and the [Task contract](../../tasks/Yin_T_A0009_v1.md#contract) for scope.
No proposer discussion, defense or earlier review of this claim was supplied or consulted.
I find the classification, both chain identities and the topological assertions proved at the stated generality.
This review covers the algebraic example only and gives no completion finding for the Task.

### Inputs and normalization

I checked the [Sylvester axioms](../literature/JZLA20/Yin_U001.md#rank-and-closures), the [elementary rank inequalities](../../claims/Yin_C_A0820_v1.md#right-submodules-and-the-value-of-a-system) and the [formula calculus](../../claims/Yin_C_A0982_v1.md#dimension-calculus-on-all-modules) used here.
In particular, the universal module on the variables and witnesses turns an implication on all modules into elimination of the extra equations, and the witness ranks cancel under coordinate projection.
Thus the dimension comparisons and kernel subtractions apply to abstract ranks, including after homogeneous rescaling.
The two vertex projections identify a column with its two components by mutually inverse maps on the corresponding formulas.

The two-arrow algebra is finite-dimensional, so the two finite presentations required for [C990](../../claims/Yin_C_A0990_v1.md#decision-reviewed-finite-weights) exist over every field in use.
I checked the [tensor test](../../claims/Yin_C_A0990_v1.md#a-finite-pair-of-formulas) and the [dimension estimate](../../claims/Yin_C_A0990_v1.md#the-lower-bound-on-every-difference-of-dimensions) behind subtraction.
A map admitting a retraction cannot take the new generator of a composition factor into the preceding subformula, since applying the retraction would put that generator in the preceding step.
Thus each factor contributes at least the isolating difference, with factor dimension equal to the residue division algebra dimension.
This gives monotonicity after subtraction, hence the [residual rank axioms and maximality](../../claims/Yin_C_A0990_v1.md#residual-positivity-and-uniqueness).
The finite matrix expressions for the weights are continuous and vanish on other indecomposable ranks, so finite subtraction and passage to the limit leave all weights zero.

### Chain tests

Balancing a target basis functional against each arrow gives the source row of that arrow in the finite label and the negative arrow image in the target slot.
The vertices and arrows span the algebra, so (5) gives all relations.
This verifies the algebraic part of [C997](../../claims/Yin_C_A0997_v1.md#multiplicities-on-affiliated-columns) in this setting without importing its complex trace functional.

For \(R_j\) the polynomial kernel recursion multiplies each successive entry by \(t\), and the degree bound \(j\) forces the first entry to be constant.
For \(C_{\lambda,l}\) commutation with the shift forces constant diagonals and zero entries below the diagonal, with strictly upper triangular radical.
Hence the chosen individual diagonal entries both induce the identity on the scalar residue.
For the right singular label the source slots force the columns of \(S_B\) to be the negatives of the preceding columns of \(S_A\), starting with zero.
The target slots then impose precisely the shorter chain ending at \(x_j\), including \(Bx_j=0\) from the original chain.
At \(j=0\) the shorter space is zero.
For the regular label the columns of \(-S_A\) continue \(y_1\) for exactly \(l\) more steps, including when \(l=1\).
In each case the test is the inverse image of the smaller space under the indicated coordinate projection, so the common kernel cancels.
The residue dimensions are one, and the normalizations \(2j+1\) and \(2l\) act on real dimensions even in characteristic two or a characteristic dividing a module size.

### Identification of the residual

When all finite weights vanish, projection to the last coordinate of (2) has zero-dimensional image and leaves the preceding system as kernel, starting with zero kernel at \(j=0\).
The conclusion persists under an invertible arrow change because the change permutes the finite labels and preserves the rank cone in both directions.
For (3) the first projection therefore gives total dimension \(l\,d_\rho V_1(\lambda)\) because (4) makes the first-coordinate dimensions constant.
The last projection has zero kernel for \(l=1\) and a kernel of dimension zero by the transformed system of index \(l-2\) otherwise.
The source bound for every \(l\) forces \(d_\rho V_1(\lambda)=0\).
The transpose with vertex exchange reverses products and exchanges the two triangular forms, and duality permutes the finite labels.
Consequently every nonzero arrow combination attains both vertex ranks, each equal to \(1/2\).

Over an algebraically closed field the selected nonzero minor polynomial admits a nonvanishing specialization \(c\).
After normalization and triangularization the diagonal forms are \((1-c\alpha)A+\alpha B\), nonzero also at \(\alpha=0\).
Extraction by row and column selections cannot raise the rank, so triangularity gives the claimed lower bound.
For the opposite bound the increasing spaces in [C993](../../claims/Yin_C_A0993_v1.md#the-increasing-sequence) here stabilize in finite dimension.
Over \(k(t)\), the previous image contains \(EP_i\), so the current image contains \(tFP_i\) and equals \(W_i\).
At stabilization \(E^{-1}W=P\) makes the quotient map of \(E\) injective and hence the quotient pencil generically injective.
Thus \(r=\dim W+q-\dim P\).
In adapted bases the two column groups factor through \(\dim W\) target and \(q-\dim P\) source projections respectively, yielding \(r/2\) as upper bound, including zero and empty blocks.
The two scalar reductions act independently on the two vertices.
The arrow shears are invertible since products of arrows vanish, and clearing the target pivot rows preserves zeros in the source pivot columns.
The resulting image splits into the pivot images and the remaining arrow image, proving agreement with the generic rank on every rectangular matrix.

For finite extensions, the multiplication representation on restriction along a tower repeats the smaller representation with multiplicity the relative degree.
The normalization cancels this factor and composita give compatibility.
A positive finite component over the algebraic closure has both arrow matrices over one finite extension.
Minors preserve its ranks over that extension, and restriction of scalars multiplies numerator and denominator by the same degree, requiring no separability.
The residual remains a rank on restriction, so any indecomposable summand downstairs would give a positive weight downstairs by maximality, contrary to the hypothesis.
This justifies passage to the algebraic closure and back.

### Uniqueness and topology

On a positive component of the generic rank all four nonnegative vertex deficits for the two arrows must vanish, making both finite arrows invertible.
After identifying the spaces by \(A\), the indicated transpose gives \(TX-XT\) on arrays.
It kills \(X=I_l\) in every characteristic, whereas the monic determinant of \(tI_l-T^{\mathsf T}\) forces full source rank generically.
The nonnegative source deficit rules out that component.
This proves uniqueness with C990, including the case of zero residual.
The size bounds ensure convergence of the countably supported sums and all rank inequalities pass to the limit.
A list with more than one positive mass splits properly, and uniqueness forces each point mass to be extreme.
The closed rank constraints in the compact product give compactness even for uncountable \(k\).
The continuous finite-weight coordinates separate points, so they determine the topology.
Among zero and the coordinate vectors each vector is isolated and basic neighborhoods of zero omit only finitely many vectors.
The distinct \(R_j\) consequently converge to the generic point with generic coefficient zero along the sequence.

### Source scope

I found the comparison sources adequate.
I checked [FRS14, arXiv v2, §1.1, pp. 2–3](../../literature/pdf/FRS14--arxiv-v2.pdf#page=2) against the [block conventions](../literature/FRS14/readme.md#yin).
Its rectangular pair of index \(j+1\) gives the displayed pair upon reversal of the two bases, including the map to zero.
Reversal of the nilpotent block gives the upper shift, and for nonzero \(\lambda\) the Jordan block is invertible and fits the regular part after arrow interchange.
The recursion agrees with [IKQS13, arXiv v2, Definition 4, p. 6](../../literature/pdf/IKQS13--arxiv-v2.pdf#page=6) for the matrix spaces spanned by \(E\) and \(F\).
Only these conventions and the recursion are used.
I did not audit the external classification proofs or the analytic claims of C993 and C997.
No unresolved proof input or source identification remains in the reviewed scope.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0998_v1.md#statement) | All normalized Sylvester matrix ranks over any field, their unique masses, the two chain identities, extreme points and pointwise topology. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0998_v1.md#argument) | Whole argument from the balanced quotient and vanishing systems to the pencil bounds, vertex reduction, scalar extension and descent, uniqueness and topology. |
| [Finding](#finding) | [C990](../../claims/Yin_C_A0990_v1.md#decision-reviewed-finite-weights) | Projected splitting test, normalization, maximality, residual positivity and countable decomposition. |
| [Finding](#finding) | [C982](../../claims/Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Invariance and monotonicity on all left modules, kernel and image addition, dimensions of products. |
| [Finding](#finding) | [C997](../../claims/Yin_C_A0997_v1.md#multiplicities-on-affiliated-columns) | Vertex and arrow balancing only. |
| [Finding](#finding) | [C993](../../claims/Yin_C_A0993_v1.md#the-increasing-sequence) | Finite scalar image and inverse image recursion only. |
| [Finding](#finding) | [FRS14](../literature/FRS14/readme.md#yin) | Conventions of the finite pairs in §1.1. |
