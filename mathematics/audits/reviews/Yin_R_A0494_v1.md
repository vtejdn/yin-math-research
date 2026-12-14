---
author: Yin
---

# Independent review of the determinant bound for all bi-orderable groups

## Finding

Reviewed at 2026-12-14T03:06 UTC for Yin.
I reviewed the entire [C551 candidate](../../claims/Yin_C_A0551_v1.md#decision-initial) in a separate agent context and took no part in developing the proof or its inputs.
I received the candidate locator, the dependency and scope instructions and the working arrangements.
I read the statement, proof, [question](../../tasks/Yin_T_A0006_v2.md#contract), necessary project arguments and source evidence without the proposer's development discussion or defenses.
I reached my initial findings before consulting earlier project assessments or reviews.
I then checked source passages and the recorded attribution of the subsequence lemma.
I used no earlier project proof verdict to establish a mathematical step.

The unfiltered Git blob hashes of the three open inputs were as follows.

| Input | Blob |
| --- | --- |
| [C551](../../claims/Yin_C_A0551_v1.md#statement) | `271083f03227461ea4eaf53f2f290aa738501f2e` |
| [C549](../../claims/Yin_C_A0549_v1.md#statement) | `911b6673163a09342aced152ea1b935e35f490cc` |
| [C550](../../claims/Yin_C_A0550_v1.md#statement) | `c2381524d03bed1f140cfea5a3633985a14d457e` |

The other project proof inputs below were read at the versions in `cf1a166ec910b0eaa70ca62e318d2c424126862e`.

**Verdict.** I find the full argument of C551 valid at these inputs.
For every bi-order the comparison holds on each conjugacy orbit of jumps and hence for the full logarithm.
The omitted-zero version, prime divisibility bound and finite-index conclusion hold with the scopes in (2) and the paragraph following it.
The result gives a uniform lower bound of zero on the omitted-zero logarithm of integral group-ring matrices over virtually bi-orderable groups.
The general discrete and torsion-free questions of A0006 v2 remain outside this conclusion.

### Division rings and logarithms

I checked [C517](../../claims/Yin_C_A0517_v1.md#from-ordered-series-to-the-analytic-rank) on the restricted order of each subgroup.
The integer parts measured in powers of a cofinal positive element have additive defect at most one.
The bounds on powers give the limit after division by the exponent, and sorting the two letters in opposite directions bounds the limit for their product by the same sum on both sides.
A largest generator of a finite symmetric generating set is cofinal.
A rational functional on the finitely generated image, followed by rescaling, gives local indicability.
At a jump, any \(a>e\) of the upper subgroup outside the lower one is cofinal there, and the powers of each element of the lower subgroup stay strictly between \(a^{-1}\) and \(a\).
Thus the character has precisely the maximal proper convex subgroup as kernel.
Comparison of integer multiples in the image shows that each order automorphism acts by a positive dilation.

The disjoint supports of distinct cyclic degrees give Hughes freeness for the generated division ring of ordered series.
The identification with the actual division closure fixes the group ring and hence every finite rational expression, compatibly under restriction by [C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).
Right cosets preserve the regular spectral law and reflect affiliated units.
For a cyclic quotient unrelated to the order the same disjoint cosets give a skew Laurent polynomial ring with common denominators as in [C158 v3](../../claims/Yin_C_A0158_v3.md#subgroup-and-cyclic-coordinates).
Its fractions give the subgroup division ring and embed in the series ordered by that cyclic coordinate.
Only rational expressions are identified across these realizations.

I checked the [logarithmic induction of C513](../../claims/Yin_C_A0513_v1.md#induction-for-logarithms) in this division-ring setting.
The primitive minimizing expression has finitely generated source image with unchanged minimal complexity.
Unless it is trivial this image has an infinite cyclic quotient.
The weak bound on homogeneous terms lowers complexity relative to the whole expression at each inverse input, since the formal rational operation increases the tree strictly.
For the final inverse, equality of complexity for a term of the whole expression would put its source in the kernel of the chosen quotient.
Thus the leading coefficient and its inverse belong to the logarithmic ring in both applications.
Cancellation of the constant followed by right division by the height variable preserves the constructed ring by the skew product and inverse formulas in C513 (3).
Only finitely many cancellations are needed for a given nonzero element.
The block products and Schur inverses there keep an invertible constant pivot.

For the analytic estimate, multiplying the polynomial on the left by \((I+\sum_j L_j L_j^*)^{-1/2}\) makes every coefficient bounded and costs a finite logarithm.
In the regularized disk comparison of [C509](../../claims/Yin_C_A0509_v1.md#the-leading-coefficient-and-its-cost), the mixed derivative \(\partial_{\bar z}\partial_z\) of the trace logarithm in [C468](../../claims/Yin_C_A0468_v1.md#a-local-logarithmic-comparison) is nonnegative by the two positive inverse factors on opposite sides of the polynomial derivative.
Height characters give the same boundary law and decreasing regularization gives the ordinary logarithm, including any kernel.
The finite lower bound from the constant term then forces the pivot inverse into the logarithmic ring.
This proves finiteness for the required rational elements and inverses, with no analytic evaluation of an infinite formal sum.
Matrix units and the summed trace give the same finiteness and multiplicativity for invertible matrices over these division rings.
Sign conjugation gives zero logarithm on elementary shears.

### Factors over finitely generated degree groups

I checked [C526](../../claims/Yin_C_A0526_v1.md#cosets-and-the-coefficient-domain) with ambient group \(H_L\).
Here \(N\) is convex and normal, and adjoining basis lifts gives iterated skew Laurent extensions by automorphisms.
The Noetherian argument and [C385](../../claims/Yin_C_A0385_v1.md#why-the-central-parameter-ring-is-a-domain-and-is-ore) give common multiples on both sides.
The cyclic localization is a directed union of free left modules by right denominator clearing in the kernel ring.
At a cyclic stage both division algorithms reduce width, and the preceding analytic estimate on the lowest term gives the nonnegative weight used by [C523](../../claims/Yin_C_A0523_v1.md#the-cyclic-coefficient-ring).
The two free covers give the same determinant weight by adjoining identity blocks.
Lifting relations for an extension gives a triangular presentation and additivity.
For the weight in C526 (4), fixed generator annihilators bound the cyclic weights by finitely many least subsums.
Rational directions can enforce any finite set of strict comparisons, so the averages on each principal quotient are eventually its required logarithmic difference.
The common positive extension of the limit preserves additivity.

In [C550](../../claims/Yin_C_A0550_v1.md#vanishing-and-simple-factors), separating the degrees of finitely many annihilators makes their extreme coefficients units over the kernel ring.
All subquotients are then finite over that Noetherian ring.
If the localization of such a subquotient vanishes, both induced copies in (7) are torsion, and the shift difference sequence makes every additive weight on it zero.
This includes the dimensions at all other cyclic localizations.
Preimages lift submodules by clearing denominators, and both projections from a lifted graph between surviving simples have negligible kernels and cokernels.
Consequently a common surviving simple detects the same class upstairs.
Refinement in one separating direction determines all multiplicities.

For principal generation the equal-rank free modules \(E\subset B\cap Bt\) and \(B\) give the injective square restriction of the shift difference.
Its quotient contributes with positive sign in (8), and the other terms are the induced target minus the induced source on the two torsion quotients.
Induction on rank and triangularization with left common multiples therefore generate the entire class group by principal quotients.
This justifies comparing weights on those quotients alone.
The width is continuous in the real direction and agrees with nonnegative dimensions at primitive directions up to positive scaling.
At the injective direction a vanishing width is locally evaluation on a single lattice element which must be zero.
A separating rational direction nearby gives negligibility.
Hence every simple has strictly positive width.

I verified the change of degree groups in C550 (4)–(5).
The \(b\) residue classes of exponents give the stated dimension after localization.
For one new free generator, conjugation preserves the old localized ring and the coefficient at degree \(k\) transforms by \(a\mapsto u^kau^{-k}\).
Shifting a nonzero vector to order zero and lifting a basis of constant coefficients proves simplicity over the enlarged division coefficients in this case.
Extracting a nonzero coefficient of an isomorphism gives the indicated transport by \(u^{-k}\).
For finite index, the kernel coset sum is a division ring by finite dimension and injective right multiplication.
The localized induction restricts to translates of the original simple.
Character separation embeds it in a sum of simple twists, and invariance under the same twists makes their multiplicities equal.
The graph test transfers this calculation back to the simple classes.
Conjugation preserves all intermediate lattices, so the common-factor criterion composes through a free enlargement followed by finite index.
The twists preserve both weights by unitary conjugation and degree support.
Their sums recover the original weights by principal generation, so each factor retains the original ratio.
Transport by \(j\) preserves the logarithmic difference and scales the width by \(r_j\), giving exactly (3) of C551.

### Integer counts and descent

For [C549](../../claims/Yin_C_A0549_v1.md#the-leading-scalar-bound) I checked the finite cyclic induction and restriction with the right module convention.
The orbit under character twists of a constituent of dimension \(d'\) in an extension of index \(m\) has size \(r\) and common multiplicity \(e\), with \(re\,d'=md\).
The leading complex coefficient of its semilinear determinant is basis independent since conjugation preserves the order.
A change of lift contributes only a kernel group element to the coefficient determinant up to powers.
A character changes the scalar by \(\zeta^{d'}\), so at most \(\gcd(m,d')/(m/r)\le d/e\) constituents have the prescribed scalar.
This bounds the increasing counts for every fixed input by applying the estimate directly from its stage.
It also bounds the orbit of the limiting function, since finitely many distinct functions can be distinguished on finitely many tests at a common stabilized stage.
Inner conjugations preserve the count.

The equality \(aS_D\cap bS_D=arS_D\) gives an injection from the quotient by \(r\) into the quotient by \(b\) via left multiplication by \(a\).
For \(v(b)=0\) this gives the required zero-count right denominator.
A generator of a sum of two principal ideals divides each generator on the left, so an element of minimum count in a nonzero right ideal generates it.
Triangularization after clearing column denominators shows that every full matrix has nonnegative count and that count zero gives an inverse over \(S_v\).
These arguments require no inequality on sums for \(v\).

In [C551 (6)](../../claims/Yin_C_A0551_v1.md#an-integer-count-detecting-a-given-class) the primitive direction extends rationally because an integral relation after clearing denominators is already a relation on \(L\).
The subgroup \(J_0\) preserves this extension and its kernel.
Both skew Laurent rings use the same lift at \(C_B\), so the second extension in (6) tensors right vector spaces with \(D\) and preserves dimension.
The first extension is exact and kills negligible modules.
This proves nonnegativity and detection of \(P\) after choosing \(P^*\).
Principal generation proves compatibility of the resulting weights under induction and invariance under \(H\).

Two positive classes at \(B\) contribute to the same constituent at a sufficiently late cyclic stage.
Adjoining the degree of the lift puts that stage over \(B_1\).
The adapted bases, quotient intertwiner and inverses use finitely many rational expressions in \(M\).
Their extra degrees lie in \(\ker\varphi\), so adjoining them leaves \(C_i\) unchanged.
The smaller coefficient ring is a division ring invariant under the lift, since \(H/N\) is abelian and \(M\) is normal in \(H\).
Thus the zero blocks and semilinear intertwining identities for both directions hold over that ring.
The descended common subquotient is nonzero and of finite length, which suffices to select a common simple constituent there.
C550 now identifies a common class at \(B'\) and conjugate classes at \(B\).
This avoids assuming that extension by an arbitrary larger division ring preserves simplicity.

Hence the positive support at every \(B\) is one \(H\)-orbit, with constant count there and the ratio of \(P\).
The stabilizer of \(P\) in \(J_0\) permutes a finite list of constituents at \(C_L\).
Fixing \(P^*\) up to isomorphism costs finite index and C549 (3) then gives finite index for the count stabilizer inside the orbit stabilizer as in C551 (5), using \(H\le J_v\).
For a signed divisor only the dilations \(a(Q)/a(P)>0\) can contribute.
At a fixed dilation the stabilizer of the positive orbit at the enlarged lattice preserves its weight and hence the original weight on \(L\).
It lies in \(J_{[P]}\) and contains \(J_v\).
This proves (8) even when the rational direction is moved by other dilations.

### Ordered cosets and the index

I checked [the series argument of C526](../../claims/Yin_C_A0526_v1.md#reduction-of-series-modulo-a-submodule) over \(S_v\) with outer group \(J_v/H\).
Conjugations preserve the ring and the count, and section factors in \(H\) are units of count zero.
Right Noetherianity supplies finitely many lifts for each leading coefficient module.
For a fixed list the possible corrections have well-ordered support by the positive-tail inverse argument in C526.
Even at a limit they are a finite sum of these lifts times series in the nonnegative ring.
A restart strictly enlarges the coefficient module, so this gives maximal representatives and, for submodules over the full series ring, the generating formula (6) there.
For two filtrations the paired subquotients at \(g\) and \(g^{-1}\) differ by conjugation, which also accounts for changing the side of coefficients between C526 and C525.
Infinitely many nonzero pairs would yield a strictly increasing chain on one of the two Noetherian sides.
Maximal representatives exclude missing cuts.
The induced filtration on a submodule comes from a finite cover by that same generating formula.
This proves additivity, and clearing right multiples in successive columns reduces the cokernel formula to a scalar with given leading coefficient.
Thus C549 (8) supplies all subquotients and weights needed by C525.

The [positive presentations of C521](../../claims/Yin_C_A0521_v1.md#changing-the-lower-bound) use the finite alphabet subsequence argument.
A final segment has finitely many minimal word witnesses, and greedy matching conjugates each unmatched letter by the remaining suffix.
This keeps letters positive after normalization, even in the presence of cancellation.
Requiring a positive letter between returns makes the geometric inverse a finite graph presentation.
For a convex subgroup, retaining just its letters therefore gives the normalized restriction in C525 (6).
Changes occur only at the finitely many letter jumps, and the logarithmic differences telescope.

On \(G/H\), the smaller right action is free, increasing and order preserving in the group variable.
For well-ordered supports, a sequence of distinct contributing pairs has a subsequence increasing in both coordinates in the weak sense, hence strictly increasing in its output cosets.
In the complementary inverse the same conclusion for two comparable path words follows from the strict advance at every unmatched step and order preservation at matched steps.
This proves well-ordered support and finiteness at each output.
At \(sj^{-1}H\) the diagonal block is the conjugate by \(j\) of the block at \(sH\).
Within each original exceptional orbit, (8) and the matrix inverse criterion of C549 leave only finitely many exceptional smaller orbits, indexed by \(J_v j\).
On all other sites the needed inverse acts over \(S_v\).

Elimination leaves a finite full matrix over the outer series ring.
Every passage between distinct orbits advances strictly and the inverse of each diagonal orbit block has nonnegative degrees by inversion of its constant.
Thus successive Schur complements preserve the individual diagonal constants even for interleaved orbits.
Their determinant counts sum to the cokernel weight.
For a rational scalar the image modulo the coefficient module is a subquotient of the presentation cokernel, and applying this also to inverses gives commensurability.
The triple intersection proves additivity of the relative index.
It is nonnegative on full group-ring matrices by inclusion, vanishes on shears by sign conjugation and is unchanged by group units and permutations.
For the scalar presentation, the augmented matrix with last row \((-u,0)\) has invertible constant because \(uw\ne0\).
Subtracting the original index gives exactly the normalized pivot count.
The omitted factors in (9) lie in \(D_N^\times\), killed under every conjugation in question.
Consequently the representatives \(sj^{-1}\) give (10) with the indicated orientation.

### Summation and the original determinant

For each positive ratio class, transport by \(j_a\) divides \(a\) by \(r_{j_a}=a/a_*\), preserving the logarithmic weight.
Induction thus gives (11) in one finitely generated lattice.
For a choice of \(P\) in its support the only contributing translates of the original terms at ratio \(a\) have \(j=k j_a\) with \(k\in J_0\).
Evaluation over that lattice gives the middle sum of (12), also for signed combinations by additivity.
For each class \(Q\) in the \(J_0\)-orbit of \(P\) the translating elements into \(H\cdot P\) are exactly \(J_{[P]}k_0\) for any one such \(k_0\).
This gives exactly \([J_{[P]}:J_v]\) copies of the common positive count.
All other classes give zero.
Thus the signed sum of multiplicities on each orbit is nonnegative, and the logarithmic weight of a simple class is constant on that orbit.
Zero ratios, cancellation to the empty divisor and the empty product cause no extra term.

Summing the finite telescoping differences for the pivots yields (1).
In arbitrary cardinality all elimination expressions have support in the subgroup generated by the input letters.
The upper subgroup of a jump at \(a>e\) consists of the elements bounded by powers of \(a\), and its lower subgroup consists of those whose powers stay strictly between \(a^{-1}\) and \(a\).
These descriptions commute with restriction.
Distinct nontrivially restricted jumps remain distinct, and the restriction of one ambient orbit is a union of subgroup orbits with the same individual contributions.
This checks the orbit assertion as well as the total bound.

For an integral matrix the reduction in C517 replaces a retained row when the first nonintegral multiplier occurs without a new independent constant row.
The valuation of the fixed constant minor then decreases strictly and remains nonnegative.
Applying the reduction separately to the chosen full minor identifies its leading coefficient up to sign with the resulting square constant determinant.
Its valuation dominates the rank loss of that constant matrix and hence the rank loss of the original rectangular matrix, since the surviving constant minor remains full after reduction.
Intersecting the localizations of \(\mathbb Z\) gives the nonzero integer and finite prime product in (2).
For any full minor of the common regular rank, its spectral subspace for \([x,\infty)\) in the selected input coordinates meets the full operator's absolute-value subspace for \([0,x)\) trivially by the output norm comparison.
Subtracting from the equal positive ranks and integrating gives the omitted-zero inequality of C509, including for a singular rectangular input.
Rank zero contributes zero.
In a finite extension, left coset coordinates give an integral matrix over the subgroup, and right translations equate the diagonal trace contributions for every spectral projection.
The summed logarithm is multiplied by the index, which transfers the bound of zero without requiring an order on the extension.

### Source coverage and limits

I checked the following primary statements and their applicability.
I accept [Jaikin-Zapirain and López-Álvarez, arXiv v4, §§4–6](../../literature/pdf/JZLA20--arxiv-v4.pdf#page=22), in particular Lemma 4.3, Theorem 4.4, Proposition 5.1, Theorem 5.2 and Corollaries 6.2–6.3, with the [recorded corrections](../literature/JZLA20/Yin_U001.md#source-corrections).
The cyclic coefficient ring for Proposition 5.1 here is already a division ring, and the formal series embedding is used only as a ring embedding.
For the logarithmic ring I checked [Haagerup and Schultz, author edition, Propositions 2.5–2.6](../../literature/pdf/HS07--author.pdf#page=7) with the [fraction and inverse statements](../literature/HS07/Yin_U001.md#affiliated-logarithms).
In the addition proof the fractions come from Lemma 2.4 for the full logarithmic class.
Normalization to a tracial state is undone by multiplying logarithms by the matrix size.

I checked and accept Cohn's [Proposition 1.1.3](../../literature/pdf/Coh06.pdf#page=87) with zero derivation and automorphic twists and his [division-ring determinant description](../../literature/pdf/Coh06.pdf#page=518) in the 2006 Cambridge edition.
The exception for the abelianization of the two-dimensional general linear group over the two-element field has no role in the rank reduction.
I checked [Hungerford, II.2.1](../../literature/pdf/Hun74.pdf#page=102) for the lattice decompositions and [Hörmander, Theorem 2.3.4](../../literature/pdf/Hor89.pdf#page=37) for the supremum-norm extension fixing constants.
For the ordered series foundation I used [the checked statement of Cohn, Theorem 4.1](../literature/DR97/Yin_U005.md#malcev-neumann-foundation-and-optional-free-field-identification) with a commutative field and a two-sided order.
For attribution I checked the finitely generated clause of [Navas and Rivas, arXiv v3, §1.3](../../literature/pdf/NR08--arxiv-v3.pdf#page=4) and used [R464's source check](Yin_R_A0464_v1.md#sources-and-limits) for the finite alphabet subsequence lemma.
Both arguments are given directly in the project inputs.
I found no missing substantive source input for this application.
I did not re-audit the complete original proofs of these external results or investigate priority.
This finding covers C551 and its actual supporting arguments and makes no assessment selection or Task completion decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C551 statement](../../claims/Yin_C_A0551_v1.md#statement) | All of (1) and (2), all bi-orders, all cardinalities and sizes, singular and rank-zero cases, and the finite-index assertion. |
| [Finding](#finding) | [C551 argument](../../claims/Yin_C_A0551_v1.md#argument) | Whole argument including (3)–(12), both changes of degree and group, and the analytic and arithmetic conclusions. |
| [Finding](#finding) | [C549](../../claims/Yin_C_A0549_v1.md#statement) | Counts, stabilizers, zero-count denominators, matrix inversion and outer series weight for the application with ambient group \(J_0\). |
| [Finding](#finding) | [C549 proof](../../claims/Yin_C_A0549_v1.md#argument) | Finite induction through (8), including the use of C526 over the localized ring. |
| [Finding](#finding) | [C550](../../claims/Yin_C_A0550_v1.md#statement) | Parts 1–5 on finite rank degree lattices for the divisors, weights and descent in C551. |
| [Finding](#finding) | [C550 proof](../../claims/Yin_C_A0550_v1.md#argument) | Localization, principal generation, induction, transport and common factors through (5). |
| [Finding](#finding) | [C526](../../claims/Yin_C_A0526_v1.md#argument) | Cyclic weights in \(H_L\), ordered series reduction, filtrations, additivity and determinant formula over \(S_v\). |
| [Finding](#finding) | [C525 jumps](../../claims/Yin_C_A0525_v1.md#finitely-many-jumps) | Ordered quotient, normalized restrictions and finite telescoping. |
| [Finding](#finding) | [C525 orbit argument](../../claims/Yin_C_A0525_v1.md#the-orbit-argument-and-its-general-hypotheses) | Ordered cosets, path inverses, complementary elimination, diagonal counts and relative index for \(J_v/H\). |
| [Finding](#finding) | [C525 comparison](../../claims/Yin_C_A0525_v1.md#choosing-the-cyclic-comparison) | Summation over pivots and passage to finite extensions only. |
| [Finding](#finding) | [C528](../../claims/Yin_C_A0528_v1.md#counting-at-one-valuation) | Orientation of representatives and comparison with the precedent for an abelian upper subgroup. |
| [Finding](#finding) | [C521](../../claims/Yin_C_A0521_v1.md#word-supports-and-finite-sums) | Finite alphabet argument and normalized positive presentations in part 1. |
| [Finding](#finding) | [C523](../../claims/Yin_C_A0523_v1.md#argument) | Ordered coset coefficients, cyclic positivity, division on both sides and inversion at an invertible constant. |
| [Finding](#finding) | [C517](../../claims/Yin_C_A0517_v1.md#statement) | Bi-order specialization, division rings, rank identification and prime divisibility for every full minor. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#statement) | Division-ring logarithmic induction for bi-ordered subgroups and the cyclic estimate. |
| [Finding](#finding) | [C509](../../claims/Yin_C_A0509_v1.md#stabilization-and-iteration) | Full minor comparison with equal positive ranks and omitted zeros. |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup laws, rational operations and actual inverses. |
