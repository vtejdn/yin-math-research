---
author: Yin
---

# Independent review of the scalar summand on the direct square

## Finding

At 2026-12-29T22:59 UTC I independently checked the whole statement and argument of [C2476 v1](../../claims/Yin_C_A2476_v1.md#decision-initial) for Yin.
I worked in a separate agent context, took no part in development and received the fixed proposal and its required inputs without proposer discussion or prior review conclusions.
The argument establishes (1)–(5), the simultaneous choice of \(S\), transport of further rank drops and the fixed-template assertion.

The critical point is splitting off a chain in the full module.
The map \(N^{s-1}\) takes the excluded sum onto \(\ker N\cap\operatorname{im}N^s\) and its kernel on \(\ker N^s\) lies in that sum.
Thus the complement has dimension \(d_s-d_{s+1}\).
The first nonzero coefficient at index \(i\) of any relation modulo \(\operatorname{im}N^s\) would belong both to the complement and to \(\ker N^s\cap(\operatorname{im}N+\ker N^i)\), which lies in the excluded sum.
This proves the independence needed to define \(w\), including \(wN^s=0\) for the first row of \(AN\).
The module images here correspond to Hilbert range closures for bounded operators.

For the forward shift, averaging kills \(D_0\) by cancellation at consecutive antidiagonal positions, and the diagonal entries \(-i\) give the positive sign in \([D_0,L]=N_1\).
Consequently the first shift sends the array kernel into the array image.
The intertwining maps in both directions give the two scalar identities on the quotient, since \(zA_2\) kills the full image and \(B_2v\) lands in the full kernel.
This works also for \(s=1\) and \(\beta=0\).
The intersection projection in (7) comes from a stacked kernel over the regular closure, so \(S\) is independent of the chosen eigenvalue even for infinite point spectrum.
The two spectral cuts cost at most half the product trace in total.
With \(d_s-d_{s+1}\ge\delta^2/(6n)\) this gives exactly the bound (2).

The interpolation in C488 uses invertible input evaluations and output rank bounds, valid also for rectangular pencils after common left normalization.
That normalization preserves ranks and makes both coefficients bounded, so near-maximal rank holds on an open set by lower semicontinuity.
Only finitely many rational points can have deficit at least the given positive deficit.
Linearization preserves deficits, and the kernel dimension on \(p\) is at least \(\mathrm t(p)-r(A-\lambda B)=\delta\).

The substitution uses \(1+a_i\beta_i=\lambda_i\beta_i\), giving the same nonzero multiplier \(\rho\) on both sides.
The complementary block is polynomial even for nonorthogonal splittings, so the two generic ranks are attained together.
For singular counts, (8) gives \(Y_e L Y_e=\rho^{-1}W\widetilde Y\widetilde Y^\dagger\widetilde YV=Y_e\).
Compression to the supports therefore controls the relative inverse as well as the original matrix.
Reciprocation omits the zero atom, and increasing strict cutoffs to the endpoint gives the closed tails in (3).
Amplifying the maps preserves their norms, and each logarithmic integral below the shift \(\log C\) costs at most \(r(Y)\log C\).

I checked the final lower bound in the omitted-zero logarithmic determinant convention of C516.
Its graph equations fix the integral template before label evaluation.
The fixed coefficient sums bound the positive part uniformly, and undoing a scalar denominator \(d\ne0\) changes the logarithmic determinant by at most \(r(Y)\lvert\log |d|\rvert\), uniformly bounded at fixed shape.

The cited inputs suffice at the scopes below.
I found no missing source for a substantive step and relied on the recorded JZ19 source inspection for matrix regularity and relative inverses.
I did not re-audit the original literature, the complete supporting Claims or any Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2476_v1.md#statement) | All quantifiers, trace bound, singular tails, logarithms, further rank drops, determinant class and fixed templates. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2476_v1.md#argument) | Whole proof from the complemented chain through the uniform template comparison. |
| [Finding](#finding) | [C453](../../claims/Yin_C_A0453_v1.md#conventions-on-modules-and-traces) | Projection modules, dimension, splittings and passage to tensor factors. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Actual regular closure, matrix regularity, support projections and relative inverses. |
| [Finding](#finding) | [C497](../../claims/Yin_C_A0497_v1.md#detecting-distinct-eigenvalues-in-a-tensor-difference) | Tensor difference and finite chain calculation only, without invoking the finite-spectrum equivalence. |
| [Finding](#finding) | [C488](../../claims/Yin_C_A0488_v1.md#pencils-and-the-total-size-of-their-rank-drops) | Interpolation in (2) and its extension to rectangular affiliated pencils. |
| [Finding](#finding) | [C2423](../../claims/Yin_C_A2423_v1.md#singular-counts) | Positive upper counts under bounded factors and compression. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Conventions, graph equations, both estimates in (1) and their use for fixed templates. |
