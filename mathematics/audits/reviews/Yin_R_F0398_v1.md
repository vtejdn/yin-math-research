---
author: Yin
---

# Independent review of Brown limits for fixed affine realizations

<a id="finding"></a>
## Fixed-law probability limits

At 2026-12-15T11:25 UTC I independently reviewed the full [F0394 v1 candidate](../../claims/Yin_C_F0394_v1.md#decision-realization-candidate) for Yin.
I worked in a separate agent context outside proof development, without proposer dialogue.
I formed my first findings from the fixed statement, argument and mathematical inputs before consulting the earlier reviews below.
I rechecked the explicit faithful normal tracial state and disk notation in the statement.
The proof establishes all the asserted fixed-law conclusions for the chosen realization under arbitrary cross-size coupling.

### Denominator and logarithms

Injectivity rules out a shrunk coefficient subspace because the range projection on that source would have trace smaller than the source projection.
The [affine dichotomy](../../claims/Yin_C_F0385_v15.md#statement) then gives a finite logarithm.
Conversely a kernel of positive trace forces determinant zero.
I checked the [block argument](../../claims/Yin_C_F0385_v15.md#blocks) and [weighted sums](../../claims/Yin_C_F0385_v15.md#coupling), reusing the [v15 review](Yin_R_F0389_v15.md#all-affine-scalar-contracts) for the earlier determinant inputs.

For source applicability I used the [HS07 fraction and product rules](../literature/HS07/Yin_U001.md#affiliated-logarithms) and checked [Haagerup and Schultz, Theorem 2.7, pp. 7–8](https://arxiv.org/pdf/math/0605251#page=8).
The normalized matrix amplifications remain finite with faithful normal tracial states.
Embedding rectangular blocks in the larger square algebra makes the products with the inverse legitimate in the positive logarithmic class.
Each shear and its inverse have equal determinants by sign conjugation, and their product has determinant one.
Multiplying the three factors restores \(D-wI\) in the first corner.
The diagonal trace weights are \(m/(m+h)\) and \(h/(m+h)\), giving (1) even when the numerator logarithm is \(-\infty\).
The Brown probability has finite positive logarithmic moment, while the negative part of the translated logarithm has uniformly bounded area integral on any disk.
Thus the free potential and shifted pencil logarithm are finite for almost every \(w\).

### Admissible dimensions

I checked the [parity argument](../../claims/Yin_C_F0385_v16.md#argument) against its scalar and strict block cases and consulted the [v16 review](Yin_R_F0395_v1.md#parity-and-moments).
In the exceptional block the two transpose signs multiply to \(-1\) in every active tensor term, forcing singularity at odd total size.
All finite-target blocks have common even dimensions, and all unobstructed blocks admit the full sequence.
Shared entries need only a finite union bound.
Convergence in probability of the denominator logarithm to a finite value makes singularity negligible along the selected dimensions.

When all sizes are selected, choose a single odd size \(n\) and an invertible sample satisfying every almost-sure support restriction.
At this sample the coefficient of \(w^{mn}\) in \(\det L_w\) is \((-1)^{mn}\det Q\ne0\).
Outside its finite zero set the sample contradicts any odd obstruction for the shifted pencil, even if its block decomposition varies with \(w\).
On the even branch no odd witness is needed.

I checked [Schultz, definitions (iv)–(v) and Theorem A, pp. 2–3](https://arxiv.org/pdf/math/0308192#page=2) in the cited v1.
The independent real and purely imaginary families have the required transpose signs, with real diagonal variance \(2/N\) and imaginary-family diagonal zero.
The theorem allows either family to be empty and gives a common event for scalar polynomials.
On this event the quotient by norm-null sequences gives the claimed isometric homomorphism, whose fixed matrix amplification is contractive.
For \(0<c<\|Q(s)\|^{-2}\) a bounded inverse gives an upper norm bound \(1-c\|Q(s)^{-1}\|^{-2}<1\), whereas any singular auxiliary \(Q_N\) gives norm at least one.
This excludes the obstruction without using Gaussian norm convergence for the original laws.
I accept both cited external theorems at their checked statements and did not re-audit their proofs.

### Planar convergence and polynomials

For almost every fixed level, (1) uses two probability limits on the same dimensions.
Any finite measurable replacement on denominator failure changes a deviation probability by at most that failure probability.
Clipping the absolute error at one permits integration in probability space and area, including samples with eigenvalue atoms.
From any subsequence choose successive sizes so that at the \(j\)-th size the expected clipped integral on disk \(D_j\) is below \(2^{-j}\).
Summability yields convergence in area measure almost surely on every fixed disk.

I checked the [centered kernel bound](../../claims/Yin_C_F0393_v1.md#kernel) and its [review](Yin_R_F0397_v1.md#power-tests).
Local integrability of every finite power of the logarithm and the uniform \(O(\rho/|y|)\) decay at distant centers give the bound for any probability with finite positive logarithmic moment.
If those moments diverged along a pathwise subsequence, the centered \(L^1\) bound would force the area where the potential stays below any fixed threshold to tend to zero.
This contradicts convergence in measure to a finite function on the unit disk.
The resulting \(L^p\) bound for \(p>q\) controls the \(q\)-power error above \(K\) by a constant times \(K^{q-p}\) after integration.
Local \(L^1\) convergence permits the distributional Laplacian test, and compact cutoffs with limiting mass arbitrarily close to one upgrade vague convergence to weak convergence.
The subsequence argument gives both assertions in probability, and bounded continuous tests pass to expectations.

In the [word chains](../../claims/Yin_C_F0385_v15.md#linearization) each row and column contributes only at its assigned output and input, with the interior letters in order and the empty product for length two.
The triangular inverse is polynomial, so all sizes work, including for reducible or nilpotent outputs.
This resolves the stated probability result within [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators).
Eventual invertibility, regularized obstructed odd dimensions and general almost-sure limits remain outside this finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0394_v1.md#statement) | Fixed laws, realization, denominator tiers, exceptional assignments and all probability and mean-measure conclusions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0394_v1.md#proof) | Complete argument including affiliated arithmetic, trace weights and external theorem interfaces. |
| [Finding](#finding) | [Parity](../../claims/Yin_C_F0394_v1.md#parity) | Odd witness and bounded-inverse exclusion by Gaussian substitution. |
| [Finding](#finding) | [Planar limits](../../claims/Yin_C_F0394_v1.md#planar) | Clipped errors, all finite local powers, weak convergence, means and matrix word chains. |
| [Finding](#finding) | [Affine dichotomy](../../claims/Yin_C_F0385_v15.md#statement) | Model and positivity for injective affine denominators. |
| [Finding](#finding) | [Parity criterion](../../claims/Yin_C_F0385_v16.md#statement) | Probability limits and exact odd obstruction on the original supports. |
| [Finding](#finding) | [Kernel](../../claims/Yin_C_F0393_v1.md#kernel) | Deterministic uniform centered bounds only. |
| [Finding](#finding) | [Affiliated rules](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Matrix class, inversion, sums and determinant multiplicativity. |
| [Finding](#finding) | [Word chains](../../claims/Yin_C_F0385_v15.md#linearization) | Ordered products, signs and universal triangular pivot. |
