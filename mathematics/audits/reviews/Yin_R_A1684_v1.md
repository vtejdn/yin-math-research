---
author: Yin
---

# Superlinear loss as the coefficient growth rate tends to one

## Finding

At 2026-12-24T17:17 UTC I independently checked the full [C1724 proposal](../../claims/Yin_C_A1724_v1.md#decision-initial) dated 2026-12-24T17:16 UTC.
I worked in an isolated agent context outside proof development, with the fixed proposal, the mathematical inputs at their invoked scopes and the applicable rules.
I received no development discussion, author defense or prior verdict on the proposal.
The statement and proof pass conditional on [C1723](../../claims/Yin_C_A1723_v1.md#decision-initial).
I checked its application and the two loop routes in its construction, leaving the independent validation of C1723 itself separate.

The finitely presented choice in [C1620 (2)](../../claims/Yin_C_A1620_v1.md#size-depth-and-inverse-norm) fixes the torsion-free input group and marking before the parameters are chosen.
Its pencils satisfy the uniform bound \(D=3\) in C1723, with input lengths at most one, and have a common inverse for all weights at each size.
The [marked overgroup](../../claims/Yin_C_A1719_v1.md#statement) used there has heights \((-1,1)\) on \(g,h\), giving \((-3,2)\) on \(gh^{-1}g,g^{-1}h\).
These generate since \(ab=g\) and \(ab^2=h\).
The group and pair thus stay fixed, with the stated epimorphism and finite presentation.
The connected graph and nilpotence follow from C1723, and each partial permutation is a contraction, giving the operator bound three.

The two identity loops at a sign vertex use distinct outgoing leaves even though their original labels agree.
Their last common vertex on the outgoing tree has a departure vertex after expansion where the shared initial \(b\) has already been traversed.
The two next letters are then different.
Rotating to this departure vertex gives closed walks \(U,V\) of lengths \(O(R)\), since the trees have bounded sizes and each replaced edge has length \(O(R)\).
The blocks \(UV,VU\) have common length \(p\le C_0R\) and different first letters.
The \(2^j\) concatenations of \(j\) blocks give distinct words even after reversing to multiplication order.
Each product is nonzero because its walk contributes a positive entry, and the count allows different words to give the same matrix.
Together with C1723 (1) this gives
\[
  \frac{\log 2}{C_0R}\le 2^{1/(C_0R)}-1
      \le \beta_N-1\le 2^{1/R}-1\le \frac1R ,
\]
where the last inequality uses convexity on \([0,1]\).
The choice of \(R\) and C1723 (3) give \(N\asymp s^{1/(1-\delta)}\), so \(R\asymp N^\delta\) along unbounded sizes.

Bounded invertibility permits exact logarithmic transfer with the summed trace.
Multiplying the input exponents \(1+\gamma,\theta,1+\gamma-\theta\) by \(1-\delta\) gives \(1+\eta,\sigma,1+\eta-\sigma\), respectively.
Here \(\eta>0\) and \(0<1+\eta-\sigma<1\).
Decreasing the common positive constant enlarges the spectral interval and weakens each required lower bound on mass or loss.
Positive mass there forces the claimed inverse norm lower bound, also valid for each weighted coefficient sum by the triangle inequality for regular operators.
For the upper bound C1723 (4) uses the input weight \(A\lambda\), available on the same sequence by C1620 (2).
Both \(\log(1+sR)\) and \(R\) are \(O(s^\theta)\) because \(\delta/(1-\delta)<\gamma<\theta\).
This yields the asserted upper estimate with a constant allowed to depend on \(\lambda\).

The cited project inputs cover the deductions at these scopes.
The opening comparison with [C1713](../../claims/Yin_C_A1713_v1.md#statement) concerns products of the normalized coefficients \(A_0^{-1}A_i\) for nonsingular constant term \(A_0\).
It would be clearer to specify this normalization there.
Here \(A_0=I_N\), so the comparison uses precisely \(P_N,Q_N\) and imposes no extra hypothesis on the construction.
This finding concerns growing sizes and gives no conclusion on fixed-template finiteness.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1724_v1.md#statement) | Fixed group and pair, sparsity, connectivity, rate, loss, spectral mass and all weighted inverse bounds. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1724_v1.md#argument) | Entire deduction including the two closed walks, common length, parameter choice and constant dependence. |
| [Finding](#finding) | [C1620](../../claims/Yin_C_A1620_v1.md#decision-reviewed-weighted-inverses) | Accepted finitely presented case of (2), its sparse marking, trace and weight conventions. |
| [Finding](#finding) | [C1723](../../claims/Yin_C_A1723_v1.md#decision-initial) | Conditional use of the marked group, graph construction, growth, exact transfer, size and weighted estimate. |
| [Finding](#finding) | [C1719](../../claims/Yin_C_A1719_v1.md#statement) | Heights and fixed finitely presented overgroup used through C1723. |
| [Finding](#finding) | [C1713](../../claims/Yin_C_A1713_v1.md#statement) | Normalization and threshold in the introductory comparison only. |
