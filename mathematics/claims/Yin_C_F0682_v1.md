---
author: Yin
---

# Combining the two measured rows of a nearly signed strict numerator

<a id="statement"></a>
## Reduction to three systems with a fixed first tuple

We work on [the singular denominator question](../tasks/Yin_T_F0012_v4.md#axis-b-operators).
Use the [unbordered three groups](Yin_C_F0628_v1.md#actions) \(Q^*,M_z,Q^*\) in upper triangular order.
The numerator \(M_z\) has order \(p\), is generically strictly expanding, carries noise and is inequivalent to a constant tuple.
The denominator is injective at the free tuple and each strict factor of \(Q\) carries noise.
The drift is indexed by zero.
Use the [compatible transpose signs](Yin_C_F0671_v1.md#statement), including any [initial congruence](Yin_C_F0671_v1.md#scale).
Thus on choosing the middle coordinates there are rational \(K_j\) with
\[
              K_j^{\mathsf T}=\tau\sigma_j K_j,\qquad
                   \tau,\sigma_j\in\{1,-1\},\quad \sigma_0=1 .
\]
Use the [simultaneous coordinates (S1)–(S4)](Yin_C_F0653_v1.md#signed) at zero shifts with this middle tuple.
Call the physical coefficients there \(A_j^+, A_j^-=\sigma_j(A_j^+)^{\mathsf T}\), in opposite triangular orders with identical middle labels.
Their middle diagonal blocks are \(K_j,\tau K_j\).
Choose an active mark \(*\) and a middle row \(i\) with \(e_i^{\mathsf T}K_*\ne0\).
Use compact sets of regular levels or sheets, with the fixed finite exclusions needed in the proof.

Take small real numbers \(d_j\) independent of level and a channel matrix \(G\) close to identity as in [the drift fit (8)](Yin_C_F0586_v1.md#field).
The properties used are
\[
 \begin{split}
 D_1&=K_0+\sum_{j>0}d_j K_j,\qquad
 D_2=K_0+\sum_{j>0}\sigma_j d_j K_j,\qquad \delta_j=(1-\sigma_j)d_j,\\
 K_jG^{\mathsf T}&=G K_j\quad(j>0),\qquad
               \|D_1 G^{\mathsf T}-G D_2\|\le h .                    \tag{1}
 \end{split}
\]
Take \(h\) small, allowing zero.
Multiply the plus middle output by \(G^{-1}\) and make the corresponding transposed change on the minus input.
For the algebra calculation use shifts \(d_j\) on the plus noises and \(\sigma_j d_j\) on the minus noises, meaning that the indicated linear combinations are added to the drifts.
Keep the actual two systems unshifted.

Use further triangular changes with identity diagonal groups, tending to identity and preserving the transpose relation.
Require that in these new coordinates the pure simultaneous middle input selector is an element of the normalized input algebra of the shifted pair, with a bounded expression in words of bounded length.
We give such choices [below](#selector).
The statement applies to any changes meeting this requirement.
Denote by \(\widetilde A_j^\pm\) the resulting actual unshifted coefficients, so
\(\widetilde A_j^-=\sigma_j(\widetilde A_j^+)^{\mathsf T}\).
For columns \(x^\pm\) in these input coordinates denote their middle components by \(v_\pm\), and set
\[
                  s_\pm=e_i^{\mathsf T}\pi_{\rm mid}
                                         \widetilde A_*^\pm x^\pm .
\]
There are bounded surjections on input and output in each orientation, with uniformly bounded right inverses, reducing the actual coefficient maps to a square upper triangular tuple \(H^\pm\).
Write the reduced input as \(y_\pm=(v_\pm,t_\pm)\), and let \(a_\pm y_\pm=s_\pm\).
Reduction means \(H_j^\pm y_\pm\) equals the output surjection applied to \(\widetilde A_j^\pm x^\pm\).
The top block of \(H_j^\pm\) is the corresponding middle block.
The subsequent diagonal blocks are fixed noisy strictly expanding complex tuples.
In particular for \(j>0\) the top blocks are \(G^{-1}K_j,\tau G^{-1}K_j\).

For each fixed weight interval in [the finite equations (1)–(4)](Yin_C_F0679_v1.md#statement) there are three applications of those equations with first tuple \(K_j\).
Use \(B^\bullet,\ell_\bullet\) for the respective first enlarged systems there and the labels \(+,-,c\).
Their second systems have all the properties there.
The lower diagonal lists of the two individual applications are fixed.
The common application uses the plus list and the minus list with its drift shifted by \(-\delta_j\) on noise \(j\).
There are bounded input and output maps \(F_\bullet,E_\bullet\) such that

* Individually,
  \[
     B_j^\pm F_\pm= E_\pm H_j^\pm,\qquad
       \ell_\pm F_\pm=a_\pm,\qquad y_\pm=L_\pm F_\pm y_\pm             \tag{2}
  \]
  with bounded \(L_\pm\).
* Write
  \[
   H^c_j=\operatorname{diag}(H_j^+,H_j^-)\quad(j>0),\qquad
   H^c_0=\operatorname{diag}\left(H_0^+,H_0^--\sum_{j>0}\delta_j H_j^-
                                                      +R\right).
  \]
  Here \(R\) is supported on the middle block and has norm at most \(C h\).
  Then
  \[
  \begin{split}
      B_j^c F_c&=E_c H^c_j,\qquad
        \ell_c F_c(y_+,y_-)=s_++s_-,\\
      v_++\tau v_-&=L_c F_c(y_+,y_-)+R_c(y_+,y_-),
                  \qquad \|R_c\|\le C h                              \tag{3}
  \end{split}
  \]
  with \(L_c\) bounded.

Here all coefficients and bounds are simultaneous on the indicated compact sets for sufficiently small shifts, changes and errors with a given bound for the selector expression.
The maps in (2)–(3) act sitewise.
The error estimate in (3) uses only the reduced inputs, even if the remaining physical components have no bound.
All the enlarged systems \(B^\bullet,\ell_\bullet\) are independent of the choices of triangular changes, the fit \(G\) and the upper triangular couplings in the reduced tuples.
Their dependence on the shifts is only through the specified lower lists.
No numerical lower bound on a nonzero \(h\) is imposed.

<a id="argument"></a>
<a id="selector"></a>
## Bounded words through the middle

For a tuple \(A\) write \(U_A=\sum_j A_j\otimes U_j,\ U_0=I\) for an invertible substitution at a common finite auxiliary order.
Use the [normalized algebras and their changes (S5)–(S7)](Yin_C_F0653_v1.md#flip).
The input algebra \(\mathscr R\) is generated at amplification by \(U_A^{-1}(A_j\otimes E)\) for all coefficients and auxiliary units \(E\).
It includes \(I\otimes E\) by summing these expressions with appropriate auxiliary matrices.
Use its channel blocks, and similarly those of the output algebra \(\mathscr L\), whose amplification is \(U_A\mathscr R_{\rm amp}U_A^{-1}\).
Also use the channel blocks \(\mathscr T,\mathscr Q\) of
\(\mathscr R_{\rm amp}U_A^{-1},U_A\mathscr R_{\rm amp}\), respectively.
Here \(\mathscr T\) includes all such blocks without a restriction on noise powers.
These four spaces are closed under products of compatible kinds by these identities and the auxiliary units.
The input algebra of one orientation and the other three spaces are unchanged on adding a small scalar combination of the noises to its drift.
Indeed the new substitution is the old one with changed auxiliary matrices, and the two lists of coefficients have the same span.
Use the substitution independence in (S5)–(S7).

We can take \(U_j\) such that at zero shifts the substitution is invertible on both physical systems and on every strict diagonal type, including the marked middle block, by the simultaneous substitution argument there.
This suffices for the three applications in (2)–(3) as well, since their diagonal types are among these or small changes of them.
All inverses needed at the fixed finite orders have uniformly bounded norm on regular compact sets after finitely many exclusions and then small perturbations.
Word expressions for fixed channel matrices available over the field use a finite linear combination of words by finite dimension.
Their coefficients are bounded on such compact sets.

To see that the selector requirement can be met, take a word expression at zero shifts for the pure middle input selector on both sides, using (S4).
Evaluate it on the combined shifted tuple in the coordinates just after the change by \(G\).
Its diagonal blocks tend to identity on the middle and zero on the two outside groups.
The product of the middle characteristic polynomials and the product of the outside characteristic polynomials are coprime with resultant bounded away from zero.
Take a polynomial congruent to one modulo the first product and zero modulo the second, by solving the bounded-order Bézout equations.
Its coefficients are bounded, since the limiting products are powers of \(s-1\) and \(s\) in the polynomial variable \(s\).
The resulting matrix \(e\) is an idempotent by the characteristic polynomial, tends to the pure selector and has the exact prescribed diagonal blocks.
An absent group contributes polynomial one.
In each input summand take as basis the images of the middle coordinate vectors under \(e\) and the images of the remaining vectors under \(I-e\), keeping their positions.
These triangular basis matrices have identity diagonal groups and tend to identity.
On output use the flipped transpose changes.
The shifted tuple has the flip identity, since its shifts are \(d_j,\sigma_j d_j\).
Thus the input selector becomes pure in the new coordinates, and its flipped transpose is the pure middle output selector in the output algebra.
Word expressions transform by conjugation, so the input selector has the required bounded expression.
This proof also works if a further factor \(s\) is included in the second modulus.

<a id="rows"></a>
## Which coordinates of each separate input are needed

Work first in either fixed physical orientation at zero shifts.
Write \(b_k\) for extraction of middle coordinate \(k\) on either input or output in the appropriate formula.
In these coordinates all pure middle units belong to \(\mathscr R,\mathscr L,\mathscr T\) by restriction of (S4), with a nonzero scalar factor allowed.
They belong to \(\mathscr Q\) as well, by sandwiching the marked coefficient with input and output units using a nonzero middle entry.
Thus the two row spaces
\[
           V=b_1\mathscr R,\qquad W=b_1\mathscr L
\]
are independent of the chosen middle index in place of \(1\), contain every middle coordinate row in their respective spaces, and satisfy
\[
                  W=b_1\mathscr T,\qquad V=b_1\mathscr Q .
\]
Indeed multiplication by the appropriate pure middle unit in \(\mathscr T\) or \(\mathscr Q\) gives both inclusions in each identity.
In particular \(W A_j\subset V\), and at amplification multiplication by \(U_A\) sends the auxiliary lists of \(W\) isomorphically to those of \(V\), with inverse using \(\mathscr T\).
Hence these spaces have equal dimension.

All their rows vanish on the group preceding the middle, by triangularity of the substitution and its inverse.
Subtract pure middle rows to express each row as a sum of a pure middle row and a row supported on the last group.
Write \(V_t,W_t\) for those last-group row subspaces.
They have equal dimensions and obey \(W_t A_{j,\rm last}\subset V_t\).
We detail the diagonal factors of this restriction, since the row subspaces can vary with \(z\).

Use a fixed strict upper triangular flag of the last group and intersect the two row spaces with the tails of this flag.
Each pair of intersections has equal dimensions.
Indeed the amplified substitution and its inverse are triangular and map the respective row spaces into each other, preserving the tails.
The successive images on each diagonal block are therefore row subspaces of equal dimension with all coefficient inclusions.
By [strict expansion of the transposed tuple](Yin_C_F0424_v1.md#pairs) they are both zero or both full.
Use bases of the nonzero successive images lifted in the respective tails, lifting the standard coordinate rows.
This gives an upper triangular tuple on \(V_t,W_t\) with the original constant diagonal factors that survive.
The constant flag can be chosen in the original auxiliary coordinates before triangular changes.
Equivalently one transports those bases to the fixed coordinates, since the diagonal group change there is an equivalence with the original constant tuple.
Adjoint, transpose and signs preserve strict expansion and nonvanishing of noise.
The choices of rows and their lifts are by fixed field linear algebra.
The row maps are bounded surjections with bounded right inverses off finite exclusions on compact sets.

Write the total input and output changes from the fixed coordinates as \(V_b,B_b\), so the current coefficients are \(B_b A_j V_b\) in this orientation.
The rows extracting the current middle inputs from the fixed ones are \(b_k V_b^{-1}\), and those extracting the current middle outputs are \(b_k B_b\).
They still belong to \(V,W\).
For instance \(V_b P V_b^{-1}\) for the pure middle projection \(P\) belongs to the individual fixed input algebra by the selector hypothesis, the separate drift invariance and (S7).
The middle rows of this matrix span the rows \(b_k V_b^{-1}\), since \(V_b\) is triangular with invertible middle diagonal.
On output use \(B_b^{-1} P B_b\) in the same way, by the flip identity.
All these rows project to bases of the middle components, with uniformly bounded changes and inverses.

Use these new middle rows together with the previously chosen last-group rows as bases of \(V,W\).
Applying the input basis to \(V_b x^\pm\) gives \(y_\pm\), and applying the output basis to \(B_b^{-1}\) times a current output gives the output surjection.
The coefficient inclusions give \(H_j^\pm\), with exactly the current middle matrices, unchanged lower tuples and bounded upper right blocks.
The top equation row \(i\) at the marked coefficient gives \(a_\pm\).
These operations are all bounded in the required sense.

<a id="words"></a>
## Passing measured rows through a map of equations

For square tuples \(D,B\) with \(B_j F=E D_j\), an invertible substitution on both gives
\[
  U_B(F\otimes I)=(E\otimes I)U_D,\qquad
  U_B^{-1}(B_j\otimes E') (F\otimes I)
               =(F\otimes I)U_D^{-1}(D_j\otimes E')
\]
for every auxiliary matrix \(E'\).
Thus every normalized input word and its channel entries pass through \(F\).
If \(a=\ell F\), a linear combination of words applied on the right of \(a\) evaluates on the initial input by applying the very same expression on the right of \(\ell\) to its image.
The coefficients, lengths and inverse norms in this use will all be bounded.
This works for rectangular maps between square tuples and requires no injection.
An output change alone cancels in the normalized input generators.

For (2) put the individual middle tuples in the form \(K_j\) by bounded changes.
On the plus side multiply the middle output by \(G\).
On the minus side first use \(G^{-\mathsf T} v_-\) as middle input coordinate and multiply the middle output by \(\tau\).
Indeed in the current coordinates the minus middle matrices are \(\tau K_j G^{-\mathsf T}\), for all \(j\) before the shift.
These operations keep all lower diagonal tuples fixed.

Here is the trace conversion used in each application.
For the top tuple \(K_j\), denote its input by \(v\), the remaining input by \(t\), and the row to be measured by \(\lambda v+\mu t\).
Send \(v\) to the \(p\) copies \((\lambda_k v)_{k=1}^p\), keeping \(t\) once.
Do the same on the top output.
Use \(p\) copies of the top tuple and in copy \(k\) multiply the couplings from below by \(\lambda_k\).
Measure by the trace on the top and the row \(\mu\) on the bottom.
These maps satisfy the coefficient equations by direct multiplication and preserve the scalar observation since \(\sum_k(\lambda_k v)_k=\lambda v\).
Compose with the maps (3) of [the column construction](Yin_C_F0679_v1.md#coupling), iterated over all of the lower diagonal factors.
This gives \(F_\pm,E_\pm\) and the first two equations in (2), after composing also with the changes to the middle coordinates.
All row and coupling norms passed to the construction are bounded.

To prove the last equation of (2) we must recover every row of \(V\).
In the fixed orientation the pulled-back measured row \(r\) on the physical input is in \(V\).
Its middle component has a coordinate bounded away from zero, since it is obtained from the marked row by the indicated changes tending to identity.
Right multiplication of the current \(r\) by the pure input units fixed at zero shifts takes it to nonzero multiples of any pure middle coordinate row, using that component.
Taking further fixed normalized input words spans \(V=b_1\mathscr R\).
The resulting coefficients can be bounded uniformly by using a fixed basis over the field off the finite rank exclusions.
In the current orientation the same expressions act by conjugation on the input.
They pass to the reduced tuple \(H^\pm\) by its surjection, using the word identity above.
They therefore express every reduced input coordinate as the observation times a bounded linear combination of normalized input words on \(H^\pm\).
Pass the words once more through \(F_\pm\) to get the bounded maps \(L_\pm\).

<a id="common"></a>
## Combining after the shift and correcting only the middle drift

For the common application add \(d_j\) times each noise to the plus drift and \(\sigma_j d_j\) times each noise to the minus drift.
In these shifted tuples the top drifts are \(G^{-1}D_1,\tau D_2 G^{-\mathsf T}\), and the noises agree up to the factor \(\tau\).
Take the middle block of \(R\) to be
\[
        \tau(G^{-1}D_1-D_2G^{-\mathsf T})
           =\tau G^{-1}(D_1G^{\mathsf T}-GD_2)G^{-\mathsf T}.
\]
It has norm at most \(C h\).
The resulting corrected pair in shifted coordinates has top tuples exactly proportional by \(\tau\).
Subtract \(d_j\) times noise \(j\) on **both** sides.
This gives \(H^c\) in the statement, with top tuples \(G^{-1}K_j,\tau G^{-1}K_j\), including the drift.

Map the inputs of \(H^c\) to
\[
                         (v_++\tau v_-,t_+,t_-).
\]
On outputs take \(G\) times the sum of the two top outputs and keep both tails.
The target coefficients are upper triangular with first tuple \(K_j\), couplings obtained by multiplying each top coupling by \(G\), and the subsequent diagonal lists in the statement.
The coefficient equations follow on each of the four input groups.
The actual scalar sum is of the form
\[
      s_++s_-=\lambda(v_++\tau v_-)+\mu_+ t_++\mu_- t_-,
                    \qquad\lambda=e_i^{\mathsf T}G^{-1} K_* .
\]
This holds exactly because (1) is exact on the noises.
Apply the trace conversion to this target, then the iterated column construction.
This yields \(F_c,E_c\) and the first line of (3).
The upper stars in all three applications enter only the maps into the enlarged systems.
The description of their lower lists and independence now follows from the construction.

<a id="error"></a>
## Bounding the error on the measured row spaces alone

Consider the combined **uncorrected** tuple with the two drift shifts, in current physical coordinates.
For any middle input unit \(E_{rk}\) there is a bounded word expression in its normalized input generators producing a pair supported entirely on the middle in each orientation with values
\[
                           E_{rk},\qquad E_{rk}+O(h).                  \tag{4}
\]
To see this, use the fixed list of expressions giving simultaneous input units in (S4) at zero shifts.
Evaluate them now and multiply on both sides by the simultaneous input selector of the hypothesis.
On the two middle blocks the normalized generators differ by \(O(h)\) since their coefficient tuples agree up to the factor \(\tau\) and an \(O(h)\) drift error, and the substitution inverses are bounded.
Triangularity computes the diagonal blocks of the words by these diagonal tuples alone.
The plus matrices on the middle tend to the original units.
A uniformly bounded inverse change of basis therefore gives (4), with zero entries elsewhere on both sides by the selectors.

The surjections to the two reduced systems pass these expressions to the combined uncorrected reduced tuple with the same shifts.
They take the pure middle matrices in (4) to the corresponding pure middle matrices since \(v_\pm\) are the current middle components and the tail rows vanish on that block.
Use \(r\) with \(|\lambda_r|\) bounded below on the compact set, taking a fixed nonzero entry over the field at zero shifts and excluding its zeros.
Applying the measured sum to (4) on the reduced tuple and dividing by \(\lambda_r\) gives the \(k\)-th component of \(v_++\tau v_-\) with error at most \(C h\|(y_+,y_-)\|\).

Now evaluate the same bounded sums of words after adding \(R\) on the **reduced** minus drift.
The change in the words is \(O(h)\) by the identity for differences of inverses and the bounded lengths.
In particular its error on the measured sum costs at most \(C h\|(y_+,y_-)\|\) again.
This order of reduction avoids multiplying an \(O(h)\) matrix by an uncontrolled physical auxiliary input.

The latter tuple is \(H^c\) with the common shifts \(d_j\) added on both sides.
Add these same shifts to \(B^c\).
The maps \(F_c,E_c\) still satisfy the coefficient identities and the same substitution is invertible with bounded inverse on the enlarged tuple, by triangularity and the small shifts.
The word identity therefore sends all the resulting expressions for the measured sum to bounded rows on \(F_c(y_+,y_-)\).
Stacking the rows and retaining the two linear errors proves the last line of (3).
This completes the proof.

## Current assessment

[Selected decision](#decision-measured-rows-reviewed)

## Assessment history

### Decision measured-rows-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T04:10 |
| status | open |
| reason | The drift correction is applied after restriction to the measured row spaces. Independent review of the uniform changes, the two individual equations and the common one is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Individual and common equations](#statement) | Reduction to measured rows, bounded maps for each observation and the signed extraction with its error on reduced coordinates. |
| argument | [Simultaneous selector and measured rows](#argument) | Construction of the selector, row subspaces, trace conversions, shifted equation and final normalized word estimate. |
| support | [Row spaces](#rows) | Surjections and the fixed lower diagonal factors. |
| support | [Common application](#common) | Sign and direction of the shift and the placement of the correction. |
| support | [Error](#error) | Transfer through the corrected reduced system. |
| support | [the singular denominator question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Motivation on singular samples. |
| dependency | [unbordered three groups](Yin_C_F0628_v1.md#actions) | Order of the three triangular groups. |
| dependency | [compatible transpose signs](Yin_C_F0671_v1.md#statement) | Strict middle block and sign conventions. |
| dependency | [initial congruence](Yin_C_F0671_v1.md#scale) | Allowable congruence before fixing the fit. |
| dependency | [simultaneous coordinates (S1)–(S4)](Yin_C_F0653_v1.md#signed) | Simultaneous units, including the pure selector at zero shifts. |
| dependency | [the drift fit (8)](Yin_C_F0586_v1.md#field) | Exact noise and approximate drift requirements of (1). |
| dependency | [the finite equations (1)–(4)](Yin_C_F0679_v1.md#statement) | Scalar trace systems with arbitrary upper couplings and perturbed fixed lower factors. |
| dependency | [normalized algebras and their changes (S5)–(S7)](Yin_C_F0653_v1.md#flip) | Substitution invariance, flip and triangular changes of the normalized algebras. |
| dependency | [strict expansion of the transposed tuple](Yin_C_F0424_v1.md#pairs) | Equality of row dimensions on each strict tail factor. |
| dependency | [the column construction](Yin_C_F0679_v1.md#coupling) | Pushing a column and the coefficient identities for iteration. |

### Decision measured-rows-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T04:15 |
| status | proved |
| reason | The two row surjections retain the middle coordinates exactly and carry the needed actions with bounded coefficients. The independent review verifies the selector, the sign of the common drift shift and the two errors on the reduced inputs, including exact recovery at zero error. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Individual and common equations](#statement) | Reduction to measured rows, bounded maps for each observation and the signed extraction with its error on reduced coordinates. |
| argument | [Simultaneous selector and measured rows](#argument) | Construction of the selector, row subspaces, trace conversions, shifted equation and final normalized word estimate. |
| support | [Row spaces](#rows) | Surjections and the fixed lower diagonal factors. |
| support | [Common application](#common) | Sign and direction of the shift and the placement of the correction. |
| support | [Error](#error) | Transfer through the corrected reduced system. |
| support | [the singular denominator question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Motivation on singular samples. |
| dependency | [unbordered three groups](Yin_C_F0628_v1.md#actions) | Order of the three triangular groups. |
| dependency | [compatible transpose signs](Yin_C_F0671_v1.md#statement) | Strict middle block and sign conventions. |
| dependency | [initial congruence](Yin_C_F0671_v1.md#scale) | Allowable congruence before fixing the fit. |
| dependency | [simultaneous coordinates (S1)–(S4)](Yin_C_F0653_v1.md#signed) | Simultaneous units, including the pure selector at zero shifts. |
| dependency | [the drift fit (8)](Yin_C_F0586_v1.md#field) | Exact noise and approximate drift requirements of (1). |
| dependency | [the finite equations (1)–(4)](Yin_C_F0679_v1.md#statement) | Scalar trace systems with arbitrary upper couplings and perturbed fixed lower factors. |
| dependency | [normalized algebras and their changes (S5)–(S7)](Yin_C_F0653_v1.md#flip) | Substitution invariance, flip and triangular changes of the normalized algebras. |
| dependency | [strict expansion of the transposed tuple](Yin_C_F0424_v1.md#pairs) | Equality of row dimensions on each strict tail factor. |
| dependency | [the column construction](Yin_C_F0679_v1.md#coupling) | Pushing a column and the coefficient identities for iteration. |
| review | [Independent review](../audits/reviews/Yin_R_F0686_v1.md#finding) | Independent review of combining the measured rows at a nearly signed strict numerator. |
