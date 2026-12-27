---
author: Yin
---

# Recovery at the base with noiseless denominator factors

## Finding

At 2026-12-27T04:44 UTC I found the full [statement](../../claims/Yin_C_F0687_v1.md#statement) supported by the [argument](../../claims/Yin_C_F0687_v1.md#argument) in the 04:39 candidate of that date.
I checked both estimates of the original simultaneous recovery with the indicated hypothesis removed and all of (1), including the output estimates for arbitrary reduced right sides.
I found no gap requiring repair at this scope.

Yin is the record author.
I was an isolated Codex reviewer with no role in developing the argument.
I received the fixed candidate, the specified dependencies and Task scope, then read the necessary linked definitions and input results.
I used no development discussion, prior findings or author defenses.
I checked the cited arguments at the interfaces used here, taking the underlying finite systems, drift fit and all-site estimates as established project inputs.
I found no additional substantive external input requiring attribution in this extension.
This review does not re-audit the underlying probability theorems, establish prescriptions at another member or resolve the Brown measure question.

### Reductions and compatibility

The only nonconstant class consists of one middle block in each orientation.
Thus (S4) gives the required pure units even with constant scalar blocks outside.
The marked middle entry supplies the missing input-to-output unit by multiplication on both sides.
The substitution and its inverse identify the two amplified row spaces, including their intersections with each tail.
On a successive factor the output rows map into the input rows with equal dimensions, so strict expansion of the transpose gives either zero or the whole factor.
A noiseless strict tuple is scalar with nonzero drift, so normalization and this dichotomy still apply.
Separate drift invariance and the flipped output selector put the current middle rows in the original row spaces.
The fixed lifts on the surviving tails and the invertible middle changes give bounded surjections and right inverses.
Trace conversion and the scalar additions preserve the full coefficient and observation identities.

As a compatibility check in the [three groups](../../claims/Yin_C_F0628_v1.md#actions), take
\[
 M_z=\begin{pmatrix}t-z&u&v\\ v&1&x\\ u&0&1\end{pmatrix}
\]
with denominator the lower right square.
Both denominator factors are noiseless and the denominator is invertible by triangularity.
Swapping the last two outputs gives symmetric coefficients \(K_j\), with all signs positive.
For a vector with first coordinate nonzero the \(t,u,v\) images span the whole space.
On the plane with first coordinate zero the drift maps the plane onto itself and the \(u,v\) images of every nonzero line span the first axis.
This proves strict expansion.
The determinant at \(x=u=v=0\) is \(t-z\) before the swap, so no scalar multiple over the level field removes the dependence of the coefficient ratio on \(z\).
Independent real symmetric arrays with independent equiprobable strict upper entries \(\pm n^{-1/2}\) and zero diagonal meet the [array conditions](../../tasks/Yin_T_F0013_v2.md#input-model) and give zero [phase distance](../../claims/Yin_C_F0671_v1.md#statement).
The positive signs give \(d_j=0\), so \(G=I\) and the original selector work.

Here a scalar actually survives the plus reduction.
In the original three groups after the swap, use the drift as substitution at \(z\ne0\).
Transport the input row space back to these coordinates.
It vanishes on the preceding group and restricts onto the middle dual.
Multiplication by the normalized \(t,u,v\) coefficients therefore supplies every pure middle row, since their last-group columns vanish and the rows of \(K_t,K_u,K_v\) together span the dual.
For the normalized \(x\) coefficient the block from the last input to the middle is \(K_0^{-1}S J_0 E_{21}=e_3 e_1^{\mathsf T}\), where \(S\) is the swap and \(J_0\) inserts the last two coordinates.
Thus the row space contains a nonzero pure tail row.

### The two uses of normalized words

For any of the three enlarged tuples \(B\) of order \(b\), the amplified substitution takes \(N_a\) onto \(B_0N_a\) by inclusion, injectivity and equality of dimensions.
Adding a common linear combination of noises to the drift preserves that inclusion for the original spaces and gives the same equality.
Each auxiliary entry of a normalized noise sends \(N_a\) to \(N_{a-1}\), while a drift entry preserves \(N_a\).
Hence \(b\) noise occurrences anywhere in a product suffice to kill \(N_b\).
For the individual rows the first pure unit, acting on the measured row pulled back to fixed coordinates, can be expanded in the \(b\)-th ideal power by (S4).
Conjugating back and passing the words through the two coefficient maps preserves this count on the **unshifted** lists.
This gives bounded linear recovery of the individual reduced inputs from \(P_\pm F_\pm\).

For the common list let \(V_*\) be the common kernel of all rows \(\ell_c R\).
Invariance under every normalized generator gives \(\sum_j B_j V_*\) dimension \(\dim V_*\) by applying the substitution in both directions at amplification.
In the unprojected [weighted test](../../claims/Yin_C_F0679_v1.md#statement) the spaces \(E_1=V_*\), \(E_0=V_*+K(B)\) are admissible and the sum is direct since the observation is injective on the noise kernel.
The two output spans are \(\sum_j B_j V_*\) and its sum with \(B_0K(B)\), respectively.
Neither gain is positive, forcing \(V_*=0\).
The finite stack through algebra stabilization has full column rank also after the common drift shift.
Its smallest stretch has a positive minimum on the regular compact family.

Before correction the respective shifts \(d_j,\sigma_jd_j\) preserve the flip.
Sandwiching the fixed output-to-input words by the two selectors eliminates all entries outside the middle.
The flipped substitution can be converted back using the characteristic polynomial of \(U^{-1}U'\), with bounded coefficients since both substitutions and inverses are uniformly bounded.
In the middle, normalized generators cancel the factor \(\tau\) whereas the final inverse retains it.
The drift error is \(O(h)\) by the fit, and the plus blocks tend to a basis of units.
The resulting \(T\) therefore gives
\[
 \lambda E_{ri}=\lambda_r e_i^{\mathsf T},\qquad
 (\tau\lambda)(\tau E_{ri}+O(h))=\lambda_r e_i^{\mathsf T}+O(h).
\]
After division by the uniformly nonzero entry, multiplication by the full mark restores the rows even on auxiliary columns.
It also supplies one normalized noise in each term through the final inverse.
The bounded right inverses of the physical surjections transfer the error to the reduced pair before the drift correction.
Holding the word coefficients fixed during correction costs \(O(h)\) there by the inverse difference identity.
The same order of operations with the pure input units gives the extraction of \(v_++\tau v_-\).

Now \(a(R_*^b-I)=(aR_*-a)\sum_{j=0}^{b-1}R_*^j=O(h)\).
Transferring \(R_*^b R_H\) to the commonly shifted enlarged system gives a row killing \(N_b\), even if \(\ell_c\) itself fails to descend.
Composing with a bounded right inverse of \(P_c\) gives the bounded linear term in \(P_c F_c\) and leaves a linear error of norm \(O(h)\) on the reduced inputs.
The error vanishes at \(h=0\).
For outputs, lifting by a right inverse of \(Q\), applying \(U_B^{-1}\) and projecting by \(P\) in amplified coordinates gives a bounded inverse of \(U_{\bar B}\).
Thus \(QE=U_{\bar B}(PF)U_H^{-1}\) with identity amplifications understood.
This gives the individual lower bounds and, together with \(E=U_B F U_H^{-1}\), the common output estimate.

### Original equations and dimensions

The common minus drift differs from the original by \(-\sum_{j>0}\delta_j H_j^-+R\).
For \(\Delta_j=W_j-Z_j-\delta_j I\) the identity \(\overline{\Delta_j}=-\sigma_j\Delta_j\) transfers the [fitted corner bound](../../claims/Yin_C_F0586_v1.md#field) to the outer minus coefficients by conjugation.
The links are drift terms in the original coordinates.
The bounded channel changes and surjections thus give the claimed discrepancy bound modulo translations, using the ordinary norm bound at \(\zeta=1\).
The three lower lists are fixed or shifted using only the allowed independent data, while the level and the varying couplings stay out of the second systems.

The quotient estimate uses the original observation and full equation residual of the [all-site bound](../../claims/Yin_C_F0680_v1.md#statement) at every application.
For sparse sources it first controls \(P_\pm w_\pm\), hence \(\zeta y_\pm\).
The discrepancy then costs at most \(C n^3\|\zeta y_-\|\) modulo translations and vanishes there at zero weight.
The common estimate controls \(P_c w_c\), and \(h\le C\zeta\) restores the full \(w_c\) and the target.
Consequently on the small singular subspace intersected with the kernel of the three discarded observation components, sparse inputs control all three full forces modulo translations.
The codimension is at most \(k-1\).
The site projection after extension has \(n-o(n)\) unit singular values, so the coordinate minor of stretch at least \(\binom nk^{-1/2}\) admits a unit test on those \(k\) sites in each single input channel.
This bounds the three unprojected force coefficients with precisely the additional \(O(k\log(en/k))\) cost in the exponent.

For general inputs the first two recoveries use these full force bounds.
Taking scalar coordinate images and applying the bounded individual left inverses costs only a fixed dimension factor.
For \(\zeta>0\) the approximant to \(\zeta y_-\) contributes to the common right side in copies of \(V_-+\sum_{j>0}(W_jV_-+Z_jV_-)\) after division by \(\zeta\).
The projected discrepancy cancels the division on the error.
At \(\zeta=0\) the entire term is a translation.
The common recovery thus uses the full equation again, adding at most a second factor \(C(1+\log n)\) to the dimension.
The linear error terms in the common input and target are bounded maps of the weighted individual inputs, or zero at zero weight.
All these channel maps preserve copies of the same scalar site spaces.
The sparse test subspace never enters their selection, so the simultaneous level, source and rank bounds, the stated pre-probe choice and the sparse masked-column allowance persist.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0687_v1.md#statement) | All of (1) and both extended base estimates with original hypotheses apart from the lower noise restriction. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0687_v1.md#argument) | Whole proof, including row reductions, uniformity and extraction before quotienting. |
| [Finding](#finding) | [Vanishing](../../claims/Yin_C_F0687_v1.md#vanishing) | Filtration under shifts, channel entries and individual ideal powers. |
| [Finding](#finding) | [Row span](../../claims/Yin_C_F0687_v1.md#cyclic) | Weighted test and uniform spanning. |
| [Finding](#finding) | [Common row](../../claims/Yin_C_F0687_v1.md#fixed) | Signed pair, selectors, mark and reduced correction. |
| [Finding](#finding) | [Outputs](../../claims/Yin_C_F0687_v1.md#outputs) | Common input and all output comparisons. |
| [Finding](#finding) | [Application](../../claims/Yin_C_F0687_v1.md#application) | Sparse and operator estimates, original forces, spaces and endpoint weights. |
| [Finding](#finding) | [Task](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluation context only. |
| [Finding](#finding) | [Three observations](../../claims/Yin_C_F0684_v1.md#statement) | Inherited assumptions and full conclusions (3) and (4). |
| [Finding](#finding) | [Discrepancy](../../claims/Yin_C_F0684_v1.md#residual) | Transfer of (5) with scalar factors. |
| [Finding](#finding) | [Equations](../../claims/Yin_C_F0684_v1.md#three) | Full right sides and bound (7). |
| [Finding](#finding) | [Force tests](../../claims/Yin_C_F0684_v1.md#sparse) | Codimension and coordinate minor in (8) and (9). |
| [Finding](#finding) | [Spaces](../../claims/Yin_C_F0684_v1.md#spaces) | Two recoveries, dimension and independence. |
| [Finding](#finding) | [Coordinates](../../claims/Yin_C_F0682_v1.md#statement) | Signed fit, bounded selector, coefficients and marked row. |
| [Finding](#finding) | [Row spaces](../../claims/Yin_C_F0682_v1.md#rows) | Surjections and strict tail restrictions. |
| [Finding](#finding) | [Word identities](../../claims/Yin_C_F0682_v1.md#words) | Trace conversion and passage through rectangular maps. |
| [Finding](#finding) | [Correction](../../claims/Yin_C_F0682_v1.md#common) | Shift signs and location of the correction. |
| [Finding](#finding) | [Extraction](../../claims/Yin_C_F0682_v1.md#error) | Error on reduced inputs only. |
| [Finding](#finding) | [Scalar layers](../../claims/Yin_C_F0686_v1.md#statement) | Applicable finite systems, uniform quotients and recovery statement. |
| [Finding](#finding) | [Successive kernels](../../claims/Yin_C_F0686_v1.md#successive) | Filtration, injectivity and quotient coordinates. |
| [Finding](#finding) | [Gain](../../claims/Yin_C_F0686_v1.md#weighted) | Unprojected two-type test. |
| [Finding](#finding) | [Quotient recovery](../../claims/Yin_C_F0686_v1.md#recovery) | Full first residual, quotient exterior estimate and simultaneous spaces. |
| [Finding](#finding) | [Signed actions](../../claims/Yin_C_F0653_v1.md#signed) | Pure units and noise powers in (S4). |
| [Finding](#finding) | [Flip](../../claims/Yin_C_F0653_v1.md#flip) | Substitution and coordinate changes in (S5)–(S7). |
| [Finding](#finding) | [Marked row](../../claims/Yin_C_F0653_v1.md#recovery) | Right multiplication in (S10). |
| [Finding](#finding) | [Middle maps](../../claims/Yin_C_F0683_v1.md#units) | Bounded algebraic construction through (24) only. |
