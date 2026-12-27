---
author: Yin
---

# Almost sure Brown convergence with dependent real and imaginary components

<a id="statement"></a>
<a id="scope"></a>
## Singular samples and both component scales

For [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) take the [normalized component assumptions and realization](Yin_C_F0713_v1.md#statement) with all component diagonals zero.
Retain arbitrary coupling over the sizes and write \(R_n=D(W)-C(W)Q(W)^\dagger B(W)\) and \(R_\infty=D(s)-C(s)Q(s)^{-1}B(s)\).
Assume [the independent vector records and fluctuation bound (1)](Yin_C_F0727_v1.md#statement) for the retained normalized components.
Thus at each upper position their full raw real vector admits a decomposition
\[
  Y=b+\eta_n Z,\qquad
  \mathbb E[Z\mid\mathcal D]=0,\qquad
  cI\preceq\mathbb E ZZ^{\mathsf T}\preceq CI,\qquad
       \|Z\|\le C n^{(1-\delta)/2},\qquad \eta_n\ge e^{-n^\nu}
\]
for fixed \(0\le\nu<\delta<1\), where \(\mathcal D\) contains the offset.
There is no lower bound for either of the physical component weights, even when both occur in one letter.
All strict flags, repeated factors, extensions and noiseless layers are allowed.
Then almost surely through the full sequence,
\[
 \mu_{R_n}\Longrightarrow \mu^{\rm Br}_{R_\infty}
\]
with masses \(1/(mn)\) and algebraic multiplicity on the left and the normalized output trace on the right.
The denominator has order \(q\) and is injective at the free standard semicirculars, where the inverse is affiliated.
The logarithmic potentials after subtracting their respective unit disk averages converge almost surely in every finite local \(L^p\), \(1\le p<\infty\).
The weak convergence of the means and the convergence to zero of every positive finite moment of the centered disk norm errors follow as well.

As one example, at each position of a letter use independent uniform choices from three angles \(0,2\pi/3,4\pi/3\).
For the two raw components take \(\sqrt2\) times the cosine and sine of the chosen angle.
They are centered with covariance identity and bounded norm, and their joint support has size three while their individual supports have sizes two and three.
They therefore satisfy the hypotheses with zero offset and unit scale even though they are dependent.
The physical weights can be \(\sqrt{1-e^{-2n^2}},e^{-n^2}\) in one letter.
Other letters may include a pure imaginary skew symmetric one, allowing a denominator singular at every odd size.

<a id="argument"></a>
## Reference and physical directions

The packet and disk argument was developed for Yin on 2026-12-27.

Use the [reference signs](Yin_C_F0709_v1.md#reference), [enlarged directions (5)](Yin_C_F0709_v1.md#algebra) and [physical slots](Yin_C_F0709_v1.md#sample) with one class and zero shifts.
Split the sizes deterministically into the finitely many patterns of retained nonzero components and reference choices, omitting unused components.
Work on each infinite part.
For the marked letter write its upper entry as \(\chi(a x+{\rm i} b y)\), \(\chi=1\) or \({\rm i}\), \(\tau=\chi^2\), \(|a|\ge1/\sqrt2\), \(a^2+b^2=1\), as in [the two-component comparison](Yin_C_F0713_v1.md#setup).
For a single component take \(b=0\) and omit the second coordinate.
Use \(d=m+3q\) physical channels and write \(A\) for the corresponding noise coefficient of this letter.
Every term to test has the two marked factors
\[
 N=a\operatorname{diag}(A,\tau A^{\mathsf T})
\]
with middle map \(K=\operatorname{diag}(K^+,K^-)\) and exterior factors \(L,R\) as in (5) there.
All other products retain the full component list.
Include the flipped terms for reversed endpoints.

Lift the given size samples to the component and candidate experiments by the respective conditional distributions given the original letters, using auxiliary randomization at each size.
These conditional distributions exist on the finite-dimensional Borel spaces.
In particular the joint law of the original letters across sizes is preserved.
The fixed common diagonal conjugation, if present, respects the Moore–Penrose convention and the eigenvalues.
All arguments with an exposed product law use only one size.
In the physical letters the variances add pointwise with the squared coefficients since the real and imaginary parts are perpendicular.
Their Lindeberg condition follows by the finite-sum tail bound.
The [vector observation estimate](Yin_C_F0710_v1.md#statement) applies to the signed components by unitary conjugation of the real covariance blocks and independence across letters.
The deterministic parts of the [sample preparation](Yin_C_F0703_v2.md#sites) now have no diagonal exceptional sites or median errors.

<a id="input"></a>
## Required simultaneous prescription

Use the [full physical inverse with the actual border](Yin_C_F0703_v2.md#directions) on the original letters throughout.
Write \(G\) for this inverse, \(O_1\) for the ordinary sites outside the reserved interval and \(X\) for its initial active matrix with the source and extraction maps there.
The width is \(k=\dim\ker Q(W)\), using prefixes of two transverse Gaussian lists.
Use the translations from the [common preparation](Yin_C_F0706_v1.md#preparation), with both omitted ranges for every component and the border lists.
The site omission is determined using the auxiliary data and edges touching the reserved interval.
Only for the primary row representation add the independent probes masked to vanish on that interval, keeping the same omission.
For the operator on leaves and the availability tests omit the probes.
Use slow ordinary stages with switching index \(m_n\gg n^{3/100}\).
Remove from availability enough sites that projection of any of the bounded supported inputs onto the translations has norm at most half the input norm.
This costs \(o(n)\) by the trace bound for coordinate projections and Cauchy–Schwarz.
These choices are as in [the sampling argument](Yin_C_F0709_v1.md#sample).

On each regular compact and sheet take a bounded-overlap grid of disks \(D_0\) of radius \(r_n=n^{-1/200}\), with the eightfold dilates in a slightly larger regular chart.
We use [the simultaneous prescription on shrinking disks](Yin_C_F0727_v1.md#prescription) for every fixed choice of counts and positive site and area tolerances.
Almost surely eventually, on every disk of this grid, take any bounded list of primary sources fixed over the disk, with the bounded support and polynomial least stretch of [the paired identity drives](Yin_C_F0713_v1.md#drives).
For each primary center take \(B\) grouped axes, sufficiently many for the \(s_0\) common scalar rows, \(m_0\) coordinate deletions and \(s_1=2d^2\) extra rows,
\[
 B\ge 2(2d)^2+s_0+m_0+s_1 .
\]
Each axis has a single scalar parameter for its two drives.
Use the full solutions for these drives from the actual physical inverse and its ordinary transpose.
Allow the common conditions to vary measurably over the disk, chosen before the secondary center and assignment.
Outside the site tolerance times \(n\) secondary centers, require every fixed assignment of at most \(k_0\) leaves from the available secondary leaf set, with signed weights from the records, to succeed off the prescribed relative area for that assignment.
Success means that for every allowed deletion, including deletions varying with level, there are directions of norm at most \(\exp(n/(\log n)^7)\) prescribing respectively \((K,0),(0,K)\) at the same member, with the common conditions and both additional matrix equations in [the two-order calculation](Yin_C_F0698_v1.md#observation).
The directions for the two targets may differ.
For a one-component letter use the analogous single drive, the real first-coordinate difference.
It differs from the reflected weight by a fixed unit factor, so rescaling the parameter preserves its norm and the homogeneous conditions.
It suffices to have this for the finite targets and both endpoint orders actually used, reducing the tolerances by the fixed list sizes.

Here the quantifiers over changes are those of [the simultaneous prescription](Yin_C_F0681_v1.md#width), with full solutions and all available leaves.
The actual primary sources and solutions used here satisfy that theorem.
Indeed the support is fixed on each disk, and the orientations are the two diagonal blocks of the identity drive with the same scalar sources in each.
Moving the border terms to the right in each equation gives precisely the permitted full Gaussian corrections.
The grouped axes use \(2d^2\) entries per drive, so the displayed bound on \(B\) more than supplies the positive width margin for either number of drives.
The extra rows are the indicated scalar combinations of the two solution matrices with coefficients from the relevant old edges and channel maps.
The joint lower stretch is checked for the selected changes below.
The bound at radius at least \(n^{-1/4}\) applies on every coarse disk, since \(r_n=n^{-1/200}\).
For instance, in [the product area argument](Yin_C_F0681_v1.md#area) with \(r\) levels, if the exceptional \(r\)-tuple set has area \(o(r_n^{2r})\) on the larger chart almost surely, its relative product area tends uniformly to zero on all these disks.
For \(\eta n\) failing centers with individual relative losses at least \(\epsilon\), the chance of at least \(\eta\epsilon^r n/2\) simultaneous failures on a uniform tuple from that disk would be at least \(\eta\epsilon^r/2\).
A qualitative almost everywhere statement and dominated convergence on a fixed chart alone give no such relative area estimate on shrinking disks.

<a id="counts"></a>
## Counts, cuts and the disk test

Take the finite polynomial family of [the coupled rank criterion](Yin_C_F0690_v1.md#statement) at rank twice the active order.
If that order is zero the [empty comparison](Yin_C_F0627_v1.md#assembly) already applies.
For a multilinear part of pairing degree \(s\ge1\) use the [polarization and physical solutions](Yin_C_F0703_v2.md#primary), with occurrence derivatives \(p_\alpha\), doubled columns \(z_{\alpha,l}\), and independent circular Gaussian groups of variance \(1/n\).
Use \(k_n=\lceil(\log n)^{22}\rceil\) tuples and \(\ell_n=\lceil(\log n)^9\rceil\).
Write
\[
 g=n/(\log n)^6,\qquad w=n^{1-1/1000},\qquad
 Y_{h,l}=\tau\sum_\alpha p_\alpha z_{\alpha,l}^{\mathsf T}
                                  \mathcal J N K N z_{\alpha,h}.
\]
Here \(\mathcal J\) exchanges the two orientations.
Take \(h_2\) equal to the full width of the row \(P_h\) of entries of all \(z_{\alpha,h}\).
The [Boolean derivative argument](Yin_C_F0664_v1.md#derivative) fixes \(s_0,m_0\) independently of the axis count since each secondary change, of any support in a single star, has rank at most \(2d\).
Fix \(B\) as above, then an initial width \(B L_1\) per primary center for [the grouping at both maxima](Yin_C_F0624_v1.md#selection) with primary degree bound \(2dh_2s\).
Use constants
\[
 B_0=10,\qquad M=h_2 B L_1,\qquad B_1=B_0\,2^M+2.
\]
Take an integer \(k_1>2(B_0\,2^M+2)\).
Use [the ordered grid theorem](Yin_C_F0497_v1.md#statement) at exponent \(B_1+2\), pool exponent \(1/100\), one part and one packet.
Denote its packet length by \(k_2\) and take \(k_0=2k_2\).
All supports for the availability test are now bounded, including the primary changes on at most \(4h_2 B L_1 k_1\) leaves.
The lower bound on the number of eligible neighbors needed for the ordered grid comes from the fixed entry covariance bound.

Use the [candidate records and transverse pools](Yin_C_F0713_v1.md#records) in four ordered disjoint quarter intervals, primary centers and leaves first, then secondary centers and leaves.
For a single component use [the scalar records](Yin_C_F0441_v1.md#sampling).
Write \(b_n/n\) for the common mark probability, \(b_n\rightarrow\infty,\ b_n\le\log n\).
First expose the data incident to the reserved interval, then the omitted records.
Expose candidates, other letters, unused marks and all auxiliary data, including the probes for taking sections.
Choose the primary pools and secondary graph before the retained marks and expose the marks on unused rows, so the remaining marks still have their product laws at this exposure.
Each primary row in use has two disjoint pools of at least \(2c n\) eligible leaves each with (4) of the record construction across pools, or one such pool for a single component.
Each secondary row in use has at least \(2c n\) eligible leaves passing the first-coordinate test, or the scalar eligibility test.
Take \(c>0\) sufficiently small for both cuts, with \(c<1/20\).
These properties hold at all but \(o(n)\) centers of each cut almost surely.
Indeed discard rows with many deterministic exceptional positions and apply the exponential lower tail in each remaining row for each of the finitely many directional tests before losing the \(o(n)\) unavailable sites.

Require at least \(c n\) centers on each cut of degrees in \([c b_n,2b_n]\) in every one of their pools.
Conditional on the exposed graph, a positive fraction of degree failures costs at most \(2^n e^{-c' n b_n}\) for large \(n\), by the binomial tails and independence between rows.
Also require every primary leaf to have marked degree at most \(\lceil(\log n)^2\rceil\), which fails with summable probability by the binomial upper tail and union over leaves.
For any fixed small \(\theta>0\), require that no set of at most \(\eta_1 n\) secondary leaves carries \(\theta n b_n\) or more marks.
For \(\eta_1<\theta/4\) this costs at most \(2^n e^{-c_\theta n b_n}\) by exponential moments.
Choose \(\theta\) below the packet fraction computed below, then \(\eta_1\).
Thus all these tests hold eventually almost surely.

At one probe tuple on \(D_0\) use the [two heights and point tests](Yin_C_F0698_v1.md#selection).
Write \(\Delta\) for the physical determinant \(\det G^{-1}\) multiplied by a common nonzero clearing factor, fixed at equal width, so \(\Delta^s\) clears the probe coefficients and \(\Delta^{s+1}\) clears all leaf expressions below.
One may take a sufficiently large \(O(n)\)-th power of a common bounded-degree denominator by [the degree bounds](Yin_C_F0709_v1.md#center).
All cleared expressions have degree \(O(n)\) in fixed field generators and use ordinary transpose in the level formulas.
With \(\sigma_p\) the maximum of a positive deterministic floor and the moduli of the coefficients in the probe variables put
\[
 H_0=\log\sup_{8D_0}|\Delta|^s,\qquad
 H_1=\log\sup_{8D_0}|\Delta|^s\sigma_p,\qquad t=H_1-H_0 .
\]
At a specified \(z_*\in D_0\) impose the deficits at most \(w\) for both lists, the generic ranks and a sufficiently small deficient fraction of the full row minors at each order as in [the volume selection](Yin_C_F0643_v1.md#sites).
Include in goodness all the cut tests, the ordinary, Gaussian, rank, transversality and availability tests, and the simultaneous prescription on \(D_0\) at sufficiently small fixed tolerances.
All are tests of the member before choosing any section.
For the prescription it suffices to test the finitely many possible primary changes and the actual measurable common forms at that member, integrating the rank and norm tests over the disk.

By [the full row representation](Yin_C_F0698_v1.md#primary) on a good member, at least \(c' n^{h_2}\) ordered distinct primary tuples of the indicated degrees represent all \(P^\mu\), formed using \(R z_{\alpha,\mu}\) for \(\mu\in O_1\), by their rows \(P_h\) at coefficient sum cost \(e^{g/40}\) off relative area \(O(w/g)\).
Indeed the volume argument uses any pool of a fixed positive fraction, and [the observation with the probes included](Yin_C_F0703_v2.md#primary) uses the enlarged bounded expression for \(R\).
We can insist that the marked primary leaves of distinct selected centers are disjoint.
Each selected row meets only \(O(b_n(\log n)^2)\) others through its marks, so the discarded tuples are \(o(n^{h_2})\).

Fix a small relative area tolerance \(\epsilon>0\).
The disk goal is such a representation by one tuple fixed on the disk, with for each selected \(h\) at most \(n^{3/100}\) pairs \(J,V\) from the finite menu below,
\[
 J\subset O_1,\qquad |J|\ge \eta_1 n/2,\qquad
 V\subset\mathbb C^J,\qquad \dim V\le n^{2/100},
\]
so that outside relative area \(\epsilon\), the representation and
\[
 \operatorname{dist}\big((Y_{h,l})_{l\in J},V\big)\le e^{t+20g},
 \qquad e^t\le e^{2g}\sigma_p                                      \tag{1}
\]
hold, with one of those pairs per \(h\) at each such level.
This goal is independent of \(z_*\).
We show that its failure together with goodness at \(z_*\) has probability at most \(n^{-8}\) eventually, uniformly over these disks and points.

<a id="primary"></a>
## Primary packets on a rare event

Otherwise retain a single residue of \(k\) modulo an integer greater than \(2q(h_2+1)\).
Any two retained members differing on at most \(h_2+1\) stars then have equal widths by [the rank bound](Yin_C_F0630_v1.md#dimensions).
The physical slots, Gaussian prefixes, masks, channel coefficients and insertions are fixed on such comparisons.
Take an exterior section and average over the successful primary tuples just described.
We obtain one tuple with retained probability at least a fixed multiple of \(n^{-8}\) on the two cuts.
Require all its stated properties, including disjoint marked leaves, at the retained members.

In each pool of each chosen primary row order the marked leaves uniformly and keep the first \(B L_1 k_1\) positions variable.
Condition by averaging on the degrees and remaining ordered marks of these rows, using the product measure before imposing the event.
All the required degrees are eventually sufficient.
On each pool we have a uniform injection into at least \(cn-2b_n\) remaining symbols, independently between pools and rows.
As in [the rare primary cube](Yin_C_F0681_v1.md#disk), partition each alphabet uniformly into \(B L_1\) nearly equal parts and require successive packets of \(k_1\) positions to lie in their respective parts.
The chance over partitions is the same positive number for every injection of the prescribed length.
Averaging therefore fixes partitions with retained conditional probability at least \(n^{-B_0}\).
Now each position of the \(M\)-cube uses as one symbol the pair of independent uniform \(k_1\)-subsets of its two parts, or the single subset in the one-component case.
Ordering within a packet is immaterial.

Draw two such symbols independently for each position.
The [box inequality and Jensen over the remaining marks](Yin_C_F0442_v1.md#box) give probability at least \(n^{-B_0 2^M}\) that every corner succeeds.
The probability that the two subsets coincide in even one pool at any position is at most \(2M n^{-k_1/2}\), since each subset space has size at least \(n^{k_1/2}\) eventually.
Discard these coincidences and fix a cube retaining exterior mass at least \(n^{-B_0 2^M-1}\).
Partial intersections within one position are harmless.
Each difference has a nonzero signed row from each pool.
Across positions of one center the supports are disjoint by the partitions, and across centers by the disjointness required on every corner, since any two choices at distinct centers can occur together.

At \(z_*\) apply [the simultaneous maximum argument](Yin_C_F0664_v1.md#positive) in groups of \(L_1\) consecutive positions within each row.
The two cleared lists have primary degree at most \(2dh_2s\) even though a position changes several marks, since only \(dh_2\) rows and \(dh_2\) columns vary in the physical pencil.
The grouping keeps the second maximum within a fixed factor on all retained corners, then chooses a base maximizing the first on that cube.
The choice of two distinct strings per group makes every grouped axis nonempty.
Fix the grouping and base by finite pigeonhole and fix the remaining marks outside the secondary graph by averaging.
An event \(\mathcal F\) of probability at least \(n^{-B_1}\) remains on the original secondary product.
Membership refers to its unordered marked sets.
Each grouped axis at a two-component center has at least two signed rows, one from each pool, of norms at least a constant times \(1/\sqrt n\) and with normalized determinant bounded away from zero.
The two corresponding real drives thus have joint least stretch at least \(c''/\sqrt n\), also for complex coefficients.
By disjointness the full list has this bound.
A single scalar drive per group has least stretch at least \(1/(3n)\) in the one-component case.

For any secondary member of \(\mathcal F\), use its chosen primary base and its own \(H_0,H_1,t\).
All grouped corners have heights at most the corresponding base heights plus \(O(w)\) by the point deficits.
Off relative area \(O(w/g)\), submean at \(z_*\) on the two base lists gives
\[
 s\log|\Delta|\ge H_0-g,\qquad
 s\log|\Delta|+\log\sigma_p\ge H_1-g.
\]
Indeed use the maximizing entries at \(z_*\) and integrate their nonnegative log deficits on a disk centered there containing \(D_0\) inside \(8D_0\).
Consequently \(e^t\le e^{2g}\sigma_p\) and the [Boolean bounds (7)](Yin_C_F0664_v1.md#derivative) for the determinant ratio \(F\) and varying pairings are \(M_0=e^{2g}, M_1=e^{t+2g}\) on all corners.
Evaluation of the probe coefficient list costs only a polynomial in \(n\) on the Gaussian norm test.
In particular \(M_1+|p(X)|M_0\le e^{t+5g}\) there with the probes understood.
Use also the representations at this base, losing another \(O(w/g)\) in relative area.

<a id="secondary"></a>
## Two replacements and one scalar observation

At a member of \(\mathcal F\) give a secondary center a positive label if the prescription works for the chosen primary lists and common equations at that member for every assignment, off relative area at most \(\epsilon_2\) per assignment.
Here \(\epsilon_2>0\) is fixed sufficiently small in terms of \(\epsilon\).
Use the union over the \(h_2\) lists and targets with smaller tolerances.
At least \(cn/2\) centers of the required degrees have positive labels on every such member.
These labels are measurable on the unordered configurations since the lists are fixed, the Boolean common conditions are Borel functions of the alternative data and the deletion and assignment menus are finite.

Apply [the ordered grid theorem](Yin_C_F0497_v1.md#statement) on the eligible secondary graph, with constant scores and the binary labels.
The exceptional probability is less than \(\Pr(\mathcal F)\), so choose one base in \(\mathcal F\) with all its packet alternatives and one pool \(U_0\) of at most \(n^{1/100}\) leaves.
Each indicated positive row has at least \(c b_n/(2k_2)\) complete packets eventually.
The distinguished marks are distinct row-leaf pairs, so there are at least \(c^2 n b_n/(4k_2)\) of them.
Use \(\theta<c^2/(4k_2)\) above.
The leaf test gives a set \(J_0\) of at least \(\eta_1 n\) distinct distinguished leaves.
Choose one packet at a center \(i\) for each \(l\in J_0\).
Write \(\delta_e^{(j)}\) for the indicator at leaf \(e\) of replacement \(j=1,2\) minus the base indicator in that row.
Each support has size at most \(k_0\), and
\[
 \delta^{(1)}-\delta^{(2)}
     =e_l+\sum_{u\in U_0\setminus\{l\}}\beta_u e_u,\qquad
 \beta_u\in\{-1,0,1\},\quad \#\{u:\beta_u\ne0\}\le 2k_2 ,              \tag{2}
\]
where \(e_v\) denotes a coordinate vector.
Both alternatives in \(\mathcal F\) retain the positive label at \(i\) and have the same actual width as the base.
The label thus works at each alternative for the change from the base to it, with the appropriate direction of each candidate difference.

At the base fix a primary center \(h\) and use the [leaf quantities \(U_e,V_e\)](Yin_C_F0713_v1.md#equations).
Put \(L_e=U_e+V_e,\ T_e=b(U_e-V_e)\), so \(Y_{h,e}=\tau a^2 L_e\).
For this secondary row let \((r_e,s_e)\) denote the two real candidate differences, always from absent to present, and put \(d_e=\chi(a r_e+{\rm i} b s_e)\).
For one replacement suppress \(j\) in \(\delta^{(j)}\).
Its inverse matrix change is
\[
 G_{\rm alt}^{-1}-G_{\rm base}^{-1}=I_i u+v\pi_i,\qquad
 u=\sum_e\delta_e d_e A\pi_e,\qquad
 v=\sum_e\delta_e\bar d_e I_e A .
\]
Thus the same rank bound and [Boolean estimate](Yin_C_F0570_v1.md#statement) apply to the factored differences of the small matrices in the derivative argument.
The common linear terms, diagonal reductions and excluded forms are determined at the alternative before this change.
The further coordinate deletions may use the change.
For the primary row and column \(\alpha(y),\beta(y)\) the extra equations are precisely \(\alpha(y)G_{\rm alt}v=uG_{\rm alt}\beta(y)=0\).
The common forms annihilate \(\alpha(y)G_{\rm alt} f_\nu\) and \(b_\nu G_{\rm alt}\beta(y)\) for every physical source and readout of the tested pairings.
Consequently [both resolvent identities](Yin_C_F0681_v1.md#prediction) leave
\[
 \alpha(y)G_{\rm base} f_\nu
   =\alpha(y)G_{\rm alt} I_i uG_{\rm base} f_\nu,\qquad
 b_\nu G_{\rm base}\beta(y)
   =b_\nu G_{\rm base}v\pi_i G_{\rm alt}\beta(y).
\]
For the two prescribed drives the pairs \((\alpha(y)G_{\rm alt} I_i,\pi_i G_{\rm alt}\beta(y))\) are
\[
 (\chi a A(K^-)^{\mathsf T},\bar\chi a K^+ A),\qquad
 ({\rm i}\chi b A(K^-)^{\mathsf T},-{\rm i}\bar\chi b K^+ A),
\]
since the primary weights are extended complex linearly from \(\chi(a r+{\rm i} b s)\) and \(\bar\chi(a r-{\rm i} b s)\).
The single drive uses just the first pair.
Using both directions in the two-component case bounds the sums with coefficients \(\delta_e\) of
\[
 \chi a d_e U_e+\bar\chi a\bar d_e V_e,\qquad
 {\rm i}\chi b d_e U_e-{\rm i}\bar\chi b\bar d_e V_e
\]
by \(e^{t+8g}\) in modulus, using the Boolean bounds at the base and \(\|y\|\le e^{g/\log n}\).
A zero change gives zero sums directly.
Divide by \(\tau a\) and \({\rm i}\tau\), respectively.
As in [the two scalar equations (6)](Yin_C_F0713_v1.md#equations), the resulting vector is
\[
 \sum_e\delta_e H_e\binom{L_e}{T_e},\qquad
 H_e=\begin{pmatrix}a r_e&{\rm i}s_e\\ {\rm i}b^2s_e&a r_e\end{pmatrix},
 \qquad \det H_e=|d_e|^2 .
\]
In these vector sums the only coefficients changing between the two alternatives are the signed indicators.
Subtract using (2) and multiply by the first row of \(H_l^{-1}\).
The two-component secondary eligibility bounds give \(\|H_e\|\le C n^2,\ \|H_l^{-1}\|\le C'n^3\).
Multiplying the result by \(\tau a^2\) gives
\[
 \left|Y_{h,l}-
     \sum_{u\in U_0}(c_{lu} L_u+c'_{lu}T_u)\right|\le e^{t+10g} ,     \tag{3}
\]
where \((c_{lu},c'_{lu})\) is the first row of \(-\tau a^2\beta_u H_l^{-1}H_u\) on the support in (2), and zero elsewhere.
No division by the smaller component has occurred.
For one component the first sum is \(\sum_e\delta_e r_e Y_{h,e}\), and direct subtraction and division by \(r_l\) give (3) with \(c_{lu}=-\tau a^2\beta_u r_u/r_l,\ c'_{lu}=0\).
The exceptional relative area per leaf is at most \(2\epsilon_2+O(w/g)\).
All coefficients use just the records and discrete choices and are independent of level and of the probe values once those choices are fixed.

<a id="subdisks"></a>
## Passing to subdisks after fixing the replacements

For each \(h,l\) multiply the expression inside the modulus in (3) by \(\Delta^{s+1}\) and call the result \(F_{h,l}\).
There are at most \(h_2 n\) such numerators on this disk.
They have degree \(O(n)\) by the cofactor count, since the partial derivative contributes at most \(s-1\) inverse factors and the two physical columns contribute two.
Their coefficients may depend on all preceding choices.
On the passing points of (3) we have
\[
 \log |F_{h,l}|\le t+10g+(s+1)H_0/s .
\]
Take \(\rho=n^{-1/100}\).
For each nonzero numerator, [the local oscillation estimate (4)](Yin_C_F0500_v1.md#oscillation), applied on \(D_0\) itself, gives
\[
 \frac1{|D_0|}\int_{D_0}
 \left(\sup_{|\zeta-z|\le 3\rho r_n}\log |F_{h,l}(\zeta)|
                         -\log |F_{h,l}(z)|\right)d^2z
         \le C n\sqrt{\rho}=o(g).
\]
Ignore identically zero numerators.
For each leaf the fraction failing (3) or having this deficit greater than \(g\) for any selected \(h\) is at most
\[
 h_2\big(2\epsilon_2+O(w/g)+O(n\sqrt\rho/g)\big).
\]
Average over \(J_0\) and use Markov.
For sufficiently small fixed \(\epsilon_2\) and large \(n\), outside relative area \(\epsilon/2\) at least half the leaves of \(J_0\) pass all these tests at the point.

Cover \(D_0\) by \(O(\rho^{-2})\) subdisks of radius \(\rho r_n\).
On each meeting that last set of points choose one of them and fix the passing leaves \(J\) there.
For every such leaf and every selected \(h\), the numerator upper bound with an additional \(g\) in logarithms holds throughout the subdisk by the distance to the chosen point.
On the common height test at the base, division by \(\Delta^{s+1}\) costs at most another \((s+1)g/s\) beyond canceling \((s+1)H_0/s\).
Take \(V\) on \(J\) to be the span of the columns of the two coefficient matrices \((c_{lu}),(c'_{lu})\) restricted to \(J\).
Its dimension is at most \(2n^{1/100}\).
The Euclidean loss \(\sqrt n\) now gives (1) on the retained points, using also the common row representations.
The total relative loss is at most \(\epsilon\) and there are at most \(n^{3/100}\) pairs, as required.
This argument uses an average of the deficits for the selected leaves, with no union bound over adaptive numerators.

For the menu allow all \(J,U_0\), all row and distinguished leaf choices and all signed supports in (2), whether successful or not, with the fixed formulas of (3).
There are at most \(n^{O(1)}\) choices per leaf for fixed \(k_2\), besides the sets.
Thus the individual menu has logarithmic size \(O(n\log n)\) and is available before the fresh probes.
The pairs just found contradict disk failure at the base in \(\mathcal F\), proving the \(n^{-8}\) estimate.

<a id="transfer"></a>
## The almost sure derivative bound and the comparison

Integrate the estimate in \(z_*\) and sum over the grid disks, the \(k_n\) tuples and the fixed tests.
The expected total area of failure with goodness is summable by bounded overlap.
It tends to zero almost surely.
The ordinary, rank, cut and simultaneous prescription conditions hold eventually almost surely on the actual samples by the indicated inputs.
For the two height deficits and the deficient fraction of minors at each order use [the oscillation bound](Yin_C_F0500_v1.md#oscillation) on larger fixed chart disks, now before any choices of primary sites.
The integrated loss summed over the grid is \(O(n\sqrt{r_n}/w)=o(1)\) per tuple by bounded overlap and averaging over the minors before Markov.
This estimate is deterministic and uniform, so it holds also for the average over tuples.
As disk failure is independent of \(z_*\), the average failed disk area tends to zero almost surely.
Assign points to a first covering disk and add the relative losses of (1).
Outside area \(O(\epsilon)+o(1)\) at least half the tuples therefore succeed, by averaging.
All other fixed-level Gaussian exceptions below have summable expected area.

Use [the probe transfer (10)–(13)](Yin_C_F0698_v1.md#transfer) with the [physical source maps and enlarged products](Yin_C_F0703_v2.md#disk).
In that notation take
\[
 \Theta_{\alpha,h}=\tau\sigma_p^{-1}p_\alpha
                      (\mathcal J N K N z_{\alpha,h})^{\mathsf T}.
\]
Equation (1) bounds the projected observation at the tuple by \(e^{22g}\).
The uniform filter at threshold \(e^{40g}\) works simultaneously for the individual menu since \(\ell_n g\gg n\log n\).
After imposing zero projection into \(V\) the codimension is at most \(k'=\ell_n+\dim V\), with \(k'+1\le m_n,\ k'\log n=o(g)\).
Use [the operator estimate (6)](Yin_C_F0706_v1.md#operator) for the vector inputs, with the translations excluding probes.
The hypotheses on the force projections and \(R,\Phi(L)\) follow from [the enlarged factorization](Yin_C_F0709_v1.md#algebra).
It supplies (12) of the probe transfer at \(e^{45g}\), with an individual space \(E(J,V)\) of dimension at most \(C(1+\log n)^C\dim V\) fixed before the probes, independently of level.
The representations by the full primary rows then give both estimates (13) with \(e^{100g}\).
The sum of all selected spaces over tuples and disks costs at most
\[
 C k_n (1+\log n)^C n^{1/100+3/100+2/100}=o(n)
\]
dimensions, also after adjoining conjugates.

For [both coefficient recoveries](Yin_C_F0698_v1.md#coefficients) only boundedly many individual spaces specify any intermediate sum.
Thus the logarithmic menu cost stays \(O(n\log n)\) and
\[
 n\log n+\ell_n g+k_n=o(k_n g).
\]
The two Gaussian tests and filter have \(O(n^{-20})\) failure per level as there.
The exterior factors preserve the orientations and \(\mathcal J\) exchanges them, so the hypotheses on the probe groups and degrees remain valid.
The [contraction with the two exterior factors](Yin_C_F0703_v2.md#derivative) multiplies each term by \(\tau\) and sums (5) of the enlarged factorization.
Use the flipped terms for reversed endpoints.
The family of all admissible sums of the individual exclusions and their conjugates is finite at fixed size independently of the floor.
As in the coefficient argument choose a deterministic floor so that the expected area of a positive norm at most the floor or a positive derivative maximum at most \(e^{400g}\) times the floor for any such sum is at most \(n^{-4}\).
This removes the floor almost surely off vanishing area, including at zero norm.
On the original unit balls with all variable identifications we get
\[
 \sup_\xi |D p_X(\xi)[X\mathcal V_C(u,v)X]|
                         \le e^{400g}\|p\|_X,\qquad
 \mathcal V_C(u,v)=C^+\otimes uv^{\mathsf T}
                    +(C^-)^{\mathsf T}\otimes vu^{\mathsf T}.
\]
Here \(u,v\) have norm at most one and at least one lies in the common retained complement.
The right side uses the initial balls.
Intersect the events for countably decreasing tolerances and a compact exhaustion, then on each path increase the starting sizes of the stages so all area and relative dimension losses tend to zero.
Use the simultaneous preparations for each finite stage and a single exclusion over its levels and sheets.
The exponent \(400g\) is unchanged because all fixed constants can be absorbed at sufficiently large stage starts.

Finally use [the stack estimate](Yin_C_F0705_v1.md#statement) on the original letters, with its own initial omission, and [the comparison on the actual letters](Yin_C_F0709_v1.md#limit).
Adjoin the required omitted axes, kernel site ranges and conjugates and up to three real dimensions to make the retained dimension divisible by four.
All signed components have their exact transpose signs on this real compression.
The complementary rank argument gives \(\dim\ker X=o(n)\).
Apply [the coupled rank criterion](Yin_C_F0690_v1.md#statement) first on \(X\) at twice the active order with the two slots halved and weights one, transferring the maximum to the actual compressed inverse by the rectangular determinant identity.
The stack bound reduces the sublinear ranks of [the volume comparison (6)](Yin_C_F0709_v1.md#center) to \(O(\log n)\) at logarithmic cost \(o(n)\).
The remaining cost is \(O((1+g)\log n)=o(n)\).
The level calculation thus gives convergence in local area of \(n^{-1}\log|\det(R_n-z)|\) up to one real scalar per size to \(m U_{\mu^{\rm Br}_{R_\infty}}\).
Use [the centered kernel estimate](Yin_C_F0510_v1.md#centering) on the differences at two levels.
Their uniform local \(L^2\) bounds upgrade convergence in product area to \(L^1\), and the distributional Laplacian gives weak convergence because the limit has mass one.
The same kernel gives convergence and uniform bounds in each centered disk norm, hence the moment assertions by bounded convergence.
Integer radii and integer exponents suffice for the common event.
These conclusions use only the original letters, so the extension can be dropped under the given coupling.

## Current assessment

[Selected decision](#decision-vector-packets-reviewed)

## Assessment history

### Decision vector-packets-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T09:56 |
| status | open |
| reason | The proposed argument combines the shrinking-disk prescription with products of primary alphabets, two replacements on each secondary packet and a grid refinement before the determinant comparison. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Dependent component limit](#statement) | Prove almost sure weak Brown convergence and all finite centered disk moments at the two component scales under the stated fluctuation bound. |
| argument | [Physical directions](#argument) | Keep all component coefficients and use the largest component for both marked factors. |
| argument | [Prescriptions](#input) | Verify the simultaneous test on the coarse grid of disks. |
| argument | [Samples and heights](#counts) | Order the widths and check the cuts, labels and minors. |
| argument | [Primary packets](#primary) | Keep positive exterior mass relative to a polynomially small event and a common cube on both drives. |
| argument | [Secondary packets](#secondary) | Subtract two replacements before solving for the distinguished leaf. |
| argument | [Subdisks](#subdisks) | Control the chosen cleared numerators by averaging their local deficits. |
| argument | [Transfer](#transfer) | Sum the almost sure exceptions and apply the coupled rank estimate with the required logarithmic precision. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use the singular convention. |
| dependency | [normalized component assumptions and realization](Yin_C_F0713_v1.md#statement) | Use the component model at zero diagonals. |
| dependency | [the independent vector records and fluctuation bound (1)](Yin_C_F0727_v1.md#statement) | Require the same independent records and uniform fluctuation bounds. |
| dependency | [reference signs](Yin_C_F0709_v1.md#reference) | Use the largest absolute weight of each physical letter. |
| dependency | [the enlarged factorization](Yin_C_F0709_v1.md#algebra) | Allow products of all components while retaining reference middle maps. |
| dependency | [the sampling argument](Yin_C_F0709_v1.md#sample) | Use the same physical sample and border realization. |
| dependency | [the two-component comparison](Yin_C_F0713_v1.md#setup) | Order the two component coordinates and choose the dominant one. |
| dependency | [vector observation estimate](Yin_C_F0710_v1.md#statement) | Apply both observations to the entry vectors. |
| dependency | [sample preparation](Yin_C_F0703_v2.md#sites) | Use the one-class ordinary sets with no diagonal errors. |
| dependency | [full physical inverse with the actual border](Yin_C_F0703_v2.md#directions) | Keep the initial active slots for both orientations. |
| dependency | [common preparation](Yin_C_F0706_v1.md#preparation) | Add the masked probes only for the primary test. |
| dependency | [the simultaneous prescription on shrinking disks](Yin_C_F0727_v1.md#prescription) | Use the simultaneous response at every grid disk with postselected assignments. |
| dependency | [the paired identity drives](Yin_C_F0713_v1.md#drives) | Check the two responses on one parameter vector per axis. |
| dependency | [the two-order calculation](Yin_C_F0698_v1.md#observation) | Prescribe the two zero leaf equations for the actual change. |
| dependency | [the simultaneous prescription](Yin_C_F0681_v1.md#width) | Use common choices of the leaf indices over the tested disk. |
| dependency | [the product area argument](Yin_C_F0681_v1.md#area) | Distinguish area on shrinking disks from the fixed-disk condition. |
| dependency | [the coupled rank criterion](Yin_C_F0690_v1.md#statement) | Use a finite polynomial list for the desired rank and final reduction. |
| dependency | [empty comparison](Yin_C_F0627_v1.md#assembly) | Treat the empty active case. |
| dependency | [the observation with the probes included](Yin_C_F0703_v2.md#primary) | Use the full doubled rows and all the probe groups. |
| dependency | [Boolean bounds (7)](Yin_C_F0664_v1.md#derivative) | Check the Boolean bounds at the selected base. |
| dependency | [the grouping at both maxima](Yin_C_F0624_v1.md#selection) | Fix the initial number of primary positions. |
| dependency | [the ordered grid theorem](Yin_C_F0497_v1.md#statement) | Supply two replacements on each packet with one common pool. |
| dependency | [candidate records and transverse pools](Yin_C_F0713_v1.md#records) | Use two disjoint transverse pools of first neighbors. |
| dependency | [the scalar records](Yin_C_F0441_v1.md#sampling) | Use the ordinary scalar records on single-coordinate letters. |
| dependency | [two heights and point tests](Yin_C_F0698_v1.md#selection) | Check the relative heights before conditioning on the marked products. |
| dependency | [the volume comparison (6)](Yin_C_F0709_v1.md#center) | Use the enlarged center and degree bounds at one class. |
| dependency | [the volume selection](Yin_C_F0643_v1.md#sites) | Take the point tests on the minors before selecting the primary rows. |
| dependency | [the full row representation](Yin_C_F0698_v1.md#primary) | Represent all the right factors on a common tuple of primary rows. |
| dependency | [the rank bound](Yin_C_F0630_v1.md#dimensions) | Keep the same border width on every comparison. |
| dependency | [the rare primary cube](Yin_C_F0681_v1.md#disk) | Use partitions and disjoint axes without conditioning on a rare event. |
| dependency | [box inequality and Jensen over the remaining marks](Yin_C_F0442_v1.md#box) | Select a box in the product of the alphabets. |
| dependency | [the simultaneous maximum argument](Yin_C_F0664_v1.md#positive) | Keep both relative tests at the grouped corners. |
| dependency | [the two scalar equations (6)](Yin_C_F0713_v1.md#equations) | Resolve the two scalar equations with the same change indicators. |
| dependency | [Boolean estimate](Yin_C_F0570_v1.md#statement) | Retain common forms on the actual alternative and deletion conditions. |
| dependency | [both resolvent identities](Yin_C_F0681_v1.md#prediction) | Compute the derivative on the base in both orientations. |
| dependency | [the oscillation bound](Yin_C_F0500_v1.md#oscillation) | Average the deficits of the selected polynomials on the smaller disks. |
| dependency | [the probe transfer (10)–(13)](Yin_C_F0698_v1.md#transfer) | Pass from the individual prediction menu to singular and value estimates. |
| dependency | [physical source maps and enlarged products](Yin_C_F0703_v2.md#disk) | Use the original inputs and their fixed changes of coordinates. |
| dependency | [the operator estimate (6)](Yin_C_F0706_v1.md#operator) | Transfer to all physical inputs with the prescribed codimension. |
| dependency | [both coefficient recoveries](Yin_C_F0698_v1.md#coefficients) | Pass to the coefficient estimates with the simultaneous floor removal. |
| dependency | [contraction with the two exterior factors](Yin_C_F0703_v2.md#derivative) | Recover the derivative for every orientation including the reversed product. |
| dependency | [the stack estimate](Yin_C_F0705_v1.md#statement) | Apply the joint estimate on the actual letters and the final compression. |
| dependency | [the comparison on the actual letters](Yin_C_F0709_v1.md#limit) | Conclude the level limit using the same two rank reductions. |
| dependency | [the centered kernel estimate](Yin_C_F0510_v1.md#centering) | Convert to the weak and centered assertions. |

### Decision vector-packets-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T10:05 |
| status | proved |
| reason | The independent review verifies the rare packet comparisons on both drives, subtraction on the common base, use of the shrinking-disk estimate, and the determinant and centered limits. Zero diagonals, normalized component covariance and the conditional fluctuation bound are retained. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Dependent component limit](#statement) | Prove almost sure weak Brown convergence and all finite centered disk moments at the two component scales under the stated fluctuation bound. |
| argument | [Physical directions](#argument) | Keep all component coefficients and use the largest component for both marked factors. |
| argument | [Prescriptions](#input) | Verify the simultaneous test on the coarse grid of disks. |
| argument | [Samples and heights](#counts) | Order the widths and check the cuts, labels and minors. |
| argument | [Primary packets](#primary) | Keep positive exterior mass relative to a polynomially small event and a common cube on both drives. |
| argument | [Secondary packets](#secondary) | Subtract two replacements before solving for the distinguished leaf. |
| argument | [Subdisks](#subdisks) | Control the chosen cleared numerators by averaging their local deficits. |
| argument | [Transfer](#transfer) | Sum the almost sure exceptions and apply the coupled rank estimate with the required logarithmic precision. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use the singular convention. |
| dependency | [normalized component assumptions and realization](Yin_C_F0713_v1.md#statement) | Use the component model at zero diagonals. |
| dependency | [the independent vector records and fluctuation bound (1)](Yin_C_F0727_v1.md#statement) | Require the same independent records and uniform fluctuation bounds. |
| dependency | [reference signs](Yin_C_F0709_v1.md#reference) | Use the largest absolute weight of each physical letter. |
| dependency | [the enlarged factorization](Yin_C_F0709_v1.md#algebra) | Allow products of all components while retaining reference middle maps. |
| dependency | [the sampling argument](Yin_C_F0709_v1.md#sample) | Use the same physical sample and border realization. |
| dependency | [the two-component comparison](Yin_C_F0713_v1.md#setup) | Order the two component coordinates and choose the dominant one. |
| dependency | [vector observation estimate](Yin_C_F0710_v1.md#statement) | Apply both observations to the entry vectors. |
| dependency | [sample preparation](Yin_C_F0703_v2.md#sites) | Use the one-class ordinary sets with no diagonal errors. |
| dependency | [full physical inverse with the actual border](Yin_C_F0703_v2.md#directions) | Keep the initial active slots for both orientations. |
| dependency | [common preparation](Yin_C_F0706_v1.md#preparation) | Add the masked probes only for the primary test. |
| dependency | [the simultaneous prescription on shrinking disks](Yin_C_F0727_v1.md#prescription) | Use the simultaneous response at every grid disk with postselected assignments. |
| dependency | [the paired identity drives](Yin_C_F0713_v1.md#drives) | Check the two responses on one parameter vector per axis. |
| dependency | [the two-order calculation](Yin_C_F0698_v1.md#observation) | Prescribe the two zero leaf equations for the actual change. |
| dependency | [the simultaneous prescription](Yin_C_F0681_v1.md#width) | Use common choices of the leaf indices over the tested disk. |
| dependency | [the product area argument](Yin_C_F0681_v1.md#area) | Distinguish area on shrinking disks from the fixed-disk condition. |
| dependency | [the coupled rank criterion](Yin_C_F0690_v1.md#statement) | Use a finite polynomial list for the desired rank and final reduction. |
| dependency | [empty comparison](Yin_C_F0627_v1.md#assembly) | Treat the empty active case. |
| dependency | [the observation with the probes included](Yin_C_F0703_v2.md#primary) | Use the full doubled rows and all the probe groups. |
| dependency | [Boolean bounds (7)](Yin_C_F0664_v1.md#derivative) | Check the Boolean bounds at the selected base. |
| dependency | [the grouping at both maxima](Yin_C_F0624_v1.md#selection) | Fix the initial number of primary positions. |
| dependency | [the ordered grid theorem](Yin_C_F0497_v1.md#statement) | Supply two replacements on each packet with one common pool. |
| dependency | [candidate records and transverse pools](Yin_C_F0713_v1.md#records) | Use two disjoint transverse pools of first neighbors. |
| dependency | [the scalar records](Yin_C_F0441_v1.md#sampling) | Use the ordinary scalar records on single-coordinate letters. |
| dependency | [two heights and point tests](Yin_C_F0698_v1.md#selection) | Check the relative heights before conditioning on the marked products. |
| dependency | [the volume comparison (6)](Yin_C_F0709_v1.md#center) | Use the enlarged center and degree bounds at one class. |
| dependency | [the volume selection](Yin_C_F0643_v1.md#sites) | Take the point tests on the minors before selecting the primary rows. |
| dependency | [the full row representation](Yin_C_F0698_v1.md#primary) | Represent all the right factors on a common tuple of primary rows. |
| dependency | [the rank bound](Yin_C_F0630_v1.md#dimensions) | Keep the same border width on every comparison. |
| dependency | [the rare primary cube](Yin_C_F0681_v1.md#disk) | Use partitions and disjoint axes without conditioning on a rare event. |
| dependency | [box inequality and Jensen over the remaining marks](Yin_C_F0442_v1.md#box) | Select a box in the product of the alphabets. |
| dependency | [the simultaneous maximum argument](Yin_C_F0664_v1.md#positive) | Keep both relative tests at the grouped corners. |
| dependency | [the two scalar equations (6)](Yin_C_F0713_v1.md#equations) | Resolve the two scalar equations with the same change indicators. |
| dependency | [Boolean estimate](Yin_C_F0570_v1.md#statement) | Retain common forms on the actual alternative and deletion conditions. |
| dependency | [both resolvent identities](Yin_C_F0681_v1.md#prediction) | Compute the derivative on the base in both orientations. |
| dependency | [the oscillation bound](Yin_C_F0500_v1.md#oscillation) | Average the deficits of the selected polynomials on the smaller disks. |
| dependency | [the probe transfer (10)–(13)](Yin_C_F0698_v1.md#transfer) | Pass from the individual prediction menu to singular and value estimates. |
| dependency | [physical source maps and enlarged products](Yin_C_F0703_v2.md#disk) | Use the original inputs and their fixed changes of coordinates. |
| dependency | [the operator estimate (6)](Yin_C_F0706_v1.md#operator) | Transfer to all physical inputs with the prescribed codimension. |
| dependency | [both coefficient recoveries](Yin_C_F0698_v1.md#coefficients) | Pass to the coefficient estimates with the simultaneous floor removal. |
| dependency | [contraction with the two exterior factors](Yin_C_F0703_v2.md#derivative) | Recover the derivative for every orientation including the reversed product. |
| dependency | [the stack estimate](Yin_C_F0705_v1.md#statement) | Apply the joint estimate on the actual letters and the final compression. |
| dependency | [the comparison on the actual letters](Yin_C_F0709_v1.md#limit) | Conclude the level limit using the same two rank reductions. |
| dependency | [the centered kernel estimate](Yin_C_F0510_v1.md#centering) | Convert to the weak and centered assertions. |
| review | [Independent review](../audits/reviews/Yin_R_F0732_v1.md#finding) | Independent review of the almost sure comparison with dependent components and arbitrary relative component scales. |
