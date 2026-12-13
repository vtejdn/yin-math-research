---
author: Yin
---

# Independent review of maximal rank at transcendental parameters from individual determinant class

## Transcendental rank finding

At 2026-12-13T20:11 UTC I concluded for Yin that the complete [argument](../../claims/Yin_C_A0488_v1.md#argument) establishes all three parts of the [statement](../../claims/Yin_C_A0488_v1.md#statement) in the [open candidate of 2026-12-13T20:07 UTC](../../claims/Yin_C_A0488_v1.md#decision-initial).
The unfiltered worktree file had Git blob hash `57eb0366b8a34851c67b259032fb517d8a57391e`.
I was a separate reviewing agent with no role in proof development or repair.
I received the fixed input, scope and instructions without the development discussion, an author defense or a prior verdict on C488.
I formed my first findings from the candidate, its mathematical inputs with their declared assessments and the source evidence before consulting earlier project reviews.
I used those reviews only for the unchanged inputs indicated below.

The premise quantifies over all discrete groups, allowing torsion, and requires only individual finiteness with the kernel omitted.
A single rank drop as in part 3 suffices for the stated existential counterexample, possibly on a different group with torsion.
This result leaves individual finiteness and the torsion-free question of [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) unresolved.

### Rank loss and small values

The interpolation comparison uses only bounded pencil coefficients and hence also applies after each number-field embedding used later.
For \(d\ge2\), evaluation at the \(d\) points is invertible on the output polynomial space.
On the input space one can prescribe arbitrary values at the \(d-1\) near-maximizers because rank is lower semicontinuous by spectral truncation and the resulting nonempty open set contains arbitrarily many points.
This gives \((d-1)(r-\eta)\le\sum_j\operatorname{rk}_G A(z_j)\), and hence total loss at most \(r\le k\), also for one point.
In particular there are finitely many losses above any fixed positive threshold.

There are more than \(2^{n(n+1)}\) distinct values by transcendence, in at most \(2^{2n^2/3}\) boxes.
The logarithm of the box diameter is at most \(-(\log 2)n^2/3+O_\alpha(n+\log(n+1))\).
The integer content contributes a nonnegative logarithm, so the sum of the negative logarithms of the absolute factor values is at least \(cn^2\), including repetitions and allowing individual summands of either sign.
The sum of their positive weights is at most \(n+\log((n+1)2^n)\).
The maximum of the ratios is at least the ratio of these sums, giving (3) with fixed constants.
The root product gives the coefficient sum bound \(2^dM(f)\), including the leading coefficient.
Bounded weight therefore leaves only finitely many choices, none possible indefinitely at a transcendental point.
For pairwise nonassociate primitive factors, separability and disjointness of their root sets allow (2) to be applied to every finite union.
Thus the total loss on each successive set tends to zero, even for growing degree.

### Persistent kernels and positive singular values

For each simple root \(z\), the vector \((1,z,\ldots,z^{d-1})^{\mathsf T}\) is a right eigenvector of \(T_f\).
The changes of basis and row scaling in (4) preserve rank, so the kernel has the common dimension contribution \(d(k-r)\) plus exactly the sum of the losses.
For \(d\ge2\), the bad perturbations are the negatives of the critical values of the divided difference and of its value at \(\alpha\).
This finite set cannot fill the positive-radius disk, and the leading coefficient is unchanged.
For \(d=1\) the constant correction alone gives the required simple root.
After scaling the last row, the difference has norm at most \((2+|\alpha|)\|A_1\|\,|f(\alpha)|\), also in degree one.
This estimate is independent of the conditioning of both changes of basis.

Projection onto the singular subspace of \(B_f\) for \([0,C_A|f(\alpha)|]\) is injective on \(\ker B_g\) by the strict reverse norm inequality on the spectral space for \((C_A|f(\alpha)|,\infty)\).
Polar decomposition bounds the trace below by \(d(k-r)+\delta\).
Subtracting the full nullity of \(B_f\), at most \(d(k-r)+\delta/2\) eventually, leaves the asserted positive mass even for \(r<k\).
The threshold eventually lies below one, giving (5) with the summed trace.

### Cost in signed gates

The final block on each input column is \(f_d A_0x_{d-1}-\sum_{i<d} f_i A_1x_i\).
The other blocks and the inputs to this form cost \(O_A(dD)\) because the pencil is fixed first.
The bit lengths are at most \(1+d+\log_2 M(f)\) for nonzero coefficients, so a power of two \(D\asymp w\) accommodates both the rows and all the digit positions.
The left matrix of digits is constant and each column of the right matrix uses its own input copy.
Expanding the seven products gives \(ae+bg,af'+bh,ce+d'g,cf'+d'h\) in row order, with all scalar coefficients acting on the left.
This identity requires only distributivity on the right array of vectors.

At depth \(l\) the known integers have absolute value at most \(2^l\).
Consequently each of the \(7^{\log_2 D}\) leaves uses at most \(O(\log(2D))\) signed gates by doubling and adding a signed copy, including zero and negative multipliers.
The internal additions cost \(O(\sum_{l<\log_2 D}7^l(D/2^l)^2)=O(D^{\log_2 7})\).
Horner evaluation in base two costs \(O(D)\) per column and output coordinate, and the number of coordinates \(k\) is fixed.
The final outputs are the separate copies of the original map.
No two variables are multiplied, and the gate count includes every multiplication of an input by a large integer.

For matrix size \(kdD\), the parameter \(2kdD+3s\) of C482 is \(O_A(D^\omega\log(2D))\).
Its \(H\) is therefore \(O_A(D^\omega\log^3(2D)\log\log(4+D))\).
By \(n\ge w/C_0\) the negative logarithmic integral of the direct sum is at least a fixed positive multiple of \(D^3\) eventually.
The ratio tends to infinity since \(\omega<3\).
This uses no lower bound on \(d/w\) and no trace division by the number of copies.

### Applicability of the fixed template

I rechecked [C482](../../claims/Yin_C_A0482_v1.md#argument) and compared it with [R424](Yin_R_A0424_v1.md#fixed-word-matrix-finding).
Repeated uses, including both inputs to a doubling gate, have distinct copies, giving at most \(2s+kdD\) copies and degree at most three on each side.
In the elimination inequality the graph over the spectral subspace and the free pivot kernel are orthogonal, and at threshold zero they exhaust the kernel.
This permits subtraction of the full zero mass even at the singular pivots implementing the projections.

Writing \(D_0\) for C482's padded size, the binary matrix units have diagonal trace \(1/(2D_0)\).
Projection to the free factor shows that each list freely generates a subgroup meeting the fixed subgroup trivially at each HNN step.
The first lists preserve the binary coordinate group, and the second preserve its central sign.
The doubled diagonal and \(2d_0-1\) permutation layers for \(d_0=\log_2 D_0\) fit in \(2^m-1\) steps by the count \(8d_0^2+16d_0+4\).
Only the last term of the geometric inverse reaches the final character, and the last translation closes the cycle, giving the factor \(2^{-m}\).
The other cyclic advance is cut at \(m-1\) and gives \(W=\Pi_0 C^m\) on \(\Omega\), with the adjoint equations using \(J^*\).
Restriction to \(\Pi_0\) after elimination gives the remaining factor \(1/(2M)\).
Thus the loss is \(1/H\).
The two marked powers allow one fixed system, with \(11+50+90+5+235\cdot34=8146\) equations before padding and a common doubling costing at most \(kdD\log 2\) before division by \(H\) in the logarithmic comparison.

The unrestricted version of [C448](../../claims/Yin_C_A0448_v1.md#the-interval-operator-with-no-free-boundary-variables) in [C461](../../claims/Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero) uses the order-two averaging projection.
Given the final first coordinate, the propagation equations and the left boundary determine both columns, and the right boundary tests the desired output, including on an isolated vertex.
Summing origin positions counts one whole block trace with weight \(2^{-j-2}\).
The fixed template admits evaluations with \(L\ge4^j\), so the weighted integral diverges after any fixed rescaling.
For an output of nullity \(a\) with \(N\) inputs, the exact supplement of nullity \(N-a\) makes the combined nullity \(N\).
The independent order-two projections allow arbitrarily small \(\delta'=2^{-b}\) in the intervals \([4\delta',5\delta']\) of [C248 v2](../../claims/Yin_C_A0248_v2.md#integer-matrices-and-countable-simultaneous-choices), whose integer multiples cover each positive target for large \(b\).
Each fresh cyclic row then removes one dimension by [C248 (8)](../../claims/Yin_C_A0248_v2.md#removing-one-dimension-and-passing-to-a-scalar).
Intersecting the supplemented spectral space with these \(N\) row kernels loses at most \(N\), retaining the original positive mass for the injective stack.
Squaring preserves divergence, and passage to the finitely generated support subgroup preserves the trace.
This application needs neither a jump nor an Atiyah failure.

### Coefficients and eigenvalues

Zero padding preserves rank, and the graph equations for degree \(a\ge1\) add the constant rank \((a-1)k\) for padded size \(k\).
A constant polynomial cannot lose rank.
For restriction from a number field all summands simultaneously attain their suprema off a countable union of exceptional sets by (2).
The rational matrix thus loses rank whenever any summand does, without assuming the suprema equal.
These reductions work before assuming determinant class, as required for part 3.

I checked the finite-extension argument of [C476](../../claims/Yin_C_A0476_v1.md#algebraic-extensions-of-the-parameter-field) using only maximality for one independent parameter from C488.
For a finitely generated coefficient field of transcendence degree one, the discriminant, leading coefficient and denominators exclude only algebraic base points.
On each irreducible plane component a strict rank sublevel lies in a proper algebraic subset by C128.
Indeed the polynomial section dimensions for a plane curve of degree \(l\) are \(\binom{n+2}{2}-\binom{n-l+2}{2}\) for \(n\ge l\), giving the required ratio for any fixed degree shift.
The cleared Bézout identity in C476 excludes only finitely many base points for each fixed error, leaving algebraic choices with every sheet near its supremum.
Restriction of scalars sums the sheet ranks, so at every transcendental base point all attain their own suprema.
For a finite Galois extension \(L/\mathbb Q\) containing the factor coefficients, the image of \(\operatorname{Gal}(K_0L/K_0)\) by restriction to \(L\) has fixed field \(K_0\cap L\), where \(K_0\) is the finitely generated coefficient field.
The two embeddings can thus be extended to agree on \(L\), selecting the same component.
In transcendence degree zero the embeddings already agree on the coefficients.
The algebraic approximations on the selected sheet preserve size and group, and the closed denominator lattice passes to the limit and to nullities.

Only the auxiliary system of [C347 v3](../../claims/Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) is needed.
Each actual inverse gives a unit pivot by block elimination in the affiliated ring, and subtracting the scalar in the final output preserves that pivot.
For any finite list of distinct \(\lambda_i\) let \(p_i\) be the kernel projections of \(T-\lambda_i I\) and \(q_i\) the scalar interpolation polynomials with \(q_i(\lambda_j)=\delta_{ij}\).
Then \(p_i q_i(T)p_j=\delta_{ij}p_j\) in the affiliated ring.
Factoring the block diagonal of the projections through the output size bounds the sum of their traces by that size, even without orthogonality.
Thus the exceptional scalars are countable, the whole pencil is full somewhere and (1) excludes every transcendental eigenvalue.
This uses neither boundedness of the output nor soficity.

### Source coverage

I checked [Strassen, Numerische Mathematik 13 (1969), §2, pp. 354–355](https://deltadbu.github.io/UCAS_algorithm_course/Lectures/Lec5-Matrix-Multiplication-Strassen1969.pdf#page=1) for the products and recombination formulas.
The signed circuit estimate is established locally.
I used [Luc22, arXiv v2, U001](../literature/Luc22/Yin_U001.md#the-determinant-excludes-the-kernel) for the nonzero polynomial circle mean and root formula, and checked [Stacks 09HY](https://stacks.math.columbia.edu/tag/09HY), [030N](https://stacks.math.columbia.edu/tag/030N) and [00FV](https://stacks.math.columbia.edu/tag/00FV) for the finite field cycle, finite separable extension and absolute factorization arguments.
I reused the source checks in R424 for the HNN embeddings and permutation routing and compared the unchanged interpolation and field inputs with [R164](Yin_R_A0164_v1.md#rank-strata-at-fixed-support) and [R418](Yin_R_A0418_v1.md#finding).
I accept the established external inputs at statement and applicability level without a new audit of their proofs.
The [earlier C351 assertion](../../claims/Yin_C_A0351_v1.md#full-polynomial-evaluations-at-a-transcendental-point) is a comparison under the stronger determinant bound.
I found no missing substantive source or unresolved mathematical premise for the stated implications.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Transcendental rank finding](#transcendental-rank-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Transcendental rank finding](#transcendental-rank-finding) | [Initial decision](../../claims/Yin_C_A0488_v1.md#decision-initial) | Open candidate of 2026-12-13T20:07 UTC and its selected inputs. |
| [Transcendental rank finding](#transcendental-rank-finding) | [Statement](../../claims/Yin_C_A0488_v1.md#statement) | All three parts, including the unrestricted group quantifier, one commuting parameter, actual rational outputs and the possible change of group. |
| [Transcendental rank finding](#transcendental-rank-finding) | [Argument](../../claims/Yin_C_A0488_v1.md#argument) | Whole proof through (1)–(6), the circuit comparison, scalar restrictions, rank limits and eigenmodules. |
| [Transcendental rank finding](#transcendental-rank-finding) | [C482](../../claims/Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Signed circuit convention, fixed integral template, positive mass, unbounded ratios and the injective Gram conclusion with torsion allowed. |
| [Transcendental rank finding](#transcendental-rank-finding) | [C128](../../claims/Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring) | Lower semicontinuity, evaluation dimensions and proper sublevels on irreducible curves. |
| [Transcendental rank finding](#transcendental-rank-finding) | [Luc22](../literature/Luc22/Yin_U001.md#the-determinant-excludes-the-kernel) | Omitted zero, circle mean and leading coefficient in the Mahler measure formula. |
| [Transcendental rank finding](#transcendental-rank-finding) | [C476](../../claims/Yin_C_A0476_v1.md#algebraic-extensions-of-the-parameter-field) | Finite extension and algebraic specialization with the independent-parameter input supplied by C488 in one variable. |
| [Transcendental rank finding](#transcendental-rank-finding) | [C347 v3](../../claims/Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | Auxiliary linearization and affiliated kernel equality for actual inverses. |
| [Transcendental rank finding](#transcendental-rank-finding) | [Str69](../../claims/Yin_C_A0488_v1.md#computing-many-copies-of-one-integer-linear-form) | Attribution of the seven products and local verification of their signed gate implementation. |
| [Transcendental rank finding](#transcendental-rank-finding) | [C351](../../claims/Yin_C_A0351_v1.md#full-polynomial-evaluations-at-a-transcendental-point) | Prior full-rank formulation for comparison only. |
| [Transcendental rank finding](#transcendental-rank-finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Normalization and comparison with the open lower-bound questions only. |
