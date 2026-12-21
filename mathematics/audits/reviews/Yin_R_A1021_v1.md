---
author: Yin
---
# Independent review of coefficient restrictions and scalar oscillation

## Finding

On 2026-12-21T10:38 UTC I found that the arguments establish both statements at their full stated scope.
I reviewed C1063 v1 at Git blob `8470c1034749411420e0b4ed58557ab52eac6559` and C1065 v1 at Git blob `4a3b189e617fb30683e31a58d461564ac9e4c1be`.
I was a separate agent for Yin with no role in developing either proof.
I worked from the fixed statements, arguments, source passages and mathematical inputs, without the authors' discussions.
I formed my initial findings before reading the assessment rows and [R1019](Yin_R_A1019_v1.md#finding).
This review makes no decision on completion of A0009.

### The two original algebras

The shift and its adjoint generate every matrix unit using the defect at the first site.
Acting on that site gives all finitely supported vectors for both algebras, and the finite compressions of any bounded operator converge strongly to it.
For a fixed finite system over \(\mathcal A_0\) one cutoff works for every entry.
The restriction of the repeated scalar matrix to the orthogonal complement of its kernel has a bounded inverse from its range, with one bound for all copies.
Thus the stacked range is closed and its vertical part is \(C\ker S\).
Inverting a square invertible system preserves the same finite and repeated blocks.
At each fixed matrix size, approximants \(W_k\) to an isometry in the norm closure satisfy \(W_k^*W_k\ge I/2\) eventually.
The square blocks are then invertible with inverse norms at most \(\sqrt 2\), so conjugating \(W_k^*W_k-I\) by \(W_k\) proves surjectivity in the limit.

For \(\mathcal A_1\) the word lengths bound both the bandwidth and the exceptional sites independently of the scales.
The forcing vector is finitely supported for every original mark.
After grouping the tail, the lower bound \(vI\) gives the minimizing remainder at fixed first block and persists on the reduced finite space.
Fixing two successive blocks gives (2) for \(X\) by translation of the tail.
Summing (2) for a feasible \(Y\) cancels every interior \(Y\) term and leaves the lower bound \(\langle w_1,Yw_1\rangle\) on the tail energy.
Density and minimization give \(Y\le X\), which verifies the largest solution requirement even for singular off-diagonal blocks.
Thus both the largest solution and the attained minimum in (3) admit first-order descriptions in finitely many real variables.
With no variables the cost is constant.

I checked [Coste, October 2002, Theorem 2.6, p. 28](../../literature/pdf/Cos00--october-2002.pdf#page=29) and accept its first-order formulation with arbitrary real parameters.
I read its deduction by projection and complementation without auditing the projection theorem.
[Dritschel and Rovnyak, Definition 3.1 and Lemma 3.3, pp. 7–9](../../literature/pdf/DR10--author-survey.pdf#page=7) give the maximality and successive block descriptions.
The survey refers elsewhere for the lemma's proof.
The minimization and telescoping in C1063 establish the needed test directly.

For each fixed threshold the finitely many polynomial signs stabilize on the two exponential paths in the two lexicographic orders of \(r,-s\) and \(-s,r\).
This transfers the strict bounds on either side of the respective iterated limits.
On the power paths, combining equal exponents before taking a leading term accounts for exact cancellations even for real exponents.
Stabilization at each threshold forces convergence of the bounded costs.
The square roots are distances to a fixed range at each scale, with Lipschitz constant one independent of the scales.
This extends convergence and the two endpoint formulas to all vectors.
Semialgebraicity was claimed only for original marks.

In the scalar example the only square summable constant sequence is zero, and the ramps have exactly \(N\) differences of size \(1/N\).
The one-coordinate minimization gives \(a^2-va-uv=0\) with \(a>0\), hence \(a/(1+a)\to1/2\) on the balanced path.
In the norm closure, the construction in C1061 gives a diagonal series and a first-row series with tail norms \(\sup_{i>n}s_i\) and \((\sum_{i>n}c_i^2)^{1/2}\).
Both tail norms tend to zero, and the defect fixes the chosen mark.
The recursive bounds in C1061 give subsequential values \(0\) and \(1\) for each prescribed sequence, with the pair allowed to depend on that sequence.

### The finite summand and the lower bound

I checked the [Anantharaman–Popa draft](../literature/AP18/readme.md#yin-edition) at [§§2.2–2.4, pp. 31–38](../../literature/pdf/AP18.pdf#page=37) and [§6.1, pp. 83–84](../../literature/pdf/AP18.pdf#page=89).
I accept the bounded functional calculus, polar supports, projection lattice operations, Theorem 2.3.1, Lemmas 2.4.6–2.4.7, Theorem 2.4.8 and Lemma 6.1.3 at their stated hypotheses.
I checked the arguments for bounded strong approximation, comparison on central pieces and extension of partial isometries, without reauditing the spectral theorem.
The unit ball approximation works for a possibly nonunital subalgebra and for its selfadjoint part.
Only finitely many vectors have to be approximated simultaneously at each step.

In a finite corner the unitary extension gives norm approximation by invertibles.
Perturbing the pivot and then the Schur complement works at every finite matrix size since the second perturbation changes only the lower right block.
Invertibles sufficiently close to an isometry have uniformly bounded inverse norms, forcing that isometry to be unitary.
On each central piece given by comparison, the orthogonal sum of two finite projections is equivalent to a subprojection of two copies of the larger one in the matrix algebra.
Finiteness also passes to a sum on disjoint central pieces since any nonzero defect survives on one of them.
These facts justify the largest finite central cuts used throughout.

For a remaining projection infinite on every nonzero central piece of \(y\), maximal disjoint defect supports cover \(y\).
The isometries on these pieces sum strongly in the corner, and successive translates of the defect are orthogonal with the same central support.
Every nonzero remainder of the least projection fixing \(y\eta\) admits a nonzero subprojection equivalent to part of the defect.
Minimality gives strictly positive vector weight on each such nonzero piece, so a disjoint decomposition uses at most countably many pieces.
The countable supply of translates therefore suffices for all the requested copies without separability.
The zero vector support requires only zero partial isometries.

The cutoffs vanish at zero, so their values belong to \(D_n\).
A continuous cutoff inside the plateau of \(g_i\) controls the distance to the range of \(\pi_i\) on the specified vector.
The proof never requires strong continuity of a discontinuous spectral projection.
Since \(k_i\in\mathbb CI+D_n\), the next compressed algebra stays in \(D_n\).
Inversion on the cuts \(1_{[1/l,1]}(k_i r_n)\) gives the whole compressed corner in the weak closure as these projections increase to \(r'_i\).
The removed projections are orthogonal, so \(r_n-r'_i\le r'_j\) for \(i\ne j\).
A common nonzero central piece of \(e_i,e_j\) would make both parts of \(r_n=r'_i+(r_n-r'_i)\) finite there.
Disjointness thus bounds the smallest loss by \(\|\eta\|^2/m\), and the sum of all losses is at most \(\varepsilon\).
The identity \(f_nk_i=0\) gives orthogonality at every later stage.
Centrality of \(y\) permits both approximation errors to be cut down to \(yH\), yielding the stated \(2/n\) bound.

The two series converge in norm to contractions, and the orthogonality identity with \(s_i>0\) gives \(C\ker S=0\).
At \(j_n\) the trial vector has output \(a_n\xi_n\) and total penalty at most \(2\|\eta\|^2/n^2\).
At \(l_n\) the later choices bound the tail sum by \(2^{-n}\), while the initial sum is at most \(1/n\).
Writing \(\delta_n=1/n+2^{-n}\), the triangle inequality followed by Cauchy–Schwarz bounds \(\|\eta\|^2\) by \(1+\delta_n\) times the objective for every input.
Hence this subsequence tends to \(\|\eta\|^2\) and the oscillation is at least \(\|y\eta\|^2\).
Letting the loss tend to zero suffices for the supremum.

For the upper bound I checked the relevant argument of C1061 directly.
The constraint estimate uses coercivity \(v\) before removing the variable penalty and \(1\) on the closed relation in the reverse order.
The polar comparisons identify the closed relation with the subspace obtained by replacing its vertical \(F\) by \(E\).
Stable finiteness forces equality, and the monotone bounds between the two iterated limits apply to arbitrary vectors without cyclicity.
Thus the finite summand contributes a convergent term, leaving at most \(\|z_\infty\eta\|^2\) of oscillation.
The least squares identity used in C1061 also follows at arbitrary vector targets from the two vanishing residuals of [C1060](../../claims/Yin_C_A1060_v1.md#two-bounds-from-affine-substitutions).
I checked that the mathematical passages of C1060 and C1061 agree with the inputs of R1019 after accounting for the later assessment rows.

A central projection killing \(\Omega\) kills the dense space \(B\Omega\) under cyclicity.
Polarization on \(A\Omega\) determines the projection because this is also a dense complex linear space.
The lower bound \(v_j I\) gives norm continuity of the inverse at each fixed \(j\), as needed for coefficient approximation before taking oscillation.
There is no uniform approximation in \(j\) assumed here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1063 statement](../../claims/Yin_C_A1063_v1.md#statement) | Both original coefficient tests, adjoining inverses, semialgebraicity, common paths, scalar examples, norm and weak closures. |
| [Finding](#finding) | [C1063 argument](../../claims/Yin_C_A1063_v1.md#argument) | Full argument including the largest solution, threshold comparisons, extension to arbitrary vectors and matrix isometries. |
| [Finding](#finding) | [C1061 decision](../../claims/Yin_C_A1061_v1.md#decision-reviewed-singular-limits) | Iterated distances, joint criterion and defect construction for each prescribed sequence as used in C1063. |
| [Finding](#finding) | [Coste, Theorem 2.6](../literature/Cos00/readme.md#ordered-real-field) | Real quantifiers for the graph and threshold sets with arbitrary real parameters. |
| [Finding](#finding) | [C1063 sources](../../claims/Yin_C_A1063_v1.md#sources-and-scope) | Toeplitz Schur complement comparison and the direct proof of the required finite test. |
| [Finding](#finding) | [C1065 statement](../../claims/Yin_C_A1065_v1.md#statement) | Exact supremum for all vectors and prescribed sequences, restriction to zero exact outputs, cyclic criterion and recovery. |
| [Finding](#finding) | [C1065 argument](../../claims/Yin_C_A1065_v1.md#argument) | Full proof including the projection arguments, orthogonal coefficients, subsequences, upper bound and order of limits. |
| [Finding](#finding) | [C1061 finite case](../../claims/Yin_C_A1061_v1.md#what-stable-finiteness-forces) | Polar comparison and joint convergence on the finite central summand without cyclicity. |
| [Finding](#finding) | [Kaplansky density](../literature/AP18/Yin_U001.md#ap18-u001) | Selfadjoint contractions in the successive subalgebras and contractions approximating the adjoint partial isometries in \(B\). |
| [Finding](#finding) | [C1065 projection facts](../../claims/Yin_C_A1065_v1.md#sources-and-scope) | Central support, equivalent subprojections, comparison, finiteness and unitary extension in the AP18 draft. |
