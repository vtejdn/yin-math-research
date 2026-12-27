---
author: Yin
---

# Recovery on the base member with arbitrary constant factors of the denominator

<a id="statement"></a>
## Both estimates without a noise hypothesis on the auxiliary factors

In [the simultaneous recovery of three observations](Yin_C_F0684_v1.md#statement) for [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators), drop the requirement that every strict factor of \(Q\) have a nonzero noise.
Retain the other hypotheses, including the nonconstant strict numerator \(M_z\), the compatible signs and the vanishing phase distance, the two gauges, the fitted drift and the bounded shifted selector.
Use the same [shifted coordinate conventions](Yin_C_F0682_v1.md#statement), now allowing the outside groups to have noiseless diagonal factors.
Such a scalar factor can always be normalized to have drift one.
Then (3) and (4) of the simultaneous recovery hold unchanged, including the dimensions, all compact and sample uniformities, and the allowance for masked probes in (3).

In particular, for either equation column \(x^\pm\) at the base, let \(v_\pm\) be its middle input and \(s_\pm\) its measured scalar, the row \(i\) of the middle output of the marked noise coefficient on that column.
The observations
\[
                   (s_++s_-,\,\zeta s_+,\,\zeta s_-)
\]
give the three targets
\[
                   (v_++\tau v_-,\,\zeta v_+,\,\zeta v_-).
\]
Here \(\tau\) is the common transpose sign, \(\zeta=\min(1,e_*+h_*)\) is the level-independent numerical weight, and the ordinary equations have the stated translations and source hypotheses of the simultaneous recovery.
The assertion concerns recovery at the base, with no claim on the existence of the two response lists at an alternative.

We prove the requisite deterministic bounds as well.
Use the same three reduced and enlarged systems as in the shifted coordinate calculation, replacing each application of the finite equations by [the extension allowing noiseless factors](Yin_C_F0686_v1.md#statement).
For an enlarged system \(B^\bullet\), \(\bullet=+,-,c\), let \(P_\bullet,Q_\bullet\) denote the input and output quotient maps (2) there.
These projections are in channel coordinates, distinct from the physical site projections and the denominator \(Q\).
Use \(H^\pm\) for the separate reduced systems and \(H^c\) for the pair with the shifted and corrected minus drift, \(y_\pm\) for the separate reduced inputs, and \(F_\bullet,E_\bullet\) for the maps to \(B^\bullet\).
The coefficient and observation identities hold before quotienting.
For a bound \(h\) in (1) of the shifted coordinate calculation one has
\[
 \begin{split}
 \|y_\pm\|&\le C\|P_\pm F_\pm y_\pm\|,\qquad
                  \|g_\pm\|\le C\|Q_\pm E_\pm g_\pm\|,\\
 \|F_c y\|&\le C\big(\|P_c F_c y\|+h\|y\|\big),\\
 \|E_c g\|&\le C\big(\|Q_c E_c g\|+h\|g\|\big),                       \tag{1}\\
 v_++\tau v_-&=L_c F_c y+R_c y,\qquad
                             \|L_c\|\le C,\quad\|R_c\|\le C h ,
 \end{split}
\]
for arbitrary \(y=(y_+,y_-)\) and reduced output vectors \(g=(g_+,g_-)\).
The reduced outputs here may have arbitrary size.
For the probabilistic application \(h\le C\zeta\).
The third estimate in (1) is needed because the first finite test still uses the full equation error.

<a id="argument"></a>
<a id="reductions"></a>
## Reduction before taking any quotient

Take the [individual row spaces](Yin_C_F0682_v1.md#rows) \(V=b_1\mathscr R,\ W=b_1\mathscr L\), with \(b_1\) extraction of middle coordinate one and \(\mathscr R,\mathscr L\) the normalized input and output algebras of the fixed orientation.
In this paragraph \(W\) denotes a row space.
The argument identifying them with \(b_1\mathscr Q,b_1\mathscr T\), respectively, uses the pure middle units and an active mark on the middle only.
These units are available by [the simultaneous action (S4)](Yin_C_F0653_v1.md#signed), with no noise hypothesis on outside factors.
The substitution and inverse preserve the tail spaces in their respective directions.
Thus one again obtains equal row dimensions on each factor, and strictness gives a full or zero contribution there.
This argument applies to a scalar with nonzero drift and no noise as well.
Consequently the surjections to \(y_\pm=(v_\pm,t_\pm)\) and their output counterparts exist with the same bounds and with the surviving constant diagonal factors, allowing such scalars.
The top equation coefficients are the same as in the shifted coordinate calculation.

The [trace conversion](Yin_C_F0682_v1.md#words) uses no lower noise hypothesis.
Use the enlarged systems with scalar additions as stated above.
They still have the full coefficient and observation identities.
The [common shift and correction](Yin_C_F0682_v1.md#common) also use just the top blocks and bounded maps.
In particular the correction on the minus middle drift has norm \(O(h)\) and all lower shifts leave a noiseless tuple unchanged.
All three enlarged systems are square upper triangular with invertible matrix substitutions at the same fixed auxiliary order, after the usual choice of order, finite exclusions and compact neighborhoods.
The [extraction by common input words](Yin_C_F0682_v1.md#error) applies before quotienting and gives the last identity of (1).
Indeed the selector words are evaluated on the two shifted systems, passed through the surjections, and only then changed by the \(O(h)\) drift correction.
They pass to \(B^c\) by the full coefficient identities.
This argument uses bounded substitutions and words, without any condition on the common noise kernel of \(B^c\).

<a id="vanishing"></a>
## Which words kill the discarded inputs

Use the [successive kernels](Yin_C_F0686_v1.md#successive) of any \(B=B^\bullet\), denoted by \(N_a\), stabilizing at \(N=N_b,\ b=\dim B\).
If \(U_B=\sum_{j\ge0}B_j\otimes U_j,\ U_0=I\) is one of the invertible substitutions, it maps the amplification of \(N_a\) onto the amplification of \(B_0N_a\).
Indeed the inclusion follows from \(B_jN_a\subseteq B_0N_{a-1}\) for \(a\ge1,\ j>0\), and the dimensions agree.
Thus \(U_B^{-1}(B_j\otimes E)\) for any auxiliary unit \(E\) preserves the filtration and lowers its index by one for \(j>0\).
The assertions persist when a common shift is added to the drift of the tuple in forming the substitution and generators, since the drift then still takes \(N_a\) into \(B_0N_a\) and the substituted matrix stays invertible.
In particular every normalized input word containing at least \(b\) noises kills \(N\).
This also holds for products of channel entries of such generators with at least \(b\) noise occurrences in total, since taking auxiliary entries preserves each channel inclusion.

For the individual systems, the argument after the trace conversion expresses each coordinate row of \(y_\pm\) as \(\ell_\pm\) times a sum of words on \(B^\pm\) applied to \(F_\pm y_\pm\).
One can require at least \(\dim B^\pm\) noises in each word.
Indeed in the fixed physical coordinates the first operation on the current measured row is right multiplication by a fixed pure middle input unit with a nonzero coefficient in that row.
The unit belongs to **every** power of the input noise ideal by (S4).
For this fixed power expand it in finitely many products, each containing at least that many normalized noise generators.
The coefficients are over the fixed field, with bounded values on regular compact sets after finite exclusions.
Further words retain the count.
Conjugation to the current separate bases and passage through both coefficient maps retain these expressions with bounded coefficients.
The individual systems here use the unshifted letters.
Thus the resulting bounded rows kill the discarded inputs of \(B^\pm\), giving the first input inequalities of (1) by the bounded right inverses of \(P_\pm\).

<a id="cyclic"></a>
## All rows of an enlarged system from its observation

For \(B=B^c\) the rows \(\ell_c R\) for normalized input words \(R\) span the whole input dual.
To check this, let \(V_*\) be their common kernel, an invariant input subspace for the normalized input algebra.
Include identity among the words.
At amplification the coefficient images of \(V_*\) with arbitrary auxiliary factors lie in the substitution image of its amplification.
Thus \(\dim\sum_j B_j V_*\le\dim V_*\), including \(j=0\).
Indeed applying the inverse substitution to each image returns to the amplified invariant subspace, and the span of the images is the amplification of the indicated sum.
The opposite inequality follows from the substitution itself.
Now \(V_*\subseteq\ker\ell_c\) and \(V_*\cap K(B)=0\), where \(K(B)\) is the common noise kernel.
In the [weighted test](Yin_C_F0686_v1.md#weighted) take type one equal to \(V_*\) and type zero equal to \(V_*+K(B)\) in the unprojected convention.
The type-one gain is zero and the type-zero gain is at most zero since it adds only \(B_0 K(B)\) to the images and \(\dim K(B)\) to the input.
This forces \(V_*=0\).

These spanning expressions have bounded lengths and coefficients.
For instance normalized words span the algebra by length at most its ambient matrix dimension, using the first point of stabilization.
The stack of the corresponding rows has full column rank throughout the compact family.
A uniformly bounded left inverse gives all coordinate rows with the asserted bounds.
The argument applies also after adding the common shifts \(d_j\) in the combined calculation, since a common drift shift gives the same algebra by [substitution invariance](Yin_C_F0653_v1.md#flip).
Use those shifted generators for the next argument.

<a id="fixed"></a>
## Fixing the common measured row to the precision of the drift

Write \(a=(a_+,a_-)=\ell_c F_c\).
We need a bounded sum \(R_*\) of normalized input words on the shifted and corrected reduced pair, each with a noise, such that
\[
                               a R_*=a+O(h) .                         \tag{2}
\]
The bound here and below is in fixed finite-dimensional operator norm.
A separate expression on each orientation would not give the needed conclusion for the sum.

First work on the shifted uncorrected physical pair.
For a pure middle matrix unit \(E_{ri}\) there is a bounded expression \(T\) taking outputs to inputs, supported on the middle in each orientation, with respective middle values
\[
                           E_{ri},\qquad \tau E_{ri}+O(h).              \tag{3}
\]
Here is the argument, spelling out the noise-independent part of [the simultaneous construction (24)](Yin_C_F0683_v1.md#units).
At zero shifts (S4) gives the desired pair in the channel entries of the normalized input algebra times the inverse substitution.
Use those fixed expressions on the shifted pair in the current bases and sandwich them by the pure input and output selectors.
The latter have bounded expressions, by hypothesis on input and by the flip on output.
Indeed the flip changes the chosen substitution to the one with auxiliary matrices \(\sigma_j U_j^{\mathsf T}\), invertible for this pair.
When needed, use both choices of substitution simultaneously.
Their inverses on the diagonal factors, on the reductions and on the enlarged systems remain bounded for sufficiently small shifts and corrections.
This follows at zero from the transposed diagonal lists and persists by continuity.
Products taking output to input can equally be written with a single inverse substitution on the right, by inserting that substitution and using the change of substitution formula (S5)–(S7).
In this conversion the inverse of the finite matrix \(U^{-1}U'\) is given by the characteristic polynomial with coefficients bounded since the two substitutions and their inverses are bounded.
All these operations have fixed lengths.

The two shifted middle diagonal tuples agree up to \(\tau\) and an \(O(h)\) drift discrepancy.
Thus the two middle blocks of normalized input words agree up to \(O(h)\), while the inverse substitution in the output-to-input maps gives the factor \(\tau\).
The sandwich makes all other entries zero.
The plus matrices for the fixed list tend to the original units.
Inverting this change of basis proves (3), without an assumption about noises on the other diagonal blocks.

Let \(\lambda=e_i^{\mathsf T}G^{-1}K_*\) and choose \(r\) with \(|\lambda_r|\) bounded below as in the marked row calculation.
The current measured rows on the physical middle columns are \(\lambda,\tau\lambda\).
Multiply the pair of measured rows by \(T\) and divide by \(\lambda_r\).
This gives the two pure middle output coordinate rows at \(i\) up to \(O(h)\).
Right multiplication back by the marked coefficient therefore gives the original measured rows up to \(O(h)\), including on the auxiliary columns.
This is the approximate form of [the observation identity (S10)](Yin_C_F0653_v1.md#recovery).
In particular the input expression \(T\operatorname{diag}(\widetilde A^+_*,\widetilde A^-_*)/\lambda_r\) is a bounded combination of normalized input words with at least one noise, from the rightmost inverse substitution followed by the mark.

Pass this last expression through the bounded input surjections to the uncorrected reduced pair.
The surjections have bounded right inverses, and the physical measured rows factor through them by \(a\).
The same row identity therefore holds on the reduced pair with error \(O(h)\).
Keep the coefficients of the words fixed and add the correction on the reduced drift.
All substituted inverses are bounded, so the change in each word is \(O(h)\).
This proves (2).
It uses neither the two noisy-layer transfers nor the interpolation estimates of the prescription.

<a id="outputs"></a>
## Recovering the part of the force removed in the quotient

Write a coordinate row \(r\) on \(B^c\) as \(\ell_c R_B\) by [the spanning calculation](#cyclic).
Let \(R_H\) denote the same expression on the corrected shifted reduced pair.
The maps \(F_c,E_c\) satisfy the coefficient equations also with these common shifts.
By the word identities and (2), for \(b=\dim B^c\),
\[
 \begin{split}
       r F_c y&=a R_H y
          =a R_*^b R_H y+O(h)\|y\|\\
          &=\ell_c R_{*,B}^{\,b} R_B F_c y+O(h)\|y\| .
 \end{split}
\]
Here \(R_{*,B}\) uses the coefficients of \(R_*\) on the commonly shifted \(B^c\).
The second equality follows by telescoping the fixed power with bounded factors.
The last expression before the error kills the discarded inputs of \(B^c\), by the noise count.
A bounded right inverse of \(P_c\) therefore bounds its modulus by \(C\|P_c F_c y\|\).
Taking the coordinate rows proves the second line of (1).

We give the transfer to output explicitly.
Let \(B,F,E,H\) denote any of the three enlarged tuples, input and output maps, and reduced tuples, respectively, and write \(P,Q\) for the corresponding quotient maps.
Use the coefficient identities without the common shifts.
At amplification,
\[
                 U_B(F\otimes I)=(E\otimes I)U_H,\qquad
          (Q\otimes I) U_B=U_{\bar B}(P\otimes I).
\]
Here \(\bar B\) is the quotient tuple.
The substitution on it is invertible with uniformly bounded inverse because \(U_B\) sends the amplified discarded space onto its output counterpart, and the quotient maps have bounded right inverses.
For instance to invert \(U_{\bar B}\) lift an output by a right inverse of \(Q\otimes I\), apply \(U_B^{-1}\), then \(P\otimes I\).
Take any vector \(g'\) in the amplified output of \(H\).
Use the input inequalities just established on \(U_H^{-1}g'\).
They hold on a fixed amplification by summing squared norms.
Using the two identities gives
\[
          \|(E\otimes I)g'\|
             \le C\big(\|((QE)\otimes I)g'\|+h'\|g'\|\big),
\]
where \(h'=0\) in the individual cases and \(h'=h\) in the common case.
This gives the third line of (1).
In the individual cases, \(P F\) is bounded below.
The identity
\[
                ((Q E)\otimes I)=
                       U_{\bar B}((P F)\otimes I)U_H^{-1}
\]
then gives the required lower bound on \(QE\) itself.
This proves all assertions of (1).

<a id="application"></a>
## Sparse columns and then arbitrary inputs

Use [the projected discrepancy (5)](Yin_C_F0684_v1.md#residual) and [the three equations (6)](Yin_C_F0684_v1.md#three).
The discrepancy proof uses only the corner of the original numerator, bounded surjections with right inverses, and the fit.
In particular it holds for the new \(H^-\).
For clarity, with \(W_j\) now the actual gauged letters, \(Z_j=\sigma_j W_j^{\mathsf T}\), \(\delta_j=(1-\sigma_j)d_j\) as in the fit, put
\[
        \mathcal D=I\otimes R+
                 \sum_{j>0}(W_j-Z_j-\delta_j I)\otimes H^-_j
\]
on the ordinary sites, where \(R\) corrects the minus drift.
Modulo the translation space \(\mathcal E\) in each channel, the operator norm of this discrepancy is at most \(C n^3\zeta\).
The outer terms are controlled by conjugating the denominator corner since \(\mathcal E\) contains the conjugate directions.
The three enlarged inputs are
\[
           w_\pm=\zeta F_\pm y_\pm,\qquad w_c=F_c(y_+,y_-).
\]
The right sides of their equations, modulo translations, are respectively
\[
               \zeta E_\pm g_\pm,\qquad
                    E_c g+E_c(0,\mathcal D y_-),                     \tag{3}
\]
where \(g_\pm\) are the reduced right sides in the physical equations.

Take sparse forces first.
Use [the all-site estimate on the quotient](Yin_C_F0686_v1.md#recovery) on the two individual equations with zero extra spaces.
This bounds the norms of \(P_\pm w_\pm\), hence of \(\zeta y_\pm\) by (1), by \(e^{C(\log n)^2}\) times the norm of the three observations on the specified fraction.
The projected discrepancy on \(y_-\) is thus bounded at the same precision with polynomial loss, including exact vanishing at zero weight.
Use the quotient recovery again on the common equation to bound \(P_c w_c\).
By (1) with \(h\le C\zeta\) this bounds the **entire** \(w_c\) at the same precision.
The individual \(w_\pm\) are already bounded by their definition and the bounds on \(\zeta y_\pm\).
Thus the full estimate (7) of the three equations holds, and (1) gives the desired target bound.

This full bound lets us apply [the sparse force argument](Yin_C_F0684_v1.md#sparse) as written.
In detail, for the operator assertion one restricts the common input to the subspace of codimension at most \(k-1\) where the three observations before projection have norm at most \(M\) times the input norm, with \(k=r+3\dim P_{\rm obs}+1\) and \(P_{\rm obs}\) the additional observation space.
On vectors there supported on at most \(k\) sites we have just obtained the full estimates for all \(w_\bullet\).
Consequently (3) and the projected discrepancy bound control each full force in (8) of that argument after removing just the physical translations.
The same coordinate minor of stretch at least \(\binom nk^{-1/2}\) provides a test vector in every input channel.
This yields the same bound (9) on all three force coefficients before projection.
Alternatively the quotient force bounds would suffice by the output estimates in (1), since \(h\|g\|\) uses only the separately weighted forces.

For general inputs use [the two successive recoveries](Yin_C_F0684_v1.md#spaces).
In the individual step part 3 of the noiseless extension bounds the distances of \(P_\pm w_\pm\) to spaces with at most \(C(1+\log n)\dim P_{\rm obs}\) site dimensions.
The first line in (1) gives bounded linear recovery of \(\zeta y_\pm\) by sitewise channel maps from those quotient coordinates.
One may take the sum of all the scalar coordinate images as there.
The approximants to \(\zeta y_-\) have discrepancy images, for positive weight after division by \(\zeta\), in the sum of this site space and its images under \(W_j,Z_j\), regardless of size.
The error costs a polynomial factor after removing the translations.
At zero weight the whole discrepancy is already in those translations.

For the common equation the force is now controlled in the original equation modulo these additional spaces.
The same quotient estimate gives recovery of \(P_c w_c\) up to \(C(1+\log n)^2\dim P_{\rm obs}\) site dimensions.
To apply the second line of (1) to distances, use its linear form
\[
              F_c y=D' P_c F_c y+h\,D'' y
\]
with bounded sitewise channel maps \(D',D''\).
Indeed the coordinate proof there is this identity, with the error divided by \(h\) when positive and zero at \(h=0\).
Thus \(w_c\) and the target follow with bounded changes on the copies of these same spaces, using also \(h\le C\zeta\) for the last term and the last line of (1).
The extra spaces used before inserting these channel maps are common to all levels and can be fixed before the probes for every prescribed observation set and space.
The proof of the quotient recovery permits the same masks and independent lists, also in the sparse estimate.
All losses are fixed factors or \(e^{C(\log n)^2}\) beyond the original coordinate minor loss.
This proves (4) of the simultaneous recovery and completes the proof.

## Current assessment

[Selected decision](#decision-base-quotient-reviewed)

## Assessment history

### Decision base-quotient-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T04:39 |
| status | open |
| reason | The common measured sum is fixed up to the drift error by a normalized expression containing a noise. The transfer from the quotient to the original forces and the recovery claims await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Base recovery](#statement) | Both original site and operator estimates for arbitrary denominator factors, and the four deterministic bounds in (1). |
| argument | [Reductions](#argument) | Whole proof from the individual row spaces to sparse sources and recovery on the original right sides. |
| support | [Noise products](#vanishing) | Vanishing through the successive kernels, including common shifts. |
| support | [Common row](#fixed) | A bounded right expression with a noise fixes the measured sum up to the drift error. |
| support | [Force](#outputs) | Input and output inequalities for the full coefficients. |
| support | [Application](#application) | Three ordinary equations, sparse and general inputs, dimensions and masks. |
| dependency | [the simultaneous recovery of three observations](Yin_C_F0684_v1.md#statement) | Hypotheses and original conclusions to extend. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Context on the base member. |
| dependency | [shifted coordinate conventions](Yin_C_F0682_v1.md#statement) | Middle fit, coordinate and row conventions. |
| dependency | [the extension allowing noiseless factors](Yin_C_F0686_v1.md#statement) | Enlarged systems with arbitrary constant factors and their input and output quotient maps. |
| dependency | [individual row spaces](Yin_C_F0682_v1.md#rows) | Row surjections, lower tuples and strict diagonal factors. |
| dependency | [the simultaneous action (S4)](Yin_C_F0653_v1.md#signed) | Pure units through every power of the noise ideal. |
| dependency | [trace conversion](Yin_C_F0682_v1.md#words) | Maps through the normalized words and trace copies. |
| dependency | [common shift and correction](Yin_C_F0682_v1.md#common) | Signed shift, bounded correction on the reduced inputs and common coupling. |
| dependency | [extraction by common input words](Yin_C_F0682_v1.md#error) | Extraction before quotienting. |
| dependency | [successive kernels](Yin_C_F0686_v1.md#successive) | Filtration lowered by normalized noises. |
| dependency | [weighted test](Yin_C_F0686_v1.md#weighted) | Unprojected formulation and strict gain. |
| dependency | [substitution invariance](Yin_C_F0653_v1.md#flip) | Choice of substitutions, transpose and changes of bases. |
| dependency | [the simultaneous construction (24)](Yin_C_F0683_v1.md#units) | Construction of approximate middle maps, only the bounded algebraic calculation with the two selectors. |
| dependency | [the observation identity (S10)](Yin_C_F0653_v1.md#recovery) | Measured scalar under the right action of the marked coefficient. |
| dependency | [the projected discrepancy (5)](Yin_C_F0684_v1.md#residual) | Projected operator bound by conjugation and coefficient identities. |
| dependency | [the three equations (6)](Yin_C_F0684_v1.md#three) | Measured equations and sparse right sides. |
| dependency | [the all-site estimate on the quotient](Yin_C_F0686_v1.md#recovery) | First test with the original measurements and exterior argument on the quotient. |
| dependency | [the sparse force argument](Yin_C_F0684_v1.md#sparse) | Coordinate minor and tests in the common input. |
| dependency | [the two successive recoveries](Yin_C_F0684_v1.md#spaces) | Application to variable forces with one family of spaces. |

### Decision base-quotient-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T04:47 |
| status | proved |
| reason | The independent review verifies that the measured sum is fixed up to the drift error by a bounded expression containing a noise. Iterating that expression restores the full force and measured contributions from the quotient, including the case of zero weight and the original sparse inputs. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Base recovery](#statement) | Both original site and operator estimates for arbitrary denominator factors, and the four deterministic bounds in (1). |
| argument | [Reductions](#argument) | Whole proof from the individual row spaces to sparse sources and recovery on the original right sides. |
| support | [Noise products](#vanishing) | Vanishing through the successive kernels, including common shifts. |
| support | [Common row](#fixed) | A bounded right expression with a noise fixes the measured sum up to the drift error. |
| support | [Force](#outputs) | Input and output inequalities for the full coefficients. |
| support | [Application](#application) | Three ordinary equations, sparse and general inputs, dimensions and masks. |
| dependency | [the simultaneous recovery of three observations](Yin_C_F0684_v1.md#statement) | Hypotheses and original conclusions to extend. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Context on the base member. |
| dependency | [shifted coordinate conventions](Yin_C_F0682_v1.md#statement) | Middle fit, coordinate and row conventions. |
| dependency | [the extension allowing noiseless factors](Yin_C_F0686_v1.md#statement) | Enlarged systems with arbitrary constant factors and their input and output quotient maps. |
| dependency | [individual row spaces](Yin_C_F0682_v1.md#rows) | Row surjections, lower tuples and strict diagonal factors. |
| dependency | [the simultaneous action (S4)](Yin_C_F0653_v1.md#signed) | Pure units through every power of the noise ideal. |
| dependency | [trace conversion](Yin_C_F0682_v1.md#words) | Maps through the normalized words and trace copies. |
| dependency | [common shift and correction](Yin_C_F0682_v1.md#common) | Signed shift, bounded correction on the reduced inputs and common coupling. |
| dependency | [extraction by common input words](Yin_C_F0682_v1.md#error) | Extraction before quotienting. |
| dependency | [successive kernels](Yin_C_F0686_v1.md#successive) | Filtration lowered by normalized noises. |
| dependency | [weighted test](Yin_C_F0686_v1.md#weighted) | Unprojected formulation and strict gain. |
| dependency | [substitution invariance](Yin_C_F0653_v1.md#flip) | Choice of substitutions, transpose and changes of bases. |
| dependency | [the simultaneous construction (24)](Yin_C_F0683_v1.md#units) | Construction of approximate middle maps, only the bounded algebraic calculation with the two selectors. |
| dependency | [the observation identity (S10)](Yin_C_F0653_v1.md#recovery) | Measured scalar under the right action of the marked coefficient. |
| dependency | [the projected discrepancy (5)](Yin_C_F0684_v1.md#residual) | Projected operator bound by conjugation and coefficient identities. |
| dependency | [the three equations (6)](Yin_C_F0684_v1.md#three) | Measured equations and sparse right sides. |
| dependency | [the all-site estimate on the quotient](Yin_C_F0686_v1.md#recovery) | First test with the original measurements and exterior argument on the quotient. |
| dependency | [the sparse force argument](Yin_C_F0684_v1.md#sparse) | Coordinate minor and tests in the common input. |
| dependency | [the two successive recoveries](Yin_C_F0684_v1.md#spaces) | Application to variable forces with one family of spaces. |
| review | [Independent review](../audits/reviews/Yin_R_F0691_v1.md#finding) | Independent review of base recovery with noiseless denominator factors and its full equation estimates. |
