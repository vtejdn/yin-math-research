---
author: Yin
---

# Generic maximality and comparison of Sylvester ranks at regular points

## Finding

At 2026-12-20T21:43 UTC I completed an initial independent review for Yin of the full [statement](../../claims/Yin_C_A1038_v1.md#statement) and [argument](../../claims/Yin_C_A1038_v1.md#argument) of [C1038 v1 registered at 2026-12-20T21:39 UTC](../../claims/Yin_C_A1038_v1.md#decision-initial).
I worked in a separate agent context and took no part in proof development.
I read the claim, its mathematical inputs, the applicable rules and the relevant [A0009 contract](../../tasks/Yin_T_A0009_v1.md#contract), then compared the reviews of the dependencies and checked the cited commutative algebra passages.
I received no prior finding on C1038, development dialogue or author defense.

**Mathematical conclusion.**
The argument proves maximality in every stated domain and the comparisons in parts 1–3 for all the indicated normalized Sylvester matrix ranks.
I found no unresolved mathematical step.
In part 2 the regularity and separability tests concern only primes of positive mass for the rank being compared.
The conclusion for a regular domain over a perfect field applies to every rank.
This is an algebraic comparison within A0009 and gives no completion assessment of the wider Task.

### The generic rank and field points

The hypotheses on \(E\) are exactly those of [C1023](../../claims/Yin_C_A1023_v1.md#statement).
I checked the successive field and directed union arguments against [R982](Yin_R_A0982_v1.md#finding).
In the successive step the two ranks agree over the intermediate tensor product, so [C982](../../claims/Yin_C_A0982_v1.md#the-extension) supplies a common rank on the coproduct.
In the faithful quotient the commutant of the larger field pulls back to a closed subring of the intermediate regular extension stable under available inverses.
Generation therefore gives the commuting images required for the tensor map, even for an abstract competing rank.
At an arbitrary union every finite matrix and every instance of the rank axioms lie in a finitely generated stage.
This yields existence and uniqueness on the actual tensor product for every field extension, and restriction along each inclusion of fields preserves the unique rank.

Every nonzero \(a\in A\) becomes a unit over \(\operatorname{Frac}(A)\).
A dominating rank must give it value one since this is the upper bound on a scalar.
As in [C1034](../../claims/Yin_C_A1034_v1.md#description-of-the-closed-face) and [R993](Yin_R_A0993_v1.md#finding), its diagonal repeats preserve each matrix value by the Sylvester inequality.
Thus [clearing central denominators](../../claims/Yin_C_A1020_v1.md#finite-matching-and-localization) extends the rank to the fraction field tensor product, where uniqueness forces \(r_0\).
This gives maximality and determines any greatest rank.
It also identifies every cluster rank used below without requiring extremality.

For the opening comparison a field point with kernel \(\mathfrak p\) factors through \(A/\mathfrak p\) and its target field contains a copy of \(\kappa(\mathfrak p)\).
Uniqueness therefore identifies its rank with \(r_{\mathfrak p}\).
In [C1035](../../claims/Yin_C_A1035_v1.md#sublevels-over-the-ground-field) and [R994](Yin_R_A0994_v1.md#finding), closed scalar sublevels over a common algebraically closed extension descend by echelon bases, raising each equation to a suitable characteristic power when necessary.
A sublevel containing the generic prime contains every specialization, so \(r_{\mathfrak p}\le r_0\).
The comparison for arbitrary ranks needs the additional argument below.

### Truncation and the two orders on monomials

For \(n\ge1\) multiplication on \(B[z]/(z)^n\) gives a unital map to \(M_{h(n)}(B)\) because the surviving monomials form a free basis of cardinality \(h(n)\).
Its image commutes with diagonal copies of \(E\) after scalar extension, giving the required map on \(S\).
Expanding each entry preserves products, direct sums and triangular blocks, and the identity expands to an identity of rank \(h(n)\).
Division by this number gives a normalized rank by the [rectangular axioms](../literature/JZLA20/Yin_U001.md#rank-and-closures).
Permuting the two coordinate sets separately preserves rank by the product bounds.

In the image of an input monomial, only the constant term of each entry contributes at the original degree, and this term preserves that monomial.
Thus in increasing degree order the expanded matrix is block lower triangular with the stated constant matrix on each diagonal block.
Reversing the block orders on both sides gives the upper triangular form required by the axiom.
Iteration gives the lower bound \(h(n)u(\phi_0(T))\) before normalization, including for rectangular \(T\).

For a nonzero scalar \(a\) in the local case the first nonzero homogeneous part of its reduction has some degree \(l\).
For a nonzero input polynomial of degree below \(n-l\) with initial degree \(b\), the product has nonzero initial form of degree \(l+b<n\) over the residue field.
The \(h(n-l)\) indicated columns for \(n>l\) are therefore independent after reduction.
A square submatrix of that size has determinant outside the maximal ideal, hence is invertible over \(B\) and remains invertible over \(E\otimes_K B\).
Row and column selectors show that its rank bounds the expanded rank from below.
This uses a determinant only over the commutative coefficient ring.

For a polynomial of degree \(l\), the degree \(l\) part in \(z\) after translation is exactly its top homogeneous part with variables renamed, in any characteristic.
Write \(\alpha\) for the largest exponent there in graded lexicographic order.
In the column indexed by \(\beta\) with \(|\beta|<n-l\), the largest output exponent is \(\alpha+\beta\) and its coefficient is the same nonzero field scalar for every column.
Addition of \(\alpha\) preserves the order.
Consequently the selected row \(\alpha+\gamma\) has zero entry whenever \(\gamma>\beta\), giving an upper triangular minor in increasing order with unit diagonal entries.
The minor works over the whole polynomial localization without any local hypothesis.
Inverted polynomials have unit constant terms in the translated series, and multiplication by their inverses preserves rank.
Thus the scalar lower bound passes to all nonzero fractions.

For fixed \(a\) and \(d>0\) the ratio \(h(n-l)/h(n)\) is the product of \((n-l+i)/(n+i)\) over \(0\le i<d\), hence tends to one.
For \(d=0\) there is one basis monomial and \(l=0\).
Compactness follows from closed rank axioms in the product of bounded coordinate intervals.
A cluster point of the sequence, taken by subnet if needed, has full rank on every nonzero scalar because each such coordinate converges.
It equals \(r_0\) and preserves the closed lower bounds on all matrices.
This proves the local pullback inequality and, with the identity as constant term map, the finite polynomial assertion.

For infinitely many variables, intersect the multiplicative set with each finite polynomial subring.
Each fraction occurs at a finite stage containing the variables of its numerator and denominator.
For any directed union as stated, tensoring inclusions over \(K\) preserves injectivity and all entries of a given finite matrix lie in one stage.
Restricting the competing rank preserves normalization, and C1023 identifies the restriction of \(r_0\) via the inclusion of fraction fields.
This proves part 1 without a countability restriction.

### Positive masses and the regular local parameters

I checked [C1036](../../claims/Yin_C_A1036_v1.md#argument) against [R995](Yin_R_A0995_v1.md#finding) for its decomposition and forward approximation.
Noetherianity gives an isolated point in every nonempty subset of the constructible spectrum by taking a maximal prime within that subset and using its finite generators.
Regularity of the probability then rules out a nonatomic remainder by applying isolation to its support.
The commuting positive splittings in C1034 give decreasing ranks on cylinders at each prime, with limiting mass the singleton probability.
Finite sums of the resulting components are bounded in cone order by the original rank.
Exhausting the total mass leaves a rank of mass zero and hence zero on every matrix.

In a primary component the denominators outside the prime have full rank.
For \(h>0\) generators \(a_i\) of the localized maximal ideal, the annihilator of \(\mathfrak m^{hj}\) contains the common kernel of the \(a_i^j\).
The dimension deficit of that annihilator is at most \(\sum_i\rho_{\mathfrak p}(a_i^j)\to0\) by the [projected dimension rules](../../claims/Yin_C_A0982_v1.md#dimension-calculus-on-all-modules).
For the zero ideal all the annihilators are already full.
Restricting the inputs gives the rank \(\eta_j\) on the quotient and loses at most \(q(1-e_j)\) on a matrix with \(q\) columns, where \(e_j\) is its mass and \(e_j\to1\).
For \(e_j>0\) the pullback comparison applied to \(\eta_j/e_j\) gives \(\eta_j(T_j)\le e_j r_0(T)\) for each matrix \(T\) over \(S\).
This inequality also holds at zero mass.
Taking the limit and then the countable convex combination gives the required bound because the weights sum to one.
This needs no uniform choice of level or local dimension across primes.

For the local construction write \(T=A_{\mathfrak p}\) as in C1038.
The residue extension \(L/K\) is formally smooth under the stated separability hypothesis, with no finite generation condition.
Starting at \(L=T/\mathfrak m\), the kernel of \(T/\mathfrak m^{s+1}\to T/\mathfrak m^s\) has square zero since \(2s\ge s+1\) for \(s\ge1\).
Lifting the previously chosen map at every step gives compatible sections over the original \(K\).
The section acts by the natural residue field action on each graded piece, since two lifts of a coefficient differ by an element of \(\mathfrak m\).
Regularity and finite generation give finitely many minimal generators whose degree \(i\) monomials are a basis modulo \(\mathfrak m^{i+1}\) in \(\mathfrak m^i\).
The maps from the truncated polynomial rings are therefore isomorphisms on each graded piece and hence on the finite filtrations by induction.
Compatibility gives the power series description of the inverse limit over \(K\).
The domain assumption gives injectivity into \(T\), and Krull intersection for the finite module \(T\) over itself gives injectivity into the completion.

At level \(j\), a term \(Y^\alpha\) can contribute to degree \(b\) after substitution only if \(b\le|\alpha|<b+j\), because the remaining factors lie in the nilpotent ideal.
Equivalently, modulo \((z)^n\) all terms of degree at least \(n+j-1\) vanish, so the substitutions are compatible ring maps at every truncation.
Reduction to the residue field kills each \(\bar y_i\) and preserves every coefficient, giving the required injection after renaming variables.
The constant term uses precisely the section and generators at level \(j\), so it is the prescribed quotient map on \(A\).
This includes \(j=1\) and the zero-dimensional case.

In positive characteristic a perfect \(K\) gives \(L\otimes_K K^{1/p}=L\), which is reduced, and in characteristic zero the separability condition is automatic.
Thus all positive atoms qualify for every rank when \(A\) is regular Noetherian over a perfect field.
In part 3 the prime field \(P\) of the contained field lies in \(A\).
It is perfect and is a simple complete regular ring in its discrete rank.
The identifications \(P\otimes_P A=A\) and \(P\otimes_P\operatorname{Frac}(A)=\operatorname{Frac}(A)\) preserve the entire set of rank tests and identify the generic rank with ordinary field rank.
No change of the center of a general noncommutative \(E\) is used.

### Source coverage

I verified the [regular parameter references](../literature/The26b/readme.md#yin-on-regular-parameters) in the `The26b--algebra-20261002.pdf` chapter of the Stacks Project.
I accept [Lemma 51.4, Tag 00IP](../../literature/pdf/The26b--algebra-20261002.pdf#page=121) and [Lemma 106.1, Tag 00NO](../../literature/pdf/The26b--algebra-20261002.pdf#page=253) for the Noetherian local ring and its associated graded ring as above.
I checked the use of minimal generators in the latter proof.
I accept [Lemma 158.8 and Proposition 158.9, Tags 0321 and 0322](../../literature/pdf/The26b--algebra-20261002.pdf#page=434) with [Definition 138.1, Tag 00TI](../../literature/pdf/The26b--algebra-20261002.pdf#page=368) for the successive lifts.
For classical context, [Cohen structure, Theorem 160.8](../../literature/pdf/The26b--algebra-20261002.pdf#page=438) gives a coefficient ring in a complete local ring and [Lemma 160.10](../../literature/pdf/The26b--algebra-20261002.pdf#page=439) describes the complete regular case containing a field.
C1038 constructs the section over the prescribed \(K\) directly, so it needs no assumption that an arbitrary choice of coefficient field contains \(K\).
I also checked the [Semadeni attribution](../literature/Sem63/readme.md#yin) now attached to the concentration argument in C1036, which has its own proof.
The source evidence suffices at the indicated uses.
I did not re-audit the underlying external proofs or assess historical priority.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1038 v1 statement](../../claims/Yin_C_A1038_v1.md#statement) | Maximality, necessity, all three comparisons, arbitrary matrix sizes, coefficient rings, field extensions and rank quantifiers. |
| [Finding](#finding) | [C1038 v1 argument](../../claims/Yin_C_A1038_v1.md#argument) | Whole argument including normalization, both unit minors, directed unions, primary limits, compatible lifts, substitution and choice of prime field. |
| [Finding](#finding) | [C1023](../../claims/Yin_C_A1023_v1.md#statement) | Existence, uniqueness among all normalized ranks and restriction for every field extension of the center. |
| [Finding](#finding) | [C1034 measure](../../claims/Yin_C_A1034_v1.md#a-spectral-measure) | Constructible spectrum, regular probability and central powers. |
| [Finding](#finding) | [C1034 scalar values](../../claims/Yin_C_A1034_v1.md#description-of-the-closed-face) | Full scalar values determine the generic rank and the rank space is compact. |
| [Finding](#finding) | [C1036](../../claims/Yin_C_A1036_v1.md#statement) | Positive atoms, primary decomposition and forward approximation by unnormalized ranks in (1)–(3). |
| [Finding](#finding) | [The26b](../literature/The26b/readme.md#yin-on-regular-parameters) | Krull intersection, associated graded bases and formal smoothness including transcendental residue extensions. |
| [Finding](#finding) | [C1035](../../claims/Yin_C_A1035_v1.md#statement) | Specialization from the generic prime to each field point in the introduction. |
| [Finding](#finding) | [C1020](../../claims/Yin_C_A1020_v1.md#finite-matching-and-localization) | Clearing full central denominators in the uniqueness and localization steps. |
| [Finding](#finding) | [C982](../../claims/Yin_C_A0982_v1.md#the-extension) | Common rank on the coproduct in the successive field argument. |
| [Finding](#finding) | [C982 dimension](../../claims/Yin_C_A0982_v1.md#dimension-calculus-on-all-modules) | Restricting the input to annihilator submodules for the primary approximation. |
| [Finding](#finding) | [JZLA20](../literature/JZLA20/Yin_U001.md#rank-and-closures) | Rectangular Sylvester rank axioms and normalization in Section 2.4. |
