---
author: Yin
---

# Independent review of the passage from one parameter on direct powers to complex coefficients

## Finding

At 2026-12-13T20:27 UTC I concluded for Yin that the complete [argument](../../claims/Yin_C_A0489_v1.md#argument) establishes all three parts of the [statement](../../claims/Yin_C_A0489_v1.md#statement) in the [initial decision of 2026-12-13T20:24 UTC](../../claims/Yin_C_A0489_v1.md#decision-initial).
The unfiltered worktree file had Git blob hash `34876992e17dcc53b4fd42f41bfe5b7d59d3f95a`.
I worked in a separate agent context and took no part in development or repair.
I received the fixed candidate locator, the review scope and instructions without proposer dialogue, defenses or prior conclusions on C489.
I formed my first findings from the candidate and the mathematical inputs before consulting the earlier reviews of those inputs.
I found no unresolved mathematical premise in the stated implications.
The determinant-class premise of part 3 and the algebraic rank lattices remain assumptions.
This finding makes no Task completion decision.

### Algebraic extensions and exceptional fibers

The graph linearization in the last variable adds a fixed number of input coordinates with uniquely determined values, so it adds a constant to rank for every parameter, including a singular fiber.
Constant polynomials need no new coordinates.
For \(n=0\) the tuple lies in \(k^s\) and its variety is a point.

For \(I_n\Rightarrow J_n\), the finitely many entries of \(a\) generate a finite separable extension over \(k(x)\).
The leading coefficient, discriminant and denominators defining \(U\) are nonzero at \(x\) by independence.
The primitive equation stays irreducible over \(\mathbb C\) because a factorization with specified nonzero leading terms would specialize to one over the algebraically closed constants.
After substitution, division by \(f\) commutes with the finite expansion of complex coefficients in a \(k\)-linearly independent list.
The remainder vanishes on all \(b\) distinct roots throughout \(U\), hence identically.
Clearing denominators in \(X\) separates the list coefficient by coefficient.
This proves the claimed density of the image in \(V_a\), so the latter is irreducible.
Restricting to algebraic base points in \(U\) gives the same density, since the base points are Zariski dense and all the roots above them are algebraic.

For each fixed \(\eta>0\) the pullback of the sublevel at \(r-\eta\) lies in a proper closed subset of the cover by C128.
A polynomial vanishing there without vanishing identically on the cover is coprime to \(f\) over \(\mathbb C(X)\).
The cleared Bézout identity thus excludes a proper base locus for **all** the roots at once.
The power basis changes to evaluation at the roots by an invertible scalar matrix, so the supremum of the sum is \(br\) on \(U\).
After clearing denominators \(I_n\) makes that sum at least \(br\) at \(x\), where each summand is bounded by \(r\).
This proves maximality on each branch without assuming any prior invariance between branches.

Fourier transformation on a finite product of circles gives the integral of the fiber ranks, since the kernel projections are limits of bounded resolvent functions of the Gram matrices.
Clearing Laurent monomials preserves rank on the torus and on the complex torus.
C128 and the finite root bound in successive variables identify the integral with the complex supremum.
Zariski density gives the same supremum over algebraic coordinates at each fixed \(z\), so the two suprema can be interchanged in the proof of \(P(J\times\mathbb Z^{a_0})\).

For the induction step the supremum over \(Y\) at each independent real \(x\) equals the global \(r\), since a fixed near-maximal pair can first be perturbed in \(Y\) to an algebraic value and then compared by \(I_n(G)\).
For a sublevel at \(\rho<r\), a component with dense projection cannot satisfy a nonzero equation in \(X\) alone.
An irreducible factor \(H\) vanishing on it therefore has positive \(Y\)-degree, and an equation coprime to \(H\) would give a forbidden equation in \(X\) by elimination.
On the indicated open base the rank exceeds \(\rho\) at one fixed \(\lambda_0\).
Thus \(P(G)\) forces every root over an algebraic point there to be algebraic.
The same elimination shows these points are dense in \(H=0\).
The linear conditions in degree at most \(\deg H\) consequently have a nonzero solution over \(k\) proportional to \(H\).
The remaining projected closures and the nonzero \(k\)-polynomial zero sets form a countable union of null sets on the real base.
Avoiding them gives one \(x'\) for **every** loss in (3), since a rational threshold detects any strict loss.

### Removing the generic kernel and comparing the two evaluations

In C453 (9) the translated circle meets the exceptional parameters in a null set for every fixed \(z\).
This supplies the constant rank needed in (11), including when the pencil has a generic kernel.
Consequently \(Cv\) has range in \(v\) and \(Ev=0\).
For the row on \(v,1-p\), a left annihilating projection \(e\le v\) satisfies \(eCv=-s^{-1}e\) and \(eD=0\), hence annihilates each \(C^jD\).
Here \(s=t-\lambda\) is a central affiliated unit even for \(\lambda\) on the circle.
Surjectivity on affiliated columns leaves row nullity \(h-r\) and permits cancellation of the \(v\)-output from every solution on \(w\).
On that solution \(C_w\) acts by \(-s^{-1}\), giving membership in \(u\).
The zero-root spaces of \(L\) increase to \(b\).
Let \(K_j\) denote the projection onto \(\ker(L^j|_u)\).
On the kernel of \(cLc\) in \(c\), the map \(\xi\mapsto(b-K_j)L\xi\) is injective because a vector it kills belongs to both \(K_{j+1}\) and \(c\).
The dimension bound tends to zero.
On \(b\) the other block is invertible on every \(K_j\), so its kernel also has dimension bounded by each tail.
Triangular elimination therefore gives (4) after subtracting \(h-r\), with the zero corner allowed throughout.
This uses none of the central pairing assumptions in the later application of C453.

For a finite truncation, the equations of C158 characterize the relative inverse on its initial module.
Projection onto the input coordinates gives the desired kernel and costs exactly the dimension of solutions with those coordinates zero.
All adjoints in these graphs reduce to the base data, where \(x,x'\) are real and \(k\) is conjugation stable.
In the terminal equations for powers the scalar \(\lambda\) occurs only in ordinary multiplication.
Thus \(J_n(G\times\mathbb Z)\) compares their ranks using the identical \(k\)-relations of the transported pairs, even if \(\theta\) fails to commute with conjugation.
For the tensor difference there is no \(\lambda\), so \(I_n((G\times\mathbb Z)^2)\) suffices.
After adjoining circle variables the required direct powers of \(G\) have indices \(0,\ldots,n-1\) and \(1,\ldots,n\), respectively.
This checks the precise bound in part 1.

Finite truncations can use relative inversion of the compression even when a truncated compression is singular.
C417 (8) bounds the rank error in that operation by three times the initial error.
At each increasing join or decreasing meet one can choose a common truncation for the two trace tails, then approximate the finitely many inner inputs to arbitrarily small rank error.
The elementary tensor rank product bounds the error after expanding a difference in the two factors.
Subtracting the complementary dimension for each corner is continuous by the same rank bound.
These comparisons give (5) for each fixed power and transported scalar, without requiring uniformity in either.
With the inherited traces C453 (1) gives the entire sum of squares in (6).
The algebraic closures correspond bijectively and all the nonzero summands at \(x'\) lie there by (3) and (4).
Nonnegativity and equality of the total sums exclude any additional summand at \(x\).
Taking a transcendence basis from the real and imaginary parts then covers every finite complex tuple.

### Fields, rank lattices and marked limits

Every sublevel containing \(a\) contains \(V_a\) by maximality, so its equations split over \(k\) by the density of the algebraic points just checked.
For the finitely generated coefficient field \(K_0\) and finite Galois \(L/\mathbb Q\), restriction of \(\operatorname{Gal}(K_0L/K_0)\) has fixed field \(K_0\cap L\) in \(L\).
Thus the two extensions can be made to agree on \(L\) by precomposition as in C476.
Taking finite composita gives compatibility for every finite list, hence a common action on \(k\) by compactness.
That action is onto \(k\), so the image tuples have identical \(k\)-relations even if the common action moves constants.

Only the auxiliary equations of C347 v3 are used.
The Schur pivot is an actual affiliated unit exactly when the prescribed inverse is available at that stage, and elimination subtracts its size from the full rank.
This needs neither soficity nor a bounded output.
For an output over \(K\), a transcendental eigenvalue over \(K\) would remain transcendental over the countable \(K_0 k\), which is algebraic over \(K_0\).
Varying it among all such scalars preserves the full system rank and its positive nullity, contrary to countability by C453 (3).
After applying an embedding \(\sigma\), the coefficient field for this assertion is \(\sigma(K)\).
No adjoint is applied to an arbitrarily transported coefficient.

Under the all-group \(\mathsf{DC}\) of [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract), C488 supplies \(P\) on every direct power.
The approximating algebraic ranks in (1) use the same group and sizes.
Subtracting from the column count preserves the integer lattices of [A0001](../../tasks/Yin_T_A0001_v1.md#contract) and [A0004](../../tasks/Yin_T_A0004_v1.md#contract) and the lattice \(\ell(G)^{-1}\mathbb Z\) of [A0005](../../tasks/Yin_T_A0005_v1.md#contract).

For a fixed integral word matrix one circuit suffices even when marked words coalesce.
C482 (3) bounds the mass on \((0,\epsilon]\) by a constant times \(1/|\log\epsilon|\), uniformly in the group.
Together with moment convergence on a common compact interval this gives convergence of the atom at zero by continuous cutoffs.
Restriction of scalars for a number field gives convergence of the finite sum of the conjugate ranks.
Weak convergence bounds each limit rank by its own lower limit, hence forces individual convergence without equality between conjugate ranks.
For complex coefficients the \(h_{l+d}\) algebraic evaluation points can be fixed before choosing the group.
The \(h_l\) independent maximal-rank evaluations used for the lower bound may depend on the group, since prescribing those input values is surjective.
The error of the fixed average is bounded by the column count times \(1-h_l/h_{l+d}\), tending to zero uniformly.
Finally failure of a stated consequence with its premises forces failure of \(\mathsf{DC}\), hence infinite \(L\) at finite circuit cost and the injective Gram conclusion of C482.
That construction permits torsion and a change of group.

### Source coverage

I checked the official Stacks Project statements on 13 December 2026 UTC for [finite separable extensions](https://stacks.math.columbia.edu/tag/030N), [the Nullstellensatz](https://stacks.math.columbia.edu/tag/00FV), [extension to algebraic closures](https://stacks.math.columbia.edu/tag/09GV) and [finite Galois correspondence](https://stacks.math.columbia.edu/tag/09DW).
The [Hilbert function result](https://stacks.math.columbia.edu/tag/00K1) applies to the homogeneous coordinate ring of the projective closure as a module over itself, with degree-zero field \(\mathbb C\) and generators of degree one.
Its eventual polynomial is positive for large degrees, including the point case.
I accept these inputs at statement and applicability level without a new audit of their proofs.
I compared the unchanged interpolation and field arguments with [R164](Yin_R_A0164_v1.md#rank-strata-at-fixed-support) and [R418](Yin_R_A0418_v1.md#finding).
I used [R395](Yin_R_A0395_v1.md#tensor-differences) for the underlying affiliated and free projection results, [R430](Yin_R_A0430_v1.md#transcendental-rank-finding) for the one-parameter input and [R424](Yin_R_A0424_v1.md#fixed-word-matrix-finding) for the fixed template and Gram construction at their recorded scopes.
I found no missing substantive source for C489.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0489_v1.md#statement) | All three parts including the finite power range, embedding condition, actual inverses, conditional lattice transfer and failure implications. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0489_v1.md#argument) | Whole argument through (1)–(6), the base and extension steps, field consequences and uniform approximation of marked ranks. |
| [Finding](#finding) | [C128](../../claims/Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Closed sublevels, maximal-rank points, independent evaluations and growth of the scalar polynomial spaces. |
| [Finding](#finding) | [C476](../../claims/Yin_C_A0476_v1.md#algebraic-extensions-of-the-parameter-field) | Irreducibility, separable specialization, common action on constants and restriction of scalars, without the logarithmic estimate. |
| [Finding](#finding) | [C476 interpolation](../../claims/Yin_C_A0476_v1.md#uniform-interpolation-and-marked-limits) | Uniform algebraic averages on the common irreducible variety. |
| [Finding](#finding) | [C453](../../claims/Yin_C_A0453_v1.md#decision-reviewed-tensor-differences) | Equations (1), (3) and (9)–(12), corner traces, triangular elimination and the generic nullity. |
| [Finding](#finding) | [C158](../../claims/Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) | Graphs of relative inverses and coordinate images of affiliated solutions. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#operations-and-limits) | Rank continuity in (8) and approximation of joins and meets at both evaluations. |
| [Finding](#finding) | [C347](../../claims/Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | Actual inverse systems and elimination in the affiliated algebra only. |
| [Finding](#finding) | [C488](../../claims/Yin_C_A0488_v1.md#decision-reviewed-one-parameter) | Graph linearization and one-parameter maximality under individual determinant class on all groups. |
| [Finding](#finding) | [C482](../../claims/Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Fixed-circuit logarithmic bound (3) and the injective positive integral Gram witness when the ratios are unbounded. |
