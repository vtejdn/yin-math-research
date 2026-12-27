---
author: Yin
---

# Testing the signed transpose error on the whole affine pencil

<a id="statement"></a>
## A block diagonal correction chosen on the sample

For [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) use [the affine realization and independent Hermitian triangular arrays](Yin_C_F0698_v1.md#statement) with (L-off), (D-trunc), centered strict upper entries of second absolute moment \(1/n\) and injective \(Q(s)\).
Write
\[
  M_z=M_{0,z}+\sum_{j=1}^g M_j x_j
      =\begin{pmatrix}D_{\rm out}-z&C\\ B&Q\end{pmatrix},
         \qquad p=m+q,
\]
with orders \(m,q\) for the diagonal blocks.
Omit unused letters, so \(M_j\ne0\) for every \(j\).
After a common deterministic diagonal unitary conjugation on the sites at each size, write \(W_j\) for the resulting letters.
Put
\[
    \Delta_\sigma=\sum_j M_j\otimes
              (W_j^{\mathsf T}-\sigma_j W_j),
                      \qquad \sigma\in\{1,-1\}^g .
\]
For a fixed positive integer \(h\) assume
\[
 \frac1n\min_{\sigma,H}
       \operatorname{rank}
          \left(\Delta_\sigma-\sum_{i=1}^n H_i\otimes e_i e_i^{\mathsf T}\right)
              \longrightarrow0\quad\text{in probability},
 \qquad H_i\in M_p(\mathbb C),\quad \#\{H_i\}\le h .                    \tag{1}
\]
The signs, matrices and assignment to sites in this minimum may use the whole sample.

Then the full conclusions of [the finite-label comparison](Yin_C_F0703_v2.md#statement) hold.
In every coupling over sizes the empirical probabilities of
\(R_n=D_{\rm out}(W)-C(W)Q(W)^\dagger B(W)\), with algebraic multiplicities and masses \(1/(mn)\), converge weakly in probability to the Brown probability of \(D_{\rm out}(s)-C(s)Q(s)^{-1}B(s)\) with normalized output trace and the affiliated inverse.
The mean probabilities converge weakly.
After subtracting the respective unit disk means, the potentials converge in probability in local \(L^v\) for every \(1\le v<\infty\), with convergence to zero of every positive finite moment of the error norm on each disk.
This includes the sizes of singular \(Q(W)\).

There is an [equivalent test with real scalar combinations](#coordinates) for the same \(h\).
If each individual letter passes the finite diagonal test with at most \(k\) values, (1) holds with \(h=k^g\), by summing the rank bounds and taking the joint labels.
The [three-letter example](#example) satisfies (1) for \(h=2\) but fails the individual test for every fixed \(k\) and every sequence of the allowed conjugations.
It also fails (1) for \(h=1\) even allowing those conjugations.

<a id="argument"></a>
<a id="coordinates"></a>
## Separate the two signs before taking coordinates

The condition of attaining a prescribed rank threshold is measurable by [real quantifier elimination](Yin_C_F0583_v1.md#convention) on the finitely many assignments.
At fixed signs, changing one group of entries with the same upper row index across the letters, including the diagonal, changes the rank minimum by at most \(2p\).
Indeed the change is supported on one block row and column in site order.
By [row concentration](Yin_C_F0697_v1.md#shift) all the normalized minima differ from their expectations by \(o(1)\) in probability simultaneously over signs.
The minimum of those expectations must therefore tend to zero in (1).
Choose deterministic signs attaining this last minimum and take subsequences on which they are fixed.

For each sign \(\varepsilon\) separately choose a real basis among the \(M_j\) with \(\sigma_j=\varepsilon\), indexed by a set \(I_\varepsilon\) of those letters.
Write
\[
   M_j=\sum_{a\in I_\varepsilon} r_{aj} M_a,\qquad
   d_a^2=\sum_{j:\sigma_j=\varepsilon} r_{aj}^2,\qquad
   L_a=d_a^{-1}\sum_{j:\sigma_j=\varepsilon}r_{aj}W_j,
       \qquad d_a>0 .
\]
Use empty lists for empty sign classes.
In particular \(r_{ab}=\delta_{ab}\) for basis indices of the same sign.
Then
\[
        \Delta_\sigma=\sum_{\varepsilon,a\in I_\varepsilon}
                    d_a M_a\otimes Z_a,\qquad
             Z_a=L_a^{\mathsf T}-\varepsilon L_a .
\]
For positive sign \(Z_a\) is purely imaginary and skew symmetric.
For negative sign it is real symmetric.

For these signs the rank condition is equivalent to
\[
   \frac1n\min_{u}
      \max_{a\in I_+\cup I_-}
           \operatorname{rank}\big(Z_a-\operatorname{diag}_i u_{ia}\big)
               \longrightarrow0\quad\text{in probability},            \tag{2}
\]
where the vectors \(u_i\) have real entries, zero at positive sign, and at most \(h\) distinct joint values.
Take the empty maximum to be zero.
Indeed if the block residual in (1) has rank \(r\), each scalar site matrix obtained by taking a fixed channel entry has rank at most \(r\).
Extract its symmetric and skew parts under ordinary **site** transpose, of ranks at most \(2r\).
This separates the two groups even if some of their coefficient matrices coincide.
For the skew part first multiply by \(-{\rm i}\).
In each part we have real coordinates on the basis matrices in the uncorrected tensor sum.
Apply the real coordinate functionals on \(M_p(\mathbb C)\), extended from the corresponding span, to obtain (2) after undoing the scalar normalizations.
Each application is a fixed sum of channel entries and their complex conjugates, of rank at most \(C(p)r\).
The skew part has zero correction, and the symmetric part uses only the corresponding \(H_i\) at each site.
Consequently the joint value count does not increase.
Conversely take \(H_i=\sum_{a\in I_-}d_a u_{ia} M_a\) and sum the tensor rank bounds.
These estimates apply to each sample and also prove the equivalence on minimizing over signs.

<a id="conditioning"></a>
## Which tests use independence of the letters

Every \(L_a\) separately is a Hermitian triangular array with independent upper entries, centered strict upper entries with variance \(1/n\), and the same two truncation hypotheses.
Indeed the real coefficients have squared sum one, and on \(|L_{a,il}|>\eta\) the largest contributing \(|W_{j,il}|\) is greater than \(\eta/g\) and its square times \(g^2\) dominates \(|L_{a,il}|^2\).
The truncated diagonal square is bounded by \(g^2\sum_j\min(1,|W_{j,ii}|^2)\).
The different \(L_a\) may be dependent.
Use the [finite diagonal criterion](Yin_C_F0701_v1.md#statement) separately for each \(L_a\) with the prescribed sign, multiplying its defect by \(\varepsilon\) to obtain \(Z_a\).
All uses of this criterion are single-letter uses.
Take the union of the deterministic omitted sets \(T_*\) and the joint partition from the individual diagonal choices.
The latter has at most \(h^{|I_-|}\) classes since no choice is needed at positive sign.

For any strict upper position choose a median \(m_{a,il}\) of \(Z_{a,il}\) on its line.
Off \(T_*\) the sum of all the mismatch probabilities over positions and \(a\) is \(o(n)\).
For every original letter \(j\) choose a coordinate \(a\) with \(r_{aj}\ne0\).
The variable \(Z_{a,il}\) is the sum of a nonzero real multiple of the letter difference \(W_{j,li}-\sigma_j W_{j,il}\) and a variable independent of that difference.
By conditioning on the second summand, the largest atom of the letter difference has mass at least \(\Pr\{Z_{a,il}=m_{a,il}\}\), with supremum zero for an atomless law.
If that probability exceeds \(1/2\), every median of the letter difference is at its largest atom.
Otherwise twice the mismatch probability already bounds one.
Thus for any median \(m^0_{j,il}\) of the letter difference
\[
    \sum_j\sum_{i<l,\ i,l\notin T_*}
       \Pr\{W_{j,li}-\sigma_j W_{j,il}\ne m^0_{j,il}\}=o(n).            \tag{3}
\]
In particular the actual two products of changes will still be taken using the original independent letters.

Use the [conditional subsequence reduction](Yin_C_F0701_v1.md#reduction) jointly by fixing the original diagonal data.
These determine the diagonal data of every \(L_a\) and leave all the strict upper laws unchanged.
There are finitely many sign lists and coordinates, so the individual diagonal conclusions hold on one event for the sequences on which the signs were fixed.
On any further subsequence take convergent joint proportions and omit the classes of zero limiting proportion, reassigning them to a retained class at rank cost \(o(n)\).
Denote the remaining class projections by \(\Pi_s\).
Use the scalar shifts \(v_{sa}\) of the individual reductions, zero on \(I_+\), with maximum modulus tending to zero.
Indeed the individual classes containing a retained joint class have positive lower proportions.
Define shifts of the **original** letters by
\[
 t_{sa}=d_a v_{sa}\quad(a\in I_-),\qquad
 t_{sj}=0\quad(j\notin I_-),\qquad
 V_j=W_j-\sum_s t_{sj}\Pi_s .
\]
Then \(\widetilde L_a=d_a^{-1}\sum_{j:\sigma_j=\sigma_a}r_{aj} V_j=L_a-\sum_s v_{sa}\Pi_s\).
This uses the identity submatrix on the basis indices.
Put
\[
       F_a=\widetilde L_a^{\mathsf T}-\sigma_a\widetilde L_a,\qquad
       D_j^0=V_j^{\mathsf T}-\sigma_j V_j .
\]
Off \(T_*\) each \(F_a\) differs from its deterministic corrected median matrix \(C_a^{\rm med}\) of rank \(o(n)\) only on \(P_*\times P_*\).
Take \(P_*\) to be the union of endpoints of all failures of the median tests on the combinations and on the original letters off \(T_*\).
It has size \(o(n)\) almost surely with the [sublinear schedules](Yin_C_F0697_v1.md#median) by taking the finite union of the individual estimates.
The endpoint and corrected median assertions are for the conditional experiment.
Only the matrices of the combinations must have low rank.

For each cut of the [two products of marks](Yin_C_F0703_v2.md#sites) discard an eligible position of the changing letter if either candidate fails its own median test in (3).
The estimate on discarded positions is unchanged, and the retained differences have precisely the required sign.
After exposing the other letters and the remaining records as in that proof we can compute **all** of \(P_*\) before the surviving marks.
Indeed where either value can still occur, the original letter difference has the same value in the two states, so all \(Z_{a,il}\) also have the same values.
The initial-interval endpoint test uses only edges meeting that interval.
There is no conditioning of the remaining product law on any rank or inverse test.

<a id="aggregate"></a>
## The original forces and the matrix on the common complement

We check the changes to the proof of the finite-label comparison.
Its argument uses rank control of the signed errors in the whole equations, an exact sign on each retained edge difference and symmetry of the final center.
The individual defects \(D_j^0\) can have large rank.

For \(\varepsilon=1,-1\) and the raw pencil we have the exact identities
\[
       \sum_{j:\sigma_j=\varepsilon} M_j\otimes D_j^0
                 =\sum_{a\in I_\varepsilon}d_a M_a\otimes F_a .        \tag{4}
\]
They hold also with \(M_j,M_a\) replaced by the corresponding coefficients of the full three-group pencil.
Indeed the extra copies use the adjoints of the denominator coefficients, themselves obtained by taking the lower square of \(M_j\) and then taking its adjoint.
The real combinations commute with both operations, and the other couplings of the three groups are constant.
Any fixed equivalences of this system on a level sheet also preserve the real linear relations.
Thus (4) holds for the fixed physical \(A_j,A_a\), and also with their channel transposes.

In the [physical equations](Yin_C_F0707_v1.md#observations) the error on the second orientation is the sum with \(A_j^{\mathsf T}\otimes D_j^0\), up to moving it to the opposite side.
By (4) this sum has rank \(o(n)\), uniformly on the regular sets.
On the ordinary square its site ranges lie in the sum of the restricted \(C_a^{\rm med}\) ranges and the axes on \(P_*\), for every level, with no bound needed on the solution columns.
Use those ranges and their conjugates in the [original observation setup](Yin_C_F0703_v2.md#directions).
Keep both omitted ranges for each original letter.
The nullity comparison for the entire unbordered system follows by the same rank bound.
The projected probes, the class-dependent forces and their output selectors have exactly the formulas of that setup, with \(t_{sj}\) as above.
The actual \(V_j\) are independent under the conditional laws and satisfy the two truncation assumptions, by the vanishing shifts.
The ordinary preparations and observations therefore use the original number of independent letters, with no requirement of independence on the combinations.

Use the [prescribed responses](Yin_C_F0703_v2.md#primary) with the original \(A_j\).
An edge variation changes exactly one actual letter and its reflection, with the ratio fixed by (3) on the retained records.
It leaves every \(F_a\) unchanged.
The full error term on old columns is in the translations by (4), the nullity schedule is the one just checked and the fresh rectangle uses independent entries of the original letters.
The conditioning and count of old records are unchanged since the new median events at each edge are functions of the records of that edge and its finitely many other letters.
This gives the same [two observations on a disk](Yin_C_F0703_v2.md#disk), with their bounds on degree, area and menu size.
No new channel changes depend on the probe groups or marks.
The [coefficient estimates and the derivative bound (5)](Yin_C_F0703_v2.md#derivative) use the identical contraction of the two physical orientations.
The [stack estimate](Yin_C_F0705_v1.md#statement) uses the original letters and their adjoint equations and needs no signed equality.

Take the same [final site exclusion](Yin_C_F0703_v2.md#limit) using the combination ranges in place of the individual median ranges.
It is invariant under the class projections and conjugation.
For the resulting real isometry \(U\) we have \(U^{\mathsf T}F_a U=0\) for each \(a\).
In particular both sides of (4) vanish after the common site compression.
It remains to justify the [determinant calculation (8)](Yin_C_F0707_v1.md#determinant), which there assumed individual signs on this compression.

Write \(V_j^0=U^{\mathsf T}V_j U\).
In the center formula alone one can replace \(V_j^0\) by
\[
           V_j'=\tfrac12\big(V_j^0+\sigma_j(V_j^0)^{\mathsf T}\big).
\]
In fact the difference \(V_j'-V_j^0=\tfrac12\sigma_j U^{\mathsf T}D_j^0 U\) gives zero in the sum against \(N_j=\operatorname{diag}(A_j,\sigma_j A_j^{\mathsf T})\), separately for each sign, by (4).
The same is true after multiplying on the two sides by any prescribed class projections and the corresponding class changes and restricting the channels, since these operations are common within the sum.
This verifies the plus formula and the full flip for the two orientations in (8) because \((V_j')^{\mathsf T}=\sigma_j V_j'\).
The unchanged formula with \(V_j^0\) supplies all coefficient and upper block tail bounds.
The active diagonal copies are still those on the original letters.
The class products, both coefficient ball comparisons and all the complementary minor and degree arguments there are unchanged.
In particular no entry on an exceptional axis in the actual completion was replaced.
The rest of the final site comparison, including the two rank reductions and the return from the conditional subsequences, now proves the claimed limits.

<a id="example"></a>
## Three letters that cannot pass the individual tests in any diagonal basis

Let \(x_1,x_2,x_3\) have independent fair strict upper entries \(\pm{\rm i}/\sqrt n\) with Hermitian reflection.
At site \(i\) use the deterministic diagonal entries
\[
           b_i,\qquad b_i+u_i,\qquad -b_i,\qquad
           b_i=i/n^3,\quad u_i=(-1)^i e^{-n^2}.
\]
The two truncation conditions and normalizations hold.
Take the fixed affine realization
\[
   Q=x_1+x_3,\quad Y=x_2+x_3,\quad
   D_{\rm out}=({\rm i} Y I_r+J_r)\oplus(-{\rm i} Y I_r+J_r),\qquad
   C=e_{2r},\qquad B=e_{2r}^{\mathsf T}
\]
with \(r\ge2\) and \(J_r\) the upper nilpotent Jordan block.
The free denominator is injective since \((s_1+s_3)/\sqrt2\) is standard semicircular.
Its finite evaluation is skew symmetric and singular at every odd size.
In the given basis use three negative signs.
Then \(M_3=M_1+M_2\) and the defect is exactly \(2M_2\otimes\operatorname{diag}_i u_i\), as required at \(h=2\).
The two scalar combinations in this calculation are dependent, since the strict upper entries of \(Q\) and \(Y\) in the same position have covariance \(1/n\) with complex conjugation on the second entry.

Suppose that along a deterministic subsequence a common diagonal unitary with entries \(\omega_i\) gives (1) for any fixed \(h\) and use the fixed signs selected above on a further subsequence.
By (3), all but \(o(n^2)\) unordered strict upper positions of each letter have identically zero signed difference.
Indeed the two possible differences have equal probabilities and are opposites.
At positive sign the zero condition requires \(\omega_i^2=-\omega_l^2\).
No triple obeys this at every pair.
Counting triples gives at least \(\binom n3/(n-2)\) failing pairs, a contradiction.
All signs must therefore be negative.
The zero condition now requires \(\omega_i^2=\omega_l^2\).
A site incident to only \(o(n)\) failures exists by averaging, so a set of \(n-o(n)\) sites shares one squared phase.

On the principal square of that set the first letter difference is diagonal with entries \(2b_i\), all distinct.
A correction with any fixed number \(k\) of values leaves rank at least \(n-o(n)-k\) there.
If the individual test held, choose deterministic signs as in the [individual rank proof](Yin_C_F0701_v1.md#off).
They too give (1) with \(h=k^3\), so the preceding argument applies with these very signs.
This contradicts the required individual bound.
Finally, on the same large square the total defect has blocks \(2u_i M_2\) on the diagonal and zero elsewhere.
Subtracting a common block leaves at least one of the two block values nonzero, of rank at least one at every corresponding site.
Each parity occurs at least \(\lfloor n/2\rfloor-o(n)\) times.
This rules out (1) at \(h=1\) for any such sequence of conjugations.
The example distinguishes the hypotheses of the comparisons and gives no necessity assertion for convergence.

## Current assessment

[Selected decision](#decision-pencil-reviewed)

## Assessment history

### Decision pencil-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T07:03 |
| status | open |
| reason | The proposed block test takes real coordinates within each sign and keeps the original independent letters for the cuts. The comparison and separation example await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Block test](#statement) | All probability, mean and centered assertions under (1), the equivalent coordinate test and strict separation in the example. |
| argument | [Proof](#argument) | Whole argument for the fixed pencil and its original independent letters. |
| support | [Coordinates](#coordinates) | Transposing on the sites before taking real coefficient coordinates. |
| support | [Entry laws](#conditioning) | Applying the single-letter criterion without independence between combinations. |
| support | [Compression](#aggregate) | The physical equation and sign identity after summing the errors in each sign group. |
| support | [Example](#example) | Three independent two-point arrays and all deterministic diagonal conjugations. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Full-size evaluation including singular denominators. |
| dependency | [the affine realization and independent Hermitian triangular arrays](Yin_C_F0698_v1.md#statement) | Array, trace and inverse conventions. |
| dependency | [the finite-label comparison](Yin_C_F0703_v2.md#statement) | The probability conclusions and the comparison whose hypotheses are extended. |
| dependency | [real quantifier elimination](Yin_C_F0583_v1.md#convention) | Measurable minima and real parameters. |
| dependency | [row concentration](Yin_C_F0697_v1.md#shift) | Bounded differences for deterministic sign selection. |
| dependency | [finite diagonal criterion](Yin_C_F0701_v1.md#statement) | Single-coordinate median and partition choices. |
| dependency | [conditional subsequence reduction](Yin_C_F0701_v1.md#reduction) | Conditional laws and reassignment of classes of vanishing proportions. |
| dependency | [sublinear schedules](Yin_C_F0697_v1.md#median) | Endpoint counts and their concentration. |
| dependency | [two products of marks](Yin_C_F0703_v2.md#sites) | Candidate exposure, individual letters and surviving cuts. |
| dependency | [physical equations](Yin_C_F0707_v1.md#observations) | Original transpose equation and sitewise channels. |
| dependency | [original observation setup](Yin_C_F0703_v2.md#directions) | Transfer on the original letters with new translation ranges. |
| dependency | [prescribed responses](Yin_C_F0703_v2.md#primary) | Group drives and the original physical edge coefficients. |
| dependency | [two observations on a disk](Yin_C_F0703_v2.md#disk) | Positive sections, incidence and operator bounds. |
| dependency | [coefficient estimates and the derivative bound (5)](Yin_C_F0703_v2.md#derivative) | Coefficient estimates with the same conditional data. |
| dependency | [stack estimate](Yin_C_F0705_v1.md#statement) | Simultaneous cutoff independent of sign identities. |
| dependency | [final site exclusion](Yin_C_F0703_v2.md#limit) | Final exclusion, ranks, centered estimates and subsequences. |
| dependency | [determinant calculation (8)](Yin_C_F0707_v1.md#determinant) | The active center, coefficient estimates and roles of the signed identity. |
| dependency | [individual rank proof](Yin_C_F0701_v1.md#off) | Choosing signs for the separate test in the example. |

### Decision pencil-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T07:10 |
| status | proved |
| reason | The independent review verifies real coordinates at fixed signs, the median test on the original letters, the aggregate error in the actual equations and both separations in every diagonal gauge. The opening now spells out strict upper entries as in the reviewed array convention. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Block test](#statement) | All probability, mean and centered assertions under (1), the equivalent coordinate test and strict separation in the example. |
| argument | [Proof](#argument) | Whole argument for the fixed pencil and its original independent letters. |
| support | [Coordinates](#coordinates) | Transposing on the sites before taking real coefficient coordinates. |
| support | [Entry laws](#conditioning) | Applying the single-letter criterion without independence between combinations. |
| support | [Compression](#aggregate) | The physical equation and sign identity after summing the errors in each sign group. |
| support | [Example](#example) | Three independent two-point arrays and all deterministic diagonal conjugations. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Full-size evaluation including singular denominators. |
| dependency | [the affine realization and independent Hermitian triangular arrays](Yin_C_F0698_v1.md#statement) | Array, trace and inverse conventions. |
| dependency | [the finite-label comparison](Yin_C_F0703_v2.md#statement) | The probability conclusions and the comparison whose hypotheses are extended. |
| dependency | [real quantifier elimination](Yin_C_F0583_v1.md#convention) | Measurable minima and real parameters. |
| dependency | [row concentration](Yin_C_F0697_v1.md#shift) | Bounded differences for deterministic sign selection. |
| dependency | [finite diagonal criterion](Yin_C_F0701_v1.md#statement) | Single-coordinate median and partition choices. |
| dependency | [conditional subsequence reduction](Yin_C_F0701_v1.md#reduction) | Conditional laws and reassignment of classes of vanishing proportions. |
| dependency | [sublinear schedules](Yin_C_F0697_v1.md#median) | Endpoint counts and their concentration. |
| dependency | [two products of marks](Yin_C_F0703_v2.md#sites) | Candidate exposure, individual letters and surviving cuts. |
| dependency | [physical equations](Yin_C_F0707_v1.md#observations) | Original transpose equation and sitewise channels. |
| dependency | [original observation setup](Yin_C_F0703_v2.md#directions) | Transfer on the original letters with new translation ranges. |
| dependency | [prescribed responses](Yin_C_F0703_v2.md#primary) | Group drives and the original physical edge coefficients. |
| dependency | [two observations on a disk](Yin_C_F0703_v2.md#disk) | Positive sections, incidence and operator bounds. |
| dependency | [coefficient estimates and the derivative bound (5)](Yin_C_F0703_v2.md#derivative) | Coefficient estimates with the same conditional data. |
| dependency | [stack estimate](Yin_C_F0705_v1.md#statement) | Simultaneous cutoff independent of sign identities. |
| dependency | [final site exclusion](Yin_C_F0703_v2.md#limit) | Final exclusion, ranks, centered estimates and subsequences. |
| dependency | [determinant calculation (8)](Yin_C_F0707_v1.md#determinant) | The active center, coefficient estimates and roles of the signed identity. |
| dependency | [individual rank proof](Yin_C_F0701_v1.md#off) | Choosing signs for the separate test in the example. |
| review | [Independent review](../audits/reviews/Yin_R_F0712_v1.md#finding) | Independent review of the signed transpose criterion for the entire pencil and its distinction from the individual tests. |
