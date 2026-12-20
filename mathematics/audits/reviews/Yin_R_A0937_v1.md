---
author: Yin
---

# Joint ranks of a continuum of generating tuples

## Finding

At 2026-12-20T15:58 UTC I completed an initial independent review of the full [statement](../../claims/Yin_C_A0979_v1.md#statement) and [argument](../../claims/Yin_C_A0979_v1.md#argument) of C979 in the open revision of 2026-12-20T15:54 UTC.
I was the reviewing agent in a separate context and took no part in proof development.
I received the fixed claim, the applicable rules and task scope, and access to the named inputs.
I read the claim first and checked the supporting arguments and their own findings where used.
I received no proposer discussion, defense or earlier verdict on C979.
I found the full claim proved at its stated scope.
This review concerns rank and the two closures, with no conclusion about equality of joint tracial laws or completion of [A0009](../../tasks/Yin_T_A0009_v1.md#contract).

### Combined tests and order of choices

For fixed arity \(r\), the coordinates lie in \(r\) copies of the nonempty countable or finite set \(I\).
A finite list of distinct labels can be grouped by its distinct tuples, retaining different coordinates of the same tuple in one block.
Permuting the variables in a test recovers any original order.
The choices of finite positions, representation, matrix template over the initial list, rational threshold and covering ball of scalar parameters are countable in total.
By [C975](../../claims/Yin_C_A0975_v1.md#an-open-dense-condition-on-each-compact-set-of-coefficients) and [R933](Yin_R_A0933_v1.md#finding), one bounded witness works throughout each ball with a positive margin.
Joint lower semicontinuity and compactness make the strict threshold test open on \(\mathcal G^r\) after composition with the represented coordinates.

For density, fix just this test and a nonempty product of relatively open neighborhoods.
At each replacement the entries of all other blocks are fixed elements of the chosen \(\mathcal M_\pi\), including earlier replacements and untouched parts of the witness.
Adjoining them to the initial list keeps it countable, and its enlarged rank closure contains \(E_\pi\).
The hypotheses on \(\mathcal G\) and on the representation in [C978](../../claims/Yin_C_A0978_v1.md#statement) are unchanged.
By its simultaneous density conclusion, checked also against [R936](Yin_R_A0936_v1.md#finding), a single generating tuple in the prescribed neighborhood maximizes every resulting matrix rank over all possible entries of this block.
The old block is among these competitors, so the new rank is at least the old rank at **each** scalar parameter, with the same replacement throughout the ball.
The margin survives every step.
An unused block imposes no condition.
This only uses enlargement within one density proof and requires no intersection over choices of witnesses or coefficients.

Any strict deficit for the initial polynomial coefficients would be detected by an intermediate rational threshold and a covering ball.
For regular coefficients [C975's projected systems](../../claims/Yin_C_A0975_v1.md#from-polynomial-to-regular-coefficients) have uniquely specified outputs on affiliated columns, while the independent witness kernels at zero input contribute a constant dimension.
The resulting rank correction is independent of every tested block.
For a sum \(e\) of coefficient approximation errors in rank counted with occurrence multiplicity, telescoping costs at most \(e\) at each tuple and at most \(e\) in the supremum.
Thus the deficit is at most \(2e\) for arbitrarily small \(e\), giving all coefficients of \(E_\pi\) on the same intersection.

### Nested selection

The product admits a complete metric using summable positive weights on truncated coordinate distances.
Its closed subspace \(S\) is complete and second countable by separability of the original C*-algebra.
Every isolated point of \(S\) would belong to its dense subset \(\mathcal G\).
That is impossible since scalar translation of a selfadjoint coordinate or multiplication of a unitary coordinate by a scalar phase can be reversed inside the unital generated algebra.
These changes give distinct arbitrarily close tuples since \(I\) is nonempty and the unital represented algebra is nonzero.
The generation tests of C978 are countably many open sets containing \(\mathcal G\), dense in \(S\), even for arbitrary \(J\).
Each relative open dense test on \(\mathcal G^r\) is the restriction of an open set dense in \(S^r\) by density of \(\mathcal G^r\).

At each level the parent requirements and the new basic open set prescribe a nonempty open rectangle for finitely many centers.
Projection of the full product onto any ordered sublist of distinct positions is open and onto.
Each pulled back test is therefore open dense, and each diagonal has open dense complement because there are no isolated points.
Their finite intersection meets the rectangle even when the new basic open set overlaps existing balls.
Openness at the selected centers and the positive pairwise distances permit the simultaneous shrinkage with closures as required.
The nested closed sets on each branch have diameters tending to zero, hence a unique common point by completeness.
The diameter estimate gives continuity from binary sequences, and disjoint closures give injectivity, hence a homeomorphism onto the image by compactness.

Finitely many distinct branches, including branches started at different levels, occupy different balls at all sufficiently late common levels.
Taking such a level past the index of the desired test forces it at their limit points, including the unary generation tests.
Starting a pair in each basic open set proves density, and the countable union of Cantor sets has cardinality \(\mathfrak c\), as does its product with \(I\).
In the whole algebra version the selfadjoint and unitary spaces are norm closed and have the same scalar perturbations.
A single starting pair with closures inside the prescribed open set suffices.
Only the countable tests of C975 at each finite arity are needed, so this version imposes no separability condition.

### Finite and full free evaluations

A diffuse finite factor with the given trace is of type \(\mathrm{II}_1\).
For a finite set of labels [C976](../../claims/Yin_C_A0976_v1.md#decision-reviewed-free-factor-rank) and [R934](Yin_R_A0934_v1.md#finding) identify the internal pencil supremum over the relevant bounded domain with the corresponding free semicircular or free Haar rank.
The formula applies with summed matrix trace to left coefficients over the fixed \(E_\pi\).
[C977](../../claims/Yin_C_A0977_v1.md#reduction-over-the-coproduct) uses just these pencils for any \(B\subseteq E_\pi\), with an invertible triangular pivot including generator entries for inverse letters.
Subtracting the auxiliary width gives equality for every coproduct matrix.
Every competing Sylvester rank on the full coproduct restricts to one on each finite subfamily, so the same comparison applies to the whole family without another choice of tuples or an intersection over \(B\).

For nested finite label sets, the scalar centered tensors of [C839](../../claims/Yin_C_A0839_v1.md#gluing-the-tracial-data) and [R793](Yin_R_A0793_v1.md#finding) give the same reduced word inner products on the smaller family.
Grouping that family as one factor in the larger product realizes its von Neumann algebra faithfully with the same trace.
These inclusions agree on generators and are normal, since preservation of the faithful normal traces detects equality of an increasing bounded supremum with the supremum of its images.
They therefore compose consistently.
The union is directed by finite sets.
For any two of its elements \(a,b\), a common finite stage gives \(\|ab\|_2\le\|a\|\|b\|_2\) and the corresponding right multiplication bound.
The commuting right action has dense orbit on the trace vector, making that vector separating for the weak closure of the left action.
Its normal vector state is faithful and tracial by separate weak continuity.
The finite stages again embed normally by the trace argument.
Spectral cuts thus include the affiliated coefficients consistently and preserve the support traces of finite matrices at all stages.

As in [C977](../../claims/Yin_C_A0977_v1.md#equality-in-the-original-factor) and [R935](Yin_R_A0935_v1.md#finding), the [graph equations](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) of each regular expression involve only finitely many labels.
If \(Sz=0\) is the system and \(Cz\) its output, the image dimension is
\(\operatorname{rk}\binom{S}{C}-\operatorname{rk}S\).
Equality of ranks therefore transfers to all expressions and their differences, giving mutually inverse star maps of the actual regular closures fixing \(B\).
A rank-Cauchy sequence is Cauchy in measure, and lower semicontinuity passes each eventual rank bound against a fixed term to its affiliated limit.
Both isometries therefore extend inversely to the rank closures, even for sequences using infinitely many labels in total.
Continuity of products, sums and adjoints in rank preserves the operations.

For the group assertion the countable coefficient list of group unitaries includes \(\mathbb C H\) in \(E\).
Every finite matrix of words uses finitely many free generators and has the group trace there by the reduced word rule in [C977](../../claims/Yin_C_A0977_v1.md#faithfulness-and-the-group-example).
The subgroup trace agrees with that in the full group, so the finite rank identifications and both extensions apply to the stated group realization.
Choosing the first pair inside the open unitary ball about the identity places all continuum many generators within its prescribed positive radius.

### Left and right estimates and the exceptional set

For fixed \(A_0\) and \(j\), scalar choices of all other letters leave \(D+zA_j\).
This also holds for right coefficients, where the variable term is \((I_a\otimes x_j)A_j\).
Division by a nonzero \(z\) preserves rank, and \(A_j+z^{-1}D\) tends to \(A_j\) in measure as \(|z|\to\infty\).
The [support cutoff of C973](../../claims/Yin_C_A0973_v1.md#the-rank-closure-as-a-borel-set) gives the desired lower bound on the complex supremum.
The common left weight \((I_a+DD^*+A_j A_j^*)^{-1/2}\) is invertible in the affiliated ring and bounds both coefficients after multiplication.
This gives a bounded polynomial in \(z\) alone, so [C128](../../claims/Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) and [R164](Yin_R_A0164_v1.md#rank-strata-at-fixed-support) apply.
Any rational sublevel containing the real line or the unit circle must be the whole complex line.
An intermediate rational level therefore rules out a smaller supremum on either scalar domain.

Part 1 bounds the tested rank below by each coefficient rank for every \(A_0\), giving (1) on taking the infimum.
The additive quotient is a module on each side because \(E\) is a subring.
A finite left or right linear combination in \(E\) can be cancelled by its negative as constant term, forcing every coefficient rank to vanish and every coefficient to be zero by faithfulness.
The resulting two free submodules use the same continuum of classes.
The identity coefficient and a pair of opposite identity coefficients give the individual and difference distances, since a scalar-sized rank is at most one.

Finally C975 on the entire affiliated space in measure gives a single dense \(G_\delta\) maximizing the rank of \(Z-a\) for every \(a\in E\).
The supremum is one, attained for each test at \(a+I\).
Thus \(E\) lies in the meagre complement.
The countable-list case of [C973, (3)](../../claims/Yin_C_A0973_v1.md#the-rank-closure-as-a-borel-set), checked against [R931](Yin_R_A0931_v1.md#finding), gives the Borel description by compact witnesses and closed rank sublevels without requiring separability of the ambient space.

### Source coverage

I found the source identifications adequate at the uses above.
I accepted the recorded inspections of [FK86, Sections 1.2 and 1.4–1.5](../literature/FK86/Yin_U001.md#measure-topology-interface) for measure continuity and completeness at finite trace, and [JZ19, Propositions 3.2 and 3.4](../literature/JZ19/Yin_U001.md#regular-closure-definitions) for relative inversion and regular generation in the proper regular affiliated ring.
I used the cited fixed findings at their checked scopes and did not re-audit the original external proofs.
For [Myc64](../literature/Myc64/readme.md#unaudited-discovery-overview) I checked the [publisher entry](https://www.impan.pl/en/publishing-house/journals-and-series/fundamenta-mathematicae/all/55/2/95633/independent-sets-in-topological-algebras) and [Dorais's opening formulation](https://www.dorais.org/archives/503/) concerning distinct tuples avoiding meagre relations of each arity in an uncountable Polish space.
This supports the attribution.
I could not access the original article through the publisher download.
The dense union construction and the version in a nonseparable space were both checked directly above.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0979_v1.md#statement) | All quantifiers, both domains, the continuum of labels, factor and general conclusions, both closures, the group example and category assertion. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0979_v1.md#argument) | Whole argument including successive block replacements, nested choice for every arity, finite and full free evaluations, both module estimates and the topology of the exceptional set. |
| [Finding](#finding) | [C978](../../claims/Yin_C_A0978_v1.md#decision-reviewed-preserved-generation) | Generation tests and density with each temporarily enlarged list. |
| [Finding](#finding) | [C975](../../claims/Yin_C_A0975_v1.md#decision-reviewed-simultaneous-maxima) | Countable tests, all scalar slots, regular coefficients, approximation, common weight and the norm and measure domains. |
| [Finding](#finding) | [C976](../../claims/Yin_C_A0976_v1.md#decision-reviewed-free-factor-rank) | Equality of the internal pencil suprema for both kinds of letters with the corresponding free ranks. |
| [Finding](#finding) | [C977](../../claims/Yin_C_A0977_v1.md#decision-reviewed-internal-free-ranks) | Both linearizations, greatest ranks, regular expressions, rank completion and the group comparison for finitely many new letters. |
| [Finding](#finding) | [C839](../../claims/Yin_C_A0839_v1.md#gluing-the-tracial-data) | Centered tensors, trace and bounded representations for the scalar free product. |
| [Finding](#finding) | [C128](../../claims/Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Algebraicity for bounded rectangular matrix polynomials on one scalar line. |
| [Finding](#finding) | [C973](../../claims/Yin_C_A0973_v1.md#the-rank-closure-as-a-borel-set) | Lower semicontinuity in measure and the Borel description for countably many affiliated coefficients. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Regular expressions and dimensions of projected outputs on affiliated columns. |
| [Finding](#finding) | [FK86](../literature/FK86/Yin_U001.md#measure-topology-interface) | Measure operations and completeness for finite traces. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Generation of the star-regular closure by iteration of relative inverses. |
| [Finding](#finding) | [Myc64](../literature/Myc64/readme.md#unaudited-discovery-overview) | Attribution only, checked against the publisher and Dorais. |
