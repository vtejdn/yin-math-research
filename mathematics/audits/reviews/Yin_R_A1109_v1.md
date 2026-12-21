---
author: Yin
---
# A first modular rank with a kernel despite exact comparisons on restricted tests

## Finding

At 2026-12-21T21:02 UTC I independently checked the full [statement](../../claims/Yin_C_A1156_v1.md#statement) and [argument](../../claims/Yin_C_A1156_v1.md#argument) of C1156 v1 for Yin at Git content hash `467333d3982db059f9355a7f737c77148bd8da97`.
I worked in a separate agent context and took no part in development or repair.
I formed my findings from the proposal and its mathematical inputs without proposer discussion, author defenses or prior verdicts, then checked the assessments and applicable reviews.

The argument proves the statement, including the uniform size at every precision, the simultaneous restricted equalities, separation on the completion, failure of the unrestricted comparison for every choice of parameters and the assertion about ordered products.
The degree bound assumes the full comparison in C663 (2), including nonnegativity of each deficit.
The constructed family fails that comparison, so the example leaves open faithfulness at height one under the full comparison.
This review makes no Task completion judgment.

### Computing the greatest rank

A pivot of least valuation divides the whole remaining matrix, and clearing its row and column leaves a block divisible by that pivot.
The ideals of minors survive these operations in both directions.
Thus the successive finite orders give (5) by retaining precisely the positive terms \(a-e_i\), with the empty minor covering the zero matrix.
Projection onto the last output and restriction to the first input give the triangular axiom for image length even with rectangular diagonal blocks.
The Gauss rule preserves the coefficient orders and gives the same scalar rank after extension.

In (6) the entries of the bottom \(me\) expanded rows are all distinct variables independent of the top.
The monomial in those entries fixes the exact assignment of columns to bottom rows, so its coefficient is a single signed complementary minor.
The identity columns supply a nonzero such minor at every size.
Lifting the two residue bases costs zero valuation.
Scaling the columns and rows preserves integrality in the four blocks and decreases the determinant valuation by \(e(u-w)\).
The finite nonnegative valuation at size one therefore bounds the number of steps.

The terminal condition tests all coefficients, including the constant.
Theorem 2.2 of Iwa26 gives full noncommutative rank over the residue field.
All coefficients except the constant retain rank at most \(d\) since the transformations are invertible over \(K\) and vanishing larger minors reduce to zero.
Theorem 1.1 therefore gives full ordinary rank in the size \(d\) homogeneous substitution.
Right multiplication by the repeated inverse of its constant variable realizes an affine substitution over the rational function field, proving nonvanishing of the affine determinant polynomial.
This uses no rational point over a finite field.
The valuation decrease divided by \(e\) was the same at all sizes.
The terminal valuation is zero at \(d\) and nonnegative elsewhere, giving maximal length divided by size at \(d\).
Specialization bounds each finite regular evaluation by this value.
C1125 applies to the truncated coefficient ring with its normalized image length, and the generic substitution itself extends that rank.
These opposite bounds give (1).

### The simultaneous ranks and their loss

The suffix translations extend to permutations since each partial map is injective.
Finite generation allows one cofinal sequence of quotients, so C1125 applies to every fixed height and every coefficient rank here, and C1128 with coefficient algebra \(\mathbb C\) identifies the complex limit.
For each finite matrix, the differences of lengths count the orders below the height and multiplication by a prime power shifts all orders accordingly.
Transpose preserves these orders, and the regular permutation action takes the adjoint to transpose.

At a finite list of primes the same nonzero maximal minor controls the sum of the length deficits by (5).
Its absolute value is bounded by the norm of the top nonzero exterior power, with both quantities one in rank zero.
After division by the group order, word traces give convergence of the Gram moments on a common bounded interval by the coefficient norm bound.
Polynomial approximation and the square root give weak convergence of the singular measures with the summed matrix trace.
The proposed majorants are continuous at zero, decrease to the omitted-zero logarithm and have a common integrable upper bound.
Subtracting from that bound justifies the limiting inequality even before finiteness of the logarithm is known.
Taking arbitrary finite lists and heights proves \(D(F)\) and the sharp comparison for \(c_{q,a}\).
Each fixed prime then has summable nonnegative deficits.

The inverse transpose substitution on the generic variables preserves the Gauss valuation because it is an involution also on the localized residue ring.
Thus \(\gamma_a\) is adjoint invariant.
In (7) the perturbation lies in the nilpotent ideal at each height.
At a fixed finite regular evaluation of size \(l\) the matrices lift to units over the Gauss ring, as their reductions are \(l\) copies of the generic units up to permutation.
The denominators for inverse letters remain units after \(z=0\).
Consequently (5) gives the lower bound in (8), and restriction to scalars and greatestness give the upper bound.
Reversing the two block orders handles the adjoint in the triangular axiom.
Using the same lifts at every height carries the shift and monotone increments through the finite limits and the average.
An increment exceeding \(r(X)\) would eventually force the averages above \(r(X)\), contrary to (8).

Each auxiliary equation for the word expansion has a unit pivot, including \(x_i\) at an inverse step.
The rank shift is \(h(X)\) and each variable coefficient has rank at most that number.
Equation (1) and the two bounds in (8) thus give the claimed equalities, also under stabilization and invertible changes.
For fixed sizes and lengths the finite set of possible supports gives a uniform bound on \(h\).

Only the \(ldh(X)\) auxiliary rows can contribute powers of \(z\) to a minor.
Evaluation at \(T=0,\ z=p^{-L}\) therefore lowers its valuation by at most \(Lldh(X)\).
There are no inverse letters in the pencil at this step.
Maximizing in (5), dividing by \(ld\) and cancelling the auxiliary term gives (9), also for the adjoint since inversion preserves word length.
Telescoping through any height costs at most \(Lh(X)\log p\) in total.
This proves (2) and forces the fixed-prime limits.
For a completed rational matrix the common pivot from C587 is invertible at every height and in the affiliated algebra under the established \(D(F)\).
Eliminating the pivot in the C663 border subtracts the pivot size from each increment and from the limiting rank, giving the asserted convergence without assuming injectivity of evaluation.

### Short supports and the completion

The leading projection of a signed letter has kernel the line retained by its inverse.
In a reduced word consecutive projections therefore have nonzero product of rank one throughout, precluding a scalar image.
Pairwise quotients exclude only finitely many eigenlines when choosing the initial vector.
In the permutation invariants of the tensor power, the orbit sums have disjoint supports and each pure power has the indicated monomial coordinates in every characteristic.
For \(s\le d\), the first \(s\) coordinates after the change of basis give a nonsingular Vandermonde minor.
Independence of the resulting vectors implies independence of the word matrices and hence generic independence.

The shift \(U\) implements \(\sigma\) in the stated direction.
After clearing denominators by central products, distinct powers modulo \(d\) have disjoint cyclic diagonals and each further multiple of \(d\) contributes a power of the independent \(t\).
The product of two nonzero skew polynomials has nonzero leading coefficient, giving a domain finite over the central field and thus a division algebra after restoring the denominators.
The Vandermonde basis on each diagonal permits an invertible linear change of generic coordinates.
Specialization in the infinite central field can keep all generator determinants and one output entry nonzero after denominators are cleared.
The specialized output is then invertible, so the generic determinant is nonzero.

For a short scalar the first nonzero reduction after division by the common prime power thus gives a unit at every height.
The shift identity restores the removed power.
For an infinite cyclic generator, a primitive Laurent polynomial reduces up to a unit to a divisor of \(1-w^m\) by finiteness of the quotient and invertibility of the variable there.
The two terms are distinct.
The resulting full ranks of the primitive factors justify the row and column multiplications by C673, whose product bound uses only the rectangular Sylvester axioms.
Every entry is divisible by the minimal \(p^j\), so the clearing operations require no division by the primitive factor.
Induction applies to the smaller rectangle, with zero and constant matrices covered directly.

For arbitrary finite support one may increase the generic size, proving positivity of the greatest rank on every nonzero reduction.
In the completion, removing a common prime power still leaves finite support separately at each precision.
For a nonzero residue C744 v2 gives a nonzero Magnus coefficient of some degree \(j\).
The corresponding matrix coefficient specializes at \(T_i=I_d\) to that coefficient times the identity, with all denominators units there.
Only positive words in the \(y_i\) occur, including in the inverse expansions.
Thus at \(a=Lj+1\) the selected word has coefficient of exact order \(Lj\), also for \(j=0\).
Positivity of the greatest rank on the expanded matrix passes to the average and proves separation.

### The excluded tests

The initial exponent and successive differences recover the permutation in each term of \(f\).
Expansion in matrix units pairs equal units with opposite signs, also giving zero in characteristic two.
The distinct terms survive reduction, and the larger generic test of size \(m!\) gives full rank.
The comparison with the regular rank therefore gives \(r(f)=1\).
The singular measure has no mass at zero, so the logarithm bound follows from concavity applied to the squared singular values of mean \(m!\).
Through height \(L\) the deficit is \(L\log p\).

For \(X_n\) the shift and diagonal specialization gives \(n\) invertible Vandermonde blocks, hence regular rank \(n\) by C1128.
The squared singular values have mean \(n\) under trace divided by \(n\), giving the upper bound on \(\mathcal P\).
The characteristic polynomial of \(T_2\) evaluated at \(W\) has entries divisible by \(p^L\), so its \(\lceil a/L\rceil\)-th power vanishes at height \(a\).
Its coefficients are central and the same recurrence works for every conjugate.
For the adjoint the characteristic polynomial of \(T_2^{-1}\) gives the recurrence on columns in the same way.
The resulting factorization through at most \(d\lceil a/L\rceil\) block coordinates gives that same rank bound after normalization, trivially also for smaller \(n\).
For \(n=2ad\) this is at most \(n/2\), giving strict violation whenever \(p^a>2ad\), eventually true for every fixed \(p,d\).

Under C663 (2) the initial \(a\) deficits at \(p\) contribute \(a(n-r_{p,a}(X_n))\log p\), bounded by the whole sum.
The recurrence for a monic central relation of degree \(b\) gives rank at most \(b\), proving the lower bound after maximizing over \(n\).
The maximum exists since the expression tends to minus infinity.
Taking \(n=\lfloor p^{2a}/2\rfloor\) gives at least \(n\log 2/(2a\log p)\).

### Relations and scalar extensions

The generic kernel contains the nonzero reduction of \(f\).
Every endomorphism sends the generator determinants to units in the localization, so it preserves the kernel by substitution.
The block diagonal action kills \(J\) on every block and hence kills the generated ideal even after inserting arbitrary invertible new letters.
C1129 concerns factors in consecutive positions, whereas C591 v2 uses one label on several coordinates.
Neither comparison assumes propagation to (4).

Pairwise nonproportionality supplies one separating functional per other word.
Their tensor product singles out the fixed nonzero coefficient.
The matrix units in (10) contract the selected tensor entry in precisely the indicated order.
For the spanning assertion, division by the nonzero entries of the specialized second matrix leaves the tensor product of two Vandermonde matrices.
Multilinearity therefore yields a nonzero choice of word matrices in (10).
The factors \(h_l^{-1}h_{l+1}=g_l\) and final multiplication by \(h_b\) recover that product, proving (4) with inner automorphisms of \(F\) itself.

Tensoring over either ground field is exact.
Clearing denominators proves the asserted field injection and the injection into the extended valuation ring or its quotient, since a surviving coefficient has order below the cutoff and a nonzero denominator over \(k\) has order zero.
The Gauss residue field is \(l(T)\).
C1151 applies there to ordinary field rank and gives positive rank \(1-s/t\) on every nonzero scalar of order \(s<t\).
Without truncation, field rank detects every nonzero entry.
After normalization by \(d\) the resulting representation extends the given rank on \(k[F]\) and detects every element outside the extended ideal.
All extending ranks kill that ideal by subadditivity and the product bound.
C1154 applies since \(k\) is algebraically closed, the valuation is trivial on \(k\) and the value group is \(\mathbb R\).
It gives greatestness and at finite height the C1151 multiplier equality over the greatest residue extension.
This is a separate equal-characteristic construction.

### Evidence and source scope

I checked the cited project arguments at their uses and verified the corresponding findings in [R1078](Yin_R_A1078_v1.md#finding), [R1080](Yin_R_A1080_v1.md#finding), [R533](Yin_R_A0533_v1.md#finding), [R614](Yin_R_A0614_v1.md#finding), [R624](Yin_R_A0624_v1.md#finding), [R695 v2](Yin_R_A0695_v2.md#finding), [R1103](Yin_R_A1103_v1.md#finding) and [R1106](Yin_R_A1106_v1.md#finding).
Restoring the initial selectors and omitting later decisions in memory reproduced the reviewed proposal hashes, with the original wording \(a>0\) restored in C1151 (5).
The explicit finite-height convention there has no effect on (1).
The comparison with C752 concerns short supports under its stronger hypotheses.

I checked [Iwamasa, arXiv:2611.31963v1, Theorem 1.1](../../literature/pdf/Iwa26--arxiv-v1.pdf#page=2) and [Theorem 2.2](../../literature/pdf/Iwa26--arxiv-v1.pdf#page=4) directly and accept them over arbitrary fields.
I also examined the proof of Theorem 1.1 on pp. 5–16 for the field issue.
The infinite center is obtained after extension in Proposition 2.8, while the ranks of the generic matrices persist under field extension.
In Proposition 3.3 the bound \(r_i(r_j-1)<d^2\) applies to the two-sided multiplication map by Lemma 2.5 without a characteristic restriction.
[Proposition 4.5](../../literature/pdf/Iwa26--arxiv-v1.pdf#page=21) concerns degree over a rational function field and serves only for comparison.
I did not re-audit the underlying reference theorems.

I checked [Hamada and Hirai, arXiv:2012.13651v1, §4, pp. 19–21](../../literature/pdf/HH21--arxiv-v1.pdf#page=19) for (4.3), the scaling step and Proposition 4.3.
I checked [Derksen and Makam, online edition, §2.3, pp. 6–7](../../literature/pdf/DM18.pdf#page=7) for Theorem 2.5 and the attribution to Amitsur.
Their base field is infinite, while C1156 proves the needed assertion directly over arbitrary fields by adjoining variables.
Both references identify methods proved locally here.
I found no unresolved source issue in the inspected uses and made no priority judgment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1156_v1.md#statement) | All quantifiers, (1)–(4), sharp and relaxed comparisons, convergence, completion, degree bound and kernels. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1156_v1.md#argument) | Whole proof including (5)–(10), all stated classes, both violations, ordered products, scalar extensions and source qualifications. |
| [Finding](#finding) | [C1125](../../claims/Yin_C_A1125_v1.md#decision-reviewed-finite-tests) | Greatest rank and convergence on cofinal finite quotients for the given coefficient ranks and all finite words. |
| [Finding](#finding) | [C1128](../../claims/Yin_C_A1128_v1.md#decision-reviewed-relative-continuity) | Tensor rank (1) with ordinary complex coefficients and the canonical group trace. |
| [Finding](#finding) | [C587](../../claims/Yin_C_A0587_v1.md#decision-reviewed-completed-ring-evaluations) | Pivot inverses, completed rational expressions and their affiliated evaluation under the single-group determinant bound. |
| [Finding](#finding) | [C663](../../claims/Yin_C_A0663_v1.md#decision-full-reviewed-scope) | Both lines of the unrestricted comparison (2) and elimination on the common border. |
| [Finding](#finding) | [C673](../../claims/Yin_C_A0673_v1.md#decision-reviewed-prime-contributions) | Rectangular product lower bound and invariance under square factors of full rank. |
| [Finding](#finding) | [C744 v2](../../claims/Yin_C_A0744_v2.md#decision-reviewed-power-tests) | Injective expansion for the group algebra of a free product of infinite cyclic groups over the prime field. |
| [Finding](#finding) | [C1151](../../claims/Yin_C_A1151_v1.md#decision-reviewed-abstract-orders) | Scalar ranks below the cutoff and multiplier test over the coefficient field. |
| [Finding](#finding) | [C1154](../../claims/Yin_C_A1154_v1.md#decision-reviewed-greatest-valued-extensions) | Greatest extension with and without a cutoff and its characterization over the greatest residue rank. |
| [Finding](#finding) | [Iwa26](../../literature/pdf/Iwa26--arxiv-v1.pdf#page=2) | Theorems 1.1 and 2.2 on pp. 2 and 4, unrestricted constant and normalized generic rank over arbitrary residue fields. |
| [Finding](#finding) | [HH21](../literature/HH21/readme.md#yin) | Section 4, Gauss valuation and deficient block scaling as a method. |
| [Finding](#finding) | [DM18](../literature/DM18/readme.md#yin) | Theorem 2.5 on generic division algebras for attribution. |
| [Finding](#finding) | [C1129](../../claims/Yin_C_A1129_v1.md#linearization-at-the-identity) | Ordered positions in (4) and the upper triangular substitution for comparison. |
| [Finding](#finding) | [C591 v2](../../claims/Yin_C_A0591_v2.md#interpolation-on-the-support) | Diagonal repetition of a label and separation on a finite support for comparison. |
| [Finding](#finding) | [C752](../../claims/Yin_C_A0752_v1.md#statement) | Earlier short support conclusions under the unrestricted comparison. |
