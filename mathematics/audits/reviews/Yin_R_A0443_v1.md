---
author: Yin
---

# Independent review of fixed matrix size and polynomial determinant loss

## Finding

At 2026-12-13T21:55 UTC I concluded for Yin that the whole [argument](../../claims/Yin_C_A0500_v1.md#argument) establishes the [statement](../../claims/Yin_C_A0500_v1.md#statement) of [C500 v1](../../claims/Yin_C_A0500_v1.md#decision-initial) under its half projection hypothesis.
The initial candidate dated 2026-12-13T21:50 UTC had unfiltered Git blob hash `c5960070ba69281445af4d01bba0a4df04bc7c26`.
The six declared inputs were unchanged from commit `0d283714daeca2bbdb2d341d59a806ae35f3d934` at inspection.
I worked in a separate agent context and took no part in developing or repairing the proof.
I received the fixed candidate locator, the scope and the review instructions without the development discussion, an author defense or a prior verdict.
I formed my first findings from the candidate, the contracts and the cited mathematics before consulting the reviews of the inputs and R405 for format.
This finding covers the conditional implications for [A0001](../../tasks/Yin_T_A0001_v1.md#contract) and the complexity question of [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract).
It makes no Task decision.

### Half projection and overlapping conditions

I checked the equivalence in C491 against [R433](Yin_R_A0433_v1.md#finding) and the selected case of [C414, (4)](../../claims/Yin_C_A0414_v1.md#a-computable-list-of-expressions-for-projections) against [R356](Yin_R_A0356_v1.md#fixed-word-problem).
The range input covers arbitrary rectangular complex failures, including irrational nullity.
At the first successful index seven copies of the interval system give nullity \(7/14\), and the free row and complementary positive elements give the actual rational projection in a finitely generated torsion-free group.
Conversely the affiliated pivot in a realization of that projection adds its integer size to rank \(1/2\), unchanged by clearing a nonzero scalar denominator.
Thus one projection expression can be fixed before the input group, size and matrix.

The groups implementing permutations project onto free groups or free abelian groups, with torsion-free direct products as kernels.
This excludes torsion even when the permutations have finite order.
The right cosets in C373 replicate each subgroup action and the trace samples the identity coset, preserving spectral projections and all actual inverse gates.
Consequently the commuting bits on the base have the product trace after extension.

The difference of the two counts is \(n\), the largest possible difference on the two disjoint sets of size \(n\).
This forces all bits on \(L\setminus B\) to be one and all on \(B\setminus L\) to be zero.
The remaining count is central.
At most half the mass has absolute deviation at least \(n\) by the variance \(n^2/2\).
The largest atom among the \(2n-1\) integers at smaller deviation therefore has mass at least \(1/(4n)\).
With \(128k\le 4^n\le512k\) this gives (4), also for \(k=1\).

Given a string satisfying \(Q_j\), the second uniform subset meets only zeros with probability \(\binom{n^2+n}{n}/\binom{2n^2+n}{n}\).
The unused extra bits add a factor \(2^{-n}\) after averaging over strings.
The ratio is at most \(2^{-n}(1+1/(2n+1))^n\le2^{1-n}\).
Counting ones gives the same estimate for the \(F_i\).
At multiplicity \(a\ge1\) the excess \(a-1\) is at most \(\binom a2\).
The expected sum of the two excesses is therefore at most \(2k(k-1)\theta4^{-n}\le k\theta/64\).
One choice realizes (5) for both families together, independently of the threshold.
No independence between the two families is required.

### Compression and both nullity subtractions

Since \(w_i\) preserves \(T\), \(v_j\) preserves \(S\) and the input coefficients commute with both, each compressed summand is \(w_i\pi A_{ij}\pi v_j^{-1}\).
This gives (6) with the adjoint on \(V\).
The support of \(\sum Q_j\) is the join, so the closed range of \(V^*\) has codimension \(d_V\) inside the \(k\) copies of the \(\pi\) space.
The analogous kernel dimension for \(W\) is \(d_W\).
Restricting the middle map to that closed range can cost at most \(d_V\) in rank, since the image of its orthogonal complement has dimension at most \(d_V\) after closure.
Continuity permits replacing the actual range by its closure here.
The last map costs at most \(d_W\) by intersection with its kernel.

Writing \(\nu_A\) for the kernel dimension, the projection \(E\) in C500 has trace \(\theta(\nu_A+b_A(u))\) by the direct product with \(G\).
The preimage of \(E\) under \(V^*\) has dimension at least \(1-k\theta+\theta(\nu_A+b_A(u))\).
Both row norms are at most \(\sqrt{k}\), so (6) has norm at most \(ku\) on this subspace.
Projection onto the spectral space up to \(ku\) is injective there by the strict reverse inequality above \(ku\), as in C448.
Subtracting at most \(1-\theta(k-\nu_A)+d_V+d_W\) for the zero atom gives (7), with the upper endpoint included.

For \(M\), the second row forces the first input into \(S\) at zero.
The first row then forces \(TX\xi=0\) and determines the component of the second input in \(1-T\) as \(-C_L^\dagger X\xi\).
The remaining component in \(T\) is arbitrary.
At every cutoff \(v\ge0\) the displayed graph in C500 has bounded inverse onto its parameters by the first coordinate and the \(T\) projection of the second.
Its image is closed, with dimension equal to the sum of the parameter dimensions.
The output is \((Z\xi,0)\), while the input norm dominates \(\|\xi\|\).
The exact kernel description cancels the free \(T\) component and the kernel inside \(S\).
All positive spectral mass of \(|Z|\) lies inside \(S\), proving \(b_M(v)\ge b_Z(v)\).

### The three cyclic shifts and the integral realization

For each application of the power formula the shift degree fixes both the marker expression and the input, even on the complement of the previously selected space.
In particular \(\rho\) has row degree zero, so the outer row character fixes \(F^*F\).
It multiplies the corresponding advance \(UK(I-Q_0)\) by an arbitrary unit scalar.
If \(I-UK(I-Q_0)\) had nonzero kernel, arbitrarily many distinct eigenvalues of the advance would have eigenspaces of the same positive dimension.
The map summing any finite family of these kernel spaces is injective by applying the interpolation polynomials to the eigenvectors.
This contradicts the finite total dimension, also for the \(2\times2\) inputs.
Zero kernel gives an affiliated unit by polar decomposition and finiteness.

On the preceding reducing space the sum of all sectors with one marker is shift invariant.
There the advance stops at the last position and only degree \(b-1\) reaches it from the first.
The factor \(U^{1-b}\) cancels the shift, and the rightmost marker kills the other starting sectors.
Thus the first sector reduces the evaluated expression, although it need not reduce the shift itself.
Using C491 with \(r\) rows gives a reducing event of trace at least \(1/(32r^2)\).
On that sector, expanding \((\rho p_{00})^r\) and taking its adjoint times itself leaves exactly the product of the first row bits.
The new rows are independent there.
The further factor \(\delta(1-\delta)^{m-1}\) is at least \(1/(8m)\) since \(1/(4m)<\delta\le1/(2m)\).
Both count expressions use this same event, so its trace enters only once.
The left factor \(R^{-m}\) removes the whole translation, and the strictly upper triangular entries add the \(m\) conjugates \(R^{-l}p_{j_0}R^l\) with \(0\le l<m\).
These visit the specified positions once even though the two cycles overlap.
The event is in independent auxiliary factors, so the restricted singular mass is exactly its trace times that of \(M\).

The linear systems of C347 use only actual inverses, with each enlarged pivot invertible by elimination of the preceding pivot.
The construction and the unbounded comparison in C491 apply without the soficity or bounded final output used elsewhere in C347.
For a cutoff projection \(P'\) of \(|\mathcal M|\) on \([0,v]\), the auxiliary graph column has top block \(P'\) and is unchanged by right multiplication by \(P'\).
Its right support is therefore \(P'\).
On its domain the bounded full matrix \(Y/a\) gives the restriction of \((\mathcal M P',0)^{\mathsf T}\), bounded by \(v\) times the graph norm.
The estimate passes to the closed image of dimension \(\operatorname{Tr}P'\).
Affiliated pivot elimination preserves nullity, giving \(b_Y(av)\ge b_{\mathcal M}(v)\) after subtraction.

Each changing group power is one group element.
The finite expression for \(p\) and the number and sizes of all gates are fixed.
The direct entries \(X\) and the two integer thresholds need no auxiliary equations or new denominators.
Thus the size \(h\) and integer clearing factor \(a\) are fixed and the coefficient norm is \(O(\|A\|_{\ell^1}+m)\).
The estimates above give the lower bound \(\tau(\Pi)k\theta(b_A(u)/k-1/64)\) at \(aku\).
For \(b_A(u)/k\le1/32\) nonnegativity suffices.
Otherwise (4) and (8) give (1) since \(nmr^2=O(H(k))\) and \(m=O((1+\log k)^2)\).
The matrix and the constants are independent of \(u\).

### One group and the asymptotic bounds

I checked C480 against [R422](Yin_R_A0422_v1.md#torsion-free-polynomial-loss).
The two kernel restrictions there leave dimension at least \((d-1)t-2b\ge k_N(1-2/d)\) since \(k_N=dt+b\) and \(3b\le t\).
Both the matrix and its adjoint act by \(-d^4/q_N\) there, giving the positive singular value used in C500.
The central binomial estimate gives \(\log q_N\ge N\log 2-\log(N+1)-\sqrt N\log N\ge N/2\) eventually.
Since \(k_N\le N^{1242}\) and \(d^4\le N^{1/4}\), the new threshold is at most \(e^{-N/3}\) for large even \(N\).
The fraction \(1-2/d-1/32\) is eventually bounded below by a positive constant and \(H(k_N)=O(H(N))\).
The resulting mass contributes at most \(-c_2N/(3H(N))\).
With fixed \(h\) and coefficient norm \(O(N^{10000})\), the positive part is \(O(\log N)=o(N/H(N))\).
This proves (2) even if some negative integrals are infinite.

Only the groups for these countably many \(A_N\) need be combined.
They are finitely generated, and their restricted direct sum is countable and torsion-free.
In C414 with trivial central subgroup, projection of the free product onto the free factor detects freeness of both lists by alternating powers.
Thus the list identification is an isomorphism, and HNN normal form embeds the base.
Reduced powers of a cyclically reduced word of positive stable-letter length exclude new torsion.
The letters \(b,t\) recover \(a=t^{-1}bt\) and then all numbered generators by the displayed recovery words.
These algebraic steps require no computability hypothesis on the groups.
Inclusion preserves coefficient norms by injectivity and spectral measures by right cosets.

The largest even integer below or equal to \((x/C)^{1/10000}\) is comparable to \(x^{1/10000}\) and has \(H(N)\le H(x)\) for large \(x\).
This proves (3) on the same \(J\) and in the same size \(h\).
Its rate dominates every indicated power and the logarithm, so group and size dependent constants cannot avoid the stated contrapositives.
Projection onto the free letters distinguishes the ordered pairs in \(X\), and the direct factor \(G\) distinguishes their coefficients.
In particular the direct entry retains the full norm, which grows at least as \(k_N\) for C480.
The conclusion leaves bounded coefficient norm, divergence for a single matrix and the case where \(\mathsf A\) holds unresolved.

### Source coverage

I found no missing substantive source input.
I reused the checks in [R390](Yin_R_A0390_v1.md#injective-determinants) for Lück's group variational comparison on printed pp. 73–74 and in R356 and R433 for Diekert and Weiß, arXiv:1307.8297v3, pp. 22–26, on HNN embeddings and torsion.
I used the existing independent coverage of the range and modular construction inputs at the scopes recorded in R356 and R422.
I checked their applications here without re-auditing the underlying external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A0500_v1.md#decision-initial) | Fixed candidate and its declared inputs at the revision above. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0500_v1.md#statement) | Half projection hypothesis, (1)–(3), uniformity in the cutoff and both implications with group and size dependent constants. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0500_v1.md#argument) | Whole proof including both counts, overlaps, graph comparisons, gate domains, size, norm, trace, group and asymptotic quantifiers. |
| [Finding](#finding) | [C491](../../claims/Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Equivalence of the projection hypothesis, (4)–(5) for independent inputs, global inverses and comparison for unbounded outputs. |
| [Finding](#finding) | [C373](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Right coset preservation of spectral measures and all actual affiliated gates. |
| [Finding](#finding) | [C448](../../claims/Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) | Comparison on closed subspaces with the threshold included, followed by subtraction of zero atoms. |
| [Finding](#finding) | [C347](../../claims/Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | Actual auxiliary systems, fixed rational coefficients and affiliated pivot elimination. |
| [Finding](#finding) | [C480](../../claims/Yin_C_A0480_v1.md#decision-reviewed-torsion-free-loss) | Fixed torsion-free group, common reducing subspace, large prime product and size and norm bounds for every sufficiently large even index. |
| [Finding](#finding) | [C414](../../claims/Yin_C_A0414_v1.md#the-common-ambient-group) | Countable embedding with trivial central subgroup and torsion-freeness, independently of the word problem assertions. |
| [Finding](#finding) | [Half projection in C414](../../claims/Yin_C_A0414_v1.md#a-computable-list-of-expressions-for-projections) | Selected case of (4) used through C491. |
| [Finding](#finding) | [A0001](../../tasks/Yin_T_A0001_v1.md#contract) | All complex rectangular matrices and torsion-free groups. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Summed trace, omitted zero, coefficient norm and the scope of the complexity question. |
