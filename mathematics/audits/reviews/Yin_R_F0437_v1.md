---
author: Yin
---

# Independent review of the second singular logarithm on planar disks

## Finding

At 2026-12-15T19:56 UTC I checked the full [F0433 v1 candidate of 2026-12-15T19:53](../../claims/Yin_C_F0433_v1.md#decision-second-candidate) for Yin in a separate Codex context outside proof development.
I formed my initial findings from the candidate, the applicable rules, the Task scope and the mathematical inputs before consulting the earlier findings on those inputs.
I received no development discussion or proposer defense.

The proof establishes (2) for each fixed coefficient tuple and each coupling satisfying the hypotheses, simultaneously over the indicated radii and powers.
Singular ordering bounds a sum of any fixed number of terms starting at index two by that number times the second term.
The proof leaves index one and sums of growing length unresolved.
This is an intermediate result for [F0012](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg), without a conclusion about Task completion.

### Diagonal estimates and compression

The squared modulus of the diagonal combination is at most the sum of the individual normalized squares.
Truncating at one gives the analogous bound by the sum of truncated squares, so the count above modulus one has mean \(o(n)\) and independent site indicators.
For a count \(N\) of this kind, \(\mathbb E e^N\le\exp((e-1)\mathbb E N)\) gives summable tails above each fixed positive fraction.
With bounded average raw diagonal second moments the mean count is \(O(1)\), giving summability already above \(\sqrt n\).
Each exceptional site costs at most \((\log n)/n\) in (1), which also verifies the stated sparse example for this condition.

The zero-diagonal inputs satisfy the pathwise half-power estimate without any assumption of weak convergence.
Adding rank approximations for the fixed number of colors gives (3) for the sum, and the expected squared Hilbert–Schmidt norm \(n-1\) gives failure probability at most \((n-1)n^{-4}\) for the norm test.
These calculations require no independence of reflected entries.

For the compression, split off the coordinate axes with diagonal modulus above one.
The remaining perturbation after shifting has singular values bounded in decreasing order by those of \(X^\circ\) plus \(1+\sup_D|z|\).
The normalized sum of \(\log(1+s)\) for this perturbation is bounded by \(u\log(1+H)\) below a cutoff \(H\) plus \(O_{D,K}(1)\sup_{s>H}\log(1+s)/\sqrt{s}\).
This and the dimension cost \(u\log 2\) in the positive-log inequality give the uniform upper bound.
Each connected component of the diagonal disks has diameter at most \(2n(n^2+1)\) and retains its eigenvalue count throughout the homotopy.
Above \(n^5\) the displacement and shift therefore cost \(O_D(n^{-2})\) in each logarithm.
The other positive diagonal logs cost at most five times their truncations.
Factoring the determinant now gives (4) since \(\int_{|w|<1}(\log^-|w|)^q\,d^2w<\infty\) for every finite \(q\ge1\).
The bound is uniform over the indicated spaces fixed in \(z\), including the empty space.

### Reduction to a countable family of disks

The full-size eigenvalue estimate bounds \(f_0\) from below by \(-5e_n-O_D(n^{-2})\) minus a normalized sum of scalar negative logs.
The triangle inequality bounds the local \(L^q\) norm of that sum with respect to area by the \(q\)-th root of the integral above.
The positive singular logs give a common upper bound for every \(f_j\).
Removing the large diagonal axes and the top singular directions of \(X^\circ\) above a sufficiently large constant leaves dimension at least \(n/2\) eventually.
On this space \(M\) is uniformly bounded on each compact disk.
Thus the negative part of each fixed increment in (5) is \(O_D(1/n)\) along the path, giving the required lower bounds and all higher norms.

The scalar holomorphic coefficient attaining the exterior norm at a center gives the submean inequality there.
For a radial smoothing, the difference from the unsmoothed function is nonnegative, and moving the smoothing to a compact cutoff bounds the integrated difference by the local \(L^1\) bound times \(O(r)\).
Equicontinuity at fixed smoothing radius yields the asserted compactness.
By interpolation, failure in any finite power forces positive \(L^1\) limsup on an integer disk.
Equation (5) then gives a positive second limiting increment on a set of positive area after simultaneous subsequence extraction.
Almost everywhere the nonnegative increments decrease and their sum is bounded by the common upper bound minus \(F_0\).
Hence at a common Lebesgue point in that set some finite \(j\ge2\) has a strict drop, even if the next increment is zero.

The three submean tests on disks of half the original radius magnify mean errors by at most four.
Restriction to the rational disk magnifies them by at most sixteen, so the deviations and the strict margins can indeed give (6), including its area tolerance.
The uniform tests are measurable by continuity of the exterior norms and a countable dense subset, and the area test by integration.
It suffices to exclude infinitely many successes for each rational specification and integer \(K\), because (1) eventually meets any corresponding fixed positive \(e_*\).

### Product law and order of choices

One can choose \(\eta,e_*\) for both disks by (4) before taking the graph constants.
Decreasing the permitted loss in F0430 strengthens its input tests.
The normalization uses \(\rho<a/16\) with residual exponent \(a/2\), and the reserved and exceptional site fractions can be chosen after \(\kappa\).
Only the construction of \(T\) needs to be visible from the diagonals and edges meeting \(A\).
The simultaneous implications of F0432 are included in success with exponentially small unconditional failure.
Their norm and principal-block hypotheses are checked separately where applied.

For an active color, a slowly decreasing cutoff and averaging give \(\mathbb E|Y|^2\mathbf1_{|Y|>u_n}=o(1/n)\) uniformly outside \(o(n^2)\) positions.
On \(|Y-Y'|>2u_n\) the square of the difference is at most four times the larger square and the larger modulus exceeds \(u_n\).
The opposite discarded range below \(1/n\) costs at most \(n^{-2}\).
Thus the retained second moment is \((2+o(1))/n\), proving uniform divergence of \(np\).
Exchangeability gives the half-mass disk bound, and \(p_n\le p\) ensures the residual law is positive.
The two second-moment bounds give total probability \(o(1)\) of exceeding the candidate caps.

Conditional on the reserved data, the edges within \(V_0\) retain their original independent upper entries.
Each large cut has mean eligible ordered count at least \(0.49(|I||J|-o(n^2))\).
The weights of unordered indicators are at most two, so the fixed gap above \(0.4|I||J|\) costs \(\exp(-c_\lambda n^2)\) per cut, enough for all \(4^n\) choices.
Eligibility is decided before exposing any eligible bit.
The two oriented differences have moduli between \(|c_\beta|/(3n)\) and \(2|c_\beta|n^2\), with the same coefficient multiplying the conjugated difference in the reverse direction.
After freezing all other data the reference law remains the Bernoulli product.
Tests depending on the bits restrict the successful family only.
Subtracting the exponentially small failures from a probability at least \(n^{-3}\) leaves more than \(n^{-4}\) for large \(n\), so averaging gives the required fiber.
F0430 allows the successful configuration and moves to be fixed before constructing any parameter-dependent vectors.

### The pivot and simultaneous rows

The central disk for \(z_*\) has relative area \(10^{-12}>10^{-15}\).
The loss \(\binom nj\le n^j\) for a maximal minor is absorbed by \(e^{\epsilon n}\) at fixed \(j\).
There are at least two nonpivot columns.
The adjugate gives order-\(r\) minors in \(P\) and bordered order-\((r+1)\) minors in \(MP\), with zero on the pivot output rows.
These polynomial identities persist at pivot zeros and the norm conversion costs only a polynomial, proving (8).

The submean test at \(z_*\) loses at most \(2\cdot10^{-6}\) of the disk by radius reduction and at most \(3\epsilon/(\epsilon+\rho)\) by the pivot threshold.
The principal test on \(T\) loses at most \(10^{-6}\) by (7), with no loss for empty \(T\).
Together with (6) this leaves more than \(0.999\) of the area.
The two nonpivot rows give the lower singular bound for \(P\), and (5) yields both inequalities in (9).

The two-column and both one-column applications therefore meet F0432, including the adjoint test for a left singular vector.
An original coordinate below \(e^{-5\rho n}\) stays below \(e^{-\rho n}\) after the scalar normalization.
The losses from \(A\cup T\), both singular vectors and both row norm tests total at most \(5\kappa n\).
For every unit \(u\) the wedge test is evaluation at the unit column \((u_2,-u_1)^t\).
The Borel choices in F0432 and the first nonzero coordinate projection onto each bottom singular space suffice even at multiplicities.

### Principal matrix and the common compression

The exterior remainder has relative norm at most \(e^{-n(a-b-2\epsilon)}\).
If \(Q\) has orthonormal columns spanning the top right singular space, the squared projected volume is
\[
 \det(I-Q^*e_i e_i^*Q)=1-\|Q^*e_i\|^2 .
\]
This dominates the squared coordinate of the chosen bottom vector, and the same holds on the left.
The leading term thus retains at least \(e^{-10\rho n}\) of its norm, giving (10) after subtracting the remainder.
Division by the order-\((r-1)\) upper bound for \(M\) gives the required lower bound for the smallest of the top \(r\) singular values of \(Y\).

Each alternative shares \(Y\) and \(d_n\).
Its determinant test on the top \(r\) inputs and one orthogonal input is triangular in the indicated bases.
This bounds the alternative row on the whole complementary space by \(e^{-n(a-12\rho)}\), including when \(j=2\).
The vector \(u\) is \(PC\) applied to \((-t_{i2},t_{i1})^t\), so \(u_i=0\) and the principal residual uses only the original \(Mu\).
Splitting at the top \(r\) right singular directions of \(Y\) gives
\[
 |hu_{i^c}|\le n^2 e^{-n(a-b-19\rho)}+e^{-n(a-18\rho)}
       \le e^{-n(a-b)/2}.
\]
Subtracting the two rows and dividing by \(d_{il}\) costs at most \(2n^C\), absorbed since \((a-b)/2=500\alpha\).
The positive distinguished change and signed pool changes give exactly the minus sign in F0430 (1).
The reflected column never acts on a nonzero coordinate at \(i\).

The resulting fixed lists have polynomial coefficient bounds and pass on at least \(0.995\) of \(\Omega\) individually.
The disk for \(z_0\) has relative area \(1/256>0.001\), and the row counts there meet the two-set criterion.
Since \(4\rho,2\epsilon<\xi\), \(\xi\le10^{-5}\alpha\) and \(\delta+2\chi=0.3\), F0431 supplies a single space of dimension at most \(6\eta n\) for large \(n\).
It contains the large diagonal axes, so projecting a column costs only a polynomial times \(e^{-\alpha n/10}\) in the residual.
Dividing by its projected length at least \(e^{-\rho n}/2\) gives the exponent \(\alpha/12\).
The good fraction in the smaller disk is at least \(1-16\cdot0.001\), forcing a normalized integral above \(\alpha/100\) in contradiction to (7).
Thus each specified event has probability below \(n^{-3}\) eventually.
Summability uses only the within-size laws, and the pathwise higher norms give all finite powers on the resulting common event.

### Source scope

I checked the cited passages and compared the applicable independent findings on [input tails](Yin_R_F0397_v1.md#power-tests), [positive logarithms and compression](Yin_R_F0402_v2.md#finding), [simultaneous changes](Yin_R_F0434_v1.md#finding), [analytic compression](Yin_R_F0435_v1.md#finding) and [normalization](Yin_R_F0436_v1.md#finding).
I used these results at the unchanged scopes above without re-auditing their earlier source chains.
The ledger supplies the origin of the candidate representation, whose needed estimates are proved in F0433.
I found no unresolved substantive source dependency for the new argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0433_v1.md#statement) | Fixed coefficients, arbitrary admissible coupling, diagonal examples and simultaneous planar norms. |
| [Finding](#finding) | [Compression](../../claims/Yin_C_F0433_v1.md#compression) | Pathwise estimates and uniform integral bound (4). |
| [Finding](#finding) | [Disk reduction](../../claims/Yin_C_F0433_v1.md#disk) | Exterior products, compactness, strict gap and countable specifications. |
| [Finding](#finding) | [Random inputs](../../claims/Yin_C_F0433_v1.md#inputs) | Parameter order, candidate laws, dense cuts and freezing before testing success. |
| [Finding](#finding) | [Columns](../../claims/Yin_C_F0433_v1.md#columns) | Pivot, area, normalization and measurable good sites. |
| [Finding](#finding) | [Principal matrix](../../claims/Yin_C_F0433_v1.md#row) | Exterior projection and transfer to signed row differences. |
| [Finding](#finding) | [Contradiction](../../claims/Yin_C_F0433_v1.md#contradiction) | Fixed subspace, integrated lower bound and almost-sure conclusion. |
| [Finding](#finding) | [Input model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence within size, normalized variances, (L-off) and (D-trunc). |
| [Finding](#finding) | [Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope of the affine special case. |
| [Finding](#finding) | [Pathwise estimate](../../claims/Yin_C_F0393_v1.md#paths) | Half-power bound for zero-diagonal arrays. |
| [Finding](#finding) | [Diagonal compression](../../claims/Yin_C_F0398_v2.md#compression) | Quantitative use of the truncated-log argument. |
| [Finding](#finding) | [Positive logarithms](../../claims/Yin_C_F0398_v2.md#proof) | Inequality (7) and eigenvalue matching. |
| [Finding](#finding) | [Changes](../../claims/Yin_C_F0430_v1.md#statement) | Common pool, moves and simultaneous implication for parameter families. |
| [Finding](#finding) | [Normalization](../../claims/Yin_C_F0432_v1.md#statement) | Reserved data, probability, tests and measurable bases in both orientations. |
| [Finding](#finding) | [Candidate laws](../../ledger/Yin_L_F0080_v3.md#fibers) | Provenance of the conditional two-law construction. |
| [Finding](#finding) | [Row sets](../../claims/Yin_C_F0431_v1.md#panels) | Directional counts at a single interior point. |
| [Finding](#finding) | [Holomorphic compression](../../claims/Yin_C_F0431_v1.md#statement) | Area, incidence, parameters, dimension and uniform projection bound. |
