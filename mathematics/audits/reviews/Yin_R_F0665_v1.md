---
author: Yin
---

# Independent review of the two stable maps for a strict numerator

## Finding

At 2026-12-26T20:19 UTC I independently reviewed the full [statement](../../claims/Yin_C_F0661_v1.md#statement) and [argument](../../claims/Yin_C_F0661_v1.md#argument) in the physical version of 2026-12-26T20:10.
I was the isolated reviewing agent and took no part in developing the proof.
I read the candidate, the indicated Task scope and the fixed mathematical inputs at their uses, including the source statements for the packet and Gaussian tests and the numerical comparison.
I received no proof-development discussion, defense or earlier review findings.
The result on arbitrary multiplicity supplies context only.

**Verdict.** The proof establishes (2) in both alternatives, including the stated relaxations, deterministic subsequences, arbitrary coupling across sizes, weak convergence of the means and the centered potential conclusions.
I found no mathematical gap requiring repair.
I checked the application and adaptation of the listed results, taking their unchanged estimates as inputs.
I found no unresolved source use in these deductions.
This review does not certify the full proof history of those inputs, decide necessity under (L-off), establish uncentered potential convergence or close the [rational evaluation question](../../tasks/Yin_T_F0012_v4.md#axis-b-operators).

### The two maps and the compression

Under exact signs, a mismatch on one active color contributes at least \(1-2/n\) after summing the phases on ordered off-diagonal pairs.
For the same signs, transposition sends an intertwining pair \((T,H)\) to \((H^{\mathsf T},T^{\mathsf T})\).
Uniqueness up to a common scalar and involutivity give \(H^{\mathsf T}=\tau T\) with \(\tau=\pm1\), hence the asserted signed form with \(S=H\).
Linear elimination and the nonzero determinant test give the generic alternative over \(\mathbb C(z)\).
These checks concern only the off-diagonal laws and survive the allowed diagonal exceptions.

The normalized representations separate the nonconstant middle simple from every constant outer simple.
Identity on both middle copies is compatible with equivalence of the copies.
The nonzero middle noise puts this prescription in the noise ideal by simultaneous density.
Isolating a diagonal auxiliary entry and repeating it preserves the prescribed diagonal actions.
The two constant diagonal groups then have nilpotent actions, so a high power followed by one squaring gives the asserted idempotent even for nonsplit extensions.
After exchanging summands, transposition uses the substitution matrices \(\sigma_j U_j^{\mathsf T}\) in the signed case.
Both \(U^{-1}U'\) and its inverse are in the input algebra, and left multiplication by the inverse takes each generator to the new generator of the same index.
This proves invariance of the noise ideal in both directions and hence of its stable power.
In particular \(C_+=B_-^{\mathsf T}\) and \(C_-=B_+^{\mathsf T}\) give the transpose identity with ordinary transposes, even for level-dependent maps.

Write the border as \(U_e V_e^*\) using prefixes of independent Gaussian lists.
Projecting the first equation onto \(K=\ker Q\) forces \(V_e^*u=0\) by invertibility of \(\pi_K U_e\).
For the transpose, projection onto \(\overline{\ker Q^*}\) forces \(U_e^{\mathsf T}u'=0\) by the other transversality.
Thus both unbordered equations hold on all rows, with \(r\in\ker Q^*\) and \(r'\in\overline K\).
The last equation for \(X\) gives \(Pc+F_+f\perp K\).
For \(f\) off the physical space \(V\), every channel image \(F_+f\) is orthogonal to \(K\), while \(E_+r\in V^p\).
This gives (4) and generic rank \(pn-o(n)\) by the rank \(pn-k\) of \(G_z\).
The complementary minor formula for \(Z\), expanded through both slots, uses just one factor \(\Delta\) at each order.
Clearing the fixed slot denominators through order \(O(\log n)\) preserves degree \(O(n)\).

### Cutoff before restricting the inputs

The rank comparison in (4) alone could lose more than \(2a\) singular indices.
For (5) the unrestricted Gaussian lists on \(O\) retain both lower stretch estimates, conditional on the matrix.
The words in the stable ideal acting on the trace copies span \(\iota_\pm D C_\pm\) for arbitrary middle \(D\) in each separate orientation.
Sending one coordinate to \(w\) gives (6) on the final quotient.
The opposite supports of the lifts give exactly \(w_c^{\mathsf T}M_*v_c\ne0\).
On \(d'\) retained combinations the vanishing conditions at the largest \(\lfloor d'/(2p)\rfloor\) sites cost at most \(d'/2\) dimensions.
The isometry \(T_0^* C_+X\) and the bounded norm of \(T_0\) therefore give the lower tail mass \(c d'|\rho\iota_+ w|^2\) in the visibility recurrence.
The conjugated left test uses \(S_0^* B_+^*Y\) in the same way.
The other terms of the recurrence use only the Gaussian column ranges and the omitted columns.

For reverse restoration I obtain on the restricted right equation exactly
\[
 Y_i^*H_{0,i,I_0}X'-Y_i^* B_+ S_{0,i}b
   =b_-^*T_{0,I_0}^* C_+ X' -Y^*B_+ S_0 b .
\]
The source term \(-Y_i^* B_+ S_{0,i}b\) on the left is known as a linear map of the variable row.
Each term on the right costs at most \(e^{-t}\) in the stated dual norm.
The full prefix and dual restrictions cost at most \(a\lfloor d/(4a)\rfloor+a\), leaving at least half the frame for the restored row test at logarithmic widths.
Thus the reverse count gives \(2^{-\lfloor d/(4a)\rfloor}\) on the simultaneous tests without conditioning the fresh row on those tests.
Removing the small norm penalty and using the slow ordinary schedule gives the \(O((\log n)^2)\) bound at \(h+1\).

For the fixed cutoff the coordinate source still occupies one site outside the reserved interval.
The recovered output on \(O_1\) gives the height lower test.
For different members, pairing the two unbordered equations gives \(g^{\mathsf T}I^* C_+X_s-(I^*C_-Y_{t'})^{\mathsf T}f\) with the indicated minus sign.
After scaling, one factor in each product has the ordered source bound \(n^C e^{-t}\) and the other has polynomial norm.
This works for different nullities.
Of \(2a+1\) columns at least \(a+1\) combinations kill the center and at least one then kills the image of the row map of dimension at most \(a\).
The ordered grid and partial recovery thus apply with (6) giving the required output directly.
The additional space costs \(O(n^{17/100}(1+\log n)^{2a+1})\) beyond an arbitrarily small common fraction.
The bound at \(h+1\) permits extension from the selected \(h\) columns.
The dense choice with slack in (5) is available before the matching probes and independent of the level.

### Matching and the separated case

The forcings belong to the image of \(P^{\rm out}\), with the same mask on all channels.
The combined stack for a difference can use \((X_f,Y_g)\) and \((X_g,Y_f)\), so its length is at most \(4a\).
Repeated probes require only the distinct independent underlying columns.
The middle action implies \(N_*\mathcal V\ne0\).
The transformed spread and exterior minors apply on all input sites, including those omitted from the pool.
The full expansion in the stable ideal costs \(e^{o(g_1)}\) under the diagonal hypothesis.
Under (2b) the single multiplied equation at an ordinary site suffices, retaining all input columns even with exceptional diagonals.
The span condition (2a) gives joint injectivity of the transformed coefficient maps on the chosen colors.
With the capped sums of (2c) the sparse estimate still applies to every set of colors whose removal destroys this span.
Transposition and the deterministic change of phases preserve the concentration bounds.

The sparse identity drives solve the required ordinary equations modulo the crossing columns and the two independent border lists.
The signed transpose agrees there, and its possible discrepancy on the omitted diagonals costs rank \(o(n)\).
The first responses use \(\bar d_l H_j^+X_{f,h_\nu}\) and \(d_l(H_j^+)^{\mathsf T}Y_{g,h_\nu}\).
In the signed system \(d_l=\sigma_j\bar d_l\), so the second response uses exactly the second block of \(N_j\).
This verifies both matching equations after multiplying by the marked coefficients, with one common choice of directions for a difference.
Adding the solutions subject to the common equations and one extra row costs at most \(e^{g_1/30}\).
Testing a row \((1,\ell)\) with \(\ell x=0\) then gives the lower bound \(e^{-g_1/20}\) on the norm of its restriction to the original kernel, outside the permitted fraction of sites for that row.
The extra row and the pointwise witnesses \(K_{i\nu j}\) never enter the polynomial kernel lists.

The three leaf parts and the failed center tests remove at most \(5\xi n/32<\xi n/4\) sites.
The simultaneous cut bound gives more than \(\xi n/200\) neighbors on average on any fixed positive fraction of centers against the available leaves in each part.
Independent row counts on each cut then give the claimed small failure probability on the size tests.
With \(n/6\) positive centers the complete packet count exceeds \(4\theta n b_n\) for the stated \(\theta\).
Fixing at most \(4a+4\) primary sites and one residue costs only a polynomial factor.
A change on that many stars has rank at most \(2q(4a+4)\) in \(Q\), so the residue fixes the actual border width on the primary cube and across a single secondary change.
At a given level all the slot factors are fixed there.
The determinant and cofactor degrees in the primary variables are bounded by \(2a(4a+4)\).
The retained event lies in the product of the remaining secondary marks, so the [packet statement](../../claims/Yin_C_F0497_v1.md#statement) can use a failure exponent exceeding the loss of mass.
The prescribed-coordinate test uses the same kernel for all alternatives at a center and the same preassigned menus.

For the separated second directions write \(P^{\rm out}_+=B_+\iota_-^{\mathsf T}\).
The middle product in \(P^{\rm in}_+ D U_+^{-1} P^{\rm out}_+\) is \(D_{\rm mid}U_{\rm mid}^{-1}\) by triangularity, with auxiliary coordinates implicit.
It ranges over all middle maps, giving \(v w_*^{\mathsf T}\) and, on the other orientation, its transpose.
Independent prescriptions follow by pairwise separation or by distinct middle types in the combined signed system.
The transpose pivot is visible by (6), and the Gaussian scalar lower test has failure at most \(n e^{-2w}\) per tested site with \(w=n^{1-1/1000}\).
The mixed estimate cancels the two unspecified responses.
Division by the pivot and subtraction at the distinguished edge give the \(e^{9g_1}\) residual, hence the \(e^{20g_1}\) observation allowance.
Recovery gives the column of \(\mathcal B_z\) up to the nonzero lift pairing.
Matching \(2a\) leading input coordinates by independent probes now uses (5) and the Gaussian comparison, valid for further output projections chosen after these probes.

### Signed quotient and final logarithms

In original order the last coordinate of the transposed equation has drift \(\bar Q_0 r'\), and its middle drift contains \(-P^{\mathsf T}r'\).
Thus \(\sigma_j M_j^{\mathsf T}=\tau S M_j S^{-\mathsf T}\) gives \(\Psi N_j=\mathcal L_j\Phi\), including the two different couplings in the drift.
At the common substitution this implies \(\Phi U_N^{-1}=U_{\mathcal L}^{-1}\Psi\) with auxiliary identities understood.
Every normalized word therefore descends, including words with arbitrarily many noise generators.
Applying \(\Phi\) to \(P^{\rm in}(X,Y)\) gives zero in the first two groups and precisely
\[
 C_+X+S^{-\mathsf T}C_-Y
    =c+S^{-\mathsf T}c'+E_+r+S^{-\mathsf T}E_-r'
\]
in the last group.
Surjectivity identifies the induced idempotent.
Sandwiching the full last diagonal action recovers every coordinate of this expression from either scalar row with nonzero last component.
Indeed the two middle rows for the first observation agree because
\(\tau\sigma_* b^{\mathsf T}M_*^{\mathsf T}S^{\mathsf T}=b^{\mathsf T}SM_*\), and the second uses the same identity with \(t\).
After applying \(S^{\mathsf T}\) the pure terms on \(O_1\) give \(Af\) and \(A^{\mathsf T}g\) exactly.

The common forcing is \(If+\tau I g\) in the last group.
For \(\tau=-1\), the two terms with coefficient \(g^{\mathsf T}Ag\) in the difference cancel their \(q_j\) forcings and leave only \((g^{\mathsf T}Aq_j-g^{\mathsf T}A^{\mathsf T}q_j)I g\).
This remains true on the ordinary rows with all input sites retained.
Thus each possible recovery space can be specified from the initial probes and leaf data before drawing the later probes.
The four-site weights apply simultaneously to both pairs by relative visibility of every combination.
The reflected scalar \(\sigma_*\) and the factor \(\tau\) in the paired lift give the coefficient
\((h^{\mathsf T}A^{\mathsf T}g)d''_{f,l}+\tau(h^{\mathsf T}Af)b''_{g,l}\).
The [difference calculation](../../claims/Yin_C_F0641_v1.md#mixed) uses the cofactor difference before maximizing and common equations for both pairs.
Including \(\Delta\) in the height vectors also covers a vanishing skew part.
The resulting scales are \(\max(1,\|A\|)\) and \(\max(1,\|(A-A^{\mathsf T})/2\|)\), respectively.

The [Gaussian test](../../claims/Yin_C_F0640_v1.md#statement) permits an arbitrary matrix of this order and \(r=2a\).
The initial projection can discard every channel copy of the physical images of its excluded space and their conjugates before the probes, absorbing \(S^{\mathsf T}\) in its slack.
The menu of size \(\exp(Cn\log n)\) precedes the last probes, and averaging requires only half of them at each retained level.
When \(\tau=-1\) and the symmetric part has norm at least \(e^{-g_1}\|A\|\) with \(\|A\|>1\), the test at \(g,g,g\) uses \((g^{\mathsf T}Ag)(A-A^{\mathsf T})g\).
The quadratic lower bound \(n^{-24}e^{-g_1}\|A\|\) on the scalar therefore gives the extra skew-column estimate for every permitted further projection.
The final common projection can also discard \(V\) and the ordinary omissions, so (4) gives the compression of the original inverse, with \(S^{\mathsf T}\) on the left in the signed case.
For \(\tau=-1\) the test controls the second singular value and the rank-two skew determinant maximum.
The [numerical comparison](../../claims/Yin_C_F0544_v1.md#statement) at order one uses \(U^{\mathsf T}N_z S^{-\mathsf T}U\), where \(N_z\) is the original completed middle matrix and the first columns of the real orthogonal \(U\) span the discarded space.
The ordinary block has polynomial norm because the kernel corrections vanish there and the retained coordinates omit all large diagonals.
The ratio of signed and unsigned maxima involves minors of the full matrix of order at most twice the discarded dimension plus one.
For the ratio \(\rho\) with the parity of the retained dimension, the comparison gives \(\log^+\|\Pi A\Pi^{\mathsf T}\|+\log\rho=o(n)\) in area.
The cleared minor degrees are \(o(n)\), so the remaining normalized first logarithm is constant up to an error tending to zero locally in area.

In every case (5) costs \(O(n/(\log n)^3)\) in total between the fixed and logarithmic indices.
The original logarithmic estimate applies after the final compression through the required sublinear upper index.
The centered area bounds then give the vanishing oscillation in the middle comparison with normalization \(1/(mn)\).
The integrated \(n^{-6}\) failures remain summable over \(O(1+(\log n)^{22})\) probes, and the polynomial savings for the deficits still tend to zero.
The countable exhaustion and removal of the auxiliary randomness require no independence across sizes.
Uniform disk bounds for the centered kernel give all the asserted moments by bounded convergence.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [F0661 statement](../../claims/Yin_C_F0661_v1.md#statement) | Both alternatives, the concentration and diagonal relaxations, subsequences, coupling, mean and centered conclusions. |
| [Finding](#finding) | [F0661 argument](../../claims/Yin_C_F0661_v1.md#argument) | Entire direct proof, including both stable maps, the exact transpose and (3)–(4). |
| [Finding](#finding) | [F0661 cutoff](../../claims/Yin_C_F0661_v1.md#cutoff) | Visibility, restoration and output-only estimate (5) before the final probes. |
| [Finding](#finding) | [F0661 matching](../../claims/Yin_C_F0661_v1.md#matching) | Actual solution stacks, common directions (7), cube and packet counts. |
| [Finding](#finding) | [F0661 separated case](../../claims/Yin_C_F0661_v1.md#separated) | Second directions, residual, Gaussian comparison and final compression. |
| [Finding](#finding) | [F0661 signed case](../../claims/Yin_C_F0661_v1.md#signed) | Quotient (8), both probe tests, cancellation and last logarithm. |
| [Finding](#finding) | [Strict hypotheses](../../claims/Yin_C_F0623_v1.md#statement) | Original logarithmic estimate after compression. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_F0643_v1.md#statement) | Condition (1) on the noisy strict types. |
| [Finding](#finding) | [Numerator separation](../../claims/Yin_C_F0561_v1.md#statement) | Sign patterns and normalized phase test. |
| [Finding](#finding) | [Signed form](../../claims/Yin_C_F0645_v1.md#statement) | Coefficient, gauge and exception conventions. |
| [Finding](#finding) | [Strict pairs](../../claims/Yin_C_F0424_v1.md#pairs) | Uniqueness for the signing dichotomy. |
| [Finding](#finding) | [Partial assumptions](../../claims/Yin_C_F0657_v1.md#partial) | Uses and scope of (2a)–(2c). |
| [Finding](#finding) | [Border](../../claims/Yin_C_F0621_v1.md#border) | Transversality, constrained inverse and completion. |
| [Finding](#finding) | [Channel actions](../../claims/Yin_C_F0643_v1.md#actions) | Substitution and stable ideals without imposing (4) there. |
| [Finding](#finding) | [Density](../../claims/Yin_C_F0628_v1.md#actions) | Simple types and simultaneous selectors. |
| [Finding](#finding) | [Trace copies](../../claims/Yin_C_F0623_v1.md#active) | Stable word calculation for (6) and (8). |
| [Finding](#finding) | [Gaussian lists](../../claims/Yin_C_F0623_v1.md#certificates) | Source widths, independence and two lower tests. |
| [Finding](#finding) | [Visibility](../../claims/Yin_C_F0623_v1.md#spread) | Both ranges, lower mass and vector test. |
| [Finding](#finding) | [Restoration](../../claims/Yin_C_F0623_v1.md#deletion) | Prefix count and removal of the small norm penalty. |
| [Finding](#finding) | [Row estimate](../../claims/Yin_C_F0623_v1.md#row) | Uniform row functional bound with a known translation. |
| [Finding](#finding) | [Coordinate tests](../../claims/Yin_C_F0625_v1.md#oblique) | Site set, heights and single-site source. |
| [Finding](#finding) | [Ordered grid](../../claims/Yin_C_F0625_v1.md#cube) | Two-member identity and common row calculation. |
| [Finding](#finding) | [Final projection](../../claims/Yin_C_F0625_v1.md#last) | Recovery cost and extension from selected columns. |
| [Finding](#finding) | [Fixed cutoff](../../claims/Yin_C_F0625_v1.md#statement) | Scope of the earlier estimate and its replacement by (5). |
| [Finding](#finding) | [Full prescriptions](../../claims/Yin_C_F0643_v1.md#prescription) | Two separate targets and the combined signed target on identity drives. |
| [Finding](#finding) | [Joint prescription](../../claims/Yin_C_F0631_v1.md#statement) | Supports, constraints, common scalars and separated lifts. |
| [Finding](#finding) | [Paired directions](../../claims/Yin_C_F0645_v1.md#lifts) | Simultaneously attainable maps on the signed tuple. |
| [Finding](#finding) | [First equations](../../claims/Yin_C_F0643_v1.md#matching) | Increment orientations and the separated leaf identity. |
| [Finding](#finding) | [Stack assumptions](../../claims/Yin_C_F0657_v1.md#statement) | Masked forcings, repetitions, order of selection and uniformity. |
| [Finding](#finding) | [Exterior minors](../../claims/Yin_C_F0657_v1.md#visibility) | Transformed rows on all sites and the allowed center pool. |
| [Finding](#finding) | [Reproduction](../../claims/Yin_C_F0657_v1.md#representation) | Bounds on the actual witnesses of (7). |
| [Finding](#finding) | [Mixed estimate](../../claims/Yin_C_F0636_v1.md#statement) | Common kernels, polynomial choices and ordered cancellation. |
| [Finding](#finding) | [Primary cube](../../claims/Yin_C_F0643_v1.md#selection) | Fixed sites, common labels, grouping and conditional mass. |
| [Finding](#finding) | [Marks](../../claims/Yin_C_F0441_v1.md#statement) | Eligible cuts and candidate weights. |
| [Finding](#finding) | [Coordinate test](../../claims/Yin_C_F0635_v1.md#statement) | Kernels, menus, thresholds and fixed leaf spaces. |
| [Finding](#finding) | [Restricted actions](../../claims/Yin_C_F0643_v1.md#fewer) | Products of the lifted nonconstant columns and rows. |
| [Finding](#finding) | [One-column test](../../claims/Yin_C_F0633_v1.md#probes) | Pivot heights and Gaussian lower bound. |
| [Finding](#finding) | [Separated recovery](../../claims/Yin_C_F0643_v1.md#recovery) | Residual and integrated disk bounds. |
| [Finding](#finding) | [Gaussian comparison](../../claims/Yin_C_F0633_v1.md#sketch) | Pre-probe selection, ordinary reconstruction and estimate (9). |
| [Finding](#finding) | [Common equations](../../claims/Yin_C_F0641_v1.md#projection) | Triangular tuple (4) and omitted diagonals. |
| [Finding](#finding) | [Scalar rows](../../claims/Yin_C_F0645_v1.md#observations) | The common middle row in each observation. |
| [Finding](#finding) | [Four sites](../../claims/Yin_C_F0645_v1.md#second) | Weights and the two terms of the contraction. |
| [Finding](#finding) | [Signed selections](../../claims/Yin_C_F0645_v1.md#selection) | Separate cofactor heights and both error scales. |
| [Finding](#finding) | [Later probes](../../claims/Yin_C_F0641_v1.md#recovery) | Order of choices, menus and dimension costs. |
| [Finding](#finding) | [Signed Gaussian transfer](../../claims/Yin_C_F0642_v1.md#argument) | Both signs and the extra skew-column hypothesis. |
| [Finding](#finding) | [Signed logarithm](../../claims/Yin_C_F0642_v1.md#comparison) | Completion, small minors and centering. |
| [Finding](#finding) | [Middle comparison](../../claims/Yin_C_F0621_v1.md#statement) | Eligible subspaces, cutoffs and local oscillation criterion. |
| [Finding](#finding) | [Centered kernels](../../claims/Yin_C_F0510_v1.md#centering) | Weak limit, disk bounds and moments. |
