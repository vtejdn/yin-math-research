---
author: Yin
---

# Independent review of central ranks under a nilpotence bound

## Central rank tests

At 2026-12-13T01:53 UTC I independently reviewed for Yin the [working-tree candidate of 2026-12-13T01:48](../../claims/Yin_C_A0420_v1.md#decision-central-rank-tests).
I received the fixed work, assignment and research objective in a separate context and took no part in development or repair.
I reconstructed the [statement](../../claims/Yin_C_A0420_v1.md#statement), [whole proof](../../claims/Yin_C_A0420_v1.md#argument) and necessary mathematical inputs without drafts, development discussion or defenses.
I reported initial findings before reading the prior reviews used below for unchanged inputs.

The proof establishes (2) and (3), the equivalence of closure equality with (4) and with the absence of a pair satisfying (5), all the spectral projection assertions and the two-valued square witnesses.
I found no unresolved mathematical premise.
Only the application to the deletion question singles out torsion-free groups.

### Central supports and the finite comparison

In [C409](../../claims/Yin_C_A0409_v1.md#the-gap-on-a-central-cut) take \(H=G\).
Then \(Z=Z(M)\), \(S=R\), and \(1\le b\le\iota(R)=B\).
I checked the dimension differences, gap and nilpotent construction with [R351](Yin_R_A0351_v1.md#nilpotence-index).
For \(b>1\) the orthogonal family on a common central cut gives successive factors \(p_{i+1}g_i p_i\) whose ordered product of length \(b-1\) is nonzero.
Their sum is a scalar element of index \(b\) by orthogonality.
The gap for projection differences and the additive subgroup containing one give the grid \(m_\chi^{-1}\mathbb Z\) at each character with \(m_\chi\le B\).
By the dimension difference formula the grid includes the dimension of every matrix projection over \(R\).
The matrix size bounds this dimension, so only finitely many values occur.
The trace is summed on diagonals throughout.

The [JZ19 journal source record](../literature/JZ19/Yin_U001.md#regular-closure-definitions), Sections 3–4, pp. 476–481, gives the positive definite involution, relative inverses and regular closure used here.
Matrix regularity and uniqueness of the inverse between supports give the same support projections inside the ambient affiliated algebra, with rectangular matrices handled by zero padding.
This covers finite joins, coordinate images and each subtraction in the comparison.
It also gives \(D\subseteq R\), since a relative inverse of a unit is its inverse.

Write \(z=s(T(p))\).
Every \(p_j\le z\), and on the central zero set of \(T(p_{j+1}-p_j)\) faithfulness gives equality of the two projections.
The inequalities for a generator and its inverse then give equality under conjugation there.
The cut of \(p_j\) is central since the group generates \(M\), so on this cut it agrees with \(z\).
At a character with value one on \(z\), the finite spectrum and gap give a starting value at least \(1/B\).
Until the value reaches one, each of the \(B-1\) increments is at least \(1/B\).
This proves (2), including \(B=1\) and \(p=0\), without requiring the intermediate cuts in \(R\).

Let \(h_Q=\bigvee_j\operatorname{lp}(F_jQ)\).
A central projection kills \(h_Q\) precisely when it kills \(Q\).
Thus the translates of the coordinate images by the ball span the central support of \(Q\) by (2).
Equation (6) makes every coordinate image of \(P\) orthogonal to that span, also after restriction to any central cut.
For a tested rectangular matrix \(K=E_i^*gF_j\), write \(Y=P K Q\) using the current projections.
The new remainders satisfy
\[
  (P-\operatorname{lp}(Y))K(Q-\operatorname{rp}(Y))=0
\]
since they compress \(Y\) to zero.
Further subprojections preserve this equality.
After the finite pass (6) applies to all products at once.
Polar decomposition preserves the difference of the two dimensions at each step, so the positive set of the difference is exactly the central support of the first remainder.
Coordinate images and (2) put this support in \(R\).
Comparing \(q\) copies of a projection with \(I_p\) gives the strict threshold \(p/q\) for \(p,q>0\), and the zero threshold is just the central support.
Finite Boolean operations recover every spectral projection, including the zero level.

### Points and bounded multipliers

Basic cylinders in \(X\) are the sets \([e]\), since complements and finite intersections correspond to Boolean operations.
A nonzero \(e\) extends to a maximal proper filter, and maximality makes its indicator a point of \(X\).
Equivalently, if a basic open cover had no finite subcover, the complements would generate a proper filter whose extension misses the cover.
This verifies compactness directly and applies also when the Boolean algebra is infinite.
Every clopen set is a finite union of basic ones.
On each nonzero cell of a finite common refinement there is a point, so dimensions, order and equalities are detected on \(X\).
The proof never evaluates an arbitrary affiliated operator at such a point.

For \(E=\operatorname{rp}(A)\), the identities \(AE=A\) and \(A^{[-1]}A=E\) identify the affiliated kernels of \(AV\) and \(EV\).
Thus only bounded coefficients occur in the two applications of [C12 v2](../../claims/Yin_C_A0012_v2.md#exact-generic-rank-for-rectangular-laurent-matrices), checked with [R38 v2](Yin_R_A0038_v2.md#whole-proof-finding).
The finite coefficient set admits common nonzero rescaling into the radius-two disks, each covered by sums of two circle variables.
Unnormalized scalar rank is unchanged by that rescaling, and the finite torus theorem gives an actual maximizer.
For each fixed allowed direction \(Y\), the rank of the displayed polynomial at \(t=1+z\) is bounded by the maximum except possibly at \(z=-1\), by the invertible factor for \(t\ne0\).
Its supremum is attained almost everywhere by the same theorem.
The bound therefore holds at \(-1\) too.

At \(t=0\) the two domain summands \(Q\) and \(I-Q\) give the images of \(C\) and \(EY(I-Q)\) separately.
The closed span is the orthogonal sum of the range of \(P\) and the closure of the range of \((E-P)Y(I-Q)\).
Any nonzero second summand would strictly increase scalar rank by faithfulness.
Taking single entries therefore gives (6) for the remainders \(E-P\) and \(I-Q\).
Their dimensions are \(r(A)-r(C)\) and \(k-r(C)\), both nonnegative with disjoint supports.
This proves the simultaneous pointwise minimum, even at equality or zero, by a single multiplier for each \(A,k\).
Adjoints preserve the ball by symmetry.
Zero input size, if allowed, gives the zero product directly.

### Recovering the closures

For \(x\ne y\) a separating projection or its complement has values \(0,1\) in the required order.
When it belongs to \(D\), its finite expression uses only actual inverse gates.
The [Schur recursion](../../claims/Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) checked in [R38 v1](Yin_R_A0038_v1.md#whole-argument-finding) applies with constant group-ring coefficients.
At each inversion the existing denominator and the Schur complement are units, giving a new invertible denominator.
The elementary triangular factors preserve ranks on every central cut, so the border has rank \(j-1+e\), including an empty denominator when \(j=1\).

Conversely, amplifying a witness by a common denominator makes the rank excess over its minimum \(a\) at least one on \(O_A\).
For \(a>0\), the left compression \(C\) has full row support by faithfulness, so \(CC^*\) is an affiliated unit.
I checked the [positive pivot argument](../../claims/Yin_C_A0132_v1.md#argument) with [R166](Yin_R_A0166_v1.md#maximal-rank-fibers) and [R354](Yin_R_A0354_v1.md#comparison-of-block-ranks).
A kernel column of the first diagonal compression, extended by zeros, is killed by the positive square root by properness.
It must vanish since the original matrix is a unit.
Triangular congruence then leaves a positive unit in the complementary block, allowing induction by scalar inverses in \(D\).
This argument also works for unbounded entries.

The Gram formula gives \(P=\operatorname{rp}(C)\le\operatorname{rp}(L)\).
Hence the initial support of \(L(I-P)\) is \(\operatorname{rp}(L)-P\), since \(L\) is injective on its initial module.
For \(a=0\) the same subtraction uses \(P=0\).
The two multipliers with \(k=1\) leave a scalar in \(D\) with rank one on \(O_A\) and zero elsewhere.
Both supports are the corresponding central projection by faithfulness.
On their common cut two such elements are affiliated units, so multiplication represents intersection.
The sum of their products with their adjoints has kernel the intersection of the two kernels and represents union.

Fix \(y\in U_0\).
The complements of the separating \(O_A\) cover \(X\setminus U_0\), giving a finite intersection inside \(U_0\) containing \(y\).
A finite union now covers \(U_0\) exactly by compactness.
Apply the same argument to its complement.
Zero and the identity suffice for empty and full sets, covering singleton \(X\) as well.
The sum \(uu^*+vv^*\) is invertible on the two complementary cuts, so the formula in the claim recovers the projection itself by division closure.

For a positive level \(p/q\) of \(r(b)\) with cut \(e\), the \(p\)-column compression has range support under that of the \(q\) copies of \(eb\), and initial support under \(eI_p\).
Both inclusions are equalities by equality of the corresponding dimensions \(pe\).
Adding the complementary identity to the Gram matrix therefore gives a positive affiliated unit.
The resulting projection formula over \(D\) recovers \(\operatorname{lp}(eb)\) on a diagonal entry.
The zero level contributes nothing, and only finitely many positive levels occur.
The displayed formula for \(b^\dagger\) then inverts \(b\) between its supports and vanishes on the complementary final support.
Thus \(D\) is closed under relative inverses and adjoints, proving \(R\subseteq D\).

### Lists of tests and source scope

For a fixed ordered pair, a single witness forces a strict increase of its integral as soon as the measure gives positive mass to \(y\).
In reverse, for each finite list there are only finitely many vectors \(v(z)\).
Their cone with the coordinate vectors is closed because dependence elimination on the positive coefficients leaves an independent sublist, and there are finitely many such closed cones.
If the cone contains \(-v(y)\), discard the coordinate-vector terms to get the required inequalities and normalize with the additional weight one at \(y\).
This works also when \(v(y)=0\), and the empty list admits the point mass at \(y\).

Otherwise let \(h\) be the nearest point to \(-v(y)\) in the cone.
Testing \(0,2h\) gives \(w\cdot h=0\) for \(w=h+v(y)\).
Testing all generators gives their nonnegative pairing with \(w\), and \(w\cdot v(y)=\|w\|^2>0\).
The coordinate vectors force \(w\ge0\).
The active equalities have a rational basis for their solution space by elimination, so rational approximation within that space preserves the finitely many strict inequalities.
Clearing denominators gives a nonzero nonnegative integer vector.
Taking the indicated copies realizes its weighted sum as one matrix, minimized at \(x\) and strictly larger at \(y\).
Thus failure at the fixed pair gives a measure for every list, with no uniform lower bound asserted for its mass at \(y\).

For attribution I checked Farkas' lemma in [BV04, Section 5.8, p. 263, (5.87)–(5.88)](../../literature/pdf/BV04.pdf#page=277), seventh printing with corrections, 2009, including the displayed signs.
Use all the distinct \(v(z)\) and coordinate vectors as the rows of the real matrix there, take \(c=v(y)\), and use \(-w\) as its primal variable.
The two systems then give exactly the real separation and cone membership alternatives.
The claim proves this step directly and supplies the rational approximation and rank realization separately.
I did not audit the book's foundations of linear programming duality.

I checked the [finite block criterion](../../claims/Yin_C_A0412_v1.md#decision-reviewed-comparison-of-block-ranks) with [R354](Yin_R_A0354_v1.md#comparison-of-block-ranks).
In that case central projections are sums of block identities, and each central rank is constant on a block since its spectral projections belong to this Boolean algebra.
Taking the normalized trace on that block gives exactly the earlier rank.
Its fixed convex combination uses the finite block hypothesis.
The present argument uses neither scalar trace discreteness nor a limit of measures with positive mass retained.

Finally I checked the [A0003 contract](../../tasks/Yin_T_A0003_v3.md#contract) against [C131](../../claims/Yin_C_A0131_v1.md#which-rationality-is-detected).
Its original finding was a self-review, and [R172 v2](Yin_R_A0172_v2.md#whole-finding) independently checked the required equivalence.
The [JZ19 source record](../literature/JZ19/Yin_U001.md#epic-rank-linearization), Propositions 6.1 and 4.2, gives the balanced tensor equalizer for \(R\).
Generator differences telescope also for inverses.
Clearing both outer legs including \(u\) and negating the resulting finite-rank tuple gives the sign \(sP_e b-aP_e t\).
Conversely, the two tensor legs of every finite-rank operator lie in \(L^2(M)\subset U\), and canceling the outer units after balancing gives the equality for that same \(u\).
Hence the existential equation detects \(R\) on every affiliated input, and detects \(D\) on all of them exactly when the closures agree.

I found the source coverage adequate at these scopes, reusing the inspected journal record and the cited fixed reviews without a fresh audit of the underlying papers.
This finding decides neither finiteness of \(B\) for arbitrary torsion-free groups nor whether an obstructing pair can occur.
It makes no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Central rank tests](#central-rank-tests) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Central rank tests](#central-rank-tests) | [Statement](../../claims/Yin_C_A0420_v1.md#statement) | All hypotheses, central projections, (2)–(5), both multiplier directions, square witnesses and list-dependent measures. |
| [Central rank tests](#central-rank-tests) | [Argument](../../claims/Yin_C_A0420_v1.md#argument) | Whole proof, boundary cases, source uses, finite block comparison and Task implication. |
| [Central rank tests](#central-rank-tests) | [Central gap](../../claims/Yin_C_A0409_v1.md#decision-reviewed-nilpotence-index) | Full center at equal groups, scalar index bound and grids for all matrix projections. |
| [Central rank tests](#central-rank-tests) | [Regular closures](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Positive definite involution, matrix supports, relative inverses and regular closure. |
| [Central rank tests](#central-rank-tests) | [Generic rank](../../claims/Yin_C_A0012_v2.md#exact-generic-rank-for-rectangular-laurent-matrices) | Bounded torus family and specialization of the polynomial at zero. |
| [Central rank tests](#central-rank-tests) | [Schur realization](../../claims/Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) | Constant coefficients, actual inverse gates and rank of the square border. |
| [Central rank tests](#central-rank-tests) | [Positive pivots](../../claims/Yin_C_A0132_v1.md#argument) | Affiliated inversion in finite size over the division closure. |
| [Central rank tests](#central-rank-tests) | [Finite blocks](../../claims/Yin_C_A0412_v1.md#decision-reviewed-comparison-of-block-ranks) | Gram construction, normalization and fixed mixture only at finite denominator. |
| [Central rank tests](#central-rank-tests) | [Unrestricted equation](../../claims/Yin_C_A0131_v1.md#which-rationality-is-detected) | Detection of the regular closure for every affiliated input and equivalence of complete deletion with equality of closures. |
| [Central rank tests](#central-rank-tests) | [Balanced tensors](../literature/JZ19/Yin_U001.md#epic-rank-linearization) | Propositions 6.1 and 4.2 used for the unrestricted equation. |
| [Central rank tests](#central-rank-tests) | [A0003](../../tasks/Yin_T_A0003_v3.md#contract) | Existential witnesses for the same input and the conditional scope of the group criterion. |
| [Central rank tests](#central-rank-tests) | [Real alternatives](../../literature/pdf/BV04.pdf#page=277) | Farkas' lemma, p. 263, (5.87)–(5.88), for attribution only. |
