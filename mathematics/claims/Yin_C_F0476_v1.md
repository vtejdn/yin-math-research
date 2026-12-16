---
author: Yin
---

# Lipschitz bounds from a two by two resolvent under independent additive noise

<a id="statement"></a>
## Resolvent estimates uniform in the deformation

Use the [noise model](Yin_C_F0475_v1.md#statement)
\[
       X=Z+B_n,\qquad Z=\sum_{j=1}^g c_j W_j^\circ,\qquad
             \sum_j|c_j|^2=1,\qquad \rho=\sum_j c_j^2,\quad
                          \beta=1-|\rho|^2 .
\]
Thus the zero-diagonal Hermitian colors are independent, with independent centered strict uppers of second absolute moment \(1/n\) satisfying (L-off).
Here \(B_n\) may be **any** independent matrix at that size, with no singular limit or moment assumption.
Write \(M=X-zI,\ \eta>0\), and use
\[
 \begin{split}
      L_{n,\eta}(z)&=(2n)^{-1}\log\det(M^*M+\eta^2I),\\
      \alpha_n(z,\eta)&=\eta\operatorname{tr}_n[(M^*M+\eta^2I)^{-1}],
          \qquad q_n(z,\eta)=\operatorname{tr}_n[M(M^*M+\eta^2I)^{-1}]
 \end{split}
\]
with normalized traces of the full displayed products.
We identify gradients with vectors in \(\mathbb C\), so \(\partial_\eta L_{n,\eta}=\alpha_n,\ \nabla_z L_{n,\eta}=-q_n\), by differentiation and cyclicity.

Almost surely for every coupling, uniformly for \(z,z'\) in compact sets and \(\eta\) in compact subintervals of \((0,\infty)\),
\[
 \begin{split}
    &\alpha_n^2+|q_n|^2\le \frac{\alpha_n}{\eta+\alpha_n}+o(1),\\
    &|\beta(q_n(z,\eta)-q_n(z',\eta))-\rho\,\overline{(z-z')}|
                                                 \le |z-z'|+o(1).
 \end{split}                                                           \tag{1}
\]
In particular \(\limsup_n\sup_{|z|\le R}\nu_{|M|}([0,r])\le2r\) for every fixed \(R,r>0\), where \(\nu\) is normalized singular probability.

A second array of this form may use different coefficients and laws with the same \(\rho\), but must still have its own independence from its deformation.
If the two deformations differ by a sum of a term of rank \(o(n)\) and a term of norm \(o(1)\) almost surely, then the two pairs \((\alpha_n,q_n)\) differ by \(o(1)\) locally uniformly at positive \(\eta\) almost surely.
No independence between the arrays is required.

<a id="limit"></a>
## Consequences at every spectral parameter

Suppose almost surely for almost every \(z\) the singular probabilities of \(M\) converge weakly to the laws \(\sigma_z\) of \(|x-z|\) at a fixed affiliated operator \(x\) with finite positive logarithm in a finite tracial algebra.
Take its Brown probability \(\mu\) with finite positive log moment and the usual almost everywhere potential identity.
Then for every \(z\) and \(r>0\)
\[
          \sigma_z([0,r])\le2r,\qquad
          U(z):=\tau\log|x-z|=\int\log|z-y|\,d\mu(y)\in\mathbb R .
\]
Both \(U\) and \(L_\eta(z)=\frac12\tau\log(|x-z|^2+\eta^2)\) are globally 1-Lipschitz, and \(0\le L_\eta-U\le\eta\).
We have \(\mu(\overline D(z,r))\le r\).
For \(\beta>0\), \(U\) is continuously differentiable and
\[
 \begin{split}
       |\beta(\nabla U(z)-\nabla U(z'))+\rho\,\overline{(z-z')}|
               &\le |z-z'|,\\
       0\le\mu&\le \frac{1}{\pi\beta}\,d^2z .                          \tag{2}
 \end{split}
\]
In particular the gradient is Lipschitz with constant at most \(1/(1-|\rho|)\).

For context the free circular addition case of the density bound is known from [BYZ24, Theorem 7.10](../audits/literature/BYZ24/readme.md).
Here the proof starts at finite size with the original triangular laws and uses no density formula for free addition.
The result concerns [F0012](../tasks/Yin_T_F0012_v4.md#axis-c-modes).

<a id="proof"></a>
## Conditional expectation of the resolvent

Condition on \(B_n\) and use \(\mathbb E\) in this proof for expectation in the noise variables at this size.
Use physical site order with two coordinates per site, writing
\[
 \mathcal H(D)=\begin{pmatrix}0&D\\D^*&0\end{pmatrix},
 \quad C_j=\begin{pmatrix}0&c_j\\\overline c_j&0\end{pmatrix},\quad
 \mathcal W=\sum_j W_j^\circ\otimes C_j=\mathcal H(Z).
\]
The two by two display for \(\mathcal H\) groups the two channels, equivalently permuting coordinates.
Let \(E_2\) be the two by two partial trace \(E_2 R=n^{-1}\sum_p R_{pp}\) on site blocks, and set
\[
 R=(\mathcal H(M)-i\eta I)^{-1},\qquad
       G=E_2 R=\begin{pmatrix}i\alpha_n&q_n\\\overline q_n&i\alpha_n\end{pmatrix},
       \qquad G_0=\mathbb E G .
\]
The equal diagonal traces follow by singular decomposition.
Write \(\alpha=\mathbb E\alpha_n,\ q=\mathbb E q_n\).

At fixed positive height \(\|R\|\le1/\eta\).
Use [independent row blocks](Yin_C_F0186_v4.md#row-concentration) across colors.
Changing one alters the doubled matrix by rank at most four, hence also its resolvent by rank at most four, with difference of norm at most \(2/\eta\).
Each entry of \(G\) changes by at most \(8/(n\eta)\) by writing it as a normalized trace tested by a matrix of norm one.
The bounded differences estimate on real and imaginary parts gives
\[
        \mathbb E\|G-G_0\|=O_\eta(n^{-1/2}),\qquad
        \mathbb P\{\|G-G_0\|>\epsilon\}\le C e^{-c_\eta n\epsilon^2}
\]
for \(\epsilon>0\).
These conditional bounds are uniform in the deformation.
By summability on countable dense parameters and the resolvent identity for changes in \(z,\eta\), \(G-G_0=o(1)\) almost surely locally uniformly as stated.
Indeed both are Lipschitz on any such parameter range with a deterministic bound for the Lipschitz constant.

Define
\[
       \mathcal S(g_0)=\sum_j C_j g_0 C_j,\qquad
       R_0=(\mathcal H(B_n-zI)-i\eta I-I_n\otimes\mathcal S(G_0))^{-1}.
\]
We will prove
\[
                             G_0=E_2R_0+o(1) .                         \tag{3}
\]
All errors in the calculation are uniform over deformations, \(z\), and heights bounded below by any positive constant.
Since
\(\mathcal S(G_0)=\left(\begin{smallmatrix}i\alpha&\rho\overline q\\
\overline\rho q&i\alpha\end{smallmatrix}\right)\),
\(R_0\) is the same resolvent using the frozen input \(B_n\), the shifted point \(z+\rho\overline q\) and height \(\eta+\alpha\).
In particular \(\|R_0\|\le1/\eta\).

<a id="expansion"></a>
## A variance calculation with only the Lindeberg condition

For each independent entry \(w=(W_j^\circ)_{pl},\ p<l\), indexed by \(e=(j,p,l)\), denote its contribution to the doubled matrix by
\[
              D_e=(w E_{pl}+\overline w E_{lp})\otimes C_j,
\]
where \(E_{pl}\) is a matrix unit.
Use \(R^{(e)}\) for \(R\) with \(D_e\) removed, independent of that entry, and \(\widetilde D_e\) for an independent copy of \(D_e\).
For any matrix \(U\) fixed given the deformation with bounded norm, write \(T_U(F)=n^{-1}\operatorname{Tr}(UF)\).
The resolvent identity and centering give
\[
     \mathbb E T_U(D_eR)
           =-\mathbb E T_U(D_e R^{(e)}D_e R).
\]
First replace the last \(R\) by \(R^{(e)}\), then both copies of \(D_e\) by the same \(\widetilde D_e\) by independence, then both copies of \(R^{(e)}\) by \(R\).
The absolute error for this entry is at most
\[
      \frac{C_\eta}{n}\left(
              \mathbb E|w|^2\min(|w|,1)+
                 n^{-1}\mathbb E\min(|w|,1)\right).
\]
Indeed each product has rank at most four and the resolvent difference is bounded by \(C_\eta\min(|w|,1)\) by the identity and the norm caps.
The second error uses the independent second absolute moment.
The sum is \(o(1)\) by (L-off), splitting the first expectation at any fixed small positive cutoff and using \(\mathbb E|w|\le n^{-1/2}\) for the second.

Integrate the copies only, denoting that operation by \(\widetilde{\mathbb E}\).
The matrix \(\sum_e\widetilde{\mathbb E}\widetilde D_e R\widetilde D_e\) has diagonal site blocks \(\mathcal S(G)-\mathcal S(R_{pp})/n\).
Its off-diagonal block at \(p,l\) is the sum of
\(\mathbb E[(W_j^\circ)_{pl}^2] C_j R_{lp} C_j\)
over the colors, using either orientation.
The off-diagonal matrix has Hilbert–Schmidt norm at most \(\|R\|_{\rm HS}/n=O_\eta(n^{-1/2})\), since the absolute second moments are \(1/n\) and \(\sum_j\|C_j\|^2=1\).
Thus the nonconjugated second moments need no symmetry assumption.
Removing the diagonal correction and replacing \(G\) by \(G_0\) costs \(o(1)\) in expected operator norm by concentration.
It follows that
\[
                \mathbb E T_U((\mathcal W+I_n\otimes\mathcal S(G_0))R)=o(1).
\]
By \(R-R_0=-R_0(\mathcal W+I_n\otimes\mathcal S(G_0))R\), use \(U\) equal to each channel trace test multiplied on the right by \(R_0\).
This proves (3).

<a id="contraction"></a>
## Comparing two points

For some scalar \(\theta\ge0\),
\[
         E_2(R_0^*R_0)=E_2(R_0R_0^*)=\theta I_2,\qquad
                   \theta=\frac{\alpha}{\eta+\alpha}+o(1)
                             \le\frac1{1+\eta^2}+o(1) .                \tag{4}
\]
Indeed \(R_0\) is normal and its imaginary part equals \((\eta+\alpha)R_0^*R_0\).
This product is diagonal in the channels with equal normalized traces by singular decomposition, giving the formula by (3) and \(\alpha\le1/\eta\).
For any matrices \(R_0,R'_0\) of this form and bounded \(D\),
\[
                  \|E_2(R_0 D R'_0)\|
                               \le\sqrt{\theta\theta'}\,\|D\|.
\]
Test on unit channel vectors \(u,v\), use the direct sum over sites of \(R_0^*(e_i\otimes u)\) and \(R'_0(e_i\otimes v)\), and apply Cauchy–Schwarz with factor \(1/n\).
The same estimate against the identity gives \(\|E_2 R_0\|^2\le\theta\).
Since \(\|G_0\|^2=\alpha^2+|q|^2\), this proves the first bound of (1) by (3) and concentration.
For the singular probability estimate use \(\eta=r\), so \(\nu_{|M|}([0,r])\le 2r\alpha_n\).

For two spectral parameters at the same height use \(\Delta\) for the first value minus the second.
Applying the resolvent identity to (3) and using the preceding estimate gives
\[
  \sqrt{(\Delta\alpha)^2+|\Delta q|^2}
       \le \sqrt{\theta\theta'}\,
               \sqrt{(\Delta\alpha)^2+|\Delta z+\rho\overline{\Delta q}|^2}
                                                          +o(1).
\]
Here the first square root is \(\|\Delta G_0\|\) and the second on the right is the norm of the difference of the two inverse resolvents, by the equal imaginary diagonals and conjugate off-diagonal entries.
Dropping the factor up to \(o(1)\), squaring and canceling the common term gives
\[
      \beta|\Delta q|^2-2\operatorname{Re}
             (\rho\overline{\Delta q}\,\overline{\Delta z})\le|\Delta z|^2+o(1).
\]
Multiplication by \(\beta\) and completion of the square give the second bound in (1) after concentration, including the tautological case \(\beta=0\).

For the two arrays at the same \(z,\eta\), (3) applies separately to the two conditional means for their respective frozen matrices.
On each path meeting the approximation assumption, change the second frozen matrix in \(R'_0\) to the first while keeping its conditional mean parameters fixed.
The partial trace changes by \(o(1)\).
Indeed a rank \(r\) perturbation costs at most \(O_\eta(r/n)\) and a norm perturbation of size \(\epsilon\) costs \(O_\eta(\epsilon)\) by the resolvent identity.
The same applies to \(\theta'\) by its imaginary-part expression.
The displayed square root inequality then applies with \(\Delta z=0\).
Since \(|\rho|\le1\), the right square root is at most the left.
The factor in (4) is uniformly strictly below one on compact positive height intervals for large \(n\), proving the comparison there.

<a id="heights"></a>
## Removing the positive height in the limiting operator

Assume now the singular convergence and Brown hypotheses.
Work on one path with that almost-everywhere convergence and (1).
The increasing quantile functions of the singular probabilities for two levels \(z,z'\) differ by at most \(|z-z'|\) on \((0,1)\), both at finite size and for \(x\).
In the affiliated case use the [projection intersection argument](Yin_C_F0461_v1.md#proof).
On the domain spectral space of \(|x-z|\) up to \(t\), \(x-z'\) has norm at most \(t+|z-z'|\) on restriction.
A smaller trace for its spectral projection up to that bound would give a nonzero intersection with the strictly larger spectral space, a contradiction.
This uses the trace bound on the meet of projections by polar decomposition of the projection onto the other complement.
Interchanging the points gives the quantile assertion.
Thus singular convergence holds at every \(z\), by testing bounded Lipschitz functions and approximating by nearby good points.
In particular
\[
          \int\frac{\eta}{s^2+\eta^2}\,d\sigma_z(s)\le1
\]
for every positive \(\eta\), yielding \(\sigma_z([0,r])\le2r\).
The positive logarithm is integrable by the quantile comparison with \(z=0\).
The negative logarithm is integrable by the last interval bound and integration of \(2e^{-t}\) for \(t\ge0\).
Integrating the displayed kernel in height from zero to \(\eta\) and using Tonelli gives \(0\le L_\eta(z)-U(z)\le\eta\).

For fixed \(\eta>0\) and points \(z,z'\), the differences of \(L_{n,\eta}\) converge to the corresponding differences of \(L_\eta\).
Indeed truncate \(s\mapsto\frac12\log(s^2+\eta^2)\) above its value at \(K\), using weak convergence for the bounded function.
The omitted part is \(1/K\)-Lipschitz, so costs at most \(|z-z'|/K\) in each difference by the quantile bound.
Thus (1) integrated along segments makes \(L_\eta\) 1-Lipschitz.
Letting \(\eta\) decrease to zero gives the same bound for \(U\).

The Brown potential agrees with \(U\) almost everywhere.
It agrees everywhere by taking averages on shrinking disks.
In fact the circular mean of the kernel at center \(z\) and radius \(r\) equals \(\log\max(r,|z-y|)\), and the corresponding area averages decrease to \(\log|z-y|\) with the radius.
They are bounded above for radii below one by an integrable function of \(y\) using the finite positive log moment.
Apply Fubini on disks by local integrability of the logarithmic kernel and then monotone convergence after subtraction from this upper bound.
Continuity gives the same disk mean limit \(U(z)\).
In the circular formula after integrating against \(\mu\) one may likewise use the integrable upper bound for the positive part and Tonelli for the negative part.
For \(h>0\) the difference of circular means at radii \(r+h,r\) is thus at least
\(\log(1+h/r)\mu(\overline D(z,r))\) and at most \(h\).
Let \(h\downarrow0\) to obtain the mass bound.

<a id="density"></a>
## Passing the gradient estimate to the Brown probability

Let \(\beta>0\).
Take heights \(\eta_j\downarrow0\) and choose sizes \(n_j\to\infty\) so that on the disk of radius \(j\) both errors in (1) at \(\eta_j\) are at most \(1/j\) and \(L_{n_j,\eta_j}-L_{n_j,\eta_j}(0)\) is within \(1/j\) of \(L_{\eta_j}-L_{\eta_j}(0)\).
The uniform scalar approximation at each fixed step follows from the preceding pointwise difference convergence and a finite net using the gradient bound.
The centered functions converge locally uniformly to \(U-U(0)\).

The gradients are locally bounded with modulus of continuity bounded on each fixed compact set by
\[
            |z-z'|/(1-|\rho|)+1/(j\beta)
\]
for all sufficiently large \(j\).
A diagonal subsequence on a countable dense set and finite nets give locally uniform convergence to a continuous vector field.
Integrating along line segments identifies it as \(\nabla U\).
The second estimate in (1) gives the first assertion of (2), accounting for the gradient sign.
The vector field \(\beta\nabla U(z)+\rho\overline z\) is 1-Lipschitz.
Its distributional divergence is at most two since each diagonal difference quotient has modulus at most one, tested against any nonnegative smooth compactly supported function.
The field \(z\mapsto\rho\overline z\) has divergence zero.
As \(\Delta U=2\pi\mu\) in distributions by the log kernel, this gives the measure inequality in (2).

## Current assessment

[Selected decision](#decision-gradient-reviewed)

## Assessment history

### Decision gradient-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T23:17 |
| status | open |
| reason | Resolvent expansion at a fixed positive height gives a scalar bound on the squared norm of the inverse in normalized trace. Comparing two parameters then controls the gradient. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Finite matrices](#statement) | Fixed positive heights, uniformity and comparison for a second array. |
| argument | [Resolvent comparison](#proof) | Row concentration and candidate deterministic resolvent. |
| support | [Limit regularity](#limit) | Every spectral point, Lipschitz constants, mass and density conclusions. |
| support | [Noise contraction](#expansion) | Independent copy calculation under averaged tails with no condition on the complex second moment. |
| support | [Two levels](#contraction) | Comparison of the two by two traces and the two perturbation tests. |
| support | [Taking limits](#heights) | Quantiles, centering, uniform smoothing, disk means and growth of the Brown measure. |
| support | [Gradient limit](#density) | Compact convergence of gradients and distributional divergence. |
| dependency | [Noise model](Yin_C_F0475_v1.md#statement) | Noise conventions only. Its additive comparison is not used in this proof. |
| dependency | [BYZ24, Theorem 7.10](../audits/literature/BYZ24/readme.md) | Context for the circular density bound only. No proof step uses it. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Question about the potential. |
| dependency | [Independent row blocks](Yin_C_F0186_v4.md#row-concentration) | Grouping independent entries and the bounded differences estimate. |
| dependency | [Projection intersection argument](Yin_C_F0461_v1.md#proof) | Dimension bound for affiliated spectral projections under a bounded perturbation. |

### Decision gradient-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T23:20 |
| status | proved |
| reason | The conditional resolvent estimate controls both channels with no deformation norm assumption. Independent inspection confirms the comparison of arrays and the Lipschitz and density bounds after taking the limit. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Finite matrices](#statement) | Fixed positive heights, uniformity and comparison for a second array. |
| argument | [Resolvent comparison](#proof) | Row concentration and candidate deterministic resolvent. |
| support | [Limit regularity](#limit) | Every spectral point, Lipschitz constants, mass and density conclusions. |
| support | [Noise contraction](#expansion) | Independent copy calculation under averaged tails with no condition on the complex second moment. |
| support | [Two levels](#contraction) | Comparison of the two by two traces and the two perturbation tests. |
| support | [Taking limits](#heights) | Quantiles, centering, uniform smoothing, disk means and growth of the Brown measure. |
| support | [Gradient limit](#density) | Compact convergence of gradients and distributional divergence. |
| dependency | [Noise model](Yin_C_F0475_v1.md#statement) | Noise conventions only. Its additive comparison is not used in this proof. |
| dependency | [BYZ24, Theorem 7.10](../audits/literature/BYZ24/readme.md) | Context for the circular density bound only. No proof step uses it. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Question about the potential. |
| dependency | [Independent row blocks](Yin_C_F0186_v4.md#row-concentration) | Grouping independent entries and the bounded differences estimate. |
| dependency | [Projection intersection argument](Yin_C_F0461_v1.md#proof) | Dimension bound for affiliated spectral projections under a bounded perturbation. |
| review | [Independent review](../audits/reviews/Yin_R_F0480_v1.md#finding) | Finite matrix estimate at fixed positive heights, comparison for two arrays, projection inequalities and the limiting Brown potential and density. |
