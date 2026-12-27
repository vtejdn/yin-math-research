---
author: Yin
---

# Squares of nilpotents with short path components

## Finding

At 2026-12-27T22:12 UTC I independently reviewed for Yin the complete [C2150 v1 proposal](../../claims/Yin_C_A2150_v1.md#decision-initial) dated 2026-12-27T22:09 UTC.
I found the statement and argument correct, including the divergent case of (4) and the separate group quantifiers in the consequences.
I had no part in development or repair.
I received the fixed proposal and scope in a separate context and formed my findings from the mathematics, the three contracts and the necessary inputs before consulting the selected decisions and reviews of those inputs.
I saw no development dialogue, author defense or earlier verdict on this proposal.

### Construction and size

Let \(g\le s+k\) count the gates after making zeros explicit and \(a\le 2g+k\) the uses, counting terminals and both occurrences in a difference.
With the original value at the root, a full binary tree for \(l\) uses needs \(2l-2\) new copy gates.
Thus at most \(2a\) extra gates and as many extra uses suffice.
A second slot has the negative of the first value by its own equation.
For a mismatched sign the equation \(w+x=0\) consumes the assigned slot exactly once and the intended sum consumes \(w\) exactly once.
This applies also to a terminal that would otherwise read the negative of its designated output.
There are at most \(3a\) second slots and \(3a\) sign corrections, so \(m\le k+g+8a\).
Each sum uses at least one slot, hence \(h\le 2m\) and \(2m+h\le 104(k+s)\).
No nonzero input value is needed to represent zero.

In \(U\) the identity rows attach to disjoint sets of one or two columns used in sums, with an identity alone for each unused slot.
Right multiplication at a column by the inverse of its sum label and left multiplication at its identity row by the label give (2), even for noncommuting labels.
In \(V\) the defining sum and first slot form a pair, extended by the second slot when present.
An input has no defining sum, giving either a pair or a zero column.
Each terminal gives a singleton.
These lists are disjoint, and the middle row and column vertices of \(N\) are distinct.
Each component therefore has at most four edges.

Order auxiliaries before inputs and defining equations before terminals.
Writing the resulting product as \(\left(\begin{smallmatrix}H&B\\ C&D\end{smallmatrix}\right)\), substitution gives \(D-CH^{-1}B=T\).
In fact the whole matrix factors as
\[
 \begin{pmatrix}I&0\\CH^{-1}&I\end{pmatrix}
 \begin{pmatrix}H&0\\0&T\end{pmatrix}
 \begin{pmatrix}I&H^{-1}B\\0&I\end{pmatrix}.
\]
The unit lower triangular \(H\) is a product of elementary shears.
The bound \(\|VU\|\le 3\) from (2) gives \(\|H^{-1}\|\le\sum_{j=0}^{m-1}5^j\) by the nilpotent series whenever there are auxiliaries.
This controls both changes and their inverses, independently of labels.
For complex coefficients choose \(c>0\) making each \(cz\) of modulus at most two.
The phases at angles \(\arg z\pm\arccos(c|z|/2)\) sum to \(cz\) for \(z\ne0\).
The same elimination recovers \(cT\), which changes a finite logarithm by \(\operatorname{rk}(T)\log c\) and preserves divergence.

### Singular values and kernel projections

The nontrivial two-column Gram block has eigenvalues \(1,3\), and the one-column blocks give \(1,2\).
Consequently \(U^*U,VV^*\) are invertible with spectra in \([1,3]\).
The inverse and inverse square root on the positive spectrum of \(N^*N\), extended by zero, are polynomials there.
This gives \(N^\dagger\) and \(W\) over the complex group ring.
The two polar blocks are \((VV^*)^{-1/2}V\) and \(U(U^*U)^{-1/2}\), proving the second product in (3) and cube zero.
The inactive columns contribute an identity to each kernel projection and no positive singular mass.
The stabilization contributes \(m-k\) to rank and zero to the logarithm.

Let \(p\) be the kernel projection on affiliated columns, and write \(E\) for the module of all such columns.
For an invertible rational change \(F\), the projection onto \(FpE\) is \(Fp(pF^*Fp+I-p)^{-1}pF^*\).
The middle matrix is a unit on the two complementary summands by injectivity of \(F\) and finiteness.
An invertible rational matrix has rational inverse by scalar elimination on its Gram matrix, whose leading blocks are injective because the corresponding columns are injective.
This argument works in the affiliated algebra for any discrete group.
Applying it also to \(F^{-1}\) proves both directions, including after adjoining or removing identity blocks.

For \(0\le A\le B\), the projection \(\mathbf1_{[0,t]}(A)\) is injective on the range of \(\mathbf1_{[0,t]}(B)\), since a nonzero vector in its kernel would have strictly larger \(A\)-form than \(t\) times its squared norm.
Thus traces of the low projections are ordered.
Apply this to \(X^*F^*FX\) between \(\|F^{-1}\|^{-2}X^*X\) and \(\|F\|^2 X^*X\) for bounded invertible \(F\), and use adjoints for right factors.
The equal zero masses can be removed before comparing quantiles.
The logarithmic error per positive quantile is bounded by \(\log\max(1,\|F\|,\|F^{-1}\|)\), so integration preserves divergence and gives the asserted finite error.

For injective \(T\) the active square blocks are injective.
Their ordinary determinant logarithms then coincide with the omitted-zero values, even at \(-\infty\).
Multiplicativity and conjugacy of each shear to its inverse give zero cost for all elementary changes.
The inverse square roots subtract \(\mathcal P(V)\) and \(\mathcal P(U)\) by the summed trace convention, each in \([0,m\log\sqrt3]\).
This proves (4) without applying ordinary multiplicativity to a square with inactive columns.

### Consequences and source coverage

Padding to a square adds only zero rows or free kernel coordinates.
Nullity is width minus rank, giving the fixed-group test in [A0001](../../tasks/Yin_T_A0001_v1.md#contract).
For [A0003](../../tasks/Yin_T_A0003_v3.md#contract), C131 identifies the unrestricted witnesses for the same affiliated input with regular closure membership.
When the closures agree, the new column component \(u=(I-P)v\) gives the projection \(u(u^*u)^\dagger u^*\) orthogonal to \(P\), also for \(u=0\).
Induction for the adjoint and complementation give rational kernel projections.
Conversely a Schur realization of a scalar in \(D_G\) has an affiliated unit pivot, so the two-way projection argument recovers the scalar kernel projection from a group-ring matrix.
C131 then gives equality of the closures.
The reduction to positive labels for rank uses denominator clearing and C96 on finite direct powers, which preserve torsion-freeness.
C2090 (1) identifies the two universal assertions and allows a change of group.

For [A0006](../../tasks/Yin_T_A0006_v2.md#contract), \(s\le 2r+k\) suffices at absolute coefficient sum \(r\).
Conversely at size \(d=2m+h\) the two steps give at most four paths per row, so \(\|N^2\|_{\ell^1}\le4d\).
The two polar corrections cost at most \(m\log 3\) together even for a singular active block by quantile comparison.
These bounds transfer size estimates in both directions without changing groups or requiring integrality of \(W^2\).
The individual assertion uses only simultaneous finiteness.
C1108 supplies the injective divergent example, conditionally also with torsion-freeness.
For its finite examples \(d=O(nP^{1-10^{-9}})\) and both losses are at least \(cnP\).
The proposed three-coordinate summands add zero cost, preserve this bound on \(d\) and ensure \(d\to\infty\).
Since \(n\) is polynomially bounded, \(P^{10^{-9}}/(\log d)^b\to\infty\) for each fixed \(b>0\).
This gives no fixed-size divergence on torsion-free groups.

I checked the cited decisions and the applicable independent findings [R424](Yin_R_A0424_v1.md#fixed-word-matrix-finding), [R456](Yin_R_A0456_v1.md#finding), [R1952](Yin_R_A1952_v1.md#finding), [R132](Yin_R_A0132_v1.md#whole-finding), [R2057](Yin_R_A2057_v1.md#finding) and [R1065](Yin_R_A1065_v1.md#finding).
C131 v1 selects the [self-review R165](Yin_R_A0165_v1.md#group-algebra-criterion).
I checked its equalizer, denominator and relative inverse steps, also covered at the deletion interface by R2057.
I used the recorded [JZ19 tensor results](../literature/JZ19/Yin_U001.md#epic-rank-linearization) and [HS07 multiplicativity](../literature/HS07/Yin_U001.md#affiliated-logarithms) at their stated scopes.
I found no missing substantive source input.
I did not re-audit the original external proofs or the entire earlier chains behind the accepted results.
This finding assesses C2150 v1 alone and makes no Task completion decision.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial proposal](../../claims/Yin_C_A2150_v1.md#decision-initial) | Fixed proposal dated 2026-12-27T22:09 UTC and its declared inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2150_v1.md#statement) | All hypotheses, (1)–(4), complex variant, fixed and universal tests and examples with their qualifications. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2150_v1.md#argument) | Whole proof, including sign corrections, (5), both sparse maps, elimination, spectral comparison, projections, determinant and consequences. |
| [Finding](#finding) | [C482](../../claims/Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Signed translates, arbitrary use counts, zero gates and repeated terminal selections. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Ordinary determinant multiplication for bounded square factors, summed traces and shear cost. |
| [Finding](#finding) | [C1985](../../claims/Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Schur realization, Gram inversion and two-way rationality under invertible changes. |
| [Finding](#finding) | [C131 v1](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Unrestricted equation with both fractions, regular closure and scalar kernel criterion. |
| [Finding](#finding) | [C96](../../claims/Yin_C_A0096_v1.md#decision-alternating-coefficients) | Part 2 for universal coefficient transfer over finite direct powers. |
| [Finding](#finding) | [C2090](../../claims/Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Equivalence (1) between universal strong Atiyah and complete deletion. |
| [Finding](#finding) | [C1108](../../claims/Yin_C_A1108_v1.md#decision-reviewed-divergence) | Injectivity, finite growth in (1), unrestricted divergence and its conditional torsion-free variant. |
| [Finding](#finding) | [C1483](../../claims/Yin_C_A1483_v1.md#statement) | Comparison with cubic covers only. The singular-value estimate is justified directly. |
| [Finding](#finding) | [C2038](../../claims/Yin_C_A2038_v1.md#the-stable-image) | Context for the nilpotent restriction only. No stable-image assertion is assumed. |
