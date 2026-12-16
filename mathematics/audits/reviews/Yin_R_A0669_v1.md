---
author: Yin
---

# Independent review of the finite conjugacy algebra with torsion

## Finding

At 2026-12-16T00:50 UTC I independently reviewed for Yin the [initial C718 v1](../../claims/Yin_C_A0718_v1.md#decision-initial) of 2026-12-16T00:41 UTC, Git blob `c7e285e48b2fa111ebe56d35ff964480793336ba`.
I worked in a separate agent context and took no part in development or repair.
I received the fixed proposal and scope without the developers' discussions, drafts, defenses or prior verdicts.
I formed my initial findings from the Claim, the stated Task contracts, its mathematical inputs and the source passages before consulting the earlier independent findings on those inputs.

**The argument establishes the four assertions at one fixed level, including (1)–(13), with the commutation requirement of (2) retained in (9).**
The subspaces are given by matrix projections in the group von Neumann algebra, with closed images and the unnormalized sum of the canonical traces.
The logarithms omit zero singular values.
The decomposition allows torsion without a uniform bound on orders.
The trace test uses \(D(G)\) on the given group.
The row estimate assumes (10) and the lattice conclusion assumes the specified small directions.
I found no unresolved mathematical dependency at this scope.
There is no assertion of \(D(G)\) for every hyperlinear group or of the exact denominator lattice for arbitrary complex matrices over groups of bounded torsion.
This finding assesses neither Task for completion.

### Finite quotients, labels and the trace

At the stated centralizer level the prescribed frequencies lie in the larger abelian group, so their subgroup \(A\) lies in \(H\) and \(A\cap D\) has finite index in \(A\).
The listed orbits together with generators of \(A\cap D\) form a finite conjugation-stable generating set for \(F\).
Products and inverses of elements with finite conjugacy classes still have finite conjugacy classes.

For general \(F\) the determinant on the coset basis of \(Z(F)\) in [C412 with R354](Yin_R_A0354_v1.md#fourier-coefficients-and-the-finite-index-conclusion) gives \(x^{k^2}=1\) on the derived subgroup.
In particular a power in that subgroup suffices for torsion.
This proves the inverse-image description of \(T\), so it is characteristic.
Its intersection with the finitely generated center is finite and its quotient by that intersection embeds into \(F/Z(F)\).
Thus \(L\) is finitely generated torsion-free abelian.
Taking the specified powers of the center kills its torsion and leaves finite index, giving the asserted \(U\).
A lift of \(q\) realizes its whole allowed coset of \(L_0\) by multiplication by \(U\), uniquely since \(U\cap T=1\).

The two character factors on a basis pair cancel for every \(\delta\) exactly on this fiber product.
An element commuting with every such pair commutes with every \(q\) by removing its invertible central \(L\)-entry.
The regular representation splits by the invariant inner product and each irreducible occurs with multiplicity \(d_\pi\) by evaluation at the identity and the scalar endomorphism calculation.
The resulting action of \(\mathbb C Q\) is faithful and the dimensions agree.
The trace argument of [C595 with R543](Yin_R_A0543_v1.md#rationality-and-consecutive-powers) gives the coefficient at \(q\) by tracing the idempotent times \(q^{-1}\), with the factor \(d_\pi\) from that multiplicity.
This uses no restriction to a prime-power order here.
Twisting the representation and multiplying the character by the inverse twist leaves each allowed pair unchanged on evaluation.
The action of \(K\) preserves the matching relation, and invariance under \(K\) already includes conjugation by \(F\).
These facts give (3).

For \(a\in A_0\) the centrality of a power implies \(K\)-invariance of \(\ell(a)\) by torsion-freeness.
The weights in (4) sum to one since \(\sum_\nu m_\pi(\nu)=d_\pi\).
The extensions form a torsor for \(\widehat{A/A_0}\), so their uniform average at \(a\notin A_0\) is zero.
For \(a\in A_0\) the weighted character sum gives \(\chi(\ell(a))\operatorname{Tr}\pi(\pi_Q(a))/d_\pi\) at fixed \(\pi,\chi\).
Thus the two traces agree on the spanning products and hence on all squares in the tensor product.
Full support on \(Y\), continuity and faithfulness on the group side identify the two kernels.

The equations of each label set become precisely the annihilator relations defining \(\widehat B\) after dividing by \(\widetilde\nu\).
Successively adjoining generators of \(A/A_0\) requires only roots of finite-order values to extend \(\nu\).
Uniform measure on each finite fiber over Haar on \(\widehat L\) is translation invariant, giving equal probabilities \(1/|T_B|\) on its pieces.
The splitting changes by integral automorphisms of the free quotient and torsion shifts, and the character twists contribute only finite-order translations.
In particular transport preserves Haar probability on the pieces.

Even a label with zero multiplicity after transport can be selected on the saturation by Fourier indicators, first for the ratios on generators of \(A_0\), then for the torsion coordinates.
A monomial lifts by a single pair after these selections.
Averaging its extension for an invariant family preserves the family and acts only on the first two coordinates, so the resulting function belongs to the evaluated algebra.
Every orbit meets \(Y\), giving injectivity of restriction.
Its weight is the sum over its original pieces alone, with no division by the size of the orbit.
The coordinate \(\beta(a)\) restricts to a monomial times a root of unity, including when the frequency vanishes.
The trace isometry extends (1) to the generated von Neumann algebra in the tracial representation, since averaging Laurent polynomials gives a dense subspace of each invariant \(L^2\) space and the bounded invariant functions act by multiplication.

### Arithmetic and dimensions

A frequency stabilizer acts by a character on its monomial line.
Averaging kills the line for a nontrivial character and otherwise gives the phased orbit sum divided by the number of frequencies in the orbit.
Distinct orbits have disjoint support.
All phases lie in a fixed cyclotomic field by finite generation and the fixed finite choices.
The indicator products, averaging and primitive idempotent expansions have fixed denominators and bounded numbers of terms.
Every embedding preserves unit modulus of the phases, and collection of coincident group labels can only reduce the absolute sum.
This proves (5) without a frequency-dependent cost.

Conjugation of the central idempotents preserves the identity coefficients and therefore \(d_\pi\).
The multiplicity is preserved by conjugating the finite character projector and the character of \(\pi\) together.
The change between the two extensions of the transported \(\nu\) factors through \(A/A_0\).
It permutes torsion labels and translates free coordinates by a finite-order point.
Returning to a chosen representative thus preserves phased orbit bases up to roots of unity and preserves the weights.
For the matrix converse the independent group-ring lifts give an invertible scalar minor on each finite list.
Consequently coefficients are recovered over \(L'\), and the specified relations including stabilizers give descent because every automorphism of the finite Galois field fixes the lifted matrix.

For \(d>0\) the transformed strips have size \(O(m^{2d-1})\) against a volume of order \(m^{2d}\), with all changes of basis fixed.
A margin covering the finitely many transformed multiplier supports suffices.
In the projection diagonal of (6), a nonidentity linear part forces a nonconstant character equation on \(x\) for the phase to be trivial at every frequency.
Its solution set has Haar measure zero.
With identity linear part a nonidentity effective translation gives a nontrivial character at every \(x\).
Thus the normalized sums tend to zero off the identity by the Følner argument of [C715 with R666](Yin_R_A0666_v1.md#finding).
The diagonal divided by the full frequency count is bounded by one, so integration gives both dimension asymptotics and the asserted \(L^1\) convergence.
The normalized restriction trace tends to \(b\) even uniformly over sets of that measure at the fixed level.
For a positive contraction of trace at least \(bN'_m/2\), the portion below \(b/4\) contributes at most \(bN'_m/4\), giving the claimed dimension.
An independent circle multiplies the trace and dimension by the same count.
The orbit norm factor lies between one and \(\sqrt{|J_i|}\), and averaging the nonnegative filters on inverse images of the compact set and its neighborhood preserves the bounds.
For \(d=0\) the effective action is trivial and the spaces are constants.

### Testing projections

The only part of [C711 with R662](Yin_R_A0662_v1.md#finding) needed for the multiplier itself is the uniform circle estimate at \(j=1\) for the prescribed conjugate pair and zero parameters elsewhere.
Each transformed frequency is nonzero and so its monomial has Haar law on the circle.
Equation (8) keeps all stabilizer repetitions, giving invariance, full support and the indicated exponential bound by multiplication.
At every inactive embedding the circle bound controls each coefficient by Fourier integration.
The degree at most \(t^2\) and fixed number of factors therefore cost \(o(t)\) in the logarithm.
Taking the representative coefficients of the completed product and applying (5) costs one denominator since the full-rank order \(O'\) contains an integer multiple of \(O'[\zeta]\).

For the resulting matrix the general estimate [C710 (3) with R661](Yin_R_A0661_v1.md#the-restricted-determinant) applies with one copy and the given finite coordinate presentation.
This avoids any need to present (8) as a polynomial of an integral Haar unitary on the original group.
Restriction of scalars gives an integral test on a rational coordinate image and [C676 with R627](Yin_R_A0627_v1.md#finding) bounds its logarithm below by minus its fixed height.
The evaluation change intertwines the coordinate selectors and costs a bounded amount at fixed size.
Conjugation in the group basis pairs the restricted logarithms exactly.
The upper bounds on all inactive terms give the lower limit zero or greater for the active term divided by \(t\).

The spectral indicators of \(b_0\) are approximable in trace \(2\)-norm by the algebraic orbit span, including the other component units if the indicator contains zero.
A positive spectral cut of \(|(1-P_W)eP_W|\) above a fixed positive number cannot exceed \(\eta(W)\) in dimension, since any excess would meet every approximating kernel and bound the squared error away from zero.
Projection of the closed image of \(eP_W\) onto \(W^\perp\) loses at most \(d(W\cap e\ell^2(G)^n)\) in dimension.
These two bounds and \(\operatorname{tr}(P_W e)\le\operatorname{rk}(eP_W)\) give the asserted comparison.
Inside \(W\) the low-norm intersection cannot meet the strictly higher singular space.
There is no kernel inside \(W\), by full support of (8).
After subtracting the uniform \(o(1)\) upper error, truncating the scaled logarithm below at \(-k_i\) only raises its integral.
The identity \(k_i-\int_{-k_i}^{k_i}1_{\{s\le u\}}\,du=s\) for \(-k_i\le s\le k_i\) gives the error \(2k_i\eta(W)\).
Changing the sign of \(a\) proves (7).

The specialization proof in C711 uses [C476 with R418](Yin_R_A0418_v1.md#finding) on ordinary polynomial expressions without conjugating variable coefficients.
For every \(b\in\mathcal B_k\), the rank in the supremum is \(2\nu(B)-\nu(M_b)-d(W)\), where \(\nu\) is nullity and \(M_b\) is the displayed stack.
The lower bound for \(\nu(M_b)\) after specialization is simultaneous because all third rows have algebraic group coefficients.
The other two terms converge independently of \(b\).
For kernel projections and then for the supports after coordinate selection, approximation by powers of positive contractions uses convergence of the respective dimensions.
In the second step convergence in trace \(2\)-norm suffices by telescoping the fixed powers.
This gives the trace limit and uniform upper bound for \(\eta\).

The finite graph argument of [C158 v2 with R172 v2](Yin_R_A0172_v2.md#relative-inverses-coordinates-and-tensor-relations) applies without its global countability restriction here.
Each expression uses finitely many group elements and relative inverses, and right cosets give identical copies of the regular representation of the subgroup they generate.
Thus extension preserves the finite equations, kernel projections and left supports of coordinate images.
By [C417 with R359](Yin_R_A0359_v1.md#rank-limits-and-extrema) left supports approximate projections in rank, and changing the outer projections costs at most twice their rank distance uniformly in \(b\).
The trace pairing changes by at most \(k_i\) times that distance.
Commutation makes \(\eta=0\), so the two choices of phase annihilate the pairings with all averaged nonconstant monomials.
Density yields (2), and testing the expectation against the component units gives the stated factor \(1/w_i\).

### Matrix restrictions and the role of commutation

A nonzero minor of maximal size vanishes only on a null set by successive one-variable root bounds, giving the generic rank formula, with the zero matrix handled separately.
In the second formula of (9) I read “let \(P\) satisfy (2)” as retaining all the hypotheses on \(P\) in the statement of (2).
In particular \(P\) commutes with the diagonal copies of \(\mathcal B\), as used explicitly in the support calculation.
Then \(P^{\oplus h}\) commutes with the amplified Gram matrix and its bounded spectral functions.
Multiplication by this projection restricts the initial support and the logarithmic truncations with value zero at zero.
Equation (2) applies to each of their diagonal entries.
Monotone convergence on the negative part gives the logarithm formula, omitting zero-weight terms.

The trace equality alone would be insufficient.
Take \(G=H=S_3\), \(F=\{1\}\), \(A=\langle a\rangle\) for a transposition \(a\), and another transposition \(b\ne a\).
The finite group satisfies \(D(G)\) since the product of nonzero eigenvalues of the integral Gram matrix in the regular representation is a positive integer.
For \(P=(1+b)/2\) the pairing on \(\mathbb C A\) is \(\tau(P)\tau(\cdot)\).
Yet \(M=(1+a)/2\) is injective on the range of \(P\), since a vector there killed by \(M\) would satisfy \(abv=-v\) and \((ab)^3v=v\).
Thus \(\operatorname{rk}(MP)=1/2\) whereas the proposed sum under the weaker reading is \(1/4\).
The commutation condition excludes this example.

### Changing the field in the last rows

At each \(\sigma\), separability and a power basis followed by a fixed basis change give the invertible evaluation matrix on the \(e\) extensions.
They give exactly one representative per conjugate pair as \(\sigma\) runs through \(\Sigma\), since \(i\in K\).
Multiplication matrices on a fixed basis take the old rows to \(e\) copies.
A common integer \(D_1\) clears the new coefficients by applying this construction to a lattice basis of \(D^{-1}O'\).
The enlarged matrix has at most \(l e n\) rows on \(en\) copies of the original tuple, so (10) applies.
The cost of undoing the scaling is at most \(eb\log D_1\) per embedding by the range formula of [C347 v7 with R241](Yin_R_A0241_v1.md#intrinsic-complementary-determinants-on-the-time-chains).

Write \(b'\le b\) for the actual number of added rows.
The initial support contains the old initial support of trace \(er\), with excess at most \(eb'\).
Projection to the old output has dense image in the old range, so the range has codimension at most \(eb'\) inside that range plus the last block.
The right change of metric leaves the closed range unchanged and the two terms use \(D_\sigma\) on the range and \(D_\sigma^{-*}\) on the initial support.
For nested projections the change on the quotient and its inverse are bounded by \(M_\sigma\) by the distance formula for quotient norms.
The triangular argument of [C675 with R626](Yin_R_A0626_v1.md#subspaces-and-logarithms) applies here to arbitrary von Neumann projections since all diagonal identifications are bounded with bounded inverses.
Polar identification on each summand reduces the calculation to bounded triangular multiplication in a corner.
No rationality of the projections or height hypothesis beyond (10) enters this argument.
The two comparison terms give \((r+b')\log|\det D_\sigma|\) and \(-r\log|\det D_\sigma|\), so the residual and the two codimension errors are each bounded in modulus by \(eb\log M_\sigma\).
This gives (12) also for zero old rank, no new rows and restrictions with kernel.
All logarithms are finite by (10), boundedness and the metric formulas on the supports.
Division by \(e\) gives (11) with \(C_*=\sum_{\sigma\in\Sigma}(\log D_1+3\log M_\sigma)\).
The coefficient of \(n\) remains \(C_Y\).

For (13), the transported coefficient systems are related by unitary permutations with phases.
By [C352 with R242](Yin_R_A0242_v1.md#regular-ranks-across-number-field-embeddings) the order lattice is full, since any order basis differs from a power basis by an invertible rational matrix.
The adapted unitary coordinates preserve real volume.
At each active embedding the logarithmic volume gain before polynomial factors is at least \(2(\eta-3\eta/4)amN\).
The \(O(N\log(2N))\) losses at this fixed level and the \(O(N)\) logarithm of the covolume are negligible.
In a lattice difference the enlarged directions contribute at most \(e^{-3\eta am/4}/(4N^{3/2})\) to the tested norm.
The other directions contribute at most that quantity times \(\exp(o(m))\).
The coefficient \(1\)-norm costs at most \(\sqrt N\) times the Euclidean norm, yielding both bounds for all sufficiently large \(m\).
Distinct components remain distinct at each embedding, so adding their lifts preserves the separate prescriptions.
The conclusion allows the threshold to depend on the fixed data.

### Source coverage and limits

I checked the cited upstream arguments against the relationships and versioned bindings in the independent findings linked above.
I reproduced the candidate hashes for C476, C595, C675, C676, C711, C712 and C715 by restoring the initial selections and omitting later decisions with LF endings, also restoring the earlier C399 locator outside the argument used from C711.
For C710 I compared the actual height, localization and field passages with R661 and [the clarification recorded in R662](Yin_R_A0662_v1.md#source-coverage).
For [C712 with R663](Yin_R_A0663_v1.md#finding) the model for (10) is its finite relaxed height estimate (3), including the converging kernel dimensions in the upper semicontinuity argument.
Its lattice estimate uses one active embedding, so I checked the extension to several directly above.
I reused earlier findings only for the applicable unchanged mathematics.

I checked the following source statements and their applicability without a full review of the external proofs.

* [Hungerford, Algebra, II.2.1, p. 76](../../literature/pdf/Hun74.pdf#page=102) gives the finite torsion and free quotient for the finitely generated abelian groups used here.
  [Donadze and García-Martínez, arXiv v2, §1, p. 1](../../literature/pdf/DG21--arxiv-v2.pdf#page=1) recall Schur's finiteness theorem for the derived group under a finite central quotient.
  This is attribution only, since the exponent calculation is given locally.
* [Hungerford, IX.1.10, p. 419](../../literature/pdf/Hun74.pdf#page=445), [IX.5.7, p. 453](../../literature/pdf/Hun74.pdf#page=479) and [IX.5.8, p. 454](../../literature/pdf/Hun74.pdf#page=480) identify Schur's lemma, the matrix algebra decomposition over an algebraically closed field and Maschke's theorem with the regular trace calculation.
  The proof computes the multiplicities and idempotent coefficients directly over \(\mathbb C\).
* [Hungerford, V.3.8 and the remark following Definition V.3.10, pp. 260–261](../../literature/pdf/Hun74.pdf#page=286) cover extension to the corresponding splitting fields and separability in characteristic zero.
  [V.6.15(i), pp. 287–288](../../literature/pdf/Hun74.pdf#page=313) applies to each finite separable extension used for a power basis.
* [Anantharaman and Popa, author draft, Example 1.3.8, p. 9](../../literature/pdf/AP18.pdf#page=15) gives the Fourier model with Haar probability.
  [Theorem 7.2.8 and Example 7.2.9, pp. 105–106](../../literature/pdf/AP18.pdf#page=111) cover the affiliated operations and measurable model.
  [Definition 9.1.1, Theorem 9.1.2 and Remark 9.1.3, pp. 139–140](../../literature/pdf/AP18.pdf#page=145) identify the tracial expectation by its pairings.
* [Vaughan, The Geometry of Numbers, Theorem 3.8, p. 4](../../literature/pdf/VauND.pdf#page=4) is Blichfeldt's principle for a measurable set of volume strictly exceeding the lattice covolume, as required for the product of disks.

I accepted [JZ19, §§3–4](../literature/JZ19/Yin_U001.md#regular-closure-definitions) for relative inverses and matrix regularity, [the finite-tracial adaptation of FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) for bounded multiplicativity and [HS07, Proposition 2.24](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) for bounded triangular corners at their inspected scopes.
The corner masses restore the unnormalized trace, and zero corners contribute zero.
I found no remaining substantive attribution gap at these uses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0718_v1.md#decision-initial) | Fixed proposal and inputs at the specified Git blob. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0718_v1.md#statement-at-one-level) | All four assertions, level hypotheses, trace conventions, commutation and uniformity. |
| [Finding](#finding) | [Quotients](../../claims/Yin_C_A0718_v1.md#the-finite-quotient-and-the-abelian-quotient) | Complete proof through (3) including the group assertions and character action. |
| [Finding](#finding) | [Spectrum](../../claims/Yin_C_A0718_v1.md#the-joint-spectrum-and-the-trace-weights) | All of (4), saturation, extension, the weighted algebra (1) and individual frequencies. |
| [Finding](#finding) | [Arithmetic](../../claims/Yin_C_A0718_v1.md#uniform-denominators-and-coefficient-conjugation) | Orbit bases, full proof of (5), coefficient conjugation and change of representatives. |
| [Finding](#finding) | [Dimensions](../../claims/Yin_C_A0718_v1.md#size-of-the-invariant-spaces) | Complete argument for (6), margins, translations, detection and compact filters. |
| [Finding](#finding) | [Trace](../../claims/Yin_C_A0718_v1.md#testing-traces-by-one-variable) | Entire proof of (7), (8) and (2) including all embeddings, specialization and rank limits. |
| [Finding](#finding) | [Matrices](../../claims/Yin_C_A0718_v1.md#matrices-at-all-embeddings) | Descent, (9) with commutation, restricted logarithms, (10) as hypothesis, (11)–(13) and all uniformity claims. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_A0718_v1.md#scope) | Finite level and limits of each assertion. |
| [Finding](#finding) | [C412](../../claims/Yin_C_A0412_v1.md#the-fourier-support-of-a-central-projection) | Determinant on the central coset basis and finite generation. |
| [Finding](#finding) | [C595](../../claims/Yin_C_A0595_v1.md#a-rational-idempotent-over-a-finite-p-group) | Regular trace computation only. |
| [Finding](#finding) | [C715](../../claims/Yin_C_A0715_v1.md#finite-sets-of-invariant-frequencies) | Invariant margins and projection diagonal before translations. |
| [Finding](#finding) | [C710](../../claims/Yin_C_A0710_v1.md#statement) | Single-group hypothesis and conventions. |
| [Finding](#finding) | [C710 lower bound](../../claims/Yin_C_A0710_v1.md#a-lower-bound-independent-of-the-coefficient-frequencies) | Equation (3) for general tests on finite coordinate images. |
| [Finding](#finding) | [C710 filters](../../claims/Yin_C_A0710_v1.md#localization-on-compact-sets) | Nonnegative filters and the ratio of their bounds. |
| [Finding](#finding) | [C710 fields](../../claims/Yin_C_A0710_v1.md#changing-the-coefficient-field) | Splitting field extension for coefficient descent. |
| [Finding](#finding) | [C711](../../claims/Yin_C_A0711_v1.md#weighted-polynomials-at-the-embeddings) | Circle bounds, degree, conjugate choices and order. |
| [Finding](#finding) | [C711 restricted estimates](../../claims/Yin_C_A0711_v1.md#a-subspace-given-over-a-number-field) | Restriction of scalars, positive singular cuts and integration. |
| [Finding](#finding) | [C711 limits](../../claims/Yin_C_A0711_v1.md#passing-to-complex-coefficients-and-to-rank-limits) | Simultaneous rank inequality (11), nullity formula (12) and both support limits. |
| [Finding](#finding) | [C676](../../claims/Yin_C_A0676_v1.md#statement) | Part 2 for rational coordinate images under the single-group bound. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#operations-and-limits) | Projection approximation by left supports. |
| [Finding](#finding) | [C476](../../claims/Yin_C_A0476_v1.md#statement) | Part 2 on ordinary matrices with complex coefficients. |
| [Finding](#finding) | [C158 v2](../../claims/Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) | Relative inverse graphs and left supports of selected coordinates. |
| [Finding](#finding) | [C347 v7](../../claims/Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric) | Left and right metric formulas and denominator scaling. |
| [Finding](#finding) | [C675](../../claims/Yin_C_A0675_v1.md#maps-between-subspaces) | Polar identifications and triangular argument for bounded isomorphisms. |
| [Finding](#finding) | [C712](../../claims/Yin_C_A0712_v1.md#the-determinant-inequality-on-the-closure) | Finite relaxed height as a sufficient condition for (10). |
| [Finding](#finding) | [C712 disks](../../claims/Yin_C_A0712_v1.md#polynomials-with-controlled-coefficients) | Equations (6)–(7) for one active embedding. |
| [Finding](#finding) | [C352](../../claims/Yin_C_A0352_v1.md#varying-the-archimedean-sizes) | Order lattice at conjugate pairs and its volume argument. |
| [Finding](#finding) | [A0007 v4](../../tasks/Yin_T_A0007_v4.md#contract) | Conventions and conditional scope only. |
| [Finding](#finding) | [A0005 v1](../../tasks/Yin_T_A0005_v1.md#contract) | Rank normalization and distinction from the full denominator assertion. |
| [Finding](#finding) | [Hungerford on abelian groups](../../literature/pdf/Hun74.pdf#page=102) | Theorem II.2.1. |
| [Finding](#finding) | [Schur's theorem](../../literature/pdf/DG21--arxiv-v2.pdf#page=1) | Introductory statement for attribution only. |
| [Finding](#finding) | [Schur's lemma](../../literature/pdf/Hun74.pdf#page=445) | Lemma IX.1.10 for finite complex representations. |
| [Finding](#finding) | [Semisimplicity](../../literature/pdf/Hun74.pdf#page=479) | Theorem IX.5.7 and the complex decomposition. |
| [Finding](#finding) | [Maschke and the trace](../../literature/pdf/Hun74.pdf#page=480) | Proposition IX.5.8 and the regular trace. |
| [Finding](#finding) | [Splitting fields](../../literature/pdf/Hun74.pdf#page=286) | V.3.8 and the separability remark on the next page. |
| [Finding](#finding) | [Primitive elements](../../literature/pdf/Hun74.pdf#page=313) | Proposition V.6.15(i) for finite separable extensions. |
| [Finding](#finding) | [Fourier model](../../literature/pdf/AP18.pdf#page=15) | Example 1.3.8 including Haar normalization. |
| [Finding](#finding) | [Affiliated operations](../../literature/pdf/AP18.pdf#page=111) | Theorem 7.2.8 and Example 7.2.9. |
| [Finding](#finding) | [Expectations](../../literature/pdf/AP18.pdf#page=145) | Definition 9.1.1 and the characterization on the next page. |
| [Finding](#finding) | [Blichfeldt's principle](../../literature/pdf/VauND.pdf#page=4) | Theorem 3.8 on strict volume excess. |
