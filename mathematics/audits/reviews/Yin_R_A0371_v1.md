---
author: Yin
---

# Independent review of kernel projection recovery in overgroups

## Recovery in overgroups

At 2026-12-13T03:32 UTC I completed the independent mathematical inspection for Yin of the [worktree candidate dated 2026-12-13T03:28](../../claims/Yin_C_A0429_v1.md#decision-recovery-in-overgroups), covering the entire statement and argument.
I was a separate reviewing agent with no role in proof development.
I received the fixed claim, the assignment and the research objective without development dialogue, drafts, defenses or a prior review of this claim.
I reconstructed the five assertions and formed initial findings before consulting the earlier reviews of their inputs.
I then checked the clarification that in the class with direct products first one may choose auxiliary groups with integer complex group-ring ranks, including infinite cyclic groups, independently of the countability list.
All five assertions hold with their stated input restrictions.

### Affiliated operations and halving

I checked subgroup replication as in the [subgroup review](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring).
On each right coset the same left regular operator acts, preserving spectral projections, the trace at the identity and actual affiliated inverses.
Inverse closure therefore gives the claimed inclusion for either field.
Every initial set of columns of a square affiliated unit is injective on affiliated columns, so its Gram matrix is a unit.
The successive scalar Schur complements are units by triangular elimination.
Inverting the full Gram matrix and multiplying by the adjoint uses the original coefficient field.
The bounded transform of \(A\) uses the function \(s\mapsto s/(1+s)\) on \(A^*A\), hence preserves the kernel even for rectangular unbounded input.

In (1) normal form makes the two conjugate copies free.
For \(0<\delta\le1/2\) the [free projection law](../literature/CK14/Yin_U001.md#ck14-u001), at the scope of the [C124 v1 review](Yin_R_A0162_v1.md#whole-finding), gives meet trace \((2\delta-1)_+=0\).
At zero each kernel already vanishes.
Thus \(B=L^*L\) is a unit and polar decomposition gives the range projection \(LB^{-1}L^*\).
The right support of \(B^{-1/2}x^*\) gives \(\ker c=\ker x^*\), of dimension \(\delta\) by equality of the two support traces of \(x\).
If \(E\) embeds the first coordinate and \(P\) is this range projection, then \(1-c=((1-P)E)^*((1-P)E)\).
The intersection of \(P\) with the first coordinate is consequently the image of \(\ker(1-c)\) under \(E\).
On affiliated columns the image of \(L\) equals the module of \(P\), since \(B^{-1}L^*\) supplies a preimage.
The intersection there is \(E x(\ker x')\), with \(x\) injective on this kernel.
This proves the second endpoint trace without assuming that the Hilbert space range of \(L\) is closed.

The [independent lamp and Schur calculations](Yin_R_A0201_v2.md#all-real-nullities) apply to the bounded coordinate \(c\) with its entire spectral law.
The backward shift in \(Z\) leaves the output at height \(-1\) and the last output at \(m-1\).
The left equation forces zero up to the first mark of value one.
Such a mark starts a variable which survives precisely when its next mark is zero, since an intervening unmarked site transmits by a nonzero ratio and a terminal unpaired variable is killed.
This includes neighboring marks and gives no variable at a single site.
Linearity of expectation counts \(m-1-\ell\) possible starts with probability \(\delta^2(1-2\delta)^\ell\) each.
Compressing kernel and range to \(m\) and \(m+1\) layers bounds \(m\nu_W(Z)-d_m\) between zero and \(\operatorname{rk}_W Z\).
The normalized sum tends to zero at \(\delta=0\) and to \(\delta/2\) otherwise by geometric domination, including just the \(\ell=0\) term at \(1/2\).
Schur realization adds uniquely determined coordinates, and integer clearing and the adjoint square preserve nullity.
No choice uses the mass, and iteration of the stated feedback equation indeed bounds each mass by every \(2^{-m}\).

### Polynomial ranks, inverse domains and fixed points

I checked the [interpolation argument](Yin_R_A0164_v1.md#rank-strata-at-fixed-support) for bounded coefficients in a von Neumann algebra with a faithful normal tracial state.
The leaf is selfadjoint, so complexification uses one ordinary polynomial variable.
For each rational \(r\) below the supremum the locus of rank at most \(r\) is a proper algebraic subset of the line, hence finite.
The diffuse part avoids their countable union, whereas the zero contribution has rank at most the supremum.
Integrating bounded kernel approximants gives the affine nonincreasing rank, including the pure endpoint laws.
In direct products the other factor and the extra tensor factor together supply fixed coefficients.
Changing occurrences in different factors successively also handles a repeated parameter.

In the free product the two vertex groups share exactly the additional factor \(L\).
The triangular monomial equations give a unique lift and change the input size by a fixed integer.
For (4) the common kernel is the graph of \(Y_1\) on \(\ker(Y_1+Y_2)\).
I checked the [maximization result](Yin_R_A0020_v13.md#whole-finding) for bounded rectangular rows and the [general base hypothesis](../literature/BBL21/Yin_U001.md#general-base-algebra-and-the-a0001-strategy-interface).
The spectral cuts in C7 v13 provide the boundedly invertible expectations required by the source before taking the trace limit.
Thus a diffuse \(M_L\) is allowed.
For each fixed edge projection the induction applies with its entries as fixed tensor coefficients.
Taking the maximum over the same projections preserves both independence and the comparison of nullities.

For the wreath step each translated finite window is a polynomial over finitely many base positions.
Its kernel extends by zero into the global kernel and its closed range lies in the global closed range with output supported over \(SF\).
Right translation gives the same trace at each coset.
Thus the error between the global nullity and the window nullity divided by \(|F|\) lies in \([0, (|SF|/|F|-1)\operatorname{rk}T]\), also for bounded coefficients with infinite support inside the base.
Amenability removes this error, including for finite acting groups by taking the full group.
In the common Fourier model a change of a leaf is supported on a strip of measure \(|t_i-t_i'|\).
Telescoping each monomial bounds the rank difference by the sum of these measures over its occurrences, independently of all windows.

I checked the block recursion directly, including the self-reviewed C131 v2 input.
An upper triangular pivot with off-diagonal block \(-\beta\gamma\) gives the product of successive realizations, and bordering \(L\) by \(-\beta,\alpha,0\) gives Schur complement \(\alpha L^{-1}\beta\).
The same elimination works with matrix blocks and gives (5) after subtracting the pivot size.
At each true inverse the input retains full rank under coordinatewise decrease by the induction for the preceding gates.
Only the polynomial rank difference is used outside the common domain.
Iteration from zero below a solution stays in that domain and is nondecreasing.
At each visited vertex, integrality and the bound by the given solution put the next iterate in \(\{0,1\}\) coordinatewise, forcing stabilization in the finite cube.
In the cyclic vertex example the Fourier law at zero mass is diffuse and the rank assumption means integrality for every complex group-ring matrix.

### Countability and algebraic masses

The countable groups and finite syntax give countably many templates.
At each rational mass I treated conjugated constants as separate variables after expansion.
The rank strata give finitely many equations per rational threshold.
The coefficients generate a countable field, over which each relation ideal has a finite generating set by [Stacks, Lemma 10.31.3](https://stacks.math.columbia.edu/tag/00FO).
I checked that statement directly for the polynomial ring in the finite tuple.
There are only countably many such lists of generators.
Equal ideals determine equal rank functions on the dense set and then everywhere by continuity.
Each nonincreasing function in (5) meets the diagonal at most once.
The [reviewed conditional projection construction](Yin_R_A0201_v2.md#all-real-nullities) applies to a singleton target if A0001 fails.
In the independent cyclic factor \(2+v+v^{-1}\) is injective with diffuse law, so the resulting input has exactly the hidden kernel projection \(p_t\).
Its original group letters are excluded from the countability test.

For (7), conditioning on the zero set leaves independent diffuse coordinates.
Successive conditioning kills the zero set of any nonzero minor polynomial, and specializing more coordinates to zero cannot increase the generic rank.
Nested zero sets coupled by common uniforms prove monotonicity of each resulting integer-coefficient polynomial.
With a trivial edge the test projection has integer trace and the auxiliary ranks are integers.
For fixed syntax there are finitely many possible lists of minor ranks, even as the scalar projection entries vary.
Recursively subtracting the maximum in (4) from the fixed enlarged input size gives a minimum of sums of two such polynomials and integer constants.
The set of choices is independent of the mass.
An attaining polynomial after the pivot subtraction satisfies \(p(t)=t\).
Since \(p(s)-s\) is strictly decreasing, it is nonzero and cannot vanish at a different conjugate in the interval.

Conversely the minimal polynomial in (8) has a simple root \(u\) and no endpoint root.
As (6) excludes every other real root in \((0,1)\), the quotient \((s-u)/f(s)\) extends smoothly to a neighborhood of the full closed interval.
Uniform Bernstein approximation of its derivative, integration and rational perturbation give the required \(C^1\) approximation because multiplication by \(f\) is continuous in that norm.
Then \(P(0)=0\), \(P'>1/2\), and \(u+P(u)=-3q(0)f(0)>0\) is rational.
The monomial coefficient formula follows by counting successful subsets.
Conditioning independent samples on distinct indices changes the probability by at most \(\binom h2/D\), which tends uniformly to zero for each fixed exponent.
Thus the elevated coefficients of \(P'\) are positive rational numbers for all large degrees.
Differentiation of each tail leaves exactly \(N\) times the corresponding degree \(N-1\) basis polynomial.
The zero constant term allows integration and one common denominator gives (8).

For other algebraic \(t\), the nontrivial case is irrational, so \(u=at-\lfloor at\rfloor\) lies strictly inside the interval.
The invertible rational affine change separates it by more than one from each other real conjugate.
Each fresh free row subtracts one until the remainder is \(u\), since a nonzero scalar support column gives a nonzero polynomial in its cyclic generator.
One more row and the two Gram congruences of C248 v2 give a positive contraction of that nullity.
The calculation requires bounded input and uses only actual inverses, independently of prior membership in a division closure.
In the direct power the positive products vanish simultaneously exactly at the stated binomial tail event.
The first \(aL\) diagonal entries still use the original \(x\), giving the integer \(Lb+Lu+\sum_j m_j\nu(Y_j)\).
For \(a=1,b=0\) only the final free cyclic factors are needed, each having integer ranks by the Laurent minor test.
The two conjugate roots in the example therefore distinguish the orders of operations for (3).

### The projection formula and the oracle for one matrix

For any bounded selfadjoint \(T\) of integer nullity \(c\), the [Gram calculation](Yin_R_A0162_v2.md#one-free-product) uses freeness of each new row from the entire preceding matrix.
It requires no independence between the old diagonal blocks.
The map \(V\) on the affiliated kernel is injective with range projection of trace \(c\) in size \(c\), hence onto on affiliated columns.
Given \(z=Ta\), choose \(k\in\ker T\) with \(Vk=Va\).
Then \((T^*T+V^*V)(a-k)=T^*z\).
Consequently the subtracted term in (9) fixes the image of \(T\) and vanishes on \(\ker T^*=\ker T\).
This also works for \(c=0\) with no rows and for full nullity.
The distinguished block is the original kernel projection.

For necessity in assertion 4 the fixed expressions for the projection and its complement suffice.
The rational finite word tests give increasing lower bounds for the two ranks by spectral calculus as in the [word problem review](Yin_R_A0337_v1.md#powers).
Their known sum is the original input size.
For sufficiency the integer branch uses (9) on the bounded transform.
In the fractional branch the integer part can be fixed for the given matrix, with no uniform integer test on computable reals.
The free rows and compression preserve the residual mass \(t\), and independent copies yield \(\delta=t^k\).
The interval for \(m\) has length \((1-t)/(20\delta)\), tending to infinity as \(k\) increases, so a dovetailed search of strict tests succeeds.

The [overlapping digit argument](Yin_R_A0356_v1.md#fixed-word-problem) works with the new computable target because \(\delta>0\) and \(1-\delta>3/4\).
Choosing one implies \(z_n\ge3/8>\delta\), and choosing zero implies \(z_n\le5/8<1-\delta\), keeping the next remainder in \([0,1]\) even at a tie.
After \(n\) digits the omitted term in (10) is \(\delta(1-\delta)^n z_n\).
The array law uses finitely many tests of the complement of the chosen set in \(\mathbb N_0\), with negative indices outside \(\Lambda\).
Among nonnegative lengths the central commutator is trivial precisely at those selected.
An interval of \(\ell\) open edges therefore contributes \(4+\mathbf1_I(\ell)\), including a singleton.
Summing origin positions already gives the full block trace, with starting probability \(\delta^2(1-\delta)^\ell\).
The four free entries contribute \(4\delta\), giving \((1-t)/m\) in total.
Thus \(m\) copies of the adjoint square supplement the original nullity \(b+t\) to \(b+1\).
Normal forms, the finite lamp support and the array multiplication give the claimed word algorithms and preserve finite generation and torsion-freeness.
The embedded original generators also give a reduction of the original word problem to that of any fixed overgroup.

### Dyadic tests and the uniform obstruction

For sufficiency in assertion 5 the only original input used is \(x\).
The construction through (10) is amenable on every dyadic substitution, and finite translations on Følner sets give sofic models.
The last free row needs one cyclic generator, so [CD11, Corollary 3.6](../literature/CD11/Yin_U001.md#hnn-soficity) applies to the trivial edge, tiled by its singleton with the unique injective edge map.
No approximation of the original input group is required.

Conversely the \(a\) character projections in the dyadic model are orthogonal with trace \(2^{-d}\) each and rational coefficients.
The other factor gives a diffuse cyclic law, including a valid realization at both endpoint masses.
For rational polynomial matrices the integral Gram models have uniformly bounded norm by the coefficient estimate and nonzero spectral product at least one, also for the empty product.
The sofic word tests yield convergence of moments with division by the model cardinality only.
For \(0<s\le\epsilon<1\), the interpolant \(s\log(\epsilon)/\epsilon\) dominates \(\log s\) and decreases as the cutoff decreases to \(s\).
For \(0<\epsilon<s\) the value stays at \(\log s\), and the value at zero is always zero.
Subtracting from \(\log D\) justifies monotone convergence and gives the log bound.
Taking \(\epsilon=D^{-j}\) bounds the small positive mass by \(h/j\).
The remaining error is at most \(h(1-D^{-j-1})^n\), giving an effective choice of \(j,n\) without finding the models.

For complex constants I checked the [coefficient invariance](Yin_R_A0020_v10.md#whole-finding) and [restriction of scalars and torus specialization](Yin_R_A0172_v1.md#countable-coefficient-test).
Expand all adjoints before transporting scalars.
The finite extension is separable, so its multiplication matrices split over \(\mathbb C\) into the \(l\) embeddings.
They give equal ranks by the sofic comparison, making the block rank \(l\) times the original.
After clearing denominators the central torus has algebraically independent coordinates almost everywhere by countability and Fubini.
Each such specialization preserves the rank, and the product with the central free abelian group is sofic by product models.
The finitely many matrices representing the coefficients over a rational function field are fixed across all dyadic tests.
There is no need to extract them from numerical approximations.

The rank difference \(f\) in (5) satisfies \(f(t)=t\) at recovery, and \(s\mapsto f(s)-s\) is strictly decreasing.
Strict dyadic tests on both sides thus approximate \(t\), even if some inverse is undefined at a test point or \(t\) itself is dyadic.
With only rational coefficients and no soficity the lower tests still enumerate the strict lower cut.
For the uniform list one enumerates arbitrary finite candidate matrices of rational functions with nonzero formal denominators.
Even invalid field data yield polynomial matrices after clearing, with a fixed extra tensor factor.
Their scaled and translated ranks remain continuous and nonincreasing, and computable uniformly at dyadics.
Clipping preserves every successful fixed point and gives a unique fixed point for each candidate by continuity and strict decrease after diagonal subtraction.
The unconditional bounds zero and one handle endpoint fixed points.
Approximation within one eighth of an interval length leaves the chosen opposite quarter disjoint from the tested point.
The nested intervals shrink effectively inside \((0,1)\), proving the stated diagonal exclusion for each uniform list.

### Source scope and limits

The cited sources suffice for these uses.
I directly checked the title, basis convention and Theorem 1 of [Qian, Riedel and Rosenberg, pp. 448–449](../../literature/pdf/QRR11.pdf#page=2) and its [restatement on p. 456](../../literature/pdf/QRR11.pdf#page=9).
The uniform grid estimate applies to the fixed polynomial \(P'\).
This and the [ordinary Bernstein comparison](Yin_R_A0355_v1.md#conjugacy-orbit) are attributions for estimates proved in the claim.
I used the existing source inspections and independent findings for the unchanged inputs cited above, including the [BBL21 trace calculation](../literature/BBL21/Yin_U001.md#trace-calculation-in-the-preprint) and [JZ19 approximation conventions](../literature/JZ19/Yin_U001.md#rank-and-approximation-definitions).
Inversion of the group basis and transposition with inverted labels convert the latter's right action to the left convention without conjugating coefficients.
Theorem 1.3 and Corollary 1.7 supply the sofic comparison at the scope checked in R20 v10.
I checked their application here and the local determinant estimate without undertaking fresh full proofs of the external theorems.

The conclusions concern recovery after enlargement and the specified restrictions on exposed inputs.
They do not decide [universal integrality](../../tasks/Yin_T_A0001_v1.md#contract), exhibit [finitely supported zero divisors](../../tasks/Yin_T_A0002_v1.md#contract) or establish [complete deletion](../../tasks/Yin_T_A0003_v3.md#contract) in the original group.
An undecidable zero set for a uniformly approximable sequence does not give a single nullity noncomputable from the word problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Recovery in overgroups](#recovery-in-overgroups) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Recovery in overgroups](#recovery-in-overgroups) | [Statement](../../claims/Yin_C_A0429_v1.md#statement) | All five assertions, original and exposed inputs, group operations, coefficients, parameter domains, individual and uniform quantifiers. |
| [Recovery in overgroups](#recovery-in-overgroups) | [Argument](../../claims/Yin_C_A0429_v1.md#argument) | Whole proof (1)–(10), conditional examples, scalar and matrix cases, source uses, effectiveness, diagonalization and limits. |
| [Recovery in overgroups](#recovery-in-overgroups) | [Subgroup representation](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Affiliated embeddings, supports and inverse closure. |
| [Recovery in overgroups](#recovery-in-overgroups) | [Gram elimination](../../claims/Yin_C_A0132_v1.md#argument) | Inverse entries in either scalar division closure for square matrices invertible in the affiliated algebra. |
| [Recovery in overgroups](#recovery-in-overgroups) | [Free intersections](../../claims/Yin_C_A0124_v1.md#free-conjugates-and-sums-of-positive-operators) | Free kernel projections in (1). |
| [Recovery in overgroups](#recovery-in-overgroups) | [Supplementary nullity](../../claims/Yin_C_A0124_v2.md#a-single-gram-inverse) | The image calculation for (9) with an integer nullity and fresh free rows. |
| [Recovery in overgroups](#recovery-in-overgroups) | [Interval system and compression](../../claims/Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Lamp representation, array law, (5)–(9) there, integral realization and conditional projections. |
| [Recovery in overgroups](#recovery-in-overgroups) | [Intervals](../../claims/Yin_C_A0415_v1.md#interval-equations) | Both projection compressions with all exterior equations retained. |
| [Recovery in overgroups](#recovery-in-overgroups) | [Rank strata](../../claims/Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Commuting parameters and bounded tracial coefficients. |
| [Recovery in overgroups](#recovery-in-overgroups) | [Two vertex rows](../../claims/Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) | Common kernel, exact maximum and unrestricted edge projections. |
| [Recovery in overgroups](#recovery-in-overgroups) | [Finite windows](../../claims/Yin_C_A0411_v1.md#finite-windows-in-an-amenable-action) | Coset trace estimates extended to bounded base coefficients. |
| [Recovery in overgroups](#recovery-in-overgroups) | [Rational realization](../../claims/Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations) | Block recursion, Schur signs and true inverse domains. |
| [Recovery in overgroups](#recovery-in-overgroups) | [Coefficient fields](../../claims/Yin_C_A0159_v1.md#a-field-controlling-ranks) | Countable field of definition and polynomial rank comparisons. |
| [Recovery in overgroups](#recovery-in-overgroups) | [Torus specialization](../../claims/Yin_C_A0159_v1.md#specializing-the-central-group-generators) | Algebraically independent points and integration. |
| [Recovery in overgroups](#recovery-in-overgroups) | [Finite extensions](../../claims/Yin_C_A0159_v1.md#transporting-inner-inverses-between-coefficient-fields) | Multiplication matrices and simultaneous splitting over the embeddings. |
| [Recovery in overgroups](#recovery-in-overgroups) | [Polynomial ideals](../../claims/Yin_C_F0091_v1.md#reuse-and-accepted-source-inputs) | Noetherianity over the countable field. |
| [Recovery in overgroups](#recovery-in-overgroups) | [Word problem bounds](../../claims/Yin_C_A0395_v1.md#rank-approximation-on-promised-expressions) | Rational lower bounds and complement approximation. |
| [Recovery in overgroups](#recovery-in-overgroups) | [Overlapping digits](../../claims/Yin_C_A0414_v1.md#a-computable-list-of-expressions-for-projections) | Approximate choices and the remainder bound in (10). |
| [Recovery in overgroups](#recovery-in-overgroups) | [Sofic HNN extension](../literature/CD11/Yin_U001.md#hnn-soficity) | Corollary 3.6 with trivial edge group. |
| [Recovery in overgroups](#recovery-in-overgroups) | [Sofic coefficient invariance](../../claims/Yin_C_A0007_v10.md#scalars-in-the-division-closure-on-a-sofic-group) | Conjugate and transcendental coefficient embeddings in the dyadic groups. |
| [Recovery in overgroups](#recovery-in-overgroups) | [Permutation approximation](../literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | Normalization, sofic word tests and the spectral estimate for integral Gram matrices. |
| [Recovery in overgroups](#recovery-in-overgroups) | [Bernstein coefficients](../../literature/pdf/QRR11.pdf#page=2) | Theorem 1 on degree elevation, for attribution. |
