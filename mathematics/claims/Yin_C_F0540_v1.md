---
author: Yin
---

# Full projection estimates beyond the least noise rank and a shorter Brown criterion

<a id="statement"></a>
## At most the least active rank many logarithms

Use the [strict comparison](Yin_C_F0509_v1.md#statement) for the independent Hermitian arrays under (L-off) and (D-trunc) with any coupling across sizes.
For a noisy strictly expanding block
\[
             M=I_n\otimes A_0+\sum_d W_d\otimes A_d
\]
of order \(q\) in channels, put \(r=\min_{A_d\ne0}\operatorname{rank} A_d\), using ranks over the fixed algebraic extension of \(\mathbb C(z)\), and let \(l(M(s))\) use the normalized free channel trace.
Keep the ordinary sites \(O\), omitted sites \(T\), and \(\mathcal T=(\mathbb C^q)^T\).
The following statements concern the sizes with \(M\) invertible over the field.

Almost surely there are level-independent spaces \(V,W\) on the ordinary sites of dimension sum \(o(n)\) such that **for every** allowed pair of spaces \(X,Y\) containing \(\mathcal T\) as in the strict comparison, with dimension sum and exterior degrees \(o(n)\), if \(X\supseteq V\) or \(Y\supseteq W\), then
\[
   \frac{\log|\det M|+J_r(C)}n-\beta_{X,Y}
                 \longrightarrow q\,l(M(s)),\qquad
          C=\pi_{X^\perp}M^{-1}|_{Y^\perp},\qquad
          J_r(C)=\sum_{j=1}^r\log^+s_j^\downarrow(C).                 \tag{1}
\]
Here the ordering is decreasing, with zero padding, and \(\beta_{X,Y}\) is the same normalized [prescribed minor logarithm](Yin_C_F0508_v1.md#statement).
Convergence is in every finite local \(L^v\), \(1\le v<\infty\), in planar area taking maximum absolute error over the sheets.
The minor term may again be replaced by a level- and sheet-independent real scalar.
One can also take any cutoff between \(r\) and \(o(n)\), with the same spaces.
For the spaces \(V,W\) there is a choice measurable in just the size-\(n\) inputs and deterministic data.

Thus in the [affine Brown criterion](Yin_C_F0510_v1.md#statement) one may replace every \(2r_\alpha-1\) by \(r_\alpha\) using the spaces here.
In particular for the measurable choice \(X_\alpha=\mathcal T_\alpha\oplus V_\alpha,\ Y_\alpha=\mathcal T_\alpha\), the equivalence to summability in (2) there holds with
\[
                     \mathcal R_n=\frac1n\sum_\alpha J_{r_\alpha}(C_\alpha)
\]
on either the nonzero projective event or the exact event.
The deterministic input-noise and Taylor versions there have the same replacement.
This applies to the original laws without a rate of Lindeberg decay.
It leaves open whether the indicated residual oscillations vanish in general in the [almost-sure problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).

<a id="ordinary"></a>
## All columns from the next index on

For the more precise estimate normalize one active coefficient of rank \(r\) by invertible left and right channel operations over the field to
\(A_d=\operatorname{diag}(I_r,0)\), and use the normalized tuple in this section.
Use the [ordinary Schur conventions](Yin_C_F0524_v1.md#statement), including any prescribed deterministic scalar change \(\delta_n\) in the principal block,
\[
   H=M_{T,T}+\delta_n I,\qquad
   L=M_{O,O}-M_{O,T}H^{-1}M_{T,O},\qquad N=q|O|.
\]
Work on sizes with \(H,L\) invertible over the field, including the empty principal block convention.
Write \(b=\log n,\ h=\lceil400 q^2 b\rceil\) and
\[
       s_1\le\cdots\le s_N,\qquad \ell_j=\log^-s_j,\qquad
              a_j=e^{\ell_j},\qquad
                 L^{-1}=\sum_j s_j^{-1}y_j\widetilde y_j^{\mathsf T}
\]
with paired right singular bases of \(L,L^{\mathsf T}\).
Discard null sets of singular evaluations.

Off finitely many base points, on each compact regular region and for every fixed \(\epsilon>0\), almost surely eventually there are ordinary level-independent spaces \(V_0,\widetilde V_0\) of total dimension at most \(\epsilon n\).
Writing \(P=\pi_{V_0^\perp},\ \widetilde P=\pi_{\widetilde V_0^\perp}\), outside a set of base area \(o(1)\) the following hold on every sheet for every \(r+1\le j\le h\).

* If \(\ell_j\ge n/b^3\), there is a \(j\)-dimensional space on which every unit vector \(v\) has
\[
              \|Lv\|,\ \|Pv\|\le e^{-\ell_j+n/b^4}.                     \tag{2}
\]
  The same is true for \(L^{\mathsf T},\widetilde P\).
* For any paired bases as above,
\[
     a_j\|P|_{\operatorname{span}(y_1,\ldots,y_j)}\|,\quad
     a_j\|\widetilde P|_{\operatorname{span}(\widetilde y_1,\ldots,\widetilde y_j)}\|
                                                 \le e^{n/b^2}.        \tag{3}
\]
  Consequently, for \(1\le i\le r\),
\[
     \log^+ s_i^\downarrow(P L^{-1}\widetilde P^{\mathsf T})
                    \le(\ell_i-2\ell_{r+1})^++3n/b^2 .                \tag{4}
\]

The same estimates hold at any one fixed regular point eventually almost surely on sizes with the requisite invertibility at that point, with the spaces allowed to depend on the point.
There one can simply include the first \(h\) singular vectors in each orientation.

<a id="argument"></a>
<a id="columns"></a>
## A left determinant for every allowed alternative

We extend the [rank-one projection argument](Yin_C_F0524_v1.md#columns).
Use the [ordinary sites and tail](Yin_C_F0502_v1.md#statement), [ordinary scalar recovery (2)](Yin_C_F0523_v1.md#statement) for the first channel, and [ordered comparisons](Yin_C_F0523_v1.md#selection) with \(s=1/2,\ B=20\).
Denote the set of available sites of that selection by \(\mathcal V\).
Use the [marked graph observation theorem](Yin_C_F0522_v1.md#statement) with
\[
        d_{\rm obs}=r+1,\qquad A=6,\qquad
        \xi=\lambda=1/100,\qquad \gamma=1/2500.
\]
Use its parameter \(\theta\) from the number \(2\theta n b_n\) of ordered marks in the selection and its menu bound for all the differences there.
This fixes its required fractions \(\kappa,\eta>0\).
Take the ordinary scalar recovery with this \(\eta\) and a sufficiently small fixed coordinate allowance.
Include the finite base exclusions for these tests and work in one regular chart with room for an enlargement.
The choices of fractions and finite exclusions are independent of sample and size.

Take the [common grid and heights](Yin_C_F0524_v1.md#heights) with disks \(D\) of radius \(n^{-1/200}\),
\[
 \begin{split}
 D_1&=n^\gamma D,\qquad D^+=n^\gamma D_1,\qquad g=n/b^6,\quad w=n^{1-1/1000},\\
 F_j&=\log\max_{|I|=|J|=N-j}|(\det H)\det L_{I,J}|,\qquad
 v_j=\sup_{D^+} F_j\qquad(0\le j\le h).
 \end{split}
\]
The cited grid proof uses only the bounded-degree algebraic coefficients and the [bordered minors](Yin_C_F0504_v1.md#heights), and applies without a rank restriction.
The disks have bounded overlap and number \(O(n^{1/100})\).
Except on disks of total area \(o(1)\), the good points of \(D\), where the inverses exist and \(0\le v_j-F_j\le w\) for all these indices, occupy relative area at least \(1-b^{-60}\).
On good points
\[
                      |\ell_j-(v_j-v_{j-1})^+|\le3w .                 \tag{5}
\]

Fix \(D\) and \(r+1\le j\le h\) with \(t=v_j-v_{j-1}\ge n/(2b^3)\).
Use the [scaled pivot columns](Yin_C_F0524_v1.md#columns) \(Z,\widetilde Z\) of width \(j\) in the two orientations.
The scaled pivot determinant \(p\) has \(|p|\le1\) on \(D^+\) and \(|p|>e^{-2w}\) somewhere in \(D\), using the first successful minor and point in a fixed countable dense list.
Such a choice exists on every disk with a good point.
The nonpivot rows give \(p I_j\) in suitable orders.
All entries and residuals are polynomial expressions of degree \(O(n)\) on the sheet, by the scaled bordered minors.
Thus
\[
       \|Z\|,\|\widetilde Z\|\le e^w,\qquad
       \|LZ\|,\|L^{\mathsf T}\widetilde Z\|\le e^{-t+w}                 \tag{6}
\]
on \(D^+\), using holomorphic extensions.
The submean inequality for \(\log|p|\) on a disk of triple radius centered at the indicated point gives an integrated deficit on \(D\) of at most \(18w\) times its area.

Take \(W_*\) to be the first \(r\) columns of \(\widetilde Z\) and write \([W_*]_i\) for their first \(r\) rows at site \(i\).
The array test we need is
\[
                   \sup_D|\det[W_*]_i|\ge e^{-C_r w}
                       \quad\text{outside at most }n/100
                                      \text{ ordinary sites}.           \tag{7}
\]
It holds almost surely eventually on the relevant disks except for disks of total area \(o(1)\), simultaneously at all tested \(j\).
Indeed the [polynomial site estimate](Yin_C_F0539_v1.md#statement) for each of the two orientations with widths \(r,r+1\), degree \(r\), no sources and fractions \(1/100,\kappa/2\) holds outside an area \(o(1)\) on the chart.
The ordinary correction has both required ranges because the off-diagonal blocks go through \(T\) and the inputs are Hermitian.
Discard disks with more than half of their area exceptional for these tests, using bounded overlap.
On each remaining disk with an admissible pivot, \(|p|\ge e^{-100w}\) at some nonexceptional point, by the integrated deficit and after dropping singular evaluations.
Orthonormalize \(W_*\) there by right multiplication by \((W_*^*W_*)^{-1/2}\).
The normalizing matrix has norm at most \(e^{100w}\), by the nonpivot rows, and the normalized residual is less than \(e^{-b^4}\).
The determinant lower bound \(e^{-b^3}\) for the orthonormal frame gives (7), for instance with \(C_r=101r+1\).
This does not require the countable pivot point itself to pass a pointwise test.

<a id="stars"></a>
## Canceling the reflected column with maximal minors

Use the [independent marks](Yin_C_F0441_v1.md#statement) in the normalized input \(d\) alone, using coefficient one for the mark construction.
Condition as in the [ordered scalar proof](Yin_C_F0524_v1.md#columns) on the other colors, candidates, diagonals, marks meeting the initial interval and then \(T\), and all remaining marks outside the pairs within \(\mathcal V\).
Thus the principal block and the correction through it are fixed in the remaining product law.
The size and eligible cut hypotheses there have summable failures.

For fixed chart, disk and index take the event of the required field invertibilities and dimensions, threshold on \(t\), existence of the pivot, and (7).
At center \(i\) use the score \(t\) and the binary label of whether the lower bound in (7) holds there, with equality of labels as the permitted relation.
Each member has at least \(n/2\) passing centers in \(\mathcal V\) for large \(n\).
The ordered selection supplies the two alternatives for each of at least \(2\theta n b_n\) distinct ordered marks in one direction across a bipartition, with common pool size at most \(n^{1/100}\).
Each alternative has score at least \(t\), and the bound in (7) holds at the changing center for its own witness.
Use the marked graph observation theorem on the two directions with the eligible weight menus below.
One may even take the union over all bipartitions, since the exceptional probabilities are \(O(e^{-c n b_n})\) and \(b_n\to\infty\).

Take any subset of \(r+1\) columns of \(Z\), writing \(Z'\) for the resulting matrix and \(R_i\) for its first \(r\) rows at \(i\).
Let \(a_i\in\mathbb C^{r+1}\) have entries \((-1)^{k-1}\det (R_i)_{\widehat k}\), deleting column \(k\).
Then \(R_i a_i=0\) by determinant expansion.
For an alternative write \(L_*,W_*'\) for its ordinary matrix and its own \(r\) transpose witness columns.
Write \(\Delta_{il}\) for its changes in row \(i\) of input \(d\).
The reflected column has zero action on \(Z'a_i\).
The remaining change therefore gives on \(D^+\)
\[
 \left\|[W_*']_i^{\mathsf T}\sum_l\Delta_{il}R_l a_i\right\|
     =\|(W_*')^{\mathsf T}(L_*-L)Z'a_i\|
                                      \le e^{-t+O_r(w)} .             \tag{8}
\]
Use (6) at the two members and \(\|a_i\|\le e^{O_r(w)}\).
The identity extends across isolated poles by the minor expressions.

Multiplying by the adjugate bounds each entry of the sum in (8) times \(\det[W_*']_i\) by \(e^{-t+O_r(w)}\).
By (6) and (7) the logarithm of this determinant is at most \(O_r(w)\) on \(D^+\) and at least \(-C_r w-O(1)\) at some point of \(D\).
Its deficit from the upper bound integrates on \(2D_1\) to at most \(O_r(w)\) times the area there, by submean on a disk of four times the radius of \(D_1\) about that point, contained in \(D^+\) eventually.
Apply submean to the log modulus of each holomorphic entry of the sum on a disk of radius that of \(D_1\) centered at any point in \(D_1\).
The product upper bound and the deficit integral give the bound \(e^{-t+O_r(w)}\) for the sum on \(D_1\).
Zero entries require no division.

Use just the first row of each \(R_l\), transposed to \(Y_l\in\mathbb C^{r+1}\).
Subtract the estimates for the two alternatives and divide by the distinguished mark weight, of reciprocal modulus at most \(3n\).
The [ordered differences (3)](Yin_C_F0523_v1.md#selection) give
\[
          \sup_{D_1}\left|a_i^{\mathsf T}
              \left(Y_l+\sum_{v\ne l}\beta_v(d_{iv}/d_{il})Y_v\right)\right|
                                                 \le e^{-t+g}.         \tag{9}
\]
The coefficients use only signs and at most twice the fixed packet size in the common pool.
All such lists are on a menu of polynomial size per eligible pair, fixed before the marks.
The same \(a_i\) works for every selected comparison at that center.
Its entries have algebraic expression degree \(O_r(n)\), and \(\sup_D\|Y_l\|\le e^g\).
Extend the data by zeros off the ordinary sites where necessary.

<a id="recovery"></a>
## Recovering every column in the frame

Consider a point in \(D\) with
\[
                   |p|\ge e^{-g/(100(r+1))}
\]
where the inverses exist and the polynomial site tests hold.
The cost of the pivot restriction is relative area \(O_r(w/g)\) by the integrated deficit.
Set \(B=(Z'^*Z')^{1/2}\).
Then \(Z'B^{-1}\) is an isometry with residual less than \(e^{-b^4}\) by (6).
Its first \(r\) rows at \(i\) form a matrix \(R_i^0\) with \(R_i=R_i^0 B\).
By the exterior power formula for maximal minors the cofactor vector of \(R_i\) is obtained from that of \(R_i^0\) by a map of minimum stretch at least \(s_{\min}(B)^r\ge |p|^r\).
Equivalently this map is \(\det(B) B^{-1}\) in the signed column convention.
Thus every unit linear functional on the \(a_i\)'s has modulus greater than \(e^{-g/2}\) off fewer than \(\kappa n\) centers, by the degree-\(r\) site test and \(e^{-b^3}|p|^r>e^{-g/2}\).
This uses arbitrary linear combinations of the minors, since the map depends on the frame and point.

Apply the [marked graph observation theorem](Yin_C_F0522_v1.md#statement) to (9) with its base disk \(D\), enlarged disk \(D_1\) and threshold \(t-g\).
Outside relative area \(O(n^{-\rho})\) for some \(\rho>0\), these points are covered by \(O(n^{2/100})\) families, each with a fixed set of at least \(\eta n\) leaves and a fixed space of dimension at most \(n^{2/100}\).
Every one of the \(r+1\) first-channel columns restricted to these leaves is within \(e^{-t+11g}\) of that space.
For each family apply [ordinary scalar recovery (2)](Yin_C_F0523_v1.md#statement).
Every column of \(Z'\) has full residual at most \(e^{-t+w}\) modulo the correction by (6), so it is within \(e^{-t+12g}\) of the common coordinate axes plus an additional dimension at most \(C n^{12/100}\).
Summing over families for this subset costs at most \(n^{3/20}\) additional dimensions.

Here the conditional conclusion is transferred to the original law before imposing the eventual polynomial site estimates.
For detail, on the event specified above test the conclusion for each subset on just the points satisfying the inverse, pivot and polynomial site tests.
Use the [measurable version of the site tests](Yin_C_F0539_v1.md#area) and the Borel ordinary scalar recovery axes.
Allow spans of rational complex columns for the additional spaces at distance \(e^{-t+14g}\), possible by approximation with strict slack since the columns are bounded at each size on \(D\).
Failure of this test with allowed relative exceptional area \(C n^{-\rho}\) is measurable by countable choice and area integration.
The probability bounds from ordered selection and the marked observation theorem sum over indices, disks, both orientations and sizes as in the [conditional transfer](Yin_C_F0524_v1.md#transfer).
The ordinary recovery tests can be required in the event of each member, since they are Borel and hold eventually almost surely.
No small-probability bound has been charged for the polynomial visibility of the realized array.
At an alternative only its own determinant test (7) is used.

Sum the spaces over charts, disks, indices and all subsets, allocating the common coordinate axes a total at most \(\epsilon n/2\) across charts and orientations.
The extra cost is \(O(n^{1/100}h^{r+2} n^{3/20})=o(n)\).
By bounded overlap the area lost from the polynomial tests is \(o(1)\), imposed once, and the other relative costs sum to \(O_r(h^{r+2}(n^{-\rho}+w/g))=o(1)\) on the retained disks.
At every remaining good point for \(j\) in (2), (5) ensures the score threshold.
All \(j\) columns of \(Z\) are covered by the subsets, with projected norms at most \(e^{-t+14g}\).
The nonpivot rows give \(s_{\min}(Z)\ge|p|\).
Hence every unit vector in the column span has projected norm and residual at most \(\sqrt j\,e^{-t+15g}\) by (6), giving (2) by (5).
Repeat for the transpose with reversed weights and conjugated input ranges.
This proves the two full dimension statements.

<a id="projection"></a>
## Singular bases and changes of coordinates

Apply the [descending projection estimate](Yin_C_F0524_v1.md#projection) from \(h\) down to \(r+1\).
Indeed the [ordinary inverse tail](Yin_C_F0502_v1.md#statement) bounds \(a_{h+1}\) by \(e^{O(b^2)}\) outside additional area \(o(1)\).
With \(\Pi_j\) projecting onto the first \(j\) singular vectors, set \(c_j=a_j\|P\Pi_j\|\) and \(E=e^{n/b^4}\).
When (2) applies, either projection of its \(j\)-plane onto \(\operatorname{ran}\Pi_j\) has minimum stretch below \(1/2\), implying \(s_{j+1}\le2E/a_j\) and \(c_j\le2E c_{j+1}\), or unit vectors in that span have lifts of norm at most two.
For the lifts use (2) and apply \(P(1-\Pi_j)L^{-1}\) to their residuals, giving
\[
                        c_j\le2E(1+a_{h+1}+\sum_{i=j+1}^h c_i).
\]
Use \(a_{h+1}\) as an upper bound at the last index and \(c_j\le e^{n/b^3}\) when (2) is not needed.
This proves (3) since \(h=O(b)\).
The proof uses no gaps in the singular values.
The first \(r\) inverse terms after two projections have respective norm bounds \(a_i e^{2n/b^2}/a_{r+1}^2\) by (3) at \(r+1\).
Every term from \(r+1\) through \(h\) has norm at most \(e^{n/b^2}\) with even one projection, and the remaining sum has operator norm at most \(a_{h+1}\), by orthogonality before the projections.
Removing the first \(i-1\) terms and using the triangle inequality proves (4).

For the normalized full pencil take the [auxiliary principal change](Yin_C_F0509_v1.md#ordinary) with its deterministic sequence and ordinary inverse error at most one outside vanishing area.
On the sizes in use the ordinary restriction of the full inverse, denoted \(\mathcal B\), therefore satisfies
\[
    \log^+s_{r+1}^\downarrow(P\mathcal B),\qquad
    \log^+s_{r+1}^\downarrow(\mathcal B\widetilde P^{\mathsf T})
                                              \le 2n/b^2               \tag{10}
\]
off vanishing area on each compact regular region.
Indeed drop the first \(r\) terms of the ordinary inverse and use the one-sided estimates above.
Returning to the original pencil, the ordinary inverse is obtained by left and right channel multiplication, say by \(U_1,U_2\), bounded on fixed regular compact sets.
For the first space enlarge to include the images of \(V_0\) under every channel matrix unit, and for the second take the span of the images of \(\overline{\widetilde V_0}\) under every channel matrix unit.
The dimension cost is at most \(q^2\) per unit of dimension.
If the resulting spaces are \(V,W\), then \(\pi_{V^\perp}U_1=\pi_{V^\perp}U_1P\) and \(U_2\pi_{W^\perp}=\widetilde P^{\mathsf T}U_2\pi_{W^\perp}\), with site identities understood.
Thus (10) holds in the original coordinates with these two projections and \(3n/b^2\) on the right, with \(\mathcal B\) now denoting the original restricted inverse.

Take a countable exhaustion by regular compact regions up to null sets, with dimension fractions tending to zero.
Use stages increasing sufficiently slowly on each path to obtain spaces of total dimension \(o(n)\) for which
\[
      \frac hn\log^+s_{r+1}^\downarrow(\pi_{V^\perp}\mathcal B),\qquad
      \frac hn\log^+s_{r+1}^\downarrow(\mathcal B\pi_{W^\perp})
                                         \longrightarrow0              \tag{11}
\]
in area measure on every disk using all sheets.

<a id="measurable"></a>
## A selection using only one size

For a fixed size and sample with the required field invertibility, minimize up to \(1/n\) the following function of two ordinary spaces.
Take \((\dim V+\dim W)/n\) plus the integral of the maximum of the two quantities in (11) over all sheets, truncated at one, against the probability density \(\pi^{-1}e^{-|z|^2}\) on the base.
Omit the null exceptions to evaluation.
Use the first pair within \(1/n\) of the infimum in a countable enumeration of pairs spanned by rational complex columns, and zero spaces off the invertibility event.
This is Borel by the evaluation charts, integration and countable choice.
At each dimension pair its infimum equals the unrestricted one by continuity of singular values and dominated convergence.
The pathwise existence just proved makes the infimum tend to zero on the sizes in use, since the base probability is tight and the integrand bounded.
Consequently these selected spaces are \(o(n)\) in dimension and satisfy (11) in every bounded disk because the density there is bounded below.
The construction uses no across-size information.

<a id="criterion"></a>
## The shorter comparison

With either extra inclusion and both omitted site inclusions, singular value monotonicity under projection and restriction gives
\[
         0\le \frac{J_h(C)-J_r(C)}n
                        \le\frac hn\log^+s_{r+1}^\downarrow(C)\to0
\]
in local area measure by (11).
For the cutoff \(h\) the strict comparison needs just the two omitted site inclusions.
Use its [norm argument](Yin_C_F0509_v1.md#norm) with the [simultaneous exterior estimates](Yin_C_F0508_v1.md#statement) and [fixed exponent criterion](Yin_C_F0506_v1.md#limit) for the difference of the two functions.
It has the centered exponential bounds and hence converges to zero in all the asserted norms.
This gives (1) with the actual minor term and its scalar version.
The intermediate cutoffs follow by the same nonnegative bound, and cutoffs at least \(h\) are covered by the original theorem.

Finally [block assembly](Yin_C_F0510_v1.md#comparison) and [centering](Yin_C_F0510_v1.md#centering) use only these determinant limits and scalar replacements, so all their implications hold with the new cutoffs.
In the particular measurable selection stated after (1), the centered residual errors on a size event are single-size statistics.
Summability implies almost-sure vanishing in every coupling by the first Borel–Cantelli lemma on a countable set of tolerances and disks.
If summability fails, independent sizes give infinitely many failures almost surely by the second lemma, contradicting the centered criterion for convergence.
The [input-noise comparison](Yin_C_F0510_v1.md#noise) applies on each specified deterministic sequence by the same original array hypotheses for the noisy inputs, including the summably accurate sequence for the Taylor form.
No uniform almost-sure event over uncountably many noise sequences is used.

## Current assessment

[Selected decision](#decision-cutoff-reviewed)

## Assessment history

### Decision cutoff-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T03:13 |
| status | open |
| reason | Testing ordered row changes by a full transpose determinant and a vector of maximal minors would recover all columns beyond the active rank. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Rank cutoff](#statement) | All prescribed minor conventions, measurable spaces and affine criterion. |
| argument | [Grid and determinants](#argument) | Bordered minors and transpose test for every alternative. |
| support | [Full planes](#ordinary) | Bounds from index \(r+1\) on, including (4). |
| support | [Star changes](#stars) | Killing the reflected column, matrix division and weight menus. |
| support | [Recovery](#recovery) | All maximal minor combinations, first-channel observation, probability and area quantifiers. |
| support | [Projection](#projection) | Descending singular bases, inverse tail and normalization. |
| support | [Measurable choice](#measurable) | Single-size selection independent of the coupling. |
| support | [Criterion](#criterion) | Local norms, summability, exact and projective events. |
| support | [Task](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Original-law sufficiency problem. |
| dependency | [Polynomial observations](Yin_C_F0539_v1.md#statement) | Both determinant tests in the exceptional area formulation. |
| dependency | [Ordinary sites](Yin_C_F0502_v1.md#statement) | Tail, range hypotheses and transpose. |
| dependency | [Ordinary recovery](Yin_C_F0523_v1.md#statement) | Borel axes, first-channel recovery. |
| dependency | [Ordered selection](Yin_C_F0523_v1.md#selection) | Simultaneous alternatives and weights. |
| dependency | [Marked graph](Yin_C_F0522_v1.md#statement) | All coordinates with one polynomial direction per center. |
| dependency | [Marks](Yin_C_F0441_v1.md#statement) | Conditional product, cuts and weight bounds. |
| dependency | [Bordered minors](Yin_C_F0504_v1.md#heights) | Adjugate pivot columns and determinant degrees. |
| dependency | [Schur notation](Yin_C_F0524_v1.md#statement) | Deterministic auxiliary scalar change. |
| dependency | [Common grid](Yin_C_F0524_v1.md#heights) | Good disks and height gaps. |
| dependency | [Ordered columns](Yin_C_F0524_v1.md#columns) | Scaling, exposure and holomorphic division argument. |
| dependency | [Conditional transfer](Yin_C_F0524_v1.md#transfer) | Rational approximation of the additional spaces. |
| dependency | [Projection descent](Yin_C_F0524_v1.md#projection) | Descending estimates without gaps. |
| dependency | [Strict comparison](Yin_C_F0509_v1.md#statement) | Cutoff \(h\), ordinary inclusions and scalar version. |
| dependency | [Auxiliary change](Yin_C_F0509_v1.md#ordinary) | Full inverse restriction without a principal inverse hypothesis. |
| dependency | [Norm upgrade](Yin_C_F0509_v1.md#norm) | Replacement in all disk norms. |
| dependency | [Exterior estimates](Yin_C_F0508_v1.md#statement) | Variable spaces and prescribed minor bounds. |
| dependency | [Fixed exponent](Yin_C_F0506_v1.md#limit) | Convergence in area to all disk powers. |
| dependency | [Affine criterion](Yin_C_F0510_v1.md#statement) | Conventions for level centering and the size events. |
| dependency | [Block identities](Yin_C_F0510_v1.md#comparison) | Determinant comparisons. |
| dependency | [Potential criterion](Yin_C_F0510_v1.md#centering) | Equivalence of centered residual and weak limits. |
| dependency | [Noise and Taylor](Yin_C_F0510_v1.md#noise) | Deterministic sequence and summable approximation. |

### Decision cutoff-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T03:19 |
| status | proved |
| reason | The independent check verifies full projection from index r+1, the determinant and maximal minor arguments, and the same-size selection needed for the two directions of summability. The residual question at the first r indices remains open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Rank cutoff](#statement) | All prescribed minor conventions, measurable spaces and affine criterion. |
| argument | [Grid and determinants](#argument) | Bordered minors and transpose test for every alternative. |
| support | [Full planes](#ordinary) | Bounds from index \(r+1\) on, including (4). |
| support | [Star changes](#stars) | Killing the reflected column, matrix division and weight menus. |
| support | [Recovery](#recovery) | All maximal minor combinations, first-channel observation, probability and area quantifiers. |
| support | [Projection](#projection) | Descending singular bases, inverse tail and normalization. |
| support | [Measurable choice](#measurable) | Single-size selection independent of the coupling. |
| support | [Criterion](#criterion) | Local norms, summability, exact and projective events. |
| support | [Task](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Original-law sufficiency problem. |
| dependency | [Polynomial observations](Yin_C_F0539_v1.md#statement) | Both determinant tests in the exceptional area formulation. |
| dependency | [Ordinary sites](Yin_C_F0502_v1.md#statement) | Tail, range hypotheses and transpose. |
| dependency | [Ordinary recovery](Yin_C_F0523_v1.md#statement) | Borel axes, first-channel recovery. |
| dependency | [Ordered selection](Yin_C_F0523_v1.md#selection) | Simultaneous alternatives and weights. |
| dependency | [Marked graph](Yin_C_F0522_v1.md#statement) | All coordinates with one polynomial direction per center. |
| dependency | [Marks](Yin_C_F0441_v1.md#statement) | Conditional product, cuts and weight bounds. |
| dependency | [Bordered minors](Yin_C_F0504_v1.md#heights) | Adjugate pivot columns and determinant degrees. |
| dependency | [Schur notation](Yin_C_F0524_v1.md#statement) | Deterministic auxiliary scalar change. |
| dependency | [Common grid](Yin_C_F0524_v1.md#heights) | Good disks and height gaps. |
| dependency | [Ordered columns](Yin_C_F0524_v1.md#columns) | Scaling, exposure and holomorphic division argument. |
| dependency | [Conditional transfer](Yin_C_F0524_v1.md#transfer) | Rational approximation of the additional spaces. |
| dependency | [Projection descent](Yin_C_F0524_v1.md#projection) | Descending estimates without gaps. |
| dependency | [Strict comparison](Yin_C_F0509_v1.md#statement) | Cutoff \(h\), ordinary inclusions and scalar version. |
| dependency | [Auxiliary change](Yin_C_F0509_v1.md#ordinary) | Full inverse restriction without a principal inverse hypothesis. |
| dependency | [Norm upgrade](Yin_C_F0509_v1.md#norm) | Replacement in all disk norms. |
| dependency | [Exterior estimates](Yin_C_F0508_v1.md#statement) | Variable spaces and prescribed minor bounds. |
| dependency | [Fixed exponent](Yin_C_F0506_v1.md#limit) | Convergence in area to all disk powers. |
| dependency | [Affine criterion](Yin_C_F0510_v1.md#statement) | Conventions for level centering and the size events. |
| dependency | [Block identities](Yin_C_F0510_v1.md#comparison) | Determinant comparisons. |
| dependency | [Potential criterion](Yin_C_F0510_v1.md#centering) | Equivalence of centered residual and weak limits. |
| dependency | [Noise and Taylor](Yin_C_F0510_v1.md#noise) | Deterministic sequence and summable approximation. |
| review | [Independent review](../audits/reviews/Yin_R_F0543_v1.md#finding) | Independent review of the rank cutoff for strict pencils, measurable projections and the affine Brown criterion. |
