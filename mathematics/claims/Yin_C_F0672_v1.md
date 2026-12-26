---
author: Yin
---

# Nearly signed arrays with angles at the scale of the transpose error

<a id="statement"></a>
## Arbitrarily small positive scales

Use the [Moore–Penrose convention](../tasks/Yin_T_F0012_v4.md#axis-b-operators) with the [independent Hermitian arrays, fixed affine realization and common flag](Yin_C_F0628_v1.md#statement).
In particular use (L-off), (D-trunc), arbitrary couplings over sizes and the injective free denominator \(Q(s)\).
The output order is \(m\), the numerator is \(M_z\), and \(R=D_{\rm out}-C Q^\dagger B\).
Allow arbitrary fixed multiplicities, triangular extensions and singular finite denominators.
Choose signs \(\sigma_j=\pm1\), with \(\sigma_0=1\) on the drift.
One deterministic simultaneous diagonal unitary change on the sites may be used before all the tests.
Use the [paired channel coordinates](Yin_C_F0653_v1.md#signed) for these signs on the three-group pencil \(H\), even when the observed matrices do not obey those signs exactly.

Let \(0<\varepsilon_n\le1\) be deterministic, with **no** lower bound on its rate.
Assume, almost surely,
\[
              \|W_j-\sigma_j W_j^{\mathsf T}\|
                             \le e^{o(n)}\varepsilon_n                \tag{1}
\]
for all active letters.
One may ignore the diagonal at \(o(n)\) exceptional sites in (1), selected by the diagonal data, as specified below.
Impose [the concentration and growth conditions (1) and (3)](Yin_C_F0669_v2.md#statement), in particular
\[
 \begin{split}
  &(v_n+\log n)\log n=o(n),\qquad \liminf_n n\alpha_n/\log n>2,\\
  &\sup_c\Pr\{|(W_j)_{il}-c|\le e^{-v_n}\}\le1-\alpha_n\quad(i<l),\\
  &\log(1+\max_{j,i}|(W_j)_{ii}|)=o(n)\quad\text{almost surely}
 \end{split}                                                         \tag{2}
\]
on the active letters, with deterministic \(v_n\ge1,\alpha_n>0\).
The aggregate relaxation there also suffices when applied to each orientation of the physical tuple.

For each nonconstant orbit choose one mark active on it.
Require the [two conditional directions (1)](Yin_C_F0668_v1.md#statement) at a deterministic set of at least \(\delta n^2\) strict upper positions of the mark, with fixed \(\delta>0\) and sufficiently large fixed mass constants \(a_*\) there.
Use the same conditional concentration requirement on \(T\), with \(b_n\to\infty,\ b_n=o(n)\), but replace the angle condition by
\[
             |\operatorname{Im}(\omega_{e1}\overline{\omega_{e2}})|
                                           \ge e^{-b_n}\varepsilon_n. \tag{3}
\]
The remaining mass is unrestricted within (1)–(2) and the original array assumptions.

For summable conditional errors \(q_n\) in the two directions, almost surely
\[
                \mu_{R(W)}\Longrightarrow
                   \mu^{\rm Br}_{D_{\rm out}(s)-C(s)Q(s)^{-1}B(s)}.    \tag{4}
\]
For \(q_n\to0\) this holds in probability.
As usual use eigenvalue weights \(1/(mn)\) with algebraic multiplicity, normalized free trace and the affiliated inverse.
In both cases the mean probabilities converge weakly and the potentials centered by their unit disk means converge locally in every finite power in the indicated mode and in all positive finite moments of the corresponding disk norm errors.
A deterministic subsequence is permitted.
One can also handle zero weights on other sizes under the exact signed option of the conditional direction theorem, using only one direction on those sizes.
The estimates do not require \(\varepsilon_n^{-1}\) to have subexponential growth.

<a id="argument"></a>
<a id="paired"></a>
## A scalar observation with two error bounds

Write \(\varepsilon=\varepsilon_n\), keeping the regular sheets and ordinary sites of [the stable observation argument](Yin_C_F0668_v1.md#scalar).
In the optional diagonal relaxation take a deterministic \(L_n\ge1\) with \(\log L_n=o(n)\) such that, after ignoring the exceptional diagonals, the error is bounded by \(L_n\varepsilon\) eventually almost surely.
Such a schedule follows by taking successive fixed tolerances with summable probabilities of any violation on the remaining tail.
In (1) without exceptions use the same choice.
If there are exceptional diagonals, deleting the diagonal of the difference has operator norm cost at most twice the bound, since the norm of the diagonal is bounded by the norm of the whole matrix after the exceptions were zeroed.
Enlarge \(L_n\) by a constant and include in the original omitted set all sites whose diagonal difference exceeds this threshold.
Their count is \(o(n)\) almost surely.
For the ordinary construction one can take deterministic sublinear bounds holding eventually almost surely on that count, imposing this size test on the original samples.
As in [the signed omissions](Yin_C_F0655_v1.md#physical), the deletion uses the diagonal data before testing any interior edge.
In particular for \(O=T_0^c\),
\[
            \|(W_j-\sigma_j W_j^{\mathsf T})_{O,[n]}\|
                                      \le L_n\varepsilon               \tag{5}
\]
eventually after a further fixed enlargement of \(L_n\).
The crossing columns are included in this assertion.

Take fixed square coefficients \(A_j\) over the level extension, admitting an invertible substitution, and use
\[
                      N_j=\operatorname{diag}(A_j,\sigma_j A_j^{\mathsf T}).
\]
The letters in the two actual summands are \(W_j,\sigma_j W_j^{\mathsf T}\), respectively, with coefficients as displayed in \(N_j\).
Equivalently the second actual equation uses \(A_j^{\mathsf T}\) on \(W_j^{\mathsf T}\).
For each summand take a bounded list of columns \(x_\nu^\pm\) solving the equations on all \(n\) sites with right sides supported on a bounded number of sites of \(O_1=O\setminus A_{\rm res}\).
For each of the two systems fix in advance one channel idempotent in its stable output ideal over the level field.
Require the corresponding right sides to be fixed by that same idempotent for all the columns, sizes and samples, using its values on the regular charts.
This means the idempotent acts as identity on them, without any condition on their magnitudes.
Allow arbitrary rows \(\rho_\nu^\pm\) and write
\[
       B_i^\pm(T^\pm)=\sum_\nu\rho_\nu^\pm T^\pm x_\nu^\pm(i).
\]
Suppose on at least \(\eta n\) ordinary sites, with fixed \(\eta>0\),
\[
       |B_i^+(I)+B_i^-(I)|\le L,\qquad
                   \varepsilon\max_\pm |B_i^\pm(I)|\le L.             \tag{6}
\]
Then for every fixed \(T=\operatorname{diag}(T^+,T^-)\) in the stable input ideal of the **combined** tuple, almost surely eventually
\[
   \max_{i\in O}|B_i^+(T^+)+B_i^-(T^-)|\le e^{o(n)}L,\qquad
       \varepsilon\max_{i\in[n],\pm}|B_i^\pm(T^\pm)|\le e^{o(n)}L .    \tag{7}
\]
The weighted estimate on each part also holds for any fixed multiplier in the whole individual input algebra.
These bounds hold simultaneously for the rows, columns and \(L\ge0\), for each fixed finite set of multipliers on compact sets after the finite exclusions.
They apply with the two roles reversed and all equations transposed.

<a id="residual"></a>
### Passing the error through the observed row system

First apply [the stable scalar estimate (3)](Yin_C_F0668_v1.md#scalar) separately on the two actual orientations, with the rows multiplied by \(\varepsilon\), to a basis of each stable input ideal.
This gives the desired weighted bounds on the ordinary sites for these bases.
There are only sublinearly many other sites.
Hence [the spread and expansion (2)–(4)](Yin_C_F0669_v2.md#statement) give the weighted estimates on **all** sites for all the listed individual input multipliers.
Here apply them separately on the actual letters of the two orientations.
Multiplying any letter by a sign changes neither (2) nor the normalized algebra if the same sign is used on its substitution matrix.
The input projections of the combined stable ideal are in the individual ideals, by restricting the generators and using the same simultaneous invertible substitution.
Thus the second assertion of (7) follows.

For the first assertion we apply the stable scalar estimate to \(N\) on the single common tuple \(W\).
One must first pass to the [minimal trace system](Yin_C_F0622_v1.md#argument).
An estimate for the residual in the full list of equation copies is unnecessary and is not inferred from the weighted bounds.

In detail let \(p_0\) be the channel order of \(N\), denote its \(p_0\)-copy tuple by \(\mathbb N\) and its trace observation by \(\ell\).
Use the stacked input \(b\) with copy \(r\) given by
\[
           b_r=\sum_\nu(\rho_\nu)_r x_\nu,\qquad
          \rho_\nu=(\rho_\nu^+,\rho_\nu^-),\quad
          x_\nu=(x_\nu^+,x_\nu^-)
\]
using columns on both summands, with zeros for any unmatched terms.
Thus \(\ell b(i)=B_i^+(I)+B_i^-(I)\).
Take the equal minimal row bases \(W_*,V_*\) with
\[
           W_* \mathbb N_j=L_j V_*,\qquad \ell=a V_*.
\]
Every row of \(V_*\) is a combination of rows
\[
                  \ell\,\operatorname{diag}_{r=1}^{p_0}(T'),
                    \qquad T'\text{ in the combined input algebra}.      \tag{8}
\]
Indeed use the [orbit description of the equal row pair](Yin_C_F0631_v1.md#balanced) for one fixed simultaneous substitution repeated on the copies.
The unamplified block algebra is generated by the identical action on each copy.
Use a fixed basis of this finite-dimensional orbit, with coefficients bounded on the chosen charts.
If \(\mathbb P_-\) selects the minus summand in every copy, each row (8) applied to \(\mathbb P_- b(i)\) gives precisely \(B_i^-((T')^-)\), where the superscript here means the minus **block**.
In particular
\[
                  \varepsilon\max_{i\in[n]}
                   \|V_* \mathbb P_- b(i)\|\le e^{o(n)}L.            \tag{9}
\]
No projection onto the minus summand in the combined algebra is required for this step.

On all ordinary rows, replacing the second tuple of letters by \(W\) in the stacked equation contributes after \(W_*\) just
\[
       \sum_{j>0}
         \big((W_j-\sigma_j W_j^{\mathsf T})_{O,[n]}\otimes L_j\big)
                                          (V_* \mathbb P_- b).
\]
The product has norm at most \(e^{o(n)}L\) by (5) and (9), with the factor \(\sqrt n\) from summing the site bounds absorbed in that loss.
The other terms upon restricting the common input to \(O\) are the columns of \(W_{j,O,T_0}\) on both summands, with no bound on their coefficients.
The original forces are still supported at the indicated sparse sites.
In the proof of (3) of the stable scalar estimate the residual enters only in these minimal equations, first in the finite row estimate after multiplication by \(W_*\), then after passage to the last quotient, whose residual is a fixed channel image of this one.
Consequently the same proof with this residual norm and the first test in (6) gives the first assertion of (7).
This proves the implication without an estimate on any unobserved part of the auxiliary solutions.
For transposed systems take the actual common letters \(W^{\mathsf T}\), interchanging the coefficient roles.
The transpose error on the new ordinary rows has the same bound, since the letter matrices are Hermitian and the diagonal differences are unchanged.

<a id="directions"></a>
## Using the two sampled directions at the small angle

At each required position of the marked letter put
\[
                        v_{er}=\bar\omega_{er}/\omega_{er}.
\]
After dropping \(o(n^2)\) prescribed positions we have
\[
         |v_{er}-\sigma_*|\le 4 L_n e^{b_n}\varepsilon,\qquad
                  |v_{e1}-v_{e2}|\ge 2e^{-b_n}\varepsilon .           \tag{10}
\]
For the first bound, if a direction violates it, in that component the event
\[
                   |(W_*)_{il}-\sigma_*\overline{(W_*)_{il}}|
                                                \le L_n\varepsilon
\]
forces \(T\), for each offset, into an interval of radius at most \(e^{-b_n}\).
This follows by taking differences of two allowed values.
Hence the unconditional failure probability at that position is at least \((1-q_n)a_*/n\).
If there are at least \(\eta n^2\) such positions along a subsequence for some \(\eta>0\), independence within that letter gives probability tending to zero that the bound holds on all of them.
This contradicts the full off-diagonal bound in (1), with the deterministic choice of \(L_n\).
The positions to drop are deterministic.
The second inequality is exactly (3) after using unit moduli.
Use \(\delta/2\) as the deterministic density in choosing \(a_*\) for the sampling test.

Fix one polynomial \(p\) of [the mixed-weight criterion](Yin_C_F0667_v1.md#statement).
Use [the initial inverse on three groups](Yin_C_F0659_v1.md#slots)
\[
                     X=I^*J^*G J I,\qquad \Delta=\det G^{-1}
\]
in the paired coordinates.
Here \(G\) is the inverse with the rank-\(\dim\ker Q\) Gaussian border, \(I\) inserts \(O_1\) and \(J\) the nonconstant channels.
At a nonsingular regular level use [the entry derivative formula (5)](Yin_C_F0668_v1.md#transfer).
In its notation \(A=H_*\) and, for one monomial in the identified probe variables, its coefficient before taking the two directions is
\[
                U_{il}=\sum_\nu a_\nu y_\nu(i)^{\mathsf T} A x_\nu(l),
               \quad x_\nu=G J I f_\nu,\quad
                    y_\nu=G^{\mathsf T}J I g_\nu ,
\]
where \(f_\nu,g_\nu\) are the coordinate columns in that formula.
The full unbordered equations hold on all sites by transversality with the two coordinate sources, as in the smaller initial inverse calculation.
On each orientation take the sum of the nonconstant output selectors of the fixed channel construction, before selecting any columns, samples or widths.
It is one fixed idempotent in the sense required for the all-site estimate, acting as the identity on those sources.
The pure selectors lie in the stable output ideal by the paired channel construction, including the transposed input selectors in the second orientation.
Thus (7) applies to these lists.

Use [the simultaneous sparse sampling implication](Yin_C_F0668_v1.md#sample) and [the conditional derivative bound](Yin_C_F0668_v1.md#conditional).
Both hold for the two directions here because they test the original combined entries \(\omega_{er}U_{il}+\bar\omega_{er}U_{li}\) before any division by the angle.
The component interval condition, the bounded degree on an edge, and the number of real parameters of each scalar test are unchanged.
The paired channel changes used in \(X\) are fixed before varying the entry, and the omitted set is fixed there for interior entries.
This gives, for each monomial and on at least \(\eta n^2\) positions in \(O_1\), with \(\eta=\delta/8\),
\[
              |U_{il}+v_{er} U_{li}|
                        \le n^{C}e^{b_n}\|p\|_X
                              \qquad(r=1,2).                          \tag{11}
\]
This holds simultaneously off vanishing area on the compact regions, almost surely in the summable case.
In the probability case use a further subsequence with the integrated exceptions tending to zero almost surely.
The positions may depend on the monomial, the point and the actual sample.

Subtracting in (11) and using (10), then returning to either equation, gives
\[
 \varepsilon\max(|U_{il}|,|U_{li}|)\le e^{o(n)}\|p\|_X,\qquad
              |U_{il}+\sigma_* U_{li}|\le e^{o(n)}\|p\|_X .           \tag{12}
\]
In the second estimate the loss \(|v_{er}-\sigma_*|\) multiplies the second entry, so the factor \(\varepsilon\) in (10) cancels the scale from subtraction.
Even when \(\|p\|_X=0\) the two bounds are exact.

<a id="both"></a>
### Applying (7) in the two orders

Use the combined tuple in (7) with \(A_j=H_j\).
Write \(\widetilde x_\nu=(x_\nu,y_\nu)\), \(\widetilde y_\nu=(y_\nu,x_\nu)\), in column notation.
Then
\[
          \sum_\nu a_\nu\widetilde y_\nu(i)^{\mathsf T}
                                      N_* \widetilde x_\nu(l)
                            =U_{il}+\sigma_* U_{li}.
\]
Select at least \(\eta n/2\) first sites with at least \(\eta n/2\) second sites each in (12).
For any one of these first sites, (12) gives exactly (6) on this list of second sites.
Take the row on each solution to be \(a_\nu\widetilde y_\nu(i)^{\mathsf T}N_*\).
Applying (7) gives the same two estimates on every ordinary second site after inserting any required stable input multiplier \(R_0\) immediately after \(N_*\).
Now fix any such second site.
Use (7) on the transposed equations for \(\widetilde y_\nu\), with rows
\(a_\nu(N_*R_0\widetilde x_\nu(l))^{\mathsf T}\), on the selected first sites.
For every required stable output multiplier \(L_0\), its transpose is a stable input multiplier of the transposed tuple.
The result is
\[
     \left|\sum_\nu a_\nu\widetilde y_\nu(i)^{\mathsf T}
                               L_0 N_* R_0 \widetilde x_\nu(l)\right|
                                    \le e^{o(n)}\|p\|_X               \tag{13}
\]
for all ordinary \(i,l\), and the corresponding bound for each of the two summands separately after multiplying by \(\varepsilon\).
Use the finite lists in [the first paired product immediately after (S9)](Yin_C_F0653_v1.md#recovery).
Specifically take the pure common matrix unit on the left and the inverse corner multiplier on the right.
In this way the multiplier \(L_0 N_* R_0\) ranges over the common coordinate maps on one class with factor \(\tau_a\) on the second part.
This identity is algebraic and has no phase hypothesis on the sample.

Consequently, exactly as in the monomial calculation of the entry derivative formula, (13) gives the paired coordinate variation.
The separate bounds give the two individual coordinate variations multiplied by \(\varepsilon\).
When the partner is absent the paired bound gives the unrestricted individual one.
In all cases these use **the original identifications of the probe variables** in the polynomial norm.
The same estimates pass to the entire unit balls and all insertion vectors with a polynomial loss.
They give the single-insertion hypothesis of the mixed-weight criterion with \(H'=e^{o(n)}\), where \(H'\) denotes its numerical upper factor.

<a id="limit"></a>
## Comparing the original potentials

Use the [weighted comparison (3)](Yin_C_F0666_v1.md#statement) with \(\varepsilon_o=\varepsilon_n\) on each constrained orbit, omitting a missing partner and treating that type as unconstrained.
Here is the verification of its input hypotheses.
The [two singular index estimates](Yin_C_F0653_v1.md#cutoffs) apply in the simultaneous bases under the original array hypotheses.
For the ordinary product use [the single-copy estimates](Yin_C_F0627_v1.md#ordinary).
Choose the common exclusions containing all the usual omitted sites and kernel images and their conjugates, with real remaining site coordinates and even dimension.
Further compression only improves the singular index bounds.
The ordinary diagonal squares are the corresponding compressions of \(M^a(W)\) by the [completed middle calculation](Yin_C_F0628_v1.md#middle).
The identity \(M_j^c=\tau_a\sigma_j(M_j^a)^{\mathsf T}\), including the drift, and (5) show that the minus component of each orbit is bounded by \(C L_n\varepsilon_n\) on a regular compact set.
The finitely many coefficients are bounded there.
One can use \(n L_n\) as a common loss over the countable exhaustion since on each fixed compact this eventually dominates its constant.
Thus the required level-independent weights are available on every sheet.
The degree and normalization conditions come from the same common comparison.

The rank and nonvanishing hypotheses on \(X\) hold by [the triangular repair](Yin_C_F0667_v1.md#arrays), using the initial inverse on the final compression.
Use the finite polynomial list for the fixed rank of the weighted comparison.
The perturbations in its ball have norm at most two and transpose difference at most \(2\varepsilon_n\) on each constrained orbit.
The mixed-weight estimate therefore bounds the logarithm of that maximum by \(o(n)\) off vanishing area.
This proves (4), first on each indicated almost sure subsequence, using the [subsequence argument](Yin_C_F0664_v1.md#limit) in the probability case.
The same reasoning and [the centered bounds](Yin_C_F0510_v1.md#centering) give the moment and mean conclusions.
No assertion about a full-sequence almost sure limit follows from conditional errors merely tending to zero.

<a id="example"></a>
## A singular example with no fixed lower bound on the angle

Use [the three-channel alternating realization](Yin_C_F0642_v1.md#example) with \(Q=W_4\), \(\tau=-1\), signs \(+,+,+,-\) and its nonaligned kernel constraints.
Take zero diagonals, real centered Gaussian strict uppers of variance \(1/n\) in colors two and three, and purely imaginary centered Gaussian strict uppers of the same variance in color four.
In color one take a centered real Gaussian of variance \(1/n\) multiplied independently by either \(1\) or \(\exp(\mathrm i\varepsilon_n)\), with equal probabilities.
Use independent entries, colors and Hermitian reflection.
Then \(W_4\) is alternating with nullity one almost surely at every odd size, by the nonzero principal determinant polynomials of even order.
The strict expansion and inequivalence of the numerator to constants were checked in that example and use only the coefficients.
The four arrays satisfy (L-off), (D-trunc) and (2) by the Gaussian tails and the density bound \(C\sqrt n\) on each supporting line.
For instance use \(v_n=b_n=6\log n\), \(\alpha_n=1/2\) and \(q_n=C n^{-11/2}\) at large sizes.
The difference \(W_1-W_1^{\mathsf T}\) has Hilbert–Schmidt norm bounded by \(2\varepsilon_n\) times the norm in that metric of the unrotated matrix, polynomially bounded almost surely eventually.
Hence (1) holds.
The first letter is active on the nonconstant type, and its two lines give (3) since \(\sin\varepsilon_n\ge\varepsilon_n/2\).

For \(\varepsilon_n=e^{-n^2}\), neither exact signed entries nor the unweighted angle condition on this letter holds.
A common diagonal site gauge cannot put two distinct lines into the same signed line.
Indeed each nontrivial conditional component on a fixed direction, with the uniform bound \(q_n\to0\) in (1) of the sparse direction theorem, must be parallel to one of these two lines.
Otherwise each of its conditional lines would meet their union in at most two points, violating that bound.
The pseudovariance distance for the compatible signing tends to zero by the same rotation, so the positive separation test fails as well.
Conclusion (4) includes all the odd sizes.

## Current assessment

[Selected decision](#decision-angles-reviewed)

## Assessment history

### Decision angles-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T21:40 |
| status | open |
| reason | The proposed estimate combines the individual derivative losses and a paired observation after passing to the minimal row system. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Angles at an arbitrary scale](#statement) | Full-sequence convergence for almost sure or probability hypotheses on conditional components and the specified global transpose bounds. |
| argument | [Simultaneous scalar test](#argument) | Whole proof, including both endpoint orders, the determinant and the example. |
| support | [Residual](#residual) | Passing to a minimal row system before estimating the error terms of the other orientation. |
| support | [Directions](#directions) | Alignment of eligible conditional lines, sparse sampling and the scale cancellation. |
| support | [Bilinear coefficients](#both) | Applying (7) twice to the same observation and retaining the two individual estimates. |
| support | [Potentials](#limit) | Transpose defects on the free squares and common fixed-rank determinant. |
| support | [Example](#example) | An odd-dimensional singular denominator with angles exponentially small in the square of the matrix size. |
| support | [Moore–Penrose convention](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular samples of a fixed affine realization. |
| dependency | [independent Hermitian arrays, fixed affine realization and common flag](Yin_C_F0628_v1.md#statement) | Flag, initial normalization, array assumptions and free target. |
| dependency | [paired channel coordinates](Yin_C_F0653_v1.md#signed) | Algebraic choice of simultaneous bases without a hypothesis of exact signs on the sample. |
| dependency | [the spread and expansion (2)–(4)](Yin_C_F0669_v2.md#statement) | Spread on all input sites, sparse sources, stable expansion and aggregate condition. |
| dependency | [two conditional directions (1)](Yin_C_F0668_v1.md#statement) | Mixture and conditional scalar bounds before imposing the new angle condition. |
| dependency | [the stable scalar estimate (3)](Yin_C_F0668_v1.md#scalar) | Stable row test for individual equations and its use after passing to the observed system. |
| dependency | [the signed omissions](Yin_C_F0655_v1.md#physical) | Omitting exceptional diagonals before fixing interior labels. |
| dependency | [minimal trace system](Yin_C_F0622_v1.md#argument) | Finite equal row pair containing the trace. |
| dependency | [orbit description of the equal row pair](Yin_C_F0631_v1.md#balanced) | Spanning by normalized input words at the given substitution. |
| dependency | [the mixed-weight criterion](Yin_C_F0667_v1.md#statement) | Common finite tests with all probe identifications and individual weighted directions. |
| dependency | [the initial inverse on three groups](Yin_C_F0659_v1.md#slots) | Physical equations, raw input map and the transverse border. |
| dependency | [the entry derivative formula (5)](Yin_C_F0668_v1.md#transfer) | Scalar monomial form of entry derivatives. |
| dependency | [the simultaneous sparse sampling implication](Yin_C_F0668_v1.md#sample) | Uniform sample of the two combined directions. |
| dependency | [the conditional derivative bound](Yin_C_F0668_v1.md#conditional) | Conditional test at fixed dimension labels with no angular loss. |
| dependency | [the first paired product immediately after (S9)](Yin_C_F0653_v1.md#recovery) | Stable products realizing the common coordinate direction and its partner. |
| dependency | [weighted comparison (3)](Yin_C_F0666_v1.md#statement) | Comparison with the error on each orbit in place of exact symmetry. |
| dependency | [two singular index estimates](Yin_C_F0653_v1.md#cutoffs) | Both cutoffs on the original inverse in the algebraic paired coordinates. |
| dependency | [the single-copy estimates](Yin_C_F0627_v1.md#ordinary) | Tail and diagonal product estimates. |
| dependency | [completed middle calculation](Yin_C_F0628_v1.md#middle) | Pairing on the final common compression. |
| dependency | [the triangular repair](Yin_C_F0667_v1.md#arrays) | Rank hypotheses and the initial testing matrices. |
| dependency | [subsequence argument](Yin_C_F0664_v1.md#limit) | Exhaustion and convergence on a further subsequence. |
| dependency | [the centered bounds](Yin_C_F0510_v1.md#centering) | Centered potentials, moments and mean probabilities. |
| dependency | [the three-channel alternating realization](Yin_C_F0642_v1.md#example) | Coefficient choices, strict expansion and nonconstant type. |

### Decision angles-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T21:52 |
| status | proved |
| reason | The independent review verifies the estimates on all columns, the residual in the minimal row system and both endpoint orders without an extra loss in the angle. The aggregate conditions concern the two orientations of the physical tuple used here. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Angles at an arbitrary scale](#statement) | Full-sequence convergence for almost sure or probability hypotheses on conditional components and the specified global transpose bounds. |
| argument | [Simultaneous scalar test](#argument) | Whole proof, including both endpoint orders, the determinant and the example. |
| support | [Residual](#residual) | Passing to a minimal row system before estimating the error terms of the other orientation. |
| support | [Directions](#directions) | Alignment of eligible conditional lines, sparse sampling and the scale cancellation. |
| support | [Bilinear coefficients](#both) | Applying (7) twice to the same observation and retaining the two individual estimates. |
| support | [Potentials](#limit) | Transpose defects on the free squares and common fixed-rank determinant. |
| support | [Example](#example) | An odd-dimensional singular denominator with angles exponentially small in the square of the matrix size. |
| support | [Moore–Penrose convention](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular samples of a fixed affine realization. |
| dependency | [independent Hermitian arrays, fixed affine realization and common flag](Yin_C_F0628_v1.md#statement) | Flag, initial normalization, array assumptions and free target. |
| dependency | [paired channel coordinates](Yin_C_F0653_v1.md#signed) | Algebraic choice of simultaneous bases without a hypothesis of exact signs on the sample. |
| dependency | [the spread and expansion (2)–(4)](Yin_C_F0669_v2.md#statement) | Spread on all input sites, sparse sources, stable expansion and aggregate condition. |
| dependency | [two conditional directions (1)](Yin_C_F0668_v1.md#statement) | Mixture and conditional scalar bounds before imposing the new angle condition. |
| dependency | [the stable scalar estimate (3)](Yin_C_F0668_v1.md#scalar) | Stable row test for individual equations and its use after passing to the observed system. |
| dependency | [the signed omissions](Yin_C_F0655_v1.md#physical) | Omitting exceptional diagonals before fixing interior labels. |
| dependency | [minimal trace system](Yin_C_F0622_v1.md#argument) | Finite equal row pair containing the trace. |
| dependency | [orbit description of the equal row pair](Yin_C_F0631_v1.md#balanced) | Spanning by normalized input words at the given substitution. |
| dependency | [the mixed-weight criterion](Yin_C_F0667_v1.md#statement) | Common finite tests with all probe identifications and individual weighted directions. |
| dependency | [the initial inverse on three groups](Yin_C_F0659_v1.md#slots) | Physical equations, raw input map and the transverse border. |
| dependency | [the entry derivative formula (5)](Yin_C_F0668_v1.md#transfer) | Scalar monomial form of entry derivatives. |
| dependency | [the simultaneous sparse sampling implication](Yin_C_F0668_v1.md#sample) | Uniform sample of the two combined directions. |
| dependency | [the conditional derivative bound](Yin_C_F0668_v1.md#conditional) | Conditional test at fixed dimension labels with no angular loss. |
| dependency | [the first paired product immediately after (S9)](Yin_C_F0653_v1.md#recovery) | Stable products realizing the common coordinate direction and its partner. |
| dependency | [weighted comparison (3)](Yin_C_F0666_v1.md#statement) | Comparison with the error on each orbit in place of exact symmetry. |
| dependency | [two singular index estimates](Yin_C_F0653_v1.md#cutoffs) | Both cutoffs on the original inverse in the algebraic paired coordinates. |
| dependency | [the single-copy estimates](Yin_C_F0627_v1.md#ordinary) | Tail and diagonal product estimates. |
| dependency | [completed middle calculation](Yin_C_F0628_v1.md#middle) | Pairing on the final common compression. |
| dependency | [the triangular repair](Yin_C_F0667_v1.md#arrays) | Rank hypotheses and the initial testing matrices. |
| dependency | [subsequence argument](Yin_C_F0664_v1.md#limit) | Exhaustion and convergence on a further subsequence. |
| dependency | [the centered bounds](Yin_C_F0510_v1.md#centering) | Centered potentials, moments and mean probabilities. |
| dependency | [the three-channel alternating realization](Yin_C_F0642_v1.md#example) | Coefficient choices, strict expansion and nonconstant type. |
| review | [Independent review](../audits/reviews/Yin_R_F0676_v1.md#finding) | Independent review of convergence at angles controlled by the transpose defect. |
