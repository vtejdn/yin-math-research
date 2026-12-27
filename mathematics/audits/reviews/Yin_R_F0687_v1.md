---
author: Yin
---

# Common and weighted prescriptions for nearly signed arrays

## Finding

I independently reviewed the [statement](../../claims/Yin_C_F0683_v1.md#statement) and [full argument](../../claims/Yin_C_F0683_v1.md#argument) of Yin_C_F0683_v1, identified by the [candidate decision of 2026-12-27T04:11](../../claims/Yin_C_F0683_v1.md#decision-near-signs-candidate).
I was a separate agent with no role in the development of the proof.
I received the fixed candidate, the fixed mathematical inputs listed in that decision and the review instructions.
I inspected the cited statements and arguments at their uses without reading development discussions, author defenses or other reviews.

**Verdict at 2026-12-27T04:22 UTC.**
I find the argument sufficient for (1), the averaged exchange assertion, the conditional observations (31) and their common prediction space, and the atomic example.
I found no mathematical gap requiring repair at this scope.
The result uses the [triangular array model](../../tasks/Yin_T_F0013_v2.md#input-model) with (L-off), (D-trunc) and arbitrary coupling over sizes, the indicated strict nonconstant numerator and a noisy strict factor at every step of the denominator flag.
It gives no final inverse estimate or completion of [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators).

### Uniform removal of output directions

In the [finite-dimensional preparation](../../claims/Yin_C_F0683_v1.md#thin) the parameter can be chosen after every edge is known.
I checked the two places where a pointwise probability estimate would be insufficient.
Conditional on the unordered copies, the graph and first scalar choices have only polynomially many patterns by the [sign estimate](../../claims/Yin_C_F0409_v2.md#signs), also with zeros by the extra threshold variable.
Disjoint matching endpoints keep the reflected entries out of the selected square.
For \(k\ge\delta n\) matched pairs and \(r=r_n=o(n)\), the choice of spanning rows and their bits costs \(\binom{k}{r}2^r=\exp(o(n))\).
A maximum-volume choice for the approximating range gives row distance at most \(1+r\) from the selected actual rows.
If both versions of another row pass, the squared projection length of its coordinate onto that span is at least \(1-4(1+r)^2/n^6\).
The trace allows at most \(2r\) such bits.
The [projection by rank strata](../../claims/Yin_C_F0631_v1.md#transport) costs only polynomially many more patterns, leaving exponential decay for every fixed \(\delta>0\).

For (2), a violating parameter can be selected using the first sample alone by lower semicontinuity and the compact exhaustion in the proof.
The conditional disagreement probabilities dominate half the two-copy probabilities at twice the threshold.
The [cover estimate](../../claims/Yin_C_F0545_v1.md#argument) therefore contradicts the preceding matching bound.
On each bounded parameter set the volume basis allows a union of at most \(l\) covers, and finiteness of the set of covers permits passage to the supremum.
After fixing centers and restricting the square off \(I_*\), all large discrepancies are supported on \(P_*\times P_*\).
A second volume basis, this time for the singular test of the replacement matrices, gives a common output projection depending only on the diagonal data and deterministic choices.
Compactness gives the same bound without truncation, and homogeneity restores every \(c>0\).
Projecting off this common space and the endpoint axes removes the endpoint errors even with inputs on those endpoints.

### The two transfers

I checked the [individual representations](../../claims/Yin_C_F0683_v1.md#regular) in the coordinates before the changes depending on the shifts.
The pullbacks cancel both channel changes on the identity drives and preserve the site ranges.
The [left multiples](../../claims/Yin_C_F0643_v1.md#actions) give the full stable ideal because each strict layer is noisy.
The [noise image calculation](../../claims/Yin_C_F0670_v1.md#module) and the [last noise generator calculation](../../claims/Yin_C_F0657_v1.md#forcing) give the two identities in (3).
Multiplication by the respective two-sided ideal on the right or left gives their restricted forms.
For \(V\), the trace row multiplied by the input algebra reads its matrix entries on the copies, so its orbit spans the full row space in (4).
This gives minimality also on the regular limits by the [trace construction](../../claims/Yin_C_F0672_v1.md#residual).
The projected noise stack remains injective on the dual of the ideal by (3).

The [scalar estimate](../../claims/Yin_C_F0668_v1.md#scalar) is applicable to all the basis multipliers, including the identity.
The sparse sites can be erased in the finite vector test, and the [Gaussian extension](../../claims/Yin_C_F0623_v1.md#spread) applies to the full deterministic upper widths in the two exterior ranges.
Thus the estimate holds simultaneously for the rows \(\rho C\), with no bound on their norms.
Applied to the annihilator of \(S_x\) and to its dual coordinates, it proves both assertions of (6).

In [the source transfer](../../claims/Yin_C_F0683_v1.md#transport), the maps \(J_x,K_x\) exactly intertwine the fixed \(P\) with the actual stack.
The lower count for every row and (3) give the [two counts](../../claims/Yin_C_F0670_v1.md#count) even if these maps have kernels.
For \(M_a>\theta e^{4096h}\), the observation on the abstract input has norm one after division by \(M_a\).
At \(u_0=(\theta/M_a)e^{1024h}\) the inverse on selected observation rows costs \(n^{O(1)}/u_0\) in the abstract source norm.
The [exact variation](../../claims/Yin_C_F0675_v1.md#transfer) vanishes on omitted and fresh inputs and avoids the repair error, leaving coefficients of size \(n^{O(1)}e^{-1024h}\) in the original \(K_x\)-images.
This is the quantity used in [weighted interpolation](../../claims/Yin_C_F0670_v1.md#interpolation).
The embedding itself can be arbitrarily large.
The second observation can use all solutions of the fixed \(V\) with the indicated missing rows, keeping the observations there.
Its projection uses no internal edges of the test set and the extra ranges cost sublinear dimension.

The [localized inverse](../../claims/Yin_C_F0631_v1.md#observability) applies by minimality and invertible substitution.
The [second transfer](../../claims/Yin_C_F0671_v1.md#transport) uses the filter with parameter \(u_0\), whose product error is at most \(n^2u_0\) above singular value \(1/n\).
The disjoint cut test at \(u_0e^{8h}\) still detects \(u_0e^{5h}\), exceeding every fixed polynomial times \(u_0\).
Thus restoring \(M_a\) in (7) costs no power of \(\theta\).
For smaller \(M_a\) the zero maps satisfy the required precision.
For (8), right multiplication intertwines \(P\), and (6) bounds the basis change when subtracting the two relations.
The difference satisfies \(tG_V\Delta D\doteq0\).
On each sufficiently small cell, diagonality localizes the image of its columns to the same cell.
Inverting above \(1/n\) costs at most \(n\) on the norm error, and the discarded singular directions cost sublinear rank even for unbounded \(\Delta D\).
The repaired inverse for \(V\) then yields \(\Delta R\doteq0\).

### The second equation and the two ideal restrictions

In [the site comparison](../../claims/Yin_C_F0683_v1.md#templates) the sign is in \(Z_j=\sigma_j\bar W_j\).
The [rectangular estimate](../../claims/Yin_C_F0671_v1.md#validation) is homogeneous in the unknown weights.
A good triangle and its reverse give a phase and its conjugate multiplying the same matrix.
Near one their difference controls the distance to one, so the two matrices at a site agree to the absolute precision in (10).
A common neighbor then compares all retained values to one reference.
For a large reference the [quantile and medians](../../claims/Yin_C_F0584_v1.md#phase) recover the phases to that precision divided by its norm.
A reference within a fixed multiple of the error permits zero.
The two inverses used for the exact phase expansions can respect the stated restriction and quotient by the surjectivity and injectivity in (3)–(4).

I checked [the enlarged space](../../claims/Yin_C_F0683_v1.md#sites) against both uses of the omitted sites.
The restored input columns on \(I_*\) in (11) lie in the two phased omitted ranges on \(O\), and diagonal errors there vanish.
For (12), the [finite row system](../../claims/Yin_C_F0622_v1.md#argument) recovers the full input on the noise coordinates since the common noise kernel is zero.
In the [cap estimate](../../claims/Yin_C_F0494_v1.md#cap), freezing the translations leaves the rectangle from the tested rows to \(F_0\) independent.
The [copied rows](../../claims/Yin_C_F0428_v1.md#rows) allow arbitrary centers and the linear parameter count increases by \(o(n)\).
In the [old image projection](../../claims/Yin_C_F0494_v1.md#ranks), the omitted columns, their reflections and the other directions are known before the new rectangle and cost \(o(n)\) dimensions.
The [omitted-column proof](../../claims/Yin_C_F0495_v1.md#omissions) retains its positive rank margin.
For the recurrence both [exterior estimates](../../claims/Yin_C_F0419_v1.md#exterior) allow the same multipliers and translations.
Only the endpoint data on the new reserved interval are needed for its first test.
Including the original erasure is possible by containment of the intervals and the simultaneous support bounds in the [summable schedule](../../claims/Yin_C_F0545_v1.md#sites).
The tail bound at \(\lfloor\xi n\rfloor\) and a product bounded by \(e^{O((\log n)^2)}\) give (12).

In [the transformed equation](../../claims/Yin_C_F0683_v1.md#common-equation), the coordinates of the original measured forces after evaluation on \(C T_k\) are bounded by (6) and the ordinary norm bound.
The projection test on the sparse supports gives the same control separately for their sparse and omitted components.
Applying (11) to the bounded coordinates of \(s_l\) and (8) to the coefficient sums in (14) therefore controls the errors after projection.
A common extension of the domain in (13) leaves each transformed omitted column in the enlarged range by the exact phase expansion.
The observation of \(w\) is small on the required fraction by (5) and (7).
Applying (12) and then separating the sparse outputs proves (16).

For [the defect estimate](../../claims/Yin_C_F0683_v1.md#weights), I checked the transfer again with the first input restricted to the ideal attaining \(H'_0\), exchanging orientations if needed.
The [identity-drive spaces](../../claims/Yin_C_F0626_v1.md#algebra) are products of the independent column and row spans through the unique middle block.
The restriction is a sum of the corresponding column representations, with only the designated simple quotient.
Removing the second gauge multiplies the site maps on both sides by \(\Lambda\) or on both sides by \(\Lambda^{-1}\) in reversed order.
The [constant layer elimination](../../claims/Yin_C_F0671_v1.md#layers) thus leaves a middle pair above \(e^{-h}\) on a positive fraction, since otherwise the normalized observation would vanish in the limit.
The [channel calculation](../../claims/Yin_C_F0671_v1.md#channel) restores the same marked gauge.
This proves (17) with linear dependence on \(\theta/H'_0\) when the latter ratio is below \(e^{-4096h}\).
The other range follows from \(d_{n,\alpha}\le1\), and \(H'_0=0\) is immediate.
The [scale comparison](../../claims/Yin_C_F0671_v1.md#scale) and [fit exclusion](../../claims/Yin_C_F0586_v1.md#independent) give (18) with the full-sample rank convention.
Using \(T A_j\in\mathscr I\) and its opposite version bounds the measured sparse forces on the ideals before applying the two separate least stretches in (19).

The two bounds in (20) require different arguments.
On restriction to \(\mathscr I\), a violation after division by the largest retained norm gives a nonzero constant intertwining pair with image annihilated by \(t\).
The noise identities follow by common neighbors, and the repeated drift survives since the signed letter difference vanishes in singular measure.
The image is an equal pair by the two substitutions, contradicting minimality.
On restriction of the values to \(V_{\mathscr I'}\), the first bound makes the limiting map factor through \(P/\mathscr I\), which has only constant factors.
The amplified right module \(\mathscr I'_l\) is generated by elements ending in the middle idempotent.
Every simple quotient sees that idempotent, also for a block row by projecting the stack of rows.
Duality therefore gives only nonconstant simple subobjects on the receiving side by the [simple type identification](../../claims/Yin_C_F0631_v1.md#notation).
A nonzero image is impossible.
These arguments bound the needed coefficients of the phase expansions through the two compatible inverses.
They leave the pairing on two unrestricted arguments uncontrolled.

### Moving the selector and recovering the scalar drives

Resampling just one color in the [fitted defect](../../claims/Yin_C_F0586_v1.md#field) allows the same lower quantile \(u_n\) for each color.
On disjoint matched row and column endpoints fitted constants disappear, and two successes differ on at most twice the sum of the numerical rank allowances.
The resulting exponential Hamming bound contradicts mass \(n^{-4}\) if (2) fails at a positive fraction.
On typical pairs the discarded probability is \(o(1/n)\), hence negligible after the bounded squared-difference tilt whose mass is of order \(1/n\).
Division above \(1/n\) gives (21) by the medians, including \(u_n=0\).
The deterministic exceptional sites are excluded from the available supports.

For the normalized common test at \(\theta\le e^{-a n}\) with fixed \(a>0\), (19) gives \(H'_0\ge n^{-O(1)}\), so (18) forces \(\varepsilon=\zeta<1\).
Thus the restrictions in (20) absorb the phase errors in (22)–(23).
For the drift I checked the subtraction with \(E_j=W_j-Z_j-(1-\sigma_j)d_j I_n\).
The real shifts make \(E_j\) Hermitian, so adjoint on each scalar site matrix controls conjugated coefficients from \(Q^*\).
Also \(E_j^{\mathsf T}=-\sigma_j E_j\), giving the negative transpose for the opposite pencil.
The rank and norm bounds from the fit apply to the sum over colors.
On the restrictions, its norm error costs at most \(n^{O(1)}e_*(H'_0+\theta e^{Ch})\), and the repeated drift discrepancy has multiplicity \(n\).
This gives (23) with the two appropriately shifted drifts.

The [simultaneous maps](../../claims/Yin_C_F0683_v1.md#units) use the [pure units at zero](../../claims/Yin_C_F0653_v1.md#signed) and the [flip](../../claims/Yin_C_F0653_v1.md#flip).
The opposite middle drift differs from \(\tau G^{-1}D_1\) by \(O(h_*)\) because \(D_1 G^{\mathsf T}-G D_2=O(h_*)\).
The noise relations are exact.
The two spectral clusters keep the Bézout coefficients bounded, and the resulting idempotent belongs to each individual middle ideal by nilpotence modulo that ideal.
Sandwiching the continued maps gives pure middle matrices spanning on both sides, with the error of (24) in the opposite ideal.
For the drift expansion, commuting an auxiliary unit past the substitution adds only noise terms, because \(U_0=I\).
The zero constant term in the idempotent polynomial retains a noise in each word, and right multiplication by \(eT\) keeps the selector in the resulting maps.

In [the movement of factors](../../claims/Yin_C_F0683_v1.md#move), substitution of \(C=\mathcal U_+^{-1}Q\) and \(S=E\mathcal U_-^{-1}\) moves corresponding inverse blocks in the correct order.
Splitting \(e=e^2\) keeps the right argument in the minus ideal through the first moved copy.
Summing that copy puts the left argument in the plus ideal for all remaining steps.
Thus (25) never requires control on two unrestricted arguments.
In (26) the input coordinates cost at most \(e^{Ch}\) by (6) and the sparse projection, and the sum over \(k\) reduces by \(\sum Q_kT_k=I\).
The bound on the measured sparse forces absorbs the \(O(h_*)\) discrepancy even when the scalar drives are unbounded.
Equation (19) absorbs the difference of the scalar lists, after which the first left inverse gives (28).
The separate targets follow directly from (18)–(19).

### Interpolation, conditioning and order of choices

For [the fresh directions](../../claims/Yin_C_F0683_v1.md#fresh) I checked the sign \(\sigma_j\bar d_{il,j}/d_{il,j}\) in (5) after division by \(d_{il,j}\).
In the [internal sampling](../../claims/Yin_C_F0631_v1.md#fresh), the two candidate laws are bounded above by the stated multiples of the entry law.
Its magnitude exceptions must fit the input allowance for the transfers, whereas the \(o(n^2)\) phase exceptions in (29) only affect (22) after dropping \(o(n)\) rows.
The bounded drift expansion and \(\sum A_j\mathscr T_{\mathscr I}=\mathscr L_{\mathscr I}\) reduce a violation of (30) to a normalized noise pairing.
Equations (18)–(19) and (28) then contradict it at \(\theta=e^{-an/2}\).

I checked [the correction](../../claims/Yin_C_F0683_v1.md#rank) also at zero weight, where separate directions may be absent.
For a failed common target the row normalized on \(v\) gives an exact scalar equation after adding \(v c_i\).
The [support condition](../../claims/Yin_C_F0631_v1.md#changes) gives a positive fraction of sites independent in the neighbor graph.
Removing high-incidence columns loses at most \(\beta n/4\).
The disjoint incidence sublists then leave a positive fraction depending on \(\beta\) in each of polynomially many tests with positive probability, while retaining a fixed fraction of failed sites independent of \(\beta\).
This permits a fixed \(\tau_0\) even as the fresh column fraction decreases.
The [common pilot sample](../../claims/Yin_C_F0631_v1.md#pilot) encodes the surviving spans and annihilators with a fixed number of parameters.

On the old square, using \(W_j-d_j I_n\) on both sides gives the common directions and an error controlled by \(h_*/\zeta\) in the separate scaled directions when \(\zeta>0\).
The ratio stays bounded, and the coefficients cost at most a polynomial times the largest correction entry.
The remaining second-side term uses \(-\sum_j E_j\otimes B_j\).
After composition with the target on each axis, projection onto the separate output ideal preserves the whole map and keeps the rank and norm bounds on the two parts.
For \(0<\varepsilon<1\) the norm allowance is proportional to \(\zeta\).
For \(\varepsilon\ge1\) the ordinary polynomial bound suffices.
At zero weight the norm part vanishes.
The remaining map of rank \(r'=o(n)\) can have arbitrary norm.
Its maximum-volume independent columns cancel its entire image of the other corrections at cost at most \(bn e^{-\epsilon n}\) per coefficient, sacrificing at most \(r'\) sites.
All additional leaves and fresh columns stay fixed.
The annihilators kill the first two parts exactly and only directional errors occur at the nodes.

In the complementary equations the [full nullity estimate](../../claims/Yin_C_F0626_v1.md#variables) survives deletion and the surjective row maps with the stated dimension losses.
The restriction to all changing coordinates has rank at most \(r'\), so eliminating these columns by row combinations costs at most another \(r'\) equations.
This leaves the designated scalar variables free of earlier pivots and of the additional leaf terms.
The net saving is at least
\[
 (b-2d^2+1-s_0-m_0-s_1)(|S_1|-r')-r'\ \ge\ \tau_0 n-o(n).
\]
The graph and pivot denominators use only a fixed number of parameters.
The [adaptive tables](../../claims/Yin_C_F0631_v1.md#tables) permit the direction lists and weight as further such parameters.
The [cardinal polynomials](../../claims/Yin_C_F0626_v1.md#weights) use complex squares, so conjugates of the old complex unknowns do not enter the count.
After separation on \(\delta n\) rows the off-diagonal ratios are at most \(e^{-4\kappa\delta n^2}\).
The lower and upper bounds on the logarithm of the rank therefore differ by at least
\((\tau_0/2-2D_*\delta)n\log L_0-O(n)-O_{K_0,L_0}(\log n)\)
with the linear cost independent of \(L_0\) after taking \(\lambda_1\) sufficiently small.
This verifies the [order of the interpolation parameters](../../claims/Yin_C_F0631_v1.md#rank).
At positive weight the [separate estimate](../../claims/Yin_C_F0671_v1.md#prescription) applies to the bounded pullbacks.
Off the discarded area its cost after scaling is bounded by \(C\zeta e^{2^{20}h}/d_{n,\delta_{j(n)}}\le e^{o(n)}\).
At zero weight the separate targets vanish.

In [the schedule](../../claims/Yin_C_F0683_v1.md#order), the original tests can run before the second preparation.
At each fixed rank allowance, failure at every input fraction would yield a sequence with \(o(n)\) bad observations satisfying increasing finite lists of the eventual tests.
This contradicts the two transfers or (17).
One incident phase site can be deleted before the internal rectangle is exposed.
The resulting allowances can precede the choice of intensities.
The [rank sequence](../../claims/Yin_C_F0586_v1.md#schedule) and summable stage starts precede the fit and common output space.
Only fixed tolerances are needed in the second preparation.
The final diagonal choice of costs and area tolerances leaves these experiments unchanged and requires no independence across sizes.
Finite basis and deletion unions give the simultaneous conclusion with the exceptional sites allowed in the statement.

### Reverse exchanges, observations and example

The [exterior marks](../../claims/Yin_C_F0441_v1.md#statement) have a different role from the interpolation selectors.
Testing both candidates against the [centers](../../claims/Yin_C_F0545_v1.md#centers) loses \(o(n^2)\) expected eligible pairs and permits fixing the available sites before the interior marks.
For the [reverse average](../../claims/Yin_C_F0664_v1.md#exchange), a positive failed fraction gives many failed rows with probability bounded below by independent draws given a witness.
For fixed sets the fresh columns avoid the selected centers and their leaves.
The marks required on the removed edges are distinct, and exposing their records costs at most
\(n^2[C/(n b_n)](b_n/n)=C\)
per selected row after summing the ordered choices.
This uses the [reverse distribution](../../claims/Yin_C_F0630_v1.md#exchange) and the arbitrarily large fixed exponential rate for relaxed witnesses conditional on old data.
It gives no such conditional estimate after imposing membership, a realized defect or success of the original tests.

For [the physical responses](../../claims/Yin_C_F0683_v1.md#base), the [transverse border](../../claims/Yin_C_F0621_v1.md#border) contributes the two respective [Gaussian ranges](../../claims/Yin_C_F0631_v1.md#gaussian).
Disjoint nonempty primary supports give the two lower stretches \(1/(3n)\).
The retained increments satisfy the discrepancy test at the actual alternative on \(u_n\le\varepsilon(t')\).
The minus drive is \(\sigma d_{hl}\), so transposing its response yields \(\alpha(y)G_{t'}I_i=\sigma A K_-^{\mathsf T}\), while the other response is \(K_+A\).
Both additional equations involve only the two secondary leaves.
The equal widths and common channel changes preserve the [two ordered responses](../../claims/Yin_C_F0664_v1.md#axes) for the same pair.

Under the stated [positive return hypotheses](../../claims/Yin_C_F0630_v1.md#returns), imposing the score order and the reverse test leaves average mass at least \(r_0/4\).
One specified replacement contributes at most \(C/(n^2 b_n)\) per marked pair including the center weight.
Averaging over replacements and using \(N_s(v)\le 2n b_n\) therefore gives one leaf working on a positive fraction of members.
The reverse tolerance on disks follows at the stated scope by [integration on a bounded-overlap cover](../../claims/Yin_C_F0671_v1.md#limit).

The [cube inequality](../../claims/Yin_C_F0664_v1.md#derivative) and the two leaf equations leave the coefficients \(d,d'\) on \(U\) and \(\bar d,\bar d'\) on \(V\).
After division by \(d\), replacing \(\bar d/d\) by \(\sigma\) costs at most a polynomial times the separately bounded \(\zeta(t')|V_{h,l}-\bar r V_{h,l'}|\).
At zero alternative weight the phase is exact and the base weight is zero.
Thus the two ratios in (31) are \(r\) and \(\bar r\), without division by a small weight.
The [oscillation bound](../../claims/Yin_C_F0500_v1.md#oscillation) on the cleared numerators and the common denominator gives relative loss \(O(n^{-1/200}(\log n)^6)\) per test.
The numerator comparison at the chosen point and denominator comparison at the current point cost \(e^{2g_0}\).
The [incidence bound](../../claims/Yin_C_F0635_v1.md#count) supplies linearly many distinct leaves.
One choice per leaf gives the same span of the two ratio vectors for all three observations on the small disk.

Finally, in the [atomic example](../../claims/Yin_C_F0683_v1.md#example) the [alternating coefficients](../../claims/Yin_C_F0642_v1.md#example) still span the three alternating units and the drift is \(-z\) times the first.
The sparse fourth color retains the stated isolation variance and odd-size singularity.
The real second color on every edge forces the gauge entries to have a common square for an exact signing, incompatible with the oblique first color.
Its exact median ratios also cancel the first gauge up to constant square in the prescribed second gauge.
The disjoint sign rectangle has squared Hilbert–Schmidt norm \(\lfloor n/2\rfloor^2/n\) and [bounded operator norm](../../claims/Yin_C_F0662_v1.md#frame) eventually almost surely.
It forces a positive fraction above \(1/3\) before multiplication by \(2|\sin\theta_n|\), uniformly against all fitted constants.
The full Hilbert–Schmidt upper bound and the multiplicity of the repeated constant give \(|d_4|=O(n^{3/2}\theta_n)\).
The polynomial fit errors vanish at zero, yielding both claimed bounds on \(\zeta\).

### Source scope

I checked the direct fixed inputs at the uses and locators of the candidate decision.
The [real quantifier convention](../../claims/Yin_C_F0583_v1.md#convention) has the requisite [ordered-field statement](../literature/Cos00/readme.md#ordered-real-field) for the finite rank and parameter tests.
The probability selection in (2) separately handles the nonalgebraic law dependence.
I found no missing source for a substantive step of this argument.
This review takes the underlying fixed results at their cited scopes and does not re-audit the original literature proofs or the full dependency chains of those results.
The use of (6) on the whole algebra leaves the extension to noiseless denominator layers outside the finding.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0683_v1.md#statement) | All hypotheses and simultaneous quantifiers, common and separately weighted targets including zero, reverse average, conditional common-base observations and example. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0683_v1.md#argument) | Entire proof through the final scope paragraph, including the fixed dependency interfaces, both transfers, output and ideal restrictions, exact corrections, conditional interpolation, schedules, physical signs, disk selection and two-sided example bounds. |
