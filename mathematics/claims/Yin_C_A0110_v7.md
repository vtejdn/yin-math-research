---
author: Yin
---

# Localized ratio families and the missing degree-one normal form

## Statement

Use the actual type-kernel lift \(\rho\), cyclic algebra \(D\), fixed splitting basis, fields \(K=\mathbb F_2(s)\), \(L=\mathbb F_8(s)\), and \(X^3=s\) from [C108](Yin_C_A0108_v1.md#statement).
For
\[
 U(d)=(X+1)^{-1}(X+d),\qquad d\in L,\qquad N_{L/K}(d)=1,
 \tag{1}
\]
membership of its splitting matrix in \(M_3(\mathbb F_8[s,(s+1)^{-1}])\) forces \(d\in\mathbb F_8^\times\).
Consequently this entire ratio family's intersection with the actual type-kernel image is exactly
\[
 \{\rho(c^{-1}p):p\text{ is one of the seven positive letters}\}.
\]
Only the identity in this intersection has zero seven-valued character.
Thus this family has no nonidentity actual member in the remaining common character kernel.

This fixed family is not a general normal form for actual degree-one pairs under simultaneous conjugation and renormalization of the three support points.
The actual words \(u_4=c^{-4}fagf,\ v_4=c^{-4}debd\) have images
\[
 U_4=(X^4+1)^{-1}(X^4+\theta),\qquad
 V_4=(X^4+1)^{-1}(X^4+\theta^5).
\]
They satisfy the natural cubic condition, are noncommuting, have a shortest degree-one adjoint chain with no common trace-zero kernel, and have common edge norm \(1/(s^4+1)\).
Every nonidentity localized member of the fixed family has edge norm \(1/(s+1)\).
That norm is invariant under the stated operations, so no such normalization is possible.
Their seven-character values remain \(5,4\); this obstruction is outside the residual common character kernel.

There is also an explicit division-algebra conjugation taking the actual localized image \((X+1)^{-1}(X+\theta)\) outside the fixed localized matrix order.
This refutes preservation of localization by arbitrary conjugation, not existence of a suitable order-preserving normalization for a particular pair.
A normalization of general residual chains and the higher-chain cases remain open.

## Argument

### Recovering the parameter in the actual splitting basis

Retain the notation of [C108](../claims/Yin_C_A0108_v1.md#statement):
\[
 E=\mathbb F_2(\theta),\quad \theta^3+\theta+1=0,
 \quad K=\mathbb F_2(s),\quad L=E(s),\quad
 X^3=s,\quad X a=\sigma(a)X.
\]
Here \(\sigma\) squares the constants of \(E\) and fixes \(s\).
The splitting representation \(M\) is left multiplication on the right \(L\)-basis \(1,X,X^2\), as in [C110 v1](../claims/Yin_C_A0110_v1.md#the-splitting-matrices-and-the-norm-at-infinity).
In this precise basis,
\[
 M(X)=\begin{pmatrix}0&0&s\\1&0&0\\0&1&0\end{pmatrix},
 \qquad M(d)=\operatorname{diag}(d,\sigma^2(d),\sigma(d))
                   \quad(d\in L).
 \tag{2}
\]
The diagonal formula extends from constants to rational functions because \(s\) is central and fixed by \(\sigma\).

Put \(R_E=E[s,(s+1)^{-1}]\).
For every actual \(U=\rho(u)\) with \(u\) in the type kernel, [C110 v4](../claims/Yin_C_A0110_v4.md#the-localization-retained-by-every-actual-group-word) gives \(M(U)\in M_3(R_E)\).
This follows from the actual signed-word formula: every positive factor has polynomial splitting entries and determinant \(s+1\), its inverse is its adjugate divided by \(s+1\), and the lift uses only additional central powers of \(s+1\).
In particular, this assertion concerns the displayed fixed basis, not an arbitrary conjugate basis.

If (1) is such an actual image, then
\[
 d=(X+1)U-X,
 \qquad
 M(d)=(M(X)+I)M(U)-M(X)\in M_3(R_E).
 \tag{3}
\]
The first diagonal entry in (2) is exactly \(d\), so \(d\in R_E\).
No assertion that \(d\) belongs to the group image is involved.
The same conclusion in fact holds for any \(U(d)\) whose splitting entries belong to \(R_E\), regardless of whether it is an actual word.

### Norm one leaves only constants

Since \(N_{L/K}(d)=1\),
\[
                     d^{-1}=\sigma(d)\sigma^2(d)\in R_E.
\]
The ring \(R_E\) is stable under \(\sigma\), so \(d\) is a unit of that ring.
Factor its numerator and denominator in \(E[s]\).
A polynomial factor other than \(s+1\) cannot occur with positive or negative valuation in a unit of \(R_E\).
Consequently
\[
                         d=\zeta(s+1)^m,
              \qquad \zeta\in E^\times,\quad m\in\mathbb Z.
\]
Its field norm is
\[
             1=N(d)=N(\zeta)(s+1)^{3m}=(s+1)^{3m},
\]
because every nonzero element of \(\mathbb F_8\) has norm one to \(\mathbb F_2\).
The transcendence of \(s\) gives \(m=0\), and hence \(d=\zeta\in E^\times\).
Only the matrix-entry localization and the parameter norm have been used.

The positive-letter parameters \(c_p=\theta^{3\psi(p)}\) run through all seven elements of \(E^\times\), and \(c_c=1\).
For every such \(\zeta=c_p\), the actual lift of \(c^{-1}p\) is exactly
\((X+1)^{-1}(X+\zeta)\).
Its signed exponent sum is zero, so the central normalization is trivial.
This proves the asserted exact intersection with the type-kernel image, including its converse.

To impose the common character kernel, use constant evaluation in the skew power-series ring at \(X=0\), not substitution of a zero matrix for \(M(X)\) at \(s=0\).
Each positive factor \(X+c_p\) has nonzero constant coefficient, its inverse is defined in that power-series ring, and the lift's central normalization has constant coefficient one.
Thus every actual lift has constant coefficient
\[
                        \theta^{3\psi(u)}.
\]
For (1) with \(d=\zeta\), the same constant coefficient is \(\zeta\).
If \(\psi(u)=0\), then \(\zeta=1\) and \(U=1\).
Faithfulness identifies \(u\) with the identity.
In particular, the noncommuting pair family in C110 v6 has no actual realization with both nonidentity support points in the remaining common character kernel.

### A fixed-family normalization fails even on actual degree-one pairs

The preceding conclusion cannot yet be applied to an arbitrary degree-one pair.
Here is an actual-word obstruction to one proposed normalization.
Set
\[
 U_4=(X^4+1)^{-1}(X^4+\theta),\qquad
 V_4=(X^4+1)^{-1}(X^4+\theta^5).
 \tag{4}
\]
The element \(Y=X^4\) satisfies \(Ya=\sigma(a)Y\) and \(Y^3=s^4\).
Substitution of \(Y\) for \(X\) in the explicit identities of C110 v6 therefore gives
\[
 (U_4-1)^{-1}(V_4-1)=\theta,
 \qquad U_4+V_4^{-1}+U_4^{-1}V_4=\frac{s^4}{s^4+1},
 \tag{5}
\]
with the three corresponding reduced traces equal to that scalar.
This substitution is justified directly by the same inverse multiplication formula with central parameter \(s^4\); it is not assumed to be a \(K\)-linear change of basis.
The norm formulas are
\[
 \operatorname{Nrd}(U_4)=\operatorname{Nrd}(V_4)=1,
 \qquad q_4=\operatorname{Nrd}(U_4-1)=\frac1{s^4+1}.
 \tag{6}
\]
They are noncommuting by the same argument as the original calibration: if \((X^4+1)^{-1}(\theta+1)\) commuted with \(\theta\), it would lie in \(L\), forcing \(X^4=sX\in L\), which is false.
Equation (5) gives a genuine shortest degree-one chain and no common nonzero trace-zero kernel.

These are actual words, not just elements whose coefficients pass localization.
For each \(z\in E^\times\) the skew polynomial factorization is
\[
       X^4+z=(X+z)(X+z^4)(X+z^2)(X+z).             \tag{7}
\]
Indeed the first two factors multiply to \(X^2+z^5\), since \((z^4)^2=z\).
Multiplying by the third gives \(X^3+zX^2+z^5X+1\).
Multiplying by the last cancels the three intermediate coefficients and gives \(X^4+z\).
For \(z=1\) the denominator in (4) is \((X+1)^4\).
Using the parameter table in C108 gives the actual words
\[
       u_4=c^{-4}fagf,
       \qquad v_4=c^{-4}debd.                       \tag{8}
\]
Both signed exponent sums vanish.
Their seven-valued characters are respectively \(5\) and \(4\), as for the original calibration.
They lie in the type kernel but remain outside the selected residual common character kernel.

For any nonidentity localized member of the fixed family (1), the previous classification gives \(d=\zeta\in E^\times\setminus\{1\}\), and hence
\[
                  \operatorname{Nrd}(U(d)-1)
                    =\frac{N(\zeta-1)}{s+1}
                    =\frac1{s+1}.                  \tag{9}
\]
Reduced norm is invariant under every simultaneous conjugation by an element of \(D^\times\), even without a localization assumption on that conjugator.
The common edge norm \(q\) is also invariant under permuting the three support points and renormalizing one of them to the identity.
Indeed the three unoriented edge norms are equal by the original cubic condition, and
\(\operatorname{Nrd}(a^{-1}(b-a))=\operatorname{Nrd}(b-a)\) for these norm-one images; inversion and reversing an edge give the same value.
The inequality
\[
                         \frac1{s^4+1}\ne\frac1{s+1}
\]
therefore prevents bringing (4) into the fixed localized family by these operations.
This is a counterexample to that general normalization, not to the proven exclusion of (1) on the common character kernel.
Allowing a new skew generator such as \(Y=X^4\) would enlarge the proposed normal form and requires its own existence argument on a general chain.

### Why unrestricted conjugation cannot silently preserve localization

There is a second, separate limitation on a possible division-algebra normalization.
Put \(b=s+1\), \(Q=X+b\), and \(g=s+b^3=s^3+s^2+1\).
The element \(Q\) is invertible in \(D\), and an explicit multiplication gives
\[
 Q\theta Q^{-1}
 =\frac{\theta^2s+\theta b^3
          +(\theta^2+\theta)b^2X
          +(\theta^2+\theta)bX^2}{g}.               \tag{10}
\]
The cubic \(g\) has no root in \(\mathbb F_2\), and is distinct from \(s+1\).
In the fixed splitting matrix of (2), its \((3,1)\) entry is \(\theta b/g\), obtained from the \(X^2\) coefficient in (10).
It is not in \(R_E\).
Thus conjugation by an invertible element of \(D\) can take even the integral constant \(\theta\) outside the localized matrix order.

This also happens to an actual member of the degree-one calibration.
The element \(Q\) commutes with \(X+1\), since its coefficients are central.
For \(U_0=(X+1)^{-1}(X+\theta)\), if \(QU_0Q^{-1}\) had splitting entries in \(R_E\), the identity
\[
 Q\theta Q^{-1}=(X+1)QU_0Q^{-1}-X
\]
would contradict (10).
Consequently an abstract conjugation that normalizes a cubic field or its generators cannot be used while retaining the actual-word coefficient localization without a separate justification.
This example shows failure of arbitrary conjugation to preserve that order; it does not prove that no suitable order-preserving conjugator exists for a particular actual pair.

### The first remaining gap

For any actual \(U\), the expression \((X+1)U-X\) has localized splitting entries.
The first missing property in applying the ratio-family proof is that this expression lies in the distinguished commutative field \(L\).
A degree-one chain provides a relation among the three trace-zero centralizer planes, or among the six vectors in [C110 v5](../claims/Yin_C_A0110_v5.md#statement); it has not supplied that membership assertion or an admissible replacement for it.
The actual example (4) rules out obtaining the fixed family by the conjugation and support operations just tested.
The order example (10) prevents assuming that an unrestricted division-algebra change of basis preserves the needed localization.

A useful next bridge would therefore have to construct a suitable integral ratio presentation, possibly with an explicitly controlled different skew generator, from a general chain in the residual common character kernel.
It must preserve the actual pair or prove the required transfer of the cubic, character and localization conditions.
No such bridge is established here, and the present argument does not assert that every other normalization is impossible.
All higher-chain cases and the original A0002 Task remain open.

## Assessment history

### Decision candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T19:06 |
| status | open |
| reason | The exact localized ratio-family classification and the two normalization obstructions await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact seven-element intersection, common-character exclusion and the stated actual and ambient normalization limits. |
| argument | [Argument](#argument) | Fixed-basis parameter recovery, localized units, all explicit word factorizations, the edge-norm invariant and conjugation counterexample. |

### Decision reviewed-localized-ratio-family

| Field | Value |
| --- | --- |
| date | 2026-12-01T19:16 |
| status | proved |
| reason | Independent review verifies the exact localized family, its actual character exclusion and the stated normalization obstructions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Seven actual ratios and their residual-character exclusion, plus the precise actual norm and order-preservation counterexamples. |
| argument | [Argument](#argument) | Complete fixed-basis, unit, factorization, invariant and conjugation argument; no general residual normal form. |
| review | [Independent whole-argument finding](../audits/reviews/Yin_R_A0263_v1.md#whole-finding) | Entire statement and proof, including the localized target restriction and the exact older interfaces. |

## Current assessment

[Selected decision](#decision-reviewed-localized-ratio-family)
