---
author: Yin
---

# Almost sure Brown convergence for rotating upper directions and singular samples

<a id="statement"></a>
## Rotating one or two directions per letter

Use the [Moore–Penrose convention](../tasks/Yin_T_F0012_v4.md#axis-b-operators) with the fixed affine realization of [the dependent component comparison](Yin_C_F0728_v1.md#statement).
Thus
\[
 R_n=D(W)-C(W)Q(W)^\dagger B(W),\qquad
 R_\infty=D(s)-C(s)Q(s)^{-1}B(s),
\]
of output order \(m\), with \(Q(s)\) of order \(q\) injective at the free standard semicirculars.
The free inverse may be unbounded and affiliated.
Use the [rotated upper model](Yin_C_F0731_v1.md#statement), with its normalizations and [full record assumption (1)](Yin_C_F0727_v1.md#statement).
In particular all diagonals vanish and, after a possible common deterministic diagonal unitary conjugation,
\[
 W_{j,il}=\frac{\chi_j}{\sqrt n}
                 (a_j Y_{j1,il}+{\rm i} b_j Y_{j2,il})\qquad (i<l),
 \quad |\chi_j|=1,\quad a_j^2+b_j^2=1,\quad |a_j|\ge 1/\sqrt2 .
\]
The real weights and phase are deterministic and common over the strict upper positions of the letter at that size.
One may omit the second coordinate when \(b_j=0\).
Use centered real raw components of second moment one with marginal (L-off), independent vectors on distinct pairs and independent letters.
The stacked raw vector has covariance at least \(cI\) outside \(o(n^2)\) deterministic pairs.
On each pair it has the required representation
\[
 Y=b+\eta_n Z,\qquad
 \mathbb E[Z\mid\mathcal D]=0,\qquad cI\preceq\mathbb E ZZ^{\mathsf T}\preceq CI,
 \qquad \|Z\|\le C n^{(1-\delta)/2},\qquad \eta_n\ge e^{-n^\nu}
\]
with independent records from pair to pair, the offset \(b\) measurable in \(\mathcal D\), fixed \(0\le \nu<\delta<1\) and fixed \(c,C>0\).
The offset is separate from the weights \(b_j\).
All fixed strict flags are allowed.
There is no lower bound on \(|b_j|\) or the distance of \(\chi_j\) from a real or imaginary phase.

Then under any coupling across sizes the eigenvalue probabilities of \(R_n\) converge weakly almost surely on the full sequence to the Brown probability of \(R_\infty\), counting algebraic multiplicity and using the normalized output trace.
The log potentials after subtracting their respective unit disk averages converge almost surely in all local \(L^p\), \(1\le p<\infty\).
The mean eigenvalue probabilities converge weakly and the centered norm errors on fixed disks tend to zero in every positive finite moment.

<a id="argument"></a>
<a id="directions"></a>
## The marked coefficient and the joint actions

We give the changes to the dependent component comparison.
Pass to the finitely many size subsequences with fixed number of components and fixed reference signs chosen from the larger real or imaginary part in modulus of \(\chi_j\).
All phases, weights and entry laws may vary within each of them.
The original laws on all sizes can be extended to the full records and the subsequent candidate experiments by conditional distributions given the underlying variables.
These extensions preserve the given coupling, as does undoing the unitary change for the eigenvalue and potential statements.
The physical variances are \(1/n\) by the perpendicular directions, and the marginal (L-off) estimates give the physical ones.

Use the [ordered coefficients and signed reference](Yin_C_F0722_v1.md#coefficients) at zero shift with both orders of every present component as specified in the rotated upper model.
On each compact regular chart and sheet use the same fixed coordinate changes and strict diagonal factors of \(Q^*,M_z,Q^*\), of total order \(d=m+3q\).
Use the [substitution and positive products with noiseless layers](Yin_C_F0726_v1.md#application), now taking the large component of each letter for all reference and one-order substitutions.
In the reference conversion there is an additional divisor \(a_j\) bounded away from zero.
For either orientation separately, each additional coefficient from the second component lies in the same noise span with bounded coefficients.
The full doubled list contains the reference noises with bounded cost, is interchanged in pairs by the flip \(\Phi\) and is block diagonal in orientation.
Consequently the substitution changes and reversal formulas of [the paired algebra](Yin_C_F0709_v1.md#algebra) apply, adjoining **all** the ordered generators on both components before taking the enlarged lists.
We need the uniform conversions into these lists only.

For a marked letter suppress \(j\) and put
\[
 P_*=N_{j1}^-/(a\bar\chi)=\operatorname{diag}(A,\chi^2 A^{\mathsf T}),
           \qquad N=aP_* .
\]
The [repeated marker](Yin_C_F0722_v1.md#algebra) gives both inverse maps between the active corners and the corresponding generating lists there.
Indeed the middle reference and the two appearances of \(P_*\) give the prescribed unit multiplier on the reverse copies.
Using \(N\) in its place costs a factor \(a^{-2}\) in each term.
Additional right products and the flip of the whole direction are treated in the enlarged spaces, so that each required coefficient is a bounded sum of
\[
                         L N K N R .                                   \tag{1}
\]
Here \(K=\operatorname{diag}(K^+,K^-)\) is a reference middle map of the prescription, and \(R,\Phi(L)\) are through products in the input algebra.
These assertions use the same [active corner identities](Yin_C_F0707_v1.md#directions) including the through terminal property of \(H p\) on the forces, with \(p\) the active output idempotent.
In particular no uniform inversion on a noiseless factor by a noise is required.
The auxiliary substitutions used just for estimates do not enter the lists for the height comparison.
The phases and scalar weights are independent of level and the bounded field degree after common clearing is unchanged.
Use the [empty comparison](Yin_C_F0627_v1.md#assembly) if the active order is zero.

<a id="sample"></a>
## Preparing a single set of samples for all disks

Use the [actual border and physical source maps](Yin_C_F0703_v2.md#directions) throughout.
Use the [common interior estimate](Yin_C_F0730_v1.md#statement) with the full ordered scalar component list, taking both omitted triangle ranges for each component and the deterministic Gaussian prefixes in the translations.
In that estimate the phase for a component is \(\chi_j\) or \({\rm i}\chi_j\) and its channel coefficient is \(a_j A_j\) or \(b_j A_j\).
All three auxiliary substitutions and the through idempotent were checked above, including the case of weights tending to zero.
Take ordinary schedules with \(m_n\gg n^{3/100}\).
The same omissions apply with and without the independent probes masked to vanish on the two end intervals.
Use \(O_1\) for the ordinary sites off those ends.
On \(O_1\) make the availability deletions of [the simultaneous disk test](Yin_C_F0728_v1.md#input) for the translations excluding probes, at the same bounded support sizes.
Only \(o(n)\) further sites are lost.

Use four disjoint fixed intervals of positive fractions **inside** \([n/4,3n/4]\), in order of primary centers, primary leaves, secondary centers and secondary leaves.
This ensures that both changes in one calculation use the indicated upper entry and that all primary and assigned secondary supports lie in the interior required by the prescription.
For a marked letter with two components, use the [two sets of real differences](Yin_C_F0713_v1.md#records) from the normalized coordinates.
For one component use [the scalar candidates](Yin_C_F0441_v1.md#sampling).
The eligible differences, transverse pools and marks are formed before applying the fixed phases and weights.
The two-order omission rule only uses independent data and records incident to the two ends.
One can expose those records, then the omitted columns to fix availability, then the candidate records on the cuts as in [the two-cut sampling](Yin_C_F0722_v1.md#sites).
Keep each remaining mark independent with probability \(b_n/n\), \(b_n\to\infty\), \(b_n\le\log n\).
At this exposure we use the conditional candidate experiment given the original entries to realize the law, then its unconditional one-size description before revealing the retained marks.
We do not condition on the fluctuations in (1) of the record assumption when taking these sections.

Keep the counts, notation and tolerances of [the two heights and disk goal](Yin_C_F0728_v1.md#counts), decreasing the fixed fraction \(c\) in the pool and degree tests to fit the four intervals.
Use \(g=n/(\log n)^6,\ w=n^{1-1/1000}\) here.
In particular use the same \(h_2\) full primary rows, degree bound \(2dh_2s\) for pairing degree \(s\), ordered grid parameters, \(k_n=\lceil(\log n)^{22}\rceil\) probe tuples and \(\ell_n=\lceil(\log n)^9\rceil\).
Use \(B\ge 2(2d)^2+s_0+m_0+s_1\) grouped axes per center with \(s_1=2d^2\).
A group uses one scalar parameter on both drives in the two-component case.
All lower counts in the smaller intervals remain fixed positive fractions.
The potential losses from the exceptional covariance pairs are \(o(n)\) rows with many such positions and \(o(n)\) positions on each other row.
Thus the same degree, no concentration on few leaves, and primary disjointness tests hold, with the constants chosen as there.

Use [the prescription on both orders](Yin_C_F0731_v1.md#count) on each coarse disk of radius \(n^{-1/200}\).
The full equations for the drives, with the Gaussian corrections obtained from the actual inverse and its transpose, are exactly the indicated ones.
For each fixed primary list the common conditions are computed at each member before its secondary changes.
At this stage the changes in the disk test are finite in number, and the arbitrary common conditions and coordinate deletions and the extra two matrix equations are within the displayed width.
At designated secondary centers the prescribed outputs are \((K,0),(0,K)\) on the real drives, or just \(K\) on the single drive.
In the latter case the unit factor from a physical phase can be kept outside the drive.
The count of centers missing a required relative area for some assigned leaves is below any fixed positive fraction of \(n\), eventually almost surely on every grid disk and on the actual samples.

For the volume representation of the primary rows use (1) of the common interior estimate with the masked probes allowed and with the additional observation space zero.
Its cost \(e^{C(\log n)^{5/2}}\) is \(e^{o(g)}\).
Indeed the representation requires the implication from smallness of the full row combinations on a positive fraction of the primary pool to smallness after \(R\) on \(O_1\), and the terminal forces here are already in the allowed translations.
As a result the identical minor argument gives at least \(c' n^{h_2}\) successful ordered tuples at a good point for the representations on its coarse disk.
The common clearing and height deficits use only the fixed field data of (1), the determinant, the probe list and the old minors, with the same degree \(O(n)\).

Assume failure of the disk goal together with goodness at the specified point with probability greater than \(n^{-8}\).
Use [the primary packets](Yin_C_F0728_v1.md#primary) with the same residue and simultaneous maxima at that point.
At each star the denominator changes by rank at most \(2q\), and the physical pencil with Gaussian width fixed changes by rank at most \(2d\).
Thus the residue, degree and count arguments still give an event of conditional probability at least \(n^{-B_1}\) on the secondary product and a grouped primary base.
The two real drives of every group have joint least stretch at least \(c''/\sqrt n\) by the two normalized difference pools and disjointness.
For a single real drive the lower bound is \(1/(3n)\).
These are the polynomial lower bounds needed in the prescription, without the small physical weight.
All height and Boolean estimates at this stage use the actual physical entries.
In particular the common rows use the two real drives in the indicated physical combinations, extended complex linearly.

<a id="weights"></a>
## Recovering the marked pairing from both replacements

We spell out the change of phases in [the secondary argument](Yin_C_F0728_v1.md#secondary).
Write \(z_{\alpha,l}=(x_{\alpha,l},y_{\alpha,l})\) for the stacked base columns on both orientations, with \(p_\alpha\) the derivatives of the multilinear part.
Use \(\mathcal J\) for interchange of the two channels.
For a selected primary center \(h\) and a leaf \(e\) put
\[
 U_e=\sum_\alpha p_\alpha y_{\alpha,h}^{\mathsf T}
                 A(K^-)^{\mathsf T} A x_{\alpha,e},
 \qquad
 V_e=\sum_\alpha p_\alpha y_{\alpha,e}^{\mathsf T} A K^+ A x_{\alpha,h}.
\]
Define
\[
 \begin{split}
   L_e&=\chi^2 U_e+\bar\chi^2 V_e,\qquad
   T_e=b(\chi^2 U_e-\bar\chi^2 V_e),\\
   Y_{h,e}&=a^2 L_e
    =\bar\chi^2\sum_\alpha p_\alpha z_{\alpha,e}^{\mathsf T}
                                      \mathcal J N K N z_{\alpha,h}.  \tag{2}
 \end{split}
\]
Indeed the reverse block of \(N K N\) gives \(a^2\chi^4 U_e\) and the forward block gives \(a^2 V_e\) before the outside factor.
Use (2) as the scalar tested in the disk goal.

Give positive labels using the prescription on the original members as in the secondary argument.
Membership and labels are on unordered marked sets.
The [ordered grid theorem](Yin_C_F0497_v1.md#statement) therefore gives a base with both replacements for the same distinguished leaf \(l\) over at least \(\eta_1 n\) different leaves, and the same common pool \(U_0\) of size at most \(n^{1/100}\).
Here we used the count of marked pairs and the test for concentration on small sets from the secondary argument.
At each leaf take its own packet and row \(i\), with signed indicators \(\delta^{(1)},\delta^{(2)}\) of alternative minus base.
Their difference is the coordinate at \(l\) plus the indicated linear combination with coefficients \(\beta_u\) on at most \(2k_2\) places of \(U_0\setminus\{l\}\).

Write \((r_e,s_e)\) for the normalized real candidate differences from absent to present and \(d_e=\chi(a r_e+{\rm i} b s_e)\).
Omit the second term for a single component.
On either replacement the physical change therefore has outgoing weights \(\delta_e d_e\) and incoming weights \(\delta_e\bar d_e\).
At that alternative the prescribed rows and columns against the center \(i\) are
\[
 (\chi a A(K^-)^{\mathsf T},\bar\chi a K^+A),\qquad
 ({\rm i}\chi b A(K^-)^{\mathsf T},-{\rm i}\bar\chi b K^+A)
\]
for the two tests, as follows directly from [the two ordered responses](Yin_C_F0713_v1.md#equations).
Use only the first test for one component.
The two additional matrix equations still kill the secondary cross terms at that alternative, with the *actual* outgoing and incoming weights.
The two resolvent identities and Boolean bounds of the secondary argument consequently bound the sums over \(e\), with coefficients \(\delta_e\), of
\[
         \chi a d_e U_e+\bar\chi a\bar d_e V_e,\qquad
         {\rm i}\chi b d_e U_e-{\rm i}\bar\chi b\bar d_e V_e
\]
by \(e^{t+8g}\) in modulus, where \(t\) is the same height difference.
Each prescription costs at most \(e^{g/\log n}\) and all four targets, counting the two replacements, can use different parameters.
The sums are zero for an empty change.

For two components divide the first by \(a\) and the second by \({\rm i}\).
The resulting vector is
\[
 \sum_e\delta_e H_e\binom{L_e}{T_e},\qquad
 H_e=\begin{pmatrix}a r_e&{\rm i}s_e\\ {\rm i} b^2s_e&a r_e\end{pmatrix},
 \qquad \det H_e=|d_e|^2 .
\]
This follows by expanding the two physical weights, retaining both phase squares inside \(L_e,T_e\).
As in the secondary argument the bounds are \(\|H_e\|\le C n^2,\ \|H_l^{-1}\|\le C'n^3\).
Subtract the two vectors and apply the first row of \(a^2 H_l^{-1}\).
We obtain
\[
    \left|Y_{h,l}-\sum_{u\in U_0}(c_{lu} L_u+c'_{lu}T_u)\right|
                       \le e^{t+10g} ,                               \tag{3}
\]
with coefficients given by the first row of \(-a^2\beta_u H_l^{-1}H_u\) on the support and zero elsewhere.
For one component the original first sum equals \(\sum_e\delta_e r_e Y_{h,e}\).
Use \(c_{lu}=-a^2\beta_u r_u/r_l,\ c'_{lu}=0\) on that support, using scalar eligibility for the lower bound.
This proves (3) without dividing by the smaller weight or a phase difference.
Its coefficients are independent of level and of the probe values for each discrete selection and fixed candidate record.

Use [the subdisk argument after fixing the replacements](Yin_C_F0728_v1.md#subdisks) with (3).
The exceptional area per leaf is bounded there by twice the area tolerance and the height losses, using both tests on the same permitted assignments.
All numerators still have degree \(O(n)\) and the two coefficient matrices on the passing leaves have joint rank at most \(2 n^{1/100}\).
With the same subdisks and the same \(O(n\log n)\) logarithmic menu size this gives the disk goal for (2) at the base.
This contradicts its membership in the retained event.
It proves the required point estimate uniformly in the grid disks.

<a id="transfer"></a>
## Probe transfer, compression and convergence

Apply [the integrated disk test and probe transfer](Yin_C_F0728_v1.md#transfer).
The same summable expected bad areas and the deterministic oscillation bounds give (3) in the form of its disk goal for at least half the tuples off the stated area loss.
Use \(\bar\chi^2\) in place of its \(\tau\) in the row \(\Theta_{\alpha,h}\).
The coefficient norm, degrees, filter, Gaussian group separation, menu count and the two independent coefficient recoveries have the same bounds since this scalar has modulus one and \(N,K\) are block diagonal.
For the small-codimension operator step use [the interior operator estimate](Yin_C_F0730_v1.md#operator) with translations excluding probes.
Indeed \(k'+1\le m_n,\ k'\log n=o(g)\) there with \(k'=\ell_n+\dim V\) for each predicted space \(V\), and \((\log n)^{5/2}=o(g)\).
Its output space on \(O_1\) is independent of level and of the probes once an individual pair \(J,V\) from the menu is fixed.
Its dimension is at most \(C(1+\log n)^C\dim V\).
This gives the same \(e^{45g}\) operator estimate and the two \(e^{100g}\) bounds using the primary representations, with total dimension loss
\[
                        O\big(k_n(1+\log n)^C n^{6/100}\big)=o(n).
\]
The contraction uses \(\chi^2\) to undo the outside factor in (2), and sums the terms (1) including those from each flipped direction.
The same floor choice over the finite menu, countable tolerances and compact exhaustion therefore give the derivative bound with \(e^{400g}\) on the original balls and a common real exclusion across levels and sheets.

For the determinant step use [the ordered volume comparison](Yin_C_F0722_v1.md#limit) at zero shift with the two strict triangles of each normalized real component.
On the real compression the upper and lower terms pair by the exact flip.
For the required marginal logarithmic upper tails write the two triangles as linear combinations of the symmetric matrix \(X_\lambda\) and the Hermitian matrix \({\rm i}(X_{\lambda,+}-X_{\lambda,-})\).
Each has [the ordinary Hermitian bounds](Yin_C_F0627_v1.md#ordinary) individually.
The level-independent site coefficients are finite in number, and the channel factors have the bounded expressions and clearing proved above.
For each separate orientation all channel coefficients belong to the original individual spaces.
Use [the stack estimate](Yin_C_F0705_v1.md#statement) on the actual physical \(W\) with its own initial omission and the [complementary square test on constant layers](Yin_C_F0703_v2.md#limit).
Adjoin the kernel spaces, ordinary omissions and conjugates as in the integrated disk test, taking the remaining dimension divisible by four.
The initial active matrix has sublinear nullity.
The resulting [two reductions and level comparison](Yin_C_F0709_v1.md#limit) again cost \(o(n)\) in logarithms, since the rank first drops to \(O(\log n)\) and \((1+g)\log n=o(n)\).
All original diagonal copies in the comparison are evaluated at the physical letters.
There are no exceptional physical diagonal entries in this model.

Accordingly \(n^{-1}\log|\det(R_n-z)|\) converges locally in area, up to a common real scalar for each size, to \(m U_{\mu^{\rm Br}_{R_\infty}}\).
Use the [centered kernel estimate](Yin_C_F0510_v1.md#centering) on the differences at two levels as in the integrated disk test.
Its uniform local bounds give convergence of the normalized, centered potentials in every stated local norm and the distributional Laplacian gives the weak probability limit.
The bounded centered norms also give all the asserted moments.
These statements descend to the original coupling and hold on the union of the finitely many size patterns.

<a id="example"></a>
## Divergence of the uncentered potentials with zero diagonals

Take the fair signs and phases of [the singular two-letter example](Yin_C_F0722_v1.md#example), now with **both diagonals zero**.
Explicitly \(W_1,W_2\) have independent fair signs on the strict upper positions, multiplied by \(\chi_1/\sqrt n,\chi_2/\sqrt n\) respectively, with
\[
   \chi_1=e^{-n^2}+{\rm i}\sqrt{1-e^{-2n^2}},\qquad \chi_2={\rm i}.
\]
Both laws satisfy the hypotheses with a single component per letter, zero offset and unit fluctuation scale.
Choose
\[
      Q=\begin{pmatrix}x_2&x_1\\0&x_2\end{pmatrix},\qquad
      C=(0,1),\qquad B=(1,0)^{\mathsf T},\qquad D=x_1+{\rm i}x_2.
\]
At the free input \(Q(s)\) is injective by triangularity and atomlessness of \(s_2\).
Its affiliated triangular inverse has zero in the lower left, so \(R_\infty=s_1+{\rm i}s_2\) is bounded.
This is a fixed realization of an expression that simplifies on the exact inverse domain.
We keep the specified denominator for every singular evaluation.

For odd \(n\ge3\), \(W_2\) has nullity one.
Indeed \(-{\rm i}\sqrt n W_2\) is integer skew symmetric, with each even principal submatrix invertible modulo two since the all-ones matrix of even order squares to zero in that field.
Its kernel is spanned by a primitive integer vector \(v\), obtained by solving over the rationals, clearing denominators and dividing by the greatest common divisor.
All entries of \(v\) are odd since its nonzero reduction modulo two is killed by the sum of the identity and the all-ones matrix.
Put \(u=v/\|v\|\), \(P=uu^{\mathsf T}\), and \(\alpha=u^{\mathsf T}W_1u\).
The imaginary skew part gives zero and
\[
       \alpha=\frac{2e^{-n^2}}{\sqrt n\,\|v\|^2}
                      \sum_{i<l}\varepsilon_{il}v_i v_l
\]
with each \(\varepsilon_{il}\) a sign.
If \(n\equiv3\bmod 4\), the number of summands is odd.
Consequently \(0<|\alpha|\le\sqrt n e^{-n^2}\) on every such sample, the upper bound following by the Frobenius norm of the real part.

On these sizes the lower left block of \(Q(W)^\dagger\) is exactly \(\alpha^{-1}P\).
For any input \((f,0)\), solve
\[
                     W_2 y+W_1 w=f,\qquad W_2 w=0.
\]
The second equation gives \(w\in\mathbb C u\).
Taking the inner product with \(u\) in the first gives \(w=\alpha^{-1}P f\).
This suffices since the remaining right hand side is perpendicular to \(u\) and belongs to the range of \(W_2\).
Every solution has this same \(w\), including the minimum norm solution.
It follows that
\[
    R_n=W_1+{\rm i}W_2-\alpha^{-1}P,\qquad
    \max_{\lambda\in\operatorname{spec}R_n}|\lambda|
       \ \ge\ \frac{|\operatorname{Tr} R_n|}{n}
       =\frac{1}{n|\alpha|}\ \ge\ \frac{e^{n^2}}{n^{3/2}} .
\]
Thus the unit disk average of \(U_{\mu_{R_n}}\) is at least
\[
                         n-\frac{3\log n}{2n}-\frac12 .
\]
Indeed the disk average of \(\log|z-\lambda|\) is \(\log|\lambda|\) outside the disk and \((|\lambda|^2-1)/2\) inside, by radial integration of the circle mean.
The limit has finite disk average because its Brown probability has bounded support.
This excludes even uncentered local \(L^1\) convergence in probability and convergence of the disk averages in mean.
At the same time the weak and centered conclusions above apply under every coupling.
The example distinguishes the evaluation on singular samples from the polynomial obtained by cancellation on the exact domain.

## Current assessment

[Selected decision](#decision-rotated-limit-reviewed)

## Assessment history

### Decision rotated-limit-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T10:29 |
| status | open |
| reason | The proposed comparison uses a repeated marker and retains both phase squares in the scalar contraction. The zero-diagonal example tests the uncentered conclusion for the specified realization. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [The almost sure limit](#statement) | Full-sequence Brown and centered potential convergence for the fixed realization, allowing one or two arbitrarily rotated axes per letter and all strict flags. |
| argument | [Doubled directions](#argument) | Uniform marker and joint actions, actual samples, disk estimates and determinant comparison. |
| support | [Phase factors](#weights) | Resolvent coefficients on the same representatives and the two replacements, including the single component case. |
| support | [Transfer](#transfer) | A common real exclusion across levels and convergence on the original samples. |
| support | [Singular example](#example) | Deterministic divergence of a subsequence of disk averages with bounded free output. |
| support | [Moore–Penrose convention](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Fixed affine expression, singular evaluation and output normalization. |
| dependency | [the dependent component comparison](Yin_C_F0728_v1.md#statement) | Scope, reference notation and normalization for the spectral comparison. |
| dependency | [rotated upper model](Yin_C_F0731_v1.md#statement) | One or two rotated components with arbitrary common phase at each size and the uniform prescription result. |
| dependency | [full record assumption (1)](Yin_C_F0727_v1.md#statement) | Joint normalized covariance and fluctuation requirements including the full offset records. |
| dependency | [ordered coefficients and signed reference](Yin_C_F0722_v1.md#coefficients) | Doubled phases and transpose argument at zero shift. |
| dependency | [substitution and positive products with noiseless layers](Yin_C_F0726_v1.md#application) | Reference and individual substitutions on arbitrary flags and use of the positive idempotent. |
| dependency | [the paired algebra](Yin_C_F0709_v1.md#algebra) | Generating lists and bounded expressions in the enlarged spaces of directions. |
| dependency | [repeated marker](Yin_C_F0722_v1.md#algebra) | Marker on the two orientations and expansion of flipped directions. |
| dependency | [active corner identities](Yin_C_F0707_v1.md#directions) | Through multipliers, force projection and middle restrictions at the active corner. |
| dependency | [empty comparison](Yin_C_F0627_v1.md#assembly) | Case with no active copies. |
| dependency | [actual border and physical source maps](Yin_C_F0703_v2.md#directions) | Source and readout maps with the two actual Gaussian lists. |
| dependency | [common interior estimate](Yin_C_F0730_v1.md#statement) | Interior omissions, masked probes, common spaces and first recovery on the primary cut. |
| dependency | [the simultaneous disk test](Yin_C_F0728_v1.md#input) | Assignment quantifiers, availability, common constraints and grouped widths. |
| dependency | [two sets of real differences](Yin_C_F0713_v1.md#records) | Real candidate differences, transverse pools and first-coordinate tests. |
| dependency | [the scalar candidates](Yin_C_F0441_v1.md#sampling) | One-component experiment and the allowed scalar weights. |
| dependency | [the two-cut sampling](Yin_C_F0722_v1.md#sites) | Order of the exposures relative to the omitted sites and four interior intervals. |
| dependency | [the two heights and disk goal](Yin_C_F0728_v1.md#counts) | Sizes, graph counts, two maxima, volume representation and the prescribed point test. |
| dependency | [the prescription on both orders](Yin_C_F0731_v1.md#count) | Actual simultaneous assignments including the full equations on the original square and shrinking disks. |
| dependency | [the primary packets](Yin_C_F0728_v1.md#primary) | Width residue, grouped primary axes, height bounds and conditional probability on the secondary product. |
| dependency | [the secondary argument](Yin_C_F0728_v1.md#secondary) | Positive labels, signed indicators, resolvent identities and Boolean restrictions. |
| dependency | [ordered grid theorem](Yin_C_F0497_v1.md#statement) | Two packet replacements with a common pool of exceptional leaves. |
| dependency | [the two ordered responses](Yin_C_F0713_v1.md#equations) | Physical forms of the two prescribed drives and the forward and reverse contractions. |
| dependency | [the subdisk argument after fixing the replacements](Yin_C_F0728_v1.md#subdisks) | Relative area over the selected leaves and the count of possible spaces. |
| dependency | [the integrated disk test and probe transfer](Yin_C_F0728_v1.md#transfer) | Uniform probe filters, two coefficient recoveries and the original balls before compression. |
| dependency | [the interior operator estimate](Yin_C_F0730_v1.md#operator) | Site space independent of level and of the choice of sparse minor at the required codimension. |
| dependency | [the ordered volume comparison](Yin_C_F0722_v1.md#limit) | Compression by a real isometry for both triangles and the exact transpose. |
| dependency | [the ordinary Hermitian bounds](Yin_C_F0627_v1.md#ordinary) | Marginal logarithmic tail control for each Hermitian combination. |
| dependency | [the stack estimate](Yin_C_F0705_v1.md#statement) | Simultaneous singular bounds on the actual physical inverse. |
| dependency | [complementary square test on constant layers](Yin_C_F0703_v2.md#limit) | Sublinear nullity on the active slots with arbitrary noiseless factors. |
| dependency | [two reductions and level comparison](Yin_C_F0709_v1.md#limit) | Reduction of the volume maximum and local area estimates up to a common scalar. |
| dependency | [centered kernel estimate](Yin_C_F0510_v1.md#centering) | Local bounds after centering and passage to the Brown probability. |
| dependency | [the singular two-letter example](Yin_C_F0722_v1.md#example) | Choice of phases, triangular denominator and kernel test, here with zero diagonals and a different readout. |

### Decision rotated-limit-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T10:38 |
| status | proved |
| reason | The independent review verifies the physical phases and repeated marker, the two ordered responses, the common exclusions across levels and sheets, and the determinant comparison on the original samples. The example verifies the claimed divergence for the specified evaluation on singular sizes even though the simplified free expression is bounded. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [The almost sure limit](#statement) | Full-sequence Brown and centered potential convergence for the fixed realization, allowing one or two arbitrarily rotated axes per letter and all strict flags. |
| argument | [Doubled directions](#argument) | Uniform marker and joint actions, actual samples, disk estimates and determinant comparison. |
| support | [Phase factors](#weights) | Resolvent coefficients on the same representatives and the two replacements, including the single component case. |
| support | [Transfer](#transfer) | A common real exclusion across levels and convergence on the original samples. |
| support | [Singular example](#example) | Deterministic divergence of a subsequence of disk averages with bounded free output. |
| support | [Moore–Penrose convention](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Fixed affine expression, singular evaluation and output normalization. |
| dependency | [the dependent component comparison](Yin_C_F0728_v1.md#statement) | Scope, reference notation and normalization for the spectral comparison. |
| dependency | [rotated upper model](Yin_C_F0731_v1.md#statement) | One or two rotated components with arbitrary common phase at each size and the uniform prescription result. |
| dependency | [full record assumption (1)](Yin_C_F0727_v1.md#statement) | Joint normalized covariance and fluctuation requirements including the full offset records. |
| dependency | [ordered coefficients and signed reference](Yin_C_F0722_v1.md#coefficients) | Doubled phases and transpose argument at zero shift. |
| dependency | [substitution and positive products with noiseless layers](Yin_C_F0726_v1.md#application) | Reference and individual substitutions on arbitrary flags and use of the positive idempotent. |
| dependency | [the paired algebra](Yin_C_F0709_v1.md#algebra) | Generating lists and bounded expressions in the enlarged spaces of directions. |
| dependency | [repeated marker](Yin_C_F0722_v1.md#algebra) | Marker on the two orientations and expansion of flipped directions. |
| dependency | [active corner identities](Yin_C_F0707_v1.md#directions) | Through multipliers, force projection and middle restrictions at the active corner. |
| dependency | [empty comparison](Yin_C_F0627_v1.md#assembly) | Case with no active copies. |
| dependency | [actual border and physical source maps](Yin_C_F0703_v2.md#directions) | Source and readout maps with the two actual Gaussian lists. |
| dependency | [common interior estimate](Yin_C_F0730_v1.md#statement) | Interior omissions, masked probes, common spaces and first recovery on the primary cut. |
| dependency | [the simultaneous disk test](Yin_C_F0728_v1.md#input) | Assignment quantifiers, availability, common constraints and grouped widths. |
| dependency | [two sets of real differences](Yin_C_F0713_v1.md#records) | Real candidate differences, transverse pools and first-coordinate tests. |
| dependency | [the scalar candidates](Yin_C_F0441_v1.md#sampling) | One-component experiment and the allowed scalar weights. |
| dependency | [the two-cut sampling](Yin_C_F0722_v1.md#sites) | Order of the exposures relative to the omitted sites and four interior intervals. |
| dependency | [the two heights and disk goal](Yin_C_F0728_v1.md#counts) | Sizes, graph counts, two maxima, volume representation and the prescribed point test. |
| dependency | [the prescription on both orders](Yin_C_F0731_v1.md#count) | Actual simultaneous assignments including the full equations on the original square and shrinking disks. |
| dependency | [the primary packets](Yin_C_F0728_v1.md#primary) | Width residue, grouped primary axes, height bounds and conditional probability on the secondary product. |
| dependency | [the secondary argument](Yin_C_F0728_v1.md#secondary) | Positive labels, signed indicators, resolvent identities and Boolean restrictions. |
| dependency | [ordered grid theorem](Yin_C_F0497_v1.md#statement) | Two packet replacements with a common pool of exceptional leaves. |
| dependency | [the two ordered responses](Yin_C_F0713_v1.md#equations) | Physical forms of the two prescribed drives and the forward and reverse contractions. |
| dependency | [the subdisk argument after fixing the replacements](Yin_C_F0728_v1.md#subdisks) | Relative area over the selected leaves and the count of possible spaces. |
| dependency | [the integrated disk test and probe transfer](Yin_C_F0728_v1.md#transfer) | Uniform probe filters, two coefficient recoveries and the original balls before compression. |
| dependency | [the interior operator estimate](Yin_C_F0730_v1.md#operator) | Site space independent of level and of the choice of sparse minor at the required codimension. |
| dependency | [the ordered volume comparison](Yin_C_F0722_v1.md#limit) | Compression by a real isometry for both triangles and the exact transpose. |
| dependency | [the ordinary Hermitian bounds](Yin_C_F0627_v1.md#ordinary) | Marginal logarithmic tail control for each Hermitian combination. |
| dependency | [the stack estimate](Yin_C_F0705_v1.md#statement) | Simultaneous singular bounds on the actual physical inverse. |
| dependency | [complementary square test on constant layers](Yin_C_F0703_v2.md#limit) | Sublinear nullity on the active slots with arbitrary noiseless factors. |
| dependency | [two reductions and level comparison](Yin_C_F0709_v1.md#limit) | Reduction of the volume maximum and local area estimates up to a common scalar. |
| dependency | [centered kernel estimate](Yin_C_F0510_v1.md#centering) | Local bounds after centering and passage to the Brown probability. |
| dependency | [the singular two-letter example](Yin_C_F0722_v1.md#example) | Choice of phases, triangular denominator and kernel test, here with zero diagonals and a different readout. |
| review | [Independent review](../audits/reviews/Yin_R_F0736_v1.md#finding) | Independent review of the almost sure limit with rotating components and the zero-diagonal failure of ordinary log potential convergence. |
