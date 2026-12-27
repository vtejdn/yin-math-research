---
author: Yin
---

# Sparse signed arrays and the obstruction for two-point laws

## Finding

At 2026-12-27T08:48 UTC an isolated agent independently reviewed the full [candidate](../../claims/Yin_C_F0719_v1.md#decision-sparse-signed-candidate) of 2026-12-27T08:42 for Yin.
I had no role in its development and received the fixed claim, its designated mathematical inputs and the review instructions, without development discussions, defenses or prior review findings.
I checked the statement, all arguments, both applications and the limitation against the fixed inputs below.

**Verdict.** The proof establishes the two stated sufficient conditions and the stated obstruction to the uniform row estimates.
I found no mathematical gap requiring repair at this scope.
I checked the application of the cited results, including the places where the bounded-entry proof changes.
The underlying results on observation, ordered alternatives and determinant comparison are used at their fixed scopes.
I did not re-audit all earlier dependencies or the original proofs of external sources.
The new estimates are derived locally, and I found no missing substantive source input in this extension.
This finding addresses a sufficient regime in Axis B and leaves the broader Task open.

### From the ordinary equations to the exceptional columns

The simultaneous action at almost every tuple separates the nonconstant signed orbits at distinct levels.
It permits the same sources, with independent target changes at each level, while retaining the two linked orientations at one level.
The scalar observation in (D) uses only the signed observation before the bounded-entry argument.
Multiplication by \(\theta_j\) preserves the moduli, and deleting the bounded support \(P\) costs only a decrease of \(\beta\).
The correction in (3) of the bounded-entry proof works because the selected centers avoid every chosen leaf and \(\rho_i v_i=1\).
Its image in the old equations lies in \(\mathscr U\) even for the drift.

The zero-diagonal matrices and the unmasked lists have expected squared Frobenius norms \(O(n)\), so the probability of exceeding \(n^2\) in norm is \(O(n^{-3})\).
For a fixed exterior set \(F\), rows restricted to its columns use disjoint unordered pairs.
A coefficient above \(H_n\) in modulus makes the square test fail with probability bounded below for a Gaussian column or under (B).
In the latter case its raw preimage has diameter at most \(4\sqrt{2n}\,n^4/H_n=o(e^{-n^\nu})\).
In the finite-value case \(\lceil C_* n^\rho\rceil\) large terms give a switch with probability at least \(1-e^{-c C_*}\).
The two values of that sign have separation exceeding the square diameter.
This comparison survives arbitrary fixed values of all the other terms.

Strict coefficient violations allow the countable approximation with relaxed output bounds.
A copied sample then fails at a positive fraction of rows with conditional probability at least one half.
At fixed pairs of samples the homogeneous linear expressions admit a common small contraction for boundary equalities.
The region count thus costs \(\exp(O(\delta\log(1/\delta)n)+o(n))\), including the exterior sets.
On any qualifying pattern at least \(c'n\) pairs require a particular swap orientation.
The resulting \(2^{-c'n}\) bound gives summability for small \(\delta\), uniformly even for unbounded coefficients selected from the data.

The trace construction uses a fixed observed row on copies, placing the varying functional in the inputs.
At regular levels the finite evaluations on \(N_m\) recover the quotient by the common noise kernel.
The observed fraction \(1-\delta/3\), up to rounding, is inside the two-type interval with its parameter below \(\delta/8\).
The projected drift loses only the removed kernel image, and the residual is zero modulo the enlarged omissions and Gaussian columns.
Homogeneity of the vector estimate with observation norm \(O(\sqrt n)\) gives a bounded quotient outside \(\delta n/8\) exceptions.
On the good observed sites minimality makes the scalar observation injective on the remaining kernel.
The complement \(F\) contains \(T'\) and has size below \(\delta n\).

In (E) the bounded inputs on \(F^c\) cost \(O(n^{5/2})\) in norm, within the exterior test.
The combined drift and noises are injective, so \(b\) is a sum of rows of the corresponding maps with fixed coefficients.
After substitution for \(L_0y_i\), the terms with bounded coefficients cost at most \(n^{C'}e^{n^\nu}\) in norm.
The remaining terms consist of exceptional exterior columns and local terms at exceptional ordinary sites.
The latter include their diagonals.
Thus (F) uses at most \(O(n^{\rho+\ell})\) indicator rows in the finite-value case, regardless of the sizes of their multipliers.
In the first case none are needed.

### Normalization and deletion

The initial deletions lower the span dimension each time.
By (D) its final annihilator kills \(\mathscr U\), and a nonzero target has a nonzero noise span by drift containment and the invertible substitution.
The quantile is positive on the unit sphere of the dual of \(B\).
Replacing row \(s\) in a maximizing basis multiplies the absolute determinant by \(|z_s|/Q(z A_0)\), proving the lower quantile bound without using a triangle inequality for \(Q\).
Each chosen row respects (F) because the earlier deletions and its own quantile exceptions together cost at most \((D+1)\delta_0 n\).
The same count leaves sites in (D) to control the restrictions to \(\mathscr U\).
Every unit row in the new coordinates has at least \(\lfloor\delta_0 n\rfloor+1\) site maxima at least \(1/\sqrt r\) before the center and leaf exclusions.
The allowed further deletions therefore preserve a lower Gram bound of order \(n\).

The augmented determinant is positive on \(\operatorname{ran}Y\oplus\mathbb C^r\) because its added unit columns cover the last coordinates.
The shear preserves this space, the added covariance and the determinant, even for arbitrarily large \(U\).
The first coordinates have squared row norms at most \(km\) in an orthonormal basis of the range.
The last \(r\) coordinates after the shear cost \(O_r(\log n+n^\nu)\) in logarithms, giving (I).
For a deletion preserving the range, testing the inverse quadratic form on last-coordinate covectors alone gives the lower bound (H) on the augmented leverage when that column was selected.

A range drop can have arbitrarily small distance \(d_0\).
Isolating the missing direction in the first coordinates gives \(D_{\rm before}=d_0^2 D_{\rm after}\).
For any prefix of deletions, Cauchy–Binet bounds the squared volume of a surviving basis of \(Y\) by the final augmented determinant, using the last \(r\) unit columns in the minor.
Reinserting the dropped directions in reverse order multiplies this squared volume by precisely the product of those ratios.
The resulting independent integer columns have squared volume at least one, also with the empty-basis convention.
Consequently the number of selected sites is at most \(k+O(n^{1+\kappa-\kappa'}\log n)=o(n)\).
This counts drops among all columns deleted at a site.
The lower Gram bound now permits removing the unit regularization at cost at most two.
Sampling sites without replacement has variance \(O(g_0t_n)\) in each fixed unit direction after whitening.
A fixed net gives a common subsum bounded below, proving all three estimates in (J).

### Conditional estimates and polynomial count

At fixed sets, all assigned edges lie within \(I\).
The exposure leaves the rectangle signs independent after conditioning on their records.
Summing the nominal real eigenvalues times the complex outer products of their unit eigenvectors gives \(I_r\).
Discarding eigenvalues below \(n^{-4a}\) loses at most \(2r n^{-4a}\) in complex operator norm, so \(L\) is onto over \(\mathbb C\).
Dividing kept coordinates by their standard deviations costs at most \(n^{2a}\).
Since \(1-\kappa'-\rho=10a\), each switched coefficient in the kept list or the \(n^{2a}\)-scaled discarded list is \(O(n^{-3a})\).
Before restoring \(q\), the expectations of the directional square sum and scaled discarded sum are one and at most \(2r\).
The independent nonnegative summands are \(O(n^{-6a})\), so the exponential moment estimate gives fixed deviations with probability \(O(e^{-c n^{6a}})\).
The bounds on \(q\) work pointwise on active switches, including dependence within a record.

For fixed lists satisfying (L) on a row, the cosine product is bounded by a Gaussian on frequencies up to \(c n^{3a}\).
At frequency \(d_n G\) the omitted Gaussian tail is \(O(e^{-c' n^{4a}})\), giving (M).
The conditional exponential moments give (N), and among \(d_n^R\) copies the expected occupancy of each enlarged grid cube is bounded.
The binomial tail at \(\lceil(\log n)^2\rceil\) pays for the grid.
Independence across rows in each of the two experiments pays for a mesh \(n^{-4}\) in \(O(n)\) real parameters.
The perturbations in the scaled square sums are \(O(n^{\rho+2a-4})\) by Cauchy–Schwarz and (K), and the copy sums change by \(O(n^{(1+\rho)/2-4})\).
These fit the relaxed bounds and cube slack.
Thus the two exceptional row allowances add to at most \(\delta_1 n\), with total failure smaller than \(e^{-B_1 n\log n}\) for every fixed \(B_1\).
This use of simultaneous estimates avoids conditioning the sign law on the selected solution.

The oriented offsets in (O) require \(D|J_1|\) extra complex variables shared by the rows.
They stay fixed in the target variations.
The cost of mapping the correction by \(\eta_n^{-1}A\) is exponentially small since \(\nu<1\) and only the restriction to \(\mathscr U\) occurs.
The complex right inverse of \(L\) therefore gives (P).
The old rank bound loses at most \(D(|T|+|J_1|)+o(n)\) from the tested rows, and variations on \(S\) can be canceled there using \(\operatorname{ran}P_0=B\).
They still give \(hb|S|\) independent failure equations.

At each witness all copy centers use that witness's real list, including in the other words' polynomials.
The scaled complex error times \(d_n\) is \(O(n^{-a})\).
The sine polynomial therefore retains its diagonal bound and the grid sum of squares costs \(O((\log n)^{R+2})\) per row.
After diagonal normalization the trace and Frobenius estimate loses only \(\exp(O(n\log\log n))\) in rank.
The equations are common across words, and taking the lowest homogeneous part at the witnesses justifies multiplication by their powers using independent differentials.
Subtracting the rank from the variable count and canceling \(R|I_0|\) against the word probabilities gives the bracket
\[
 -h c_*|S|+D\delta_1 n+(2D+R g_0)|J_1|+o(n).
\]
The two costs in \(D|J_1|\) come from rank loss and the offsets.
After fixing \(\tau\), both fractions and the sublinear allowances can be made small enough.
Averaging words recovers the conditional sign law, and the failed tables are charged before the union over choices.
The cost \(n^{k_0|S|}\exp(O(n))\) uses the same leaves over the levels.
The chosen \(a h c_*>4(k_0+1)\) leaves summable failure.

### Application to the spectral limit

Fixing the packet length before \(h\) avoids any dependence of the single-level width on the number of levels.
For bad assignments at \(\eta n\) sites on area fraction above \(\epsilon_0\) each, the expected simultaneous count on the product disk is at least \(\eta\epsilon_0^h n\).
The single-level existence tests are measurable independently of the joint algebra choices, so Fubini and dominated convergence exclude this event eventually.
The exceptions can vary with the assignment.
The ordered comparison needs both leaf constraints at the actual alternative on one direction, which this prescription supplies in either endpoint order.
Transposition preserves the hypotheses by reflection, and the ordered marks use (L-off) separately from the sign experiment.
With \(A_n=\lfloor\sqrt n\rfloor\) and \(B_*=12\), the disk failures weighted by \(\lceil(\log A_n)^4\rceil\) are summable and the corresponding dimension fraction \(O((\log A_n)^4 A_n^{-1/6})\) vanishes.
The filter exponent \(\gamma n\lceil(\log A_n)^2\rceil\) dominates \(n\log A_n\).
The paired determinant comparison thus uses the original bordered inverse, retaining exceptional diagonal entries in the actual matrix and allowing every denominator nullity covered by the almost sure sublinear bound.
The output has weights \(1/(mn)\) and the normalized free channel trace.
The mean weak limit and the unit-disk-centered local \(L^p\) conclusions, including all positive finite moments of the disk norm errors, follow at the stated scope.
No step requires independence across sizes or an uncentered potential limit.

For the first application the two conditional values are separated by \(1/\sqrt{r_n(1-r_n)}\), with switch mass \(2r_n\).
The stated \(q\) gives exactly half this separation after division by \(\sqrt{2r_n}\).
Here \(\kappa+\rho=1-2\delta\), and finitely many parameters per letter still give bounded column alphabets.
For the second application the independent sign preserves variance under the given scaling and gives (B) by separation.
A normalized tail above a fixed threshold forces the original normalized entry above half that threshold, where its squared modulus controls the new squared modulus up to a constant.
Thus (L-off) persists even at the indicated slow growth of the original Bernoulli degrees.

### The two row tests in the sparse example

The deterministic prefix can include \(2k=o(n)\) sites by delaying the ordinary schedule.
The omitted column differences cancel the common Bernoulli centering.
In the raw order the last group vanishes for the chosen drive column, and the second denominator input in the middle group equals \(f+u\).
The first denominator output of its noise coefficient reads \(u_l\) off the sources.
Fixed channel changes preserve this functional by linear combination of drive columns.
The other responses exist at nonreal levels by triangularity and Hermitian symmetry.

Since \(k p_n\ge\sqrt{n p_n}\), the no-difference probability tends to zero.
Independence over exterior sites gives summable tails for any positive exceptional fraction.
Exponential Markov and a union bound give the simultaneous \(O(L_n)\) upper counts both for unequal pairs and for switches in each column.
These estimates precede all choices of \(J\).
For every such \(J\), the highest nonzero pair gives \(B_n^{-t_*}\|u_J\|_2=\sqrt{m_*}+O(\sqrt n e^{-n})\) with \(1\le m_*\le C L_n\).
In particular the maximum normalized coefficient is at least \(c/\sqrt{L_n}\).

For a fresh full row the integer leading sum has variance at most \(m_* p_n\).
Chebyshev and counting integers give mass at least \(c/(1+\sqrt{L_n p_n})=n^{-o(1)}\) within \(e^{-n/2}\) after restoring the lower pairs, since \(p_n^{-1/2}=O(\sqrt n)\).
For the specified exposure, at most \(O(L_n^2)\) switches in total enter the leading indices.
Outside \(n/\log n\) rows the leading sum of fresh signs has at most \(O(1+L_n^2\log n/n)=n^{o(1)}\) possible values because the active amplitudes are common.
The lower pairs again cost at most \(e^{-n/2}\).
This gives the same subpolynomial concentration lower bound for the sign term with offsets removed.

In nominal whitened coordinates the scalar has a unit complex row by the covariance identity.
Its real functional on the kept matrix has norm at least \(1-O(n^{-2a})\) by the nominal second moments.
For the fresh full row, and conditionally for each of the indicated rows satisfying (L), the discarded term exceeds \(n^{-a}\) with probability \(O(n^{-2a})\).
The resulting slab inside the ball of radius \(d_n^{1/(2R)}\) costs \(O(d_n^{-(R+1)/(2R)})\) under the proposed cube estimate, by solving for a largest coefficient of the functional.
The outside probability is \(O(d_n^{-1/R})\).
Both are polynomially small in fixed bounded dimension, contradicting the lower bounds.
This excludes the full-row estimate and the simultaneous use of (L) and (M) in that exposure uniformly over the allowed corrections.
The correction need not come from the actual inverse, so these failures give no spectral counterexample or necessity claim.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Sparse signed arrays](../../claims/Yin_C_F0719_v1.md#statement) | Both sufficient conditions, sample convention, convergence modes and applications. |
| [Finding](#finding) | [Ordinary equations](../../claims/Yin_C_F0719_v1.md#argument) | Joint targets, observation (D) and exact corrections. |
| [Finding](#finding) | [Exterior estimate](../../claims/Yin_C_F0719_v1.md#rectangle) | Uniform test on adaptive exterior coefficients in both cases. |
| [Finding](#finding) | [Exceptional columns](../../claims/Yin_C_F0719_v1.md#quantile) | First noise quotient, (E) and indicator representation (F). |
| [Finding](#finding) | [Augmented Gram determinant](../../claims/Yin_C_F0719_v1.md#gram) | Quantile basis, every deletion ratio and the integer volume bound. |
| [Finding](#finding) | [Independent rectangle](../../claims/Yin_C_F0719_v1.md#normalize) | Subsampling sites and all bounds in (J). |
| [Finding](#finding) | [Switch records](../../claims/Yin_C_F0719_v1.md#table) | Nominal real decomposition and uniform conditional estimates (K) and (L). |
| [Finding](#finding) | [Conditional copies](../../claims/Yin_C_F0719_v1.md#sums) | Small boxes, tails, occupancy and simultaneous nets. |
| [Finding](#finding) | [Polynomial count](../../claims/Yin_C_F0719_v1.md#count) | Offsets, differential rank, error, word count, summability and passage to the spectral conclusions. |
| [Finding](#finding) | [Two-point limitation](../../claims/Yin_C_F0719_v1.md#limit) | Allowed solution, uniform column estimates, full-row and conditional obstructions and their limits. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Fixed pencil evaluation and normalization only. |
| [Finding](#finding) | [Signed inputs](../../claims/Yin_C_F0715_v1.md#statement) | Array and realization conventions apart from the raw cap. |
| [Finding](#finding) | [Limit modes](../../claims/Yin_C_F0681_v1.md#statement) | Normalized traces, mean measures and centered potentials. |
| [Finding](#finding) | [Stacked equations](../../claims/Yin_C_F0715_v1.md#levels) | Common sources, observation and exact changes in (1)–(3). |
| [Finding](#finding) | [Translated levels](../../claims/Yin_C_F0681_v1.md#levels) | Independent target actions across levels in the signed case. |
| [Finding](#finding) | [First quotient](../../claims/Yin_C_F0715_v1.md#cap) | Bounded observations through the good observed sites, before using (5). |
| [Finding](#finding) | [Copied rows](../../claims/Yin_C_F0398_v1.md#spread) | Counting patterns and swapping independent rows only. |
| [Finding](#finding) | [Two types](../../claims/Yin_C_F0494_v1.md#statement) | Vector estimate (2) on the observed and unobserved parts. |
| [Finding](#finding) | [Finite equations](../../claims/Yin_C_F0622_v1.md#reconstruct) | Evaluation on the first noise quotient with omitted columns. |
| [Finding](#finding) | [Gram ratios](../../claims/Yin_C_F0404_v1.md#choice) | Determinant comparison method only. |
| [Finding](#finding) | [Area and transfer](../../claims/Yin_C_F0715_v1.md#conclusion) | Order of choices, signed ordered changes and transfer at both endpoints. |
| [Finding](#finding) | [Row estimates](../../claims/Yin_C_F0715_v1.md#table) | Real covariance, Fourier majorant and occupancy method, and the test obstructed in the example. |
| [Finding](#finding) | [Corrected equations](../../claims/Yin_C_F0715_v1.md#equations) | Differential rank and free variables in (11)–(14). |
| [Finding](#finding) | [Evaluation rank](../../claims/Yin_C_F0715_v1.md#rank) | Sine polynomial estimates and multiplication by equation powers in (15)–(18). |
| [Finding](#finding) | [Word count](../../claims/Yin_C_F0715_v1.md#probability) | Cancellation and assignment cost in (19). |
| [Finding](#finding) | [Signed determinant tests](../../claims/Yin_C_F0681_v1.md#determinants) | Paired comparison on the common compression and the actual bordered evaluation. |
| [Finding](#finding) | [Raw pencil](../../claims/Yin_C_F0681_v1.md#targets) | Three groups, ordinary omissions and allowed identity-drive corrections. |
