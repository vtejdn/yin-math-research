---
author: Yin
---
# Localized ratio families and normalization obstructions: independent proof review

## Whole finding

At 2026-12-01T19:11 UTC, an agent outside the substantive development of C_A0110_v7 independently reviewed its complete [statement](../../claims/Yin_C_A0110_v7.md#statement) and [argument](../../claims/Yin_C_A0110_v7.md#argument) for Yin.
The reviewer read the fixed candidate and necessary dependencies without D1 or the development messages for this proof.
Earlier independent inspections of the preceding versions were already in context, but the reviewer did not develop these new classifications or examples.
The findings were formed without reading the candidate's assessment.
The final statement was reread after the missing equation label (1) was supplied; the mathematical content was unchanged.

The full argument establishes the exact localized ratio-family classification and both stated normalization limitations.
No blocking mathematical error was found.
The edge-norm obstruction concerns a target in the fixed localized ratio family, as specified in the argument; it does not exclude arbitrary nonlocalized parameter presentations or a change to an explicitly different skew generator.
Neither counterexample resolves normalization on the residual common character kernel.

### Recovering the parameter in the fixed basis

The fixed splitting representation is left multiplication on the right \(L\)-basis \(1,X,X^2\).
Its diagonal formula for \(d\in L\) is \(M(d)=\operatorname{diag}(d,\sigma^2(d),\sigma(d))\), since the coefficient relation extends to rational functions and \(s\) is central.
Thus the first diagonal entry is the actual parameter \(d\), rather than a conjugate or an entry in an unspecified basis.
If \(M(U(d))\) has entries in \(R_E\), multiplication on the left by \(M(X)+I\) and subtraction of \(M(X)\) keep every entry in \(R_E\).
The ordered identity \((X+1)U(d)-X=d\) then forces \(d\in R_E\).
This step does not assert that \(d\) itself is a group image.

The ring \(R_E\) is stable under \(\sigma\).
The norm-one equation gives \(d^{-1}=\sigma(d)\sigma^2(d)\in R_E\), so \(d\) is a unit of that same ring.
Unique factorization in \(E[s]\) forces all its finite-prime valuations except the one at \(s+1\) to vanish, giving \(d=\zeta(s+1)^m\).
Its norm is \((s+1)^{3m}\), since \(N(\zeta)=1\).
The transcendence of \(s\) forces \(m=0\).
This proves the classification from matrix localization and the parameter norm alone, without using an unjustified application of the actual-word centralizer theorem to \(d\).

### The exact seven-element intersection

The letter parameters in [C_A0108](../../claims/Yin_C_A0108_v1.md#statement) exhaust \(E^\times\), and the parameter of \(c\) is one.
For every constant \(\zeta=c_p\), the displayed ratio is exactly the faithful lift of \(c^{-1}p\): its signed exponent sum is zero, so no additional central factor remains.
The converse classification therefore gives equality with the seven-element set, not just inclusion.
Distinct parameters give distinct ratios by the same recovery identity; the identity corresponds to \(p=c\).

Constant evaluation is taken in the skew power-series ring at \(X=0\), where every \(X+c_p\) is a unit and the central normalization has constant coefficient one.
It is not the substitution of a zero matrix for the nilpotent matrix \(M(X)\) at \(s=0\).
Multiplication and inversion of the constant coefficients give \(\theta^{3\psi(u)}\) for an actual lift.
For a constant-parameter ratio the same coefficient is \(\zeta\).
Thus an actual member of this family with zero seven-character must have \(\zeta=1\), and faithfulness identifies its word with the identity.
The conclusion concerns this fixed family; it supplies no normal-form assertion for other pairs.

### Substitution of X to the fourth power and the actual words

Set \(Y=X^4=sX\).
It satisfies \(Ya=\sigma(a)Y\), \(Y^3=s^4\), and \(L\oplus LY\oplus LY^2=D\), since \(s\ne0\).
The ordered inverse calculation of [v6](../../claims/Yin_C_A0110_v6.md#a-cyclic-three-term-identity) therefore applies directly with central parameter \(s^4\).
This does not require a \(K\)-linear algebra map that sends \(s\) to \(s^4\).
Equivalently, the splitting matrix of \(Y\) is \(sM(X)\); its determinant with a nonzero constant added is \(s^4+1\), and its two nonconstant cyclic diagonals have zero trace.
Thus the norms and three reduced traces in equations (5)--(6) have exactly the stated values.
In particular
\[
 q_4=N(\theta+1)/(s^4+1)=\frac1{s^4+1}.
\]
The natural ratio is still \(\theta\), so the three edge norms are equal.

If \((Y+1)^{-1}(\theta+1)\) commuted with \(\theta\), it would lie in its centralizer \(L\), and rearranging would force \(Y\in L\).
But \(Y=sX\notin L\).
Hence the pair is noncommuting, and the directly verified v6 trace identities give its degree-one chain.
The separable cubic centralizer argument excludes a common nonzero trace-zero kernel, so this chain is shortest.

The skew factorization was checked in the exact displayed order.
The first two factors give \(X^2+z^5\), since \(\sigma(z^4)=z\).
Multiplication on the right by \(X+z^2\) gives \(X^3+zX^2+z^5X+1\), since \(\sigma^2(z^2)=z\) and \(z^7=1\).
Multiplying on the right by \(X+z\) cancels the three intermediate coefficients and leaves \(X^4+z\).
For \(z=1\), this also verifies the denominator \((X+1)^4\).

The parameter order for \(z=\theta\) is \(\theta,\theta^4,\theta^2,\theta\), giving the letters \(f,a,g,f\).
For \(z=\theta^5\) it is \(\theta^5,\theta^6,\theta^3,\theta^5\), giving \(d,e,b,d\).
Thus the actual words are exactly \(c^{-4}fagf\) and \(c^{-4}debd\), with zero signed exponent and zero type.
Their seven-character sums are \(5+6+3+5=5\) and \(4+2+1+4=4\) modulo seven.
They are distinct nonidentity actual words and remain outside the residual common character kernel.
No inference from passing localization alone is used to establish their realization.

### What the edge norm does and does not obstruct

For each nonidentity localized ratio, the classification gives \(d=\zeta\ne1\) in \(E^\times\), so \(N(\zeta-1)=1\) and its edge norm is \(1/(s+1)\).
For the three original norm-one points \(a,b\in\{1,U,V\}\), an edge normalized at \(a\) has norm
\[
 \operatorname{Nrd}(a^{-1}b-I)
 =\operatorname{Nrd}(a^{-1}(b-a))
 =\operatorname{Nrd}(b-a).
\]
These three unoriented values are all \(q\) under the original cubic condition.
Permuting the support points and choosing a different one as the identity therefore leaves that common value unchanged.
Reversing an edge or inverting the points introduces only norm-one factors and a sign, with the sign trivial in characteristic two.
Simultaneous conjugation by any element of \(D^\times\) also preserves the reduced norm of every difference.
No change of the central parameter is among these operations.

Since \(1/(s^4+1)\ne1/(s+1)\) in \(K\), the actual pair cannot be brought into the fixed localized ratio family by the operations being tested.
The conclusion retains the localized target condition: the classification used to fix the target edge norm has that hypothesis.
It does not prove that no formal ratio presentation with nonlocalized parameters exists, nor rule out a controlled different generator such as \(Y\).
This agrees with the argument's stated restriction and open normalization problem.

### The ordered conjugation and its fixed matrix entry

For \(b=s+1\) central, the inverse of \(Q=X+b\) has numerator \(X^2+bX+b^2\) and denominator \(g=s+b^3\ne0\).
Multiplying \((X+b)\theta=\theta^2X+b\theta\) by that numerator on the right gives exactly
\[
 Q\theta Q^{-1}
 =\frac{\theta^2s+\theta b^3
   +(\theta^2+\theta)b^2X+(\theta^2+\theta)bX^2}{g}.
\]
The order of the coefficient factors is retained throughout this calculation.
Here \(g=s^3+s^2+1\) has no root in \(\mathbb F_2\), is irreducible there, and is coprime to \(b\).

In the prescribed right basis, only the \(X^2\) component contributes to the \((3,1)\) entry.
For a left coefficient \(h\), that entry of \(M(hX^2)\) is \(\sigma(h)\), not \(h\).
Since \(\sigma(\theta^2+\theta)=\theta\), the entry is exactly \(\theta b/g\).
It is not in \(R_E\): the denominator is coprime to the numerator and has factors other than \(s+1\) even after extending constants to \(E\).
This verifies the claimed failure in the fixed matrix order, with the relevant Frobenius twist included.

The element \(Q\) commutes with \(X+1\) and with \(X\), because its coefficients are central.
For the actual image \(U_0=(X+1)^{-1}(X+\theta)\), the displayed recovery identity for \(Q\theta Q^{-1}\) is therefore valid in that exact order.
If \(QU_0Q^{-1}\) had localized splitting entries, multiplication by the localized matrix of \(X+1\) and subtraction of \(M(X)\) would make \(Q\theta Q^{-1}\) localized, contradicting the checked entry.
Thus arbitrary division-algebra conjugation need not preserve localization even for an actual starting image.
The example does not exclude the existence of a suitable order-preserving conjugator for a different specified purpose.

### Scope and reused inputs

All statements and all sections of the argument were checked, including the final distinction between recovery of a localized matrix and proof that its underlying element lies in the distinguished field \(L\).
The degree-one centralizer-plane description in v5 does not supply that missing membership assertion.
The actual norm obstruction lies outside the residual common character kernel, and the conjugation example concerns failure of arbitrary order preservation rather than realization of a residual pair.
Neither example settles a general integral normalization, the higher-chain cases or A0002.

The underlying faithful model, actual-word localization and v6 cyclic identities are reused at their previously inspected fixed scope; the present review directly checks each new application and calculation.
The independent [v6 finding](Yin_R_A0260_v1.md#whole-finding) retains the relevant model and chain interfaces, and the [v4 finding](Yin_R_A0255_v1.md#whole-finding) retains the actual localization input.
No earlier rewriting computation is reported as rerun, and no numerical enumeration or uninspected external theorem supplies a new step here.
This is an algebraic proof review, not formal verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole finding](#whole-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole finding](#whole-finding) | [Target statement](../../claims/Yin_C_A0110_v7.md#statement) | Exact fixed-family classification, seven actual elements, common-character boundary, actual norm obstruction and arbitrary-conjugation limitation. |
| [Whole finding](#whole-finding) | [Target argument](../../claims/Yin_C_A0110_v7.md#argument) | Complete argument, equations (1)--(10), ordered factorizations and conjugation, the fixed matrix entry, invariance and stated normalization boundaries. |
| [Whole finding](#whole-finding) | [Model and letter parameters](../../claims/Yin_C_A0108_v1.md#statement) | The faithful type-kernel lift, constant subfield, letter table, type and character maps, and signed-exponent normalization. |
| [Whole finding](#whole-finding) | [Fixed splitting basis](../../claims/Yin_C_A0110_v1.md#the-splitting-matrices-and-the-norm-at-infinity) | The actual right basis, diagonal coefficient order, norm and trace convention, and positive-letter determinant. |
| [Whole finding](#whole-finding) | [Common edge norm](../../claims/Yin_C_A0110_v1.md#the-constant-eigenvalue) | The consequence of the natural irreducible cubic giving equal reduced norms on the three support edges. |
| [Whole finding](#whole-finding) | [Actual-word localization](../../claims/Yin_C_A0110_v4.md#the-localization-retained-by-every-actual-group-word) | Entry localization in the unchanged fixed splitting basis, for every signed actual word. |
| [Whole finding](#whole-finding) | [Earlier independent localization finding](Yin_R_A0255_v1.md#whole-finding) | Reused actual-word localization and faithful-model foundations at their unchanged inspected scope. |
| [Whole finding](#whole-finding) | [Cyclic identity and chain](../../claims/Yin_C_A0110_v6.md#a-cyclic-three-term-identity) | Ordered inverse formula, universal three-term and trace identities, and noncommuting degree-one chain, reapplied with Y=X to the fourth power. |
| [Whole finding](#whole-finding) | [Actual calibration](../../claims/Yin_C_A0110_v6.md#a-genuine-actual-word-calibration) | The original actual image U0, constant-field centralizer and noncommutation interface, without importing a common-character realization. |
| [Whole finding](#whole-finding) | [Earlier independent cyclic finding](Yin_R_A0260_v1.md#whole-finding) | Reused exact algebra and degree-three common-kernel argument; the new substitution and examples are checked in this finding. |
| [Whole finding](#whole-finding) | [Degree-one plane description](../../claims/Yin_C_A0110_v5.md#statement) | Only the relation among centralizer planes used to identify what the open normalization argument has not established. |
