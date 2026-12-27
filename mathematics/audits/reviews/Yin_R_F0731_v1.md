---
author: Yin
---

# Independent review of simultaneous prescriptions on shrinking spectral disks

<a id="finding"></a>
## Finding on the complete argument

At 2026-12-27T09:53 UTC an isolated Codex reviewer for Yin checked the entire statement and argument of [Yin_C_F0727_v1](../../claims/Yin_C_F0727_v1.md#statement) as fixed on 2026-12-27.
The reviewer had no part in proof development and received the candidate, its specified mathematical inputs, the relevant Task scope and the review instructions.
No development discussion, author defense or earlier review was consulted.

**The proof establishes the [prescription](../../claims/Yin_C_F0727_v1.md#prescription)** with the stated simultaneous choices, cost and radius for each array model satisfying its hypotheses.
I found no unresolved mathematical step in this claim.
The coefficients form a deterministic sequence and can approach a change of rank arbitrarily fast.
The result concerns the full equations with the specified Gaussian corrections, including solutions from admissible singular denominator samples.
It presupposes solutions and gives no invertibility assertion at every spectral point.
It leaves the spectral comparison and completion of Axis B open to separate arguments.

### Two different uses of the noise ideal

On each noisy strict quotient the reference noise ideal acts nontrivially and the normalized action is simple.
A maximal rank element on that quotient is invertible, since otherwise the whole ideal would map a nonzero kernel vector into a proper range, contradicting simplicity.
The product of the finitely many determinant polynomials is nonzero, even for coincident levels or linked orientations.
Consequently one positive expression works on a neighborhood of each tuple, with a finite cover on the compact product.
For the product \(P\) of the noisy characteristic polynomials, \(x^d P\) annihilates each individual orientation, including extensions between the diagonal factors.
The polynomial \(1-P(x)[1/P(x)]_{<d}\), using the truncated Taylor series at zero, gives the required idempotent and has zero constant term.
The coefficients are bounded locally since \(P(0)\) stays away from zero.
Only the largest coefficient of each physical letter is inverted, at cost at most \(\sqrt 2\).
Every additional component vanishes on the noiseless diagonal blocks in its own orientation.
Thus each normalized generator followed by \(I-e\) drops the flag, and \(d\) such factors give zero independently of the level and drive counts.

Separating levels uses just the nonconstant selectors.
The strict intertwining test in [the joint action](../../claims/Yin_C_F0681_v1.md#levels) excludes coincidences between such types at independent levels almost everywhere, preserving the required links within each level.
The repeated marker and its flipped version have their middle maps in these reference ideals.
All further component actions can remain outside the middle maps.
Idempotence supplies arbitrarily long positive products, and the dimension bound on the unital suffix gives a fixed finite list after a prefix of length \(d\).
This also covers the enlarged reference terminal list needed for drift images.

The maximal nonzero holomorphic minor is taken on this reference list before any dependence on small coefficients.
The augmented minors vanish by almost everywhere consistency, hence identically on each connected chart in use.
At each zero of the chosen minor a rotated real component has a finite order \(s\) directional derivative bounded away from zero locally.
The divided difference on \(s+1\) separated points bounds the length of a line section of the sublevel set by \(O(u^{1/s})\).
A finite box cover and integration therefore allow a threshold \(u=n^{-C_h}\) with exceptional product area \(o(n^{-h})\).
Cramer's rule costs only a power of \(n\) elsewhere.
Identically zero rank has only zero targets.
No lower bound on a minor of the enlarged component list enters here.

### Full equations and the two drives

The unit phases and reflection signs preserve the lower covariance bound for complex rows on the component list.
For the initial observation, moving the bounded support into the omitted columns is allowed by the rectangular estimate.
Its space then contains those columns, the original omissions and the independent Gaussian prefixes, of total dimension \(o(n)\).
Uniformity in the coefficient matrices follows from the finite systems in the positive word recovery, whose quotient norms retain the spanning bound in the compact limit.
The rectangular estimate alone would only test a prescribed finite list.
Here the observed norm is at most \(\sqrt n\) and there is no further error space, so polynomial control off a small fraction suffices.

For a complex unit row \(u\) on one oriented pair, two conditionally independent fluctuations satisfy \(\mathbb E|u(Z-Z')|^2\ge 2c\) by conditional centering and the unconditional covariance bound.
The bound \(|u(Z-Z')|^2\le 4C^2n^{1-\delta}\) then gives a probability at least \(c' n^{-1+\delta}\) of separation by \(\sqrt c\).
Swapping the first qualifying whole vector preserves the law and separates the two large contributions by at least \(\eta_n L_n\sqrt{c/n}\).
Independence across pairs gives the lower failure bound of order \(\min(1,m n^{-1+\delta})\) for \(m\) large positions.
In the first test, copying rows leaves enough room in the exponential bound for \(o(n)\) Gaussian coefficients and a small fixed fraction of input sites.
The second test needs only \(O(s'\log n)\) logarithmic cost against an exponent of order \(s'n^{\delta/2}\).

In (5) the first test bounds the Gaussian coefficients for the full terminal list and leaves \(O_h(n^{1-\delta})\) exceptional sites.
For a terminal through \(e\), expanding the second copy in \(e^2\) gives the last noise representation of its drift term with bounded coefficients.
The second test therefore reduces the exceptional count by a factor \(O_h(n^{-\delta/2})\) per step, dropping \(P\) only on the output side.
After a fixed number of steps (5) also bounds the forces on \(P\) tested against terminals through \(e\).
The inverse block identity in the recursion has the indicated signs.
After \(d\) iterations the only uncontrolled scalar site vectors are the products of at most \(d\) letters on the common support, independent of \(h\).

For (6), the first noise identity on the enlarged reference list controls a maximum over drift images by a constant times a maximum over noise images.
For a positive maximum, compose the row with a maximizing noise and divide by the proposed threshold.
If fewer than \(\beta n\) sites reach the threshold, (4) and the Gaussian bound control the supported force tested against every terminal through \(e\).
The joint lower stretch of the \(t b_0\) sources recovers the individual coefficients at cost \(n^C\).
The separate level representations then contradict the normalization for sufficiently large \(C'_h\).
This recovers the individual drive placements while each response column still has only one scalar axis parameter.
In particular \(d_*=2t d^2\) counts the diagonal orientation blocks of all drives.

### Projection, correction and conditional sampling

After the initial small deletions, (6) puts every listed image in \(B\) by annihilators and bounds the quantile basis on each image.
For a nonempty nonconstant part, the enlarged terminal list has a nonzero element at every regular level by the selector and inverse substitution.
The coefficient images jointly detect it by invertibility, so the separate slots give at least \(h b_0\) dimensions.
Projecting off the uncontrolled vectors from (4) costs at most \(K_0\) dimensions, one range for each of the \(g_0\) components on a common list of support words.
The quantile lower Gram bound persists on the projection.
The number of leverage deletions is \(O_h(n^{1-\kappa'}(\log n+n^\nu))=o(n)\).
Sampling \(J_1\) from this pool can retain a fixed fraction of the Gram matrix and leave at least \(\theta n/4\) failing centers untouched together with their leaves.
The induced graph bound then supplies \(S\) disjoint from its assigned leaves.
Sites discarded as potential cross columns remain eligible centers.

For a prescribed vector \(v\) and fixed constraint matrix \(C_i\), failure at budget \(M\) gives a row with \(\rho v=1\) and \(\|\rho X_i|_{\ker C_i}\|<1/M\) by finite-dimensional duality.
Subtracting the component in the row space of \(C_i\) produces the small residual.
For a bounded sum one first reduces the budget on each summand with the very same constraints.
Subtracting \(v\) times the residual corrects exactly the failed pair.
Thus the error after \(A/\eta_n\) is at most
\[
  \exp\big(-n/(\log n)^7+O_h(n^\nu+\log n)\big)
\]
on each old equation, since its expansion uses only the listed images.
Only membership in their span is needed for infinitesimal variations.
This distinction avoids any inverse estimate on a nearly dependent family.

For fixed sets the assigned edges are old.
The cross pairs retain their independent original laws before revealing their own offset records.
The nominal real decomposition gives \(LL^*\succeq (1-2r n^{-4a})I_r\) by discarding at most \(2r\) real eigenvalues below \(n^{-4a}\).
Conjugating a conditional covariance by a diagonal sign matrix preserves the unconditional bounds.
For fixed admissible lists the kept quadratic forms and scaled discarded trace have the required expectations and individual bounds
\(O(n^{1-\delta-(1-\kappa')+4a})=O(n^{-6a})\).
Independence of rows makes the logarithmic probability cost of a fixed fraction of bad rows of order \(-n^{1+6a}\), absorbing the \(n^{-4}\) mesh.
This permits vanishing conditional covariance at individual pairs.

Given the records, each centered vector term has size \(O(n^{-3a})\) in the kept and scaled discarded coordinates.
The difference of two independent copies gives Gaussian decay of the kept characteristic function up to frequencies of order \(n^{3a}\).
The Gaussian majorant at scale \(d_n'\le n^a\) gives box mass \(O((d_n')^{-R})\).
The coordinate exponential moment estimate controls the tails at \(O(\log n)\).
With \((d_n')^R\) copies the occupancy and tail failures cost at most \(\exp(-c(\log n)^2)\) per good row, sufficient for the second simultaneous net after allowing a small fraction of exceptions.
The mesh changes a sum by \(O(n^{1-\delta/2-4})\), within the grid and error margins.
All sampling uses whole vectors, with no conditioning on how the witness was chosen.

### Rank, probability and area

The physical letters have second absolute moment \(1/n\) off the diagonal by perpendicularity, and the marginal tails give (L-off) by the finite sum bound.
The uniform nullity argument applies to the original unbordered pencil before the level-dependent changes of basis.
At each regular point the strict diagonal factors have no shrinking subspace and hence are freely injective.
Triangularity gives injectivity for the full free pencil.
The weak singular law and a finite cover using the drift dependence give nullity \(o(n)\) uniformly, also for the transpose and a fixed number of repetitions.

For a right inverse \(S_0\) of \(A\) and a basis \(P_1\) of its kernel, the ranges of \(\eta_n S_0L\) and \(P_1\) span \(B\).
The bounded right inverse of \(L\) alone suffices to obtain \(\|u_i-z_i\|=O(n^{-2a}\log n)\), with unrestricted kernel coefficients.
Varying each corrected column along its target changes the old sides in \(B\), so these variations lift into the kernel of the old differential.
Since no leaf moves and \(\rho v=1\), the additional rank is \(b_0|\mathcal F|\).
The common equations cost a fixed number of coefficients and the individual parameters cost \((d_*-1+s_0+m_0+s_1)|\mathcal F|\).

The old rank is at least \(D|I_0|-D(|T|+|J_1|)-o(n)\) on the good rows \(I_0\).
The offset term needs \(D|J_1|\) further variables, and the real list uses \(R g_0|J_1|\) complex variables in the evaluation polynomials.
The sampled vector coordinates are constants there.
After the logarithmic rescaling the interpolation errors times \(d_n'\) tend to zero.
Thus the evaluation rank argument applies with common equations of degree at most two and requires only independence of the chosen differentials.
The \(R|I_0|\) variables cancel against the copy count.
The coefficient of \(\log d_n'\) in the upper bound for the logarithm of the successful fraction is at most
\[
 -c_*|\mathcal F|+K_0n+D\delta_1n+(2D+R g_0)|J_1|+o(n).
\]
Here the kernel cost includes every good row.
Condition (3) of the incidence argument, with \(c_*|\mathcal F|\ge c_*\theta h\tau n/4\), leaves room for small fixed row and column fractions, the \(O_h(n\log\log n)\) error and the \(k_0|S|\log n\) cost of choosing leaves once.
All other level choices have logarithmic cost \(O_h(n)\).
Averaging over the words therefore gives the stated uniform exponential bound with the input tests imposed on the witness.

The finite-dimensional existence tests can be taken with the chart values as numerical coefficients.
Integration over the entire compact product and Markov's inequality at \(n^{-h}\) cost a summable \(O_h(n^h e^{-c_h n\log n})\).
Including the deterministic exceptional set and dividing by the smallest disk product area \(\pi^h n^{-h/2}\) gives a uniform \(o(1)\) fraction.
A violating disk would have expected failed incidence count at least \(2\theta hn\) for independent uniform levels, hence probability at least \(\theta\) of at least \(\theta hn\) incidences.
That forces the tested number of centers and levels, a contradiction.
This uses one assignment per bad site and permits distinct exceptional areas.

### Source scope

The named local inputs below support the indicated steps.
I checked the cited applications and the directly linked definitions and estimates needed for them, including the strict factor criterion and weak singular law.
I found no missing substantive source for the new argument.
This review takes the earlier mathematical inputs at their stated scopes and does not audit every earlier proof or its bibliography afresh.
No new independent coverage of an earlier claim as a whole is asserted.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Component hypothesis and full systems](../../claims/Yin_C_F0727_v1.md#statement) | All assumptions, both orientations and the common sources for one or two drives. |
| [Finding](#finding) | [Prescription](../../claims/Yin_C_F0727_v1.md#prescription) | Complete quantitative conclusion, assignments, simultaneous choices and exceptional areas. |
| [Finding](#finding) | [Entire argument](../../claims/Yin_C_F0727_v1.md#argument) | Full chain from the common substitution through the almost sure conclusion. |
| [Finding](#finding) | [Positive words](../../claims/Yin_C_F0727_v1.md#actions) | Uniform noisy selector and the length bound independent of the number of levels. |
| [Finding](#finding) | [Level estimates](../../claims/Yin_C_F0727_v1.md#levels) | Reference terminal action, holomorphic minors and quantitative sublevel estimate. |
| [Finding](#finding) | [Scalar tests](../../claims/Yin_C_F0727_v1.md#full) | Both exterior tests, full recovery and the list in (4). |
| [Finding](#finding) | [Target images](../../claims/Yin_C_F0727_v1.md#images) | Equation (6), the enlarged list and recovery on separate drive slots. |
| [Finding](#finding) | [Column selection](../../claims/Yin_C_F0727_v1.md#columns) | Quantile basis, projection, Gram deletion, selection and exact correction. |
| [Finding](#finding) | [Vector sampling](../../claims/Yin_C_F0727_v1.md#table) | Conditional covariance, boxes, tails and simultaneous table bounds. |
| [Finding](#finding) | [Counting and integration](../../claims/Yin_C_F0727_v1.md#count) | Lifted rank, interpolation, event bounds, incidence and all radii in scope. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluation context only. |
| [Finding](#finding) | [Component convention](../../claims/Yin_C_F0713_v1.md#statement) | Normalized real and imaginary components with zero diagonals here. |
| [Finding](#finding) | [Fluctuation scale](../../claims/Yin_C_F0724_v1.md#statement) | Scalar hypothesis used as the model for (1). |
| [Finding](#finding) | [Full pencil](../../claims/Yin_C_F0681_v1.md#targets) | Three groups, orientation convention and independent Gaussian prefixes. |
| [Finding](#finding) | [Component factorization](../../claims/Yin_C_F0709_v1.md#algebra) | Reference middle maps and placement of the additional actions. |
| [Finding](#finding) | [Entry vectors](../../claims/Yin_C_F0710_v1.md#statement) | Marginal and complex covariance hypotheses with fixed signs. |
| [Finding](#finding) | [Two drives](../../claims/Yin_C_F0713_v1.md#drives) | Joint source recovery and a single parameter per axis. |
| [Finding](#finding) | [Full sample](../../claims/Yin_C_F0724_v1.md#system) | All sites and the unmasked correction lists. |
| [Finding](#finding) | [Leaf constraints](../../claims/Yin_C_F0681_v1.md#width) | Permitted assignments, old coefficients, deletions and common rows. |
| [Finding](#finding) | [Normalized actions](../../claims/Yin_C_F0628_v1.md#actions) | Strict quotient actions of the reference noise ideal. |
| [Finding](#finding) | [Noisy factors](../../claims/Yin_C_F0643_v1.md#actions) | Identity on the noisy diagonal blocks with signed copies. |
| [Finding](#finding) | [Simultaneous invertibility](../../claims/Yin_C_F0725_v1.md#length) | Maximal rank argument for the noisy simple quotients. |
| [Finding](#finding) | [Word lists](../../claims/Yin_C_F0695_v1.md#lists) | Bounded module expansions and both drift conversions. |
| [Finding](#finding) | [Translated systems](../../claims/Yin_C_F0681_v1.md#levels) | Separation of the selected nonconstant actions and change of substitution. |
| [Finding](#finding) | [Repeated marker](../../claims/Yin_C_F0694_v1.md#words) | Reference middle factors on the active groups, including reversal. |
| [Finding](#finding) | [Exterior tests](../../claims/Yin_C_F0724_v1.md#exterior) | Copied row counts and the Gaussian and small support regimes. |
| [Finding](#finding) | [First recovery](../../claims/Yin_C_F0706_v1.md#first) | Positive coordinates off a small fraction using the compact finite systems. |
| [Finding](#finding) | [Vector observation](../../claims/Yin_C_F0710_v1.md#observation) | Application of the first recovery to the signed component list. |
| [Finding](#finding) | [Deleted columns](../../claims/Yin_C_F0700_v1.md#statement) | Permitted translations when the bounded primary support is omitted. |
| [Finding](#finding) | [Iteration](../../claims/Yin_C_F0724_v1.md#shrink) | Shrinking exceptional sets after bounding Gaussian terms. |
| [Finding](#finding) | [Failed incidences](../../claims/Yin_C_F0725_v1.md#incidences) | Choice of level count, common support and positive fraction of failures. |
| [Finding](#finding) | [Projected columns](../../claims/Yin_C_F0725_v1.md#columns) | Quantile and Gram arguments before center selection. |
| [Finding](#finding) | [Exact corrections](../../claims/Yin_C_F0715_v1.md#levels) | Separation and correction for fixed leaf constraints. |
| [Finding](#finding) | [Real decomposition](../../claims/Yin_C_F0719_v1.md#table) | Nominal list bounds and the complex right inverse. |
| [Finding](#finding) | [Fluctuation sampling](../../claims/Yin_C_F0724_v1.md#table) | Covariance concentration and conditional interpolation tables. |
| [Finding](#finding) | [Projected equations](../../claims/Yin_C_F0725_v1.md#count) | Kernel variables, old rank, differential gain and successful word count. |
| [Finding](#finding) | [Physical letters](../../claims/Yin_C_F0711_v1.md#record) | Second absolute moments and finite sum tails. |
| [Finding](#finding) | [Nullity](../../claims/Yin_C_F0626_v1.md#variables) | Uniform rank via weak singular convergence and free injectivity. |
| [Finding](#finding) | [Area test](../../claims/Yin_C_F0681_v1.md#area) | Measurable existence at a tuple and the disk test. |
| [Finding](#finding) | [Evaluation rank](../../claims/Yin_C_F0715_v1.md#rank) | Sine polynomial, evaluation matrix and monomial bound in the projected count. |
| [Finding](#finding) | [Word probability](../../claims/Yin_C_F0715_v1.md#probability) | Cancellation of the copy count and charging the assignments. |
| [Finding](#finding) | [Conditional copies](../../claims/Yin_C_F0719_v1.md#sums) | Occupancy and perturbation estimates used by the fluctuation test. |
| [Finding](#finding) | [Offset equations](../../claims/Yin_C_F0719_v1.md#count) | Fixed offset coefficients and interpolation scale. |
| [Finding](#finding) | [Finite systems](../../claims/Yin_C_F0704_v1.md#statement) | Hypotheses and uniform transfer underlying the first recovery. |
| [Finding](#finding) | [Strict pairs](../../claims/Yin_C_F0424_v1.md#pairs) | Intertwining and joint noise kernel tests. |
| [Finding](#finding) | [Singular laws](../../claims/Yin_C_F0397_v1.md#weak) | Almost sure weak singular convergence for the physical pencil. |
| [Finding](#finding) | [Free determinant criterion](../../claims/Yin_C_F0385_v15.md#statement) | No shrinking subspace implies free injectivity on a strict factor. |
