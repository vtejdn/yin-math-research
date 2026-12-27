---
author: Yin
---

# Identity responses for varying channel coefficients with one list of letters

<a id="statement"></a>
## Precision in the coefficients of the prescribed products

In the [singular evaluation problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) use the [bounded products and identity drives](Yin_C_F0695_v1.md#statement) for a single list of letters.
Thus solutions are stacked over \(b\) axes of width \(d\).
Use the stated array hypotheses, arbitrary coupling over the sizes and the common ordinary preparation.
Keep the translation space \(\mathcal E\) in the following form, on \(O=T^c\).
Use the spans of the omitted scalar columns of the letters and their conjugates, together with a space of dimension \(o(n)\) determined independently of the strict upper entries.
Deterministic or independent diagonal multipliers from a fixed finite list on the omitted columns are allowed, as in [the common preparation](Yin_C_F0680_v1.md#statement).
Include also \(\mathbb C^{P_*}\) on \(O\) for any \(P_*\) of size \(o(n)\) allowed by that preparation, with a deterministic sublinear upper bound as for the other dimensions.
Allow the prescribed independent information to include the diagonals.
Use deterministic upper bounds \(o(n)\) on these counts and on \(|T|\), outside the usual summable failures.
In particular the [additional independent Gaussian lists](Yin_C_F0631_v1.md#gaussian) are allowed.
It suffices that the translation spaces be contained in ones of this form used also in the projection and recovery tests.

Use the same complex scalar for the axis parameter in every channel.
At each site \(i\in O\) write \(X_i\) for the map from the \(b\) parameters to \(d\)-square matrices whose value at the \(h\)-th axis is the matrix of the \(d\) solution columns there.
Take the [sparse supports and least stretch](Yin_C_F0695_v1.md#drives) with bounded support size and a fixed polynomial cost.
In particular include the missing sites in the support for the projection bound and disallow that support in the reserved interval.
Impose the simultaneous condition
\[
           \dim\ker N(W)=o(n),\qquad
           N(W)=N_0\otimes I_n+\sum_{j>0}N_j\otimes W_j ,
\]
using a deterministic upper schedule.
The arrays on \(O\) have polynomially bounded norm as in the ordinary construction.
No other restrictions on the channel matrices, idempotent and substitution data are imposed beyond the bounded data of the product estimate.
In particular they may vary with the entries.

Use \(s_0\) arbitrary common homogeneous scalar conditions on the axes, deletion of at most \(m_0\) axes and \(s_1\) additional rows on site \(i\) of the form
\[
                   \sum_{l\in L_i} D_{il}\operatorname{vec}(X_l)y=0,    \tag{1}
\]
where \(\operatorname{vec}(X_l)\) is the map to the \(d^2\) entries and \(L_i\subseteq O\setminus\{i\}\) has fixed bounded size.
As in [the rules for a prescribed change](Yin_C_F0626_v1.md#changes), take a prescribed menu of at most \(e^{C_* n}\) support assignments.
The coefficients in (1) must be old data when the cross columns avoid the chosen supports, or bounded-degree rational expressions in a common fixed number of further parameters with old coefficients.
Denominators in use must be nonzero.
Full independent candidate records on the chosen edges can be old data in this sense.
The old data used to describe the equations and (1) must be jointly independent of the fresh entries in the fixed-set experiment below.
There is no bound on the sizes of the common equations or the entries of \(D_{il}\).

Take \(b\ge d^2+s_0+m_0+s_1\).
For each fixed \(\eta>0\), almost surely eventually, for every admissible choice the following holds off fewer than \(\eta n\) ordinary sites.
Every matrix in the list \(\mathcal F\) of [products through \(e\)](Yin_C_F0695_v1.md#lists) is \(X_i y\) with all imposed conditions and
\[
                            \|y\|\le e^{128(\log n)^3} .              \tag{2}
\]
In particular a bounded sum of bounded expressions in \(\mathscr R e\mathscr T\) has cost \(e^{129(\log n)^3}\).
Exceptions can depend on the data, the common conditions and the support assignment.
At each remaining site one may use different allowed deletions for different targets.
The assertion uses the coefficient bound of the list expansion.
It gives no bound in terms of just the numerical norm of an arbitrary element of the evaluated span.

We also have the [averaged version for two-leaf exchanges](#reverse) with the same precision.
It is an estimate on the actual member under the original array law.

<a id="argument"></a>
<a id="correction"></a>
## Correcting one listed matrix without a lower bound for its norm

We adapt the one-list interpolation proof on the [larger space of actions](Yin_C_F0643_v1.md#prescription).
In the present problem the list of prescribed matrices can lose rank and the original tuple is not fixed.
We give details of both changes.

Write \(q=d^2,\ D=bq,\ h=(\log n)^3\).
Vectorize each axis and stack the \(b\) vectors as a column \(x_i\) of length \(D\).
Write \(\mathbb A_j\) for the repeated left action of \(N_j\) on this space.
Let \(\mathcal U_0\) be the fixed-length list of all \(\mathbb A_j\)-images of individual listed targets in individual axes, including \(j=0\).
The estimate after (8) of the product argument gives, for some fixed \(\beta>0\), simultaneously for every scalar row \(\lambda\),
\[
 \#\left\{l\in O:
       \max_{j>0}|\lambda\mathbb A_j x_l|
                  \ge e^{-2h}\max_{u\in\mathcal U_0}|\lambda u|\right\}
                                      \ge 2\beta n .                  \tag{3}
\]
Use that argument on any fixed positive observation fraction less than \(1/2\).
In particular the drift in this list costs a bounded linear combination of the noise images, uniformly at a rank change.

If a nonzero listed target \(v_i\) at \(i\) fails (2), there is a row \(\rho_i\) with
\[
       \rho_i v_i=1,\qquad
       \|\rho_i\operatorname{vec}(X_i)-t_i C_0-t'_i Y_i\|< e^{-128h} . \tag{4}
\]
Here \(C_0\) consists of the common rows and the rows for one choice of deletions, and \(Y_i\) is the extra matrix in (1).
If the deletions vary with the failing sites, either keep a positive fraction having the same choice among the boundedly many possibilities, or include their coordinate rows separately among the \(m_0\) rows at each site.
For the first option the loss is fixed before the interpolation degree.
To verify (4), if \(|\rho v_i|\le e^{128h}\|\rho\operatorname{vec}(X_i)|_{\ker C_0\cap\ker Y_i}\|\) for all rows, evaluation on \(v_i\) defines a functional of norm at most \(e^{128h}\) on the restricted rows.
Extend to the whole dual of the allowed direction space and use finite-dimensional duality.
Its representing vector solves the problem.
Otherwise normalize the violating row by its value on \(v_i\) and project onto the row space of the constraints.

Change each of the \(b\) columns at \(i\) along \(v_i\) by subtracting the corresponding entry of the row in (4) times \(v_i\).
This gives the exact equation
\[
              \rho_i\operatorname{vec}(X'_i)=t_i C_0+t'_i Y_i         \tag{5}
\]
when the additional supports are unchanged.
Importantly the scalar change itself is less than \(e^{-128h}\) for the **listed** matrix, with no division by its norm.
Choose a basis of the span of the list containing \(v_i\) and extend to an ambient basis by coordinate vectors.
One may use a different such choice at each corrected site.
All choices use a bounded alphabet of indices.
In that basis (5) solves for the \(b\) designated coordinates exactly, introducing only \(q-1+s_0+m_0+s_1\) variables there.
The coefficient of \(\rho_i\) on the first basis vector \(v_i\) is one.
Arbitrarily small nonzero determinants of the selected bases do not affect the scalar errors in (4).

<a id="rectangle"></a>
## The independent rectangle and the exact complementary equations

If the conclusion fails at \(\eta n\) or more sites, select \(\lfloor\tau n\rfloor\) of them, forming \(S_1\) off the sparse supports and disjoint from all their own \(L_i\).
This is possible for a small fixed \(\tau>0\) by the graph selection for (1), since every induced graph has average degree at most twice the support bound.
Choose \(\tau\) so the union of the selected sites with their lists costs less than \(\beta n/2\), before choosing any polynomial interpolation degree.
On \(S_1\) make the changes (4) simultaneously, leaving every site used in the extra rows unchanged.

Use [the selection of cross columns (15)–(17)](Yin_C_F0626_v1.md#rectangle) with (3), on the unmodified columns outside these sites and lists, avoiding the sparse sources.
Thus for any sufficiently small fixed \(\lambda_0>0\) there is a cross set \(J_1\subset O\) of size at most \(\lambda_0 n\) such that
\[
           \mathcal B_1=\operatorname{span}
                    \{\mathbb A_j x_l:j>0,\ l\in J_1\}
                  \supseteq\operatorname{span}\mathcal U_0 .
\]
Here \(\mathcal B_1\) denotes a vector space, unrelated to the product lists.
Indeed sample a small fraction of the allowed columns using the polynomial bound on patterns of (3) and remove sparse linear functionals by successive drops in the dimension of the span.
For a coordinate projection \(\pi\) isomorphic on \(\mathcal B_1\) onto \(r\) coordinates, the lists
\[
           a_{jl}=\pi\mathbb A_j x_l,\qquad \mathcal U=\pi\mathcal U_0
\]
satisfy both [fresh row conditions of (9)](Yin_C_F0626_v1.md#fresh) at a fixed positive fraction and threshold \(e^{-2h}/2\).
A failing target must be nonzero.
Some coefficient image of it is nonzero by the invertible substitution, so \(1\le r\le D\).

Take \(I_0=O\setminus J_1\).
In the fixed-set experiment expose the independent auxiliary data and all entries outside the rectangle of unordered pairs between \(I_0\) and \(J_1\).
Do not condition on choice of the sets or successful tests.
For the equations on \(I_0\) put \(Z^{\rm old}\) equal to the old right sides minus the contribution from columns on \(I_0\).
The old right sides are arbitrary supported vectors on the bounded supports and arbitrary combinations of the exposed omitted columns and the independent space in each channel.
Include arbitrary values on the extra coordinate set \(P_*\), fixing that set in this experiment and taking the union over all its possible supports.
This costs \(e^{o(n)}\) choices by the deterministic size bound and does not condition the rectangle on any endpoint test.
Together these terms use \(o(n)\) scalar parameters.
The true rows satisfy
\[
              \sum_{j>0,l\in J_1} W_{j,il}\mathbb A_j x_l
                       = Z_i^{\rm old}\qquad (i\in I_0).
\]
The fresh entries in different rows are independent, with their prescribed orientation.

Let \(N'\) have full row rank with kernel \(\mathcal B_1\).
The complementary equations \(N' Z_i^{\rm old}=0\) are exact after the changes, since every coefficient image of each change is still in the span, including its drift.
In the projected equations the error at each row is a combination of the entries of \(\mathcal U\) with coefficients at most \(e^{-64h}\).
Indeed each corrected axis contributes the scalar in (4) multiplied only by a letter entry or a drift weight, summed over at most \(n\) sites with polynomially bounded letters.
All channel coefficients of each such term are already in the list \(\mathcal U\).
This uses neither an inverse to the target basis nor an inverse to \(\pi\).

<a id="count"></a>
## Number of parameters and interpolation precision

For any small fixed \(\delta_1>0\), the rank of the complementary system in the old input variables is at least
\[
       k_0=\max(0,\lfloor(D-r)|I_0|-D(|T|+|J_1|)-\delta_1 n\rfloor)
\]
for large \(n\), by the nullity schedule on the full repeated tuple.
Indeed deleting the input columns outside \(I_0\) costs at most \(D(|T|+|J_1|)\) in codimension, and the output map restricting to \(I_0\) and applying \(N'\) is onto.
This is the [old variable calculation](Yin_C_F0626_v1.md#variables).
It only uses the rank inequality as a condition on the witness, without a new probability estimate on nullity after exposing the exterior.

Use the chosen target and ambient bases at every corrected site, and ordinary coordinates elsewhere.
All target coordinates are absent from the complementary equations.
Eliminate \(k_0\) other scalar variables using an invertible submatrix and then impose (5).
The maps \(X_l\) entering the extra rows may depend on the previously eliminated variables but are independent of the designated coordinates before (5), since their sites are uncorrected and all eliminated variables are independent of these coordinates.
Consequently the remaining old parameters, other than a fixed number, occur with bounded degree independent of the interpolation degree.
Their count is at most
\[
   D|I_0|-k_0-(b-q+1-s_0-m_0-s_1)|S_1|+o(n)
                     \le r|I_0|-\tfrac34\tau n .                     \tag{6}
\]
Choose \(\delta_1,\lambda_0\) small enough relative to \(\tau,D\).
The last gap uses \(b-q+1-s_0-m_0-s_1\ge1\).

For this count allow **every entry** of the coefficient matrices, the finite vector lists of targets, substituted maps, the chosen ambient bases from the finite menu and \(N'\) as common scalar parameters.
They do not require a separate parameter per site.
For the extra rows all shared parameters in their formulas are allowed as well.
After clearing the elimination determinant and denominators of the extra coefficients the common denominator has degree \(O(n)\) in these fixed parameters.
For the additional rows with separate old denominators take their product over the selected sites.
The choice of indices of a basis at each site and of the pivots has at most fixed exponential cost.
No complex conjugation of the remaining old input variables is needed.
In particular the count does not use a bounded condition number for a specialized basis, a field degree bound on the varying tuple, or a discretization of those entries.

<a id="interpolation"></a>
## Interpolation with variable lists

Use the [precision with logarithmic exponents](Yin_C_F0626_v1.md#precision) and the [weighted interpolation polynomials (12)](Yin_C_F0626_v1.md#weights), with \(8h\) in place of \(\kappa n\).
The threshold for perturbing a node then allows coefficients through \(e^{-32h}\), so the errors just obtained suffice.
The [uniform table test](Yin_C_F0626_v1.md#adaptive) permits both lists \(a_{jl},\mathcal U\) to be parameters subject to the two fresh conditions.
It uses only a fixed length for \(\mathcal U\), so keeping every image even when it is zero or an exact linear combination of others is allowed.

For clarity fix any desired exponent \(A_*>0\) in the upper bound \(e^{-A_* n}\) for the conditional probability of a witness in the relaxed experiment, before taking the union over site and menu choices.
The conditions used in this experiment are the two fresh counts, the exact complementary equations with their lower rank, the corrected identities and the indicated scalar errors.
As in [the interpolation rank comparison](Yin_C_F0626_v1.md#rank), if this bound fails, draw \(M=\binom{L+r}{r}\) independent copies per fresh row, for sufficiently large fixed \(L\).
The expected number of successful words is at least \(M^{|I_0|} e^{-A_* n}\).
Apply the uniform table test at exponent \(A_*+2\), with a small fixed fraction \(\delta>0\) for the bad rows.
The exceptional tables cost less than half that lower bound even counting every word on them.
Fixing a table and the discrete choices in (6), fixing a common good set of rows and selecting words separated by at least \(\delta n\) there gives at least
\[
                        \exp((|I_0|-3\delta n)\log M-C_1 n)
\]
words.
The constant \(C_1\) is independent of \(L\) since all discrete basis and pivot choices and row subsets have fixed exponential cost.
This includes the deterministic \(o(n)\) exceptional rows of the concentration test.

Use the product of the interpolation polynomials on the common good rows for each retained word, with the old projected values after substitution as evaluation points.
The lists used for interpolation and their conjugates are free parameters in this polynomial count.
On the witness belonging to a word, each column of the evaluation matrix uses that witness's lists.
The diagonal is nonzero and the normalized off-diagonal entries are bounded by \(e^{-32\delta n h}\) by separation and the weighted estimates.
The matrix has full rank since \(M\) is fixed.
Clearing denominators uses the same factor on each row.
There are no conjugates of the evaluation variables, by the use of the complex square in (12).

For the upper rank bound the first group of variables in (6) has degree at most \(C_2 L n\) with \(C_2\) independent of \(L\).
In the cross lists and their conjugates there are at most \(C_3\lambda_0 n+O(1)\) variables of degree at most \(C_L n\), with the target images contributing only a fixed number.
Take \(\lambda_0\) small after \(L\) to make their logarithmic monomial cost less than \(n\).
The fixed number of remaining variables with degree \(O_L(n^2)\) after clearing denominators costs \(O_L(\log n)\).
Thus (6) and the binomial count give a logarithmic rank at most
\[
                 (r|I_0|-\tfrac34\tau n)\log L+C_4 n+O_L(\log n)
\]
with \(C_4\) independent of \(L\).
Choose \(3\delta D<\tau/4\) before \(L\), then take \(L\) sufficiently large, and finally choose \(\lambda_0\) small enough for all the tests.
The two bounds contradict one another since \(\log M\ge r\log L-\log(r!)\).
Taking the count fraction for the selected cross set sufficiently small only affects how large \(n\) must be.
This proves the conditional bound for the relaxed witnesses, hence (2) by the exponential union, summability and the simultaneous input tests.
The last assertion on bounded expressions follows by the uniform expansions in \(\mathcal F\) and linearity on each allowed subspace.

<a id="reverse"></a>
## Two-leaf choices at the actual member

Use [the secondary exchange distribution and disjoint cuts](Yin_C_F0664_v1.md#exchange) with mark probability \(b_n/n,\ b_n\to\infty,\ b_n\le\log n\).
Include just the rows specified there, having at least \(n/20\) eligible positions and degree between \(b_n/50\) and \(2b_n\).
Test the two additional leaf blocks as in [equations (3) and (4)](Yin_C_F0664_v1.md#axes), or (1) with these same two leaves and the coefficients from the two exchange records and the channel maps.
Assume the same independence of the full entry and candidate data from edge to edge, with the cross columns avoiding the chosen leaves.
The solution lists and common rows are chosen on this member before choosing the secondary row and its exchange.
In particular the axes can be grouped marks from the disjoint primary cut.
Assume the supports and projection conditions above.
Weight each row by \(1/n\), and within each row take the fraction of these exchanges at which the prescription fails, allowing the deletions to vary with the exchange.
Almost surely eventually this average tends to zero uniformly in the admissible data, including the bounded product lists.
This is not a union over all possible assignments chosen from the responses.

Indeed on average failure above \(\epsilon>0\), independent sampling of one exchange at each row given the data detects at least \(\epsilon n/2\) failing rows with probability at least \(\epsilon/2\), up to a vanishing change of constants if trivial exchanges of mass \(O(1/n)\) are removed.
Use a fixed sufficiently small fraction \(\tau\) of these rows, passing to common deletion indices if needed.
Avoid all their leaves in selecting the cross columns and include their exposed records as old data.
For each fixed assignment the weight costs at most \(C/(n b_n)\) per row times the indicator of its required present mark, with the other degree and eligibility conditions dropped.
On the fixed records the preceding conditional estimate applies because the fresh entries have not been conditioned on any success, selection or degree event.
The marks whose presence is required use distinct old edges.
Averaging these indicators and summing the ordered choices per row cost at most
\[
                        n^2\,\frac{C}{n b_n}\,\frac{b_n}{n}=C .
\]
This bound and the set counts are absorbed in the arbitrarily large conditional exponent before choosing \(L\).
Borel–Cantelli at countably many tolerances proves the assertion.
The same reasoning applies to a fixed number of lists by a union.
On integrating over any level disk with its normalized area and allowing the common equations to depend on the level, the average of exchanges failing on more than a fixed positive relative area still tends to zero by the uniform bound and Markov's inequality.
Only levels where the stated tests and solution lists apply are counted, using measurable data for this last version.

## Current assessment

[Selected decision](#decision-varying-responses-reviewed)

## Assessment history

### Decision varying-responses-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T05:54 |
| status | open |
| reason | The proposed correction follows one listed target at a time in the actual coefficients, keeping variable channels as common parameters. The uniform interpolation and reverse average await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Identity responses](#statement) | All prescribed products, precision in their list coefficients, arbitrary varying tuples with the specified source and rank conditions. |
| argument | [Proof](#argument) | Whole argument through conditional interpolation and reverse averaging. |
| support | [Correction](#correction) | Exact scalar correction along each listed target without inverting a degenerating basis. |
| support | [Parameter count](#count) | Old elimination, variable tuples and extra constraints. |
| support | [Exchange test](#reverse) | Unconditional average over two changed leaves in the prescribed distribution. |
| support | [singular evaluation problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use for the Moore–Penrose comparison on all samples. |
| dependency | [bounded products and identity drives](Yin_C_F0695_v1.md#statement) | Channel data, idempotent and uniform observation estimate. |
| dependency | [the common preparation](Yin_C_F0680_v1.md#statement) | Site preparation and site-space conventions. |
| dependency | [additional independent Gaussian lists](Yin_C_F0631_v1.md#gaussian) | Independent supplementary columns and the projection test. |
| dependency | [sparse supports and least stretch](Yin_C_F0695_v1.md#drives) | Identity sources and directional estimate on the same lists. |
| dependency | [the rules for a prescribed change](Yin_C_F0626_v1.md#changes) | Extra vanishing rows, old coefficients and bounded support assignments. |
| dependency | [products through \(e\)](Yin_C_F0695_v1.md#lists) | Uniform generation and bounded expressions through the idempotent. |
| dependency | [larger space of actions](Yin_C_F0643_v1.md#prescription) | One-list interpolation for fixed data, extended here. |
| dependency | [the selection of cross columns (15)–(17)](Yin_C_F0626_v1.md#rectangle) | Simultaneous selection by row patterns and deletion of sparse functionals. |
| dependency | [fresh row conditions of (9)](Yin_C_F0626_v1.md#fresh) | Small ball tests without a lower bound for each nonzero coefficient. |
| dependency | [old variable calculation](Yin_C_F0626_v1.md#variables) | Use of the nullity bound, parameter elimination and polynomial degrees. |
| dependency | [precision with logarithmic exponents](Yin_C_F0626_v1.md#precision) | Fixed powers of the logarithm in the accuracy thresholds. |
| dependency | [weighted interpolation polynomials (12)](Yin_C_F0626_v1.md#weights) | Cardinal polynomials and complex squares. |
| dependency | [uniform table test](Yin_C_F0626_v1.md#adaptive) | Simultaneous concentration over cross lists as free parameters. |
| dependency | [the interpolation rank comparison](Yin_C_F0626_v1.md#rank) | Conditional degree count and order of all tolerances. |
| dependency | [the secondary exchange distribution and disjoint cuts](Yin_C_F0664_v1.md#exchange) | Actual member, distribution, two old edges and selection by averaging. |
| dependency | [equations (3) and (4)](Yin_C_F0664_v1.md#axes) | Form of the two extra rows in the signed case. |

### Decision varying-responses-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T06:01 |
| status | proved |
| reason | The independent review verifies the correction and degree count in the listed directions themselves, and the conditional interpolation before averaging the prescribed reverse exchanges. No lower bound is required on a changing basis determinant. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Identity responses](#statement) | All prescribed products, precision in their list coefficients, arbitrary varying tuples with the specified source and rank conditions. |
| argument | [Proof](#argument) | Whole argument through conditional interpolation and reverse averaging. |
| support | [Correction](#correction) | Exact scalar correction along each listed target without inverting a degenerating basis. |
| support | [Parameter count](#count) | Old elimination, variable tuples and extra constraints. |
| support | [Exchange test](#reverse) | Unconditional average over two changed leaves in the prescribed distribution. |
| support | [singular evaluation problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use for the Moore–Penrose comparison on all samples. |
| dependency | [bounded products and identity drives](Yin_C_F0695_v1.md#statement) | Channel data, idempotent and uniform observation estimate. |
| dependency | [the common preparation](Yin_C_F0680_v1.md#statement) | Site preparation and site-space conventions. |
| dependency | [additional independent Gaussian lists](Yin_C_F0631_v1.md#gaussian) | Independent supplementary columns and the projection test. |
| dependency | [sparse supports and least stretch](Yin_C_F0695_v1.md#drives) | Identity sources and directional estimate on the same lists. |
| dependency | [the rules for a prescribed change](Yin_C_F0626_v1.md#changes) | Extra vanishing rows, old coefficients and bounded support assignments. |
| dependency | [products through \(e\)](Yin_C_F0695_v1.md#lists) | Uniform generation and bounded expressions through the idempotent. |
| dependency | [larger space of actions](Yin_C_F0643_v1.md#prescription) | One-list interpolation for fixed data, extended here. |
| dependency | [the selection of cross columns (15)–(17)](Yin_C_F0626_v1.md#rectangle) | Simultaneous selection by row patterns and deletion of sparse functionals. |
| dependency | [fresh row conditions of (9)](Yin_C_F0626_v1.md#fresh) | Small ball tests without a lower bound for each nonzero coefficient. |
| dependency | [old variable calculation](Yin_C_F0626_v1.md#variables) | Use of the nullity bound, parameter elimination and polynomial degrees. |
| dependency | [precision with logarithmic exponents](Yin_C_F0626_v1.md#precision) | Fixed powers of the logarithm in the accuracy thresholds. |
| dependency | [weighted interpolation polynomials (12)](Yin_C_F0626_v1.md#weights) | Cardinal polynomials and complex squares. |
| dependency | [uniform table test](Yin_C_F0626_v1.md#adaptive) | Simultaneous concentration over cross lists as free parameters. |
| dependency | [the interpolation rank comparison](Yin_C_F0626_v1.md#rank) | Conditional degree count and order of all tolerances. |
| dependency | [the secondary exchange distribution and disjoint cuts](Yin_C_F0664_v1.md#exchange) | Actual member, distribution, two old edges and selection by averaging. |
| dependency | [equations (3) and (4)](Yin_C_F0664_v1.md#axes) | Form of the two extra rows in the signed case. |
| review | [Independent review](../audits/reviews/Yin_R_F0700_v1.md#finding) | Independent review of identity responses with variable product lists and the reverse average. |
