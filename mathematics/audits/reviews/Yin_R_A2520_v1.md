---
author: Yin
---
# Finiteness of integral coefficient tuples under a capacity bound

## Finding

At 2026-12-30T12:14 UTC I independently checked the entire statement and argument of C2541 v1, including (10) and both equivalences, for Yin.
I had no role in developing the proof.
I read the fixed mathematical text and the A0006 v2 contract, then checked the specified dependencies at their uses, without prior project review findings, development discussion or author defenses.
The argument establishes the stated finiteness, effective bounds and reductions.
There is a local sign convention to make explicit when returning to integral bases, detailed below.

### Real changes and the two lattices

The two positive metrics in C2540 (2) may each have determinant one by reciprocal rescaling.
For each metric the conjugate endpoints have a real geometric midpoint by uniqueness of the positive solution and symmetry under interchanging the endpoints.
In the two eigenbases the energy is a positive sum of exponentials, hence the simultaneous midpoint has energy at most the common endpoint value.
Transposition preserves the energy infimum, and both sums in (2) have determinant at least \(c\).
At fixed \(n\), any limiting eigenvalue list along a minimizing sequence therefore realizes equality in the arithmetic and geometric mean inequality.
The slack \(c^{1/n}\le H^{1/n}<e^{2a/n}\) suffices for both sums at once.

The primitive flag of C692 uses the logarithm of the Gram determinant, which accounts for the factor of two.
On a piece of slope \(s\) in C2541 the lower volume bound for a primitive kernel gives the upper bound \(e^{rs}\) for its rank \(r\) quotient.
For a map crossing the proposed cutoff, the first nonzero source piece modulo the lower target flag maps after projection to a higher target piece.
The induced map is integral and has norm at most \(e^{a/n}\), contradicting that piece's lower volume bound.
Rational strictness thus gives \(k_{j+1}\le l_j+a/n\) for \(j<n\), also when the source step is full by complex nonshrinkage.
Summing and using the zero sums gives \(l_n-k_1\le(n-1)a/n\).
Since \(k_1\le0\le l_n\), the two endpoint inequalities put both lists in \([-a,a]\), including the singleton case.
Intersecting the flag with a subspace and projecting its increments gives the lower volume bound.
Filtering a quotient by the images of the flag gives the upper bound since the image lattice in each increment can only lose covolume on saturation.
Orthogonal quotient duality then gives the dual lower bound.

### Signs, indices and mixed products

C2540 (4) applies before its small excess assumption, with the full trace and distinct free letters.
Convexity bounds the excess by \(D_0\), and the row and column estimates give \(\|Z\|\le 2e^a\).
Squaring the factor \(2e^a+1\) and using orthogonality of the ordered reduced words gives (3) on both sides.
The fourth moment bound \(15(\mathbb E Y^2)^2\) in C2540 yields the probability \(1/60\), with probability one for zero variance.
The two sign expectations cost at most \(2B\) and \(B\), respectively.
The probability of exceeding \(360B\) is at most \(1/120\), so the intersection used in the proof is nonempty.

Each null direction costs one in \(\|M^*M-I\|_2^2\), which covers \(r=n\) immediately.
For \(r<n\), the projected source has covolume \(1/\operatorname{vol}(N\cap\Lambda)\), and the saturated image has covolume \(\operatorname{vol}(U\cap\Xi^*)\).
Comparing with the image of the projected source gives the index in (4) in the indicated direction.
The two rank \(r\) volumes are at least \(e^{-ar}\), and deleting one positive singular value from the logarithmic upper estimate costs at most \(1/2\) in its exponent.
This proves the stated lower bound for the smallest positive singular value.
On positive singular values the inverse error is \(|1-t^2|/t\), and the cokernel correction has rank at most \(r\).
Thus \(\|J-M^*\|_2\) stays bounded.
Summing the two sides of \(X_i(J-M^*)X_j\) costs at most \(e^{4a}\) in squared norm.
For \(X_iM^*X_j\), the main term uses the other ordered cross sum in (3) and the remainder uses the sign estimate after summing over \(i\).
The signs absorbed into the \(X_j\) preserve these squared errors.
This proves (5) uniformly in the number of labels for each allowed norm bound on \(L\).

### The size bound

Processing parents in order ensures that the image of every vector preceding the parent under the current map belongs to the span preceding the child, even if the earlier offer was rejected.
The projected length ratios are consequently entries at distinct positions for each map in the orthonormal list.
Every path uses distinct edges and its set of edges determines the path, giving the factor \(1/j!\) in (6).
Summing through all depths and applying the sublattice volume bound gives \(l e^{-2a}\le R_0 e^K\).
In the full dimension variant the later vertices contribute at most \((2e^{-4a-4})^{n/2}\) to the squared volume when \(n>2h\).
Comparison gives \((2-\tfrac12\log 2)n\le h\log(Cn)\), sufficient for the claimed computable bound.

For \(r=0\) the index clears each inverse, and the original squared lengths at depth \(j\) sum to at most \(C\|v\|^2K^j\).
Minimality of \(\|v\|\) gives the required depth counts without a bound on \(d\).
For all \(r<n\), \((\sum_j B_j)B_i=B_i\) gives (7).
Removing a mixed initial pair or replacing a repeated pair by (7) reduces the remaining word length, so the mixed products on the initial span generate every word.
In the invertible case the invariant span is rational and nonzero and its images lie in \(ME\), forcing full dimension.

For \(0<r<n\) the volume and length bounds give controlled bases of the kernel and the dual of the projected target.
The shortest vector projection argument uses primitivity and the factor \(\sqrt3/2\) after reducing a lift.
Thus the coordinates of the projected columns defining \(L\) are bounded integers in at most \(r\) rows.
A nonsingular square minor bounds the index above and its inverse has bounded entries by cofactors, controlling \(\|L\|\).
The empty choice works for \(F=0\).
The index \(d_1\) first clears the correction and \(d_0\) then clears the preimage in (8).
Reducing the kernel component gives (9) independently for each lift.
Appending a lift to the kernel basis gives the stated lower bound for each nonzero \(D B_i v_l\) in the projected lattice.
Together with (5) this bounds the number and lengths of the roots.

For a double lift the error is in \(N+B_iN\), already in the initial span because \(E\) contains \(N\).
Thus (6) applies even to the prefix before a failed test.
The norm recursion requires at most twice the bounded list length plus two lift steps along any tested path.
Adjoining the offending vector strictly enlarges \(F\) since some projected image is outside the old \(F\).
At most \(r+1\) passes suffice.
At exhaustion all mixed products preserve the span, hence so do all \(B_i\) by the word argument.
The successful tests put every \(X_i E'\) in \(M E'+L F\), of dimension at most \(\dim E'-r+\dim F\le\dim E'\).
The accepted vectors are lattice vectors and \(E'\supseteq N\ne0\), so rational strictness forces full dimension.

All parameter bounds above can be enlarged using rational upper estimates and positive rational lower estimates.
The factorial tail is dominated by a geometric tail beyond \(2K\), and the bounded number of passes allows iteration of the preceding bounds without computing an optimizing metric.
On each unimodular lattice the shortest vector argument now provides a basis of bounded norm in bounded dimension, and the volume bounds the inverse norm.
In the return to integer bases, read \(X_i\) with the temporary signs undone.
Indeed for bases \(T^{-1}P,SQ\) with \(P,Q\) unimodular integral, the signed matrices have coordinates \(\epsilon_i Q^{-1}A_iP\).
Multiplying each back by \(\epsilon_i\) gives the required common changes and leaves all bounds unchanged.
This local notation issue does not require allowing individual signs in the equivalence relation or changing any group substitution.
The squared norm sum bounds the absolute entry sum by integrality, hence bounds the number of nonzero labels and gives finiteness after deleting zeros.

### Consequences and source scope

Injectivity excludes a shrinking complex subspace by trace dimension.
In C2540 (8) maximality of the rational flags forces strictness on the quotient tuples, and their capacities multiply.
The gap gives exactly (10), and the injective diagonal blocks add their logarithms even with value \(-\infty\).
The unit capacity blocks contribute zero.
The common integral changes preserve the logarithm, so taking the direct sum bounds size and coefficient sum over the same group, including an identity for the empty sum when necessary.
Coincident labels may be kept formal for this reduction and collecting them only decreases the coefficient sum.

For the reverse uniform implication one may use collected coefficients and \(H=\max(1,\|A\|_{\ell^1}^{2n})\) by the identity trial.
In both converses finiteness for all injective inputs throughout the torsion-free class excludes the conditional C1114 example, whose tail has divergent logarithmic integral.
The resulting integer ranks allow one-unit rank increments for the chosen columns and then rows, yielding an injective square of the original rank.
Applying C2423 (5) to the coordinate contractions at cutoff one needs no determinant sign assumption.
The positive spectral masses agree, so integrating increasing truncated logarithms gives the asserted lower comparison, with the negative part converging monotonically as the lower cutoff decreases.
Rank zero contributes zero.
Finite maxima over the bounded integer parameters preserve effectiveness.
These are reductions for the whole class and leave the lower bounds for the surviving templates open.

The specified source interfaces suffice for these uses.
The second Wong sequence in IKQS13, arXiv v2, Definition 4, matches the comparison with the span of \(M\) and the span of the \(X_i\) by taking inverse images starting at zero.
The proof uses no algorithm from that source or estimate from C1815.
I checked the cited project results at the indicated interfaces and relied on their underlying inputs without a new audit of the transitive proofs or original publications.
I did not assess the literature search history, priority or Task completion.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2541 v1 statement](../../claims/Yin_C_A2541_v1.md#statement) | All hypotheses, quantifiers, effective bounds and consequences. |
| [Finding](#finding) | [C2541 v1 argument](../../claims/Yin_C_A2541_v1.md#argument) | Whole mathematical argument through (10) and both equivalences, with the temporary signs restored. |
| [Finding](#finding) | [C2540 v1 statement](../../claims/Yin_C_A2540_v1.md#statement) | Nonshrinkage, energy, gap and unit capacity specialization. |
| [Finding](#finding) | [C2540 v1 argument](../../claims/Yin_C_A2540_v1.md#argument) | Free trace comparison, signs, integral triangularization and rational flag factorization at their uses. |
| [Finding](#finding) | [C692 v1 rational flag](../../claims/Yin_C_A0692_v1.md#the-rational-flag-of-a-real-metric) | Primitive filtration, Gram slopes and quotient metrics. |
| [Finding](#finding) | [C1114 v1 statement](../../claims/Yin_C_A1114_v1.md#statement) | Conditional torsion-free injective example and divergent logarithmic moment. |
| [Finding](#finding) | [C2423 v1 singular counts](../../claims/Yin_C_A2423_v1.md#singular-counts) | Compression inequality for positive thresholds without the sign hypothesis. |
| [Finding](#finding) | [C1815 v1 statement](../../claims/Yin_C_A1815_v1.md#statement) | Background comparison only. |
| [Finding](#finding) | [IKQS13 U001](../literature/IKQS13/Yin_U001.md#ikqs13-u001) | Definition of the second Wong sequence for the stated pair only. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention and scope of individual and complexity-controlled lower bounds only. |
