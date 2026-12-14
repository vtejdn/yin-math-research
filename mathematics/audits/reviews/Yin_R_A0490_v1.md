---
author: Yin
---

# Independent review of Haar measure on commuting projections without relative property (T)

## Finding

At 2026-12-14T02:38 UTC I completed the mathematical check for Yin of the [open C547 v1](../../claims/Yin_C_A0547_v1.md#decision-initial) of 2026-12-14T02:32 UTC.
The unfiltered Git blob was `897675d1ee7c48bf4c6a71b5705632964ce645a6`.
I worked in a separate agent context and took no part in proof development.
I received the locator, hash and review assignment, including notice of the open inputs, without development dialogue, proposer defenses or prior verdicts.
I formed my initial findings from the candidate, the questions, the mathematical inputs and the source passages before consulting the supporting project reviews.

The open inputs were [C544 v1](../../claims/Yin_C_A0544_v1.md#decision-initial), unfiltered Git blob `98bc15f9adfc921e06ebc7997821d0a31b5111bc`, and [C545 v1](../../claims/Yin_C_A0545_v1.md#decision-initial), unfiltered Git blob `e7db77868a296658cf8497f30da2d02e1adade8d`.
The remaining fixed project arguments were in the checkout at `09b188fb6bcf47df0ae62886940b0b723e3a18e6`.
I checked the required parts of both open inputs directly and subsequently compared them with [R487](Yin_R_A0487_v1.md#finding) and [R488](Yin_R_A0488_v1.md#finding).
Neither the centrality hypothesis in C544 nor a universal assertion for torsion-free groups in C545 is needed here.

**The argument establishes (1)–(4), the finitely generated witness implication and the root obstruction.**
The conclusions allow torsion in the ambient group.
They leave open the existence of an exceptional coefficient under relative property (T), the general fraction field equality, [complete deletion](../../tasks/Yin_T_A0003_v3.md#contract) and the [determinant bounds](../../tasks/Yin_T_A0006_v2.md#contract).
This finding concerns C547 alone.

### Conditioning on the cyclic action

For a countable group, failure of the finite test gives (5) with no nonzero \(h\)-fixed vector in each representation.
The real spans of the countably many orbit vectors are separable.
The Gaussian series converge in \(L^2\), and their joint laws are invariant under translation of labels because their real Gram matrices are unchanged.
Consequently
\[
  \|gW_n-W_n\|_2\le n\|\pi_n(g)\xi_n-\xi_n\|,
  \qquad
  \|h^j X_n-X_n\|_2^2=2\int(1-\Re z^j)\,d\mu_n(z).
\]
The factor two cancels the half in the Gaussian characteristic function.
Convexity gives the upper bound in (7) for either sign of \(b\).

At fixed \(n\), Cesàro averages of the cyclic unitary tend strongly to the fixed projection by telescoping on coboundaries and using their density in the orthogonal complement.
Thus the averaged correlation is the squared norm in (6) in the limit.
Geometric sums give Haar averaging on each closed cyclic subgroup, first for monomials and then uniformly approximated continuous functions.
Bounded convergence inside the \(\mu_n\) integral only requires this fixed-\(n\) calculation.
For each fixed \(Q\), the nonidentity roots of order at most \(Q\) are separated from \(1\), so their mass vanishes by (5), and \(\mu_n(\{1\})=0\).
The remaining subgroups put at most \(\epsilon+2/Q\) mass on the chosen arc, and the bound off that arc tends to zero for each fixed nonzero \(b\).
Letting \(Q\) increase and \(\epsilon\) decrease proves (6), including singular spectra and varying finite orders.

The constant Fourier mode remains unchanged.
Uniform approximation therefore gives conditional \(L^2\) convergence to the Haar mean for continuous functions and ordinary weak convergence by integration.
For an arc the squared \(L^2\) error of a continuous cutoff in \([0,1]\) is bounded by the mass of closed endpoint neighborhoods, whose limiting upper bound can be made arbitrarily small.
Conditional expectation contracts this error.
Disagreement under \(g\) outside these neighborhoods requires a displacement bounded below, whose probability vanishes by the first displayed estimate.
This proves both limits in (8).

### Rank control and the cyclic spectral cut

The finite-sum trace in C540 is faithful on the left von Neumann algebra because the commuting right action has a cyclic identity vector.
Its restriction to the group gives the regular trace and preserves rank by the support formula.
For a group letter, the commutator with \(D_n\) is the difference of the two event indicators times a unitary.
For the relative inverse \(Y=T^\dagger\) write \(L=TY\), \(R=YT\) and \(\partial T=D_nT-TD_n\) with the appropriate diagonal copies.
Then \(R(\partial Y)L=-Y(\partial T)Y\).
The other two possible blocks factor through the adjoints of \(RD_n(1-R)=-Y(\partial T)(1-R)\) and \((1-L)D_n L=(1-L)(\partial T)Y\).
The fourth block vanishes.
The rank cost is thus at most three times that of \(\partial T\), including singular affiliated intermediates.
Products, sums, adjoints and blocks preserve convergence by the product bound and subadditivity.
Each regular approximant has a finite expression, and replacing it by the rank limit adds at most twice the approximation error, uniformly in \(n\).
This gives (9).

The meet in (10) agrees with the ambient meet by strong convergence of the powers of a compression.
In coordinates \(h^j f_j\), left \(D_n\) acts by \(1_{D_n}(h^j x)\) and left \(h\) shifts \(j\), also for periodic point orbits since the group letter has infinite order.
The logarithmic weights have total mass tending to \(\int_0^1-\log t\,dt=1\).
On either half of the sum the monotone weights have maximum \((\log R)/(2R)\), so telescoping on bounded coboundaries gives the claimed error.
Density and the bounded weight sums give \(L^2\) convergence.
At each fixed \(n\), intersecting the conull set for a pointwise convergent subsequence over all translates permits the later choice of the nonzero index \(j_0(x)\).

Modulation preserves zeros and centers the band of length \(r\).
Its inverse Fourier integral is entire by domination on compact sets since the Fourier function is integrable on the arc.
The growth bound follows from \(|\theta|\le\pi r\).
In C544 (7), removal of the zeros inside a circle avoiding boundary zeros leaves a harmonic logarithm of the modulus.
The circle mean of each removed logarithmic factor is \(\log R\) and that of \(\pi r R|\sin\theta|\) is \(2rR\).
Limits from below include the integer radii with boundary zeros.
The prescribed zeros alone therefore give
\[
  2R(d_n(h^{j_0}x)+o(1))\le 2rR+O_x(1).
\]
Invariance gives \(d_n(x)\le r\) on every nonzero fiber under consideration.
The event is invariant, so its projection acts on every coordinate in the same way and dominates the meet by faithfulness of the trace representation.
This proves (10), whose right side tends to zero by the fixed gap \(\delta-r>0\).

For \(Q=P\wedge 1_S(h)\), the dimension lost under \(D_n\) is the trace of \(Q\wedge(1-D_n)\), bounded by \(k\) times (10).
Inside the range of \(P\), the kernel of \((1-P)D_nP\) splits orthogonally into the common ranges with \(D_n\) and \(1-D_n\) by decomposing each vector with \(D_n\).
The second summand is the kernel there of \(PD_nP\).
The first contributes its full dimension to the trace of this positive contraction.
Thus the excess of \(\operatorname{rk}(D_nP)\) over that trace is at most \(\operatorname{rk}((1-P)D_nP)\), bounded by the commutator rank.
The crossed-product trace pairs \(D_n\) with the identity coefficient of each diagonal entry of \(P\), giving (11) without division by \(k\).
First taking \(n\) to infinity and then decreasing \(\delta\) to \(r\) proves the arc bound.
Null and full arcs are immediate from the group spectral measure of \(h\), which is Haar by its moments.
For commuting \(P\), complementary arcs force equality and determine the finite trace measure on all measurable sets, equivalently (2).

### Arbitrary groups and abelian cuts

A relative test in a subgroup containing \(h\) works in the ambient group by restriction of representations.
It suffices for the arc bound that no finitely generated subgroup supply one.
Indeed matrix relative inversion is rank continuous by C417 (8), and taking supports of regular approximants gives projection approximants.
Their finite sets of labels together with \(h\) generate the required countable groups.
Right cosets preserve traces, spectral projections and affiliated operations under inclusion.
For two projections, intersecting the first meet with the kernel of the difference of the projections loses at most the rank of the difference and gives a subprojection of the second meet.
This proves passage to arbitrary cardinalities without imposing commutation on approximants.

For each finitely generated witness the closeness test of C540 applies even for a nonnormal cyclic subgroup.
In its contradiction argument, the displacement sequences form a square-summable cocycle at each group element.
The first \(m\) coordinates force supremum displacement at least \(\sqrt m/4\) on the subgroup by the minimum-norm point of the closed convex hull.
The Gaussian kernel representation then has coefficients tending to zero along a sequence in that subgroup of unbounded cocycle length, contradicting the relative test for small kernel parameter.
Two such tests in the group generated by the witnesses give commuting fixed projections whose product moves the tested vector by less than \(1/2\).
Inversion preserves the fixed space, and finite cyclic groups admit the averaging test.
For \(a^d\), projecting first loses less than \(1/4\), and averaging the projected vector loses at most \((d-1)/(8d)\) by telescoping the additional displacement under \(a\).
This gives a nonzero \(a\)-fixed vector and proves root closure.
It follows that \(A_0\) is trivial for the stated cyclic case.

For (3) the cases \(s_0=0,1\) follow from faithfulness and inclusion, respectively.
At an interior parameter the objective is supermodular by the projection dimension formula and continuous on monotone nets.
C417 gives attainment by decreasing tail joins of trials with summable losses and a largest maximizer by joining all maximizers.
Finite joins belong to the rank closure by taking supports, and increasing nets converge in rank by normality.
Since conjugation by \(A\) preserves the objective and trial set, the largest maximizer commutes with \(M_A\).
For \(a\notin A_0\) in \(A\), the strengthened arc result applies because \(a\) has infinite order and no witness.
Equation (2) kills each corresponding Fourier coefficient of the summed diagonal expectation.
This puts \(v\) in \(M_{A_0}\) by subgroup compression.
Pairing the positive \(v\) with \(\mathbb E_{A_0}(e)\le s_0\) proves the claimed upper bound and the zero competitor attains zero.
This also gives (1) for general measurable sets.
The same Fourier test on a scalar projection in the intersection places it in \(M_{A_0}\).

### The two enlargements

When \(A_0\) is trivial, a nonzero element of the commutative intersection has full support, since its support is a nonzero projection in that intersection.
Its actual relative inverse is consequently an inverse.
For the countable amalgam the folding map takes any finitely generated witness to a finitely generated witness for the same element, by pullback of representations.
Thus the field conclusion holds there as well.
Normal form gives infinitely many distinct translates of every word outside \(A\) by moving its finitely many copy indices to pairwise disjoint sets.
The permutation-invariant join of the copies of \(P\) therefore has entries over \(M_A\) by square summability.
For a matrix projection \(U\) there, the expectation of \((I-U)P_i(I-U)\) is \((I-U)\mathbb E_A(P)(I-U)\) for every copy.
Faithfulness gives the same upper bounds as for the support of the expectation.
Hence the join equals that support and has entries in one commutative field.
Similarity over that field preserves the diagonal sum, which is the dimension of the image of the idempotent and hence an integer.
Taking the group trace proves (4).

The triviality of \(A_0\) also makes \(A\) torsion-free, so the rationalization embeds it.
For \(v^r=a\) there, the order \(d\) modulo \(A\) divides \(r\).
In choosing the finite test in a putative finitely generated witness \(L\), one may and should include a finite generating set of \(L\).
This choice is implicit in the restriction argument and is available because enlarging the finite set preserves the test with the same tolerance.
Including \(a_1=v^d\) in \(G_1\) ensures \(A'_1\cap A=A_1\), since a power of \(v\) in \(A\) has exponent divisible by \(d\).
Thus reduced words of the smaller amalgam stay reduced.
The smaller amalgam contains all of \(L\), so its representations restrict to \(L\).
Containment of the elements of an arbitrary test alone would give no such restriction map.
The map on \(A'_1\) extends the given representation on \(A_1\) because the Borel root of the unitary for \(a_1\) commutes with \(A_1\) and satisfies the sole new power relation.
For \(|t|\le\pi\), \(|e^{it/d}-1|\le |e^{it}-1|\), including the possible cut at \(-1\).
Spectral calculus bounds the new displacement accordingly.
Taking the original displacements smaller than the test tolerance divided by one plus the largest word length controls every test word by telescoping, while \(b\) still has no nonzero fixed vector.
This excludes witnesses for every nonidentity \(b\in A\).
Each nonidentity element of \(A'\) has a nonidentity power in \(A\), so subgroup closure excludes witnesses in \(A'\) as well.
These arguments allow \(d=1\), \(r=1\) and \(a=1\).
Both \(x\) and \(v\) now lie in the same field by inclusion, so \(x/v\) is a complex root of unity.
The bounded unitary \(v\in U_A\) must then belong to \(M_A\), forcing its group label into \(A\).

### Source coverage

I found no unresolved substantive source input.
I checked the finite-test convention in Pop07 and the Gaussian half-space construction in the dated BHV08 draft.
The latter supplies context for the realization, while (6) is derived here without weak mixing.
I checked the stated DW13 normal form and vertex inclusions for injective edge maps and accept them for the two amalgams.
Each reduced word uses only finitely many factors.
I used the recorded JZ19 and AP18 checks for the regular and tracial foundations and the Den09 linear factor identity for comparison with the local Jensen calculation.
I did not re-audit the original proofs of these external results.
The sofic comparisons have the stated scopes in [R394](Yin_R_A0394_v1.md#haar-measure-on-commuting-projections) and [R396](Yin_R_A0396_v1.md#sofic-descent).
Neither comparison supplies a premise.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0547_v1.md#statement) | All of (1)–(4), the local witness, subgroup, projection and root assertions for arbitrary discrete groups. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0547_v1.md#argument) | Whole proof including (5)–(11), all limits, trace conventions, both enlargements and scope. |
| [Finding](#finding) | [C533](../../claims/Yin_C_A0533_v1.md#statement) | Finite-test definition of relative property (T). |
| [Finding](#finding) | [Pop07](../../literature/pdf/Pop07--arxiv-v8.pdf#page=32) | arXiv v8, Definition 4.1 (4.1.1), p. 32, including the fixed-vector quantifier. |
| [Finding](#finding) | [BHV08](../../literature/pdf/BHV08--draft-2007.pdf#page=289) | Draft of 23 February 2007, §6.3, pp. 283–284, Gaussian action and half-space comparison. |
| [Finding](#finding) | [C540](../../claims/Yin_C_A0540_v1.md#crossing-an-event-boundary) | Faithful tracial crossed product, rank bounds on regular expressions and actual relative inverses. |
| [Finding](#finding) | [C540 closeness](../../claims/Yin_C_A0540_v1.md#relative-property-and-projective-comparison) | Closeness to the fixed space for countable witness groups. |
| [Finding](#finding) | [C544](../../claims/Yin_C_A0544_v1.md#a-rotation-and-two-spectral-projections) | Entire-function interpolation and zero count in (7), with the general weighted limit checked in C547. |
| [Finding](#finding) | [C544 Gaussian realization](../../claims/Yin_C_A0544_v1.md#an-event-with-a-small-boundary) | Gaussian coordinates and translation of labels, adapted to the underlying real space. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | arXiv v1, §1, pp. 1–2, logarithmic mean of a linear factor. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#operations-and-limits) | Rank closure, matrix relative inversion, approximation by projections and arbitrary joins. |
| [Finding](#finding) | [C417 extrema](../../claims/Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice) | Largest maximizer for an arbitrary ambient projection and interior parameter. |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup inclusion, spectra, traces, supports and inverses. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Journal edition, §§3–4, pp. 476–481, matrix regularity, relative inversion and finite expressions. |
| [Finding](#finding) | [Tracial foundations](Yin_R_A0350_v1.md#source-completeness-and-limits) | AP18 author draft, Theorems 7.2.8 and 9.1.2 and Remark 9.1.3, general tracial affiliated operations and faithful expectations. |
| [Finding](#finding) | [C545](../../claims/Yin_C_A0545_v1.md#measurable-cuts) | Maximizer and Fourier argument, applied with the subgroup expectation bound in C547. |
| [Finding](#finding) | [C545 enlargements](../../claims/Yin_C_A0545_v1.md#the-expected-support-over-an-abelian-subgroup) | Support, idempotent trace and algebraic root arguments, with the witness exclusions proved in C547. |
| [Finding](#finding) | [C377 v4](../../claims/Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop) | Group normal form only. |
| [Finding](#finding) | [DW13](../../literature/pdf/DW13--arxiv-v3.pdf#page=23) | arXiv v3, Proposition 3.7, Corollary 3.9, Example 3.11 and Remark 3.13(ii), pp. 23–25, embeddings and reduced words. |
| [Finding](#finding) | [C452](../../claims/Yin_C_A0452_v1.md#statement) | Comparison with the commuting projection theorem under soficity. |
| [Finding](#finding) | [C454](../../claims/Yin_C_A0454_v1.md#statement) | Comparison with the fraction field equality for torsion-free abelian subgroups of sofic groups. |
