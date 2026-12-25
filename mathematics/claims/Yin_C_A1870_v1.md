---
author: Yin
---

# Differences of two matrix polynomials at a common power

There is a coefficient test on roots of unity which turns a difference of two polynomials into the difference of two unitaries.
If the resulting positive words avoid the identity in a quotient, the original logarithm is zero and the small singular mass is at most twice the square root of the threshold.
The bound is independent of the two degrees, the matrix size and the relations in the kernel of the quotient.

I obtained the factorization on 25 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It addresses the equal coefficients left outside the second marking of [C1862](Yin_C_A1862_v1.md#statement) and extends the [geometric sum calculation of C1495](Yin_C_A1495_v1.md#when-the-two-contributions-cancel).
The homogeneous degrees are as in [C1499](Yin_C_A1499_v1.md#statement).

## Statement

Let \(\Gamma\) be a discrete group with quotient \(\Lambda=\Gamma/K\) and use the normalized matrix trace times the group trace on \(M_k(\mathcal N(\Gamma))\).
Write \(\tau\) for this trace, \(\ell(T)=\tau\log|T|\) counting every nonzero kernel as \(-\infty\), and \(F_T(h)=\tau1_{[0,h]}(|T|)\).
An element of degree \(x\in\Lambda\) is a product of an element of \(N=M_k(\mathcal N(K))\) and any group lift of \(x\) acting diagonally.
Suppose \(A,Y\) are unitaries of degrees \(a,y\) with
\[
           A^p=Y^q=Z,\qquad z=a^p=y^q\text{ of infinite order},
                 \qquad p,q\ge1 .
\]

Take
\[
 P(w)=I+\sum_{j=1}^{p-1} C_j w^j,\qquad
                  C_j\in N,\qquad C_{p-j}=C_j^*,\qquad C_j A=A C_j ,
\]
and similarly \(Q\) with \(q,Y\) in place of \(p,A\).
There is no commutation assumption between the two lists of coefficients.
Assume
\[
          P(\omega)\ge0\quad(\omega^p=1),\qquad
          Q(\eta)\ge0\quad(\eta^q=1).                               \tag{1}
\]
For each polynomial this implies invertibility at every point of the open unit disk in the bounded coefficient algebra.
For coefficients in a finite dimensional unital matrix algebra the converse holds as well.
Put
\[
  U(w)=I-(1-w^p)P(w)^{-1},\qquad
  V(w)=I-(1-w^q)Q(w)^{-1}.
\]
These functions are analytic contractions on the open disk with zero constant terms.
The evaluations \(U(A),V(Y)\), using affiliated inverses, are unitaries.

Set \(T=P(A)-Q(Y)\), \(W=V(Y)U(A)^*\).
Then
\[
 \begin{split}
        \ell(T)&=\ell(I-W),\qquad F_T(0)=F_{I-W}(0),\\
        F_T(h)&\le s/2+ F_{I-W}(4h/s) \qquad(h\ge0,\ s>0).          \tag{2}
 \end{split}
\]
Let \(I_U,I_V\subset\{1,2,\ldots\}\) denote the indices of nonzero Taylor coefficients at zero.
Suppose no nonempty word with letters from
\[
                  \{y^j a^{-i}: i\in I_U,\ j\in I_V\}              \tag{3}
\]
represents the identity of \(\Lambda\).
Then \(W\) has Haar distribution and
\[
           \ker T=0,\qquad \ell(T)=0,\qquad
                  F_T(h)\le 2\sqrt h\quad(h\ge0).                    \tag{4}
\]
The exponent \(1/2\) cannot be increased even for one integral scalar example in an infinite cyclic group.
For the summed logarithm in A0006 the zero in (4) stays zero and the distribution function bound acquires a factor \(k\).

## Argument

### The coefficient test

Write \(E_\omega=P(\omega)/p\) for the \(p\)-th roots of unity.
The adjoint symmetry makes all \(E_\omega\) selfadjoint.
Fourier inversion on the roots gives
\[
       \sum E_\omega=I,\qquad
       M(w):=\frac{P(w)}{1-w^p}
                    =\sum_{\omega^p=1}\frac{E_\omega}{1-\bar\omega w}.
\]
Under (1), \(\operatorname{Re} M(w)\ge I/2\) for \(|w|<1\), by the scalar inequality for every denominator.
This bounds both \(M(w)\) and its adjoint below in norm on vectors by \(1/2\) times the vector norm, so its inverse exists with norm at most two.
Then \(U=I-M^{-1}\) is contractive by
\[
             I-U^*U=(M^{-1})^*(2\operatorname{Re} M-I)M^{-1}.
\]
It is analytic and \(U(0)=0\).

Conversely, for finite matrices suppose \(P\) is invertible throughout the open disk.
On the unit circle off the \(p\)-th roots, \(\operatorname{Re} M=I/2\) by the same expansion, without requiring positivity.
There \(U\) is unitary.
Every entry of this rational matrix function has removable singularities at the remaining boundary points since it is bounded along the circle away from them.
Applying the maximum principle to the scalar matrix elements between unit vectors gives \(\|U(w)\|\le1\) on the disk.
The displayed identity yields \(\operatorname{Re} M(w)\ge I/2\), and multiplying by \(1-r\) at \(w=r\omega\) and taking \(r\uparrow1\) gives \(E_\omega\ge0\).
The same reasoning applies to \(Q\).

### Evaluation at homogeneous unitaries

Homogeneous elements multiply with the indicated degrees since group conjugation preserves \(\mathcal N(K)\), and a bounded element of nonidentity degree has trace zero by its support on a coset.
In particular \(A,Y,Z\) have vanishing traces of all nonzero powers and thus Haar spectral laws by trigonometric approximation.

All coefficients of \(P\), of its analytic inverse and of \(U\) commute with \(A\).
For \(0\le r<1\) evaluate their norm convergent Taylor series at \(r A\).
Multiplication of series preserves the identities, and \(\operatorname{Re} M(r A)\ge I/2\) by scalar functional calculus for \(A\) and commutation of each positive weight with \(A\).
Thus
\[
  \|U(rA)\|\le1,\qquad
  |P(rA)|\ge\tfrac12 |I-r^p Z|,\qquad \|P(rA)\|\le p .
\]
The lower bound uses commutation with \(Z\), and the upper bound follows from the coefficients \(\sum\bar\omega^j E_\omega\), contractions by compression of a diagonal unitary with the isometry of entries \(E_\omega^{1/2}\).
At \(r=1\) the same two bounds on \(P(A)\) hold by norm convergence.
Since \(I-Z\) is injective with integrable logarithm, \(P(A)\) is a unit of the [logarithmic ring of C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero).
All spectral projections of \(Z\) commute with the elements used here.
On each cut \(|I-Z|\ge\epsilon>0\), \(U(rA)\) converges in norm to \(U(A)\) by the inverse identity.
On the cut \(\operatorname{Re} M(A)=I/2\), by adjoint symmetry or by the scalar resolvents at the unit circle.
Thus \(U(A)\) is unitary there, using finiteness.
The cuts exhaust the identity, so \(U(A)\) is unitary and \(U(rA)\to U(A)\) in trace square norm.

In fact \(\ell(P(A))=0\).
For \(r<1\), differentiate the trace logarithm of \(|P(rA)|^2\) divided by two as in [C1863](Yin_C_A1863_v1.md#the-logarithm).
This gives
\[
           \operatorname{Re}\tau\left(P(rA)^{-1}
                            \frac{d}{dr}P(rA)\right)=0,
\]
because the expansion uses only strictly positive powers of \(A\) with coefficients in \(N\).
The initial value at \(r=0\) is zero.
The upper norm bound and the lower bound above permit passage to \(r=1\), since for \(r^p\ge1/2\) one has \(|I-r^p Z|\ge |I-Z|/\sqrt2\).
Indeed the logarithms converge in norm on each cut, with trace error off the cuts dominated by the integral of a constant plus the absolute logarithm of \(|I-Z|\).
This proves all the same conclusions also for \(Q(Y),V(Y)\).

### Difference and distribution

The ordered identity is
\[
        (I-Z)T=P(A)\big(U(A)-V(Y)\big)Q(Y).                         \tag{5}
\]
Indeed expansion gives the two products \(P(A)Q(Y)\) with opposite signs, leaving exactly \((I-Z)(P(A)-Q(Y))\).
Since \(U(A)-V(Y)=(I-W)U(A)\), taking the full logarithm gives the first equality of (2) by multiplicativity and the [Haar logarithm](Yin_C_A1491_v2.md#extreme-products) of \(I-Z\).
The equality on kernels follows on every cut from invertibility of the other factors and polar decomposition on the image of the kernel.
Take the limit of cuts.

For the estimate in (2), discard \(|I-Z|<s\).
The trace cost is at most \(s/2\) by the chord bound for the Haar law.
On the remaining cut, \(\|(I-Z)P(A)^{-1}\|\le2\) and \(\|Q(Y)^{-1}\|\le2/s\).
On the small singular subspace of \(T\) up to \(h\) in that cut, (5) gives
\[
                 \|(I-W) U(A) Q(Y)\xi\|\le 2h\|\xi\| .
\]
The image under \(U(A) Q(Y)\) has the same trace dimension and there \(I-W\) has norm at most \(4h/s\).
Projection onto the small singular subspace of \(I-W\) at that threshold is injective on the image by the strict inequality on the complementary subspace.
This proves (2).

Under the word assumption, every positive power of \(V(rY) U(rA)^*\) has trace zero for \(r<1\), by the norm convergent expansions and the homogeneous degree of every monomial.
The factors are contractions converging in trace square norm to the two unitaries, so telescoping products shows \(\tau(W^n)=0\) for every \(n\ge1\).
Thus \(W\) has Haar distribution.
Use \(F_{I-W}(v)\le v/2\) in (2) and take \(s=2\sqrt h\) for \(h>0\).
The zero logarithm and injectivity follow from the same law, proving (4).

Finally, take \(A=a\) the generator of the infinite cyclic group, \(Y=y=a^3\), \(p=6,q=2\) with trivial \(K\) and \(k=1\).
Use the full geometric sums for both polynomials.
In (1) their values are either zero or the length of the sum.
Both functions \(U,V\) are the identity function \(w\mapsto w\), and the sole letter is \(a^2\).
Here \(T=a(1+a)(1+a^3)\) has a double zero at \(-1\), giving \(F_T(h)\ge c\sqrt h\) for all sufficiently small \(h>0\) by integrating on an arc about that point.

## Current assessment

[Selected decision](#decision-reviewed-unitary-comparison)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T05:15 |
| status | open |
| reason | The two noncommuting coefficient lists, evaluations and quantitative comparison await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A coefficient test, a factorization, exact logarithm and nullity transfer, and a sharp uniform estimate in the absence of returns. |
| argument | [Argument](#argument) | Positive weights at the roots of unity, analytic contractions, central cuts and traces of homogeneous words. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring and full determinant multiplicativity. |
| dependency | [C1863](Yin_C_A1863_v1.md#decision-reviewed-averaged-powers) | Trace differentiation on an invertible interval. |
| dependency | [C1491 v2](Yin_C_A1491_v2.md#decision-reviewed-extreme-products) | Scalar logarithmic integral for Haar unitaries. |

### Decision reviewed-unitary-comparison

| Field | Value |
| --- | --- |
| date | 2026-12-25T05:19 |
| status | proved |
| reason | I accept the coefficient and word tests after checking the scalar resolvents, trace convergence on the central cuts and the two inverse bounds in the factorization against the independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A coefficient test, a factorization, exact logarithm and nullity transfer, and a sharp uniform estimate in the absence of returns. |
| argument | [Argument](#argument) | Positive weights at the roots of unity, analytic contractions, central cuts and traces of homogeneous words. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring and full determinant multiplicativity. |
| dependency | [C1863](Yin_C_A1863_v1.md#decision-reviewed-averaged-powers) | Trace differentiation on an invertible interval. |
| dependency | [C1491 v2](Yin_C_A1491_v2.md#decision-reviewed-extreme-products) | Scalar logarithmic integral for Haar unitaries. |
| review | [R1833](../audits/reviews/Yin_R_A1833_v1.md#finding) | Independent inspection of the full statement and proof, including the finite dimensional converse and the sharpness example. |
