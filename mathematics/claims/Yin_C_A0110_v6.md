---
author: Yin
---

# Actual and ambient degree-one adjoint chains

## Statement

Use the degree-three cyclic division algebra \(D\) of [C108](Yin_C_A0108_v1.md#statement), with \(L=\mathbb F_8(s)\), center \(K=\mathbb F_2(s)\), \(X^3=s\), and \(Xc=\sigma(c)X\), where \(\sigma\) squares constants and fixes \(s\).
For \(d\in L\) of norm one, put
\[
 e=\sigma(d)^{-1},\quad
 U=(X+1)^{-1}(X+d),\quad V=(X+1)^{-1}(X+e),\quad
 \tau=\frac{s+\operatorname{tr}_{L/K}(d)}{s+1}.
\]
Then \(U,V,U^{-1}V\) have reduced norm one, and
\[
 U+V^{-1}+U^{-1}V=\tau,\qquad
 \operatorname{Trd}(U)=\operatorname{Trd}(V^{-1})
                    =\operatorname{Trd}(U^{-1}V)=\tau.
\]
If \(U,V\) do not commute, these identities give a shortest degree-one kernel chain for their trace-zero adjoint pencil and no common nonzero trace-zero kernel.

Taking \(d=\theta\), \(\theta^3+\theta+1=0\), gives the actual type-kernel words \(u=c^{-1}f,\ v=c^{-1}d\) in the positive-letter notation of C108.
They satisfy the original cubic condition and have a degree-one chain with \(\lambda=0\).
Their seven-valued characters are \(5,4\), so this calibration is already excluded as a finite-annihilator support by [C109](Yin_C_A0109_v1.md#statement).
It does not belong to the remaining common character kernel.

Alternatively take
\[
 F=s^3+s+1,\qquad
 d=\theta\frac{s+\theta}{s+\theta^2},\qquad
 e=\theta^5\frac{s+\theta^4}{s+\theta^2}.
\]
The resulting \(U,V\) are noncommuting rational principal units in the same \(D\), generate a torsion-free group, and have constant evaluation one at \(X=0\).
They satisfy the natural cubic, norm-one and degree-one adjoint-chain conditions, with no common trace-zero kernel, but
\[
 \lambda=\frac{s^4}{(s+1)F^2}\ne0.
\]
Their trace \(\tau=(s+1)^3/F\) violates the one-prime localization of actual words, so they are not actual word images.
This refutes the proposed degree-one compatibility implication under those weaker algebraic hypotheses, not on the actual word image, and does not refute A0002.

## Argument

### A cyclic three-term identity

Use the algebra \(D\) of [C108](../claims/Yin_C_A0108_v1.md#statement), with
\[
 E=\mathbb F_8=\mathbb F_2(\theta),\quad
 \theta^3+\theta+1=0,\quad
 L=E(s),\quad K=\mathbb F_2(s),\quad X^3=s.
\]
Let \(\sigma\) square constants in \(E\) and fix \(s\), so \(Xc=\sigma(c)X\) for \(c\in L\).
Write \(\operatorname{tr}\) and \(N\) for the field trace and norm from \(L\) to \(K\), and \(\operatorname{Trd}\) for the reduced trace on \(D\).

Take any \(d\in L\) with \(N(d)=1\), put \(e=\sigma(d)^{-1}\), and define
\[
 U=(X+1)^{-1}(X+d),\qquad
 V=(X+1)^{-1}(X+e),\qquad
 W=U^{-1}V=(X+d)^{-1}(X+e).
 \tag{1}
\]
For any \(c\in L\), the inverse and norm formulas are
\[
 (X+c)^{-1}
 =\frac{X^2+\sigma^2(c)X+\sigma^2(c)\sigma(c)}{s+N(c)},
 \qquad \operatorname{Nrd}(X+c)=s+N(c).
 \tag{2}
\]
To verify the inverse, multiply its numerator on the left by \(X+c\).
The two coefficients of \(X^2\) cancel because \(\sigma^3(c)=c\), and the two coefficients of \(X\) cancel because \(\sigma(\sigma^2(c)\sigma(c))=c\sigma^2(c)\).
The remaining terms are \(X^3+c\sigma(c)\sigma^2(c)=s+N(c)\).
The norm formula follows from the same splitting determinant used in C110 v1, now with \(c\in L\).
In particular, \(U,V,W\) all have reduced norm one.

There is the exact identity
\[
             U+V^{-1}+W=\tau I,
 \qquad \tau=\frac{s+\operatorname{tr}(d)}{s+1}.
 \tag{3}
\]
Here and below the scalar multiple notation only clarifies its central position.
For an explicit verification write
\[
\begin{split}
 U&=1+(X+1)^{-1}(1+d),\\
 V^{-1}&=1+(X+e)^{-1}(1+e),\\
 W&=1+(X+d)^{-1}(d+e).
\end{split}
\]
All three inverse denominators in (2) are \(s+1\).
The coefficient of \(X^2\) in the numerator of the sum of the three corrections is
\(\sigma^2(1+d)+\sigma^2(1+e)+\sigma^2(d+e)=0\).
Its coefficient of \(X\) is
\[
 \sigma(1+d)+\sigma^2(e)\sigma(1+e)
                  +\sigma^2(d)\sigma(d+e).
\]
Expand it and use
\[
 \sigma^2(e)\sigma(e)=e^{-1}=\sigma(d),\quad
 \sigma^2(e)=d^{-1},\quad
 \sigma^2(d)\sigma(d)=d^{-1},\quad
 \sigma^2(d)\sigma(e)=1.
\]
Every term cancels in characteristic two.
The constant coefficient of that numerator is
\[
 (1+d)+\frac{1+e}{e}+\frac{d+e}{d}
       =1+d+e^{-1}+e/d
       =1+\operatorname{tr}(d),
\]
because \(e/d=\sigma^2(d)\).
Adding the three leading scalar terms gives (3).

Moreover,
\[
          \operatorname{Trd}(U)
          =\operatorname{Trd}(V^{-1})
          =\operatorname{Trd}(W)=\tau.
 \tag{4}
\]
For the first equality with \(\tau\), use the constant coefficient in (2):
\(\operatorname{Trd}(U)=1+\operatorname{tr}(1+d)/(s+1)\).
The reduced trace of a scalar is that scalar, since the degree is three and the characteristic is two.
For the other two traces the correction coefficients are respectively
\((1+e)/e=1+\sigma(d)\) and \((d+e)/d=1+\sigma^2(d)\).
Field trace is unchanged by \(\sigma\), proving (4).

Assume now that \(U,V\) are noncommuting and that \(1,U,V\) are distinct.
Set
\[
 a=V^{-1}+\tau I,\qquad b=U+\tau I.
\]
Equations (3)--(4) show that
\[
 a\in C_D(V)_0,\quad b\in C_D(U)_0,
 \qquad a+b=W+\tau I\in C_D(W)_0.
 \tag{5}
\]
Each of these vectors is nonzero: a scalar \(U,V\) or \(W\) would make \(U,V\) commute.
Writing \(A=\operatorname{Ad}U-I\), \(B=\operatorname{Ad}V-I\), one has \(Ba=Ab=0\) and \((A+B)(a+b)=0\).
Thus \(Aa+Bb=0\), and
\[
                     (tA+B)(a+t b)=0.                 \tag{6}
\]
This is a genuine degree-one chain with nonzero values at zero, infinity and one.
No common nonzero vector in \(\ker A\cap\ker B\) exists: any such vector is a noncentral trace-zero element, whose degree-three separable centralizer is commutative by the argument in [C110 v4](../claims/Yin_C_A0110_v4.md#excluding-the-common-centralizer-degeneracy-for-actual-word-pairs).
It would contain both \(U,V\), a contradiction.
Consequently this chain has the shortest possible degree.

### A genuine actual-word calibration

First take \(d=\theta\) and \(e=\theta^5=\sigma(d)^{-1}\).
Then
\[
      \frac{e+1}{d+1}=\theta,
      \qquad \tau=\frac{s}{s+1}.
\]
Since
\(U-1=(X+1)^{-1}(d+1)\) and
\(V-1=(X+1)^{-1}(e+1)\), the original ratio is \(Z=(U-1)^{-1}(V-1)=\theta\).
The original irreducible cubic condition is satisfied.
These are actual lifts:
\[
                 u=c^{-1}f,\qquad v=c^{-1}d
 \tag{7}
\]
in the positive-letter notation of C108, where the letter parameters for \(c,f,d\) are respectively \(1,\theta,\theta^5\).
The signed exponent sums vanish, so no additional lift normalization occurs.
Their \(\psi\)-values are \(5\) and \(4\), whereas \(\psi(1)=0\).
They are distinct elements of the type kernel and do not lie in the seven-character kernel.

They are noncommuting.
Indeed put \(Y=(X+1)^{-1}(d+1)\), so \(U=1+Y\) and \(V=1+Y\theta\).
Commutation would imply \(Y\theta=\theta Y\), hence \(Y\in L=C_D(\theta)\).
Then \(X+1=(d+1)Y^{-1}\in L\), which contradicts the direct decomposition \(D=L\oplus LX\oplus LX^2\).
Equations (5)--(6) therefore give an actual shortest degree-one chain with no common kernel.

For later comparison, the dual ratio always satisfies, when \((e+1)/(d+1)=\theta\),
\[
 \operatorname{Trd}(Z^\vee)
 =\operatorname{tr}(\theta)
       +\frac{\operatorname{tr}(\theta(d+e)/e)}{s+1}
 =\frac{\operatorname{tr}(\theta d/e)}{s+1}.           \tag{8}
\]
To obtain this formula, use
\[
 Z^\vee=(d+1)^{-1}(X+d)(X+e)^{-1}(e+1),
\]
move the two outside coefficients around the reduced trace, and expand
\((X+d)(X+e)^{-1}=1+(d+e)(X+e)^{-1}\).
Only its constant coefficient contributes to the reduced trace; (2) supplies that coefficient.
Also \(\operatorname{tr}(\theta)=0\).
For the present constants, \(\theta d/e=\theta^4\), whose trace is zero.
Thus the natural and dual cubic traces agree, and \(\lambda=0\) by C110 v2.
This example has no finite annihilator by C109 and establishes no new support exclusion.

### A rational noncommuting countermodel to degree-one compatibility

Now put
\[
 F=s^3+s+1,\qquad
 d=\theta\frac{s+\theta}{s+\theta^2},\qquad
 e=\theta^5\frac{s+\theta^4}{s+\theta^2}
              =\sigma(d)^{-1},\qquad
 C=d+1=\frac{\theta^3s}{s+\theta^2}.
 \tag{9}
\]
These are elements of the same original field \(L=E(s)\), not formal power series adjoined to it.
The three conjugate linear factors have product
\((s+\theta)(s+\theta^2)(s+\theta^4)=F\).
Hence \(N(d)=N(e)=1\), and direct addition gives \(e+1=\theta C\).
Use (1) with these \(d,e\).
Then
\[
 \operatorname{Nrd}(U)=\operatorname{Nrd}(V)=1,
 \quad Z=(U-1)^{-1}(V-1)=\theta,
 \quad q=\operatorname{Nrd}(U-1)=\frac{s^3}{(s+1)F}.
 \tag{10}
\]
The same noncommutation proof as above applies because \(C\ne0\).
Consequently (5)--(6) give a shortest degree-one chain and the common trace-zero kernel is zero.

Here the trace identities in the constant field are
\[
 \operatorname{tr}(C)=\frac{s^2(s+1)}{F},\qquad
 \operatorname{tr}(\theta d/e)=\frac{s(s+1)}{F}.
 \tag{11}
\]
For the first identity expand
\[
 \operatorname{tr}(C)
 =s\left(\frac{\theta^3}{s+\theta^2}
       +\frac{\theta^6}{s+\theta^4}
       +\frac{\theta^5}{s+\theta}\right).
\]
After multiplication by \(F/s\), the coefficients of degrees two, one and zero are respectively \(1,1,0\), using \(\theta^3=\theta+1\) and \(\theta^7=1\).
For the second identity first simplify
\[
 \theta d/e=\theta^4\frac{s+\theta}{s+\theta^4}
             =\theta^4+\frac{\theta^6}{s+\theta^4}.
\]
The constant \(\theta^4\) has trace zero, and the trace of the remaining fraction, with its two conjugates, has numerator \(s^2+s\) over \(F\).
This last coefficient calculation is the same three-fraction expansion as above, with the factor \(s\) omitted and the corresponding conjugate numerators \(\theta^6,\theta^5,\theta^3\).
Thus both identities are exact rational identities.

Equations (4), (8) and (11) now give
\[
 \tau=1+\frac{s^2}{F}=\frac{(s+1)^3}{F},
 \qquad \operatorname{Trd}(Z^\vee)=\frac{s}{F},
 \qquad \operatorname{Trd}(Z)=0.
\]
Both cubics have the same leading coefficient \(q\); therefore their \(x^2y\) coefficient difference gives
\[
                   \lambda=q\frac{s}{F}
                      =\frac{s^4}{(s+1)F^2}\ne0.       \tag{12}
\]
Thus the natural cubic, norm-one conditions, genuine degree-one adjoint chain, and absence of a common kernel do not imply the coupled cubic condition in this division algebra.

These elements also generate a torsion-free principal-unit subgroup.
At infinity put \(T=X^{-1}\); the functions \(d,e\) have finite nonzero limits, and \((X+1)^{-1}\) has positive \(T\)-valuation.
Hence \(U,V\in1+T E[[T;\sigma^{-1}]]\), and this set is a multiplicative group.
If a nonidentity member has first nonzero term of positive degree, raising it to an odd power preserves that first nonzero term in characteristic two.
It cannot have odd finite order.
There is no nontrivial element of two-power order in the division ring either, since \((Q-1)^{2^j}=Q^{2^j}-1\) would make \(Q-1\) nilpotent.
Splitting an arbitrary finite order into its odd and two-primary parts proves the assertion.

At \(X=0\), and hence \(s=0\), both \(d,e\) equal one, so \(U,V\) have constant evaluation one.
For an actual lift, this evaluation is \(\theta^{3\psi(w)}\) by the letter formula in C108.
The countermodel consequently also satisfies that necessary condition for the common character kernel.
This does not make the elements actual word images.

In fact they are excluded by the stronger localization established in [C110 v4](../claims/Yin_C_A0110_v4.md#the-localization-retained-by-every-actual-group-word).
Every actual word and inverse has reduced characteristic coefficients in
\(R=\mathbb F_2[s,(1+s)^{-1}]\).
The cubic \(F=s^3+s+1\) has no root in \(\mathbb F_2\), hence is irreducible there, and is distinct from \(s+1\).
The trace \(\tau=(s+1)^3/F\) has a pole at \(F\), so \(\tau\notin R\).
Thus \(U\) is not an actual word image, and the same trace obstruction for \(V^{-1}\) excludes \(V\) as well.

### Consequence for the next investigation

The actual calibration forbids treating a singular adjoint pencil with no common kernel as automatically free of degree-one chains on the full type kernel.
It does not settle the same question on the residual common character kernel.
The rational countermodel forbids proving degree-one compatibility using only the original division algebra, norm-one equations, natural cubic, principal units, trivial constant evaluation and absence of a common kernel.
Its explicit extra prime shows exactly which known actual-word input it violates.

A further proof of compatibility on actual words must use their one-prime localization or a stricter word constraint, or prove a restriction specifically on the common character kernel that is absent from this model.
Neither a finite scan of word pairs nor the bare shortest-chain bound supplies that step.
The corresponding actual-image implication, all higher-chain cases and the original A0002 Task remain open here.
The finite exploratory arithmetic used to locate these identities is not retained as evidence: all assertions above have explicit algebraic derivations and require no computed enumeration or numerical test.

## Assessment history

### Decision candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T18:51 |
| status | open |
| reason | The explicit actual calibration and noncommuting rational countermodel await independent whole-argument inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The cyclic identity, actual shortest chain and noncommuting rational countermodel, with their different character and localization scopes. |
| argument | [Argument](#argument) | All inverse, trace, norm, chain, torsion and word-exclusion calculations. |

### Decision reviewed-degree-one-models

| Field | Value |
| --- | --- |
| date | 2026-12-01T19:00 |
| status | proved |
| reason | Independent review verifies the exact actual calibration and noncommuting rational countermodel, including the character and localization distinctions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Universal cyclic identity, actual shortest chain and rational countermodel at their distinct stated scopes. |
| argument | [Argument](#argument) | Every inverse, trace, norm, chain, torsion and word-exclusion calculation; no actual common-character-kernel counterexample. |
| review | [Independent whole-argument finding](../audits/reviews/Yin_R_A0260_v1.md#whole-finding) | Entire statement and proof, precise actual-word interfaces and the retained support-exclusion input. |

## Current assessment

[Selected decision](#decision-reviewed-degree-one-models)
