---
author: Yin
---

# Integrability on both sides of finitely many double cosets

## Finding

At 2026-12-27T23:14 UTC I independently reviewed the full statement and argument of [C2160 v1, initial decision](../../claims/Yin_C_A2160_v1.md#decision-initial) for Yin.
I worked in a separate agent context with no role in the proof's development.
I formed my initial judgment from the fixed mathematics without development discussions or earlier verdicts, then checked the relevant arguments, selected decisions and declared review scopes of the four direct dependencies.
I used those decisions for the indicated mathematical inputs and did not independently audit the earlier review files or the proofs of their external sources.
I find (1)–(5), their stated ranges and the failure of the converse below two correct.

### Recovering the factors

The common multiplier \(R\) satisfies \(R^2+\sum_i (Y_iR)^*(Y_iR)=I\), so the entire column \(B\) is contractive and the multiplier can be cancelled in the affiliated ring.
For \(i\ne j\), a point of \(H\cap g_i K g_j^{-1}\) would identify the two double cosets.
Hence restriction to \(H\) kills the off-diagonal blocks of \(BB^*\).
For a projection \(e\) over \(M_{L_i}\), faithfulness gives
\[
 (I-e)C_i(I-e)=0
 \quad\Longleftrightarrow\quad (I-e)B_i=0
 \quad\Longleftrightarrow\quad e g_iY_i=g_iY_i .
\]
This checks the rectangular version of the support argument in C1973 directly.
Only the finitely many positive spectra of the compressed Grams enter the choice of \(\delta\).
If all supports vanish, the asserted first count is zero.

Otherwise write \(X=|X^*|V\) and \(D=PV\), with \(P\) the strict cut in (6).
Then \(Dp=D\), \(DD^*=P\), and \(sDB=(s|X^*|^\dagger P)TR\) with both outside factors contractive.
With \(h=\sqrt{\delta/2}\), the lower trace estimate and the split into singular values at most \(h\) and above \(h\) give
\[
 \delta\,\mathrm t(P)\le\mathrm t(D E_H(BB^*)D^*)
 \le h^2\mathrm t(P)+\|B\|^2 F_T(sh).
\]
Thus each block of \(X\), being obtained by a coordinate isometry on the right, has count bounded by \(2\|B\|^2 F_T(sh)/\delta\).
This bound uses only the right coefficients and subgroup data.
For \(T^*\) the fixing projection on the corresponding block is \(g_i^{-1}q_i g_i\), and taking adjoints preserves every positive count with the summed traces.
Combining the two estimates proves (2).
For \(X=I\) and right coefficient \(\epsilon I\), the left count at \(1/2\) remains positive while the product count at any fixed positive level eventually vanishes.

Put \(Z=q_i p_i\).
The right side of (7) equals \(X_i ZZ^\dagger Z g_iY_i=X_i g_iY_i\), even if \(Z=0\).
The finite intersection makes \(Z^\dagger\) bounded, and the final \(q_i\) moves to \(K\) by conjugation.
Integration of (2) against the increasing moment functions now works for all positive exponents, since fixed rescaling preserves finiteness for powers and for powers of \(\log(1+x)\).
Vanishing of the counts above a fixed bound handles boundedness.

### The converse

For bounded rectangular factors the two positive Grams on the middle space pair under the trace through \(E_L\) by Fourier restriction.
The ordinary trace of the finite regular representation on that space is \(|L|\) times the summed group trace, giving (8) without a width factor.
The different \(X_i\) have orthogonal output ranges by polar decomposition, and the different \(Y_j\) have orthogonal initial spaces for the same reason.
At fixed \(i+j=l\) both orthogonalities hold between distinct pairs, so the norm is bounded by the maximum \(2^l\).
The levels with \(2^l\le s\) sum to at most \(2s\).
Among the other pairs at least one orthogonality holds, enough to annul the trace inner product by cyclicity.
On each corresponding rectangle \(xy>2^{i+j-2}>s/4\), which gives the restricted integral after summing (8).
Removing the low part by the norm comparison and using the second moment at \(s\) gives the strict count at \(3s\).
For finite upper cutoffs the lower truncations converge in norm, so counts at \(3s+\epsilon\) pass to a bound at \(3s\) by decreasing \(\epsilon\) to zero.
Removing the upper cutoffs costs at most the sum of the discarded ranks, tending to zero even at an atom.
Truncation replaces discarded mass by mass at zero, which cannot increase the integral.

The layer integral in (3) contains \(\int_0^{4xy}s^{p-3}\,ds\), finite for \(p>2\) when \(xy>0\).
At \(p=2\), convergence of the counts and Fatou's lemma bound the second moment of \(XY\) by the limit inferior of the truncated product moments, which (8) bounds by \(|L|\|X\|_2^2\|Y\|_2^2\).
For logarithms, dropping the two tails at \(s\) leaves norm at most \(s^2\), so the count bound integrates using \(\log(1+s^2)\le2\log(1+s)\).
For a sum of \(N\) terms, cutting each at \(s\) leaves norm at most \(Ns\) with rank loss at most the sum of their counts.
Together with conjugation of the right subgroup this proves the converse in all the classes in (1).

### Scalar quantiles and cyclic powers

At trivial intersection C2156 (5)–(6) gives (9), since the conditional Grams are \(\|B\|_2^2 AA^*\) and \(\|A\|_2^2 B^*B\).
The trace identity follows by the same restriction.
The strict count satisfies \(F_X(x_t)\le t\) by right continuity, while the closed count at a positive \(x_t\) is at least \(t\) by approach from below.
Clipping thus changes the product by rank at most \(2t\), and (9) gives the first inequality of (4).

When \(x_t R_Y(t)>0\), use \(P,B,a,R\) as in the argument.
The contraction on the left of \(XY\) is \(x_t P X^\dagger\), and the right multiplier clips \(|Y|\) by multiplying each positive value \(u\) by \(\min(1,y_t/u)\).
We have \(a\ge t\) and \(R^2\ge t y_t^2\), including at atoms.
Thus \(\|PB\|^2\le4daR^2/t\) while \(\|PB\|_2^2=aR^2\) and its rank is at most \(a\).
The part at most \(R/2\) contributes at most \(aR^2/4\), forcing \(F_{PB}(R/2)\ge3t/(16d)>t/(16d)\).
Contraction comparison gives the lower quantile bound for this summand of \(D\) with factor \(1/2\).
Taking adjoints and exchanging colors gives the other summand with the same factor.
The maximum yields \(D/4\), also when either term vanishes.
The generalized inverse pushes Lebesgue measure on \((0,1)\) to the scalar singular law, since the set where \(\mu_v>s\) has length \(F(s)\).
Both constant changes of variable in (4) preserve integrability near zero.

For exponent \(\alpha>1/2\), both \(t x_t^2\) and the near-zero part of the integral from \(t\) in the clipped second moment have order \(t^{1-2\alpha}\).
The remaining integral is bounded.
This gives (10) with exponent \(\alpha+\beta-1/2\).
Each infinite cyclic generator has Haar spectral law, and the arc where \(|1-z|\le s\) has measure \(2\arcsin(s/2)/\pi\) for \(0<s<1\).
The factors are injective, and the inverse in reverse order has exponents \(k,j\), with the same coloring bound after the exchange.
Inverting (10) gives strict upper counts of order \(u^{-1/(j+k-1/2)}\).
The closed count at \(u\) lies between the strict counts at \(u\) and \(u/2\), proving (5) by reciprocity with constants depending only on \(j,k,d\).
C1411 supplies quasiconvexity for the infinite cyclic orbits under the stated free vertex action, so the fixed-pair coloring of C2156 applies when the intersection is trivial.
In the free product the tree gives \(d=1\).
The proposed interval for \(\alpha\) then yields \(\alpha>1/2\), \(p\alpha<1\) and \(p(2\alpha-1/2)>1\), proving the advertised failure for each \(0<p<2\).

### Sources and limits

I found no missing substantive source for these steps.
The spectral comparisons of C1867 use the same trace on rectangular corners, and its reciprocity argument applies to the positive supports because the polar isometry identifies them trace preservingly.
The group and geometric inputs are used only as specified below.
There is no further support premise in the initial decision.
For [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract), the first logarithmic moment of a represented relative inverse tests the negative logarithm on the original positive spectrum, since \(\log(1+u)-\log^+u\) is bounded.
The argument assumes that representation and gives no general existence or uniformity assertion for integral matrices.
The example below two concerns affiliated factors and does not decide the Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2160_v1.md#statement) | All matrix and scalar hypotheses, (1)–(5), moment ranges, constants, geometric application and sharpness. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2160_v1.md#argument) | Whole proof including both support cuts, simultaneous reconstruction, dyadic limits, quantile endpoints, inverse powers and counterexamples. |
| [Finding](#finding) | [C1973 v1](../../claims/Yin_C_A1973_v1.md#decision-reviewed-each-double-coset) | Minimal fixing projections by faithful compression after clearing in the argument for (9), checked for the rectangular blocks. |
| [Finding](#finding) | [C2156 v1](../../claims/Yin_C_A2156_v1.md#decision-reviewed-coset-comparison) | Scalar specialization of (5)–(6) and condition (1) for the free product and fixed quasiconvex pair. |
| [Finding](#finding) | [C1867 v1](../../claims/Yin_C_A1867_v1.md#decision-reviewed-circle-powers) | Spectral comparisons for contractions, norm and trace rank changes, and reciprocity on positive supports. |
| [Finding](#finding) | [C1411 v1](../../claims/Yin_C_A1411_v1.md#decision-reviewed-hyperbolic-amalgam) | Quasiconvexity of infinite cyclic orbits in the indicated graph action for the application of C2156. |
