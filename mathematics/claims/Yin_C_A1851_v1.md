---
author: Yin
---

# Uniform tests for an omitted logarithm using only injective matrices of known determinant

For a fixed matrix size and a bound on the coefficient sum, one can test the lower bound on omitted-zero logarithms by subtracting an explicit inverse square contribution from second moments.
The matrices in this test are integral, injective and of known determinant.
The error is uniform over the groups and over inputs with a kernel.
On a fixed finitely presented torsion-free group these second moments without any kernel correction can grow superlinearly at bounded row and column cost.

I obtained the estimates on 25 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
They use [the uniform recovery theorem of C1850](Yin_C_A1850_v1.md#statement) and [the sparse inputs of C1620](Yin_C_A1620_v1.md#statement).

## Statement

Let \(B\) be an integral group ring matrix with \(n\ge1\) columns on a discrete group \(G\).
Use the group trace summed on matrix diagonals, denoted by \({\rm Tr}\), and let
\[
  \mathcal P_G(B)=\int_{(0,\infty)}\log y\,d\mu_{|B|}(y)
\]
for the corresponding spectral measure.
Take an integer \(D\ge1\) with \(D\ge\|B\|^2\), and on \(G\times\mathcal B\) use the lamps and shift of [C1847](Yin_C_A1847_v1.md#statement) in one copy of its metabelian factor.
Write \(x\) for its lamp at zero and put
\[
     Z=2D I_n-(2D I_n-B^*B)(1-x)U,\qquad
     W=(-\log(|Z|/(2D)))_+ .
\]
Then \(Z\) is injective with \({\rm Tr}\log|Z|=n\log(2D)\).
Let
\[
  F_Z(t)={\rm Tr}\,\mathbf1_{[0,2D e^{-t}]}(|Z|),\qquad
  v=\pi^2/12,\qquad d=\frac{2}{v}\lim_{t\to\infty}t^2 F_Z(t).
\]
The limit exists and \(d={\rm Tr}\,\mathbf1_{\{0\}}(|B|)\).
Uniformly,
\[
           F_Z(t)\le C n/t^2\qquad(t\ge1).
\]
Set
\[
     R_Z(T)={\rm Tr}\big[(W\wedge T)^2\big]-vd\log T,\qquad T\ge2.
\]
There are absolute constants such that
\[
 \left|R_Z(T)-
       v\int_{(0,\sqrt D]}
           \min\{\log T,\log(D/y^2)\}\,d\mu_{|B|}(y)\right|
                  \le C n.                                         \tag{1}
\]
The limit \(R_Z(\infty)\) exists in \(\mathbb R\cup\{+\infty\}\), and
\[
       R_Z(\infty)=v\big((n-d)\log D-2\mathcal P_G(B)\big)+O(n).       \tag{2}
\]
Here infinite sides occur simultaneously.
When \(B\) is injective, this tests the actual second moment, with \(d=0\).

For every collection of inputs with bounded column count and common \(D\), a uniform finite lower bound on \(\mathcal P_G(B)\) is equivalent to a uniform finite upper bound on \(R_Z(T)\) for all \(T\ge2\).
In particular one can test every integral word template on torsion-free groups using just one corresponding template on the direct products, and the same holds with a fixed input group.
The equivalence also compares bounds for varying size at fixed \(D\), up to a linear term.

### Sparse examples

For every \(0<\theta<1\) set
\[
             \gamma=7\cdot10^{-7}
                     \min\{\theta,(1-\theta)/203.45\}.
\]
There is one fixed finitely presented torsion-free group, with a fixed finite set of allowed labels, on which for every sufficiently large \(n\) we can take \(D=9\) and a boundedly invertible \(B\) giving
\[
 \begin{split}
  c n^{1+\gamma}
     &\le {\rm Tr}\big[(W\wedge \exp(c_1 n^\theta))^2\big]
                    \le {\rm Tr}\,W^2<\infty,\\
       t^2 F_Z(t)&\ge c n^{1-\theta+\gamma}
                  \quad (T_0\le t\le \exp(c_1 n^\theta)).             \tag{3}
 \end{split}
\]
All row and column sums of absolute coefficients of \(Z\) are at most \(72\).
The constants \(c,c_1>0,\ T_0\ge2\) are independent of \(n\).
The normalized tail coefficient in (1) of C1850 tends to zero for each such \(Z\) as \(t\to\infty\).

## Argument

Take \(A=B^*B/D,\ \lambda=1/2\) in C1850.
Then \(Y_\lambda(A)=Z/(2D)\).
The moving lamp of [C1030](Yin_C_A1030_v1.md#keeping-one-auxiliary-presentation) gives the needed copy of \(\mathbb Z\wr\mathbb Z\) with the regular trace by right coset decomposition.
The direct product preserves torsion-freeness and finite presentability whenever present.
The log determinant, injectivity, limit and uniform bound follow from C1850 (1) and (5).
By [C1849 (1)](Yin_C_A1849_v1.md#statement) integrated against \(2t\,dt\),
\[
                  m(0,T)=v\log T+c_0+o(1),\qquad m(1/2,\infty)<\infty
\]
in the notation of C1850, with \(c_0\) a finite constant.
Indeed the mass error times \(t\) is integrable at infinity and the contribution through \(t=2\) is bounded.
Apply C1850 (2)–(3) with \(s=T/2\), changing \(\log(T/2)\) to \(\log T\) at cost at most \(\log 2\) per unit mass in the minimum.
The spectral substitution \(u=y^2/D\) gives (1).
The convergence assertion at fixed \(\lambda\) of C1850 gives existence of the stated limit after the scalar terms just computed.
Then (2) follows by monotone convergence in the integral of (1).

This proves the uniform equivalence, since \((n-d)\log D\) is between zero and \(n\log D\).
For a formal template with total absolute coefficient sum \(r\), take \(D=\max(1,r^2)\).
The displayed formula for \(Z\) is a fixed integral template on extending the labels by \(x,U\) on their prescribed direct factor.
For any bound on \(n,r\), the same choice using the bound on \(r\) works throughout.

For (3) take the fixed finitely presented torsion-free \(J\) and square pencils \(B\) of C1620 (2), and use \(J\times\mathcal B\).
All singular values are at most three, every row and column has absolute coefficient sum at most three and
\[
           \mu_{|B|}((0,e^{-c_2 n^\theta}])\ge c_2 n^{1-\theta+\gamma}
\]
for a fixed \(c_2>0\).
The row and column bound on \(B^*B\) is nine by multiplication, so the bound on \(Z\) is \(18+2(18+9)=72\).
All labels used for its entries lie in a fixed finite set of products of the input labels, their inverses, and the two new letters.

Take \(c_1=c_2\).
On the small singular interval just found, \(a=y^2/18\) satisfies \(at\le1\) throughout the range of (3).
By C1849 (1) the fiber contribution \(t^2F_a(t)\) is at least \(\Psi(1)/2>0\) for \(t\ge T_0\) and \(at\le1\), with an absolute \(T_0\).
Integrating over just this part proves the second line of (3).
Integrating that bound against \(2\,dt/t\) over the indicated range gives the first lower bound.
Since each \(B\) is boundedly invertible, \(d=0\) and (2) gives finiteness of the full second moment.
The limit in the statement follows again from (1) of C1850.

## Current assessment

[Selected decision](#decision-reviewed-uniform-moments)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T03:26 |
| status | open |
| reason | The normalization, uniform comparison and sparse family await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform determinant tests from second moments after a kernel correction, with fixed-label superlinear examples. |
| argument | [Argument](#argument) | Apply the profile to a normalized Gram matrix, recover its logarithm and integrate a sparse family at long depths. |
| dependency | [C1850](Yin_C_A1850_v1.md#decision-initial) | Recovery by the coefficient at infinity and subtraction of the two scalar terms. |
| dependency | [C1849](Yin_C_A1849_v1.md#decision-reviewed-uniform-lamp) | Integrated error and positive fiber bound through the drift scale. |
| dependency | [C1030](Yin_C_A1030_v1.md#decision-reviewed-fixed-enlargement) | The torsion-free metabelian presentation and its lamp subgroup. |
| dependency | [C1620](Yin_C_A1620_v1.md#decision-reviewed-weighted-inverses) | Equation (2), fixed group, fixed labels, sparse bounds and bounded invertibility. |
| support | [C1847](Yin_C_A1847_v1.md#decision-reviewed-metabelian-thresholds) | Convention for the metabelian factor. |

### Decision reviewed-uniform-moments

| Field | Value |
| --- | --- |
| date | 2026-12-25T03:30 |
| status | proved |
| reason | I accept the proof. The two scalar terms have finite limits after the stated correction, and the sparse lower bound holds on a long enough interval to give superlinear growth. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform determinant tests from second moments after a kernel correction, with fixed-label superlinear examples. |
| argument | [Argument](#argument) | Apply the profile to a normalized Gram matrix, recover its logarithm and integrate a sparse family at long depths. |
| dependency | [C1850](Yin_C_A1850_v1.md#decision-reviewed-log-recovery) | Recovery by the coefficient at infinity and subtraction of the two scalar terms. |
| dependency | [C1849](Yin_C_A1849_v1.md#decision-reviewed-uniform-lamp) | Integrated error and positive fiber bound through the drift scale. |
| dependency | [C1030](Yin_C_A1030_v1.md#decision-reviewed-fixed-enlargement) | The torsion-free metabelian presentation and its lamp subgroup. |
| dependency | [C1620](Yin_C_A1620_v1.md#decision-reviewed-weighted-inverses) | Equation (2), fixed group, fixed labels, sparse bounds and bounded invertibility. |
| support | [C1847](Yin_C_A1847_v1.md#decision-reviewed-metabelian-thresholds) | Convention for the metabelian factor. |
| review | [R1814](../audits/reviews/Yin_R_A1814_v1.md#finding) | Independent inspection of the full test, the equivalence and the sparse examples. |
