---
author: Yin
---

# Almost sure Brown convergence for signed components below fixed power degrees

## Finding

On 2026-12-27T11:10 UTC an isolated agent independently reviewed the complete [candidate](../../claims/Yin_C_F0737_v1.md#decision-subpower-degree-candidate) for Yin.
The reviewer had no part in developing the argument and received the fixed claim, its specified inputs and the Axis B scope.
The inspection used the applicable rules and linked definitions and input results, without development discussions, author responses or prior findings.
It covers the proof of this claim and the applicability of the fixed results used below.
It does not re-audit the entire proof history of those results or assess completion of the broader Task.

**Verdict.** The proof establishes the stated convergence and moment assertions under (1).
I found no unresolved implication at this scope.
In particular the use of the signed comparison is confined to the parts whose hypotheses survive the replacement of its fluctuation assumption.
The conclusion concerns the specified realization on singular samples and centered potentials.
This finding gives no verdict on the unrestricted Lindeberg problem, logarithmic degrees or general phase variation.

### Real substitutions and rank

The real and imaginary upper components contribute their squared weights to the variance separately, even for dependent coordinates.
Each retained coordinate and each physical upper entry is bounded in modulus by \(C/\sqrt{d_n}\) after normalization, so the off-diagonal Lindeberg tests hold, with zero diagonal throughout.
The upper covariance bound for the raw vector follows from trace \(g\).
Its lower bound survives reflections and diagonal phase multiplication, the latter by unitary conjugation for the complex covariance.
The retained real coordinates of one letter can be recovered from that letter, so independence of the physical letters suffices when exposing the other letters in the mark experiments.
The common diagonal unitary change respects both the affine realization and the Moore–Penrose inverse.

For the Bernoulli example the larger standardized modulus is \(\sqrt{(1-p)/p}\le\sqrt{n/d_n}\).
Taking \(p=d_n/n\) gives expected row count \((1-1/n)d_n\) before centering.
For \(s_n=\ell^\alpha\) with \(1/2<\alpha<1\), the rate ratio is \(\ell^{2\alpha-1}/\log\ell\to\infty\) and \(d_n=n^{o(1)}\).

For an imaginary component the real site matrix contributes a minus sign on transposition.
Thus multiplying both channel blocks by the single phase \({\rm i}\) and including the minus sign on the transposed coefficient gives precisely the two physical orientations.
An invertible evaluation of \(Q\) at a Hermitian tuple also works for \(Q^*\), and the corresponding middle determinant has nonzero leading coefficient in the level.
For the opposite orientation, transposition of the whole evaluation and signed transposition of the auxiliary variables preserve the nonzero determinant polynomial property.
Phase rescaling in the complex variables also preserves it.
After repeating orders, the product of the finitely many determinant polynomials is nonzero and cannot vanish on every real tuple.
A fixed real choice works locally with bounded inverses, and dividing it by the real leading weight costs at most \(\sqrt2\) per letter.
Here the Hermitian evaluation proves existence only.
It imposes no density assumption on the actual samples.

The same real auxiliary matrices amplify the realification.
Projection of the drift and noise images of a \(k\)-dimensional real input space into \(k-1\) dimensions leaves a kernel after amplification.
The inverse bound therefore supplies the required lower bound on the \(k\)-th singular value in the fixed-order test.
Apply this before stacking and divide the real nullity by two.
The resulting \(O(\rho n)\) nullities give \(O(h\rho n)=o(hn)\) on the repeated square.
The actual width is still \(\dim\ker Q(W)\).
Splitting the border and the conjugate of the opposite border into scalar site columns gives independent Gaussian columns of variance \(1/n\).
The same deterministic prefixes of total width \(O(\rho n)\) serve all levels, with level-dependent coefficients.
No rows are masked in this use.
The empty active case follows directly from the empty inverse sum in the determinant comparison.

### Separating levels

The normalized algebra contains the auxiliary matrix units in its amplified form.
For two invertible substitutions of equal order the ratio and its inverse lie in that algebra, the inverse by Cayley–Hamilton.
Changing substitution therefore preserves the noise ideal and its terminal space, with bounded conversions on fixed regular compacts.
Repeating a substitution adds full auxiliary matrix units.
The divided leading component reproduces every reference generator, and all other noises vanish on the noiseless diagonal factors.
The fixed polynomial with no constant term, invertible on the noisy factors near the chart center, thus works on the whole stack.
The two orientations use their own triangular orders of size \(d\).
Repetitions and the padded zero-noise coordinate give product-space dimension \(O(h)=O(\ell/s_n)\).

For almost every pair of levels the selected nonconstant class at the first has no equivalent class at the second, including signed partners.
The joint selector vanishes on the second summand because it is a strictly triangular idempotent there.
On the first summand it differs from the original selector by a strictly triangular matrix.
Modulo either generated ideal the other selector is nilpotent and idempotent, hence zero.
Surjectivity of restriction now lifts the original selector with zero second component.
This reasoning leaves equivalent copies within a level linked and requires no separation of constant types.

Idempotence in the positive ideal gives membership in its \(d\)-th power.
Splitting off the first \(d\) letters and stabilizing the remaining unital span gives the bounded two-level word list, zero on the padding.
The reference entries and selectors are holomorphic off the fixed exclusions.
Almost everywhere solvability makes the augmented consistency minors vanish identically.
For each nonzero selector a fixed maximal minor that is nonzero somewhere suffices, with a common positive sublevel exponent over the finite charts and lists.
The ratio of the discarded area to \(n^{-h}\) is bounded by
\[
 C h^2\max(1,V_0)^h n^{-(C_1\zeta-1)h}=o(1).
\]
Fixed sheet multiplicities per level can also be absorbed in the exponential base.
Each pair solution costs at most \(C n^{C_1 h}\) in coefficient sum.
On multiplication over the other levels, every unwanted summand has a zero factor and the desired one gives \(e_a^{h-1}=e_a\), since \(h\ge2\).
No commutation between different factors is needed.
The word length is at most \(C h\), so the coefficient and weight losses together are \(\exp(O(h^2\ell))\).

### Scalar observations and the order of choices

For the common row \(fN_\lambda\), evaluation of the full equation after left multiplication by \(H\) gives the functionals on \(HN_0,HN_j\) required by recovery.
The empty-word premise allows \(n/\ell^3\) exceptions.
The site words use only \(P\), the real site matrices and lengths through \(d\), so the same list works for all rows, components and levels.
For each terminal word its Gaussian part has modulus at most \(\|G\|n^9\omega^{-|w|}\) by the squared coefficient bound and Cauchy–Schwarz.
Subtracting this part from the all-site estimate leaves the supported identity drives.
After isolating one level, their scalar matrix has a left inverse of norm at most \(n^C\), recovering each drive and axis separately even though the two drives share a parameter in the later prescription.

The first-noise inclusion converts drift images to bounded sums of listed reference noise images.
Each such noise is supplied by its leading physical component.
If every noise image vanished on the enlarged list, the drift would vanish there too, contradicting invertibility of the substitution on any nonzero terminal matrix.
At a regular active level the selector gives such a matrix since its product with the inverse substitution cannot vanish in every block.
Disjoint level and axis slots therefore supply \(h b_0\) independent images.
The zero target needs only zero parameters.
No lower singular value of the image list is used.
Since \(h^2\ell=o(\ell^2/\log\ell)\), the resulting \(\exp(O(h^2\ell+\ell^2))\) bound fits the scalar hypothesis, for instance with exponent \(3\) on \(\ell\).

The grouped width in the disk argument gives \(b_0-d_*+1-s_0-m_0-s_1>0\) even for \(d_*=4d^2\).
The packet sizes, support bound, tolerances and the site-word count are fixed before choosing \(A\).
The scalar cost constants may then depend on \(A\) without changing the earlier choices.
The row count exposes whole independent records outside the fresh rectangle and imposes the rank and recovery tests on the original samples.
Its product-area bound \(n^{-h}+o(n^{-h})\) is negligible against \(\pi^h n^{-h/2}\), uniformly down to radius \(n^{-1/4}\).
This covers the coarser disks with assignments fixed on each disk, deletions varying by level and separate exceptional area per assignment.

### Passage to the original law

The ordinary and operator observations use the phased component covariance and marginal tails.
Their sublinear schedules can include the deterministic prefixes.
For two components the transverse primary pools give joint least stretch of order at least \(n^{-1/2}\), and the first coordinate in the secondary pool gives \(|d_l|\ge c/\sqrt n\) using only the larger weight.
The scalar experiment gives the alternative bound \(1/(3n)\) on its differences.
Both mark constructions permit a common slowly diverging parameter bounded by \(\ell\).
The two coordinates of the marked letter are sampled jointly.

The prescription is part of goodness at a member before the sections are selected.
The two replacements use that property at retained alternatives of equal actual width, with the same primary list and common equations preceding the assignment.
There is no assertion of an unconditional recovery estimate on every modified sample.
The cost \(\exp(n/\ell^7)\) fits the comparison scale \(n/\ell^6\) in logarithms.
The fixed number of changes, the cleared degrees \(O(n)\), the subdisk losses and the probe dimensions are unchanged by \(h\).
The stack estimate uses the independent physical letters, while the separate component tail bounds use only the marginal laws.

Finally division by \(m\) converts the determinant limit to the potential for masses \(1/(mn)\).
Taking differences at two levels removes the common scalar.
Uniform local \(L^2\) bounds for the centered kernels give \(L^1\) convergence of these differences, and the distributional Laplacian gives vague convergence to a probability, hence weak convergence.
Continuity and boundedness of the centered kernel in each finite disk norm persist on subtracting the unit disk mean and yield the asserted moment limits by bounded convergence.
Bounded convergence on each bounded continuous test function also gives weak convergence of the mean probabilities.
Countable radii, integer exponents, regular compact exhaustions and the finite sign patterns suffice for a common event.
Conditional extension by the auxiliary records preserves the given coupling, and the final statements depend only on the original physical samples.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Claim](../../claims/Yin_C_F0737_v1.md#statement) | Entry law, rate, arbitrary coupling, singular evaluation, spectral limits, moments and Bernoulli example. |
| [Finding](#finding) | [Complete proof](../../claims/Yin_C_F0737_v1.md#argument) | Real substitutions, nullity, all subsequent estimates and the spectral argument through the conclusion. |
| [Finding](#finding) | [Pairs](../../claims/Yin_C_F0737_v1.md#separate) | Simultaneous selectors, holomorphic minors, padding, product area and word cost. |
| [Finding](#finding) | [Scalar tests](../../claims/Yin_C_F0737_v1.md#scalar) | Full equations, Gaussian subtraction, target image rank and growth bounds. |
| [Finding](#finding) | [Spectral transfer](../../claims/Yin_C_F0737_v1.md#limit) | Order of choices, actual alternatives, comparison and centered limit. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Fixed realization and normalized finite and affiliated evaluations at the stated restricted scope. |
| [Finding](#finding) | [Signed model](../../claims/Yin_C_F0728_v1.md#statement) | Realization and normalization with the fluctuation hypothesis replaced. |
| [Finding](#finding) | [Component equations](../../claims/Yin_C_F0727_v1.md#statement) | Phases, signs, unmasked lists and identity drives. |
| [Finding](#finding) | [Disk prescription](../../claims/Yin_C_F0728_v1.md#input) | Width, support, constraints, norm, radii and order of quantifiers. |
| [Finding](#finding) | [Joint action](../../claims/Yin_C_F0681_v1.md#levels) | Two-level inequivalence, restriction and equality of the selector ideals. |
| [Finding](#finding) | [Invertible evaluations](../../claims/Yin_C_F0418_v6.md#generic) | Generic determinants for the denominator and middle pencil. |
| [Finding](#finding) | [Empty comparison](../../claims/Yin_C_F0627_v1.md#assembly) | No active factor, common scalar and original determinant. |
| [Finding](#finding) | [Kernel bound](../../claims/Yin_C_F0733_v1.md#nullity) | Real amplified test and uniform fixed-order nullity. |
| [Finding](#finding) | [Row sampling](../../claims/Yin_C_F0736_v1.md#statement) | All conditional inputs, simultaneous choices, cost and disk sizes. |
| [Finding](#finding) | [Weighted products](../../claims/Yin_C_F0734_v1.md#statement) | Real auxiliary data, dimensions, dual actions, padding and norms. |
| [Finding](#finding) | [Full-square recovery](../../claims/Yin_C_F0735_v1.md#statement) | Observation exceptions, block flags, Gaussian coefficients and both conclusions at all sites. |
| [Finding](#finding) | [Noisy factors](../../claims/Yin_C_F0727_v1.md#actions) | Fixed positive expression on the chart and individual flag lengths. |
| [Finding](#finding) | [Individual images](../../claims/Yin_C_F0727_v1.md#images) | Enlarged target list, separate placements and first-noise reduction. |
| [Finding](#finding) | [Products](../../claims/Yin_C_F0695_v1.md#lists) | Finite generation and the bounded inclusion for left multiplication by the drift. |
| [Finding](#finding) | [Terminal ideals](../../claims/Yin_C_F0727_v1.md#levels) | Single-level middle maps, consistency minors and the fixed-dimensional sublevel estimate. |
| [Finding](#finding) | [Selectors](../../claims/Yin_C_F0628_v1.md#actions) | Simultaneous density and the noise ideal in the presence of extensions. |
| [Finding](#finding) | [Two cuts](../../claims/Yin_C_F0728_v1.md#counts) | Fixed widths, packet lengths, support bounds, tolerances and logarithmic scales. |
| [Finding](#finding) | [Area conclusion](../../claims/Yin_C_F0736_v1.md#probability) | Original rectangle law, uniform product area and almost sure prescription. |
| [Finding](#finding) | [Vector observations](../../claims/Yin_C_F0710_v1.md#statement) | Ordinary and operator estimates for the phased component vectors. |
| [Finding](#finding) | [Two-coordinate records](../../claims/Yin_C_F0713_v1.md#records) | Eligibility, transverse pools and the secondary first-coordinate bound. |
| [Finding](#finding) | [One-coordinate records](../../claims/Yin_C_F0441_v1.md#sampling) | Scalar eligibility and diverging mark parameter. |
| [Finding](#finding) | [Primary cube](../../claims/Yin_C_F0728_v1.md#primary) | Grouped source stretch, equal widths and heights at retained members. |
| [Finding](#finding) | [Secondary replacements](../../claims/Yin_C_F0728_v1.md#secondary) | Use of the prescription at both alternatives without division by the smaller weight. |
| [Finding](#finding) | [Subdisk estimates](../../claims/Yin_C_F0728_v1.md#subdisks) | Fixed cleared degrees, menus and area losses after selecting changes. |
| [Finding](#finding) | [Determinant comparison](../../claims/Yin_C_F0728_v1.md#transfer) | Fixed probe and rank costs, physical letters, centering, moments and removal of auxiliary data. |
| [Finding](#finding) | [Physical equations](../../claims/Yin_C_F0681_v1.md#targets) | Original border, transposed ranges and single-axis placements. |
| [Finding](#finding) | [Leaf assignments](../../claims/Yin_C_F0681_v1.md#width) | Homogeneous rows, fixed supports and menus of maps. |
| [Finding](#finding) | [Completed pencil](../../claims/Yin_C_F0627_v1.md#comparison) | Hypotheses and empty active list in the determinant identity. |
| [Finding](#finding) | [Lifted units](../../claims/Yin_C_F0628_v1.md#units) | Idempotents under triangular extensions and repeated copies. |
| [Finding](#finding) | [Signed classes](../../claims/Yin_C_F0653_v1.md#signed) | Reversed flags and linked selector coordinates in both orientations. |
| [Finding](#finding) | [Substitution change](../../claims/Yin_C_F0661_v1.md#slots) | Inverse of the normalized ratio and preservation of the input ideal. |
| [Finding](#finding) | [Reference coordinates](../../claims/Yin_C_F0694_v1.md#selectors) | Zero-shift selectors and bounded change of substitution. |
| [Finding](#finding) | [Marker terms](../../claims/Yin_C_F0694_v1.md#words) | Reference middle maps at zero shifts. |
| [Finding](#finding) | [Enlarged algebra](../../claims/Yin_C_F0709_v1.md#algebra) | Reference middle maps and additional actions in the outer factors. |
| [Finding](#finding) | [Physical compression](../../claims/Yin_C_F0709_v1.md#center) | Individual tails, fixed fields and cleared degrees. |
| [Finding](#finding) | [Physical comparison](../../claims/Yin_C_F0709_v1.md#limit) | Stack inputs and the two rank reductions on physical letters. |
| [Finding](#finding) | [Drive constraints](../../claims/Yin_C_F0727_v1.md#prescription) | Finite target menus, one scalar per axis and assignment-specific losses. |
| [Finding](#finding) | [Stacked forces](../../claims/Yin_C_F0727_v1.md#full) | Placement and scalar linearity of full Gaussian corrections. |
| [Finding](#finding) | [Choice of constants](../../claims/Yin_C_F0736_v1.md#choices) | Dependence on the site-word count and fixed support parameters. |
| [Finding](#finding) | [Paired drives](../../claims/Yin_C_F0713_v1.md#drives) | Joint source stretch and one parameter for two responses. |
| [Finding](#finding) | [Physical sources](../../claims/Yin_C_F0703_v2.md#directions) | Transverse prefixes and initial uncompressed response columns. |
| [Finding](#finding) | [Ordinary preparation](../../claims/Yin_C_F0706_v1.md#preparation) | Sublinear auxiliary dimensions and common omission. |
| [Finding](#finding) | [Operator test](../../claims/Yin_C_F0706_v1.md#operator) | Force projections and switching order for the leaf observation. |
| [Finding](#finding) | [Stack estimate](../../claims/Yin_C_F0705_v1.md#statement) | Independent physical letters, arbitrary coupling and common compressions. |
| [Finding](#finding) | [Centered kernel](../../claims/Yin_C_F0510_v1.md#centering) | Passage from two-level area convergence to weak convergence and bounded disk norms. |
