---
author: Yin
---

# Independent review of subgroup descent with group coefficients

## Coefficient descent

At 2026-12-13T08:33 UTC I concluded the mathematical review for Yin of the [working candidate dated 2026-12-13T08:29 UTC](../../claims/Yin_C_A0459_v1.md#decision-coefficient-descent).
I received the fixed candidate, objectives and review scope as a separate reviewing agent with no part in development or repair.
I read no drafts, development discussion or proposer defense.
I reconstructed the argument and reported my first findings before consulting the reviews of the inputs, including the separate review of C458.

The [argument](../../claims/Yin_C_A0459_v1.md#argument) establishes the entire [statement](../../claims/Yin_C_A0459_v1.md#statement).
The finite-site criterion uses countable \(G,B\) and a separate permutation test off \(H\).
The direct product conclusions allow arbitrary cardinalities.
The graph conclusions use equality at every incidence, with the extra edge condition for the return to the original regular rings.
I found no remaining mathematical gap.

### Monomial models

The free right \(B\)-action on \(X_i\times B\) has \(N_i\) orbits.
Each monomial generator acts on the left and commutes with this action.
To use [Jaikin-Zapirain's convention](../literature/JZ19/Yin_U001.md#rank-and-approximation-definitions), take left coefficient action by inverse right multiplication and right action of each free generator by its inverse monomial operator.
Inverting the coefficient coordinate as in [C458](../../claims/Yin_C_A0458_v1.md#general-approximations) thus recovers the given left column matrices, including the order of the \(B\)-coefficients.
The fraction of unequal columns is invariant under both monomial translations since one permutes the columns bijectively and the other preserves equality of output vectors.
The product and identity tests also control inverse letters.

For a word with product \(g\), fixation of one representative is precisely fixation of its site with coefficient the identity.
For \(g\notin H\) even site fixation has vanishing frequency.
For \(h\in H\) with \(\theta(h)\ne e\) use the sofic separation test and (5).
For \(e\ne h\in\ker\theta\) the coefficient \(\psi(h)\ne e\) excludes fixation off the error set.
These cases and the relation test give the simultaneous condition on each finite ball by a union bound.
The quotient map \(\theta\) is understood as a surjective homomorphism in (4).
Even its multiplicativity follows from (5), since asymptotic agreement of the two permutations for \(\theta(hh')\) and \(\theta(h)\theta(h')\) forces equality in \(A\).

I used [C458 part 2](../../claims/Yin_C_A0458_v1.md#statement) with [R400](Yin_R_A0400_v1.md#general-approximation) for ranks of fixed complex rectangular matrices.
Restrict the limit group to the finite marking needed for each test.
At distinct model indices the product of the coefficient groups is \(B^r\) for \(r=2^s\), regardless of coincident group labels or repeated copies of sites.
The assumed bound covers this product for every finite number \(s\) of scalar parameters.
The model trace divides by the site count alone and sums the remaining matrix diagonals.
An error on \(o(N_i)\) columns has rank \(o(N_i)\) before normalization, since the map factors through these input coordinates.
This controls every fixed replacement of words, including when a subgroup letter can be taken from either vertex.
Right cosets preserve the trace, spectral measures, relative inverses and ranks by [C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) and [R275](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring).

### Matching on the double

I used [C454](../../claims/Yin_C_A0454_v1.md#decision-reviewed-sofic-descent) and [R396](Yin_R_A0396_v1.md#sofic-descent) for the unchanged partition and pattern estimates with \(A\) as the acting group.
It is countable as an image of \(H\).
For fixed \(j\) each finite pattern has the desired limiting mean since the positions are eventually distinct outside a vanishing fraction.
With \(m\) positions a neighborhood meets at most \(m^2\) others by bijectivity, so the frequency has variance \(O(m^2/N_i)\).
Diagonal selection gives the simultaneous frequencies.
Even at an erroneous site the tie rule chooses one position, and the anchor and that position determine the site.
The shape frequencies are therefore block counts divided by \(N_i\), with total site mass \(\sum_T|T|p_T=1\).
Zero-frequency shapes have vanishing total mass at fixed \(j\).

For \(a\in A\) the disagreement probability for the two anchors is bounded in the limit by \(|F_j\triangle a^{-1}F_j|/|F_j\cup a^{-1}F_j|\) plus \(2|F_j|^2/q_j\) for label ties.
This tends to zero as \(j\) increases.
The position change \(f\mapsto af\) commutes with all shape permutations on its invariant domain, so testing at both \(x\) and \(Sx\) bounds the commutation error uniformly.
The coefficient \(\psi(h)\) is constant across the sites in (5).
For \(g\notin H\) and \(a=\theta(h)\), agreement of \(\pi_i(g)\) and \(\sigma_i(a)\) implies fixation by \(\pi_i(h^{-1}g)\) off a vanishing error set.
Since \(h^{-1}g\notin H\), summing over the finite possibilities \(a=f'f^{-1}\) rules out a positive frequency of stays in a block.

For a fixed alternating list of length \(m\), mark blocks separately on the two sides.
Conditional on any fixed matching, all path positions are uniform from a uniform start.
Thus visiting a zero-frequency shape or staying in one block during a group step costs \(o(1)\) in total.
Estimate other collisions using only previous queries, without conditioning on future avoidance of these exceptional events.
If \(b\) is the smallest positive-shape block count, a fresh query in either direction has at least \(b-m\) equally likely targets.
For \(c\) marked blocks on the target side at most \(c\) targets hit them and at most \(c|F_j|\) have their specified position carried into them by the next step.
Here \(b\to\infty\) at fixed \(j\).
Outside these events the next query is fresh since a stay in the newly reached block was already excluded.
For even \(m\) the final crossing avoids the marked starting block.
For odd \(m>1\) the preceding crossing excludes the preimages of that block under the last step.
For \(m=1\) use the given permutation test.
This proves the required expectation estimate for all nonempty reduced lists.

I used the [amalgam normal form](../../claims/Yin_C_A0377_v3.md#normal-form-source) with [R304 v3](Yin_R_A0304_v3.md#compatible-hnn-finding) for the two vertex injections and reduced words.
An element outside \(H\) admits a nonempty alternating list after absorbing end factors in \(H\).
For any chosen representatives a fixed identity uses finitely many vertex and identification relations, controlled by the bi-invariant column distance.
Take \(j\) large for the given finite list of tests in \(H\), then the site counts large at that \(j\) for the other errors.
For prescribed \(S_0\) the sum of the fixed fractions for \(S\) and \(S_0S\) has small expectation on each finite list because both are uniform.
Successive finite lists therefore give simultaneous double models.
When \(G=H\) the off-subgroup tests are empty.

### Fixed systems and two sizes

By [C158 v2](../../claims/Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) and [R172 v2](Yin_R_A0172_v2.md#whole-finding), the graph equations \(y=x^*w,\ x^*(xy-v)=0\) implement the relative inverse on affiliated columns, including \(x=0\).
They give a finite system for each regular projection.
If \(Q\) projects onto \(\ker D\) and \(L\) selects coordinates, the affiliated image of \(LQ\) equals its left support module by relative inversion.
Its trace is \(\nu(D)-\nu\binom{D}{L}\).
Two such images intersect in the common outputs of the two systems with \(L_1v_1=L_2v_2\), since both lifts may be chosen separately.
This computes the meet trace without any closed Hilbert range assumption.
The same calculation works in the coefficient models, where matrix regularity puts the image projections over \(R_B\).
The kernel of the difference of projections is the orthogonal sum of their common range and common kernel, giving the distance formula used in C459.

For fixed \(D\) the [power estimate (3) in C458](../../claims/Yin_C_A0458_v1.md#passing-to-fixed-copies) uses \(U=I-D^*D/c\) with \(c\) above the common squared norm bound.
Since \(UQ=Q\), the squared error at exponent \(k\) is \(\operatorname{tr}U^{2k}-\nu(D)\).
For \(Y=LQL^*\) the corresponding error of \(I-(I-Y)^k\) against its support is \(\operatorname{tr}(I-Y)^{2k}-\operatorname{tr}(I-s(Y))\).
Both errors vanish by taking the model limit first and then increasing the exponent.
The first calculation yields the moments needed for the second by telescoping against uniformly bounded factors.
This verifies the mixed traces and (6) at the regular stage.

Use [C417](../../claims/Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) with [R359](Yin_R_A0359_v1.md#rank-filtrations) for approximation by regular projections, lattice completeness, comparison of values, the test by copies, amenable quotients and graphs.
The triangular choice in C454 controls the distance to every fixed regular approximant \(P^{(a)}\) once its index is included.
The inequality \(\|P-Q\|_2^2\le d(P,Q)\) then gives (6) for the diagonal sequence, with no simultaneous selection over all complex coefficients.
For either successful double model the upper limit of the displacement is at most
\[
  2d(P,P^{(a)})+
  d\big(P^{(a)}_{\rm left},P^{(a)}_{\rm right}\big)
  \le 4d(P,P^{(a)}).
\]
The two copies of \(P\) coincide by normal inclusion of \(M_H\).
Only fixed systems enter rank convergence before \(a\to\infty\).

On the union of \(N_l\) copies at \(i\) and \(N_i\) copies at \(l\), every fixed system before matching is a direct sum.
Its normalized ranks and its distances to the copied diagonal projections are the averages on the two halves.
The pattern tests and the errors of the monomial maps have the same property.
This proves the preceding displacement bound along any successful double sequence on the unions with \(\min(i,l)\to\infty\), allowing the matching to mix the halves.
Failure of either version of (7) would give arbitrarily large \(j\) and then arbitrarily large \(i\) or \(\min(i,l)\), respectively, admitting displacement above a fixed positive threshold.
Choose them to meet the successively longer finite tests and take the offending \(S_0\) before choosing the simultaneous matchings.
Conjugation invariance and \(S_0=(S_0S)S^{-1}\) bound its displacement by those of \(S_0S\) and \(S\) together, a contradiction.
The paired construction includes \(i=l\) since the union is a single model at each stage.

### A fixed list of coefficient projections

I checked [Polishchuk and Ryan, arXiv:2612.00906v1, Theorem 3.1 and its proof, pp. 6–7](../../literature/pdf/PR26--arxiv-v1.pdf#page=6), including the subspace specialization in Corollary 3.3.
Their symmetric distance uses interval lengths and is twice the one-sided defect between members of an orbit of finite-dimensional subspaces.
On the interval between the meet and join of the orbit they minimize the sum of distances to its members using discreteness.
This supplies the finite-dimensional comparison and attribution.
For the trace distance in C459 the existence of the invariant projection requires a separate argument.

For each fixed orbit projection \(Q\), minus the distance at \(V\) equals
\[
        2\operatorname{tr}(V\wedge Q)-\operatorname{tr}V-\operatorname{tr}Q.
\]
The join of the intersections lies under the intersection with the join, and trace is modular.
Hence this function and its finite orbit average are supermodular and continuous under monotone limits, since an intersection trace increment is bounded by the trace increment of \(V\).
In the complete projection lattice over \(E_B\), the loss of a finite join is at most the sum of its losses.
Taking tail joins of a sequence with summable losses and then their meet attains the supremum.
The join of all maximizers is again a maximizer.
It is fixed by the block permutations, so its distance to the copied projection equals the minimum average and is bounded by the maximum displacement in (7).
The copied projection itself is an admissible competitor.

For \(b_T\ge2\) blocks of shape \(T\), the common diagonal block minus the common off-diagonal block acts on each coefficient coordinate array in the sum-zero space.
Maps from this shape to other shapes have equal column blocks and vanish there.
Testing arrays \((v,-v,0,\ldots,0)\) shows that the difference is an orthogonal projection \(V_T\) over \(E_B\).
The change to repeated blocks vanishes on all these sum-zero spaces, leaving at most \(n|T|\) dimensions over \(B\) for the constant direction of each positive shape, plus \(n\) times the number of exceptional sites.
Division by \(2N_iN_l\) makes that cost vanish uniformly as \(\min(i,l)\to\infty\) for fixed \(j\).

Thus given \(\epsilon>0\), first fix \(j\) so the upper limit in the paired version of (7) is strictly below \(\epsilon/2\).
Then take \(I\) large enough for the final normalized distance to be below \(\epsilon/2\) for every \(i,l\ge I\).
It is half the sum in (8).
Increase \(I\) to control the finitely many positive block counts per site between \(p_T/2\) and \(2p_T\).
Fix \(i\ge I\) and take \(V^0\) from \((i,i)\).
For every \(l\ge I\) the list from \((i,l)\) satisfies \(d_i(V[i],V^0[i])\le2\epsilon\) by comparison with \(P_i\).
Each nonnegative coefficient rank in this distance is multiplied by at most four on changing from \(i\) to \(l\), and the exceptional blocks are zero in both lists.
This gives (9) after adding \(d_l(P_l,V[l])<\epsilon\).
The list for the limit depends on \(\epsilon,j,i\) alone.
No compactness, finite denominator or uniform bound on the complexity of its entries is needed.

### Passage through the wreath product

I checked the [lamp representation in C454](../../claims/Yin_C_A0454_v1.md#reading-the-finite-blocks-in-a-wreath-product) with the fixed \(V_T^0\) in place of its finite-dimensional limits.
The finite lamp configurations on a common finite support absorb the translated lamp parts of a finite test on a Følner set of positions.
This gives amenability of \(W\) even for finite \(A\).
At site \(x\) a lamp at \(y\) reads the character coordinate \(x^{-1}y\), hence the label at \(y^{-1}x\) after inversion of the indices.
The pattern indicators have finite character expansions.
The commuting factors here are the \(B\)-operator and the \(W\)-operator.
Within the latter, first test the position and shape, then translate by \(f'f^{-1}\) to send position \(f\) to \(f'\).
The test and translation need not commute.
The entries of \(V_T^0\) are bounded because the whole matrix is a projection.
Subgroup inclusion and finite sums and products therefore put the blockwise orthogonal projection over \(E_{B\times W}\).

For every fixed subgroup word, (5) permits replacement by its model using \(\sigma_l,\psi\) with vanishing rank error and bounded norm.
Each term contributing to a mixed diagonal trace uses finitely many label tests and site identifications and a fixed ordered product in \(M_B\).
Its coefficient trace is independent of \(l\), with no commutation required inside \(M_B\).
The pattern frequencies and the translation tests give precisely the expected diagonal trace in the lamp representation.
For a selfadjoint approximation \(Z\) of \(P\), splitting the squared error against \(P\) and \(I-P\) shows that clamping to \([0,1]\) cannot increase the error by the two scalar inequalities at the endpoints.
Uniform real polynomial approximation on the common norm interval for \(Z\) and its models with literal adjoints gives a bound of two.
Each resulting expression is fixed when applying (6).
Telescoping and Cauchy–Schwarz then pass the mixed traces to \(P_l,P\).
For \(D\) a difference of projections, \(I-(I-D^2)^k\) increases to its support since \(\|D\|\le1\).
Each fixed trace converges and is bounded above by the corresponding model rank.
Taking the lower limit in \(l\) first and then the supremum in \(k\) gives the upper bound \(9\epsilon\) on the limiting rank.

The embedding in (4) identifies \(H\cap B\) in \(B\times W\) with \(\psi(\ker\theta)\).
C417 (6) applies with normal subgroup \(B\) and amenable quotient \(W\).
The minimal projection distance for \(P\) is \(\operatorname{tr}P-2\phi(P,1/2)\), where \(\phi\) is the corresponding maximal value.
Equality of filtrations gives equality of the continuous value functions even at a tie.
The distance in \(E_H\) is consequently bounded by \(9\epsilon\) for every \(\epsilon\), independently of the varying extension.
Rank closedness gives \(P\) over \(E_H\).
For \(x\in E_G\cap U_H\) the first graph column is \((a,xa)^{\mathsf T}\), \(a=(1+x^*x)^{-1}\).
The full support of \(a\) gives \(x=(xa)a^{-1}\) in \(E_H\).

The double construction preserves \(B,H,\theta,\psi\) and the permutation tests for all elements outside \(H\).
Each finite subamalgam of the countably many copies embeds in a sufficiently high iterated double, preserving \(H\) and its complement.
Exhausting the finite lists in these subamalgams while forcing the sizes to increase gives the required models on their union.
Thus the proved intersection holds in the amalgam of copies itself.
This is the input of C417 (2), giving equality for \(H\le G\) and every assertion of (1), including algebraic tensor injectivity and the expected supports in every finite size.

### Direct products, cardinalities and graph groups

For countable \(B,K\) the model of \((b,k)\) uses the permutation of \(k\) and constant coefficient \(b\).
Take the restriction of the same sofic sequence to \(A\), repeating finite models if necessary.
Outside \(B\times A\) the permutation test holds because \(k\ne e\).
In (4) the tested pair is \(B\le B\).
When \(A\) is trivial the subgroup permutations can be taken to be the identity, and (5) permits exact replacement on \(H\) without affecting any fixed multiplication test.
This specialization of the criterion still requires the models off \(H\).

For arbitrary cardinalities take the graph projection of an element of \(E_\Omega\cap U_{B\times A}\) in the amalgam \(\Omega\) of countably many copies.
The approximating regular projections use a countable union of finite words.
The graph entries have countable Fourier support by square summability.
Include the coordinates of both lists in \(B_0,K_0\) and set \(A_0=A\cap K_0\).
Syllables outside \(B_0\times A_0\) remain outside \(B\times A\), proving the embedding of the smaller amalgam.
The graph lies over its rank closure by the same approximants and over \(M_{B_0\times A_0}\) by subgroup expectation.
Restriction preserves the determinant bound on every power of \(B_0\) and soficity of \(K_0\).
Splitting a Følner set into right cosets and taking a part with at most the average total boundary ratio gives amenability of \(A_0\).
The countable case of (2) and C417 (2) therefore put the graph over \(E_{B_0\times A_0}\).
Recovering the element and applying the test by copies to the original pair proves (2).

For \(A\) the image of \(H\) in \(K\), (2) equates the two ambient value functions on all \(M_H\) inputs.
Thus equality for \(H\) in either ambient group implies it in the other.
C417 (6) for the quotient \(A\) gives (3) in both directions.
When \(H\) also projects onto \(B\), conjugating by its lifts proves \(N=H\cap B\) normal in \(B\).
The map \(a\mapsto bN\), \((b,a)\in H\), is well defined by division of two lifts, multiplicative by multiplication of lifts and onto by the projection hypothesis.
Consequently \(B/N\) is amenable, and C417 (6) reduces equality for \(N\le B\) to \(N\le N\).

C417 part 2 applies to the connected graph with both incidences tested at every loop.
Its conclusions over the rank closures require no common bound on denominators.
The return to the original regular rings, the sum of additive nullity groups and the passage of \(D=R\) use rank closedness at each edge.
For torsion-free vertices with integral ranks, the edge ranks are integral by restriction and the nonzero regular ranks are at least one by C417.
Thus the sum is \(\mathbb Z\), excluding torsion since the averaging projection of a cyclic subgroup of order \(k>1\) would have rank \(1/k\).
I used [Lück and Linnell, Theorem 2.3(3)](../../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) with [R341 v3](Yin_R_A0341_v3.md#whole-finding) for the actual complex division ring, which gives the domain assertion.
Each finitely generated subgroup inherits these integral ranks, so its division and regular closures agree.
I used [C131 v1](../../claims/Yin_C_A0131_v1.md#which-rationality-is-detected) with the [independent check in R172 v2](Yin_R_A0172_v2.md#free-factors-sources-and-limits) for the unrestricted equation, retaining existential fractions and finite-rank witnesses for the same arbitrary affiliated input.

### Source coverage and limits

The source coverage is sufficient at these scopes.
I checked [C451](../../claims/Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) with [R393](Yin_R_A0393_v1.md#determinants-and-center) for the sofic example.
Finite products of permutation models detect nonrelations on a nontrivial coordinate.
The product of positive Gram eigenvalues is a positive integer by the characteristic polynomial, and the upper semicontinuous truncated logarithm with value zero at zero gives the required kernel-removed determinant bound.
For C458 I relied on the [reviewed argument](../../claims/Yin_C_A0458_v1.md#decision-reviewed-general-approximation) at the part 2 and spectral power interfaces above.
The comparison with Jaikin-Zapirain's Theorem 10.1 for sofic coefficient groups supplies no premise for arbitrary \(B\).
I accept the cited normal forms and division criterion at the edition-specific statement and application scopes of the indicated reviews.
I did not re-audit the complete external proofs or any formalization.
This finding gives neither integrality for a direct product from that of the factors nor a resolution of the universal questions in [A0001](../../tasks/Yin_T_A0001_v1.md#contract), [A0002](../../tasks/Yin_T_A0002_v1.md#contract) or [A0003](../../tasks/Yin_T_A0003_v3.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Coefficient descent](#coefficient-descent) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Coefficient descent](#coefficient-descent) | [Statement](../../claims/Yin_C_A0459_v1.md#statement) | All group and matrix quantifiers in (1)–(5), both directions of (3), the finite-site assumptions and the graph implications. |
| [Coefficient descent](#coefficient-descent) | [Argument](../../claims/Yin_C_A0459_v1.md#argument) | Whole proof, including simultaneous matchings for words of both parities, (6)–(9) at two sizes, the lamp limit, countably many copies, direct products of arbitrary cardinality and edge conditions. |
| [Coefficient descent](#coefficient-descent) | [General approximation](../../claims/Yin_C_A0458_v1.md#statement) | Part 2 for fixed rectangular word matrices with coefficient group B at each index, including the double and amplified sequences. |
| [Coefficient descent](#coefficient-descent) | [Reviewed general approximation](../../claims/Yin_C_A0458_v1.md#decision-reviewed-general-approximation) | The same rank conclusion and (3) for the two spectral approximations. |
| [Coefficient descent](#coefficient-descent) | [Rank closure and subgroup test](../../claims/Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Parts 1–3, projection approximation, lattice maxima, values at ties, countable amalgams, amenable quotients and graph groups. |
| [Coefficient descent](#coefficient-descent) | [Finite partitions](../../claims/Yin_C_A0454_v1.md#decision-reviewed-sofic-descent) | Fixed systems, diagonal choice, label frequencies, matching, repeated blocks, lamp representation, norm truncation and countable reduction. |
| [Coefficient descent](#coefficient-descent) | [Coordinate images](../../claims/Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) | Relative inverses, affiliated images and intersections of finite systems. |
| [Coefficient descent](#coefficient-descent) | [Subgroup inclusion](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Preservation of trace, support, rank and spectral measures. |
| [Coefficient descent](#coefficient-descent) | [Normal forms](../../claims/Yin_C_A0377_v3.md#normal-form-source) | Amalgam reductions and embeddings preserving the complement of the amalgamated subgroup. |
| [Coefficient descent](#coefficient-descent) | [Integral determinant bound](../../claims/Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) | Sofic coefficient groups and their finite powers. |
| [Coefficient descent](#coefficient-descent) | [Division criterion](../../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | Integral complex ranks in the torsion-free case and the actual division ring. |
| [Coefficient descent](#coefficient-descent) | [Unrestricted equation](../../claims/Yin_C_A0131_v1.md#which-rationality-is-detected) | All affiliated inputs with existential witnesses on the indicated finitely generated subgroups. |
| [Coefficient descent](#coefficient-descent) | [Finite orbit](../../literature/pdf/PR26--arxiv-v1.pdf#page=6) | Theorem 3.1, pp. 6–7, and its finite-dimensional specialization as comparison for the separately proved trace estimate. |
