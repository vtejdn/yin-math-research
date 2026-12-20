---
author: Yin
---

# Independent review of the critical tail for a ratio of Gaussian rows

## Finding

At 2026-12-20T12:09 UTC I completed an initial independent review for Yin of the full [statement](../../claims/Yin_C_A0940_v1.md#statement) and [argument](../../claims/Yin_C_A0940_v1.md#argument) of C940 v1 under its [open decision](../../claims/Yin_C_A0940_v1.md#decision-initial) of 2026-12-20T12:05 UTC.
I worked in a separate agent context and took no part in developing the proof.
I read the claim, its mathematical inputs and the relevant contract scopes before comparing the findings on its dependencies.
I received no earlier review of this claim, proposer discussion or author defense.

The proof establishes (1), the three equivalent conditions, the scalar endpoint, the conditional similarity in (2) and the stated application to [C936 (7)](../../claims/Yin_C_A0936_v1.md#finite-rank-boundaries).
I found no unresolved implication.
The application tests each numerator of a given solution.
It supplies neither existence nor exclusion of such a solution and gives no general rank quantization or completion verdict for [A0009](../../tasks/Yin_T_A0009_v1.md#contract), [A0004](../../tasks/Yin_T_A0004_v2.md#contract) or [A0005](../../tasks/Yin_T_A0005_v1.md#contract).

### Common supports and rotations

In [C936](../../claims/Yin_C_A0936_v1.md#the-two-isometries) the finite tensor rows have entries linear in the unconjugated coordinates.
The tracial square norm controls each fixed scalar entry by the [identity column formula and covariance](../../claims/Yin_C_A0935_v1.md#a-random-row-of-operators), so Hilbert tensor completion retains this property.
In (7) of C936 the nonzero complementary cyclic spaces give \(r=1\), and torsion-freeness gives full output support and deterministic initial projection \(E=s_r(L_a)\oplus s_r(L_b)\) by (3) there.
For every solution, \(D_s=Z_sF\) is a paired algebraic tensor row by hypothesis.
Hence \(D_sE=D_s\) and \(D_sF^\dagger=Z_s\).
These facts use the constraint on the row in addition to the divergence identity.
They do not require any moment bound on \(Z_s\).

On the doubled space the same two-by-two unitary acts on the copy index for both noises at every site.
The product circular Gaussian law is preserved by the finite coordinate laws, and the action commutes with the common right shifts.
The expected identity diagonal is therefore preserved, as are constant fields.
The [tracial inclusions](../../claims/Yin_C_A0836_v1.md#inclusions) preserve spectral cuts, products, supports and relative inverses.
The cylinder approximation in [C935](../../claims/Yin_C_A0935_v1.md#rotating-an-independent-copy) applies to these complex unitary matrices by dominated convergence on bounded continuous cylinders.
In the identity column the square norm of the omitted sites is unchanged, so the approximation proves continuity in tracial square norm.
Bounded truncations and the trace norm isometry then give continuity for each trace integrable field.

For \(H_z=F_0+zF_1\) the normalized row is exactly the pullback of \(F\), by scalar square mean approximation in the closed complex linear span.
The same is true of \(D\), so the common normalization cancels in \(Z(z)H_z=D_0+zD_1\).
In the affiliated matrix algebra \(H_z^\dagger H_z=E\) and \(H_zH_z^\dagger=I\) for each fixed \(z\).
Thus
\[
  zI-T=H_zF_1^\dagger,\qquad
  (zI-T)^{-1}=F_1H_z^\dagger,\qquad T^{-1}=-F_1F_0^\dagger .
\]
Both inverse products reduce to the identity by inserting \(E\).
No simultaneous choice of exceptional sample sets for uncountably many \(z\) is needed.

### The area estimate

Write \(Y=dZe\) and \(b=b(d,e)<\infty\).
At some finite \(t>0\) the excess is finite, and \(s\le t+(s-t)_+\) gives trace integrability.
The continuous family \(Y(z)\) is locally Bochner integrable and has the same singular law everywhere.
Multiplication on the right in (3) gives exactly
\[
  Y(z)(zI-e^{-1}Te)=d(D_0+zD_1)F_1^\dagger e .
\]
The right side is an affiliated polynomial of degree at most one.
[C937](../../claims/Yin_C_A0937_v1.md#a-polynomial-identity) permits these unbounded coefficients.
Its common spectral cuts make the moment integrals legitimate and the disjoint disk rank bound controls the clipped derivative by one measure on each compact disk.
Here \(b_V=\operatorname{area}(V)b\), so at \(b=0\) the bounded holomorphic representative agrees everywhere with the continuous family.

For \(R\ge2\) take the compact disk of radius \(2R\) and the open disk of radius \(3R\).
The mass in [C937 (5)](../../claims/Yin_C_A0937_v1.md#a-bound-in-trace-norm) is at most \(6C_\chi\sqrt{9\pi R^2b}\).
For the convolution density \(k_\epsilon\) and \(|u|\le R\), the test \(k_\epsilon(u-\cdot)\) has support strictly inside the compact disk.
The distribution normalization gives \(\bar\partial Y_\epsilon(u)=\pi\Lambda(k_\epsilon(u-\cdot))\).
Integrating the nonnegative majorant in \(u\) costs at most \(\pi\) times the mass, independently of \(\epsilon<1\).
This gives (5) with one numerical constant after fixing \(\chi\).

The two normalized rows for \(z,z'=-1/\bar z\) have vanishing inner product since \(1+z\overline{z'}=0\).
Their joint pullback is thus a trace preserving automorphism carrying the original pair to the two mixtures, proving (4) even for unbounded deterministic weights.
For the compactly supported smooth product \(\theta_R Y_\epsilon\), the inner circles at the two simple poles give the stated difference with factor \(-1/\pi\) by integration by parts after scalarization.
On \(L\) the absolute area Jacobian of the involution is \(|z|^{-4}\le16\).
For \(|u|\le4\) the integral of the absolute difference kernel over \(L\) is consequently bounded by \((1+16)\int_{|w|\le6}|w|^{-1}\,dA(w)\).
For \(|u|>4\) its pointwise bound is \(16/|u|^2\), using \(|z-z'|\le4\) and both denominators at least \(|u|/2\).
These integrable bounds justify the interchange on each compact cutoff.
On \(2^j<|u|\le2^{j+1}\) for \(j\ge2\), (5) bounds the integrated derivative contribution by a constant times \(2^{-j}\sqrt b\).
The cutoff derivative on \(R\le |u|\le2R\) costs at most a constant times \(\|Y\|_1 R^{-1}\int_R^{2R}dr/r\).
The first series converges and the last bound tends to zero.
Continuity gives uniform trace norm convergence of the smoothings on \(L\), which is invariant under the involution.
Dividing by \(\operatorname{area}(L)=15\pi/4\) proves (1).

### Deterministic fields and the endpoint

At \(b=0\) the trace norm in (1) vanishes and the two affiliated units cancel.
Each entry of \(B=Z(I+Z^*Z)^{-1/2}\) in the two copies is bounded, independent of its counterpart and equal to it almost surely, hence has zero variance.
Countability gives one constant bounded matrix almost surely, and covariance makes it commute with the right translations.
Thus \(B\in M\), and \(I-B^*B=(I+Z^*Z)^{-1}\) is injective.
Consequently \(Z=B(I-B^*B)^{-1/2}\in L^0(M)\).
Conversely \((I+ZZ^*)^{-1/2}Z\) is a contraction by polar decomposition, with the left weight deterministic and injective when \(Z\) is deterministic.
Square integrability gives vanishing scaled excess by \(t(s-t)_+\le s^2 1_{\{s>t\}}\).
Bounded injective weights in a finite tracial algebra are affiliated units by equality of the two support traces.

For width one and the trivial group, \(F=\eta,D=\xi\) satisfy all the support hypotheses since \(\eta\ne0\) almost surely.
Conditioning on \(|\eta|^2\) gives the tail \(\int_0^\infty \exp(-(1+t^2)x)\,dx=(1+t^2)^{-1}\).
Its integral above \(t\) is \(\arctan(1/t)\), giving \(b(I,I)=1\).
Scaling the numerator by a positive scalar scales the independent difference linearly and this liminf quadratically.

### Both inverse charts

Set \(V=Z_1-Z_0\).
The polynomial before the weights equals \(-Z_0T+zZ_1=Z_1(zI-T)+VT\).
Interchanging the two copies gives \(Z_0(zI-T^{-1})-VT^{-1}\).
Thus after right inversion the two left factors are \(L_0=dVT\) and \(L_1=-dVT^{-1}\), with the same right factor \(e\).
Both are units under the additional hypothesis on \(V\).
The constants \(A_0=dZ_1e\) and \(A_1=dZ_0e\) need not be bounded initially.

Take \(b_0=(I+e^*e)^{-1/2}\) and \(a_j=(I+A_jA_j^*+L_jL_j^*)^{-1/2}\).
The column and row estimates of [C938](../../claims/Yin_C_A0938_v1.md#multiplication-of-the-recovered-operators) make \(e b_0\) and \(d_j=a_jL_j\) bounded injective and \(C_j=a_jA_jb_0\) bounded.
For either mixed family, clipping before multiplication by the contractions leaves a remainder with trace norm at most \(\tau((|Y|-tI)_+)\).
After subtracting \(C_j\), the retained part has norm at most \(t+\|C_j\|\).
The [variational formula in C937](../../claims/Yin_C_A0937_v1.md#the-two-scales) bounds the excess of the weighted inverse at this new threshold by that remainder norm.
On every bounded disk integration costs its area, and along a sequence realizing \(b\) the threshold ratio tends to one.
The left multiplier \(d_*\) in C940 satisfies
\[
  \sum_{j=0}^1(d_*d_j^{-1})(d_*d_j^{-1})^*=I-d_*^2 .
\]
Thus both replacements use contractions and preserve the finite liminf bound.
The common injective pair \(d_*,e b_0\) is fixed in the doubled algebra, where [C938 condition 2](../../claims/Yin_C_A0938_v1.md#two-charts) allows precisely such weights.
The shift zero is permitted by invertibility of \(T\).
The resulting similarity is in that algebra and requires the unit difference assumption.

### Sources and limits

I found the sources adequate at these uses.
I checked the covariant trace and support operations against [C930](../../claims/Yin_C_A0930_v1.md#the-integral-error), [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns), the [JZ19 relative inverse convention](../literature/JZ19/Yin_U001.md#regular-closure-definitions) and the [FK86 finite trace algebra](../literature/FK86/Yin_U001.md#measure-topology-interface).
I compared [R893](Yin_R_A0893_v1.md#finding) and [R894](Yin_R_A0894_v1.md#finding) for the rotation, paired rows and complementary supports.
I compared [R895](Yin_R_A0895_v1.md#finding) for the unchanged rank and measure estimates including the compactness and measure representation inputs.
In [R896](Yin_R_A0896_v1.md#finding) the two charts give a unital map on continuous functions of the sphere, continuous from the uniform norm into measure by the finite controlling measure.
This is the case of [C896](../../claims/Yin_C_A0896_v1.md#two-completions) covered by [R853](Yin_R_A0853_v1.md#finding), with no boundedness hypothesis on the original operator.
I used these reviews at their recorded scopes and did not re-audit the original external proofs.
The Gaussian, scalar integration by parts and spectral calculus steps above use ordinary background.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C940 statement](../../claims/Yin_C_A0940_v1.md#statement) | All finite widths under the stated linearity and support hypotheses, (1), the three conditions, the scalar endpoint, (2) with the additional unit hypothesis and the application to each constrained row. |
| [Finding](#finding) | [C940 argument](../../claims/Yin_C_A0940_v1.md#argument) | Whole argument including the joint rotations, product orders, measure domination, antipodal integral and limits, recognition in the constant algebra, inverse pencils and common weights. |
| [Finding](#finding) | [C936](../../claims/Yin_C_A0936_v1.md#decision-reviewed-boundary-differential) | Paired complex linear rows, deterministic complementary supports and the exact requirement on each numerator in (7). |
| [Finding](#finding) | [C935](../../claims/Yin_C_A0935_v1.md#rotating-an-independent-copy) | Covariant pullbacks, square norm continuity and the extension to the simultaneous complex rotations. |
| [Finding](#finding) | [C937](../../claims/Yin_C_A0937_v1.md#decision-reviewed-planar-derivative) | Right polynomial identity, compact measure bound and normalization, vanishing liminf, clipping and excess. |
| [Finding](#finding) | [C938](../../claims/Yin_C_A0938_v1.md#decision-reviewed-planar-criterion) | Fixed common bounded injective weights in the doubled algebra and the implication from both inverse charts to affiliated similarity at shift zero. |
