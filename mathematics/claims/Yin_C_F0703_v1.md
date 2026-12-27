---
author: Yin
---

# Moore–Penrose convergence with finitely many diagonal shifts

<a id="statement"></a>
## Finite labels selected on the sample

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
Use the fixed generic strict flags of \(M_z,Q^*\) over the level field.
Assume each diagonal strict factor in those flags carries some noise, including any constant types.
Their marked letters need not agree.
No smoothness, separation or distinctness condition is imposed on the diagonal values in (1).

Then the empirical eigenvalue measures of
\[
             D_{\rm out}(W)-C(W)Q(W)^\dagger B(W)
\]
with masses \(1/(mn)\) and algebraic multiplicities converge weakly in probability to the Brown probability of \(D_{\rm out}(s)-C(s)Q(s)^{-1}B(s)\), where \(m\) is the output order.
The mean probabilities converge weakly.
Logarithmic potentials centered by their respective unit disk means converge in probability in all local \(L^v,\ 1\le v<\infty\), with convergence to zero of every positive finite moment of each centered disk norm error.
All sizes are included.
When \(h=1\) the earlier result allows noiseless factors too.
The present proof uses the noise on the factors in passing between products belonging to different drifts.

<a id="example"></a>
## A test beyond a scalar correction

Take two letters \(x,v\) with independent fair strict upper entries \(\pm{\rm i}/\sqrt n\) and Hermitian reflection in both.
Let \(v\) have zero diagonal.
For \(x\) use the diagonal \(t I\) on the first \(\lfloor n/2\rfloor\) sites and \(-t I\) on the others, with \(t=e^{-n^2}\).
Then (1) holds at \(h=2\) by using the two negative signs.
The scalar correction in the same gauge at the negative sign for \(x\) leaves rank at least \(\lfloor n/2\rfloor\).
It also cannot be rescued at positive sign in this gauge.
Indeed \(x^{\mathsf T}-x\) has strict upper entries with mismatch probability at least \(1/2\) against every median.
The [disjoint matching test](Yin_C_F0701_v1.md#off) rules out sublinear rank even after an arbitrary diagonal correction at that sign.

For a fixed order \(r\ge2\) use
\[
       D_{\rm out}=(x I_r+J_r)\oplus(-x I_r+J_r),
                   \qquad Q=v,\quad C=e_{2r},\quad B=e_{2r}^{\mathsf T}
\]
with \(J_r\) the upper nilpotent Jordan block.
The scalar diagonal layers in the numerator above the last output and denominator channels each have coefficient \(1\) or \(-1\) on \(x\).
On the remaining two channels the diagonal subtuple of the flag before its last strict check is
\[
                         \begin{pmatrix}-x-z&1\\1&v\end{pmatrix}.
\]
It is strictly expanding, since a line with both coordinates nonzero gives the two coordinate axes under the noises, and each coordinate axis acquires the other direction under the drift.
The denominator has a single noisy factor, is freely injective by the atomless semicircular law, and is singular on every odd size by skew symmetry.
This tests a nontrivial singular convention with repeated factors and diagonal values closer than any fixed exponential scale.
The comparison with the scalar criterion concerns this gauge only.

<a id="argument"></a>
<a id="labels"></a>
## Conditional classes

Apply the [finite diagonal test](Yin_C_F0701_v1.md#statement), including its [conditional subsequence reduction](Yin_C_F0701_v1.md#reduction).
It suffices to work on the conditional arrays there, on the indicated further subsequences with fixed signs and a fixed number \(b\) of classes of proportions at least a fixed \(\delta>0\).
Use \(r(i)\) for the class of site \(i\) and \(\Pi_r\) for the real diagonal class projections.
The numbers \(t_{r,j}\) are fixed in the conditional experiment and tend to zero.
Use
\[
             T_j=\sum_r t_{r,j}\Pi_r,\qquad
             V_j=W_j-T_j,\qquad
             F_j=\sigma_j W_j^{\mathsf T}-W_j-(\sigma_j-1)T_j .
\]
In this proof \(T_j\) is a site matrix.
The arrays \(V_j\) have the same strict upper laws, are Hermitian and still satisfy (D-trunc), since the shifts are uniformly vanishing.
The \(F_j\) have rank \(o(n)\) almost surely.
Retain all the original entries in the actual inverse.
Use the omitted sets, extra coordinate sets, deterministic median ranges and conjugates from the conditional reduction.
In particular the full restrictions \(F_{j,O,O}\) have ranges in the allowed translation space, and the two products of changes have exactly signed edge differences on the retained candidates.
All class choices are fixed before the strict upper data in this experiment.

<a id="algebra"></a>
## An enlarged tuple for the determinant variables

Use the [fixed signed flag coordinates](Yin_C_F0694_v1.md#selectors) at zero shifts.
Write \(A_j,\ 0\le j\le g\), for the three-group coefficients there, and denote by \(\Phi\) transpose with exchange of the two orientations.
Use the common noises and the class drifts
\[
 \begin{split}
       N_j&=\operatorname{diag}(A_j,\sigma_j A_j^{\mathsf T})
                                                    \quad(j>0),\\
       N_{r,0}&=\operatorname{diag}\left(A_0+\sum_j t_{r,j} A_j,\
                       (A_0+\sum_j t_{r,j} A_j)^{\mathsf T}\right),
 \end{split}
\]
where the sums range over the positive indices.
With scalar letters \(V_j\) they give the actual first pencil and the transpose up to addition of \(\sum_j\sigma_j A_j^{\mathsf T}\otimes F_j\) on the second.
For the determinant calculation consider the enlarged tuple with common drift \(N_{1,0}\), the original \(N_j\), and additional coefficients
\[
                          L_r=N_{r,0}-N_{1,0},\quad 2\le r\le b .
\]
Their site arguments are \(\Pi_r\).
The \(L_r\) are fixed by \(\Phi\) and can be treated formally as noises of positive transpose sign in the algebra construction.
They have no independent random entries.
All actual mark and interpolation arguments will use only the \(g\) original noises.

For each drift use a simultaneous invertible substitution
\(\mathcal U_r=N_{r,0}\otimes I+\sum_{j>0}N_j\otimes U_j\),
with the same fixed auxiliary choices, possible with bounded inverses on regular compacts by the construction at zero shifts.
Use the first substitution for the enlarged tuple with auxiliary zero on all \(L_r\).
Write \(\mathscr R,\mathscr T\) for [the common product spaces of the classes](Yin_C_F0702_v1.md#statement).
The two identities (2) there hold with bounded expressions since every strict factor of the original three groups carries noise, also in the transpose.
Use [the two identity constructions](Yin_C_F0702_v1.md#words) on every class, with sufficiently small shifts on the compacts.
The same is true after further bounded simultaneous channel changes with bounded inverses, by changing the two sides of the identities together.

The normalized input and output-to-input spaces of the enlarged tuple are **exactly** \(\mathscr R,\mathscr T\), with bounded expressions in both directions.
Indeed the additional input generators are the blocks of the inverse first substitution multiplied on the right by \(L_r\).
For \(T'\in\mathscr T\) each \(T' N_{r,0}\) is a bounded input expression for bounded \(T'\), by the common conversion on that list.
This gives the first inclusion, including the inverse-space assertion since the first inverse blocks are allowed.
Conversely \(\mathcal U_1^{-1}\mathcal U_r\) is identity plus \(\mathcal U_1^{-1}(L_r\otimes I)\), an element of the enlarged normalized algebra before taking blocks.
Its inverse is a bounded polynomial in that element by the characteristic polynomial and uniform invertibility near zero shifts.
Thus every \(\mathcal U_r^{-1}\) equals such a bounded input element times \(\mathcal U_1^{-1}\).
This gives the reverse inclusion on generators and their terminal blocks.
The conversions are algebraic with bounded expression degrees for the factors used in prescribing the perturbations.
The use of the product lists for norm estimates never requires choosing a level-dependent denominator for an ill-conditioned basis.

<a id="comparison"></a>
## Using the class projections only on the ordinary square

Apply the construction of [the determinant comparison for scalar shifts](Yin_C_F0694_v1.md#statement) with the following changes.

1. For the selector and the [invertible direction using a mark twice](Yin_C_F0694_v1.md#words), use exactly the formulas at the first drift.
   At zero shifts the added coefficients vanish.
   The original words still give the separated idempotent and an invertible direction on the active positions.
   Keep the same choice at the small first-class shifts, including the upper triangular channel changes with identity diagonal blocks.
   These changes respect \(\Phi\) on the extended tuple, in particular on each added coefficient.
   Every marker in the direction is an original noise.
   If no active positions occur, use the [empty comparison](Yin_C_F0627_v1.md#assembly) directly.
2. In [the two fixed lists for the coefficient balls](Yin_C_F0694_v1.md#lists) take all generators of the enlarged tuple, including the \(L_r\) in normalized form.
   Their entries have bounded expressions in the original fixed field generators and the shifts.
   The polynomial module argument there permits all of them at once.
   Thus the forward list consists of the previously constructed invertible direction times a list of input words on the active corner.
   The earlier decomposition remains
   \[
                         C=L N_j K N_j R,\qquad 1\le j\le g,          \tag{2}
   \]
   up to bounded sums, with \(L,K,R\) supported on the active positions.
   The last multiplier can now contain the new generators.
   The conversion above makes \(R,\Phi(L)\) bounded expressions in the common input algebra and \(K\) a bounded expression on its output-to-input list.
   For flipping, the alternative substitution with the signed transposed auxiliary matrices still has zero coefficients on the additional slots and bounded inverse.
   Thus (2) also applies in reversed order with the two exterior multipliers flipped.
3. For the [paired algebra and coefficient tails](Yin_C_F0694_v1.md#algebra), choose the level-independent real site complement off all the usual singular, omitted and median spaces.
   Write \(B\) for the corresponding real site isometry.
   The class projections can mix these site coordinates.
   The actual combined center on the retained active positions equals the compression of
   \[
       N_{1,0}\otimes I_n+\sum_{j>0}N_j\otimes V_j+
                                      \sum_{r=2}^b L_r\otimes\Pi_r .    \tag{3}
   \]
   Here use the simultaneous changes on all coefficients, and compress also to the active channels.
   Indeed the median error vanishes on the compression on the second orientation.
   The completion terms on the first vanish there by the kernel exclusions.
   We have \((B^*V_jB)^{\mathsf T}=\sigma_j B^*V_jB\) and each \(B^*\Pi_rB\) is real symmetric.
   These facts give exactly the full flip symmetry of the center after the internal grouping of sites.
   Its coefficient tail bound uses only bounded linear combinations of the compressed letters and the compressed class projections, the latter having norm at most one.
   There is no need to multiply two class projections on the compressed space.
   The active diagonal layers still equal their original restrictions since the moving changes have identity diagonal blocks.
   Hence the [two retained tails and volume comparison](Yin_C_F0694_v1.md#tails) apply, and the same sublinear sufficient rank follows by [the varying-algebra comparison](Yin_C_F0694_v1.md#comparison).
4. The [complementary minor expansion](Yin_C_F0694_v1.md#polynomial) remains on the entire active square of the original completion.
   In particular the ordinary constant diagonal layers in the fixed flag are unchanged, and the balancing count on exceptional axes applies without using the values of the classes.
   All formulas for the coefficient balls have bounded rational degree in the fixed field generators, with the finitely many shifts as numerical parameters.
   Thus the [level degree bounds and the centered comparison (16)](Yin_C_F0694_v1.md#degree) hold on the same variable sets without including determinants of any additional scalar letters.
5. For [the stack bound](Yin_C_F0694_v1.md#stack) the individual plus space is the fixed unshifted one, and the minus space is its transposed counterpart.
   Indeed on the plus side each \(L_r\) is a scalar linear combination of the individual noises, and the same holds separately on the minus side with the appropriate signs.
   The individual normalized spaces and their noise ideals are unchanged after adding these linear combinations and the first scalar shift.
   The moving changes were constructed with the first drift.
   Thus [the moving insertion and extraction (17)](Yin_C_F0694_v1.md#sources) still have the required fixed-algebra expressions for every slot and the same bounds on regular charts.
   The singular estimate itself uses the actual Hermitian array with its \(g\) letters.
   No independent random column is required from \(L_r\) or \(\Pi_r\).

These verifications give the determinant and stack estimates on the actual inverse with a fixed number of coupled slots, for arbitrary shifts tending to zero across the classes.
They are deterministic on the indicated ordinary estimates apart from the same simultaneous stack test on the original letters.

<a id="observations"></a>
## Recovering the marked products in the actual equations

Use [the initial inverse \(X\) on the raw active coordinates](Yin_C_F0698_v1.md#inverse) with the changes above, the two transverse border lists and the common ordinary preparation.
Keep every original entry in this inverse.
All projected rank and nullity bounds in that calculation apply since they use the original triangular flag and the phases only in the construction of the channel changes.
In particular the unbordered system for (3) on the whole sample has nullity \(o(n)\) by the same rank bound and the sublinear rank of the transpose error, with the usual deterministic upper schedule.
On \(O\) all its equations have the precise form (1) of the product estimate for several drifts on the letters \(V_j\), up to the allowed translations.
The omitted columns of \(V_j\) across the two site sets agree with those of \(W_j\).
The \(F_j\) terms on the ordinary square are in the prescribed translations even on vectors of unbounded norm.
For every bounded list of primary changes the grouped drive coefficients use exactly the signed edge ratios, since only shifts on the diagonal were removed and the retained differences pass the common median tests.

We detail the three substitutions in the [proof with scalar shifts](Yin_C_F0698_v1.md#argument).

* For [the two ordered responses (6)](Yin_C_F0698_v1.md#observation) use [the prescription for the partition](Yin_C_F0702_v1.md#response).
  The full block order is twice the physical order, and the requested \(K\) in (2) is in the corresponding list span with bounded coefficients.
  Use the same grouped axes with the two extra rows of matrix equations on secondary leaves, the common equations and bounded coordinate deletions.
  The class labels and their shifts are fixed throughout the cube and returns.
  They do not enter the coefficients of the changing edges.
  The cost \(e^{129(\log n)^3}\) and the reverse average hold by that prescription, with the initial set of sites and the endpoint exposure from the conditional test.
  Both applications of the resolvent identity concern the actual two members at equal width.
  Thus the two terms in (7) of the scalar-shift proof have precisely the same signs, with the entire new product \(K\).
* For [the primary row selection](Yin_C_F0698_v1.md#primary) use [recovery with the common input list](Yin_C_F0702_v1.md#rest) at zero extra spaces, including the independent masked probes in the translations.
  This controls the right multiplier \(R\) on all the actual columns with the single scalar combination of the initial full row.
  The relative estimate (8) there holds on every fixed positive fraction.
  This step can use any class meeting that fraction in the prescribed proportion.
  It does not impose that the selected primary sites all have the same class.
* For [the weighted operators at secondary leaves](Yin_C_F0698_v1.md#transfer) use the operator estimate with \(p=I\) on the full output-to-input list, and with \(\Phi(L)\) as the tested input expression.
  The forcing is sitewise constant on the initial active channels, since the changes were made at the first drift simultaneously on **every** site.
  The class projections enter the equations only through the drift on the left.
  Thus the coordinate support test uses the same fixed force coefficients at all the sites.
  As before omit the probe groups from the translations in this use.
  The resulting space for each menu pair is independent of the level, weights and probes, since the partition is fixed.
  Its dimension still costs at most a fixed power of \(1+\log n\) times the dimension of the pair's extra space.
  The previous \(o(n)\) dimension count and the two bounds (13) therefore apply with no change of exponents.

For completeness [the common section and disk estimates](Yin_C_F0698_v1.md#selection) use only the last three substitutions, the two disjoint retained products and the degree bounds already verified.
The common probability bound precedes selection of the actual member and uses the same prescribed reverse distribution, including the present mark probabilities.
The added projections and shifts are fixed before the products, so they increase neither the count of selected leaf menus nor the degree in primary changes.
A degree bound \(O(n)\) over levels suffices, as verified above.
For each fixed probability and area tolerance, choose the implied observed fraction before fixing the finite systems in the recovery step.
Each of the finitely many classes retains its fixed lower proportion.
The additional finite tests may be imposed on the simultaneous array events before selection.
The common site sets and masked probes can use the same late starts for every such fixed requirement.

The [coefficient recoveries and removal of the floor](Yin_C_F0698_v1.md#coefficients) still apply to the shared probe polynomials.
Indeed \(L,K,R\) in (2) preserve the two orientation groups, and the exchange matrix in the leaf weight exchanges them.
The primary term in each weight uses exactly the group complementary to its leaf term within that occurrence.
Thus one again gets the derivative bound on the initial inverse with logarithmic cost \(400n/(\log n)^6\) for the two endpoint orders.
Transfer the bounded-rank determinant test to the final compression, then use the stack bound and [the same reduction to the limiting measure](Yin_C_F0698_v1.md#comparison) on a further almost sure subsequence.
The centered comparison here is precisely the one established above for (3).
This proves weak convergence in probability for the conditional array paths under consideration.

Returning to the original probabilities by the conditional reduction proves the weak assertion, without assuming any independence over sizes in the conclusion.
The means and the centered potential and moment conclusions follow by the same bounded continuous tests and [centered kernel estimate](Yin_C_F0510_v1.md#centering) as for scalar shifts.

## Current assessment

[Selected decision](#decision-finite-labels-reviewed)

## Assessment history

### Decision finite-labels-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T06:32 |
| status | open |
| reason | The proposed comparison uses class projections as additional arguments of the determinant algebra only. The bounded word conversions, the use of the original marks and the conditional probability conclusion are pending independent verification. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Finite labels](#statement) | All probability, mean and centered conclusions under the finite diagonal rank test with the stated noise hypothesis on the strict factors. |
| argument | [Conditional proof](#argument) | Whole argument from the conditional subsequences through the original array law. |
| support | [Example](#example) | Negative and positive signs at the fixed gauge and the realized numerator with a singular denominator on odd sizes. |
| support | [Enlarged tuple](#algebra) | Identification of the two product spaces and bounded conversions. |
| support | [Ordinary comparison](#comparison) | Changes of generators, representation on the final compression, volumes and singular test. |
| support | [Actual observations](#observations) | Primary and secondary responses, probe estimates and limits. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Full-sequence problem for Moore–Penrose evaluations. |
| dependency | [the scalar-shift comparison](Yin_C_F0698_v1.md#statement) | Model, normalization, inverse conventions and comparison at one value. |
| dependency | [disjoint matching test](Yin_C_F0701_v1.md#off) | Disjoint square test for the example. |
| dependency | [finite diagonal test](Yin_C_F0701_v1.md#statement) | The minimum over the finite values, signs and selected partitions. |
| dependency | [conditional subsequence reduction](Yin_C_F0701_v1.md#reduction) | Reduction to conditional arrays with all class proportions bounded below. |
| dependency | [fixed signed flag coordinates](Yin_C_F0694_v1.md#selectors) | Two orientations at the reference drift, bounded inverses and selectors. |
| dependency | [the common product spaces of the classes](Yin_C_F0702_v1.md#statement) | Coefficient spaces for all the classes and the two identities. |
| dependency | [the two identity constructions](Yin_C_F0702_v1.md#words) | Uniform bounded expansions and the sufficient hypothesis on noisy factors. |
| dependency | [the determinant comparison for scalar shifts](Yin_C_F0694_v1.md#statement) | Inputs and target of the determinant comparison. |
| dependency | [invertible direction using a mark twice](Yin_C_F0694_v1.md#words) | Choosing the two occurrences from the actual noises at zero shifts. |
| dependency | [empty comparison](Yin_C_F0627_v1.md#assembly) | No active positions. |
| dependency | [the two fixed lists for the coefficient balls](Yin_C_F0694_v1.md#lists) | Uniform expression of the full corner in a finite list. |
| dependency | [paired algebra and coefficient tails](Yin_C_F0694_v1.md#algebra) | Symmetry and coefficient bounds using the extra real contractions. |
| dependency | [two retained tails and volume comparison](Yin_C_F0694_v1.md#tails) | Interlacing and cancellation after the doubling. |
| dependency | [the varying-algebra comparison](Yin_C_F0694_v1.md#comparison) | Sufficient rank and comparison of the two coefficient balls. |
| dependency | [complementary minor expansion](Yin_C_F0694_v1.md#polynomial) | Level-independent constant diagonals and exceptional entries. |
| dependency | [level degree bounds and the centered comparison (16)](Yin_C_F0694_v1.md#degree) | Algebraic dependence on the fixed generators and the potential identity. |
| dependency | [the stack bound](Yin_C_F0694_v1.md#stack) | Logarithmic cutoff on the enlarged list with the original letters. |
| dependency | [the moving insertion and extraction (17)](Yin_C_F0694_v1.md#sources) | Fixed individual spaces and representations of the source maps. |
| dependency | [the initial inverse \(X\) on the raw active coordinates](Yin_C_F0698_v1.md#inverse) | Initial rank and compression, physical equations and derivative list. |
| dependency | [proof with scalar shifts](Yin_C_F0698_v1.md#argument) | Scope of the three changes to the earlier proof. |
| dependency | [the two ordered responses (6)](Yin_C_F0698_v1.md#observation) | Both orders of responses and scalar formula after the two changes. |
| dependency | [the prescription for the partition](Yin_C_F0702_v1.md#response) | Identity responses and reverse distribution for a fixed partition. |
| dependency | [the primary row selection](Yin_C_F0698_v1.md#primary) | Row selection on each disk, using all the entries. |
| dependency | [recovery with the common input list](Yin_C_F0702_v1.md#rest) | All-site recovery and the sparse tests on the common input algebra. |
| dependency | [the weighted operators at secondary leaves](Yin_C_F0698_v1.md#transfer) | Single menu choice before probes and dimension control. |
| dependency | [the common section and disk estimates](Yin_C_F0698_v1.md#selection) | Event order, common slots and degree in primary changes. |
| dependency | [coefficient recoveries and removal of the floor](Yin_C_F0698_v1.md#coefficients) | Shared-variable interpolation and the two endpoint orders. |
| dependency | [the same reduction to the limiting measure](Yin_C_F0698_v1.md#comparison) | Bounded rank and moving compression with subsequences. |
| dependency | [centered kernel estimate](Yin_C_F0510_v1.md#centering) | Local powers and moments for the centered potentials. |

### Decision finite-labels-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T06:40 |
| status | proved |
| reason | The independent review verifies conditional reduction, bounded product conversions, the determinant comparison with class projections and both applications to the physical columns. The full stated conclusion follows for a fixed number of values and noisy strict factors. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Finite labels](#statement) | All probability, mean and centered conclusions under the finite diagonal rank test with the stated noise hypothesis on the strict factors. |
| argument | [Conditional proof](#argument) | Whole argument from the conditional subsequences through the original array law. |
| support | [Example](#example) | Negative and positive signs at the fixed gauge and the realized numerator with a singular denominator on odd sizes. |
| support | [Enlarged tuple](#algebra) | Identification of the two product spaces and bounded conversions. |
| support | [Ordinary comparison](#comparison) | Changes of generators, representation on the final compression, volumes and singular test. |
| support | [Actual observations](#observations) | Primary and secondary responses, probe estimates and limits. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Full-sequence problem for Moore–Penrose evaluations. |
| dependency | [the scalar-shift comparison](Yin_C_F0698_v1.md#statement) | Model, normalization, inverse conventions and comparison at one value. |
| dependency | [disjoint matching test](Yin_C_F0701_v1.md#off) | Disjoint square test for the example. |
| dependency | [finite diagonal test](Yin_C_F0701_v1.md#statement) | The minimum over the finite values, signs and selected partitions. |
| dependency | [conditional subsequence reduction](Yin_C_F0701_v1.md#reduction) | Reduction to conditional arrays with all class proportions bounded below. |
| dependency | [fixed signed flag coordinates](Yin_C_F0694_v1.md#selectors) | Two orientations at the reference drift, bounded inverses and selectors. |
| dependency | [the common product spaces of the classes](Yin_C_F0702_v1.md#statement) | Coefficient spaces for all the classes and the two identities. |
| dependency | [the two identity constructions](Yin_C_F0702_v1.md#words) | Uniform bounded expansions and the sufficient hypothesis on noisy factors. |
| dependency | [the determinant comparison for scalar shifts](Yin_C_F0694_v1.md#statement) | Inputs and target of the determinant comparison. |
| dependency | [invertible direction using a mark twice](Yin_C_F0694_v1.md#words) | Choosing the two occurrences from the actual noises at zero shifts. |
| dependency | [empty comparison](Yin_C_F0627_v1.md#assembly) | No active positions. |
| dependency | [the two fixed lists for the coefficient balls](Yin_C_F0694_v1.md#lists) | Uniform expression of the full corner in a finite list. |
| dependency | [paired algebra and coefficient tails](Yin_C_F0694_v1.md#algebra) | Symmetry and coefficient bounds using the extra real contractions. |
| dependency | [two retained tails and volume comparison](Yin_C_F0694_v1.md#tails) | Interlacing and cancellation after the doubling. |
| dependency | [the varying-algebra comparison](Yin_C_F0694_v1.md#comparison) | Sufficient rank and comparison of the two coefficient balls. |
| dependency | [complementary minor expansion](Yin_C_F0694_v1.md#polynomial) | Level-independent constant diagonals and exceptional entries. |
| dependency | [level degree bounds and the centered comparison (16)](Yin_C_F0694_v1.md#degree) | Algebraic dependence on the fixed generators and the potential identity. |
| dependency | [the stack bound](Yin_C_F0694_v1.md#stack) | Logarithmic cutoff on the enlarged list with the original letters. |
| dependency | [the moving insertion and extraction (17)](Yin_C_F0694_v1.md#sources) | Fixed individual spaces and representations of the source maps. |
| dependency | [the initial inverse \(X\) on the raw active coordinates](Yin_C_F0698_v1.md#inverse) | Initial rank and compression, physical equations and derivative list. |
| dependency | [proof with scalar shifts](Yin_C_F0698_v1.md#argument) | Scope of the three changes to the earlier proof. |
| dependency | [the two ordered responses (6)](Yin_C_F0698_v1.md#observation) | Both orders of responses and scalar formula after the two changes. |
| dependency | [the prescription for the partition](Yin_C_F0702_v1.md#response) | Identity responses and reverse distribution for a fixed partition. |
| dependency | [the primary row selection](Yin_C_F0698_v1.md#primary) | Row selection on each disk, using all the entries. |
| dependency | [recovery with the common input list](Yin_C_F0702_v1.md#rest) | All-site recovery and the sparse tests on the common input algebra. |
| dependency | [the weighted operators at secondary leaves](Yin_C_F0698_v1.md#transfer) | Single menu choice before probes and dimension control. |
| dependency | [the common section and disk estimates](Yin_C_F0698_v1.md#selection) | Event order, common slots and degree in primary changes. |
| dependency | [coefficient recoveries and removal of the floor](Yin_C_F0698_v1.md#coefficients) | Shared-variable interpolation and the two endpoint orders. |
| dependency | [the same reduction to the limiting measure](Yin_C_F0698_v1.md#comparison) | Bounded rank and moving compression with subsequences. |
| dependency | [centered kernel estimate](Yin_C_F0510_v1.md#centering) | Local powers and moments for the centered potentials. |
| review | [Independent review](../audits/reviews/Yin_R_F0707_v1.md#finding) | Independent review of the finite-label probability theorem when every strict factor carries noise. |
