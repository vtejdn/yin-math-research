---
author: Yin
---

# Independent review of the individual and combined measured rows

## Finding

At 2026-12-27T04:13 UTC I found the full [statement](../../claims/Yin_C_F0682_v1.md#statement) proved by the [argument](../../claims/Yin_C_F0682_v1.md#argument) in the [candidate of 2026-12-27T04:10](../../claims/Yin_C_F0682_v1.md#decision-measured-rows-candidate).
I found no gap requiring repair.
I was a separate agent outside the development of this proof.
I examined the fixed candidate and its declared inputs in isolation, without prior findings, development discussion or author defenses.
I checked the cited mathematical interfaces at the scopes below and used the proved inputs there without undertaking fresh reviews of their complete proofs.
The conclusion concerns the finite systems under (1).
It supplies neither a probabilistic estimate for obtaining the fit nor a convergence result for singular evaluations.

### Selectors and the two quotient maps

The strict middle is a single nonconstant type fixed by signed transposition.
The constant outer types cannot contribute to its units in (S4).
The congruence preserves the signs, and the shifted minus drift is the transpose of the shifted plus drift since each noise acquires the sign twice.
At the common finite substitution the old selector expression deforms continuously to a triangular matrix near the pure projection.
The two products of characteristic polynomials tend to powers of distinct linear factors, so the Bézout coefficients stay bounded.
The polynomial is idempotent on the whole space by Cayley–Hamilton, including the off-diagonal extensions.
Its action on the middle columns and its complement on the outer columns give triangular bases with identity diagonal groups.
The flip gives the pure output projection as well.
For arbitrary allowed changes the proof needs only the stipulated bounded input expression and this flip.

For either orientation separately, shifting the drift preserves the coefficient span and merely changes the substitution.
The pure middle units in the stable space of (S4) lie in the unrestricted \(\mathscr T\), and sandwiching the marked coefficient gives every pure unit in \(\mathscr Q\).
In particular \(W A_j\subset V\) and \(V\mathscr T\subset W\).
The amplified substitution and its inverse consequently identify the two amplified row spaces, also after intersection with each corresponding tail by triangularity.
On a successive block the row images have equal dimensions and the coefficient inclusions persist.
Strict expansion for the transpose excludes any common dimension strictly between zero and the block order.
Lifting standard rows on surviving blocks thus keeps their constant diagonal tuples in the chosen flag, with noise preserved under adjoint, transpose and signs.

For the total changes \(B_b,V_b\), conjugating the two pure projections back gives \(V_b P V_b^{-1}\in\mathscr R\) and \(B_b^{-1}P B_b\in\mathscr L\).
Their middle rows recover all \(b_k V_b^{-1}\) and \(b_k B_b\), respectively, by the invertible middle diagonal changes.
Together with the fixed tail bases these give the surjections in the proof.
In current coordinates the top rows extract exactly the middle and the tail rows vanish there.
If \(S,T\) denote these input and output surjections, then \(H_j S=T\widetilde A_j\) by the coefficient inclusions.
All ranks and lifts in the fixed bases use finitely many field operations, so suitable nonzero minors stay bounded away from zero on the regular compact sets after finite exclusions.
The new middle rows preserve this uniform control and the right inverses.
Empty tails cause no change.

### Individual recovery

For the unshifted systems the plus output change by \(G\) restores \(K_j\).
The minus top is \(\tau K_jG^{-\mathsf T}\), so using \(G^{-\mathsf T}v_-\) as input and multiplying the output by \(\tau\) restores \(K_j\) even for the drift.
For either transformed observation, copying the top input and output with weights \(\lambda_k\) and scaling the corresponding couplings by the same weights gives the coefficient identities and trace \(\lambda v\) exactly.
The rational strict noisy tuple, fixed noisy strict tail factors and bounded remaining columns meet the hypotheses of the finite equations for each prescribed weight interval.
The successive column maps preserve the observation and allow arbitrary entries between the lower blocks.

The row pulled back to the fixed input is \(r=b_i B_b A_*\in V\).
Its middle part is \(e_i^{\mathsf T}G^{-1}K_*\) on plus and \(\tau e_i^{\mathsf T}K_*\) on minus.
A fixed nonzero entry at zero shift stays bounded away from zero after the exclusions and small changes.
Thus multiplying by pure units and then by fixed words generates a basis of \(V\) with bounded coefficients.
After conjugation, each row of \(S\) has the form \(a S f(\widetilde A)\) for such a bounded expression \(f\) in normalized input words.
The substitution identity gives \(S f(\widetilde A)=f(H)S\).
Surjectivity of \(S\) now gives the corresponding coordinate row as \(a f(H)=\ell f(B)F\).
Stacking these rows proves the bounded left inverse in (2) without assuming injectivity of any column map.

### Common drift and error

The noise identity gives \(K_jG^{-\mathsf T}=G^{-1}K_j\) for \(j>0\).
The shifted minus top drift needs the additive correction
\[
  \tau G^{-1}(D_1 G^{\mathsf T}-G D_2)G^{-\mathsf T},
\]
of norm \(O(h)\), to equal \(\tau G^{-1}D_1\).
Subtracting the common shift leaves \(H_0^-+\sum_{j>0}(\sigma_j-1)d_j H_j^-+R\) on minus, giving the factor \(-\delta_j\) for each noise.
The corrected top outputs sum to \(G^{-1}K_j(v_++\tau v_-)\) plus the two tail couplings.
Multiplication by \(G\) restores the common top tuple, and the actual marked row has the same signed input combination before that output change.
The shifted lower list is a small level-independent perturbation.
The trace and column constructions therefore apply again, with all three enlarged systems independent of the varying upper entries and fit as claimed.

Before correction the two shifted middle tuples differ, after the scalar sign, only by \(O(h)\) in the drift.
The scalar cancels in each normalized generator.
Sandwiching the old unit expressions by the exact selector kills all other blocks, and the plus middle images remain a uniformly invertible change of basis from the matrix units.
Inverting this change on both lists gives \(E_{rk}\) on plus and \(E_{rk}+\Delta_k\) on minus with \(\|\Delta_k\|\le Ch\).
The two surjections pass these pure actions exactly to the reduced pair.
Here choose the index \(r\) so that the entry \(\lambda_r\) of \(\lambda=e_i^{\mathsf T}G^{-1}K_*\) stays bounded away from zero as above.
The resulting scalar divided by \(\lambda_r\) equals \((v_++\tau v_-)_k+\tau\lambda\Delta_k v_-/\lambda_r\).

Keep the word coefficients fixed when adding the drift correction on the reduced minus system.
The inverse difference identity and telescoping bounded products give a further error at most \(Ch\|(y_+,y_-)\|\).
The corrected shifted pair is \(H^c\) with the same shifts \(d_j\) on both sides, so these words pass through \(F_c\) to \(B^c\) with those common shifts.
Triangularity and the compact bounds on the diagonal substitutions keep all needed inverses bounded.
This proves (3) on the actual reduced inputs even for unbounded discarded coordinates.
Both errors vanish at \(h=0\), with no division by the defect.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0682_v1.md#statement) | Full hypotheses, existence, identities (2)–(3), uniformity, independence and error scope. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0682_v1.md#argument) | Entire proof from the normalized algebras and selector through the final extraction. |
| [Finding](#finding) | [Measured rows](../../claims/Yin_C_F0682_v1.md#rows) | The two quotient systems, right inverses and constant diagonal lists. |
| [Finding](#finding) | [Individual maps](../../claims/Yin_C_F0682_v1.md#words) | Word transfer, trace conversion and exact bounded recovery in each orientation. |
| [Finding](#finding) | [Common map](../../claims/Yin_C_F0682_v1.md#common) | Sign, shift direction, correction and scalar sum. |
| [Finding](#finding) | [Error](../../claims/Yin_C_F0682_v1.md#error) | Pure actions, reduced perturbation and final transfer. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Motivation for the singular denominator case only. |
| [Finding](#finding) | [Physical groups](../../claims/Yin_C_F0628_v1.md#actions) | Unbordered triangular order and constant outer types. |
| [Finding](#finding) | [Signed numerator](../../claims/Yin_C_F0671_v1.md#statement) | Strict rational middle and transpose conventions. |
| [Finding](#finding) | [Congruence](../../claims/Yin_C_F0671_v1.md#scale) | Initial rational change and preservation of signs. |
| [Finding](#finding) | [Simultaneous units](../../claims/Yin_C_F0653_v1.md#signed) | Specialization of (S1)–(S4) to a single middle copy per orientation. |
| [Finding](#finding) | [Drift fit](../../claims/Yin_C_F0586_v1.md#field) | Noise and drift equations used in (1) only. |
| [Finding](#finding) | [Finite equations](../../claims/Yin_C_F0679_v1.md#statement) | Conditions for both systems in all three applications, including varying lower tuples. |
| [Finding](#finding) | [Normalized algebras](../../claims/Yin_C_F0653_v1.md#flip) | Common substitution, conjugations and flip in (S5)–(S7). |
| [Finding](#finding) | [Transpose expansion](../../claims/Yin_C_F0424_v1.md#pairs) | Strict expansion on successive tail row images. |
| [Finding](#finding) | [Column extension](../../claims/Yin_C_F0679_v1.md#coupling) | Composition and bounds for the coefficient and observation maps. |
