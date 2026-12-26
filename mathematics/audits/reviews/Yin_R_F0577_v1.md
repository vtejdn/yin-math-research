---
author: Yin
---

# Independent review of the centered determinant limit on exact transpose sizes

## Finding

At 2026-12-26T08:51 UTC a separate agent acting for Yin reviewed the complete [C_F0574 v1 candidate](../../claims/Yin_C_F0574_v1.md#decision-forms-candidate) dated 2026-12-26T08:45.
The reviewer had no part in developing the proof and received the fixed candidate, its specified mathematical inputs, the applicable rules and the review assignment.
No development discussion, author defense or prior review finding was supplied or consulted.
I checked both signs, the supporting calculations and the applications of the fixed results below, taking those results at their established scopes.

**Verdict.** The argument proves the statement as given.
I found no mathematical gap requiring repair.
This covers each fixed finite menu of deterministic tests, on the realized field-invertible sizes passing an exact transpose test, for any coupling of sizes.
The real centering can depend on the sample and size.
There is no lower probability requirement on success and no simultaneous assertion over an unrestricted choice of tests after observing the array.

### Changes of coordinates and the two signs

Diagonal unitary conjugation preserves independence within a size, the off-diagonal absolute values and the diagonals.
Invertible channel changes \(U,V\) preserve the dimensions in strict expansion and add \(\log|\det U|+\log|\det V|\) to both logarithms after their respective normalizations.
For the free side this is the channel cancellation used in C_F0571, with the factor \(q\) canceling the normalized channel trace.
One can check the factor directly for left multiplication by \(e^K\) with \(K=K^*\), after discarding a unitary.
For \(A_t=e^{tK}A\), differentiation under the trace of the logarithm by its resolvent integral gives
\[
 \frac{d}{dt}\frac12\tau_q\log(A_t^*A_t+\epsilon I)
 =\tau_q\!\left(K A_t(A_t^*A_t+\epsilon I)^{-1}A_t^*\right).
\]
At finite logarithmic determinant the range support is full by finiteness of the algebra.
The positive contraction following \(K\) thus tends strongly to the identity as \(\epsilon\downarrow0\), so integration from zero to one gives \(\tau_q(K)\) by bounded convergence.
Taking adjoints gives the other side.
For a given centering the resulting comparison errors agree at regular levels, so one may use the centering of the first passing test at each size on the common probability-one event.

Two successful choices at an eligible edge force \(C^{\mathsf T}=\tau\bar d C/d\).
Since \(C\ne0\), the multiplier squares to one.
If \(C\) has neither transpose sign, each eligible edge separately allows at most one mark value after freezing the other colors and the candidates.
The bound \((1-b_n/n)^{c n^2}\) and the exceptional cut probabilities are summable.
In either allowed type the right and left radicals agree, so a complement to the radical gives the nonsingular block by congruence over the field.

For the positive sign, the scalar correction retains symmetry.
I checked the uses of the reflection assumption in the deletion and cofactor proofs.
At the primary center the disjoint column forces require only nonzero scalar increments and the bounded inverse of \(B\).
The transpose identity of the bordered observations follows from symmetry at the successful corners, so the single-frame determinant differentiation still applies.
For an exterior star the actual row and column changes have zero central block, and subtraction of the two successful identities gives \(v_0=u_0^{\mathsf T}\).
The projection above \(r\) kills the reflected change on the kernel of the observed rows before removing \(B\) from the remaining sum.
These arguments never require a reflection identity on the discarded samples.

For the negative sign, \(qn\) must be even.
The parity adjustment makes both \(q|T'|\) and \(N=q|O'|\) even and enlarges the omitted set by at most one site.
The determinant of the changed omitted block is monic in its scalar parameter, and the changed full determinant starts at a nonzero constant on the indicated sizes.
The deterministic approximation in C_F0572 therefore applies before the marks, with inverse error at most one outside vanishing area.
The correction is frozen on the remaining product and has the two required ranges through \(T'\).
I checked the extra site allowance in the frame and force tests and the use of the projected tail for this adjustment.

### The two stars and the rectangular derivative

Take \(R=2r\).
Each group of distinct strings changes both primary stars on disjoint nonempty supports.
On the \(R\) columns of any positive difference the two disjoint leaf sets each see their own \(r\)-block with minimum stretch at least \(c/n\).
Different axes also have disjoint supports.
The force bound \(n^4\) therefore gives minimum stretch at least \(c'n^{-5}\) for the padded positive list.
Adding the constant group retains this order since its central rows give the identity and its complementary residual is zero.
The source count \(2+4km'\) covers both stars and all changed leaves.

For the exterior change use the actual row and column increments, zero on their overlap.
Then \(v_0=-u_0^{\mathsf T}\) and \(g_a=f_a^{\mathsf T}\) hold on successful members, the latter extending from the corners by affinity.
In the unreduced difference of Schur complements use the two orders of the resolvent identity for the row and column derivatives respectively.
For \(F=F_{t'}^+(y)\) and \(U=U_s^0(x)\) the two terms remaining after quotienting give
\[
 \operatorname{Tr}\!\left(A(F^{\mathsf T}U-U^{\mathsf T}F)\right)
       =2\operatorname{Tr}(U A F^{\mathsf T}).
\]
Here \(F,U\) are \(r\)-by-\(R\), and the equality uses \(A^{\mathsf T}=-A\).
The other terms contain entries of \(F_s^0\) times functions of observed degree at most \(2a_0-2\).
The \(R^2\) square-free quadratic components and \((p+1)R^2+8rR\) linear forms suffice for weighted degree \(2a_0\).
The linear map in that estimate is common to all observed corners, hence so are its further deletions.
Only the alternative specifies the excluded forms, at most \((p+2a_0)R^2\).
Prescribing each rectangular matrix unit on the surviving kernel proves (1) with a single power of the inverse cost.

Condition (3) leaves \(rR\) orthonormal directions for every allowed deletion, chosen before the exterior site.
The determinant of their vectorized images evaluates to one on the adjoint assignment.
Its coefficient norm thus has a fixed positive lower bound before normalization and loses at most a polynomial factor under the inverse frame substitution.
The simultaneous site test gives the stated \(e^{-2b^3}\) determinant bound with arbitrarily small total exceptional fraction over finitely many deletions.
Where \(|d_*|\ge e^{-g_0}\), the cofactor bound gives inverse cost \(e^{O_R(g_0)}\).

### Leading coordinates, signs and scales

At each good point the signed differences \(v_i-v_{i-1}\) approximate \(-\log s_i\) by the complementary exterior norm estimate.
They agree up to the height errors within each pair \((d-1,d)\) and \((d+1,d+2)\) because the singular values are paired.
Consequently \(t^+,u\) approximate \(\ell_d,\ell_{d+1}\) within \(3w\), and (4) gives \(s_d/s_{d+1}\le e^{-100\alpha n+6w}\).
The leading \(d\)-frames have small enough residual for the coordinate test.
The determinant on the first \(d\) central rows is bihomogeneous of bidegree \((\min(d,r),(d-r)^+)\) with nonzero coefficient norm.
The two right singular planes agree for \(L\) and \(L^{\mathsf T}\), so their two coordinate determinants have equal modulus.
The product of these moduli dominates the relative remainder \(s_d/s_{d+1}\) in the exterior power of the inverse.
The complementary principal minor therefore gives the second equality of (5), since the ratio of the exterior norm to the largest entry is at most \(\binom Nd\).
The first follows from the passing deletion and the upper bound by \(H_R(L)\) of C_F0572.

For the Pfaffian on the ordered set \((I,j,k)\), the trace gradient on unrestricted matrices after skew projection is \(\operatorname{Pf}(T)T^{-1}/2\) at invertible \(T\).
In the last Schur pair, column \(k\) of the inverse has entries \((-1/c,0)\).
The factor \(-2\) therefore gives exactly (2), and \((SH_j)_l=-\Phi_{I,j,l}\) for \(l\notin I\cup\{j\}\), with zero on \(I\cup\{j\}\).
Polynomial continuation covers singular blocks, including \(c=0\).
The one-coordinate symmetric Schur complement gives the stated determinant column without the factor.

The degree \(2\nu\) bound on the Boolean pivot makes the number of sign monomials polynomial in the initial width.
Thus the box lower bound dominates the collision probability for sufficiently long fixed groups.
After grouping and base reversal, \(v_R^x,v_d^x\) stay within \(O_R(w)\) of the base heights, while \(v_{d-2}^x\le v_{d-2}\).
Squaring each Pfaffian modulus gives bordered determinants with ordinary minor orders \(N-d\) for the column and \(N-d+2\) for its residual and the polynomial being differentiated.
In particular the latter bound uses
\[
               (v_{d-2}-v_R)/2=a-t .
\]
This yields (6) at the base member's own scale with no comparison of heights between exterior members.

The integer weight works because \(d_*S,d_* f\) are bordered minors with the indicated normalization.
For \(\nu\ge1\) the exponent left after paying for \(f\) and \(H_j\) is \(\nu-1/2\ge0\).
For \(d=R\), the empty pivot gives \(a=0\) and \(H_j=e_j\), so one factor suffices even at \(r=1\).
I also checked the smaller weight for alternating \(M'\).
Eliminating \(\mathcal D\) uses a determinant-one congruence, and replacing coordinate \(l\) in its original position has determinant multiplier \((\mathcal D^{-1}\mathcal C)_{lj}=-f_{lj}\).
The squared replacement modulus is controlled by the same height \(v_R^x\) since all omitted coordinates remain.
Thus \((p_* f)(p_* H_j)\) has the claimed scale without any analytic square-root selection.

### Probability, recovery and transfer

The product law is used before restricting to success.
After the two complete primary stars are fixed, the common grouping and reversal cost at most a factor \(n\) eventually.
The remaining event has probability at least \(n^{-12\cdot2^{m'}-1}\).
The ordered selection on the remaining sites uses the fixed cut requirements, with exception \(n^{-B_2}\) for \(B_2>12\cdot2^{m'}+10\).
Only the exponentially small marked observation exceptions need a union over all bipartitions, costing \(\exp(O(n)-c n b_n)\).
The annulus law based at \(D_1\) gives \(|d_*|\ge e^{-g_0}\) on mass \(1-o(1)\) by (5) and \(w=o(g_0)\).
Averaging the site losses and the \(0.99\) parameter test leaves at least \(n/2\) regular centers.
At a regular center each equally labeled alternative shares passing mass at least \(1/2\) with the base separately.

Equations (1) and (6) on that mass give (7).
Removing \(B\) is bounded on the chart.
The direction has \(rR=2r^2\) forms and degree bound \(2\nu+1\) for the observed functions, within the construction in C_F0571 with \(p=(2rR+1)(2\nu+1)\).
At a given center it annihilates the base subspace \(\mathcal W_s\) for both alternatives.
For direction polynomial degree \(d_1\), submean gives \(|d_*|\ge e^{-g_0/(100(d_1+2))}\) off relative area \(O_R(w/g_0)\).
The padded frame and homogeneous site test then give the required \(e^{-g_0/2}\) threshold for every unit functional with the prescribed site loss.
Multiplication by \(e^{-a}d_*^{\nu+1}\) and the direction takes the error to \(e^{-t+O_R(g_0)}\).
The resulting scalar observations have degree \(O_R(n)\) in the fixed generators.
Transferring each alternative separately to \(D_1\) costs \(o(n)\) in the exponent.
The triangle inequality now bounds the difference of the two observations on the same disk.
Dividing by the distinguished weight costs at most \(3n\) and leaves the prescribed menus.

The central \(I^c\) rows of the recovered matrix are the common scaled pivot times the identity, so submean gives minimum stretch at least \(e^{-g_0}\) with the stated area loss.
The full residual bounds the distance of the uncorrected image to the omitted range.
Scalar recovery therefore costs \(e^{O(b^2)}\) on the leaf error and residual and uses \(O_R(n^{2/100+12/100})\) extra dimensions per disk.
Dividing by the minimum stretch still gives \(e^{-t+o(n)}\) for every unit vector of the plane.
This contradicts disk failure with slack.
After integration of the \(n^{-6}\) bound at a specified point, Markov's inequality at half the disk area gives a summable bound over \(O(n^{1/100})\) disks per size.
The weighted annulus overlap estimate transfers the vanishing-area tests without charging them a summable failure rate.

On (4), the off-plane cost is bounded by the residual divided by \(s_{d+1}\), giving lifts of norm at most two.
Applying the projected tail to their residuals gives the displayed recurrence in the candidate.
Off (4), \(\ell_d-\ell_{d+2}\le100\alpha n+O(w)\) and the index spaces are nested.
The next odd index is bounded by its paired even index, including at ties.
Starting above \(R\) with the bounds through \(h\) and the tail at \(h+1\) thus costs only \(O_R(\alpha n)+o(n)\) in the exponent.
The same output projection works for the transpose.
Summing the spaces over disks costs \(o(n)\) beyond the common axes, and countable exhaustion lets the area, dimension and exponent allowances decrease together.

Include \(T'\) and the original comparison spaces, conjugating the transpose removal for an input restriction.
The true inverse approximation adds at most one in norm off vanishing area.
The resulting level-independent compression has \(J_r/n\to0\) in area since \(r\) is fixed.
The centered exponential bounds and fixed exponent criterion upgrade this term to every finite local power on all sheets, so the scalar replacement in C_F0540 yields the asserted limit.
This supplies the zero cutoff in the common-size assembly only under its other hypotheses.
It proves neither completion of the unrestricted planar question nor persistence under Gaussian perturbations.

### Source scope

I checked the complex singular pairing against the [recorded Youla equations (2)–(3)](../literature/You61/Yin_U001.md#skew-congruence).
The Pfaffian identities here follow directly from the exterior-power definition and block eliminations.
I found no unresolved source premise in the new argument.
This review uses the established input results at the interfaces below and does not re-audit their full chains or the original literature proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0574_v1.md#statement) | Both signs, all active ranks, deterministic finite menus and centered convergence on the qualifying sizes. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0574_v1.md#argument) | Whole proof, including coordinate changes and the successful-member relaxation. |
| [Finding](#finding) | [Rectangular derivative](../../claims/Yin_C_F0574_v1.md#change) | Trace signs, quotient and linear estimate. |
| [Finding](#finding) | [Signed pivot](../../claims/Yin_C_F0574_v1.md#signed) | Both polynomial gradients and residual identities. |
| [Finding](#finding) | [Two-site test](../../claims/Yin_C_F0574_v1.md#pairs) | Padded lists, source count and surjection dimensions. |
| [Finding](#finding) | [Leading planes](../../claims/Yin_C_F0574_v1.md#planes) | Disk event, coordinate selection, grouping and scales (4)–(6). |
| [Finding](#finding) | [Weights](../../claims/Yin_C_F0574_v1.md#weights) | Both polynomial extensions and the replacement sign. |
| [Finding](#finding) | [Recovery](../../claims/Yin_C_F0574_v1.md#recovery) | Two alternatives, scalar observations, dimensions, descent and transfer. |
| [Finding](#finding) | [Entry model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling, Lindeberg and diagonal assumptions. |
| [Finding](#finding) | [Planar objective](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope and arbitrary coupling, without a completion assessment. |
| [Finding](#finding) | [Assembly](../../claims/Yin_C_F0571_v1.md#assembly) | Zero cutoff on common qualifying sizes. |
| [Finding](#finding) | [Marks](../../claims/Yin_C_F0441_v1.md#statement) | Single color, eligible cuts, weights and summability. |
| [Finding](#finding) | [Parity](../../claims/Yin_C_F0572_v1.md#ordinary) | Adjusted sites, correction, approximation and ordinary estimates. |
| [Finding](#finding) | [Symmetric comparison](../../claims/Yin_C_F0571_v1.md#statement) | Hypotheses, normalization and conclusion for the positive sign. |
| [Finding](#finding) | [Single frame](../../claims/Yin_C_F0567_v1.md#argument) | Symmetric deletion proof and actual sign uses. |
| [Finding](#finding) | [Linear response](../../claims/Yin_C_F0571_v1.md#comparison) | Successful row and column changes. |
| [Finding](#finding) | [Ordinary projection](../../claims/Yin_C_F0540_v1.md#ordinary) | General active block and indices above the rank. |
| [Finding](#finding) | [Even deletion](../../claims/Yin_C_F0572_v1.md#statement) | Two complete blocks and principal determinant bound. |
| [Finding](#finding) | [Singular pairing](../../claims/Yin_C_F0511_v1.md#pairing) | Complex alternating matrices at regular evaluations. |
| [Finding](#finding) | [Two stars](../../claims/Yin_C_F0572_v1.md#primary) | Primary cube, force bound and exterior product. |
| [Finding](#finding) | [Boolean derivative](../../claims/Yin_C_F0570_v1.md#response) | Unreduced difference, common deletions and dependence of the excluded forms. |
| [Finding](#finding) | [Site test](../../claims/Yin_C_F0539_v1.md#statement) | Fixed widths, homogeneous coefficient norms, sources and area. |
| [Finding](#finding) | [Two-site observations](../../claims/Yin_C_F0572_v1.md#tests) | Bihomogeneous leading determinants, including zero degree in one site. |
| [Finding](#finding) | [Disk setup](../../claims/Yin_C_F0571_v1.md#disk) | Two groups of axes, quotient dimension and disk requirements. |
| [Finding](#finding) | [Heights](../../claims/Yin_C_F0540_v1.md#columns) | Good points, complementary minors and grid scales. |
| [Finding](#finding) | [Grouping](../../claims/Yin_C_F0566_v1.md#primary) | Specified point and Boolean maximum argument. |
| [Finding](#finding) | [Marked observations](../../claims/Yin_C_F0522_v1.md#statement) | Common directions, leaf spaces and family counts. |
| [Finding](#finding) | [Packet choices](../../claims/Yin_C_F0566_v1.md#choices) | Exponents, ordering of constants and prescribed menus. |
| [Finding](#finding) | [Ordered selection](../../claims/Yin_C_F0523_v1.md#selection) | Two alternatives after removal of both primary sites. |
| [Finding](#finding) | [Surjection](../../claims/Yin_C_F0571_v1.md#surjection) | Direction determinants, inverse cost and regular labels. |
| [Finding](#finding) | [Direction](../../claims/Yin_C_F0566_v1.md#directions) | Homogeneous annihilator and coefficient lower bound. |
| [Finding](#finding) | [Observation proof](../../claims/Yin_C_F0566_v1.md#recovery) | Direction visibility, scaling and extraction of the constant coefficient. |
| [Finding](#finding) | [Annulus transfer](../../claims/Yin_C_F0492_v1.md#statement) | Lower bound and separate transfer of the two weighted observations. |
| [Finding](#finding) | [Scalar recovery](../../claims/Yin_C_F0523_v1.md#statement) | Force estimate, common axes and inequality (2). |
| [Finding](#finding) | [Integration](../../claims/Yin_C_F0566_v1.md#area) | Summability, annulus overlap and exhaustion. |
| [Finding](#finding) | [Projection descent](../../claims/Yin_C_F0540_v1.md#projection) | Tail recurrence and passage to the true inverse. |
| [Finding](#finding) | [Cutoff](../../claims/Yin_C_F0540_v1.md#statement) | Allowed spaces, fixed cutoff and scalar replacement. |
| [Finding](#finding) | [Fixed exponent](../../claims/Yin_C_F0506_v1.md#limit) | Upgrade of the compressed singular logarithms from area to finite local powers. |
