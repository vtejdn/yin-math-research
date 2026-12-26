---
author: Yin
---

# Independent review of the last projected singular direction under exact symmetry

## Finding

On 2026-12-26T08:11 UTC an isolated agent independent of proof development reviewed the complete statement and argument of [Yin_C_F0569_v1](../../claims/Yin_C_F0569_v1.md#statement) at its [candidate decision](../../claims/Yin_C_F0569_v1.md#decision-symmetric-candidate).
The initial inputs were the fixed candidate, its specified mathematical dependencies, the two indicated Task scopes and the applicable rules.
I checked the underlying definitions and source statements needed at those interfaces without consulting development discussions or earlier reviews.

**Verdict.** The argument establishes the full one-sided projection at index two and the centered determinant comparison on the stated sizes.
I found no mathematical gap requiring repair.
I use the hypotheses on inverses as in the cited comparison, with the true full inverse defined over the field and the changed principal block and ordinary Schur complement invertible there.
The approximation concerns the ordinary restriction of the true inverse.
The result allows arbitrary coupling across sizes and retains the exact reflection sign, the specified active coordinates, exact transpose symmetry including the principal change, and the sample-dependent scalar common to all disks and sheets.
It provides no assertion of symmetry under perturbation or completion of the general planar problem.

### Polarization and the second index

The frozen blocks through the omitted sites leave the same border at both members of an exterior change.
Symmetry at every successful corner identifies the border row with the transpose of the column, including their linear coefficients by taking differences.
The changed edges avoid the center's diagonal, so the two summands in the change of the deleted matrix have the stated row and transpose column.
The inverse difference is symmetric, and its two cross terms in the scalar polarization are equal.
Factoring it as \(\widehat D^{-1}(\widehat D-D)D^{-1}\) gives (1) with both minus signs from the responses canceled.
This also gives (2) before Boolean reduction.

In the estimates from index three on, the reflected term vanishes on the signed maximal-minor column \(a_i\) because the observed block satisfies \(R_i a_i=0\).
After multiplication by the witness adjugate the remaining factor is the scalar witness determinant times \(B\) acting on the vector sum.
The bounded inverse removes \(B\) on the enlarged chart, and the transpose uses \(B^{\mathsf T}\).
The primary forces still have lower stretch \(c/n\) on disjoint supports.
Thus the signed minors and scalar differences use the original level-independent weights.

At index two the gap \(t\ge u+\alpha n\) of the second-index disk test suffices to isolate the leading plane at the specified point.
Four positive differences give eight padded columns with residual supported on the available sources.
Their minimum stretch costs only a polynomial by the ordinary force estimate, so each four-axis determinant is covered by the degree-four single-frame test.
Equal regularity labels and scaled minor bounds give separate right inverses on the surviving lists at a common annulus point outside probability \(o(1)\) for each pair.
The minimum corner score orders the two bounds for the Schur entries.
Each entry of \(\Delta\) is a sum of at most four products of linear forms, hence has symmetric rank at most eight.
The corner reduction therefore deletes at most 32 axes for all four entries while retaining the exponent.
With \(F(x)=0\), prescribing \(\widehat F(y)e_j\) in (1) reads each component of \(U(x)e_j\) at cost \(e^{o(n)}\).
This gives the required full exponent on the kernel.
The signed-minor directions, the recovery of the unforced columns and the projected tail from index three then give the plane estimate on gap disks.
On complementary disks the next projection suffices since \(\ell_2\le\ell_3+\alpha n+O(w_{\rm grid})\), with the whole tied group covered by the later projections or the tail.

### Quadratic matrices and the cubic estimate

The first completion uses bounded combinations of the symmetric coefficients of \(S\), so it preserves symmetry.
Its pairing estimate gives both \(\det R=O_*(a\epsilon)\) and the pairing with \(L_0\) in coefficient norm.
The determinant input to this first extension is the bound for \(S\) on the base member's entire cube.
Pairing with \(\operatorname{diag}(d_0,\nu)\) gives \(R_{22}=O_*(\epsilon)\), whence \(R_{12}=O_*(\sqrt{a\epsilon})\).
The ordinary polynomial product bound applied to the two diagonal entries of \(L_0\) gives \(\|(L_0)_{22}\|_c\lesssim d^2/a\).
Both the pairing and the determinant scale by \(d^{-2}\).
For the alternative, (3) bounds the off-diagonal by \(O_*(d)\) on the restriction, and division by its first diagonal entry bounds the other diagonal by \(O_*(d^2/a)\).

For (6), the successive coefficients down to \(x_0^2\) give the asserted errors for \(\nu',C,D'-h^2\).
The constant coefficient gives \(B^2=(l^2+A)h^2+O_*(\lambda)\) in the notation of that factorization.
Thus a lower bound for \(\|P_{12}\|_c\) forces \(\|h\|_c\gtrsim1\) for sufficiently small \(\lambda\).
The coefficient of \(x_0\) controls \(h(lh-B)\), and substituting back controls \(Ah^2\).
All product lower bounds here concern ordinary polynomials of fixed degrees, so both divisions cost only fixed powers of \(K\).
The explicit linear factor uses just the original linear arguments and \(x_0\).
Testing the pairing against its three lifted squares recovers \(R_{1,22}, R_{1,11}\) and \(R_{1,11}+R_{1,22}-2R_{1,12}\) to order \(O_*(\lambda)\).
For \(\lambda\) above the reciprocal polynomial threshold the bounded estimate already has that strength after increasing the power of \(K\).

Consequently subtracting \(R_1\) from the bounded normalized alternative preserves its \(O_*(\lambda)\) determinant bound on corners.
Undoing the scaling gives \(O_*(a\epsilon)\) for the determinant of \(L_0+\Delta\).
The quartic extension uses at most sixteen additional linear forms, independently of their norms.
Its coefficient bound survives further restrictions, so recomputing \(d\) there gives (7) even if the off-diagonal scale has decreased.

In (8) the disjoint four-axis lifts leave only the chosen positive diagonal coefficient undetermined by mixed differences.
The right side vanishes on that pair, controlling the diagonal, and first differences then control the terms involving \(x_0\).
Thus the bilinear norm is bounded independently of \(\|E\|\).
To prescribe \(\widehat F(y)E\beta=e_j\) for a unit \(\beta\), the matrix \(e_j(E\beta)^*/\|E\beta\|^2\) has admissible norm since \(\|E^{-1}\|\lesssim1\).
This proves the bound for \(U_1\) on \(X\) and covers the larger \(\lambda\) case.

For small \(\lambda\), subtracting the individual sections in \(x_0=0,\ \Lambda x_+=0\) preserves the value of \(g\) on each lift.
The separate lifts of \(\bar\beta\) give the product \(1\) in (9) because \(\beta^{\mathsf T}\bar\beta=1\).
This gives a uniform lower bound for every scalar quadratic of \(L_2\) in a unit column.
After the bounded shear it controls both diagonal norms, and (7) forces a lower bound on the off-diagonal norm by the ordinary product estimate.
Hence the second factorization applies.
The lifted product for \(k\) has modulus bounded below and both factors are bounded above, giving the required lower bound at \(y_\beta\).
For \(x\in X\) with \(\beta^{\mathsf T}g(x)=0\), (9) now bounds \(\beta^{\mathsf T}k(x)\) to order \(O_*(\lambda)\).
The same precision in (8) follows for arbitrary bounded \(y\), allowing the prescribed images above.
Applying this to the adjugate columns uses no lower bound for \(g(x)\) and covers its zero and isotropic values.

For the orthogonal projection \(Q\) onto \(X\), \(I-Q\) factors through \(F\).
The difference of a cubic at \(x\) and \(Qx\) therefore belongs on the cube to \(\mathcal W(F)\).
In the remainder term only \(U_1\) needs to be projected, leaving \(R_1\) on its actual corners.
The adjugate is linear in order two and the normalized product equals \(d^{-2}U\operatorname{adj} S\,E^{-1}\).
The return cost satisfies \(d^2\|E\|\lesssim ad\), yielding (4) from \(ad\lambda\le a\sqrt{a\epsilon}\).

### Ordered changes and recovery

For the first-index test the grouped cube already supplies comparable Schur norms at every retained corner at the specified point, by the principal deletion and leading cofactor bounds.
The finite extra annulus tests thus preserve positive mass.
With \(t=v_1-v_0,\ u=v_2-v_1\), the disk gap gives \(\epsilon\le a\) eventually, and ordering by \(t+u\) bounds the alternative determinant at the base member's scale.
The bounded congruence uses a common nonvanishing quadratic direction across finitely many corners and an invertible shear at the base.

For each of the three column pairs, the diagonal substitution from the four entries of \(F\) is invertible.
The Boolean product argument uses at most \(4\cdot2+4\cdot4=24\) axes.
For a pair of members, (2) puts the corresponding scalar difference in the product space of the four selected forms with \(V_1\).
The two augmented minors control the quotient on the two spans separately, including when a tested scalar vanishes identically.
The three scalar comparisons and the triangle inequality control the full matrix norms in both directions.
Together with the separate lower tests for the first diagonal this gives (3), including the off-diagonal bound on every required restriction.

The directions annihilating \(\Lambda\) are chosen from the base before testing centers.
The four-axis and four-direction determinants have uniformly nonzero coefficient norms on the diagonal, and the padded frame has polynomial inverse substitution cost by its central identity and disjoint forces.
At fixed parameter the product of all tests has bounded rank by expansion in the two finite data lists on the finitely many choice classes.
The measurable choices, diagonal site losses and averaging give availability at mass at least \(1/4\) on enough centers for packet selection.
The order is independent of the parameter.
The packet estimates apply to the original product law of the unexposed marks, with symmetry included in the tested event at every member.

Choosing \(\xi\) after the dimensions absorbs the fixed powers of \(K\) in (10), since \(u\ge-O(w_{\rm grid})\) and \(a\sqrt{a\epsilon}=e^{-3u/2-t/2+o(n)}\).
There is no upper restriction on \(t/n\).
Each alternative has a fixed surviving list on a positive mass, and their intersection has at least 27 axes.
Further restriction preserves the product-space error.
Pigeonholing the marks gives the same list for the base directions.
Removing \(B\) at the sampled parameter leaves scalar sums of the original polynomial minors with fixed weights.
Annulus transfer applies separately to the two alternatives before subtraction on the common inner disk.

The detecting row annihilates the restricted product space and its disjoint powers give nonzero polynomials for every nonzero functional.
The direction test and marked observation therefore apply with \(m_R=t/2\).
The recovered column has central norm at least \(e^{-g_0}\) off the stated exceptions and residual \(e^{-t+O(w_{\rm grid})}\).
The unprojected tail costs at most \(e^{u^++O(w_{\rm grid})}\) times that residual, and the projected tail only \(e^{\alpha n+o(n)}\) times it.
This gives the claimed leading-line bound.
The identical right lines on a gap disk give the product bound after taking the sum of the removed spaces.
On complementary disks the two plane estimates give the exponent \(102\alpha n+O(w_{\rm grid})\).

In both disk arguments a tested failure of probability above \(n^{-6}\) would supply a successful primary cube on an exterior event of polynomial probability exceeding the packet and marked observation losses.
The recovered spaces then contradict failure at the selected base, with slack for rational approximation.
The resulting specified-point upper bound \(n^{-6}\) is summable over the \(O(n^{1/100})\) disks and sizes.
Bounded overlap at each annulus radius after area weighting handles the single-frame exceptional sets.
The added dimensions per chart cost \(O(n^{1/100+1/4})\), and the common axes count once.
The countable exhaustion with vanishing allowances, the inverse approximation and both inclusions of the one-logarithm comparison thus give convergence in area with scalar centering.
The input space uses the conjugate of the transpose removal.
The centered exponential estimate for algebraic determinants of degree \(O(n)\) gives the finite local norm upgrade with the maximum over sheets and the normalized channel factor \(q\).

**Source scope.** I checked the cited project results at the indicated statements and uses, including the changes to the earlier arguments that used separation.
The new steps use elementary polynomial, matrix and finite-dimensional norm calculations.
I found no unresolved source use here.
I used the underlying project results at their stated scopes without re-auditing all their prior dependencies.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Claim](../../claims/Yin_C_F0569_v1.md#statement) | Exact ordinary symmetry, full projection at two and centered all-sheet comparison. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0569_v1.md#argument) | Complete proof from scalar polarization through scalar centering and the finite local norms. |
| [Finding](#finding) | [Second index](../../claims/Yin_C_F0569_v1.md#second) | Separate surjections, gap disk and complementary estimates. |
| [Finding](#finding) | [Cubic estimate](../../claims/Yin_C_F0569_v1.md#deterministic) | Congruence, costs, deletion counts and the original corner quotient. |
| [Finding](#finding) | [Completion](../../claims/Yin_C_F0569_v1.md#completion) | Both determinant extensions, scaling, linear square and remainder. |
| [Finding](#finding) | [Separate kernels](../../claims/Yin_C_F0569_v1.md#polarization) | Diagonal control, two lifts, sheared factorization and return to the cube. |
| [Finding](#finding) | [Comparisons](../../claims/Yin_C_F0569_v1.md#selection) | Ordered parameter tests and bounded rank using a single frame. |
| [Finding](#finding) | [Recovery](../../claims/Yin_C_F0569_v1.md#recovery) | Common direction, scalar sums, leading line and area limit. |
| [Finding](#finding) | [Planar question](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Input and coupling scope of the partial result. |
| [Finding](#finding) | [Arrays](../../tasks/Yin_T_F0013_v2.md#input-model) | Within-size independence, scaling, L-off and D-trunc. |
| [Finding](#finding) | [Principal deletion](../../claims/Yin_C_F0567_v1.md#statement) | Symmetric case with exact reflection, frozen correction and two active coordinates. |
| [Finding](#finding) | [Strict block](../../claims/Yin_C_F0566_v1.md#statement) | Field, centering and normalization conventions only. |
| [Finding](#finding) | [Projection](../../claims/Yin_C_F0562_v1.md#statement) | Form and quantifiers of the index-two estimate being established under symmetry. |
| [Finding](#finding) | [Primary cube](../../claims/Yin_C_F0566_v1.md#primary) | Exposure, grouping, comparable cofactors and scaled bounds. |
| [Finding](#finding) | [Second-index disk](../../claims/Yin_C_F0562_v1.md#disk) | Gap, heights, minimum score and projection qualification. |
| [Finding](#finding) | [Site theorem](../../claims/Yin_C_F0539_v1.md#statement) | Separate polynomial tests at the specified, variable and annulus points. |
| [Finding](#finding) | [Later indices](../../claims/Yin_C_F0540_v1.md#ordinary) | Ordinary correction, singular expansion and full projections from three on. |
| [Finding](#finding) | [Witness](../../claims/Yin_C_F0540_v1.md#stars) | Maximal-minor cancellation and bounded active block in (8). |
| [Finding](#finding) | [Packets](../../claims/Yin_C_F0523_v1.md#selection) | Equal labels, weak order, two alternatives and common pool. |
| [Finding](#finding) | [Lists](../../claims/Yin_C_F0562_v1.md#mixed) | Disjoint forces and separate four-axis substitutions. |
| [Finding](#finding) | [Signed minors](../../claims/Yin_C_F0562_v1.md#division) | Scaled determinants, kernel directions and transfer with the new kernel estimate. |
| [Finding](#finding) | [Corner reduction](../../claims/Yin_C_F0541_v2.md#argument) | Symmetric rank and diagonal deletion for the quadratic difference. |
| [Finding](#finding) | [Plane recovery](../../claims/Yin_C_F0562_v1.md#recovery) | Unforced responses, projected tail and lifting. |
| [Finding](#finding) | [Complementary disks](../../claims/Yin_C_F0562_v1.md#finish) | Area sum and ties at the second index. |
| [Finding](#finding) | [Cube notation](../../claims/Yin_C_F0565_v1.md#statement) | Norms, restrictions and entrywise product space. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_F0565_v1.md#argument) | Base completion, bounded coefficients and determinant pairing. |
| [Finding](#finding) | [Extensions](../../claims/Yin_C_F0565_v1.md#extension) | Base pairing and bounded-argument quartic extension at both deletions. |
| [Finding](#finding) | [Projection](../../claims/Yin_C_F0565_v1.md#quotient) | Cubic restriction modulo the four forms and handling of the remainder. |
| [Finding](#finding) | [First-index disk](../../claims/Yin_C_F0566_v1.md#argument) | Qualification, gap and required product. |
| [Finding](#finding) | [Fixed parameters](../../claims/Yin_C_F0566_v1.md#choices) | Primary and exterior counts, marks, directions and observation losses. |
| [Finding](#finding) | [Annulus scales](../../claims/Yin_C_F0566_v1.md#parameters) | Good parameters and base scales before the median construction. |
| [Finding](#finding) | [Positive mass](../../claims/Yin_C_F0566_v1.md#packets) | Parameter-independent order and bounded-rank pair selection. |
| [Finding](#finding) | [Augmented minors](../../claims/Yin_C_F0564_v1.md#test) | Coefficient bounds and substitution on one padded list. |
| [Finding](#finding) | [Quotient](../../claims/Yin_C_F0564_v1.md#ordered) | Cofactor lower bounds on both spans and quotient norm comparison. |
| [Finding](#finding) | [Test product](../../claims/Yin_C_F0566_v1.md#mixed) | Finite rank, measurability and center availability. |
| [Finding](#finding) | [Common sublist](../../claims/Yin_C_F0566_v1.md#transfer) | Restriction of the error and pigeonholing the marks. |
| [Finding](#finding) | [Detecting row](../../claims/Yin_C_F0566_v1.md#directions) | Cubic annihilation and nonvanishing for every unit functional. |
| [Finding](#finding) | [First column](../../claims/Yin_C_F0566_v1.md#recovery) | Annulus transfer, scalar observation and residual bounds. |
| [Finding](#finding) | [Integration](../../claims/Yin_C_F0566_v1.md#area) | Specified-point estimate, annulus losses, dimensions and norm upgrade. |
| [Finding](#finding) | [True inverse](../../claims/Yin_C_F0540_v1.md#projection) | Later singular sums, inverse approximation and conjugate input space. |
| [Finding](#finding) | [Residual comparison](../../claims/Yin_C_F0542_v1.md#statement) | Both inclusions at rank two and scalar replacement. |
| [Finding](#finding) | [Boolean multiplication](../../claims/Yin_C_F0564_v1.md#argument) | Dimension argument for four forms at degrees two and three. |
| [Finding](#finding) | [Central experiment](../../claims/Yin_C_F0542_v1.md#central) | Principal pivot, fixed minimizing corner and bordered minors at index two. |
| [Finding](#finding) | [Signed directions](../../claims/Yin_C_F0542_v1.md#recovery) | Common axes, padded lower stretch and unforced scalar observations. |
| [Finding](#finding) | [Ordinary estimates](../../claims/Yin_C_F0523_v1.md#statement) | Force bound and recovery from the first channel. |
| [Finding](#finding) | [Ordinary sites](../../claims/Yin_C_F0502_v1.md#statement) | Permitted ranges and the singular tail on regular charts. |
| [Finding](#finding) | [Corrections](../../claims/Yin_C_F0563_v1.md#statement) | Definition of the frozen class only. |
| [Finding](#finding) | [Principal change](../../claims/Yin_C_F0509_v1.md#ordinary) | Deterministic choice and approximation of the true ordinary restriction. |
| [Finding](#finding) | [Marked observation](../../claims/Yin_C_F0522_v1.md#statement) | Common pool, direction condition and dimensions on the enlarged disk. |
| [Finding](#finding) | [Annulus law](../../claims/Yin_C_F0492_v1.md#statement) | Positive mass transfer and lower bounds for scaled minors. |
| [Finding](#finding) | [Algebraic norms](../../claims/Yin_C_F0506_v1.md#statement) | Centered exponential estimate for the normalized logarithm. |
| [Finding](#finding) | [Norm criterion](../../claims/Yin_C_F0506_v1.md#limit) | Upgrade from convergence in measure with one centering over the sheets. |
