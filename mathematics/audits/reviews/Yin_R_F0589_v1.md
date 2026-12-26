---
author: Yin
---

# Independent review of the signed preparation and exact site prescriptions

## Finding

Reviewed at 2026-12-26T10:26 UTC for Yin.
An isolated agent with no part in developing the proof examined the full statement and argument of [Yin_C_F0586_v1](../../claims/Yin_C_F0586_v1.md#statement), including the trial selection.
The inputs were the fixed candidate dated 2026-12-26T10:21, the indicated Task scopes, the mathematical dependencies and their needed definitions, and the applicable rules.
No development discussion, author defense or prior review finding was supplied.
I used the established results at the scopes below and checked their application, including the changes to the earlier constructions.

**Verdict**

The argument establishes (2)–(5) with the stated order of choices, exceptional sets and source hypotheses.
I found no unresolved mathematical gap or missing substantive source for these steps.
The finding covers the weighted prescriptions in the first test of [the subsequent observation estimate](../../claims/Yin_C_F0585_v1.md#statement) for \(b=r\).
Its separate bound on the corner values still needs its own verification in an application.
This review leaves the last inverse logarithms and the convergence questions of Axis A open.

### Packet comparison and the order of quantifiers

For \(b=1,r\), loss \(\eta/4\) in the packet result supplies at least \(\eta n/(256qr^3)\) large blocks.
The site comparison fixes the required packet tolerance before the width and hence before the source count.
The diagonal gauge \(D_n\) acts by \(D_n\) and \(D_n^{-1}\) on the two ordinary lists, respectively.
These are also the changes of the two allowed site ranges.
The unitary change preserves the exterior estimates for arbitrary stacked inputs, the small row test and the exposure of the ordinary edges.
The phases determined by the entry laws preserve the small signed mean defect.

At a fixed stage the failure of the implication to (6) at larger width implies failure at smaller width by restricting packets with the same threshold.
The conclusion of (6) is independent of the width.
Taking the union over fixed source bounds **after** the limsup over sizes preserves this monotonicity and the pointwise null intersection.
Coste's Theorem 2.6 applies to the finite tests by realifying the matrix variables and using the Borel data as parameters.
Fubini on finite-area patches and continuity from above therefore allow the width choice.
For the selected source bound the limsup of the individual areas is bounded by the area of that limsup set.
The two summable tail allowances suffice for arbitrary cross-size coupling.
In particular \(s_n,r_n,L_n\) are fixed before the enlarged preparation, and the later schedules for \(\xi,\xi'\) do not change them.

### The fitted drift and the numerical scale

The coefficient matrices satisfy \(F_\nu^{\mathsf T}=-\tau F_\nu\).
At large sizes \(r_n<n\), so repetition \(n\) times of the largest singular value of a channel shift gives coercivity of the minimization.
On the matching rectangle the two endpoint sets are disjoint, killing every constant shift even for different minimizers.
At most \(2p_0r_n=o(n)\) matching bits can differ between successes.
The center argument thus applies with the reverse sign \(-\tau\).
Testing the two candidates gives a change bounded by \(4u_n\) in each coefficient block.
Evaluation at one point with nonzero \(K_d\) bounds the scalar increment in (3) for every active rank.
The expected number of removed eligible edges off the initial exceptional sites is \(o(n^2)\) since each candidate has conditional weight at least \(b_n/n\).
The independent cut bounds survive with the original margins, and thinning can only reduce the upper counts.

For a real unit site vector killing the scalar blocks of the rank approximants, compression of \(W_j-\sigma_jW_j^{\mathsf T}\) gives zero for a positive color and a real scalar for a negative one.
The required joint real codimension is \(o(n)\).
The median fit therefore has error \(O(ne_*)\) after projection onto the real shift range and the cutoff of the cited construction.
Small singular counts at fixed tolerances follow from (1) by bounded rank changes on exposing upper rows, and from (D-trunc) by diagonal counts.
This justifies the vanishing cutoff even with unbounded exceptional diagonals.
The left singular vectors chosen independently of the off-diagonal entries, the coordinate axes of failed endpoints and both ordinary ranges give (7).
Including \(T_0\) is permissible since its determining edges meet \(A_0\subseteq A\) and the enlarged exterior estimates allow the initial small sets simultaneously.

At zero shifts, strict expansion forces a self-intertwining pair to be scalar.
The trace condition removes that freedom, including for \(q=1\).
Taking a basis of the noise equations first enforces all of them exactly because their coefficients are independent of the shifts.
The determinant at zero shifts is a nonzero field element, so the fixed formulas and their inverses are uniformly regular on the indicated compact patches for small shifts.
In particular \(G^{-1}K_d=K_dG^{-\mathsf T}\) has the required support, rank and transpose sign.
The drift equations give \(G^{-1}K_0G^{\mathsf T}=K_0-\phi+O(h_*)\), and the noise equations introduce no error.
Right multiplication by \(G^{-\mathsf T}\) after (7) proves (2).
The lower quantile of \(e_*\) works for \(\varepsilon\) since \(h_*\ge0\).

On a set of area bounded below, the evaluation rows of a fixed complex basis admit a uniformly conditioned square selection.
Indeed the small-value areas of unit linear combinations tend uniformly to zero by compactness and analytic uniqueness, so one can select successive rows a fixed distance from the preceding span.
With \(\theta_0=\zeta e^{-\xi n}\) the first selection costs rank at most \(p_0s_n=r_n\) per coefficient and gives \(e_*\le C L_n\theta_0\).
Using the minimizer and the first bound of (7) on the full sites costs at most \(p_0r_n=o(n)\) in rank and \(O(ne_*)\) in norm.
Subtracting in (6) then tests a repeated channel matrix at rank below \(n\).
This yields the asserted bound on \(G_1^{-1}K_0R_1-K_0+\phi\), hence on \(D_1R_1-G_1D_2\) by the noise equations.

After division by the maximum norm, the trace average stays away from zero by compactness and scalarity of the limiting pair.
The inverse norm bounds make division by the original trace average cost at most \(O(L_n)\).
Since \(D_1^{\mathsf T}=\tau D_2\), the normalized pair gives the trial matrix \((G_1+R_1^{\mathsf T})/2\) of trace \(q\) and errors \(\theta_0 e^{o(n)}\).
The bounded subsystem inverse and a second evaluation selection for the cleared errors give \(h_*\le\theta_0 e^{o(n)}\).
Consequently \(\varepsilon=e_*+h_*\le\zeta e^{-\xi n+o(n)}\), contradicting \(\varepsilon\ge\zeta>0\) at fixed \(\xi\).

For \(h_j\) orthonormal directions the change on the columns is an isometry tensored with \(I_b\).
The lists \(X,G^{-\mathsf T}Y\) meet the original packet equations and norm bounds.
Restriction to the active rows after undoing the channel change has a bounded right inverse, so a unit testing row loses only a bounded factor.
With \(\xi\ge2/j(n)\) a failure at \(\zeta e^{-2\xi n}\) on \(\eta n/4\) sites would give the excluded fit.
This proves (4) simultaneously for sample-dependent lists and common subspaces, with site exceptions allowed to depend on them.

### Equal targets and small positive errors

Restrict to \(2r^2\) directions and let \(A_f\) be the restricted common force on \(J\setminus J_c\).
Write \(S_J\) for insertion on all of \(J\), \(Q=\pi_{\mathcal E^\perp}\), and \(N'=N_{O',O'}\).
With \(\pi\) deleting the central source coordinates, the map
\[
                 A_f^\dagger \pi (QS_J)^\dagger QN'
\]
has norm at most \(2 e^{20g_0}\|N'\|\) since \(QS_J\) has minimum stretch at least \(\sqrt{3}/2\).
The source inverse precedes deletion, so the unbounded central components disappear exactly.
On the second list replacing \(\tau (N')^{\mathsf T}\) by \(N'\) after \(Q\) costs at most \(Cn^4\varepsilon e^{10g_0}\).
Thus both compositions differ from identity by at most \(\varepsilon e^{o(n)}\).

At zero the whole joint span meets the enlarged residual test, and the common left inverse realizes arbitrary formal rows there.
The exact determinant argument uses \(c=r^2\) and \(2c\) directions, including when the formal difference vanishes identically.
For \(0<\varepsilon<e^{-2\xi'n}\) the discarded singular norm is at most \(\varepsilon e^{4\xi'n/5}\).
This is below \(\beta e^{-\xi'n/10}\) for \(\beta=\varepsilon e^{\xi'n}\), as is the formal prescription error.
On the retained isometry the output error after restoring \(M\) is at most \(e^{-4\xi'n/5+o(n)}\), since \(G\) preserves the output space.
The regularized determinant test consequently applies with width at most \(4r^3\) and degree at most \(2r^2\).
One polynomial suffices for all targets on this restriction.
At a passing site the error \(\beta e^{o(n)}\) costs only \(e^{\xi'n+o(n)}\) to correct by (4) on the original common subspace.
For larger \(\varepsilon\) the direct cost is at most \(e^{2\xi'n+o(n)}\).
The two exceptional counts sum to less than \(\eta n\).
Letting \(\xi'\) decrease slowly gives subexponential cost for the common target.
Adding the separate difference proves (5) without a positive lower cutoff on \(\varepsilon\).

### Erasures, exposure and the trial

One can take the enlarged switching index above \(\lceil\log n\rceil\) by delaying each fixed-fraction step.
The first range misses the source rows and the second erases at most \(l+\log n\le2l\) ordinary sites in the recurrence.
In the Gram minimization the initial erasure including sources and failed endpoints is still \(o(n)\), and the extra choices of sources cost at most \(\exp(O((\log n)^2))\).
The fixed positive dimension and probability margins in the cross-row proof survive.
Each retained pair passes the center test under both choices.
Thus the failure endpoints and the spaces used in selecting available sites are known after the prescribed outside exposures, leaving the interior marks independent before imposing member tests.

For a source union of size at most \(k_n\), the compression of the site projection has absolute row sums at most \(3/64+1/64\) under the stated exclusions.
The projection norm on those axes is the square root of the compression norm.
The source count includes both alternatives of every changing packet.
Unchanged tail marks frozen on the star need no source coordinates.
The preliminary nonprincipal deletion uses the separate ordinary tests in the two orientations and the original frozen ranges.
The degree cut leaves at least \(b_n/25\) marks at the chosen center and at least \(n/20\) eligible positions in its leaf set.
At each fixed stage the number of marks remaining after at most \(3(64k_n)^2\) exclusions eventually exceeds \(m_1k'(1+(64k_n)^2)\), so one class contains a full ordered choice.
The three-site choice costs at most \(n^3\), and requiring the first \(m_1k'\) ordered positions in one fixed acceptable class costs at most another factor \(n\) by the degree cap and the fixed number of classes.
Keeping membership inside the success test preserves the full injection alphabet for averaging.
The parts still have linear size, so \(m_1 n^{-k'/2}\) is negligible against \(n^{-(B_1+5)2^{m_1}}\).
This gives the claimed common exterior mass under the cited trial hypotheses, including the cut and designation tests.
Any further choices made after seeing a member retain their stated probability cost.
Finally the count over \(2(M_*+1)\) disjoint groups leaves more than \(M_*\) passing groups outside fewer than \(2\eta n\) sites, so deleting \(M_*\) axes cannot hit them all.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0586_v1.md#statement) | Full signed hypotheses, scale, channel matrix, graph, exposure and observation conclusions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0586_v1.md#argument) | Whole proof through the last group count, including gauge transport. |
| [Finding](#finding) | [Prescriptions](../../claims/Yin_C_F0586_v1.md#test) | Quantifiers for both packet sizes, force hypotheses and costs. |
| [Finding](#finding) | [Stages](../../claims/Yin_C_F0586_v1.md#schedule) | Width before source count, almost-sure exceptional areas and choice of ranks. |
| [Finding](#finding) | [Field construction](../../claims/Yin_C_F0586_v1.md#field) | Coefficient fit, second preparation and trace-normalized channel system. |
| [Finding](#finding) | [Independent targets](../../claims/Yin_C_F0586_v1.md#independent) | Two evaluation selections, trace normalization and row stretch. |
| [Finding](#finding) | [Common targets](../../claims/Yin_C_F0586_v1.md#common) | Joint force inverse, zero case, singular cutoff and correction. |
| [Finding](#finding) | [Trial sites](../../claims/Yin_C_F0586_v1.md#sites) | Logarithmic source count, projection, cube probability and disjoint groups. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence within sizes, (L-off), (D-trunc) and arbitrary coupling. |
| [Finding](#finding) | [Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope of the intended planar comparison only. |
| [Finding](#finding) | [Expansion](../../claims/Yin_C_F0424_v1.md#statement) | Strict tuple and active noises. |
| [Finding](#finding) | [Channel pairs](../../claims/Yin_C_F0424_v1.md#pairs) | Scalarity for self-intertwining pairs. |
| [Finding](#finding) | [Packet theorem](../../claims/Yin_C_F0583_v1.md#statement) | Both copy counts, tolerances, large blocks and source order. |
| [Finding](#finding) | [Site comparison](../../claims/Yin_C_F0584_v1.md#statement) | Hypotheses and precision for (6). |
| [Finding](#finding) | [Phase](../../claims/Yin_C_F0584_v1.md#phase) | Fixed deterministic gauge and preservation of the signed distance. |
| [Finding](#finding) | [Finite tests](../literature/Cos00/readme.md#ordered-real-field) | Coste, Theorem 2.6, printed p. 28, for real formulas with parameters. |
| [Finding](#finding) | [Area schedule](../../claims/Yin_C_F0560_v1.md#schedule) | Fixed choices, tail probabilities and later deterministic losses. |
| [Finding](#finding) | [Ordinary sites](../../claims/Yin_C_F0502_v1.md#ordinary) | Exterior tests and order of revelation. |
| [Finding](#finding) | [Recurrence](../../claims/Yin_C_F0502_v1.md#spread) | Erasures in the two ranges. |
| [Finding](#finding) | [Matching](../../claims/Yin_C_F0559_v1.md#argument) | Constant shifts and rectangular restrictions. |
| [Finding](#finding) | [Real shifts](../../claims/Yin_C_F0559_v1.md#shifts) | Median fit, small singular counts and independent space. |
| [Finding](#finding) | [Channel system](../../claims/Yin_C_F0559_v1.md#system) | Bounded-degree formulas and cleared errors. |
| [Finding](#finding) | [Evaluation](../../claims/Yin_C_F0559_v1.md#area) | Positive-area selection for both fixed bases. |
| [Finding](#finding) | [Marks](../../claims/Yin_C_F0441_v1.md#statement) | One color, candidate probabilities, cuts and upper counts. |
| [Finding](#finding) | [Thinning](../../claims/Yin_C_F0545_v1.md#centers) | Fixed centers, retained increments and failed endpoints. |
| [Finding](#finding) | [Enlarged sites](../../claims/Yin_C_F0545_v1.md#sites) | Independent directions and exposure in the second preparation. |
| [Finding](#finding) | [Enlarged visibility](../../claims/Yin_C_F0545_v1.md#visibility) | Residuals, source erasure, fixed dimensions and area. |
| [Finding](#finding) | [Polynomial test](../../claims/Yin_C_F0539_v1.md#statement) | Underlying definition of the homogeneous observation and its thresholds. |
| [Finding](#finding) | [Gram erasure](../../claims/Yin_C_F0539_v1.md#whitening) | Source inclusion in the minimizing erasure. |
| [Finding](#finding) | [Cross rows](../../claims/Yin_C_F0539_v1.md#cross) | Source positions inside the old erasure. |
| [Finding](#finding) | [Exact prescription](../../claims/Yin_C_F0576_v1.md#argument) | Auxiliary determinant at zero defect. |
| [Finding](#finding) | [Regularized prescription](../../claims/Yin_C_F0580_v1.md#statement) | Auxiliary assertion with zero constant columns and precision proportional to the positive defect. |
| [Finding](#finding) | [Weighted tests](../../claims/Yin_C_F0585_v1.md#statement) | Equal and scaled separate targets in (1) for the full marked block. |
| [Finding](#finding) | [Available sites](../../claims/Yin_C_F0523_v1.md#statement) | Original force sites and frozen data. |
| [Finding](#finding) | [Nonprincipal deletion](../../claims/Yin_C_F0579_v1.md#different) | Separate ordinary hypotheses for the preliminary deletion. |
| [Finding](#finding) | [Nonprincipal trial](../../claims/Yin_C_F0579_v1.md#trial) | Two auxiliary stars and one varying star under the trial hypotheses. |
| [Finding](#finding) | [Centers](../../claims/Yin_C_F0572_v1.md#cube) | Eligible degree, designation and linear size of the injection alphabet. |
| [Finding](#finding) | [One-row selection](../../claims/Yin_C_F0442_v1.md#proof) | Uniform ordering and partition with the class restriction. |
| [Finding](#finding) | [Box inequality](../../claims/Yin_C_F0442_v1.md#box) | Exterior averaging and collisions. |
