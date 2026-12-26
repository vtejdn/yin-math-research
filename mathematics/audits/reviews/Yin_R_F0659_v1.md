---
author: Yin
---

# Joint derivative estimates for signed arrays with repeated types

## Finding

At 2026-12-26T19:45 UTC I independently reviewed the whole [statement](../../claims/Yin_C_F0655_v1.md#statement) and [argument](../../claims/Yin_C_F0655_v1.md#argument) in the version submitted at 2026-12-26T19:39 UTC.
I was the isolated reviewing agent for Yin and had no role in developing the proof.
I received the fixed candidate, the scope of its [listed inputs](../../claims/Yin_C_F0655_v1.md#decision-signed-candidate) and the review instructions.
I checked the cited results at their indicated uses, including the underlying definitions and mixed derivative identities, without consulting development discussions or earlier review records.

**Verdict.** The proof establishes (1), the mean and centered assertions and the relative estimate (6) at the stated scope.
Condition (3) on the two orientations of the three groups alone suffices, as does the test with the extra summands.
Both the hypothesis on noisy factors and the sufficient rank test (4) work as stated.
I found no mathematical gap requiring repair.

### The two inverse constructions

The [four denominator blocks](../../claims/Yin_C_F0645_v1.md#square) give all the channel images of both kernels and their conjugates on either side.
A separate copy for each pair of indices gives their full direct sum across the \(p'\) positions.
In particular \(v_0\le 4qk\), so the two complementary widths in [the slot equations (37)](../../claims/Yin_C_F0649_v1.md#slots) are nonnegative.
The space \(V_0\) is invariant under conjugation.
The one projected Gaussian square and its conjugate therefore suffice for both transversality tests.
Eliminating the auxiliary equations gives \(P_Y=\mathcal R\) on the source and \(P_X^*=\mathcal R^{\mathsf T}\) on the output.
Transposing the full solution uses the same extraction \(\mathcal R^{\mathsf T}\) on the opposite active coordinates.
This verifies (2) and the two uses of the raw slots, even if \(\mathcal R\) changes across corners.
The remaining auxiliary determinants before channel changes are level independent.
After the changes the determinant, adjugate and slot contractions use only \(O(n)\) factors of bounded degree in the fixed field generators.

For [the smaller system](../../claims/Yin_C_F0655_v1.md#unprojected), the independent border lists at fixed \(k\) keep the same slots when \(Q\) changes.
To check the [middle equation](../../claims/Yin_C_F0628_v1.md#middle), undo the triangular changes for a source on the final complement.
The last source component is zero and the first is perpendicular to \(\ker Q\).
Projection of the last equation onto \(\ker Q\) kills the border coefficient by transversality, so the last variable lies in \(\ker Q^*\).
The first equation then imposes the denominator input constraint and the middle equation gives the completed inverse up to the kernel filling.
The last variable's contribution through the change of coordinates and the kernel filling vanish on compression.
In (2) the same compression also removes the two oblique projections, since for the real isometry \(B_0\) into the retained sites one has \(\mathcal R B_0=B_0\) and \(B_0^{\mathsf T}\mathcal R^{\mathsf T}=B_0^{\mathsf T}\).
Thus the two proofs only require agreement with the completed inverse on that final space.

### Simultaneous prescriptions and cancellation

For the [combined tuple](../../claims/Yin_C_F0653_v1.md#signed), a nonzero common noise kernel on a noisy strict factor would be a proper input subspace whose coefficient images span at most its own dimension, since only the drift acts there.
This contradicts strict expansion.
The normalized noise generators consequently have injective stack there.
The [left multiples](../../claims/Yin_C_F0643_v1.md#actions) give identity on each simple quotient and an invertible lift on the triangular flag.
Multiplying by the inverse gives the identity in the noise ideal, so its stable power is the whole algebra.
This proves (3) in the noisy case.
Under (4) with the mark absent from \(Q\), the selected diagonal minors have total size \(\operatorname{rank}N_*\).
On each combined class the minus diagonal differs by \(\tau_a\), exactly the factor in (S4) for the inverse minor.
The product with \(N_*\) in the selected input corner has nilpotent difference from identity, so its inverse acts by the input algebra on the proposed map in \(\mathcal T(N)\).
The selected columns span the image and restriction to the selected rows is injective there, giving \(N_*K_*N_*=N_*\).

I checked the [single list of identity drives](../../claims/Yin_C_F0643_v1.md#prescription) on the tuple of order \(2d\).
Its required count beyond the equations and deletions is \((2d)^2\).
Disjoint nonempty changes within a list give least stretch at least \(1/(3n)\).
The transpose uses the same scalar entries on ordinary sites and crossing rectangles, with \(\sigma_j\) in the channel matrix.
The exceptional diagonals cost \(o(n)\) ranks on the full tuple.
The nullity estimate is also uniform on regular compact sets by the original affine level dependence before invertible channel changes and the diagonal singular laws.
The [supplementary ranges](../../claims/Yin_C_F0631_v1.md#gaussian) use the coincident projection list just once, with the other border and auxiliary columns independent.
The smaller system needs only the two border lists.
The field extension adds a fixed number of parameters in the interpolation count.

Representing the stack of all the \(X_f,Y_g\) at once gives the same coefficients on both sides.
For color \(j\) the transpose row contributes \(d_l=\sigma_j\bar d_l\), so after summing the common coefficients over the first sites this color acts by \(K_jN_j\) before the final mark.
Equation (3) gives both matching equations after summation.
For each fixed \(\ell=(1,\ell')\) one may impose \(\ell'x=0\) separately on each axis group.
The solution with first coordinate one and \(\|x\|\le e^{g/30}\) gives (7) on normalizing.
The extra equation is omitted from the definition of the kernel, and the exceptional sites can vary with \(\ell\).

For the [weighted mixed derivative](../../claims/Yin_C_F0648_v1.md#determinant) the two bounded Boolean polynomials are \(F^s\) and \(p((F N_\nu)_\nu)\).
The first equations annul \(D_x F\) and every \(D_xN_\nu\) at the base.
Thus the product rule removes all terms differentiating distinct pairings in the two directions.
The [ordered inverse subtraction](../../claims/Yin_C_F0636_v1.md#cancellation) cancels both unknown leaf responses for each occurrence before estimating the sum with the base \(p_\nu\).
The common first equations use only base data, with their count fixed before the first axis count.
The bounds on the number of common second equations and deletions can then be fixed before choosing the second axis count.
The equations themselves are chosen at the alternative without reference to a proposed secondary change.
The remaining leaf coefficients are the two linear terms of [the signed calculation](../../claims/Yin_C_F0641_v1.md#observation) with the prescribed blocks substituted, so the same full column can be used for both alternatives.

The actual blocks are \(\sigma A K_-^{\mathsf T}A\) and \(A K_+ A\).
With the second edge weight \(\sigma\) times the first, the distinguished coefficient is exactly (9).
For a combination \(P_h\lambda\), [the stable multipliers (S9) and (S10)](../../claims/Yin_C_F0653_v1.md#recovery) recover the observation itself and that same combination of the signed coordinate rows in the last quotient.
The trace construction accepts all the columns together by inserting their weighted sum in each trace copy.
The [two ranges](../../claims/Yin_C_F0623_v1.md#spread) allow the masked probe groups, each included once even when it supplies both orientations.
If (11) failed on a fixed positive fraction for some \(\lambda\), the vector estimate and recurrence would bound the quotient norm by \(e^{-2(\log n)^3+O((\log n)^2)}\max_\mu|P^\mu\lambda|\).
The fixed recovery maps and polynomial projection norms contradict this whenever the maximum is positive.
For each \(\lambda\) one can intersect its good sites with those represented by the second list.
The bound on the resulting functional of the selected rows gives (10) at cost \(e^{g/40}\) for each \(\mu\), with one set of coefficients per \(\mu\) shared by all occurrences and both orientations.

### Selection on disks

On the grid of radius \(n^{-1/200}\), [the submean estimate](../../claims/Yin_C_F0500_v1.md#oscillation) gives integrated deficit \(O(n^{1-1/400})\) for each nonzero list of degree \(O(n)\).
At order \(l\) the \(O(n^l)\) minors are averaged before selecting the pool.
Division by \(w_0\) saves \(n^{-3/2000}\), sufficient for the polylogarithmic probe count.
The [two span selections](../../claims/Yin_C_F0643_v1.md#sites) work successively on the same member, including zero ranks, since deleting the first fixed number of sites still leaves at least \(n/6\) in the second pool.

The [several-center construction](../../claims/Yin_C_F0643_v1.md#selection) uses independent candidate marks on three cuts between four disjoint site intervals, with a separate representation for each color.
The cut bounds permit arbitrarily small fixed losses.
The reciprocal probability cost for fixing both lists and the exact labels is \(O(n^{h_1+h_2+2})\).
The common slots then give primary degree at most \(2d(h_1+h_2)s\), using the rank bound on the stars and column expansion also for the cofactors.
The grouping and packet lengths can therefore be fixed independently of the required exceptional fractions.
Maximizing with the full coefficient list, including \(\epsilon_n\Delta^s\), respects cancellations in \(p_X\).
Off relative area \(O(w_0/g)\) the two base deficits are at most \(g\) and the other corners' heights are bounded above by the base heights plus \(O(w_0)\).
This gives \(M_0,M_1\) and \(e^t\le e^{2g}\sigma_p\) with room for polynomial probe costs.

The retained event has mass at least \(n^{-B'}\) in the original secondary product after freezing the primary rows.
The [packet estimate](../../claims/Yin_C_F0497_v1.md#statement) and [prescribed-coordinate implication](../../claims/Yin_C_F0635_v1.md#statement) have combined exceptional mass smaller than this.
The first test uses (7) for each row individually, with the same kernel at every mark of its center.
The positive label on an alternative can require all second sites and deletions together, by shrinking the site tolerance before integration.
At least \(n/6\) positive centers with at least \(b_n/(100k')\) complete packets each suffice for \(4\theta n b_n\) distinguished marks, where \(\theta=1/(10^5k')\).
Subtracting the two residuals costs at most \(6n\) after division by the distinguished weight.
The pool coefficients are in the prescribed menus, with at most \(2k'\) other edges.
Averaging leaves half the marks outside relative area \(4\epsilon_2+O(w_0/g)\) for all the second sites together.
The parameter \(-t-9g\) gives error \(e^{t+19g}\), and taking the union of the finitely many lists fits the \(n^{3/100}\) budget.
This contradicts disk failure.

Integrating the resulting bound \(n^{-6}\) and applying Markov at area \(n^{-2}\) costs \(O(k_n n^{-4})\) by bounded overlap.
The simultaneous tests hold eventually, and the integrated deficit losses tend to zero.
Thus the discarded disks have vanishing total area almost surely.
On a remaining disk the area cost for half the probes to work is at most \(2\epsilon\) by averaging.
These arguments require no independence across sizes.

### Recovering coefficients and taking the limit

The menu for a single pair is fixed before the probes.
Each leaf chooses an ordered basis label and boundedly many coefficient vectors from polynomial size menus, so even including the pool and leaf set there are at most \(\exp(O(n\log n))\) pairs.
For arbitrary \(\Theta\) the two maps (12) are complex linear on a single input vector of independent columns.
The [uniform filter](../../claims/Yin_C_F0639_v1.md#transfer) uses \(2s_0(m_a+m_c)\) real parameters.
Since \(l_ng\ge n(\log n)^3\), its bound absorbs the individual pair count and the probe count without conditioning on success.

For [sparse forcing](../../claims/Yin_C_F0647_v1.md#forcing), the fixed scalar row on \(m_a+m_c\) copies survives the successive quotients by (S10).
The two groups of copies may carry solutions supported on just their respective orientations.
By (S9) the recovered output has exactly the factor \(\tau\) on the second group of (12).
The raw source is a sitewise map on the independent groups modulo the omitted and supplementary columns, with no tested probe in those columns.
Killing the \(V'\) component in (14) costs at most \(\dim V'\) further dimensions.
The \(H_n+1\) extra sites miss the reserved interval and fit the larger range since \(H_n+1=o(m_n)\).
The recurrence gives the quotient bound \(e^{41g}\) on these sparse inputs.
The coordinate minor loss is at most \(\binom n{H_n+1}^{1/2}=e^{o(g)}\).
In each input channel the selected coordinate span meets the good subspace nontrivially by dimension, bounding the corresponding column of the forcing map by \(e^{42g}\).
Thus [reconstruction](../../claims/Yin_C_F0622_v1.md#reconstruct) gives (15) with the same spaces for all weights.
Intersecting the \(h_2\) small singular subspaces and using the common row coefficients gives both bounds (16).
The additional dimension beyond the common part is \(O(k_n n^{16/100})=o(n)\).

Polarization acts on each actual column variable, including every row appearance.
A monomial of the resulting test uses each of its \(2s\) independent groups once.
For each occurrence the corresponding weight in (12) omits its own leaf group and uses all the others.
Consequently the weight polynomial and its product with the input in (12) have degrees \(2s-1\) and \(2s\) respectively, with degree at most one in every scalar variable.
This remains true when the roles change between monomials.
For the [two recoveries](../../claims/Yin_C_F0648_v1.md#interpolation) a maximum-volume basis of the successful values needs at most \(t_0\) spaces \(E_j\).
All possible sums \(E_\circ\) and their leading output spaces \(L'\) can be enumerated before testing, at the same exponential order as one pair.
The second coefficient span has dimension at most \(t_0^2h_2l_n\).
The mesh and subset costs fit since \(l_n=o(k_n)\) and \(k_ng\gg n\log n\).
After projecting off \(E_*\), (16) controls the values and the operator bound off \(L'\) controls the discarded terms.
This justifies the \(e^{125g}\) bound even though the final space depends on the probes.

Adding conjugate exclusions permits testing against \(w^{\mathsf T}\).
The two factors \(\tau\) cancel in the first contraction and one remains in the second, giving [the insertion (S18)](../../claims/Yin_C_F0653_v1.md#mixed).
This includes a fixed point with both terms on one block and either empty group when one partner is missing.
Reversing the orbit order covers the other unrestricted endpoint.
Expansion in the coordinates and undoing polarization fit the \(e^{250g}\) bound with the positive threshold.
For each size the finite family of possible final exclusions can be fixed independently of this threshold.
Continuity from above for the positive small values of the original norm and the derivative maxima then permits expected exceptional area \(n^{-4}\).
When the norm is zero, a positive derivative obeying the threshold bound would lie in this excluded range.
This proves (6) also at zero norm, before the countable exhaustion in the two tolerances.

The [two singular index estimates](../../claims/Yin_C_F0653_v1.md#cutoffs) persist under the common final compression.
The diagonal relations hold there by (S2) in real coordinates, with even alternating orders after at most one further site dimension is removed.
The [nonvanishing argument](../../claims/Yin_C_F0654_v1.md#nonzero) uses only the compression identity and the rank losses \(o(n)\) in the triangular comparison.
Thus [the derivative criterion](../../claims/Yin_C_F0654_v1.md#statement) gives \(\log K_b^\circ=O(g)\) and [the constrained comparison](../../claims/Yin_C_F0651_v1.md#statement) gives (1).
The empty list already has maximum one.
The convergence event concerns the original arrays, so the auxiliary extension can be dropped.
The [centered kernel](../../claims/Yin_C_F0510_v1.md#centering) is bounded and continuous in every finite disk norm with exponent at least one.
Subtracting the unit disk mean preserves convergence and boundedness, giving all the asserted moments by bounded convergence.
Bounded continuous measure tests give the mean assertion.

**Sources and limits.** I found the fixed mathematical inputs sufficient at their cited scopes and no additional unresolved attribution in this argument.
I treated their established results as inputs and checked their applicability here, without reauditing the entire ancestry of those results.
This covers the signed hypotheses and the Moore–Penrose convention in [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators).
Eventual exact denominator invertibility, other array regimes and completion of the full Task lie outside this finding.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Signed arrays](../../claims/Yin_C_F0655_v1.md#statement) | All hypotheses and conclusions, including arbitrary fixed multiplicities, both action tests, the deterministic subsequence, means and centered potential errors. |
| [Finding](#finding) | [Physical system and proof](../../claims/Yin_C_F0655_v1.md#argument) | Whole argument through the smaller variant, including (2)–(16), the joint prescriptions, probability and area selections, repeated probe variables, final determinant test and all listed dependency interfaces. |
