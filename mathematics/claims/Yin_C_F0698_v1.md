---
author: Yin
---

# Moore–Penrose convergence after low-rank transpose defects up to scalar shifts

<a id="statement"></a>
## Arbitrary extensions and multiplicities

For the [singular evaluation question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) use a fixed affine realization
\[
  M_z=\begin{pmatrix}D-z&C\\ B&Q\end{pmatrix},\qquad
  R_n=D(W)-C(W)Q(W)^\dagger B(W),\qquad
  R_\infty=D(s)-C(s)Q(s)^{-1}B(s).
\]
Here \(D\) has order \(m\), \(Q\) has order \(q\), and \(s\) is a free standard semicircular family in a finite von Neumann algebra with faithful normal trace.
Suppose \(Q(s)\) is injective and use its affiliated inverse.
Take [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) under (L-off), (D-trunc), including centered strict upper entries with second absolute moment \(1/n\).
Allow arbitrary coupling over the sizes and restriction to deterministic subsequences.

Suppose that after a common deterministic diagonal unitary conjugation at each size one can choose signs \(\sigma_j\in\{1,-1\}\) so that, writing \(W_j\) for the conjugated letters,
\[
          \frac1n\min_{u\in\mathbb R}
             \operatorname{rank}(\sigma_j W_j^{\mathsf T}-W_j-uI_n)
                      \longrightarrow0\quad\text{in probability}       \tag{1}
\]
for each letter in the realization.
It suffices that the minimum over the finite sign lists of the maximum in (1) tend to zero in probability, as checked below.
The scalar in this hypothesis may be selected on the sample.

Use the Moore–Penrose inverse on every finite sample.
The empirical eigenvalue measures with algebraic multiplicities and masses \(1/(mn)\) converge weakly in probability to the Brown measure of \(R_\infty\) for the normalized output trace.
Their means converge weakly.
Logarithmic potentials centered by their respective unit disk means converge in probability in \(L^v\) on each bounded disk, \(1\le v<\infty\).
All positive finite moments of each such centered error norm tend to zero.

There is no assumption of strict expansion on \(M_z\), no condition on the multiplicities or triangular extensions in its strict flag, and no lower bound for the probability of invertibility of \(Q(W)\).
For instance (1) includes the [example with exponentially close repeated Jordan blocks](Yin_C_F0689_v1.md#statement) for which a pure repeated prescription has exponential cost.
The result gives no general almost sure conclusion.
The rank condition in (1) is exact after removal of a sublinear number of directions.
A small normalized Hilbert–Schmidt norm of the residual alone is not the condition.

<a id="argument"></a>
<a id="preparation"></a>
## A common tuple on ordinary sites

The site conjugation preserves the law assumptions and conjugates the Moore–Penrose evaluation by the corresponding site unitary.
For the variant with a minimum over sign lists, the normalized minimum rank for one letter and sign changes by at most \(2/n\) upon changing a single upper row group.
Use the [bounded differences estimate](Yin_C_F0697_v1.md#shift) simultaneously over the finite lists.
The maximum difference of all the individual normalized minima from their respective expectations tends to zero in probability.
Hence in the variant one can choose a deterministic list minimizing the maximum of the individual expectations, and that maximum tends to zero.
Pass from any subsequence to one on which these signs are fixed.

By [the deterministic rank and median test](Yin_C_F0697_v1.md#statement), use deterministic real shifts \(t_j\to0\), zero for positive signs.
Take \(T_*,P_*\), the median matrices denoted here by \(C_j^{\rm med}\), and
\[
                       F_j=\sigma_j W_j^{\mathsf T}-W_j
                                              -(\sigma_j-1)t_j I_n
\]
there.
The sum of their exceptional counts and median ranks is \(o(n)\) almost surely, and the range property (3) there holds on every ordinary set used here.
Keep the actual matrices on all the exceptional coordinates.

Use the [three groups and the simultaneous changes for the shifted tuple](Yin_C_F0694_v1.md#selectors) with the fixed signs, flag and regular sheets there.
Put \(d=m+3q\).
The three diagonal groups of the unbordered pencil are \(Q^*,M_z,Q^*\), in upper triangular order.
Work with the changed physical coefficients \(A_0,A_j\) on the original letters, using the current shifts in the changes on both orientations.
Let \(N_j\) denote the combined coefficients on the two copies of these groups, with the shift incorporated in the drift,
\[
       N_0=\operatorname{diag}(A_0+\sum_{j>0}t_j A_j,\
                                  (A_0+\sum_{j>0}t_j A_j)^{\mathsf T}),
       \qquad
       N_j=\operatorname{diag}(A_j,\sigma_j A_j^{\mathsf T})\quad(j>0).
\]
Use the pure active selector \(P\) in the two orientations and the anti-automorphism
\(\Phi(H)=\mathcal J H^{\mathsf T}\mathcal J\) with \(\mathcal J\) exchanging the copies.
Thus \(\Phi(N_j)=\sigma_j N_j\), including \(\sigma_0=1\).
The active positions are the nonconstant channels in the middle, of total order \(a\) per orientation.
When \(a=0\) the [empty comparison](Yin_C_F0627_v1.md#assembly) already gives the result, together with the centered argument below.

For the actual scalar letters \(W_j\) use the tuple
\[
                N^W_0=N_0-\sum_{j>0} t_j N_j,\qquad
                N^W_j=N_j\quad(j>0).                                 \tag{2}
\]
Its first evaluation is the actual changed pencil.
Adding \(\sum_j\sigma_j A_j^{\mathsf T}\otimes F_j\) to its second evaluation gives the actual transpose, since \(W_j^{\mathsf T}-\sigma_j W_j-(1-\sigma_j)t_j I_n=\sigma_j F_j\).
In particular its full nullity is \(o(n)\) almost surely uniformly on the regular compacts.
Indeed this holds for the actual unbordered pencil and its transpose by the [uniform singular comparison](Yin_C_F0626_v1.md#variables), using the diagonal strict layers and triangularity as in [the reverse exchange test on the full flag](Yin_C_F0664_v1.md#exchange).
The channel changes are invertible and the difference has rank \(o(n)\).
All dimension bounds can use sufficiently slow deterministic sublinear schedules.
The shifts in (2) are now common on the two orientations.
They preserve the normalized spaces and all the bounded expression properties by [the change of substitution](Yin_C_F0653_v1.md#flip).
Indeed the new substitution is the old one times a normalized input matrix tending to identity.
The inverse of the latter is a polynomial with bounded coefficients in that matrix by the characteristic polynomial.
In particular \(P\) retains a bounded input expression with every term containing a noise.

Use [the preparation and two cuts for the median test](Yin_C_F0697_v1.md#cuts).
Include in the omitted set \(T\) the deterministic \(T_*\), the large diagonal sites and the required first sites for the auxiliary columns.
Take \(\mathcal E\) on \(O=T^c\) containing both omitted ranges, all \(C_j^{\rm med}\) ranges and their conjugates restricted to \(O\), the coordinate space on \(P_*\cap O\) and the independent Gaussian lists for both transverse borders.
Use the [ordinary preparation with additional subspaces](Yin_C_F0680_v1.md#statement) with initial interval \(A_{\rm res}\) and put \(O_1=O\setminus A_{\rm res}\).
Use sufficiently late starts for \(m_n\gg n^{3/100}\), where \(m_n\) is the threshold of the two exterior ranges, and to include the deterministic sublinear bounds needed in that preparation.
At each fixed stage its switching fraction is positive.
Use masked independent probe groups vanishing on the reserved interval, included in the extra space for the primary site test and absent in the operator test.
Use the same sets in both tests, and choose availability using the projection bound for every required bounded sparse support size before drawing the interior marks.
None of the probes are needed for availability of the identity drives.
One may use the space without probes for that choice.

After restriction to \(O\), any of the physical equations and their transposes can be placed in the combined system (2) modulo \(\mathcal E\) in each channel.
In particular the entire new error from \(F_j\) on \(O\times O\) lies there regardless of the norms of the unknowns.
Inputs on \(T\) in the original equations give the two omitted ranges.
This use of the original equations precedes changing the ordinary coefficients.
For the comparison edges only use the positions with exact signed differences (4) of the median test.
Thus \(P_*\), availability and \(O_1\) are the same across all the actual changes in a comparison.

<a id="inverse"></a>
## The original inverse and the perturbations to be tested

Take the [initial inverse on the three physical groups](Yin_C_F0664_v1.md#initial)
\[
                     X=I^*J^*G J I,\qquad \Delta=\det G^{-1}.
\]
Here \(I\) inserts \(O_1\) and \(J\) inserts the \(a\) active positions in the changed physical pencil.
Use the actual rank-\(k\) independent Gaussian border for \(k=\dim\ker Q(W)\), with common initial segments of the two independent lists.
All sampled widths are dominated almost surely by deterministic \(o(n)\) bounds.
Use the triangular changes already chosen, identical for a given size and level at every member of an exchange.
For equal widths the border is fixed.
Write \(Z\) for the corresponding inverse of the changed completion compressed to the active channels on a common real site complement, as in [the shifted comparison](Yin_C_F0694_v1.md#statement).
On omitting all physical site images of the two kernel spaces and their conjugates as well as \(O_1^c\), the compression of \(X\) agrees with \(Z\) by [the physical source identities](Yin_C_F0694_v1.md#sources).
Their proof only uses the actual three groups, triangular changes and the transverse border at actual kernels.
It does not replace the original inverse by an inverse on the exactly signed square.
This also gives \(\dim\ker X=o(n)\) and \(\operatorname{rank}X\ge2a\) eventually off the singular levels.
Indeed before the common site exclusions one can first compress the whole changed inverse to the retained middle coordinates.
For the active rank bound one needs additionally the control of the constant positions.
We spell this out.

On the ordinary sites before the final reduction the constant-to-constant square of the changed completion differs by rank \(o(n)\) from a block upper triangular matrix whose diagonal entries are the fixed constant strict factors evaluated on the array.
The rank change includes the completion and any site omissions.
These diagonal factors have nullities \(o(n)\) by their free injectivity and the weak singular laws, so the same is true of the whole constant square by triangularity.
If \(A\) is the invertible changed completion and \(A^{-1}\) compressed to the active square has a kernel, \(A^{-1}\) sends that kernel into the complementary space and its image is in the kernel of the complementary square of \(A\).
This is an injection.
Including \(o(n)\) deleted site directions in the complement increases that nullity by at most \(o(n)\), by row and column restriction.
The asserted initial bounds follow from the common compression.
This argument uses the full set of active positions, including all copies.

Use the finite lists \(C_\nu=(C_\nu^+,C_\nu^-)\) of [the bounded word construction](Yin_C_F0694_v1.md#lists).
Every such pair is a bounded sum of
\[
                        C=L N_j K N_j R,\qquad j>0,                   \tag{3}
\]
by [the repeated marker construction](Yin_C_F0694_v1.md#words).
In these formulas \(L,K,R\) are the indicated output action, output-to-input map and input action, supported on \(P\) on both sides.
They have bounded word expressions.
Thus \(K\in\mathscr R P\mathscr T\), and \(R,\Phi(L)\) are through products in \(\mathscr R P\mathscr R\).
The spaces are for (2).
For the [operator test on selected outputs](Yin_C_F0695_v1.md#operator) take both idempotents to be \(P\).
Indeed the bounded inverse maps \(D_*,T_*\) of the repeated marker construction give \(P=D_*T_*\) on output.
For any full listed map \(T'\) from output to input,
\[
                            T'P=(T'D_*)P T_* .
\]
This is a bounded product of the required kind by the substitution space identities.

For site columns \(u,w\) on \(O_1\) put
\[
                 V_C(u,w)=C^+\otimes u w^{\mathsf T}
                                +(C^-)^{\mathsf T}\otimes w u^{\mathsf T} ,
\]
using the active coordinates of \(C\).
Let \(g_0=n/(\log n)^6\).
For each fixed finite family of polynomials \(p\) of the physical pairings of the blocks of \(X\), keep all variable identifications and take the norm \(\|p\|_X\) on the initial unit balls.
Allow coefficients polynomial in the \(C_\nu\), as required in [the coupled rank test (5)](Yin_C_F0690_v1.md#statement).
They are held fixed in differentiation.
We will prove, for the lists above, with a common real site complement \(U\) of codimension \(o(n)\) in probability, off sets of area tending to zero in probability on regular compact sets,
\[
          \max_\xi |D p_X(\xi)[X V_C(u,w) X]|
                          \le e^{400g_0}\|p\|_X                       \tag{4}
\]
for \(\|u\|,\|w\|\le1\) with at least one of the endpoints in \(U\).
A real site complement denotes the complexification of a real subspace.
The exclusions are independent of level and sheet and can include all the preceding omissions.
It suffices to prove this on each product (3) and add the bounds, with room in the exponent.
The reverse orientation is obtained by \(\Phi(C)=\Phi(R)N_j\Phi(K)N_j\Phi(L)\), since \(\sigma_j^2=1\), and \(V_C(u,w)=V_{\Phi(C)}(w,u)\).

<a id="observation"></a>
## A scalar leaf expression with both orientations

Fix a product (3), write \(A=A_j,\ \sigma=\sigma_j,\ N=N_j\) in this calculation, and work with one multilinear part of \(p\) by [polarization with shared variables](Yin_C_F0655_v1.md#polynomials).
Let its degree in the pairings be \(s\ge1\).
Each monomial uses \(2s\) independent site groups, each once, with separate occurrence labels \(\alpha\) if necessary.
Denote by \(p_\alpha\) the corresponding partial derivatives in the pairings.
Each pairing \(g_\alpha^{\mathsf T} X f_\alpha\) uses the placements into the specified channels.
For one independent tuple \(\omega\) of circular Gaussian site groups with variance \(1/n\), restricted from full columns to \(O_1\), let
\[
 z_{\alpha,l}=\binom{x_{\alpha,l}}{y_{\alpha,l}},\qquad
 x_{\alpha,l}=\pi_l G J I f_\alpha,\qquad
 y_{\alpha,l}=\pi_l G^{\mathsf T} J I g_\alpha .
\]
The injection and extraction at any physical site are \(I_l,\pi_l=I_l^{\mathsf T}\).
The \(z\)'s solve (2) on \(O\) up to the stated translations with actual sources on \(P\).
For site contractions write \(z_{\alpha,u}=\sum_{l\in O_1}u_l z_{\alpha,l}\).
Its active coordinates are the corresponding contractions of \(X f_\alpha,X^{\mathsf T}g_\alpha\).

Take one primary list of \(h_2\) distinct sites, where \(h_2\) is the full width of the row of entries of all \(z_{\alpha,h}\).
Use disjoint primary and secondary cuts for this color.
Take a fixed sufficiently large number of grouped axes on each primary row.
At a primary center \(h\) write the varying increment as \(I_h\alpha_0(y)+\beta_0(y)\pi_h\), with blocks \(d_l A,\bar d_l A\) from a change of weight \(d_l\) from \(h\) to \(l\), extended linearly in the axis parameters.
Write \(s_b\) for the base and \(t'\) for the alternative after changing two leaves at a secondary center \(i\), with equal border width.
Then
\[
       G_{t'}^{-1}-G_{s_b}^{-1}=I_i u_0+v_0\pi_i,
           \qquad u_0=\sum_l d_{il} A\pi_l,\qquad
                         v_0=\sum_l\bar d_{il} I_l A                  \tag{5}
\]
for the actual two weights.
We need the following equations at \(t'\),
\[
 \begin{split}
        \alpha_0(y)G_{t'}v_0=0,\qquad &u_0G_{t'}\beta_0(y)=0,\\
        \alpha_0(y)G_{t'} I_i=\sigma A(K^-)^{\mathsf T},\qquad
                    &\pi_i G_{t'}\beta_0(y)=K^+ A .                  \tag{6}
 \end{split}
\]

Apply the [identity prescription with varying coefficients](Yin_C_F0696_v1.md#statement) for order \(2d\) with scalar drives \(\bar d_l\) in both orientations, including the group signs.
Indeed solving for every coordinate with the two physical inverses gives a block diagonal solution list of exactly the required form on \(O\).
Here one uses (2) and the extra ranges in (3) of the median test.
The omitted columns, the new terms from the transpose defect and the Gaussian border terms are unrestricted translations.
Disjoint nonempty groups give least stretch at least \(1/(3n)\) by (4) of that test.
Prescribe the paired \(K\) of (3) on the identity responses.
Multiplying on the right by the primary coefficient and using \(d_l=\sigma\bar d_l\) gives the second line of (6).
The first line uses at most \(2d^2\) additional rows on the two secondary leaves.
Use \(4d^2+2d^2\) axes beyond the fixed common homogeneous equations and deletions.
The [reverse average](Yin_C_F0696_v1.md#reverse) applies at cost \(e^{129(\log n)^3}\).
In this application eligibility is further restricted by the median test on the candidate records.
This only discards exchanges in the witness count, since each remaining exchange still has weight at most \(C/(n b_n)\) times its required old present mark.
The number of possible exceptional endpoint sets is \(e^{o(n)}\).
The full records of all the selected changed edges lie outside the fresh rectangle.
The conditional interpolation bound uses the original independent fresh entries, without imposing the exposed-product success conditions on this rectangle.

Use [the Boolean derivative calculation (7)–(8)](Yin_C_F0664_v1.md#derivative) on the grouped primary cube.
For \(F\) the determinant ratio to the base and \(X'\) the changing matrix, if the corners give bounds \(M_0,M_1\) on \(F^s,F^s p(X')\) respectively, this calculation yields
\[
           \left|\sum_l d_{il}Y_{h,l}\right|
                         \le C\|y\|(M_1+|p(X)|M_0),
           \qquad
       Y_{h,l}=\sigma\sum_\alpha p_\alpha
                       z_{\alpha,l}^{\mathsf T}\mathcal J N K N z_{\alpha,h}.
                                                                        \tag{7}
\]
Here the probes are understood in the evaluations of \(p\).
In detail the homogeneous conditions annihilate the alternative linear forms and diagonal reductions and include
\(\alpha_0(y)G_{t'}J I f_\alpha=0,\ g_\alpha^{\mathsf T} I^* J^*G_{t'}\beta_0(y)=0\).
The Boolean estimate for the factored differences in (5) uses boundedly many forms and deletions determined by the fixed degree and number of occurrences.
The common conditions on \(t'\) precede the choice of secondary center.
They use no particular shape of \(K\).
Both orders of the resolvent identity and (6) leave the two summands
\[
  \sigma y_{\alpha,h}^{\mathsf T} A (K^-)^{\mathsf T} A x_{\alpha,l},
       \qquad
  \sigma y_{\alpha,l}^{\mathsf T} A K^+ A x_{\alpha,h}
\]
in units of the forward edge weight, since \(\bar d_{il}=\sigma d_{il}\).
These are the expansion in (7).
All scalar coefficients of \(p\) are the same on the cube, since the shifts and all the channel lists depend only on the size and level.
Each derivative is taken with the full polynomial before estimating its modulus.
In particular no estimate on its individual summands is needed.
The expression \(Y_{h,l}\) is computable at the base alone.

<a id="primary"></a>
## Recovering the right multiplier at the primary sites

Let \(P_h\) denote the row of entries of all \(z_{\alpha,h}\), and \(P^\mu\) the corresponding row formed with \(R z_{\alpha,\mu}\) for a site \(\mu\in O_1\).
We use the **full** first row even if \(N K N\) vanishes on some of its entries.
For a row combination \(P_h\lambda\) take the same linear combination of the columns in the two orientations in the scalar estimate [on bounded products (2)](Yin_C_F0695_v1.md#statement).
On the right all these sources are in the translations once the masked probes are included.
There are no sparse terms and no extra spaces.
The estimate with multiplier \(R\) yields for any fixed \(\eta_0>0\), on each set of at least \(\eta_0 n\) available sites,
\[
                 \max_\mu |P^\mu\lambda|
                    \le e^{C(\log n)^2}
                         \max_{h\text{ in the set}} |P_h\lambda|,       \tag{8}
\]
absorbing the factor \(\sqrt n\).
It holds simultaneously for every \(\lambda\).
The map \(R\) need not be a pure unit.
Neither a separate change of axes nor an inverse on the span of the \(P^\mu\) is used.

Apply [the volume selection on ordinary rows](Yin_C_F0643_v1.md#sites) to \(P_h\) in the primary pool.
As in [the choice of a full list on a disk](Yin_C_F0664_v1.md#selection), a fixed positive fraction of ordered \(h_2\)-tuples give representations of the rows at a fixed positive fraction of that pool.
This uses the minor deficit tests at the prescribed point, padding the chosen tuples to the full width and allowing zero rank.
The coefficients have sum of absolute values at most \(e^{g_0/100}\) off relative area \(O(n^{1-1/1000}/g_0)\).
Take \(\eta_0\) smaller than the guaranteed site fraction, then apply (8) on those sites.
By factoring the target functional through the selected row map, every \(P^\mu\) is a combination of the selected \(P_h\) with sum of absolute coefficients at most \(e^{g_0/40}\).
Indeed the norm on the image with the maximum coordinate norm has this bound, so one can extend the functional to all coordinates with the same bound.
The combination is common to both orientations and to all occurrences for that \(\mu\).

<a id="selection"></a>
## The choices on one sample

We give details of passing (7) and (8) through the positive probability comparison, since the coefficients and projections are allowed to move.
Use a positive deterministic floor \(\epsilon_n\) and put \(\sigma_p\) equal to the maximum of this floor and the absolute values of the coefficients in the independent Gaussian groups of the multilinear part.
Equivalently use its evaluations on coordinate tuples along with the floor.
Use the same bounded-overlap disk grid of radius \(n^{-1/200}\) on each regular compact, and require the enlarged disks to lie inside regular charts.
For one disk \(D'\) use
\[
        H_0=\log\sup_{8D'}|\Delta|^s,\qquad
        H_1=\log\sup_{8D'}|\Delta|^s\sigma_p,\qquad
        t=H_1-H_0 .
\]
When clearing channel denominators use the same common multiplier in the two heights.
The primary coefficient list after clearing has degree \(O(n)\) in fixed field generators, by [the degree calculation for the channel lists](Yin_C_F0694_v1.md#degree) and expansion of the fixed-width cofactors.
Indeed the determinant in the three groups has size \(O(n)\), each row uses bounded-degree entries after one common denominator, and the degree of the test in the pairings is fixed.
The same applies to the site minors in (8) and the numerators in (7), with the latter using at most \(s+1\) inverse factors.
All expressions are meromorphic in the sheet variables with ordinary transpose and no conjugation of the level.
The determinant ratios and both height lists have primary degree at most \(2d h_2 s\), by the rank bound on the changed stars at a fixed width.
This last bound counts the degree in the cube variables.

Fix positive probability and area tolerances.
For a single probe tuple and the disk, we need (8) with its selected representation, and for each selected \(h\) a pair \(J',V'\) with
\[
       J'\subset O_1,\qquad |J'|\ge\eta n,\qquad
       \dim V'\le n^{2/100},\qquad
       \operatorname{dist}\big((Y_{h,l})_{l\in J'},V'\big)
                      \le e^{t+20g_0},\qquad e^t\le e^{2g_0}\sigma_p . \tag{9}
\]
Here \(V'\) denotes the prediction space in the leaf variables on \(J'\).
Use at most \(n^{3/100}\) pairs on a disk per selected site and tuple, and a fixed \(\eta>0\) depending on the tolerances.
The pair used at an individual retained level may be any one on this disk list.
The required discrete menu is the same as for [the return to a common base](Yin_C_F0664_v1.md#leaves).

Here are the substitutions in [the positive section argument](Yin_C_F0664_v1.md#positive).

* At any specified point of the disk charge deficits above \(w_0=n^{1-1/1000}\) on the two heights and on the required fraction of site minors at each order, using generic ranks.
  Their integrated costs tend to zero after summing over disks, by [the degree and oscillation estimate](Yin_C_F0500_v1.md#oscillation), exactly with the degree \(O(n)\) just checked.
  The average minor tests precede selection of the sites.
  Use also the simultaneous ordinary, rank, Gaussian norm and availability events and (8).
* If failure of the disk goal together with goodness at that point has probability above the fixed tolerance, choose the exterior section with the two surviving products of marks in the median test.
  Before choosing the section impose the simultaneous reverse bounds and marked incidence tests at the required tolerances, at cost tending to zero.
  Keep a single residue of \(k\) modulo an integer greater than \(2q(h_2+1)\).
  The [rank change on these stars](Yin_C_F0630_v1.md#dimensions) gives equal actual widths whenever the compared members have that residue.
  Gaussian prefixes, the channel lists, the initial mask and the row and column slots are the same for such members.
  All these inputs are fixed before the retained marks, apart from the width whose equality was just verified.
* A positive proportion of primary tuples passes the site selection on each such member.
  Average to fix one tuple with positive retained probability.
  The [positive product box argument](Yin_C_F0630_v1.md#grids) now fixes a pair of words of distinct marked neighbors in each primary row with common positive exterior mass on all corners.
  Use the same primary degree bound and simultaneous maximum grouping for the two cleared lists as in the positive section argument.
  This fixes grouped axes, primary base and exterior records leaving a fixed positive lower bound \(p_0\) for the probability of the event on the secondary product.
  All counts and \(p_0\) can be fixed from the original probability tolerance before choosing the reverse failure tolerance and leaf incidence fraction.
  The grouping uses only the one color in this test.
* The submean bounds with the base deficits give \(M_0=e^{2g_0},\ M_1=e^{t+2g_0},\ e^t\le e^{2g_0}\sigma_p\) and \(M_1+|p(X)|M_0\le e^{t+5g_0}\) off relative area \(O(w_0/g_0)\).
  The common clearing factors cancel.
  This includes the projected row representations derived from (8) at the base.
  The Boolean counts are independent of the primary list width before taking sufficiently many axes.
  In particular the common second equations on a given member have the same slots at all the corners being compared.

For the secondary product apply [the positive return estimate](Yin_C_F0630_v1.md#returns) with constant scores to this event.
The reverse tests hold on the actual alternative, simultaneously over the fixed primary choices.
Take their tolerances small relative to \(p_0\) and the permitted area loss.
This supplies one member with at least \(c n b_n\) marked row-leaf pairs having a return in the event with insertion leaf in one pool of \(O(\log n)\) leaves.
For each such return (6) holds simultaneously at the selected primary sites outside the chosen small relative area.
At passing levels, divide (7) by the removed nonzero edge weight.
The result is
\[
             |Y_{h,l}-c_{ill'}Y_{h,l'}|\le e^{t+9g_0},
                     \qquad c_{ill'}=-d_{il'}/d_{il}.
\]
Indeed the reciprocal weight costs at most \(3n\) and the cost in (6) is \(e^{o(g_0)}\).
The ratios are now in a menu fixed by the candidates.
By Markov at least half the pairs pass off a further small relative area.
Use [the prescribed-coordinate test](Yin_C_F0635_v1.md#statement) with the full one-dimensional direction space and one retained candidate per pair as in the common base calculation.
Its first test is automatic, its second is the last display, and the marked test precedes the section.
The retained product laws and incidence counts were checked even after removing positions failing the median condition.
It gives (9) with the stated lists, contradicting disk failure.
The total individual menu size is at most \(\exp(C n\log n)\) independently of the probe values.
This proves the disk implication.

<a id="transfer"></a>
## Passing from selected tests to the left multiplier

Use \(k_n=\lceil(\log n)^{22}\rceil\) independent probe tuples, \(l_n=\lceil(\log n)^9\rceil\).
Apply [the averaging over probe tuples](Yin_C_F0664_v1.md#transfer) to (9).
More explicitly, integrate first in the specified point on each disk and sum with the disk areas.
The expected average area lost over tuples is bounded by a constant times the sum of the two tolerances plus \(o(1)\).
A point where fewer than half the tuples pass costs at least half the total density at that point.
Markov's inequality now yields the required successful half outside arbitrarily small area with arbitrarily high probability by choosing the two tolerances small first.
Only after those choices fix the implied positive \(\eta\) in (9) and the associated ordinary recovery constants.
One need not condition the recovery estimates on the full array belonging to any chosen section.

For a fixed level and tuple of input groups \(h'\) in the same placements as \(\omega\), write \(z_{\alpha,l}(h')\) for the corresponding columns.
For a list of rows \(\Theta=(\Theta_\alpha)\) of length \(2d\) per occurrence define linear operators
\[
  \begin{split}
      (\mathcal L_\Theta h')_l&=\sum_\alpha\Theta_\alpha z_{\alpha,l}(h'),\\
      (\mathcal Y_\Theta h')_l&=\sum_\alpha\Theta_\alpha\Phi(L)
                                                z_{\alpha,l}(h')
                    \qquad(l\in O_1).
  \end{split}
\]
For \(h\) selected use
\[
       \Theta_{\alpha,h}
         =\sigma\sigma_p^{-1} p_\alpha
                             (\mathcal J N K N z_{\alpha,h})^{\mathsf T}.
\]
Thus (9) gives
\[
                    \|\pi_{(V')^\perp}\pi_{J'}
                             \mathcal L_{\Theta_h}\omega\|\le e^{22g_0} .
                                                                         \tag{10}
\]
Use the [uniform filter and shared probe groups](Yin_C_F0655_v1.md#transfer) on this single stack of independent columns.
Its weight parameters are a fixed number of complex entries and the operators are linear in them even for the transposed placements.
The menu preceding the probes has logarithmic size \(O(n\log n)\).
Since \(l_n g_0\) dominates this bound, except on probability \(O(n^{-20})\) at each level, (10) gives simultaneously
\[
                 s_{l_n}^\downarrow
                     (\pi_{(V')^\perp}\pi_{J'}\mathcal L_{\Theta_h})
                                                        \le e^{40g_0} . \tag{11}
\]

On a subspace of codimension at most \(k'=l_n+\dim V'\) we therefore have \(\|\pi_{J'}\mathcal L_{\Theta_h}h'\|\le e^{40g_0}\|h'\|\), by also killing the component in \(V'\).
Use the sparse operator test (9) of the product estimate on the physical solutions, with \(\Phi(L)\) as the tested input multiplier, \(J'\) as observation set and \(V'\) as extra observation space.
The original forces are inserted on \(P\) in every channel by \(J I\) in the two orientations.
In particular the output idempotent condition holds as checked after (3).
The translations are those without the probe groups.
All of the \(F_j\) errors are already in these spaces even on the sparse test columns.
We have \(k'+1\le m_n\) and \(k'\log n=o(g_0)\), and \(|O_1|-\dim\mathcal E=n-o(n)\).
Consequently there is a site space \(E(J',V')\) on \(O_1\) of dimension at most \(C(1+\log n)^C\dim V'\), obtained by restriction from \(O\), with
\[
       \operatorname{dist}(\mathcal Y_{\Theta_h}h',E(J',V'))
           \le e^{45g_0}\left(\|h'\|+
                \|\pi_{(V')^\perp}\pi_{J'}\mathcal L_{\Theta_h}h'\|\right)
                                                                         \tag{12}
\]
for all \(h'\).
These spaces are fixed for the individual menu pairs before the probes, independent of weights and level.
No coefficient of a row \(\Theta_{\alpha,h}\) has been bounded separately.

Let \(\Theta^\mu\) use the formula for \(\Theta_h\) with \(R z_{\alpha,\mu}\) in place of \(z_{\alpha,h}\), and let \(E_j'\) for successful tuple \(\omega_j\) be the sum of the spaces for its \(h_2\) selected observations at the given level.
The representations after (8) hold simultaneously in all the rows before applying the fixed linear map \(\mathcal J N K N\).
Their coefficients therefore also represent \(\Theta^\mu\) by the \(\Theta_h\), at the same cost.
Use (11) and (12) on the intersection of the \(h_2\) subspaces for the projected small singular values, and (10) and (12) on the tuple itself.
Writing \(\Pi_j\) for projection off \(E_j'\) gives
\[
 \begin{split}
       s_{1+h_2 l_n}^\downarrow
                   (\Pi_j\mathcal Y_{\Theta^\mu(\omega_j)})&\le e^{100g_0},\\
        \|\Pi_j\mathcal Y_{\Theta^\mu(\omega_j)}\omega_j\|
                                                         &\le e^{100g_0}.
 \end{split}                                                           \tag{13}
\]
The cost of summing all selected spaces over tuples, levels and disks is at most \(C k_n n^{1/100+3/100+2/100}(1+\log n)^C=o(n)\) by the disk count and (9).
Use their sum and its conjugate, with further exclusions as required, independently of the level.
For different tests and products take the sum of their exclusions.

<a id="coefficients"></a>
## The coefficient argument with general channel products

The [two coefficient recoveries for shared variables](Yin_C_F0655_v1.md#interpolation) require care with the paired columns.
In each occurrence \(p_\alpha\) omits its two input groups, and the factor \(N K N R\) is block diagonal in the orientations.
Multiplication by \(\mathcal J\) exchanges them.
Thus for each entry of \(\Theta^\mu_\alpha\) the primary term uses exactly the group opposite to the one used by the corresponding component of the leaf term.
The matrix \(\Phi(L)\) preserves the two orientations.
Consequently \(\Theta^\mu(\omega)\) is a vector polynomial of degree \(2s-1\) and degree at most one in each independent group, and \(\mathcal Y_{\Theta^\mu(\omega)}\omega\) is multilinear of degree \(2s\).
All channel coefficients and \(\sigma_p\) are independent of these groups.
This reasoning applies occurrence by occurrence, including when a group changes its role between monomials.

For clarity, the first recovery expresses the coefficient vectors of \(\Theta^\mu\) by its values on any successful half of the tuples with sum of absolute coefficients at most \(e^{2g_0}\).
Use a maximum-volume basis of those values, of bounded size, and take \(E_\circ\) equal to the sum of the corresponding \(E_j'\)'s.
By the first bound of (13), every coefficient operator after projection off \(E_\circ\) has norm at most \(e^{105g_0}\) outside \(O(l_n)\) leading singular directions, using the intersection of the respective small singular subspaces.
For each possible \(E_\circ\) choose a maximum-volume basis among the coefficient vectors.
The leading output directions of their projected operators span a space \(L'\) of dimension \(O(l_n)\), with norms at most \(e^{106g_0}\) off this space for all projected coefficient operators by replacement.
All choices of \(L'\) for each possible \(E_\circ,\mu\) can be specified from the unprobed operators.

For the second recovery use \(\pi_{L'}\pi_{E_\circ^\perp}\mathcal Y_{\Theta^\mu(\omega)}\omega\).
The coefficient span has dimension \(O(l_n)\).
The simultaneous square-free Gaussian estimates in the cited proof apply to both polynomials, with \(O(n^{-20})\) failure per level.
Indeed the logarithmic menu cost is \(O(n\log n)\) since only boundedly many individual spaces define each \(E_\circ\).
This and the mesh and subset costs \(O(l_n g_0+k_n)\) fit the exponent of order \(k_n g_0\).
The second recovered coefficients again use successful values at cost at most \(e^{2g_0}\).
Project further off the sum \(E_*\) of all selected spaces including conjugates.
The projected values are bounded by (13) and the polynomial norm estimate on the part off \(L'\), since the individual space of every successful tuple is included.
The same norm estimate controls the discarded component of every coefficient.
It follows that each coefficient of \(\pi_{E_*^\perp}\mathcal Y_{\Theta^\mu(\omega)}\omega\) has norm at most \(e^{125g_0}\).
These estimates require no independence of \(E_*\) from the drawn tuples.

For \(u\) in this conjugation-invariant complement, contraction gives by [the two-orientation identity (18)](Yin_C_F0694_v1.md#bilinear)
\[
 \begin{aligned}
      u^{\mathsf T}\mathcal Y_{\Theta^\mu(\omega)}\omega
        &=\sigma\sigma_p^{-1}\sum_\alpha p_\alpha
           (\Phi(L)z_{\alpha,u})^{\mathsf T}
                                 \mathcal J N K N R z_{\alpha,\mu}\\
        &=\sigma\sigma_p^{-1} D p_X(\omega)
                              [X V_C(u,e_\mu) X].
 \end{aligned}
\]
Here \(e_\mu\) is the site coordinate vector.
All outer multipliers are supported on \(P\), so this formula uses just the initial active coordinates after the contractions.
There are polynomially many coordinates and coefficients.
Expansion on both unit balls and undoing polarization give (4) with the norm replaced by its maximum with \(\epsilon_n\), with exponent \(300g_0\) after summing all fixed products and using the flipped tests.

Use the [finite-menu removal of the floor](Yin_C_F0648_v1.md#polynomials).
For each size the possible final sums of recovery spaces and their conjugates belong to a finite family independent of the floor.
The same is true including the initial exclusions, with a fixed rule for any further real coordinate deletions.
The test norm and the derivative maximum for each such space are measurable at each level.
Choose the floor so that the expected area of a positive norm below it or a positive derivative maximum at most \(e^{400g_0}\epsilon_n\) in that family is at most \(n^{-4}\), using continuity of measure from above and a union at the given size.
Thus the estimate holds also at zero norm off the stated area loss.
This proves (4), integrating the pointwise Gaussian exceptions as well.

<a id="comparison"></a>
## From the fixed derivative list to the full empirical measure

Use (4) for the finite polynomial family of the [two rank reductions and derivative test](Yin_C_F0690_v1.md#statement) with rank parameter \(2a\), weights one and channel matrices \(\tfrac12 C_\nu^+,\tfrac12(C_\nu^-)^{\mathsf T}\).
The endpoint with the restriction in (4) is in the final complement, the other in the initial space.
For the initial \(X\) the rank and nullity hypotheses were verified above, with site dimension \(|O_1|\).
Thus (6) of that test bounds the initial maximum at rank \(2a\) by \(e^{O(g_0)}\) on the final support.
The same bound holds for \(K_{2a}(Z)\) because the site inclusion is real, preserves rank and norm, commutes with transpose on lifting site matrices and the determinant identity for rectangular factors transfers the perturbed product.
This uses the derivative estimate only on \(X\), so there is no need to compare a polynomial norm on a compression with its norm on the initial space.

For the final site exclusion \(E\) include the initial sites and ranges needed for \(Z\), the conjugate exclusions from (4), all axes on \(T_*\cup P_*\), the \(C_j^{\rm med}\) ranges and their conjugates and the initial exclusion \(E_0\) in the [stack estimate for the moving inverse](Yin_C_F0694_v1.md#stack).
Use up to three further real dimensions to make \(n-\dim E\) divisible by four.
We verify where exact signs enter the [determinant and potential comparison](Yin_C_F0694_v1.md#statement), since our full matrices need not have them after the shifts.

* The channel calculation uses just the formal sign and the scalar shifts.
  The representation (9) in [the paired algebra](Yin_C_F0694_v1.md#algebra) is needed only on the common site complement.
  The letter \(W_j-t_j I_n\) there has exactly the required transpose sign by the last identity of the median test.
  The completion corrections vanish between these complements.
  Thus both entries of (9) on that complement are precisely the diagonal and upper triangular entries required for the symmetric center.
  The ordinary products, coefficient tails and the rank comparison on that square apply unchanged.
* In [the complementary polynomial](Yin_C_F0694_v1.md#polynomial), all entries meeting the omitted site axes are still the actual entries.
  Their number per permutation and their degrees are bounded in exactly the same way.
  The volume and both finite and free determinant identities concern the original letters.
  This proves (3) and (16) there with the actual \(Z\), using [the ordinary limits](Yin_C_F0627_v1.md#ordinary).
* For the simultaneous singular estimate use the original **fixed** physical tuple and actual arrays as in [the fixed-equation calculation](Yin_C_F0694_v1.md#sources).
  Formula (17) there is algebraic on the channel matrices at the chosen shifts.
  The two main equations for that test are the original one and its adjoint, using Hermitian letters.
  The test does not identify a transposed letter with its signed version.
  Its solution formulas use the actual completion and Gaussian test projections, with \(C_t,R_t,L_t\) unchanged.
  The repeated scalar tests, the right and left witnesses and the variable-domain sign count thus have the same hypotheses as there.
  The restriction to the final space is by a common site isometry on every block.
  Consequently (7) in the rank reduction holds for \(Z\).

From any subsequence take a further deterministic one with the dimension and area losses tending to zero almost surely.
Use the finite lists just specified and late starts at decreasing tolerances and increasing compact sets, with a summable bound for violating the successive losses, as in [the probability comparison on a flag](Yin_C_F0664_v1.md#limit).
The simultaneous background tests hold on the same extension.
Apply (3) of the rank reduction on \(Z\) at the successive indices down to rank \(O(\log n)\).
The summed logarithmic cost is \(o(n)\) by (7) there.
For the remaining rank use (4) there with the transferred bound for \(K_{2a}(Z)\), paying \(O((1+g_0)\log n)=o(n)\).
Thus \(\log K_r(Z)=o(n)\) off vanishing area for any common sublinear rank schedule, including one sufficiently large for (16) of the determinant comparison.
The estimates apply along each such path, with common choices over a compact exhaustion.

It follows that \(n^{-1}\log|\det(R_n-z)|-c_n\) converges in area on bounded disks to \(m U_{\mu^{\rm Br}_{R_\infty}}\), where \(c_n\) are real scalars independent of the level.
For the local \(L^1\) step one can also use directly the [bounded centered logarithmic kernel](Yin_C_F0510_v1.md#centering).
Subtracting the unit disk mean gives a uniform local \(L^2\) bound for each probability potential.
Consequently the scalars left after centering the last convergence are bounded on each path, by convergence in area to a finite almost everywhere function.
Uniform integrability gives local \(L^1\) convergence after subtraction of \(c_n\).
The distributional Laplacian and normalization by \(m\) give vague convergence to the stated Brown probability, hence weak convergence since the masses are one.
The actual empirical measures use only the original arrays.
The subsequence criterion gives weak convergence in probability for every coupling.
Bounded continuous tests give the same weak limit for the means.
Finally the centered kernel is a bounded continuous function of the spectral point in each finite disk norm with the given centering.
Use weak convergence along the same almost sure subsequences, and the uniform disk bounds for every finite power, to obtain the stated centered potential conclusions.

## Current assessment

[Selected decision](#decision-shifted-samples-reviewed)

## Assessment history

### Decision shifted-samples-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T06:02 |
| status | open |
| reason | The proposed full-sequence limit combines paired insertions on the measured products with the ordinary compression on the original samples. Independent review of the substitutions, singular ranks and probability quantifiers is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Shifted transpose defects](#statement) | Every conclusion and the variant with the minimum over sign lists, on the full sample law. |
| argument | [Proof](#argument) | Whole proof including the rank condition, actual inverses, changes, probe transfer and passage to the Brown limit. |
| support | [Original inverse](#inverse) | Initial rank, bounded expressions and endpoint orders. |
| support | [Scalar observation](#observation) | Paired derivative signs and the identity responses on the actual alternative. |
| support | [One sample](#selection) | Exposure, common primary choices and the secondary product. |
| support | [Transfer](#transfer) | Sparse force and selected subspaces for the leaf rows. |
| support | [Coefficients](#coefficients) | Interpolation in identified probes, reversal and removal of the floor. |
| support | [Comparison](#comparison) | Transfer of the bounded rank test, actual compression and limits. |
| support | [singular evaluation question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Full-sequence problem and requested type of limit. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Entry independence, scale, Lindeberg condition and coupling. |
| dependency | [example with exponentially close repeated Jordan blocks](Yin_C_F0689_v1.md#statement) | Scope of the pressure on prescribing pure repeated units. |
| dependency | [bounded differences estimate](Yin_C_F0697_v1.md#shift) | Concentration for row groups and deterministic signs. |
| dependency | [the deterministic rank and median test](Yin_C_F0697_v1.md#statement) | Deterministic shifts, median ranks and exceptional coordinates. |
| dependency | [three groups and the simultaneous changes for the shifted tuple](Yin_C_F0694_v1.md#selectors) | Moving coordinates, representations and pure selectors. |
| dependency | [empty comparison](Yin_C_F0627_v1.md#assembly) | Empty list and normalization of the determinant comparison. |
| dependency | [uniform singular comparison](Yin_C_F0626_v1.md#variables) | Rank argument on regular levels via a fixed cover. |
| dependency | [the reverse exchange test on the full flag](Yin_C_F0664_v1.md#exchange) | Extension of the rank argument to the whole triangular tuple. |
| dependency | [the change of substitution](Yin_C_F0653_v1.md#flip) | Common change of drift and bounded inverse substitution. |
| dependency | [the preparation and two cuts for the median test](Yin_C_F0697_v1.md#cuts) | Two remaining products, incidence bounds and the compressed signs. |
| dependency | [ordinary preparation with additional subspaces](Yin_C_F0680_v1.md#statement) | Common sites, enlarged translations and masked probes. |
| dependency | [initial inverse on the three physical groups](Yin_C_F0664_v1.md#initial) | Raw initial inverse, rank comparison and slots. |
| dependency | [determinant and potential comparison](Yin_C_F0694_v1.md#statement) | The entire deterministic comparison, applied after ordinary compression. |
| dependency | [the fixed-equation calculation](Yin_C_F0694_v1.md#sources) | Three physical equations with moving source maps. |
| dependency | [the bounded word construction](Yin_C_F0694_v1.md#lists) | Uniform generating list for the shifted coefficient algebra. |
| dependency | [the repeated marker construction](Yin_C_F0694_v1.md#words) | Generation by two uses of one marked letter and reverse maps. |
| dependency | [operator test on selected outputs](Yin_C_F0695_v1.md#operator) | Recovery after the singular estimate on prescribed leaf rows. |
| dependency | [two rank reductions and derivative test](Yin_C_F0690_v1.md#statement) | Polynomial tests with arbitrary channel coefficients, (3), (4), (6), (7) and the ranks. |
| dependency | [polarization with shared variables](Yin_C_F0655_v1.md#polynomials) | Multilinear occurrence groups, including the two possible roles of each variable. |
| dependency | [identity prescription with varying coefficients](Yin_C_F0696_v1.md#statement) | Response for each bounded product through the common selector. |
| dependency | [reverse average](Yin_C_F0696_v1.md#reverse) | Actual alternative, common conditions and the two leaf constraints. |
| dependency | [the Boolean derivative calculation (7)–(8)](Yin_C_F0664_v1.md#derivative) | Boolean exclusions and both orders of the resolvent identity. |
| dependency | [on bounded products (2)](Yin_C_F0695_v1.md#statement) | Site estimate on the base, uniform over row combinations. |
| dependency | [the volume selection on ordinary rows](Yin_C_F0643_v1.md#sites) | Ordinary rows on the disk and bounded representations by a fixed list. |
| dependency | [the choice of a full list on a disk](Yin_C_F0664_v1.md#selection) | Pointwise minor and height tests and selection before conditioning. |
| dependency | [the degree calculation for the channel lists](Yin_C_F0694_v1.md#degree) | Bounded-degree factors, level denominators and original volume. |
| dependency | [the return to a common base](Yin_C_F0664_v1.md#leaves) | Success on one base and the number of possible leaf pairs. |
| dependency | [the positive section argument](Yin_C_F0664_v1.md#positive) | Common maximum on corners, fixed slots and parameter order. |
| dependency | [the degree and oscillation estimate](Yin_C_F0500_v1.md#oscillation) | Integrated deficits of the heights and minor tests. |
| dependency | [rank change on these stars](Yin_C_F0630_v1.md#dimensions) | Equal nullities on one residue class for all compared members. |
| dependency | [positive product box argument](Yin_C_F0630_v1.md#grids) | Distinct neighbor injections and a positive common section. |
| dependency | [the positive return estimate](Yin_C_F0630_v1.md#returns) | Returning pairs with a common pool, no size coupling restriction. |
| dependency | [the prescribed-coordinate test](Yin_C_F0635_v1.md#statement) | Predicted leaf coordinate from the two changes and discrete menus. |
| dependency | [the averaging over probe tuples](Yin_C_F0664_v1.md#transfer) | Expected loss, successful halves and final tolerance choices. |
| dependency | [uniform filter and shared probe groups](Yin_C_F0655_v1.md#transfer) | Uniform singular bound for a single list of probe groups. |
| dependency | [two coefficient recoveries for shared variables](Yin_C_F0655_v1.md#interpolation) | Two polynomial coefficient recoveries with common arguments and variable exclusions. |
| dependency | [the two-orientation identity (18)](Yin_C_F0694_v1.md#bilinear) | Contraction of the two orientations and the inserted product. |
| dependency | [finite-menu removal of the floor](Yin_C_F0648_v1.md#polynomials) | Derivative norms with the positive threshold removed on a finite family. |
| dependency | [stack estimate for the moving inverse](Yin_C_F0694_v1.md#stack) | Simultaneous estimate with the altered insertion and extraction maps. |
| dependency | [the paired algebra](Yin_C_F0694_v1.md#algebra) | Use of the exact shifted signs in the represented center. |
| dependency | [the complementary polynomial](Yin_C_F0694_v1.md#polynomial) | Permutation count and error in degree on exceptional axes. |
| dependency | [the ordinary limits](Yin_C_F0627_v1.md#ordinary) | Uniform ordinary logarithmic products and singular-value tails. |
| dependency | [the probability comparison on a flag](Yin_C_F0664_v1.md#limit) | Subsequence and pathwise determinant comparison. |
| dependency | [bounded centered logarithmic kernel](Yin_C_F0510_v1.md#centering) | Local integrability, passage to all positive finite moments and centering. |

### Decision shifted-samples-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T06:10 |
| status | proved |
| reason | The independent review verifies the estimates on actual members, the degree and signed insertion tests, the common compression and the passage to the Brown limit. The local sign after (2) has been corrected as checked in the review. The factor does not affect the rank or range estimates there. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Shifted transpose defects](#statement) | Every conclusion and the variant with the minimum over sign lists, on the full sample law. |
| argument | [Proof](#argument) | Whole proof including the rank condition, actual inverses, changes, probe transfer and passage to the Brown limit. |
| support | [Original inverse](#inverse) | Initial rank, bounded expressions and endpoint orders. |
| support | [Scalar observation](#observation) | Paired derivative signs and the identity responses on the actual alternative. |
| support | [One sample](#selection) | Exposure, common primary choices and the secondary product. |
| support | [Transfer](#transfer) | Sparse force and selected subspaces for the leaf rows. |
| support | [Coefficients](#coefficients) | Interpolation in identified probes, reversal and removal of the floor. |
| support | [Comparison](#comparison) | Transfer of the bounded rank test, actual compression and limits. |
| support | [singular evaluation question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Full-sequence problem and requested type of limit. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Entry independence, scale, Lindeberg condition and coupling. |
| dependency | [example with exponentially close repeated Jordan blocks](Yin_C_F0689_v1.md#statement) | Scope of the pressure on prescribing pure repeated units. |
| dependency | [bounded differences estimate](Yin_C_F0697_v1.md#shift) | Concentration for row groups and deterministic signs. |
| dependency | [the deterministic rank and median test](Yin_C_F0697_v1.md#statement) | Deterministic shifts, median ranks and exceptional coordinates. |
| dependency | [three groups and the simultaneous changes for the shifted tuple](Yin_C_F0694_v1.md#selectors) | Moving coordinates, representations and pure selectors. |
| dependency | [empty comparison](Yin_C_F0627_v1.md#assembly) | Empty list and normalization of the determinant comparison. |
| dependency | [uniform singular comparison](Yin_C_F0626_v1.md#variables) | Rank argument on regular levels via a fixed cover. |
| dependency | [the reverse exchange test on the full flag](Yin_C_F0664_v1.md#exchange) | Extension of the rank argument to the whole triangular tuple. |
| dependency | [the change of substitution](Yin_C_F0653_v1.md#flip) | Common change of drift and bounded inverse substitution. |
| dependency | [the preparation and two cuts for the median test](Yin_C_F0697_v1.md#cuts) | Two remaining products, incidence bounds and the compressed signs. |
| dependency | [ordinary preparation with additional subspaces](Yin_C_F0680_v1.md#statement) | Common sites, enlarged translations and masked probes. |
| dependency | [initial inverse on the three physical groups](Yin_C_F0664_v1.md#initial) | Raw initial inverse, rank comparison and slots. |
| dependency | [determinant and potential comparison](Yin_C_F0694_v1.md#statement) | The entire deterministic comparison, applied after ordinary compression. |
| dependency | [the fixed-equation calculation](Yin_C_F0694_v1.md#sources) | Three physical equations with moving source maps. |
| dependency | [the bounded word construction](Yin_C_F0694_v1.md#lists) | Uniform generating list for the shifted coefficient algebra. |
| dependency | [the repeated marker construction](Yin_C_F0694_v1.md#words) | Generation by two uses of one marked letter and reverse maps. |
| dependency | [operator test on selected outputs](Yin_C_F0695_v1.md#operator) | Recovery after the singular estimate on prescribed leaf rows. |
| dependency | [two rank reductions and derivative test](Yin_C_F0690_v1.md#statement) | Polynomial tests with arbitrary channel coefficients, (3), (4), (6), (7) and the ranks. |
| dependency | [polarization with shared variables](Yin_C_F0655_v1.md#polynomials) | Multilinear occurrence groups, including the two possible roles of each variable. |
| dependency | [identity prescription with varying coefficients](Yin_C_F0696_v1.md#statement) | Response for each bounded product through the common selector. |
| dependency | [reverse average](Yin_C_F0696_v1.md#reverse) | Actual alternative, common conditions and the two leaf constraints. |
| dependency | [the Boolean derivative calculation (7)–(8)](Yin_C_F0664_v1.md#derivative) | Boolean exclusions and both orders of the resolvent identity. |
| dependency | [on bounded products (2)](Yin_C_F0695_v1.md#statement) | Site estimate on the base, uniform over row combinations. |
| dependency | [the volume selection on ordinary rows](Yin_C_F0643_v1.md#sites) | Ordinary rows on the disk and bounded representations by a fixed list. |
| dependency | [the choice of a full list on a disk](Yin_C_F0664_v1.md#selection) | Pointwise minor and height tests and selection before conditioning. |
| dependency | [the degree calculation for the channel lists](Yin_C_F0694_v1.md#degree) | Bounded-degree factors, level denominators and original volume. |
| dependency | [the return to a common base](Yin_C_F0664_v1.md#leaves) | Success on one base and the number of possible leaf pairs. |
| dependency | [the positive section argument](Yin_C_F0664_v1.md#positive) | Common maximum on corners, fixed slots and parameter order. |
| dependency | [the degree and oscillation estimate](Yin_C_F0500_v1.md#oscillation) | Integrated deficits of the heights and minor tests. |
| dependency | [rank change on these stars](Yin_C_F0630_v1.md#dimensions) | Equal nullities on one residue class for all compared members. |
| dependency | [positive product box argument](Yin_C_F0630_v1.md#grids) | Distinct neighbor injections and a positive common section. |
| dependency | [the positive return estimate](Yin_C_F0630_v1.md#returns) | Returning pairs with a common pool, no size coupling restriction. |
| dependency | [the prescribed-coordinate test](Yin_C_F0635_v1.md#statement) | Predicted leaf coordinate from the two changes and discrete menus. |
| dependency | [the averaging over probe tuples](Yin_C_F0664_v1.md#transfer) | Expected loss, successful halves and final tolerance choices. |
| dependency | [uniform filter and shared probe groups](Yin_C_F0655_v1.md#transfer) | Uniform singular bound for a single list of probe groups. |
| dependency | [two coefficient recoveries for shared variables](Yin_C_F0655_v1.md#interpolation) | Two polynomial coefficient recoveries with common arguments and variable exclusions. |
| dependency | [the two-orientation identity (18)](Yin_C_F0694_v1.md#bilinear) | Contraction of the two orientations and the inserted product. |
| dependency | [finite-menu removal of the floor](Yin_C_F0648_v1.md#polynomials) | Derivative norms with the positive threshold removed on a finite family. |
| dependency | [stack estimate for the moving inverse](Yin_C_F0694_v1.md#stack) | Simultaneous estimate with the altered insertion and extraction maps. |
| dependency | [the paired algebra](Yin_C_F0694_v1.md#algebra) | Use of the exact shifted signs in the represented center. |
| dependency | [the complementary polynomial](Yin_C_F0694_v1.md#polynomial) | Permutation count and error in degree on exceptional axes. |
| dependency | [the ordinary limits](Yin_C_F0627_v1.md#ordinary) | Uniform ordinary logarithmic products and singular-value tails. |
| dependency | [the probability comparison on a flag](Yin_C_F0664_v1.md#limit) | Subsequence and pathwise determinant comparison. |
| dependency | [bounded centered logarithmic kernel](Yin_C_F0510_v1.md#centering) | Local integrability, passage to all positive finite moments and centering. |
| review | [Independent review](../audits/reviews/Yin_R_F0702_v1.md#finding) | Independent review of convergence in probability on the original samples under the shifted transpose rank condition. |
