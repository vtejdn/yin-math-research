---
author: Yin
---

# Independent review of the projections for nearly signed pencils

## Finding

At 2026-12-26T10:45 UTC I found the full [statement and proof of Yin C F0587 v1](../../claims/Yin_C_F0587_v1.md#statement) mathematically supported at the scope of the [candidate decision](../../claims/Yin_C_F0587_v1.md#decision-planes-candidate) of 2026-12-26T10:35.
I recommend acceptance of (1)–(5) and the cutoff-one comparison with both inclusions.
I found no outstanding proof gap in these conclusions.

I was the isolated reviewing agent for Yin and took no part in developing the proof.
I read the fixed candidate, then checked the cited mathematical inputs at their uses and the two indicated Task sections.
I received no prior finding on this candidate or development discussion.
I checked how the proof uses the fixed Claims below, taking their proved conclusions as inputs without reauditing the whole chain of earlier results.

The [array model](../../tasks/Yin_T_F0013_v2.md#input-model) includes centering and unit variance of the unscaled upper entries, within-size independence, (L-off) and (D-trunc).
I used [strict expansion on regular sheets](../../claims/Yin_C_F0493_v1.md#statement), the additional mean signed approximation, the given channel signs and the marked block of least active rank \(r\ge2\).
A deterministic principal change is fixed for the projection argument.
The determinant conclusion uses the approximating choice and the sizes with field-invertible \(M\).
The result removes the respective accuracy premises of the [earlier comparison](../../claims/Yin_C_F0582_v1.md#statement) in this preparation.
It leaves the general negative-sign first term unresolved and does not settle [Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).

### Initial estimates and the split on disks

In the [initial estimate](../../claims/Yin_C_F0540_v1.md#ordinary), the kernel of the observed active rows kills the reflected change even for \(B_0\) in place of identity.
The [star calculation](../../claims/Yin_C_F0540_v1.md#stars) then leaves \(B_0\) on the leaf sum after removal of the transpose witness, and the [bounded inverse argument](../../claims/Yin_C_F0571_v1.md#argument) applies in each orientation.
The original frozen Schur correction meets the hypotheses of the [tail bound](../../claims/Yin_C_F0502_v1.md#statement).
These estimates precede the second erasure.

The [disk convention](../../claims/Yin_C_F0571_v1.md#disk), [height grid](../../claims/Yin_C_F0524_v1.md#heights) and [oscillation estimate](../../claims/Yin_C_F0500_v1.md#oscillation) apply also to the restricted skew cofactor after clearing the bounded denominator of \(G\).
Its disk-dependent constant cancels from the logarithmic oscillation.
A zero skew cofactor needs no lower test.
Consecutive exterior norms give the signed differences up to \(O(w)\) before taking positive parts.
Off (6) the next plane estimate loses at most \(100\alpha n+\alpha n+O(w)\) for \(a\ge2\), and at most \(50\alpha n+\alpha n+O(w)\) against the half rate at one.
Negative \(t\) forces no gain in (4).

On (6) the small maximum gives either \(m_-\le u+20\alpha n\) or the two bounds by \(e^{-t/2+20\alpha n}<1\) for the sum test.
In the angle case \(d_*>\max(u,a_*)+20\alpha n\), and \(\chi\) is at most polynomial in \(n\) by the first minor height.
Thus \(\varepsilon<1\) and (7) follows even at zero error.
In the remaining case \(a_*>v\), \(d_*\le a_*+20\alpha n\), so \(\zeta>0\), \(\chi\le e^{20\alpha n}\zeta\) and \(m\le a_*+20\alpha n\).
The independent test is the only one that divides by \(\zeta\).

### Choices, exposure and source sites

The [distinguished fraction](../../claims/Yin_C_F0585_v1.md#fractions) with center fraction \(1/2\) gives \(1/2000\) before the packet length is fixed.
The direction and incidence fractions in the [marked test](../../claims/Yin_C_F0522_v1.md#count) can therefore precede the widths.
The constant \(C_0\) of the [row estimate](../../claims/Yin_C_F0585_v1.md#statement) uses \(R^2\) quadratic entries, \(r\) active slots, degree \(3k\) and fixed matrix sizes.
It permits one site loss \(\eta\) for all indices before the [prescription widths](../../claims/Yin_C_F0586_v1.md#test).
After fixing \(h\) one can choose \(p\), then the deletion bound \(M_*\), the auxiliary groups, the ungrouped cube and the source count.
The [Boolean derivative bound](../../claims/Yin_C_F0570_v1.md#statement) makes \(M_*\) independent of the number of auxiliary axes.
At most \((p+2k+2)R^2\) common linear constraints leave at least \(h\) directions per group.
Summing the separate exceptional counts excludes fewer than \(2\eta n\) sites failing at least half the groups.
More than \(M_*\) good disjoint groups remain at every other site, so at least one avoids any later coordinate deletions.

The [original stage starts](../../claims/Yin_C_F0586_v1.md#schedule) can absorb all these fixed counts, the probability exponents and the grid, degree and submean constants.
The [second preparation](../../claims/Yin_C_F0586_v1.md#statement) is used with fixed enlarged tests and common passing parameters for all lists.
The [source selection](../../claims/Yin_C_F0586_v1.md#sites) bounds the projection on the union of the three sites and all possible changed leaves by \(1/2\), using at most \(3+2k'm_0\) sites even after grouping and reversal.
It requires no rate for the dimension of \(\mathcal E\).
The available set and this projection test are fixed before the remaining independent draws.
The original force and recovery hypotheses continue to concern \(O\).

At the specified point the [nonprincipal deletion](../../claims/Yin_C_F0579_v1.md#different) uses the original ranges.
The [separate frame tests](../../claims/Yin_C_F0539_v1.md#statement) apply at the gap, including after substitution of the first \(a\) rows of \(G^{\mathsf T}\) in the testing polynomial since they have a bounded right inverse.
In the angle case the [skew rank-one identity](../../claims/Yin_C_F0582_v1.md#disk) gives a wedge on \(\Omega\) of size at least \(e^{-O(w)}\chi\) after subtracting the remainder of size \(e^{-t+u+O(w)}\).
Extending the restrictions to \(O'\) cannot reduce that volume.
The two columns have bounded norm, so orthonormalization costs at most \(e^{O(w)}/\chi\).
Modulo \(\mathcal E\) the omitted columns and both correction ranges disappear, and the second equation uses \((L')^{\mathsf T}G^{\mathsf T}=L^{\mathsf T}\) followed by the signed error.
By (7) the resulting residual after restoring \(G\) is below \(e^{-b^4}\).
The [enlarged test](../../claims/Yin_C_F0545_v1.md#visibility) at width and degree two therefore gives (8) after restoring the volume.

Thus the triple exclusions fit the [three-star trial](../../claims/Yin_C_F0579_v1.md#trial).
The joint failure test includes the member hypotheses, in particular \(u_n\le\varepsilon\), so no probability of their failure has to be subtracted from \(n^{-6}\).
The [cut and exposure argument](../../claims/Yin_C_F0582_v1.md#primary) leaves mass \(n^{-8}\) on a product if the joint bound fails.
With \(k'>4\cdot2^{m_0}(8+6)\) the packet collision loss fits the exterior lower bound \(n^{-14\cdot2^{m_0}}\).
Finite grouping and reversal cost at most one more power of \(n\) at the chosen starts.
All these events are tested under the original product law off the frozen stars.

### Complementary minors and lifts

For a minor omitting \(i\) coordinates, Jacobi's identity cancels \((\det G)^{|O|}\) against the determinant of \(L'\).
Only \(i\) copies of \(G\) remain in the complementary minor of \(L^{-1}G\).
Expansion and the [bordered formula](../../claims/Yin_C_F0504_v1.md#heights) give degree \(O(n)\) and cost \(e^{O_r(\log n)}\) relative to \(e^{v_i}\) after clearing, uniformly through \(i=R+1\).
The complete active blocks at the deleted row sites contribute \(|\det G_{\rm act}|^2\).
The singular bound \(s_j^\downarrow(S^{-1})\le C/s_j\) then gives the intermediate lower bounds in the [height grouping](../../claims/Yin_C_F0572_v1.md#heights) with at most \(R\) bounded losses.
Quadratic dependence survives restriction to pairs of strings, with disjoint nonempty changes on the new axes.

For the partial active pivot the two designated determinants multiply the top exterior term.
The remaining term relative to its exterior singular scale is at most \(C s_a/s_{a+1}\), negligible by (6) against \(e^{-4b^3}\).
This avoids assuming invariance of the first \(a\) coordinates under \(G\).
Cramer's rule and restoration of orders \(k,k+1\) give (9)–(10).
Submean costs \(O_r(w/g_0)\) per retained polynomial, also for the angle entry normalized by its own corner's \(\chi^\nu\).
These counts were fixed before the starts.

The factors \(X,Y,h_j,h'_l\) in the lifts have norms at most \(e^{o(n)}\).
In particular \(h_j\) is controlled as the ratio of \(e^\rho d_0 H_j\) to \(e^\rho d_0 p_x\), with no separate subexponential bound on \(1/p_x\) needed.
The next order of minors supplies full residuals \(e^{-t+o(n)}\).
At one the two normalized inverse columns have the same pivot entry, giving (11).
The entry selected in (8) is their second active difference times \(\beta^\nu\).
The upper and lower bounds on that scalar give (12) with the angle at the same corner.
For the independent test reversal to a maximizing corner gives \(\zeta^\nu\le\zeta\), while for the sum the comparable \(v_0^\nu,v_1^\nu\) suffice.

### Changes at a center and the two orientations

On each set of positive axes the forces off the three sites are the negatives of the changed borders.
Disjoint nonempty packets, the [increment bounds](../../claims/Yin_C_F0441_v1.md#statement) and bounded inverse blocks give separate minimum stretch \(c/n\).
The [force bound](../../claims/Yin_C_F0523_v1.md#statement) after the channel conversions gives stretch at least \(n^{-6}\) on the coefficient lists.
Their norms are at most \(e^{2g_0}\) on the \(d_0\) test.
On \(O'\), multiplying the transposed force by \(\tau\) compares \(d_{li_0}B\) with \(\sigma_d d_{i_0l}B\).
The discrepancies fit \(\varepsilon e^{20g_0}\) by (3) of the preparation.
Only the central components are unrestricted.
These are exactly the additional hypotheses for common prescriptions even at \(\varepsilon=0\).

The [weighted overlap](../../claims/Yin_C_F0566_v1.md#area) costs a constant because annulus density times disk area cancels the multiplicity at each radius.
On a retained fine disk, failure mass averaged over available sites is bounded by the \(0.01\) parameter loss plus the group exceptions.
Thus at least \(n/2\) sites are regular and matching labels give common annulus mass at least \(1/2\) separately for each alternative.
The [ordered selection](../../claims/Yin_C_F0523_v1.md#selection) with the [fine disk labels](../../claims/Yin_C_F0582_v1.md#fine) permits the score \(\zeta\).
The two [weight menus](../../claims/Yin_C_F0566_v1.md#choices) use the candidate increments alone.
The stated \(B_2\) and exponential marked test bound cover the grids and bipartitions within the retained exterior mass.

I checked the [rank-one gradient](../../claims/Yin_C_F0576_v1.md#columns) by differentiating \(q_{lj}/p_*\) and multiplying by \(p_x^2e^{2\rho}\).
Polynomial continuation covers a singular pivot.
The [two resolvent orders](../../claims/Yin_C_F0570_v1.md#response) give (13) with the alternative on the varied border in each term.
Only its own central polynomial is reduced on the Boolean cube, leaving the difference unreduced.
The [rectangular counts](../../claims/Yin_C_F0574_v1.md#change) allow the eight lists and \((p+1)R^2\) linear coefficients at weighted degree \(2k+2\).
The excluded forms depend on the alternative, and the further deletions and chosen prescription are common in \(x\).
Thus the bound is linear in \(K'\).
After scaling by \(d_0^3\), cyclic permutation in the [trace calculation](../../claims/Yin_C_F0576_v1.md#change) pairs \(Q_2\) with \(u_0J_X\) and \(Q_1\) with \(v_0^{\mathsf T}J_Y\).
The other coefficients are independent of \(x\), of norm at most \(e^{o(n)}K'\).
No relation between the two leaf weights was used.

For different indices the pivot coordinates separate the two terms exactly.
For the angle the [column combinations](../../claims/Yin_C_F0585_v1.md#cofactor) cancel one term before testing weights, leaving the factors \(\pm d_0 b_0^3(h'_2-h_2)\).
The independent units cost \(e^{o(n)}/\zeta\) because \(\zeta'\ge\zeta\).
Only the sum replaces the reversed weight by the forward weight, using \(\tau=1\) and incurring at most \(e^{-t/2+20\alpha n+o(n)}\).

### Losses, recovery and conclusion

For the row test the cofactor and the possible extra multipliers have respective degrees \(2k,k\) in the quadratic matrix, hence Boolean degree at most \(6k+1\) after the affine factor.
At index one the active sum controls \(z_1+z_2\) and, by its second entry, \(z_2(h_2-h'_2)\) up to subexponential factors.
The separate scaled term controls \(\zeta z_2\).
Together with (11)–(12) on \(\Omega\) and the bounded coefficient factors, this spends \(e^{20\alpha n+o(n)}\) only once in the corner test, even with separate coefficient slots for the two multipliers.
Thus the [analytic rows](../../claims/Yin_C_F0585_v1.md#analytic) cost \(K^2=e^{42\alpha n}\) with the indicated choice of \(K\).
The upper bound needs no pointwise lower test on the annuli.
The logarithmic costs of the prescriptions enter with bounded multiplicity, at most twice in the row estimate and once in the derivative, independently of the growing widths.
The direction count is absolute and persists on the center side of the available bipartition.
The [marked test](../../claims/Yin_C_F0522_v1.md#statement) can use just these centers and the opposite available leaves, so it needs no estimate of the erasure rate.
Only the leaf columns need the \(e^{g_0}\) supremum bound, supplied by (9) and the fixed-stage coefficient conversion.

Removing \(B\) or \(B^{\mathsf T}\) leaves the corresponding scalar increments.
The first row of \(G^{-\mathsf T}\) uses only active entries since \(G^{-1}\) preserves their span.
After the bounded denominator clearing, [annulus transfer](../../claims/Yin_C_F0492_v1.md#statement) applies separately to the two alternatives with the same base functions and row.
Their difference divided by the distinguished increment costs at most \(6n\) beyond the transfer bound.
The exponent \(\sigma-45\alpha n\) therefore suffices, even if negative.
After recovery of the zero coefficient, the angular division costs \(e^{t-d_*+o(n)}\) at zero, and the independent loss uses \(e^{-t}/\zeta=e^{-a_*}\).
In the sum, half of each reading approximates its desired individual column on the leaves by (11).
The largest resulting loss against \(m\) is \(65\alpha n+o(n)\), including \(10g_0\).
The [ordinary recovery inequalities](../../claims/Yin_C_F0523_v1.md#statement) use the two separate full residuals on \(O\).
The dimension exponent per coarse disk is \(1/10+2/100+2/100+2/100=16/100\), apart from the shared axes.

For the lifted frame the complementary component has norm at most \(e^{-t+u+o(n)}\), so projecting onto the leading plane preserves a bounded inverse onto that plane.
Applying the already projected inverse tail to the residual improves the projected complementary error to \(e^{-t+\alpha n+o(n)}\).
This second estimate retains the full rate from index two.
The norm and area slack permit rational additional spaces in the single-member failure test.
Integrating the joint bound and summing \(O(n^{1/100-6})\) over sizes uses no independence between sizes.
The [disk summation](../../claims/Yin_C_F0582_v1.md#area) charges the second preparation's exceptional areas at fixed fractions only.
Countable tolerances and exhaustion give the stated induction, with the last tied index or the higher tail covering ties.

Finally, the channel images cost at most \(q^2\) per dimension and the excluded sites cost \(o(n)\).
The [principal approximation](../../claims/Yin_C_F0509_v1.md#ordinary) suffices with norm error one, and its [optional exterior-square version](../../claims/Yin_C_F0546_v1.md#finish) is compatible by the same fixed-size continuity.
Conjugating the second removed space for the input restriction gives the [two enlarged inclusions](../../claims/Yin_C_F0540_v1.md#projection).
The projected sum from index two has vanishing normalized positive log norm in area.
The remaining term has rank at most one and for the positive sign has norm at most \(e^{2\delta n}\) by the two half estimates.
Hence the second decreasing singular value of the true compression \(C_{\rm true}=\pi_{X^\perp}M^{-1}|_{Y^\perp}\) is at most the norm of the sum from index two plus one, also after further allowed enlargements.
The bound \(0\le J_r(C_{\rm true})-J_1(C_{\rm true})\le(r-1)\log^+s_2^\downarrow(C_{\rm true})\) gives the [cutoff comparison](../../claims/Yin_C_F0540_v1.md#statement) at one after division by \(n\).
For the positive sign, sending \(\delta\) to zero also gives \(J_r(C_{\rm true})/n\to0\) in area.
The [exterior bounds](../../claims/Yin_C_F0508_v1.md#statement) and [fixed exponent criterion](../../claims/Yin_C_F0506_v1.md#limit) apply to these differences and give all finite local powers with the sheet maximum.
The minor normalization yields one real scalar per size across disks and sheets.
The [signed test](../../claims/Yin_C_F0544_v1.md#statement) is context for the remaining negative-sign problem.

I found no unresolved source requirement in the candidate's direct uses.
This finding covers the fixed Claim only, with no Task completion or separate novelty determination.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0587_v1.md#statement) | All assumptions, (1)–(5), signs, dimensions, sheets, coupling, cutoff and both inclusions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0587_v1.md#argument) | Whole argument from initial estimates through determinant convergence, including the disk split and the fixed input uses identified above. |
| [Finding](#finding) | [Choices](../../claims/Yin_C_F0587_v1.md#choices) | Site losses, widths, constraints, deterministic starts and subsequent tests. |
| [Finding](#finding) | [Trial](../../claims/Yin_C_F0587_v1.md#trial) | Deletion, leading frames, angle designation, exposure and mass. |
| [Finding](#finding) | [Heights](../../claims/Yin_C_F0587_v1.md#heights) | Complementary orders, grouping, channel factors and partial pivot. |
| [Finding](#finding) | [Lifts](../../claims/Yin_C_F0587_v1.md#lifts) | Full residuals, submean bounds and the restricted skew entry. |
| [Finding](#finding) | [Prescriptions](../../claims/Yin_C_F0587_v1.md#derivative) | Positive lists, original forces, second erasure and ordered alternatives. |
| [Finding](#finding) | [Derivative](../../claims/Yin_C_F0587_v1.md#observation) | Unreduced difference, trace orientation and coefficients common in the observed variables. |
| [Finding](#finding) | [Weights](../../claims/Yin_C_F0587_v1.md#columns) | Four choices, exact cancellations and the sole weight replacement. |
| [Finding](#finding) | [Directions](../../claims/Yin_C_F0587_v1.md#directions) | Polynomial degree, corner bounds, row normalization and site count. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_F0587_v1.md#transfer) | Scalar menus, annulus estimates, divisions and recovery in each orientation. |
| [Finding](#finding) | [Planes](../../claims/Yin_C_F0587_v1.md#area) | Complementary errors, measurable failure, area, induction and ties. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_F0587_v1.md#comparison) | True inverse, cutoff one and centered positive-sign limit. |
