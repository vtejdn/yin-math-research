---
author: Yin
---

# Independent review of the singular triangular construction in C2650

## Finding

At 2026-12-31T01:50 UTC an isolated agent outside proof development checked the whole statement and argument of C2650 v1 against the contract of A0006 v2 and the fixed inputs below.
The reviewer received the mathematical texts without prior findings, development discussion or author defenses.
The construction, both comparisons and the torsion-free example are valid at the stated scope.

For a signed term \(\epsilon g\) the contribution to \(PQ-P(I+G)Q\) is \(\epsilon g\) in the required position.
The initial \(B=PQ\) has entrywise absolute sum at most \(a\).
Taking \(t=-\operatorname{sgn}(b)\lfloor |b|/2\rfloor\) leaves \(b+2t\) in \(\{0,\pm1\}\), and the added identity labels contribute exactly \(2t\) to the subtracted matrix there.
The two diagonal count matrices each have trace \(s_0\) before padding, so \(L\le s_0\le 3a/2\) and each side needs \(nL-s_0\) additional occurrences.
Using a zero opposite vector preserves the factorization and yields \(s=2nL-s_0\), hence \(k\le 2n+9na\).
For \(a=0\) the construction gives the zero matrix of size \(2n\) and both omitted logarithms vanish.

The three strictly ordered block levels give \(N^3=0\).
With independent variables the diagonal product has one coefficient of modulus one at each binary exponent, even if all group labels coincide.
The circle logarithm is integrable by its local logarithmic singularity.
Factoring \(1-x^2=(1-x)(1+x)\) and using invariance of Haar probability under squaring and negation gives mean zero.
This singular specialization lies outside the injectivity hypothesis of C2648.

Deleting the zero columns and rows removes only zero singular mass under the summed trace.
The stated permutations give \(X\), and the displayed inverse of \(K\) works on both sides.
Swapping the block columns of \(K\) produces a shear, so \(K\) and both elimination factors have full logarithm zero by C513.
All are boundedly invertible.
The pivot term is \(P(I+G)Q\), with the indicated order of multiplication, so the Schur complement is \(Z\) and the rank is \(2s+\operatorname{rk} Z\).

Write \(X=U(Z\oplus K)V\) for the displayed factorization.
For the selfadjoint dilation with upper right block \(Z\oplus K\), the congruence in C2640 (4) uses \(W=U^*\oplus V\).
On the row and column kernels its inverse retains the original vectors and appends respectively \((-P^*u,-G^*P^*u)\) and \((-Qv,-GQv)\).
Unitarity of \(G\) and the two balanced counts make the compression of \(W^{-*}W^{-1}\) equal to \(1+2L\) times the kernel projection.
Polar decomposition gives each kernel trace \(\nu\) and identifies the two positive singular laws in each dilation.
Thus the trace correction \(2\nu\log(1+2L)\) is halved for \(X\), including when \(\mathcal P(Z)=-\infty\), and vanishes for injective \(Z\).

The correction is finite and at most \(n\log(1+3a)\).
Together with the order bound this gives the stated forward estimate.
Conversely there are at most \(2k\) diagonal terms and \(k(k-1)/2\) strict upper terms before collection.
Finite maxima preserve explicit bounds in both directions, with the group or class unchanged.
Individual finiteness transfers since the correction is finite.
Fix one \(H_p\) of C755 and a finite generating set in C2542.
Its invertible pencils have \(\mathcal P(A_m)\le -cm n_m\) with \(n_m\asymp m^{399}\).
Their images have the same logarithms, order at least \(2n_m\) and scalar logarithmic measure zero.
This disproves a bound by that measure alone and leaves individual divergence and bounded-complexity failure undecided.

The cited project inputs match their uses.
The review took those results at the indicated interfaces without auditing their further dependencies or external sources.
It supplies no completion finding for A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2650 statement](../../claims/Yin_C_A2650_v1.md#statement) | All groups and inputs, exact identities, bounds, equivalences and example. |
| [Finding](#finding) | [C2650 argument](../../claims/Yin_C_A2650_v1.md#argument) | Entire proof including the kernel correction and both comparisons. |
| [Finding](#finding) | [C2640 metric correction](../../claims/Yin_C_A2640_v1.md#metric-correction-for-adjacency) | Congruence formula (4), trace convention and extended values. |
| [Finding](#finding) | [C513 shear identity](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Full logarithm of bounded block shears. |
| [Finding](#finding) | [C2542 pencils](../../claims/Yin_C_A2542_v1.md#statement) | Invertibility and unbounded losses in (1) on one group. |
| [Finding](#finding) | [C755 groups](../../claims/Yin_C_A0755_v1.md#statement) | Finite generation and torsion-freeness of the same \(H_p\). |
| [Finding](#finding) | [C2648 comparison](../../claims/Yin_C_A2648_v1.md#statement) | Injectivity restriction and independent variables for context. |
| [Finding](#finding) | [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Normalization and quantifiers of the two lower-bound tests. |
