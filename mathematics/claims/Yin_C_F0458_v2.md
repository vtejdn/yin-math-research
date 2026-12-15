---
author: Yin
---

# The exceptional spectral levels for a skew phase with an independent deformation

<a id="statement"></a>
## Exclusion on a prescribed large part of a disk

Let \(Z\) be the [zero-diagonal Wigner sum](Yin_C_F0456_v1.md#statement), and fix independently of its inputs the data
\[
              X=Z+A+L,\qquad \|A\|\le C,\qquad
                     P=\operatorname{diag}(p_i),\quad |p_i|=1 ,
\]
meaning that \(A,L,P\) are the fixed data.
Write \(M=X-zI\) and use
\[
              E= Z^{\mathsf T} P + P Z,\qquad
              \mathcal E_n(p)=n^{-1}\mathbb E\|E\|_{\rm HS}^2
\]
under the original noise law.
Fix \(C,R<\infty\) positive.

There is \(\delta>0\), chosen **before** \(K\ge1\) and \(\omega>0\), with the following property when \(\operatorname{rank} L\le\delta n\).
Given \(K,\omega\) there are \(\xi,c>0\) and a Borel set \(\mathcal B\subset D_R=\{|z|<R\}\) determined by \(A,P\) and the fixed constants alone, of area at most \(\omega\), such that for all sufficiently large \(n\) with \(\mathcal E_n(p)\le\xi\), the following holds except with probability at most \(e^{-cn}\).
There are **no** \(z\in D_R\setminus\mathcal B,\ F\subset[n],\ |F|\le\delta n,\ y,w\in\mathbb C^n\) with, on \(I=F^c\),
\[
 \begin{split}
             &\|y_I\|=1,\qquad \max_{i\in I}|y_i|\le K/\sqrt n,\\
             &\|My\|+\|M^{\mathsf T} w\|+\|w_I-P_I y_I\|\le\xi .        \tag{1}
 \end{split}
\]
The probabilities and numerical bounds are uniform given the fixed data.
This replaces the [annulus test](Yin_C_F0443_v1.md#statement) for the [independent deformation question](../ledger/Yin_L_F0080_v10.md#deformation) in [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).

<a id="proof"></a>
## Finding a space without using an interior rectangle

Use the [translated rectangle test](Yin_C_F0456_v1.md#rectangle) with \(\beta=1/5,\ B=6\).
Take its dimension fraction \(\gamma>0\), and choose \(\delta<\min(\gamma/30,1/100)\).
Define
\[
              D(z)=A^{\mathsf T}P+PA-2zP=2P(A'-zI),\qquad
                         A'=(P^{-1}A^{\mathsf T}P+A)/2 .
\]
Take \(\mathcal B\) where more than \(\delta n\) singular values of \(D(z)\) are below \(\epsilon\), for sufficiently small fixed \(\epsilon>0\).
Indeed \(\|A'\|\le C\), and
\[
                 \int_{D_R}\sum_i\log^- s_i(D(z))\,d^2z\le C_R' n .
\]
The positive singular logs are bounded individually, and the determinant is a constant of modulus \(2^n\) times a monic polynomial up to sign, so each root costs at most the integral of \(\log^-|z|\) on the unit disk.
This proves the area assertion by taking \(\epsilon\) small depending on \(C,R,\omega,\delta\).
For a finite net of the good levels we can use a fixed fine grid on the whole disk enlarged by one, using only grid points \(z_*\) where at most \(\delta n\) singular values are below \(\epsilon/2\).
Each good point is within the mesh tolerance of such a point for tolerance \(\le\epsilon/4\).

Put \(Y=Z+A\).
Use the [clipping estimate (3)](Yin_C_F0443_v1.md#clipping) on \(E\), together with [leakage](Yin_C_F0399_v1.md#proof) for \(Z,Z^{\mathsf T}\).
We choose all tolerances below to be fixed, independent of the size.
In the clipping estimate take the column set \(J_0\) with variance sums greater than \(\sqrt\xi\), of size at most \(\sqrt\xi n\).
Enlarge \(F\) from a supposed solution by \(J_0\), continuing with the names \(F,I\).
Use \(\sqrt\xi\le\min(\delta,1/(8K^2))\).
Then \(|F|\le2\delta n\) and
\[
        f=y_I\text{ extended by zero},\qquad
                       7/8\le\|f\|^2\le1 .
\]
Also write \(w\) on \(I\) as \(P f\) plus an error extended by zero of norm at most \(\xi\).

Consider the sum \(P My+M^{\mathsf T}w\).
The contributions of the arbitrary coordinates on \(F\), including both spectral terms, and of \(L\) lie in
\[
             \mathcal H_F=\mathbb C^F+
               \operatorname{ran}(P Y_{:,F})+
               \operatorname{ran}((Y^{\mathsf T})_{:,F})+
               \operatorname{ran}(P L)+\operatorname{ran}L^{\mathsf T}.
\]
In fact, with \(y_F,w_F\) now extended by zero, the terms
\(-z(P y_F+w_F)\) require the first summand, since these coordinates have no norm bound.
The remaining columns from those sites use \(Y\) or its transpose, and all columns from \(L\) lie in the last two ranges.
Hence \(\dim\mathcal H_F\le3|F|+2\operatorname{rank}L\le8\delta n\).
The two principal terms on \(f\) are \(D(z)f+E f\).
Given any small \(\lambda>0\), take \(\xi\) small enough to obtain, for some \(J\) of size at most \(\delta n\),
\[
                   \operatorname{dist}(D(z)f,\mathcal H_F+\mathbb C^J)
                                                        \le\lambda .
\]
Indeed \(Ef\) has norm at most \(\lambda/4\) after erasing \(\delta n/2\) rows by clipping, and \(Z^{\mathsf T}\) on the error vector costs at most \(C_\delta \xi\) after erasing that many further rows.
The bounded shift there costs at most \((C+R)\xi\), and the residual sum has norm at most \(\xi\).
These uses are simultaneous by the two cited estimates with exponentially small failure.

Take the grid tolerance at most \(\min(\epsilon/4,\lambda)\).
For \(D(z_*)\) the distance is thus at most \(3\lambda\).
Write \(G\) for its inverse on singular values at least \(\epsilon/2\), zero on the rest, and \(V\) for the right singular space below \(\epsilon/2\).
Then \(f\) is within \(6\lambda/\epsilon\) of
\[
              \mathcal V=V+G(\mathcal H_F+\mathbb C^J),
                                          \qquad \dim\mathcal V\le10\delta n .
\]
For any fixed \(F,J,z_*\) this space is determined without the edges within \(I\).

<a id="test"></a>
## Testing the remaining equation

Select \(I_0\subset I\) of size \(\lfloor n/5\rfloor\) so that \(B_0=I\setminus I_0\) has \(\|f_{B_0}\|^2\ge1/2\), by taking the smallest coordinates on \(I_0\).
At least \(n/(4K^2)\) coordinates on \(B_0\) have modulus at least \(1/(2\sqrt n)\), by the cap.
Take \(v\in\mathcal V\) within \(6\lambda/\epsilon\) of \(f\).
For \(\lambda\) small enough this leaves at least \(n/(8K^2)\) coordinates of \(v\) there with modulus at least \(1/(4\sqrt n)\).

Use the test on the rectangle \(I_0,B_0\) with all pairs
\[
 \begin{split}
          u&=v_{B_0},\\
          w'&=(Y-z_* I_n)_{I_0,I_0}v_{I_0}
                  + A_{I_0,B_0}v_{B_0}+w_0,\qquad
          w_0\in\operatorname{ran}Y_{I_0,F}+(\operatorname{ran}L)_{I_0},
                      \qquad v\in\mathcal V .
 \end{split}
\]
For fixed labels the space uses none of the rectangle and has dimension at most \(13\delta n<\gamma n\).
The earlier calculation uses \(y\) on \(I\) only in forming \(f\).
Using the first residual on \(I_0\), take \(w_0=Y_{I_0,F}y_F+(Ly)_{I_0}\).
Thus \(Z_{I_0,B_0}u+w'\) has norm at most
\[
                     \xi+\lambda+C''(6\lambda/\epsilon)
\]
off at most \(n/20\) rows, using leakage on \(v_I-f_I\) and the bound on \(A-z_*I_n\).
The rectangle threshold \(h>0\) is fixed by the two counts and \(\gamma\) before \(\lambda\).
Take \(\lambda\), then \(\xi\), small enough that fewer than \(n/40\) remaining coordinates can exceed \(h/\sqrt n\).
This supplies the forbidden rectangle test on at least half the rows for large \(n\).

For fixed labels apply the probability estimate before any other restrictions on the noise.
There are at most \(6^n\) labels from the partition \(F,I_0,B_0\) and the extra subset \(J\), and a bounded number of grid points.
The union bound and the exceptional estimates for clipping and leakage prove (1)'s exclusion.
The choices of the grid and the bad set use no realized noise.

## Current assessment

[Selected decision](#decision-phase-reviewed)

## Assessment history

### Decision phase-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T21:53 |
| status | open |
| reason | This argument includes the coordinate axes of the discarded set to absorb the unrestricted spectral terms. The test space still fits under the dimension bound. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Exclusion](#statement) | Closeness to a skew phase is incompatible with opposite near kernels off a deterministic set of arbitrarily small area. |
| argument | [A frozen test space](#proof) | Monicity of the symmetrized drift, erased axes including their spectral terms and inversion with a fixed cutoff. |
| support | [Independent test](#test) | Dimension, leakage, simultaneous probability and ordering of parameters. |
| dependency | [Zero-diagonal Wigner sum](Yin_C_F0456_v1.md#statement) | Noise with centered strict upper entries, variance normalization and independent colors. |
| dependency | [Annulus test](Yin_C_F0443_v1.md#statement) | Earlier phase obstruction and formulation with a cap after erasure. |
| dependency | [Independent deformation question](../ledger/Yin_L_F0080_v10.md#deformation) | Conditional deformation route. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scalar Brown objective. |
| dependency | [Translated rectangle test](Yin_C_F0456_v1.md#rectangle) | Uniform dimension before the cap and testing on the cross entries. |
| dependency | [Clipping estimate (3)](Yin_C_F0443_v1.md#clipping) | Skew defect clipping with deletion of columns of large variance. |
| dependency | [Leakage](Yin_C_F0399_v1.md#proof) | Uniform bound off a fixed small fraction of rows. |

### Decision phase-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T21:57 |
| status | proved |
| reason | The enlarged exceptional space absorbs the unbounded spectral terms. Its dimension still permits the independent rectangular test. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Exclusion](#statement) | Closeness to a skew phase is incompatible with opposite near kernels off a deterministic set of arbitrarily small area. |
| argument | [A frozen test space](#proof) | Monicity of the symmetrized drift, erased axes including their spectral terms and inversion with a fixed cutoff. |
| support | [Independent test](#test) | Dimension, leakage, simultaneous probability and ordering of parameters. |
| dependency | [Zero-diagonal Wigner sum](Yin_C_F0456_v1.md#statement) | Noise with centered strict upper entries, variance normalization and independent colors. |
| dependency | [Annulus test](Yin_C_F0443_v1.md#statement) | Earlier phase obstruction and formulation with a cap after erasure. |
| dependency | [Independent deformation question](../ledger/Yin_L_F0080_v10.md#deformation) | Conditional deformation route. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scalar Brown objective. |
| dependency | [Translated rectangle test](Yin_C_F0456_v1.md#rectangle) | Uniform dimension before the cap and testing on the cross entries. |
| dependency | [Clipping estimate (3)](Yin_C_F0443_v1.md#clipping) | Skew defect clipping with deletion of columns of large variance. |
| dependency | [Leakage](Yin_C_F0399_v1.md#proof) | Uniform bound off a fixed small fraction of rows. |
| review | [Independent review](../audits/reviews/Yin_R_F0462_v2.md#finding) | The entire proof with the repaired space, the 13-fold dimension allowance and the conditional exceptional area. |
