---
author: Yin
---
# A single overlap tests finite decomposability for arbitrary normal weights

The question is whether a bounded element is the sum of an element of one finite left ideal and an element of another finite right ideal.
Multiply it on the left and right by the two projections representing the weights.
The sum decomposition exists precisely when this product belongs to the trace Hilbert space.
This works even if neither of the separate costs of the mark is finite.

I developed this test for Yin on 22 December 2026 UTC for the [infinite-mass calibration of A0009](../tasks/Yin_T_A0009_v2.md#flexible-milestones-for-calibration).
It extends the domain of the [two scalar transforms of C1260](Yin_C_A1260_v1.md#statement).
A compact ratio coordinate retains the contributions of the two infinite endpoints separately.
There is also a construction of the measure directly from the two quadratic forms.

## Statement

### A single test and all costs

Let \(\varphi,\psi\) be any two normal weights on a von Neumann algebra \(\mathcal M\).
In a presentation \((\mathcal N,\theta,\tau)\) as in [C1257](Yin_C_A1257_v1.md#a-projection-and-its-translates) let \(P,Q\) be their respective decreasing projections.
Write \(q_\varphi=\bigwedge_s\theta_s(P)\) and \(q_\psi=\bigwedge_s\theta_s(Q)\).
Use \(\mathfrak n_\psi=\{z:\psi(z^*z)<\infty\}\), and similarly for \(\varphi\).
For \(y\in\mathcal M\) and \(t,c>0\) put
\[
 \begin{aligned}
           K_y(t)&=\|P y\,\theta_{-\log t}(Q)\|_{2,\tau}^2,\\
           C_{y,c}(x)&=\psi((y-x)^*(y-x))+c\,\varphi(xx^*),\\
           b_y(c)&=\inf_{x\in\mathcal M} C_{y,c}(x).
 \end{aligned}
\]
Here \(\|a\|_{2,\tau}^2=\tau(a^*a)\) may be infinite.
Then
\[
     y\in\mathfrak n_\psi+\mathfrak n_\varphi^*
       \quad\Longleftrightarrow\quad b_y(1)<\infty
       \quad\Longleftrightarrow\quad K_y(1)<\infty .                \tag{1}
\]
Any positive parameter can replace one in either test.

Whenever (1) holds there is a unique finite measure \(\gamma_y\) on \([0,1]\) such that
\[
 \begin{aligned}
           b_y(c)&=\int_{[0,1]}\frac{c}{1+(c-1)s}\,d\gamma_y(s),\\
           K_y(t)&=\int_{[0,1]}\frac{1}{\max(1-s,s/t)}\,d\gamma_y(s).
 \end{aligned}                                                       \tag{2}
\]
Either function alone determines \(\gamma_y\), of mass \(b_y(1)\).
Its endpoint masses are
\[
                  \gamma_y(\{0\})=\varphi(yq_\psi y^*),\qquad
                  \gamma_y(\{1\})=\psi(y^*q_\varphi y).
\]
In particular \(K_y\) is independent of the presentation.
For all \(y\), allowing infinity,
\[
       \tfrac12 cK_y(1/c)\le b_y(c)\le cK_y(1/c),\qquad
       b_y(c)=\int_0^\infty \frac{2c^2 K_y(t)}{(1+ct)^3}\,dt .        \tag{3}
\]
Both constants are sharp.

### Uniform approximation and increasing limits

For every \(\epsilon>0\) and finite \(b_y(c)\), there exists \(x\in\mathcal M\) with
\[
            \|x\|\le\sqrt{1+\epsilon^{-1}}\,\|y\|,\qquad
            C_{y,c}(x)\le(1+\epsilon)b_y(c).                         \tag{4}
\]
This includes exact attainment at zero.
If each weight increases pointwise along a net of normal weights, the infima for the pairs increase to the limiting infimum for every \(y,c\).
One can use two independent directed sets by taking their product.

### An intrinsic contraction

For (1), let \(H_0,H_1\) be the completions modulo zero of \(\mathfrak n_\psi,\mathfrak n_\varphi^*\) with the forms \(\psi(a^*a),\varphi(bb^*)\), and write \(J_0,J_1\) for the two linear maps into the completions.
Let \(L\) be the orthogonal complement of
\[
          \{(J_0 z,-J_1 z):z\in\mathfrak n_\psi\cap\mathfrak n_\varphi^*\}
                           \quad\text{in }H_0\oplus H_1.
\]
Write \(p\) for the projection onto \(L\) and \(T\) for the compression to \(L\) of the projection onto the **first** summand.
For any finite decomposition \(y=a+b\) put \(w_y=p(J_0a,J_1b)\).
Then
\[
                  \gamma_y(D)=\|1_D(T)w_y\|^2 .                     \tag{5}
\]
Thus one bounded positive contraction, independent of \(y\), suffices for all the measurements on this domain.
The construction of (5) and the first formula of (2) work for any two positive quadratic forms with linear domains in a common vector space.

## Argument

### A contraction from the two domains

The first equivalence in (1) is the definition of the two ideals.
Under this condition the pairs \((J_0 a,J_1 b)\) with \(a+b=y\) form a nonempty affine subspace with the direction used in defining \(L\).
Thus their closure is precisely \(\{v:pv=w_y\}\), where \(w_y\) is independent of the decomposition.
Let \(D_c=I\oplus cI\) and \(R_c=pD_c^{-1}|_L=(1+(c-1)T)/c\).
The least squared \(D_c\)-norm on the closure is \(\langle w_y,R_c^{-1}w_y\rangle\).
Indeed \(v=D_c^{-1}R_c^{-1}w_y\) is feasible there and \(D_c v\in L\), so the mixed terms vanish on adding any vector from \(L^\perp\).
Continuity of the squared norm gives the same infimum on the original affine space.
Spectral calculus proves (5) with the first formula of (2).
For the unweighted case on a common domain compare [Tarcsay, (3.1) and Theorem 3.1](../audits/literature/Tar15/readme.md#unaudited-discovery-overview).
The proof here allows different domains and uses the same \(T\) for every \(c\).

The values of \(b_y(c)/c\) near one determine all moments of \(\gamma_y\) by expanding \(1/(1+(c-1)s)\) in a uniformly convergent geometric series.
Polynomials are uniformly dense on \([0,1]\), for instance by the [binomial argument of C1259](Yin_C_A1259_v1.md#argument).
This proves uniqueness from the first formula.

### A bound on near minimizers

Suppose \(m=\|y\|>0\), since for \(y=0\) the choice zero suffices.
Given \(x\) and \(\alpha>0\) put \(a=xx^*\), \(F=(1+\alpha a/m^2)^{-1}\), and
\[
                        x'=F x+(1-F)y.
\]
Then \((y-x')^*(y-x')\le(y-x)^*(y-x)\).
By the weighted square inequality and \(yy^*\le m^2\),
\[
 \begin{aligned}
           x'x'^*&\le(1+\alpha)F^2a+(1+\alpha^{-1})(1-F)^2m^2\\
                  &=(1+\alpha)a(1+\alpha a/m^2)^{-1}.
 \end{aligned}
\]
The right side is at most \((1+\alpha)a\) and at most \((1+\alpha^{-1})m^2\).
Consequently \(C_{y,c}(x')\le(1+\alpha)C_{y,c}(x)\) with the indicated uniform norm bound.

The closed ball of that radius is weak operator compact by [AP18, Corollary 2.3.2](../literature/pdf/AP18.pdf#page=41).
Both terms are weak operator lower semicontinuous by the [sum of vector functionals for normal weights](../audits/literature/Hia20/Yin_U001.md#dominated-normal-functionals).
Taking a cluster point of the modified minimizing sequence with \(\alpha=\epsilon\) proves (4).
For increasing weight pairs let \(b_*\) be the supremum of their infima.
It is at most the limiting infimum, so suppose it finite.
In the same compact ball, the closed sublevel sets of the approximating costs at \((1+\epsilon)b_*\) have the finite intersection property by (4).
A point in the intersection has limiting cost at most this bound.
Letting \(\epsilon\downarrow0\) proves the assertion on increasing limits.

### The joint cut measure

Use the projection-valued measures \(E,F\) of the extended coordinates \(a,b\) for the two weights, as in [C1260](Yin_C_A1260_v1.md#a-scalar-measure-from-rectangles).
Here \(F\) denotes a spectral resolution, with the preceding regularizer no longer in use.
Thus \(E((u,\infty])=\theta_{\log u}(P)\) and \(F((v,\infty])=\theta_{\log v}(Q)\).
For positive \(u,v\) we have
\[
           \|E((u,\infty]) y F((v,\infty])\|_{2,\tau}^2
                         =u^{-1}K_y(u/v) .                          \tag{6}
\]
This follows by translating both cuts by \(-\log u\), since \(y\) is fixed.
Hence \(K_y(t)\) is increasing and \(K_y(t)/t\) is decreasing.
For any decomposition \(y=y_0+y_1\) the trace Hilbert norms of \(P y_i Q\) are bounded by those of \(y_0 Q\) and \(P y_1\), respectively.
The latter squared norms are \(\psi(y_0^*y_0)\) and \(\varphi(y_1 y_1^*)\) by [C1257](Yin_C_A1257_v1.md#decision-reviewed-decreasing-projection).
This proves necessity of finite overlap and all infinite cases of (3) if \(K_y(1)=\infty\).

Suppose now \(K_y(1)<\infty\).
By (6) the rectangle prescription
\[
                   \mu(U\times V)=\|E(U)yF(V)\|_{2,\tau}^2
\]
gives a finite measure on each square \((r,\infty]^2\) for \(r>0\).
Indeed the construction by grids and positive functionals in [C1260 (5)](Yin_C_A1260_v1.md#a-scalar-measure-from-rectangles) applies with both cuts imposed.
It uses only the finite squared norm of the restricted mark, orthogonality on each side under the trace, and normality.
By consistency this gives a measure on \((0,\infty]^2\) satisfying \(\mu(kD)=k^{-1}\mu(D)\) for every \(k>0\) by trace scaling.
In particular the point \((\infty,\infty)\) has zero mass.

On the rest of the square use coordinates
\[
         r=(1/a+1/b)^{-1},\qquad s=r/b,\qquad
                   a=r/(1-s),\quad b=r/s .
\]
Thus \(r>0\) is finite and \(0\le s\le1\), with division by zero giving infinity.
The distribution \(\gamma\) of \(s\) on \(r>1\) is finite since this region lies in \(a,b>1\).
Scaling the radial coordinate shows that the distribution on \(r>u\) is \(\gamma/u\) for \(u>0\).
By [product measure uniqueness and Tonelli](../literature/pdf/Tao11--author-preliminary.pdf#page=213), in these coordinates
\[
                               d\mu=d\gamma(s)\,\frac{dr}{r^2}.      \tag{7}
\]
In particular \(a>1,\ b>1/t\) means \(r>\max(1-s,s/t)\), giving the second formula of (2) with \(\gamma\).
The two endpoint masses are the squared norms of \(P y q_\psi\) and \(q_\varphi y Q\), since \(b=\infty\) at \(s=0\) and \(a=\infty\) at \(s=1\).
These give the stated values by compression.
It remains to identify the infimum and hence \(\gamma\).

### Fitting on a finite interval of the flow

Set \(L_R(a)=(\min(a,e^R)-e^{-R})_+\) and similarly for \(b\), for \(R>0\).
Let \(A_R=\int L_R(a)\,dE(a)\) and \(B_R=\int L_R(b)\,dF(b)\).
Scalar integration gives
\[
           A_R=\int_{-R}^R e^u\theta_u(P)\,du,\qquad
           B_R=\int_{-R}^R e^u\theta_u(Q)\,du .
\]
In this paragraph allow a fit \(x\) in the larger algebra \(\mathcal N\).
Let \(I_R\) be the infimum of
\[
        C_R(x)=\|(y-x)B_R^{1/2}\|_{2,\tau}^2
                         +c\,\|A_R^{1/2}x\|_{2,\tau}^2 .
\]
Define \(h_c(\alpha,\beta)=c\alpha\beta/(c\alpha+\beta)\) for nonnegative finite arguments, with value zero at a zero denominator.
We claim that
\[
                 I_R=\int h_c(L_R(a),L_R(b))\,d\mu .                \tag{8}
\]

First take finite step functions of the spectral variables increasing to \(L_R\) from below.
For each step pair use their two spectral partitions, including the parts with coefficient zero, so both partitions sum to the identity.
On a rectangle with coefficients \(\alpha,\beta\) the cost takes the form
\[
            \beta\|Y-X\|_{2,\tau}^2+c\alpha\|X\|_{2,\tau}^2
\]
on the corresponding left and right cuts \(Y,X\) of \(y,x\).
Indeed the two norms split over the rectangles by traciality.
If both coefficients are positive then \(Y\) has finite squared norm by (6), and completing the square gives the optimum \(X=\beta Y/(c\alpha+\beta)\) and cost \(h_c(\alpha,\beta)\|Y\|_{2,\tau}^2\).
A fit of finite cost necessarily has finite squared norm on this rectangle.
If one coefficient vanishes, use \(X=Y\) when \(\alpha=0\), and otherwise \(X=0\), for zero cost.
These finitely many choices sum to a bounded element of \(\mathcal N\).
No measure on the omitted axes is needed.
This proves the step formula.
The two normal weights relative to the trace increase to those defined by \(A_R,B_R\), by traciality and normality.
The increasing-limit result above on \(\mathcal N\) and scalar monotone convergence now prove (8).

For \(a,b\) with \(r,s\) as in (7), the integrand in (8) vanishes for \(r\le e^{-R}/2\) since \(\min(a,b)\le 2r\).
It is bounded by \(r\,c/(1+(c-1)s)\), by monotonicity and the reciprocal formula for \(h_c\), and also by \(e^R\).
The regions \(e^{-R}/2<r<e^{-R}\) and \(r>e^R\) thus contribute at most \((\max(c,1)\log 2+1)\gamma([0,1])\) in total.
On \(e^{-R}\le r\le e^R\) set \(r=e^{R v}\).
After division by \(2R\), (7) gives the integral in \(d\gamma(s)\,dv/2\) of
\[
                 h_c\left(\frac{L_R(a)}{r},\frac{L_R(b)}{r}\right),
                                \qquad -1\le v\le1 .
\]
For \(-1<v<1\) the two arguments tend to \(1/(1-s)\) and \(1/s\), with at most one infinite value.
The integrand is bounded by \(\max(1,c)\), so dominated convergence gives
\[
                 \lim_{R\rightarrow\infty}\frac{I_R}{2R}
                       =\int \frac{c}{1+(c-1)s}\,d\gamma(s).       \tag{9}
\]

### Averaging the fit into the fixed algebra

For \(x\in\mathcal N\) put
\[
          C^{\mathcal N}(x)=\|(y-x)Q\|_{2,\tau}^2+c\,\|P x\|_{2,\tau}^2.
\]
It agrees with \(C_{y,c}\) on \(\mathcal M\).
Trace scaling and the formulas for \(A_R,B_R\) give
\[
                   C_R(x)=\int_{-R}^R C^{\mathcal N}(\theta_{-u}x)\,du.   \tag{10}
\]
For instance \(\|P\theta_{-u}(x)\|_{2,\tau}^2=e^u\|\theta_u(P)x\|_{2,\tau}^2\).
The other term uses that \(y\) is fixed.
Trace and integration commute here by the [vector sum argument of C1257 (7)](Yin_C_A1257_v1.md#inverting-the-average-by-trace-compression) for continuous positive integrands.
In particular \(I_R/(2R)\le b_y(c)\).

For fixed \(\epsilon>0\), use (4) on \(\mathcal N\) to take \(x_R\) with cost at most \((1+\epsilon)I_R\) and norm bounded by \(\sqrt{1+\epsilon^{-1}}\,\|y\|\).
Set
\[
                     z_R=\frac{1}{2R}\int_{-R}^R\theta_{-u}(x_R)\,du .
\]
Then \(C^{\mathcal N}(z_R)\le(1+\epsilon)I_R/(2R)\).
Indeed the squared norm of each averaged vector is bounded by the average of its squared norms.
Apply this to each finite sum of vector functionals representing the two normal weights in the cost and then take the supremum, using (10).
The averages have a weak operator cluster point on a subnet with \(R\rightarrow\infty\).
For each fixed \(t\), \(\|\theta_t(z_R)-z_R\|\le |t|\|x_R\|/R\) for large \(R\), by the lengths of the two ends of the shifted interval.
On bounded sets weak operator convergence implies ultraweak convergence by [Blackadar III.2.1.4](../literature/pdf/Bla06--author-2017-02-08.pdf#page=270).
Therefore the cluster point lies in \(\mathcal M\).
Lower semicontinuity and (9) bound its cost by \(1+\epsilon\) times the right side of (9).
Let \(\epsilon\downarrow0\).
This proves (1), the first identity of (2) with \(\gamma\), and by uniqueness \(\gamma=\gamma_y\).

### Constants and inversion

For \(t=1/c\) the denominator in the expression for \(K_y(t)\) is \(\max(1-s,cs)\).
The one in \(b_y(c)\) is their sum, proving the comparison in (3).
At \(c=1\) identical scalar states and \(y=1\) give the factor \(1/2\).
A scalar state \(\varphi\) and \(\psi\) infinite off zero give \(K_y(t)=1\) and \(b_y(c)=c\) for \(y=1\).
Thus the other factor is also sharp.

For \(0<s<1\) the overlap integrand is \(\min(s/(1-s),t)/s\).
Integrating against \(2c^2(1+ct)^{-3}\,dt\) gives \(c/(1+(c-1)s)\) by the elementary [minimum integral of C1260](Yin_C_A1260_v1.md#the-two-scalar-inversions).
At \(s=0,1\) the overlap integrands are \(1,t\), giving \(c,1\) respectively.
Tonelli proves the integral identity of (3).
It recovers \(b_y\) from \(K_y\), and the moment argument recovers the measure.
This proves all assertions.

## Current assessment

[Selected decision](#decision-reviewed-single-overlap)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T09:11 |
| status | open |
| reason | I checked the average in both directions, the uniform norm estimate and both infinite endpoint contributions. The domain no longer assumes that either individual weight is finite at the mark. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact domain for arbitrary normal weights, the compact spectral measure, endpoints, comparisons, uniform approximation and increasing limits. |
| argument | [Argument](#argument) | Compression on form domains, bounded modification, joint measure, finite interval calculation, averaging and scalar inversion. |
| dependency | [C1257](Yin_C_A1257_v1.md#decision-reviewed-decreasing-projection) | Projection, compression, scaling, and trace integration with uncountable vector sums. |
| dependency | [C1260](Yin_C_A1260_v1.md#decision-reviewed-overlap-formula) | Coordinates, finite rectangle measure construction and the scalar minimum integral. |
| dependency | [C1259](Yin_C_A1259_v1.md#decision-reviewed-partial-isometries) | Scalar polynomial approximation by binomial averages. |
| dependency | [AP18, Corollary 2.3.2](../literature/pdf/AP18.pdf#page=41) | Weak operator compactness of the closed ball. |
| dependency | [Hia20 U001](../audits/literature/Hia20/Yin_U001.md#dominated-normal-functionals) | Sum of vector functionals, quadratic costs on the ideals and lower semicontinuity. |
| dependency | [Tao, Section 1.7](../literature/pdf/Tao11--author-preliminary.pdf#page=213) | Scalar product measures and Tonelli on the finite strips and their countable union. |
| dependency | [Blackadar III.2.1.4](../literature/pdf/Bla06--author-2017-02-08.pdf#page=270) | Ultraweak and weak operator topologies agree on norm bounded sets. |

### Decision reviewed-single-overlap

| Field | Value |
| --- | --- |
| date | 2026-12-22T09:18 |
| status | proved |
| reason | I accept R1214 on the full domain of the two weights, including its [source comparisons](../audits/reviews/Yin_R_A1214_v1.md#sources). The common bound for approximate fits allows averaging even when the mark has infinite cost on each side. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact domain for arbitrary normal weights, the compact spectral measure, endpoints, comparisons, uniform approximation and increasing limits. |
| argument | [Argument](#argument) | Compression on form domains, bounded modification, joint measure, finite interval calculation, averaging and scalar inversion. |
| dependency | [C1257](Yin_C_A1257_v1.md#decision-reviewed-decreasing-projection) | Projection, compression, scaling, and trace integration with uncountable vector sums. |
| dependency | [C1260](Yin_C_A1260_v1.md#decision-reviewed-overlap-formula) | Coordinates, finite rectangle measure construction and the scalar minimum integral. |
| dependency | [C1259](Yin_C_A1259_v1.md#decision-reviewed-partial-isometries) | Scalar polynomial approximation by binomial averages. |
| dependency | [AP18, Corollary 2.3.2](../literature/pdf/AP18.pdf#page=41) | Weak operator compactness of the closed ball. |
| dependency | [Hia20 U001](../audits/literature/Hia20/Yin_U001.md#dominated-normal-functionals) | Sum of vector functionals, quadratic costs on the ideals and lower semicontinuity. |
| dependency | [Tao, Section 1.7](../literature/pdf/Tao11--author-preliminary.pdf#page=213) | Scalar product measures and Tonelli on the finite strips and their countable union. |
| dependency | [Blackadar III.2.1.4](../literature/pdf/Bla06--author-2017-02-08.pdf#page=270) | Ultraweak and weak operator topologies agree on norm bounded sets. |
| review | [R1214](../audits/reviews/Yin_R_A1214_v1.md#finding) | Independent inspection of both directions of the overlap test, the unique measure with both endpoint masses, the two transforms, the quantitative approximation and all dependencies. |
