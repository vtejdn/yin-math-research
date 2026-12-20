---
author: Yin
---

# Alternating words for a diffuse abelian algebra and its commutant

## Finding

At 2026-12-20T19:15 UTC I found the full [statement](../../claims/Yin_C_A1011_v1.md#statement) of C1011 v1 supported by its [argument](../../claims/Yin_C_A1011_v1.md#argument).
This covers the equivalence with norms in the original trace, the singularity criterion for diffuse maximal abelian inclusions and the exact countable tests on each prescribed support in the stated products.
The conclusion concerns this benchmark only and leaves the [completion criteria of A0009](../../tasks/Yin_T_A0009_v1.md#completion-criteria) open.

I was the isolated reviewing agent for Yin and took no part in developing the proof.
I received the [initial revision of 20 December 2026](../../claims/Yin_C_A1011_v1.md#decision-initial), the specified checks, its mathematical inputs, the applicable rules and the Task for scope.
I checked the argument and its inputs before consulting the relevant parts of [R962](Yin_R_A0962_v1.md#finding) and [R964](Yin_R_A0964_v1.md#finding) on the two earlier arguments.
I checked those steps afresh at their present uses.
No previous finding on C1011, proposer discussion or author defense entered the review.

### Different units and removal of the diagonal

I checked [Pop14, second text, §1.5, p. 7](../../literature/pdf/Pop14--arxiv.pdf#page=38) in arXiv:1308.3982v3.
The enlarged ambient algebra is finite tracial, both enlarged subalgebras are unital and the finite span of the prescribed left and right factors is separable.
I accept the stated nonembedding criterion with the full unitary group at each corner.
I did not re-audit its cited proof.

In a putative embedding, cutting on a nonzero source summand preserves a nonzero partial isometry because its range projection commutes with the source corner and acts faithfully there.
On the extra summand the restricted exponentials are unitaries in that corner.
For the expectation onto the constant tensor factor, replacing the first copy of the intertwiner by a finite tensor sum costs at most its \(L^2\) error times the norm of the other copy.
The second replacement uses the fixed norm of the first approximation.
The remaining integrals are Fourier coefficients of integrable functions and tend to zero.
Conversely the expected initial projection is positive, nonzero and supported under the constant target unit, so multiplication by the image of the corner unitary preserves its positive \(L^2\) norm.
This excludes the extra summand.

On the constant source summand a nonzero slice exists by density of simple tensors.
Projection to a nonzero target component preserves the intertwining relation, as both actions are constant in the sliced coordinate.
For its polar part \(u\), the kernel of \(x\mapsto xuu^*\) is a central summand of the source corner.
On the complementary cut the relation \(xu=u\psi_j(x)\) gives both injectivity of the component and the required faithfulness.
A scalar target would make this nonzero corner one-dimensional, contradicting diffuseness.
The other target would give the forbidden embedding with the original units.
Thus the criterion applies at \(q\otimes I\), where all the chosen unitaries are constant tensors.
The target component on \(fxuyf\) is exactly the corner expectation, and any change to the normalized corner \(L^2\) norm is by a fixed factor.
The source and target units \(e,f\) need no orthogonality.
A zero target gives zero tests.

The finite block compressions are decreasing orthogonal projections under refinement in \(L^2\).
Their limit on a bounded input is bounded by weak-star compactness, commutes with every projection of \(A\) and preserves all pairings against \(D\).
Consequently it is \(E_D\).
Replacing \(X\) by \(X'=X-T_{\mathcal P}(X)\) in (4) costs at most \(3\|X\|\|T_{\mathcal P}(X)\|_2\), uniformly on contractions.
After this replacement the summand for \(p\) lies in the opposite corner because \(pX'p=0\).
The restricted expectation there agrees with \(E_D\) by bimodularity.
The finitely many errors can therefore be chosen after fixing the partition and summed.
Conversely disjoint central cuts give \(E_D(w)=E_D(w^*)=0\) for the intertwiner of a forbidden embedding.
Right multiplication by \(\psi(hu)\) preserves the trace norm of \(E_D(w^*w)\), supported under \(d\).
The pair \(w^*,w\) thus violates condition 2 uniformly.

### Simultaneous powers and extension

For positive images \(a,b\) of partition pieces, \(\tau(ab)=\tau(b^{1/2}ab^{1/2})\ge0\), even in nonabelian \(D\).
For a refinement on which the unitary is constant, the total absolute contribution of the off-diagonal terms within the old pieces is bounded by \(F_X(\mathcal P)-F_X(\mathcal R)\).
This gives (5) by spectral approximation.
Since \(Xp\) is centered and \(pwp=pw\), (4) applies simultaneously to all summands on the left of (5).
It follows that \(2m\le F_X(\mathcal P)\) for every partition and hence \(m=0\).

Polarization with weights \(\mathrm i^j/4\) on the four inputs \(X+\mathrm i^j Z\) gives the cross term \(E_D(XpZ^*)\).
The four diagonal sums retain their bounds under common refinement.
Diffuseness permits arbitrarily small pieces, with a finite partition obtained by grouping the countable tail.
The scalar sum of squares is bounded by \(\|y\|^2\tau(q)\max_p\tau(p)\).
For every nonzero power, positive or negative, distinct phases raised to that power are orthogonal in the probability space.
Summing the mean squares over the finite list yields one simultaneous choice without requiring independence between powers.
The \(L^2\) bound implies the \(L^1\) bound in the original state.
If one factor is centered, bimodularity kills the contribution of the other factor's expectation.

After scaling the finite lists to contractions, removing an identity endpoint costs at most a contraction by bimodularity.
If all powers disappear, the remaining coefficient is centered, except for the explicitly excluded word.
The bounds on the partial isometries are closed along increasing chains since the squared \(L^2\) distance is the trace increment and all products have fixed finite length.
Powers split over orthogonal increments for either sign of the exponent.

With two new positions the intervening product \(Z\) gives a bound \(\|qZq\|_1\) by contractivity.
Summing over the partition gives exactly the block diagonal trace norm.
Its limit is \(\|pE_D(Z)\|_1\), controlled by the shorter word or zero for a single centered coefficient.
For one new position the costs \(\|E_D(L)q\|_1\) sum to \(\|E_D(L)p\|_1\) by centrality.
After division by the respective \(\eta_{l-1}\), the total bound \(2N\) and \(\tau(p)\ge\delta\) give a common nonzero \(q\) with cost at most \(2N\tau(q)/\delta\).
The centered residuals and scalar tests can now be made smaller than \(\eta_0\tau(q)\) at once.
There are fewer than \(2^n\) new terms per word and the scalar pairings add before taking absolute values.
The chosen \(K\) therefore gives a strict extension.
The remaining support has trace below \(\delta\).
Filling it changes each power by the same remaining projection, costing at most \(n\delta\) for a word and \(\delta\) for a scalar test.
Rescaling costs at most the common scaling factor to the power \(n+1\) when that factor is at least one.
The construction also covers \(n=1\) and empty test lists.
The first power at full support gives condition 2.

### Maximal abelian inclusions

A normalizer outside \(A\) moves a projection, and the difference cut \(e(I-v^*ev)\) is nonzero since the commuting projections have equal trace.
Its image is under \(I-e\), with the intertwiner oriented as \(qv^*\).
In the reverse direction maximal abelianness puts \(ww^*\) in \(hA\), so faithfulness forces \(ww^*=h\).
Conjugation identifies \(rBr\) with a subalgebra of \(hA\), making \(r\) an abelian projection in \(B\).

I checked and accept [AP18, Proposition 5.5.2, p. 77](../../literature/pdf/AP18.pdf#page=83) in the undated author draft, including the comparison argument there, without rechecking the underlying central comparison theory.
The support of \(E_{Z(B)}(r)\) is the central support of \(r\) by faithfulness.
Thus on every nonzero central cut \(z'\le z\) used in the proof, \(rz'\) is abelian with full central support \(z'\) there.
Comparison gives the lower bound \(\alpha\tau(z')\) for each family member.
The family sizes are bounded by \(1/\alpha\) even as \(z'\) varies.
Cutting all members to a nonzero overlap preserves that common support on the overlap, so a split with overlapping supports would increase the maximal size.
Hence every subprojection of \(b\) in \(A\) is a central cut of \(b\).
It follows that \(bA=Z(B)b\) and maximal abelianness forces \(bBb=bA\).
The proposition now gives \(b\sim rz'\) in \(B\).
For \(v=wt\), the relation \(v^*xv=\psi(x)b\) uses \(t\in B\).
The image of \(h'A\) is maximal abelian in \(bMb\) and contained in \(bA\), hence equal to it.
The two disjoint corners can therefore be interchanged by the displayed unitary.

### Countable tests and source comparison

I accept the quotient and tracial von Neumann algebra assertion of [AP18, §5.4 and Proposition 5.4.1, pp. 75–76](../../literature/pdf/AP18.pdf#page=81) at statement level.
The product commutant formula also appears in [Pop14, §1.6](../../literature/pdf/Pop14--arxiv.pdf#page=39).
As in [the bounded averaging step of C976](../../claims/Yin_C_A0976_v1.md#variation-in-the-original-factor), the minimum norm point in the closed convex hull of each conjugacy orbit is bounded by weak-star compactness.
It is the commutant expectation by invariance and trace pairing.
Choosing near-maximizers of the commutator norms coordinatewise therefore proves the reverse inclusion for the product commutant, with no factor assumption.
Coordinate expectations descend by \(L^2\) contraction and preserve the defining pairings.
The cut at \(1/2\) lifts \(f\) by the stated scalar inequality, including the endpoint one.
Subtracting the coordinate expectations preserves each centered class.
Every fixed word eventually occurs in the coordinate tests, and \(\|a\|_2^2\le\|a\|\|a\|_1\) applies with a uniform bound for that word.
Zero support coordinates cause no error.

I checked the rendered [Pop14b preprint](../../literature/pdf/Pop14b--arxiv-v3.pdf#page=1), arXiv:1303.1424v3, including the trace, independence and singularity conventions on pp. 11, 20 and 29.
For singular maximal abelian inclusions the one-occurrence estimates overlap [Lemma 4.6, p. 33](../../literature/pdf/Pop14b--arxiv-v3.pdf#page=33) in the diffuse case.
C1011 proves its estimates locally.
At \(f=I\) adjoining \(I\) to the scalar list makes \(u\) Haar.
The circle Fourier basis gives the centered \(L^2\) density, and separate continuity with the other entries fixed and bounded gives all the desired products and scalar pairings.
In [Theorem 4.1(a), p. 30](../../literature/pdf/Pop14b--arxiv-v3.pdf#page=30) the final \(x_k\) belongs to \(X\) even if \(x_0=I\).
This gives the displayed conclusion for diffuse singular coordinates.

[Notation 4.4 and Lemma 4.5, p. 31](../../literature/pdf/Pop14b--arxiv-v3.pdf#page=31) allow \(k=1\), both endpoints \(I\) and exponent one.
The conditional norm is then \(\tau(vv^*)>\tau(f)/2\), impossible for small tolerance.
Both outside products in [the estimate following (9), p. 36](../../literature/pdf/Pop14b--arxiv-v3.pdf#page=36) are identities in this case.
The same choice in [Lemma 4.7, p. 37](../../literature/pdf/Pop14b--arxiv-v3.pdf#page=37) has norm at least \(\tau(f)/2>0\).
For a unitary on all of \(f\) the norm equals \(\tau(f)\) for every nonzero power.
These literal failures do not enter the proof of C1011.

I found the named inputs adequately identified at the uses checked above.
The comparison covers the specified preprint passages and the stated diffuse class only.
I did not audit the rest of the source proofs, the journal versions or any priority claim.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1011 v1 statement](../../claims/Yin_C_A1011_v1.md#statement) | All three equivalent conditions, singularity in the maximal abelian case, exact countable tests in the specified products and the single power exception. |
| [Finding](#finding) | [C1011 v1 argument](../../claims/Yin_C_A1011_v1.md#argument) | Whole argument, including unequal units, (3)–(6), support extension, conversion to a normalizer, the quotient and the comparison with Theorem 4.1(a). |
| [Finding](#finding) | [Pop14, U001](../literature/Pop14/Yin_U001.md#local-inputs-for-relative-independence) | Unital Theorem 1.5 and corner intertwiner conditions in the second arXiv v3 text. |
| [Finding](#finding) | [C1004 v1, corner argument](../../claims/Yin_C_A1004_v1.md#corners-and-the-simultaneous-single-occurrence) | Polar part and faithful central cut after taking one target component. |
| [Finding](#finding) | [C1004 v1, chains](../../claims/Yin_C_A1004_v1.md#gaining-a-fixed-fraction) | Upper bounds for increasing chains of supported partial isometries. |
| [Finding](#finding) | [AP18, projections](../literature/AP18/readme.md#corners-and-projections-in-finite-algebras) | Proposition 5.5.2 in the finite relative commutant B. |
| [Finding](#finding) | [C1006 v1, product argument](../../claims/Yin_C_A1006_v1.md#diagonal-selection-and-the-two-classes) | Bounded averaging for the product commutant and coordinate expectations. |
| [Finding](#finding) | [AP18, ultraproducts](../literature/AP18/readme.md#tracial-ultraproducts) | Quotient, trace and tracial von Neumann algebra assertion. |
| [Finding](#finding) | [Pop14b, U001](../literature/Pop14b/Yin_U001.md#pop14b-u001) | Theorem 4.1(a) for diffuse singular coordinates and literal endpoints in Notation 4.4 and Lemmas 4.5 and 4.7 of arXiv v3. |
