---
author: Yin
---

# Exact ranks on growing balls in the matching groups

## Finding

At 2026-12-27T21:00 UTC I independently reviewed the full statement and argument of [C2137 v1](../../claims/Yin_C_A2137_v1.md#decision-initial) for Yin.
I was an isolated agent with no role in developing the proof.
I formed my mathematical judgment from the fixed text, the Task contracts and the necessary mathematical inputs before checking the selected decisions and review scopes of the dependencies.
I received no development discussion, author defense or prior verdict on this proof.
The argument establishes the stated conclusions.
There is one imprecise historical locator, detailed below.

### Integrality, division closure and deletion

The events of C2128 restrict those used by C2126, and intersection with the events in C2114 giving torsion-freeness and word hyperbolicity still has probability tending to one by the union bound.
Right translation takes an edge from \(x\) to \(sx\) to the edge from \(xh\) to \(s(xh)\), and a vertex stabilizer is trivial.
Inversion identifies this graph with the usual Cayley graph for the symmetric generating set.
Thus the action has exactly the connectedness, bounded valence, hyperbolicity and freeness required by C1165.
For a matrix with \(b>0\) columns, the trivial multiplier, exponent one and rank bound \(b\) are admissible by finite support.
Polar decomposition identifies the two support traces, so the rank used there agrees with the range rank here.
The finite subgroup orders have least common multiple one, giving integral rank at every size, with no common hyperbolicity bound across samples.
Zero matrices and empty shapes have rank zero.

The kernel dimension is \(b\) minus this rank for the summed trace.
This is the hypothesis of [LL18, Theorem 2.3(3)](../literature/LL18/Yin_U001.md#closure-notation-and-the-division-ring-criterion) with complex coefficients, including the switch between right and left multiplication by inversion and matrix transposition.
Consequently the division closure in the actual affiliated algebra is a skew field.
Taking adjoints commutes with adjoining inverses.
The free case follows from the free basis input in C833.

Over either division ring, invertible row and column operations reduce a matrix to an identity block and zeros.
They are still invertible on affiliated columns, so the dimension of the image is the order of the block and the remaining domain basis columns \(V\) span the entire affiliated kernel.
Full column rank gives a left inverse for \(V\), and \(V^*Vx=0\) forces \((Vx)^*Vx=0\), hence \(x=0\).
Thus the Gram matrix is invertible by elimination when there are basis columns.
The displayed Gram projection is self-adjoint, has image in the kernel and fixes its basis columns, with the zero projection for an empty basis.
Writing \(P\) for this projection, \(x^*(A^*A+P)x=(Ax)^*Ax+(Px)^*Px=0\) implies \(Ax=Px=0\), hence \(x=Px=0\).
Its inverse times \(A^*\) composes with \(A\) on the right to give \(I-P\) and vanishes on the kernel of \(A^*\).
This verifies the relative inverse formula, including \(A=0\).

For complete deletion I checked [C131 v1](../../claims/Yin_C_A0131_v1.md#argument) at its original existential scope.
Its [earlier review](Yin_R_A0165_v1.md#group-algebra-criterion) was a self-review.
In the present case the scalar relative inverse stays in the division ring, so its regular closure adds nothing.
The equalizer in the affiliated tensor product over the group algebra is this regular closure by epicity and the regular subring dominion property in [JZ19, Propositions 6.1 and 4.2](../literature/JZ19/Yin_U001.md#epic-rank-linearization).
Balancing for the generators gives all balancing relations by telescoping and the inverse relation.
Clearing a common left and right denominator yields \(a\otimes t-s\otimes b\) as a sum of the generator differences.
Taking the negatives of the corresponding finite-rank operators gives \(sP_e b-aP_e t\) with the required sign.
Conversely the finite-rank tensors give equality after balancing and multiplying on the outside by \(s^{-1}\) and \(t^{-1}\).
This covers unbounded \(u\) and the same two fraction representations in [A0003 v3](../../tasks/Yin_T_A0003_v3.md#contract).

### One lift and all tests

For each arity, replace ordinary inverses by relative inverses and include the modified arguments of every ordinary inverse.
There are finitely many resulting forms.
All resulting entries are in the respective division rings, so the uniform error below one in C2126 forces equality of the two integer ranks for every coefficient choice.
The auxiliary lift there can be required to agree on the finitely many word tests through its fixed radius.
Consequently every free marking with those same answers gives the sampled ranks, even if the auxiliary lift varies with the input marking.

Take the maximum \(R\) of the required radii and use the product assertion of C2133 with bound \(\max(3,R)\).
A word of length at most \(R\) on any calculated marking is one such signed product, and comparing with the empty product tests precisely triviality in both directions.
Thus one \(u\) per \(g\) works for every slot choice, including repetitions, arbitrary powers and the entire short ball at the resulting positive radius ratio.
No bound on expanded length or on the subgroup generated by \(g\) entered this argument.
For \(d=0\) all lifts of the calculated entries are prescribed, and \(k=0\) simply uses the inputs.
At each ordinary inverse, once its children are defined, full square rank is equivalent to affiliated invertibility and its inverse then equals the relative inverse.
Induction also propagates undefined children, proving both clauses of (1).

The fixed-system alternative uses the fixed number of prescribed inputs of C2129 with short lengths \(o(L)\).
C2130 retains that system on the same lift and controls all calculated markings at the fixed bounds simultaneously.
The same integer argument applies there.
For matrix equality one adds the difference to the finite list and tests rank zero by faithfulness.
Boolean tests therefore transfer for defined values with the same definedness conditions.
A sampled existential witness lifts with unchanged scalars.
In the converse direction fix a free witness once, include its finitely many words and the constants in the growing ball, and use the comparison without extra inputs.
This gives eventual truth agreement for each fixed sentence, with no quantification over arbitrary affiliated operators.

### Logarithms and source scope

For a word matrix with \(b\) columns, differentiation in C2126 (4) gives \(b-r_{e^{2s}}(A)-\operatorname{rk} A\) since the uncorrected scalar derivative lies in \([0,1]\).
The column counts and ranks cancel on the C2130 lifts, leaving just the signed resolvent trace difference.
The absolute bound is therefore \(\epsilon_n\) for every \(s\ge0\) under the original coefficient budget.
A uniform bound on this half-line supplies no integrable tail estimate.
The conclusions concern the selected samples and tests and leave the general contracts of [A0001](../../tasks/Yin_T_A0001_v1.md#contract), A0003 and [A0006](../../tasks/Yin_T_A0006_v2.md#contract) unresolved.

I checked the cited decisions and the scope of their adopted findings for these uses.
In particular [R2083](Yin_R_A2083_v1.md#finding) checks MD26, Corollary 5.3 for the original law, and [R1116](Yin_R_A1116_v1.md#finding) covers ordinary ranks in C1165.
I used the existing source inspections at their recorded scope without a fresh audit of the external proofs.
I found no missing mathematical premise or source for the deduction.
C2114 and C2126 indeed discuss the earlier limitations.
The link to the statement of C2118 identifies the subgroup result, but the remark about general integrality occurs in the final paragraph of [Short generators and quasiconvexity](../../claims/Yin_C_A2118_v1.md#short-generators-and-quasiconvexity).
This is a historical reference only and has no effect on the proof.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2137_v1.md#statement) | Whole-group ranks and deletion, all quantifiers of (1), prescribed systems, truth transfer and the slope bound. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2137_v1.md#argument) | Full proof including the graph and affiliated calculations, the two lift arguments, definedness, witnesses, derivative and scope correction. |
| [Finding](#finding) | [C1165](../../claims/Yin_C_A1165_v1.md#decision-reviewed-graph-ranks) | Part 1 with ordinary multiplication, finite support and trivial finite subgroups at each sample. |
| [Finding](#finding) | [C2114](../../claims/Yin_C_A2114_v1.md#decision-reviewed-free-pairs) | Torsion-freeness and ordinary hyperbolicity for the original law, and earlier scope of the pair result. |
| [Finding](#finding) | [C2128](../../claims/Yin_C_A2128_v1.md#decision-reviewed-centralizer-extensions) | Common restriction of the matching events for the prescribed lift results. |
| [Finding](#finding) | [L1](../../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | Equivalence of complex kernel integrality and the actual division ring property for torsion-free groups. |
| [Finding](#finding) | [C131 v1](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Regular closure criterion and both directions of complete deletion for these finitely generated groups. |
| [Finding](#finding) | [C833](../../claims/Yin_C_A0833_v1.md#decision-reviewed-free-pair) | Free group ranks and the actual free division closure. |
| [Finding](#finding) | [C2126](../../claims/Yin_C_A2126_v1.md#decision-reviewed-uniform-markings) | Uniform rank error for relative inverses, fixed radius for ranks and derivative of (4). |
| [Finding](#finding) | [C2133](../../claims/Yin_C_A2133_v1.md#decision-reviewed-calculated-supports) | One lift preserving every signed product test at a fixed bound on the full calculated set. |
| [Finding](#finding) | [C2129](../../claims/Yin_C_A2129_v1.md#decision-reviewed-prescribed-coefficients) | Admissible prescribed words and ordinary systems in the alternative comparison. |
| [Finding](#finding) | [C2130](../../claims/Yin_C_A2130_v1.md#decision-reviewed-uniform-subsystems) | Common lift with the system, simultaneous exponents and the uniform matrix and slope estimates. |
| [Finding](#finding) | [C2118 statement](../../claims/Yin_C_A2118_v1.md#statement) | Historical comparison with the geometric section only. |
| [Finding](#finding) | [C2118 closing remark](../../claims/Yin_C_A2118_v1.md#short-generators-and-quasiconvexity) | Actual location of the earlier limitation on integrality for general supports. |
