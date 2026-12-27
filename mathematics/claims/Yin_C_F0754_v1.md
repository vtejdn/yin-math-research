---
author: Yin
---

# Singular samples under a common rotation and possibly unequal component scales

<a id="statement"></a>
## The physical entries and the limit

For [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) take [the fixed affine realization](Yin_C_F0751_v1.md#statement) there, with injective free \(Q(s)\), arbitrary strict flags and the indicated independence and coupling conventions.
In particular use
\[
         R_n=D(W)-C(W)Q(W)^\dagger B(W),\qquad
         R_\infty=D(s)-C(s)Q(s)^{-1}B(s)
\]
on the actual input and at the free standard semicircular family, with the affiliated inverse.
Use [the Hermitian array hypotheses](../tasks/Yin_T_F0013_v2.md#input-model) with (L-off), (D-trunc) and unit raw second moment of every centered strict upper entry.
After a possible common deterministic diagonal unitary change at each size suppose
\[
           W_{j,il}=\chi_j(a_j X_{j0,il}+{\rm i} b_j X_{j1,il}),
                \qquad i<l,\qquad
    |\chi_j|=1,\quad a_j^2+b_j^2=1,\quad |a_j|\ge1/\sqrt2 .            \tag{1}
\]
The real weights and phases can differ between letters and sizes.
Use one or two real components per letter, omitting the second when \(b_j=0\).
The components at an individual pair can be dependent.
They are centered, their vectors are independent across pairs and letters and independent of the diagonals, and each component satisfies qualitative (L-off).
Write \(Z_{j,il}\) for the vector of the one or two real components of \(X\) at this pair.
Require fixed constants \(C<\infty\), \(c_*>0\) such that
\[
       n\mathbb E Z_{j,il} Z_{j,il}^{\mathsf T}\preceq C I
                \quad\text{everywhere},\qquad
       n\mathbb E Z_{j,il} Z_{j,il}^{\mathsf T}\succeq c_* I
                         \quad\text{off }o(n^2)\text{ pairs}.           \tag{2}
\]
The two component variances need not be constant.
Always require \(n\mathbb E|W_{j,il}|^2=1\) on the physical strict upper entries.
There is no lower bound for \(|b_j|\) when a second component is present, and no restriction on the number, order or spacings of the diagonal values.

Then the empirical eigenvalue probabilities of \(R_n\) converge weakly in probability through all sizes to the Brown probability of \(R_\infty\).
Use algebraic multiplicities, masses \(1/(mn)\) and the normalized free channel trace for output order \(m\).
The mean probabilities converge weakly.
Logarithmic potentials centered by their respective unit disk averages converge in probability in all local \(L^v,\ 1\le v<\infty\), with convergence to zero of every positive finite moment of the norm errors on fixed disks.
The result holds for every coupling across sizes.

In particular, for a letter whose strict upper entries satisfy
\[
       |n\mathbb E W_{j,il}^2|\le1-c_1
                                  \quad\text{off }o(n^2)\text{ pairs} \tag{3}
\]
for a fixed \(c_1>0\), there is **no** common-angle condition.
Take \(\chi_j=1,\ a_j=b_j=1/\sqrt2\) and components equal to \(\sqrt2\) times the real and imaginary parts.
The eigenvalues of their covariance multiplied by \(n\) are \(1\pm|n\mathbb E W_{j,il}^2|\) by the two-by-two formula.
The tail condition follows from that of the physical letter.
One can mix such letters with the one-component or small-weight letters of (1)–(2).
This includes arbitrary orientations of a uniformly nondegenerate covariance, with atoms and with dependence of the two coordinates.
For unrestricted approaches to a line, (1)–(2) and the component Lindeberg condition remain hypotheses.
The [ordinary potential example](Yin_C_F0751_v1.md#example) already applies to the present result.

<a id="argument"></a>
<a id="covariance"></a>
## Using upper bounds on the component variances

The [component observation proof](Yin_C_F0752_v1.md#statement) and [active products and grouped drives](Yin_C_F0753_v1.md#statement) use marginal variance \(1/n\).
We first verify those estimates here.
The normalized half-sums, finite lists, limiting plane calculation, selection on the masks and all the deterministic phase and drift computations are unchanged.
There are three probabilistic uses to check before sampling changes.

First, the upper bound \(C/n\) on the variances suffices for the clipped, singular and scalar estimates on the real component arrays.
We verify this without dividing by small component variances.
Take a fixed \(L>0\) with \(L^2>2C\).
At each position write \(Z\) for the entire vector of component entries of all the letters.
Use independent fair signs independent of all the arrays and take independent coordinates
\[
        U_k=\pm\sqrt{1/n-\mathbb E Z_k^2/L^2},\qquad
                  \widetilde Z_k^\pm=Z_k/L\ \pm U_k .                 \tag{4}
\]
Use the same independent sign for the two copies with opposite coefficients.
The \(+\) and \(-\) labels in (4) are separate from the site order.
All the new coordinates have second moment \(1/n\) and satisfy (L-off).
The covariance of the complete vector is bounded below by \(c'I/n\) off \(o(n^2)\) positions, since the orthogonal sum and difference transformation gives \(\sqrt2 Z/L,\sqrt2 U\) with zero cross covariance.
Use the [vector estimates with normalized marginals](Yin_C_F0710_v1.md#statement) on these real symmetric coordinates.
In all linear uses \(Z_k=L(\widetilde Z_k^++\widetilde Z_k^-)/2\).
Thus the single-array bounds can be used by a fixed union, splitting each error into two terms of the indicated bounded size.
In the scalar concentration and fresh-row tests replace each coefficient by two copies multiplied by \(L/2\).
This preserves spans, coefficient lower counts up to a constant and all the fixed-dimensional table arguments.
It recovers precisely the actual scalar linear forms on the original entries.

Second, in the [ordered augmented and profile estimates](Yin_C_F0752_v1.md#records) this same replacement simply duplicates each coefficient map with multiplier \(L/2\).
The incoming ranges and the reference equations are unchanged.
The sum of the two squared images is a fixed positive multiple of the original squared image.
Consequently the covariance comparison, conditional projected counts, corrections with a common lift and singular estimates there hold under (2).
One can use the same normalized vectors on both triangles, keeping entire pair records at every exposure.
These enlarged records are used to verify estimates of the original samples only.
Their additional signs never become new physical entries or additional allowable changes.

Third, the [oriented simple path proof](Yin_C_F0752_v1.md#triangles) already uses only the covariance lower bound off the exceptional pairs, the uniform second moment upper bound and the component Lindeberg condition.
Here use the original vectors, so the entries of each path tensor are on the actual component labels.
The same second moment argument gives the polynomial norm bound on every original triangle with high probability.
The fixed independent Gaussian tests are unchanged.
The full nullity test uses the physical \(W\) with the actual variance normalization.
This proves the stated applicability of the preliminary estimates, including the independent table experiments in the response proof.
All choices of old and fresh pairs can be made with the original records, using (4) just to verify the conditional row statements for the unchanged laws on the fresh pairs.
In particular the omission furnished by the weighted exterior tests is chosen by those tests on the original entries.

<a id="reference"></a>
## Reference and active slots

Use [the conditional paths](Yin_C_F0751_v1.md#diagonal) there, choosing the reference sign from the larger real or imaginary part of \(\chi_j\) and fixing the components present along subsequences.
Use [the two scales](Yin_C_F0749_v1.md#statement), including the scalar-mask case.
The preliminary map is \(M_0\), the later map \(M\), the common reference \(c\), the variation data \(t_i\) and the remaining diagonal data \(d_i\).
The \(t_i,d_i\) are the negative- and positive-reference shifts respectively, supported in their own letters.
The fixed changes on \(Q^*,M_z,Q^*\) and their transposes are those of [the common-phase direction calculation](Yin_C_F0751_v1.md#directions).
Take the same empty comparison if there is no nonconstant layer.
We retain the notation \(e=e_c,\ e_s,\ H_s=e_s e\) on the doubled inputs, with \(\Phi\) ordinary transpose followed by exchange of the orientations.
Use the full component alphabet \(N_{jp}^\sigma\) of (2) of the component observation estimate, together with the variation markers at \(M\).
The two orders of each component are exchanged by \(\Phi\), and each marker is fixed by \(\Phi\).
Both orientations have the same individual noise spans as in the one-component proof, since the normalized half-sums on the primary components retain all the reference noises.
Thus use [the enlarged paired algebra](Yin_C_F0722_v1.md#algebra) with these generators and denote its active input corner by \(\mathscr A_c\).
For a marked physical letter \(j\) write \(\chi=\chi_j,\ a=a_j,\ b=b_j,\ A=A_j\) with \(A\) the single-orientation physical noise coefficient.
Use
\[
           P_j=N_{j0}^-/(a\bar\chi)
                   =\operatorname{diag}(A,\chi^2 A^{\mathsf T}).
\]
In particular this marker is unchanged by the presence of the second component.
Use the [repeated marked sum with a terminal selector in each middle map](Yin_C_F0746_v1.md#middle) and its reverse \(D_*,T_*\) with this \(P_j\).
This is the same construction at \(c\), retaining both exterior supports, since the second components add only generators to the enlarged lists.
Right multiplication by a bounded expression of the enlarged corner changes just the last exterior factor.
All signs \(R\) on the doubled inputs commute with the other factors and pairs can be canceled as before.
In particular the exterior recovery allows the whole enlarged corner.

Use the [actual Gaussian border and the initial inverse](Yin_C_F0751_v1.md#sites) with its full-measure set of levels, real site restrictions and original unit balls.
Use the same deterministic sublinear bounds for border widths and full physical nullities on conditional paths, from the physical estimates there.
For the same ordinary set \(O\) from both component tests take the actual compression \(X^{\rm act}\) of the inverse to the active sites in \(O\).
We check the new primary positions and measurements for each letter separately.
For a one-component marked letter use [the original prescription](Yin_C_F0751_v1.md#response) with the signed real component and phase, absorbing the sign of \(a\) into the component.
All its observation and prescription estimates on the whole operator now use the component versions above.

<a id="positions"></a>
## Two real drives on each axis

For a two-component letter use the [weighted candidate sampling (3)](Yin_C_F0713_v1.md#records) on the **pair** of real entries.
Here are the changes for (2).
Remove the \(o(n^2)\) covariance exceptions for these candidates and take \(u_n\downarrow0,\ u_n\ge n^{-1/4}\) sufficiently slowly so that the tail second moment above \(u_n\) is \(o(1/n)\) uniformly off a further \(o(n^2)\) positions.
For independent copies \(Z,Z'\) of the real pair at such a position, the expectation
\[
     L_{il}=\mathbb E\big(\|Z-Z'\|^2
                         {\bf1}_{\{\|Z-Z'\|\le2u_n\}}\big)
\]
is between fixed positive multiples of \(1/n\), and the corresponding truncated second moment matrix is at least \(c_* I/n\) for large \(n\).
Indeed the covariance before truncation is twice the original one and the trace loss is at most eight times the vector tail above \(u_n\).
Sample the two copies with density given by the displayed integrand divided by \(L_{il}\), and take a fair endpoint \(Z^1\).
Its density relative to the original law is at most \(4u_n^2/L_{il}\).
Use a common mark probability \(p_n=b_n/n\le L_{il}/(4u_n^2)\) with \(b_n\to\infty,\ b_n\le(\log n)/4\).
Take the other candidate \(Z^0\) independently with the residual probability law as in that proof.
For every real unit vector \(v\), the difference \(Z^1-Z^0\) has norm between \(\gamma/\sqrt n\) and \(2n^2\) and absolute projection on \(v\) at least \(\gamma\) times its norm with probability at least \(\kappa>0\), for fixed \(\gamma,\kappa\).
Indeed the weighted expectation of the squared projection of the normalized difference \(Z-Z'\) is bounded below by \(c_*/(nL_{il})\).
The weighted probability of a length below \(\eta/\sqrt n\) is at most \(\eta^2/(n L_{il})\).
That of an endpoint norm exceeding \(M'\) times the difference length is \(O(1/((M')^2 n L_{il}))\) by (2).
Also \(\Pr(\|Z^0\|>M'/\sqrt n)=O(1/(M')^2)\).
Take \(\eta\) small and \(M'\) large.
On a remaining event of fixed positive probability at least one endpoint has the required projection away from \(Z^0\), by the triangle inequality and the length bounds.
This proves the assertion, including uniformity of the constants.

In each preliminary noncentral pool retain a smaller positive fraction on which the masks at a fixed preliminary reference lie in a small ball.
Use a fixed finite cover of the bounded masks.
The center of each ball can be taken from its pool, so the \(r+1\) center rows have the prescribed positive least singular bound.
Do this **before** the [second-scale interval choice](Yin_C_F0749_v1.md#compatibility), which only needs a positive fraction of eligible sites in each original gap.
Changing to the final common reference acts on all preliminary masks by a common triangular map with bounded inverse and norm.
Equivalently one can estimate the least stretches first with the preliminary reference and then make this change.
Before the final marks use the candidate estimate on a fixed fine net of directions separately inside every primary pool, including the central one.
For all but \(o(n)\) rows each pool retains a positive fraction passing each indicated test by the independent indicator bound, before the \(o(n)\) further omissions and projection exclusions.
Within each pool on each such row take two disjoint subpools of positive fraction so that any two differences, one from each, make a matrix of **unit** rows of least stretch at least \(c_2>0\).
Indeed the cap and normal-direction argument of the candidate proof uses a cap of radius \(\gamma/8\) containing a positive fraction of the eligible directions and the test for a net point within \(\gamma/4\) of its normal.
This separation depends only on the original covariance constants.
For secondary edges use the test in the first component direction.
It gives the required positive density between every two sets of prescribed positive fractions by the exponential indicator bound and union over cuts.
In particular for a retained real candidate difference \((r_l,s_l)\) at a secondary leaf of center \(i\), with real signs assigned according to the change, we have
\[
        d_l=\chi(a r_l+{\rm i} b s_l),\qquad
                     |d_l|\ge |a r_l|\ge c_3/\sqrt n .               \tag{5}
\]
All tests are on the original records before choosing any positive section.
As in the one-component proof resolve discarded marks first.
Conditional on the exposed data use the common product probabilities on the two cuts.
The same binomial degree bounds hold on a positive fraction of rows, simultaneously for \(2(r+2)\) primary subpools.
The permitted decreases of the pool fractions are fixed before the observation fractions and the later normalization allowance.

Take one exchange in every such subpool per Boolean position at a primary center.
This is the product alphabet construction in the candidate proof with a fixed number of factors.
At fixed width the collision loss is still \(O(1/n)\), the rank cost is per center, and nonempty grouped positions have disjoint support at each center.
Use the two real primary differences as the two drive entries on each affected leaf.
For a resulting axis the [two stretches in (3)](Yin_C_F0753_v1.md#statement) hold.
For the central pool keep two rows, one from each subpool, and divide them by their norms.
For the other pools keep two such rows per pool, again dividing by their norms.
If each mask were the center row of its ball, the latter matrix would have least stretch at least \(c_2\) times the lower bound on the matrix of mask centers.
Indeed apply the mask matrix independently to each component, then the two-by-two matrix of normalized drive directions in each pool.
Rows are the tensor products of exactly those two sets of rows, up to ordering of the columns.
The perturbation in operator norm is at most \(\sqrt{2(r+1)}\) times the mask radius, which was chosen sufficiently small for this estimate.
Now restore the norms, each at least \(\gamma/\sqrt n\), and include all remaining rows.
This verifies the required polynomial bounds without a separation condition on the physical candidate directions.

<a id="measurements"></a>
## Two observations at one secondary exchange

Use the [grouped drive prescription](Yin_C_F0753_v1.md#drives) with the actual doubled order and \(t=2\).
Use the same full solutions with both real primary drives at the alternative and allow the two additional matrix equations on its actual secondary pair of leaves.
They are homogeneous in the axis parameters for the physical row and column with weights \(\chi(a r+{\rm i} b s)\) and \(\bar\chi(a r-{\rm i} b s)\), extended complex linearly.
For a middle map \(K\) of the marked sum take its affine correction \(K(i)\) at the secondary center.
At a successful exchange prescribe separately
\[
                            (K(i),0),\qquad (0,K(i)).
\]
These prescriptions can use different axis parameters, at the same pair of members and with the same common equations before fitting that pair.
The [two ordered response calculation](Yin_C_F0713_v1.md#equations) gives the two pairs of prescribed rows and columns against that center
\[
  \big(\chi a A(K(i)^-)^{\mathsf T},\bar\chi a K(i)^+ A\big),\qquad
  \big({\rm i}\chi b A(K(i)^-)^{\mathsf T},-{\rm i}\bar\chi b K(i)^+ A\big).
\]
The remaining two matrix equations are zero in each test.
The cost is bounded by \(e^{129(\log n)^3}\).
Use the union of the two reverse failures and all fixed listed targets, with the solution lists and common rows on the actual alternative fixed before selecting the secondary row and leaves.

Use [positive probability at a prescribed level](Yin_C_F0751_v1.md#point), writing \(g_0=n/(\log n)^6\).
The positive section uses the full rows of all probe occurrences and the same residue of the kernel dimension.
The additional subpools have not changed the number of stars, and the degree of the cleared coefficients depends just on the number of those stars and the fixed polynomial tests.
Hence the same grouping and return with a single common replacement \(u\) apply.
Write \(z_{\alpha,l}=(x_{\alpha,l},y_{\alpha,l})\) for the stacked base columns of the two orientations and use the same \(p_\alpha,\sigma_p\) for a multilinear part.
For each primary row \(h\) and middle map define on all leaves and allowed secondary centers
\[
 \begin{split}
 U_l(i)&=\sum_\alpha p_\alpha y_{\alpha,h}^{\mathsf T}
                                A(K(i)^-)^{\mathsf T} A x_{\alpha,l},\\
 V_l(i)&=\sum_\alpha p_\alpha y_{\alpha,l}^{\mathsf T}
                                A K(i)^+ A x_{\alpha,h},\\
 L_l(i)&=\chi^2 U_l(i)+\bar\chi^2 V_l(i),\qquad
 T_l(i)=b\big(\chi^2 U_l(i)-\bar\chi^2 V_l(i)\big).
 \end{split}
\]
The two physical resolvent identities and the same Boolean derivative bound at the point control the sums over \(e=l,u\) of
\[
      \chi a d_e U_e(i)+\bar\chi a\bar d_e V_e(i),\qquad
      {\rm i}\chi b d_e U_e(i)-{\rm i}\bar\chi b\bar d_e V_e(i)
\]
by \(e^{8g_0}\sigma_p\) in absolute value.
Indeed the two simultaneous zero conditions remove the same cross terms as in the one-component proof, using the actual secondary weights.
The two tests there use their respective prescribed values at the alternative, leaving the indicated products of the forward and reflected weights.
The extra bounded numbers of drives and axes still have coefficient costs \(e^{o(g_0)}\).

Divide the first sum by \(a\), the second by \({\rm i}\).
The [rotated coefficient calculation](Yin_C_F0732_v1.md#weights), here with the signed candidate differences in one exchange, gives
\[
      \sum_{e=l,u} H_e\binom{L_e(i)}{T_e(i)},\qquad
      H_e=\begin{pmatrix}a r_e&{\rm i}s_e\\
                         {\rm i} b^2s_e&a r_e\end{pmatrix},
               \qquad \det H_e=|d_e|^2.
\]
Use the first row of \(H_l^{-1}\), which has at most polynomial cost by (5).
Writing \(c_{lu},c'_{lu}\) for the first row of \(-H_l^{-1}H_u\), with the center understood, we obtain
\[
     |L_l(i)-c_{lu} L_u(i)-c'_{lu}T_u(i)|
                                           \le e^{10g_0}\sigma_p .     \tag{6}
\]
In particular there is no \(1/b\) in the calculation.
For the exchange matrix \(\mathcal J\) of the two orientations the left scalar is
\[
             L_l(i)=\bar\chi^2\sum_\alpha p_\alpha
                      z_{\alpha,l}^{\mathsf T}\mathcal J
                                      P_j K(i)P_j z_{\alpha,h}.
\]
Indeed the second block of \(P_j K(i)P_j\) has the multiplier \(\chi^4\).
The functions \(L_l(i),T_l(i)\) are affine in \(M_0(t_i-c)\), with a single coefficient column for each function and leaf.
The two coefficients in (6) use only the permitted edge records and the direction of the exchange.

<a id="probe"></a>
## Recovering the marked map and the limit

Apply the [common contraction estimate](Yin_C_F0720_v1.md#statement) with \(u_i=(1,M_0(t_i-c))\) and both coefficient columns for the replacement leaf on the right of (6).
The labels are all the primary rows and middle maps for the current letter.
Their lower success count is on the same base with the same replacement leaf.
The right side therefore again gives a prediction of bounded dimension for the common \(i_0\) and a positive fraction of leaves.
This uses arbitrary fixed \(d'\) for the right side in (1) of the common contraction estimate, including the scalar coordinates of both \(L_u\) and \(T_u\) and the entries of the prescribed \(u_i\) in their edge coefficients.
Those entries come from the independent diagonal data.

Use the [single-tuple argument](Yin_C_F0751_v1.md#probe), applying the active recovery on the original observations with \(Z=0\) and on the leaves with the indicated prediction.
It now gives the two multipliers \(H_{s_R}A_0,H_{s_L}A_1\) for the finite lists in the enlarged \(\mathscr A_c\) at the common triple, and uses the unit scalar \(\bar\chi^2\) in the rows at the second test.
All insertion, inverse and multiplier formulas are fixed before sampling the probes for each possible triple, with the same polynomial menu and group multilinearity.
Consequently the contraction for
\[
           \Phi(H_{s_L} A_1)P_j K(i_0)P_j H_{s_R} A_0
\]
holds on the initial unit balls after removal of this scalar.
For a one-component marked letter the corresponding scalar and contraction are given by (8)–(9) of the one-component proof.
The [active inverse correction](Yin_C_F0751_v1.md#corner) therefore gives all prescribed and flipped directions.
The bounded expressions for \(H_s\) and \(K(i_0)\) at the comparison scale use the two original lists of shift directions and cancellation of pairs of orientation signs, with either component allowed in intermediate words.
The perturbed sum has the same exterior supports and still tends to the reference sum in difference norm.
The same reasoning works at \(\sigma_p=0\).

For each fixed failure lower bound, fix the preliminary pool sizes with the losses from the small mask balls, the protected cuts and the two transverse subpools.
All losses use only earlier constants.
Take the fixed widths and section lower bounds, then the reverse tolerance and the needed positive fractions before choosing the later normalization allowance as in that active inverse argument.
The full-vector observations and prescriptions above allow these choices.
The estimates apply in probability at a prescribed regular level, integrating afterwards over the same sheets.
The common omissions and diagonal parameters are independent of the level, and the rank and volume comparisons use just this order of choices.

Use [the volume comparison on the original letters](Yin_C_F0751_v1.md#limit).
The stack estimate is on \(W\) itself, with one site class.
The fixed individual algebra inclusions survive because each physical coefficient on one orientation is a bounded multiple of the corresponding letter there.
The compressed center uses the same reference drift and diagonal factors.
For the off-diagonal part include both ordered triangles of every present component, with its corresponding coefficient in the enlarged list.
On opposite orientations these give exactly the actual matrix and its transpose.
Each such triangle \(Y\) satisfies \(\mathbb E\|Y\|_{\rm HS}^2\le C n\).
Thus the sum of its largest \(k\) positive singular logarithms, padding by zeros, is bounded for \(k>0\) by
\[
             \frac{k}{2}\log(1+\|Y\|_{\rm HS}^2/k)
\]
by concavity.
It is \(o(n)\) in probability at \(k=o(n)\), and \(O_{\mathbb P}(n)\) on the full array.
The same estimates hold after compression, with no independence needed between the compressed triangles.
This provides the additional positive logarithmic tail bounds for the paired basis.
The individual diagonal copies, ordinary determinant and free comparison remain those on \(W\).

There is still a fixed number of level-independent site factors and bounded-degree channel coefficients, so the level comparison and two rank reductions give the same local area conclusion up to an additive scalar.
Use the same compact exhaustion and further subsequence argument, with the comparison allowance tending to zero sufficiently slowly to make its irregular sites negligible.
The [centered kernel bound](Yin_C_F0510_v1.md#centering) then gives the claimed centered local norms, their moments and the passage to the weak limit by the Laplacian.
Integrating the conditional probabilities returns the result for the physical laws.
The mean probabilities converge by boundedness on each bounded continuous test.

## Current assessment

[Selected decision](#decision-rotated-limit-reviewed)

## Assessment history

### Decision rotated-limit-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T13:08 |
| status | open |
| reason | The proposed argument keeps the whole pair records, tests the drives jointly with the masks, and eliminates the two measurements at a single return. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Component limit](#statement) | Two components at unequal scales, arbitrary (D-trunc) and flags, including the uniformly nondegenerate planar case. |
| argument | [Variable variances](#argument) | Completion of the marginal variances for the linear estimates and direct covariance on paths. |
| argument | [Active slots](#reference) | Both ordered components and the original signed reference. |
| argument | [Candidates and drives](#positions) | Transverse primary choices with a joint lower bound on the mask and drive coefficients. |
| argument | [Two measurements](#measurements) | Prescribed responses at a common exchange, the first row of the inverse and the affine prediction. |
| argument | [Spectral conclusion](#probe) | Probe recovery, the inverse directions and the volume comparison on the original letters. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | The fixed realization question. |
| dependency | [the fixed affine realization](Yin_C_F0751_v1.md#statement) | The realization, free value and common phase comparison for one component. |
| support | [the Hermitian array hypotheses](../tasks/Yin_T_F0013_v2.md#input-model) | Array normalization and diagonal condition. |
| dependency | [ordinary potential example](Yin_C_F0751_v1.md#example) | Divergence possible in the included one-component case. |
| dependency | [component observation proof](Yin_C_F0752_v1.md#statement) | Ordered observations with two components. |
| dependency | [two stretches in (3)](Yin_C_F0753_v1.md#statement) | Recovery and response under joint drive stretches. |
| dependency | [vector estimates with normalized marginals](Yin_C_F0710_v1.md#statement) | Whole-pair covariances and restrictions for the normalized auxiliary letters. |
| dependency | [ordered augmented and profile estimates](Yin_C_F0752_v1.md#records) | Application to projected rows and tables. |
| dependency | [oriented simple path proof](Yin_C_F0752_v1.md#triangles) | Covariance lower bounds on the actual paths. |
| dependency | [the conditional paths](Yin_C_F0751_v1.md#diagonal) | Subsequence and drift choices. |
| dependency | [the two scales](Yin_C_F0749_v1.md#statement) | Selecting the common reference. |
| dependency | [the common-phase direction calculation](Yin_C_F0751_v1.md#directions) | Reference and triangular changes. |
| dependency | [the enlarged paired algebra](Yin_C_F0722_v1.md#algebra) | Extra generators and opposite orders. |
| dependency | [repeated marked sum with a terminal selector in each middle map](Yin_C_F0746_v1.md#middle) | Middle maps, reverse and exterior supports. |
| dependency | [actual Gaussian border and the initial inverse](Yin_C_F0751_v1.md#sites) | The actual inverse, nullities, cuts and exposure order. |
| dependency | [the original prescription](Yin_C_F0751_v1.md#response) | The one-component letter in mixed tests. |
| dependency | [weighted candidate sampling (3)](Yin_C_F0713_v1.md#records) | The candidate law, two separated directions and Boolean exchanges. |
| dependency | [second-scale interval choice](Yin_C_F0749_v1.md#compatibility) | Narrowing the designated gaps while preserving lower fractions. |
| dependency | [grouped drive prescription](Yin_C_F0753_v1.md#drives) | Joint parameters with two matrix targets and actual supports. |
| dependency | [two ordered response calculation](Yin_C_F0713_v1.md#equations) | The pair of physical rows and columns. |
| dependency | [positive probability at a prescribed level](Yin_C_F0751_v1.md#point) | Common grouped positions, the Boolean estimate and returns. |
| dependency | [rotated coefficient calculation](Yin_C_F0732_v1.md#weights) | Eliminating the two measured quantities without dividing by the small weight. |
| dependency | [common contraction estimate](Yin_C_F0720_v1.md#statement) | Using both affine columns at the replacement leaf. |
| dependency | [single-tuple argument](Yin_C_F0751_v1.md#probe) | Paired multilinear polynomials and the original unit balls. |
| dependency | [active inverse correction](Yin_C_F0751_v1.md#corner) | Regaining the prescribed directions and order of choices. |
| dependency | [the volume comparison on the original letters](Yin_C_F0751_v1.md#limit) | Compression, the enlarged paired center and integration. |
| dependency | [centered kernel bound](Yin_C_F0510_v1.md#centering) | Disk convergence and uniform bounds. |

### Decision rotated-limit-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T13:16 |
| status | proved |
| reason | The independent review verifies the auxiliary variance normalization, joint drive stretches, two physical measurements at one return and passage through the active comparison. The conclusion includes (3) and retains the component hypotheses at unrestricted approaches to a line. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Component limit](#statement) | Two components at unequal scales, arbitrary (D-trunc) and flags, including the uniformly nondegenerate planar case. |
| argument | [Variable variances](#argument) | Completion of the marginal variances for the linear estimates and direct covariance on paths. |
| argument | [Active slots](#reference) | Both ordered components and the original signed reference. |
| argument | [Candidates and drives](#positions) | Transverse primary choices with a joint lower bound on the mask and drive coefficients. |
| argument | [Two measurements](#measurements) | Prescribed responses at a common exchange, the first row of the inverse and the affine prediction. |
| argument | [Spectral conclusion](#probe) | Probe recovery, the inverse directions and the volume comparison on the original letters. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | The fixed realization question. |
| dependency | [the fixed affine realization](Yin_C_F0751_v1.md#statement) | The realization, free value and common phase comparison for one component. |
| support | [the Hermitian array hypotheses](../tasks/Yin_T_F0013_v2.md#input-model) | Array normalization and diagonal condition. |
| dependency | [ordinary potential example](Yin_C_F0751_v1.md#example) | Divergence possible in the included one-component case. |
| dependency | [component observation proof](Yin_C_F0752_v1.md#statement) | Ordered observations with two components. |
| dependency | [two stretches in (3)](Yin_C_F0753_v1.md#statement) | Recovery and response under joint drive stretches. |
| dependency | [vector estimates with normalized marginals](Yin_C_F0710_v1.md#statement) | Whole-pair covariances and restrictions for the normalized auxiliary letters. |
| dependency | [ordered augmented and profile estimates](Yin_C_F0752_v1.md#records) | Application to projected rows and tables. |
| dependency | [oriented simple path proof](Yin_C_F0752_v1.md#triangles) | Covariance lower bounds on the actual paths. |
| dependency | [the conditional paths](Yin_C_F0751_v1.md#diagonal) | Subsequence and drift choices. |
| dependency | [the two scales](Yin_C_F0749_v1.md#statement) | Selecting the common reference. |
| dependency | [the common-phase direction calculation](Yin_C_F0751_v1.md#directions) | Reference and triangular changes. |
| dependency | [the enlarged paired algebra](Yin_C_F0722_v1.md#algebra) | Extra generators and opposite orders. |
| dependency | [repeated marked sum with a terminal selector in each middle map](Yin_C_F0746_v1.md#middle) | Middle maps, reverse and exterior supports. |
| dependency | [actual Gaussian border and the initial inverse](Yin_C_F0751_v1.md#sites) | The actual inverse, nullities, cuts and exposure order. |
| dependency | [the original prescription](Yin_C_F0751_v1.md#response) | The one-component letter in mixed tests. |
| dependency | [weighted candidate sampling (3)](Yin_C_F0713_v1.md#records) | The candidate law, two separated directions and Boolean exchanges. |
| dependency | [second-scale interval choice](Yin_C_F0749_v1.md#compatibility) | Narrowing the designated gaps while preserving lower fractions. |
| dependency | [grouped drive prescription](Yin_C_F0753_v1.md#drives) | Joint parameters with two matrix targets and actual supports. |
| dependency | [two ordered response calculation](Yin_C_F0713_v1.md#equations) | The pair of physical rows and columns. |
| dependency | [positive probability at a prescribed level](Yin_C_F0751_v1.md#point) | Common grouped positions, the Boolean estimate and returns. |
| dependency | [rotated coefficient calculation](Yin_C_F0732_v1.md#weights) | Eliminating the two measured quantities without dividing by the small weight. |
| dependency | [common contraction estimate](Yin_C_F0720_v1.md#statement) | Using both affine columns at the replacement leaf. |
| dependency | [single-tuple argument](Yin_C_F0751_v1.md#probe) | Paired multilinear polynomials and the original unit balls. |
| dependency | [active inverse correction](Yin_C_F0751_v1.md#corner) | Regaining the prescribed directions and order of choices. |
| dependency | [the volume comparison on the original letters](Yin_C_F0751_v1.md#limit) | Compression, the enlarged paired center and integration. |
| dependency | [centered kernel bound](Yin_C_F0510_v1.md#centering) | Disk convergence and uniform bounds. |
| review | [Independent review](../audits/reviews/Yin_R_F0758_v1.md#finding) | Independent review of convergence under the rotated component conditions and uniformly nondegenerate planar covariances. |
