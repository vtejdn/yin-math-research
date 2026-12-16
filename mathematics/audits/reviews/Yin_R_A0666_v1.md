---
author: Yin
---

# Independent review of the filtration comparison at an abelian subgroup

## Finding

At 2026-12-16T00:33 UTC I completed the independent review for Yin of the [initial C715 v1](../../claims/Yin_C_A0715_v1.md#decision-initial) at Git blob `ac108a2e8a09380833fe260d564748d089ba70aa`.
I worked in a separate agent context and took no part in development or repair.
I received the fixed input and scope without development dialogue, drafts, defenses or prior verdicts.
I formed my initial findings from this Claim, the four specified contracts and the necessary mathematical arguments before consulting earlier independent findings and checking the source passages below.

**The proof establishes equality of the complex filtrations, all three assertions in (1) and the four equal rings in (2).**
The determinant hypothesis is the omitted-zero lower bound for all square integral matrices on \(G\), with the sum of the canonical traces.
Neither group needs to be countable, and \(A\) need not be normal.
The proof requires no bound on rank denominators or additional determinant hypothesis on a power or amalgam.
The subgroup \(A\) is torsion-free abelian.
The two torsion restrictions in C713 (2) must hold together on a cofinal collection of finite-index subgroups of \(A\).
Torsion-freeness of \(G\) suffices for both restrictions.
The proof gives (2) over \(\mathbb C\) and separately over every conjugation-stable subfield of \(\overline{\mathbb Q}\), including infinite algebraic extensions.
The filtration, expected support and tensor conclusions here use complex coefficients.

### The inputs on the relative commutant

I checked [C713 v1](../../claims/Yin_C_A0713_v1.md#statement) at blob `4642ee9f04b7e370300c9a29596cefa4d7876ad4` directly for (2)–(5), then compared these uses with [R664](Yin_R_A0664_v1.md#finding).
For \(H_D=C_G(D)\) the finite conjugacy argument of [C412 with R354](Yin_R_A0354_v1.md#fourier-coefficients-and-the-finite-index-conclusion) makes \(C_D=\Delta(H_D)\) abelian under the first torsion restriction.
If \(c\in C_D\) has a positive power in \(A\cap C_D\), then a further power lies in \(D\) and uniqueness of roots in \(C_D\) makes \(c\) central.
This is where the second restriction excludes torsion in the abelian sum identifying the two copies of \(A\cap C_D\).
Orbit sums there are relabeled as central conjugacy sums times elements of \(A\), preserving products, adjoints and integral coefficients.
The individual labels need not commute.
For \(E\le D\) the overlap \((C_E\cap H_D)A\) uses the same addition and action because \(C_E\cap H_D\subseteq C_D\).
Each nonzero central coefficient persists with the same value throughout the increasing orbits, whose union is finite by square summability.
This gives the finite invariant levels needed below without assuming the global action has finite image.

Each character in a nonidentity orbit has Haar law by torsion-freeness.
The product of the polynomials of [C711 (3) with R662](Yin_R_A0662_v1.md#weighted-polynomials-and-the-determinant-estimate) is invariant and injective.
In C711 (11)–(12) each algebraic orbit test occurs only in a subtracted nullity, so the error bound passes to the supremum and then to rank limits.
Commutation with \(A\) makes the displacement zero for central tests.
Thus C713 (4) applies on \(G\) itself, and a scalar projection in the intersection has trace equal to its square.
Every nonzero member of the intersection therefore has full support.
Its inverse belongs to the same intersection by [C417 and R359](Yin_R_A0359_v1.md#rank-limits-and-extrema), since full support passes from the complex intersection and the smaller ring is closed under relative inversion.

### Invariant polynomials and the two cases of (5)

The image \(I\) acts faithfully on the chosen finite-rank lattice \(\Lambda\).
In rank \(r>0\) the intersections of transformed boxes contain a box of radius \(c t^2\) for some \(c>0\) at that fixed level.
The removed strips have size \(O(t^{2r-1})\) and bounded translates change only \(O(t^{2r-2})\) points.
For every \(O(t)\) multiplier it suffices to bound the coordinates after every inverse basis change in \(I\) when choosing the margin.
In rank zero the image is trivial and both sets are singletons.

Averaging on the full monomial basis gives the kernel diagonal in (3).
For \(g\ne1\) choose a nonzero \(ga-a\).
By [the Fourier argument of C552 checked in R495](Yin_R_A0495_v1.md#reduction-and-prescribed-characters), \(x(ga-a)=1\) only on a null set.
Translating the sum by such an \(a\) shows that the normalized contribution for \(g\) tends to zero almost everywhere.
The diagonal divided by \(|F_t|\) is bounded by one and tends to \(1/|I|\), giving both asymptotics by integration.
The same reasoning applies to the inner box.
There is no need to intersect exceptional sets over varying levels.

Invariant polynomial density gives simultaneous approximations to the events before fixing the finite level.
Any wrong assignment after thresholding and removal of overlaps requires at least one error of modulus at least \(1/2\).
Inner and outer approximation on the compact metric quotient permits the stated disjoint neighborhoods.
Averaging the nonnegative filters of [C710 with R661](Yin_R_A0661_v1.md#volume-and-localization) preserves all three bounds because the lifted sets are invariant.
In the orthonormal basis the trace of the restriction form is \((h+1)\int_{K_j}K'_t\,d\mu\), where \(K'_t\) is the inner kernel diagonal.
Thus its trace divided by the dimension tends to \(b_j\), independently of \(h\).
For a positive contraction of dimension \(D\) and trace at least \(b_jD/2\), the dimension above or at \(b_j/4\) is at least \(b_jD/4\).
The filter on this space is injective by the lower bound in (4).
The ratio of the two filter bounds is \(1/3\), and \(|y|^b\le(1+|y|^2)^{h/2}\) for \(0\le b\le h\).
The unweighted estimate on the closed disk follows directly from \(|y|^b\le1\).

The two bounded transforms of \(f\in E_k(G)\cap U_Z\) stay in the intersection and their quotient recovers \(f\).
Nonzero Laurent polynomials have full support by the finite torus restriction and successive one-variable root bounds, so their invariant fractions already lie in the actual division closure.
For the transcendental test the reversed inverse through degree \(h=t-m\) has coefficient sum at most \(\binom{t}{m}\) for \(|c_j|\le1\), also when \(c_j=0\).
The losses \(2^{3t}3^{-\lceil10at\rceil}\) off the neighborhood and \(2^{2t}e^{-20a\lfloor t/2\rfloor}\) on the matching event are exponentially smaller than \(e^{-3at}\) for \(a\ge1\).
The finitely many discarded tails have total norm at most \(\sqrt{\#\{j\}}e^{-3at}(\sum_j\|u_j\|_2^2)^{1/2}\).
The restrictions are orthogonal, so the sum map is injective for large \(t\).
Its dimension fraction is bounded below asymptotically by \(3/32\), allowing \(1/32\).

For the algebraic test the leading coefficient and discriminant have full support after clearing denominators in the separable minimal equation.
The countable neighborhoods can be taken about coefficient tuples with a specified simple root, using the countable base in that finite-dimensional space.
On one matching invariant event of measure \(b>0\), the fixed contour and geometric expansion in [C710 (11)](../../claims/Yin_C_A0710_v1.md#an-algebraic-function) yield (6).
A truncation of length \(c t\) has error \(O(2^{-ct})\) there and at most exponential growth on all tuples attained by the bounded coefficients.
The integrated truncation is polynomial in the coefficient functions, preserving invariance and giving degree \(O(t)\) in a fixed basis.
The coefficient of \(Y\) prevents a loss of norm and \(3^{-\lceil(C_0+5)t\rceil}(1+e^{C_0t})\) absorbs all polynomial losses.
The dimension fraction is asymptotically at least \(b/16\), allowing \(b/32\).
This event and \(b\) are chosen before the accuracy of the exceptional set is prescribed.
In both tests the weight covers the symmetric differences, the open excess and all omitted null compact sets with their errors.
Passing to coefficients in unnormalized orbit sums costs at most \(\sqrt{|I|}\) in the upper bound.
The level, \(I\), and the list of filters are fixed before the limit, so this cost and the polynomial factors do not affect (5).

### One graph and the determinant comparison

For bounded \(f\in E_k(G)\cap U_Z\) the graph projection is over \(E_k(G)\) as the left support of \((1,f)^{\mathsf T}\), and commutes with the diagonal \(A\).
With \(\lambda=\eta/2\) and \(0<\epsilon<\lambda/100\) fixed, [C712 (3)–(5) with R663](Yin_R_A0663_v1.md#invariant-approximation) applies in size two.
The relaxed height has a largest minimizer after adding the distance penalty, by submodularity, monotone rank convergence and lower semicontinuity.
Simultaneous translations by \(A\) fix it.
For fixed test matrix and number of copies the bounded restrictions converge in rank in the height approximation.
The truncated logarithm with its value at zero subtracted on the kernel is continuous along this sequence because ranks converge.
Taking the infimum of these upper bounds preserves the uniform lower bound from [C676 and R627](Yin_R_A0627_v1.md#finding) after restriction of scalars.
Thus (8) costs \(C_Y d\) for the fixed tuple, without dependence on the eventual test coefficients or frequencies.

The four kernel complements in (7) each have trace less than \(\epsilon\) by coordinate compression.
Their join has trace at most \(4\epsilon\).
The common kernel \(q\) belongs to \(J\), hence commutes with every graph entry in \(Z\).
Taking adjoints gives the other side of (7), so the same \(q\) reduces all copies and every orbit coefficient.

Only now is \(a\) chosen in the transcendental test, followed by the level and the exceptional set with \(\mu(E)<\lambda/48\).
In the disk argument the order lattice is full in real dimension \(2|\Sigma|N\) by [C352 and R242](Yin_R_A0242_v1.md#regular-ranks-across-number-field-embeddings).
The change of orthonormal basis at the given embedding preserves volume.
Since \(\log N=o(t)\), the gain \(2N(\eta-\lambda)at\) exceeds the losses from \(8|I|N\) in each complex coordinate and the fixed covolume to the power \(N\).
For a difference of two points, the enlarged directions contribute at most \(e^{-\lambda at}/(4|I|\sqrt N)\) by (5), and the other directions at most \(e^{-\lambda at}/4\) by the full evaluation bound.
The coefficient sums after relabeling are at most \(e^{(1-\lambda)at}/4\) and \(1/4\) at the given and other embeddings respectively.
Distinct orbits have disjoint labels, so the nonzero lattice vector gives a nonzero polynomial.

For \(d=1\) vanishing would put \(f\) in the fraction field, and for \(d=t\) it would contradict transcendence.
The field property makes \(P(f)\) nonzero almost everywhere.
On \(q\) the recurrence has pivots \(-1\) and residual coefficient \(P(f)\) at the first input, including the empty recurrence for \(d=1\).
The \(d\) isometric graph columns contribute exactly \((1+|f|^2)^{-d/2}\).
The kernel orthogonal to the graph contributes zero under the omitted-zero convention.
The remaining logarithm integrates against \(\nu(S)=\tau(q1_S)\) by first using bounded spectral functions and then truncating.
Since \(0\le\nu\le\mu\) on the invariant algebra and \(m_0\ge1-4\epsilon>0\), applying \(\log u\le u-1\) after division by the mean weighted square under \(\nu/m_0\) gives the asserted logarithmic estimate.
Removing the weight costs at most \(3at\mu(E)\).

On \(1-q\) the last row has image dimension at most \(4\epsilon\) regardless of \(d\).
The spectral space above \(2\) meets its kernel trivially because the other rows together have norm at most \(\sqrt2\).
This gives the loss \(4\epsilon at\) in addition to \(2d\log2\), with no penalty for zero singular values.
Each other embedding has norm bound two.
The saving satisfies
\[
  m_0\lambda-3\mu(E)-4\epsilon
   \ \ge\ \lambda-3\mu(E)-4(1+\lambda)\epsilon
   \ >\ \lambda/2 .
\]
This contradicts (8) for fixed \(d=1\), or for \(d=t\) with \(a\lambda/2>C_Y+2|\Sigma|\log2\).
The approximation is fixed before \(a\), so there is no circular dependence on a number field or its degree.

### Descent and transport

For \(K\subseteq k\), the rank of the row \((-P,Q)\) on each approximating graph is the drop in nullity on appending it to the graph equations on their selected coordinates.
The [finite equations in C516](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) use coefficients in \(K\), including those needed for adjoints.
C352 preserves the rank under every automorphism of \(k\) fixing \(K\).
Rank continuity of multiplication passes this equality to the limit for each automorphism.
On a fixed invariant lattice of finite rank the reduced pair of ordinary polynomials with monic denominator is unique after clearing negative exponents.
Every coefficient is therefore fixed and belongs to \(K\), also for infinite algebraic \(K\).
The zero function uses \(0,1\).
Multiplying the denominator by its other translates under the finite image produces an invariant nonzero denominator.
Multiplying the invariant fraction by that denominator gives the invariant numerator.

I checked [C714 v1](../../claims/Yin_C_A0714_v1.md#statement) at blob `c8486228280e488cdc047873ad08bb9f4b36cf9c` directly for (1)–(3), then compared these uses with [R665](Yin_R_A0665_v1.md#finding).
[C476 part 2 with R418](Yin_R_A0418_v1.md#finite-extensions-and-inverses) transports the ranks of the finite equations on \(G\), with conjugated constants already expanded.
The input and pair dimensions stay one and all pairwise rank distances are preserved.
The limit still commutes with every finite \(A\)-conjugacy sum and its adjoint, so its graph is central in the relative commutant.
Two transports agreeing on the first approximant differ by rank at most twice its error, strictly below one.
The field property from C713 forces agreement.

In C714 write \(s\) for the fixed primitive degree and \(r\) for the number of torus variables.
The product basis for the \(j\)-th larger field gives \(e_j\) copies of the original power basis.
Simultaneous evaluation in both graphs preserves intersection dimensions and only mixes identical limiting graphs over each embedding.
Thus the integrated graph distance is \(2s e_j\epsilon_j\) even without uniform condition numbers.
The successive coordinate images bound the sum of the \(e_j\) individual distances by this distance, leaving one block at distance at most \(2s\epsilon_j\).
For the additional variables, [C128 with R164](Yin_R_A0164_v1.md#rank-strata-at-fixed-support) applies also to the matrix with the fixed bounded projection as a coefficient.
A rational tuple can approximate the minima of both positively signed nullities at once by avoiding finitely many proper algebraic subsets.
The negatively signed nullity is bounded below by its minimum everywhere.
This removes the extra variables with arbitrarily small further loss and gives the rational rank closure on the fixed product.
Measurability uses countably many graph coefficients and labels, simple root choices, and convergence in trace \(2\)-norm of the graph projections.

The extra free abelian factor in C715 has rank \(r\) in this notation.
It is sofic by finite quotients, so [C559 with R503](Yin_R_A0503_v1.md#effective-determinant-and-rank-constraints) supplies the product determinant bound.
Cofinal product levels preserve both torsion restrictions and add a trivial action on the new coordinates.
Applying the result over \(\mathbb Q\) to the finitely many entries now suffices.
Each denominator has a nonzero coefficient polynomial in the torus variables for some fixed \(B\)-label.
Outside finitely many null sets the specializations are all nonzero and the scalar basis change gives the transported function as an invariant complex fraction.
This includes the one-point torus and primitive degree one.

The inverse embedding on the image of the countable coefficient field extends to the finitely many additional coefficients by independent values and algebraic roots.
Applied to the finite systems it restores each approximant.
The rank of the rational equation passes to the limit as above, and the denominator remains nonzero by injectivity and distinctness of the labels.
No field map on measurable functions or preservation of adjoints is assumed.
The reverse inclusion of (2) uses actual inverses of full-support denominators in each field.

### Filtrations and scope

The labels generate a locally virtually abelian group \(L\) since any finite list lies in some \(C_D A\) with \(C_D\) abelian of finite index.
Right cosets preserve the trace and full support of each denominator on restriction to \(L\).
Thus the complex fractions lie in \(D_{\mathbb C}(L)\subseteq E_{\mathbb C}(L)\).
For a subgroup input \(p\), invertibles \(c+b\) with \(b\in J\cap\mathbb CG\) and \(c>\|b\|\) preserve the trial lattice and intersection objective in both directions.
The largest optimizer is invariant under them and hence under \(b\) and \(b^*\).
Its entries commute with \(J\) and belong to \(J\) since \(M_A\subseteq J\).
Consequently it is already a trial over \(L\).
The maximum agrees there and over \(G\), including ties.
Amenability of \(L\) supplies agreement for \(A\le L\) by [C417 part 3 with R359](Yin_R_A0359_v1.md#amenable-actions-and-the-quotient-hierarchy).
Part 1 gives (1) at all finite sizes, with \(E_{\mathbb C}(A)=C_A\) by full support and rank discreteness.
In particular the tensor assertion uses the largest subgroup projection in the kernel of a row and balancing through that projection, so it concerns the algebraic tensor product.
[C454 with R396](Yin_R_A0396_v1.md#sofic-descent) is a comparison for amenable subgroups of sofic groups.

The argument does not give the rank lattices in A0001 or A0005, remove local commutation in A0003, or settle product permanence, the modular implications or the converse in A0008.
I made no Task completion assessment.

### Source coverage

I recovered the candidate hashes in R663, R495, R418 and R627 by restoring the initial selector and omitting the later decision with LF endings.
For C711 I also restored the former C399 link in the separate tree application, reproducing the R662 hash.
For C710 I compared the actual passages with R661 and [the clarification check in R662](Yin_R_A0662_v1.md#source-coverage).
For the other prior findings I used their exact version and section bindings only at the indicated scopes.
The additional determinant hypotheses in the complex and amalgam conclusions of C710 and C711 do not enter the steps used here.

I checked and accept the following primary passages at the indicated scope without a full review of the external proofs.

* [Vaughan, The Geometry of Numbers, Theorem 3.8, p. 4](../../literature/pdf/VauND.pdf#page=4) is Blichfeldt's principle for a measurable set of volume strictly larger than the covolume of a full lattice.
  The product of disks in (9) meets precisely this condition.
* [Hungerford, Algebra, III.6.14, p. 164](../../literature/pdf/Hun74.pdf#page=190) gives unique factorization over a field in finitely many variables.
  [Theorem V.3.8 and the remarks following V.3.10, pp. 260–261](../../literature/pdf/Hun74.pdf#page=286) give extension to corresponding splitting fields and separability in characteristic zero.
  Applied to all positive-degree polynomials over the two isomorphic simple extensions, this extends the map taking a coefficient to a different conjugate over \(K\).
* In the Anantharaman and Popa author draft, [Proposition 4.2.1, p. 61](../../literature/pdf/AP18.pdf#page=67) applies to every corner used at a finite level.
  [Lemma 7.2.7, Theorem 7.2.8 and Example 7.2.9, pp. 105–106](../../literature/pdf/AP18.pdf#page=111) cover the projection trace bound, affiliated operations and measurable multiplication model.
  [Definition 9.1.1, Theorem 9.1.2 and Remark 9.1.3, pp. 139–140](../../literature/pdf/AP18.pdf#page=145) give bimodularity, faithfulness and the trace Hilbert space description of the expectation.
  Normalizing each finite matrix trace by its size leaves this map unchanged.

I used [JZ19, §§3–4](../literature/JZ19/Yin_U001.md#regular-closure-definitions) for matrix regularity and relative inverses and [R495's Fourier sources](Yin_R_A0495_v1.md#source-coverage) for the Haar probability model without a countability restriction.
I reused [R649's checks](Yin_R_A0649_v1.md#source-coverage) of Tao09 Exercise 26 and DLM26 (1.10.9)–(1.10.10) for the Fejér kernels and the counting and weighted contour integrals.
Here the product kernels have unit mass and vanishing tails off a fixed neighborhood, and the positively oriented circles enclose a single simple root with no boundary zeros.
I found no remaining substantive source or attribution gap at these uses.
I did not assess priority.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0715_v1.md#decision-initial) | Fixed proposal and inputs at the specified blob. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0715_v1.md#statement) | All group and field quantifiers, torsion conditions, equality of filtrations, (1) and (2). |
| [Finding](#finding) | [Frequencies](../../claims/Yin_C_A0715_v1.md#finite-sets-of-invariant-frequencies) | Full argument for (3)–(4), including the compact sets, invariant filters and rank zero. |
| [Finding](#finding) | [Rationality](../../claims/Yin_C_A0715_v1.md#rationality-over-the-algebraic-numbers) | Full proof of (5)–(9), both degree choices, common compression, determinant estimates and order of choices. |
| [Finding](#finding) | [Fields](../../claims/Yin_C_A0715_v1.md#the-other-fields) | Algebraic subfields, fixed product, complex specialization, inverse embedding and all three closures. |
| [Finding](#finding) | [Filtrations](../../claims/Yin_C_A0715_v1.md#from-the-center-to-the-subgroup) | Restriction of denominators, use of C713 (5), C417 (3) and limits of the conclusions. |
| [Finding](#finding) | [C713](../../claims/Yin_C_A0713_v1.md#statement) | Conditions (2), relabeling, field and product conclusions and the optimizing projection in (3)–(5). |
| [Finding](#finding) | [C712](../../claims/Yin_C_A0712_v1.md#approximating-invariant-subspaces) | Finite relaxed height, simultaneous subgroup invariance and uniform bound (3) on repetitions. |
| [Finding](#finding) | [C712 polynomials](../../claims/Yin_C_A0712_v1.md#polynomials-with-controlled-coefficients) | Disk radii, coefficient norms and measure inequality in (7)–(8). |
| [Finding](#finding) | [C712 descent](../../claims/Yin_C_A0712_v1.md#a-measurable-line) | Rank approximation in the subfield argument. |
| [Finding](#finding) | [C714](../../claims/Yin_C_A0714_v1.md#statement) | Graph transport, dependence on one finitely generated field and fixed matrix over the rational rank closure on the product, (1)–(3). |
| [Finding](#finding) | [C710](../../claims/Yin_C_A0710_v1.md#statement) | Field restrictions and distinction from the stronger determinant assumptions there. |
| [Finding](#finding) | [C710 recurrence](../../claims/Yin_C_A0710_v1.md#a-lower-bound-independent-of-the-coefficient-frequencies) | Matrix on the normalized graph and pivot calculation. |
| [Finding](#finding) | [C710 filters](../../claims/Yin_C_A0710_v1.md#localization-on-compact-sets) | Finite torus localization and Fejér bounds. |
| [Finding](#finding) | [C710 rectangles](../../claims/Yin_C_A0710_v1.md#a-transcendental-function) | Reversal, truncation and summation over the fixed pieces. |
| [Finding](#finding) | [C710 branches](../../claims/Yin_C_A0710_v1.md#an-algebraic-function) | Contour formula and degree bounds in (11). |
| [Finding](#finding) | [C710 descent](../../claims/Yin_C_A0710_v1.md#changing-the-coefficient-field) | Normalization and extension of embeddings. |
| [Finding](#finding) | [C552](../../claims/Yin_C_A0552_v1.md#intersections-and-countable-groups) | Haar restriction, full support and intrinsic abelian field. |
| [Finding](#finding) | [C352](../../claims/Yin_C_A0352_v1.md#statement) | Invariance of all algebraic group-ring matrix ranks under the single-group bound. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#conclusions) | Parts 1 and 3, filtration comparison inside the amenable subgroup and the consequences (3). |
| [Finding](#finding) | [C417 operations](../../claims/Yin_C_A0417_v1.md#operations-and-limits) | Continuity, relative inverses, subgroup inclusions and projection lattices. |
| [Finding](#finding) | [C454](../../claims/Yin_C_A0454_v1.md#statement) | Comparison for sofic groups with arbitrary amenable subgroups only. |
| [Finding](#finding) | [C711](../../claims/Yin_C_A0711_v1.md#weighted-polynomials-at-the-embeddings) | The scalar weights used on whole orbits in C713. |
| [Finding](#finding) | [C711 specialization](../../claims/Yin_C_A0711_v1.md#simultaneous-upper-bounds-under-specialization) | Uniformity over the tested algebraic orbit sums. |
| [Finding](#finding) | [C559](../../claims/Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions) | Determinant bound after adjoining a finite-rank free abelian factor. |
| [Finding](#finding) | [C476](../../claims/Yin_C_A0476_v1.md#statement) | Part 2 on finite graph equations. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Finite equations over the specified conjugation-stable field. |
| [Finding](#finding) | [C128](../../claims/Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring) | Rank sublevels on affine space for the three nullities in C714. |
| [Finding](#finding) | [C412](../../claims/Yin_C_A0412_v1.md#the-fourier-support-of-a-central-projection) | Torsion of individual commutators in the finite conjugacy subgroup. |
| [Finding](#finding) | [C676](../../claims/Yin_C_A0676_v1.md#statement) | Integral height on the rationalized finite systems. |
| [Finding](#finding) | [Vaughan](../../literature/pdf/VauND.pdf#page=4) | Theorem 3.8 for the lattice difference. |
| [Finding](#finding) | [Hungerford on factorization](../../literature/pdf/Hun74.pdf#page=190) | Theorem III.6.14 for the reduced pair. |
| [Finding](#finding) | [Hungerford on fields](../../literature/pdf/Hun74.pdf#page=286) | Theorem V.3.8 and remarks after V.3.10 for extension and separability. |
| [Finding](#finding) | [Corner centers](../../literature/pdf/AP18.pdf#page=67) | Proposition 4.2.1. |
| [Finding](#finding) | [Affiliated operations](../../literature/pdf/AP18.pdf#page=111) | Lemma 7.2.7, Theorem 7.2.8 and Example 7.2.9. |
| [Finding](#finding) | [Expectations](../../literature/pdf/AP18.pdf#page=145) | Definition 9.1.1, Theorem 9.1.2 and Remark 9.1.3. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Positive definite involution, support projections and matrix regularity. |
| [Finding](#finding) | [A0008 v2](../../tasks/Yin_T_A0008_v2.md#contract) | Single-group determinant convention and limits of the implication. |
| [Finding](#finding) | [A0005 v1](../../tasks/Yin_T_A0005_v1.md#contract) | Bounded torsion and the separate rank lattice question. |
| [Finding](#finding) | [A0001 v1](../../tasks/Yin_T_A0001_v1.md#contract) | Torsion-free scope and the separate integrality question. |
| [Finding](#finding) | [A0003 v3](../../tasks/Yin_T_A0003_v3.md#contract) | Scope relative to deletion of the local test. |
