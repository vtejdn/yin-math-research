---
author: Yin
---

# Two measures of nonorthogonality from the same regularization

The [Borel calculus test](../tasks/Yin_T_A0009_v1.md#flexible-milestones) has a scalar upper bound from the second derivative in the regularization parameter.
For bounded similarities to normal operators we compute both limiting measures, including on continuous spectrum.
An example separates this scalar bound from existence of a finite-variation calculus.

## Statement

### Two densities

Let \(X\) belong to a finite von Neumann algebra \((\mathcal M,\tau)\) with faithful normal tracial state.
For \(D=z-X,\ H=D^*D+uI,\ K=DD^*+uI\) with \(u>0\) put
\[
  d\alpha_u(z)=\frac u\pi\|H^{-1}K^{-1}\|_1\,dA(z),\qquad
  d\beta_u(z)=\frac u\pi \tau(H^{-2})\,dA(z)
\]
with planar area \(dA\).
Their masses are \(a_u,N_u\), respectively.
Let \(v\) be the minimum cost of a tracial \(L^2\) similarity to a bounded normal operator in [C860](Yin_C_A0860_v1.md#two-tests-on-the-regularized-inverse), with value \(+\infty\) in the absence of such a similarity.
Then
\[
                1\le v\le\liminf_{u\downarrow0} a_u
                         \le\liminf_{u\downarrow0} \sqrt{N_u},
                  \qquad a_u^2\le N_u .                              \tag{1}
\]
If \(X=S Z S^{-1}\) with \(Z\) normal and \(S\) boundedly invertible in \(\mathcal M\), then at every scale
\[
                         N_u\le\|S\|^2\|S^{-1}\|^2 .                  \tag{2}
\]

### Limits at bounded similarities

Keep the bounded similarity hypothesis.
Write \(P\) for the orthogonal spectral measure of \(Z\), \(\mathcal B\) for its commutant inside \(\mathcal M\), and \(\Phi=E_{\mathcal B}\) for the trace-preserving expectation.
One can replace \(S\) by \(S L\) for a boundedly invertible \(L\in\mathcal B\) so that, writing \(G=S^*S\) after this replacement,
\[
                     \Phi(G)=\Phi(G^{-1})=Y\ge I .
\]
Then the following weak limits hold against all bounded continuous functions \(f\) on the plane.
\[
 \begin{split}
         \lim_{u\downarrow0}\int f\,d\alpha_u
             &=\tau(Y f(Z))
               =\int f\,d|E|,\\
         \lim_{u\downarrow0}\int f\,d\beta_u
             &=\tau(Y^2 f(Z)).
 \end{split}                                                          \tag{3}
\]
Here \(E(B)=S P(B) S^{-1}\) and \(|E|\) denotes its trace norm variation measure.
In particular \(v=\tau(Y)\) and \(\lim N_u=\tau(Y^2)\).
The inverse of the balanced \(S\) attains the minimum.
The difference \(\lim N_u-v^2\) is the tracial variance of \(Y\).

In a normalized \(d\)-by-\(d\) matrix algebra, a diagonalizable matrix therefore gives
\[
                  v=\frac1d\sum_\lambda\|E_\lambda\|_{\mathrm{S}_1},
       \qquad \lim_{u\downarrow0} N_u
                    =\frac1d\sum_\lambda\|E_\lambda\|_{\mathrm{S}_2}^2,      \tag{4}
\]
using ordinary unnormalized Schatten norms of the spectral idempotents.
For a nondiagonalizable matrix \(a_u\to\infty\).
In a finite tracial algebra there are bounded \(X\) with \(a_u\to v<\infty\), \(N_u\to\infty\) and an unbounded spectral idempotent.
In particular the scalar bound in [C860, (5)](Yin_C_A0860_v1.md#consequences-at-all-matrix-levels) is sufficient and can fail for a represented operator.

## Argument

### Bounds at fixed scale

For positive \(A=H^{-1},B=K^{-1}\), polar duality and two applications of Cauchy–Schwarz give
\[
        \|AB\|_1\le
           \tau(AB)^{1/2}\tau(A^2)^{1/4}\tau(B^2)^{1/4}.
\]
Indeed for a contraction \(V\) factor the trace of \(VAB\) by pairing \(A^{1/2}B^{1/2}\) with \(B^{1/2}V A^{1/2}\).
The second squared norm is \(\tau(A V^* B V)\le\|A\|_2\|B\|_2\).
Use equality of the two traces of squares \(\tau(A^2)=\tau(B^2)\) and integrate in \(z\).
The positive scalar density \((u/\pi)\tau(AB)\) has mass one by [C860](Yin_C_A0860_v1.md#differentiation-and-inverse-integrability).
This gives \(a_u^2\le N_u\) and (1) follows from that claim.

Let \(\kappa=\|S\|\|S^{-1}\|\).
The singular counts above \(s>0\) for \(z-X\) dominate those above \(\kappa s\) for \(z-Z\) by applying the [large singular subspace comparison](Yin_C_A0851_v1.md#from-full-affine-matrices-to-arbitrary-fixed-ranks) to \(S^{-1}(z-X)S\).
Since the total traces agree, integrating the decreasing scalar multiplier gives
\[
              \tau(H^{-2})
                   \le\tau\big((|z-Z|^2/\kappa^2+uI)^{-2}\big).
\]
Integrate the normal side on the plane by scalar spectral calculus and change variables by \(\kappa\) about each spectral point.
The result is (2).

### Preparing the metric

Write \(G_0=\Phi(S^*S)\), \(G_1=\Phi((S^*S)^{-1})\) before changing \(S\).
Both are positive boundedly invertible.
The operator
\[
              A=G_1^{-1/2}(G_1^{1/2}G_0 G_1^{1/2})^{1/2}G_1^{-1/2}
\]
solves \(A G_1 A=G_0\).
Use \(L=A^{-1/2}\).
Bimodularity gives the two equal expectations, and \(G+G^{-1}\ge2I\) gives \(Y\ge I\).

For a finite Borel partition write \(p_i=P(B_i)\).
The nonzero singular values in the sense of the tracial distribution of \(S p_i S^{-1}\) are those, off zero, of
\[
                (p_i G p_i)^{1/2}(p_i G^{-1} p_i)^{1/2}.
\]
Indeed the polar factors of \(S p_i\) and \(p_i S^{-1}\) on the two outside sides are respectively an isometry out of and a coisometry onto \(p_i\).
The tracial singular law off zero is preserved under these two partial isometries.
The sums \(G_\pi'=\sum p_i G p_i\) and \(H_\pi'=\sum p_i G^{-1}p_i\) converge in \(L^2\) to \(Y\).
To see this, the block maps are orthogonal projections on \(L^2\) onto the commutants of the finite partitions in that Hilbert space.
Under refinement the ranges decrease.
The projection limits are the projections onto the intersection by the Pythagorean identity for nested subspaces.
For bounded inputs the limits remain bounded with the same norm bound by weak-star compactness and trace pairing.
They commute with every spectral projection, hence are the conditional expectations by pairing against \(\mathcal B\).
This is the orthogonal projection convention in [C848](Yin_C_A0848_v1.md#localization-in-the-abelian-corner).

Uniform norm bounds and polynomial approximation of the square root now give
\[
 v_\pi(E)=\|(G_\pi')^{1/2}(H_\pi')^{1/2}\|_1\longrightarrow\tau(Y).
\]
By [C859](Yin_C_A0859_v1.md#the-unique-positive-metric) and the uniqueness in C860 this is \(v\).
Also for every Borel \(B\),
\[
       \|E(B)\|_1\le\|S P(B)\|_2\|P(B)S^{-1}\|_2
                     =\tau(P(B)Y).
\]
Taking partitions on each set gives domination of \(|E|\), and equal total masses give equality.
The product of the two \(L^2\) norms of the balanced \(S,S^{-1}\) is \(\tau(Y)\), proving attainment.

### An integrated localization estimate

Put \(d=(z-Z)/\sqrt u\), \(P_z=(I+d^*d)^{-1/2}\) and \(d\gamma_u(z)=dA(z)/(\pi u)\).
For bounded \(B\in\mathcal M\),
\[
         \int\|P_z B P_z\|_2^2\,d\gamma_u(z)
                         \longrightarrow\|\Phi(B)\|_2^2 .             \tag{5}
\]
Indeed take the joint spectral measure of left and right multiplication by \(Z\) on the vector \(B\) in \(L^2(\mathcal M)\).
The two multiplications are commuting normal operators, commuting also with one another's adjoints.
The integrand is the vector integral at spectral values \(a,b\) of
\[
           (1+|z-a|^2/u)^{-1}(1+|z-b|^2/u)^{-1}.
\]
After integration in \(z\) this is the pairing of the function
\((1+|z|^2)^{-1}\) with a translate by \((a-b)/\sqrt u\) for area divided by \(\pi\).
That function has squared norm one.
The pairing tends to zero when \(a\ne b\) by approximating the function in \(L^2\) by bounded functions of bounded support.
Dominated convergence leaves the mass on the diagonal.
Its projection on the tracial Hilbert space is projection onto the common commutant of the real and imaginary parts, which gives \(\Phi\) on bounded elements by [C848](Yin_C_A0848_v1.md#finite-scale-and-iteration).
This proves (5) with no assumption that the spectral measure is discrete.

### Comparing the inverse blocks

Define
\[
        A_z=(G+d^*Gd)^{-1},\qquad B_z=(G^{-1}+d G^{-1}d^*)^{-1},
                \qquad T_z=(Y+|d|^2 Y^{-1})^{-1}.
\]
Then
\[
 u H^{-1}=S A_z S^*,\qquad
 u K^{-1}=S^{-*} B_z S^{-1},\qquad S^{-*}=(S^{-1})^* .
\]
This follows by substituting \(X=S Z S^{-1}\).
We claim
\[
         \int(\|A_z-T_z\|_2^2+\|B_z-T_z\|_2^2)\,d\gamma_u(z)
                                 \longrightarrow0.                    \tag{6}
\]

Consider the self-adjoint block matrices
\[
     L=\begin{pmatrix}G&d^*\\d&-G^{-1}\end{pmatrix},
 \qquad L_0=\begin{pmatrix}Y&d^*\\d&-Y\end{pmatrix},
 \qquad L_1=\begin{pmatrix}I&d^*\\d&-I\end{pmatrix}.
\]
Their inverses are uniformly bounded in \(z,u\).
Indeed left multiplication by \(\operatorname{diag}(I,-I)\) makes the real part uniformly bounded below by a positive constant.
The resulting matrix and its adjoint are then bounded below, giving invertibility and the inverse bound.
Schur complementation gives diagonal blocks \(A_z,-B_z\) of \(L^{-1}\) and \(T_z,-T_z\) of \(L_0^{-1}\), since \(Y\) commutes with the normal \(d\).
Also \(L_1^2\) is diagonal with both entries \(I+|d|^2\).
Consequently \(L_1^{-1}\) is \(\operatorname{diag}(P_z,P_z)\) times a unitary commuting with that diagonal.

The identity \(L^{-1}=(I-L^{-1}(L-L_1))L_1^{-1}\) and the corresponding right factorization for \(L_0^{-1}\) give uniform outside factors in
\[
          L^{-1}-L_0^{-1}=-L^{-1}(L-L_0)L_0^{-1}.
\]
Between these factors we have the two diagonal entries \(P_z(G-Y)P_z\) and \(-P_z(G^{-1}-Y)P_z\).
This gives (6) by (5), since both centered differences have zero expectation.

The integrated \(L^2\) squares of \(T_z\) are bounded uniformly in \(u\) by the bound \(0\le T_z\le C P_z^2\) and \(\int\tau(P_z^4)d\gamma_u=1\).
In fact \(T_z\) commutes with \(P_z\) and is \(P_z\) times a uniformly bounded positive factor times \(P_z\).
The integrated squares of \(A_z,B_z\) are therefore bounded as \(u\downarrow0\) by (6).
Cauchy–Schwarz in the trace and the plane permits replacing either factor \(A_z,B_z\) in a product of two by \(T_z\) with vanishing integrated trace norm error, including with fixed bounded multipliers.

### Identifying the two limits

With respect to \(d\gamma_u\) the density for \(\beta_u\) is
\(\tau(G A_z G A_z)\).
By (6) we may replace both \(A_z\) by \(T_z\).
We may also replace both copies of \(G\) by \(Y\) in this integral, even against a bounded test.
Indeed
\[
  \tau(V T_z W T_z)
    =\tau\big((P_z V P_z)D_z(P_z W P_z)D_z\big),\qquad
               D_z=P_z^{-2}T_z ,
\]
where \(D_z\) is uniformly bounded.
Use (5) with \(V=G-Y\) or \(W=G-Y\), and Cauchy–Schwarz with the other integrated square bounded by (5).
It remains to integrate \(\tau(Y^2 T_z^2)\).

Since \(Y\) commutes with \(Z,Z^*\), use their joint scalar spectral calculus.
At spectral values \(y,\lambda\) for \(Y,Z\) respectively, the multiplier of \(T_z^2\) is
\[
                    \frac{y^2}{(y^2+|z-\lambda|^2/u)^2}.
\]
It integrates to one against \(d\gamma_u\), and against any bounded continuous \(f(z)\) it tends in integral to \(f(\lambda)\), by substitution \(z=\lambda+y\sqrt u\,w\).
Bounded convergence in the joint spectral measure gives the second formula in (3).

For \(\alpha_u\) the corresponding density is \(\|S A_z B_z S^{-1}\|_1\).
Its integrated absolute difference from \(\|S T_z^2 S^{-1}\|_1\) vanishes by (6).
Furthermore
\[
          \|S T_z^2 S^{-1}\|_1
             \le\|S T_z\|_2\|T_z S^{-1}\|_2=\tau(Y T_z^2)
\]
by taking conditional expectations against \(T_z^2\).
The positive upper density integrates to \(\tau(Y)=v\) at all scales.
Since (1) gives a lower limit of at least \(v\), the nonnegative difference between this upper density and the preceding norm tends to zero in integrated absolute value.
The same scalar substitution proves the first formula in (3).

In finite dimension the first formula of (4) follows by summing the variation over the atoms.
For a spectral projection \(p\) of \(Z\) at an eigenvalue, the corresponding \(E_\lambda=S p S^{-1}\) has
\[
               \tau(E_\lambda^* E_\lambda)
                   =\tau(p G p G^{-1} p)=\tau(pY^2)
\]
by block compression and the two balanced expectations.
This proves the second formula in (4).
For a nondiagonalizable matrix every affiliated similarity is a matrix similarity and none gives a normal matrix, so (1) forces divergence of \(a_u\).

### An unbounded idempotent and a divergent scalar bound

Take the direct product over \(n\ge1\) of \(M_2(\mathbb C)\) with normalized matrix traces weighted by \(w_n=c n^{-3}\), where \(c\) normalizes their sum to one.
Consider the uniformly bounded matrices
\[
                  X_n=\begin{pmatrix}0&1\\0&1/n\end{pmatrix}.
\]
The two spectral idempotents are
\[
  E_{n,0}=\begin{pmatrix}1&-n\\0&0\end{pmatrix},\qquad
                 E_{n,1/n}=I-E_{n,0}.
\]
Each has sole positive singular value \(\sqrt{1+n^2}\).
The direct product resolution is countably additive in trace norm by the summability of \(w_n\sqrt{1+n^2}\).
The variation is precisely that sum, by exhausting the countably many spectral points with finite partitions and adding the trace norms within each point.
It integrates to \(X=(X_n)_n\), and its idempotent at zero is unbounded in operator norm.
For an explicit block diagonalizer use the two unit columns \((1,0)^{\mathsf T}\), \((n,1)^{\mathsf T}/\sqrt{1+n^2}\).
Its condition number is bounded by \(2\sqrt{1+n^2}\), using its determinant and squared Hilbert–Schmidt norm.
By (1)–(2) the integrated norms \(a_u(X_n)\) are dominated by this summable bound after weighting.
Their weighted sum gives \(a_u(X)\) by positivity and the product trace.
Thus \(a_u(X)\to v\) by (4) and dominated convergence.
For \(N_u\), Fatou and (4) give lower limit at least \(\sum_n w_n(1+n^2)=\infty\).
This example also precludes bounded similarity to a normal operator, by (2).

## Current assessment

[Selected decision](#decision-reviewed-integrated-metric)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T04:21 |
| status | open |
| reason | Check the integrated comparison, identification of the two limiting measures on continuous spectrum and the unbounded example. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All finite-scale estimates, the two measure limits for bounded similarities and the finite matrix and product consequences. |
| argument | [Argument](#argument) | Trace inequalities, balanced conditional expectations, localization for the two multiplications, the comparison of inverse blocks and summability in the product. |
| dependency | [C848](Yin_C_A0848_v1.md#decision-reviewed-localization) | Tracial orthogonal projection onto a relative commutant. |
| dependency | [C851](Yin_C_A0851_v1.md#decision-reviewed-free-center) | Singular counts under multiplication on both sides by contractions. |
| dependency | [C859](Yin_C_A0859_v1.md#decision-reviewed-minimal-metric) | Minimum similarity and partition variation of the resolution. |
| dependency | [C860](Yin_C_A0860_v1.md#decision-reviewed-resolvent-variation) | Uniqueness, cost bound by the lower limit, and unit mass of the scalar regularization. |

### Decision reviewed-integrated-metric

| Field | Value |
| --- | --- |
| date | 2026-12-20T04:26 |
| status | proved |
| reason | The same conditional metric gives the limiting trace norm variation and the limiting scalar second moment. The product example has finite variation and a divergent scalar bound. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All finite-scale estimates, the two measure limits for bounded similarities and the finite matrix and product consequences. |
| argument | [Argument](#argument) | Trace inequalities, balanced conditional expectations, localization for the two multiplications, the comparison of inverse blocks and summability in the product. |
| dependency | [C848](Yin_C_A0848_v1.md#decision-reviewed-localization) | Tracial orthogonal projection onto a relative commutant. |
| dependency | [C851](Yin_C_A0851_v1.md#decision-reviewed-free-center) | Singular counts under multiplication on both sides by contractions. |
| dependency | [C859](Yin_C_A0859_v1.md#decision-reviewed-minimal-metric) | Minimum similarity and partition variation of the resolution. |
| dependency | [C860](Yin_C_A0860_v1.md#decision-reviewed-resolvent-variation) | Uniqueness, cost bound by the lower limit, and unit mass of the scalar regularization. |
| review | [R817](../audits/reviews/Yin_R_A0817_v1.md#finding) | Independent check of the two limits, uniform bounds, continuous spectrum and weighted finite examples, with all cited dependencies at use. |
