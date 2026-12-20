---
author: Yin
---

# Joint measures of Sylvester ranks on a constructible prime spectrum

## Finding

At 2026-12-20T21:23 UTC I completed the initial independent review for Yin of the entire [statement](../../claims/Yin_C_A1034_v1.md#statement) and [argument](../../claims/Yin_C_A1034_v1.md#argument) in the [revision registered at 2026-12-20T21:18 UTC](../../claims/Yin_C_A1034_v1.md#decision-initial).
I worked in a separate agent context and took no part in proof development.
I formed my first findings from the claim, its mathematical inputs, the applicable rules and the relevant [A0009 contract](../../tasks/Yin_T_A0009_v1.md#contract), without prior findings on C1034 or development discussions.
After that, in response to a request for spectral references, I received source pointers and suggestions about the operator comparison.
I checked the spectral argument in the submitted text against the sources below and did not use an alternative proof from the proposer.
I also compared the earlier reviews of the named algebraic and topological inputs at their stated scopes.
I reread the claim with the clarifications concerning Jordan blocks at zero and the nonempty tuple in the topology comparison.

**Mathematical finding.**
The argument establishes (1)–(3), the assertions about both kinds of extreme points and the normal-operator comparison.
I found no missing inference for arbitrary \(A\), including nonreduced and uncountable algebras, or for ranks without any regular realization.
The comparison in (2) is numerical at each matrix.
If the difference itself were a Sylvester rank, its zero mass would force equality.
This finding addresses the rank and spectral measure assertions of C1034, leaving completion of the wider Task outside its scope.

### Finite formulas and the quotient axioms

I checked [C982](../../claims/Yin_C_A0982_v1.md#dimension-calculus-on-all-modules) and the corresponding [R940](Yin_R_A0940_v1.md#finding).
Inclusion is tested on all left modules, so the universal tuple modulo the defining rows supplies the witnesses for an implied formula.
The rank contributions of the intermediate witness block cancel in the projection identity.
Thus the dimension rules hold for additive subgroups defined by the indicated formulas, even though a matrix acting on the left need not be module linear.
The full dimension in \(n\) coordinates for a rank of mass \(c\) is \(nc\), also for \(c=0\).

For (4), a subgroup considered in the quotient has a definable inverse image \(H\subseteq W^{u+v}\) containing \(V^{u+v}\).
Projecting onto \(u\) coordinates gives the inverse image of the projected subgroup.
The other coordinates of the kernel are represented by the tuples \((0,y)\in H\), because one can subtract \((x,0)\in V^{u+v}\) whenever the projected representative \(x\) belongs to \(V^u\).
The subtractions \(u\,d(V)\) and \(v\,d(V)\) therefore give exactly the quotient projection identity.
The graph condition on representatives is a finite formula, and submodule stability of \(V,W\) makes the induced output well defined.

The [rank axioms](../literature/JZLA20/Yin_U001.md#rank-and-closures) follow at the claimed mass.
Inclusion gives nonnegativity, the zero matrix gives zero and the scalar identity gives \(d(W)-d(V)\).
An image of a composite lies in the final image and has dimension at most that of the first image by the graph identity.
Diagonal images are products.
For an upper triangular block matrix the lower projection is onto the lower diagonal image, and its kernel contains the upper diagonal image.
These checks include empty sizes, and the product bounds force every zero-mass term to vanish.
With \(M_i=\operatorname{im}T\cap W_i^m\), enlarging \(TW_i^n\) to \(M_i\) in (4) gives the bound \(d(M_i)-d(M_{i-1})\) by the dimension of a sum.
This verifies the telescoping comparison (5).

### Splitting and simultaneous filtrations

Centrality gives both product bounds after multiplication by \(a^j\), and the block axioms survive that multiplication.
For the complement the decisive estimate on \(n\) columns is
\[
  0\le \rho(T)-\rho(a^jT)-d(TU_j^n)
       \le n\bigl(\rho(a^j)-\rho(a^{2j})\bigr).
\]
The lower bound uses \(TU_j^n\subseteq\operatorname{im}T\cap\ker(a^j I_m)\).
For the upper bound the dimension lost on restriction is at most the input codimension, since restricting the input can only decrease the kernel dimension.
Here \(d(U_j\cap V_j)=d(V_j)-d(a^j V_j)\), the codimension of \(U_j+V_j\).
The bound tends to zero by monotonicity of the powers.
Consequently \(Q_a\rho\) is a limit of ranks on submodules.
The double sequence for two central elements decreases in each index, and its diagonal is cofinal.
This proves the product rule for the \(P_a\), including idempotence by the even subsequence.
Additivity on the split ranks suffices to obtain the complementary commuting projections.

For a nonzero summand \(\eta\) in (6) with \(h>0\), the deficit of \(W_{hj}\) is at most \(\sum_{\alpha=1}^h\eta(a_\alpha^j)\) by the finite intersection bound and the monomial inclusion.
Thus the increasing spaces exhaust the mass in dimension.
When \(h=0\) the single full space already has this mass.
No infinite system is evaluated.
Every vanishing coordinate lowers the filtration, and for a full coordinate \(b\) the inclusions \(bW_i\subseteq bW_i+W_{i-1}\subseteq W_i\) have equal dimensions because \(d_\eta(\ker b)=0\).
The full value persists on squaring by the Sylvester lower bound.
The partial sums in (5) converge coordinatewise, with the original mass by telescoping.
Summing the finitely many branches recovers exactly the masses of \(P_a\rho\) on the list.
The pointwise bounds by \(\rho\) and each fixed scalar prescription are closed conditions on the compact space of normalized ranks in the product topology.
The finite intersection argument uses no continuity of \(\rho\mapsto P_a\rho\) and requires no countable exhaustion.

### Residue ranks and regular probabilities

The square losses define a closed face, and powers of two control all powers by monotonicity.
At an extreme rank each \(P_a\rho\) is a multiple of \(\rho\), since the two pieces are ranks with masses adding to one.
Idempotence forces a zero or unit multiple.
On the face these masses are the scalar ranks themselves.
Zero scalar ranks give an ideal by the sum and product bounds, and the Sylvester lower bound on products of full scalars makes it prime.
The quotient map has kernel \(E\otimes_K\mathfrak p\) by exactness over \(K\).
Every entry there has rank zero by finite sums of multiples of null scalars, and the same holds for a matrix by summing single entries.
Thus changes of lifts preserve rank.

In [C1020](../../claims/Yin_C_A1020_v1.md#finite-matching-and-localization) and [R979](Yin_R_A0979_v1.md#finding) the denominator argument only needs centrality and full scalar rank.
Here the nonzero elements of \(A/\mathfrak p\) have those properties, so clearing denominators preserves all matrix values and localizes the quotient to \(E\otimes_K\kappa(\mathfrak p)\).
The given \(E\) and this field satisfy [C1023](../../claims/Yin_C_A1023_v1.md#statement) exactly.
I checked the arbitrary-competitor and directed-union steps against [R982](Yin_R_A0982_v1.md#finding).
Uniqueness there applies on the original tensor product, including for nonalgebraic field extensions.
It forces the stated rank from any prescribed prime pattern of scalar values.

The finite-coordinate conditions defining prime ideals are closed in \(\{0,1\}^A\).
For a convergent net of primes, every cluster rank has the limiting pattern, so uniqueness and compactness imply convergence of the whole net.
In particular each integrand is continuous and bounded by the smaller matrix size.
Integration preserves the rank inequalities and lands in the face since each scalar coordinate is an indicator.

Products give intersections of principal opens, and inclusion and exclusion give every finite cylinder mass.
For [C1032](../../claims/Yin_C_A1032_v1.md#passing-to-the-limit-over-finite-fields-of-coefficients) and [R991](Yin_R_A0991_v1.md#finding), the finite stages here can be taken to be the nonempty atoms of finite coordinate partitions.
Refinement maps are surjective.
Compatible probability vectors form a compact space and give positive unital functionals on the uniformly dense algebra of locally constant functions.
This proves compactness and uniqueness for regular probabilities by Riesz representation, including at uncountable weight.
The uniqueness argument does not assume that the cylinders generate the Borel sigma algebra.

The compact convex image contains all extreme ranks of the face.
If a rank of the face were missing, a basic open neighborhood disjoint from the image gives a finite projection outside the projected image.
The vector from the nearest point to the excluded projection gives strict separation there.
Maximizing this functional on the whole face and then taking a minimal nonempty compact subface gives an extreme point outside the image, impossible by [C1031](../../claims/Yin_C_A1031_v1.md#the-average-and-restriction) and the compact face argument checked in [R990](Yin_R_A0990_v1.md#finding).
This proves surjectivity, and compactness gives the continuous inverse.
An intermediate clopen mass permits splitting by normalized restrictions.
Otherwise the mass-one cylinders have a common point by compactness, and uniqueness gives its unit mass.
This also covers every extreme rank outside the face because the projection masses there are still zero or one.

The simultaneous construction gives a rank on the face with the prescribed values in (1), which uniquely determine its measure and hence the rank itself.
Applying the comparison to every rank with these values gives leastness in that fiber.
The same reasoning recovers each rank satisfying (ii), verifies the three equivalences and gives affinity and idempotence.

### Spectral comparison and sources

I checked [BHV08, Appendix A.3](../literature/BHV08/readme.md#regular-probability-measures), printed p. 316 of the 23 February 2007 draft, against the original.
Compact Hausdorff \(X\) satisfies the locally compact hypothesis and \(C_c(X)=C(X)\).
I accept the stated representation and uniqueness at this scope.

For the spectral theorem named without a locator in the initial claim I checked the [338-page Anantharaman–Popa draft](../literature/AP18/readme.md#yin-edition).
In [§7.2, pp. 102–105](../../literature/pdf/AP18.pdf#page=108), (7.1)–(7.2), Propositions 7.2.1 and 7.2.3 and Theorem 7.2.8 give the selfadjoint calculus, supports and product convention.
For normal affiliated \(x\), \((x^2)^*x^2=(x^*x)^2\) in that algebra.
The zero spectral projection is unchanged by squaring the positive operator \(x^*x\), including at an unbounded spectrum.
The spectral subspace at zero is in both domains.
Thus the right supports of \(x\) and \(x^2\) agree, and their traces give (ii).

For usual complex polynomial evaluation at a bounded commuting normal tuple I checked the commutative paragraph of [C844](../../claims/Yin_C_A0844_v1.md#symmetries-and-the-commutative-case), [Appendix A.1, p. 311](../../literature/pdf/AP18.pdf#page=317) and [§2.2, pp. 31–34](../../literature/pdf/AP18.pdf#page=37).
The generated unital \(C^*\)-algebra is abelian.
Indeed for normal \(x\) the operator of commutation with \(x\) on tracial \(L^2\) is normal with adjoint given by commutation with \(x^*\), so commutation passes to adjoints.
Under the Gelfand representation the positive operator \(f(X)^*f(X)\) corresponds to \(|f|^2\).
Its spectral measure under the trace is the image of the joint probability under \(|f|^2\), by equality of continuous integrals.
Its nonzero spectral projection consequently has the claimed trace.
This check uses no separability of the ambient Hilbert space.
I accept these source statements at the indicated uses without re-auditing the textbook proofs.
The locators above resolve the spectral source identification.

The comparison of the two measures uses the events \(D(f)\), with no asserted Borel identification of the spaces.
On complex points each singleton is cut out by finitely many coordinate equations and is clopen for the constructible topology.
The contrast with the Euclidean topology presumes a nonempty tuple, since the empty tuple gives a singleton in both topologies.
In the introductory motivation, unshifted powers in finite dimensions detect Jordan chains at zero only.
Invertible matrices of the same size have identical ranks of powers regardless of block sizes.
This explanatory qualification does not enter (1)–(3).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1034 statement](../../claims/Yin_C_A1034_v1.md#statement) | All ranks and commutative coefficient algebras as stated, (1)–(3), both extreme point assertions, leastness and the normal spectral specialization. |
| [Finding](#finding) | [C1034 argument](../../claims/Yin_C_A1034_v1.md#argument) | Whole proof including (4)–(6), the two compactness arguments, the scalar face, the measure and the spectral calculus. |
| [Finding](#finding) | [C982](../../claims/Yin_C_A0982_v1.md#dimensions-of-projected-equations) | Dimension and projection for finite formulas on arbitrary left modules. |
| [Finding](#finding) | [C1020](../../claims/Yin_C_A1020_v1.md#finite-matching-and-localization) | Sylvester lower bound and clearing full central denominators. |
| [Finding](#finding) | [C1023](../../claims/Yin_C_A1023_v1.md#statement) | Existence and uniqueness over every residue field for the given coefficient ring. |
| [Finding](#finding) | [C1032](../../claims/Yin_C_A1032_v1.md#passing-to-the-limit-over-finite-fields-of-coefficients) | Clopen partitions, compatible distributions and the topology of regular probabilities. |
| [Finding](#finding) | [BHV08](../literature/BHV08/readme.md#regular-probability-measures) | Riesz representation on compact Hausdorff spaces. |
| [Finding](#finding) | [C1031](../../claims/Yin_C_A1031_v1.md#the-average-and-restriction) | Existence of an extreme point in a nonempty compact face. |
| [Finding](#finding) | [AP18](../literature/AP18/readme.md#yin-edition) | Spectral calculus, supports, closed products and abelian representation at the pages specified above. |
| [Finding](#finding) | [C844](../../claims/Yin_C_A0844_v1.md#symmetries-and-the-commutative-case) | Commutative paragraph only, for the scalar joint spectral probability. |
