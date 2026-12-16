---
author: Yin
---

# Full recovery from the second singular index for a rank-one coefficient

<a id="statement"></a>
## Two-sided projections without a gap hypothesis

Use [the ordinary sites and strict tuple](Yin_C_F0502_v1.md#statement) of order \(q\) under (L-off) and (D-trunc).
Assume \(A_d=e_1e_1^{\mathsf T}\) for one color \(d\).
A rank-one coefficient can be put in this form by invertible left and right operations over the field, preserving strict expansion.
The following assertions use the normalized tuple.

Allow the [auxiliary change](Yin_C_F0509_v1.md#ordinary) to the principal block by any deterministic scalar \(\delta_n\), including zero, and put
\[
      H=M_{T,T}+\delta_n I,\qquad
      L=M_{O,O}-M_{O,T}H^{-1}M_{T,O},\quad N=q|O|.
\]
Use the empty determinant and correction conventions.
Work on sizes with \(H,L\) invertible over the field, omitting singular evaluations.
Set
\[
    b=\log n,\quad h=\lceil400q^2 b\rceil,\quad
     \ell_j=\log^-s_j(L),\quad a_j=e^{\ell_j},\quad
                          s_1\le\cdots\le s_N .
\]
Let \(y_j,\widetilde y_j\) be right singular bases of \(L,L^{\mathsf T}\) paired so that
\[
                        L^{-1}=\sum_{j=1}^N s_j^{-1}y_j\widetilde y_j^{\mathsf T} .
\]

Off a fixed finite set of base points, take any compact region of regular evaluations on all sheets.
For any fixed \(\epsilon>0\), almost surely eventually there are level-independent spaces \(V,\widetilde V\) in the ordinary coordinates of dimension at most \(\epsilon n\) each, with the following properties outside a base area \(o(1)\) on this region.
Write \(P=1-\pi_V,\ \widetilde P=1-\pi_{\widetilde V}\).

1. For \(2\le j\le h,\ \ell_j\ge n/b^3\), there is a space of **dimension \(j\)** on which every unit vector \(v\) has
\[
                       \|Lv\|,\ \|Pv\|\le e^{-\ell_j+n/b^4}.           \tag{1}
\]
   The same conclusion holds for \(L^{\mathsf T},\widetilde P\).
2. For any such paired bases, for every \(2\le j\le h\),
\[
       a_j \|P|_{\operatorname{span}(y_1,\ldots,y_j)}\|,
       \quad a_j \|\widetilde P|_{\operatorname{span}(\widetilde y_1,\ldots,\widetilde y_j)}\|
                                                       \le e^{n/b^2}.  \tag{2}
\]
   In particular
\[
       \log^+\|P L^{-1}\widetilde P^{\mathsf T}\|
                    \le (\ell_1-2\ell_2)^+ + 3 n/b^2 .                \tag{3}
\]
   All three assertions also hold for a single fixed regular point, with spaces allowed to depend on that point, on sizes where the inverses exist there.

This strengthens the [dimension \(j-1\) bound](Yin_C_F0504_v1.md#statement) at rank one for [the almost-sure problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).
It allows atomic input laws and leaves an isolated first loss.

<a id="heights"></a>
## A common grid for all the losses

Use the [ordered comparisons and column recovery](Yin_C_F0523_v1.md#selection) with \(s=1/2,\ B=20\) and the scalar channel of \(A_d\).
Use the finite exclusions for its [ordinary tests](Yin_C_F0523_v1.md#statement) and for visibility at fraction \(1/100\), and for the ordinary tail.
The correction through \(H\) has both stipulated ranges since the arrays are Hermitian, and is determined by the level, diagonals and edges touching \(A\cup T\).
Use zero correction at singular evaluations for applying the ordinary estimates.
Apply them also to the transposed tuple and inputs.
Use finitely many regular chart disks covering the region, working in one at a time with a fixed larger regular disk available.

Use the [bordered minor construction](Yin_C_F0504_v1.md#heights) with the following radii.
Take grid disks \(D\) of radius \(n^{-1/200}\), with step a quarter of that radius, meeting the fixed disk.
There are \(O(n^{1/100})\) with bounded overlap.
Set
\[
 \begin{split}
    &\gamma=1/2500,\quad D_1=n^\gamma D,\quad D^+=n^\gamma D_1,\quad
                     g=n/b^6,\quad w=n^{1-1/1000},\\
    &F_j=\log\max_{|I|=|J|=N-j}|(\det H)\det L_{I,J}|,\qquad
             v_j=\sup_{D^+} F_j\qquad (0\le j\le h).
 \end{split}
\]
Every minor product is a polynomial expression of degree \(O(n)\) in fixed generators, using the changed principal block in the bordered determinant.
The sets select individual coordinates.
Here \(N>h\) eventually by the site estimates.

Call a point of \(D\) good when the inverses exist and \(0\le v_j-F_j\le w\) for every indicated index.
Except on disks of total area \(o(1)\), the good points have relative area at least \(1-b^{-60}\).
Indeed the [integrated oscillation estimate (4)](Yin_C_F0500_v1.md#oscillation) for the maximum norm of the minor vector applies at radius \(O(n^{-1/200+2\gamma})\) on a fixed larger chart disk.
The area cost for one index at threshold \(w\) is \(O(n^{1/1000-1/400+\gamma})\), which remains \(o(1)\) after multiplication by \(O(b^{61})\).
Use the union bound, bounded overlap and Markov.
At a good point,
\[
                   |\ell_j-(v_j-v_{j-1})^+|\le 3w .                    \tag{4}
\]
In fact the comparison before taking positive parts holds with \(-\log s_j\), since the exterior norm is between the largest minor and \(\binom Nj\) times that minor, and consecutive norms give the singular value ratio with the factor \(|\det H|\) canceled.

<a id="columns"></a>
## The same direction for every change at a center

For fixed \(D\) and \(2\le j\le h\) require \(t=v_j-v_{j-1}\ge n/(2b^3)\).
Take a minor in \(F_j\) attaining at least \(e^{v_j-2w}\) in modulus after multiplication by \(\det H\) at some \(z_*\in D\) with the inverses defined.
Use the first admissible choice from a fixed dense countable list, with strict lower inequality, possible if the disk has a good point.
Use its scaled value function \(p\) with scale \(e^{-v_j}\det H\), and the [pivot columns](Yin_C_F0435_v1.md#pivot) \(Z,\widetilde Z\) in the two orientations at this scale.
The nonpivot rows form \(p I_j\), and the pivot rows are the negative scaled pivot adjugate applied to the nonpivot columns on pivot rows.
Thus the entries and residuals are zero or signed scaled minors at orders \(N-j,N-j+1\), respectively.
Consequently on \(D^+\)
\[
        \|Z\|,\|\widetilde Z\|\le e^w,\qquad
               \|LZ\|,\|L^{\mathsf T}\widetilde Z\|\le e^{-t+w},\qquad
                     |p|\le1 .                                         \tag{5}
\]
Use the extended entries of the residuals at isolated singularities.
On \(D\) one has \(|p|\ge e^{-g/4}\) except on relative area \(O(w/g)\), by submean for \(\log|p|\) on the disk centered at \(z_*\) of triple the radius of \(D\).

Let \(W\) be the first column of \(\widetilde Z\).
Use the event requiring field invertibility, the score threshold, an admissible choice, the ordinary tests, and
\[
                            \sup_D |W_{i1}|\ge e^{-3w}                 \tag{6}
\]
outside at most \(n/100\) ordinary sites.
Indeed \(W(z_*)\) has norm at least \(e^{-2w}\), with residual after normalization at most \(e^{-b^4}\), so eventual visibility gives (6) on the sizes and disks under consideration.
The event can use the data of the individual member in every test.

Take independent marks in color \(d\) alone.
Reveal the other colors, candidates and diagonals, then marks meeting \(A\), then those meeting \(T\), then the rest outside \(V_0\) of the ordinary tests, so \(H\) and both blocks through \(T\) are fixed on the remaining product space.
Use the eligible cut and size tests for the ordered comparisons.
At center \(i\) use score \(t\) and the binary label recording (6), permitting ordered comparisons with equal labels.
At least \(n/2\) centers meet (6) when \(|V_0|\ge0.9n\).
Obtain the alternatives for these centers.

Take any two columns of \(Z\), written as the matrix \(Z'\).
Use \(Y_i=(Z'_{i1,1},Z'_{i1,2})^{\mathsf T}\), \(a_i=(-Y_{i,2},Y_{i,1})^{\mathsf T}\).
For an alternative indexed by \(*\), all its own bounds (5) hold at \(t_*\ge t\).
The changes in the ordinary matrix are just the increments \(\Delta_{il}\) in the center row and their reflections in the center column, all in the first channel.
The latter vanish on \(Z'a_i\).
Thus
\[
 \left|W_{*,i1}\sum_l\Delta_{il}(Y_i\wedge Y_l)\right|
       =|W_*^{\mathsf T}(L_*-L)Z'a_i|
                                     \le e^{-t+4w}                     \tag{7}
\]
on \(D^+\) by (5) applied to \(L_*^{\mathsf T}W_*\) and \(LZ'\).
These are bounds on holomorphic functions by extension.

Write \(R\) for the radius of \(D_1\).
For \(f=W_{*,i1}\) the nonnegative deficit \(w-\log|f|\) has integral \(O(w R^2)\) on \(2D_1\), using submean on the disk of radius \(4R\) at a point of \(D\) achieving \(|f|\ge e^{-4w}\) by (6).
That disk lies in \(D^+\) for large \(n\).
Apply submean to the log modulus of the sum in (7) on a disk of radius \(R\) about any point of \(D_1\).
Using (7) and this deficit estimate bounds its modulus throughout \(D_1\) by \(e^{-t+O(w)}\), including when it vanishes identically.

Subtract the two alternative bounds and divide by the distinguished weight in (3) of the ordered comparisons, of reciprocal modulus at most \(3n\).
This proves the [wedge hypothesis (4)](Yin_C_F0523_v1.md#recovery) for \(\sigma=t-g\) for all the supplied differences.
It holds for every pair of columns with the same alternatives.
By (5) and the nonpivot rows both columns meet the remaining hypotheses wherever \(|p|\ge e^{-g/4}\) and the inverses exist.
Each pair is recovered at distance at most \(e^{-t+13g}\) with the common coordinate axes and an additional space of dimension at most \(n^{3/20}\) outside the indicated relative area \(O(n^{-\rho}+w/g)\).

<a id="transfer"></a>
## From the conditional tests to common projections

Use a Borel version of this recovery conclusion at distance \(e^{-t+14g}\), restricting each additional space to spans of rational complex columns of the same dimension bound.
This costs only the displayed slack by approximation in projection norm, since the columns are bounded on the disk.
The event and this implication are Borel by the ordinary tests, countable pivot choices, continuous extended minor suprema and area integration.
They concern the original data alone.
On the conditional space the changes retain the other colors and ordered mark weights and all these tests have the required meaning.
The conditional failure bound \(n^{-20}\) sums over disks, indices and sizes, also in the opposite orientation by transposing all inputs and coefficients.
The eligible and site size failures are summable by their given bounds.
The representation preserves the single-size law, so the implication holds eventually almost surely under the given coupling.
The ordinary tests themselves hold eventually almost surely, independently of their role in the implication.

Sum the spaces over all pairs, indices and disks and all charts, paying for each chart's common coordinate axes just once.
Use a sufficiently small site tolerance in each orientation and chart that their cost, including the \(q\) channels, is at most \(\epsilon n/2\).
The added cost is \(O(n^{1/100} h^3 n^{3/20})=o(n)\).
Intersect the conclusions on each disk, losing relative area \(O(h^3(n^{-\rho}+w/g))=o(1)\), and restrict also to the good points there.
For a tested \(j\) in (1), (4) gives the score threshold.
Since \(j\ge2\), all columns of \(Z\) have projected norm at most \(e^{-t+14g}\).
Every unit vector of their span requires coefficient norm at most \(e^{g/4}\) by the nonpivot rows.
Use (4) and (5) to get (1) on this \(j\)-dimensional span.
Bounded overlap gives the area assertion.

For a fixed regular point take all suprema and pivot choices at that point with the same slack \(w\).
The argument through (7) is unchanged and division there uses (6) directly.
Use point recovery and the ordinary tail at that point, with no grid or area loss.

<a id="projection"></a>
## Controlling the singular subspaces

Use the ordinary tail, so \(a_{h+1}\le e^{O(b^2)}\) outside a further area \(o(1)\), or eventually at the specified point.
Write \(\Pi_j=\pi_{\operatorname{span}(y_1,\ldots,y_j)}\), and \(c_j=a_j\|P\Pi_j\|\).
Put \(E=e^{n/b^4}\).
Work down from \(j=h\) to 2.
When \(\ell_j<n/b^3\), \(c_j\le e^{n/b^3}\).
Otherwise let \(U\) be a \(j\)-dimensional space as in (1).

If \(\Pi_j|_U\) has least singular value below \(1/2\), some unit vector of \(U\) has norm at least \(1/2\) outside \(\Pi_j\), hence \(s_{j+1}\le2E/a_j\).
Thus \(a_j\le2E a_{j+1}\), and \(c_j\le2E c_{j+1}\), using \(a_{h+1}\) as an upper bound for \(c_{h+1}\).
Otherwise lift any unit vector in \(\operatorname{ran}\Pi_j\) to \(u\in U\) of norm at most two with that projection.
Then
\[
 \begin{split}
  \|P\Pi_j u\|&\le \|Pu\|+\|P(1-\Pi_j)L^{-1}\|\|Lu\|,\\
  c_j &\le 2E\left(1+a_{h+1}+\sum_{i=j+1}^h c_i\right) .
 \end{split}
\]
Indeed each inverse term for \(j<i\le h\) contributes at most \(c_i\) to the operator bound, and the remaining inverse tail at most \(a_{h+1}\).
Both cases give
\[
              \log^+ c_j\le n/b^3+O(b^2)+h\log(2E(h+2))
                                                  \le n/b^2
\]
eventually.
Use the same argument for the transpose to get (2).
Thus the leading projected inverse term has norm at most \(a_1 e^{2n/b^2}/a_2^2\), the next \(h-1\) terms each at most \(e^{n/b^2}\), and the remaining sum norm at most \(a_{h+1}\).
This proves (3).

## Current assessment

[Selected decision](#decision-full-reviewed)

## Assessment history

### Decision full-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-16T03:32 |
| status | open |
| reason | Ordered alternatives and analytic division recover every column, including both when there are only two. Descending through the singular subspaces gives the projected norm bound. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [All dimensions](#statement) | Both projections, inverse estimate, area and point versions. |
| argument | [Grid](#heights) | Proof starting from bordered minors, areas and heights. |
| support | [Pair identities](#columns) | Pivots, conditional choices, division and both coordinates. |
| support | [Pathwise bounds](#transfer) | Measurability, summation, dimensions and point case. |
| support | [Descending estimate](#projection) | Singular subspace comparison with or without a gap. |
| dependency | [The ordinary sites and strict tuple](Yin_C_F0502_v1.md#statement) | Sites, residual visibility and tail for the changed Schur complement. |
| support | [Auxiliary change](Yin_C_F0509_v1.md#ordinary) | Principal changes in the application. |
| support | [Dimension \(j-1\) bound](Yin_C_F0504_v1.md#statement) | Earlier dimension bound at rank one. |
| support | [The almost-sure problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Intended application. |
| dependency | [Ordered comparisons and column recovery](Yin_C_F0523_v1.md#selection) | Event selection, weights, order and failure bound. |
| dependency | [Ordinary tests](Yin_C_F0523_v1.md#statement) | Common coordinate axes and Borel array tests. |
| dependency | [Bordered minor construction](Yin_C_F0504_v1.md#heights) | Minors and their singular value interpretation. |
| dependency | [Integrated oscillation estimate (4)](Yin_C_F0500_v1.md#oscillation) | Local upper oscillations. |
| dependency | [Pivot columns](Yin_C_F0435_v1.md#pivot) | Scaled columns and residual identities. |
| dependency | [Wedge hypothesis (4)](Yin_C_F0523_v1.md#recovery) | Two-column estimates and point version. |

### Decision full-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-16T03:37 |
| status | proved |
| reason | The common channel allows both columns of every pair to be recovered with the same coordinate axes. The inspection confirms the analytic division, simultaneous selections and the descending estimate for any choice of paired singular bases. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [All dimensions](#statement) | Both projections, inverse estimate, area and point versions. |
| argument | [Grid](#heights) | Proof starting from bordered minors, areas and heights. |
| support | [Pair identities](#columns) | Pivots, conditional choices, division and both coordinates. |
| support | [Pathwise bounds](#transfer) | Measurability, summation, dimensions and point case. |
| support | [Descending estimate](#projection) | Singular subspace comparison with or without a gap. |
| dependency | [The ordinary sites and strict tuple](Yin_C_F0502_v1.md#statement) | Sites, residual visibility and tail for the changed Schur complement. |
| support | [Auxiliary change](Yin_C_F0509_v1.md#ordinary) | Principal changes in the application. |
| support | [Dimension \(j-1\) bound](Yin_C_F0504_v1.md#statement) | Earlier dimension bound at rank one. |
| support | [The almost-sure problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Intended application. |
| dependency | [Ordered comparisons and column recovery](Yin_C_F0523_v1.md#selection) | Event selection, weights, order and failure bound. |
| dependency | [Ordinary tests](Yin_C_F0523_v1.md#statement) | Common coordinate axes and Borel array tests. |
| dependency | [Bordered minor construction](Yin_C_F0504_v1.md#heights) | Minors and their singular value interpretation. |
| dependency | [Integrated oscillation estimate (4)](Yin_C_F0500_v1.md#oscillation) | Local upper oscillations. |
| dependency | [Pivot columns](Yin_C_F0435_v1.md#pivot) | Scaled columns and residual identities. |
| dependency | [Wedge hypothesis (4)](Yin_C_F0523_v1.md#recovery) | Two-column estimates and point version. |
| review | [Independent review](../audits/reviews/Yin_R_F0528_v1.md#finding) | Both orientations, dimensions, gap-free projection, area and point estimates, including the interfaces with the ordered packets. |
