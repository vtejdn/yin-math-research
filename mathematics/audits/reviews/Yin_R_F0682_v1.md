---
author: Yin
---

# Independent review of the almost sure comparison with subexponential prescription costs

## Finding

At 2026-12-26T22:23 UTC I found the full [statement](../../claims/Yin_C_F0678_v1.md#statement) and [argument](../../claims/Yin_C_F0678_v1.md#argument) of Yin_C_F0678_v1 mathematically supported, including the example.
The finding covers alternative 1 with the law criterion and alternative 2 with either permitted phase hypothesis.
There is no outstanding proof obligation for this Claim under those assumptions.
The result gives sufficient conditions for the Moore–Penrose convention in Axis B.
It leaves the general boundary of that question open.

I reviewed the candidate of 2026-12-26T22:16 as a separate agent for Yin, with no role in its development.
I received the fixed candidate, the scope of its mathematical inputs and the review instructions, then inspected the indicated Task scope and the fixed inputs as used below.
I had no development discussion, author defense or prior finding on the candidate.
I checked the interfaces of established project results and the changes to their arguments here.
This finding does not re-audit all their antecedents or certify Task completion.

### The inverse and the two ways to obtain the first equations

In the [bordered equations](../../claims/Yin_C_F0621_v1.md#border) ordered as \(Q^*,M_z,Q^*\), undoing the triangular changes sends an injected middle column to a source with zero last block.
In the last equation, projecting onto \(\ker Q\) forces the coefficient of the entire Gaussian border to vanish by transversality.
The first block of the source is immaterial for this conclusion.
The transpose uses the opposite transversality in reversed order.
Thus the actual unbordered equations in the changed coordinates have the raw sitewise sources, with inputs retained on all sites.
For arbitrary primary drives the ordinary equations allow both border lists as correction ranges.

The identification with the completed inverse is needed only on the final common complement.
There the first block of the pulled-back source lies in \((\ker Q)^\perp\), and the last solution component in \(\ker Q^*\) drops out of the changed middle extraction.
The missing partial isometry term also disappears by the kernel exclusions.
The initial rank bound follows already from the projected matrix since multiplication on either side cannot increase rank.
Indeed the principal submatrix on the constant channels in the changed middle matrix has nullity \(o(n)\) by the constant diagonal blocks, triangularity and the rank \(O(k)\) completion.
Any null vector of the complementary inverse block maps injectively into this kernel by applying the full inverse to its zero extension.
In particular no identity between the uncompressed initial inverse and the completed inverse is required at moving kernels.

In alternative 1 the construction of pure units applies to whole noisy equivalence classes, including constant classes shared between groups.
Its triangular changes preserve the groups and induce the required middle changes.
The final multiplicity adjustment at one entry per selected class applies in these separate bases.
For the exact signed option the [simultaneous bases of (S4)](../../claims/Yin_C_F0653_v1.md#signed) suffice, with the [inverse corners (S9)–(S10)](../../claims/Yin_C_F0653_v1.md#recovery) and the [cutoffs in those bases](../../claims/Yin_C_F0653_v1.md#cutoffs).
No extra scalar normalization of the signed noise entries is needed.

For the first alternative put \(B_b=D_b A_b C_b\) in the primary color for \(b\).
At each regular level this upper triangular matrix has equal nonzero diagonal entries, uniformly bounded away from zero on the retained compact patches.
The [inverse in the corner](../../claims/Yin_C_F0647_v1.md#pivots) belongs to the stable ideal by a finite geometric sum using the pure selectors.
In particular
\[
  D_b A_b(C_b B_b^{-1} C_{b,k}^{\mathsf T}R_2)
     =C_{b,k}^{\mathsf T}R_2 .
\]
The corresponding output multiplication recovers the opposite rows.
The two visibility estimates thus use the ordinary equations with the same masked probes, also when the class is constant.
Concatenating the placements before selecting the sites ensures that the minor comparison gives the same coefficients for an entire stack.
Each term of \(M\) then needs just a multiple of \(R_1 C_{b,k}D_b\) in the output-to-input target.
The transposed ideal gives the corresponding terms of \(N\).
On separate groups one prescribes each map and zero on the other orientation.
The common equations restrict to each group and the resulting directions add.
The two sums give \(H_* M x_i=H_*x_i\) and \(y_i N H_*=y_i H_*\).
Only the primary color of \(b\) has to see its chosen entry.

In alternative 2 the sum of the nonconstant output selectors fixes the raw forcings and lies in the stable output ideal, also for the combined signed tuple.
The marked coefficient is nonzero on the stable input ideal by its diagonal action.
With \(r=e^{-v_n}\), the separation and the Gaussian distance threshold in the sparse estimate both contain \(r\).
Their ratio costs a power of \(n\), and the number of affine regions is independent of \(r\).
The capped sum in (2c) still has a fixed margin above \(2\log n\) before the small row losses, allowing summation over sizes, supports and the probe lists.
The positive quantile costs \(O((v_n+\log n)\log n)=o(g)\) in logarithms.
The iterated forcing identity adds \(O(\log n+\log(1+\max_j\|W_j\|))=o(g)\) when the diagonal bound is imposed.
Under (2b) only the marked equation on an ordinary row is needed, with bounded diagonal and all inputs retained.
This also accounts for the specified exceptions for negative signs.
The volume comparison loses only a fixed multiple of the quantile loss in addition to the minor deficits and the \(g/10^5\) submean allowance, since the rank is fixed and \(w=o(g_0)\).
This yields (T) at the claimed \(e^{g/500}\) cost.
In the signed equations the transpose weight on a primary axis is the same scalar drive with the sign already in its coefficient.
Both blocks of (T) are therefore realized by a single prescription.

### Uniformity in the level and the member

The ideal generated by the selected selectors is idempotent and contained in every noise power.
On simple factors it acts nontrivially exactly on the selected classes.
The full stable power sees every noisy type.
The opposite target interchanges input and output by transposition of the substitution.
Thus the finite list of tests in the law hypothesis covers [the two prescriptions (4)](../../claims/Yin_C_F0675_v1.md#statement), including noisy constant factors and the [reversed use with conjugate gauges](../../claims/Yin_C_F0674_v1.md#reverse).
The empty minimum is one.
The fixed power \(L\) can be bounded after fixing the axis widths, independently of the rank fraction \(\alpha\).
This order is essential.

For any fixed small logarithmic allowance per size, choose \(a>0\) so \(10^5La\) uses less than half that allowance.
At almost every level on the [common event](../../claims/Yin_C_F0676_v1.md#equivalence), a rational \(\alpha>0\) works eventually at this exponent.
Decreasing \(\alpha\) enlarges the set of such levels.
At fixed \(\alpha\), increasing the deterministic start enlarges the set where the inequality holds throughout the tail.
Bounded convergence in sample and area, followed by Markov's inequality, thus gives the required deterministic fraction and start for any prescribed area and probability losses.
The simultaneous prescription theorem applies at this fixed fraction.
Taking summable tail failure probabilities at decreasing allowances absorbs \(2^{20}(\log n)^3\) as well.
The same tail choice for a random \(o(n)\) diagonal logarithm gives a deterministic eventual majorant \(u_n=o(n)\).
Increasing \(g\) to dominate \(g_0\) and \(\sqrt{nu_n}\), and treating the deterministic iteration loss likewise, preserves \(g=o(n)\).
These choices need no independence across sizes or common rank fraction for every level.

Under the law criterion the disk cost test can use the member's defect and the uniform identity-drive implication.
It is shared by the probes.
Bounded overlap charges disks failing the relative allowance once, with area at most a fixed multiple of the bad area divided by that allowance.
On the remaining disks the test is part of the measurable event before taking sections.
The primary sites can be chosen from their separate positive fractions in alternative 1 and from the large common pool in alternative 2.
In the latter case the all-site quantile leaves a positive fraction of choices at each selection even after the pool omissions.
Pigeonholing fixed sites and \(k\) costs at most \(O(n^{h'+1})\).
The primary stars at common \(k\) have fixed slots and rank at most \(2dh'\) in combination.
Taking the fixed cofactor powers therefore leaves a bounded primary degree.
The grouping and simultaneous maxima leave a secondary section of inverse polynomial probability with no discretization of the costs.

The second homogeneous equations at a member precede the choice of a change.
All allowed deletions are covered by a finite union, and the unknown leaf responses cancel without postselected leaf constraints.
In particular the argument uses no union over [arbitrary assignments to fresh rows](../../claims/Yin_C_F0631_v1.md#changes).
If the total site fraction lost on passing levels is \(\delta\), summing the failed relative areas over centers gives at most \(n(\delta+\lambda)\).
The number of centers missing a label allowance \(\epsilon_2\) is at most \(n(\delta+\lambda)/\epsilon_2\).
Both ordered replacements have the positive label at the distinguished center.
Their combined area loss per pair is at most \(2\epsilon_2\), so half the pairs still work off relative area \(4\epsilon_2\) in addition to the base losses.
This argument uses the tests of each member separately.
The ordered packet and marked observation exceptional probabilities fit below the retained section probability.
The \(n^{-6}\) disk and point bound is summable after integration and the polylogarithmic union, and averaging within each disk suffices for a successful half of the probes.

### The coordinate and the two logarithmic scales

Both first constructions permit one further common row \(u\) at the point, before counting center exceptions.
The cost \(e^{g/500} e^{g/10^5}\) times fixed factors fits \(e^{g/100}\).
A vector with \(ux=0\) gives
\[
  (1,u)D_g\binom{1}{x}=1,\qquad
  \|D_g\binom{1}{x}\|^2\le 1+e^{-g/50}.
\]
Thus every such row passes the lower test at \(g_0\) except on its own small set of centers.
The kernels themselves are independent of \(u\), the chosen vectors and the changed leaves.
They use a fixed finite list of polynomial equations of degree \(O(n)\) after clearing denominators.

The derivative of each evaluated pairing in the first direction vanishes at the base.
Consequently in the mixed derivative of a polynomial the terms differentiating two entries vanish, and the two unwanted leaf responses cancel with the matching equations before taking absolute values.
For the linked directions the two weights in [the paired identity (9)](../../claims/Yin_C_F0655_v1.md#second) stay in one sum.
In particular the reverse edge contributes its sign and the transpose block of the prescribed map contributes the partner sign.
This gives the required paired insertion even for a fixed point or an absent partner.

The height loss on the primary cube stays at \(g_0\).
The bound \(e^{t+5g_0}\) on the relative derivative factor, the second cost \(e^{g/100}\) and fixed factors fit \(e^{t+7g}\).
Subtracting and dividing costs at most \(6n\).
The pairing of \(D_g\xi\) with \(D_g^{-\mathsf T}Y\) is the original bilinear pairing.
On the new unit ball the additional loss is at most \(e^{g/50}\), which takes \(e^{t+9g}\) below \(e^{t+10g}\).
The zeroth coordinate is unchanged.
Both matrix lists and columns retain their degrees, and the coefficient menus for the pool do not change.
Applying the [coordinate result](../../claims/Yin_C_F0635_v1.md#statement) at parameter \(-t-10g\) gives \(e^{t+10g+10g_0}\) with its original family and dimension counts, irrespective of the sign of \(t\).

After division by \(\sigma_p\) the bound is at most \(e^{22g}\).
At threshold \(e^{40g}\) the rational filter gives \(e^{-18g}/2\) on the tested tuple.
Its mesh error on a tuple of norm at most \(n\) adds at most \(n e^{-g_0}\), so the total is below \(e^{-g_0/2}\).
The fixed parameter count and \(g_0 l_n\ge n(\log n)^3\) cover the individual menus of size \(\exp(O(n\log n))\).
The sparse input argument here uses the ordinary equations and the coordinate minor of order \(l_n+\dim V'+1\).
Its logarithmic losses are \(O((\log n)^2+(l_n+\dim V'+1)\log n)=o(g_0)\).
The earlier iteration using \(v_n\) is absent at this step.
Thus the coefficient bound \(e^{42g}\) holds for the sitewise force without putting tested probes in the omitted ranges.

The first coefficient recovery uses a fixed number of weight coordinates.
For each possible sum of the corresponding individual spaces, the second recovery uses a leading output space of dimension \(O(l_n)\) fixed before the probes.
In the signed calculation each weight misses the group supplied by its leaf term, so the resulting polynomial is still multilinear in the original independent groups.
With \(\lceil(\log n)^{22}\rceil\) tuples the mesh and small-ball estimates at \(g_0\) cover the subsets and all these possibilities.
The eventual projection may depend on the tuples.
Beyond the common part the dimension is \(O((\log n)^{22} n^{16/100})=o(n)\).
The intermediate leading spaces need no inclusion there.
The allowed final sums form a finite family independent of the positive floor, so choosing the floor by the expected area of nonzero small values also handles zero norm.
Decreasing the dimension and area allowances on a countable exhaustion retains the one-event assertion.

For the other endpoint one exchanges the two orientation lists and transposes their roles, or interchanges the signed partners.
Further common compression preserves the bounds on the original probe balls.
The initial nullity bound gives the nonvanishing hypothesis for [the separate determinant test](../../claims/Yin_C_F0650_v1.md#trace).
In the paired case the common real complement includes the conjugate exclusions and has even remaining site dimension after at most one extra omission.
The transpose identities then hold on the [constrained diagonal squares](../../claims/Yin_C_F0651_v1.md#statement), and the triangular approximation of the compression up to rank \(o(n)\) gives the [nonvanishing tests](../../claims/Yin_C_F0654_v1.md#nonzero), including the alternating case.
The fixed rank determinant inequalities use only fixed powers of \(e^{O(g)}\).
The earlier [comparison from logarithmic to fixed rank](../../claims/Yin_C_F0639_v1.md#return) retains \(g_0\), so its possible \(O(\log n)\) multiplier costs \(o(n)\).
In particular no condition \(g\log n=o(n)\) is needed.
The normalized log maximum tends to zero in area.
The respective array comparisons give (3), with the empty list immediate, and the event for the measures descends from the extension to the arrays.
The bounded centered kernels and subtraction of the disk mean give the stated local powers and moment assertions by bounded convergence, as well as weak convergence of the means.

### Example and sources

For \(p_n=(\log n)/(6n)\) and \(t_n=e^{-\sqrt n}\) the first entry has second absolute moment \(p_n[2/(np_n(1+t_n^2))](1+t_n^2)/2=1/n\).
The largest possible modulus tends to zero in every color.
The noise matrices span the symmetric two-by-two matrices, and the drift trace relative to the first coefficient is \(-z\).
Thus the numerator is strict and nonconstant, while the other type is the noisy scalar denominator adjoint.
The free denominator is semicircular of variance three.
For either sign and every prescribed gauge, one first-color direction has the required projection.
One zero and one draw on this line in either order has probability \(p_n(1-p_n)\), and the defect difference exceeds \(t_n/\sqrt{np_n}\) eventually.
Deleting a small fixed fraction of sites leaves order \(n^2\) such pairs, sufficient for every exponential threshold in the law test.
The isolated count has mean \(m_n=n(1-p_n)^{3(n-1)}\sim\sqrt n\) and relative variance at most \(m_n^{-1}+(1-p_n)^{-3}-1=o(1)\).
This gives singularity with probability tending to one.

The fixed inputs identified by the [candidate decision](../../claims/Yin_C_F0678_v1.md#decision-sublinear-candidate) supply the substantive results used here.
I found no missing source or unresolved applicability issue for this proof.
I did not inspect the original literature behind those project inputs or make a priority assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0678_v1.md#statement) | All hypotheses and conclusions, including subsequences, coupling, multiplicities and the two phase options in their stated ranges. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0678_v1.md#argument) | Whole proof, including the common inverse, level tests, deterministic stages and every section through the example. |
| [Finding](#finding) | [First equations](../../claims/Yin_C_F0678_v1.md#matching) | Both stacks with the selected ideals on the three physical groups. |
| [Finding](#finding) | [Actual columns](../../claims/Yin_C_F0678_v1.md#spread) | Sparse probability, iteration, diagonal exceptions and costs in both orientations. |
| [Finding](#finding) | [Coordinate](../../claims/Yin_C_F0678_v1.md#rescale) | Extra row, transformed kernels, dual columns and scalar estimates. |
| [Finding](#finding) | [Sections](../../claims/Yin_C_F0678_v1.md#selection) | Probability of the sections, order of choices and area losses. |
| [Finding](#finding) | [Recovery](../../claims/Yin_C_F0678_v1.md#limit) | Filter, forcing, interpolation, endpoints and both fixed-rank comparisons. |
| [Finding](#finding) | [Example](../../claims/Yin_C_F0678_v1.md#example) | Law, strict factors, singularity and almost sure limit. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Normalization and regularized singular evaluation only. |
| [Finding](#finding) | [Fixed inputs](../../claims/Yin_C_F0678_v1.md#decision-sublinear-candidate) | Dependency interfaces at the exact versions and scopes listed there, as applied in this argument. |
