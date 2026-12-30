---
author: Yin
---

# Review of the reduction by the determinant at the identity

## Finding

At 2026-12-30T13:36 UTC an isolated agent outside the development of C2550 reviewed its complete v1 statement and argument for Yin.
The inputs were the fixed mathematics, the original contract, the indicated dependency passages and the applicable rules.
No prior review, proposed defense or development discussion was used.
I find all four tests, the intermediate estimates and the conditional application to the examples valid at the stated scope.
I used the cited results at the interfaces below, without certifying their entire dependency chains anew.

### Compression and uniformity

Injectivity makes every finite compression strictly positive as a quadratic form, even without a spectral gap.
For the bilinear pairing with matrix \(X_g\), the null spaces in the \(A\)-orthonormal coordinates are \(A^{1/2}K,A^{1/2}L\).
Passing to their orthogonal complements keeps exactly the positive singular values of \(T\).
Dividing the integral residual determinant by the two quotient volumes gives \(|\det J|\sqrt{D_KD_L}/D\).
The two-site determinant is \(D^2\prod_i(1-s_i^2)\), a positive integer.
These formulas give (1), the strict decrease for the smaller kernel determinant and the rank bound by \(s_i^2(1-s_i^2)\le1/4\).
The selected lattice stays primitive under iteration, and a restriction of determinant one is constant.

For infinite-order \(g\), translating the last site to \(e\) makes the preceding spans nested.
The successive determinant ratios therefore decrease weakly and stay at least one, since a smaller ratio would force eventual positive integers below one.
This proves (5).
The arithmetic mean bound gives \(\prod_i s_i\le(1-D^{-1/r})^{r/2}\).
Since \(D^{-1/r}\ge D^{-1}\) and \(r/(2D)\le1\), the resulting decrease is at least \(r/4\), giving the asserted sum of codimensions.

In (2) the adjugate clears the denominator, and bounded invertible elimination preserves injectivity.
For the summed trace the scalar block contributes \(\log d\) and scaling the complement contributes \(h\log d\), giving (3) also for a divergent logarithm.
The empty pivot has \(d=1\), and an empty complement can be replaced by a scalar identity.
Removing the nonidentity terms from \((B^*C^{-1}B)_e\) increases the complement, giving (4).
Thus for \(h>0\) the identity lattice has minimum length at least one and covolume at most \(D^{h/2}\).
The successive projection and lifting bound in C2541 therefore bounds the trace in a unimodular basis effectively.
C2549 (2) applies with this trace by positivity.
Its rectangular estimate uses collected integral coefficients and summed trace, hence also covers products after cancellation, with zero trace norm forcing the zero matrix.
Keeping the identity label alone in the capacity trial gives the stated \(D^2\) lower bound.

For the converse, \(D(Y^*Y)\le(\|Y\|_{\ell^1}^2/n)^n\) in size \(n\), and the logarithm doubles.
A finite bound on all injective inputs rules out the conditional divergent matrix of C1114 over the whole torsion-free class.
Consequently each submatrix rank is integral, so greedy column and then row selection gives an injective square of the original rank.
Coordinate restriction and projection cannot increase the upper singular counts, and the two positive measures have equal mass.
Truncating the logarithm from below gives the required lower bound for the original matrix, including the separate zero-rank case by convention.
Finite maxima over sizes and coefficient sums preserve effectivity.

### Determinants two and three

At two, (5) forces rank one at every nonidentity label in the support and the smaller kernel determinant is one.
In the nonconstant scalar case the last supported power and its inverse leave exactly the nearest-neighbor Gram matrix after signing.
The differences span densely in the model space, and the telescoping sums converge weakly to the individual unit vectors.
Taking the two weak limits successively preserves integral pairings between translates.
Thus distinct lines are orthogonal, and an incident vector orthogonal to a given incident vector must share both lines.
Independence limits such a pair to two sites, so finite support gives finite incidence.
The stabilizer injects into a finite set by evaluating at one incident site and is trivial by torsion-freeness.
The pairs \(\{b,tb\}\) then force precisely the two inverse labels, and the cyclic logarithm vanishes for either sign.

At three the rank-two step has both kernel determinants one.
A rank-one step either gives a constant restriction or permits one more step at two.
The resulting scalar or binary reduction has zero correction.
In the reduced binary metric the only case without a unit vector has diagonal entries two and off-diagonal entry of modulus one.
For the nonconstant pivot \(P^*P\), the positive block inequality and dense range of \(P\) give the unique bounded equivariant \(W\) with \(P^*W=y\) and \(W^*W\le z\).
On each orbit the two square-summable homogeneous tails vanish, so the recurrence gives an integral finite column and hence an integral convolution operator.
Full trace rank of the product forces injectivity of \(z-W^*W\), and the triangular factor has logarithm zero.
The remaining scalar reduction uses \((V^*xV)_e=6-2\epsilon x_g=2\).
The signed trinomial observation uses three distinct supported terms, whose squared coefficients sum to three.
The reduction gives no lower bound for the remaining signed scalars.

### Tests on the examples

Dense range supplies the row dimension condition in (6).
The independent selection argument works for arbitrary finite lists by quotienting a tight set or a single selected line when all proper sets have slack.
The difference between the augmentation and the selected invertible row matrix has rank at least \(a\).
Each subset of \(a\) independent outside rows extends with selected rows only, giving distinct minors and the Cauchy–Binet bound.
In C2542 (9) the augmented Schur complement vanishes in size \(N\) and all auxiliary pivots survive augmentation.
The allowed operations retain at least this nullity.
For the separate injective congruence test, divisibility of \(J\) gives \(D>|\det J|\ge q^r\).

In (7) the kernel of the identity block of the changed minorant generates a free subspace of its operator kernel by positivity and right translation.
The complementary ordinary rank thus bounds the regular rank from above.
Minimizing over the primitive kernel coordinates bounds the Schur complement below by \(s\) times the complementary block of \(M\).
That block of \(M\) and the restriction of \(A\) to the kernel lattice have positive integral determinants, giving the factor \(s^r\).
The same argument covers stabilization.

For the indicated C2495 data the largest prime is two, \(J\ge3k/4\) and \(k-J\ge1\) by the construction.
On the complement of \(E_J\), the polynomial norm bound and reciprocal polynomial gap bound the least integer multiplier in absolute value.
Domination by \(sH_J\) for \(s>1\) would allow its decrease by one, since the eigenvalue on \(E_J\) stays \(2^{-m}\).
The logarithmic upper bound follows from this spectral mass and the polynomial norm.

The strict norm test is equivalent to bounded positive invertibility after subtraction.
A nonzero row strictly decreases the identity determinant and spectral comparison prevents any increase in the logarithm.
Pulling the rows back through all preceding congruences gives the simultaneous stack, whose added identity columns vanish by integrality.
Every partial subtraction of an admissible stack works, and its coefficient sum and restriction to \(E_J\) satisfy (8).
Orthogonality of distinct left cosets tests existence of a first row on the support subgroup, while right cosets preserve the converse norm.
Bounded minima along an unbounded subsequence would therefore contradict uniformity after compression and padding, also in a common torsion-free restricted direct product.
Neither boundedness of these minima nor individual divergence follows from the test.

### Source scope

The cited source units support the substantive external uses inspected here.
HS07 (2.60) and bounded multiplicativity apply after multiplying normalized logarithms by the matrix size, with injectivity making omission of zero immaterial.
Gur04 Theorem 2.7 identifies the selection result by pairing each row with its output coordinate vector, and the argument also proves the needed case directly.
I used the recorded source checks without a fresh audit of the original publications.
The other comparisons are background, and this finding supplies no completion review of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2550 statement](../../claims/Yin_C_A2550_v1.md#statement) | All four tests, effectiveness and class-wide quantifiers. |
| [Finding](#finding) | [C2550 argument](../../claims/Yin_C_A2550_v1.md#argument) | Entire proof, (1)–(8), example obstructions and conditional subsequence conclusion. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Trace, uniformity and individual finiteness distinctions. |
| [Finding](#finding) | [C2549 (2)](../../claims/Yin_C_A2549_v1.md#statement) | Uniform effective coefficient bound for rectangular integral matrices. |
| [Finding](#finding) | [C2541 lattice bounds](../../claims/Yin_C_A2541_v1.md#ranges-of-lattice-slopes) | Bounded basis lengths by shortest-vector projection and lifting. |
| [Finding](#finding) | [C2541 converse](../../claims/Yin_C_A2541_v1.md#consequences-for-the-original-questions) | Rank selection, comparison and passage to all square inputs. |
| [Finding](#finding) | [C1114](../../claims/Yin_C_A1114_v1.md#statement) | Conditional torsion-free injective divergence only. |
| [Finding](#finding) | [C2540 (2)](../../claims/Yin_C_A2540_v1.md#statement) | Ordinary capacity normalization. |
| [Finding](#finding) | [C692](../../claims/Yin_C_A0692_v1.md#the-rational-flag-of-a-real-metric) | Primitive bases and quotient determinants. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Bounded multiplicativity and triangular formula. |
| [Finding](#finding) | [C2542 (8)](../../claims/Yin_C_A2542_v1.md#integral-pencils) | Infinite cyclic logarithm and pivot. |
| [Finding](#finding) | [C2542 (9)](../../claims/Yin_C_A2542_v1.md#bounded-inverses-on-the-same-group) | Augmentation nullity of the invertible pencils. |
| [Finding](#finding) | [C2542 auxiliary steps](../../claims/Yin_C_A2542_v1.md#prescribed-generators) | Invertibility of the augmented auxiliary block. |
| [Finding](#finding) | [C2054](../../claims/Yin_C_A2054_v1.md#one-marked-letter-in-each-row) | Independent row selection by induction. |
| [Finding](#finding) | [Gur04](../literature/Gur04/Yin_U001.md#edmonds-rado-property) | Rank-one selection attribution in Theorem 2.7. |
| [Finding](#finding) | [C2495 (1)–(5)](../../claims/Yin_C_A2495_v1.md#statement) | Parameters, augmentation, congruences, mass and polynomial bounds. |
| [Finding](#finding) | [C2495 (10)](../../claims/Yin_C_A2495_v1.md#gaps-for-a-nested-family-of-kernels) | Kernel, complementary gap and rank of the minorant. |
| [Finding](#finding) | [C2495 (11)](../../claims/Yin_C_A2495_v1.md#integral-lifting-and-the-complementary-spectrum) | Integral lift, reducing projection and change of multiplier. |
