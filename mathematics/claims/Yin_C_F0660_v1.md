---
author: Yin
---

# Changing the two kernel equations on a reducible numerator

<a id="statement"></a>
## Row and column changes of the smaller border

Consider [the Moore–Penrose convention](../tasks/Yin_T_F0012_v4.md#axis-b-operators) under [the joint flag and array hypotheses](Yin_C_F0628_v1.md#statement), including (L-off), (D-trunc), arbitrary couplings over sizes and injectivity of \(Q(s)\).
Put
\[
             M_z=\begin{pmatrix}D_{\rm out}-z&C\\ B&Q\end{pmatrix},
                      \qquad R=D_{\rm out}-C Q^\dagger B .
\]
Write \(p=m+q\) for the order of \(M_z\), \(m\) for the output order, \(q\) for the order of \(Q\), \(J\) for the insertion of the denominator outputs and \(P=J^*\) for extraction of the denominator inputs.
Take a fixed strict flag of \(M_z\) over a finite extension of the level field.
Allow arbitrary fixed multiplicities.
Use the following fixed affine data on the original letters.

Take two fixed square affine pencils \(N_L,N_R\) of orders \(q_L,q_R\), independent of \(z\) and injective at the free tuple.
At each finite Hermitian tuple suppose
\[
        \dim\ker N_L=\dim\ker N_R^*=\dim\ker Q=k .
\]
Write \(U,V\) for basis matrices of \(\ker N_L,\ker N_R^*\), respectively, and take \(D_L,D_K^*\) with columns bases of \(J\ker Q^*,P^*\ker Q\).
These bases are level independent.
Require fixed channel matrices \(F_L,F_R,F_{RL}\) affine in the letters over \(\mathbb C(z)\) satisfying the following identity at each such tuple, away from the finite level exclusions of the fixed coefficients,
\[
 \begin{pmatrix}
         M_z&-F_L U\\-V^*F_R& V^*F_{RL}U
 \end{pmatrix}
 =
 \begin{pmatrix}I&0\\ Z_R&I\end{pmatrix}
 \begin{pmatrix}M_z&-D_L\\-D_K&0\end{pmatrix}
 \begin{pmatrix}I&Z_L\\0&I\end{pmatrix}.                              \tag{1}
\]
Here \(Z_L,Z_R^*\) have \(pn\) rows and \(k\) columns.
Their images for all regular levels must be in a common level-independent space of dimension \(O(k)\).
Use measurable choices of the bases and that space depending only on the tuple.
For example any fixed finite sums of fixed images times rational level coefficients satisfy the dimension requirement.
There is no norm bound on either change of variables.
At \(k=0\) the identity is automatic.
The [literal kernel representations (9)](Yin_C_F0643_v1.md#reduction) give the special case of zero changes of variables with \(F_L=J B_L,\ F_R=B_RP,\ F_{RL}=0\).

Use the physical pencil and coefficients
\[
       H=\begin{pmatrix}
           N_L&0&0\\-F_L&M_z&0\\ F_{RL}&-F_R&N_R
          \end{pmatrix},\qquad H=H_0'+\sum_{j>0} H_j W_j,
               \qquad a=q_L+p+q_R .                                  \tag{2}
\]
Here the order of the three displayed groups is left, middle, right.
Use the reverse order for the upper triangular flag.
Assume one of the following conditions, on the full sequence or on a deterministic subsequence.

1. Assume [pairwise separation](Yin_C_F0647_v1.md#statement) on the nonconstant strict types of the numerator.
   For each such type choose a marked letter \(*\) active on it with
   \[
                   \operatorname{rank} H_*=
                        \sum_{a}m_a\operatorname{rank} M^a_* ,        \tag{R}
   \]
   using all nonconstant types in this sum with their multiplicities.
   This tests the **entire** coefficient of the changed pencil, even when the letter occurs in the two outer blocks or the off-diagonal entries.
2. Use the same marked rank condition and the [signed hypotheses](Yin_C_F0655_v1.md#statement) on the letters used, permitting the indicated diagonal exceptions.
   Use one mark for each orbit of nonconstant types under signed transpose.

There are [further versions](#options) allowing the other matching tests on the new tuple.
Then almost surely
\[
             \mu_{R(W)}\Longrightarrow
                   \mu^{\rm Br}_{D_{\rm out}(s)-C(s)Q(s)^{-1}B(s)} .   \tag{W}
\]
Use eigenvalue weights \(1/(mn)\), normalized free channel trace and affiliated inverse.
The means converge weakly and the potentials centered by their unit disk means converge locally in every finite power almost surely and in all positive finite moments of the corresponding disk norm errors.
The changes in the kernel equations need no norm bound.
We also give a [version restricted by size indicators](#indicator).

<a id="argument"></a>
<a id="shearproof"></a>
### The determinant, inverse and marked coefficient

Use (2) in place of the unbordered system and add the rank-\(k\) Gaussian border in the first row and last column as in [the reduction argument](Yin_C_F0643_v1.md#reduction).
The border has the form \(U_b V_b^*\) with independent Gaussian columns transverse to \(\operatorname{ran} N_L\) and to \((\ker N_R)^\perp\), respectively.
Write \((r,c,u)\) for the unknowns in these three groups.
For a pure middle source \(f\), projection of the first row onto \(\ker N_L^*\) gives \(V_b^*u=0\) and \(r=U t\).
The last row has a solution precisely when \(V^*(-F_R c+F_{RL}U t)=0\), and the prescribed condition on \(u\) makes that solution unique.
Thus \((c,t)\) solves the system on the left of (1) with source \((f,0)\).
The same elimination works for arbitrary right sides, with the transverse equations first determining \(V_b^*u\) and the component of \(r\) complementary to \(\ker N_L\).
The remaining coordinate of \(u\) in \(\ker V_b^*\) is recovered from the projection of the last row onto \(\operatorname{ran}N_R\) after solving for \(c,t\).
These two eliminated squares use only the border and the two diagonal pencils, hence their determinants are independent of \(z\) and nonzero.
The determinant of the left side in (1) is the determinant of the middle matrix on the right, since both triangular multipliers have unit determinant.
The latter determinant is a nonzero constant times \(\det(R-z)\) by the [smaller border calculation](Yin_C_F0644_v1.md#middleonly), allowing arbitrary basis changes and signs on the border.
This proves the required determinant formula.

Write the inverse of that smaller bordered matrix as \(\left(\begin{smallmatrix}G_z&B'\\ C'&D'\end{smallmatrix}\right)\).
Here \(G_z\) is the original constrained middle inverse as in [the two middle equations](Yin_C_F0621_v1.md#border).
Inverting the two triangular multipliers gives for the new pure middle inverse
\[
                       G_z-Z_L C'-B' Z_R+Z_LD'Z_R .                    \tag{3}
\]
Discard the individual site images of the space in (1) and their conjugates on both sides.
This removes all three added terms at cost \(O(k)\).
Use also the channel images of \(\ker N_L,\ker N_R^*\), the images of both original kernels, the ordinary omissions and the reserved sites in the exclusions.
The added dimensions are \(o(n)\) since \(k=o(n)\) almost surely by free injectivity, and the total channel orders are fixed.

<a id="bases"></a>
## The same flag in the two systems

We check compatibility of the flag used for recovery with the flag used for the final cutoff.
Start with the same strict flag and diagonal changes on the two copies of \(M_z\), one in the original three groups and one in (2).
Construct the [common units](Yin_C_F0628_v1.md#units) for the nonconstant types on the direct sum of these two systems, in each of the input and output algebras.
Use one substitution invertible on both systems by intersection of the determinant open sets after a common amplification.
Every algebra word preserves the direct summands and has identical middle diagonal blocks, since both systems are upper triangular and those blocks in the original generators are identical.
This also holds for the lifted coordinate idempotents and the corrected units, by their polynomial constructions.
Applying the lifted idempotents to the original basis vectors and then applying the units therefore induces identical basis changes on the two middle groups.
The final normalization of a selected multiplicity entry also agrees, since the two selected matrices are identical on the two summands and the normalization is by their inverses.
Restricting to either summand gives the required pure units for it.
In particular the [original fixed cutoff](Yin_C_F0639_v1.md#statement) is available in precisely this common middle flag.
Here the final pairing of a designated noise entry uses an entry of a nonconstant type in the middle, so it involves just the two identical middle submatrices.

In the signed option do this instead with [the simultaneous signed changes](Yin_C_F0653_v1.md#signed) on the direct sum of the two systems, using the same signed pair representatives in their respective middle blocks.
Again the initial coordinate projections, inter-coordinate lifts, transposition with exchange of the two orientations and the inverses of the corner matrices restrict to identical middle submatrices.
In more detail the exchange is taken in each of the two systems separately.
Use the same auxiliary entry of the inverse substitution when choosing the two maps by sandwiching between the common units.
The middle blocks of the inverse substitutions agree by triangularity.
Their selected plus matrices \(T_a\) in (S8) there are therefore identical on the two systems.
They act separately on each system in the last input change, and the corresponding transposed output changes also agree in the middle.
All stable word expressions on restriction to either summand are still stable word expressions.
Thus [both singular index estimates](Yin_C_F0653_v1.md#cutoffs) on the **original** system apply in these middle coordinates for the signed case.
Only the original copies count in the final determinant.
No assertion about a cutoff for a new Moore–Penrose realization is required.

For the marked variation use just the new system and its changes, written henceforth in upper triangular order.
Put
\[
                        X=I^* J_0^* G J_0 I,
\]
where \(I\) inserts the \(O_1\) site list, \(J_0\) the nonconstant positions of the changed middle group, and \(G\) is the new bordered inverse in these coordinates.
This is the [initial convention without projection summands](Yin_C_F0655_v1.md#unprojected).
For \(G J_0 I f\), undoing the equation changes gives zero source in the \(N_L\) group.
Thus the border vanishes on the solution by projecting there, and the physical equations have just the sitewise raw middle inputs in the changed coordinates.
This also holds for transpose sources in the reverse order, using the opposite transversality.
In the original coordinates the possible additional source on the \(N_R\) group is perpendicular to \(\ker N_R^*\) after the stated final exclusions, since each component is a fixed channel combination over the level field.
It then has no effect on the middle solution.
The only additional term when extracting from the changed middle input comes from \(\ker N_L\), removed by the final exclusions.
Consequently (3) on the compressed space agrees with the [original completed compression](Yin_C_F0628_v1.md#middle) in the common middle bases.
The initial rank condition follows as in [the complementary calculation](Yin_C_F0647_v1.md#probes), since the final compression has nullity \(o(n)\) and changes only \(o(n)\) ranks.
For the original physical pencil used to obtain this rank statement, the constant principal blocks are unchanged.

The entries of \(H\) and its changes have only bounded degree over the fixed generators.
The determinant, the adjugate and the products of boundedly many entries used in the height and rank tests have polynomial expression degree \(O(n)\) after clearing denominators.
Choose the same clearing factors for all the members of a comparison and use them for both heights with the appropriate power.
Thus their pointwise ratios and their comparisons at the specified point are unchanged.
The unbordered system has nullity \(o(n)\) on regular levels by the two outer pencils and the original middle rank bound, and replacing exact signs at the omitted diagonal exceptions costs only \(o(n)\) rows.

<a id="directions"></a>
## Matching at the full coefficient rank of the diagonal copies

For a mark satisfying (R), use [the inverse of the selected minor](Yin_C_F0647_v1.md#support) on the new separated system.
The same proof supplies a map \(K\) supported on the selected rows and columns in the output-to-input actions, with
\[
                               H_* K H_*=H_* .
\]
Indeed the upper triangular minor uses only the full diagonal minors on the active nonconstant types and has full rank in the entire coefficient.
On each type a common matrix combination gives the inverse of its diagonal minor on all copies.
In the product on the selected input coordinates remove the strictly upper triangular remainder by a finite geometric sum.
All these maps are in the spaces generated by the nonconstant selectors.
For the transpose use the transposed construction.
The two simultaneous prescriptions on these selectors are valid by [the two-orientation calculation](Yin_C_F0647_v1.md#prescription) with identity drives.
In detail, for that proof with arbitrary channels at the drive, put the identity in the drive slot as in [the restricted-ideal argument](Yin_C_F0643_v1.md#fewer).
Each selected simple quotient is nonconstant because its ideal is generated by those nonconstant selectors.
There is no sign condition on the constant factors in this application.
The last prescribed map in the second directions is also one of the common units on these types.

For the signed version let \(N\) be the two-orientation tuple of the new \(H\).
Use the argument for [the rank condition (4)](Yin_C_F0655_v1.md#actions) on \(N_*\), of rank twice that in (R).
All selected corners are on the middle copies and their signed transpose partners.
This gives a **single** simultaneous \(K\) on the combined tuple, in its stable output-to-input space and with \(N_* K N_*=N_*\).
The marked coefficient need not be supported on the middle group.
The [two linked observations](Yin_C_F0653_v1.md#mixed) use the actual full solutions in both orientations, with the same marked coefficient in the primary and secondary sites.
The corresponding recovery multipliers are in the normalized algebras of the new tuple by the common construction above.

Use [the selection of the actual solution stacks](Yin_C_F0643_v1.md#sites) for the first directions, before the second site choice.
The site entries have bounded width and level expression degree \(O(n)\) after multiplying by the determinant and clearing fixed factors.
At each passing site put \(S_i=\sum_\nu c_{i\nu}S_{h_\nu}\) in that argument.
Use \(c_{i\nu}K\) for the first primary axes of the chosen color, at site \(h_\nu\), and the corresponding prescription on the opposite orientation.
The displayed generalized inverse identities give both required first equations, on all the indicated solution columns.
As in [the full matching calculation](Yin_C_F0643_v1.md#matching), the number of columns may be any fixed one, the direction cost is at most \(e^{g_1/30}\) with \(g_1=n/(\log n)^6\), and one can kill the extra row in the homogeneous first equations.
The first kernel uses the full coefficient, independently of the chosen combinations.

We specify the remaining interfaces in the probability proof.
All changes are changes in the affine coefficients of (2).
Keep \(k\) fixed in selecting the cubes and the alternative members, at a cost at most \(qn+1\) for this label.
The same transverse Gaussian border is then used on the entire selection.
For the prescription tests only the two independent full border lists are added to the omitted columns.
The rank and the ordinary equations are available as shown above, with the fixed meromorphic coefficients bounded on the regular compact sets.
The required selection over all placements in a polynomial uses the bounded number of first sites just described and the separate second sites of [the joint matching with several primary lists](Yin_C_F0649_v1.md#colors).
In particular the first lists can all use the one chosen color.
One may take the [single product of cubes](Yin_C_F0643_v1.md#selection) with these fixed counts, and the degree of the change in each normalized cofactor polynomial is bounded by twice the order of the physical pencil times the number of primary sites times the number of factors.
This gives the [same ordered subtraction and relative polynomial test](Yin_C_F0648_v1.md#polynomials), using the initial matrix \(X\) for the height norm.
For ordinary recovery the sitewise force is precisely the raw input on the nonconstant channels modulo the omitted ranges, and the stable multipliers recover their physical components without further projection.
Consequently [the common weighted estimate](Yin_C_F0648_v1.md#weights) and [the reversal](Yin_C_F0648_v1.md#dual) give the first derivatives for either endpoint in the separated version.
The [trace powers](Yin_C_F0650_v1.md#trace) then use the original fixed rank.
For the signed version the same slot and degree checks apply to [the signed selection](Yin_C_F0655_v1.md#selection).
Its [weighted operators](Yin_C_F0655_v1.md#transfer) and the [shared variables](Yin_C_F0655_v1.md#interpolation) use just the two orientations of (2), ordinary letters in the prescribed signs and the same raw sitewise sources.
They give the derivative hypotheses of [the paired determinant test](Yin_C_F0654_v1.md#statement), including the repeated-variable norms.
In each case use the final exclusions already specified, taking common conjugation-invariant exclusions and even remaining site dimension in the signed case.
Thus the final determinant comparisons on the original inverse, [unrestricted](Yin_C_F0628_v1.md#statement) or [with transpose constraints](Yin_C_F0651_v1.md#statement), give (W).
The mean and centered assertions follow from [the centered kernel bound](Yin_C_F0510_v1.md#centering) and bounded convergence.

<a id="options"></a>
## Other tests on the changed tuple

One may replace (R) in the signed case by [the single-list channel test (3)](Yin_C_F0655_v1.md#actions) on the two orientations of (2).
It suffices separately for each chosen mark.
In the separated case one may replace (R) by the [left multiples test (4)](Yin_C_F0643_v1.md#actions) on (2) in both orientations, with pairwise separation on all the noisy strict types there.
For both, at the selected sites prescribe \(c_{i\nu}K_j\) on a separate first list of color \(j\) for each required color.
Summing gives the same matching identities with no other changes.
The [prescription for the full stable ideal](Yin_C_F0659_v1.md#stacks) uses precisely the latter separation condition in the two-list case, or the combined signs in the single-list case.

Alternatively one may dispense with (R) and both left multiples tests if using [the concentration and phase hypotheses](Yin_C_F0659_v1.md#statement) for the corresponding orientation or orientations of (2).
The proof uses the reproduction of the actual solution stacks, which is applicable here.
Indeed without the projection summands the unbordered equations on the original sites have the same forcing by the pure nonconstant selectors, with the original common mask.
These selectors are in the stable output ideal by construction.
Under the diagonal exception option the equations use all the inputs and only the required ordinary target rows as in [the one-step version](Yin_C_F0657_v1.md#partial).
All these facts hold with the actual coefficients of (2), even with its strictly off-diagonal terms depending on the level.
The same degree estimates apply to all the stacks used for [the new primary pool](Yin_C_F0659_v1.md#second), and the rest of the preceding transfers still use the common middle flag for the final cutoff.
This proves (W) in these cases as well.

<a id="indicator"></a>
## Identities on selected sizes

The equality of kernel dimensions and (1) need only hold on measurable events of the single-size data, with measurable choices of bases and exceptional spaces.
The identity may be required almost everywhere in the level on the events.
It suffices that the two added images belong there to a common level-independent space of dimension \(o(n)\) almost surely along the selected sizes.
In this version take the errors in all statements multiplied by the size indicator, with this multiplication before any expectations.
There is no conditioning of the laws on the events.

Indeed the determinant identity and agreement on the final compression are identities between rational functions after using the eliminations, so agreement almost everywhere suffices.
The selectors and rank or action hypotheses on the coefficients are unchanged.
Take the fixed cutoff on the original system, with zero extra spaces off the indicated events.
Use the [size-indicator argument](Yin_C_F0644_v1.md#recovery) on the new system.
Impose the dimension and kernel conditions and the actual size event in the joint event of disk failure with goodness, before selecting any comparisons.
The unbordered ordinary equations and the prescribed rank tests are used as simultaneous implications without conditioning on that event.
All retained members and alternatives have the required dimensions and formulas, and the same exact label \(k\) can be retained as above.
The integrations and the final determinant comparison therefore give the pathwise conclusion on the selected sizes, and the centered bounds give the stated moment version.

## Current assessment

[Selected decision](#decision-shears-reviewed)

## Assessment history

### Decision shears-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T20:07 |
| status | open |
| reason | Two triangular changes preserve the bordered determinant and modify the middle inverse only on sublinear images. Independent inspection of the resulting matching conditions is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Changing the border](#statement) | Two changes on the smaller kernel equations, rank condition (R) and convergence (W) in the two regimes. |
| argument | [Determinant and inverse](#argument) | Whole proof for arbitrary multiplicities, including the other matching tests and restriction to size events. |
| support | [Common flag](#bases) | Simultaneous basis changes and agreement of the final compressions. |
| support | [Marked directions](#directions) | Inverting a marked minor on all active copies and the subsequent scalar tests. |
| support | [Variants](#options) | Replacing (R) by the full coefficient action or the concentration test on the changed tuple. |
| support | [Size events](#indicator) | Conditions imposed on sampled sizes, with error multiplied by the indicator. |
| support | [the Moore–Penrose convention](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Full-sequence regularized convergence. |
| dependency | [unrestricted](Yin_C_F0628_v1.md#statement) | Joint hypotheses, unrestricted comparison and Brown target. |
| dependency | [the reduction argument](Yin_C_F0643_v1.md#reduction) | Literal kernel representations, elimination with the rank-k border and its transversality. |
| dependency | [pairwise separation](Yin_C_F0647_v1.md#statement) | Pairwise separation of the designated nonconstant types. |
| dependency | [signed hypotheses](Yin_C_F0655_v1.md#statement) | Off-diagonal signs with diagonal exceptions for the original active letters. |
| dependency | [smaller border calculation](Yin_C_F0644_v1.md#middleonly) | Smaller border determinant for the Moore–Penrose convention. |
| dependency | [the two middle equations](Yin_C_F0621_v1.md#border) | Original middle inverse and its equations. |
| dependency | [common units](Yin_C_F0628_v1.md#units) | Upper triangular bases in both systems simultaneously. |
| dependency | [original fixed cutoff](Yin_C_F0639_v1.md#statement) | Singular index for the original flag in these bases. |
| dependency | [the simultaneous signed changes](Yin_C_F0653_v1.md#signed) | Signed common coordinate maps with the two orientations tied. |
| dependency | [both singular index estimates](Yin_C_F0653_v1.md#cutoffs) | Fixed and logarithmic singular indices in the signed flag. |
| dependency | [initial convention without projection summands](Yin_C_F0655_v1.md#unprojected) | The initial inverse with no oblique projections. |
| dependency | [original completed compression](Yin_C_F0628_v1.md#middle) | Removing the level-independent images of added sources and outputs. |
| dependency | [the complementary calculation](Yin_C_F0647_v1.md#probes) | Nullity after restriction to the nonconstant channels. |
| dependency | [the inverse of the selected minor](Yin_C_F0647_v1.md#support) | Generalized inverse on a marked rank minor. |
| dependency | [the two-orientation calculation](Yin_C_F0647_v1.md#prescription) | Prescription for the selected nonconstant classes. |
| dependency | [the restricted-ideal argument](Yin_C_F0643_v1.md#fewer) | Identity drives restricted to the designated ideals. |
| dependency | [the single-list channel test (3)](Yin_C_F0655_v1.md#actions) | Rank argument and the optional full action condition in the signed case. |
| dependency | [two linked observations](Yin_C_F0653_v1.md#mixed) | Preserving both terms in the mixed insertion. |
| dependency | [the selection of the actual solution stacks](Yin_C_F0643_v1.md#sites) | Common primary rows for all the actual solutions. |
| dependency | [the full matching calculation](Yin_C_F0643_v1.md#matching) | The homogenized matching kernel for both orientations. |
| dependency | [the joint matching with several primary lists](Yin_C_F0649_v1.md#colors) | Selection of the two kinds of primary lists. |
| dependency | [single product of cubes](Yin_C_F0643_v1.md#selection) | Cube loss and common primary choices. |
| dependency | [same ordered subtraction and relative polynomial test](Yin_C_F0648_v1.md#polynomials) | Derivative of a polynomial in the projected inverse with cofactor normalization. |
| dependency | [the common weighted estimate](Yin_C_F0648_v1.md#weights) | Uniform estimate for weights chosen after the observations. |
| dependency | [the reversal](Yin_C_F0648_v1.md#dual) | First variation with the opposite endpoint restricted. |
| dependency | [trace powers](Yin_C_F0650_v1.md#trace) | Reduction to boundedly many powers of one common perturbation. |
| dependency | [the signed selection](Yin_C_F0655_v1.md#selection) | Joint signed tests on the common pool. |
| dependency | [weighted operators](Yin_C_F0655_v1.md#transfer) | Estimates on the scalar combination in the two orientations. |
| dependency | [shared variables](Yin_C_F0655_v1.md#interpolation) | Recovery when a physical variable contributes in either role. |
| dependency | [the paired determinant test](Yin_C_F0654_v1.md#statement) | Derivative criterion and nonzero norm of the testing determinants. |
| dependency | [with transpose constraints](Yin_C_F0651_v1.md#statement) | Potential comparison preserving the diagonal transpose identities. |
| dependency | [the centered kernel bound](Yin_C_F0510_v1.md#centering) | Centered local estimates for the expected errors. |
| dependency | [left multiples test (4)](Yin_C_F0643_v1.md#actions) | Optional stable action hypothesis on all the channel positions. |
| dependency | [prescription for the full stable ideal](Yin_C_F0659_v1.md#stacks) | Prescription on all noisy types, including noisy constant factors. |
| dependency | [the concentration and phase hypotheses](Yin_C_F0659_v1.md#statement) | Concentration and phase options for actual column reproduction. |
| dependency | [the one-step version](Yin_C_F0657_v1.md#partial) | Dropping the diagonal condition and handling exceptions in the signed equations. |
| dependency | [the new primary pool](Yin_C_F0659_v1.md#second) | Widths and selection for a pool containing enough of the original sites. |
| dependency | [size-indicator argument](Yin_C_F0644_v1.md#recovery) | Application on selected sizes without conditioning the array. |

### Decision shears-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T20:16 |
| status | proved |
| reason | The independent review verifies the determinant and inverse identities, common bases, both transfers and the unconditional indicator version. The rank equality removes the marked coefficients of the outer diagonal blocks. The signed hypotheses include every active letter of (2). |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Changing the border](#statement) | Two changes on the smaller kernel equations, rank condition (R) and convergence (W) in the two regimes. |
| argument | [Determinant and inverse](#argument) | Whole proof for arbitrary multiplicities, including the other matching tests and restriction to size events. |
| support | [Common flag](#bases) | Simultaneous basis changes and agreement of the final compressions. |
| support | [Marked directions](#directions) | Inverting a marked minor on all active copies and the subsequent scalar tests. |
| support | [Variants](#options) | Replacing (R) by the full coefficient action or the concentration test on the changed tuple. |
| support | [Size events](#indicator) | Conditions imposed on sampled sizes, with error multiplied by the indicator. |
| support | [the Moore–Penrose convention](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Full-sequence regularized convergence. |
| dependency | [unrestricted](Yin_C_F0628_v1.md#statement) | Joint hypotheses, unrestricted comparison and Brown target. |
| dependency | [the reduction argument](Yin_C_F0643_v1.md#reduction) | Literal kernel representations, elimination with the rank-k border and its transversality. |
| dependency | [pairwise separation](Yin_C_F0647_v1.md#statement) | Pairwise separation of the designated nonconstant types. |
| dependency | [signed hypotheses](Yin_C_F0655_v1.md#statement) | Off-diagonal signs with diagonal exceptions for the original active letters. |
| dependency | [smaller border calculation](Yin_C_F0644_v1.md#middleonly) | Smaller border determinant for the Moore–Penrose convention. |
| dependency | [the two middle equations](Yin_C_F0621_v1.md#border) | Original middle inverse and its equations. |
| dependency | [common units](Yin_C_F0628_v1.md#units) | Upper triangular bases in both systems simultaneously. |
| dependency | [original fixed cutoff](Yin_C_F0639_v1.md#statement) | Singular index for the original flag in these bases. |
| dependency | [the simultaneous signed changes](Yin_C_F0653_v1.md#signed) | Signed common coordinate maps with the two orientations tied. |
| dependency | [both singular index estimates](Yin_C_F0653_v1.md#cutoffs) | Fixed and logarithmic singular indices in the signed flag. |
| dependency | [initial convention without projection summands](Yin_C_F0655_v1.md#unprojected) | The initial inverse with no oblique projections. |
| dependency | [original completed compression](Yin_C_F0628_v1.md#middle) | Removing the level-independent images of added sources and outputs. |
| dependency | [the complementary calculation](Yin_C_F0647_v1.md#probes) | Nullity after restriction to the nonconstant channels. |
| dependency | [the inverse of the selected minor](Yin_C_F0647_v1.md#support) | Generalized inverse on a marked rank minor. |
| dependency | [the two-orientation calculation](Yin_C_F0647_v1.md#prescription) | Prescription for the selected nonconstant classes. |
| dependency | [the restricted-ideal argument](Yin_C_F0643_v1.md#fewer) | Identity drives restricted to the designated ideals. |
| dependency | [the single-list channel test (3)](Yin_C_F0655_v1.md#actions) | Rank argument and the optional full action condition in the signed case. |
| dependency | [two linked observations](Yin_C_F0653_v1.md#mixed) | Preserving both terms in the mixed insertion. |
| dependency | [the selection of the actual solution stacks](Yin_C_F0643_v1.md#sites) | Common primary rows for all the actual solutions. |
| dependency | [the full matching calculation](Yin_C_F0643_v1.md#matching) | The homogenized matching kernel for both orientations. |
| dependency | [the joint matching with several primary lists](Yin_C_F0649_v1.md#colors) | Selection of the two kinds of primary lists. |
| dependency | [single product of cubes](Yin_C_F0643_v1.md#selection) | Cube loss and common primary choices. |
| dependency | [same ordered subtraction and relative polynomial test](Yin_C_F0648_v1.md#polynomials) | Derivative of a polynomial in the projected inverse with cofactor normalization. |
| dependency | [the common weighted estimate](Yin_C_F0648_v1.md#weights) | Uniform estimate for weights chosen after the observations. |
| dependency | [the reversal](Yin_C_F0648_v1.md#dual) | First variation with the opposite endpoint restricted. |
| dependency | [trace powers](Yin_C_F0650_v1.md#trace) | Reduction to boundedly many powers of one common perturbation. |
| dependency | [the signed selection](Yin_C_F0655_v1.md#selection) | Joint signed tests on the common pool. |
| dependency | [weighted operators](Yin_C_F0655_v1.md#transfer) | Estimates on the scalar combination in the two orientations. |
| dependency | [shared variables](Yin_C_F0655_v1.md#interpolation) | Recovery when a physical variable contributes in either role. |
| dependency | [the paired determinant test](Yin_C_F0654_v1.md#statement) | Derivative criterion and nonzero norm of the testing determinants. |
| dependency | [with transpose constraints](Yin_C_F0651_v1.md#statement) | Potential comparison preserving the diagonal transpose identities. |
| dependency | [the centered kernel bound](Yin_C_F0510_v1.md#centering) | Centered local estimates for the expected errors. |
| dependency | [left multiples test (4)](Yin_C_F0643_v1.md#actions) | Optional stable action hypothesis on all the channel positions. |
| dependency | [prescription for the full stable ideal](Yin_C_F0659_v1.md#stacks) | Prescription on all noisy types, including noisy constant factors. |
| dependency | [the concentration and phase hypotheses](Yin_C_F0659_v1.md#statement) | Concentration and phase options for actual column reproduction. |
| dependency | [the one-step version](Yin_C_F0657_v1.md#partial) | Dropping the diagonal condition and handling exceptions in the signed equations. |
| dependency | [the new primary pool](Yin_C_F0659_v1.md#second) | Widths and selection for a pool containing enough of the original sites. |
| dependency | [size-indicator argument](Yin_C_F0644_v1.md#recovery) | Application on selected sizes without conditioning the array. |
| review | [Independent review](../audits/reviews/Yin_R_F0664_v1.md#finding) | Independent review of the two triangular changes in the bordered equations and all stated variants. |
