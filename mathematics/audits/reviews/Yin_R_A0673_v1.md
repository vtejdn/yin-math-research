---
author: Yin
---

# Independent review of an algebraic equation from a single tracial approximation

## Finding

At 2026-12-16T00:55 UTC I independently reviewed for Yin the [initial C722 v1](../../claims/Yin_C_A0722_v1.md#decision-initial) at Git blob `e1c027dc16af9b3a0c0d3895c1c10eac1b1c96a9`.
I worked in a separate agent context and took no part in development or repair.
I received the fixed proposal, scope and Task versions without development discussions, drafts, defenses or prior verdicts.
I formed my initial findings from the proposal, contracts and necessary mathematical arguments before consulting earlier independent findings on those inputs.

**The argument proves that (1) implies (2) with a single tolerance for all the indicated finite levels, together with the assertions about the kernel and monicity.**
The subgroup defining \(J\) can be arbitrary.
Each level must satisfy the hypotheses for the algebra in C718 (1) and lie in \(J\).
I found no unresolved mathematical dependency at this scope.
The result assumes \(D(G)\) on one group, allows torsion and uses the canonical trace with its unnormalized matrix extension and zero omitted in the logarithm.
It gives no separation of roots or bound on the degree.
It leaves open the denominator assertion in A0005, the hyperlinear implication in A0007 and the permanence and characterization questions in A0008.
This finding assesses no Task for completion.

### Height and invariant graphs

By [C676 with R627](Yin_R_A0627_v1.md#finding), condition 2 supplies a finite nonnegative height on the actual rational subspaces with the integral inequality, complement symmetry, submodularity and invariance under group translations.
The relative inverse identity in [C417 with R359](Yin_R_A0359_v1.md#rank-limits-and-extrema) uses just the four support equations, so the approximation by left supports and continuity of finite joins and meets work over both \(\mathbb Q\) and \(k\).
Increasing nets converge to their join in rank by normality, giving the complete lattice needed here.

For each finite relaxed height take approximants in balls of radius \(1/n\) with heights within \(1/n\) of the respective infima.
Translation and complementation preserve the distances and original heights in both directions.
Applying submodularity to two such sequences and taking lower limits gives submodularity on the closure.
Repeating a single sequence gives the direct sum bound in (3).
For the other inequality in (3), the kernel is the meet with \(\ker T\) and the image projection is the left support of \(TP_W\).
Both vary continuously in rank.
The common operator norm bound and vanishing rank of differences give convergence in trace \(2\)-norm, hence convergence of continuous spectral integrals by polynomial approximation.
Cutting the logarithm off below at \(-b\) and adding \(b\) times the kernel dimension gives convergent upper bounds since ranks converge.
Letting \(b\) increase gives upper semicontinuity of the omitted-zero logarithm.
The two lower limits on the left and this upper limit on the right yield (3), so in particular an integral coordinate selection preserves finiteness of height.

The minimization in [C712 with R663](Yin_R_A0663_v1.md#invariant-approximation) works on this single rational lattice.
The intersection dimension with \(W_f\) is supermodular by inclusion of the join of intersections in the intersection with the join.
Thus after subtracting its finite infimum the objective is nonnegative, lower semicontinuous and submodular.
For losses below \(2^{-j}\) the join from \(j\) onward has loss at most \(2^{1-j}\), giving a minimizer in the decreasing limit.
The join of all minimizers is fixed by all the diagonal translations by \(A\).
Comparison with an actual approximation within \(\epsilon/2\) gives the desired strict inequality for large \(M\).

Removing the vertical part leaves the first-coordinate image unchanged since that part projects to zero.
Adjoining the horizontal complement makes the first-coordinate image dense and creates no vertical vector, since the two first-coordinate images are orthogonal.
All operations preserve finite height and invariance.
The graph projection has entries in \(J\), hence every diagonal unitary from \(J'\) preserves the graph, proving affiliation with \(J\).
Its first block column has entries \(H=(1+g^*g)^{-1}\) and \(gH\), so the product of the lower block with \(H^\dagger\) recovers \(g\) since \(H\) has full support.
The vertical part meets \(Y\cap W_f\) trivially, bounding the dimension removed by \(d(Y)-a\).
The first-coordinate map on the intersection is injective, so the added dimension is at most \(1-a\).
Their sum is bounded by \(\rho(Y,W_f)\), yielding distance less than \(2\epsilon\) to \(W_f\).
By [C699 with R650](Yin_R_A0650_v1.md#affiliated-inputs-and-numbers-of-copies), the intersection of two affiliated graphs projects to the kernel of the difference with equal dimension.
This proves (4), including \(qf=fq\) since \(q\in J\) and \(f\in Z(J)\).

### Recurrence and change of field

The matching rows use disjoint pairs, have norm at most \(\sqrt2\) and have output dimension \(d-1\).
Their contribution in (3) is at most \((d-1)\log(2)/2\), including zero for \(d=1\).
This gives (5) after dropping the nonnegative image height.
In the affiliated module the graph condition is \(y_j=gx_j\), by the support description of [C516 with R459](Yin_R_A0459_v1.md#the-two-spectral-comparisons).
The matching equations give exactly the column of successive pairs of powers, with first-coordinate left inverse.
Its image dimension is one even for unbounded \(g\).
Since \(gq=fq\) and \(qf=fq\), multiplication on the left by \(g\) carries \(f^j q=q f^j\) to \(f^{j+1}q\).
The columns agree on \(q\) for every degree and are injective there, proving (6) independently of the degree and without requiring \(q\) to commute with the coefficients.

For \(n\) copies the integral block test costs at most \(2C_0dn\) in the lower bound.
The scalar unitary splitting commutes with the doubled input projection.
Complex conjugation in the group basis fixes rational expressions by uniqueness of the relative inverse and fixes their rank limits by isometry.
Thus the two summands have equal singular distributions and the cost for the Gaussian integral test is at most \(C_0dn\).
This supplies precisely C718 (10) with \(K=\mathbb Q(i)\), \(O=\mathbb Z[i]\), \(l=2d\) and \(C_Y=C_0d\).

In [C718 (11)–(12) with R669](Yin_R_A0669_v1.md#changing-the-field-in-the-last-rows) use one copy, no old rows and one new row.
Restriction of scalars gives \(s\) copies with at most \(s\) output coordinates, so both the initial and final support traces are at most \(s\).
The common denominator costs at most \(s\log D_1\) and the evaluation change costs at most \(3s\log M_\sigma\) in the notation there.
The evaluation acts on the copy index and commutes with the identical domain projections.
Dividing by \(s\) gives (7) with a fixed additive cost independent of \(d\), also for a restriction with a kernel.

### The weighted tests

The algebra generated by \(f,\mathcal B\) is abelian since \(f\) is central in \(J\) and \(\mathcal B\) is a commutative star algebra in \(J\).
In its joint spectral model the column for \(f\) has pointwise squared norm \(N_d(f)^2\ge1\).
Dividing by \(N_d(f)\) gives an isometry onto the recurrence subspace and composition with the row gives multiplication by \(P(f)/N_d(f)\).
This proves (8) with all positive singular counts measured by \(\tau\).
The squared error bound gives \(\tau(E)\le\xi\).

In [C718 (1), (5) and (6) with R669](Yin_R_A0669_v1.md#arithmetic-and-dimensions) the finite group of linear parts preserves the common boxes and the phases preserve coefficient norms.
For fixed level and \(b\) the supports of products of at most \(d\) factors from the entries \(b_i\) fit within a linear margin in every transformed box.
Write \(n'_d,n_d\) for the invariant dimensions on the smaller and full boxes.
Multiplication by the monic factor of degree \(j\) is injective and the dimension fraction is
\[
             \frac{(d-j+1)n'_d}{(d+1)n_d}\longrightarrow\frac12,
\]
also for the singleton frequency box.
At each embedding one uses the value of the original \(b\) on the transported component.
This is a choice of complex subspace at that embedding and requires no field action on \(b\) or \(f\).

For a unit coefficient vector the pointwise Euclidean norm of the coefficients in \(Y\) is \(\exp(o(d))\) by the polynomial number of frequencies and the fixed orbit sizes.
On the good event \(|b_i|\le2\), reversal and truncation of the reciprocal of \((1-b_iY)^j\) cost at most \(2^d\binom{d}{j}\) in coefficient norm by the sum of absolute coefficients.
The evaluation is bounded there by
\[
     \sqrt{d+1}\,2^{2d}\exp(o(d)-20a_0\lfloor d/2\rfloor)
                    \le e^{-a_0d}
\]
eventually, using \(|f|\le1\).
On \(E\) the weight \(e^{-3a_0d}\) suffices even on the full coefficient space.
The resulting norm bounds apply on the joint spectrum without identifying \(f\) with a function of the base point.

C718 (13) therefore applies with every extension active and fraction \(1/4\).
The small norm rate \(a_0/8\) absorbs the fixed sum over components at rate \(a_0/16\), and the coefficient bound \(e^{a_0d}\) absorbs the fixed lift and component factors at rate \(2a_0\).
The lifted row has one fixed common denominator by (5) of C718.
A nonzero vector over the order stays nonzero under each embedding.
The transported basis remains independent and distinct components stay disjoint.
This proves all parts of (9).

### Spectral counts and conclusion

I checked the local dimension comparison in [C721](../../claims/Yin_C_A0721_v1.md#testing-a-root) directly at Git blob `64cb5e4502766267774d16c6fea623a9202192cb`.
For two rows at rank distance \(h\), intersect the singular subspace strictly above \(t\ge0\) for the first row with the kernel of the difference.
This loses at most \(h\) in dimension and has zero intersection with the second singular subspace at or below \(t\) by the norm inequalities.
Exchanging rows proves the count bound in both directions, including at zero.
This argument uses no conclusion about conditional root weights.

Off \(E\), (9) bounds the mass above \(e^{-ua_0d}\) by \(e^{-2(\lambda-u)a_0d}=e^{-\lambda a_0d}\).
Changing the projection in the row costs at most \(2\epsilon\) in each count by (6).
The positive count is at least \(r_\gamma-2\epsilon\).
Charging \(-u\) on this positive mass and at most \(2+u\) extra above the threshold gives (10), with no charge at zero.
The lower bound (7) and boundedness of each test exclude any negative infinite summand.

The errors \(\epsilon,\xi\) can first be chosen for the prescribed \(\delta\), then \(g,C_0\) and \(a_0\), fixing \(\beta\) before the level or approximation is given.
Only the vanishing terms \(C_* /(a_0d)\) and \((2+u)e^{-\lambda a_0d}\) remain after the two errors below \(u\delta/4\).
The average rank is strictly below \(\delta\), so some embedding gives (2) while retaining nonvanishing as a polynomial on every component.
The kernel projection is \(1-P(f)^\dagger P(f)\) for that polynomial, hence belongs to \(E_k(G)\) and commutes with \(f,\mathcal B\) by spectral calculus.
A nonzero Laurent polynomial has Haar-null zero set by successive one-variable root counts, including the constant case on the trivial torus.
Thus each component leading coefficient is invertible there as an affiliated operator.
After division by that coefficient one may multiply each component relation by \(Y^{d_{\max}-d_i}\) for its degree \(d_i\) and their maximum \(d_{\max}\).
This gives a single monic relation on \(p\) even if some component of \(p\) vanishes.

### Source coverage

I matched the independent relationships and versioned bindings above to the arguments used.
With LF endings, restoring the initial selector and omitting the later decision reproduced the recorded candidate hashes of C516, C676, C699 and C712.
For C718 this also required restoring the shorter reference to (2) before (9).
R669 expressly retained the commutation hypothesis now spelled out there, and C722 does not use that restricted rank formula.
I compared the C417 operations directly with R359.
I found no outstanding source identification at the reviewed scope.

I checked the following primary passages and accepted them at the indicated scope without a full review of their proofs.

* [Jaikin-Zapirain, journal edition, pp. 476–479](../../literature/pdf/JZ19.pdf#page=13), Propositions 3.2 and 3.4 and the matrix discussion in §3.4, agree with the [existing inspection](../literature/JZ19/Yin_U001.md#regular-closure-definitions).
  The involution is positive definite, and each finite rational expression is supported on a finitely generated subgroup whose right cosets give identical copies of the operators.
* [Anantharaman and Popa, author draft, Corollary 3.2.2, pp. 53–54](../../literature/pdf/AP18.pdf#page=59) gives the probability model for the abelian algebra in its faithful normal trace representation.
  The trace cyclic space is separable since \(f\) and the countable orbit basis generate the algebra, even for uncountable \(G\).
  [Definition 7.2.2, Propositions 7.2.3–4 and the graph calculation, pp. 103–104](../../literature/pdf/AP18.pdf#page=109) give the affiliation and support conventions.
  [Theorem 7.2.8 and Example 7.2.9, pp. 105–106](../../literature/pdf/AP18.pdf#page=111) cover the affiliated operations and measurable inverses.
* [Vaughan, The Geometry of Numbers, Theorem 3.8, p. 4](../../literature/pdf/VauND.pdf#page=4) is Blichfeldt's principle used in C718 (13).
  The product of disks is measurable and its logarithmic volume gain of order \(dN\) dominates the \(O(N\log(2N))\) losses and \(O(N)\) logarithm of the order lattice covolume at this fixed level.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0722_v1.md#decision-initial) | Fixed proposal and declared inputs at the specified blob. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0722_v1.md#statement) | All group, coefficient, level and accuracy quantifiers, (1)–(2), kernel and monicity. |
| [Finding](#finding) | [Graph](../../claims/Yin_C_A0722_v1.md#a-graph-of-finite-height) | Full proof of (3)–(4) including relaxation, minimization, graph conversion and affiliation. |
| [Finding](#finding) | [Recurrence](../../claims/Yin_C_A0722_v1.md#restricting-to-the-recurrence) | Full proof of (5)–(7), degree-independent distance, Gaussian integral tests and field costs. |
| [Finding](#finding) | [Polynomial](../../claims/Yin_C_A0722_v1.md#a-polynomial-small-on-most-of-the-spectrum) | Full proof of (8)–(9), weighted restrictions, margins, reversal and all embeddings. |
| [Finding](#finding) | [Trace](../../claims/Yin_C_A0722_v1.md#trace-estimate-and-choice-of-constants) | Full proof of (10), both thresholds, averaging, choice of constants and conclusion. |
| [Finding](#finding) | [C676](../../claims/Yin_C_A0676_v1.md#statement) | Condition 2 under the single-group bound, submodularity and translations. |
| [Finding](#finding) | [C712](../../claims/Yin_C_A0712_v1.md#approximating-invariant-subspaces) | Rank relaxation, upper semicontinuity and the proof of (5) on the rational lattice. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#operations-and-limits) | Rank continuity, support approximation and complete projection lattices. |
| [Finding](#finding) | [C699](../../claims/Yin_C_A0699_v1.md#the-formula-with-three-copies) | Distance of graphs and recovery from the projection blocks. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Affiliated column images, kernels and left supports. |
| [Finding](#finding) | [C718 level](../../claims/Yin_C_A0718_v1.md#statement-at-one-level) | The hypotheses and tracial decomposition (1). |
| [Finding](#finding) | [C718 lifts](../../claims/Yin_C_A0718_v1.md#uniform-denominators-and-coefficient-conjugation) | Orbit bases, (5), denominators and transport. |
| [Finding](#finding) | [C718 dimensions](../../claims/Yin_C_A0718_v1.md#size-of-the-invariant-spaces) | Common boxes, linear margins and (6), including lattice rank zero. |
| [Finding](#finding) | [C718 tests](../../claims/Yin_C_A0718_v1.md#matrices-at-all-embeddings) | Laurent support and (10)–(13) for one output row and all active embeddings. |
| [Finding](#finding) | [C721](../../claims/Yin_C_A0721_v1.md#testing-a-root) | Spectral count comparison alone, verified directly at zero and positive thresholds. |
| [Finding](#finding) | [Jaikin-Zapirain](../../literature/pdf/JZ19.pdf#page=13) | Sections 3.2–3.4 and Proposition 3.4 on p. 479 for matrix regularity and relative inverses. |
| [Finding](#finding) | [Joint spectrum](../../literature/pdf/AP18.pdf#page=59) | Corollary 3.2.2 on the trace cyclic space. |
| [Finding](#finding) | [Affiliation](../../literature/pdf/AP18.pdf#page=109) | Definition 7.2.2 and Propositions 7.2.3–4 for supports and graphs. |
| [Finding](#finding) | [Affiliated operations](../../literature/pdf/AP18.pdf#page=111) | Theorem 7.2.8 and Example 7.2.9. |
| [Finding](#finding) | [Vaughan](../../literature/pdf/VauND.pdf#page=4) | Theorem 3.8 for the simultaneous lattice argument. |
| [Finding](#finding) | [A0005 v1](../../tasks/Yin_T_A0005_v1.md#contract) | Comparison with the bounded torsion rank assertion only. |
| [Finding](#finding) | [A0007 v4](../../tasks/Yin_T_A0007_v4.md#contract) | Determinant convention and comparison with hyperlinearity only. |
| [Finding](#finding) | [A0008 v2](../../tasks/Yin_T_A0008_v2.md#contract) | Single-group hypothesis and limits for both characterization questions. |
