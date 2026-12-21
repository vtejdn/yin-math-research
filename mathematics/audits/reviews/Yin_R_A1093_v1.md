---
author: Yin
---
# Independent review of uniform modular ranks under the determinant bound

## Finding

At 2026-12-21T19:13 UTC I found that the [argument of C1141 v1](../../claims/Yin_C_A1141_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1141_v1.md#statement) under the stated determinant hypothesis.
I inspected the working file with Git content hash c5a2dfdfea030e6956b1a8e30ebf4eb0d8941a38 for Yin as a separate reviewing agent with no role in proof development or repair.
I received the fixed proposal, scope and applicable requirements without proposer discussion or defenses.
I formed my initial findings from the mathematics and its inputs before consulting assessment conclusions or earlier project reviews.
This finding covers the Claim alone.

### The normalized rank at one precision

Summing the first \(a\) nonnegative deficits for one prime in C663 and dividing the logarithmic bound by \(a\log p\) gives (1).
For any rank satisfying (1), the upper triangular block calculation gives convexity and hence the upper bound \(1-j/a\) on the rank of \(p^j\).
The scalar test in (1) gives the opposite inequality.
Least-order elimination thus gives the normalized image length on scalar matrices and the strictly positive denominator \(\log_p|T|/a\).
With the same relations, lifts differing by relation columns give mutual factorizations.
Appending redundant generators and shearing them to zero adds an identity on the extra output coordinates to both terms of the numerator and leaves the denominator unchanged.

The determinant norm has uniform comparison constants on the compact coordinate unit sphere.
The comparison costs a bounded factor in the binomial expansion before taking roots, so it gives the ultrametric inequality.
Restriction in towers follows by repeating multiplication blocks.
The lattice bounds and elimination over the lower valuation ring show that each ring of integers is free of rank equal to the extension degree.
In the chain ring, the simple residue root lifts because the error ideal squares until zero.
The lifted coefficient ring is free and separated over \(\mathbb Z_p\), with field reduction, so extracting the least coordinate order leaves a unit.
When \(p\ne0\) in \(T\), every replacement of a high power in \(\varpi^e=p h(\varpi)\) gains a factor of \(p\) on that branch, preserving the unit constant term of \(h\) modulo \(p\).
In the resulting monic quotient \(x^e\) generates \((p)\), so \(x\) is a non-zero-divisor and its powers have zero intersection.
The quotient modulo \(x\) is the original residue field and elements outside \((x)\) are units by completeness.
This verifies the discrete valuation ring construction, including \(e=b\) when \(p=0\) in \(T\).
The \(b\) equal residue layers give the required isomorphism in (4).

On the free lift the ranks of \(P,J\) are \(m(1-\lambda),m\lambda\).
The product lower bound for \(JW\) and elimination of the dependent second block row in the triangular comparison give equality in (5).
The presentation denominator divided by the free degree is \(\lambda\).
The multiplier kills lift differences and can be placed on either factor by centrality, giving both product bounds.
Choosing zero lifts for zero blocks gives the two block axioms after scaling.
Scalar diagonalization gives the length formula.
For \(a>1\), \(e(a-1)<b\le ea\) gives \(\lambda>1/2\), and for \(a=1\) the construction gives \(\lambda=1\).

### The two subgroup estimates

In a failure of (2) diagonal selection gives a common marked limit since each group axiom for the limiting relations uses finitely many words.
C476 applies with common constant zero, and each fixed integral logarithm is bounded above by a size and norm bound independent of the approximant.
Thus (1) gives the regular rational restriction.
The scalar quotient and localization in C1137 use only the scalar ranks and the product bounds here.
Relations in any fixed matrix calculation hold eventually.
No permutation approximation enters these steps.

For the abelian test, removing the common prime power costs at most \(j_i/a_i\) in rank.
On the fixed support \(YF\) the distinct translates are independent modulo \(p_i\) by the Laurent domain calculation, so a unit minor gives exactly \(q_i^n\) vectors in the span.
The integer box has strictly more than \(q_i^{m-n}\) points, including when \(m=n\).
For a fixed second box \(Z\), eventual injectivity on \(YFZ\) gives \(|Z|\) independent vectors in the range supported there, even for the varying nonzero multiples.
Compression and then growth of \(Z\) give limiting regular rank one.
The logarithmic cost divided by \(\log q_i\) is at most \(1-n/m+(\log m)/\log q_i\).
Taking the rank limit before growing \(Y\) proves the required value.

For the cyclic test the generator eventually has its exact order.
The coordinate map modulo \(q_i\) has at most \(q_i^c\) images, strictly fewer than the number of box points.
Its nonzero integral kernel difference has degree below \(d\), hence survives on every complex root of \(f\).
The projection \(e_f\) has trace \(d/h\), so the logarithmic cost on its support after normalization has upper limit at most \(c/h\).
The coordinate identity after clearing a unit annihilates \(e_g\) in the limit.
Subtracting its weight from \(d/h\) therefore leaves at least \((d-c)/h\).
The upper bounds \(c/h\) sum to \(d/h\), forcing equality even in the unsplit case.
These tests cover all subgroups required by C1140.

### Descent and uniqueness

Compatibility under towers makes the ranks on the algebraic closures Galois invariant.
Rational orders with arbitrary denominators realize all real limiting values even at bounded \(a_i\).
The diagonal Newton construction of C1137 needs only positive limiting error order and a unit derivative, so it still applies.
The monic equation bound gives a root of nonnegative limiting order for each lifted residue polynomial.
Both residue fields have characteristic zero, and the countable products have cardinality at most the continuum.

For a residue fixed by \(\Gamma\), the conjugates minimizing the order at each index form one allowed sequence.
Thus even the minimum order of a difference has strictly positive normalized limit.
In the divided derivative calculation \(1\le l<j<p^h\) gives \(v_p(n-l)=v_p(l)\), leaving \(v_p(n)-v_p(j)=1\) in the binomial coefficient.
The product of root distances then gives a loss at most \(1/j\), and the new degree is below \(p^h\).
The geometric sum of losses divided by \(a_i\) tends to zero whenever \(p_i^{a_i}\to\infty\).
This proves (6) on residues without requiring an equivariant section.

For C1139 the ring \(\mathbb Q\) is star-regular and rank-closed in \(\mathbb C\) with its scalar trace.
The positive-value coefficient ideal is nil because each polynomial uses finitely many coefficients.
The power formula and uniqueness of the regular probability give invariance on the residue spectrum.
A maximal-dimensional subspace on the fixed support with positive containment probability has pairwise essentially disjoint events for distinct translates, hence finite orbit.
Row reduction commutes with coefficient automorphisms, so a nonzero basis row has finite orbit too.
Its orbit product is nonzero in the Laurent domain, descends by (6) and contradicts the ground field test on powers.
Full principal-open measure therefore forces rank one for every lift of a nonzero residue polynomial.
For the cyclic algebra, commuting idempotents lift uniquely across the nil ideal.
An orbit polynomial of roots descends by (6), so irreducibility forces a single orbit within each factor.
The already computed total weight splits equally, giving \(1/h\) per root.
Thus (7) holds for every section by C1140.

The algebraically closed residue field admits a conjugation-stable embedding by using real independent parameters and taking the relative algebraic closure.
The resulting group algebra is a star subring of the actual affiliated algebra.
Its map to the star-regular closure \(E\) is epic, so C1040 applies with the identity as dense map and \(A'\) as second factor.
Equation (7) supplies exactly the restriction required there.
C1136 applies to this regular \(k'\)-algebra with central field and the surjective real valuation, fixing the extension on every matrix.
Both groups in (2) use the same coefficient lifts and multipliers in (5).
The bounded word ball and matrix sizes give finitely many slots and the reciprocal scaling is at most two, ruling out the discrepancy.

### Moving coefficients and lattice tests

The multiplier has value \(1-\lambda\), so it kills all differences of lifts from \(A'_\lambda\).
For a projection the grid chord bound gives the upper estimate in (8) by divisibility and passage to the limit.
The complementary projection gives equality because the two weighted ranks sum to \(m\lambda\).
Mutual factorization transfers the calculation to rectangular matrices.
The polynomial hypothesis identifies the kernel of evaluation at the slots in the truncated ring with the kernel at the complex tuple.
Every surviving value is a unit.
Lifting a transcendence basis and then simple roots preserves the prescribed truncated representatives, since the divided difference of two roots with the same simple residue is a unit.
Thus (8) applies with those representatives, and C476 identifies the result at the requested embedding.
Every subsequence permits the same length selection, proving (3).
Fixed nonzero \(p\)-adic polynomial values have finite order, so the stated growing-precision case follows.

Right cosets preserve both the rank and the spectral measures on the finitely generated subgroup of each test.
At increasing primes the stabilized zero tests define a prime ideal disjoint from the nonzero integers, and the quotient field embeds in \(\mathbb C\).
This gives (3) on any proposed sequence of violations of uniform distance convergence.
In reverse, the multiplication matrices in C1134 retain the zero and inverse identities after excluding finitely many primes and avoiding the remaining denominators.
Common eigenvalues realize each finite list over a finite extension.
Increasing the lists along a subsequence and using closedness gives the complex lattice with just one choice of (1) at each selected prime, still allowing finite extension fields.

### Evidence and limits

I checked the cited decisions and the relevant arguments against [R614](Yin_R_A0614_v1.md#finding), [R418](Yin_R_A0418_v1.md#finding), [R1089](Yin_R_A1089_v1.md#finding), [R1092](Yin_R_A1092_v1.md#finding), [R1090](Yin_R_A1090_v1.md#finding), [R999](Yin_R_A0999_v1.md#finding), [R1087](Yin_R_A1087_v1.md#finding) and [R1085](Yin_R_A1085_v1.md#finding).
For the seven findings giving candidate hashes, removing later decisions and restoring the initial selector in memory reproduced those hashes.
R999 identifies C1040 v1 by its initial registration and exact sections.
I reused the [field extension](../literature/The26b/readme.md#yin-on-finite-field-extensions), [transcendence basis](../literature/The26b/readme.md#yin-on-transcendence-degree) and [splitting field](Yin_R_A0669_v1.md#source-coverage-and-limits) checks at their recorded scopes.

I checked [Ax, Proposition 1](../../literature/pdf/Ax70.pdf#page=6) in the journal edition, pp. 420–423, including the definition of conjugate distance and the loss for \(v_p(p)=1\).
I checked the statement and tensor argument of [Jaikin-Zapirain, Proposition 6.1](../../literature/pdf/JZ19.pdf#page=28) on journal pp. 491–492 against the cited source unit.
For the norm formula I checked [Voight, version 1.0.7u, Lemma 13.2.1](../../literature/pdf/Voi21--author.pdf#page=216) on p. 196 for finite separable extensions of \(\mathbb Q_p\).
The chain ring presentation was checked by its direct proof here.
I did not verify a separate literature attribution for that classification, audit the full external works or assess priority.
I found no unresolved mathematical dependency in the stated conclusions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1141_v1.md#statement) | All rank constructions, uniform comparison (2), specialization (3), fixed \(p\)-adic integral coefficients and both lattice implications. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1141_v1.md#argument) | Whole argument including (4)–(8), the two ground field tests, invariant residues, descent, uniqueness and lattice comparison. |
| [Finding](#finding) | [C663](../../claims/Yin_C_A0663_v1.md#decision-full-reviewed-scope) | One-prime deficit sum giving (1) and convexity for scalar powers with a fixed matrix factor. |
| [Finding](#finding) | [C476](../../claims/Yin_C_A0476_v1.md#decision-reviewed-complex-ranks) | Parts 2 and 3 under the determinant bound with constant zero. |
| [Finding](#finding) | [C1137](../../claims/Yin_C_A1137_v1.md#decision-reviewed-large-moduli) | Limiting field, simple-root lifts, scalar kernel and localization, with exact eventual relations here. |
| [Finding](#finding) | [C1140](../../claims/Yin_C_A1140_v1.md#decision-reviewed-subgroup-tests) | Rational, torsion-free abelian and finite cyclic tests over both characteristic zero residue fields. |
| [Finding](#finding) | [C1139](../../claims/Yin_C_A1139_v1.md#decision-reviewed-central-rows) | Existence, uniqueness and principal-open probabilities on the commutative group algebra with ground ring \(\mathbb Q\). |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#epic-rank-linearization) | Proposition 6.1 for the actual star-regular closure of the conjugation-stable group algebra. |
| [Finding](#finding) | [C1040](../../claims/Yin_C_A1040_v1.md#decision-reviewed-base-change) | Tensor extension (2) over the lifted coefficient field with prescribed rank on \(E\). |
| [Finding](#finding) | [C1136](../../claims/Yin_C_A1136_v1.md#decision-reviewed-valuation-product) | Uniqueness in (1) for the full real valuation with the specified scalar ranks. |
| [Finding](#finding) | [C1134](../../claims/Yin_C_A1134_v1.md#decision-reviewed-field-uniformity) | Realization of any finite list of polynomial tests over finite extensions in all sufficiently large characteristics. |
| [Finding](#finding) | [Ax70](../../literature/pdf/Ax70.pdf#page=6) | Proposition 1 and the conjugate-distance estimate in mixed characteristic. |
