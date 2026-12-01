---
author: Yin
---

# A finite reflection test for complex pencils on real and imaginary upper Wigner axes

<a id="statement"></a>
## Positive frames with mixed axial supports and genuine diagonals

Let \(D,A_1,\ldots,A_g\in M_q(\mathbb C)\) satisfy the [positive full coefficient frame](Yin_C_F0385_v4.md#statement).
For each original independent Hermitian Wigner color, the fixed centered unit-variance strict upper variable has support on the real axis \((\epsilon_i=1)\) or the imaginary axis \((\epsilon_i=-1)\).
Its independent centered real diagonal may have any fixed finite-variance law in both cases.
Write \(\epsilon t=(\epsilon_1t_1,\ldots,\epsilon_g t_g)\) and \(M(t)=D+\sum t_iA_i\).
Take real \(t\) with both \(M(t)\) and \(M(\epsilon t)\) invertible and form the following four \(g\)-tuples, with \(M=M(t)\), \(H=M(\epsilon t)\):
\[
 \mathcal B_i=M^{-1}A_i,\qquad
 \mathcal B'_i=(M^*)^{-1}A_i^*,\qquad
 \mathcal C_i=(\bar H)^{-1}\epsilon_i\bar A_i,\qquad
 \mathcal C'_i=(H^\mathsf T)^{-1}\epsilon_i A_i^\mathsf T .
\]
Suppose neither of the first two tuples is simultaneously similar to either of the last two.
The two tuples *within* either group are permitted to be equivalent.
Then the original pencil \(L_N=D+\sum A_i W_{i,N}\) has convergence in probability through all dimensions and almost sure convergence along the whole dyadic sequence to its finite free normalized ordinary logarithm, with its asserted full almost-sure limsup under every cross-size coupling.
The normalization is \(1/(qN)\) and the free trace is \(\operatorname{tr}_q\otimes\tau\).
This permits a fixed spectral shift in the drift and applies inside the free spectrum as well.
Together with the [all-real](Yin_C_F0385_v4.md#statement) and [one active nonaxial color](Yin_C_F0385_v5.md#statement) results it reduces the outstanding positive-frame cases to standard-axis mixtures that actually exhibit a cross-group equivalence (including purely imaginary inputs where applicable).

The displayed test is finite real algebra. At a fixed real substitution, non-equivalence of individual tuples is equivalent to trivial kernel of their linear intertwiner system. A real substitution satisfying the invertibility conditions always exists under the frame; separation is the additional test.
If coefficient data are algebraic, existence of a separating real \(t\) is decidable, or it can be checked by one explicit witness.
For a family of complex scalar shifts \(D-zI\) with fixed \(A_i\), if the test passes at one \(z\) and a fixed substitution, the same test passes off the zero set of a nonzero polynomial in \((\Re z,\Im z)\) with real coefficients.

<a id="argument"></a>
## Finite input signs and exact tests of the limiting kernels

Positive transitivity gives an invertible linear combination of the \(A_i\) by [maximal rank](Yin_C_F0385_v1.md#algebra).
Both determinants \(t\mapsto\det M(t)\), \(t\mapsto\det M(\epsilon t)\) are nonzero complex polynomials, so their product is nonzero at some real \(t\).
At any such \(t\) each tuple acts irreducibly, since transitivity is preserved by fixed left multiplication, by invertible sign changes, and for each reflected family by taking the transpose or the adjoint of the original positive frame.
An intertwiner between two irreducible tuples is zero or invertible: its kernel and its image are invariant. Thus the four cross-group tests reduce to ordinary linear systems \(S B_i=C_i S\), including the other three choices of the two tuples.
These tests can be written by nonvanishing minors after clearing denominators.
For a successful witness in a scalar-shift family retain the same minors and substitution, and multiply their squared absolute numerators and the squared absolute determinants of the two substitutions.
The resulting real polynomial is nonzero at that witness and guarantees the test wherever it is nonzero.

Take late probes on the true supported lines \(\alpha_i\mathbb R\), with \(\alpha_i=1\) or \(i\) according to its axis.
The physical tested entry between disjoint sites has the form
\[
  F_{jk}(W)+\overline{F_{jk}}(\bar W),\qquad
  F_{jk}(s)=\bar\alpha_j\alpha_k\{
   \operatorname{Tr}_q(C^* A_j G A_k)+
   \operatorname{Tr}_q(C A_j^* G^* A_k^*)\},
\]
for a real-linear test \(C\), up to a common nonzero factor.
Here \(G=(D+\sum A_i s_i)^{-1}\) and the bar on the second expression conjugates its scalar coefficients, including the direction phases.
This follows directly by [polarizing the genuine reflected observations](Yin_C_F0385_v5.md#panels).
On a standard axis the limiting conjugate tuple is exactly \((\epsilon_i s_i)\).
In the finite array \(\bar W_i-\epsilon_i W_i\) is zero on real colors and is twice the original normalized real diagonal on imaginary colors.
Its norm tends to zero in probability and exceeds any fixed tolerance with summable dyadic probabilities by the diagonal second moment.
Hence the joint old *bounded* comparisons with diagonal panels converge to the signed limiting tuple.
For instance at a fixed regularizing height the two affine Hermitized resolvents differ by at most their inverse-height-squared bound times the diagonal discrepancy, and weak counts and rank deletions are then made at their fixed tolerances.
This does not replace the original matrices in the ordinary terminal or require the original unregularized inverses to be close.

If every matched panel kernel for a fixed \(C\) vanished, the affiliated rational functions \(F_{jk}(s)+\overline{F_{jk}}(\epsilon s)\) would be scalar for every \(j,k\).
Indeed the original separate tuple is scalar free from the periodic panel algebra, by its tree contractions with interposed deterministic diagonal projections, and a nonscalar affiliated entry has a nonzero corner between two distinct such panels as in the [physical panel argument](Yin_C_F0385_v1.md#panels).
The combined expression is a single rational function in this free tuple.
Affiliated scalar identities yield formal rational identities by the [free-field input](../audits/literature/MSY23/Yin_U001.md#msy23-u001).
Expanding at the common real \(t\) gives the four normalized nonempty-word tuples displayed in the statement, with the appropriate fixed inverse on the right of each word. The signs in \(\mathcal C,\mathcal C'\) are the signs of the *old* variables; the separate, nonzero direction prefactors \(\bar\alpha_j\alpha_k\) arise from the actual fresh supports.
For example the first trace yields \(\bar\alpha_j\alpha_k\operatorname{Tr}(C^* A_j U M^{-1}A_k)\); the signed conjugate trace uses \(\mathcal C\), with \((\bar H)^{-1}\) on the right.
The [comaximal kernel calculation](Yin_C_F0385_v4.md#argument) permits every inequivalent class of nonempty words to be isolated. It also permits the entire first group to be isolated from the signed group even if some classes inside the latter coincide.

<a id="terminal"></a>
## Detecting the full genuine output space

If \(\mathcal B\) and \(\mathcal B'\) are inequivalent, isolate the first original trace.
Then \(M^{-1}A_k C^* A_j=0\) for all \(j,k\). Taking the same invertible linear combination on both ends gives \(C=0\).
Thus the real part of each nonzero complex matrix test is detected on the supported raw probes, in the full \(M_q(\mathbb C)\) viewed as a real space.

If \(\mathcal B\) and \(\mathcal B'\) are equivalent, apply the [fixed left Hermitian normalization](Yin_C_F0385_v2.md#congruence) to the entire pencil.
In particular the drift and every transformed coefficient are now Hermitian. Left multiplication preserves cross-group non-equivalence: it leaves the normalized original and conjugate tuples unchanged, and conjugates the transpose/adjoint normalized tuples by fixed invertible matrices in their own components.
For Hermitian \(C\), the two terms in the original-field bracket become identical. Separate that class from the signed conjugates to get the same conclusion \(C=0\).
All finite matched outputs now lie exactly in the Hermitian real space, since the finite pencil itself is Hermitian, even on an imaginary color with a nonzero real diagonal.
Thus the argument does not infer a finite transpose identity from a limiting signed relation.

In either case the actual sum used in the real testing formula is real entrywise, so its physical singular directions may be taken real before applying the fixed support phases. The bounded-height comparison, compact test spheres and actual sparse boxes therefore realize the regular and initial targets \(I\) and \(I-e_1e_1^*\), by the [supported panel and original return](Yin_C_F0385_v5.md#return).
The real raw coordinates supply both old projected frames from the same probe by the positive full coefficient frame; the upper and lower blocks retain their conjugate relation with no independent resampling of the reflection.
The genuine singular products, probability estimates and upper comparison are then those of the [two-frame terminal](Yin_C_F0385_v2.md#terminal), giving exactly the modes asserted. A fixed left multiplier contributes its identical constant normalized offset on both sides.

<a id="example"></a>
## Mixed real and imaginary upper entries without restricted diagonals

Fix any \(q\ge2\). Use \(q^2\) real strict-upper colors with coefficients the real matrix units \(E_{ab}\), and one purely imaginary upper color with coefficient \(I_q\); all diagonals remain arbitrary.
Take \(D=0\), so the desired center is zero.
The matrix units give \(\sum_{ab}|f^*E_{ab}e|^2=1\) on the unit spheres.
Use the substitution taking one on the diagonal matrix units, zero on the others and zero on the imaginary color.
Then \(M=H=I_q\) and the last generator of both first-group tuples is \(I_q\), whereas for either signed-group tuple it is \(-I_q\).
No nonzero cross intertwiner exists, so the ordinary full comparison holds at zero.
Neither a positive density nor a vanishing imaginary-color diagonal is required, and no active color is planar or oblique.
The same reasoning applies to arbitrary fixed complex drift \(D\) wherever the stated finite test passes.

## Current assessment
[Selected decision](#decision-axial-separation-reviewed)

## Assessment history

### Decision axial-separation-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T22:50 |
| status | open |
| reason | Separation of the original and signed-conjugate representation classes gives the required real tests at a mixed-axis pencil, retaining the actual real diagonals in the terminal comparison. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Mixed-axis coefficient test](#statement) | Arbitrary fixed complex coefficients under a positive full frame, real or imaginary upper laws with all original diagonals and an explicit finite extra test. |
| argument | [Signed word tuples](#argument) | Genuine weak comparisons and the algebraic intertwiner systems with their two distinct scalar substitution matrices. |
| support | [Original panels and frames](#terminal) | Inequivalent original representations or an exact Hermitian left factor, followed by true finite convergence. |
| support | [Explicit real and imaginary example](#example) | Arbitrary fixed auxiliary dimension, independent real matrix-unit colors and a purely imaginary identity color. |

### Decision axial-separation-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T22:52 |
| status | proved |
| reason | A separating real scalar substitution isolates the original word classes from the signed-conjugate ones, detecting the needed genuine real output directions even with nonzero imaginary-color diagonals. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Finite signed test](#statement) | Standard real or imaginary upper axes, arbitrary original finite-variance diagonals, positive frame and separation of the two indicated groups. |
| argument | [Reflected original supports](#argument) | Two distinct scalar substitution matrices, real old diagonal comparison and finite-dimensional intertwiner test. |
| support | [Explicit mixed example](#example) | Real matrix-unit colors and a purely imaginary identity color in arbitrary fixed dimension. |
| review | [Independent whole-proof review](../audits/reviews/Yin_R_F0389_v7.md#signed-axial-test) | Actual physical filtration, exact representation splitting, Hermitian normalization and the two-group example. |
