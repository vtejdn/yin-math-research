---
author: Yin
---

# Independent review of the matching argument for singular denominators

## Finding

At 2026-12-26T18:08 UTC I independently reviewed the [statement](../../claims/Yin_C_F0643_v1.md#statement) and [whole argument](../../claims/Yin_C_F0643_v1.md#argument) of Yin_C_F0643_v1 as supplied for the decision of 2026-12-26T17:58.
I was the isolated reviewing agent and took no part in developing the proof.
I read the candidate, its specified fixed mathematical inputs and the relevant Task scope without prior findings, development discussion or author defenses.

**Verdict.** I find the two sufficient implications, the algebraic alternatives, the change of kernel representations and the examples justified.
I found no mathematical gap requiring repair at this scope.
Both convergence arguments retain signed separation for the nonconstant numerator.
Only the combined first prescription in the exact phase case dispenses with this condition.
The conclusion includes the indicated deterministic subsequences, arbitrary coupling of sizes, singular samples, weak convergence of the means and the stated centered potential modes.
It leaves the unrestricted rational question in Axis B open.

### The enlarged actions

Write \(\mathscr J\) for the stable power or the selected idempotent ideal.
The two matrix-unit identities in the candidate make \(\mathscr J U^{-1}\) invariant under left and right auxiliary units.
Thus a block can be isolated and placed in any slot, giving precisely the matrices with blocks in \(\mathcal T\).
For \(Z\) in this space, \((N_j\otimes E)Z=U L_{j,E}Z\) lies in its image by \(U\).
The substitution gives the reverse span inclusion.
Splitting into auxiliary blocks proves equality of the two unamplified dimensions.
For the drift assertion, a functional annihilating the amplified noise images continues to do so after precomposition with any left auxiliary unit.
Its product with \(U\) kills the image of each normalized noise generator.
Expanding leading drift generators as in the candidate therefore kills all words containing noise.
Their images span the input by \(\mathscr I\mathscr J=\mathscr J\).
This also proves the assertion for the smaller ideals.

On an active strict factor the amplified noises have zero common kernel.
Left multipliers giving identity there may be interpolated simultaneously on the inequivalent simple modules, since the endomorphisms are scalar and each isomorphic copy obeys the same relation.
When all strict factors are active, the resulting element with identity diagonal is invertible in the algebra.
After left multiplication by its inverse the identity is a sum of left multiples of normalized noises, so the stable power is the whole algebra.
The first diagonal block of the sum uses the blocks \((D_{j,r1}U^{-1})_{1r}\) as left multipliers of \(N_j\), summed over \(r\).
This gives a common choice on both summands in case 2.
For an isolated nonconstant idempotent the lifted products instead reproduce any middle generalized inverse when the marked coefficient has only its middle block.

In the identity drive the trace test on the copied equations contracts the row at each axis against every block of \(D'U^{-1}\) for \(D'\in\mathscr J\).
Arbitrarily many noise factors ensure that the corresponding input rows survive all common-kernel removals, and the substitution carries them to the required output rows.
The projection bound on the joint sparse supports separates their forces from the arbitrary omitted columns.
The least stretch isolates each axis, and a fixed basis bounds the restriction norm even when the unrestricted row has unbounded norm.
For the combined tuple the transpose gauge changes the omitted active ranges into the original ones.
The two required Gaussian groups are disjoint, and the deterministic phases preserve the masked column laws.
Intersecting the availability tests costs \(o(n)\) sites before exposing interior marks.

### The two-list obstruction

I checked the transport argument with the first tuple restricted to copies of this equal pair.
Its invertible substitution supplies the singular comparison, and the noise images span the output.
The scalar estimate on a fixed positive fraction and the sampling argument put every restricted output in the fresh span.
Thus arbitrary restricted source variations are killed by the projected old equations on the fresh rows.
The observability and localized inverse estimates concern the full second observation and its induced tuple, independently of the size of the first target.
No strictness of the entire first restriction is needed.

In the limiting equations take the last nonzero strict block on the second side.
For the corresponding components of \(R_l,D_i\), the kernel and range inclusions hold even at subunit pseudovariance because both noise products then vanish.
The product marginal of the site maps transfers the inclusions to the same site by taking essential spans.
Nonshrinking on the first kernel and strict expansion on the second range force both maps to vanish or both to be onto.
A noiseless second block would annihilate every first noise image through \(D_i\), forcing vanishing.
A nonzero second noise and the positive probability of surjectivity give surjectivity almost everywhere.
The joint kernel of the second noises is zero, so the row space of \(R_l\) equals the span of the rows of \(D_iP_j\) over noises before quotienting.
Product law makes the kernel fixed, and dimension equality identifies its full coefficient image with the fixed output kernel.
The same range argument on a proper equal subpair would contradict strictness on the second side.
This gives a strict first quotient.
Its amplified module is a subquotient of copies of the original representation, and \(\mathscr J^2=\mathscr J\) ensures that the images under \(\mathscr J\) span it.
The opposite type only needs to occur in the full opposite flag.

After taking fixed sections and truncating beyond the limiting essential bounds, good edges in both orders have vanishing errors simultaneously in the finitely many colors.
In a triangle based at \(r\), the multiplier is \(u_{ar,j}\bar u_{ab,j}u_{rb,j}\).
The reverse triangle conjugates it.
The reference pair intertwines strict tuples and is nonzero, hence invertible, so each active multiplier is a sign.
Comparison through a common neighbor gives the same multiplier for the input and output comparisons in each color.
The resulting pair intertwines the second tuple with itself, including its drift, so both maps are the same scalar times identity, of modulus one by any active color.
Consequently \(\rho_{il,j}=\sigma_j\lambda_l\bar\lambda_i+o(1)\) on all but \(o(n^2)\) edges.
Inserting the conjugate site phases in (1) contradicts separation.
The linear intertwining ranks exclude accidental equivalences at the retained levels.
Swapping orientations conjugates the edge data and inverts the equivalence.

The fresh row estimates use these restrictions through the two coefficient counts and the inclusion of the drift images.
Exact correction changes only target coordinates, hence preserves the annihilating equations.
The gain per changed site is \(b-d^2+1-s_0\) for the combined tuple of order \(d=2a\), or \(b-2a^2+1-s_0\) for both separate tuples.
The old nullity is still \(o(n)\), with the gauged second summand equivalent to the transposed evaluation in case 2.
The channel dimensions, sampling count and interpolation degree can still be fixed before taking \(n\) large, preserving the cited \(\exp(C(\log n)^3)\) cost.

### Selection, matching and recovery

At each independent pivot every later survivor has residual at most the pivot residual at that stage.
Back substitution in the successive orthogonal directions gives the bound \(2^{d_0}\) regardless of conditioning.
Padding still leaves order \(n^{d_0}\) lists.
For a deficient replacement minor of size \(r\), restoring the displaced site and completing the list costs at most \(O(n^{d_0-r+1})\) choices.
Dividing by the tolerated exceptional count gives the asserted \(O(\nu n^{d_0}/\omega)\) loss, including a fixed factor for all slots.
The tests on the whole array precede the choice of pool.
Vanishing larger minors at the regular test point vanish identically, including the zero-rank case by the entries themselves.
Cramer's rule needs only one denominator for all retained sites.
Its submean loss is \(O(w/g_1)\) in relative area and \(2^{d_0}e^{w+g_1/200}\le e^{g_1/100}\) eventually.

The stacked inclusions and extractions give width \((d_0+1)a\), independent of the number of axes.
Disjoint changes within each list give least stretch at least \(1/(3n)\).
Under (2) both candidate values satisfy the prescribed line relation, so \(\bar\lambda_l d_l=\sigma_j\bar\lambda_{h_k}\bar d_l\).
Thus the gauged drive is exactly \(\bar d_l N_j S_{h_k}\) with a common complex axis coefficient.
In case 1 the two identity drives can instead receive the two targets separately.
In both cases the action (4) is applied after summing the responses against the actual primary columns.
The targets \(c_{ik}K_j\) have norm at most \(C e^{g_1/100}\), with no division by a solution norm.
Solving each list subject to the restricted common equations and one additional row gives \(\ell(1,x)=1\) and \(\|x\|\le e^{g_1/30}\).
This gives (7) for each row with its own exceptional sites and one common kernel at the point.

For the other axes the separated prescription gives \(a=(A_*v)w_*^{\mathsf T}A_*\) in slot zero and \(c=0\) in the mixed estimate.
The two matching equations cancel the terms containing the unprescribed leaf responses in their original matrix order.
The remaining row pairs with \(Y_{h_0}^{\mathsf T}A_*v\), giving exactly (8).
The kernel matrices come from a fixed finite polynomial list and the observed columns have common denominator \(\Delta^2\) up to fixed field factors.

The eligible cuts can use one intensity by decreasing it to the common admissible value in the candidate construction.
The pool and scalar pivot counts force overlap even after excluding the selected sites.
Fixing the centers costs at most \(n^{d_0+1}\) and fixing the residues costs a constant.
A change on one star in several colors is still supported on its center rows and columns.
The modulus therefore fixes actual dimensions across each cube and each secondary exchange, leaving all Gaussian prefixes common.
The degree and unused positions are fixed by averaging before imposing success.
Independent partitions then give a product of uniform subset choices.
The box lower bound dominates the coincidence cost, and grouping within lists preserves the support condition.
The primary rank bound \(2(d_0+1)a\) suffices for both maxima.

The remaining event has polynomial mass on the secondary product.
Its exponent can be fixed before the secondary packet size and the resulting tolerances.
Each positive label uses only the comparison member and all permitted deletions.
The original member supplies (7), with the total number of exceptions below \(\kappa n\) for each row.
Division by the pivot cancels the disk height difference even when negative.
Subtracting the two tests and dividing by the distinguished weight costs at most \(6n\) times the single bound \(e^{8g_1}\).
The other coefficients are in the prescribed menus on one common pool.
Averaging the two area losses leaves at least half the pairs outside relative area \(4\epsilon_2+O(w/g_1)\).
The coordinate estimate with threshold parameter \(-9g_1\) gives error \(e^{19g_1}\), within the required budget.

The summable joint failure bound and the vanishing area of failed goodness suffice, since the uniform prescriptions hold eventually on the original samples.
Beyond the common space of arbitrarily small dimension fraction, reconstruction for the \(2a\) fresh probes costs \(O(a n^{16/100})\) dimensions.
The first projection is fixed before the probes, while the subsequent projection can use their observations.
The fixed cutoff bounds the next logarithm and the logarithmic cutoff controls the tail through the sublinear cutoff.
After the final enlargements the normalized sum vanishes locally in area measure.
The centered bounds in the middle comparison give vanishing oscillation, with the factor \(m\) corresponding to eigenvalue weights \(1/(mn)\).
The centered logarithmic kernels have bounded disk norms, giving the finite moment conclusions.

### Changing the kernel representations and testing the examples

In (10), projection onto \(\ker N_L^*\) forces \(V^*u=0\).
The adjoint projection onto \(\ker N_R\) forces the other border factor to vanish.
The solvability condition on the last row is \(Pc\perp B_R^*\ker N_R^*=K\), and the middle defect runs exactly through \(JL_0\).
At zero free input, \(Qy\in L_0\) implies \(Qy=0\), hence \(y\in K\cap K^\perp=\{0\}\).
The complementary square is invertible and independent of level, giving the claimed determinant by elimination.
The \(\xi\) variables and supplementary inputs use \(d_Y+(d_R-d_Y)=d_R\) extra columns, and the \(w\) constraints use \(d_X+(d_L-d_X)=d_L\) extra rows.
Thus no equality of \(q_L,q_R\) is needed.
The separate image rank changes are bounded by \(2p q_L^2,2p q_R^2\) per star, in addition to \(2q\) for the original nullity.

The auxiliary source pairings are with \(c+\mathcal D_L w\) and \(c'+\mathcal D_R\widetilde w\), including the correction at the restored site.
They give the same isometries and the two cross-member bounds.
The lifted pairing reduces to \(w_c^{\mathsf T}M_jv_c\) since the right first and left last components vanish.
The preliminary spaces kill the lifted kernel terms even for affine \(B_L,B_R\).
The new physical order changes only fixed counts in the visibility, deletion and cutoff arguments.
The original \(P^*K,JL_0\) are added on the respective sides at the end.
The two concrete embeddings follow by solving the kernel equations before changing the auxiliary system.

For the two-channel example the noise span contains \(E_{22},E_{12},E_{21}\), whose joint stabilizer fixes the drift unit.
The first two noises and their transposes have different common kernel dimensions.
The scalar free denominator has no shrunk subspace, and every odd alternating sample is singular.
In the four-channel example the first row and column units force scalar stabilizers, and the drift plus \(E_{22}\) supplies the indicated identity on the last three coordinates.
Every word with two noise factors vanishes on the separate triangular summand even with intervening drift generators.
Its nonzero marked coefficient obstructs (4) before reduction.
In the sparse example \(\rho=1-2\delta_n\), and two distinct isolation events have joint probability \((1-p_n)^{-3}\) times the product of their probabilities.
The stated variance estimate proves that the probability of singularity tends to one while leaving convergence undecided.

### Sources and limits

I checked the fixed project inputs below at the stated interfaces and the adaptations to this proof.
I found no missing substantive source for these steps.
I used the established project results within their hypotheses and did not independently audit their entire transitive literature or proof chains.
This finding addresses the supplied version alone and supplies no Task completion decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [F0643 statement](../../claims/Yin_C_F0643_v1.md#statement) | Both sufficient hypotheses, algebraic alternatives, kernel changes, limits and examples. |
| [Finding](#finding) | [F0643 proof](../../claims/Yin_C_F0643_v1.md#argument) | Whole argument through the examples, including all adaptations of the cited estimates. |
| [Finding](#finding) | [Channel actions](../../claims/Yin_C_F0643_v1.md#actions) | Stable powers, simultaneous multipliers and equation (4). |
| [Finding](#finding) | [Enlarged target](../../claims/Yin_C_F0643_v1.md#prescription) | Trace recovery of the enlarged space and the combined tuple with exact phases. |
| [Finding](#finding) | [Two lists](../../claims/Yin_C_F0643_v1.md#separation) | Simple quotients, synchronization of signs and two-list count. |
| [Finding](#finding) | [Smaller ideals](../../claims/Yin_C_F0643_v1.md#fewer) | Idempotent ideals, relevant sign tests and the absent-letter case. |
| [Finding](#finding) | [Primary sites](../../claims/Yin_C_F0643_v1.md#sites) | All-minor tests, selection, padding and disk continuation. |
| [Finding](#finding) | [Matching](../../claims/Yin_C_F0643_v1.md#matching) | Both orientations of (6), the extra row, cancellation and (8). |
| [Finding](#finding) | [Primary cube](../../claims/Yin_C_F0643_v1.md#selection) | Several centers and colors, residues, heights and exterior mass. |
| [Finding](#finding) | [Recovery](../../claims/Yin_C_F0643_v1.md#recovery) | Positive labels, prescribed coordinate, probe transfer and passage to the limit. |
| [Finding](#finding) | [Kernel representations](../../claims/Yin_C_F0643_v1.md#reduction) | Equations (9)–(10), projections, cutoffs and embeddings. |
| [Finding](#finding) | [Examples](../../claims/Yin_C_F0643_v1.md#tests) | The three tests of applicability and the stated limitations. |
| [Finding](#finding) | [F0012 v4 Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Scope of Moore–Penrose evaluation for a fixed rational realization. |
| [Finding](#finding) | [F0633 hypotheses](../../claims/Yin_C_F0633_v1.md#statement) | Array and single strict numerator assumptions. |
| [Finding](#finding) | [F0561 separation](../../claims/Yin_C_F0561_v1.md#statement) | Compatible signs for the active letters of the numerator. |
| [Finding](#finding) | [F0637 modes](../../claims/Yin_C_F0637_v1.md#statement) | Weak convergence, means and centered finite local powers. |
| [Finding](#finding) | [F0624 projection](../../claims/Yin_C_F0624_v1.md#pencil) | Physical pencil, determinant, probes, auxiliary widths and oblique projections. |
| [Finding](#finding) | [F0623 lifts](../../claims/Yin_C_F0623_v1.md#active) | Substitution, simple actions, trace quotient and nonzero pairing. |
| [Finding](#finding) | [F0424 strict tuples](../../claims/Yin_C_F0424_v1.md#pairs) | Noise margins, invertibility and scalar endomorphisms. |
| [Finding](#finding) | [F0490 density](../../claims/Yin_C_F0490_v1.md#density) | Simultaneous interpolation on distinct simple modules. |
| [Finding](#finding) | [F0626 lifted products](../../claims/Yin_C_F0626_v1.md#algebra) | Compatible lifts and action of the nonconstant ideal. |
| [Finding](#finding) | [F0626 trace test](../../claims/Yin_C_F0626_v1.md#linear) | Separation of sparse sources and detection of contractions by (7). |
| [Finding](#finding) | [F0626 fresh columns](../../claims/Yin_C_F0626_v1.md#rectangle) | Containment of the noise and drift images. |
| [Finding](#finding) | [F0626 correction](../../claims/Yin_C_F0626_v1.md#failure) | Duality and exact target-coordinate changes. |
| [Finding](#finding) | [F0626 count](../../claims/Yin_C_F0626_v1.md#variables) | Nullity bound and number of old variables per changed site. |
| [Finding](#finding) | [F0626 interpolation](../../claims/Yin_C_F0626_v1.md#rank) | Rank comparison for fixed coefficient lists and subexponential precision. |
| [Finding](#finding) | [F0631 prescription](../../claims/Yin_C_F0631_v1.md#statement) | Joint responses for the second axes under separation of the numerator. |
| [Finding](#finding) | [F0631 Gaussian ranges](../../claims/Yin_C_F0631_v1.md#gaussian) | Masks, availability, omitted and supplementary columns in both orientations. |
| [Finding](#finding) | [F0631 simple types](../../claims/Yin_C_F0631_v1.md#notation) | Faithful representation and identification of the amplified modules. |
| [Finding](#finding) | [F0631 scalar test](../../claims/Yin_C_F0631_v1.md#row) | Dependence on the two row restrictions and the phase lists. |
| [Finding](#finding) | [F0631 normalization](../../claims/Yin_C_F0631_v1.md#balanced) | Compact limiting observable tuple of the second observation. |
| [Finding](#finding) | [F0631 localized sources](../../claims/Yin_C_F0631_v1.md#observability) | Inverse estimates on restricted source sets for the second tuple. |
| [Finding](#finding) | [F0631 source transport](../../claims/Yin_C_F0631_v1.md#transport) | Variations in the restricted pencil, projection and count. |
| [Finding](#finding) | [F0631 input transport](../../claims/Yin_C_F0631_v1.md#inputs) | Diagonal site maps and passage to the input equation. |
| [Finding](#finding) | [F0631 limiting equations](../../claims/Yin_C_F0631_v1.md#graph) | Kernel and range inclusions, quotient, essential bounds and truncation. |
| [Finding](#finding) | [F0424 synchronization](../../claims/Yin_C_F0424_v1.md#triangles) | Reflected triangles and common-neighbor comparison for distinct strict tuples. |
| [Finding](#finding) | [F0631 fresh rows](../../claims/Yin_C_F0631_v1.md#fresh) | Coefficient estimate for the two enlarged targets. |
| [Finding](#finding) | [F0631 sampling](../../claims/Yin_C_F0631_v1.md#pilot) | Common sample and variable ranks of the row spans. |
| [Finding](#finding) | [F0631 interpolation](../../claims/Yin_C_F0631_v1.md#tables) | Uniformity for adaptive lists with the two coefficient counts. |
| [Finding](#finding) | [F0631 rank](../../claims/Yin_C_F0631_v1.md#rank) | Complementary equations and gain from exact changes. |
| [Finding](#finding) | [F0631 precision](../../claims/Yin_C_F0631_v1.md#precision) | Cost at most \(\exp(C(\log n)^3)\). |
| [Finding](#finding) | [F0633 probes](../../claims/Yin_C_F0633_v1.md#probes) | Physical site columns, height tests and the Gaussian pivot. |
| [Finding](#finding) | [F0637 area test](../../claims/Yin_C_F0637_v1.md#heights) | Fixed families, joint failure with goodness and disk integration. |
| [Finding](#finding) | [F0500 oscillation](../../claims/Yin_C_F0500_v1.md#oscillation) | Integrated deficit for the polynomial minors and scalar pivot. |
| [Finding](#finding) | [F0441 marks](../../claims/Yin_C_F0441_v1.md#statement) | Weight, cut and incidence bounds on each required color. |
| [Finding](#finding) | [F0441 candidates](../../claims/Yin_C_F0441_v1.md#sampling) | Admissible common intensity and support of both candidate values. |
| [Finding](#finding) | [F0633 primary comparison](../../claims/Yin_C_F0633_v1.md#primary) | Exposure order and disk bounds from the base heights. |
| [Finding](#finding) | [F0630 dimension labels](../../claims/Yin_C_F0630_v1.md#dimensions) | Star ranks and common images of the intersection of kernels. |
| [Finding](#finding) | [F0624 maxima](../../claims/Yin_C_F0624_v1.md#selection) | Rank bound, grouping and simultaneous determinant and cofactor selection. |
| [Finding](#finding) | [F0442 subsets](../../claims/Yin_C_F0442_v1.md#proof) | Independent subsets by partitioning ordered injections. |
| [Finding](#finding) | [F0442 box inequality](../../claims/Yin_C_F0442_v1.md#box) | Full product with common exterior variables and coincidence loss. |
| [Finding](#finding) | [F0636 mixed estimate](../../claims/Yin_C_F0636_v1.md#statement) | Stacked factors, common equations and permissible deletions. |
| [Finding](#finding) | [F0636 polynomial choices](../../claims/Yin_C_F0636_v1.md#choices) | Fixed finite list with degree linear in size. |
| [Finding](#finding) | [F0636 cancellation](../../claims/Yin_C_F0636_v1.md#cancellation) | Order of factors and both unprescribed leaf terms. |
| [Finding](#finding) | [F0497 ordered packets](../../claims/Yin_C_F0497_v1.md#statement) | Two replacements preserving a center label and one common pool. |
| [Finding](#finding) | [F0637 positive labels](../../claims/Yin_C_F0637_v1.md#cube) | Alternative-only tests, deletion union and packet count. |
| [Finding](#finding) | [F0635 coordinate estimate](../../claims/Yin_C_F0635_v1.md#statement) | Row and pair tests with polynomial choices, common denominator and fixed spaces. |
| [Finding](#finding) | [F0637 assembly](../../claims/Yin_C_F0637_v1.md#assembly) | Almost sure area and dimension losses and exhaustion. |
| [Finding](#finding) | [F0622 reconstruction](../../claims/Yin_C_F0622_v1.md#reconstruct) | Final quotient and recovery of the observed middle coordinates. |
| [Finding](#finding) | [F0633 finite probes](../../claims/Yin_C_F0633_v1.md#sketch) | Order of projections and control of the remaining leading singular values. |
| [Finding](#finding) | [F0623 logarithmic cutoff](../../claims/Yin_C_F0623_v1.md#statement) | Range through the required sublinear upper cutoff. |
| [Finding](#finding) | [F0623 source equations](../../claims/Yin_C_F0623_v1.md#certificates) | Two contraction maps and the isometries of (8). |
| [Finding](#finding) | [F0623 visibility](../../claims/Yin_C_F0623_v1.md#spread) | Detection without a norm bound on the auxiliary components. |
| [Finding](#finding) | [F0623 restoration](../../claims/Yin_C_F0623_v1.md#deletion) | Pairing (21) with distinct auxiliary systems and deletion counts. |
| [Finding](#finding) | [F0625 fixed cutoff](../../claims/Yin_C_F0625_v1.md#statement) | First index beyond twice the physical order. |
| [Finding](#finding) | [F0625 coordinate visibility](../../claims/Yin_C_F0625_v1.md#oblique) | Lower bound from a single coordinate of the projected solution. |
| [Finding](#finding) | [F0625 ordered grid](../../claims/Yin_C_F0625_v1.md#cube) | Paired equations across different members and the lifted functional. |
| [Finding](#finding) | [F0625 projection](../../claims/Yin_C_F0625_v1.md#last) | One common output space and removal of the represented kernel terms. |
| [Finding](#finding) | [F0621 middle criterion](../../claims/Yin_C_F0621_v1.md#statement) | Original spaces on the two sides, normalized positive logs and oscillation. |
| [Finding](#finding) | [F0510 centering](../../claims/Yin_C_F0510_v1.md#centering) | Weak convergence and bounded centered disk norms. |
| [Finding](#finding) | [F0385 v15 free injectivity](../../claims/Yin_C_F0385_v15.md#statement) | Finite free logarithm for the scalar nonshrunk examples. |
