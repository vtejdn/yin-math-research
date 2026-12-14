---
author: Yin
---

# Independent review of abelian descent with prescribed characters

## Finding

At 2026-12-14T03:08 UTC I completed the mathematical check for Yin of the [open C552 v1](../../claims/Yin_C_A0552_v1.md#decision-initial) dated 2026-12-14T02:59 UTC, unfiltered Git blob `a3df9138a79ebaac0182e7cb9a3f0382dfbf54f6`.
The [open C548 v1](../../claims/Yin_C_A0548_v1.md#decision-initial) dated 2026-12-14T02:48 UTC had unfiltered Git blob `43ea05365a7c6b780124fc76ee4beff317c99f95`.
The other fixed Claim inputs were at `cf1a166ec910b0eaa70ca62e318d2c424126862e`.
In a separate agent context I received the candidate locator, hash and scope without the proposer's dialogue, defenses or prior verdicts.
I took no part in development.
I formed my findings from the statements, proofs and source evidence before consulting the assessments and reviews of the inputs.
These included [R491](Yin_R_A0491_v1.md#finding), unfiltered Git blob `65bb1a5c3ccdee588a93b2a7fda345bb79fd799d`.
I checked the required arguments of C548 directly, including the changes needed for simultaneous eigenvalues.

**The whole argument establishes the statement under either test, including the angle alternatives, the central sufficient condition and the graph application.**
The graph conclusion gives a permanence result at the stated incidences.
The [unrestricted deletion problem](../../tasks/Yin_T_A0003_v3.md#contract) still requires an argument beyond these hypotheses.

### Reduction and prescribed characters

With normalized Haar measure every nonzero group polynomial is a unit of \(U_A\).
Its finite support generates a free abelian group of finite rank, and successive one-variable root bounds on that torus give a null zero set.
The resulting fraction field is regular and rank discrete, so it equals \(D_A=R_A=E_A\).
For a character \(\rho\) on \(A\), its extension by zero off \(A\) is positive definite since the coefficient matrix splits into positive rank-one blocks on left cosets.
The cyclic realization therefore gives a simultaneous eigenvector, even without any small displacement.

A character on \(A'\le A\) extends over one generator by taking a root for the first positive power in \(A'\), with an unrestricted choice if there is no such power.
The possible exponents form a subgroup of \(\mathbb Z\), so this checks all relations.
Maximal extension gives surjectivity, compactness gives the quotient topology and taking the union of kernel translates gives openness.
Thus a neighborhood on which \(c_F\) is small projects to a neighborhood, with the same upper bound for the restricted test by restricting a realizing pair.
The Haar marginals follow by translation invariance.

A single element of \(E_G\cap U_A\) needs only countably many labels in its rank approximants and countably many frequencies in its bounded injective transform.
The corresponding subgroup inclusions preserve rank, and the inverse transform recovers the element in the smaller affiliated algebra.
For a free basis one may retain all coordinates appearing in those frequencies.
In infinite rank every primitive character of the resulting summand extends by zero to a primitive character.
In finite rank one keeps the full subgroup with its given separating family.
Every fold of copies fixing \(A\) transports the tests on taking the finite image of \(F\).
This permits the same reduction for each required amalgam, without assuming the subgroup criterion in advance.

### Displacement and rotations

If \(\chi\) vanishes on \(A\cap[G,G]\), its induced map on the image in \(G_{\rm ab}\) kills torsion and extends after tensoring with \(\mathbb Q\).
A real extension yields the quadratic displacement bound and permits a fresh choice of powers of two.
I read the upper bound in (5) as applying in the other branch, where \(\chi(a)\ne0\) for some \(a\in A\cap[G,G]\).
For example, with \(A=G=\mathbb Z\), \(\chi(n)=n\) and \(F=\{1\}\) in additive notation, the middle cost is \(|1-e^{2\pi i\theta}|\) while the squared displacement is \(O(\theta^2)\).

Put \(\delta=\max_{g\in F'}\|\pi(g)\xi-\xi\|\).
Expanding the product of the two differences at \(k,g^{-1}\) bounds the additive defect of the imaginary coefficient at \(g,k\) by the product of the two displacements.
Along a fixed commutator word for \(a\) the linear terms cancel, giving \(|\sin(2\pi\theta\chi(a))|=O(\delta^2)\), hence \(|\theta|=O(\delta^2)\) near zero.
Relations on \(F\) modulo the image of \(A\) are spanned over the rationals by finitely many relations.
Clear denominators and torsion for each.
The extra \(A\)-letter in the resulting word contributes \(O(|\theta|)\) to the imaginary part.
The fixed finite correction therefore has error \(O(\delta^2)\) and gives an additive character vanishing on all of \(A\).
Its values on \(F\) are \(O(\delta)\) since \(\delta\le2\).
Twisting cancels the first-order imaginary term while retaining every prescribed eigenvalue.
Taking real parts gives the lower inequality at **every** angle, including \(m/Q\) when the small-angle upper bound is applied only at \(1/Q\).

Tensor products give subadditivity of the middle cost in (5).
Pointwise limits of normalized positive definite coefficients with prescribed values retain all the eigenvector equations by equality in Cauchy–Schwarz.
This proves lower semicontinuity by subsequences in the countable reduction.
For the finite liminf test on \(F'\), the multiples \(\lfloor x/\theta_j\rfloor\theta_j\) give a bound \(O_F(x)\) on that cost.
For the series test the greedy coefficients are bounded by \(\theta_{j-1}/\theta_j\), giving the tail bound for \(0<x\le\theta_{r-1}\).
Either gives (3) on the same dyadic periods for all \(F\), even with different witnesses for \(F'\).
For the given periods in the nonextendible branch the bound \(2m C_F e_{F'}^\chi(1/Q)\) tends to zero for both choices of \(Q\) in (6).
A slowly increasing exhaustion by finite tests now supplies the required almost invariant vectors.

The complex Gaussian phase rotates by the given eigenvalue for each \(a\) and commutes with the kernel \(N\) of \(\chi\).
In the shift model of C548 the trace of \(n u^k W^j\) vanishes unless \(n=1\) by the Haar parameter on \(\widehat N\), unless \(Q\mid k\) by the shift and then unless \(k=0,\ j=0\) by the two remaining Haar parameters.
These joint moments and the rotation relations identify the trace representations, so the meets can be computed in that model, including noncoprime \(m,Q\).
The trace sums matrix coordinates and divides the shift dimension by \(Q\).
In \(P\) the kernel of \((I-P)DP\) is the orthogonal sum of \(P\wedge D\) and \(P\wedge(I-D)\).
On the remaining subspace \(PDP\) is a positive contraction, bounding the excess of \(\operatorname{tr}(PD)\) over the meet trace by the commutator rank.

For \(m=1\), if \(l\) consecutive indices are selected and \(k\) spectral points belong to the section, the \(Q-k\) complementary evaluations impose rank \(\min(l,Q-k)\).
The proportion \(k/Q\) converges in \(L^2\) to \(s(y)\) by Fourier truncation and the root-averaging contraction.
Since \(l/Q\rightarrow1/2\) uniformly off null endpoints, the two expressions for the limit force the integral of the nonnegative function \(s/2-(s-1/2)_+\) to vanish.
Thus the section is empty or full modulo null sets.
Each direction separately confines the Fourier support to its kernel, so separation eliminates every nonconstant frequency without intersecting uncountably many conull sets.
Relative inverses give the field assertion.

### From the graph equations to finite rank

In the amalgam over \(A_Q\), the larger intersection field is available by folding, and its intersection with \(U_{A_Q}\) is closed under actual inversion.
The join of copies of a bounded projection over the rank closure belongs to that closure by increasing finite joins.
Reduced words outside the amalgamated subgroup have infinite orbits, so square summability puts this join over the subgroup.
Faithfulness of the expectation identifies the join with the smallest subgroup projection above the original projection, namely the support of its expectation.
This uses just the argument of C545, with no universal assumption on torsion-free groups.

For the right support of the row in C552 the averaging is over all \(Q\) roots at fixed \(y\).
The first \(Q\) columns are invertible as an evaluation matrix.
The common kernel is therefore a line whose last coordinate cannot vanish on a nonzero vector.
Normalizing the last column of its projection gives the coefficients of \(-f\) over the smaller field.
The powers of \(u\) up to \(Q-1\) are independent even over \(U_{A_Q}\), and \(u^Q\) lies in the smaller field.
Consequently the \(2(\lfloor Q/2\rfloor+1)>Q\) terms used in C548 give a relation with nonzero denominator, whose evaluation is a unit.
Cancellation and monic normalization preserve invertibility on evaluation.
A Bézout identity and full support of nonzero leading coefficients give coprimality and the same maximum degree \(d_Q\) almost everywhere, including the zero function with pair \((0,1)\).

For \(1\le m\le Q/(2d_Q)\) and \(d_Q>0\), each interval and gap contains at least \(d_Q\) indices almost surely.
Cutting after the last gap leaves no wrap in the polynomial products.
The expanded intervals are disjoint, and the graph equation on one interval of length \(l\) gives the pair \((\beta_Q C,\alpha_Q C)\) after removing the initial monomial.
Its dimension is \(l-d_Q\), also when \(l=d_Q\).
The mean total selected length is \(Q/2\), so the loss is \(m d_Q/Q\).
If \(d_Q\ge c b_n\) along a subsequence, taking \(m=\lfloor Q/(2d_Q)\rfloor\) gives loss at least \(1/4\) while (6) makes the commutator rank for the **fixed** graph tend to zero.
Thus both degrees are \(o(b_n)\).

The cross product has degree below \(b_n\) over \(U_{A_{b_n}}\) and evaluates to zero, forcing every coefficient to vanish, also for \(b_n=1\).
Specializing both reduced pairs at a common Haar point gives identical monic pairs by uniqueness over \(\mathbb C\).
There are countably many comparisons, and the bounded transform confines each stabilized coefficient to the intersection of the tail subgroups, exactly \(N\).
This gives (7) by rotation in the remaining coordinate.

A separating family in finite rank spans the rational dual since a proper span annihilates a nonzero integral vector.
The selected independent directions give a finite covering preserving Haar probability.
Pulling (7) back and using Fubini gives separate rationality on almost all coordinate slices, since rotating a fixed starting coordinate preserves rationality.
I checked the second scalar fact of C419 with [R361](Yin_R_A0361_v1.md#divided-differences).
On a positive-measure set of degree at most \(d\), the weighted Gram system gives measurable coefficients.
The \(2d+1\) sample equations over the rational function field in the other coordinates force the cross product of degree at most \(2d\) to vanish.
Agreement on that positive-measure set extends by the polynomial zero-set bound.
Finally the denominator product over the finite kernel is nonzero and invariant.
The modified numerator is invariant by equality almost everywhere and uniqueness of Laurent coefficients.
All surviving frequencies belong to \(M^{\mathsf T}\mathbb Z^r\) as required for descent.
Rank zero gives scalars directly.

### Infinite free rank

Every nonzero integer character is a positive multiple of a primitive one by its image subgroup.
The zero character gives a constant slice.
For a fixed \(d\), a nonzero relation among the two bounded lists must use the second since the first is a common nonzero weight times independent powers.
Pullback preserves the \(L^2\) norm and agrees eventually on each finite Fourier sum as the character varies coordinatewise.
Thus the Gram entries converge in \(L^1\), and uniform bounds give the same for the determinants.
This proves closedness of \(S_d\).
If all had empty interior, successive cylinders fixing longer prefixes would give a single sequence outside the cover.
This is the closed-cover form of [BHK18, arXiv v2, Theorem 1.1 and (N), p. 2](../../literature/pdf/BHK18--arxiv-v2.pdf#page=2) on the nonempty complete space with the first-disagreement metric.

On the coefficient unit sphere each limiting polynomial pair has only finitely many common circle zeros.
Bounded convergence gives continuity of its line projection into \(L^2\), including pairs with one polynomial zero.
A finite net therefore gives uniform translation continuity for all the graphs in the cylinder.
For \(\chi_j=\chi_0+j\psi\) the change of variables \(x\mapsto x(\chi_j)_t\) turns the integrated squared difference into \(\|P_f(\,\cdot\,(\chi_j)_{t_j})-P_f\|_{L^2(X)}^2\).
Its limit is the corresponding squared difference for \(\psi_{\exp(i\alpha)}\).
Taking individual coordinate characters outside the fixed list gives invariance there.
The graph entries have Fourier support in the finitely generated summand, and the positive upper left entry recovers \(f\) by division.
Zero extension of the remaining primitive characters justifies the finite rank test.

### Conditional laws and the commutator bound

Under (2) restriction to every finitely generated \(K\) gives the dyadic test and then equality of filtrations by the finite rank proof on copies.
In particular for \(K=\langle a\rangle\) the only scalar trial projections over \(E_K\) are zero and the identity.
At \(t=\tau_K(e)\) their objective is zero.
Equality of the value functions holds at all parameters by the integral formula of C417, even at a tie.
Testing \(p\) against \(e\) at \(t\) and against its complement at \(1-t\) forces \(\tau_G(pe)=t\tau_G(p)\) since \(p\) commutes with \(e\).
Linear approximation then kills the Fourier coefficient of \(p\) at each \(a\ne1\).
This yields the field assertion also for the further amalgams by folding.

Averaging over \(Y\) gives conditional expectation since the annihilator of \(Y\) is \(K\), by separation on \(A/K\).
All conditional-law arguments occur after countable reduction.
For (9) the two bounded rows \(I-P_i\) have common input size two, and restriction to a subgroup projection \(Q\) has rank \(\operatorname{tr}Q-\operatorname{tr}(P\wedge Q)\) in either copy.
I checked [C7 v13, (4)](../../claims/Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) with [R20 v13](Yin_R_A0020_v13.md#whole-finding).
The support of the expected common kernel attains the maximum even for a diffuse base.
The [BBL21 input](../literature/BBL21/Yin_U001.md#general-base-algebra-and-the-a0001-strategy-interface) requires an invertible expected meet.
C7 achieves this after adjoining the low spectral cut to each projection, giving lower bound \(t/2\), then uses the vanishing trace of the cut to recover the full-support case.
Restriction to the expected support and adding back the complementary kernel gives precisely the full support used there.
I used the [checked trace identity](../literature/BBL21/Yin_U001.md#trace-calculation-in-the-preprint) at zero with the matrix trace normalized for the source and rescaled for (9).

Applying the join argument over \(K\) to \(P_1\wedge P_2\) places the maximizing \(Q\) in the same intersection field as \(P\) and \(P\wedge Q\) for the first \(A\) in the larger amalgam.
The meet belongs to both algebras by support operations.
Diagonalizing each idempotent over that field gives integral sum trace.
As \(\operatorname{tr}P=1\), a positive objective forces \(\operatorname{tr}(P\wedge Q)=\operatorname{tr}Q=1\).
Then \(P=Q\) by faithfulness, recovering \(f\in U_K\).
A conditional atom of mass greater than \(1/2\) is detected by the two coordinate lower medians.
Both medians and the test for agreement are measurable by countable level tests and integration over \(Y\).
Selecting that graph on the positive-measure event and zero elsewhere gives a strictly positive trial by equality of the lines exactly at agreement.
This proves (8) and allows atoms of mass exactly \(1/2\).

Disks of mass greater than \(3/4\) must meet a fixed large disk of mass greater than \(1/2\).
If their radii tended to zero, a subsequence of centers would converge to a point all of whose neighborhoods have mass at least \(3/4\).
Thus the dyadic minimum exists.
An open disk of radius \(r/2\) is contained in the lower limit of the disks with approximating rational centers and the same radius.
After rescaling, the first point lies inside the unit disk with probability greater than \(3/4\), and the second avoids its open half-radius disk with probability at least \(1/4\).
Two independent Haar elements of \(Y\) can be replaced by the first and its ratio with the second, preserving product measure.
This gives the sampling law in (10).
For \(t=|z-z'|\ge1/2\) the squared distance is at least \(t^2/(1+(1+t)^2)\ge1/13\).
Hence the lower bound is \(3/208\).

For (11) choose a rank approximant of the original \(P\) before \(F,\epsilon,K\) and enlarge \(F\) by the identity if necessary.
The approximation adds at most twice its rank error.
The Gaussian sign disagreement is the real angle divided by \(\pi\), bounded by half the chord length.
The rank estimates of C540 for each fixed expression therefore give (11).
By (2) some finite list of character tests defines a neighborhood of one inside the required cost bound, so its annihilator works for every \(\rho\in Y\).
Since \(D\) commutes with \(M_K\) and hence its affiliated operators, \([D,TP]=T[D,P]\) even for the unbounded change of coordinates.
The left support is the new graph projection by pointwise evaluation.
The product rule and the three potentially nonzero corners for the relative inverse give the factor four in (12).

The off-diagonal blocks of \([D,Q]\) map the two orthogonal \(D\)-summands into the opposite summands by contractions.
Thus the squared \(L^2\) norm is bounded by the rank.
Orthogonality of crossed-product group terms weights the squared matrix coefficients by \(|\arg\rho(a)|/\pi\), the disagreement of the two semicircles.
Parseval on \(X\) uses \(|\rho(a)-1|^2\le2|\arg\rho(a)|\) instead.
The resulting upper bound \(8\pi\cdot10^{-4}<3/208\) holds individually for every \(\rho\), so integrating the translation norm requires no measurable choice of representations.
This contradiction gives \(f\in U_K\) and the finite rank case applies.

### Central subgroups and conclusions

The normalized positive definite coefficient gives a unit vector with sum of squared displacements below \(\epsilon^2\) on the specified finite set.
On the cyclic \(A\)-space its regular spectral probability has the prescribed Fourier moments.
The square-summable coefficients give an \(L^2\) density by orthogonality and completeness, with inversion of frequency if required by the Fourier convention.
Equality follows by uniform density of trigonometric polynomials, which separate points of \(X\), contain constants and are closed under conjugation.
Centrality makes the compression commute with the spectral projections.
Its value on the constant function therefore determines multiplication on indicators, and boundedness on indicators gives an essentially bounded multiplier.
The mean bound gives \(\mu(C)>0\).
The restricted measure is regular, so its support carries its full mass by a finite subcover on each compact subset of the complement.
Absolute continuity gives positive Haar measure of \(S\).

At each \(\rho\in S\) the normalized indicators of \(C\cap U\) have squared displacement at most \(2\epsilon^2\) on \(F\).
The coefficients on \(A\) converge to \(\rho\) along neighborhoods.
A cluster subnet in the product of closed disks gives all eigenvalue constraints simultaneously, with no countability requirement.
The overlap of \(S\) with its translates is continuous by finite Fourier approximation in \(L^2\) and positive at one.
On the resulting neighborhood in \(SS^{-1}\), tensoring with the conjugate representation costs at most \((2\sqrt{2}\epsilon)^2\).
This gives (2) for the asserted net.

Finally the intersection result in the countable amalgam of copies gives equality of filtrations by [C417](../../claims/Yin_C_A0417_v1.md#conclusions), checked with [R359](Yin_R_A0359_v1.md#rank-filtrations).
The permutation-invariant largest maximizer lies over the subgroup, so the intermediate maximum over \(E_G\) agrees as well.
Part 1 then gives the support and algebraic tensor assertions.
The subgroup fractions lie in \(D_G\subseteq R_G\subseteq E_G\), giving all three intersections.
At each injective incidence \(R_A=E_A\) permits part 2 on the original closures, including both incidences of a loop and arbitrary connected graphs.

### Source coverage

I found no unresolved substantive source input.
I used the regularity and rank conventions of [JZ19, §§3–4](../literature/JZ19/Yin_U001.md#regular-closure-definitions) and the tracial and normal form inputs at the scopes checked in [R491](Yin_R_A0491_v1.md#descent-applications-and-sources).
The sofic theorem of C454 and the representation family in C419 provide comparisons only.
The second scalar fact in C419 is a logical input.

I checked the 23 February 2007 draft of Bekka, de la Harpe and Valette at the passages below.
The GNS and Gaussian sign calculations, the extension of characters, the positive-measure difference set and the Baire step have direct arguments here or in the cited Claims.
I accept the stated duality, Fourier, spectral and product compactness results at their indicated scope.
In particular Theorem D.3.1(i) applies to a representation of a discrete abelian group of arbitrary cardinality.
The more restrictive second countability hypothesis of Exercise D.5.1 is unnecessary.
I checked the retained HTML statements of Tao's notes, including the formulas in the image alt text.
I did not re-audit the full external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0552_v1.md#decision-initial) | Open proposal of 2026-12-14T02:59 UTC and its selected inputs at the inspected hash. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0552_v1.md#statement) | All quantifiers, (1)–(4), angle alternatives, both rank regimes, central sufficient condition and graph conclusion. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0552_v1.md#argument) | Entire proof including (5)–(12), countable reductions, both passages to finite rank and the central argument for arbitrary cardinalities. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#conclusions) | Parts 1–2 on copies, support, tensor injection and connected graphs with the original regular rings. |
| [Finding](#finding) | [C417 operations](../../claims/Yin_C_A0417_v1.md#operations-and-limits) | Rank continuity, subgroup inclusion, matrix supports, joins and meets. |
| [Finding](#finding) | [C417 values](../../claims/Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice) | Equality of values at all parameters for cyclic cuts. |
| [Finding](#finding) | [C548 candidate](../../claims/Yin_C_A0548_v1.md#decision-initial) | Open input at the inspected hash for the directional steps. |
| [Finding](#finding) | [C548 displacement](../../claims/Yin_C_A0548_v1.md#displacement-under-powers) | Finite linear correction, realization of coefficients and powers with all eigenvalues prescribed. |
| [Finding](#finding) | [C548 angles](../../claims/Yin_C_A0548_v1.md#other-angle-tests) | Both alternatives on enlarged finite test sets. |
| [Finding](#finding) | [C548 rotations](../../claims/Yin_C_A0548_v1.md#graphs-and-a-semicircle) | Shift model and meet bound including noncoprime rotations. |
| [Finding](#finding) | [C548 field](../../claims/Yin_C_A0548_v1.md#the-field-on-the-cyclic-subgroup) | Consecutive residues with the additional parameter in the complementary dual. |
| [Finding](#finding) | [C548 rational equation](../../claims/Yin_C_A0548_v1.md#a-rational-equation-at-every-period) | Basis coefficients, reduced polynomials and constant fiber degree. |
| [Finding](#finding) | [C548 intervals](../../claims/Yin_C_A0548_v1.md#the-loss-of-dimension-on-each-interval) | Separation, endpoint case and dimension loss. |
| [Finding](#finding) | [C548 periods](../../claims/Yin_C_A0548_v1.md#passing-between-periods) | Adjacent degree bounds, specialization and common coefficients. |
| [Finding](#finding) | [C419](../../claims/Yin_C_A0419_v1.md#random-rows-and-rational-functions) | Second scalar fact on separate rationality for the finite covering torus. |
| [Finding](#finding) | [C7 v13](../../claims/Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) | General two-row identity and maximizing expected support for (9). |
| [Finding](#finding) | [C545](../../claims/Yin_C_A0545_v1.md#the-expected-support-over-an-abelian-subgroup) | Joins of copies over the period subgroup and over the finitely generated subgroup. |
| [Finding](#finding) | [C544](../../claims/Yin_C_A0544_v1.md#an-event-with-a-small-boundary) | Gaussian vector process, phase and half-plane estimate. |
| [Finding](#finding) | [C540](../../claims/Yin_C_A0540_v1.md#crossing-an-event-boundary) | Crossed product, commutator rank for relative inverses and Fourier norm. |
| [Finding](#finding) | [C454](../../claims/Yin_C_A0454_v1.md#statement) | Comparison for sofic ambient groups and the identification of subgroup fractions. |
| [Finding](#finding) | [BHV08](../../literature/pdf/BHV08--draft-2007.pdf#page=382) | 2007 draft, Theorem C.4.10 on cyclic realization, and §6.3, pp. 283–284 on real Gaussian signs. |
| [Finding](#finding) | [BHV08 exercises](../../literature/pdf/BHV08--draft-2007.pdf#page=395) | Exercises C.6.7 and C.6.11 on zero extension and the difference set of a set of positive Haar measure. |
| [Finding](#finding) | [BHV08 duality](../../literature/pdf/BHV08--draft-2007.pdf#page=399) | Theorems D.1.2–3 and Exercises D.5.3–5 on the compact dual, restriction and Haar basis. |
| [Finding](#finding) | [BHV08 spectral measure](../../literature/pdf/BHV08--draft-2007.pdf#page=403) | Theorem D.3.1(i) for arbitrary locally compact abelian groups and spectral commutation. |
| [Finding](#finding) | [BHK18](../../literature/pdf/BHK18--arxiv-v2.pdf#page=2) | Theorem 1.1 and formulation (N) for the closed cover of the complete character space. |
| [Finding](#finding) | [Tao09](../../literature/pdf/Tao09/fourier-transform-20090406.html#planch) | 245C Notes 2, Theorems 21 and 57 on Haar Fourier expansion and positive definite functions on discrete abelian groups. |
| [Finding](#finding) | [Tao09a](../../literature/pdf/Tao09a/compactness-20090209.html#tych) | 245B Notes 10, Theorem 10 on arbitrary products of compact spaces for the coefficient limit. |
