---
author: Yin
---

# Two transverse directions of change without a common slope

<a id="statement"></a>
## A covariance condition on dependent components

For [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) use (1) and the component, independence and diagonal assumptions of [the oblique direction comparison](Yin_C_F0711_v1.md#statement).
Thus a physical strict upper entry has the form
\[
           c_+ y_+ + {\rm i} c_- y_- ,\qquad
                   c_+^2+c_-^2=1 ,
\]
where the real vector \(y\) has centered components of second moment \(1/n\) satisfying (L-off).
The deterministic real coefficients are common to one letter at each size, and a single component is allowed with the other one absent.
The two components at one pair can be dependent.
Retain only the first inequality of (2) there, in the coordinates present, for each letter outside \(o(n^2)\) strict upper positions,
\[
                     \mathbb E yy^{\mathsf T}\succeq c_* I/n           \tag{1}
\]
with a fixed \(c_*>0\).
No conditional variance, directional or support hypothesis is needed.
In particular there is no nonvanishing rate requirement on either coefficient.

Then for the fixed affine realization with injective \(Q(s)\) at the free standard semicirculars, the empirical eigenvalue probabilities of
\[
                R_n=D(W)-C(W)Q(W)^\dagger B(W)
\]
converge weakly in probability under every coupling over sizes to the Brown probability of \(D(s)-C(s)Q(s)^{-1}B(s)\), using the affiliated inverse and normalized output trace.
Every size is included and eigenvalues have algebraic multiplicities.
The mean probabilities converge weakly.
Logarithmic potentials centered by their respective unit disk averages converge in probability in local \(L^p\), \(1\le p<\infty\), with convergence to zero of every positive finite moment of each centered disk norm error.

<a id="argument"></a>
<a id="setup"></a>
## The fixed comparison to be tested

All convergence and moment assertions here test the laws at individual sizes against deterministic limits.
Realize the size samples independently before conditioning on an entire sequence of diagonal data, which preserves those laws.
Condition on the diagonal data as in [the reference argument](Yin_C_F0711_v1.md#reference), using just the exact signs off the diagonal and the finite-value assumption on the negative component diagonal.
Take the fixed signs, positive classes and vanishing shifts along the indicated conditional subsequences.
The original letters \(W\) satisfy the independent array assumptions there, since the upper variances add pointwise with the squared coefficients and the diagonal values are now deterministic.
Use the [reference signs and coefficients](Yin_C_F0709_v1.md#reference) of largest component modulus.
We may discard an identically zero coefficient's component after taking subsequences with fixed zero sets, including its diagonal data when forming the new partition.
For the empty active set the empty comparison there applies.

Use the [full algebra and factorization (5)](Yin_C_F0709_v1.md#algebra) on all retained components with their own signs, with both markers on the reference component.
This is the deterministic coefficient construction.
Use one designated site class for both cuts as there.
The [volume and degree comparison (6)](Yin_C_F0709_v1.md#center) needs only the actual signs on the final complement and the individual tail estimates besides those on the original letters.
The fixed channel system has order \(d=m+3q\) and its doubled order is \(d'=2d\).
Apply the [entry vector estimates](Yin_C_F0710_v1.md#statement) to the components after their shifts.
Their joint complex covariance has the stated lower bound because the real components in (1) acquire only diagonal unitary phases and the letters are independent.
The initial restrictions, translations, actual rank border, nullity test and the two uses of the probes are exactly those in [the sampling argument](Yin_C_F0709_v1.md#sample), with the whole vectors retained on the fresh rectangles.
We change the construction of the marks and the prescription of the response.
For a single retained component the original argument applies directly with the scalar law of that component and the entry vector estimates on the whole tuple, using the same signed increments and resampling whole vectors in the interpolation test.

For any term marked on a letter with two components, write the physical upper entry as
\[
           \chi (a x+{\rm i} b y),\qquad
            \chi\in\{1,{\rm i}\},\quad a,b\in\mathbb R,\quad
                |a|\ge 1/\sqrt2,\quad a^2+b^2=1 .
\]
Here \((x,y)\) is a signed permutation of the normalized real components.
When the imaginary component is largest, take \(\chi={\rm i}\), \(x=y_-\), \(y=-y_+\), \(a=c_-\), \(b=c_+\).
In either case \(\tau=\chi^2\) is the reference transpose sign.
With \(A\) the corresponding original noise coefficient, the two marked factors in the required product are both
\[
                          N=a\operatorname{diag}(A,\tau A^{\mathsf T}).
                                                                         \tag{2}
\]
Every other factor uses the enlarged component list, even when \(b\) is small.

<a id="records"></a>
## Two well separated directions on the primary rows

Use the following version of [squared difference sampling](Yin_C_F0441_v1.md#sampling).
Write \(Y=(x,y)\) in this paragraph.
Choose a deterministic \(u_n\downarrow0,\ u_n\ge n^{-1/4}\) slowly enough to have \(n\mathbb E\|Y\|^2\mathbf1_{\{\|Y\|>u_n\}}=o(1)\) uniformly off \(o(n^2)\) pairs, by the vector tail estimate from (L-off).
Use only positions with this bound and (1).
For independent copies \(Y,Y'\), put \(D=Y-Y'\) and
\[
             L=\mathbb E\|D\|^2\mathbf1_{\{\|D\|\le2u_n\}}
                                   =(4+o(1))/n .
\]
The deleted tail is bounded by eight times the vector tail at \(u_n\).
Draw the two copies with density \(\|D\|^2\mathbf1_{\{\|D\|\le2u_n\}}/L\) against their product law, then a fair endpoint \(Y^1\).
Its law \(\mu^1\) satisfies \(\mu^1\le(4u_n^2/L)\mu\), where \(\mu\) is the original law.
Take \(p_n=b_n/n\) with \(b_n\to\infty,\ b_n\le(\log n)/4\), \(p_n\le L/(4u_n^2)\) uniformly, and an independent \(Y^0\) of law \((\mu-p_n\mu^1)/(1-p_n)\).
Use the two candidates with an independent Bernoulli mark of probability \(p_n\), keeping records independent across pairs.

For fixed constants \(\gamma,\kappa>0\) and every real unit vector \(v\), the difference \(Z=Y^1-Y^0\) satisfies
\[
       \Pr\{\gamma/\sqrt n\le\|Z\|\le 2n^2,\
                           |v^{\mathsf T} Z|\ge\gamma\|Z\|\}
                                                        \ge\kappa       \tag{3}
\]
on every retained pair for all large sizes.
Indeed under the weighted law,
\[
   \mathbb E_{\rm wt}|v^{\mathsf T}D/\|D\||^2
       \ge (2c_*-o(1))/(nL).
\]
Thus a fixed positive fraction has \(|v^{\mathsf T} D|\ge c_1\|D\|\) for some \(c_1>0\).
The weighted probability of \(\|D\|<\eta/\sqrt n\) is at most \(\eta^2/(nL)\).
The weighted probability of \(\max(\|Y\|,\|Y'\|)>M\|D\|\) is at most \(4/(M^2 n L)\).
Also \(\Pr\{\|Y^0\|>M/\sqrt n\}\le4/M^2\).
Choose \(\eta\) small and \(M\) large so a fixed positive fraction survives.
At least one endpoint then has distance from \(Y^0\) in projection on \(v\) at least \(c_1\|D\|/2\), and both distances in norm are at most \((M+M/\eta)\|D\|\).
Taking the fair endpoint proves (3).

Take four disjoint nearly equal pools within the designated class, ordered within that class by the original increasing indices with each center pool before its leaf pool, as in [the two cuts](Yin_C_F0711_v1.md#sample).
Use (3) on the first coordinate in the secondary cut.
In the primary cut use a fixed finite \(\gamma/4\)-net of real unit vectors.
For every good center apart from \(o(n)\) rows with many discarded positions, a fixed positive fraction of its leaf pool passes each indicated test, with probability tending to one simultaneously.
Indeed this follows by the exponential lower tail for independent indicators within a row and a union over the net and centers, before removing unavailable sites.
Losing \(o(n)\) sites to the reserved interval, omissions and projection tests preserves these bounds with smaller constants.
For a secondary eligible pair the physical increment
\[
             d_l=\chi(a r_l+{\rm i} b s_l),\qquad (r_l,s_l)=Z_l ,
\]
has \(|d_l|\ge\gamma^2/\sqrt{2n}\), where the center index is suppressed.
The increments for a removal carry the negative of both real coordinates.

In each good primary row split the eligible positions into two disjoint pools of linear size such that any two differences, one from each, satisfy
\[
      |\det(Z_l,Z_{l'})|\ge c_2\|Z_l\|\,\|Z_{l'}\|                     \tag{4}
\]
for a fixed \(c_2>0\), with the norm bounds of (3).
Indeed cover the directions of the vectors with these norm bounds by finitely many caps of radius \(\gamma/8\).
One cap contains a fixed positive fraction.
Take a net point within \(\gamma/4\) of a normal to the central direction of this cap.
The vectors passing (3) for that net point make a transverse second pool, with (4) by the triangle inequality.
Take these choices before the final marks.
Expose the other marks as in the two-cut argument.
The full records on the chosen edges already specify the two candidates in **both** coordinates.
The remaining marks are product Bernoulli variables.
The degree tests with lower and upper bounds fixed multiples of \(b_n\) hold on a positive fraction of centers in each cut with probability tending to one, requiring both primary pools to pass.
This follows as in the two-cut argument by the conditional binomial variance bound.

In the primary selection choose each Boolean position to consist of one exchange in each pool of its row, performed together.
This preserves the [positive probability box selection](Yin_C_F0630_v1.md#grids).
Indeed after choosing a tuple of good primary rows with positive retained probability, condition by averaging on their degrees in each pool and the remaining ordered marks.
On each row the first fixed number of positions in the two uniform orders use independent uniform injections into the two remaining alphabets of size at least a fixed multiple of \(n\).
Both pools have enough marks since \(b_n\to\infty\).
Replace the injections by independent pairs of symbols with collision loss \(O(1/n)\).
Apply the product box inequality to these **pairs** as single symbols and average over the exterior as there.
After the collision loss, both sides of each selected position therefore use distinct symbols in each pool, with the same positive lower bound up to fixed constants for the common exterior mass.
The calculation works on each of the fixed number of rows with the same finite labels as before.
The rank cost is per center and the degree in primary variables uses just the affected rows and columns, including for two simultaneous exchanges.
The [grouping at both maxima](Yin_C_F0624_v1.md#selection) still takes disjoint nonempty groups of these positions with signs of the changes fixed by their corners.
All support sizes are bounded independently of \(n\).

<a id="drives"></a>
## Prescribing two matrices with one set of axis parameters

For each grouped primary axis use the two scalar drives \(r_l,s_l\) from all its changed leaves, with the actual signs.
Each drive is supported on that axis, and different axes have disjoint supports.
The two drives on one axis have joint least stretch at least \(c_3/\sqrt n\) for a fixed \(c_3>0\).
Indeed retain just two rows in (4), divide each row by its norm, and use the determinant bound and the bounded norm of the resulting two-row matrix.
The dropped rows can only increase the least stretch.
The entire family of drives has the same lower bound.

In the [identity prescription with two extra leaf equations](Yin_C_F0706_v1.md#responses), use one matrix of solution columns for the drive \(r\) on an axis and one for the drive \(s\) on that axis.
Each uses the doubled physical order \(d'=2d\) and a scalar drive times the channel identity.
Let \(K\) be a listed middle map in that prescription.
We claim that with the **same scalar parameter on both matrices of each axis**, one can prescribe either
\[
                         (K,0)\qquad\text{or}\qquad(0,K)               \tag{5}
\]
at the secondary center, separately, with the prescribed homogeneous conditions and two extra matrix equations of the comparison.
The estimate is with the usual exceptional rows and reverse average.
Here are the changes needed in the proof.

* Take the full list of two targets per middle list element in (5).
  For the [directional count](Yin_C_F0696_v1.md#correction) use \(q'=2(d')^2\) output entries per axis and \(D'=Bq'\) for \(B\) axes.
  Apply the [fixed-row estimate on identity drives](Yin_C_F0695_v1.md#drives) first to the \(2B\) separate scalar columns of drives, using their joint least stretch and the actual sparse projection bound.
  The result controls the scalar action on each target in each of the two individual positions in each axis.
  Indeed the weighted combination of the forces is a linear combination of all \(2B\) drives, so projection and least stretch recover every coefficient.
  The positive images control the drift images of the list in (5) component by component by the same first-noise calculation.
  This proves (3) of the directional count with the new list and repeated left action on both copies.
* Vectorize each pair of matrices as **one** output of dimension \(q'\) for the corresponding axis parameter.
  Impose the common rows, coordinate deletions and the \(s_1\) extra rows on these \(B\) parameters.
  Use \(B\ge q'+s_0+m_0+s_1\) with the counts of that prescription.
  A failure gives its equation (4) with one row on \(q'\) coordinates, normalized on one target (5).
  Subtract a multiple of that target in each of the \(B\) axes.
  As before this gives \(B\) exact equations at that site with at most \(q'-1+s_0+m_0+s_1\) new scalar parameters.
  The scalar sizes of the corrections are still less than \(e^{-128(\log n)^3}\).
  Choices of deletions can be fixed on a positive fraction of the failing sites.
* For [the cross rectangle](Yin_C_F0696_v1.md#rectangle) and [the old variable bound (6)](Yin_C_F0696_v1.md#count), all equations on the repeated physical copies are kept.
  The old repeated operator now acts on the \(D'\) entries at each site, with the same sublinear nullity condition since the repeat count is fixed.
  Each corrected image lies in the span supplied by the directional count, and the extra leaf rows involve only uncorrected sites.
  Thus the old dimension saving is \(B-q'+1-s_0-m_0-s_1\ge1\) per corrected site before the small losses.
  The variable list and precision estimates use the same sizes after substitution of \(D',q'\), taking the two drives as old data.
  The [entry vector version of the interpolation](Yin_C_F0710_v1.md#observation) applies with whole independent pairs in the fresh rectangle and arbitrary fixed exponential rate before set counts.
  The two additional rows use the actual two secondary leaves and fixed combinations of the two matrices on each axis.
  Their coefficients involve only the selected records and common channel and scalar parameters.
  The [reverse weight count for a whole vector](Yin_C_F0711_v1.md#sample) therefore applies, because those records lie outside the fresh rectangle.
  The common equations at the alternative precede its secondary choice as in that proof.

This proves (5) at cost \(e^{129(\log n)^3}\) for bounded expressions, taking the finite union for the two choices.
In particular we do not impose equality between parameters by adding \(B\) further constraints to the old count.

<a id="equations"></a>
## Eliminating the two measured terms at one leaf

Use the [two ordered responses](Yin_C_F0698_v1.md#observation) and notation for the physical probes, with the initial slots and changes from the sampling argument.
Write \(h\) for the primary center in this calculation.
For the given multilinear polynomial on the base member put
\[
  U_l=\sum_\alpha p_\alpha y_{\alpha,h}^{\mathsf T}
                                A(K^-)^{\mathsf T} A x_{\alpha,l},
       \qquad
  V_l=\sum_\alpha p_\alpha y_{\alpha,l}^{\mathsf T} A K^+ A x_{\alpha,h}.
\]
The two symbols here denote scalar values at leaves.
At the alternative the primary row and column use the physical weights
\(\chi(a r+{\rm i} b s)\) and \(\bar\chi(a r-{\rm i} b s)\) with complex-linear extension in the axis parameters.
Under the first prescription of (5) the targets for \(\alpha_0 G I_i,\pi_i G\beta_0\) in (6) there are
\[
                 \chi a A(K^-)^{\mathsf T},\qquad \bar\chi a K^+A .
\]
Under the second they are \({\rm i}\chi b A(K^-)^{\mathsf T},-{\rm i}\bar\chi b K^+A\).
In both tests impose the two zero matrix rows on the actual secondary leaves and the common Boolean conditions.
The primary forms annihilated there use the physical linear combinations of the two drives.
The two tests may use different vectors of parameters and are applied at the same pair of members.

Use \(g_0=n/(\log n)^6\) and \(t\) the height difference of [the disk calculation](Yin_C_F0698_v1.md#selection).
For a successful secondary exchange with oriented differences \(d_l,d_{l'}\), the two resolvent identities and Boolean estimate now bound both sums over \(e=l,l'\) of
\[
       \chi a d_e U_e+\bar\chi a\bar d_e V_e,\qquad
           {\rm i}\chi b d_e U_e-{\rm i}\bar\chi b\bar d_e V_e
\]
in modulus by \(e^{t+8g_0}\).
Indeed the primary targets in each term multiply the forward and reflected secondary weights respectively, as in the [phase calculation](Yin_C_F0711_v1.md#phase).
The prescribed vector norm costs \(e^{o(g_0)}\) and the two height bounds before applying it have sum at most \(e^{t+5g_0}\) as in the disk calculation.
This uses the original products before bounding either summand.
Use the union of the two prescription exceptions at the required area tolerance.

Divide the first expression by \(\tau a\) and the second by \({\rm i}\tau\), at bounded cost.
With
\[
          L_e=U_e+V_e,\qquad T_e=b(U_e-V_e)
\]
the two resulting expressions at leaf \(e\) are the two entries of
\[
           H_e\binom{L_e}{T_e},\qquad
           H_e=\begin{pmatrix}a r_e&{\rm i}s_e\\
                             {\rm i} b^2 s_e&a r_e\end{pmatrix},
                  \qquad \det H_e=|d_e|^2 .                           \tag{6}
\]
Here \(r_e,s_e\) are the real signed candidate differences of that exchange.
This follows by inserting \(d_e=\chi(a r_e+{\rm i} b s_e)\) and using \(\bar\chi^2=\chi^2=\tau\).
In particular no division by \(b\) has occurred.
The chosen secondary pairs have \(\|H_e\|\le Cn^2\) and \(\|H_e^{-1}\|\le C'n^3\) by (3) and their first-coordinate test.
Writing \((\lambda,\mu)\) for the first row of \(-H_l^{-1}H_{l'}\) gives
\[
                    |L_l-\lambda L_{l'}-\mu T_{l'}|
                                              \le e^{t+10g_0}.         \tag{7}
\]
Both coefficients are prescribed by the candidates and the ordered exchange, independently of the level, probes and other marks.

<a id="prediction"></a>
## A scalar prediction on doubled site indices

Here we give the precise use of the positive member and incidence arguments with (7).
Use the same finite residue of the actual border width on all compared stars.
The forward and reverse changes affect only the same star rows and columns as in [the positive section proof](Yin_C_F0703_v2.md#disk), even when several leaves are changed together.
Thus the degree and equal-width tests there are unchanged.
Take the fixed number of primary axes required above, with enough initial positions to allow the Boolean grouping.
The positive box construction just proved retains a fixed positive mass on the secondary product.
Take the two reverse tolerances small relative to that lower bound and the desired relative area loss.
The [return estimate](Yin_C_F0630_v1.md#returns) then yields at least a fixed positive multiple of \(n b_n\) ordered marked pairs at one member, with the replacement leaves in a common pool \(J_0\) of size \(O(\log n)\).
Both prescriptions have been required at those same alternatives.
As in the disk argument the relative area bound per return gives at least half the pairs passing (7) outside the required small relative area.
The primary row representations are unchanged since they use the full physical rows and the exterior factors from the enlarged algebra.

Apply [the prescribed-coordinate incidence theorem](Yin_C_F0635_v1.md#statement) in dimension one on \(N=2n\) indices.
Keep all actual centers and leaves in the first \(n\) indices, with no edges incident to the others.
Use the scalar list \(L_v\) there and \(T_v\) on indices \(n+v\), setting unneeded entries to zero.
Both expressions have the common cleared denominator and degree \(O(n)\) by the cofactor bounds of the disk calculation.
For each candidate replacement use the vector with entries \(\lambda,\mu\) at \(l',n+l'\).
At each pair there are at most a polynomial number of candidates, and the retained one uses the common pool \(J_0\cup(n+J_0)\).
The test concerns a prescribed graph and menus before the marks, and applies simultaneously to all these retentions.
Use \(b_N=2b_n\le \log N\), a correspondingly smaller fixed marked fraction, the full scalar direction space and the exponents \(1/100\) for the pool and grid.
Take \(A=7\) in its logarithmic parameter so \(N/(\log N)^7=o(g_0)\).
The first incidence test is automatic and the second is (7).
Thus (3) of that theorem gives the required estimates on sets of at least \(\eta n\) actual leaves for a fixed \(\eta>0\), after a further \(o(1)\) relative area loss.
The dimensions are at most \((2n)^{2/100}\) and there are at most \(O((2n)^{2/100})\) pairs of sets and spaces per disk.
The logarithmic menu cost stays \(O(n\log n)\).
In particular the bound is at most \(e^{t+20g_0}\) for the requested scalar
\(\tau a^2 L_l\), which is precisely the expression with (2) in the two ordered responses.
The second half of the indices is used only for the predictors.

<a id="limit"></a>
## Transfer to the full array

Use [the leaf operator and probe estimates](Yin_C_F0703_v2.md#disk) with the required scalar just obtained.
The constant factor \(2^{2/100}\) in dimension preserves both the sparse bound \(k'+1\le m_n\) and \(k'\log n=o(g_0)\).
All recovery estimates there are on the original indices.
They apply by the [vector observation statement](Yin_C_F0710_v1.md#statement) and the same original force projections.
The two exterior factors and the middle map meet the required memberships by the full algebra construction.
No individual estimate on \(U_l\) or \(V_l\) is used.
The [coefficient calculation](Yin_C_F0703_v2.md#derivative) has the original signed factor (2), and the reverse direction can be expanded in the finite list as before.
The uniform degree bounds and finite menus therefore give the same estimate with logarithmic cost \(400 g_0\) on the initial unit balls.

Finally use [the two ranks and limit on the actual letters](Yin_C_F0709_v1.md#limit).
The original letters are independent under the conditional laws and all singular tests there are either on those letters or marginal upper tails of individual components.
The actual \(Q(W)\) and full inverse system give the nullity schedules as there since the transpose errors are on the excluded diagonal sites.
The restricted component matrices have exact transpose signs on the final real complement.
The combined determinant (6) of the volume comparison thus has the original retained volumes and receives the same \(o(n)\) logarithmic estimate on its maximum.
This proves the local area assertion up to a scalar and the stated weak and centered limits as in the cited proof, returning to the original probabilities.

## Current assessment

[Selected decision](#decision-two-drives-reviewed)

## Assessment history

### Decision two-drives-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T07:33 |
| status | open |
| reason | The proposed comparison uses two transverse primary increments per Boolean position and eliminates the two leaf terms at the physical secondary scale. Its rank count and prediction transfer await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Covariance condition](#statement) | All stated conclusions under (1), with arbitrarily small summand coefficients. |
| argument | [Proof](#argument) | Whole proof for paired drives and scalar leaf predictions. |
| support | [Candidate differences](#records) | Two separated primary pools, simultaneous exchanges and the secondary scale. |
| support | [Axis parameters](#drives) | Two prescribed matrix responses per axis, correction and interpolation. |
| support | [Leaf equation](#equations) | The two actual observations and scalar elimination without loss from the smaller coefficient. |
| support | [Incidence](#prediction) | Prescribed predictors on doubled indices with the original leaves. |
| support | [Limit](#limit) | Transfer to the original inverse, weights and convergence. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Full-size evaluation including singular denominators. |
| dependency | [the oblique direction comparison](Yin_C_F0711_v1.md#statement) | Coefficient and entry model without its directional requirement. |
| dependency | [the reference argument](Yin_C_F0711_v1.md#reference) | Conditional projection and treatment of the diagonals. |
| dependency | [reference signs and coefficients](Yin_C_F0709_v1.md#reference) | Reference signs and substitution. |
| dependency | [full algebra and factorization (5)](Yin_C_F0709_v1.md#algebra) | Both markers in the reference component and the full word list. |
| dependency | [volume and degree comparison (6)](Yin_C_F0709_v1.md#center) | Actual diagonal copies and the quantitative determinant comparison. |
| dependency | [vector observation statement](Yin_C_F0710_v1.md#statement) | Observation estimates for jointly varying coordinates. |
| dependency | [the sampling argument](Yin_C_F0709_v1.md#sample) | Physical slots, projections and nullity bounds. |
| dependency | [squared difference sampling](Yin_C_F0441_v1.md#sampling) | Construction of records with independent Bernoulli marks. |
| dependency | [reverse weight count for a whole vector](Yin_C_F0711_v1.md#sample) | Ordered cuts, old data and averaging over the two leaves. |
| dependency | [positive probability box selection](Yin_C_F0630_v1.md#grids) | Product words and the positive lower bound. |
| dependency | [grouping at both maxima](Yin_C_F0624_v1.md#selection) | Finite grouping using both polynomial lists. |
| dependency | [identity prescription with two extra leaf equations](Yin_C_F0706_v1.md#responses) | Corrections at a site with a designated class. |
| dependency | [directional count](Yin_C_F0696_v1.md#correction) | The dual count for failures before correcting the list. |
| dependency | [fixed-row estimate on identity drives](Yin_C_F0695_v1.md#drives) | Least stretch for separate forces and scalar rows. |
| dependency | [the cross rectangle](Yin_C_F0696_v1.md#rectangle) | Full repeated columns and containment of the correction. |
| dependency | [the old variable bound (6)](Yin_C_F0696_v1.md#count) | Eliminating all but the stated number of old parameters. |
| dependency | [entry vector version of the interpolation](Yin_C_F0710_v1.md#observation) | Uniform interpolation test with the entire entry vector. |
| dependency | [two ordered responses](Yin_C_F0698_v1.md#observation) | The two targets, Boolean forms and two orders of the resolvent identity. |
| dependency | [the disk calculation](Yin_C_F0698_v1.md#selection) | Heights, normalization and degree bounds. |
| dependency | [phase calculation](Yin_C_F0711_v1.md#phase) | How the two secondary weights enter a contraction. |
| dependency | [the leaf operator and probe estimates](Yin_C_F0703_v2.md#disk) | Common event, finite menu, averaging and operator estimates. |
| dependency | [return estimate](Yin_C_F0630_v1.md#returns) | The common member with a logarithmic replacement pool. |
| dependency | [the prescribed-coordinate incidence theorem](Yin_C_F0635_v1.md#statement) | Arbitrary graph and scalar direction applied on doubled indices. |
| dependency | [coefficient calculation](Yin_C_F0703_v2.md#derivative) | Restoring initial derivatives and eliminating the floor. |
| dependency | [the two ranks and limit on the actual letters](Yin_C_F0709_v1.md#limit) | Stack, final compression and transfer to the centered measures. |

### Decision two-drives-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T07:40 |
| status | proved |
| reason | The independent review verifies the two transverse pools, the saving per corrected site for a paired response, the determinant of the two scalar equations and the predictor indices. The proof explicitly makes the one-size law reduction before conditioning. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Covariance condition](#statement) | All stated conclusions under (1), with arbitrarily small summand coefficients. |
| argument | [Proof](#argument) | Whole proof for paired drives and scalar leaf predictions. |
| support | [Candidate differences](#records) | Two separated primary pools, simultaneous exchanges and the secondary scale. |
| support | [Axis parameters](#drives) | Two prescribed matrix responses per axis, correction and interpolation. |
| support | [Leaf equation](#equations) | The two actual observations and scalar elimination without loss from the smaller coefficient. |
| support | [Incidence](#prediction) | Prescribed predictors on doubled indices with the original leaves. |
| support | [Limit](#limit) | Transfer to the original inverse, weights and convergence. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Full-size evaluation including singular denominators. |
| dependency | [the oblique direction comparison](Yin_C_F0711_v1.md#statement) | Coefficient and entry model without its directional requirement. |
| dependency | [the reference argument](Yin_C_F0711_v1.md#reference) | Conditional projection and treatment of the diagonals. |
| dependency | [reference signs and coefficients](Yin_C_F0709_v1.md#reference) | Reference signs and substitution. |
| dependency | [full algebra and factorization (5)](Yin_C_F0709_v1.md#algebra) | Both markers in the reference component and the full word list. |
| dependency | [volume and degree comparison (6)](Yin_C_F0709_v1.md#center) | Actual diagonal copies and the quantitative determinant comparison. |
| dependency | [vector observation statement](Yin_C_F0710_v1.md#statement) | Observation estimates for jointly varying coordinates. |
| dependency | [the sampling argument](Yin_C_F0709_v1.md#sample) | Physical slots, projections and nullity bounds. |
| dependency | [squared difference sampling](Yin_C_F0441_v1.md#sampling) | Construction of records with independent Bernoulli marks. |
| dependency | [reverse weight count for a whole vector](Yin_C_F0711_v1.md#sample) | Ordered cuts, old data and averaging over the two leaves. |
| dependency | [positive probability box selection](Yin_C_F0630_v1.md#grids) | Product words and the positive lower bound. |
| dependency | [grouping at both maxima](Yin_C_F0624_v1.md#selection) | Finite grouping using both polynomial lists. |
| dependency | [identity prescription with two extra leaf equations](Yin_C_F0706_v1.md#responses) | Corrections at a site with a designated class. |
| dependency | [directional count](Yin_C_F0696_v1.md#correction) | The dual count for failures before correcting the list. |
| dependency | [fixed-row estimate on identity drives](Yin_C_F0695_v1.md#drives) | Least stretch for separate forces and scalar rows. |
| dependency | [the cross rectangle](Yin_C_F0696_v1.md#rectangle) | Full repeated columns and containment of the correction. |
| dependency | [the old variable bound (6)](Yin_C_F0696_v1.md#count) | Eliminating all but the stated number of old parameters. |
| dependency | [entry vector version of the interpolation](Yin_C_F0710_v1.md#observation) | Uniform interpolation test with the entire entry vector. |
| dependency | [two ordered responses](Yin_C_F0698_v1.md#observation) | The two targets, Boolean forms and two orders of the resolvent identity. |
| dependency | [the disk calculation](Yin_C_F0698_v1.md#selection) | Heights, normalization and degree bounds. |
| dependency | [phase calculation](Yin_C_F0711_v1.md#phase) | How the two secondary weights enter a contraction. |
| dependency | [the leaf operator and probe estimates](Yin_C_F0703_v2.md#disk) | Common event, finite menu, averaging and operator estimates. |
| dependency | [return estimate](Yin_C_F0630_v1.md#returns) | The common member with a logarithmic replacement pool. |
| dependency | [the prescribed-coordinate incidence theorem](Yin_C_F0635_v1.md#statement) | Arbitrary graph and scalar direction applied on doubled indices. |
| dependency | [coefficient calculation](Yin_C_F0703_v2.md#derivative) | Restoring initial derivatives and eliminating the floor. |
| dependency | [the two ranks and limit on the actual letters](Yin_C_F0709_v1.md#limit) | Stack, final compression and transfer to the centered measures. |
| review | [Independent review](../audits/reviews/Yin_R_F0717_v1.md#finding) | Independent review of the covariance criterion using two transverse changes and paired matrix responses. |
