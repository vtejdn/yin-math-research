---
author: Yin
---

# Independent review of unrestricted exterior heights and recovery from the second singular value

## Finding

At 2026-12-15T23:01 UTC I independently checked the entire [F0472 v1 candidate of 2026-12-15T22:58 UTC](../../claims/Yin_C_F0472_v1.md#decision-heights-candidate) for Yin.
I was a separate Codex reviewer outside proof development.
I formed my findings from the candidate, the necessary mathematical inputs, the Task scope and applicable rules before checking the earlier reviews of the inputs and the ledger locator.
I received no development dialogue or proposer defenses.

The proof establishes (1), both uniform tail bounds off the stated exceptional set and (2) in both orientations for every allowed coupling.
The exponent at \(i=1\) uses \(\ell_2\).
Recovery at the possibly larger \(\ell_1\) scale, integration of unrestricted losses over exceptional sets and completion of F0012 lie outside this finding.

### The precise use of the growth assumptions

Each fixed continuity cutoff eventually qualifies, so the chosen cutoff tends to infinity almost surely.
The rank fraction above it has limsup bounded by the limiting tail at every fixed such cutoff.
The defining mean test gives \(J^+(A)/n\to\ell_\nu\), and \(\|A\|\le n\) by construction.
These are Borel choices from the deformation alone, including at repeated singular values.
In the site proof, cutting \(A\) again at a fixed \(C>1\) adds at most \(M_0n/\log C\) output dimensions.
The dimension allowances for the two exterior ranges and spread precede their respective choices of \(C\).
Thus the schedule, normalization and restoration estimates of F0460 and F0457 require only the displayed bulk bounds and sufficiently small rank fractions of \(L\).
Projection off the restricted range of \(L\) removes its action on the whole lifted input in the reduction of varying axes.
The remaining operator has norm at most \(n^2+n\) under the noise test, whose failure probability is at most \((n-1)n^{-4}\).
No estimate here depends on the magnitude of the discarded singular values.

For \(q=o(n)\) indices above \(h\), the sum off the exceptional set is at most \(q a+\sum_j(t_n(j)-a)^+\) for every fixed \(a>0\) in F0457.
After division by \(n\), taking the limsup and then \(a\to\infty\) gives zero.
This applies to \(h+1\) and to the interval ending at \(m+1\), where the sum dominates \((m+1-h)\ell_{m+1}\) and \(m+1-h\sim b^6\).
Only this pointwise part of the tail estimate is used.

### Heights on the grid

Eventually \(N\sim n\) and \(h<m<N-1\).
Including the rows and columns of \(T\) converts each scaled exterior entry into a minor of \(M\) of degree at most \(n\), also with the empty determinant equal to one.
The exterior matrix is nonzero off the finite spectra.
On every fixed closed disk a norming scalar coefficient at a maximum has the same positive maximum modulus as the matrix norm.
Its mean log deficit is \(O(n)\) by factorization and bounds that of the matrix from above, independently of the size of the maximum or the exterior dimension.
The pointwise norming argument also supplies submean at every nonzero value.
Consequently each separate centering gives the uniform \(L^1\) bound after division by \(n\).

Moving the radial convolution to a smooth cutoff costs \(O_R(\sigma)\) in the integral of the nonnegative increase on \(D_{R+2}\).
The kernel derivative costs \(O(\sigma^{-3})\) and the enlarged radius is \(\sigma^4\), giving oscillation \(O_R(\sigma)=o(b^{-40})\).
The union over \(m+2\) indices and bounded overlap of the original disks then charge at most \(O_R((m+2)b^{100}\sigma)=o(1)\) area to discarded disks.
The resulting comparison to each actual supremum survives restoration of its own constant.
The increment is \(-\log s_j\) off the spectra, so contraction of the positive part gives the second estimate of (1).

### Conditional comparisons

The exposure at \(D_0\), then \(T\), then outside the induced graph on \(V_0\) uses sets known before each exposure.
Both \(H\) and the entire correction \(K\) are fixed as functions of \(z\).
The remaining marks keep their product law before imposing any success event.
The eligible cuts descend to \(V_0\), and the fixed nonzero active coefficients give polynomial bounds on both directed weights and their reciprocals.
With \(u=1/2\) one can take \(\eta<u/100\) small enough also for the common axes, and then \(\kappa<\varepsilon/20\) before choosing the graph norm constants.
The real score \(t\) and permission by identical binary labels satisfy F0471 with zero error, including ties.
Its precision is simultaneous over all \(\tau\ge n/b^3\), so choosing \(\tau=t-G/10\) from the member costs no enumeration of heights.

At a prescribed central point the bound \(n^{-20}\) is on the mass of membership together with failure in the remaining law.
The finite tests use continuous polynomial maxima, ordered Borel bases and integrals of measurable indicators.
Strict violations of a directional count persist on a neighborhood of the direction, permitting a countable dense test.
Integrating the failure mass and applying Markov gives \(4n^{-20}\) at relative threshold \(1/4\).
Summing over both orientations, \(O_R(n^{1/100})\) disks and at most \(m\) indices is summable.
The site failures are separately summable on the eventual bulk and rank prerequisites by the single-size uniform bounds.
Each marginal can be extended by the conditional law of its candidates and marks given the original entries, so the argument uses no independence across sizes.
On a retained disk the loss from (1) inside the half disk is at most \(4b^{-60}\).
Thus each qualifying index admits the required central point.
There \(s_1\le e^{-t+2w}\) and the one-vector tests give at least \(ce^{-b^3}/\sqrt n>e^{-l}\) on all but \(\kappa n\) ordinary sites per side, leaving enough positive sources in \(V_0\).

For a positive label, compression off the site retains in each leading exterior vector the norm of the projection of the coordinate axis onto the corresponding bottom \(j\)-space, by the rank-one Gram determinant.
Their product is at least \(e^{-2l}\), while the relative remainder is bounded by \(s_j/s_{j+1}\le e^{-G+4w}\).
Thus (4) holds separately for the original and every permitted higher alternative at this site.
The star change preserves the deleted block and \(\det H\), so the alternative lower bound and the original upper bound yield \(v'_j\le v_j+4l\).
The order then gives \(v'_{j-1}\le v_j-t+4l\).
Both are upper bounds on the entire enlarged disk by the definition of the alternative suprema.

### Annular tests and the common spaces

The largest exterior entry loses at most \(\log\binom Nj\le m\log n=o(w)\) in the logarithm.
With this pivot the adjugate columns and their residuals use minors of orders \(N-j\) and \(N-j+1\) of \(S\) with the same factor \(e^{-v_j}\det H\).
Polynomial matrix size factors fit (5).
In particular \(|p|\le1\) and \(\log|p(z_*)|\ge-2w\).
The mean deficits of this pivot and the three exterior norms are \(O(w)\) on each annulus and on \(D\) by F0469.
Removing mass \(O(w/l)\) leaves at least \(0.9\) of the annulus law.
Only the original member needs these deficit tests.

The block \(pI_j\) gives the pair lower singular bound \(e^{-l}\).
The relative residual \(e^{-t+2w+l}\) fits F0450, and \(2b^3+\max(l,2w)\le3l\) bounds both logarithmic change-of-basis costs.
The two singular-vector and two row-norm losses together with \(n-|V_0|=o(n)\) fit \(\varepsilon n\).
Testing a unit column \((y_2,-y_1)^{\mathsf T}\) gives the wedge test for every unit \(y\), also at the central point.
At measured points the two increments differ from the corresponding signed singular logarithms by at most \(2l\) each, so the original compression still works with relative remainder at most \(e^{-G+4l}\).
For the alternative let \(A'\) be the volume of the images of the extended leading right vectors of the deletion.
Then \(A'|q_i|=\|\bigwedge^{N-j}Y^{(i)}\|\) and \(A'\|q^*S'\|\le\|\bigwedge^{N-j+1}S'\|\).
Inserting the common \(|\det H|\) yields the two bounds with loss \(8l\).
For the wedge vector \(u\) the changed column disappears since \(u_i=0\).
Testing the changed row costs at most \(2e^{-t+18l}\), so subtraction and division by the distinguished weight fit \(e^{-t+G/10}\).
Identical copies with zero losses meet the test count, and F0471 with basis exponent \(3l\) gives the asserted pair space since \(2n/b^{16}+O(l)=o(G)\).

The lift adds only coordinates in \(T\subset E\) and has the same residual extended by zero.
At \(\theta=10\eta\) the axes outside the common set fit the allowance, and \(1/100+1/10+\log_4 3<1\) leaves the sum of extra dimensions \(o(n)\) even with \(m^2\) pairs per disk.
Projection back to \(O\) contracts distances.
The logarithmic cost \(O(b^2)\) is \(o(G)\).
The transpose exchanges the weights and retains the singular values, with its own pivots and common space.
The point exclusions beyond (1) cost \(O(mw/l+n^{-10+1/100})=o(1)\) uniformly for both orientations together.

Each jump meets (3) because \(w=o(G)\).
Combining its columns costs at most \(\sqrt j e^l\) in distance, and the component of a unit pivot vector outside \(Y_j\) is bounded by \(e^{-2G+4l}\).
Equal dimensions give the inverse bound two, with the strict gap fixing \(Y_j\) despite any internal ties.
If there is a jump at or after \(k=\max(2,i)\), then \(\ell_k>0\) and \(e^{-\ell_k}\) bounds the initial residual for any ordered basis.
Before each subtraction the norm is bounded by the current residual bound times \(e^{\ell_j+2Gd}\), using the initial unit norm first and orthogonality to the preceding jump space thereafter.
All intervening drops are below \(2G\) by monotonicity and the jump threshold.
The factor \(e^{\ell_j}\) cancels in both the subtracted distance and residual estimates.
The factors \(3e^{4l+2Gd}\) together cost \(O(mG)\) in the logarithm because the counted intervals are disjoint.
The tail at \(m+1\) bounds the first negative log of the last interval by \(2n/b^2+2mG\).
With no jumps at or after \(k\) this bounds \(\ell_k\) itself, so the unit norm suffices.
Summing the distances and final remainder gives (2) since \(mG=o(n/b^2)\).

### Source scope

I found no unresolved mathematical or source attribution issue in the new deductions.
I checked the applicable earlier findings for [pivots and volume ratios](Yin_R_F0439_v1.md#finding), [marks](Yin_R_F0445_v1.md#finding), [polynomial deficits](Yin_R_F0453_v1.md#finding), [ordinary normalization](Yin_R_F0454_v1.md#finding), [smoothing](Yin_R_F0455_v1.md#finding), [singular spaces](Yin_R_F0456_v1.md#finding), [deformation sites](Yin_R_F0461_v1.md#finding), [conditional exposure](Yin_R_F0463_v1.md#finding), [bulk cutoffs](Yin_R_F0464_v1.md#finding), [annular estimates](Yin_R_F0473_v1.md#finding) and [ordered changes](Yin_R_F0475_v1.md#finding).
I used their unchanged inputs at the scopes below without repeating the full earlier proof chains or external proof audits.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0472_v1.md#statement) | All hypotheses, heights, area estimates, both tails, spaces, bases and quantifiers in (1) and (2). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0472_v1.md#proof) | Entire proof beginning with the growth assumptions, exceptional area, normalization and smoothing. |
| [Finding](#finding) | [Central comparison](../../claims/Yin_C_F0472_v1.md#order) | Complete probability argument, scores, labels, deletion, alternative suprema and source selection. |
| [Finding](#finding) | [Annuli and columns](../../claims/Yin_C_F0472_v1.md#columns) | All pivot, annulus, projection, signed move and polynomial recovery estimates. |
| [Finding](#finding) | [Common spaces](../../claims/Yin_C_F0472_v1.md#common) | Both orientations, dimensions, joint area, strict gaps, successive subtraction and endpoints. |
| [Finding](#finding) | [Model](../../claims/Yin_C_F0460_v1.md#statement) | Independent zero-diagonal noise and deformation, omitting the positive log growth restriction. |
| [Finding](#finding) | [Bulk split](../../claims/Yin_C_F0460_v1.md#proof) | Cutoff from the deformation, vanishing rank and bulk bounds. |
| [Finding](#finding) | [Site adaptation](../../claims/Yin_C_F0460_v1.md#sites) | Order of auxiliary cutoffs, projection, spread and restoration without integrated losses. |
| [Finding](#finding) | [Grid](../../claims/Yin_C_F0451_v1.md#disks) | Radii, covering, count and overlap of the original disks. |
| [Finding](#finding) | [Question](../../ledger/Yin_L_F0080_v11.md#annuli) | Context locator only. |
| [Finding](#finding) | [Task](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Scope of the affiliated evaluation question only. |
| [Finding](#finding) | [Deformation sites](../../claims/Yin_C_F0457_v1.md#statement) | Filtration, normalization, tail off the exceptional set, conditional rates and common axes with F0460's adaptation. |
| [Finding](#finding) | [Polynomial deficit](../../claims/Yin_C_F0449_v1.md#transfer) | Mean deficit from a disk maximum by factorization. |
| [Finding](#finding) | [Smoothing](../../claims/Yin_C_F0451_v1.md#mesh) | Radial convolution, derivative and overlap estimates with the new centerings. |
| [Finding](#finding) | [Ordered changes](../../claims/Yin_C_F0471_v1.md#statement) | Permission, parameters, failure mass, Borel scope and arbitrary precision. |
| [Finding](#finding) | [Normalization](../../claims/Yin_C_F0450_v1.md#statement) | Bounds (1)–(3) as transferred to the deformation for single vectors and pairs. |
| [Finding](#finding) | [Marks](../../claims/Yin_C_F0441_v1.md#statement) | Independent choices, eligibility and both directional weights. |
| [Finding](#finding) | [Exposure](../../claims/Yin_C_F0459_v1.md#mesh) | Product law in the interior with the full correction frozen. |
| [Finding](#finding) | [Deletion](../../claims/Yin_C_F0452_v1.md#row) | Both leading exterior vectors and the error after compression. |
| [Finding](#finding) | [Pivot tests](../../claims/Yin_C_F0452_v1.md#pivot) | Measurability and transfer to arbitrary couplings. |
| [Finding](#finding) | [Adjugate](../../claims/Yin_C_F0435_v1.md#pivot) | Scaled minor identities and the common nonpivot block. |
| [Finding](#finding) | [Annulus law](../../claims/Yin_C_F0469_v1.md#statement) | Central lower bounds and mean deficits on each annulus and the disk. |
| [Finding](#finding) | [Row projection](../../claims/Yin_C_F0435_v1.md#row) | Projected volume, one extra column and testing a change at a star. |
| [Finding](#finding) | [Polynomial consequence](../../claims/Yin_C_F0471_v1.md#columns) | Restricted law, central tests, both basis bounds, additive loss, axes and dimension. |
| [Finding](#finding) | [Subtraction](../../claims/Yin_C_F0452_v1.md#common) | Lifts, projection and disjoint intervals with the new tail endpoint and precision. |
