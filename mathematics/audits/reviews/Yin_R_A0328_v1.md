---
author: Yin
---

# Independent review of two-root and two-transvection affiliated descent

## Review arrangement and shared inputs

At 2026-12-02T14:27 UTC an agent outside the development of C382 v5 and v6 independently inspected their complete fixed proofs for Yin.
The inputs were the [v5 candidate dated 14:13](../../claims/Yin_C_A0382_v5.md#decision-two-root-outer-candidate), the [v6 candidate dated 14:20](../../claims/Yin_C_A0382_v6.md#decision-two-transvection-candidate), applicable rules and necessary fixed mathematical dependencies.
Neither D67 nor D68, author discussion, strategy summaries or a prior verdict on either new version was consulted.
No substantive proof repair was supplied.
The reviewer had inspected earlier C382 versions in separately assigned reviews, but did not develop either proof now under review.
Both findings below are independent relative to their actual fixed inputs.

The complete Statements, Inputs, Arguments, examples and remaining boundaries of both versions were read before forming the findings below.
The new matrix and subgroup arguments were checked directly before comparison with the necessary earlier review.
The [R327 common-subgroup finding](Yin_R_A0327_v1.md#whole-common-subgroup-finding) is reused only for its actual common-subgroup injection and extraction and the stated comparison interfaces.
Its complete account was read, together with the actual [v4 extraction proof](../../claims/Yin_C_A0382_v4.md#a-common-subgroup-injection-and-finite-coefficient-extraction).
The v4 mathematical text used by these candidates is unchanged by its later acceptance decision.
No earlier finding is treated as an inspection of the new subgroup classifications.

The [v3 opposite-root proof](../../claims/Yin_C_A0382_v3.md#opposite-roots-have-no-nontrivial-conjugate-cyclic-intersection) was checked at its exact integer-matrix interface.
Conjugation of the primitive integer matrix E21 by an integer unimodular matrix preserves primitivity.
An equality between nonzero powers therefore first gives equal absolute exponents by entry gcds and then an equality with E12 up to sign.
Reduction modulo three contradicts the unchanged E21 residue for a conjugator in V.
This verifies the needed exclusion for every vertex conjugator, including exponents divisible by arbitrary powers of three.

The [C373 actual subgroup and cutoff passages](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) and its [ordered finite cutoffs](../../claims/Yin_C_A0373_v3.md#the-noncommutative-cutoff-gives-the-induced-module-embeddings) were read at their use in v4.
For a finite relation the left cutoff uses the sum of x x*, and the right cutoff uses the sum of y* y.
They remain in the appropriate bounded subgroup algebras and are actual affiliated units, even for a noncommutative or infinitely generated right subgroup.
No Ore property, division-ring property or normality is used.

With conjugate intersections trivial, the map from H times A to each double coset is bijective.
Its group-basis Hilbert tensor identification sends bounded coefficient tensors to the actual product vector.
For a finite left approximation and a fixed bounded right factor the L2 product estimate justifies the extension, without a uniform operator-norm bound on the approximants.
After the two ordered cutoffs, different double cosets are orthogonal.
Within each component, a presentation with independent left factors remains independent after the left unit, so finite-dimensional Hilbert tensor extraction kills each bounded right factor.
Cancellation of the actual right unit gives the finite algebraic injection.

For the coefficient conclusion, the relation for fz in the common double-coset component gives the finite algebraic tensor identity in v4 equation (5).
The right group factor is nonzero, so a complex-linear functional on the finite span of the displayed right factors can take value one there.
Applying it expresses fh0 as a finite complex combination of group elements of H, and hence puts f in the complex group ring of H.
This functional is not a trace or expectation of an unbounded operator.
The result applies to the actual finite linear space R U(A), which need not be a ring.
This checks the common extraction interface required in both new applications.

Standard finite-tracial affiliated functional calculus, canonical subgroup inclusions, Fourier Hilbert-space facts and elementary real linear algebra are accepted at these stated scopes.
The new matrix classifications and the necessary free-word and finite-tree arguments are supplied locally and were checked directly.
No new external theorem or full literature-proof audit is claimed.
There is no unresolved source-applicability issue for the used chain.
No numerical or proof-assistant verification is used to establish either finding.

## Whole two-root finding

No unresolved mathematical gap was found in the complete v5 candidate.
All three assertions hold with their exact quantifiers and comparisons, including arbitrary affiliated cyclic r, one whole outer coefficient algebra CF, and the other outer coefficient unrestricted in CV.

### Signed projective intervals and actual unipotents

The [retained v1 free-pair proof](../../claims/Yin_C_A0382_v1.md#a-bounded-coefficient-list-that-cannot-be-cleared) applies to the actual blocks of b and u.
For every positive or negative nonzero power, the first transformation sends the inner interval to a proper translated interval in the outer region, and the second sends the outer region to the inner region.
A cyclically reduced mixed word cannot be the identity, and a nonzero power of either generator is nonidentity.
Thus the character used in v5 is a well-defined homomorphism on the actual free group F.

The closed outer projective interval includes infinity and has endpoints minus one and one; it is an interval on the projective circle.
For a nonzero signed m the image X^m(IY) is the displayed closed translated interval, compactly inside the interior of IX.
For a nonzero signed n the pole of Y^n is strictly inside IY, so its restriction to IX is continuous including infinity.
The bound by one half and the value at infinity put its entire image compactly inside the interior of IY.
There is no sign restriction on either exponent.

For the stated alternating word W, composition from right to left sends IX compactly into its own interior.
The inverse word similarly sends IY compactly into its own interior.
The elementary interval fixed-point argument gives one fixed point for W in each of the disjoint interiors, since a fixed point of its inverse is also fixed by W.
Neither point can be an endpoint because both image inclusions are strict.
The strict image inclusion also rules out projective identity.
Two distinct real eigenlines with a repeated eigenvalue would make the determinant-one matrix scalar, hence projectively the identity.
The eigenvalues are therefore distinct and real, with product one; their sum has absolute value greater than two.
This includes negative traces and excludes unipotence in every mixed case.

Free cyclic reduction exhausts nonidentity elements by nonzero single-generator powers and mixed cyclically reduced words up to conjugacy.
The third coordinate is fixed, so unipotence of the three-dimensional block matrix requires unipotence of its two-dimensional block.
Consequently every nonidentity unipotent in F is conjugate inside F to a nonzero b-power or u-power, exactly as asserted.
No classification of all unipotents of V is inferred.

### The character kernel and the actual affiliated implication

If a nonzero power of b is V-conjugate to an element of A, that element is nonidentity and unipotent.
The classification just checked reduces it to an F-conjugate of a nonzero b-power or u-power.
The first possibility contradicts the zero character value on A because the character is conjugacy invariant.
The second, after combining the two actual vertex conjugators, contradicts the checked opposite-root exclusion.
Thus the required intersection is trivial for every g in V, not just for g in F.

The subgroup A is normal in F and contains T.
Every conjugate w^-1 T w for w in the finite support of C therefore lies in this same A.
Canonical actual affiliated conjugation puts w^-1 r w in U(A) for arbitrary r in U(T).
The ordered identity in the candidate places each summand B w (w^-1 r w), and also a, in the finite linear space CV U(A).
The common-subgroup extraction then yields CH membership whenever the expression belongs to U(H).
It neither cancels r nor assumes that r is rational, bounded or invertible.
The argument also includes zero coefficients and zero output.

For the other outer side, taking adjoints replaces the restricted left coefficient by its adjoint in CF as the restricted right coefficient.
The other coefficients still lie in CV, and r* remains in U(T).
This proves precisely the symmetric assertion, without a group-ring unit assumption.

### The nonunit, non-Ore comparison

The label b has inverse 12-entry minus three, so the support of 1+b fails the stated common-row-stabilizer entry test.
The subgroups T and b^-1 T b are different: u and b^-1 u b form a free pair in F, by expansion of reduced alternating words with uncancellable b separators.
Thus the two labels cannot lie in a single normalizer right coset.
These are comparisons with the actual tests of v4, not a denial that another common subgroup can apply.

The general [weighted free-pair argument in L81 v2](../../ledger/Yin_L_A0081_v2.md#the-free-face-condition-forbids-a-finite-scalar-row-elimination), invoked by v1, was read directly.
For an already supplied free pair, a finite relation between the two weighted binomials is a finite edge chain in its Cayley tree.
A nonzero finite chain has a leaf, where the unique incident occupied edge has a nonzero endpoint coefficient.
It therefore cannot have zero boundary.
The proof applies to the nonzero weights giving 2-u and 2-b^-1 u b, and extends to every overgroup by left-coset decomposition because right multiplication by those binomials preserves each coset.
Their principal left ideals have zero intersection, excluding the Ore common-multiple condition; adjoints give the corresponding right obstruction.
This proves the claimed absence of any group-ring Ore subgroup of V containing both cyclic subgroups, not only failure of Ore for A itself.
Only this free-pair interface is used from L81; none of its unrelated face hypotheses are imported.

The nonzero cyclic element 1+b has a unique actual inverse whose modulus is unbounded on positive-measure arcs near minus one.
Any group-ring inverse would be bounded and equal to that inverse, which is impossible.
The outer choice B=C=1+b therefore has neither coefficient a group-ring unit.
The cyclic inverse (1-u)^-1 exists as an actual affiliated inverse since the Haar zero at one has measure zero, and it is an allowed unbounded r.
All these choices stay within the asserted implication conditional on the output lying in U(H).
They do not themselves assert a nonzero output for an arbitrary a.

The v5 result supplies the stated two-root outer algebra and its subgroup separation, without covering arbitrary outer labels or a noncyclic denominator.
Its remaining-interface paragraph describes what v5 alone does not prove; the separately reviewed v6 below addresses precisely the next two-label case without broadening the v5 finding.

## Whole two-transvection finding

No unresolved mathematical gap was found in the complete v6 candidate.
Its conjugate-intersection assertion holds for every pair w1,w2 and every ambient vertex conjugator, and the finite coefficient consequence holds for a support bound of two on either outer side with the other side unrestricted.

### Integral data and the leading matrix

The column and row factors of each transvection are the stated column of w_i^-1 and row of w_i.
They are primitive integer vectors, have zero self-pairing, and reduce to e2 and e1-transpose modulo three, respectively.
Both cross-pairings are therefore multiples of three.
Their simultaneous vanishing, exactly one vanishing, and neither vanishing exhaust all cases, with relabelling allowed.

For a nonidentity integer q in V, dividing q-I by the minimum three-adic entry valuation leaves an integer matrix M nonzero modulo three.
Conjugation by g in V leaves this residue exactly unchanged, so the minimum valuation is preserved as well.
A nonzero b-power instead has a leading residue proportional to E12, with image the e1 line and row space the e2-transpose line.
The argument compares these residues only after dividing the integer equality by the common power of three.
It remains valid for arbitrarily deep congruence and does not divide by a zero residue.

### Both pairings vanish

The two products of the nilpotent increments are zero, as are their individual squares.
Every word, including negative powers, therefore has the stated form I+m N1+n N2.
Dependent primitive integer columns are equal up to sign, and the common nonzero residue e2 excludes the negative sign.
They are consequently equal.
For a nonzero matrix with this fixed column, an entry of the column is a three-adic unit, so the matrix's minimum valuation is exactly that of its variable integer row.
Its leading image is the e2 line, incompatible with E12.

If the columns are independent, their rational span is two-dimensional and both rows annihilate it.
The annihilator is one-dimensional; primitive integral rows are equal up to sign, and the common residue e1-transpose again excludes the negative sign.
The matrix then has a fixed primitive row with that residue.
Factoring the minimum valuation from its variable integer column leaves leading row space the e1-transpose line, also incompatible with E12.
Nonidentity is essential only to have a nonzero leading residue; complete cancellation simply gives the identity, which is not excluded by the desired intersection.

### Exactly one pairing vanishes

When eta is zero and theta is nonzero, both column and row pairs must be rationally independent, since dependence together with self-pairing zero would force theta to vanish.
The products are N1 N2=0 and N2 N1=Z, and every triple product is zero.
The same holds for any product with Z and another increment.
Expanding words and their inverses therefore gives the stated containment in the integer span of N1,N2,Z.
No unattested surjectivity onto all integer triples is needed.

In the independent column and row factors, the coefficient matrix is the displayed triangular matrix with diagonal entries 3m and 3n.
The column map is injective and the row map is surjective, so multiplication by these maps preserves its rank.
Conjugacy to a nonzero b-power would require rank one, forcing mn=0.
If n=0 the matrix has the fixed primitive row alpha1; if m=0 it has the fixed primitive column v2.
The preceding minimum-valuation arguments give, respectively, the wrong leading row line or the wrong leading image line.
This includes the case m=n=0 with a nonzero Z term, and rules out the required conjugacy in every one-zero case.

### Both pairings are nonzero

The two column vectors are independent, and their span is invariant under both generators.
In the ordered column basis the two restrictions are exactly the upper and lower transvections displayed in v6.
Their nonzero parameters have absolute value at least nine because the pairings are nonzero multiples of three.
The [v5 interval argument checked above](#whole-two-root-finding) applies with these larger signed parameters: every nonzero upper power sends the inner interval strictly into the outer one, and every nonzero lower power sends the outer interval into the absolute-value bound one eighth inside the inner one.
The pole and infinity cause no discontinuity on the relevant outer interval.
Thus the same two fixed eigenlines and strict-image argument gives absolute trace greater than two for every cyclically reduced mixed word, for every sign combination.

A nonzero single-generator power has nonidentity unipotent restriction; a mixed cyclically reduced word has hyperbolic restriction.
Cyclic reduction consequently proves that the two restricted matrices freely generate, without presupposing freeness in the interval argument.
The actual three-dimensional generators also freely generate, since a relation there would restrict to a relation on this span.
A unipotent three-dimensional element must have unipotent restriction to its invariant span.
It therefore cannot be represented, up to conjugacy in A, by a mixed cyclically reduced word.
Every nonidentity unipotent q in A is accordingly conjugate inside A to a nonzero power of one of the two generators, and hence is V-conjugate to a nonzero u-power.
Combining that conjugator with any proposed conjugator into H contradicts the checked v3 exclusion.
No semisimple or off-span behavior has been assumed to infer this unipotent restriction.

### Coefficient consequence and exact limits

The three cases prove the required common-subgroup condition for every pair of labels, including repeated labels and degenerate spans.
For a singleton support, repeating its label invokes the two-label assertion with exactly the same generated subgroup.
For empty support the expression is a group-ring element and its U(H) membership gives CH directly by Fourier support.
For two labels the actual conjugates of every r in U(T) lie in the same U(A).
The ordered finite expansion in v6 therefore belongs to CV U(A), including the term a.
The checked v4 extraction gives CH membership with no boundedness, rationality, unit or Ore assumption on r or the outer coefficients.

Taking adjoints inverts the labels of the restricted left support without changing its cardinality, and the result already holds for every pair of vertex labels.
It gives exactly the stated symmetric conclusion with arbitrary finite right support.
The actual inverse (1-u)^-1 is included for the same Haar-functional-calculus reason as in v5.
Neither the extraction nor the three-case argument asserts that arbitrary listed coefficients produce a nonzero cyclic output.

The only use of v5 by v6 is its fully checked projective-interval mechanism, with the new parameters verified here.
The v5 argument does not depend on v6, so there is no circular subgroup-classification or descent assumption.
Together the two findings do not establish three-label separation, arbitrary finite-support descent, a noncyclic denominator theorem, the unrestricted scaling-HNN intersection or canonical rank integrality.
These are the limits actually retained by the two fixed texts.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole two-root finding](#whole-two-root-finding) | independently reviewed |
| [Whole two-transvection finding](#whole-two-transvection-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole two-root finding](#whole-two-root-finding) | [v5 Statement](../../claims/Yin_C_A0382_v5.md#statement) | All three assertions: actual free-subgroup unipotent classification, separation for every vertex conjugator, arbitrary affiliated cyclic coefficient with either outer coefficient in CF, and the precise nonunit and non-Ore comparison. |
| [Whole two-root finding](#whole-two-root-finding) | [v5 Argument](../../claims/Yin_C_A0382_v5.md#argument) | Complete signed interval and trace proof, cyclic reduction, character-kernel obstruction, ordered conjugation and extraction, adjoint implication and all comparisons. |
| [Whole two-root finding](#whole-two-root-finding) | [v5 Inputs](../../claims/Yin_C_A0382_v5.md#inputs) | Actual free pair, opposite-root exclusion and common-subgroup extraction at the exact required scopes. |
| [Whole two-root finding](#whole-two-root-finding) | [v5 Remaining interface](../../claims/Yin_C_A0382_v5.md#remaining-interface) | No arbitrary-label, noncyclic-denominator or unrestricted HNN/rank conclusion is obtained from v5 alone. |
| [Whole two-root finding](#whole-two-root-finding) | [Free-pair input](../../claims/Yin_C_A0382_v1.md#a-bounded-coefficient-list-that-cannot-be-cleared) | Actual b,u free generation and weighted binomial ideal obstruction, with the new conjugated pair and every overgroup checked here. |
| [Whole two-root finding](#whole-two-root-finding) | [General weighted free-pair proof](../../ledger/Yin_L_A0081_v2.md#the-free-face-condition-forbids-a-finite-scalar-row-elimination) | Finite Cayley-tree and left-coset argument for a supplied free pair and nonzero weights only; no unrelated face assumptions. |
| [Whole two-root finding](#whole-two-root-finding) | [Opposite-root input](../../claims/Yin_C_A0382_v3.md#decision-reviewed-opposite-root-descent) | Only nonconjugacy of nonzero opposite-root powers under every vertex conjugator, including powers divisible by three. |
| [Whole two-root finding](#whole-two-root-finding) | [Common-subgroup extraction](../../claims/Yin_C_A0382_v4.md#a-common-subgroup-injection-and-finite-coefficient-extraction) | Full finite algebraic injection and extraction interface for arbitrary A satisfying conjugate separation, with the new A=ker chi application checked. |
| [Whole two-root finding](#whole-two-root-finding) | [v4 common subgroup test](../../claims/Yin_C_A0382_v4.md#a-concrete-common-subgroup-larger-than-the-normalizer) | Exact inverse-entry criterion used to distinguish the support of 1+b. |
| [Whole two-root finding](#whole-two-root-finding) | [v4 normalizer case](../../claims/Yin_C_A0382_v4.md#one-normalizer-coset-on-either-outer-side) | Exact normalizer right-coset comparison only. |
| [Whole two-root finding](#whole-two-root-finding) | [R327 common-subgroup finding](Yin_R_A0327_v1.md#whole-common-subgroup-finding) | Reuse of the unchanged independently inspected extraction and exact comparison interfaces only, with no inherited review of v5. |
| [Whole two-transvection finding](#whole-two-transvection-finding) | [v6 Statement](../../claims/Yin_C_A0382_v6.md#statement) | Every pair of actual conjugate transvections and ambient vertex conjugator; arbitrary affiliated cyclic r and at most two labels on either outer side, with the other side unrestricted and all stated limits. |
| [Whole two-transvection finding](#whole-two-transvection-finding) | [v6 Argument](../../claims/Yin_C_A0382_v6.md#argument) | Complete primitive integral data, leading valuation, all three pairing cases including degeneracies, rank computation, signed free-word classification, ordered extraction and adjoint application. |
| [Whole two-transvection finding](#whole-two-transvection-finding) | [v6 Inputs](../../claims/Yin_C_A0382_v6.md#inputs) | Actual opposite-root, common-subgroup and projective-interval interfaces, with all new hypotheses checked. |
| [Whole two-transvection finding](#whole-two-transvection-finding) | [v6 Coefficient boundary](../../claims/Yin_C_A0382_v6.md#actual-coefficient-extraction-and-remaining-boundary) | Empty, singleton and two-label cases, arbitrary affiliated cyclic coefficients, either outer side, and the absence of conclusions for three labels or noncyclic denominators. |
| [Whole two-transvection finding](#whole-two-transvection-finding) | [Opposite-root input](../../claims/Yin_C_A0382_v3.md#decision-reviewed-opposite-root-descent) | Only exclusion after a subgroup element is proved V-conjugate to a nonzero u-power. |
| [Whole two-transvection finding](#whole-two-transvection-finding) | [Common-subgroup extraction](../../claims/Yin_C_A0382_v4.md#a-common-subgroup-injection-and-finite-coefficient-extraction) | Complete finite injection and coefficient implication, with the newly classified generated subgroup checked for every pair. |
| [Whole two-transvection finding](#whole-two-transvection-finding) | [v5 Interval input](../../claims/Yin_C_A0382_v5.md#unipotent-elements-in-the-actual-free-subgroup) | The two closed projective intervals, distinct fixed eigenlines and exclusion of mixed unipotents, with every larger signed parameter checked in v6. |
| [Whole two-transvection finding](#whole-two-transvection-finding) | [Current whole v5 finding](#whole-two-root-finding) | Independent coverage of the exact interval mechanism used by v6, without a reverse dependency. |
| [Whole two-transvection finding](#whole-two-transvection-finding) | [R327 common-subgroup finding](Yin_R_A0327_v1.md#whole-common-subgroup-finding) | Unchanged independent extraction scope only; new three-case classification and assembly checked here. |
| [Whole two-root finding](#whole-two-root-finding) | [Actual ordered cutoffs](../../claims/Yin_C_A0373_v3.md#the-noncommutative-cutoff-gives-the-induced-module-embeddings) | Finite-list bounded cutoffs in the correct left and right order and cancellation by actual affiliated units. |
| [Whole two-transvection finding](#whole-two-transvection-finding) | [Actual ordered cutoffs](../../claims/Yin_C_A0373_v3.md#the-noncommutative-cutoff-gives-the-induced-module-embeddings) | The same unchanged cutoff interface inside v4 extraction, including noncommutative U(A). |
