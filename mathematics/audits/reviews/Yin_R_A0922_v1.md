---
author: Yin
---
# Pointwise affine tests and convergence of projected affiliated systems

## Finding

At 2026-12-20T14:34 UTC an independent agent reviewed the entire [statement](../../claims/Yin_C_A0964_v1.md#statement) and [argument](../../claims/Yin_C_A0964_v1.md#argument) in the [initial revision of 20 December 2026](../../claims/Yin_C_A0964_v1.md#decision-initial).
The agent took no part in proof development and received the fixed claim, its mathematical dependencies, the applicable rules and the [Task scope](../../tasks/Yin_T_A0009_v1.md#contract) for this initial review.
No development dialogue, author defense or earlier review conclusion on this claim was provided or consulted.

**Mathematical finding.**
The argument establishes all the stated conclusions with summed matrix traces and the indicated affine letters.
In particular the two rank hypotheses in (3) suffice for joint convergence across finite lists.

### Graphs and moving coefficients

The [support identities](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) apply directly to any rectangular affiliated matrix by polar decomposition.
Its relative inverse realizes the entire final summand as its image on affiliated columns, and the partial isometry equates the two support traces.
The [bounded graph isometry](../../claims/Yin_C_A0837_v1.md#graph-coordinates) has initial projection \(I_b\) for input width \(b\), since \((I+Y^*Y)^{-1/2}\) has full support even for unbounded \(Y\).
Its range projection has input block \((I+Y^*Y)^{-1}\).
These identities need no bounded generating algebra for the entries of the systems.

The sum map on two summands has kernel the pairs \((u,-u)\) from their intersection.
Consequently the difference of the projections has rank at most the sum of their dimensions minus twice the intersection dimension, since it vanishes on the intersection and on the orthogonal complement of the sum.
For graphs the common inputs give the asserted \(2\delta\) bound.
Taking a matrix entry contracts trace norm, so telescoping products of contractions gives the stated moment estimate.
For a bounded difference the shear and its inverse transport the graph ranges and give both cross terms in \(P-Q=(I-Q)P-Q(I-P)\) norm at most \(\delta\).

Zero padding adds just the number of extra input columns to \(r\).
The scalar tail estimate follows from \(u^2/(R^2+u^2)\ge 1/2\) for \(u>R\).
Truncation costs at most the sum of the tail traces times the respective coefficient matrix ranks for either pencil.
The norm estimate compares the two truncated evaluations at fixed \(R\), while (1) controls the fixed untruncated pencil and makes the limiting tail cost vanish as \(R\) increases.
The kernel trace is bounded above by each \(r(tL_j(X_j))\), whose limit decreases to the required kernel trace as \(t\) increases.
This proves the direction of (2) without assuming convergence of ranks.

### Kernel projections and retained coordinates

In the [metric calculation](../../claims/Yin_C_A0958_v1.md#passing-to-an-exact-equation-at-fixed-index), \(G^{1/2}P_j\) has closed range and Gram matrix \(P_jGP_j\) invertible in its corner.
Its range projection is \(Q_j\), so conjugating by \(G^{-1/2}\) yields exactly the extended corner inverse.
The remaining resolvent is positive after subtracting \(Q_j\), and \(G^{-1}\le I\) gives the trace error bound by cyclicity.
At each fixed \(t\) the stacked test and \(r(\sqrt t K_j)\) converge by the moving coefficient result.
Convergence of \({\rm t}(P_j)\) then gives the limiting error bound \(r(\sqrt t K)-{\rm t}(P)\), which tends to zero by normality.
No uniform rate in the index is required.

For input width \(m\), after division by \(s^a\) the two series tails together cost at most \(2ms/(1-s)\).
One first uses convergence of the lower coefficients as \(j\) increases at fixed \(s\), and then lets \(s\) decrease to zero.
The open set \(0<D<I\) in the Hermitian real form determines each finite-dimensional space of homogeneous polynomials.
Thus finitely many evaluations suffice, even though (1) is pointwise.
On \(a\) copies of the direct sum \(P\), the [cycle of matrix units](../../claims/Yin_C_A0832_v1.md#constant-directions-and-the-graph-of-the-generators) gives
\(a\,\tau(P_{b_a a_1}P_{b_1 a_2}\cdots P_{b_{a-1}a_a})\) by summing the cyclic starts.
Choice of the indices and reversal for adjoints recover all entry words.

In (3) rank convergence for \([B_j\ C_j]\) gives convergence of its kernel dimension also after each fixed positive rescaling of \(C_j\).
The second rank hypothesis gives convergence of the dimension subtracted for the kernel of the coordinate map, namely \(\dim\ker C_j\).
The compressed positive contraction is supported on \(W_j\), so its trace deficit there is exactly its trace norm error.
At the limit the [orthogonal graph decomposition](../../claims/Yin_C_A0958_v1.md#removing-the-auxiliary-variables) has witness in the initial summand of \(C\) and a vertical summand \(\ker C\) invisible to compression.
For \(J=-C^\dagger BP_W\) the retained block is the corner inverse of \(P_W+\delta^2 J^*J\), tending to \(P_W\) in trace norm by bounded spectral calculus on the corner, including the zero corner.
This verifies the order of the two limits and permits joint replacement in every fixed word.
The same reasoning covers absent witnesses and \(C=0\).

### Denominators and converse

In (4) the limiting witness map is injective and the full equation is surjective by solving first with \(D(X)^{-1}\) and then for \(w\).
Both ranks tend to their maximal values by (2).
For the square denominator the final deficiency trace equals the kernel trace, which tends to zero by (2) applied to \(D_j\).
On \(\ker((I-D_jD_j^\dagger)V_j)\), of codimension \(o(1)\), the witness \(D_j^\dagger V_jv\) realizes the graph exactly.
The intersection therefore has dimension at least \(b-o(1)\) while the two dimensions are \(b\) and \(b+o(1)\).
The projection rank estimate proves the joint assertion, including the allowed further rank perturbations and the input block trace.

The individual graph equations have full row rank by their identity column.
Conversely \(R_i,T_i\) are contractions whose adjoints also occur among the graph entries.
At fixed coefficients the new pencil has a common norm bound, so polynomial approximation applies to its regularized inverse.
Each \(R_i\) has full support, and the indicated triangular inverse has upper right block \(T_iR_i^{-1}=x_i\) in the affiliated ring.
Direct sums and constant row and column selections therefore realize every original affine pencil by (4), which has already been proved without the converse.
For the bounded assertion a common norm bound \(M\) including the limit tuple gives \(R_i\ge (1+M^2)^{-1}I\) at every index and at the limit.
Polynomial approximation then works both for \(R_i^{-1}\) and for the regularized inverses of fixed pencils in the original letters.

**Source scope and limits.**
The checked support convention agrees with [JZ19, Sections 3–4](../literature/JZ19/Yin_U001.md#regular-closure-definitions).
The [FK86 source inspection, Sections 1.2 and 1.4–1.5](../literature/FK86/Yin_U001.md#measure-topology-interface) covers the affiliated operations and measure continuity used in the scaled graph calculation since the traces on every fixed amplification are finite.
I used these recorded source checks without a fresh audit of the original papers and found no unresolved source issue at the uses inspected.
Only the fixed metric, cycle and graph calculations of [C958](../../claims/Yin_C_A0958_v1.md#decision-reviewed-uniform-slopes) are needed.
This review establishes no coefficient supremum comparison, no necessity of both rank hypotheses for a particular projected space and no completion of the Task.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0964_v1.md#statement) | All pointwise, varying coefficient, kernel, projected system, denominator and graph law assertions, including the bounded case. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0964_v1.md#argument) | Entire proof including the two iterated limits, rank and norm estimates and the reverse affine realization. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Affiliated support identities, dimension of images, graph isometry and input compression. |
| [Finding](#finding) | [C958](../../claims/Yin_C_A0958_v1.md#decision-reviewed-uniform-slopes) | Fixed metric and coefficient calculations, cycles on repeated sums and scaled witness graph at one tuple. |
