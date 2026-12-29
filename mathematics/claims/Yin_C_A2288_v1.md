---
author: Yin
---

# An unguarded return test with a sharp fourth-root bound

On 29 December 2026 UTC a delegated strategy researcher for Yin found the periodic elimination, a logarithmic bound for a commuting return and an example with a kernel.
I give the inverse estimate with either commutation, its sharpness and the determinant comparison below for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route).
We remove the first row in [C1396 (3)](Yin_C_A1396_v1.md#a-marker-from-positive-contractions) and replace the endpoint atoms by the two differences of Haar unitaries used in [C2249](Yin_C_A2249_v1.md#decision-reviewed-one-guard).

## Statement

Use a finite von Neumann algebra with a faithful normal tracial state, summed over matrix diagonals.
For a square matrix \(T\) use the full logarithm \(\ell(T)=\mathrm t\log|T|\), including zero, and \(b_T(t)=\mathrm t\mathbf1_{[0,t]}(|T|)\).
Take four Haar unitaries \(g,h,V,C\) with arbitrary dependence.
Set
\[
 X=1-g,\quad Y=1-h,\quad A=X^*X+Y^*Y,\quad F=XA^{-1}X^* .
\]
Use the affiliated inverse.
Let \(M\) send \((\xi,y,q_1,q_2)\) to the four outputs
\[
 \begin{split}
 r_1&=(1-V)y+X(q_2-q_1),\qquad &r_2&=Xq_2-CXq_1,\\
 e_1&=Aq_1-X^*\xi, &e_2&=Aq_2-X^*Vy .
 \end{split}                                                         \tag{1}
\]
Thus with zero call residuals \(e_j\) the first two outputs are \(y-(1-F)Vy-F\xi\) and \(FVy-CF\xi\).
There is no guard on \(\xi\).

If **either** \(CF=FC\) **or** \(VF=FV\), then with an absolute constant \(K\)
\[
                 \ell(M)\ge-\log2,\qquad
                  b_M(t)\le Kt^{1/4}\quad(0<t\le1).                 \tag{2}
\]
The two shifts need not commute.
The exponent in (2) is best possible even for four commuting Haar unitaries.
This sharpness assertion allows distinct shifts with no power relation prescribed.

For \(C=V^l\) with \(l\ge1\) an integer and **no** commutation with \(F\), one has
\[
 \ell(M)=\ell\left(X^*\left(\sum_{j=1}^{l-1}V^{-j}\right)X-Y^*Y\right) . \tag{3}
\]
This includes \(-\infty\), and (2) applies with constants independent of \(l\) if just \(V^l\) commutes with \(F\).
Even for \(l=2\) there is a tracial example without this commutation for which \(M\) has a kernel of positive trace.
The example uses only Haar marginals.
Whether (3) can diverge for infinite-order **group elements** in a torsion-free group with the regular trace remains open here.
The size and total absolute coefficient sum of (1) stay bounded even as \(l\) varies.

## Argument

### Elimination and real parts

We use the [logarithmic ring of affiliated operators](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms), with multiplication of determinants including zero.
The facts about \(X,Y,A,F\) used here are also given in [C2243](Yin_C_A2243_v1.md#factoring-the-determinant).
In particular \(\ell(X)=\ell(Y)=0,\ \ell(A)=d\in[0,\log4]\), and \(\ell(F)=\ell(1-F)=-d\).
Write
\[
 D=F^{-1}-1=X^{-*}Y^*Y X^{-1},\qquad
 U=(1-C^*)^{-1},\quad B=(1-V^*)^{-1},\qquad L=F^{-1}U-B ,
\]
where \(X^{-*}=(X^*)^{-1}\).
We have \(\ell(D)=\ell(U)=\ell(B)=0\), and these operators and their inverses belong to the ring.
Indeed the two shifts have the circle law.
Both \(U\) and \(B\) have real part \(1/2\).

Eliminate \(q_1,q_2\) in (1), adding \(2d\) from the pivots.
Subtract \(C\) times the first remaining row from the second.
The triangular diagonal blocks are \(-F\) and
\[
 J=(1-C)FV-C(1-V),\qquad
       JV^*=C(1-C^*)F L(1-V^*) .                                    \tag{4}
\]
For the factorization expand the right side, using \(B(1-V^*)=1\).
The block eliminations use triangular shears of logarithm zero as in [C2214 (5)](Yin_C_A2214_v1.md#cancellation-in-the-integral-equations).
Consequently \(\ell(M)=d+\ell(J)=\ell(L)\).
For \(C=V^l\), direct expansion also gives
\[
 JV^*=(1-V)V^{l-1}
       \left(\sum_{j=1}^{l-1}V^{-j}-D\right)F .
\]
Conjugating the middle difference by \(X^*,X\) now gives (3).

If \(C\) commutes with \(F\), then \(\operatorname{Re}L=D/2\).
Consequently
\[
                 L^{-1}=D^{-1/2} Z D^{-1/2},\qquad \|Z\|\le2 ,         \tag{5}
\]
and \(\ell(L)\ge\ell(D)-\log2\).
Indeed \(D^{-1/2}L D^{-1/2}\) has real part \(1/2\), so it is \(1/2\) plus \(i\) times a selfadjoint affiliated operator and its inverse is bounded by two.
These identities use the algebra of affiliated operators with sums and products closed.
If \(V\) commutes with \(F\), then \(\operatorname{Re}(FL)=(1-F)/2\).
The same argument gives
\[
             L^{-1}=(1-F)^{-1/2} Z (1-F)^{-1/2} F,\qquad \|Z\|\le2 ,   \tag{6}
\]
with \(\ell(L)\ge\ell(1-F)-\ell(F)-\log2\).
This proves the logarithmic assertion.

### Recovering all variables

Say that an operator has exponent at most \(a\ge0\) if the trace above \(K s^{-a}\) for its absolute value is at most \(K s\) for \(0<s<1\), with an absolute constant that may increase from line to line.
We use the [subspace estimates of C2243 (6)](Yin_C_A2243_v1.md#inverting-with-a-power-estimate).
Fixed sums and matrices take the maximum bound, products add the bounds, and adjoints have the same bound.
Each of \(X^{-1},Y^{-1},U,B\) has exponent at most one by the circle law.
The same is true of \(D^{1/2},D^{-1/2}\) by the polar decomposition of \(YX^{-1}\).
Also
\[
           X^{-1}D^{-1/2},\qquad (1-F)^{-1/2},\qquad
                  X^{-1} F(1-F)^{-1/2}                               \tag{7}
\]
have exponent at most one.
The first is \(Y^{-1}\) times a unitary, the second is \((1+D^{-1})^{1/2}\) and the third is the first times \(F^{1/2}\).

Set \(z=Vy,\ w=Xq_2,\ a=(1-C^*)w\).
The second row gives \(Xq_1=C^*(w-r_2)\).
The first row and the last row respectively give
\[
 z=B(a+C^*r_2-r_1),\qquad z=F^{-1}w-X^{-*}e_2 .
\]
Thus as maps of the four outputs,
\[
       a=L^{-1}m,\quad m=B(C^*r_2-r_1)+X^{-*}e_2,\qquad
       w=Ua,\qquad
       \xi=F^{-1}C^*(w-r_2)-X^{-*}e_1 .                               \tag{8}
\]
In either (5) or (6), \(m\) has exponent at most one, \(a\) at most three, and \(w,z,y\) at most four.

If \(C\) commutes with \(F\), commute \(U\) past the first \(D^{-1/2}\) in \(w\) from (5).
Then \(q_2=X^{-1}w\) still has exponent at most four by (7).
We have
\[
           \xi=C^*(z+X^{-*}e_2-F^{-1}r_2)-X^{-*}e_1 ,
\]
again of exponent at most four since \(F^{-1}=1+D\) has exponent at most two.

If \(V\) commutes with \(F\), use instead
\[
 \begin{split}
 q_2&=X^{-1}F B(a+C^*r_2-r_1)+X^{-1}F X^{-*} e_2,\\
 \xi&=z+X^{-*}e_2-F^{-1}a-F^{-1}C^*r_2-X^{-*}e_1 .
 \end{split}
\]
For \(q_2\), commute \(B\) past the first \((1-F)^{-1/2}\) in (6) and use (7).
For \(\xi\), observe from functional calculus that
\[
       F^{-1}(1-F)^{-1/2}=(1+D)^{3/2}D^{-1/2}
                                \le 3(D+D^{-1/2})
\]
has exponent at most two.
Thus \(F^{-1}a\) and both displayed variables have exponent at most four.
In either case \(q_1=q_2-X^{-1}(a+C^*r_2)\) has the same bound.
These formulas solve the square system, so the bound for \(M^{-1}\) yields (2) by taking reciprocals, with a fixed factor of slack at the threshold.

### Sharpness and the need for a hypothesis

Take a short interval \(0<\theta<\delta\) with mass \(d\theta/(4\pi)\).
On this commutative summand put
\[
 V=h=e^{i\theta},\quad g=-e^{i\theta},\quad
 C=e^{i\psi},\qquad \tan(\psi/2)=(1+\tan^2(\theta/2))\tan(\theta/2)
\]
with \(\psi\) small and positive.
All four marginal measures here are dominated by Haar measure, since \(\psi'(0)=1\) and we can take \(\psi'\ge1/2\).
On the complementary probability space of the remaining mass take the four residual laws, each divided by that mass, in independent coordinates.
This completes the construction of four commuting Haar unitaries.

On the first summand \(D=\tan^2(\theta/2)\).
The choice of \(\psi\) cancels the imaginary part of \(L\) since
\((1-e^{-i\theta})^{-1}=(1-i\cot(\theta/2))/2\).
Thus \(L=D/2\), and (4) gives \(|J|\le K\theta^4\).
Take \(y=1\), solve the first row for \(\xi\) after eliminating the calls, and impose \(e_1=e_2=0\).
Here \(F\) is nonzero and the only remaining output is \(J\).
The input norm is at least one, so integration gives \(b_M(t)\ge c t^{1/4}\) for small positive \(t\), with \(c>0\).

For the kernel example use the interval \(\pi/6<\theta<\pi/4\) with mass \(d\theta/(2\pi)\) and the normalized trace on two by two matrices.
Put
\[
 \begin{split}
 v&=e^{i\theta},\quad V=\operatorname{diag}(v,v^{-1}),\quad C=V^2,\quad
 a=\tan(\theta/2),\quad \phi=\arcsin a,\\
 S&=\begin{pmatrix}0&i\\-i&0\end{pmatrix},\qquad
                  g=i e^{i\phi S},\qquad h=i e^{-i\phi S}.
 \end{split}
\]
The three marginals of \(V,g,h\) are dominated by Haar measure since each uses two disjoint arcs with equal weights and \(\phi'\ge1/2\).
Complete those three marginals as before and keep \(C=V^2\) everywhere, so \(C\) is Haar as well.
On the matrix summand \(A=4I,\ F=(I+aS)/2\).
For \(z=(1,1)^{\mathsf T}\), direct multiplication gives \(Fz=V(I+V)^{-1}z\).
Hence \(JV^* z=0\) by (4) or by its expansion \((I-V^2)F+V^2-V\).
Use \(y=V^*z\) and solve the first row and the call equations as before.
This gives a kernel on the entire matrix summand, where \(F\) commutes with neither shift.

## Current assessment

[Selected decision](#decision-reviewed-unguarded-return)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T08:02 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A bound for the unguarded square system, the periodic identity and the precise scope of the examples. |
| argument | [Argument](#argument) | Real parts of two affiliated operators, recovery of the four variables and two local constructions with Haar marginals. |
| dependency | [C2243](Yin_C_A2243_v1.md#inverting-with-a-power-estimate) | Circle law estimates, determinant identities for the two differences and exponent calculus. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring and multiplicativity. |
| dependency | [C2214](Yin_C_A2214_v1.md#cancellation-in-the-integral-equations) | Elimination of calls by triangular shears. |
| support | [C1396](Yin_C_A1396_v1.md#a-marker-from-positive-contractions) | Original marker with endpoint atoms. |
| support | [C2249](Yin_C_A2249_v1.md#decision-reviewed-one-guard) | Guarded version of this system. |

### Decision reviewed-unguarded-return

| Field | Value |
| --- | --- |
| date | 2026-12-29T08:05 |
| status | proved |
| reason | The elimination and both real part identities preserve the full logarithm, and the recovered auxiliary variables keep the inverse exponent at most four. R2256 checks the two distinct commutations and the scope of both examples. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A bound for the unguarded square system, the periodic identity and the precise scope of the examples. |
| argument | [Argument](#argument) | Real parts of two affiliated operators, recovery of the four variables and two local constructions with Haar marginals. |
| dependency | [C2243](Yin_C_A2243_v1.md#inverting-with-a-power-estimate) | Circle law estimates, determinant identities for the two differences and exponent calculus. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring and multiplicativity. |
| dependency | [C2214](Yin_C_A2214_v1.md#cancellation-in-the-integral-equations) | Elimination of calls by triangular shears. |
| support | [C1396](Yin_C_A1396_v1.md#a-marker-from-positive-contractions) | Original marker with endpoint atoms. |
| support | [C2249](Yin_C_A2249_v1.md#decision-reviewed-one-guard) | Guarded version of this system. |
| review | [R2256](../audits/reviews/Yin_R_A2256_v1.md#finding) | Independent verification of the full statement and proof, including uniformity, the sign in (4), the periodic elimination and the two Haar models. |
