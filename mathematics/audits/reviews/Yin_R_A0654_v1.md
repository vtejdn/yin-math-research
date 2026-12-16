---
author: Yin
---

# Independent review of algebraic functions on torsion-free abelian subgroups

## Finding

At 2026-12-15T23:15 UTC I completed the mathematical inspection for Yin of the [initial C703 v1](../../claims/Yin_C_A0703_v1.md#decision-initial) of 2026-12-15T23:06 UTC, Git blob `1745228daf0d8fab2acba26d484f35297ef6ec55`.
I worked in a separate agent context and took no part in developing or repairing the proof.
I received the fixed input and scope without drafts, development discussion, proposer defenses or earlier verdicts.
I formed and reported my initial findings from the candidate, the contracts, the necessary mathematical inputs and the two cited originals before consulting the earlier independent findings on those inputs.
I then checked the earlier bindings and the applicability of the unchanged arguments.

**Both (1) and (2) hold with the stated class hypotheses.**
Individual determinant class is required throughout the selected class in the [omitted-zero convention](../../tasks/Yin_T_A0006_v2.md#contract).
For the torsion-free class the proof additionally assumes failure of [complex strong Atiyah](../../tasks/Yin_T_A0001_v1.md#contract) somewhere in that class.
The rank bound applies to each measurable root and every single \(g\in R_k(G)\).
The relative algebraic closure assertion concerns \(E_{\mathbb C}(G)\) and leaves transcendental elements open.
Neither assertion settles the lower bounds of A0006 v2 or the [unrestricted deletion question of A0003 v3](../../tasks/Yin_T_A0003_v3.md#contract).
This finding assesses no Task for completion.

### The direction and the measurable selection

Irreducibility of degree at least two in characteristic zero gives nonzero constant coefficient, leading coefficient and discriminant.
In the extension by \(y\), differentiating the relation determines \(\partial_j y\) since \(P_Y(z,y)\) is a unit.
The quotient rule introduces only powers of this denominator into the iterated derivatives of the listed monomials.
A nonzero Wronskian therefore gives a numerator coprime to \(P\) over the fraction field, and clearing the Bézout identity excludes simultaneous zeros over every specialization with \(\Delta(t)\ne0\) in \(\mathbb C(t)\).
For each excluded polynomial it suffices to keep one nonzero coefficient in \(t\), a full-measure condition on the other coordinates, also when there are none.
A rational root in lowest terms forces the two divisibilities by reduction of the cleared equation modulo its numerator and denominator.
The resulting constant linear dependence persists under differentiation, since separability on the slice gives the same derivative formula.
This contradicts the specialized identity without any requirement that the slice remain irreducible.

If every Wronskian vanished, a simple holomorphic branch on a polydisk would inherit all the identities first off denominator zeros and then by continuity.
If the listed functions were independent on any coordinate disk, a constant change of basis to distinct Taylor orders would multiply the Wronskian by a nonzero constant.
At the sum of those orders minus the sum of the derivative orders, the coefficient would be the Vandermonde product times the leading coefficients.
Higher terms cannot enter at that degree, even when some differentiated leading coefficients vanish.
Thus each slice is rational with both degrees at most \(D_j\), since a relation using only powers of \(t\) is impossible.
The homogeneous interpolation system over the remaining rational function field has \(2D_1+2\) unknowns and \(2D_1+1\) equations.
A zero denominator would force a zero numerator.
After specializing away from poles and the simultaneous zeros of the denominator coefficients, the cross product with the reduced slice formula vanishes at all sample points, even if the interpolated denominator vanishes at a sample.
Its degree bound \(2D_1\) forces identity, including for \(D_1=0\).
Substitution on an open set then gives a rational root in all variables, a contradiction.
The same interpolation step occurs for measurable torus slices in [C419](../../claims/Yin_C_A0419_v1.md#random-rows-and-rational-functions), checked in [R361](Yin_R_A0361_v1.md#random-rows-and-joint-rationality).
Here the common degree bounds and holomorphic branches allow direct interpolation.

I checked [C552 with R495](Yin_R_A0495_v1.md#reduction-and-prescribed-characters) for arbitrary cardinalities.
The first positive power in the subgroup, when it exists, generates all exponent relations, so the root choice extends a character across one generator.
Maximal extension gives surjectivity and invariance gives the Haar marginal.
The Haar Fourier basis at the scope of [R495](Yin_R_A0495_v1.md#source-coverage) permits finite approximation of the \(r\) indicators even on a nonmetrizable dual.
The countable branch cover is needed only on the finite torus of the coefficients.
The squared distance between distinct coordinate vectors is two, so the wrong-index probability is bounded by twice the total squared \(L^2\) error.
Choosing this error below \(\varepsilon_r/2\) gives (3) on one finitely generated \(A'\), with the original polynomial.
A factorization over \(C_{A'}\) would persist over \(C_H\), and multiplying by a Laurent monomial is multiplication by a unit there.
If \(H\) is trivial, (1) is immediate and (2) has no eligible polynomial.

### Positive counts and their cost

I checked the interval and orbit arguments of C698 with [R649](Yin_R_A0649_v1.md#finding).
In the second factor the \(\widehat L\) coordinate is Haar and independent of the shift model with its Haar wrap.
The amalgam embeds that entire factor and \(G\), preserving traces by right cosets.
The subsequent list construction acts on the same subgroups as before, and the normal forms preserve torsion-freeness when required.
The fixed half projection from [R433](Yin_R_A0433_v1.md#finding) gives independent bits in that case.
The failure probabilities on distinct prime-power cycles are bounded by \(2^{-a/2}\) with summable bounds and each below one, giving the positive product in \(c_0\).
With torsion allowed the nonzero strings form one orbit of weight at least \(1/2\).

On almost every slice the homogenized polynomial of the input and output on the initial interval has degree at most \(\max_j\deg p_j+r(\lfloor q/(r+1)\rfloor-1)<q\) eventually.
Vanishing at every grid point would therefore give a rational root for any nonzero input.
The interval meets both size requirements of C698 with \(\beta=1/(2(r+1))\).
The measurable branch partition admits finitely many compact subsets of total measure at least \(1/2\), with geometric Taylor error on each.
For each fixed \(M>0\), C698 (5) now gives a lower limit of at least \(1/(160(r+1))\) for the normalized wrap averages on almost every slice.
The torsion-free scale here uses exponent \(2+1\).
The period sequence is common to the slices and the finite matrix counts are measurable, so Fatou's lemma applies without a uniform starting index or a measurable choice of compact sets.
Multiplication by the full-orbit weight and halving the lower limit give (4).

Even equality in the proposed exclusion threshold gives \(\operatorname{rk}(g-v')<2\varepsilon_r\).
The inclusive low spectral space loses at most this rank and subtraction of the possibly changed kernel costs at most the same again.
Since \(1/320-4/10000>1/400\), the stated mass remains before the independent corner multiplies it by \(\operatorname{tr}E\).
In C698 (13) only the fixed expression for \(g\) and the position selectors enter the graph equations.
The finite generating list of \(A'\) and the slice parameters introduce no additional gates.
The [graph comparison](Yin_R_A0459_v1.md#the-two-spectral-comparisons) retains the auxiliary kernel, and the fixed number field and common denominator give a threshold factor independent of \(q,M\).
Integration from \(C_1\exp(-M H_0(q))\) to one yields the claimed lower bound.
By [R424](Yin_R_A0424_v1.md#one-matrix-and-the-logarithmic-consequences) the unrestricted upper bound is constant and \(\log q/(2m)\) stays bounded away from zero, so one sufficiently large fixed \(M\) suffices.
With torsion excluded, R433 gives the upper bound \(O((\log q)^2(\log\log q)^2(1+\log\log\log q)^4)=o((\log q)^3)\) against the lower bound with \(M=1\).

### Factorization and specialization

The \(r!\)-power map embeds \(B\) into the finite-rank free abelian group \(A\).
Each twist trivial on \(A\) permutes at most \(r\) distinct monic factors, so its \(r!\)-th power fixes every coefficient of each factor.
Two support representatives give the same \(r!\)-th power modulo \(A\) precisely when they agree modulo \(B\).
Orthogonality on \(\widehat{H/A}\) therefore separates the coset sums in the cleared fixed-element equation, also for vector coefficients by restriction to their finite span.
A nonzero denominator part gives the required quotient over \(B\).
This proves the equivalence even with repeated factors and without a splitting of \(A\) in \(H\).

After clearing Laurent powers in the fixed basis, primitive factors over the fraction field can be taken over the polynomial ring with content absorbed into one factor.
Coordinate degrees add in a domain, giving a common finite coefficient space for both factors.
After separate normalization the limit product is nonzero, so the ratio of the product norms before and after normalization tends to a finite positive number.
Fixed total \(Y\)-degree prevents any degree drop in either limit factor.
Thus irreducibility over the entire \(C_H\) persists in the required neighborhood.

By [C699 with R650](Yin_R_A0650_v1.md#the-subgroup-gap), individual finiteness implies the dyadic condition of [C694](Yin_R_A0645_v1.md#consequences-and-limits).
All nonidentity Fourier coefficients of a projection in the intersection vanish since every such subgroup element has infinite order.
The intersection is commutative and closed under relative inversion, so every nonzero element is invertible there.
The field contains \(C_H\) by the finite torus zero-set argument.
This justifies taking the minimal polynomial in (1).

In \(G*_H G\) both copies approximate the same affiliated element, at total cost \(2\delta\).
With coefficients on the left, right multiplication at each Horner step adds rank error at most \(\delta\) to the previous bound.
The graph nullity difference in [R649](Yin_R_A0649_v1.md#specialization-and-recovery-of-a-graph) removes all auxiliary choices for each real tuple.
The ranks of the polynomial systems are simultaneously maximal on the original tuple's algebraic locus by [R431](Yin_R_A0431_v1.md#finding) or R433 with both torsion-free hypotheses.
Lower semicontinuity then gives convergence along that locus.
Specializing the real transcendence basis near its original value and the simple real primitive root preserves all relations by monic division, including complex relations by taking real and imaginary parts.
The finite coefficient supports are unchanged as bounds, so openness applies simultaneously with the rank tolerances in (5).

The graph meet has trace \(1-d\) by projection onto the kernel of the difference on affiliated columns, as in [R650](Yin_R_A0650_v1.md#affiliated-inputs-and-numbers-of-copies).
In [C417 (13) with R359](Yin_R_A0359_v1.md#graphs-copies-and-the-kernel-test) each complementary row restricted to \(V\) has rank \(\operatorname{tr}V-\operatorname{tr}(D\wedge V)\).
Thus \(2\operatorname{tr}(D\wedge V)-\operatorname{tr}V=1-d\) uses only freeness over the amplified subgroup algebra.
The first coordinate is injective on the common part, so the removal and addition cost at most \(\operatorname{tr}V+1-2s_0\le d\).
The resulting measurable graph is within \(2d\) of \(D\), giving an operator within \(d\) of \(g\).
The second Horner estimate costs \(rd\) beyond \((r+1)\delta\), and replacement on the failure set costs its measure.
Including \(d\le3\delta\) gives at most \((4r+4)\delta\le\varepsilon_r\), contradicting (2).
The exact nullity supplement of [C461 with R403](Yin_R_A0403_v1.md#exact-matching-for-determinant-class) gives the final injective integral Gram consequence by contraposition in either class.
Passing to the finitely generated support subgroup preserves the spectral law and the group may change.

### Source verification

I found the substantive inputs and attributions resolved for these uses.
I checked [Bostan and Dumas, arXiv:1301.6598v1, pp. 1–3](../../literature/pdf/BD10--arxiv.pdf#page=1), Theorem 1 and Lemmas 1–3, for the analytic assertion and the Taylor argument.
The multiplicative error formula in the preprint's proof of Lemma 3 can fail for a zero falling factorial, as recorded in [the source unit](../literature/BD10/Yin_U001.md#bd10-u001).
The coefficient computation in C703 uses the valid additive remainder and proves the needed assertion directly.
I checked [Hungerford, Algebra, III, pp. 162–164](../../literature/pdf/Hun74.pdf#page=188), Lemmas 6.11–6.13 including the clearing argument and Theorem 6.14, for the unique factorization domain \(\mathbb C[z_1,\ldots,z_s]\) and its fraction field.
I accept these established inputs at that scope without a full review of the external works.

For C698, C699, C694, C552, C516, C491, C489 and C482 I reproduced the earlier candidate hashes from the inspected texts by restoring the initial decision selection and omitting the later decision, with LF line endings.
For C417 and C461 I compared the actual uses with the exact version and argument bindings of R359 and R403.
I reused the independent findings and their source checks only for the unchanged inputs described above.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0703_v1.md#decision-initial) | Fixed proposal at the stated blob with all declared inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0703_v1.md#statement) | Both classes, arbitrary torsion-free abelian subgroup, relative algebraic closure, uniform strict separation and every measurable root. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0703_v1.md#argument) | Whole proof, including direction selection, measurable approximation, factorization over a finitely generated subgroup, both changes of coefficients and Gram consequence. |
| [Finding](#finding) | [Rank cost](../../claims/Yin_C_A0703_v1.md#the-uniform-rank-cost) | Slice quantifiers, Fatou estimate, perturbation before the corner and both growth comparisons. |
| [Finding](#finding) | [Specialization](../../claims/Yin_C_A0703_v1.md#passage-from-complex-coefficients) | Simultaneous rank bounds, irreducibility over the whole field, graph correction and final error. |
| [Finding](#finding) | [C698](../../claims/Yin_C_A0698_v1.md#statement) | Class hypotheses and the cyclic algebraic test extended here. |
| [Finding](#finding) | [C698 argument](../../claims/Yin_C_A0698_v1.md#argument) | Interval injectivity, (4)–(10), positive count comparison, (13), real parameters and (17). |
| [Finding](#finding) | [C699](../../claims/Yin_C_A0699_v1.md#the-gap-on-a-virtually-abelian-subgroup) | Field property in both classes under individual finiteness. |
| [Finding](#finding) | [Graph distance](../../claims/Yin_C_A0699_v1.md#the-formula-with-three-copies) | Twice the rank of the affiliated difference. |
| [Finding](#finding) | [C491](../../claims/Yin_C_A0491_v1.md#statement) | Half projection, orbit product and parts 2 and 3 with both torsion-free hypotheses. |
| [Finding](#finding) | [C552](../../claims/Yin_C_A0552_v1.md#intersections-and-countable-groups) | Extension of characters, Haar marginals and Fourier reduction at arbitrary cardinality. |
| [Finding](#finding) | [Hungerford](../../literature/pdf/Hun74.pdf#page=188) | III, Lemmas 6.11–6.13 and Theorem 6.14 for clearing primitive factors over a polynomial ring. |
| [Finding](#finding) | [C489](../../claims/Yin_C_A0489_v1.md#statement) | Polynomial rank maxima in (1) under part 3. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#two-copies-give-the-closest-subgroup-subspace) | Numerical identity (13) and projection distance at two free copies. |
| [Finding](#finding) | [C461](../../claims/Yin_C_A0461_v1.md#statement) | Exact supplement and reduction to an injective positive integral Gram witness. |
| [Finding](#finding) | [Bostan and Dumas](../../literature/pdf/BD10--arxiv.pdf#page=1) | Attribution and local proof of the analytic Wronskian criterion, Theorem 1 and Lemmas 1–3. |
