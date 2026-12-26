---
author: Yin
---

# Quantitative transfer of a transpose defect for a strict numerator

## Finding

At 2026-12-26T21:20 UTC I independently reviewed the [candidate of 2026-12-26T21:12](../../claims/Yin_C_F0671_v1.md#decision-defect-candidate) for Yin.
I was the reviewing agent in a separate context and took no part in developing the argument.
I received the fixed claim, the specified scope of its inputs and the review instructions.
I checked the statement against the array and rational evaluation questions, then examined the proof and the applicable arguments and source facts in the bindings below.
I used no development discussions, earlier review findings or author defenses.

**The full argument supports the stated conclusions.**
The comparison in probability uses (11), and both sufficient law tests and the sparse example meet their stated claims.
I found no mathematical gap requiring repair at this scope.
In particular the bound for independent targets retains one reciprocal power of the positive sample defect even for defects smaller than any fixed exponential.
At zero the symmetric example prevents an unrestricted prescription.
This review makes no completion finding on F0012.

### Gauges and the two transfers

For a fixed compatible sign pattern the generic intertwining equations are linear over \(\mathbb C(z)\).
By the strict pair argument every nonzero solution gives invertible maps, unique up to a common scalar.
The common transpose sign and a rational choice of \(S\) persist off the finite rank and pole exceptions.
If the first diagonal unitary has entries \(c_i\) with \(c_i^2=\bar\lambda_i\), the new pseudovariance of an ordered edge is \(\bar\lambda_i\lambda_l\rho_{il,j}\).
The expected squared difference on that edge is \(2(1-\operatorname{Re}(\sigma_j\bar\lambda_i\lambda_l\rho_{il,j}))/n\).
This gives the claimed factor \(2n\) after summation.
Both gauges preserve the independence of the unordered entries.
The signs of the noises and \(GK_jG^{-\mathsf T}=K_j\) give (2), including its diagonal.
The admissible set contains the identity, is compact and has \(\|G^{-1}\|\le2\).

In the scalar test the orientation with restriction norm one has a nonzero target.
Exchanging sides replaces the prescribed phases by their inverses after multiplying each scalar equation by a unit.
The one-sided bound at \(e^{-h}\) covers a zero opposite row.
For a nonzero opposite row the bounded realization uses its orbit in the normalized algebra.
The pivot orbit rows remain a coordinate basis in every limit, so the joint lower margin for \(t\) and the noises and the localized source estimate apply.
No boundedness of the original observation on the complementary channels is needed.
The source and input transfers of the earlier prescription precede its use of separation.

I checked the following losses with \(u_0=\theta e^{1024h}\) and \(u=\theta e^{1032h}\).

* A positive fraction of singular values above \(u_0\) in the projected source map survives restriction off repair directions and vanishing on the omitted and fresh columns, by choosing the fresh fraction small enough.
  A maximum-volume minor of the left singular frame costs at most \(n\) in inverse norm, since the remaining row coefficients have modulus at most one.
  Thus the change in the input costs \(n^{O(1)}\theta/u_0\), including the observation error and the repaired inverse.
  It leaves the fresh columns unchanged and exactly solves the selected old equations.
  The remaining coefficients in the prescribed directions are below \(e^{-512h}\).
  This is sufficient for the derivative exponent \(32h\) and the one-sided count threshold \(e^{-2h}\).
  The interpolation only asks for existence of this correction with these fixed bounds, so decreasing \(\theta\) incurs no new table or minor count.
* On projecting off the second source range the additional space has dimension \(o(n)\).
  The localized estimate permits inversion above \(1/n\) with the other directions charged to rank.
  Comparing subsets and adjoining entries to a disjoint maximizing pivot lose only polynomial factors.
  The Schur lifts, Schur complements and inverses of the repaired complements are tight in singular values, so cutting at \(n\) in any fixed product costs rank \(o(n)\).
  For the filter in the input transfer the multipliers are \(s/(s^2+u_0)\) and \(s^2/(s^2+u_0)\).
  At \(s\ge1/n\) the first is at most \(n\) and the second differs from one by at most \(n^2u_0\).
  The other directions cost rank \(o(n)\) even if the full filter norm is enormous.
  Replacing a complementary inverse repair by the Moore–Penrose inverse changes only the repaired directions.
  Products and the inverse difference formula preserve this rank estimate through the regularized expression.
* In the disjoint cut test the third set can be chosen small enough that projecting off the indicated Schur rows retains a positive fraction above a constant times \(u\).
  The observation of the cut is zero up to the \(u_0\) error and sublinear rank.
  Stacking rank approximations and using the joint lower margin forces one noise output to retain a positive fraction above \(u e^{-2h}\).
  The two bounded rational products in the independent rectangle test admit mesh \(e^{-2h}\) with \(\exp(O(n))\) representatives even with \(u_0\) free.
  The successful row distances give volume at least \(\exp(-O(n))\), whereas a positive fraction below \(2e^{-h}\) would give at most \(\exp(-cnh+O(n\log n))\).
  The resulting scale \(u e^{-3h}=u_0 e^{5h}\) dominates every fixed polynomial loss at \(u_0\).
  Replacing the disjoint cuts by a diagonal and comparing each pair of cells therefore gives (5) at the claimed precision.

The incident phase site can be removed from the interior tests at bounded rank cost.
The Gaussian pools add \(o(n)\) source dimensions and are exposed outside the fresh entries.
Their sparse projection bound is the one needed for the one-sided test.
These uniform tests at successively smaller fixed rank allowances permit the violating-sequence argument for a fixed positive \(\beta\).
The conditional estimates use only the prescribed polynomial list size and the exposed phases, so the additional one-site laws can be chosen after that fraction.

### Arbitrary weights and the constant layers

I checked (6) on two distinct cells before letting the pair allowance decrease.
For \(2g+1\) copies sharing the training data, division by each witness's own tolerance gives norm error at most \(\sqrt{g+1}\) on a stack of \(g+1\) training rectangles.
The common \(gk\) rows and the rank errors give a count at most \((g+1/2)k\).
The training estimate therefore eliminates one list with bounded coefficients and bounded errors off the allowed exceptional sites.
Repeating for columns and for the transposed rows leaves at most \(g\) members on each list.
For each possible member left out of both, the other members specify the linear families independently of that member's validation rectangle given the shared data.
The choice of the omitted member need not be independent.
The errors cost \(O(n^3)\) in norm, and exceptional rows and columns consume the reserved validation rank.
The finite-parameter estimate costs another \(100n^4\).
If the failure probability were at least \(n^{-5}\), Jensen's lower bound \(n^{-5(2g+1)}\) for joint failure would exceed the sum of the exponential error bounds, which are taken before conditioning on those failures.
Rescaling and allowing a further factor \(n\) for constants at each fixed tolerance gives a common polynomial loss.
This use of disjoint rectangles imposes no condition on the diagonal of the comparison.

In the first restriction the generating inclusion is supported up to the middle in the upper triangular order.
The full noise image and the assertion about every simple quotient hold there at the limiting regular level.
For the opposite quotient the amplified invertible substitution identifies the projected input and output flag spaces.
Their corresponding dimensions agree, as they do for intersections on the first side.
On a repeated simple layer the normalized algebra acts by the full matrix algebra on the simple coordinates, so the surviving multiplicity comes from a subspace or quotient of the copy space.
I checked uniformity of the change to these representatives.
In orthonormal flag coordinates the diagonal substitutions and inverses are bounded by triangularity.
The word formulas for the amplified units have bounded coefficients after finite exclusions.
Transport from the first image unit by \(E'_{a1}\) has a bounded inverse on the resulting basis by \(E'_{1a}\).
The input map respects the auxiliary matrix units by their generator formulas.
The output map does so by intertwining the coefficient images, which span.
Thus both changes descend to bounded channel changes with bounded inverses, independently of the size of the original quotient maps.

In (7) the weights in (6) are the scalar entries of \(\sigma_j A_jR'_l\) and \(D'_iB_j\).
After removing \(o(n)\) sites, common good neighbors compare every two retained blocks on each side.
If one tuple is noiseless, its scalar invertible drift and the opposite noise margin give (8) directly.
Otherwise a failure of (8) permits normalization by a retained maximum at least \(b n^{C+1}\) with \(C\) dominating both error exponents.
After division the errors vanish and the retained blocks on each side agree to \(o(1)\) by the horizontal and vertical margins.
The signed input difference tends to zero in singular measure by the off-diagonal second moment, bounded rank changes on exposing one upper row, and truncated diagonal counts.
Consequently the repeated limiting drift difference also vanishes in singular measure, forcing the channel drift equation by multiplicity \(n\).
Nonshrinkage on the kernel of \(R_*\) gives \(\operatorname{rank}D_*\le\operatorname{rank}R_*\).
Expansion on its image gives the reverse inequality with strictness for a nonzero proper image.
The normalized pair is nonzero, so both maps are onto.
Their kernels form an equal pair, giving a simple quotient of \(B\) equivalent to \(A^\sigma\) against the hypothesis of (8).

This argument eliminates the lower constant rows of \(V\) against all of \(P\), then the earlier columns of \(P\) against the opposite middle.
The off-diagonal coefficients are bounded and the arrays tight.
Each elimination preserves \(u\) up to polynomial factors and sublinear rank.
If no middle pair survived on a positive fraction above \(e^{-h}\), the remaining constant rows could all be eliminated at \(e^{-h}\), including when the middle is absent.
Then (5) would contradict the repeated lower bound for \(s\) since \(t\) is bounded.

### Recovering one channel map

The two orders give \(NP'\equiv_u Q'M\) and \(MP'\equiv_u Q'N\), respectively, with the displayed changes by \(S\) in the claim.
The retained maximum now costs at most \(O(e^h)\) on division.
The limiting equations intertwine the same strict tuple, so both limits are the same nonzero scalar identity.
After scalar normalization the retained blocks have bounded inverses.
In the exchanged order multiplying by these inverses gives \(N(P')^{-1}\equiv_{u e^h}(Q')^{-1}M\).
The omitted blocks can be filled with identities at sublinear rank cost.

I checked the reference ratios at this precision.
For a common neighbor \(l\) of \(i,r\), write \(p_{ij}=a_{il,j}/a_{rl,j}\).
Writing \(P_i,Q_i\) for the normalized site blocks in (9), the two orders give \(Q_r^{-1}Q_i K_j=p_{ij}K_j+O(u e^h n^{O(1)})\) and \(K_jP_iP_r^{-1}=p_{ij}K_j+O(u e^h n^{O(1)})\).
Transposing the first action and using the joint vertical margin identifies the input ratio with the transpose of the output ratio.
Reversing a good pair in the reference equation replaces \(a_{il,j}p_{lj}/p_{ij}\) by its reciprocal.
Since it tends to one and \(K_jP_r\) stays bounded below in norm, the scalar differs from one by \(O(u e^h n^{O(1)})\).
In the noise-column basis each noise edge identifies its two phases.
On a drift-only edge the diagonal site equation gives the same precision outside \(o(n)\) sites.
Taking ratios to a second retained reference cancels the unknown drift multiplier.
The graph is connected by strict expansion and all required nonzero entries are bounded away from zero on the regular compact set.
Thus a single site phase works for every color.

The \(0.99\) quantile and the coordinate medians of the fixed color recover these phases up to one scalar at the same precision, since a common good row aligns more than half of the phases with room for all exceptional neighbors.
This uses the prescribed gauge even when the orientations were exchanged.
Transposing (10) swaps the two maps and transposes them, preserving the noise equations.
Averaging and projecting onto the exact linear noise equations have bounded cost at fixed rank.
The projected \(G\) tends to the identity.
Restoring the large diagonals and all discarded sites costs rank \(o(n)\), eventually at most \(\lfloor\alpha n\rfloor\).
The remaining norm is at most \(\theta e^{1033h}n^{O(1)}<\theta e^{2048h}\), contradicting a failure of (3).

### Interpolation and the numerical scale

At \(d>0\), (3) at \(\theta=d e^{-4096h}\) forces the lower count, since its alternative would give \(d\le d e^{-2048h}\).
The fresh increment costs only a polynomial factor.
Replacing the target directions by \(d\mathcal U_0\) leaves the span test and common sample unchanged.
The resulting relative threshold \(e^{-8192h}/2\) dominates the cube error at the half exponent \(2^{15}h\).
In the comparison of tables a designated word can select this common real \(d\) as part of its witness.
The remaining tables have their original law for the fixed witness.
Each differentiated determinant acquires \(d^{|\nu|}\), and the finite path sums defining the cardinal weights also have bounded degree in \(d\) per row after denominators are cleared.
Thus the extra parameter contributes \(O(\log n)\) to the log count.
The ordinary complex square in the cardinal polynomial still avoids conjugating the old evaluation variables.

Failure of the inverse bound gives an exact correction of size \(O(d e^{-2^{20}h})\) in the target.
Only the ordinary pencil acts on it.
The projected error in the scaled directions has coefficients at most \(e^{-2^{19}h}\), smaller than the required \(e^{-4\cdot 2^{16}h}\).
Any fixed bounded lift factor is absorbed by the same strict slack.
The complementary equations annihilate the correction exactly.
Avoiding the selected supports leaves the additional vanishing rows unchanged.
The saving per selected site remains \(b-(d_++d_-)+1-s_0-m_0-s_1\ge1\) in the notation of the joint prescription.
Hence the interpolation rank comparison retains its arbitrary fixed exponential rate for the relaxed witnesses conditional on the old data.
For reverse exchanges the mark probability and the weight per assignment give at most \(n^2(b_n/n)C/(nb_n)=C\) per selected site.
This argument neither conditions on the defect nor covers arbitrary postselection of supports.

For the numerical scale set \(G'=CGC^{-1}\) and \(K'_j=CK_jC^{\mathsf T}\), allowing \(C=I\).
The fit with \(G_1=(G')^{-1}\), \(R_1=(G')^{-\mathsf T}\) has exact noise equations.
Its matrix in the singular count is \(C\mathcal D_z(G)G^{-\mathsf T}C^{\mathsf T}\) with repeated channel maps.
This keeps the rank allowance \(s_n=\lfloor\delta_{j(n)}n\rfloor\) and costs only a bounded factor in norm.
The starts can be taken late enough for \(e^{\delta_j n}\) to cover the four channel norms and for the fixed-width tests to hold with summable stage failure probabilities.
A violation at \(\zeta e^{-\xi n}\) would then give the excluded fit at \(\zeta e^{-\xi n/2}\).
The rank schedule precedes construction of \(\varepsilon\), and \(\xi\) can be decreased slowly afterwards.
Only exclusion of fits is used here, so no additional size hypothesis on the physical solutions enters.

For the earlier symmetric example all ordered pseudovariances equal one and the signs are positive.
The first minimizing phases are constant, and the direction medians equal one, so the second gauge also has constant squares.
The transformed arrays are still real symmetric and \(G=I\) gives \(d=0\).
With the same real drives the first middle entries agree in both responses for every common direction.
Prescribing one there and zero on the opposite side is impossible.

### Probability and area

Let \(f_n(z)\) be the maximal bad fraction at cost \(e^{2an}\) on a fixed chart for the eligible primary lists at the realized member.
Uniformity of the inverse test refers to levels where that inverse exists.
The finitely many singular levels per member may be omitted in integration or counted as failures there without changing the integral.
For fixed \(\alpha\) the averaged estimate is uniform off \(d_{n,\alpha}<e^{-an}\) on the nonsingular levels.
It gives, for chart area \(dA\),
\[
 \limsup_n \mathbb E\!\int f_n\,dA
 \le \int \limsup_n \mathbb P\{d_{n,\alpha}(z)<e^{-an}\}\,dA(z).
\]
Here boundedness allows reverse Fatou and the left side is independent of \(\alpha\).
The right side tends to zero by (11) and dominated convergence.
The defect is nonincreasing in \(\alpha\) and the threshold decreases with \(a\), so the countable tests suffice.
One can now choose a deterministic cost \(e^{b'_n}\) with \(b'_n=o(n)\) by stages in \(a\).

Bounded overlap gives a vanishing sum of the expected integrals over height disks.
If the sum is \(q_n\), disks with expected relative integral above \(\sqrt{q_n}+1/n\) have total area at most \(\sqrt{q_n}\).
Markov's inequality for the exchanges' bad areas and then for the members gives the required test uniformly on the other disks before selecting the primary cube.
No comparison of defects at distinct members or simultaneous probability bound over all disks is needed.
With \(g'_1=\max(g_1,b'_n)\) the derivative estimate costs one factor \(e^{g'_1}\).
After dividing by the height lower bound the exponent is at most \(g'_1+4g_1+O_b(w+\log n)\), with \(w=o(g_1)\).
The threshold \(e^{8g'_1}\) after division by the increment still allows the fixed observation argument.
The independent cutoff at index \(2D_0+1\) keeps its original \(n/(\log n)^4\) scale.
Thus the finite Gaussian probes, area exhaustion and subsequence argument still give weak convergence in probability with algebraic weights \(1/(mn)\), weak convergence of the means and all stated finite moments of the local norms of the **centered** potentials.
This does not establish full-sequence almost sure weak convergence or control of uncentered potentials.

### Entry tests and the sparse example

A two-part partition retains at least a quarter of the tested ordered edges and excludes every reflected position from the resulting rectangle.
For sufficiently small \(\gamma\) the entropy of covers of size at most \(2\gamma n\) is smaller than the exponent \(c\eta n/8\) for no success outside a fixed cover.
The diagonal test uses independent successes and the factor two from the negative sign.
In either case select the matching before tossing the entry bits.
A maximizing pivot at \(s=t_n/(10(n+1))\) has inverse norm at most \(k/((n+1)s)\) when nonempty, so failure forces \(k\le\alpha n\).
Outside the incident bits, adjoining a diagonal position bounds its residual by \(t_n/10\).
This gives strict comparisons of the two values, also for the empty pivot.
The polynomial signs after clearing the determinant have fixed parameter dimension and degree \(O(n)\).
The resulting count, including the pivot and its incident bits, has exponential rate below \(\gamma\log 2\) for small enough \(\alpha\).
The estimate is therefore summable uniformly over the drift and the other scalar coefficients.
Compressing (2) to an entry of \(K_d\) of modulus at least \(c_K>0\) gives \(s_{r+1}^{\downarrow}(\mathcal D_z(G))\ge c_K s/2\) for every \(G\).
Capping at one preserves a lower bound of order \(t_n/n\).
Monotonicity then gives (11).

In the example the first pseudovariance is \((1-t^2)/(1+t^2)\), and the second absolute moment of each normalized entry is \(1/n\).
The maximum entry tends to zero since \(np_n\to\infty\).
One of the two perpendicular directions gives the required difference after either gauge, with probability at least \(p_n(1-p_n)\) using a zero copy.
The noise matrices span the symmetric square matrices of order two and the drift trace relative to the first noise is \(-z\).
For the free sum, each noncrossing pair in the joint semicircular moment formula permits three colors independently.
Thus its law is semicircular of variance three and has no atom at zero.
The expected number of isolated sites is asymptotic to \(\sqrt n\) and the joint isolation probability divided by the product of the marginals is \((1-p_n)^{-3}\).
The resulting relative variance tends to zero, proving singularity with probability tending to one.
The convergence statement uses the Moore–Penrose evaluation at those sizes and the affiliated inverse in the free limit.

### Support and limits

I checked the uses of the fixed arguments at the interfaces below, including which steps of the earlier separated comparison must be replaced.
I found no missing substantive source input in the claim.
For measurability I used the [recorded statement of Coste's Theorem 2.6, October 2002 text, p. 28](../literature/Cos00/readme.md#ordered-real-field) for real quantified conditions with numerical parameters on the rank strata.
The polynomial sign count has its own direct proof.
I did not re-audit the original external proofs or the entire dependency trees of the earlier claims.
The result gives a sufficient defect hypothesis.
It leaves open the unrestricted singular evaluation question, including how to handle defects that vanish or require exponential prescription costs.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Sample test](../../claims/Yin_C_F0671_v1.md#statement) | Full hypotheses, gauge conventions, defect, quantifiers and conclusions (3) and (4). |
| [Finding](#finding) | [Two transfers](../../claims/Yin_C_F0671_v1.md#argument) | Complete argument through the example, including the precision and uniformity of (5). |
| [Finding](#finding) | [Validation](../../claims/Yin_C_F0671_v1.md#validation) | Simultaneous rectangular estimate with arbitrary weights and tolerance. |
| [Finding](#finding) | [Constant layers](../../claims/Yin_C_F0671_v1.md#layers) | Bounded representatives, both orders of elimination and selection of a surviving pair. |
| [Finding](#finding) | [Channel map](../../claims/Yin_C_F0671_v1.md#channel) | Ratios, connected graph, second gauge, symmetrization and projection. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_F0671_v1.md#prescription) | Adaptive scale, exact corrections, conditional rates and averaged exchange. |
| [Finding](#finding) | [Numerical scale](../../claims/Yin_C_F0671_v1.md#scale) | Congruence, order of rank choices and application of the fit exclusion. |
| [Finding](#finding) | [Probability limit](../../claims/Yin_C_F0671_v1.md#limit) | Condition (11), reverse exchanges, area estimates and mode of convergence. |
| [Finding](#finding) | [Entry tests](../../claims/Yin_C_F0671_v1.md#laws) | Both criteria, matching, rank, uniformity and summability. |
| [Finding](#finding) | [Sparse realization](../../claims/Yin_C_F0671_v1.md#example) | Signs, strictness, free injectivity, finite singularity and scope of convergence. |
| [Finding](#finding) | [Joint prescription](../../claims/Yin_C_F0631_v1.md#statement) | Original arrays, physical equations, widths and two targets with separation removed. |
| [Finding](#finding) | [Scalar test](../../claims/Yin_C_F0631_v1.md#row) | Observation normalization, orientation exchange and admissible phase lists. |
| [Finding](#finding) | [Restricted tuple](../../claims/Yin_C_F0631_v1.md#notation) | Noise span, simple quotients, tightness and repairs. |
| [Finding](#finding) | [Second quotient](../../claims/Yin_C_F0631_v1.md#balanced) | Normalized generators and bounded observable limits. |
| [Finding](#finding) | [Localized sources](../../claims/Yin_C_F0631_v1.md#observability) | Inverse bound on small sets and joint lower margin. |
| [Finding](#finding) | [Source transfer](../../claims/Yin_C_F0631_v1.md#transport) | Old equations, projection, correction, subset comparison and elimination costs. |
| [Finding](#finding) | [Input transfer](../../claims/Yin_C_F0631_v1.md#inputs) | Schur lifts, filter, disjoint cuts and assembly. |
| [Finding](#finding) | [Limiting types](../../claims/Yin_C_F0631_v1.md#graph) | Exclusion of signed constant factors and selection of failures at fixed fractions. |
| [Finding](#finding) | [Fresh rows](../../claims/Yin_C_F0631_v1.md#fresh) | Increment sizes, phase lists, derivative directions and count on sampled columns. |
| [Finding](#finding) | [Column sample](../../claims/Yin_C_F0631_v1.md#pilot) | Effective spans and graph maps under scaling. |
| [Finding](#finding) | [Adaptive tables](../../claims/Yin_C_F0631_v1.md#tables) | Independent remaining tables, degrees and exponential margins. |
| [Finding](#finding) | [Interpolation rank](../../claims/Yin_C_F0631_v1.md#rank) | Exact complementary equations, variable count and word comparison. |
| [Finding](#finding) | [Fixed precision](../../claims/Yin_C_F0631_v1.md#precision) | Subexponential row tests, meshes and rank comparisons. |
| [Finding](#finding) | [Additional rows](../../claims/Yin_C_F0631_v1.md#changes) | Assignment restrictions and vanishing constraints. |
| [Finding](#finding) | [Gaussian pools](../../claims/Yin_C_F0631_v1.md#gaussian) | Omitted ranges, support projection and the physical responses. |
| [Finding](#finding) | [Symmetric case](../../claims/Yin_C_F0631_v1.md#example) | Failure of unrestricted simultaneous prescription when the sample is exactly symmetric. |
| [Finding](#finding) | [Compatible signs](../../claims/Yin_C_F0561_v1.md#statement) | Definition and normalization of the phase minimum. |
| [Finding](#finding) | [Strict pairs](../../claims/Yin_C_F0424_v1.md#pairs) | Uniform noise margins, transposition and scalar uniqueness. |
| [Finding](#finding) | [Median gauge](../../claims/Yin_C_F0584_v1.md#phase) | Selection from one color and quantitative recovery of the site phases. |
| [Finding](#finding) | [Training rectangles](../../claims/Yin_C_F0584_v1.md#rectangle) | Estimate (5) for arbitrary weights of the stacked members. |
| [Finding](#finding) | [Matching test](../../claims/Yin_C_F0584_v1.md#switch) | Weighted directions, finite-parameter estimate (7) and diagonal bits. |
| [Finding](#finding) | [Validation rectangles](../../claims/Yin_C_F0584_v1.md#validation) | Conditional copies and the simultaneous omission of one member. |
| [Finding](#finding) | [Channel ratios](../../claims/Yin_C_F0584_v1.md#channel) | Reference comparison, connectedness and drift-only entries. |
| [Finding](#finding) | [Measurable tests](../../claims/Yin_C_F0583_v1.md#convention) | Finite-dimensional witnesses on rank strata. |
| [Finding](#finding) | [Disjoint pivots](../../claims/Yin_C_F0583_v1.md#transfer) | Subset comparison and rectangular diagonal replacement. |
| [Finding](#finding) | [Interior rectangle](../../claims/Yin_C_F0583_v1.md#random) | Two rational filters, mesh count and row volumes. |
| [Finding](#finding) | [Assembly](../../claims/Yin_C_F0583_v1.md#diagonal) | Three disjoint sets, projection and compatibility of cell maps. |
| [Finding](#finding) | [Physical pencil](../../claims/Yin_C_F0626_v1.md#statement) | Order of the three groups and prescribed source geometry. |
| [Finding](#finding) | [Generating range](../../claims/Yin_C_F0626_v1.md#algebra) | Support up to the middle and drift containment. |
| [Finding](#finding) | [One-sided row](../../claims/Yin_C_F0626_v1.md#linear) | Single observation threshold and source extraction. |
| [Finding](#finding) | [Exact correction](../../claims/Yin_C_F0626_v1.md#failure) | Dual norm test and change along one target coordinate. |
| [Finding](#finding) | [Cardinal weights](../../claims/Yin_C_F0626_v1.md#weights) | Polynomial dependence of weights and relative error in scaled directions. |
| [Finding](#finding) | [Table comparison](../../claims/Yin_C_F0626_v1.md#adaptive) | Witness selected before unused tables and monomial bound. |
| [Finding](#finding) | [Amplified algebra](../../claims/Yin_C_F0623_v1.md#active) | Auxiliary units, strict middle representation and compatible lifts. |
| [Finding](#finding) | [Singular counts](../../claims/Yin_C_F0559_v1.md#shifts) | Concentration of the signed difference with truncated diagonals. |
| [Finding](#finding) | [Strict factor scale](../../claims/Yin_C_F0586_v1.md#statement) | Conditions on the marked block and the deterministic gauge. |
| [Finding](#finding) | [Rank schedule](../../claims/Yin_C_F0586_v1.md#schedule) | Stages, countable requirements and rank allowance. |
| [Finding](#finding) | [Exclusion of fits](../../claims/Yin_C_F0586_v1.md#independent) | Application of (9) independently of the size of solution lists. |
| [Finding](#finding) | [Probability comparison](../../claims/Yin_C_F0633_v1.md#statement) | Exact conclusion and changed hypotheses. |
| [Finding](#finding) | [Height disks](../../claims/Yin_C_F0633_v1.md#probes) | Fixed probes, bounded overlap and height errors. |
| [Finding](#finding) | [Primary cube](../../claims/Yin_C_F0633_v1.md#primary) | Positive probability after imposing the averaged event. |
| [Finding](#finding) | [Reverse exchanges](../../claims/Yin_C_F0633_v1.md#exchange) | Mark weights, area requirement, lift cost and derivative bound. |
| [Finding](#finding) | [Fixed observations](../../claims/Yin_C_F0633_v1.md#transfer) | Use of the modified exponent and relative area. |
| [Finding](#finding) | [Finite probes](../../claims/Yin_C_F0633_v1.md#sketch) | Unchanged cutoff, area sum, exhaustion and centered consequences. |
| [Finding](#finding) | [Derivative estimate](../../claims/Yin_C_F0624_v1.md#derivative) | Common forms, deletions and linear dependence on the norm of the direction. |
| [Finding](#finding) | [Cutoff used by the finite probes](../../claims/Yin_C_F0625_v1.md#statement) | Hypotheses and threshold of (23) as used in the fixed comparison. |
| [Finding](#finding) | [Polynomial signs](../../claims/Yin_C_F0409_v2.md#signs) | Strict comparison count in fixed dimension. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling, off-diagonal Lindeberg condition and truncated diagonals. |
| [Finding](#finding) | [Rational evaluations](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Normalized trace, algebraic multiplicity, pseudoinverse question and limits of this intermediate claim. |
