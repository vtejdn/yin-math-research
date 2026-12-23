---
author: Yin
---
# Rank and finite kernel observations for infinite cyclic lamps

## Finding

At 2026-12-23T08:23 UTC I completed an initial independent mathematical review for Yin of [C1376 v1 through its initial decision](../../claims/Yin_C_A1376_v1.md#decision-initial), dated 2026-12-23T08:20 UTC.
I worked in a separate agent context with no role in the proof's development.
I received the fixed submission and review instructions, checked the conclusions against the argument and its cited inputs, and received no development discussion, author defense or prior verdict on this submission.

### Mathematical validity

The full argument establishes (1)–(6) at the stated scope, including the converse for numerical coefficients and both examples.
The transfer of nonintegrality in (1) uses the joint law condition (2).
The result restricts possible counterexamples to [A0001](../../tasks/Yin_T_A0001_v1.md#contract) and [A0004](../../tasks/Yin_T_A0004_v2.md#contract) without resolving either general question.

In the coordinates \(gb\), left multiplication by an origin lamp changes the component of \(b\) at \(g^{-1}\), while left convolution by the acting group is constant in the fibers.
The expected identity diagonal therefore gives the stated trace, with a sum over matrix indices.
Polar decomposition identifies rank with input size minus nullity, so the two adjunctions preserve rank under their respective range and kernel conditions.
Multiplication of the displayed factors recovers \(T\) in the indicated order, including empty blocks.
Splitting each multiplicity space works because the lamp commutes with its numerical projections.
Keeping the zero rows and columns gives a continuous matrix family on a compact set of projections, and the increasing resolvent approximants to rank give lower semicontinuity.
For necessity the numerical substitution at \(\lambda\) forces every bound to be at least \(k\), whereas singularity on a positive measure set lowers the expected rank below \(k\).

For (7), every solution with target in \(J\) lies in \(E\), and the quotient by \(N\) retains both the equation and the observation.
The resolvent criterion measures membership in the actual range since the spectral integral of \(s^{-1}\) for \(LL^*\) must be finite, including exclusion of a component at zero.
This keeps the range event measurable without measurable choices of quotient bases.
In each square minor the variation at one site is a sum of rank-one terms, even after adjoining a constant row or column.
Division by a nonzero numerical determinant gives exactly the test (2).
Successive conditioning on independent sites uses only fixed numerical witnesses at each step, so no common exceptional set over all parameters is required.

The row test is constant almost surely in each finite set of coordinates after fixing the others, hence independent of all cylinders and of itself.
In the nonvanishing case the formal equation with \(cv=1\) gives \(L\partial_i v=-b\).
Comparing augmented minors transfers this image inclusion even if a denominator of \(v\) vanishes after substitution.
Countably many translates suffice to put the column range in the closed image.
The enlarged matrix retains constant convolution coefficients and the residual law test follows by zero padding.
Eliminating the appended terms and then the terms of the annihilating rows gives a trial matrix attaining the bound.

The determinant test is multiaffine and nonzero at the formal center.
Independence of the square-free products suffices by the Laurent polynomial zero-set argument, and distinct subset sums give distinct characters.
In (3) the cleared lower diagonal has dense image, which supplies the entire bottom summand in the closed range after elimination.
For unbounded quotients the common piecewise translation preserves every required null-set test.
The change in rank is bounded by \(k\) times the measure of the modified set, tending to zero.
Thus any nonintegral value yields a nonintegral minimizing rank on \(\Gamma\), with nonintegral nullity there as well.

For (4), expansion around fixed values gives rational finite variations and telescoping gives a uniform one-site rank bound \(a_0\).
Maximal minors and the Gram inverse give rational projections on finite sections, since conjugation inverts torus coordinates and conjugates coefficients.
The zero image is allowed.
Applying the cylinder argument to the dimension and then to equality of two projections on the resampling space gives the required zero-one assertions.
Right translation by \(g\) turns resampling at \(e\) for \(F_g\) into resampling at \(g^{-1}\) for \(F\).
If infinitely many translates change, their common image dimension is positive.
For \(l=a_0+1\), weak decay of translates gives the simultaneous off-diagonal bounds by successive choices, even for observations of infinite support.
The total failure probability is at most \(1/4+\binom{l}{2}/(4l^2)<1\).
On the resulting event the joint Gram matrix dominates \(\epsilon I\) on the direct sum of the observed images.
Surjectivity then forces the intersection of the two kernels to have codimension at least \(l\) in the first kernel, exceeding the rank of the change.
For finite \(\Gamma\) finiteness of the set of sites is immediate.
Independent replacements outside the finite set leave every projection entry unchanged almost surely, so conditioning on cylinders and taking the \(L^2\) limit justifies freezing a typical exterior to obtain a single rational expression.

In (6) the fixed vector equation is consistent over \(\mathbb C(t)\) by the augmented rank test, since the varied coordinate is independently Haar distributed.
Differentiation gives the column \(bv\) in the image almost surely and enlarges the deterministic subspace by one dimension at unchanged rank.
If all residual images vanished, appending their translated rows would attain a bound in (5), contradicting strict inequality.
The constant dimension in (4) supplies the asserted positive dimension.
The skew pencil has commuting rank two, while the amplified substitution has invertible commutator \(D_3D_2-D_2D_3\) and hence rank six.
The multiplicity projections still commute with this substitution on the additional tensor factor, forcing every original bound to be at least three.
For the other example the determinant \(x x^2-x^3\) vanishes identically and the constant entry is nonzero, while independent scalar replacements permit full rank.

### Source completeness

I found the sources adequate for the uses made of them.
The presentation of the wreath product enumerates pairwise commutators of all conjugated lamp generators, and the two inverse maps on generators identify the group without requiring a word problem algorithm.
Projection onto \(\Gamma\) and torsion-freeness of \(K\) verify the torsion hypothesis.
I used [C413's universal group](../../claims/Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words) at the scope of [R355](Yin_R_A0355_v1.md#conjugacy-orbit), which checked Chiodo, arXiv v4, Theorem 3.9, p. 6, for countably generated recursively presentable torsion-free groups.
Right cosets preserve the matrix trace and rank on inclusion.
I did not re-audit the underlying embedding theorem.

[C468](../../claims/Yin_C_A0468_v1.md#group-ring-consequences) supplies the earlier cyclic specialization direction, and [C976](../../claims/Yin_C_A0976_v1.md#variation-of-free-generators) supplies the comparison with free variations.
For [C505 (2)](../../claims/Yin_C_A0505_v1.md#statement) the stabilizers are trivial and the base is torsion-free abelian.
The [matrix regularity used there](../../claims/Yin_C_A0417_v1.md#operations-and-limits) places the range projection of \(L\pi_{\ker Y}\) in the regular closure for group-ring data.
Compressing that projection at the identity gives the subgroup expectation, whose support is the image of the fiber range under coordinate evaluation.
Taking closure before evaluating leaves this image unchanged by finite dimensionality.
This verifies the comparison for finitely supported observations.

I checked the published Gurvits text against [Gur04 U001](../literature/Gur04/Yin_U001.md#edmonds-rado-property).
With trivial acting group and \(A=0\) the block rank is the sum of the two span dimensions in (10), p. 455, with zero padding if the ambient dimensions differ.
[Example 2.9](../literature/Gur04/Yin_U001.md#checked-counterexample-ordinary-rank-is-a-different-problem), p. 456, gives the three skew coefficients.
The strict bound is proved in the submission itself.
This review covers the cited comparisons and their applicability without a separate audit of the matroid intersection theorem or a priority search.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1376_v1.md#statement) | All quantifiers in (1)–(6), the rational and group-ring cases, embedding consequence, observations and strict inequality. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1376_v1.md#argument) | Whole proof, including both examples, finite reduction and resampling, and every cited interface. |
| [Finding](#finding) | [C413](../../claims/Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Universality for recursively presentable torsion-free groups. |
| [Finding](#finding) | [C468](../../claims/Yin_C_A0468_v1.md#fourier-coordinates-and-the-effect-of-one-site) | Fourier convention and specialization comparison. |
| [Finding](#finding) | [C505](../../claims/Yin_C_A0505_v1.md#decision-reviewed-abelian-lamps) | Support of the expectation for finite group-ring data. |
| [Finding](#finding) | [C976](../../claims/Yin_C_A0976_v1.md#decision-reviewed-free-factor-rank) | Comparison with successive compression under free variation. |
| [Finding](#finding) | [Gur04](../literature/Gur04/Yin_U001.md#edmonds-rado-property) | Published formula (10) and the coefficients of Example 2.9. |
