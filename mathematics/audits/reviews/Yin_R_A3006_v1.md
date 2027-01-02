---
author: Yin
---
# The coefficient criterion for logarithmic integrability in C3012 v1

## Finding

At 2027-01-02T03:21 UTC an isolated Codex reviewer for Yin, outside proof development, checked the entire statement and argument of C3012 v1 against the A0006 v2 contract and the fixed inputs below.
The reviewer received the claim with its introductory description and the specified mathematical inputs, without prior assessments, reviews, development discussions or drafts.
The proof establishes (1)–(3) and both uniform transfers.
It gives no general bound on the series and leaves the lower-bound questions of A0006 v2 open.

### The matrix and its kernel

The first generator of C2964 has infinite order, so its powers with nonzero integer exponents have trace zero and its law is Haar.
In an exact field representation the right side of C2964 (2) is zero in that characteristic, forcing both generators to act trivially.
This kills precisely the dependence of the displayed matrix on \(B\).
In the regular representation, the law of \(|B(1-v)|\) comes from the product of the summed singular law of \(B\) and a probability law.
The second factor has no zero atom, and C2426 at the circle point \(1\) gives an absolutely integrable logarithm of mean zero.
On the positive part of the product this adds zero even when the first integral is \(-\infty\).

On the circle \(|p(e^{it})|^2=1+4\sin^2 t\).
The triangular multiplier and its inverse consequently have norms bounded by \(1+2\sqrt5\) and \(2+\sqrt5\), respectively.
For \(A=\operatorname{diag}(B(1-v),I_k)\), the two Grams \(X^*X,A^*A\) have a common kernel and compare by \(7^{\pm2}\) as in C2951 on the adjoint side.
On the common complement one may add \(\epsilon I\) to each Gram, preserving the comparison, then apply the operator logarithm and let \(\epsilon\downarrow0\) under a common upper bound.
Dividing the trace logarithms by two costs at most \(h\log 7\), including simultaneous divergence, and the extra identity block adds no nullity.
The coefficient budget is at most \(2b+3h=b'\).
Even at \(B=0\) the matrix \(X\) is nonzero and \(J\) is nontrivial, as required for the power formulas.

### The powers and the partial augmentation

Row permutation leaves \(H\) unchanged, and the partial sums defining \(C_j\) increase up to \(H^2+H\le mI\).
C2923 places each whole pair \((C_{j-1},\beta_j)\) in its own copy.
In C2932 (5) each positive site length is \(1+\ell_j\), because the series there has one leading delay.
Removing the left shift gives \(q\) distinct sites.
For each fixed tuple of lengths, the extra column in C2935 contributes \(m^{n-q-\sum\ell_j}\) exactly once at power \(n+1\).
This yields both expansions in (5), including \(n=q\).

The first factor compresses \(D(mI-D^2)^{l-1}\) at the original row \(i\) by \(XH=DX\).
In each other copy the augmentation sends both trinomials on the paired rows to \(-1\) and \(1-v\) to zero.
The augmented \(H\) on the last block is \(2I_k\), and each earlier row adds one coordinate projection to the square \(4I_k\), at most twice per coordinate.
Thus the nonconstant scalar series at \(1/m\) sums to \(1/d\) for the corresponding \(4\le d\le6\).
Positivity follows coefficient by coefficient after this algebraic substitution, without extending augmentation to the regular completion.

### The two comparisons

With \(N=q(q-1)\) the normalization cancels \(m^N\).
Choosing \(0\le\ell_j\le q-1\) independently from the first factors fits the budget.
Summing the finite geometric series gives \(f_q\), zero on the kernel and at least \(Z_q/2\) by \((1-y)^{q-1}\le(1+(q-1)y)^{-1}\) and \(q-1\ge q/2\).
For the upper bound the exponential weight costs \(e^{N/q}=e^{q-1}\) and evaluates the norm-convergent series at \(e^{-1/q}/m\).
The first denominator increases from \(m/q+D^2\) to \(m(e^{1/q}-1)I+D^2\), and the other factors cost at most \((5/4)^{(h-1)q}\).
All tensor comparisons use positive factors on distinct sites.

For \(0\le U\le V\), the trace of \(V^2-U^2\) equals that of \((V-U)(V+U)\) and is nonnegative by cyclicity.
The regular trace square norm counts the collected coefficients exactly and factors over the sites.
For the columns of \(Z_q^{1/2}\), trace Cauchy–Schwarz on \(u_i u_i^*,u_j u_j^*\) gives the claimed factor \(h\) between the full and diagonal sums of squares.
Writing \(T_q=\mathrm t Z_q^2\) and \(K=2e^2(5/4)^{2(h-1)}\), the resulting bounds are
\[
 h+\frac{T_q}{4h}\ \le\ \sum_i F_{i,q}^{2/q}\ \le\ K(h+T_q).
\]

For \(a=x^2/m>0\) in the spectral range, the first crossing \(j\ge1\) gives \(1\le 2^ja\le2\).
The crossing term gives at least \(2j/(9m)\), while the two geometric sums cost at most \(4j/m\) and \((j+2)/m\).
Since \((1+\log(1/a))/(1+\log 2)\le j\le(1+\log(1/a))/\log 2\), nonnegative summation gives explicit constants.
For the integral \(I\) in (2) one may take
\[
 c(h+I)\le\mathcal S(B)\le C(h+I),\qquad
 c=\frac{1}{18hm(1+\log 2)},\qquad C=K\max\{2,7/(m\log 2)\}.
\]
The spectral term vanishes at zero and the constant \(h\) in the single-scale estimate contributes \(2h\).
The nonzero law of \(XX^*\) is the pushforward of the positive singular law by squaring, which gives \(I=(h-\dim_{\mathrm t}\ker X)(1+\log m)-4\mathcal P_J(X)\).
Consequently \(\mathcal S(B)\le M\) implies \(\mathcal P_G(B)\ge-M/(4c)-h\log 7\), and \(\mathcal P_G(B)\ge-F\) gives \(\mathcal S(B)\le C[h(2+\log m)+4(F+h\log 7)]\).
These bounds use the entire sum and require no uniform tail estimate.

The groups stay fixed for fixed \(G,k\), and evaluations only decrease a formal coefficient budget.
For the identically zero template use \(b=1\) to respect the positive budget convention.
Direct products retain torsion-freeness, and a finite-order wreath element projects trivially to the shift group and then has trivial components.

### Source scope

The fixed mathematical inputs below supply all cited non-elementary steps at the indicated scope.
The coefficient argument uses the exact power identities alone, with no moment limit or median approximation.
I found no missing source input in the new argument.
This review checks applicability of the upstream results and does not independently certify their full proofs, their underlying literature, the proposal history or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3012 v1 statement](../../claims/Yin_C_A3012_v1.md#statement) | All hypotheses and conclusions, including zero input, field representations and uniformity. |
| [Finding](#finding) | [C3012 v1 argument](../../claims/Yin_C_A3012_v1.md#argument) | Entire proof of (1)–(3), both quantitative transfers and the group restrictions. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Summed trace, zero omission and the individual and uniform questions addressed by the criterion. |
| [Finding](#finding) | [C2964 v1](../../claims/Yin_C_A2964_v1.md#a-single-presentation) | Fixed torsion-free group, infinite-order generator and (2) at zero relator error. |
| [Finding](#finding) | [C2426 v1](../../claims/Yin_C_A2426_v1.md#logarithms-on-the-translates) | Integrable circle logarithm at the unit root. |
| [Finding](#finding) | [C2951 v1](../../claims/Yin_C_A2951_v1.md#preserving-the-size-dependence-by-a-shear) | Gram comparison on a common complementary support. |
| [Finding](#finding) | [C2923 v1](../../claims/Yin_C_A2923_v1.md#two-choices-of-sites) | Dimensions, whole-copy placement and the independent matrix. |
| [Finding](#finding) | [C2932 v1](../../claims/Yin_C_A2932_v1.md#positive-coefficients-at-a-fixed-shift-degree) | Single-site delay, positive coefficients and tensor expansion (5). |
| [Finding](#finding) | [C2935 v1 coefficient](../../claims/Yin_C_A2935_v1.md#a-single-positive-coefficient) | Extra coordinate, shift convention and power index. |
| [Finding](#finding) | [C2935 v1 expansion](../../claims/Yin_C_A2935_v1.md#independent-sites-and-a-change-of-weights) | Extra-column sum (5) with exact length weights. |
