---
author: Yin
---

# A monotone quantity for successive Gram matrices in a quotient

I developed this test for [A0006](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route) on 30 December 2026 UTC.
The starting point is the identity image of the Gram multiplier in [C2074](Yin_C_A2074_v1.md#decision-reviewed-repeated-gram).
Even after all sign characters are lost, only a bounded number of steps can change certain parts of the image.
For the particular last link there, however, rational matrices can pass the entire ordinary augmentation test at a fixed width.

## Statement

### Controlling the change without signs

In a finite von Neumann algebra with a faithful normal finite trace \(\mathrm t\), write
\[
        \|X\|_2^2=\mathrm t(X^*X),\qquad V(X)=\||X|-I\|_2^2.
\]
Use any \(T\) with \(C=I-T^2\ge0\), and set
\[
  S=(T+T^*)/2,\qquad N=(T-T^*)/2,\qquad R=(I-N^2)^{1/2}.
\]
For \(L\ge1+\|T\|\),
\[
 \begin{split}
  V(I-T)&=\|T\|_2^2-2\mathrm t(R-I),\\
  V(I-T)-V(C^{1/2})
     &= 2\mathrm t\left(S^2\left(I-(R+C^{1/2})^{-1}\right)\right)\\
     &\ge\frac{\mathrm t(S^2(C+N^*N))}{L(L+1)}\ge0 .                 \tag{1}
 \end{split}
\]
The difference vanishes exactly for the orthogonal sum of a skew-adjoint operator and a selfadjoint involution, allowing either summand to be empty.

Take \(T_0,\ldots,T_n\) over the rational group ring of **any** discrete group, using left convolution and summed regular trace in size \(k\).
Allow an infinite string as well.
Write \(A_j=I-T_j\) and assume
\[
           C_j=I-T_j^2=A_{j+1}^*A_{j+1}
                             \qquad(0\le j<n) .                       \tag{2}
\]
Suppose \(q T_j\) is integral of total absolute coefficient sum at most \(K\), with fixed positive integers \(q,K\).
For \(L=1+K/q\), apart from at most
\[
              (2q)^4 L(L+1)(K/q)^2+8kq^2                            \tag{3}
\]
indices \(j<n\), we have
\[
        T_j=P_j+N_j,\quad P_j=P_j^*=P_j^2,\quad
          N_j^*=-N_j,\quad N_j P_j=P_j N_j=0,\quad
          A_j^*A_j=C_j .                                            \tag{4}
\]
On each consecutive run of such indices the projections \(P_j\) and the squares \(T_j^2\) are constant.
In particular an infinite string has this form eventually.

For integral \(T_j\) of coefficient sum at most \(K\), if \(T_n=0\) then at most \(2K^2\) of the \(T_j\) are nonzero and these form an initial segment.
In this assertion no sign character is required in the quotient or before passage to it.
Thus if any homomorphism sends the Gram multipliers in the finite integral construction of C2074 to identities and leaves a nonzero penultimate \(T_{n-1}\) and zero \(T_n\), then \(n\le2K^2\).
This includes the ordinary augmentation for the normalized last link with identity augmentation on the input matrix.

### The exact augmentation of the last link

Already in \(M_{16}(\mathbb Q)\) there is one finite list of matrices giving strings of every length \(n\ge4\) in (2) with
\[
           T_n=0,\qquad
           T_{n-1}=\begin{pmatrix}0&I_8\\0&0\end{pmatrix}.           \tag{5}
\]
A single pair \(q,K\) works for all these lengths.
This is the actual last link after ordinary augmentation of the normalized example in C2074.
By direct sums this works with \(8\) replaced by any positive multiple of \(8\).
These are solutions to the equations **after** ordinary augmentation.
They supply no lift to the negative Gram identities or to the sign conditions in C2074.

## Argument

### Polar decomposition

Selfadjointness of \(T^2\) gives \(SN=-NS\).
Consequently \(C=I-S^2-N^2\), \(S^2\) and \(R\) commute with \(S,N\), and \(C=R^2-S^2\).
Use the unitary
\[
                             U=(I-N)R^{-1}.
\]
It satisfies \(U^*S=SU\), so \(U^*S\) is selfadjoint with square \(S^2\) and commutes with \(R\).
Since \(S^2\le R^2\), we have \(U^*(I-T)=R-U^*S\ge0\), that is
\[
                           |I-T|=R-U^* S .                            \tag{6}
\]
The trace of \(U^*S\) equals that of \(S\).
Indeed \(\mathrm t(NR^{-1}S)=0\) by anticommutation and cyclicity.
Also \(R^{-1}-I=N^2(R(I+R))^{-1}\), and one factor \(N\) can be cycled past \(S\) with a change of sign to give zero trace pairing here as well.

Expanding \(V\) now gives the first identity in (1).
Since \(\|T\|_2^2=\mathrm t(S^2+N^*N)\), subtraction gives
\(2\mathrm t(S^2-R+C^{1/2})\).
Use \(R-C^{1/2}=S^2(R+C^{1/2})^{-1}\) to obtain the displayed difference.
The remaining estimate follows in the commuting calculus from
\[
  I\le R\le L I,\quad 0\le C^{1/2}\le L I,\quad
  R-I=N^*N(R+I)^{-1}\ge N^*N/(L+1),\qquad C^{1/2}\ge C/L .
\]
In fact the numerator \(R-I+C^{1/2}\) in \(I-(R+C^{1/2})^{-1}\) dominates \((N^*N+C)/(L+1)\), and the denominator is at most \(2L I\).

If the difference is zero, faithfulness implies that on the support of \(S\) both \(N\) and \(C\) vanish.
That support reduces \(N\) because \(S^2\) commutes with it.
On this support \(S^2=I\), and on the complementary projection \(T=N\).
The converse follows immediately from (1).
At a step with equality, writing \(P^\pm\) for the two spectral projections of the involution at \(+1,-1\), we have
\[
     P^\pm=(S^2\pm S)/2,\qquad
                  (I-T)^*(I-T)=C+4P^- .                              \tag{7}
\]

### Counting indices

In (2) we have \(V(C_j^{1/2})=V(A_{j+1})\).
Thus the nonnegative differences in (1) sum to at most
\(V(A_0)\le \|T_0\|_2^2\le(K/q)^2\).
Use subscripts for the corresponding operators at each step.
The trace \(\mathrm t(S_j^2(C_j+N_j^*N_j))\) lies in \((2q)^{-4}\mathbb Z\) by multiplying the group-ring coefficients.
If this trace vanishes the same support argument gives equality in (1).
Thus the first term in (3) bounds the number of strict steps.

At every step \(\ker A_j\subseteq\ker C_j=\ker A_{j+1}\).
At an equality step this inclusion increases the dimension by \(\mathrm t P^-_j\) by (7), since the skew part has \(I-N_j\) boundedly invertible.
This increase is either zero or at least \(1/(8q^2)\) by the formula for \(P^-\).
The sum of the increases is at most \(k\), giving the second term in (3).
At every remaining step take \(P_j=P_j^+\) in (4).
For two consecutive such indices \(C_j=A_{j+1}^*A_{j+1}=C_{j+1}\), and \(P_j\) is the kernel projection of \(C_j\), giving both constancies.

For the integral case with zero terminal matrix, \(A_n=I\) and (2) give invertibility of all \(C_j\) and \(A_j\).
Indeed the two factors of \(C_j\) commute, so each is invertible when the product is.
By [C2529 (1)](Yin_C_A2529_v1.md#statement) we have \(\mathrm t T_j=0\) and the two singular laws agree.
Consequently
\(\mathcal P(A_j)=\mathcal P(A_{j+1})=0\) by backward induction and multiplicativity using [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms).
As in the trace calculation of C2074, expansion of (2) now gives
\[
                 \|T_j\|_2^2-\|T_{j+1}\|_2^2=2\|S_j\|_2^2 .
\]
If \(S_j=0\), then \(A_j^*A_j=I+N_j^*N_j\) has zero logarithm, forcing \(N_j=0\) by faithfulness.
Every nonzero step therefore costs at least \(1/2\), since \(2S_j\) is integral.
This gives the claimed count and initial segment property.
Homomorphisms preserve the integral equations and do not increase the coefficient sum.
On the normalized last link the upper right group element times the identity goes to the identity block under augmentation.

### Rational matrices at the endpoint

It suffices to construct \(T_0,\ldots,T_4\) with (5) at \(n=4\), with \(T_0\) skew-adjoint so that it can be repeated at the start.
All adjoints below are real transposes.
Write
\[
           X=\begin{pmatrix}1&-1\\-1&2\end{pmatrix}.
\]
Thus \(X^2=3X-I\) and \(A_3^*A_3=X\otimes I_8\).
Also \(I-T_3^2=I=A_4^*A_4\).
Use the commutative algebra \(\mathbb Q[X]\) of symmetric matrices, acting on the first tensor coordinate.
In displays over this algebra a scalar acts on every copy and a rational number denotes that number times the identity.

Set
\[
  \alpha=13/85,\qquad \theta=84/85,\qquad \beta=X/\alpha,\qquad
             R=(\beta+\alpha)/2,\qquad v=(\beta-\alpha)/2 .
\]
Then \(\alpha^2+\theta^2=1\) and \(R^2-v^2=X\).
Both \(R>1\) and \(v>0\), since the smaller eigenvalue \((3-\sqrt5)/2\) of \(X\) exceeds \(2\alpha-\alpha^2\) and \(\alpha^2\).
All inversions used below stay in the rational matrix algebra by ordinary matrix inversion.

For a list of four scalars in this commutative algebra write
\[
  Q(a,b,c,d)=
  \begin{pmatrix}
  a&-b&-c&-d\\ b&a&-d&c\\ c&d&a&-b\\ d&-c&b&a
  \end{pmatrix}.
\]
By multiplication \(Q^*Q=QQ^*=(a^2+b^2+c^2+d^2)I_4\), and \(Q\) is skew-adjoint when \(a=0\).
Use the three matrices
\[
 \begin{split}
    L_0&=\frac{Q(4652,98198,289(25X-11),18360(25X-11))}
                       {53\cdot2\cdot13\cdot85},\\
    M_1&=Q(0,4-75X,4-11X,1+41X)/13,\\
    M_0&=Q(0,2,4,146)/85 .
 \end{split}
\]
They satisfy
\[
      L_0 L_0^*=R^2-1,\qquad
       M_1^2=1-\beta^2,\qquad M_0^2=1-(1+\theta)^2 .                  \tag{8}
\]
For the first identity \((25X-11)^2=1325X-504\), and the sum of the four numerator squares divided by \(53^2\) is
\[
       \frac{9664488308+337173121(1325X-504)}{53^2}
                   =159043925 X-57056164 .
\]
This is \((2\cdot13\cdot85)^2(R^2-1)\).
For the second, the three numerator squares sum to \(21675X-7394\), equal to \(13^2(\beta^2-1)\).
For the third the sum is \(21336=169^2-85^2\).

Now take the following matrices of order eight over \(\mathbb Q[X]\), hence of order sixteen over \(\mathbb Q\):
\[
             N=\begin{pmatrix}0&L_0\\-L_0^*&0\end{pmatrix},\qquad
             S=\begin{pmatrix}v I_4&0\\0&-v I_4\end{pmatrix},\qquad
             T_2=S+N .
\]
They give \(SN=-NS\), \(1-N^2=R^2\) and \(1-T_2^2=R^2-v^2=X=A_3^*A_3\).
Use \(U=(1-N)R^{-1}\) and put
\[
                        P=(1+v^{-1}U^* S)/2 .
\]
This is an orthogonal projection since \(U^*S\) is selfadjoint of square \(v^2\).
By (6),
\[
                      |A_2|=\alpha P+\beta(1-P).
\]

For \(M=M_0,M_1\) set
\[
                \widehat M=\operatorname{diag}(M,L_0^{-1}M L_0).
\]
These are skew-adjoint because \(L_0 L_0^*\) is a positive invertible scalar over the commutative algebra.
They commute with \(S,N\), and hence with \(P\).
For \(N\) the upper right equality uses \(L_0 L_0^{-1}M L_0=M L_0\), and the lower left follows by transposition.
Their squares remain the scalars of (8).
Define
\[
          T_1=-\theta P+(1-P)\widehat M_1,\qquad
          T_0=P\widehat M_0+(1-P)\widehat M_1 .
\]
Consequently
\[
 \begin{split}
        1-T_1^2&=\alpha^2 P+\beta^2(1-P)=A_2^* A_2,\\
        1-T_0^2&=(1+\theta)^2 P+\beta^2(1-P)=A_1^* A_1 .
 \end{split}
\]
The two summands of \(T_0\) are skew-adjoint on orthogonal subspaces.
Thus \(1-T_0^2=A_0^* A_0\) as required.
Take a common denominator of these five rational matrices and the maximum cleared coefficient sum.
They work unchanged for all longer strings.

I found the four-square coefficients by searching for rational squares in the two-dimensional algebra and also multiplied the resulting sixteen-dimensional matrices over the rationals.
The identities above verify the construction directly.

On 30 December 2026 UTC I checked the local work on successive squares and on skew-adjoint parts, the local literature overviews and the public ACME discovery check in [C2516](Yin_C_A2516_v1.md#argument).
Searches for selfadjoint squares, polar decompositions using the skew part and distances to unitaries led to general polar formulas.
Here (6) and the difference estimate use the anticommutation and positivity of this square difference.

## Current assessment

[Selected decision](#decision-reviewed-quotient-squares)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T09:49 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The trace estimate, bounded exceptional sets without any characters, the finite integral bound, and the rational augmentation with the specified last link. |
| argument | [Argument](#argument) | The unitary in (6), the trace difference, quantization and kernel counting, the argument using both laws in the integral case and the explicit rational construction. |
| dependency | [C2529](Yin_C_A2529_v1.md#decision-reviewed-odd-traces) | The single-square identity (1) with integral coefficients in the finite terminal argument. |
| support | [C2074](Yin_C_A2074_v1.md#decision-reviewed-repeated-gram) | The original quotient test and identity augmentation of the normalized one-link construction. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Multiplicativity for the bounded invertible factors in the integral case. |

### Decision reviewed-quotient-squares

| Field | Value |
| --- | --- |
| date | 2026-12-30T09:54 |
| status | proved |
| reason | I accept the trace drop, the count without characters, the integral terminal bound and the rational matrices. Both the algebra and direct rational multiplication verify the repeated skew step. The dimension sixteen example realizes the augmented block formula only. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The trace estimate, bounded exceptional sets without any characters, the finite integral bound, and the rational augmentation with the specified last link. |
| argument | [Argument](#argument) | The unitary in (6), the trace difference, quantization and kernel counting, the argument using both laws in the integral case and the explicit rational construction. |
| dependency | [C2529](Yin_C_A2529_v1.md#decision-reviewed-odd-traces) | The single-square identity (1) with integral coefficients in the finite terminal argument. |
| support | [C2074](Yin_C_A2074_v1.md#decision-reviewed-repeated-gram) | The original quotient test and identity augmentation of the normalized one-link construction. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Multiplicativity for the bounded invertible factors in the integral case. |
| review | [R2508](../audits/reviews/Yin_R_A2508_v1.md#finding) | Independent review of the polar identity, kernel accounting, integral quotient conclusion and the rational last link, including a separate exact multiplication. |
