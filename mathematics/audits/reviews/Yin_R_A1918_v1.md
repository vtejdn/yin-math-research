---
author: Yin
---

# Uniform logarithmic integrals for a fixed number of commuting characters

## Finding

At 2026-12-26T12:06 UTC I independently reviewed the full statement and argument of [C1951 v1 at its initial decision](../../claims/Yin_C_A1951_v1.md#decision-initial) for Yin.
I had no part in developing the proof.
I first checked the fixed mathematics, including the Haar estimate used from C1614, in an isolated context without development discussion or previous verdicts on C1951.
Only after forming my findings did I check C1614's selected decision and the scope of its adopted review.
I find both scalar bounds and the stated matrix consequences correct.
This covers commuting characters under the specified Fourier hypotheses and leaves the general [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) open.

### The lifted logarithm

Choosing a representative of each distinct substituted character gives distinct exponents on the full torus, with at most \(S=(2D+1)^d\) terms and maximum coefficient modulus one.
For [C1614 (6)](../../claims/Yin_C_A1614_v1.md#a-power-bound-independent-of-the-exponents) take the character of a largest coefficient and any other term's character.
Their ratio sends Haar probability to Haar probability on the circle.
For a sublevel set of measure \(u>0\), shifts where this ratio is within \(u\) of one have measure at most \(u/2\), so they account for at most half the mean overlap \(u^2\).
Some other shift preserves overlap at least \(u^2/2\) while the difference cancels one term and retains a coefficient of modulus at least \(u\).
Thus the induction replaces the preceding exponent \(a\) by \(a/(2+a)\), starting at one.
With \(a_S=1/(2^S-1)\) this gives \(m\{F>\log S+w\}\le C_S e^{-a_S w}\) for \(w>0\), sufficient for the uniform second moment.
The [adopted finding R1574](Yin_R_A1574_v1.md#finding) checks precisely this step in the same argument.
Neither the coefficient inequality nor the free comparison results in C1614 enter this use.

On almost every coordinate fiber the shifted polynomial has degree at most \(2D\) and is nonzero, by the second moment bound and Fubini.
Each root contributes at most \(1/(2|k|)\) at \(k\ne0\), including boundary roots by square summability and almost everywhere identification of the radial limit.
Parseval in the other variables gives energy at most \(D^2/k^2\) on the frequency slice.
Summing over coordinates and \(|k|>L\) gives \(O_{d,D}(1/L)\) outside the box.
Taking \(L\) comparable to \(j^{1/d}\) with fewer than \(j/2\) sites inside gives (3) for large \(j\), with the second moment covering the rest.
The exponent \(-1/2-1/(2d)=1/p_d-1\) is exactly the required weight.

### Relations and smoothing

The difference of two frequencies in the Fejér box has maximum norm at most \(2N-2<R\), so the finite pairing uses distinct coefficients of the original measure.
In the angular box of radius \(1/N\) the kernel has mass at least \((\cos^2(1)/\pi)^d\).
There \(|Q(y-h)|\le (1+dDS)\max(|Q(y)|,1/N)\), giving the asserted truncation even at zeros.
The additive constant is absorbed by \(A(1)=1\).
Monotone convergence applies to the truncations for \(R=\infty\).
For \(R\ge6\) finite, \(\log\lfloor R/3\rfloor\) is comparable to \(\log R\), so a fixed factor covers depth \(4\log R\).
The smaller integer values of \(R\) require only a bounded depth.

For (4) the collision probability of the image boxes is at least the reciprocal of their occupied count.
After fixing the other coordinates' boxes the relation restricts the last coordinate to at most \(R\) projected intervals of length at most \(dt\), including possible wraparound.
Hence the count is bounded both by \(C_dt^{-d}\) and, for finite \(R\), by \(C_dRt^{1-d}\).
For \(q>2\), Hölder bounds the convolution norm by \(\|\widehat\mu\|_q\|\widehat K\|_{2q/(q-2)}\).
The latter factor is at most \(b_t^{-(1/2-1/q)}\) by Parseval and the supremum bound.
The dyadic blocks of the rearrangement beginning at \(2^j\) have \(\ell^{p_d}\) norms at most \(2^{j/p_d}A(2^j)\), summable by comparison with the preceding blocks in the Lorentz sum and the first coefficient.
For \(q=p'>p\) summability follows from the weak bound, also when \(p=2\).

### Induction and matrices

The normalized projection separates the terms, and the extreme chosen relative to a largest coefficient kills exactly one term while leaving \(1/2\le b\le1\).
Multiplication back by \(\chi\) restores the original exponent box for induction.
The shifted exponents are differences in the doubled box, so translations by \(U_t\) perturb both functions by \(O_{d,D}(t)\), independently of the length of \(v\).
On each interval meeting \(E'_t\) the second derivative bound gives the rotated real derivative at least \(t^\alpha/4\) throughout.
The real part then spends at most \(O_{d,D}(t^{1-\alpha})\) time in the prescribed range.
Summing the intervals and averaging by Haar invariance gives \(m(E'_t)\le C_{d,D}t^{1-2\alpha}\).
The inclusion \(E_t+U_t\subset E'_t\) gives \(\mu(E_t)\le\int_{E'_t}\mu*K\,dm\) even for singular \(\mu\), so Cauchy–Schwarz proves (7).

For \(t\le R^{-4}\), \(1/R\ge t^{1/4}\), so the power left in (7) is
\[
  \frac12-\frac1{8d}-\frac{d-3/4}{2d}=\frac1{4d}.
\]
This integrates against \(dt/t\), and any range above the fixed smallness threshold has bounded logarithmic length.
Tonelli gives the complementary bound \(\alpha^{-1}\int\log^-|Q_1|\,d\mu\), with normalization costing at most \(\alpha^{-1}\log 2\).
For (2) the power left is \(\alpha>0\) by the choice of \(p'\).
A preceding power \(\eta>0\) yields \(\alpha\eta\) on the complementary event, with \(t^\alpha/b\ge1\) covered by \(M\ge1\) and \(b\ge1/2\).
The single term has modulus one and the number of steps is bounded by \(S\).

For generic rank \(r>0\) a nonzero maximal minor has exponents bounded by \(rD\) and a maximum coefficient bounded away from zero by finiteness of the possible nonzero subset sums, or by integrality.
The weak hypothesis implies the Lorentz hypothesis since \(1/p_d-1/p<0\).
Thus the minor is nonzero almost everywhere, giving pointwise rank \(r\) there and rank \(r\) for the summed trace.
The exterior power comparison bounds the negative logarithmic sum by that of the minor plus \(r\log C\), since each positive singular value is at most \(C\).
A smallest positive value at most \(t\) forces minor modulus at most \(tC^{r-1}\).
Applying (2) with degree \(rD\) after normalization and counting at most \(r\) values gives the asserted power bound, with the trivial estimate above the normalized threshold.
Rank zero contributes no positive spectral mass.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1951 v1 statement](../../claims/Yin_C_A1951_v1.md#statement) | Both Fourier hypotheses, collection and normalization, uniformity in dimension and relations, and all matrix conclusions. |
| [Finding](#finding) | [C1951 v1 argument](../../claims/Yin_C_A1951_v1.md#argument) | Full proof of (1)–(7), including the two depth ranges, derivative induction and comparison with maximal minors. |
| [Finding](#finding) | [C1614 v1 selected decision](../../claims/Yin_C_A1614_v1.md#decision-reviewed-sparse-minors) | Only (6) on the full Haar torus for the second moment of the lifted logarithm, including the translation proof and the scope of the adopted review. |
