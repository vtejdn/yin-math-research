---
author: Yin
---
# Exact elimination at bounded excess of the first moment

## Finding

At 2026-12-30T15:50 UTC an isolated agent for Yin, with no role in developing the proof, independently checked the entire statement and argument of C2568 v1.
The initial inputs were the indicated mathematical texts, the original contract and the applicable rules.
The reviewer saw no earlier review findings, development discussion or author defense.
The argument establishes (1), simultaneous finiteness, the injectivity implication and both uniform reductions at their stated scopes.

### The omitted logarithm

The unit pivots of C2566 leave \(h\le\lfloor b\rfloor\) and \(\mathrm t Z\le3b\) by (5) and (7) there.
Their logarithmic correction can also be checked by the factorization in C2568 itself.
For a pivot with row \(w\) and Schur complement \(D\), put \(M=1,\ U=w,\ S_0=D\) in (2).
The correction is \(\mathcal P(I+w\mathbf1_{\{0\}}(D)w^*)\), finite and nonnegative.
Removing a zero row and its column costs zero.

In the terminal low span the ray limits pair integrally with the high sites, so square summability gives finite support on the infinite components.
On the constant components only copies meeting a nonzero original pairing can contribute.
The free action on the axes and translation of the finite bases therefore give the asserted group matrices over the original group.
Density gives \(\ker M^*=0\), so \(J^*(x,y)=0\) forces \(x=0\) and \(y\in\ker S_0\).
If there are \(s\) low types, the nullity of \(X_*\) is \(s-v+\mathrm t Q\), with both terms nonnegative.

The two parts \(UQU^*\) and \(U(I-Q)U^*\) recover \(UU^*\), and \(Q S_0^{1/2}=0\) gives the displayed cross term.
Adding the kernel projection gives eigenvalue one there.
On this injective product the ordinary determinant formula of FK52 applies, multiplying the logarithm for the tracial state by the matrix order to recover the summed trace.
Conjugation by \(\operatorname{diag}(I,-I)\) reverses the shear, and twice the logarithm of \(S_0^{1/2}+Q\) is \(\mathcal P(S_0)\), even at minus infinity.
Polar decomposition identifies the positive spectral measures of the two rectangular Gram products.
This proves (2) without dividing by any determinant.

On the row space, \(MM^*\) dominates the Gram of the square unicyclic selection on each infinite component and that of a full independent selection on each finite component.
The former has logarithm zero by C2566, and the latter has determinant \(d\) times the square of a nonzero integral determinant in the simple basis.
These injective lower comparisons and boundedness above make the second term of (2) finite with the claimed lower bound.
In the injective case \(s=v\) and \(Q=0\), so all selections exhaust the columns and each finite list generates its lattice as a basis.

### Coefficients and scale

The projection energy is at most \(H\).
The integral infinite part thus costs at most \(H^2\) in the coefficient sum of its Gram.
The determinants for types \(D,E\) divide twelve, so C2549 (2) applies to \(12W\) and \(Z\) at \(12H\) and \(H\), respectively, with zero trace handled by faithfulness.
For type \(A\), centering the integral lifts gives \(n\bar u^2\le\sum u_j^2/2\), hence total coefficient sum at most \(2H\) and total Gram cost at most \(4H^2\).
The sum of \(U_i^*U_i\) in \(Y\) runs over all type \(A\) components, including those with zero row sum.
Only the rows of \(T\) and their denominators are filtered.
This gives the stated bounds on \(Y,T,m\) and \(S=144S_0\).
Each retained row uses a distinct determinant credit, and the scaling adds exactly \(2\operatorname{rk}(S_0)\log12\le2h\log12\).
All discarded logarithmic corrections are finite for each input, including in the empty cases.

### Uniformity

After dropping zero rows and absorbing unit denominators, the realization in C2567 couples each connected added block to an original position.
Thus \(c\le h\) and \(b\le\mathrm t R-h\le\|Y\|_{\ell^1}+\|T\|_{\ell^1}^2\) using the original parameters, since absorption leaves \(R\) unchanged.
Dropping credits only lowers \(F\).

Conversely the empty denominator list already tests every injective integral Gram.
Failure of integral rank anywhere in the torsion-free class would violate complex strong Atiyah and C1114 would then give an injective positive integral matrix in that class with divergent logarithm, contradicting the empty-list bound.
This step uses the class-wide quantifier.
Clearing denominators preserves the ranks of all principal compressions.
Each new column adds at most one to the closed image dimension, hence adds zero or one, and zero implies the same closed image by faithfulness.
The selected compression is consequently injective with the full positive spectral mass.
Its upper spectral counts are bounded by those of \(S\) by projection and the strict form inequality above each threshold.
Equal positive masses allow integration of the logarithm truncated below, then passage to the limit.
Restricting columns preserves the denominator credits and cannot increase the parameter bounds.
At rank zero only the credits remain.
The same compression argument on an arbitrary \(B^*B\), with cost at most \(\|B\|_{\ell^1}^2\) and logarithm \(2\mathcal P(B)\), verifies the passage to the original uniform question.

All parameter bounds are explicit and a bounded excess bounds the four integer parameters regardless of the initial order.
Under the original uniform estimate the terms \(\ell(Y_j)\) and \(\ell(Y)\) in C2567 (3) are bounded by the positive logarithmic bound \(h\log M\) plus the original loss at \((h,M)\).
The two inequalities there therefore give exactly the additional upper bound on \(L_p-A\) for any one fixed \(p>0\) and nonempty lists.
For \(Y\ge0\), C2567 (2) suffices on the injective tests.
The comparison leaves the general additional bound and the original Task unresolved.

### Source scope

The direct inputs below supply the stated interfaces, including bounded multiplicativity at zero determinant.
I found no missing source for the steps used in C2568.
I used the recorded FK52 adaptation and the specified project results at their indicated scopes, without a new primary-source audit or a recursive review of their other dependencies.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2568 statement](../../claims/Yin_C_A2568_v1.md#statement) | All quantifiers, estimates, finiteness, injectivity and uniform comparisons. |
| [Finding](#finding) | [C2568 argument](../../claims/Yin_C_A2568_v1.md#argument) | Entire proof including the singular case and both conversions. |
| [Finding](#finding) | [C2566 statement](../../claims/Yin_C_A2566_v1.md#statement) | Type components, trace convention and excess. |
| [Finding](#finding) | [C2566 elimination](../../claims/Yin_C_A2566_v1.md#components-and-elimination) | Pivots, logarithmic corrections and (5). |
| [Finding](#finding) | [C2566 infinite components](../../claims/Yin_C_A2566_v1.md#infinite-components-of-squared-length-two) | Free axes, pairing limits, density and unicyclic determinant. |
| [Finding](#finding) | [C2566 constant components](../../claims/Yin_C_A2566_v1.md#constant-components-of-squared-length-two) | Simple bases, diagrams and determinants. |
| [Finding](#finding) | [C2566 high types](../../claims/Yin_C_A2566_v1.md#restoring-the-pivots-and-controlling-the-rank) | Inequality (7). |
| [Finding](#finding) | [C2549](../../claims/Yin_C_A2549_v1.md#statement) | Constant in (1) and application of (2) to positive integral matrices. |
| [Finding](#finding) | [C2567 tests](../../claims/Yin_C_A2567_v1.md#statement) | Parameters, positivity, injectivity and denominator conventions. |
| [Finding](#finding) | [C2567 realization](../../claims/Yin_C_A2567_v1.md#what-the-finite-blocks-cost) | Integral lifts, root costs, coupling and trace. |
| [Finding](#finding) | [C2567 comparison](../../claims/Yin_C_A2567_v1.md#exact-comparison-in-bounded-order) | Inequality (2) for positive semidefinite integral part. |
| [Finding](#finding) | [C2567 scales](../../claims/Yin_C_A2567_v1.md#a-bound-with-every-denominator-scale-retained) | Both bounds in (3) and their uniform error terms. |
| [Finding](#finding) | [C2567 implications](../../claims/Yin_C_A2567_v1.md#implications-for-the-two-questions) | Equivalence with the original uniform bound plus the residual estimate. |
| [Finding](#finding) | [C1114](../../claims/Yin_C_A1114_v1.md#statement) | Conditional torsion-free injective divergence and its contrapositive. |
| [Finding](#finding) | [FK52 U001](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded products in a finite tracial algebra including zero determinant. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Original torsion-free uniform question and normalization for comparison only. |
