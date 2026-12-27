---
author: Yin
---

# Moore–Penrose convergence with finitely many diagonal shifts

<a id="statement"></a>
## Finite labels and arbitrary constant layers

For [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) use the affine realization, independent Hermitian arrays, (L-off), (D-trunc), normalization, injectivity of \(Q(s)\), arbitrary cross-size coupling and the two inverse conventions of [the scalar-shift comparison](Yin_C_F0698_v1.md#statement).
After one common deterministic diagonal unitary conjugation per size, assume for a fixed \(h\ge1\)
\[
 \min_{\sigma\in\{1,-1\}^g}\max_{1\le j\le g}
        \frac1n
        \min_{\substack{D\ {\rm real\ diagonal}\\
                         \#\{D_{ii}:1\le i\le n\}\le h}}
                   \operatorname{rank}
                        (\sigma_j W_j^{\mathsf T}-W_j-D)
                       \longrightarrow0\quad\text{in probability}.   \tag{1}
\]
Here \(g\) is the number of letters used by the realization.
Write \(q\) for the order of \(Q\), and denote the finite and free outputs by \(R_n,R_\infty\) as there.
The choices in (1) may use the entire sample and the value bound is per letter.
No smoothness, separation or distinctness condition is imposed on the diagonal values in (1).

Then the empirical eigenvalue measures of
\[
             D_{\rm out}(W)-C(W)Q(W)^\dagger B(W)
\]
with masses \(1/(mn)\) and algebraic multiplicities converge weakly in probability to the Brown probability of \(D_{\rm out}(s)-C(s)Q(s)^{-1}B(s)\), where \(m\) is the output order.
The mean probabilities converge weakly.
Logarithmic potentials centered by their respective unit disk means converge in probability in all local \(L^v,\ 1\le v<\infty\), with convergence to zero of every positive finite moment of each centered disk norm error.
All sizes are included.
The [previous version](Yin_C_F0703_v1.md#statement) imposed a noise condition on every strict layer.
We now allow arbitrary strict flags of the realization, including noiseless factors, extensions and repeated factors.
The [two-value example](Yin_C_F0703_v1.md#example) is still covered.
This assertion is in probability and concerns the centered potentials.

<a id="argument"></a>
<a id="labels"></a>
## Reduction before exposing the strict upper entries

Conjugation on the sites conjugates the evaluation and preserves both the input hypotheses and the Moore–Penrose convention.
Apply the [finite diagonal criterion](Yin_C_F0701_v1.md#statement) and its [conditional reduction](Yin_C_F0701_v1.md#reduction).
Fix a permitted sequence of diagonal data and pass to the indicated subsequence with fixed signs and classes \(s=1,\ldots,c\), each of size at least \(\delta n\) for some fixed \(\delta>0\).
The partition, the shifts and the initial deterministic exceptional sites are now given before the strict upper entries.
Use \(r(i)\) for the class of \(i\) and \(\Pi_s\) for the real diagonal class projections.
Write
\[
 V_j=W_j-\sum_s t_{sj}\Pi_s,\qquad
 \mathcal E_j=\sigma_j V_j^{\mathsf T}-V_j,\qquad
                        \max_{s,j}|t_{sj}|\longrightarrow0 .
\]
Thus the arrays \(V\) satisfy the same hypotheses as \(W\).
On the complement of the initial omissions \(T_*\), the difference between \(\mathcal E_j\) and the given median matrix \(C_j^{\rm med}\) of rank \(o(n)\) is supported on \(P_*\times P_*\), with \(|P_*|=o(n)\) almost surely.
Include the reassigned classes of vanishing proportions among the initial omissions.
All exceptional dimensions can use deterministic sublinear bounds off summable failures as in the [endpoint construction](Yin_C_F0697_v1.md#cuts).
No entries will be removed from the inverses.

Take the [fixed flags, changes and notation of the class comparison](Yin_C_F0707_v1.md#statement).
In particular \(H^f\) has order \(d=m+3q\) in channels, with groups \(Q^*,M_z,Q^*\) before the fixed equivalences.
Let \(a\) count the active channels in the middle, including multiplicities.
When \(a=0\) the [empty comparison](Yin_C_F0627_v1.md#assembly) and the centering argument below suffice.
Use \(a>0\) henceforth.
Fix one designated class \(\lambda\), for instance the first.
For both orientations write
\[
 N_j=\operatorname{diag}(A_j,\sigma_j A_j^{\mathsf T})\quad(j>0),\qquad
 N_{s0}=\operatorname{diag}\big(A_0+\sum_j t_{sj}A_j,
                              (A_0+\sum_j t_{sj}A_j)^{\mathsf T}\big),
\]
with sums over positive indices, where \(A_j\) are the fixed coefficients of \(H^f\).
Work on regular compacts and all their sheets, excluding the fixed exceptional points of the constructions.
The channel changes \(S_s,B_s\), idempotents \(e_s,p_s\), fixed auxiliary substitution and finite directions \(C_\nu\) of the class comparison are chosen before the strict upper entries.
The substitutions remain uniformly invertible by continuity at zero shifts.
The actual unbordered pencil and its transpose have nullity \(o(n)\) uniformly there, almost surely by [the singular laws](Yin_C_F0626_v1.md#variables) and triangularity on the strict factors.
The unbordered system with \(N_{s0}\) on class \(s\) and common noises \(N_j\) on \(V_j\) has this same bound.
Indeed its second block differs from the transpose by a sum of products with \(\mathcal E_j\), of total rank \(o(n)\).

<a id="sites"></a>
## Both cuts in the designated class

Apply the [preparation for observations in one class](Yin_C_F0706_v1.md#preparation) to \(V\), with the deterministic order by within-class fractional index.
Permutation preserves the upper law hypotheses and the endpoint test on the first interval uses only its incident edges in any such order.
Use \(A\) for the reserved interval, \(T\supseteq T_*\) for the omission, \(O=T^c,\ O_1=O\setminus A\), and \(O_s^{\rm cl}\) for the sites of class \(s\) in \(O\).
Include diagonal cutoffs for both arrays in \(T\).
In the translation space \(\mathcal E\) on \(O\) include the two omitted ranges for every letter, all the median ranges and conjugates restricted to \(O\), the coordinate space on \(P_*\cap O\) and the independent Gaussian lists of both transverse borders.
Enlarging the auxiliary part by the masked probe groups projected onto each class is allowed by [the extra space construction](Yin_C_F0680_v1.md#statement).
Use this enlargement just for the primary row estimate.
Indeed the masked columns before restriction to \(O\) vanish on \(A\), are independent of the upper entries and their number increases by at most a fixed factor.
They can use the same \(T\), and the operator estimate below uses no probes in \(\mathcal E\).
Use slow stages with switching index \(m_n\gg n^{3/100}\).
Remove from availability in \(\lambda\) the sites of large projection on \(\mathcal E|_{O_\lambda^{\rm cl}}\) without the probes.
For any fixed maximum support size the required projection bound of \(1/2\) costs \(o(n)\) sites by trace and Cauchy–Schwarz.

For each use of a color \(j\) take the independent records of the [two-candidate construction](Yin_C_F0441_v1.md#statement) at that color alone.
Use the exposure in the endpoint construction with the present conditional median matrices.
The records touching \(A\) suffice to choose \(T\) given the auxiliary data.
Expose the omitted records, other letters, candidates and eligibility, resolving also all discarded pairs before leaving the two products of marks.
A retained pair must pass the median equality at both candidates.
The count of discarded eligible pairs off \(T_*\) is \(o(n^2)\) with probability tending to one by (2) of the finite diagonal criterion and the candidate probability lower bound \(b_n/n\).
The endpoint set, all availability tests, initial restriction and class data are fixed at this exposure.
Each retained edge difference \(d_{il}\) satisfies
\[
       \bar d_{il}=\sigma_j d_{il},\qquad
              1/(3n)\le |d_{il}|\le 2n^2 .                             \tag{2}
\]
The remaining marks are independent with probability \(b_n/n\), with \(b_n\to\infty,\ b_n\le\log n\).

Use four disjoint nearly equal parts of class \(\lambda\) for the primary centers and leaves and the secondary centers and leaves, intersecting each with available sites in \(O_1\).
Each part has size at least \(\delta n/5\) eventually on the ordinary event.
On either cut there are fewer than \(\delta n/40\) remaining centers having fewer than \(\delta n/25\) eligible neighbors, except with probability tending to zero.
Otherwise the original eligible count from these centers to the available leaves is at least \(0.4\) times the product of the sizes, contradicting deletion of \(o(n^2)\) pairs.
Here one can fix the cut fraction below \(\delta/40\).
Given the exterior, the corresponding marked degrees have means between \(\delta b_n/25\) and \(b_n\), and variances at most their means.
Thus with probability tending to one at least \(\delta n/10\) centers on each cut have this eligibility and degrees in \([\delta b_n/50,2b_n]\).
These last counts are tests on the members of the product.
The prescribed-coordinate incidence test below is also imposed before choosing a positive section.

<a id="directions"></a>
## Using only the active coordinates to change classes

Use the [physical equations (10)–(11)](Yin_C_F0707_v1.md#observations) for the actual inverse \(G\) in the fixed coordinates of \(H^f\).
Use initial Gaussian border segments of length \(\dim\ker Q(W)\) with the two transverse lists, exactly as for [the initial inverse](Yin_C_F0698_v1.md#inverse).
In particular these lists use deterministic sublinear dimension schedules.
For insertion \(I\) of \(O_1\) set
\[
 X=I^{\mathsf T}\mathcal R G\mathcal C I,\quad
 x_\alpha=G\mathcal C I f_\alpha,\quad
 y_\alpha=G^{\mathsf T}\mathcal R^{\mathsf T}I g_\alpha,\quad
 z_{\alpha,i}=\binom{x_{\alpha,i}}{y_{\alpha,i}} .
\]
Here \(\mathcal R,\mathcal C\) have class blocks \(J^{\mathsf T}(S_s^+)^{-1},(B_s^+)^{-1}J\).
Use \(z_{\alpha,i}\) for the solutions in the fixed channels, before any site compression.
For arbitrary site inputs in the indicated active slots, their equations on \(O\) have sources, modulo \(\mathcal E\) in each channel, given by
\[
         q_{\alpha,i}=B_s^{-1}\mathbf J
                   \binom{(I f_\alpha)_i}{(I g_\alpha)_i},
           \qquad  p_s q_{\alpha,i}=q_{\alpha,i},\qquad s=r(i).
\]
Indeed the error in the second block on the ordinary square uses
\(\sigma_j A_j^{\mathsf T}\otimes\mathcal E_{j,O,O}\), since
\(V_j^{\mathsf T}=\sigma_j(V_j+\mathcal E_j)\).
Its site images are in the chosen translations even on unbounded solutions.
All remaining terms from the omitted sites use the two original omitted ranges or their translates there.
For arbitrary physical identity drives one also retains the border ranges in those same translations.

For a listed direction \(C\) take the [common factorization and force identity (6)–(7)](Yin_C_F0707_v1.md#directions).
In the physical channels it reads
\[
 B_s^{-1}\mathbf J C\mathbf J^{\mathsf T} S_t^{-1}
                  =\sum L_{s\lambda}N_j K_{\lambda\lambda}N_j R_{\lambda t}
                      \qquad(s,t=1,\ldots,c).                         \tag{3}
\]
In each term \(j,K_{\lambda\lambda}\) are common, \(L_{s\lambda}\) depends only on \(s\) and \(R_{\lambda t}\) only on \(t\).
Use the [positive observation spaces (1)](Yin_C_F0706_v1.md#statement) for \(p=\lambda,\ e=e_\lambda\).
The selector has a bounded positive expression using class \(\lambda\) alone.
The middle factor belongs to \(\mathscr R_\lambda e_\lambda\mathscr R_\lambda F_\lambda\subseteq\mathscr D\).
The two exterior maps \(R_{\lambda t}\) and \(\Phi(L_{s\lambda})\) belong to \(e_\lambda\mathscr R\subseteq\mathscr I\).
For \(T'\) in the list of \(\mathscr T_s\), including also the bare blocks of \(F_\lambda\) at \(s=\lambda\), (7) of the factorization gives \(T'p_s\in\mathscr F_s\).
All these memberships use bounded expressions.
The same assertions for the reversed direction follow by flipping (3) and interchanging the endpoints.
In particular the middle factor then uses only \(\lambda\) again.
This is where using the active corner connects different classes even if some positive products vanish on entire constant factors.

<a id="primary"></a>
## Two observations at the same member of the product

For a fixed family of polynomial tests \(p\) of the pairings \(g_\alpha^{\mathsf T}X f_\alpha\), including the coefficients in the listed directions, use [polarization with shared variables](Yin_C_F0655_v1.md#polynomials).
Work on one multilinear part of pairing degree \(b\ge1\).
Let \(p_\alpha\) denote its partial derivatives in the pairings with occurrence labels, \(g_0=n/(\log n)^6\), and \(\omega\) the independent circular Gaussian groups of variance \(1/n\) in the prescribed placements.
Fix one summand of (3).
At primary center \(h\) and secondary leaf \(l\) the scalar to estimate is
\[
 Y_{h,l}=\sigma_j\sum_\alpha p_\alpha z_{\alpha,l}^{\mathsf T}
                    \mathcal J N_j K_{\lambda\lambda}N_j z_{\alpha,h}.
                                                                         \tag{4}
\]
This is the [two-order calculation (5)–(7)](Yin_C_F0698_v1.md#observation) with the following substitutions.

* Use the fixed \(A_j\) on each actual star and the above sources and readouts in every pairing.
  The homogeneous annihilations at the alternative \(t'\) use \(G_{t'}\mathcal C I f_\alpha\) and \(g_\alpha^{\mathsf T} I^{\mathsf T}\mathcal R G_{t'}\).
  The Boolean rank and deletion counts are unchanged.
  The edges have (2) in both cuts.
* Use the [prescription with both ends in the designated class](Yin_C_F0706_v1.md#responses) for order \(2d\), scalar drives \(\bar d_l\) from a primary row and middle target \(K_{\lambda\lambda}\).
  Its sparse supports and the two secondary leaves are all in class \(\lambda\) outside \(A\).
  The common homogeneous conditions are at the alternative before the two additional matrix equations on its leaves.
  Use \(4d^2+2d^2\) more grouped axes than the fixed common conditions and coordinate deletions require.
  Disjoint nonempty groups have least stretch at least \(1/(3n)\).
  The nullity schedule was checked above, and all old-data exclusions and median records have the [same status under the reverse test](Yin_C_F0696_v1.md#reverse).
  In particular the unconditioned interpolation test keeps its fresh rectangle, since the records of the specified changes lie outside it and all further membership requirements can be discarded in its upper bound.
  The reverse pair weight is at most \(C/(n b_n)\) times the required old mark by the designated cut counts.
* The prescription gives precisely the two targets \(\sigma_j A_j(K_{\lambda\lambda}^-)^{\mathsf T}, K_{\lambda\lambda}^+ A_j\) in (6) of the two-order calculation and zero for the two extra rows of matrix equations, at cost \(e^{129(\log n)^3}\).
  The insertions, extractions and coefficient lists are the same in all comparisons at equal width.
  Thus the two resolvent identities and the grouped Boolean estimate there apply to (4) with the two heights used there.

Let \(P_h\) be the row of entries of all \(z_{\alpha,h}\) and let \(P^\mu\) be that row with \(R_{\lambda,r(\mu)}z_{\alpha,\mu}\) in place of each \(z_{\alpha,h}\) at any \(\mu\in O_1\).
With the class restrictions of the masked probes included, every force is in the translations on each class.
Use (2)–(3) of the positive observation estimate with both extra spaces and the sparse support zero.
For any fixed \(\eta_0>0\), any set \(H\) of at least \(\eta_0 n\) available primary centers and every column of coefficients \(v\), this gives
\[
                \max_{\mu\in O_1}|P^\mu v|
                    \le e^{C(\log n)^2}\max_{h\in H}|P_h v|.
\]
Indeed take the entries of \(v\) as the scalar rows in that estimate, use the appropriate product on each class and absorb \(\sqrt n\) in the cost.
The [full row volume selection](Yin_C_F0698_v1.md#primary) on the good primary centers therefore gives the same representations of **all** the \(P^\mu\) by the selected rows, with coefficient sums at most \(e^{g_0/40}\) off the stated small relative area.
Use its full width \(h_2\), including possible zero coordinates, and choose \(\eta_0\) smaller than the guaranteed positive fraction in this pool.

<a id="disk"></a>
## Positive sections and the operator on the leaves

We verify the inputs to [the disk and common member argument (9)](Yin_C_F0698_v1.md#selection).
Use its floor, heights, grid of radius \(n^{-1/200}\), deficits \(n^{1-1/1000}\) and normalization \(\sigma_p\).
For \(\Delta=\det G^{-1}\), the degrees after common clearing of \(\Delta,\Delta X,\Delta z_{\alpha,i}\) are \(O(n)\) by the physical equations and the bounded class list.
This gives degree \(O(n)\) for the cleared heights' lists, the site minors and the numerators in (4), the latter with at most \(b+1\) inverse factors.
Only ordinary transposes occur in the level formulas.
For a fixed border width only \(d h_2\) rows and \(d h_2\) columns of the original physical pencil meet the primary centers.
Every term of a determinant or cofactor uses at most \(2d h_2\) varying entries, giving the primary degree bound \(2d h_2 b\) on the two cleared lists.
The class factors are constant in these variables.
Use one residue of the width modulo an integer greater than \(2q(h_2+1)\), so comparisons in those stars with this residue have equal widths by [the rank count](Yin_C_F0630_v1.md#dimensions).

Fix positive probability and area tolerances.
In the contradiction to the disk goal take the same positive exterior section with a positive fraction of successful primary tuples, now within the designated class.
The estimates on minors and the row selection precede the choice of a tuple.
The [product box argument](Yin_C_F0630_v1.md#grids) still leaves a fixed positive mass \(p_0\) on the secondary product.
Indeed the primary pool has a fixed positive fraction of the \(n\) sites, and the degree and alphabet lower bounds on each chosen row are fixed multiples of \(b_n,n\), respectively.
Conditioning on the degrees and remaining words, each fixed number of positions on each of the \(h_2\) rows uses a uniform injection, with collision loss \(O(1/n)\) on replacing it by independent symbols within its row.
The finite grouping and maximum choices therefore have the same bounds with constants depending on \(\delta\).
On the secondary product there are at least \(\delta n/10\) good centers per retained member.
Taking constant scores and labels, (3) of [the return estimate](Yin_C_F0630_v1.md#returns) gives a return bound at least \((\delta/10)^2p_0\).
Choose the reverse failure tolerance and leaf incidence fraction after this bound.
Thus one member supplies at least \(c' n b_n\) distinct marked pairs with their replacement leaves in a common set of \(O(\log n)\) sites, for a fixed \(c'>0\).

The height inequalities, (2) and the response cost give the bound \(e^{t+9g_0}\) on \(Y_{h,l}-c_{ill'}Y_{h,l'}\) for the successful pairs as in the disk argument, where \(t\) is the difference of the two heights and \(c_{ill'}=-d_{il'}/d_{il}\).
Use [the incidence test](Yin_C_F0635_v1.md#statement) with the full one-dimensional direction space and the prescribed ratios, retaining one candidate at each pair.
After the small area loss at least half the pairs pass, so a fixed fraction less than \(c'/2\) suffices.
In this test use the actual secondary leaf pool in class \(\lambda\).
The selected \(J'\) are subsets of that pool.
This yields exactly (9) of the disk argument with \(J'\subseteq O_1\cap O_\lambda^{\rm cl}\) of size at least \(\eta n\), and spaces \(V'\) of dimension at most \(n^{2/100}\).
Here \(\eta>0\) is fixed after the tolerances, before the observation constants are chosen.
There are at most \(n^{3/100}\) pairs of sets and spaces per selected site and disk, from a menu of logarithmic size \(O(n\log n)\) available without the probes.
All tests used before taking the positive section were on the original members or the indicated product law, including the reverse average and incidence tests.

Use the [probe transfer (10)–(13)](Yin_C_F0698_v1.md#transfer) with \(k_n=\lceil(\log n)^{22}\rceil,\ l_n=\lceil(\log n)^9\rceil\).
In its notation for an arbitrary input tuple \(h'\) take
\[
 \begin{aligned}
 (\mathcal L_\Theta h')_i&=\sum_\alpha\Theta_\alpha z_{\alpha,i}(h'),\\
 (\mathcal Y_\Theta h')_i&=\sum_\alpha\Theta_\alpha
                      \Phi(L_{r(i),\lambda}) z_{\alpha,i}(h'),\\
 \Theta_{\alpha,h}&=\sigma_j \sigma_p^{-1} p_\alpha
                (\mathcal J N_j K_{\lambda\lambda}N_j z_{\alpha,h})^{\mathsf T}.
 \end{aligned}
\]
The term \(\Theta^\mu\) replaces \(z_{\alpha,h}\) in this last formula by \(R_{\lambda,r(\mu)}z_{\alpha,\mu}\).
It is a linear combination of the selected \(\Theta_h\) at the primary representation cost.
The uniform filter for (10)–(11) there concerns only \(\mathcal L_\Theta\).
It applies since this operator is linear in a bounded number of weight entries, on the same initial domains, and \(l_n g_0\gg n\log n\).
After also removing the \(V'\) component it gives
\[
        \|(\mathcal L_{\Theta_h}h')|_{J'}\|\le e^{40g_0}\|h'\|
\]
on a subspace of codimension at most \(k'=l_n+\dim V'\).

For the step to (12) use the [operator estimate (6) with class-dependent forcing](Yin_C_F0706_v1.md#operator).
The actual source coefficients in each input group are constant on each class and fixed by \(p_s\).
The required force products \(T'p_s\), including those at the bare inverse blocks, were verified after (3).
Use the translations **without** the probes.
Each class has a fixed positive proportion of initial coordinates, \(k'+1\le m_n\) and \(k'\log n=o(g_0)\).
Applying the estimate for the finitely many left factors and summing their class projections gives a space \(E(J',V')\) on \(O_1\) of dimension at most \(C(1+\log n)^C\dim V'\) such that
\[
 \operatorname{dist}(\mathcal Y_{\Theta_h}h',E(J',V'))
   \le e^{45g_0}\left(\|h'\|+
           \|\pi_{(V')^\perp}\pi_{J'}\mathcal L_{\Theta_h}h'\|\right).
\]
The space is fixed for the pair before the probes, independently of level and weights.
Thus both estimates (13) there hold with \(e^{100g_0}\), using the intersections for the small singular values and the actual tuples for the value estimates.
The averaging over tuples and disks uses the same two arbitrary tolerances and Markov's inequality.
The total dimension cost over chosen pairs on the disks is \(O(k_n n^{6/100}(1+\log n)^C)=o(n)\).

<a id="derivative"></a>
## Recovering the derivative before the common compression

Apply [the two coefficient estimates and floor removal](Yin_C_F0698_v1.md#coefficients).
Indeed all class-dependent channel maps in (3) preserve orientations.
In each occurrence \(p_\alpha\) omits its two input groups, and \(\mathcal J\) puts the group opposite to the current leaf component into the corresponding weight.
Thus \(\Theta^\mu\) has degree \(2b-1\) and degree at most one in each independent group, and \(\mathcal Y_{\Theta^\mu(\omega)}\omega\) is multilinear of degree \(2b\).
The normalization \(\sigma_p\) uses the coefficients before the probes, as in the disk argument.
For the first recovery a maximum-volume basis of the successful weights has bounded size, so the possible sums of their individual spaces still have logarithmic menu cost \(O(n\log n)\).
The first singular bound of (13) therefore gives the same \(O(l_n)\) leading output directions for each choice of this sum and \(\mu\), by the intersection and replacement argument there.
The second recovery in these directions has the same cost \(O(l_n g_0+k_n+n\log n)=o(k_n g_0)\).
Projection off the sum of all the selected spaces then bounds the coefficients by \(e^{125g_0}\) as there.

For \(u\) off that sum and its conjugate, contraction now gives
\[
 u^{\mathsf T}\mathcal Y_{\Theta^\mu(\omega)}\omega
  =\frac{\sigma_j}{\sigma_p}
     \sum_{i\in O_1,\alpha} u_i p_\alpha
        (\Phi(L_{r(i),\lambda})z_{\alpha,i})^{\mathsf T}
              \mathcal J N_j K_{\lambda\lambda}N_j
                       R_{\lambda,r(\mu)}z_{\alpha,\mu}.
\]
Multiply by \(\sigma_j\) for each term and sum over (3).
By (11) of the physical equations the result is
\(\sigma_p^{-1} Dp_X(\omega)[X\mathcal V_C(u,e_\mu) X]\), where
\[
       \mathcal V_C(u,w)=C^+\otimes uw^{\mathsf T}
                      +(C^-)^{\mathsf T}\otimes wu^{\mathsf T}.
\]
The two endpoints can be exchanged using \(\Phi(C)\).
Expanding on unit balls, undoing polarization and removing the floor as in the cited proof now yields
\[
        \sup_\xi |Dp_X(\xi)[X\mathcal V_C(u,w)X]|
                         \le e^{400g_0}\|p\|_X .                       \tag{5}
\]
Here the norm uses the initial unit balls and all the original variable identifications.
The two site columns have norm at most one on \(O_1\) and at least one lies in the retained site complement.
For the floor argument the possible exclusions form a finite family at each size given the unprobed data, with a fixed rule for any additional deletions.
Sums with their class projections and conjugates preserve that property.
Thus the zero-norm case is included.
The relative dimension loss and the exceptional area on regular compacts tend to zero in probability, with one site exclusion independent of the level and sheet.

<a id="limit"></a>
## One common compression and the limiting probability

Use the [simultaneous stack estimate](Yin_C_F0705_v1.md#statement) for the fixed physical tuple \(H^f\) and the original \(W\) in the conditional experiment.
Its ordinary sets and reserved interval can be chosen separately from those of the two cuts.
They enter only through the initial exclusions for this estimate.
For \(D=C_\nu^+\) or \(D=(C_\nu^-)^{\mathsf T}\), the fixed individual corner and both inclusions (1) of that estimate hold by the physical equations calculation for the classes.
In particular its changes have the required individual memberships and identity diagonal blocks even on a noiseless layer.
It applies to the whole list with both slots and factors \(1/2\).

Form \(E\) by including the stack estimate's initial exclusion, the axes on \(O_1^c\cup T_*\cup P_*\), the median ranges, all site images of \(\ker Q(W)\) and \(\ker(Q(W)^*)\), and the exclusions for (5).
Take the sum of their class projections and conjugates and add at most three real dimensions within classes to have \(N=n-\dim E\) divisible by four.
This gives a conjugation-invariant and class-invariant space of dimension \(o(n)\) in probability.
With a real isometry \(U\) onto \(E^\perp\) having columns within classes we have \(U^{\mathsf T}\mathcal E_j U=0\) for every letter.
No equality of the two preparations was used.

From every subsequence pass to a further deterministic one on which the area and relative dimension losses tend to zero almost surely on a compact exhaustion, as in [the probability comparison on a flag](Yin_C_F0664_v1.md#limit).
The ordinary limits and simultaneous estimates hold on the same extension.
The compression of \(X\) to \(U\) in all channels is exactly \(Z\) of the class comparison by the physical equations calculation.
The constant diagonal layers have nullity \(o(n)\) by the singular laws, so the complementary square argument there gives \(\dim\ker X=o(n)\) and eventually \(\operatorname{rank}X\ge2a\) at nonsingular levels.
Use (5) for the fixed polynomial family of [the coupled rank test](Yin_C_F0690_v1.md#statement) with initial site dimension \(|O_1|\), rank parameter \(2a\), weights one and channel matrices \(\tfrac12 C_\nu^+,\tfrac12(C_\nu^-)^{\mathsf T}\).
As in [the transfer to the final determinant](Yin_C_F0698_v1.md#comparison), (6) of that test bounds the rank-\(2a\) maximum on the final support by \(e^{O(g_0)}\) while still on \(X\).
The real inclusion preserves ranks, norms and transpose of the inserted site matrices, and the rectangular determinant identity transfers the bound to \(K_{2a}(Z)\).
By (2) of the stack estimate, (7) of the rank test holds simultaneously on this compression.
Its large-rank reduction (3) down to \(O(\log n)\) therefore costs \(o(n)\) in logarithms, and (4) there costs \(O((1+g_0)\log n)=o(n)\) at the remaining rank.
Hence \(\log K_k(Z)=o(n)\) for every sufficiently large sublinear rank schedule off vanishing area.

Apply (1) of the class comparison and its [level calculation](Yin_C_F0707_v1.md#levels).
The hypotheses on the copies and the compressed letters follow from [the ordinary limits](Yin_C_F0627_v1.md#ordinary), with the original letters and final excluded dimension.
The finite and free volume terms are the same as in the scalar-shift comparison.
We get, with a common real scalar \(b_n'\) on all disks,
\[
   \frac1n\log|\det(R_n-z)|-b_n'
                \longrightarrow m U_{\mu^{\rm Br}_{R_\infty}}(z)
                         \quad\text{in local planar area}.
\]
By the [centered kernel estimate](Yin_C_F0510_v1.md#centering) subtracting the unit disk mean gives uniform local \(L^2\) bounds.
The remaining scalars after this centering are bounded along the path by convergence in area to a finite almost everywhere function.
Uniform integrability therefore gives local \(L^1\) convergence in the last display.
Taking the distributional Laplacian and dividing by \(2\pi m\) gives vague convergence to the stated probability, hence weak convergence.

The measures involve no auxiliary randomness.
The subsequence criterion gives the conditional convergence in probability and the conditional reduction returns it to the original laws under every coupling.
Bounded continuous tests give the same weak limit for the means.
Finally the centered logarithmic kernel is bounded and continuous as a function of its spectral point in each indicated disk norm.
Apply the kernel estimate along almost surely converging subsequences and use the uniform bounds for every positive finite moment.
This proves all the assertions.

## Current assessment

[Selected decision](#decision-all-factors-reviewed)

## Assessment history

### Decision all-factors-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T06:55 |
| status | open |
| reason | The proposed extension to arbitrary constant layers uses both cuts in one class, class-dependent source tests and a common final compression. The joint probability argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Limit at all sizes](#statement) | All conclusions under (1), including arbitrary constant layers. |
| argument | [Proof](#argument) | Whole proof for the finite-value criterion and both inverse conventions. |
| support | [Two cuts](#sites) | Both products in a single designated class, with unchanged orders of the counts. |
| support | [Physical factors](#directions) | Force projections, fixed channels and change of the two endpoints. |
| support | [Primary observation](#primary) | Identity drives with the local middle factor and recovery for every target class. |
| support | [Leaf](#disk) | One actual configuration and weights with a different left factor at each class. |
| support | [Initial derivative](#derivative) | Probe recovery and contraction before the final common compression. |
| support | [Limit](#limit) | Both rank reductions, the comparison, subsequences and centering. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use for pseudoinverse evaluation with freely injective denominator. |
| dependency | [the scalar-shift comparison](Yin_C_F0698_v1.md#statement) | Realization, inverse conventions, notation and array hypotheses. |
| dependency | [previous version](Yin_C_F0703_v1.md#statement) | Earlier range with a noise on each factor. |
| dependency | [two-value example](Yin_C_F0703_v1.md#example) | Previously verified test with merging values. |
| dependency | [finite diagonal criterion](Yin_C_F0701_v1.md#statement) | Exact rank and median implications of (1). |
| dependency | [conditional reduction](Yin_C_F0701_v1.md#reduction) | Conditioning on diagonal data and removing negligible classes. |
| dependency | [endpoint construction](Yin_C_F0697_v1.md#cuts) | Exposure, translation ranges, discarded pairs and endpoint schedules. |
| dependency | [fixed flags, changes and notation of the class comparison](Yin_C_F0707_v1.md#statement) | The fixed physical tuple and the active determinant identity. |
| dependency | [empty comparison](Yin_C_F0627_v1.md#assembly) | No active channels. |
| dependency | [the singular laws](Yin_C_F0626_v1.md#variables) | Sublinear nullity on the fixed strict factors. |
| dependency | [preparation for observations in one class](Yin_C_F0706_v1.md#preparation) | Balanced order, ordinary sets and the projection test. |
| dependency | [the extra space construction](Yin_C_F0680_v1.md#statement) | Independent masked probe columns with the same omission. |
| dependency | [two-candidate construction](Yin_C_F0441_v1.md#statement) | Lower cut density and edge differences. |
| dependency | [physical equations (10)–(11)](Yin_C_F0707_v1.md#observations) | Equations in fixed coordinates, powers of level denominators, and both endpoint orders. |
| dependency | [the initial inverse](Yin_C_F0698_v1.md#inverse) | Actual border segments, active slots and physical test norms. |
| dependency | [common factorization and force identity (6)–(7)](Yin_C_F0707_v1.md#directions) | Local middle factor and two exterior factors in the same class. |
| dependency | [positive observation spaces (1)](Yin_C_F0706_v1.md#statement) | Recovery for the class-dependent products through the selector. |
| dependency | [polarization with shared variables](Yin_C_F0655_v1.md#polynomials) | Shared variable convention and partial derivatives. |
| dependency | [two-order calculation (5)–(7)](Yin_C_F0698_v1.md#observation) | Two resolvent identities and Boolean restrictions at equal width. |
| dependency | [prescription with both ends in the designated class](Yin_C_F0706_v1.md#responses) | Prescriptions at both cuts and the reverse average on the designated class. |
| dependency | [same status under the reverse test](Yin_C_F0696_v1.md#reverse) | Status of the prior data and the conditional fresh rectangle. |
| dependency | [full row volume selection](Yin_C_F0698_v1.md#primary) | The full row representations including the relative area loss. |
| dependency | [the disk and common member argument (9)](Yin_C_F0698_v1.md#selection) | Heights, normalization, incidence parameters and positive sections. |
| dependency | [the rank count](Yin_C_F0630_v1.md#dimensions) | Finitely many widths on each comparison by the residue test. |
| dependency | [product box argument](Yin_C_F0630_v1.md#grids) | Primary boxes on a positive fraction of sites. |
| dependency | [the return estimate](Yin_C_F0630_v1.md#returns) | The common member and logarithmic pool at the secondary cut. |
| dependency | [the incidence test](Yin_C_F0635_v1.md#statement) | One-dimensional test on the retained pairs. |
| dependency | [probe transfer (10)–(13)](Yin_C_F0698_v1.md#transfer) | Probe filter, averaging, small singular directions and value estimates. |
| dependency | [operator estimate (6) with class-dependent forcing](Yin_C_F0706_v1.md#operator) | Use of the actual class-dependent sources without the probes. |
| dependency | [the two coefficient estimates and floor removal](Yin_C_F0698_v1.md#coefficients) | The two polynomial recoveries and the zero norm cases. |
| dependency | [simultaneous stack estimate](Yin_C_F0705_v1.md#statement) | Variable changes on a deterministic partition and the logarithmic cutoff. |
| dependency | [the probability comparison on a flag](Yin_C_F0664_v1.md#limit) | Subsequence and compact exhaustion argument. |
| dependency | [the coupled rank test](Yin_C_F0690_v1.md#statement) | Fixed polynomial family, rank parameter, support and large-rank costs. |
| dependency | [the transfer to the final determinant](Yin_C_F0698_v1.md#comparison) | Real isometry and the rectangular determinant identity. |
| dependency | [level calculation](Yin_C_F0707_v1.md#levels) | Uniform degree and scalar bounds for all classes. |
| dependency | [the ordinary limits](Yin_C_F0627_v1.md#ordinary) | The ordinary compressed copies and retained singular products. |
| dependency | [centered kernel estimate](Yin_C_F0510_v1.md#centering) | Local estimates, weak convergence and moments of centered norms. |

### Decision all-factors-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T07:03 |
| status | proved |
| reason | The independent review verifies the prescribed positive class for both cuts, recovery with two different endpoint maps, the actual transpose error and the common site restriction for both rank estimates. This proves the probability limit with arbitrary constant factors. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Limit at all sizes](#statement) | All conclusions under (1), including arbitrary constant layers. |
| argument | [Proof](#argument) | Whole proof for the finite-value criterion and both inverse conventions. |
| support | [Two cuts](#sites) | Both products in a single designated class, with unchanged orders of the counts. |
| support | [Physical factors](#directions) | Force projections, fixed channels and change of the two endpoints. |
| support | [Primary observation](#primary) | Identity drives with the local middle factor and recovery for every target class. |
| support | [Leaf](#disk) | One actual configuration and weights with a different left factor at each class. |
| support | [Initial derivative](#derivative) | Probe recovery and contraction before the final common compression. |
| support | [Limit](#limit) | Both rank reductions, the comparison, subsequences and centering. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use for pseudoinverse evaluation with freely injective denominator. |
| dependency | [the scalar-shift comparison](Yin_C_F0698_v1.md#statement) | Realization, inverse conventions, notation and array hypotheses. |
| dependency | [previous version](Yin_C_F0703_v1.md#statement) | Earlier range with a noise on each factor. |
| dependency | [two-value example](Yin_C_F0703_v1.md#example) | Previously verified test with merging values. |
| dependency | [finite diagonal criterion](Yin_C_F0701_v1.md#statement) | Exact rank and median implications of (1). |
| dependency | [conditional reduction](Yin_C_F0701_v1.md#reduction) | Conditioning on diagonal data and removing negligible classes. |
| dependency | [endpoint construction](Yin_C_F0697_v1.md#cuts) | Exposure, translation ranges, discarded pairs and endpoint schedules. |
| dependency | [fixed flags, changes and notation of the class comparison](Yin_C_F0707_v1.md#statement) | The fixed physical tuple and the active determinant identity. |
| dependency | [empty comparison](Yin_C_F0627_v1.md#assembly) | No active channels. |
| dependency | [the singular laws](Yin_C_F0626_v1.md#variables) | Sublinear nullity on the fixed strict factors. |
| dependency | [preparation for observations in one class](Yin_C_F0706_v1.md#preparation) | Balanced order, ordinary sets and the projection test. |
| dependency | [the extra space construction](Yin_C_F0680_v1.md#statement) | Independent masked probe columns with the same omission. |
| dependency | [two-candidate construction](Yin_C_F0441_v1.md#statement) | Lower cut density and edge differences. |
| dependency | [physical equations (10)–(11)](Yin_C_F0707_v1.md#observations) | Equations in fixed coordinates, powers of level denominators, and both endpoint orders. |
| dependency | [the initial inverse](Yin_C_F0698_v1.md#inverse) | Actual border segments, active slots and physical test norms. |
| dependency | [common factorization and force identity (6)–(7)](Yin_C_F0707_v1.md#directions) | Local middle factor and two exterior factors in the same class. |
| dependency | [positive observation spaces (1)](Yin_C_F0706_v1.md#statement) | Recovery for the class-dependent products through the selector. |
| dependency | [polarization with shared variables](Yin_C_F0655_v1.md#polynomials) | Shared variable convention and partial derivatives. |
| dependency | [two-order calculation (5)–(7)](Yin_C_F0698_v1.md#observation) | Two resolvent identities and Boolean restrictions at equal width. |
| dependency | [prescription with both ends in the designated class](Yin_C_F0706_v1.md#responses) | Prescriptions at both cuts and the reverse average on the designated class. |
| dependency | [same status under the reverse test](Yin_C_F0696_v1.md#reverse) | Status of the prior data and the conditional fresh rectangle. |
| dependency | [full row volume selection](Yin_C_F0698_v1.md#primary) | The full row representations including the relative area loss. |
| dependency | [the disk and common member argument (9)](Yin_C_F0698_v1.md#selection) | Heights, normalization, incidence parameters and positive sections. |
| dependency | [the rank count](Yin_C_F0630_v1.md#dimensions) | Finitely many widths on each comparison by the residue test. |
| dependency | [product box argument](Yin_C_F0630_v1.md#grids) | Primary boxes on a positive fraction of sites. |
| dependency | [the return estimate](Yin_C_F0630_v1.md#returns) | The common member and logarithmic pool at the secondary cut. |
| dependency | [the incidence test](Yin_C_F0635_v1.md#statement) | One-dimensional test on the retained pairs. |
| dependency | [probe transfer (10)–(13)](Yin_C_F0698_v1.md#transfer) | Probe filter, averaging, small singular directions and value estimates. |
| dependency | [operator estimate (6) with class-dependent forcing](Yin_C_F0706_v1.md#operator) | Use of the actual class-dependent sources without the probes. |
| dependency | [the two coefficient estimates and floor removal](Yin_C_F0698_v1.md#coefficients) | The two polynomial recoveries and the zero norm cases. |
| dependency | [simultaneous stack estimate](Yin_C_F0705_v1.md#statement) | Variable changes on a deterministic partition and the logarithmic cutoff. |
| dependency | [the probability comparison on a flag](Yin_C_F0664_v1.md#limit) | Subsequence and compact exhaustion argument. |
| dependency | [the coupled rank test](Yin_C_F0690_v1.md#statement) | Fixed polynomial family, rank parameter, support and large-rank costs. |
| dependency | [the transfer to the final determinant](Yin_C_F0698_v1.md#comparison) | Real isometry and the rectangular determinant identity. |
| dependency | [level calculation](Yin_C_F0707_v1.md#levels) | Uniform degree and scalar bounds for all classes. |
| dependency | [the ordinary limits](Yin_C_F0627_v1.md#ordinary) | The ordinary compressed copies and retained singular products. |
| dependency | [centered kernel estimate](Yin_C_F0510_v1.md#centering) | Local estimates, weak convergence and moments of centered norms. |
| review | [Independent review](../audits/reviews/Yin_R_F0707_v2.md#finding) | Independent review of convergence in probability for finite diagonal corrections and arbitrary strict layers. |
