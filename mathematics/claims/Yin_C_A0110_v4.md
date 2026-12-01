---
author: Yin
---

# Rational principal units and the constant-field centralizer obstruction

## Statement

Use the actual faithful Gardam type-kernel representation \(\rho:H\to D^\times\) of [C108](Yin_C_A0108_v1.md#statement), with center \(K=\mathbb F_2(s)\), coefficient field \(E=\mathbb F_8=\mathbb F_2(\theta)\) and \(\theta^3+\theta+1=0\).
For every \(Z\in D\) satisfying either irreducible cubic over \(\mathbb F_2\),
\[
                         C_D(Z)\cap\rho(H)=\{1\}.
\]
Consequently a pair of distinct nonidentity actual images \(U,V\) satisfying the cubic condition of [C110 v1](Yin_C_A0110_v1.md#statement) is noncommuting, and the two operators \(\operatorname{Ad}U-I\), \(\operatorname{Ad}V-I\) have no common nonzero vector on \(D_0=\ker\operatorname{Trd}\).
The proof retains the localization \(\mathbb F_2[s,(1+s)^{-1}]\) satisfied by every actual word and its inverse.

This conclusion cannot be obtained from rationality, norm one and a torsion-free principal-unit subgroup alone.
With \(t=s^{-1}\), the rational pair
\[
 U_0=\theta\frac{t+\theta}{t+\theta^2},\qquad
 V_0=\theta^5\frac{t+\theta^4}{t+\theta^2}
\]
lies in the original \(D\), generates a group isomorphic to \(\mathbb Z^2\), and consists of norm-one principal units at \(t=0\).
It satisfies the old cubic and common-norm conditions and has identically zero adjoint determinant, but its coupled scalar is
\[
 \lambda=\frac{t^4(t+1)}{(t^3+t+1)^2}\ne0.
\]
The pair is outside the actual group image.
No nonsingularity theorem for the remaining adjoint pencils with zero common kernel, and no solution of A0002, is asserted.

## Argument

### Scope

This investigation serves [A0002](../tasks/Yin_T_A0002_v1.md#contract) and separates the actual Gardam type-kernel image from the ambient examples in [C110 v3](../claims/Yin_C_A0110_v3.md#statement).
Write \(E=\mathbb F_8=\mathbb F_2(\theta)\), \(\theta^3+\theta+1=0\), and use \(D,K=\mathbb F_2(s),X^3=s\) and \(\rho:H\to D^\times\) from [C108](../claims/Yin_C_A0108_v1.md#statement).
Put \(t=s^{-1}\), a central rational variable.

### A rational principal-unit pair in the original division algebra

Inside \(E(t)\subset D\), define
\[
 U=\theta\frac{t+\theta}{t+\theta^2},\qquad
 V=\theta^5\frac{t+\theta^4}{t+\theta^2},\qquad
 A=U-1=\frac{\theta^3t}{t+\theta^2}.
\]
All displayed denominators are nonzero in the rational function field.
Since \(\theta^3=1+\theta\) and \(\theta^4=\theta^2+\theta\), direct expansion gives \(V=1+\theta A\).
Thus \((U-1)^{-1}(V-1)=\theta\).
The field norm to \(\mathbb F_2(t)\) of each \(t+\theta^{2^i}\) is
\[
 F(t)=t^3+t+1.
\]
Every nonzero constant of \(E\) has norm one.
Consequently \(N(U)=N(V)=1\), and
\[
 q=N(A)=\frac{t^3}{F(t)}.
\]
The natural reduced characteristic polynomial is \(x^3+x+1\), and the three common norms equal \(q\) by the earlier factorization in C110 v1.
Both elements commute and fix the trace-zero subspace of \(E(t)\), so their adjoint pencil has determinant zero identically.

Their dual ratio is
\[
 Z^\vee=\theta\frac UV=\theta^4\frac{t+\theta}{t+\theta^4}
       =\theta^4+\frac{\theta^6}{t+\theta^4}.
\]
The field trace is
\[
 \alpha=\frac{\theta^6}{t+\theta^4}
       +\frac{\theta^5}{t+\theta}
       +\frac{\theta^3}{t+\theta^2}
       =\frac{t^2+t}{F(t)}.
\]
For the last equality multiply by \(F(t)\).
The three quadratic numerators have coefficient sums \(1,1,0\) in degrees two, one and zero, using \(\theta^7=1\) and \(\theta^3+\theta+1=0\).
Norm multiplicativity gives \(N(Z^\vee)=N(1+Z^\vee)=1\).
Its reduced characteristic polynomial is therefore \(x^3+\alpha x^2+(\alpha+1)x+1\).
The coupled scalar of [C110 v2](../claims/Yin_C_A0110_v2.md#one-scalar-comparison-of-the-two-cubic-pencils) is
\[
 \lambda=q\alpha=\frac{t^4(t+1)}{(t^3+t+1)^2}\ne0.
\]
At \(t=0\), both \(U,V\) are principal units, with \(A=\theta t+O(t^2)\) and \(\lambda=t^4+O(t^5)\).
Their subgroup is isomorphic to \(\mathbb Z^2\): if \(U^mV^n=1\), the valuation at \(t=\theta\) gives \(m=0\), and that at \(t=\theta^4\) gives \(n=0\).
Thus rationality in the original \(D\), norm one, positive valuation and torsion-freeness of the generated subgroup still do not force dual compatibility.
This pair is not asserted to lie in \(\rho(H)\).
The next sections prove that it cannot do so.

### The localization retained by every actual group word

Set
\[
 R=\mathbb F_2[s,(1+s)^{-1}],\qquad R_E=E[s,(1+s)^{-1}].
\]
For every \(w\in H\), both splitting matrices \(M(\rho(w))\) and \(M(\rho(w)^{-1})\) have entries in \(R_E\).
Indeed, the [word formula](../claims/Yin_C_A0108_v1.md#the-skew-division-ring-and-the-triangular-products) uses ordered factors \(X+c_p\), their inverses, and central powers of \(1+s\).
The splitting matrix of \(X+c_p\) has entries in \(E[s]\) and determinant \(1+s\), as in [C110 v1](../claims/Yin_C_A0110_v1.md#the-splitting-matrices-and-the-norm-at-infinity).
Its inverse is its adjugate divided by \(1+s\), and the normalization is another integral power of the same central element.
The same description applies to the inverse word.

Therefore the reduced characteristic polynomials of \(\rho(w)\) and \(\rho(w)^{-1}\) are monic with coefficients in \(R\).
Their coefficients are in \(R_E\) by the matrix formula and in \(K\) by the splitting construction.
The intersection \(R_E\cap K\) is \(R\), for instance by writing an element over a common denominator \((1+s)^m\) and comparing its coefficients on an \(\mathbb F_2\)-basis of \(E\).
Also \(\operatorname{Nrd}\rho(w)=1\), by the same norm calculation and normalization.
No bound on word length is used.

### Actual words cannot centralize a constant cubic field

Let \(Z\in D\) satisfy either irreducible cubic over \(\mathbb F_2\).
Then
\[
                       C_D(Z)\cap\rho(H)=\{1\}.                 \tag{1}
\]
To prove this, put \(L=K[Z]\), a degree-three field isomorphic over \(K\) to \(E(s)\).
The centralizer \(C_D(Z)\) equals \(L\).
Here is a direct dimension check using the existing splitting matrix, without assuming that \(Z\) lies in the distinguished coefficient subfield.
Over \(E(s)\), the reduced characteristic polynomial of \(Z\) has three distinct roots and its splitting matrix has three distinct eigenvalues.
Its matrix centralizer has dimension three, since it is diagonal in an eigenbasis.
The linear equations defining the centralizer over \(K\) have the same rank after field extension, so \(\dim_K C_D(Z)=3\).
The contained field \(L\) already has that dimension.

Take \(W=\rho(w)\in C_D(Z)\), and identify its image \(v\) in \(L\cong E(s)\).
Both \(v\) and \(v^{-1}\) satisfy monic polynomials with coefficients in \(R\), by the preceding section.
For every irreducible \(p\in E[s]\) other than \(s+1\), those coefficients have nonnegative \(p\)-valuation.
A root of a monic polynomial with such coefficients cannot have negative valuation: its highest power would be the unique term of least valuation, making a zero sum impossible.
Apply this to \(v\) and \(v^{-1}\).
Their \(p\)-valuations are both nonnegative, so the valuation of \(v\) is zero at every such \(p\).
Unique factorization in \(E[s]\) then gives
\[
                           v=\zeta(s+1)^m,
                 \qquad \zeta\in E^\times,\quad m\in\mathbb Z.
\]
The reduced norm of \(W\) is the field norm of \(v\).
For completeness, write \(W\) as a polynomial of degree at most two in \(Z\); on the three eigenvalues of \(Z\), its splitting matrix has the three conjugate values of that polynomial.
Their product is the field norm and also the reduced norm.
Thus
\[
                       1=\operatorname{Nrd}W=(s+1)^{3m}.
\]
It follows that \(m=0\) and \(W^7=1\).
Faithfulness of \(\rho\) and torsion-freeness of \(H\), as retained in C108 and C110 v1, imply \(w=e\), proving (1).
This argument uses the one-prime localization of actual words, not merely rationality in \(D\).

### Excluding the common-centralizer degeneracy for actual word pairs

Let \(u,v\in H\) with \(1,u,v\) pairwise distinct, and set \(U=\rho(u)\), \(V=\rho(v)\).
If \(U,V\) commute, then \(U\) commutes with \(Z=(U-1)^{-1}(V-1)\).
If the old cubic condition held, equation (1) would force \(U=1\), a contradiction.
Hence a commuting actual pair never passes that cubic condition.

Moreover, any actual pair passing the cubic condition has no common nonzero vector in the trace-zero kernels of \(\operatorname{Ad}U-I\) and \(\operatorname{Ad}V-I\).
Indeed let such a vector be \(Q\in D_0\).
A central trace-zero element is zero because \(\operatorname{Trd}(1)=1\), so \(Q\) is noncentral.
Its minimal polynomial over \(K\) has degree three, as in the retained degree-divisibility argument for D.
It is separable: an inseparable irreducible polynomial in characteristic two has even degree.
The same splitting-centralizer dimension argument gives \(C_D(Q)=K[Q]\), a commutative field.
Both \(U\) and \(V\) lie in it and therefore commute, contradicting the preceding paragraph.

This eliminates the persistent common-kernel mechanism of the ambient countermodels on actual Gardam word pairs satisfying the old cubic condition.
It does not prove that the adjoint pencil is nonsingular, that dual compatibility follows, or that a complex zero product exists.
The remaining case is a singular adjoint pencil with no common kernel, while retaining the actual localized word image and the cubic condition.
Its possible polynomial kernel chains, rather than a common centralizing vector, are the next unproved input.

## Assessment history

### Decision candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T18:09 |
| status | open |
| reason | The fixed rational countermodel and actual-word centralizer restriction await independent proof inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The exact rational example and the actual-image restriction. |
| argument | [Argument](#argument) | Norm and trace computations, localization, centralizer and valuation arguments. |

### Decision reviewed-word-localization

| Field | Value |
| --- | --- |
| date | 2026-12-01T18:15 |
| status | proved |
| reason | Independent review verifies the actual-word centralizer restriction and the rational principal-unit countermodel to weaker hypotheses. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The entire actual-image and ambient-model statement at its exact scope. |
| argument | [Argument](#argument) | Rational computations, one-prime localization, centralizers and all valuation steps. |
| review | [Independent whole-argument finding](../audits/reviews/Yin_R_A0255_v1.md#whole-finding) | Exact statement, entire argument and necessary dependency interfaces. |

## Current assessment

[Selected decision](#decision-reviewed-word-localization)
