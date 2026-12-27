---
author: Yin
---

# Independent review of Brown convergence from conditional fluctuations

## Finding

At 2026-12-27T11:29 UTC I found the full argument of [Yin_C_F0739_v1](../../claims/Yin_C_F0739_v1.md#statement) valid at its stated scope.
I reviewed the candidate dated 2026-12-27T11:23 for Yin as a separate agent with no part in developing the proof.
I read the statement and argument, the specified fixed inputs and necessary linked definitions, without development discussions, defenses or prior review conclusions.
I checked the changes to the estimates and the applicability of the cited comparisons, taking the established results used inside those comparisons as inputs.
I found no unresolved mathematical or source dependency in this use.
This finding covers the specified Moore–Penrose realization and centered potentials under both stated array alternatives.
It leaves the unrestricted Lindeberg question and uncentered potential convergence outside its scope.

### Full equations, identity drives and exceptional sites

The two covariance hypotheses have distinct uses.
The physical comparison retains a fixed lower bound for the full normalized raw covariance.
The conditional experiment needs only the bound \(c\eta^2 I\) after averaging the residual covariance.
One may keep just the finite-dimensional offset \(b\) as the record since \(\mathbb E(\xi\mid b)=b\), with the same residual and its unconditional bounds.
This allows conditional sampling given the entries of any prescribed coupling.
At one size one takes independent records on different pairs, with the candidate marks sampled from their own experiment given the original entries.
The sections used to vary marks do not hold the offsets fixed.

The rate implies \(v+a_n=o(s)\), \(s/v\to\infty\), and \(\sqrt{(v+a_n)/\ell}=o(s/\ell)\).
The summable tail construction therefore supplies the required deterministic \(\rho_n\) even for an almost sure diagonal count with no given rate.
Taking the union over the fixed letters costs a constant.
For the ordinary omissions, independence and (D-trunc) give \(o(n)\) diagonals above one almost surely by the exponential moment bound for their indicators.
The bounded exceptional set can be chosen from diagonal data alone.
Setting its diagonals to zero in the full equations changes the right sides only there and costs bounded rank per level.
With the strict triangles reflected, the real site matrix of each imaginary component is then skew symmetric.
The scalar phase and the transpose sign each enter once.
The remaining real diagonals act by the same positive-sign noise matrices used in the list of images.

The largest component has modulus of its weight at least \(1/\sqrt2\), so the real auxiliary substitutions retain uniform bounds irrespective of the smaller weight.
The clipping losses \(O(n/\ell^2)+O(\rho_n n)\) give the asserted original nullities, including the actual border width \(k\).
The stack costs \(O(h\rho_n n)=o(hn)\) in nullity.
The full forces use only \(O(\rho_n n)\) Gaussian columns.
For the [ordinary availability test](../../claims/Yin_C_F0681_v1.md#targets) one can include these in a wider deterministic prefix of size \(\lceil n\sqrt{\rho_n}\rceil\), so \(k+\ell^{22}=o(n\sqrt{\rho_n})\).
Only the smaller prefix is needed for full recovery.

The joint action uses \(O(h)=O(\ell/s)\) dimensions in the block diagonal algebra.
Multiplying the two-level selectors isolates the indicated level by idempotence, with a zero factor on every other level.
The pair exclusions have area \(O(h^2\max(1,V)^h n^{-C\zeta h})=o(n^{-h})\) for chart area \(V\) and \(C\zeta>3\).
The word weights and coefficient cost \(\exp(O(h+h^2\ell))\) still fit an exponential of a fixed power of \(\ell\).
After subtracting the Gaussian part of a terminal evaluation, restrict to the original primary sites.
There the [identity sources](../../claims/Yin_C_F0727_v1.md#full) give exactly the scalar source matrix times the column of evaluations on the separate drive placements.
The polynomial least stretch recovers them all since the exceptional forces vanish on these sites.
The two drives on an axis still share one parameter.
The drift inclusion and a nonzero noise image on each level and axis give the dimension \(h b_0\) as a lower bound when needed.
Zero targets need no correction.
The short site words use the enlarged \(P\), giving a list of length at most \(|P|\sum_{j=0}^d g^j\) in the [recovery formula](../../claims/Yin_C_F0735_v1.md#statement), independent of \(h\).

### Conditional covariance and sampling

Projection of the arbitrary short-word terms costs at most \(K\) complex dimensions fixed before \(A\).
The quantile argument controls the individual target images and the lower Gram bound survives this projection.
The leverage deletion bound is \(o(n/(\ell^3(D+1)))\) because \(e^{s/2}\) dominates every fixed power of \(\ell\).
The sample net for \(J\) costs \(\exp(O(h))=n^{o(1)}\) against variance \(O(d_n^{1/2}/n)\).
Assigned leaf edges are old because their endpoints lie in \(I\).
Primary source values are free in the relaxed equations, so no fresh primary edge needs to be exposed.
One may also exclude the boundedly many primary centers from the column pool within the same deletion allowance.

At fixed sets, before exposing the rectangle records, each reflected covariance has expectation between \(c\eta^2 I\) and \(C'I\) by orthogonal reflection and total variance.
For either scaled list the positive summands in a unit direction are bounded by
\[
 O\big((n/d_n)d_n^{1/2+4a}/n\big)=O(d_n^{-6a}).
\]
The lower chord estimate saves a positive constant times \(d_n^{6a}\eta^2\) in the exponent since \(1-e^{-1}>1/2\).
This dominates the directional net cost \(O(h(1+a_n))\) in logarithms and every power of \(\ell\).
Bounding the top eigenvalue first allows mesh \(c_2\eta^2\) for the bottom one.
The scaled list net perturbs the forms by \(O(n^{-3}(1+\sqrt h)/d_n)=o(\eta^2)\).
Independence of rows at each net point pays for \(\exp(O(hn\ell))\) lists with the first half of the exceptional row allowance.

Given the records, on each such list's good rows the summands are centered and bounded by \(O(d_n^{-3a})\).
The coordinate variances of both scaled sums are bounded, so the exponential tail at scale \(\ell\) survives all \(p^R\) copies.
The frequency box fits the two-copy cosine estimate since \(p\sqrt R=o(d_n^{3a})\).
Integrating \(\exp(-c'\eta^2\|t\|^2)\) costs \((C/\eta)^R\), giving mean occupancy at most this large after the factor \(p^{-R}\) cancels.
The threshold in (5) leaves the required factor \(\ell^2\).
The grid costs \(\exp(O_A(\ell))\), and \(O(hn\ell)=o(n\ell^2)\) permits the second list union with the remaining row allowance.
The \(O(n^{-3})\) perturbation of scaled sums is \(o(1/p)\).
The good rows can depend on the sampled table and list.

### Common equations and rank

Subtracting the oriented offset in (6) leaves exactly the centered row contribution before correction.
The correction holds \(x_J\) fixed, so arbitrarily large offsets multiply no error.
Every changed term from \(I\), including the diagonal, is a combination of the individual listed images.
Their normalization and the original size bounds cost \(\exp(\ell^{O(1)})\), negligible against \(\exp(n/\ell^7)\).
The complex right inverse of \(U\) absorbs the discarded and corrected terms, leaving precisely the kernel variables on each row.

The exposed coefficients are common to all words.
The extra \(D|J|\) variables enter linearly, preserving degree at most two and the differential in \(x'_I\).
With \(\ell_n\) the stacked nullity allowance, restriction to \(I_0\) leaves old rank at least \(D|I_0|-D|J|-\ell_n\).
Varying a corrected block by \(v y\) changes its residual by \(y\) since the normalizing row takes value one on \(v\).
No assigned leaf moves.
The two free matrix ranges together span \(B\), so varying the row parameters cancels the old changes.
This gives the additional \(b_0|\mathcal F|\) differentials.
The relaxed event imposes rank on all rows using only the selected word, before restricting to good rows.

After division by \(p^{R|I_0|}\), the interpolation count retains \(k_{\rm ker}|I_0|\le Kn\) kernel variables and charges \((2D+Rg)|J|\) for the missing columns, offset variables and list.
As \(R\le2D\), (3) covers this together with the bad rows.
The occupancy change adds at most \(R|I_0|a_n+O(n)\) to the logarithmic loss.
Thus the remaining error \(O(nh(v+a_n))\) is \(o(nhs)\).
Counting assignments costs at most \(n^{k_0|S|}\) times an exponential in \(O(hn)\), with no separate leaf choice per level.
The choice of \(A\) and \(hs\ge A\ell\) leave a summable bound even after multiplication by \((nV)^h\).
The product area bound divided by \(\pi^h n^{-h/2}\) vanishes uniformly.
The incidence argument uses a fixed positive fraction of failed pairs, avoiding any requirement of simultaneous failure at all levels.

### Spectral conclusion and examples

The fixed-width comparison uses the original marginal laws, whose physical variances add by perpendicularity and whose tails satisfy (L-off) by the finite component bound.
For zero diagonals the prescription covers the disks of radius \(n^{-1/200}\).
For the signed diagonal case its cost is eventually below \(\exp(\gamma n/200)\) for every fixed \(\gamma>0\), and the [two ordered changes](../../claims/Yin_C_F0681_v1.md#prediction) only need the listed linked targets and both leaf equations at the actual alternatives.
Both comparisons retain the actual border, transpose and determinant on singular samples.
No spectral stability under low rank changes is used.
The comparison gives local area convergence up to an additive scalar with the output factor \(m\) before dividing by \(mn\).
Centering removes the scalar, and uniform local bounds on the centered logarithmic kernel in every finite exponent give the stated norm convergence and moments.
The Laplacian gives the probability limit with its full mass, and bounded convergence gives the mean assertion.
All probability estimates allow the original cross-size coupling.

For the diagonal moment example the two failure probabilities are \(O(e^{-2\ell^{C_1}})\) and \(O(1/(n\ell^{2C_0-1}))\), summable for \(C_1\ge1,\ C_0>1\).
In (7) the residual vanishes off \(E\) and has norm at most twice the threshold on \(E\), with exactly the displayed unconditional covariance.
In (8) the Bernoulli parameter is eventually below \(1/2\), and the raw summand has modulus at most \(\eta\sqrt n e^{-s/2}\) and variance \(\eta^2\).
The remaining tail is controlled by the background at half the original threshold.
Finally \((v+a_n)\ell/s^2=(\log\ell+\ell^\beta)\ell^{1-2\alpha}\to0\), including the variance loss.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0739_v1.md#statement) | Complete hypotheses, singular evaluation and all conclusions. |
| [Finding](#finding) | [Diagonals](../../claims/Yin_C_F0739_v1.md#diagonal) | Exceptional sites, two size tests and moment example. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0739_v1.md#argument) | Full proof including the scalar tests and the continuations below. |
| [Finding](#finding) | [Conditional sampling](../../claims/Yin_C_F0739_v1.md#table) | Both row tests, nets and occupancy. |
| [Finding](#finding) | [Correction](../../claims/Yin_C_F0739_v1.md#count) | Offset variables, rank, evaluation and probability. |
| [Finding](#finding) | [Conclusion](../../claims/Yin_C_F0739_v1.md#limit) | Both spectral comparisons and examples (7) and (8). |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Realization and normalization only. |
| [Finding](#finding) | [Fixed components](../../claims/Yin_C_F0737_v1.md#statement) | Physical weights, phases and free input. |
| [Finding](#finding) | [Pair records](../../claims/Yin_C_F0738_v1.md#statement) | Residual hypotheses and rates. |
| [Finding](#finding) | [Signed arrays](../../claims/Yin_C_F0725_v1.md#statement) | Independent diagonals and (D-trunc). |
| [Finding](#finding) | [Physical comparison](../../claims/Yin_C_F0728_v1.md#argument) | Lifting and original mark experiments. |
| [Finding](#finding) | [Exceptional rows](../../claims/Yin_C_F0725_v1.md#restoration) | Full equations and support. |
| [Finding](#finding) | [Substitutions](../../claims/Yin_C_F0737_v1.md#bounds) | Fixed-order real substitutions and uniformity. |
| [Finding](#finding) | [Clipping](../../claims/Yin_C_F0738_v1.md#loss) | Original nullity and width. |
| [Finding](#finding) | [Level selectors](../../claims/Yin_C_F0737_v1.md#separate) | Tuple area, isolation and word costs. |
| [Finding](#finding) | [Scalar tests](../../claims/Yin_C_F0737_v1.md#scalar) | Source recovery and individual images. |
| [Finding](#finding) | [Original recovery](../../claims/Yin_C_F0738_v1.md#exterior) | Real site matrices, diagonal and Gaussian bounds. |
| [Finding](#finding) | [Prescription](../../claims/Yin_C_F0736_v1.md#statement) | Scalar premises, cost and disk quantifiers. |
| [Finding](#finding) | [Constants](../../claims/Yin_C_F0736_v1.md#choices) | Incidences and order of choices. |
| [Finding](#finding) | [Columns](../../claims/Yin_C_F0736_v1.md#columns) | Quantile, projection, Gram and assignment selection. |
| [Finding](#finding) | [Decomposition](../../claims/Yin_C_F0736_v1.md#table) | Dimensions, characteristic function and nets. |
| [Finding](#finding) | [Equations](../../claims/Yin_C_F0736_v1.md#equations) | All-row rank and restriction. |
| [Finding](#finding) | [Offset count](../../claims/Yin_C_F0725_v1.md#count) | Oriented offsets and old variables. |
| [Finding](#finding) | [Evaluation](../../claims/Yin_C_F0736_v1.md#rank) | Polynomial rank and changed occupancy. |
| [Finding](#finding) | [Probability](../../claims/Yin_C_F0736_v1.md#probability) | Word averaging, assignments and area. |
| [Finding](#finding) | [Zero diagonals](../../claims/Yin_C_F0737_v1.md#limit) | Fixed widths and physical determinant comparison. |
| [Finding](#finding) | [Signed comparison](../../claims/Yin_C_F0725_v1.md#limit) | Actual alternative with exceptional diagonals. |
| [Finding](#finding) | [Ordinary sites](../../claims/Yin_C_F0715_v1.md#levels) | Omissions and Gaussian prefixes. |
