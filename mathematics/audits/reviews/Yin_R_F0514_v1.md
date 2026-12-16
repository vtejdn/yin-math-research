---
author: Yin
---

# Projected singular logarithms and almost-sure Brown convergence

## Finding

At 2026-12-16T02:21 UTC I independently reviewed the entire [F0510 v1 candidate](../../claims/Yin_C_F0510_v1.md#decision-residual-candidate) dated 2026-12-16T02:18 UTC for Yin.
I worked in an isolated Codex context outside proof development, with the candidate, the Task scope, applicable rules and necessary mathematical inputs.
I formed the findings before checking earlier reviews of those inputs and received no development dialogue, strategy notes or proposer defenses.

The argument establishes all the claimed criteria given the [strict comparison](../../claims/Yin_C_F0509_v1.md#statement).
I checked that comparison's hypotheses and conclusions at each use.
Acceptance requires the comparison itself to be established separately.
The implication from the array assumptions alone to the residual condition remains open.
This review concerns an intermediate result for F0012 v4.

### Factorization and simultaneous estimates

The strict-upper average in F0418 v6 is \((n-1)/(2n)\) times the raw Lindeberg average, and its diagonal condition agrees with (D-trunc).
Injectivity excludes a shrunk subspace of \(Q\) by the trace dimension inequality.
The affine theorem gives finite free log and supplies eventual invertible Gaussian witnesses, since active Gaussian upper laws are planar.
One witness suffices for the numerator flag by the characteristic identity over \(\mathbb C(z)\).
This argument imposes no density assumption on \(W\).
The free Schur product is legitimate in the positive logarithmic class, with determinant one for the two shears and trace weights \(m,h_0\) after multiplying by total channel size.
When \(h_0=0\) one just uses the upper left block.

The determinants of the two channel basis changes occur to power \(n\) at finite size and with precisely the same per-site logarithm in the free formula.
Nonvanishing of the product in the field implies invertibility of each diagonal block there.
Exceptional evaluations have zero area.
A noise-free block contributes its coefficient determinant exactly on both sides.
For every other block the strict comparison gives
\[
    n^{-1}\log|\det M_\alpha|-q_\alpha l(M_\alpha(s))
      = n^{-1}\big(\log B(M_\alpha)-J_{k_\alpha}(C_\alpha)\big)+o(1).
\]
The domain and range conventions agree after interchanging tensor factors.
The site inclusions and either additional inclusion allow \(k_\alpha=2r_\alpha-1\).
With the sites alone the logarithmic cutoff suffices.
The dimension and exterior degree restrictions are inherited in both uses, with degree zero for the site spaces.
The minor logarithms divided by \(n\) have scalar approximations common to every disk and sheet.
Intersecting finitely many events for the fixed flag retains all allowed space choices and every subsequence, since the estimates already hold pathwise and use sheet maxima.

For degree \(d\le mn\) the finite roots have total mass \(d/(mn)\) and \(\sum_{i=1}^d\log|z-y_i|=mnU_{\nu_n}(z)\), even when \(d=0\).
Subtracting the two factorizations therefore gives exactly \(c_n+\mathcal A_n-\mathcal R_n\) up to the claimed error.
The coefficient of degree \(mn\) is \((-1)^{mn}\det Q(W)\).
No inverse of a principal restriction or bound on the leading coefficient is needed.

### From a single sheet to weak convergence

The centered kernel extends continuously by zero at infinity in every finite disk norm.
Its uniform bound controls the signed integral \(Z_n\) by twice that bound.
Integrating (1) on the unit disk with one sheet choice and subtracting the resulting scalar on all sheets gives
\[
          \mathcal R_n-u_n=-m(Z_n-\operatorname{avg}_{D_1} Z_n)+o(1).
\]
The scalar error is controlled by the unit disk \(L^1\) error of the sheet maximum divided by the disk area.
This proves necessity with the specified mean, and any admissible centering implies the product-area test by the triangle inequality.

Conversely, the product-area test on one sheet transfers to \(Z_n(z)-Z_n(z')\) by the same identity.
Its uniform product \(L^2\) bound gives \(L^1\) convergence by splitting at each positive tolerance and using Cauchy–Schwarz.
Averaging in \(z'\) controls the deviation from the disk mean.
Pairing this deviation with \(\Delta\varphi\) for a smooth test supported inside the disk gives \(2\pi\int\varphi\,d(\nu_n-\mu)\) with \(\varphi(\infty)=0\).
The kernel norm bound justifies integration and the constant pairs to zero.
Integer disks exhaust the plane, and compact cutoffs capture arbitrarily close to the full unit mass of \(\mu\).
This excludes escape of mass, including any persistent atom at infinity, and gives both stated weak modes on their domains.
Once the residual is centered, (1) leaves only the scalar \(c_n+b_n-u_n\), whose necessity follows by taking a disk average.

### Couplings and Taylor forms

The [site selection](../../claims/Yin_C_F0502_v1.md#ordinary) uses a deterministic schedule and a first admissible enlargement with fallback at that size.
With a fixed sheet, the positive logarithms of the projected inverse singular values and their disk integrals on either indicated event are measurable in that size's entries.
Even for an exceptionally large site set the [constant projection estimate](../../claims/Yin_C_F0506_v1.md#statement) gives integrability with zero padding.
For summable violations the probability of any violation after \(N\) is bounded by the corresponding tail sum.
Integer disks and rational tolerances then suffice for the third item.
If the violation probabilities \(p_n\) at one fixed disk and tolerance have divergent sum, the independent coupling bounds the probability of no violation from \(N\) through \(K\) by \(\exp(-\sum_{n=N}^K p_n)\).
Thus infinitely many indicated sizes violate necessity almost surely, even if individual success probabilities are small.
The criterion makes no demand on paths with only finitely many indicated sizes.

At each prescribed positive scale the two input multipliers have moduli at most one and squared sum one.
Truncation preserves both array conditions, while Gaussian convolution and the denominator witnesses give eventual exactness almost surely.
At each sufficiently large fixed size, countably many positive rational scales witness a nonzero analytic leading coefficient function.
The denominator therefore stays invertible for all sufficiently small positive scales on that sample.
Dividing the homogeneous form by its first nonzero Taylor power gives a nonzero limiting form whose projective roots vary continuously with multiplicities.
On \(P_n\ne0\) that power is zero.
The fixed-size limit allows a deterministic choice below \(1/n\) with error probability below \(n^{-3}\) at distance \(1/n\).
Summability transfers weak limits along every subsequence under each coupling of the pairs, and independent pairs remain available for necessity.
The transfer gives no ordinary potential estimate for the Taylor form.
Moving its vanishing mass at infinity to zero preserves the planar limit by the same compact cutoffs.

### Source scope

I found no additional substantive source obligation.
I checked the [affiliated logarithm rules](../literature/HS07/Yin_U001.md#affiliated-logarithms) and the application of Haagerup and Schultz, Theorem 2.7, at the [recorded source check](Yin_R_F0398_v1.md#finding) for the finite normalized amplifications.
I used the established Brown representation at that scope without re-auditing its original proof.
After the initial inspection I checked the relevant coverage in the earlier findings on the [flag and regularizations](Yin_R_F0422_v6.md#finding), [projective roots](Yin_R_F0422_v5.md#finding), [two levels](Yin_R_F0422_v1.md#finding), [kernel](Yin_R_F0397_v1.md#power-tests), [sites](Yin_R_F0506_v1.md#finding), [algebraic estimates](Yin_R_F0510_v1.md#finding) and [prescribed minors](Yin_R_F0512_v1.md#finding).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Residual criterion](../../claims/Yin_C_F0510_v1.md#statement) | All hypotheses, spaces, cutoffs, pathwise equivalences, scalar test, couplings and perturbation quantifiers. |
| [Finding](#finding) | [Block comparison](../../claims/Yin_C_F0510_v1.md#comparison) | Complete proof beginning with both factorizations, including the free weights and degree deficit. |
| [Finding](#finding) | [Centering](../../claims/Yin_C_F0510_v1.md#centering) | Sheet maxima, product area, weak convergence, ordinary potentials and both directions of (2). |
| [Finding](#finding) | [Noise](../../claims/Yin_C_F0510_v1.md#noise) | Noisy inputs, deterministic approximation, all joint couplings and planar reassignment. |
| [Finding](#finding) | [Realization](../../claims/Yin_C_F0418_v6.md#statement) | Fixed affine data, array conditions, traces and free injectivity. |
| [Finding](#finding) | [Flag](../../claims/Yin_C_F0418_v6.md#generic) | Gaussian witnesses, finite extension, basis factors, block identities and independence from density of the original arrays. |
| [Finding](#finding) | [Strict comparison](../../claims/Yin_C_F0509_v1.md#statement) | Interface for both cutoffs, inclusions, scalar approximation, simultaneous choices and invertible sizes. |
| [Finding](#finding) | [Minor norm](../../claims/Yin_C_F0508_v1.md#statement) | Projection orientations, exterior degree bounds, positivity and uniform scalar replacement. |
| [Finding](#finding) | [First Taylor form](../../claims/Yin_C_F0418_v5.md#projective) | Fixed-size analyticity, measurability, multiplicities and projective root continuity. |
| [Finding](#finding) | [Task scope](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Almost-sure question under arbitrary couplings only. |
| [Finding](#finding) | [Free identity](../../claims/Yin_C_F0394_v1.md#proof) | Affiliated arithmetic, logarithmic moment and normalized Schur determinant. |
| [Finding](#finding) | [Kernel](../../claims/Yin_C_F0393_v1.md#kernel) | Uniform disk norm bounds and continuity at finite points and infinity. |
| [Finding](#finding) | [Two levels](../../claims/Yin_C_F0418_v1.md#two) | Centering, distributional tests and full mass in the pathwise application. |
| [Finding](#finding) | [Input noise](../../claims/Yin_C_F0418_v6.md#limits) | Array hypotheses, density and eventual denominator invertibility for each deterministic scale sequence. |
| [Finding](#finding) | [Sites](../../claims/Yin_C_F0502_v1.md#ordinary) | Measurable selection from one size's data and deterministic schedule. |
| [Finding](#finding) | [Constant projections](../../claims/Yin_C_F0506_v1.md#statement) | Disk integrability of the site-only test, including exceptional site counts. |
