---
author: Yin
---

# Central characters, rational zeros and the full triangle presentation

## Finding

At 2026-12-16T07:44 UTC I independently reviewed for Yin the entire [C766 v1 proposal](../../claims/Yin_C_A0766_v1.md#decision-initial) at Git blob `2bccf33d1c247a88018119c224c1e1e73f024aa7`.
I worked in a separate context and took no part in developing the proof.
I formed my initial findings from the fixed proposal, the relevant Task contracts, the mathematical inputs and their sources before consulting earlier independent findings on those inputs.
I received no development discussion, author defense or earlier review verdict on this proposal.

The proof supports the stated graded embedding, estimates and conditional comparisons, including the two conditions for the full triangle presentation and the first coefficient test.
There is a minor notation issue about the image of the based labeling, detailed below.
No argument requires the map to be onto the entire group of unbased labels.
The source checks below support the attributions used in the proof.
This finding assesses the Claim and its interfaces with [A0008 v2](../../tasks/Yin_T_A0008_v2.md#contract) and [A0001 v1](../../tasks/Yin_T_A0001_v1.md#contract).
It makes no Task completion assessment.

### Characters and the two traces

Fourier transformation uses the indicated central subgroup \(\mathbb Z^s\), which need not exhaust the center.
The section cocycle identity gives both the left representation and its commutation with right multiplication carrying the right phases.
The identity vector is separating by cyclicity for those right translations and its state is tracial since the values on \(H\) are conjugation invariant.
In particular the same vector computes each scalar trace although the algebras vary.
The induced norm change for a group element is bounded by \(|\theta|\sup_y|n+c(x,y)|\) at zero.
This also gives norm continuity for every fixed group-ring matrix at every character.
Fourier transformation preserves the identity vectors as constant fields, so the positive-square moments integrate with Haar probability, also on each central cut.
Continuous approximation from below of the support indicator proves lower semicontinuity of rank with the unnormalized sum trace.
Thus full rank at zero gives both pivot defects of rank \(o(1)\), and full rank over \(H\) gives fiber invertibility almost everywhere.

For a bounded part of norm at most \(M\), the spectral space above \(M\) of its sum with an affiliated error has zero intersection with the kernel of the error on every bounded spectral interval.
The dimension bound passes to the limit by normality.
The error in a product of two truncations has rank at most the sum of the two discarded ranks by grouping the terms as in C766.
This proves the product bounds including a factor tending to zero in measure.
The relative inverse tail is controlled by a continuous majorant on \([0,2/M]\) for the original pivot, whose limiting trace tends to zero by injectivity at zero.
In particular the relative inverse representatives and all finite combinations are bounded in measure.
The ideal of families of vanishing rank absorbs arbitrary products and scalar rescalings, so it accommodates both inverse identities and the change to a combined pivot in (2).
The triangular inverse has upper entry \(A_1^{-1}B_1L_2A_2^{-1}\), in precisely the required order.

For an actual pivot, the Schur complement of the border is \(-LA^{-1}B\).
The invertible shears preserve rank also on central cuts.
Subtracting the pivot size in the fiber integral therefore gives the actual expression's rank there.
An actual zero has zero fiber values almost everywhere and lower semicontinuity of the group-ring border forces zero at the trivial character.
This proves descent to the actual ring by applying the test to differences.
The universal construction uses only invertibility at zero.

In (4), \(A_0D=B_0E\) reduces the first line to \(F_\theta X_\theta E-F_\theta L_\theta P_\theta D\).
Since \(L_0D=0\), the second line cancels the last term.
The row cut at \(\theta\) and the column cut at zero yield bounded operators before the mixed products are formed.
Intersecting the row cut with the complement of the image of \(L_\theta(1-P_\theta)\) costs at most the pivot defect and kills the last term.
The other terms have norm at most \(K_\eta|\theta|\) with the cuts fixed in size.
The spectral inequality for \(|F_\theta X_\theta|\) then gives \(\|P'_\theta E\|\le K_\eta/M\).
Splitting the common vector as \(E\delta_1+(1-E)\delta_1\) bounds the square root of the tail trace by \(K_\eta/M+\sqrt\eta\).
Adding the discarded output rank costs at most \(2\eta\).
Choosing \(\eta\) before \(M\) proves (3) without comparing dimensions of projections from different algebras.

### Higher orders

The two shears in (6) leave the bottom right block \(-E_\theta-L_\theta A_\theta^\dagger B_\theta\) because the initial support acts as the identity on \(A_\theta^\dagger\).
The off-diagonal defects and the missing pivot rank are all \(o(1)\).
On each sequence the perturbation splits at thresholds tending slowly to zero into a norm-small part and a part of vanishing rank.
After discarding the latter, norm convergence of the bordered operators gives convergence of positive-square moments on the common coordinate vectors.
This proves (6) on the specified approach set.

By (3) each product of \(h\) elements of the evaluation kernel is bounded in measure after scaling by \(|\theta|^{-h}\), with all factors evaluated in one fiber.
In (1) the scaled remainder therefore tends to zero in measure.
The factor \(i^k\) in the scaling yields exactly the real coefficients \(v^\alpha\) of the leading term.
This works also for \(k=0\) and directions with zero coordinates.
Every open cone meeting the indicated ray has positive measure at arbitrarily small scales, including either sign when \(s=1\).
Thus an actual identity yields vanishing in every direction even after removing a null set.
Homogeneity and interpolation in the complex vector space of affiliated coefficients separate all coefficients.
Centrality survives formal inversion, changes of coefficient lifts contribute only in the next degree, and \(I=\sum t_iS+I^2\) gives surjectivity degree by degree when imposed.

### Completion at one prime

Multiplying a modular unit by a lifted inverse on both sides gives the two normalized pivots.
This proves the asserted localization and image statements by the block formulas and scalar clearing.
Once the analytic map exists, the two zero tests are exactly equality of its kernel and the completed kernel.
No inverse assertion on \(H\) enters the algebraic comparison.
Killing the central differences gives \(S_Q\) since every normalized pivot lifts and its inverse is unique.
The image of \(I\) there is \(K\), so idempotence gives (8) by taking powers.
In the sufficient Tor test, balancing a matrix applied between a row and a column also balances its inverse by transforming both inputs by that inverse.
Thus both tensor products in the injection can be taken over \(S_Q\), giving the zero map from \(K/K^2\) into \(T\).

At each precision the coefficients in the section basis are finite Laurent polynomials.
Clearing negative powers and translating the variables proves injectivity of the full expansion over every residue ring.
For each fixed total degree cutoff the integral divisions of individual Laurent monomials have only finitely many remainder indices \(\alpha\) of that degree.
Summing against the completed coefficients therefore gives an element of the algebraic ideal power when all lower terms vanish.
The degree-zero projection is onto by the section, and the twisting monomial contributes constant term one to initial products.
This proves both parts of (9) integrally.
The torsion-free coefficient modules make all the powers \(p\)-saturated, so a single clearing power suffices also for separation after inversion.
In the induction for (10) the vanishing of degree \(k\) gives each \(W_\alpha\in I\) separately, which raises the order by one.

Under \(\mathrm{EF}_p(Q)\) and (7), completed zero thus gives decay in measure at every order.
For a first nonzero degree, some real direction gives a nonzero affiliated value at zero.
If the scaled expression tended to zero in measure, the leading representative would do so along that direction off the allowed null set.
Using its negative as perturbation in (6) would force rank zero at the chosen direction.
This proves the equivalence for all universal expressions.
For each pivot actually invertible over \(H\) it gives (11) even in the absence of a general inverse test on \(H\).

### Local and global analytic zeros

Boundedness of the integral cocycle gives finitely many frequencies per group label, hence norm analyticity.
With a bounded inverse at zero the analytic inverse exists locally, and the universal estimates there apply pointwise using (8)–(10) and the chosen pivot.
On a ray detecting a first nonzero Taylor term the scaled operators have a norm limit.
Uniform norm control and the vanishing tails force their squared norms on the input identity vectors to tend to zero.
Right translations give the same conclusion on every basis vector, so the putative leading operator vanishes.
If the pivot has a bounded inverse on \(H\), the common lower bounds for it and its adjoint extend from almost every character to every character by continuity.
Analytic continuation along lines then applies globally.

Alternatively (12) and full rank at zero imply full rank almost everywhere by lower semicontinuity, even for an unbounded inverse there.
The integral border has constant rank almost everywhere too, so its local rank equality extends to almost every character.
Constant center-valued traces suffice by integrating against the central cuts.
For torsion-free \(H\) the division-ring criterion under complex Atiyah gives a diagonal of zeros and ones by invertible operations that remain invertible in every central corner.
The separate hypothesis of C455 part 3 also applies because the kernel projections belong to the matrix regular closure by relative inversion.

For (13), \(DD^*\) reduces to the unit \(\bar A\bar A^*\) modulo \(p\).
The projection formula gives \(DP=0\) and fixes every column killed by \(D\) in both rings.
The completed kernel columns have upper entry \(pA^{-1}B\) times the lower entry, so the completed zero implies \((L,0)P=0\).
Using the block sum with an identity realizes this last test with a boundedly invertible pivot at zero.
The corresponding analytic zero annihilates the same graph over the affiliated ring and gives \(pW_\infty=0\).
Adjunction exchanges the two alternatives.
Each positive matrix in (13) has trivial kernel at zero, so failure under the stated assumptions requires accumulation at zero for both spectra.

### Algebraic and completed boundaries

Over \(\mathbb Q\) the group relations differentiate to the face boundaries and both differentiated inverse identities vanish.
The map \(\sum a_i\otimes b_i\mapsto\sum (d a_i)b_i\) is inverse to \(d_1\) on the multiplication kernel modulo face boundaries, as checked on each \(a[e]b\).
In a lift of a \(T\)-cycle, splitting its boundary into \(K\otimes S_Q\) and \(S_Q\otimes K\) terms is ambiguous only by \(K\otimes K\).
Changing the lift contributes terms of zero product separately on the two sides.
The first product modulo \(K^2\) therefore defines the map in (15) and the cycle of \(d k\) gives the class of \(k\).
When this class is zero a tensor in \(K\otimes K\) adjusts the products to zero separately.
The two primitives in C766 then vanish after projection and the remaining cycle over \(S_Q\) is a face boundary.
This verifies the isomorphism before any change of scalar field.

At each precision fixing the product identifies the translated boundaries with those of the based Cayley complex.
Tree elimination reduces finite cycles to walks, and relator conjugates fill them over any residue ring.
Restoring collapsed tree edges in a zero boundary leaves cycles on disjoint trees, which vanish.
At an actual occupied apex of maximal label degree, zero leg sums force two occupied rows with two distinct columns each.
The occupied tensors thus span \(k^4\), so the leading matrix detects one of them.
A competitor on the lifted hypotenuse would have a different point on the same line and hence a label of strictly higher degree by C754 (5).
This argument works independently of the characteristic of the labels and uses the actual lifted vertex to exclude a competitor at the same point.
It proves uniqueness over every modulus.
The word problem is decidable, and enumerating products of conjugates of relators and their inverses terminates for each of the finitely many trivial words at one precision.
Uniqueness gives compatibility and, after scalar clearing, uniqueness in the completed arrays.
To recover exact algebraic boundaries one needs both the face preimage and the residual cycle condition on the kernel of (16), exactly as stated.

The matrix quotient in the sentence following the minors test is \(\beta(Q)\le B\).
In the notation of C754 the full unbased label group \(B\) can be larger.
Indeed the \((1,4)\) entry of the coefficient of \(T\) is additive on these matrices congruent to the identity.
By [C753 (5)](../../claims/Yin_C_A0753_v1.md#polynomial-matrices-on-the-labels) its values on the two legs at a point are both the first projected coordinate, and its value on each hypotenuse is zero.
These values telescope on based loops and can be nonzero on individual unbased legs.
All uses here require only the labeling into \(B\) and the stated distinction between residual finiteness of its image and of \(Q\).

### Scalar extension and the central coefficient

If \(Q\) is residually finite, a finite quotient separating the support at one precision detects a nonzero completed coefficient after clearing scalars.
The quotient evaluations on \(T\) are rational by finite matrix inversion.
Finitely many such tests separate each finite rational span by decreasing the kernel dimension, and the resulting full rank persists over \(\mathbb Q_p\).
Alternatively \(\mathrm{EF}_p(Q^2)\) restricts to \(Q\) by the coset decomposition and the inclusion of coefficient arrays.
For ICC \(Q\) with \(D(Q)\), C582 (2) applies with \(k=\mathbb Q\) to the rational regular closure containing the actual pivot inverses.
The polar decomposition of the column with first entry one gives a common bounded right denominator, invertible as an affiliated operator.
After multiplication in both factors the separating trace vectors detect linear independence, so analytic tensor vanishing forces zero rational coefficients.
The alternating tensor argument needs the corresponding evaluation hypothesis at the length of the list.
Its array entries are determinants and its bounded analytic tensor is nonzero for an independent list.
Under scalar independence, the finite-rank factorization using selected rows and columns gives a finite rational system after including the translates in (14).
Its solution over \(\mathbb Q_p\) implies rational solvability, and uniqueness identifies the resulting array.
Testing minors alone addresses only the rank bound.

In (17), moving from right to left adds the height of each letter applied to the section of the projected suffix.
An inverse letter reverses that increment at the translated suffix.
In the differentiated geometric series every summand of order \(n\) retains the factor \(p^n\), so all contractions are legitimate at each precision after clearing scalars.
The face boundary contributes the difference of the two heights at the same output \(g g_r y\), giving \(-1\) on omitted faces and zero on retained ones.
The projected derivative represents \(\pi W\bmod K^2\) by (15).
An exact algebraic filling would give \(W=tV+R\) with \(R\in I^2\).
For an actual analytic zero the fiber values vanish almost everywhere, so (1) with \(k=1\) and \(\mathrm{EF}_p(Q)\) force \(V\in I\).
This contradicts a nonzero coefficient in (17) by (9) alone, without (7) or injectivity of (16).

### Sources and limits

I checked [Neumann and Reeves, arXiv v1, Theorem 3.1, p. 6](../../literature/pdf/NR97--arxiv-v1.pdf#page=6) for the hyperbolic full presentation with trivial action on the infinite cyclic kernel.
The integral coboundary changes the section and normalization at the identity preserves boundedness.
Direct powers use product sections.
I checked [Lück and Linnell, arXiv v3, pp. 9–10, Definition 2.2 and Theorem 2.3(3)](../../literature/pdf/LL18--arxiv-v3.pdf#page=10) with \(F=\mathbb C\).
Taking adjoints converts right row kernels into left column kernels of the adjoint matrix, whose module is the kernel projection applied to free columns.
This preserves the summed trace dimensions in the Task convention.
I accept both results at statement and applicability depth without re-auditing their general proofs.
I also checked [Jaikin-Zapirain, pp. 476–479](../../literature/pdf/JZ19.pdf#page=13) for supports, relative inversion and matrix regularity and [Linnell, arXiv v2, Section 3, pp. 4–5](../../literature/pdf/Lin06--arxiv-v2.pdf#page=5) for universal inversion and its distinction from an actual image.
The twisted fibers use polar decomposition and spectral calculus in their respective finite algebras.

After the initial assessment I checked the relevant bindings and reused the unchanged independent coverage of [R373](Yin_R_A0373_v1.md#finding) for balancing, [R397](Yin_R_A0397_v1.md#diagonal-projections) for the center-valued criterion and [R527](Yin_R_A0527_v1.md#finding) for the ICC scalar extension.
I checked the block, spectral intersection and border calculations against [R533](Yin_R_A0533_v1.md#finding), [R649](Yin_R_A0649_v1.md#finding) and [R689](Yin_R_A0689_v1.md#finding).
For the full triangle group I reused [R704](Yin_R_A0704_v1.md#finding) on the labels and degree calculation, [R706](Yin_R_A0706_v1.md#finding) on the based presentation and word problem, [R707](Yin_R_A0707_v1.md#finding) on the full geometry and [R708](Yin_R_A0708_v1.md#finding) on the central extension and its quotient.
These inputs supply neither (7) nor (12) nor \(\mathrm{EF}_p(Q)\) for that family.
The conditional comparison does not infer a determinant sign, a general inverse test on \(H\), or integrality of all complex ranks.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Proposal](../../claims/Yin_C_A0766_v1.md#decision-initial) | Fixed proposal and selected inputs at their actual uses. |
| [Finding](#finding) | [Setting](../../claims/Yin_C_A0766_v1.md#setting-and-conclusions) | Extension, section, coefficient and pivot choices, both rings and (1). |
| [Finding](#finding) | [Characters](../../claims/Yin_C_A0766_v1.md#the-hilbert-spaces-and-the-rank-near-the-trivial-character) | Twisted translations, traces, central cuts, rank and defects. |
| [Finding](#finding) | [Families](../../claims/Yin_C_A0766_v1.md#families-of-affiliated-matrices) | Truncation, products, inverse tails and negligible ranks. |
| [Finding](#finding) | [Expressions](../../claims/Yin_C_A0766_v1.md#evaluating-rational-expressions) | Localization, linearization and actual descent. |
| [Finding](#finding) | [First order](../../claims/Yin_C_A0766_v1.md#the-first-order-estimate) | Both cuts, bounded identities and (3)–(5). |
| [Finding](#finding) | [Graded ring](../../claims/Yin_C_A0766_v1.md#products-and-the-graded-ring) | Perturbed rank (6), products, conical bounds and graded maps. |
| [Finding](#finding) | [One prime](../../claims/Yin_C_A0766_v1.md#consequences-at-one-prime) | Universal inverses, two zero tests, kernels and (7). |
| [Finding](#finding) | [Filtrations](../../claims/Yin_C_A0766_v1.md#the-two-filtrations) | Tor implication, Laurent division, saturation, separation and (8)–(10). |
| [Finding](#finding) | [Zero tests](../../claims/Yin_C_A0766_v1.md#what-the-estimates-decide) | Decay at all orders and (11) for an actual pivot. |
| [Finding](#finding) | [Converse](../../claims/Yin_C_A0766_v1.md#a-converse-under-a-spectral-bound-at-zero) | Local zeros, both global alternatives and sufficient criteria for (12). |
| [Finding](#finding) | [Border](../../claims/Yin_C_A0766_v1.md#one-side-of-the-border-suffices) | Both alternatives in (13) and the simultaneous spectral obstruction. |
| [Finding](#finding) | [Full complex](../../claims/Yin_C_A0766_v1.md#an-explicit-test-for-the-algebraic-hypothesis-on-the-full-triangle-group) | Based generators, (14) and the two requirements for (7). |
| [Finding](#finding) | [Algebraic obstruction](../../claims/Yin_C_A0766_v1.md#the-algebraic-obstruction) | Differentiating the localization and the two-sided verification of (15). |
| [Finding](#finding) | [Completed filling](../../claims/Yin_C_A0766_v1.md#the-completed-filling) | Existence, uniqueness, finite precision calculation and the kernel of (16). |
| [Finding](#finding) | [Scalar independence](../../claims/Yin_C_A0766_v1.md#when-the-coefficient-extension-is-injective) | Residual finiteness, ICC criteria, scalar descent, rank and the labeling image qualification. |
| [Finding](#finding) | [Coefficient](../../claims/Yin_C_A0766_v1.md#the-coefficient-of-the-central-difference-from-a-filling) | Formula (17), signs, convergence and obstruction to algebraic filling. |
| [Finding](#finding) | [A0008](../../tasks/Yin_T_A0008_v2.md#contract) | Evaluation, determinant and power quantifiers for comparison only. |
| [Finding](#finding) | [A0001](../../tasks/Yin_T_A0001_v1.md#contract) | Complex integrality convention for the optional implication to (12). |
| [Finding](#finding) | [C756](../../claims/Yin_C_A0756_v1.md#one-central-generator-for-all-the-faces) | Infinite cyclic kernel, full quotient, bounded section and signed relators. |
| [Finding](#finding) | [NR97](../../literature/pdf/NR97--arxiv-v1.pdf#page=6) | Theorem 3.1 for the trivial action on the cyclic kernel. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Support, affiliated rank, inversion and regular closure. |
| [Finding](#finding) | [Lin06](../literature/Lin06/Yin_U001.md#matrix-localization-and-fixed-ambient-closures) | Formal and actual matrix inversion. |
| [Finding](#finding) | [C587](../../claims/Yin_C_A0587_v1.md#rational-operations-and-powers-of-a-prime) | Normalization, geometric series and blocks. |
| [Finding](#finding) | [C738](../../claims/Yin_C_A0738_v1.md#the-bordered-matrix) | Invertible shears and rank subtraction. |
| [Finding](#finding) | [C431](../../claims/Yin_C_A0431_v1.md#the-role-of-first-tor) | Matrix balancing and the Tor implication. |
| [Finding](#finding) | [LL18](../../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | Theorem 2.3(3) for the actual complex division closure. |
| [Finding](#finding) | [C455](../../claims/Yin_C_A0455_v1.md#statement) | Part 3 with torsion-freeness and its growth hypothesis. |
| [Finding](#finding) | [C753](../../claims/Yin_C_A0753_v1.md#a-degree-bound-for-the-integral-relations) | Leading label and noncancellation over all moduli. |
| [Finding](#finding) | [C754](../../claims/Yin_C_A0754_v1.md#the-finite-complex-and-the-based-words) | Label formula (5), word problem, tree section and based presentation. |
| [Finding](#finding) | [C755](../../claims/Yin_C_A0755_v1.md#a-regular-incidence-system-of-large-girth) | Full system of lines and applicability of the hyperbolic link argument. |
| [Finding](#finding) | [C582](../../claims/Yin_C_A0582_v1.md#finite-support-in-a-rank-closure) | Assertion (2) with the rational field, ICC and the single-group determinant sign. |
| [Finding](#finding) | [C698](../../claims/Yin_C_A0698_v1.md#cost-of-a-single-approximation-in-rank) | Intersection with an affiliated error kernel. |
