---
author: Yin
---

# Uniform approximation of the trace logarithm by a relative logarithm in the reduced algebra

For every positive boundedly invertible matrix over a reduced group algebra, the relative logarithm after taking copies can approximate half the trace logarithm times the identity in operator norm after adjoining two free generators.
The right multiplier can have a geometric progression of eigenvalues.
For a real input it can instead be an integral block shear, or a positive product of one with its adjoint.
The approximation holds in both directions in operator order.

I obtained the estimates for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).

## Statement

Take a discrete group \(G\), \(G'=G*\mathbb F_2\), and \(H\in M_k(C_r^*(G))\) with \(e^{-2T}I\le H\le I\) for \(T>0\).
Use the normalized trace \(\tau\), \(H^{(d)}=I_d\otimes H\), and
\[
      R_Y(A)=\tfrac12\big(\log(Y^*AY)-\log(Y^*Y)\big)
\]
for a boundedly invertible \(Y\).
For \(0<\epsilon<1\) set
\[
 \eta=\epsilon/8,\quad p=\lceil2T/\eta\rceil+1,\quad
 m=\max(2,\lceil T/\eta\rceil),\quad
 n=\left\lceil(2p+1)(1+p(m-1))/k\right\rceil,\quad
 N=nk,\quad q=mN .
\]
There is a positive boundedly invertible \(Y\in M_q(C_r^*(G'))\) with
\[
         \left\|R_Y(H^{(mn)})-\tfrac12\tau(\log H)I\right\|
                                      <\epsilon .                     \tag{1}
\]
It is unitarily conjugate there to
\(\operatorname{diag}(1,e^{-l},\ldots,e^{-(q-1)l})\)
with \(l=10(1+T+\log(q/\epsilon))\).
For real input the conjugating unitary can be taken over the real form.
In that case (1) also holds at amplification \(2mn\) with a multiplier of either of the two integral forms in [C1688 (2)](Yin_C_A1688_v1.md#statement), without the geometric spectrum requirement.
Scaling \(H\) by any positive scalar changes both logarithmic quantities by the same scalar multiple of the identity.

## Argument

### Sharing one matrix among repeated scalar blocks

We first describe an exact operation on
\[
                 \operatorname{diag}(K,cI_r,\ldots,cI_r)
\]
with \(m\) blocks of size \(r\), where \(K\) is a positive boundedly invertible matrix and \(c>0\) a scalar.
One can conjugate this matrix by a unitary over the algebra generated in blocks by \(K\) so that **each** block Schur pivot is \(c^{1-1/m}K^{1/m}\).
Here a pivot is the last Schur complement of a leading block matrix as in [C1687](Yin_C_A1687_v1.md#statement).

For a scalar value \(t>0\) of \(K\), put \(x=(t/c)^{1/m}\) and
\[
               w_j=\frac{x^{j-1}}{\sum_{a=0}^{m-1}x^a},
                      \qquad 1\le j\le m.
\]
Use an orthogonal matrix whose first row is
\(v^{\mathsf T}=(\sqrt{w_1},\ldots,\sqrt{w_m})\).
The reflection with normal \(e_1-v\) works continuously in \(t>0\) since \(m\ge2\).
Conjugating by this matrix gives \(cI+(t-c)vv^{\mathsf T}\).
The determinant of the leading \(j\) rows and columns is
\[
        c^j\left(1+(t/c-1)\sum_{a=1}^j w_a\right)=c^j x^j .
\]
Indeed the perturbation has rank at most one, and the geometric sum gives the last equality also at \(x=1\).
The successive determinant ratios are all \(cx\).
Evaluating the entries at \(K\) by continuous functional calculus preserves the Schur complement formulas since all leading blocks are uniformly invertible on its spectrum.
This proves the assertion and preserves the real form.

### Grouping the copies

Use [C1689](Yin_C_A1689_v1.md#statement) for \(H,\eta,n\), and its notation \(M,W,K,r\).
Choose \((m-1)r\) repeated scalar entries of \(M\), of common value \(c\), and denote the other \(N-mr\) scalar entries by the diagonal matrix \(D\).
An empty \(D\) is allowed.
Reorder \(M\) to put \(K\) and these repeated entries together.
Apply the preceding operation to them.

Take \(m\) copies of the result, forming \(m\) successive groups of \(N\) coordinates.
Group \(j\) contains the \(j\)-th block of size \(r\) from each copy and the \(D\) from copy \(j\).
These sets partition the \(mN\) coordinates.
Before any further conjugation the block Schur pivot for group \(j\) is
\[
        S=\left(c^{1-1/m}K^{1/m}\right)^{(m)}\oplus D .
\]
In fact the preceding groups contain exactly the first \(j-1\) blocks of each copy, together with independent scalar entries.
Minimizing over these earlier coordinates in the Schur quadratic form acts separately on the copies and leaves \(D\) unchanged.
With \(\Delta=cI_{mr}\oplus D\) we have
\[
                      e^{-2T/m}\Delta\le S\le e^{2T/m}\Delta,        \tag{2}
\]
by the spectral bounds on \(K\) and \(c\).

Choose a real orthogonal matrix \(V\) of size \(N\) so that all scalar Schur pivots of \(V^*\Delta V\) equal
\[
                         g^2=(\det\Delta)^{1/N}.
\]
Indeed [the equal diagonal induction in C1682](Yin_C_A1682_v1.md#equal-diagonal-and-a-small-upper-triangular-perturbation) on \(\Delta^{1/2}\) gives a real upper triangular matrix with diagonal \(g\) after orthogonal changes on both sides.
Its Gram matrix is \(V^*\Delta V\), and each leading determinant is \(g^{2j}\) in size \(j\).

Conjugate every group internally by the same \(V\).
Eliminating all preceding groups gives \(V^* S V\) for the next group by unitary invariance of minimization over the preceding coordinates.
Eliminating any initial segment within this group then gives the corresponding pivot for the full ordering.
This follows by taking the two infima in succession in the same quadratic form.
By (2) and the minimum formula in C1687, every single coordinate pivot in the full order lies between \(e^{-2T/m}g^2 I\) and \(e^{2T/m}g^2 I\).
Here each coordinate still carries the group algebra.

### The geometric diagonal

Let \(J\) be the unitary implementing all the operations on \(M^{(m)}\), so the last matrix above is \(A=J^*M^{(m)}J\).
With \(D_l\) the geometric diagonal in size \(q\), [C1687 (3)](Yin_C_A1687_v1.md#statement) gives
\[
                  \|R_{D_l}(A)-\log(g)I\|< T/m+\epsilon/4.           \tag{3}
\]
For clarity, \(\theta=e^T/(e^l-1)\le 2e^{T-l}\).
Also
\[
             1+\log(1+9e^{2T+2(q-1)l})\le 4ql .
\]
Thus \(\theta<1/2\) and the error bound in C1687 is at most \(16q l e^{T-l}<\epsilon/4\), using \(l=10(1+T+\log(q/\epsilon))\) and \(l e^{-l/2}\le1\).

Set \(U=W^{(m)}J\), \(Y=U D_l U^*\).
By [C1689 (2)](Yin_C_A1689_v1.md#statement),
\(e^{-2\eta} A\le U^* H^{(mn)} U\le e^{2\eta} A\).
Congruence by \(D_l\) and monotonicity of the logarithm put the relative logarithm for this input within \(\eta\) in norm of \(R_{D_l}(A)\).
Thus \(R_Y(H^{(mn)})\) lies within strictly less than \(\eta+T/m+\epsilon/4\le\epsilon/2\) of \(\log(g)I\).
Its normalized trace equals \(\tfrac12\tau(\log H)\) by [C1681 (2)](Yin_C_A1681_v1.md#statement).
Taking the trace and using the triangle inequality gives (1).

In the real case reversing the geometric diagonal and conjugating back gives a real unitary carrying \(Y\) to \(e^{-(q-1)l}Y^{-1}\).
Apply [C1688 (1)](Yin_C_A1688_v1.md#statement) to the strict norm inequality.
The two limit blocks are unitarily conjugate to the original relative logarithm, so sufficiently close integral approximants work with the same tolerance.
The scaling assertion follows directly by taking logarithms.

## Current assessment

[Selected decision](#decision-reviewed-norm-approximation)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T14:39 |
| status | open |
| reason | The matrix functional calculus, the two stages of the Schur pivot argument, the quantitative approximation and the integral forms await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two-sided operator norm approximation of the scalar half trace logarithm with explicit amplification and spacing, and two integral variants for real inputs. |
| argument | [Argument](#argument) | Share one exceptional block equally with repeated scalar blocks in the Schur pivots, combine copies to make all groups identical, and use geometric separation. |
| dependency | [C1681](Yin_C_A1681_v1.md#decision-reviewed-relative-logarithm) | Monotonicity and normalized trace of the relative logarithm. |
| dependency | [C1682](Yin_C_A1682_v1.md#decision-reviewed-geometric-spacing) | Initial equal diagonal induction on a real positive scalar matrix. |
| dependency | [C1687](Yin_C_A1687_v1.md#decision-reviewed-block-pivots) | Pivot minimization and error estimate (3). |
| dependency | [C1688](Yin_C_A1688_v1.md#decision-reviewed-integral-shears) | Approximation by the two integral families. |
| dependency | [C1689](Yin_C_A1689_v1.md#decision-reviewed-bounded-remainder) | Multiplicative scalar approximation with repeated entries and one exceptional matrix. |

### Decision reviewed-norm-approximation

| Field | Value |
| --- | --- |
| date | 2026-12-24T14:42 |
| status | proved |
| reason | I accept the proof after verifying the geometric weights, the regrouping of the copies and the successive minima for both levels of the Schur pivots. The trace and both integral limits preserve the required scalar and accuracy. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two-sided operator norm approximation of the scalar half trace logarithm with explicit amplification and spacing, and two integral variants for real inputs. |
| argument | [Argument](#argument) | Share one exceptional block equally with repeated scalar blocks in the Schur pivots, combine copies to make all groups identical, and use geometric separation. |
| dependency | [C1681](Yin_C_A1681_v1.md#decision-reviewed-relative-logarithm) | Monotonicity and normalized trace of the relative logarithm. |
| dependency | [C1682](Yin_C_A1682_v1.md#decision-reviewed-geometric-spacing) | Initial equal diagonal induction on a real positive scalar matrix. |
| dependency | [C1687](Yin_C_A1687_v1.md#decision-reviewed-block-pivots) | Pivot minimization and error estimate (3). |
| dependency | [C1688](Yin_C_A1688_v1.md#decision-reviewed-integral-shears) | Approximation by the two integral families. |
| dependency | [C1689](Yin_C_A1689_v1.md#decision-reviewed-bounded-remainder) | Multiplicative scalar approximation with repeated entries and one exceptional matrix. |
| review | [R1650](../audits/reviews/Yin_R_A1650_v1.md#finding) | All assertions including the amplification, the explicit spacing and the real integral choices. |
