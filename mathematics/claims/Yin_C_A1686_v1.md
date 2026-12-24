---
author: Yin
---

# Testing the omitted-zero logarithm by uniform inequalities over an integral group ring

For any real group ring matrix the omitted-zero logarithmic loss after normalization is the supremum of downward shifts in operator order between two bounded logarithms.
The comparison uses a positive invertible integral right multiplier after amplification and adjoining two free generators.
A polynomial in the original Gram matrix handles the kernel in place.
For a fixed accuracy the logarithm of the required condition number grows at most linearly in the logarithmic cutoff.

I obtained the test for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).

## Statement

Let \(G\) be a discrete group, \(G'=G*\mathbb F_2\), and use the normalized trace \(\tau\) in each matrix size.
For \(0\le A\le I\) in the real form of \(M_k(C_r^*(G))\) set
\[
           J_T(A)=\tau\min(TI,-\tfrac12\log A),
           \qquad J^\circ(A)=-\tfrac12\int_{(0,1]}\log t\,d\mu_A(t).
\]
Here \(\mu_A\) is the tracial spectral measure, and \(J_T\) counts the kernel at cost \(T\) per unit mass.
Write \(A^{(n)}=I_n\otimes A\).
Allow any \(n\ge1\) and any \(B\in M_{nk}(\mathbb ZG')\) positive and boundedly invertible in the regular representation.
For any strictly positive boundedly invertible \(D\) in size \(k\) put
\[
              R_B(D)=\tfrac12\log(BD^{(n)}B)-\log B.
\]
Use \(C<dI\) to mean that \(dI-C\) is bounded below by a strictly positive scalar.

For \(T\ge1,\ 0<\delta<1/2,\ u=\max(1,J_T(A))\), there exist such \(n,B\) with
\[
 \begin{split}
       n&=\lceil 8T/(\delta u)\rceil,\qquad
       \log(\|B\|\|B^{-1}\|)\le C\delta^{-1}(1+\log(1/\delta))T,\\
       R_B(A+\tfrac{\delta}{8}e^{-2T}I)&<
                              -(J_T(A)-\delta u)I,                 \tag{1}
 \end{split}
\]
where \(C\) is absolute.

For every \(A\) as above set \(D_M=A+(I-A)^M\), \(M=1,2,\ldots\).
Then
\[
        \boxed{\quad J^\circ(A)=
                \sup_{M,n,B}\{z\in\mathbb R:R_B(D_M)<-zI\}.\quad}  \tag{2}
\]
For each fixed \(M\) the same supremum over \(n,B\) is \(-\tfrac12\tau\log D_M\).
For this value (1) with input \(D_M\) and \(T=\max(1,\tfrac12\log(M+1))\) gives the indicated accuracy even with the positive regularization there.
When \(A\) is injective, (2) also holds with the family \(D_M\) replaced by \(A+\epsilon I\), \(\epsilon>0\).

In particular for \(P\in M_k(\mathbb ZG)\) and an integer \(r\ge\max(1,\|P\|_{\ell^1})\) take \(A=P^*P/r^2\).
In the convention of A0006,
\[
            \mathcal P_G(P)
             =k\big((1-\mu_A(\{0\}))\log r-J^\circ(A)\big).         \tag{3}
\]
Thus individual finiteness is equivalent to boundedness above of the feasible shifts in (2).
For fixed \(k\) and bounded coefficient sum the equivalence holds uniformly with a common \(r\), including on any fixed template.
In this test \(D_M\) is rational over the original group and the two logarithms are taken on boundedly invertible matrices.
The free extension preserves torsion-freeness.

## Argument

### Passing to an integral multiplier

Use [C1685 (3)](Yin_C_A1685_v1.md#statement) for \(X=A^{1/2}\), the indicated \(n\), and \(\eta=\delta u/8\).
Writing \(Z=W(\Lambda\otimes I_k)W^*\) with real diagonal \(\Lambda=\operatorname{diag}(e^{-d'_j})\), we have
\[
           A^{(n)}\le Z^2,\qquad e^{-T}I\le Z\le I,\qquad
           J_T(A)-3\delta u/8\le a=-n^{-1}\log\det\Lambda\le J_T(A).
\]
Apply [C1682](Yin_C_A1682_v1.md#statement) to \(\Lambda\) with tolerance \(\delta/8\).
The orthogonal version follows from the same proof.
Indeed a real unit vector with image norm equal to the geometric mean is obtained between real extremal singular vectors, and real orthonormal completion leaves a real trailing block at every step.
The subsequent norm estimates need no change.
With \(l=C_1(1+a+\log(8/\delta))\), use the real orthogonal \(V\) so obtained and put
\[
           Y=W\left(\left[V\operatorname{diag}
                  (1,e^{-l},\ldots,e^{-(n-1)l})V^*\right]\otimes I_k\right)W^*.
\]
It is positive invertible over the real reduced algebra of \(G'\).
The estimate gives
\[
      \tfrac12\log(YZ^2Y)-\log Y
              \le -(1-\delta/8)aI\le -(J_T(A)-\delta u/2)I.
\]
The condition number has logarithm \((n-1)l\le8C_1 T(2+\log(8/\delta))/\delta\), since \(a\le u\) and \(u\ge1\).

Write \(\epsilon=\delta e^{-2T}/8\).
We have \(A^{(n)}+\epsilon I\le(1+\delta/8)Z^2\).
Congruence by \(Y\) and monotonicity of the logarithm increase the preceding upper bound by at most \(\tfrac12\log(1+\delta/8)\le\delta u/16\) when \(Z^2\) is replaced by \(A^{(n)}+\epsilon I\).
The logarithmic order follows by integrating the reversed order of resolvents as in [C1681](Yin_C_A1681_v1.md#bounded-positive-logarithm).

Approximate \(Y\) in norm by selfadjoint matrices over \(\mathbb QG'\), using symmetrization.
Sufficiently close approximants are positive boundedly invertible, change the logarithmic condition number by less than one and change the regularized difference of logarithms in norm by less than \(\delta u/4\).
This follows by continuity of multiplication, inversion and logarithms on the respective domains, since \(\epsilon>0\).
Clearing a positive common denominator leaves both the difference and the condition number unchanged.
This proves (1).

### Removing the kernel

For \(0\le t\le1\),
\[
         1\ge t+(1-t)^M\ge\max(t,1-(M-1)t)\ge1/(M+1).
\]
For \(t>0\) the polynomial decreases to \(t\), and at zero its value is always one.
Consequently \(-\tfrac12\tau\log D_M\) increases to \(J^\circ(A)\) by monotone convergence, including the case of infinity.

For every strictly positive boundedly invertible \(D\) the trace of \(R_B(D)\) equals \(\tfrac12\tau\log D\) by [C1681 (2)](Yin_C_A1681_v1.md#statement) applied to \((D^{(n)})^{1/2},B\).
Amplification and subgroup inclusion preserve the normalized trace.
Thus every feasible \(z\) for \(D_M\) lies below \(-\tfrac12\tau\log D_M\).
For the converse apply (1) at \(D_M\) with the cutoff in the statement.
It leaves the entire logarithmic integral of \(D_M\) intact.
Removing the positive regularization only decreases the relative logarithm by operator monotonicity.
Taking \(\delta\) to zero proves the fixed \(M\) assertion and hence (2).

If \(A\) is injective, the same trace bound for \(A+\epsilon I\) gives the upper bound \(J^\circ(A)\).
For a lower bound use (1) first with \(T\) fixed and \(\delta\) decreasing to zero and then let \(T\) increase to infinity.

Finally (3) follows by integrating \(\log r+\tfrac12\log t\) on the positive spectrum and restoring the factor \(k\).
The normalization term is between zero and \(k\log r\), giving the stated boundedness equivalences.
A nontrivial cyclically reduced word of free product length at least two has nontrivial powers, and a word conjugate into a factor has its order there.
This proves the assertion about torsion.

## Current assessment

[Selected decision](#decision-reviewed-integral-shifts)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T14:26 |
| status | open |
| reason | Quantitative approximation, the integral comparison and both directions with a kernel await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Strict relative logarithm tests with integral right multipliers, logarithmic condition number control and an exact supremum for arbitrary kernels. |
| argument | [Argument](#argument) | Use ordered spectral comparison and geometric spacing to obtain a strict bound, pass to rational approximants and remove the kernel by monotone polynomial regularization. |
| dependency | [C1681](Yin_C_A1681_v1.md#decision-reviewed-relative-logarithm) | Monotonicity and trace of a relative logarithm on bounded invertibles. |
| dependency | [C1682](Yin_C_A1682_v1.md#decision-reviewed-geometric-spacing) | Geometric spacing for a scalar diagonal model. |
| dependency | [C1685](Yin_C_A1685_v1.md#decision-initial) | Ordered spectral comparison inside the real reduced algebra. |

### Decision reviewed-integral-shifts

| Field | Value |
| --- | --- |
| date | 2026-12-24T14:29 |
| status | proved |
| reason | I accept the proof after verifying the spare margin, clearing denominators and passing to the exact omitted-zero integral. I corrected the locator of the bounded resolvent integral as noted by R1646. C1685 now has an accepted proof. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Strict relative logarithm tests with integral right multipliers, logarithmic condition number control and an exact supremum for arbitrary kernels. |
| argument | [Argument](#argument) | Use ordered spectral comparison and geometric spacing to obtain a strict bound, pass to rational approximants and remove the kernel by monotone polynomial regularization. |
| dependency | [C1681](Yin_C_A1681_v1.md#decision-reviewed-relative-logarithm) | Monotonicity and trace of a relative logarithm on bounded invertibles. |
| dependency | [C1682](Yin_C_A1682_v1.md#decision-reviewed-geometric-spacing) | Geometric spacing for a scalar diagonal model. |
| dependency | [C1685](Yin_C_A1685_v1.md#decision-reviewed-ordered-spectra) | Ordered spectral comparison inside the real reduced algebra. |
| review | [R1646](../audits/reviews/Yin_R_A1646_v1.md#finding) | Full inspection including the real form, the strict estimates and the kernel convention. |
