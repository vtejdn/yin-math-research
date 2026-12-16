---
author: Yin
---

# Independent review of scalar minimization for arbitrary groups with the determinant bound

## Finding

At 2026-12-16T01:51 UTC I independently reviewed for Yin the entire [C731 v1 candidate](../../claims/Yin_C_A0731_v1.md#decision-initial) at Git blob `49da546d457d445fe7ba4dd89e1df5ee45bd67a0`.
I worked in a separate context and took no part in development or repair.
I received the fixed proposal, scope, contract versions and rules without drafts, development discussions, defenses or prior verdicts.
I formed and reported my initial findings from the candidate and the necessary mathematical inputs before consulting prior findings on those inputs.

**The argument establishes (1)–(15) with the stated quantifiers.**
Under \(D(G)\) one height works simultaneously for every size, real positive definite metric and parameter.
The lower bound on each abelian subgroup holds for the relaxation of any height on the ambient group.
The proof of (3) assumes the determinant signs on the two factors alone.
I use left convolution, the sum of canonical traces on matrix diagonals and zero omitted in singular logarithms throughout.

This is a Claim review.
The two-row estimate gives a restricted lower bound in [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract).
It leaves open the sign for all hyperlinear groups in [A0007 v4](../../tasks/Yin_T_A0007_v4.md#contract) and the product and characterization questions of [A0008 v2](../../tasks/Yin_T_A0008_v2.md#contract).

### Locating the minimizing projection

I checked the parts of [C730 v1](../../claims/Yin_C_A0730_v1.md#proof-of-scalar-minimization) used here at Git blob `451f45cec5bcc173345eb36bcb1de37cc9940879`, then checked the independent coverage of that same input in [R681](Yin_R_A0681_v1.md#finding).
The twist carries integral tests to integral tests and multiplies both dimensions and restricted logarithms by the permutation degree.
Dividing by that degree preserves all height axioms.
The tensor flip gives commutation, and the coordinatewise errors of the Cesàro averages tend to zero.
Successive cluster points in closed convex fixed sets suffice for each finite list, so compactness gives the simultaneous choice before choosing any metric.

For a positive definite metric the induced change on the quotient by a kernel applies \(C^{1/2}\) and projects off the transformed kernel.
Its logarithm is half the difference of the compression logarithms on the domain and kernel by triangular additivity.
This gives C730 (4) and hence weighted submodularity, with the two copies of the intersection contributing the same doubled logarithm \(d(I)\log 2\) in the kernel and the addition map.
Block projections stay contractive for matching block metrics, giving additivity of the infima.
At differentiability the two difference quotients force the dimensions of all approaching trials to the derivative.
The join and meet errors are bounded in sum by the original errors, so the gap of their dimensions tends to zero.
This bounds the rank distance, and summable tail differences on a subsequence give a projection limit in the rank closure.

Uniqueness under interleaving applies to conjugates and, on repeated blocks, to the twist and the direct sum.
A surviving coefficient is constant on its conjugacy class and forces the permutation of its label to be the identity for every finite action.
Square summability makes the class finite.
The finite conjugacy elements form a subgroup since each product has its class contained in the product of the two finite classes and inversion preserves finiteness.
Conjugation on each such class is itself a finite action, proving that the surviving subgroup \(A\) is abelian.
The subgroup expectation keeps exactly these Fourier coordinates.
The complex comparison of [C724 (2)](../../claims/Yin_C_A0724_v1.md#statement) applies, and \(D(G)\) gives the rank invariance required by [C725 (1)](../../claims/Yin_C_A0725_v1.md#statement).
Thus C725 (4) with \(K=\mathbb Q\) places every entry in \(E_{\mathbb Q}(A)\), without imposing a splitting of \(A\) or any bound on its torsion.

### Relaxation and conditional heights

Support approximation and rank continuity give convergence of the restricted kernels and images, since the kernel within \(W\) has projection \(P_W-s((TP_W)^*TP_W)\).
For a fixed \(T\), rank convergence with bounded norms gives convergence of Gram moments, and kernel traces converge by the rank bound.
Truncating the logarithm below and subtracting the truncated value at zero times the kernel trace gives continuous upper bounds decreasing to the omitted-zero logarithm.
Applied to a sequence realizing the relaxed height, this proves (4), including finiteness of both output heights and of the logarithm.
Simultaneous realizing sequences give submodularity and the upper bound on direct sums.
When the direct sum has finite height, (4) for a coordinate projection gives the reverse inequality and finiteness of each summand.
This covers infinite values too.

Successive coordinate images of restricted kernels give the scalar pivot indicators, whose sum is the fiber rank.
Meets, joins and complements preserve finite height here, so all ranks, the equality tests using intersections, and the restrictions to the indicated pieces are available.
In (5) the map on the two \(p\) summands has target Gram operator \(I_k+TT^*\) on \(p^k\).
The graph embedding has Gram operator \(I_n+T^*T\) on \(p^n\) with the same logarithm since the extra unit eigenvalues contribute zero.
Projection back to \(p^n\) is the inverse on the graph, with logarithm \(-g\).
The input height of the sum map is \(n\bar h(p)+h_p(V)+k\bar h(p)\), while the kernel and image heights total at least \(n\bar h(p)+g+k\bar h(p+e)\).
Subtracting cancels \(g\) and gives (5) with the indicated sign.
The support separation needs only the commutation of \(T\) with the scalar projections.

In (6) the join with \(p_j^n\) is \(p_j^n+W_j\) and the meet is the preceding partial sum.
For \(s\) pieces the sum in (7) equals
\[
  \sum_{j=2}^{s}(r_{j-1}-r_j)\bar h(p_j)+r_s\bar h(1)-r_1\bar h(0).
\]
Its sign uses only the rank order and nonnegativity.
No sign on individual conditional heights is used.

### The two powers

Over \(K\), coprimality gives the syzygy \((-Lz,Fz)\).
The two separate degree bounds in each variable give \(B_-\) exactly, also for zero widths.
At each nonzero prime, the minimum valuation of the coefficients of a product is the sum of the two minima by reduction of primitive factors over the residue field.
Consequently the integral kernel uses precisely the coefficient lattice \(I^{-m}\), including for nonprincipal \(I\).
The quotient in each successive enlargement by \(I^{-1}\) has cardinality \(\mathrm N(I)\) by the local lengths.
The kernel is primitive as an integer lattice since the image is torsion-free.

For an interior output index, subtracting any monomial exponent of either factor stays inside \(B\).
The row Gram compression thus has both full autocorrelations, equal after translation to the column Gram of \(S\) because scalar convolution commutes with its adjoint.
For multiplication by \(f\), at the coefficient \(a_0+\alpha\) every term except the leading one uses a strictly smaller weight than that of \(\alpha\).
Equal weights of distinct input indices therefore cause no recursion within a level.
There are \(O(N)\) levels with a fixed recursion bound per level, and the \(m\) iterations stay in boxes of side \(O(N)\).
This gives the stated uniform lower bound for the smallest singular value of \(S\).

Put \(a=b_+-b_-\).
There are precisely \(r-a=b_--\delta\) positive numerator eigenvalues after the first \(a\).
Interlacing pairs them with the first \(b_--\delta\) denominator eigenvalues.
Thus the upper bound in (9), divided by \(mb_0\), is \(O(m/N+m^2/N)\), tending to zero.
This count keeps the \(\delta\) zero eigenvalues out of the product.
On conjugate-compatible tuples complexification counts every embedding once.
Extend a basis of the kernel lattice and project the added vectors off the kernel.
Their projected volume times the positive singular product of \(R\) is the image covolume.
The kernel volume already contains the singular product of \(S\), so its logarithm is subtracted.
The remaining ideal term is \(+mb_-\log\mathrm N(I)\).
In dimension \(dr\) the cube has volume \(2^{dr}\operatorname{covol}\Lambda\), and the passage to the largest coefficient sum costs at most a further factor \(2\sqrt{dr b_+}\) over the covolume root.
Its logarithm is \(O(\log m)\), proving (8) even when the norm of the ideal is one.

### Exterior coordinates and descent

The graph chart at a coordinate with nonzero leading term expresses every normalized minor as a determinant of ratios.
The polynomial identities obtained by clearing that coordinate persist on the weighted curve, and the denominator stays nonzero eventually.
Taking the limit in the same chart proves decomposability over \(K\).
The norming functional preserves the leading monomial at each embedding.
Integrating first in the most significant variable and repeating the circle bound gives the claimed lower bound and integrability also for complex coefficients.
The constant case needs no integration.
Since \(I_0\subseteq I\) gives \(\mathrm N(I_0)\ge\mathrm N(I)\), the bound with \(I_0\) suffices.

In (11) a real place contributes the exterior norm and a conjugate pair contributes its square.
The local diagonalization measures the index in the saturation because the sum of the diagonal valuations is both the length of the quotient and the valuation of the ideal of maximal minors.
Scaling the exterior generator adds the logarithm of the absolute field norm to both terms.
The resulting integer lattices in the embedding space are primitive because their defining subspaces are \(K\)-linear.
Passing from the sum lattice to its saturation decreases covolume, giving the required direction of submodularity.
Discreteness of the exterior lattice in each rank gives attainment, and joins give a largest minimizer.
The common real metric makes the Galois action isometric.
Uniqueness fixes the largest minimizer, hence its reduced echelon coordinates are rational.
An extended primitive rational basis remains a basis after extension of scalars, giving the exact factor \(1/2\) in (10).

### An integral test on one orbit

In a finitely generated abelian group, rational functions at each torsion character form a field closed under the adjoint given by conjugating coefficients and inverting variables.
The conjugations commute on roots of unity and nonzero minors stay nonzero almost everywhere.
A scalar idempotent in each such field is constant.
On enlarging the subgroup, a nonzero exponent in the free coordinates of the original subgroup still gives an element of infinite order.
Its integral against a finite torsion character indicator vanishes by expanding the latter into a finite Fourier sum.
Hence those coordinates remain Haar distributed on each enlarged torsion character, and extending the field embeddings permutes the selected extensions of each original orbit label bijectively.
Rank approximation of \(e\) gives convergence in symmetric difference, hence convergence of the restricted measures against all bounded tests.
This proves the weight \(\tau(e)/d\) at each label, even for an infinite ambient torsion subgroup.

The ordered row variables separate every coefficient of \(u\) up to sign, giving content \(I\) for each determinant.
After straightening over \(K(X)\), a common divisor can use neither last row.
It divides all the maximal minors of the common rows, one independent of each specified column.
It therefore uses no row variables, including the case of the empty minor for \(r=1\).
Back over \(K[X,Y]\) any remaining factor divides every coordinate of \(u\), so coprimality holds there.
The two last rows alone provide at least two variables.
The only contributing assignments in the cyclic matrix use either all diagonal terms or the entire cycle, whose sign cancels the last row sign.
The determinant on orthonormal domain coordinates thus has modulus \(|H|/\|u\|_{I_n}^m\) before clearing denominators.

The powers of a generator of the finite character image span \(K\), so their integer span has finite index in \(O\).
The resulting integer \(D\) is fixed on the component, and multiplying one row contributes just one factor \(D\).
After separating the finitely many exponents, the nonzero coefficient at each embedding excludes only finitely many roots of unity.
The companion matrix then diagonalizes with simple allowed eigenvalues.
The two changes of basis have equal multiplicity \(mr\) because the source is restricted to the indicated subspace, even though its ambient width is \(mn\).
Their determinants cancel exactly.
The restricted maps have full fiber rank almost everywhere on \(e\), giving injectivity and dense image there.
The logarithms are integrable by the circle formula for the numerator and any nonzero exterior coordinate for the denominator.
Only the coefficient sum before specialization is used for the upper bound, so neither the growing degree nor the conditioning of the diagonalization enters (13).

After division by \(mL_0\), (5) and (13) give the constant rank term of (12) and \(2\tau(e)\) times the difference between the mean Euclidean logarithmic norm and \(d^{-1}\log\mathrm N(I)\), up to a vanishing error.
Adding \(\ell_V(C)\) replaces the Euclidean norm by the metric norm exactly, so (10) gives (12).
When \(r=0\) the conditional height is zero and \(b_C(0)\le0\).

### The limit, free sum and entropy

The rank error dominates the measure of the exceptional set.
On each exceptional piece a full rank coordinate map has singular values at most one, and (4) ensures its restricted logarithm is finite.
The compression logarithm is bounded below by \(-n\tau(e)\max(0,\log\|C^{-1}\|)\).
Applying (6) and (7) to good and exceptional pieces together leaves at most the stated error, since multiplying \(b_C(0)\le0\) by the measure of the good set increases its value.
Letting the error go to zero at each fixed metric and then rescaling gives the relaxed abelian bound for every real \(t\).

At the minimizing projection the relaxed height is at most the limiting height along the approaching trials.
The latter limit exists by continuity of the trace logarithm of the compression extended by the identity off its support.
This gives the lower bound in (1) at differentiability points.
The primitive integral embedding and its integral left inverse force the scalar height to equal the logarithmic covolume, giving the opposite inequality.
Both envelopes are \(n\)-Lipschitz, proving (1) everywhere.

For (2), intersection with \(S_t\) can only improve a restricted trial by submodularity.
The resulting upper difference bound integrates up to the common cutoff, giving equality for the unrestricted envelope.
For \(S=S_0\) and \(K=S\cap\ker X\), inverse compression followed by the Schur complement at \(K\) bounds the logarithm difference below by \(J_C(K)-J_C(S)\), using the integral map inequality on \(S\).
Since \(S_t\subseteq S\) for \(t\ge0\), the difference of the integrated dimensions is exactly the required integral of ranks.

In C730 (10) the two Gram matrices are free over the scalar matrix algebra and the expected resolvent gives real metrics.
The identity \(E(A_i(T+sI)^{-1})C=H_{3-i}-sI\) forces the private rows and columns of the latter difference on \(E_{3-i}\) to vanish.
The private pivots cancel and the two derivatives on shared coordinates pair with the same \(c^{-1}\).
Concavity thus permits the equal split \((c+sI)/2\).
By (1) both groups use the same scalar flag on the common coordinates.
The stacked restriction has rank at least \(n_1+n_2+d(S_t)-d(\ker T)\) below \(-\log s\).
Integration cancels the two private terms and the full scalar trial leaves \(-n_0\log 2+\log\det(I+sc^{-1})\) after removing the kernel logarithm.
Bounded spectral convergence gives the common compression of the expected kernel projection in the limit of \(sc^{-1}\).
Its spectrum lies in \([0,1]\), where \(\log(1+x)\ge x\log 2\).
Monotone convergence on the positive spectrum gives (3), with half the loss on the stacked map.
Disjoint rows follow directly by padding over the factors when \(n_0=0\).

For (14) the increment \(r_j\) occurs for a length \(-\lambda_j-u\) after shifting by \(u<-\lambda_l\).
The shift cancels because the increments sum to \(d(W)\), and the equalities at the ties telescope to the full Gram logarithm.
The balanced test on all complex subspaces applies in particular to the rational flag.
The partial sums of \(r_j-\rho k_j\) are nonpositive and end at zero, giving (15) against increasing slopes.
For \(n\ge1\) the missing term is \(nH(\rho)/2\), including zero at the two endpoints.
The diagonal realization of the order-two example has a primitive coordinate line of length one and \(\rho=1/2\), confirming the stated obstruction for that prescribed height.

### Reuse and source attribution

I checked the independent relationships and versioned bindings for the inputs below.
For [C676](Yin_R_A0627_v1.md#finding), [C675](Yin_R_A0626_v1.md#finding), [C515](Yin_R_A0458_v1.md#finding), [C725](Yin_R_A0676_v1.md#finding), [C712](Yin_R_A0663_v1.md#finding), [C471](Yin_R_A0416_v1.md#finding), [C475](Yin_R_A0417_v1.md#finding), [C566](Yin_R_A0511_v1.md#finding), [C706](Yin_R_A0657_v1.md#finding), [C692](Yin_R_A0643_v1.md#finding) and [C693](Yin_R_A0644_v1.md#finding) I reproduced the recorded candidate blobs by restoring the initial selections and omitting the later decisions.
For [C724](Yin_R_A0675_v1.md#finding) this also required restoring “finite” before “groups of frequencies” in the introduction.
For [C718](Yin_R_A0669_v1.md#finding) it required restoring the shorter reference to (2) before (9).
The commutation condition retained in that review holds automatically for the scalar indicators here.
For C417 I checked the operations against the [dated v1 finding](Yin_R_A0359_v1.md#rank-filtrations).
I reuse only the unchanged arguments at the interfaces checked above.

I checked the following sources for the indicated uses, without a new full review of their proofs.

* The [relative inverse conventions](../literature/JZ19/Yin_U001.md#regular-closure-definitions), [support products](../literature/HS07/Yin_U001.md#affiliated-logarithms), [traced derivative](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) and [subordination (3.7)](../literature/BBL21/Yin_U001.md#upper-half-plane-subordination-without-a-kernel-hypothesis) apply at the scopes recorded there.
  At \(s>0\) passage to the negative real resolvent is in norm and needs no assumption on the expected kernel.
  For the fixed point and absorption arguments I use the [source checks in R681](Yin_R_A0681_v1.md#sources-and-earlier-coverage), including the distinction between commuting maps and group actions.
* [Anantharaman and Popa, Example 1.3.8 and proof of Proposition 1.3.9](../../literature/pdf/AP18.pdf#page=15) give the abelian Fourier model and the conjugacy calculation.
  [Deninger, arXiv v1, pp. 1 and 4–5](../../literature/pdf/Den09.pdf#page=1) and the [circle formula in U001](../literature/Den09/Yin_U001.md#mahler-measure) apply to nonzero complex polynomials.
  I use Haar integration and the root formula verified in [R511](Yin_R_A0511_v1.md#integrability-and-the-group-trace), avoiding both the height normalization issue on p. 1 and any integration of a kernel atom as \(\log 0\).
* [Hungerford, II.2.1](../../literature/pdf/Hun74.pdf#page=102), [III.6.14](../../literature/pdf/Hun74.pdf#page=190) and [V.3.8](../../literature/pdf/Hun74.pdf#page=286) apply to the finitely generated abelian decompositions, unique factorization over a field and extension to cyclotomic splitting fields.
  I accept the arithmetic inputs checked in [R416](Yin_R_A0416_v1.md#sources-and-limits), including the [local valuation rings](../literature/The26b/Yin_U001.md#local-valuation-interface) and finite quotient decomposition.
  [Vaughan, Theorem 3.8](../../literature/pdf/VauND.pdf#page=4) is Blichfeldt's principle in the real span of the image lattice.
* The comparison in (9) is the first inequality of [Meckes, Theorem 3.11, p. 24](../../literature/pdf/Mec19.pdf#page=24) at ascending index \(b_--i+1\), after reordering the coordinates.
  The last display proving the other inequality in the notes uses \(n-k+1\) in the smaller space where the dimension should be \(m-k+1\).
  The first inequality and the direct intersection argument here are unaffected.
* For attribution, [Regev and Stephens-Davidowitz, arXiv v6, §§2.1 and 2.4, Lemma 2.4 and Proposition 2.5(1),(3)](../../literature/pdf/RS24--arxiv-v6.pdf#page=12) give the sublattice inequality and the canonical filtration.
  The first applies in the real embedding lattice, and the slopes in (14) use twice the ordinary logarithmic covolume per rank.
  The constant case of (10) also follows from [Bost and Chen, arXiv:1203.0216v1, §§1.2–1.3, pp. 3–5, Proposition 1.2](https://arxiv.org/pdf/1203.0216v1#page=5).
  For the extension of \((\mathbb Z^n,C)\) to \(O\), (11) is the negative normalized Arakelov degree of the saturated submodule.
  Taking a largest-rank maximizer of that degree selects a vertex of the upper polygon, whose slopes and filtration are preserved under extension by their (1) and (3).
  These comparisons identify established parts of the local argument and supply no assumption about polynomial tests or arbitrary group heights.

I found no remaining substantive source gap for the uses reviewed here and make no priority claim.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0731_v1.md#decision-initial) | Fixed proposal at the specified blob and all selected mathematical inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0731_v1.md#statement) | All quantifiers, groups, subspace domains, height choices, trace conventions and (1)–(3). |
| [Finding](#finding) | [Twists](../../claims/Yin_C_A0731_v1.md#the-abelian-subgroup-that-remains-after-the-twists) | Simultaneous fixed height, projection limits, abelian subgroup, both field comparisons and transfer. |
| [Finding](#finding) | [Heights](../../claims/Yin_C_A0731_v1.md#heights-in-the-rank-closure) | Full proof of (4)–(7), rank tests, graph costs, copies and partition order. |
| [Finding](#finding) | [Two powers](../../claims/Yin_C_A0731_v1.md#a-small-polynomial-in-the-ideal-generated-by-two-powers) | Equations (8)–(9), ideal kernel, zero count, interior compression, inverse estimate and volume. |
| [Finding](#finding) | [Exterior coordinates](../../claims/Yin_C_A0731_v1.md#a-lower-bound-from-a-plücker-vector) | Equations (10)–(11), circle averages, local indices, submodularity and descent. |
| [Finding](#finding) | [Test](../../claims/Yin_C_A0731_v1.md#a-test-matrix-for-one-component) | Equations (12)–(13), orbit measures, contents, common minors, cyclic sign, denominator and specialization. |
| [Finding](#finding) | [Rank limit](../../claims/Yin_C_A0731_v1.md#passing-to-an-arbitrary-abelian-rank-limit) | Good and exceptional pieces, finite heights, metric loss and all parameters. |
| [Finding](#finding) | [Entropy](../../claims/Yin_C_A0731_v1.md#the-loss-in-the-entropy-test) | Equations (14)–(15), shifted flag, balance, endpoint conventions and order-two example. |
| [Finding](#finding) | [C730](../../claims/Yin_C_A0730_v1.md#statement) | Definitions and use of the common scalar minimum in the two inequalities. |
| [Finding](#finding) | [C730 minimization](../../claims/Yin_C_A0730_v1.md#proof-of-scalar-minimization) | Equations (4)–(6), block additivity, unique rank limit, rational trials and scalar nesting. |
| [Finding](#finding) | [C730 twists](../../claims/Yin_C_A0730_v1.md#a-common-choice-for-twists-by-finite-representations) | Common fixed height for all permutation twists under the sign alone. |
| [Finding](#finding) | [C730 integrals](../../claims/Yin_C_A0730_v1.md#the-integral-inequalities) | Both bounds under scalar minimization alone. |
| [Finding](#finding) | [C730 free sum](../../claims/Yin_C_A0730_v1.md#a-bound-depending-only-on-the-common-coordinates) | Proof of (9) through (10)–(13) for the stated integral rows. |
| [Finding](#finding) | [C730 lattices](../../claims/Yin_C_A0730_v1.md#integer-bases-and-a-finite-group-example) | Primitive extensions, kernel volume and the order-two diagonal height. |
| [Finding](#finding) | [C724](../../claims/Yin_C_A0724_v1.md#statement) | Complex filtration comparison (2) for arbitrary abelian subgroups. |
| [Finding](#finding) | [C725](../../claims/Yin_C_A0725_v1.md#statement) | Rank invariance under the determinant sign and (4) over the rationals. |
| [Finding](#finding) | [C676](../../claims/Yin_C_A0676_v1.md#statement) | Height existence, condition 2, submodularity, compactness and translations. |
| [Finding](#finding) | [C712](../../claims/Yin_C_A0712_v1.md#approximating-invariant-subspaces) | Rank balls and the truncation proof of upper semicontinuity specialized to the rational setting. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#operations-and-limits) | Supports, relative inverses, approximation and lattice continuity. |
| [Finding](#finding) | [C471](../../claims/Yin_C_A0471_v1.md#paying-only-for-the-denominator-ideal) | Local rings, quotient sizes and embedding volumes. |
| [Finding](#finding) | [C475](../../claims/Yin_C_A0475_v1.md#a-multiplier-balanced-at-the-embeddings) | Lattice difference under strict volume excess. |
| [Finding](#finding) | [C566](../../claims/Yin_C_A0566_v1.md#logarithms-on-finitely-generated-subgroups) | Successive one-variable argument through the leading coefficient. |
| [Finding](#finding) | [C718](../../claims/Yin_C_A0718_v1.md#component-matrices-and-orbits) | Component ranks and Galois descent with the required commutation. |
| [Finding](#finding) | [C718 symmetry](../../claims/Yin_C_A0718_v1.md#the-symmetry-of-the-finite-data) | Conjugation of finite character labels and preservation of weights. |
| [Finding](#finding) | [C706](../../claims/Yin_C_A0706_v1.md#decision-reviewed-rectangular-monomials) | Factorization reference only. |
| [Finding](#finding) | [C692](../../claims/Yin_C_A0692_v1.md#statement) | Balance and entropy requirement for a restricted height. |
| [Finding](#finding) | [C693](../../claims/Yin_C_A0693_v1.md#statement) | Comparison with the stated free product criterion. |
| [Finding](#finding) | [C675](../../claims/Yin_C_A0675_v1.md#maps-between-subspaces) | Logarithmic products on supports in the change of metric. |
| [Finding](#finding) | [C515](../../claims/Yin_C_A0515_v1.md#the-logarithm-of-a-free-sum) | Subordination and the traced logarithm identity for the two bounded positive matrices. |
| [Finding](#finding) | [Interlacing](../../literature/pdf/Mec19.pdf#page=24) | Theorem 3.11 for the interior compression, first inequality. |
| [Finding](#finding) | [Lattices](../../literature/pdf/RS24--arxiv-v6.pdf#page=12) | Lemma 2.4 and Proposition 2.5 for the sublattice comparison and scalar flag. |
