---
author: Yin
---

# Finite heat slack and joint Gram bounds on a common centralizer window

## Statement

Use the actual affine pencils, anchors, heat scale, common finite window and central coefficient tests of [C_A0369 v1](Yin_C_A0369_v1.md#a-finite-upper-bound-from-the-two-opposing-rows).
The common window contains both complete finite heat-diagonal supports.
Keep both off-diagonal affine identities whenever their error bounds are used.
Then, with the notation specified in the argument and \(\varepsilon_n=(1-\|AA^*\|/L)^{2n}\),
\[
 p_n+\varepsilon_n\tau(A_C+B_C)-\varepsilon_n^2\le\tau(A_CB_C)\le U(1_C),
\]
so the final finite heat test has slack at least \(\varepsilon_n^2>0\).
For the finite projections in that window, \(\alpha=\|F_1RF_2\|=1\) exactly when their three ranges have a nonzero common vector.
If \(R(M_1^*M_1+M_2^*M_2)R\ge\kappa R\), then
\[
 \kappa\alpha^2\le (\sigma_1+\sqrt{1-\alpha^2})^2+(\sigma_2+\sqrt{1-\alpha^2})^2.
\]
The right regular rank increment alone does not provide a uniform positive lower bound for this Gram quantity: the explicit two-by-three group-ring matrix over \(\mathbb Z\) in the argument has increment one and a limiting Gram scalar with zero kernel but no spectral gap.
Its consecutive-window least eigenvalues have the stated upper bound tending to zero.
No assertion here excludes a complete traceless system or replaces the need to use the other affine identities.

## Argument

### Inputs and the question that was tested

Use the notation of [C_A0369](../claims/Yin_C_A0369_v1.md#a-finite-upper-bound-from-the-two-opposing-rows).
The adapted anchors are distinct coordinate vectors.
Write \(P_{2n}=(I-AA^*/L)^{2n}\), \(Q_n=(I-B^*B/L)^n\), \(d_i=e_i^*P_{2n}e_i\), and \(y_j=e_j^*Q_n\).
Choose a common finite window \(W\) containing both entire Fourier supports of \(d_1,d_2\), so \(x_i=\widehat d_i\) on \(W\) and both tail errors vanish.
For \(C=J\cap C_G(h)\), let \(R\) denote the coordinate projection onto \(W\cap C\).
The finite test at \(\lambda=1\) is
\[
 p_n\le U(1_C),\qquad
 p_n=\sum_{\ell=1}^m|\tau(f_\ell^*b h^{-1})|^2,\qquad
 U(1_C)=\alpha\|x_1\|_2\|x_2\|_2+s_1\|x_2\|_2+s_2\|x_1\|_2,
\]
where \(b=e_1^*P_{2n}e_2\), \(\alpha=\|F_1RF_2\|\), \(F_i=1_{[0,\sigma_i^2]}(M_i^*M_i)\), and \(s_i=\min\{\|x_i\|_2,\delta_{i,3-i}/\sigma_i\}\).
The \(f_\ell\) are the same bounded central orthonormal coefficients as in C_A0369.
The question was whether equality at a finite heat order or maximal principal angle forces a new group relation.
These are different equality questions.

### Strict finite heat slack

Put
\[
 \varepsilon_n=\left(1-\|AA^*\|/L\right)^{2n}>0,\qquad
 A_C=E_C(d_1),\quad B_C=E_C(d_2),\quad
 \beta_n=\tau(A_CB_C).
\]
Then
\[
 \boxed{\quad
 p_n+\varepsilon_n\tau(A_C+B_C)-\varepsilon_n^2
       \le \beta_n\le U(1_C).
 \quad}                                                     \tag{1}
\]
In particular \(U(1_C)-p_n\ge\varepsilon_n^2>0\).

Indeed \(P_{2n}\ge\varepsilon_n I\).
Its two-anchor compression, conjugated by \(\operatorname{diag}(1,h)\), therefore remains at least \(\varepsilon_n I_2\).
Because \(h\) commutes with every element of \(C\), the subgroup expectation of its lower diagonal is \(B_C\).
Subtract \(\varepsilon_n I_2\), then apply the central-coefficient estimate (3) of [C_A0369](../claims/Yin_C_A0369_v1.md#several-open-coefficients-against-the-same-negative-sum) to the resulting positive block.
Its off-diagonal entry is unchanged, so
\[
 p_n\le\tau((A_C-\varepsilon_n)(B_C-\varepsilon_n))
      =\beta_n-\varepsilon_n\tau(A_C+B_C)+\varepsilon_n^2.
\]
Both \(A_C\) and \(B_C\) are at least \(\varepsilon_n\), giving the final positive slack.
The other inequality in (1) is the common-window estimate applied to the nonnegative centralizer pairing \(\beta_n\).

This argument applies to any group and does not use either rank increment or the diagonal affine identity.
Consequently exact equality in the full finite inequality cannot supply a new torsion-free structural restriction.
A hypothetical complete system also satisfies its strict version.
The estimate is a lower bound on slack, whereas a contradiction would require an upper bound smaller than a positive required coefficient.
The displayed lower bound tends to zero exponentially unless \(A=0\), so it gives no uniform separation at the projection limit.

The existing [limiting centralizer equality argument](../claims/Yin_C_A0366_v1.md#what-equality-at-a-nonzero-open-coefficient-forces) has a different scope.
It assumes equality for a limiting block and derives an inversion subgroup.
That result is not replaced or strengthened merely by (1).

### Exact maximal-angle criterion

For arbitrary finite-dimensional orthogonal projections \(F_1,F_2,R\),
\[
 \|F_1RF_2\|=1
 \quad\Longleftrightarrow\quad
 \operatorname{Ran}F_1\cap\operatorname{Ran}F_2\cap
 \operatorname{Ran}R\ne\{0\}.                               \tag{2}
\]
For the forward direction choose a unit vector attaining the norm, which exists in finite dimension.
The contractions in
\[
 \|F_1RF_2v\|\le\|RF_2v\|\le\|F_2v\|\le\|v\|
\]
all preserve its norm.
Equality for an orthogonal projection means that the vector lies in its range.
Thus the same vector lies in all three ranges.
Conversely a common unit vector is fixed by the product.

In the actual window this means a single coefficient vector supported on \(C\) lies in both low singular subspaces.
It does not mean that either off-diagonal product vanishes, and it does not imply equality in (1).
In particular excluding angle one would not by itself prove \(p_n>U(1_C)\).
The size of the strict angle, the coefficient norms and both \(s_i\) still matter.

### A joint Gram bound for the angle

Let
\[
 q_j=y_jy_j^*=e_j^*Q_{2n}e_j,\qquad
 G_i=M_i^*M_i.
\]
For a scalar vector \(\xi\) supported in \(W\), traciality gives
\[
 \|M_i\xi\|_2^2
   =\sum_k\tau(y_{3-i,k}^*\xi^*\xi y_{3-i,k})
   =\tau(\xi^*\xi q_{3-i}).
\]
Hence \(G_i\) is the compression to \(W\) of right multiplication by \(q_{3-i}\).
Each \(G_i\) is a positive contraction.
On \(\operatorname{Ran}R\), suppose
\[
 R(G_1+G_2)R\ge\kappa R.                                    \tag{3}
\]
For \(W\cap C=\varnothing\) the angle is already zero.
Otherwise one can take the least eigenvalue of this finite compression as \(\kappa\).
Then
\[
 \boxed{\quad
 \kappa\alpha^2
   \le(\sigma_1+\sqrt{1-\alpha^2})^2
     +(\sigma_2+\sqrt{1-\alpha^2})^2.
 \quad}                                                     \tag{4}
\]
In particular \(\kappa>\sigma_1^2+\sigma_2^2\) forces \(\alpha<1\).

When \(\alpha>0\), choose a unit \(v\in\operatorname{Ran}F_2\) with \(\|F_1Rv\|=\alpha\), and put \(z=Rv\).
Then \(\|z\|\ge\alpha\), \(\|v-z\|\le\sqrt{1-\alpha^2}\), and \(\|(I-F_1)z\|\le\sqrt{1-\alpha^2}\).
Using \(\|M_i\|\le1\) and \(\|M_iF_i\|\le\sigma_i\), we obtain
\[
 \|M_1z\|\le\sigma_1+\sqrt{1-\alpha^2},\qquad
 \|M_2z\|\le\sigma_2+\sqrt{1-\alpha^2}.
\]
Adding their squares and applying (3) proves (4).
For \(\alpha=0\) the inequality is immediate.

A convenient explicit consequence follows by writing \(S=\sigma_1+\sigma_2\) and \(D=\sigma_1^2+\sigma_2^2\).
If \(\kappa>D\), let
\[
 r_*=\frac{\sqrt{S^2+(\kappa+2)(\kappa-D)}-S}{\kappa+2}.
\]
Equation (4) implies \(\sqrt{1-\alpha^2}\ge r_*\), so \(\alpha\le\sqrt{1-r_*^2}<1\).
This is a finite computable sufficient angle estimate, not a proof that its constants produce an exclusion.

At each finite heat order, positivity alone gives
\[
 q_1+q_2\ge 2(1-\|B^*B\|/L)^{2n},
\]
so (3) always has an exponentially small lower bound.
This does not control the errors \(\delta_{ij}/\sigma_i\).
A structural improvement must compare the joint Gram on the relevant coefficient vectors with those errors, rather than only assert a positive eigenvalue.

### The right rank increment does not supply a spectral gap

Let \(Q\) be the limiting projection onto \(\ker B\), and use the same two coordinate rows \(\beta_1,\beta_2\) as in C_A0358.
The second regular rank increment is exactly
\[
 \operatorname{rk}_G[\beta_1Q\ \beta_2Q]=1.
\]
Thus the positive scalar
\[
 q_\infty=\beta_1Q\beta_1^*+\beta_2Q\beta_2^*
\]
has zero kernel.
This states affiliated invertibility, not bounded invertibility.
Its subgroup expectation \(E_C(q_\infty)\) also has zero kernel.
Indeed, for its kernel projection \(e\in\mathcal N(C)\), faithfulness gives
\[
 0=\tau(eE_C(q_\infty)e)=\tau(eq_\infty e)
   =\|q_\infty^{1/2}e\|_2^2,
\]
so \(e=0\).

There is an explicit torsion-free example showing the absence of a gap from this rank condition alone.
Take \(G=\mathbb Z\), write \(z\) for its canonical unitary, and put \(a=z-1\).
Set
\[
 B=\begin{pmatrix}1&0&-a\\0&1&-a\end{pmatrix},\qquad
 w=(a,a,1)^{\mathsf T},\qquad
 Q=w(1+2a^*a)^{-1}w^*.
\]
The two rows of \(B\) are onto because of their first two constant columns, and \(\ker B=\operatorname{Ran}w\).
Consequently \(Q\) is exactly its kernel projection.
For \(\beta_1=e_1^*,\beta_2=e_2^*\),
\[
 q_\infty=\frac{2|z-1|^2}{1+2|z-1|^2}.
\]
It is positive almost everywhere on the Haar circle, hence has zero regular kernel, but approaches zero at \(z=1\).
The right rank increment is therefore one although \(q_\infty\) has no bounded inverse.

For the consecutive window \(W_N=\{1,z,\ldots,z^{N-1}\}\), use \(C=G\).
Since \(q_\infty\le2(2-z-z^{-1})\), the least eigenvalue of its window compression is at most
\[
 8\sin^2\left(\frac{\pi}{2(N+1)}\right).
\]
To see this, take the normalized vector with coefficients \(\sin(j\pi/(N+1))\), \(1\le j\le N\).
The compression of \(2-z-z^{-1}\) is the path Laplacian with Dirichlet endpoints, and direct substitution gives its eigenvalue \(4\sin^2(\pi/(2(N+1)))\).
Thus the finite joint Gram constants need not stay uniformly positive as the window grows.

This example establishes only the insufficiency of the right rank increment as a coercivity input.
It supplies neither a left pencil satisfying the three constant identities nor a complete traceless system.
It is not a counterexample to A0001.

### Consequence for the current investigation

Exact equality in the full finite test is unavailable for an elementary positivity reason.
Maximal angle is instead the common low-vector condition (2), and its exclusion does not yield the numerical contradiction needed by itself.
The joint Gram estimate (4) identifies one usable sufficient input, but the right full-rank condition does not give its necessary scale.

The first unsupported step is a lower bound, or a more directed substitute for (3), derived using the same left pencil and all three affine identities and strong enough relative to the actual heat errors and the required open coefficient.
The group-ring support and canonical trace must be retained in that step.
An estimate using only right rank, finite-dimensional positivity and existence of a positive window eigenvalue cannot complete it.
The next useful question concerns near-saturation with these rates or a structural restriction on the actual vectors \(x_i\), rather than exact finite saturation or a uniform angle assertion without error control.


## Assessment history

### Decision candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T17:42 |
| status | open |
| reason | The fixed candidate argument is retained for separate proof inspection; no acceptance is selected yet. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The precise conditional estimates and exclusions above. |
| argument | [Argument](#argument) | The complete candidate derivations and their scope limitations. |

### Decision reviewed-heat-window

| Field | Value |
| --- | --- |
| date | 2026-12-01T17:49 |
| status | proved |
| reason | Independent review verifies the finite heat slack, conditional Gram bound and the precise limitation of the right-rank input. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The entire stated result, including its hypotheses and scope limits. |
| argument | [Argument](#argument) | The complete derivations and examples in this fixed version. |
| review | [Independent whole-argument finding](../audits/reviews/Yin_R_A0249_v1.md#finite-heat-slack-and-joint-gram-bounds) | Exact statement, entire argument and necessary dependency interfaces. |

## Current assessment

[Selected decision](#decision-reviewed-heat-window)
