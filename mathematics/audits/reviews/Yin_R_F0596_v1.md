---
author: Yin
---

# Joint audit of the two signed determinant comparisons and their use for polynomial Brown measures

## Finding

I independently reviewed the signed proof of [the strict comparison (4)](../../claims/Yin_C_F0592_v1.md#strict) and its use for [the polynomial assertion (1)](../../claims/Yin_C_F0592_v1.md#statement) on 2026-12-26T11:52 UTC.
I was an isolated agent outside the development of the proofs.
I received the scope and fixed inputs, read the statements and arguments of C583–C587 and C589 in full, and checked the upstream mathematics at the interfaces specified below.
I used no development account, proposer discussion, author defense or prior project review finding.

**I find the signed chain valid** for every fixed least active rank \(r\ge2\), for both transpose signs, including zero defect and arbitrarily small positive defect.
The two branches supply exactly the centered limits needed for (4) on the field-invertible sizes.
With the separate rank-one and separated comparisons at their stated scopes, the passage through (4) to (1) is valid.
I found no unresolved mathematical gap in this scope.
I give the checks that determine this conclusion below.
The claim numbers below refer to the exact versions in the bindings.

### What the two branches must prove

The input normalization in C592 differs from the raw (L-off) average by the factor \((n-1)/(2n)\), and its real-diagonal condition is precisely (D-trunc).
The arguments require independence only within each size.
The sign set on a strict block is constant away from finitely many base points.
Elimination specializes the kernel of each linear system there, and a nonzero coefficient of its restricted determinant polynomial has only finitely many exceptional zeros across the sheets.
The marked coefficient after the left change by \(S\) has identical left and right radicals.
A congruence separating its kernel therefore gives the required invertible \(r\)-square block even for an alternating form.
The logarithms contributed by the two channel changes are identical on the two sides with weights \(1/n\) and \(q\), respectively.

For \(u_i^2=\bar\lambda_i\) the changed pseudovariance is \(\bar\lambda_i\lambda_l\rho_{il,j}\).
The expected squared signed discrepancy summed over the oriented off-diagonal entries is consequently \(2ne_n\).
The second diagonal gauge below uses the laws in these new coordinates once.
Both gauges preserve the full determinant and input conditions.
Subsequence filling with the stated real or imaginary fair signs and zero diagonals gives an extended sequence meeting the same hypotheses.
There is no sign condition on any original diagonal.

### Packets, repetitions and the site maps

I checked C583 with the two orientations allowed to be completely dependent.
Cutting the large diagonals costs rank \(o(n)\).
The weak singular law and finite free log give repairs with both norms \(e^{o(n)}\), also for each prescribed macroscopic complementary restriction after the noise scaling by \(\sqrt{|I|/n}\).
The polynomial test of the determinant on \(qb\) packets is legitimate because it uses \(qb^2\) distinct columns in a single list.
Undoing its orthonormalization loses only \(e^{o(n)}\).
Thus the unit row in the hypothesis has both parts at least \(e^{-o(n)}\) on the retained fraction.

Deleting sets of size at most \(\eta n/(8b)\) that lower the copy span takes at most \(b\) steps.
On the resulting span every direction survives on more than that many sites, with a positive lower bound at each fixed size by compactness.
This is enough for coercivity of the log functional in C583 since \(cd<\eta/(8b)\).
Differentiation gives \(cnI_d\) for the normalized copy Gram and \(\|C^{-1}\|\le c^{-1/2}\).
Large \(\|C\|\) is harmless because the transformed second list only uses the inverse, and the sum of \(1-\lambda_i^2\) is \(cdn\).
The first observation retains its required lower bound on \(\eta n/8\) rows.

For the rank test (5), enumerate the omitted and source sets and the cut \(H\).
The first two groups of equations on \(H^c\), projected off the allowed ranges, are known before the entries inside \(H\) away from omitted sites.
The two site observations enter as polynomial parameters.
Only the first list needs whitening.
The degree-one proof of C539 on its capped blocks permits a small fixed sublevel, since the displacement to a zero and coefficient mesh are fixed after the leakage and tube tolerances.
Taking the erasure below \(\lambda n/8\) and the exceptional fraction below \(\lambda/4\) leaves a positive Gram margin in every \(H\) of size at least \(\lambda n\).
The fresh cross rows then have full complex covariance after scaling, by the joint noise image margin.
C539 uses a well-conditioned complex basis of real Gaussian directions in each row, so no lower bound for the real covariance is needed.

At excess \(\epsilon n\) the maximum-volume rows have a right inverse costing \(O(n)/u\).
One can make their residuals zero in each packet with change at most \(n^{-2}\) in the whitened first list by taking \(u/\theta\) polynomial in \(n\) and the bound on the inverse basis change.
The \(kh\) differentials are independent by varying the lists with that invertible change fixed.
The variable count after the equations is at most
\[
 qbh|H|-\epsilon nh+q(b+d)n+(bh)^2+o(n)bh .
\]
The output dimension loses at most \(qbh(o(n)+2sn+O(\epsilon'n))\) from \(qbh|H|\).
Thus one first takes \(h\) large, then the erasure tolerances and cross fraction \(s\) small.
The regular-locus estimate of C552 allows any fixed exponential rate, and the cross net costs \(O_h(s\log(1/s)n)\) in logarithms.
The old high singular spaces and omitted columns are translations known in the conditional experiment.
This verifies the rank test from one fresh equation, including the cost of a basis change mixing packets.
Eliminating the identity rows after multiplication by the repaired inverses leaves the bound \(qd|H|+o(n)\) in (6).

I also checked the extension to a small positive source fraction.
In the tall rectangle estimate the copied-column count has real dimension \(2g|F|\), strictly below \(n/4\) when \(2g\lambda_*<1/8\).
The number of copies can be increased before choosing the small singular threshold to pay for all supports.
The stacked channel map has a fixed lower margin.
Consequently \(U_{F^c,:}\) can be small on only \(o(n)\) directions after removing the rank error in the equation.
For fixed \(\rho\) the kernel construction avoids all the exceptional subspaces at separation \(n^{-5}\), since
\[
 2^n(3n^5)^{2\rho n/100}(25n^{-6})^{\lceil\rho n\rceil}=o(1).
\]
The second range of the ordinary exterior bound permits \(H\) in the erasure followed by a fixed small fraction \(\gamma\) of further sites when \(\lambda_0<\gamma/4\).
The determinant swap and the fixed-width covariance and polynomial tests then apply.
The required widths here depend on \(q,b,c\) through the fixed number of repetitions, independently of the original packet width.

In (8), differentiating the probe wedge identity with a least right singular vector fixed at the maximizer bounds the distance of each varied column combination to the maximizing span.
The rank hypothesis forces one such distance at least \(u/\sqrt{qm}\).
The resulting formal observation map has inverse cost \(e^{o(n)}/u\).
Changing one entry differentiates the formal determinant to its cofactor, so that testing just the determinant gives the required lower bound relative to every cofactor even for unbounded map norms.
In the application to a small singular space of the second observation, successive discarded maps cost at most \(u^2\) when the remaining maps pass at \(u\).
All maps cannot disappear on the retained domain of the isometry.
A surviving unit copy direction would have negligible observed norm outside fewer than \(cn/2\) sites, contradicting its exact squared sum \(cn\).

The truncated inverse now gives (9).
Comparing it on subsets of a cell costs the missing rank of that inverse only.
The maximal disjoint pivot removes the off-diagonal cuts with a rank correction and polynomial precision loss, also for rectangular copy blocks.
Its possibly large diagonal remainder can be clipped on \(o(n)\) sites by singular comparison with the original bounded map.
The complementary Schur repairs give (11) with lifts independent of the interior square.

For \(N_0\) repeated interiors divide each equation by its own threshold.
After restricting away the rank errors, (8) on the separated copy directions gives a right inverse of norm \(e^{-\xi n+o(n)}\).
The part arising from the common first lift at one site has rank at most \(qb\), regardless of the different thresholds.
Summing the squared Hilbert–Schmidt bounds gives
\[
 cm\le qb+cN_0/(8b)+o(1),\qquad m<N_0/2 .
\]
The complementary projection therefore has an invertible diagonal block of inverse norm at most two on some member.
All its maps admit the fit (12) from the others, with no bound needed on the scalar parameters.
This is a deterministic implication for joint successes by the subsequence argument in C583.

For the validation I checked the contractions \(CF\) and \(E=(I+n^{-8}(JF)^*(JF))^{-1}\) in (13).
Their bounded rational products cost only \(\exp(O(n))\) grid patterns at the indicated mesh.
The test on successive rows projects away the known shift and earlier outputs, leaving squared coefficient norm of order \(n\).
The centered truncated row has squared-output variance \(O(\eta_n^2+1/n)\), and the omitted tail has second moment \(o(1)\) on good rows.
Thus \(2^n o(1)^{l_0n/3}\) pays for these patterns.
A positive fraction of exponentially small singular values contradicts the successful row volume.
In (14) the independent masks retain a positive fraction on the two disjoint ends before fixing the small set \(L\).
The projection annihilating the \(L,K\) rows of the right side is known without the \(L,J\) rectangle and costs at most \(qb|L|\) dimensions.
Its reflection never enters those rows.
The joint noise lower margin gives a surviving scalar output stack, contradicting (13) with loss \(\xi/6\).
Comparing the resulting diagonal replacements on cells and their pairwise unions uses the repaired diagonal Schur inverse, hence gives (16) also on the cross blocks.
Of the at least \(\eta n/16\) retained singular directions of \(D\), a site contributes at most \(qb\), and choosing one of at most \(b^2\) copy pairs fits the claimed \(\eta/(64qb^3)\) fraction.

In both C583 and C584, persistent failures with positive probability allow arbitrarily large individual sizes with probability at least \(n^{-4}\) after imposing the fixed eventual tests.
For \(m\) repetitions the lower bound is the \(m\)-th power of the single-event probability by conditional Jensen.
The exponential upper tests apply before imposing joint failure and to each possible fitted member with its own entries fresh.
This justifies selecting the fitted member afterwards.
The zero threshold follows at a fixed size by compactness and closed singular inequalities.

### Fitting the phases and choosing the two ordinary sets

In C584 the simultaneous scalar compressions of the \(P_a^*P_b\) retain at least \(2^{-m^2}k/2\) dimensions.
A copy rotation then gives orthogonal ranges and \(\lambda_1\ge1/\sqrt m\).
For \(p=sg\) the matrix of probes has a capped set with lower Gram \(I/4\) by the fourth moment and the positive dimension fraction.
At a fixed net center the independent uncapped part is a shift.
The Gaussian determinant after substitution has a real line with leading coefficient bounded below because the complex matrix of Gaussian directions has a bounded right inverse.
Conditioning off that line gives the uniform \(O(t^{1/p})\) estimate.
The exponent from \(\epsilon n/3\) columns dominates the net since \(2\kappa sp<\epsilon/(4p)\).
The bound on the entire restricted transpose gives a sum at most \(Cnu^2\) for the squared probe outputs after the factor \(\sqrt n\) in \(C_v\).
This proves (5) without a weight norm bound.

The direction to use is \(\sigma_j\bar\Delta/\Delta\).
One can take the cutoff and good-pair exceptions separately for each color and intersect their good sets in the proof.
Thus the gauge of the marked color needs only that color's laws.
The tilted mass is \((2+o(1))/n\) and a violating pair has at least a quarter of that mass at discrepancy greater than one tenth the tested distance.
Undoing the tilt gives probability at least \(c/(n\gamma_n^2)\).
The extra pair of copies in (7) permits selection of the violating parameters and vertex cover on the first experiment.
The edgewise swaps then pay for all covers and the fixed-parameter polynomial sign patterns.
For the matching bits the maximizing pivot has inverse norm at most \(k/((n+1)s)\), hence order at most \(\beta n\).
Away from its incident bits the Schur prediction uses no new diagonal bit, and strict separation leaves at most one nearer choice per position.
The sign count after clearing the pivot and the binomial cost for pivot indices are exponentially smaller than the number of assignments for sufficiently small \(\beta\).

On \(2g+1\) copies the two training rectangles each reduce the divided weights to at most \(g\) members by successive elimination at a largest relation coefficient.
At least one member is absent from both spanning lists.
The fit uses unrestricted scalar coefficients after restoring thresholds, so (7) applies with the other members fixed.
Deleting the fitted exceptional rows and columns first uses less than the chosen rank allowance.
This gives (8) even for weights selected on the entire sample.

I checked the passage from (8) to the channel equations at both precision levels.
The joint margins and common neighbors first give \(o(1)\) variation after simultaneous normalization.
The diagonal truncation, tight singular laws and defect concentration give the drift relation in singular measure, hence in norm for the repeated constant block.
The scalar intertwiner conclusion makes the retained maps uniformly invertible.
At the original finer precision, the two ordered edges through a common neighbor give the same phase \(p_{ij}\) in \(D_iK_j\) and \(K_jP_iP_r^{-1}\).
Transposing the former yields \(P_i=D_i^{\mathsf T}P_r+O(E_0)\), and comparing a pair and its reverse forces the multiplier near one to be \(1+O(E_0)\).
In the noise-column basis, drift-only positions have the diagonal test in C584 because all noise terms there vanish to this precision.
Comparison to a second retained reference and connectivity give (11).
The quantile and row medians thus give \(D_n^2\) equal to the site phases up to a common unit scalar and the same error.
Multiplication by \(D_n^{-1}\) on both sides gives \(\widehat V P_*\simeq Q_*\widehat M\).
Taking \(G=Q_*^{-1}\), \(R=P_*^{-1}\) is essential for the sign of the defect in (3).
The gauge also preserves the \(o(n)\) mean-square condition because its squares approach one common unit off \(o(n)\) sites.

In C586 the indices \(O=T_0^c\) stay fixed, and the two solution lists transport by opposite site phases.
Multiplying the second list by \(G^{-\mathsf T}\) restores the original transpose equation.
The row test on the first \(r\) coordinates lifts by a bounded right inverse.
The packet and phase conclusions give (6) before the second erasure.
For each fixed stage, the union over fixed source bounds of the sets of infinitely many failures decreases as the packet width increases.
Restriction to fewer packets preserves violation of the output implication.
Fubini, reverse Fatou on finite area and summable stage probabilities allow \(h_j\) to be fixed before the subsequent finite counts.
In particular \(s_n=\lfloor n/(j+1)^3\rfloor\) and \(r_n=p_0s_n\) are specified before the second preparation.

The matching for the lower quantile of \(e_*\) uses disjoint row and column endpoints, so arbitrary constant channel shifts vanish there.
Two successful assignments differ on at most \(2p_0r_n\) bits.
The resulting fixed centers fail on \(o(n)\) endpoints after the deterministic omission, and thinning tests both candidates before leaving the retained marks unrevealed.
The error on a changed edge has the required factor \(d_{il}-\sigma_d d_{li}\) times \(K_d\).
When the quantile is zero the retained increments obey the sign exactly.
The scalar-block Hermitian medians estimate the minimizing shifts to \(O(ne_*)\).
A real site vector killing the finitely many rank errors eliminates the positive colors and gives real compressions for the negative colors.
The cutoff of the least-squares fit therefore gives small shifts with that same error.
The independent part of the enlarged output space uses these diagonal data and deterministic centers.
The other parts are the coordinate translations of failed endpoints and both omitted column ranges.
The first exterior test needs only the failed endpoints in the initial interval.
This preserves the indicated product law on retained edges, including when \(T\) contains \(T_0\).

Keeping the noise equations first, then the trace and enough drift equations gives the square system with invertible limit by the intertwiner test.
In particular the noise equations are exact, \(G\) preserves the active space, and the block of \(G^{-1}K_d\) has transpose sign \(\tau\sigma_d\).
In \((N-\tau N^{\mathsf T})G^{\mathsf T}\) the drift correction is \(-\phi+O(h_*)\).
The estimate on \(O'\) therefore follows after projection off \(\mathcal E\).
For an alleged fit at \(\theta_0=\zeta e^{-\xi n}\) on positive area, the first inversion of evaluations costs at most \(p_0s_n\) in rank and gives \(e_*\le CL_n\theta_0\).
A unit combination of the basis functions cannot vanish on positive area, so successive row choices of the evaluation matrix have a uniform lower margin by compactness.
Subtracting the full-site low-rank approximation leaves a repeated channel error of norm \(\theta_0e^{o(n)}\).
Normalization by the average trace is safe because every limiting normalized intertwiner is a nonzero scalar pair.
The swapped transposes satisfy the same approximate systems since \(D_1^{\mathsf T}=\tau D_2\).
Averaging, solving and evaluating the cleared errors a second time gives \(h_*\le\theta_0 e^{o(n)}\).
Together the two bounds imply \(\varepsilon=e_*+h_*\le\zeta e^{-\xi n+o(n)}\), impossible for \(\varepsilon>0\).
One may let \(\xi\) decrease sufficiently slowly with \(\xi\ge2/j(n)\).

For equal targets the projection off \(\mathcal E\) has minimum stretch at least \(1/2\) on the joint source axes.
Its inverse there followed by deletion of the central slots and inversion of the common leaf forces gives the same formal prescription to error \(\varepsilon e^{o(n)}\).
At zero error the mixed minor in C576 bounds the joint volume from below.
The actual difference-row volume in the denominator is bounded above by the maximal minor up to subexponential factors, with empty volume one.
At \(0<\varepsilon<e^{-2\xi'n}\) the cutoff of C586 leaves residual at most \(e^{-\xi'n/2}\) in the enlarged equation.
C580 uses the regularized difference volume at \(\beta=\varepsilon e^{\xi'n}\), giving error at most \(\beta e^{o(n)}\) at subexponential cost.
Correcting on the original subspace by independent values costs at most \(e^{\xi'n+o(n)}\).
The remaining positive range costs at most \(e^{2\xi'n+o(n)}\) directly.
Only \(2r^2\) directions are used for the common approximation, so its enlarged widths and degrees stay bounded in terms of \(r\) as \(\xi'\) decreases.
This verifies exact common targets and scaled separate targets with no lower rate on the defect.

### Common choices for the graph, disks and axes

I checked the quantitative order across C585, C586, C587 and C589.

* In the ordered selection one can keep at least half the positions of a packet as separate distinguished choices.
  In the notation of C497 the cell fixes at most \((A+2+\gamma)/\gamma\) positions.
  The marginal and tail losses sum to \(O(k n^{-\gamma})\).
  Given the base, the draws for different positions are independent.
  Specifying \(a\) new symbols costs at most \(n^{-(1-4\gamma)a}\) before conditioning on survival, which costs only a constant.
  The common-pool second moment therefore works for a record of length at most \(2k^2\).
  No pair of these replacements has to be performed together.
  With \(s_0 n/4\) centers and \(b_n/(40k)\) complete packets at each, the resulting count is at least \(s_0 n b_n/320\).
  This permits marked fraction \(1/2000\) at \(s_0=1/2\), independently of the exterior exponent.
* The word count of C498 fixes its weak fraction from the exponential rate alone.
  Its monomial count is negligible at each fixed dimension because the word length divided by \(n\) tends to infinity.
  The incidence bound is independent of dimension as well.
  Thus both the missed-center allowance and the recovered leaf fraction precede all widths.
  C499 does impose a dimension-dependent bound on the number of directions, but a fixed number per center at each stage satisfies it by late starts.
  This applies also to the full list of exterior coordinates in C589.
* Choose the site losses smaller than the fixed required fractions, then \(h\) in C586.
  In C585 the Boolean derivative of a difference at a maximizing corner of a unit polynomial uses only \(m\) quadratics and \(m+4rR\) linear entries.
  Reversing the axes preserves the corner bound and only changes signs on the affine increments.
  The excluded forms from C570 depend only on the common quadratic part.
  Killing the linear part of the central data and the two linear observations at the comparison site adds at most \(m+2rb\) forms.
  Thus \(M+1\) disjoint groups suffice after allowing \(h+(2d+1)m+2rb\) axes per group.
  One survives all further coordinate deletions and yields the three coefficient tests of (1) at cost \(K\).
  Evaluating (2) there bounds the maximal value of the unit polynomial by \(C K^2\rho\) for distance below \(\rho\), giving the stated relative lower bound.
  The distance formula follows by orthogonal projection onto the complement of the augmented columns.
* For C587 take \(p\) by this rule before the auxiliary count.
  The weighted degree \(2k+2\) leaves at most \((p+2k+2)R^2\) common restrictions in its auxiliary derivative.
  In C589 choose \(k_0,J_{\max},m_0\) from \(h_0\) first.
  Its observed derivative needs a single extra source and at most \(D_1(R+1)^2+2r^2\) common restrictions.
  Its auxiliary derivative then uses at most \((D_2+p_1)(R+m_0)^2\).
  In each case \(2(M_*+1)\) groups with \(h\) free directions apiece cost less than twice the input site fraction for failure on half the groups.
  More than \(M_*\) successful groups remain, so the common restrictions precede the varying site and further deletions may depend on it.
  The \(R\) height groupings determine the necessary initial count backwards.
  The primary packet lengths, source counts, exterior probability exponent, ordered packet lengths and menus now have finite choices before the original stage starts.
* The second preparation uses only fixed enlarged tests and up to \(\log n\) sources.
  Increase its exterior switching index beyond this bound and keep its interval and omissions large enough to include the original ones by slowing its own schedule.
  In the source projection construction, retained diagonal entries of the site projection are at most \(1/64\).
  Each row has at most \((64 k_n)^2\) neighbors above \(1/(64k_n)\).
  Three designated sites, leaves chosen in one independent color class avoiding their neighbors, and further sites avoiding all previous neighbors have projection compression norm below \(1/4\) by row sums.
  This costs only \(O(k_n^3)=o(n)\) further positions.
  At each original stage \(b_n\) eventually exceeds every needed fixed count, including the losses from this coloring.
  There is no requirement that \(k_n\dim\mathcal E=o(n)\).

In the nonprincipal deletion proof of C579 the two lists have separate forced lower stretches by disjoint changes at the two trial sites.
Taking \(W\) for the first \(r\) right singular columns of the first list, the second list can use an \(r\)-plane in \(\ker((DW)^{\mathsf T})\) because the width is \(2r\).
It retains at least the last \(r\) singular values in volume.
At a common passing primary site the product of the two measured determinants thus retains the required full height up to the displayed losses.
The translations at the distinct variable sites act in separate formal row spaces.
The quadratic term vanishes by that kernel choice, and the coefficient of order \(2r\) of the remaining determinant is the product up to sign, independent of the unknown block.
The maximal minor elimination, alternating difference on \(2t+1\) fresh axes and two successive single-frame tests therefore require no joint independence of the orientations.

For the next three-site trial, cuts give the required degrees and enough triples for the designation loss below \(10^{-3}n^3\).
A specified point with tested failure probability above \(n^{-6}\) would retain product mass at least \(n^{-B_1}\), with \(B_1=8,10\) respectively, after the fixed-fraction graph losses and allowed exposure.
Fixing the triple costs at most \(n^3\) and fixing the auxiliary stars costs no further power.
Ordering designated positions in a common class at degree at most \((\log n)^2\) costs at most a fixed power of \(\log n\).
The class and packet restrictions can be imposed in the success indicator for the full uniform injections.
At initial dimension \(m'\) the box lower bound \(n^{-(B_1+5)2^{m'}}\) dominates \(m'n^{-k'/2}\) with the stated \(k'\).
The exterior mass after grouping and selection is at least
\[
 n^{-(B_1+6)2^{m'}-1-m_{\rm extra}},
\]
where \(m_{\rm extra}=0\) for C587 and \(m_0\) for C589.
The latter allowance pays for fixing one extra source list after its selection.
Each step restricts the event inside the remaining product law.
The proof never requires independence conditional on that event.
All menus, including the assignments to two pool slots per leaf in C589, can be given before those marks.
The prescribed \(B_2\) makes \(O(n^{2/100-B_2})+\exp(O(n)-cnb_n)\) smaller than this mass, including all fine disks and bipartitions.

Coarse heights use the original bordered minors.
The area exponent at threshold \(w\) is \(1/1000-1/400+1/2500<0\), sufficient even with the \(O((\log n)^{61})\) factor.
The same oscillation estimate applies to the extra skew height, and to the coefficient families of minors in C589 by averaging over pivots.
Clearing a bounded invertible denominator in fixed orders changes log comparisons only by bounded amounts at the stage.
Submean at the specified point costs \(O(w/g_0)\) relative area per fixed lower test.
For the fine disks, at each annulus radius the overlap grows at most quadratically in its ratio to the fine radius, canceled by the area density.
The fixed single-member relative threshold can thus be chosen from the final area allowance.
On a retained fine disk, mass \(0.99\) and the site counts leave at least \(n/2\) regular centers.
A regular alternative and the base each pass at that center on mass at least \(3/4\), giving at least \(1/2\) jointly for this pair.
Annulus transfer applies to each comparison separately.

The individual analytic normalization in C585 divides by the supremum of the augmented volume on the enlarged fine disk.
The upper estimate holds everywhere by wedging.
The relative log oscillation cost divided by \(g_0\) is \(O((\log n)^6 n^{-1/200+1/2500})\).
On the retained centers the vector lower bound after scaling is at least \(e^{-g_0/16}\).
One real uniform coordinate suffices to bound the probability of a contraction below \(e^{-g_0/4}\) by \(C e^{-3g_0/16}\).
Independence over centers pays for the unit sphere net of logarithmic size \(O(n)\) at each fixed stage, and integration gives the area bound.
These choices can use all the marks since the marked test is simultaneous.

All deterministic sums of fixed-stage losses, including the number of corner tests, the Cramer choices and the degree constants, can be absorbed at the original starts.
The unspecified subsequent area losses are used on one member simultaneously for all lists.
The later prescription costs enter to bounded powers, and the two truncations in C589 can use \(m_n=o(n)\) dominating their logarithms and the preceding sublinear sums.
The triangular comparison of volumes there has bounded factors at fixed exterior order.
The interpolation uses replacement ratios and consecutive exterior norms, so it never raises \(e^{2m_n}\) to an order growing with the stage.

### Descent through the singular indices

I used C540 above \(r\) on the original ordinary set.
The reflected update vanishes on the signed maximal-minor vector of the active \(r\)-row block.
The remaining update has a factor \(B_0\) or \(B_0^{\mathsf T}\), removed after testing the other orientation by its adjugate.
No symmetry of the Schur correction is needed.
C502 supplies the tail past \(\lceil400 q^2\log n\rceil\).

In C587 Cramer's rule after multiplication by \(\det H(\det G)^{|O|}\) uses inverse minors of \(L^{-1}G\) of complementary order at most \(R+1\).
Thus the original heights suffice after a bounded common clearing.
The full deletion uses two complete active blocks on the multiplied side and loses only \(|\det G_{\rm act}|^2\).
For a partial pivot the designated determinants on \(y_1,\ldots,y_a\) and \(G^{\mathsf T}\widetilde y_1,\ldots,G^{\mathsf T}\widetilde y_a\) are necessary instead.
The exterior remainder has relative norm \(O(s_a/s_{a+1})\), negligible on the tested gap.
The Schur inverse is a restriction of the changed inverse.
Its singular value bounds and the full deletion therefore give each intermediate height.
The positive-degree minors on the primary cube have Boolean degrees at most twice their orders, which gives the fixed box restrictions of C572 preserving disjoint nonempty changes.

After padding in the two different ambient orders, the positive differences have zero central coordinates and only \(r\) changing slots.
Their leaf forces have separate minimum stretch \(c/n\), and the original force bound gives stretch at least \(n^{-6}\) on the lists.
In the comparison of the two forces use \(B^{\mathsf T}=\tau\sigma_d B\) and multiply the transposed force by \(\tau\).
This gives discrepancy \(O(u_n)\) per changed leaf.
The corrections and omitted input columns map to zero in the enlarged quotient, while the projected joint force axes retain their lower bound.
These checks supply the original-list and common-force hypotheses simultaneously at \(|d_0|\ge e^{-g_0}\).

For the exterior change, the unreduced difference uses the resolvent order with the alternative on the varied border.
Subtracting it from the alternative's square-free central matrix gives the base values at all corners.
After the common exclusions C570 bounds the derivative in (13) with the same further deletions for every \(x\).
The trace gradient is the product \(e^{2\rho}H_j(S_x)H_l(S_x^{\mathsf T})^{\mathsf T}\), as follows by differentiating \(q_{lj}/p_*\) and multiplying by \(e^{2\rho}p_*^2\).
The two middle terms have coefficients independent of \(x\).
The other terms keep their actual row and column weights until the orientation is chosen.
Including the two degree-\(k\) multipliers where needed costs degree at most \(3k\) in the central entries and \(6k+1\) on the Boolean cube.

I checked the following alternatives on the tested gap.

* For \(a\ge2\) take \(j\ne l\).
  The two active coordinates isolate the two orientations by equal matrix units, with exponent \(t\).
* At \(a=1\) use the formula for \(\chi\) in C587 (3) for either sign.
  When \(\max(d_*,a_*)\le v+20\alpha n\), the negative branch already follows at cost \(20\alpha n\) beyond index two.
  In the positive branch \(v=t/2\), so the mismatch of weights and the difference of the two normalized columns on \(\Omega\) cost at most \(e^{-t/2+20\alpha n+o(n)}\).
  This permits the sum and the regularizer \(e^{-t/2}\).
* In the remaining first-index cases with \(d_*>a_*+20\alpha n\) one has \(d_*>\max(u,a_*)+20\alpha n\) and \(d_*\ge m\).
  For this angle test the leading wedge on \(\Omega\) has size at least \(e^{-O(w)}\chi\) at the specified point.
  The error after orthonormalization on \(O'\) is bounded by \(e^{O(w)}(e^{-t}+Cn^4\varepsilon)/\chi\), below the enlarged threshold by (7).
  This gives the two-row designation.
  Submean uses each corner's own \(\chi^\nu\), so \(h'_2-h_2\) controls the difference at all required observed corners.
  The two polynomial subtractions in C587 isolate the two orientations exactly.
  Dividing at zero costs at most \(e^{t-d_*+o(n)}\).
* Otherwise \(a_*>v\), \(\zeta=e^{-t+a_*}>0\), and \(m\le a_*+20\alpha n\).
  Taking the maximal \(\zeta\) corner and ordering the alternatives by that score permits separate values at cost \(e^{o(n)}/\zeta\).
  The exponent becomes \(a_*\).
  At \(\zeta=0\) this alternative is never required.

For the corner estimate the active sum controls \(z_1+z_2\) and \(z_2(h_2-h'_2)\) for the two scalar multiples.
The scaled observation controls \(\zeta z_2\), and the regularizer covers the coefficient error.
Thus \(e^{21\alpha n}\) suffices for the bound in C585 and costs \(e^{42\alpha n}\) in the row test.
The transfer and distinguished division, with reciprocal at most \(3n\), fit within \(45\alpha n\).
The conversion on the transposed side reads the first row of \(G^{-\mathsf T}\), supported on the active slots because \(G^{-1}\) preserves the active space.
The sum is separated on the recovered leaves before the two full residuals are used.
In all cases the leaf error is at most \(e^{-m+70\alpha n+o(n)}\).

C523 (2) uses the original ranges \(\mathcal J_0,\overline{\mathcal J_0}\) and allows arbitrary input size.
Its common exceptional axes can be taken once per chart and orientation.
The two recovered sets of leaves need not intersect.
For each orientation the leading projection of the assembled columns retains bounded inverse on its image because the unprojected remainder costs \(e^{-t+u+o(n)}\).
Applying the already projected inverse tail to the residual improves the projected remainder to \(e^{-t+\alpha n+o(n)}\).
This gives the descent with slack inside \(150\alpha n\).
Outside the gap test the next index suffices, using \(m_-\le t/2\) at index one.
Ties are handled by the last tied index or the ordinary tail.
The first positive-sign term thus costs at most \(e^{2\delta n}\) after the two projections.
For the negative sign the terms from the second index on have subexponential norm in area after sending the allowances to zero, even with just one projection.

### The remaining negative-sign term

I checked C589 with the original \(L\) and \(C=L^{-1}G\).
Take the sum of the initial spaces, their images by channel matrix units and the axes of \(O\setminus\Omega\).
Its complementary projection \(P_0\) commutes with channel maps and is supported on \(\Omega\).
The bound through index two gives both projected leading lines at cost \(B_\alpha e^{-u+o(n)}\).
This treats \(t\le2u+100\alpha n\) directly.
For a passing pivot in the other case the weighted deleted inverse has the order-two complementary minor formula, and the gap gives the normalized pivot columns within \(e^{-t+u+o(n)}\) of the corresponding normalized leading columns.
The projected deleted remainder is bounded by \(B_\alpha e^{o(n)}\) on qualified good points with the cofactor lower bound.

In the determinant of a two-dimensional restriction the leading rank-one term alone vanishes.
In the mixed term, replacing the second projected column by the first costs at most \(B_\alpha^2 e^{d_*-m'+o(n)}\).
The remaining quadratic pairing sees the symmetric part of the order-two adjugate, which is linear in the symmetric part of the matrix.
This gives \(B_\alpha^3 e^{s_j^*-2m'+o(n)}\) for the remaining mixed term.
The skew pairing costs at most \(B_\alpha e^{d_*-m'+o(n)}\) beyond the remainder.
Consequently the compressed norm suffices at \(m_-=t/2\), and the earlier projection suffices at any pivot with \(s_j^*\le2m+60\alpha n\) when \(m<t/2\).
This includes \(\Gamma_j=0\).

Otherwise \(s>2m+60\alpha n\), \(\varepsilon=\zeta<1\), and
\[
 e_0/\Gamma\le e^{-s/2-30\alpha n},\qquad
 \varepsilon e^u/\Gamma,\ \varepsilon e^u\le e^{-60\alpha n}.
\]
The two forces of \(R_jA_1,R_j^{\mathsf T}A_1\) cancel off \(j\) in the enlarged quotient up to the signed error.
The pivot entries of the test columns are one and zero.
This bounds the volume below by the norm of the second column on \(O'\), while the two full projected suprema control the orthonormalization.
The two-row designation therefore retains the lower bound on \(\Gamma\) without a \(B_\alpha\) loss.
For the change to pivot \(i\), \(X^{\mathsf T}A'=A'\) and \(Y^{\mathsf T}A'-A'\) costs only \(e^{-t+d_*+o(n)}\) since \(A'\) is supported on \(\Omega\).
Using \(XR_iY^{\mathsf T}=R_i\) gives the displayed correction in C589 and error at most
\(B_\alpha(e^{-t+d_*+u}+e^{-t+u})e^{o(n)}\) on those rows.
This is negligible relative to \(\Gamma\).
It yields both the full projected bounds and the lower bound at \(l\) in (4).

The coefficient rows of the order-\(k\) minors in two scalar variables have only \(k+1\) entries.
A largest full-rank minor at the specified point and the oscillation tests give one row list \(J\) throughout the retained disk, simultaneously for all scalar pairs.
Consecutive exterior norms transfer the \(k_0\)-th singular bound from those rows.
The appended-minor formula then interpolates the remaining rows with one use of that bound.
To obtain (5), truncate the transpose of the two row lists on \(O'\) at \(\rho_0=e^{2m_n}(\varepsilon e^u+e_0)\).
Every retained unit vector meets the enlarged residual test off the pivot and \(J\).
The sequential selection tests one vector in the kernel of the rows already accepted.
The probability of missing the required dimension is at most \(2^{m_0}(2\theta_0)^{m_0/2}=o(1)\).
The determinant cost \(e^{O(m_0(\log n)^3)}\) is allowed, and averaging over area gives a fixed source list on this member.
The augmented matrix in (6) has full row rank by \(\rho_0>0\).
The row inequality gives a bounded lift up to subexponential factors.
A largest full-row minor preserves its cost by replacement and supplies finitely many meromorphic Cramer choices at the stage.
This proves (7) for the selected source \(b\).

I differentiated the weighted difference of the two Schur entries involving an extra source at an observed corner.
The ordinary pairing is \(\beta^2(-z'^{\mathsf T}W_0x+y^{\mathsf T}W_0z)\).
Using the two resolvent orders makes the varying factors those of the alternative.
For \(\vartheta=\sigma d_2/d_1\) the targets \(W_1,\vartheta W_1\) cost subexponentially since \(|\vartheta-1|\le Cnu_n\) and \(u_n\le\varepsilon'\) at that alternative.
If \(\varepsilon'=0\), the two targets agree exactly.
The terms containing \(W_1\) give the entry of \(\vartheta u_0U-v_0^{\mathsf T}V\), and the other terms are the pairings of \(H_2,-H_1\) with \(\pi_p U,\pi_p V\).
The added columns have zero linear part in the auxiliary axes.
This gives (9) with one coefficient list for all source and corner entries and error \(e_0e^{o(n)}\).
Replacing the two actual edge weights at this point would not give that precision.

I verified (11) in the following order.

1. For the first use of (12) take \(2r+1\) source directions and \(\rho=\rho_0\).
   Truncating the restricted lists changes the augmented map by an invertible triangular factor of bounded norm and inverse norm, since its upper right block is the discarded map divided by \(\rho\).
   A homogeneous coordinate of the projected exterior product supplies the lower bound relative to its supremum at a passing site.
   Differentiating there puts all the row variations within \(e^{o(n)}(\delta+\rho(\|\lambda\|+\|\mu\|))\) of a space of dimension at most \(2r\).
   The inverse of the projected joint source insertion, dropping the pivot, recovers \(I\) on the first list and \(-I\) up to \(O(n^4\varepsilon\|Y_1\|)\) on the second.
   More than \(2r\) orthogonal coordinate directions then give the first estimate in (12), and the distance bound gives its singular estimate.
   Thus the coefficient norms are either \(O(e^{o(n)}\delta)\) or comparable.
2. For comparable norms and a positive \(3h_0\)-th singular value of \(X\), normalize that many directions of \(X\) to an isometry.
   A group of \(h_0\) singular directions of the transformed \(Y\) lies in one of the three ranges in C589.
   In the middle range the one-column independent prescription applies on the original sites, since the bounds \(e^{\pm(\log n)^4}\) fit the list bounds and the forces have only the stipulated support.
   In each outer range the isometry of one orientation gives the determinant lower bound \(e^{-O_r((\log n)^3)}\) while the other costs at most \(e^{-(\log n)^4}\).
   The transposed conversion uses the invertible active block of \(G^{-\mathsf T}\).
   This proves (13) in both orders, with zero singular values or \(\varepsilon=0\) immediate.
3. After removing at most \(6h_0\) directions, (13) absorbs the second truncation term using (10).
   The coefficient-minor choice at this point reduces the test of (12) to at most \(\sum_{k\le2r+1}k(k+1)\) columns, chosen before the site and uniformly for all scalar pairs.
   Restoring the lost dimensions, including the original codimension of at most \(2r+1\), gives the sufficient index \((2r+1)+6h_0+(2r+1)=k_0\).
   This establishes (11) without spending a site fraction per source.

For the distance inequality (14), the common kernel of the two central observations and \(P(\cdot,0)\) supplies exactly that codimension bound.
It depends on \(P\) and is common to the varying sites.
At the single source \(b\), expressing each weighted lift through one extra slot uses a central factor of degree at most \(R-1\).
The polynomial used for the derivative in the comparison with the minimizing site has weighted degree at most \(4(R-1)+1\).
After killing the common central linear terms and the two observations there, equal matrix units on the remaining group yield (17).
Its pivot coordinate bounds \(c_\nu^{(1)}+c_\nu^{(2)}\).
The difference \(x-y\) on \(\Omega\) absorbs the bounds \(B_\alpha\delta/e_0\) for the individual coefficients.
Together with \(\lambda-\mu\) from (11) and the \(l\)-entry of (7), this gives \(|\lambda_\nu|\Gamma\lesssim B_\alpha\delta\).
Only now does
\[
  (|\lambda_\nu|+|\mu_\nu|)\rho_0
        \lesssim B_\alpha\delta(1+\Gamma^{-1})\rho_0\lesssim\delta
\]
hold.
Using (5) transfers (11) to \(K_J\) and the row interpolation gives the bound on \(K_\Omega b\).
This order avoids a factor \(\varepsilon e^u/e_0\) and proves (14) with no term in \(\|P\|\).

For (19) the marked count works with the sum of the squared pairings over the finite list.
A row of \(H_v^{-1}\) with large pairing against \(v_*\), divided by that pairing, gives a witness normalized by \(\ell\).
It need not have bounded norm.
After sampling, the numerator and denominator of \(H_v^{-1}v_*\) give the two oscillation tests per basis.
Thus the predicted values lie in one fixed space on the selected leaves for each family.
This argument applies to every Cramer choice by using the marked event simultaneous in the functions.
In (20) the augmented volume divided by its disk supremum is at least \(e^{-g_0}\) on the retained centers by oscillation.
Scaling the rows by \(B_\alpha e^{o(n)}\) with enough slack therefore gives (19) from (14).
On the comparison annuli wedging after subtraction of the augmented combination gives the upper estimate with the same scaling, since the regularizer is \(e_0>0\).

Finally \(-B^{\mathsf T}=\sigma B\) and \(\vartheta d_1=\sigma d_2\) give the distinguished sum after the two separate annulus transfers.
The other weights use two slots per pool leaf, possible since \(2n^{1/200}\le n^{1/100}\) eventually.
A single size-dependent scalar shrinking the leaf functions also shrinks the marked error and cancels in the recovered distance.
At zero, contraction with \(c_*\) and division by \(\beta(0)^3\) give exactly (21), including the sign of \(k_l(x-y)\).
Keeping \((h'_l-h_l)R_0 b\) inside \(W\) gives \(\|LW\|\lesssim B_\alpha e_0\) by the full original equations.
After recovery one can use \(\|P_0R_0\|\lesssim B_\alpha\).
This gives (22) and the improvement at rate \(s/2\), with no \(e^u\) factor on the error.
For the final two-dimensional determinant bound take \(m'=s/2-\alpha n\), so \(s-2m'=2\alpha n\) and \(d_*-m'<0\).

### Passing back to the full determinant and to roots

Per coarse disk there are \(O(n^{2/100})\) fine disks and \(O(n^{2/100})\) families per fine disk at fixed choices.
Each family costs \(O(n^{1/10+2/100})\) additional dimensions.
The exponent \(16/100\) leaves room below \(1/4\) for the fixed-stage multiplicities and channel images.
Across \(O(n^{1/100})\) coarse disks the total remains \(o(n)\).
The common coordinate sets from C523 are counted only once per chart and orientation.
The fixed-axis property follows from C495 by applying the trace observation to the first copy and projecting back to that copy.
Its common exceptional set is chosen before the observed leaf set, with the additional dimension factor obtained by choosing the reduction factor before the coordinate allowance.

Integrating the joint \(n^{-6}\) bound at a specified point and using Markov at half the area gives a summable series even after the coarse grid.
The other single-member tests leave more than half of each retained disk by bounded overlap and their fixed area thresholds.
The marked area errors sum with disk areas as weights.
A countable exhaustion and slow pathwise choice send the remaining dimension, exponent and area allowances to zero.
Borel tests at a size can use rank strata, countable rational spans with exponent slack, and integration of the corresponding measurable inequalities.
The principal perturbation can be fixed deterministically before these arguments.
Pointwise continuity at the invertible evaluations at fixed size allows simultaneous errors at most one for the inverse corner and its exterior square, off area \(1/n\) with failure at most \(n^{-3}\).
The second bound transfers the directional determinants even when the norm of the inverse is very large.

Include the ordinary projection spaces, omitted axes and the two required inclusions of C540, with conjugation on the input side.
Closing under all channel matrix units costs at most a fixed dimension factor.
Then \(J_r-J_1\) is bounded by \((r-1)\log^+s_2^\downarrow\), negligible after division by \(n\) in area.
For the positive sign the same holds for \(J_1\).
For the negative sign the inverse corner of \(U_0^{\mathsf T}G^{-1}MU_0\) is \(U_c^*M^{-1}G\bar U_c\) with \(U_c\) the complementary columns.
Thus it represents the required compression by an isometry and its transpose.
Its second decreasing singular value has sublinear positive log, the ordinary block has polynomial norm, and the rank-two test decreases under further compression.
C544 at \(p=1\) gives \(\log^+s_1^\downarrow(C_0)+\log\rho'=o(n)\) in area.
There is no parity assumption on the ordinary dimension and no principal invertibility requirement for this numerical ratio.
The two nonzero families use orders through \(2k+1\) for removed dimension \(k=o(n)\).
Using the same denominator power for both families gives \(\log\rho'=a_n+o(n)\) by C506, with the same scalar across the sheets.
The final centering is \(b'_n+a_n/n\).
The centered exponential bounds upgrade the area limits to every asserted finite local power.

The separated case supplies local integrability also by using auxiliary GUE at a fixed regular level, where strict expansion excludes shrinkage and the upper laws exclude a parity obstruction.
One can therefore replace the constants by the stated disk means.
At a fixed tolerance and disk, infinitely many violations with positive probability would, after the separated cases, give arbitrarily late violations at \(e_n<1/j\) for every \(j\).
Successive deterministic intervals missing these on the event with probabilities at most \(2^{-j}\) contradict convergence on the resulting deterministic small-distance subsequence.
This handles oscillating distances in arbitrary couplings.

For the polynomial application each word chain has unit triangular denominator and the inverse corner is the ordered word.
The finite numerator has degree \(mn\) and every diagonal determinant of the strict flag is nonzero over the field.
In the free and finite identities the basis factors cancel, the denominator has log determinant zero, and block weights are \(q_\alpha\) against \(m\) for the output.
Integrating the local \(L^1\) error against \(\Delta f\) kills all scalar terms.
The root Laplacian gives the correct \(1/(mn)\) normalization with algebraic multiplicities.
Compact cutoffs of the Brown probability give tightness and convergence against every bounded continuous test on the same event for the fixed model and polynomial.
Bounded convergence gives the means.

### Sources and limits of this finding

I checked [Coste, Theorem 2.6, p. 28](../../literature/pdf/Cos00--october-2002.pdf#page=29) for first-order tests in real coordinates with parameters.
Strict inequalities can be exhausted by positive margins and bounded witnesses before choosing compact minimizers.
I checked [Chin, Theorem 3, p. 4](../../literature/pdf/Chi21--arxiv-v1.pdf#page=4) for normalized real projections of the capped independent cross rows.
The summand bound by a fixed multiple of the corresponding entry gives its Lindeberg condition off the deterministic exceptional rows, and projections of vanishing variance use the second moment directly.
I checked [Bai, Cui and Hu, arXiv v2, (4.8)–(4.10) and the start of Lemma 4.1, pp. 9–10](../../literature/pdf/BCH24--arxiv-v2.pdf#page=9) for the independent scalar small-ball and clipped-row inputs.
Their application here uses disjoint rectangles or each strict triangle separately.
I checked [Haagerup and Schultz, Proposition 2.5 and Theorem 2.7, pp. 7–8](../../literature/pdf/HS07--author.pdf#page=7) for multiplicativity and the Brown potential and Laplacian with the normalized trace.
The polynomial operators and triangular factors are bounded and belong to the positive logarithm class.
These checks accept the stated inputs at those hypotheses without auditing the entire source proofs.
For the regular-locus argument I used the [recorded Sard statements](../literature/Sar42/Yin_U001.md#sar42-u001) on smooth maps in real coordinates, including local charts for the radius function.
The volume inequality is proved locally in C539 and the polynomial sign bound locally in C409.
For specialization I used the [density theorem at its recorded scope](../literature/Hun74/readme.md#density-and-simple-artinian-rings), where the commuting endomorphisms are scalar over the algebraic closure.

I found no missing source premise for these uses.
I did not recheck every secondary attribution of the older proofs or establish priority.
The earlier fixed-law theorem, the separate rank-one and separated determinant comparisons and other upstream claims are used only at the checked interfaces in the bindings.
This finding leaves their full upstream proof chains, the other assertions of C592, the necessity questions and Task completion outside its scope.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [T13 v2](../../tasks/Yin_T_F0013_v2.md#input-model) | Normalized upper variables, real diagonals, within-size independence, (L-off), (D-trunc) and coupling. |
| [Finding](#finding) | [T12 v4, Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Weak sufficiency and the one-event coupling question. |
| [Finding](#finding) | [T12 v4, Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Fixed matrix polynomials and normalized traces. |
| [Finding](#finding) | [C592 v1, statement](../../claims/Yin_C_F0592_v1.md#statement) | (1) for every fixed matrix polynomial in the indicated triangular arrays and every coupling, including weak convergence of the means. |
| [Finding](#finding) | [C592 v1, strict](../../claims/Yin_C_F0592_v1.md#strict) | Scope of (4), field event, normalization, centering and local norms. The uniform probability assertion is outside this finding. |
| [Finding](#finding) | [C592 v1, argument](../../claims/Yin_C_F0592_v1.md#argument) | Both signed cases, generic sign set, gauges, interval selection and interface to the two separate cases. |
| [Finding](#finding) | [C592 v1, assembly](../../claims/Yin_C_F0592_v1.md#assembly) | Factorization and root argument through (1) for a polynomial realization. |
| [Finding](#finding) | [C583 v1, statement](../../claims/Yin_C_F0583_v1.md#statement) | Packet implication for arbitrary fixed copy count, positive and zero thresholds, width before source count. |
| [Finding](#finding) | [C583 v1, argument](../../claims/Yin_C_F0583_v1.md#argument) | Full argument through selection of the site maps, including the conditional repetitions and rank and precision losses. |
| [Finding](#finding) | [C584 v1, statement](../../claims/Yin_C_F0584_v1.md#statement) | Both transpose signs, arbitrary active ranks and fixed marked-law gauge. |
| [Finding](#finding) | [C584 v1, argument](../../claims/Yin_C_F0584_v1.md#argument) | Full argument through validation, channel synchronization and restoration. |
| [Finding](#finding) | [C584 v1, phase](../../claims/Yin_C_F0584_v1.md#phase) | Deterministic gauge and sign of the recovered channel comparison. |
| [Finding](#finding) | [C585 v1, statement](../../claims/Yin_C_F0585_v1.md#statement) | Augmented distance bounds, linear prescriptions, degree and exceptional fractions. |
| [Finding](#finding) | [C585 v1, argument](../../claims/Yin_C_F0585_v1.md#argument) | Full proof for arbitrary columns and both scales. |
| [Finding](#finding) | [C585 v1, analytic](../../claims/Yin_C_F0585_v1.md#analytic) | Normalization, contraction, net and area bounds. |
| [Finding](#finding) | [C585 v1, cofactor](../../claims/Yin_C_F0585_v1.md#cofactor) | Changing columns and two multipliers. |
| [Finding](#finding) | [C585 v1, fractions](../../claims/Yin_C_F0585_v1.md#fractions) | Multiple distinguished positions and the order of the mark and site fractions. |
| [Finding](#finding) | [C586 v1, statement](../../claims/Yin_C_F0586_v1.md#statement) | Signed conditions, gauges, level-independent error and separate ordinary sets. |
| [Finding](#finding) | [C586 v1, test](../../claims/Yin_C_F0586_v1.md#test) | Exact common and independent observations, including the one-column version. |
| [Finding](#finding) | [C586 v1, argument](../../claims/Yin_C_F0586_v1.md#argument) | Full proof from pointwise tests through the trial and group counts. |
| [Finding](#finding) | [C586 v1, schedule](../../claims/Yin_C_F0586_v1.md#schedule) | Widths, late starts and second preparation. |
| [Finding](#finding) | [C586 v1, field](../../claims/Yin_C_F0586_v1.md#field) | Independent shifts, exact noise equations and residual estimate. |
| [Finding](#finding) | [C586 v1, sites](../../claims/Yin_C_F0586_v1.md#sites) | Source restriction for both trials and further inserted columns. |
| [Finding](#finding) | [C587 v1, statement](../../claims/Yin_C_F0587_v1.md#statement) | All projection conclusions, positive determinant result and cutoff-one comparison. |
| [Finding](#finding) | [C587 v1, argument](../../claims/Yin_C_F0587_v1.md#argument) | Full proof for both signs, including the descent and all four disk tests. |
| [Finding](#finding) | [C587 v1, choices](../../claims/Yin_C_F0587_v1.md#choices) | Common site fractions, widths and two groups of axes. |
| [Finding](#finding) | [C587 v1, trial](../../claims/Yin_C_F0587_v1.md#trial) | Triple designation and conditional exterior event. |
| [Finding](#finding) | [C587 v1, heights](../../claims/Yin_C_F0587_v1.md#heights) | Channel clearing, nonprincipal deletion and the partial pivot. |
| [Finding](#finding) | [C587 v1, derivative](../../claims/Yin_C_F0587_v1.md#derivative) | Actual forces, auxiliary tests and annulus labels. |
| [Finding](#finding) | [C587 v1, comparison](../../claims/Yin_C_F0587_v1.md#comparison) | Transfer to the original inverse, the two inclusions and the positive sign. |
| [Finding](#finding) | [C589 v1, statement](../../claims/Yin_C_F0589_v1.md#statement) | Negative determinant and projected rank-two conclusions. |
| [Finding](#finding) | [C589 v1, argument](../../claims/Yin_C_F0589_v1.md#argument) | Full proof through (22), return to the original sites and final determinant comparison. |
| [Finding](#finding) | [C589 v1, inputs](../../claims/Yin_C_F0589_v1.md#inputs) | Original and enlarged equations, support and preliminary projections. |
| [Finding](#finding) | [C589 v1, source](../../claims/Yin_C_F0589_v1.md#source) | Source subspaces, two truncations and rank restoration. |
| [Finding](#finding) | [C589 v1, distance](../../claims/Yin_C_F0589_v1.md#distance) | Common kernel, second derivative test and interpolation after direction estimates. |
| [Finding](#finding) | [C589 v1, choices](../../claims/Yin_C_F0589_v1.md#choices) | Joint choice with C587, counts and sublinear losses. |
| [Finding](#finding) | [C589 v1, selection](../../claims/Yin_C_F0589_v1.md#selection) | Trial probability, source selection, simultaneous marked events and dimension budget. |
| [Finding](#finding) | [C589 v1, area](../../claims/Yin_C_F0589_v1.md#area) | Passage from point tests to projection estimates and exterior-square transfer. |
| [Finding](#finding) | [C589 v1, comparison](../../claims/Yin_C_F0589_v1.md#comparison) | One remaining logarithm, parity ratio and all-sheet centering. |
| [Finding](#finding) | [C385 v17, statement](../../claims/Yin_C_F0385_v17.md#statement) | Finite free logarithm without shrinkage and the auxiliary GUE limit at a fixed regular level. |
| [Finding](#finding) | [C393 v1, paths](../../claims/Yin_C_F0393_v1.md#paths) | Fractional singular powers for the zero-diagonal inputs. |
| [Finding](#finding) | [C394 v1, proof](../../claims/Yin_C_F0394_v1.md#proof) | Bounded specialization of the weighted Schur identity. |
| [Finding](#finding) | [C394 v1, planar](../../claims/Yin_C_F0394_v1.md#planar) | Direct sum of word chains for matrix coefficients. |
| [Finding](#finding) | [C397 v1, weak](../../claims/Yin_C_F0397_v1.md#weak) | Weak singular laws and row concentration, including the principal restrictions after scaling. |
| [Finding](#finding) | [C398 v1, proof](../../claims/Yin_C_F0398_v1.md#proof) | Independent scalar small-disk estimate (6). |
| [Finding](#finding) | [C398 v1, spread](../../claims/Yin_C_F0398_v1.md#spread) | Clipped norm estimate by splitting the two triangles. |
| [Finding](#finding) | [C399 v1, proof](../../claims/Yin_C_F0399_v1.md#proof) | Uniform leakage and high singular count. |
| [Finding](#finding) | [C399 v1, cross](../../claims/Yin_C_F0399_v1.md#cross) | Fixed-dimensional real Gaussian comparison for independent fresh rows. |
| [Finding](#finding) | [C409 v2, signs](../../claims/Yin_C_F0409_v2.md#signs) | Strict polynomial sign count, including growing degree and fixed parameter dimension. |
| [Finding](#finding) | [C409 v2, filter](../../claims/Yin_C_F0409_v2.md#filter) | Dense representatives for the rational filters. |
| [Finding](#finding) | [C414 v1, rectangle](../../claims/Yin_C_F0414_v1.md#rectangle) | Wide stack and trace test for a discarded fraction. |
| [Finding](#finding) | [C414 v1, directions](../../claims/Yin_C_F0414_v1.md#directions) | Tilted difference mass, medians and the conjugation convention. |
| [Finding](#finding) | [C414 v2, pivot](../../claims/Yin_C_F0414_v2.md#pivot) | Disjoint pivot, rank correction and clipping. |
| [Finding](#finding) | [C417 v2, flat](../../claims/Yin_C_F0417_v2.md#flat) | Repeated channels with arbitrary drift and extra old projections. |
| [Finding](#finding) | [C418 v6, statement](../../claims/Yin_C_F0418_v6.md#statement) | Input and trace conventions for the polynomial realization only. |
| [Finding](#finding) | [C418 v6, generic](../../claims/Yin_C_F0418_v6.md#generic) | Nonshrunk generic flag and its free determinant identity. |
| [Finding](#finding) | [C419 v1, exterior](../../claims/Yin_C_F0419_v1.md#exterior) | Both exterior ranges with extra translations on earlier sites. |
| [Finding](#finding) | [C421 v3, connectivity](../../claims/Yin_C_F0421_v3.md#connectivity) | Comparison through the noise-column basis and drift-only edges. |
| [Finding](#finding) | [C422 v1, chart](../../claims/Yin_C_F0422_v1.md#chart) | Graph pivot normalization and replacement bounds used in the parity test. |
| [Finding](#finding) | [C422 v2, statement](../../claims/Yin_C_F0422_v2.md#statement) | Ratio with both parities for an ordinary block plus a rank correction. |
| [Finding](#finding) | [C422 v2, chart](../../claims/Yin_C_F0422_v2.md#chart) | Two normalized pivot frames. |
| [Finding](#finding) | [C422 v2, cancellation](../../claims/Yin_C_F0422_v2.md#cancellation) | Frame sign and distance bound at odd horizontal dimension. |
| [Finding](#finding) | [C423 v1, curve](../../claims/Yin_C_F0423_v1.md#curve) | Specialization and finite exclusions for nonzero field elements. |
| [Finding](#finding) | [C423 v1, basis](../../claims/Yin_C_F0423_v1.md#basis) | Common coefficient normalization and propagation through the sheets. |
| [Finding](#finding) | [C423 v1, flag](../../claims/Yin_C_F0423_v1.md#flag) | Word basis and density input for specialization. |
| [Finding](#finding) | [C424 v1, statement](../../claims/Yin_C_F0424_v1.md#statement) | Strict expansion and transpose conventions. |
| [Finding](#finding) | [C424 v1, pairs](../../claims/Yin_C_F0424_v1.md#pairs) | Both noise margins and uniqueness of a channel pair. |
| [Finding](#finding) | [C424 v1, amplification](../../claims/Yin_C_F0424_v1.md#amplification) | Expansion on spaces of channel columns. |
| [Finding](#finding) | [C424 v1, flag](../../claims/Yin_C_F0424_v1.md#flag) | Two-sided decomposition from one invertible evaluation. |
| [Finding](#finding) | [C425 v1, statement](../../claims/Yin_C_F0425_v1.md#statement) | Positivity of both minor maxima at invertible full matrices including a singular principal block. |
| [Finding](#finding) | [C428 v1, rows](../../claims/Yin_C_F0428_v1.md#rows) | Small coefficient-space rectangle count in recovery. |
| [Finding](#finding) | [C441 v1, statement](../../claims/Yin_C_F0441_v1.md#statement) | Single marked color, increment sizes, cut and degree requirements. |
| [Finding](#finding) | [C441 v1, sampling](../../claims/Yin_C_F0441_v1.md#sampling) | Candidate mixture and independent mark law. |
| [Finding](#finding) | [C442 v1, proof](../../claims/Yin_C_F0442_v1.md#proof) | Ordered injection and partition after fixing the tail. |
| [Finding](#finding) | [C442 v1, box](../../claims/Yin_C_F0442_v1.md#box) | Common exterior mass and collision cost. |
| [Finding](#finding) | [C471 v1, statement](../../claims/Yin_C_F0471_v1.md#statement) | Deterministic equality labels as a permitted relation. |
| [Finding](#finding) | [C491 v1, marks](../../claims/Yin_C_F0491_v1.md#marks) | Labeled polynomial count when the total direction dimension is small relative to the marked count. |
| [Finding](#finding) | [C492 v1, statement](../../claims/Yin_C_F0492_v1.md#statement) | Arbitrary polynomial coefficients, annulus transfer and lower sampling. |
| [Finding](#finding) | [C492 v1, deficit](../../claims/Yin_C_F0492_v1.md#deficit) | Subdisk deficit and successive submean contractions. |
| [Finding](#finding) | [C493 v1, statement](../../claims/Yin_C_F0493_v1.md#statement) | Fixed finite maps for partial trace observation, including the weighted gain. |
| [Finding](#finding) | [C494 v1, statement](../../claims/Yin_C_F0494_v1.md#statement) | Exceptional rows and simultaneous two-type recovery prior to adding the omitted variables. |
| [Finding](#finding) | [C495 v1, statement](../../claims/Yin_C_F0495_v1.md#statement) | Original correction ranges, common coordinate set and inflation of the observation dimension. |
| [Finding](#finding) | [C495 v1, iteration](../../claims/Yin_C_F0495_v1.md#iteration) | Fixed coordinate axes before any choice of leaves or observation spaces. |
| [Finding](#finding) | [C497 v1, fiber](../../claims/Yin_C_F0497_v1.md#fiber) | Conditional law of packet replacements. |
| [Finding](#finding) | [C497 v1, cell](../../claims/Yin_C_F0497_v1.md#cell) | Bound on fixed positions and joint atom estimates. |
| [Finding](#finding) | [C497 v1, base](../../claims/Yin_C_F0497_v1.md#base) | Simultaneous base in the presence of scores and labels. |
| [Finding](#finding) | [C497 v1, pool](../../claims/Yin_C_F0497_v1.md#pool) | Second moment for one pool shared by all groups. |
| [Finding](#finding) | [C498 v1, words](../../claims/Yin_C_F0498_v1.md#words) | Count uniform in unbounded witness coefficients, weak fraction before dimensions. |
| [Finding](#finding) | [C499 v1, statement](../../claims/Yin_C_F0499_v1.md#statement) | Sampling with one direction or a stage-fixed list of directions, simultaneous in the exponent. |
| [Finding](#finding) | [C500 v1, oscillation](../../claims/Yin_C_F0500_v1.md#oscillation) | Averaged upper log oscillation for normed targets and its grid consequence. |
| [Finding](#finding) | [C502 v1, statement](../../claims/Yin_C_F0502_v1.md#statement) | Ordinary sites, correction hypotheses and tail after the logarithmic cutoff. |
| [Finding](#finding) | [C502 v1, ordinary](../../claims/Yin_C_F0502_v1.md#ordinary) | Exterior ranges, timing of the initial interval and omission tests. |
| [Finding](#finding) | [C502 v1, spread](../../claims/Yin_C_F0502_v1.md#spread) | Force representation and erasure recurrence for arbitrary solution lists. |
| [Finding](#finding) | [C504 v1, heights](../../claims/Yin_C_F0504_v1.md#heights) | Polynomial bordered determinant with different row and column lists. |
| [Finding](#finding) | [C506 v1, statement](../../claims/Yin_C_F0506_v1.md#statement) | Simultaneous algebraic norm bounds over all sheets and disks. |
| [Finding](#finding) | [C506 v1, inverse](../../claims/Yin_C_F0506_v1.md#inverse) | Complementary-minor signs and centered logarithms of exterior norms. |
| [Finding](#finding) | [C506 v1, limit](../../claims/Yin_C_F0506_v1.md#limit) | Upgrade of convergence in measure with centered exponential bounds. |
| [Finding](#finding) | [C508 v1, statement](../../claims/Yin_C_F0508_v1.md#statement) | Arbitrary enlargement and centered bounds for the projected exterior logarithms. |
| [Finding](#finding) | [C508 v1, algebraic](../../claims/Yin_C_F0508_v1.md#algebraic) | Exterior degrees and the common scalar for prescribed minors. |
| [Finding](#finding) | [C509 v1, statement](../../claims/Yin_C_F0509_v1.md#statement) | Strict comparison on field-invertible sizes and exterior-space conventions. |
| [Finding](#finding) | [C509 v1, ordinary](../../claims/Yin_C_F0509_v1.md#ordinary) | Deterministic principal change with the ordinary ranges frozen. |
| [Finding](#finding) | [C509 v1, ordinary-limit](../../claims/Yin_C_F0509_v1.md#ordinary-limit) | Weak singular limit and removal of the regularization above the logarithmic cutoff. |
| [Finding](#finding) | [C509 v1, norm](../../claims/Yin_C_F0509_v1.md#norm) | Local norm upgrade with the prescribed minor term. |
| [Finding](#finding) | [C517 v1, proof](../../claims/Yin_C_F0517_v1.md#proof) | Distributional root identity and cutoff argument only. |
| [Finding](#finding) | [C522 v1, statement](../../claims/Yin_C_F0522_v1.md#statement) | Marked hypothesis, disk enlargement, recovered leaves, errors and dimensions. |
| [Finding](#finding) | [C522 v1, count](../../claims/Yin_C_F0522_v1.md#count) | Incidence bound and missing-coordinate count. |
| [Finding](#finding) | [C522 v1, bases](../../claims/Yin_C_F0522_v1.md#bases) | Inverse bound and direction count from the sampled list. |
| [Finding](#finding) | [C522 v1, fixed](../../claims/Yin_C_F0522_v1.md#fixed) | Ordered basis tuples and fixed prediction spaces. |
| [Finding](#finding) | [C523 v1, statement](../../claims/Yin_C_F0523_v1.md#statement) | Original force and scalar recovery estimates for both orientations. |
| [Finding](#finding) | [C523 v1, selection](../../claims/Yin_C_F0523_v1.md#selection) | Ordered alternatives on the product, with equal labels and weakly improving scores. |
| [Finding](#finding) | [C523 v1, packets](../../claims/Yin_C_F0523_v1.md#packets) | Degree and packet counts before using all free positions. |
| [Finding](#finding) | [C524 v1, heights](../../claims/Yin_C_F0524_v1.md#heights) | Coarse grid exponents, area losses and consecutive exterior ratios. |
| [Finding](#finding) | [C526 v1, strict](../../claims/Yin_C_F0526_v1.md#strict) | Equal shifts under fixed channel changes. |
| [Finding](#finding) | [C539 v1, statement](../../claims/Yin_C_F0539_v1.md#statement) | Fixed-width homogeneous tests and original correction ranges. |
| [Finding](#finding) | [C539 v1, volume](../../claims/Yin_C_F0539_v1.md#volume) | Gaussian tube inequality for the polynomial images. |
| [Finding](#finding) | [C539 v1, gaussian](../../claims/Yin_C_F0539_v1.md#gaussian) | Arbitrary real covariance with complex lower margin. |
| [Finding](#finding) | [C539 v1, whitening](../../claims/Yin_C_F0539_v1.md#whitening) | Gram swap and cap after erasure. |
| [Finding](#finding) | [C539 v1, cross](../../claims/Yin_C_F0539_v1.md#cross) | Uniform fixed sublevel on the capped blocks and polynomial displacement. |
| [Finding](#finding) | [C540 v1, statement](../../claims/Yin_C_F0540_v1.md#statement) | Cutoff at the least active rank with the prescribed inclusions. |
| [Finding](#finding) | [C540 v1, ordinary](../../claims/Yin_C_F0540_v1.md#ordinary) | Estimates for the two singular bases from the next index. |
| [Finding](#finding) | [C540 v1, stars](../../claims/Yin_C_F0540_v1.md#stars) | Reflected term and the bounded block modification. |
| [Finding](#finding) | [C540 v1, projection](../../claims/Yin_C_F0540_v1.md#projection) | Descending bound and transfer to the true inverse. |
| [Finding](#finding) | [C544 v1, statement](../../claims/Yin_C_F0544_v1.md#statement) | Numerical ratio at p equal to one, skew norm and directional determinants. |
| [Finding](#finding) | [C544 v1, argument](../../claims/Yin_C_F0544_v1.md#argument) | Odd horizontal component and parity comparison at an invertible principal block. |
| [Finding](#finding) | [C544 v1, compression](../../claims/Yin_C_F0544_v1.md#compression) | Order-one case and continuity through singular principal blocks. |
| [Finding](#finding) | [C545 v1, centers](../../claims/Yin_C_F0545_v1.md#centers) | Independent switching and thinning with both candidates tested. |
| [Finding](#finding) | [C545 v1, sites](../../claims/Yin_C_F0545_v1.md#sites) | Exposure and additional independent output translations. |
| [Finding](#finding) | [C545 v1, visibility](../../claims/Yin_C_F0545_v1.md#visibility) | Enlarged polynomial tests and the erasure allowance for sources. |
| [Finding](#finding) | [C546 v1, argument](../../claims/Yin_C_F0546_v1.md#argument) | Level-independent preliminary projections in the grid convention. |
| [Finding](#finding) | [C546 v1, pivots](../../claims/Yin_C_F0546_v1.md#pivots) | Weighted columns and the deleted inverse. |
| [Finding](#finding) | [C546 v1, second](../../claims/Yin_C_F0546_v1.md#second) | Pivot transfer identity (21) only. |
| [Finding](#finding) | [C546 v1, finish](../../claims/Yin_C_F0546_v1.md#finish) | Area summation and deterministic approximation of both exterior powers. |
| [Finding](#finding) | [C547 v1, exterior](../../claims/Yin_C_F0547_v1.md#exterior) | Multiple copies and simultaneous support estimates. |
| [Finding](#finding) | [C552 v1, argument](../../claims/Yin_C_F0552_v1.md#argument) | Regular common zero locus, uniform affine images and exponential rates. |
| [Finding](#finding) | [C552 v1, rows](../../claims/Yin_C_F0552_v1.md#rows) | Maximum-volume correction and independent differentials. |
| [Finding](#finding) | [C552 v1, cross](../../claims/Yin_C_F0552_v1.md#cross) | Cross-row conditioning, translations and dimension count. |
| [Finding](#finding) | [C553 v1, argument](../../claims/Yin_C_F0553_v1.md#argument) | Copied-column estimates on large subrectangles. |
| [Finding](#finding) | [C553 v1, quadratic](../../claims/Yin_C_F0553_v1.md#quadratic) | Capped probes and shifted Gaussian determinants. |
| [Finding](#finding) | [C554 v1, argument](../../claims/Yin_C_F0554_v1.md#argument) | Single-color tilted direction data and gauge. |
| [Finding](#finding) | [C554 v1, validation](../../claims/Yin_C_F0554_v1.md#validation) | Relative discrepancy from coordinate medians. |
| [Finding](#finding) | [C554 v1, gauge](../../claims/Yin_C_F0554_v1.md#gauge) | Quantile and median correction. |
| [Finding](#finding) | [C557 v1, argument](../../claims/Yin_C_F0557_v1.md#argument) | Deterministic intervals in arbitrary couplings. |
| [Finding](#finding) | [C558 v1, argument](../../claims/Yin_C_F0558_v1.md#argument) | Rank and probability conventions, Borel witnesses and fixed complementary restrictions. |
| [Finding](#finding) | [C558 v1, rectangle](../../claims/Yin_C_F0558_v1.md#rectangle) | Row truncation, variance and successive volume. |
| [Finding](#finding) | [C558 v1, cuts](../../claims/Yin_C_F0558_v1.md#cuts) | Independent masking of disjoint ends. |
| [Finding](#finding) | [C559 v1, argument](../../claims/Yin_C_F0559_v1.md#argument) | Independent matching of the coefficient matrices with arbitrary constant shifts. |
| [Finding](#finding) | [C559 v1, shifts](../../claims/Yin_C_F0559_v1.md#shifts) | Real shifts, median estimates and the independent part of the output space. |
| [Finding](#finding) | [C559 v1, system](../../claims/Yin_C_F0559_v1.md#system) | Bounded-degree subsystem method, with trace normalization checked separately in C586. |
| [Finding](#finding) | [C559 v1, area](../../claims/Yin_C_F0559_v1.md#area) | Evaluation twice and subtraction of the repeated drift. |
| [Finding](#finding) | [C560 v1, statement](../../claims/Yin_C_F0560_v1.md#statement) | Rank-one comparison at its interface only. |
| [Finding](#finding) | [C560 v1, argument](../../claims/Yin_C_F0560_v1.md#argument) | Second-moment gauge calculation. |
| [Finding](#finding) | [C560 v1, schedule](../../claims/Yin_C_F0560_v1.md#schedule) | Passage from pointwise tests to deterministic stages. |
| [Finding](#finding) | [C560 v1, minors](../../claims/Yin_C_F0560_v1.md#minors) | Variable channel change and common denominator for the two signed families. |
| [Finding](#finding) | [C561 v1, statement](../../claims/Yin_C_F0561_v1.md#statement) | Definition of separation from both transpose types. |
| [Finding](#finding) | [C563 v1, border](../../claims/Yin_C_F0563_v1.md#border) | Border expansion adapted to unequal target lists. |
| [Finding](#finding) | [C563 v1, frames](../../claims/Yin_C_F0563_v1.md#frames) | Separate padded solution lists and formal changes of coordinates. |
| [Finding](#finding) | [C563 v1, elimination](../../claims/Yin_C_F0563_v1.md#elimination) | Maximum minor of the nonempty column table. |
| [Finding](#finding) | [C566 v1, choices](../../claims/Yin_C_F0566_v1.md#choices) | Candidate menus for separate forward and reversed increments. |
| [Finding](#finding) | [C570 v1, statement](../../claims/Yin_C_F0570_v1.md#statement) | Boolean derivative, common excluded forms and bounded further coordinate deletions. |
| [Finding](#finding) | [C570 v1, argument](../../claims/Yin_C_F0570_v1.md#argument) | Simultaneous low-rank contraction interpolation and induction in weighted degree. |
| [Finding](#finding) | [C570 v1, response](../../claims/Yin_C_F0570_v1.md#response) | Two resolvent orders with the changed factor on the alternative. |
| [Finding](#finding) | [C571 v1, statement](../../claims/Yin_C_F0571_v1.md#statement) | Separated determinant comparison at its interface only. |
| [Finding](#finding) | [C571 v1, argument](../../claims/Yin_C_F0571_v1.md#argument) | Bounded invertible marked block in the initial projection. |
| [Finding](#finding) | [C571 v1, disk](../../claims/Yin_C_F0571_v1.md#disk) | Qualified points and Borel disk requirements. |
| [Finding](#finding) | [C572 v1, cube](../../claims/Yin_C_F0572_v1.md#cube) | Conditional product and disjoint primary changes. |
| [Finding](#finding) | [C572 v1, tests](../../claims/Yin_C_F0572_v1.md#tests) | Two successive site observations and singular lower bounds for the inserted columns. |
| [Finding](#finding) | [C572 v1, elimination](../../claims/Yin_C_F0572_v1.md#elimination) | Box grouping retaining many common bad lists. |
| [Finding](#finding) | [C572 v1, heights](../../claims/Yin_C_F0572_v1.md#heights) | All intermediate exterior heights and successive grouping of axes. |
| [Finding](#finding) | [C574 v1, change](../../claims/Yin_C_F0574_v1.md#change) | Rectangular response dimensions and number of linear restrictions only. |
| [Finding](#finding) | [C576 v1, argument](../../claims/Yin_C_F0576_v1.md#argument) | Exact common prescription using a maximal difference minor. |
| [Finding](#finding) | [C576 v1, volume](../../claims/Yin_C_F0576_v1.md#volume) | Differentiating the augmented volume relative to its own maximum. |
| [Finding](#finding) | [C576 v1, change](../../claims/Yin_C_F0576_v1.md#change) | Four terms of the response identity before using any sign on the change. |
| [Finding](#finding) | [C576 v1, columns](../../claims/Yin_C_F0576_v1.md#columns) | Rank-one trace gradient and two separate active coordinates. |
| [Finding](#finding) | [C579 v1, different](../../claims/Yin_C_F0579_v1.md#different) | Full nonprincipal deletion using two independent sets of formal rows. |
| [Finding](#finding) | [C579 v1, trial](../../claims/Yin_C_F0579_v1.md#trial) | Three fixed stars, disjoint changing leaves and subsequent exterior product. |
| [Finding](#finding) | [C580 v1, statement](../../claims/Yin_C_F0580_v1.md#statement) | Regularized common-value estimate for the positive lists. |
| [Finding](#finding) | [C580 v1, argument](../../claims/Yin_C_F0580_v1.md#argument) | Division of the augmented joint volume and perturbation back to the original lists. |
| [Finding](#finding) | [C582 v1, disk](../../claims/Yin_C_F0582_v1.md#disk) | Coarse heights for the skew part and ordinary projections. |
| [Finding](#finding) | [C582 v1, primary](../../claims/Yin_C_F0582_v1.md#primary) | Three-site setup and rectangular dimensions. |
| [Finding](#finding) | [C582 v1, fine](../../claims/Yin_C_F0582_v1.md#fine) | Weighted annulus overlap and comparison labels only. |
| [Finding](#finding) | [C582 v1, area](../../claims/Yin_C_F0582_v1.md#area) | Projection of the residual tail in the descending argument. |
