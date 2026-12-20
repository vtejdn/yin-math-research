---
author: Yin
---

# Joint spectral mass and the largest abelian summand

The joint spectral theorem assigns total mass one to a commuting tuple.
For [the first classical test](../tasks/Yin_T_A0009_v1.md#flexible-milestones) we ask what happens to that normalization when applied to arbitrary self-adjoint coordinates.
The bottom of a sum of squares already tests approximate joint eigenvectors, as in [CLV23, Proposition II.1](../literature/pdf/CLV23--arxiv-v1.pdf#page=4) and [CLL25, (5.2)–(5.4)](../literature/pdf/CLL25--arxiv-v2.pdf#page=9).
We use the entire singular distribution of the same column.

## Statement

### Integrated heat and joint spectral mass

Let \((\mathcal M,\tau)\) be a finite von Neumann algebra with a faithful normal tracial state.
Fix \(X=(X_1,\ldots,X_d)\) bounded and self-adjoint, \(d\ge1\), and set \(N=W^*(X)\).
Write \(e\) for the largest central projection of \(N\) with \(eN\) abelian.
It need not be central in \(\mathcal M\).
Let \(E\) be the joint projection measure of \(eX\) in \(eN\), with total projection \(e\), interpreted as zero if \(e=0\).

**Definition.**
For \(y\in\mathbb R^d\), use the column \(B_y=(X_i-y_i)_{i=1}^d\).
For a real symmetric positive definite matrix \(G\), put
\[
  Q_{G,y}=B_y^*G B_y,\quad Q_y=Q_{I,y},\quad
  c_G=\sqrt{\det G}\,\pi^{-d/2},\qquad
  M_G(A)=c_G\int_{\mathbb R^d}\tau\exp(A-Q_{G,y})\,dy
\]
for \(A=A^*\in\mathcal M\).
Write \(M_s(A)=M_{sI}(A)\) and \(c_s=(s/\pi)^{d/2}\).
All coordinate integrals below use Lebesgue measure.
These quantities transport under \(X\mapsto TX+b\) by \(y\mapsto Ty+b,\ G\mapsto T^{-{\mathsf T}}GT^{-1}\) for invertible real \(T\).

1. \(M_G(A)\) decreases in the positive semidefinite order on \(G\), with upper bound \(\tau(e^A)\).
   For \(H\ge0\), equality \(M_{G+H}(A)=M_G(A)\) holds exactly when each \(v\cdot X\) for \(v\in\operatorname{ran} H\) commutes with every \(X_j\) and with \(A\).
   In particular \(M_G(0)=1\) at one positive definite \(G\) exactly for commuting tuples.
   With \(\|\cdot\|_2\) taken for \(\tau\),
   \[
     \lim_{s\downarrow0}\frac{1-M_s(0)}{s^2}
       =\frac1{12}\sum_{i,j=1}^d\|[X_i,X_j]\|_2^2 .                    \tag{1}
   \]
2. \(M_s(0)\downarrow\tau(e)\) as \(s\to\infty\).
   More precisely, for each nonnegative integer \(m\), sum over words \(w\) of length at most \(m\), including the empty word, and set
   \[
     D_m=\sum_{i,j,w}([X_i,X_j]w(X))^*([X_i,X_j]w(X)).
   \]
   Then \(1_{\{0\}}(D_m)\downarrow e\).
   There are explicit \(C_m>0\) such that
   \[
       0\le M_s(0)-\tau(e)
        \le 2^{d/2}\tau\big((1-e)e^{-sD_m/(2C_m)}\big).              \tag{2}
   \]
3. Each of the following positive operator densities \(K(y)\), integrated against any bounded continuous \(f\) on \(\mathbb R^d\), recovers \(\int f\,dE\) in \(L^1(\mathcal M,\tau)\) in the indicated limit.
   Here \(v_d\) is the Euclidean unit ball volume.
   \[
   \begin{array}{ll}
    c_s e^{-sQ_y}, & s\to\infty,\\[2pt]
    (v_d\delta^d)^{-1}1_{[0,\delta^2]}(Q_y), & \delta\downarrow0,\\[2pt]
    \displaystyle
    \frac{\Gamma(p)\,\epsilon^{2p-d}}{\pi^{d/2}\Gamma(p-d/2)}
                    (Q_y+\epsilon^2 I)^{-p}, & p>d/2,\quad\epsilon\downarrow0 .
   \end{array}                                                       \tag{3}
   \]
   The last total trace mass increases with \(\epsilon\), reaching one at a finite scale exactly for commuting tuples.
   For integer \(p\) the last density after trace uses just the \(p\)-th derivative in \(\epsilon^2\) of the regularized logarithm of \(B_y\).
   The statements apply to real and imaginary parts of any bounded tracial tuple.

### Classical inversion and approximate eigenvectors

When \(X\) commutes, (3) recovers the joint probability \(\mu=\tau E\) after trace and converges in operator norm for bounded continuous \(f\).
The support is the joint Gelfand spectrum.
The spectral measure and support of a continuous real vector function \(g(X)\) are the pushforward of \(E\) and the image of this spectrum.
Without commutation the set
\[
              \{y:0\in\sigma(Q_y)\}                                 \tag{4}
\]
still equals the approximate joint eigenvalue set in a faithful unital Hilbert space representation and the coordinate image of all characters of \(C^*(X)\).
It can be nonempty even when \(e=0\).

## Argument

### Metric differentiation

The transport follows by substitution, including the Jacobian.
Put \(R=(\sum_i\|X_i\|^2)^{1/2}\).
For unit vectors the reverse triangle inequality on the column gives
\[
        Q_{G,y}\ \ge\ \lambda_{\min}(G)(|y|-R)_+^2 I .
\]
This gives a Gaussian bound locally uniform in \(G>0\) also for trace derivatives, up to polynomial factors.
Indeed the exponential derivative at \(C\) in direction \(D\) is
\(\int_0^1 e^{t C}D e^{(1-t)C}\,dt\) by the power series.
For self-adjoint \(C\) the product of the bounds on the two exponentials is \(e^{\sup\sigma(C)}\).
Cyclicity gives the trace derivative \(\tau(D e^C)\), in particular monotonicity of the trace exponential in self-adjoint order.
The substitution \(y=u/\sqrt{s}\) and dominated convergence give \(M_s(A)\to\tau(e^A)\) as \(s\downarrow0\).

For a real \(v\) write \(Z=v\cdot (X-y)\), \(C=A-Q_{G,y}\).
The derivative of the normalizing factor in direction \(vv^{\mathsf T}\), divided by that factor, is \(v^{\mathsf T}G^{-1}v/2\).
Differentiate \(\tau(Z e^C)\) in the spatial direction \(G^{-1}v\).
The derivatives of \(Z,C\) are \(-v^{\mathsf T}G^{-1}v\) and \(2Z\).
Integration over \(y\) has zero boundary term by the Gaussian bound.
Substituting the resulting formula for the normalization derivative gives
\[
 -\partial_{vv^{\mathsf T}} M_G(A)
  = c_G\int\left(\tau(Z^2 e^C)
       -\int_0^1\tau(Z e^{t C} Z e^{(1-t)C})\,dt\right)dy.           \tag{5}
\]
For matrices the integrand is the integral of the skew information in [Han08, p. 3](../literature/pdf/Han08.pdf#page=3), with the trace convention here and the positive weight \(e^C\).
The following direct proof also gives the coefficient in (1).

Left and right multiplication by \(C\) on \(L^2(\mathcal M,\tau)\) are commuting self-adjoint operators.
Use their joint functional calculus at the vector \(Z\).
The integrand is the expectation, with vector mass \(\|Z\|_2^2\), of
\[
 \frac{e^a+e^b}{2}-\int_0^1 e^{ta+(1-t)b}\,dt
     =\frac{(a-b)^2}{2}\int_0^1 t(1-t)e^{ta+(1-t)b}\,dt .
\]
The scalar identity follows by two integrations by parts.
Consequently the integrand lies between
\(e^{\inf\sigma(C)}\|[C,Z]\|_2^2/12\) and \(e^{\sup\sigma(C)}\|[C,Z]\|_2^2/12\).
Zero integral forces \([C,Z]=0\) at every \(y\) by continuity and faithfulness.
The linear coefficients in \(y\) give commutation of \(v\cdot X\) with every generator since \(G\) is invertible.
The remaining constant gives commutation with \(A\).
These conditions suffice at every metric.
Decompose \(H\) into positive multiples of rank-one projections and integrate along the segment from \(G\) to \(G+H\).
This proves the order and equality assertions, using the limit at zero for the upper bound.
If \(X\) does not commute, the derivative along \(I\) is strictly negative at every positive metric when \(A=0\).

For (1), sum (5) over the coordinate directions and change variables to \(u=\sqrt s\,y\).
Now
\[
 C=-|u|^2+2\sqrt s\,u\cdot X-s\sum_i X_i^2,\qquad
 s^{-1/2}[C,X_i]\longrightarrow 2\sum_j u_j[X_j,X_i].
\]
The two bounds just proved have the same pointwise limit after division by \(s\).
For \(s\le1\) they are dominated after this division by a constant times \((1+|u|^2)e^{-(|u|-R)_+^2}\).
Using \(\pi^{-d/2}\int u_j u_k e^{-|u|^2}du=\delta_{jk}/2\) gives
\(-M'_s(0)/s\to\sum_{i,j}\|[X_i,X_j]\|_2^2/6\).
Integration from zero yields (1).

### An estimate by polynomial relations

The decreasing kernel projections of \(D_m\) have a meet \(p\in N\).
Their common kernel consists of vectors \(\xi\) with \([X_i,X_j]w(X)\xi=0\) for all \(i,j,w\).
This space is invariant under every \(X_k\) by appending \(X_k\) to \(w\).
Since each generator is self-adjoint it reduces the generators, so \(p\) is central in \(N\).
On \(p\) they commute, and every abelian central summand lies in all the kernels.
This constructs \(e=p\).

We claim \(D_m\le C_m Q_y\) simultaneously for every \(y\).
For \(|y|\le R+1\), put \(K=1+R\).
On a unit vector \(\xi\), subtracting the scalar word of length \(h\) by telescoping from the right bounds
\(\|(w(X)-w(y))\xi\|\) by \(hK^{h-1}\|B_y\xi\|\).
Each commutator word of order \(h=|w|+2\) is the difference of two words equal at scalars.
For \(|y|>R+1\), use \(Q_y\ge I\) and the norm bound \(2K^h\) on this difference.
Thus one can take
\[
             C_m=4d^2\sum_{j=0}^m d^j(j+2)^2K^{2j+4}.
\]

The integral of \(c_s e^{-sQ_y}\) on \(e\) is \(e\) by the joint functional calculus and scalar Gaussian integration.
On \(1-e\) use
\[
      -s Q_y\le -sD_m/(2 C_m)-(s/2)Q_y .
\]
Apply trace monotonicity and the upper bound for \(M_{s/2}(-sD_m/(2C_m))\) in this corner, with its restricted finite trace.
All estimates are homogeneous in the trace and the zero corner contributes zero.
The ratio of the two normalization factors gives (2).
For fixed \(m\) let \(s\to\infty\), then let \(m\to\infty\) using normality on the decreasing projections.
This proves the limiting mass.
The same reasoning by order comparison on the complement, or the bound
\(M_s(A)\le e^{\|A\|}M_s(0)\) there when \(A\in N\), gives \(M_s(A)\to\tau(e e^A)\) for \(A=A^*\in N\).

### Recovery by three kernels

On \(e\), each scalar kernel is centered at the joint spectral coordinate and integrates to one.
For the third kernel this follows also from the identity
\[
 \frac{\Gamma(p)\epsilon^{2p-d}}{\pi^{d/2}\Gamma(p-d/2)}
            (Q_y+\epsilon^2 I)^{-p}
   =\int_0^\infty c_{t/\epsilon^2} e^{-t Q_y/\epsilon^2}
                   \frac{t^{p-d/2-1}e^{-t}}{\Gamma(p-d/2)}\,dt.      \tag{6}
\]
It follows from the scalar Gamma integral and spectral calculus.
All three scalar families are dilates of fixed integrable probability densities.
Their convolutions with \(f\) converge uniformly on the compact joint spectrum by uniform continuity in a compact neighborhood and the vanishing tails.
This proves norm convergence on \(e\), including recovery of the integral of each continuous test.

The integrals can be taken in \(L^1\).
For the projection in (3) approximate the indicator from above by continuous functions and use normality, giving a pointwise \(L^1\) limit of continuous maps.
The projection vanishes for \(|y|>R+\delta\).
The other kernels have integrable norm bounds at each scale.
On the complement of \(e\) the error in \(L^1\) is at most \(\|f\|_\infty\) times the total trace mass on that complement.
For the first kernel this mass tends to zero by (2).
For the second use
\[
             1_{[0,\delta^2]}(Q_y)\le \exp(1)\exp(-Q_y/\delta^2).
\]
The ratio of the scalar normalizations is the fixed constant \(\pi^{d/2}/v_d\).
For the third use (6), the unit bound and dominated convergence.
Order in \(\epsilon\) and the equality condition follow by the same positive mixture.
The scale increase is strict if \(X\) does not commute.

For positive integer \(p\) put \(r=\epsilon^2\).
In the convention of [C832](Yin_C_A0832_v1.md#statement),
\[
  \tau((Q_y+r I)^{-p})
      =\frac{2(-1)^{p-1}}{(p-1)!}
             \frac{d^p}{dr^p}F_{\sqrt r}(B_y).
\]
This follows by differentiation under the bounded spectral integral away from zero.
Rectangular columns can be padded with zero columns for square probes, subtracting \(\log\epsilon\) per added input.
On a marked tuple requiring adjoints use the recovered star law of [C844](Yin_C_A0844_v1.md#decision-reviewed-spectral-model) to form its real and imaginary parts.
For coordinates that are already self-adjoint the column is affine in the original marking.

### Support and its limitation

For \(e=1\) apply the [commutative representation](../literature/pdf/AP18.pdf#page=58) to the generated unital \(C^*\)-algebra.
Faithfulness gives positive measure to every nonempty relative open set by testing a nonzero continuous nonnegative function supported there.
Continuous tests determine the projection measure, for instance by increasing approximation of open indicators and then uniqueness of finite measures on all vector states.
The identity \(h(g(X))=(h\circ g)(X)\) gives the pushforward assertion first for continuous tests and then for the measures.
Its support is the image by compactness and positivity on nonempty open preimages.

Generally, the infimum of \(\sum_i\|(X_i-y_i)\xi\|^2\) over unit vectors is the bottom of \(\sigma(Q_y)\).
For infimum zero the telescoping estimate at this fixed \(y\), with a bound depending on \(y\), gives \(|w(y)|\le\|w(X)\|\) for every polynomial \(w\) by applying it along an approximating sequence.
Thus evaluation extends to a character on \(C^*(X)\).
Every character in turn vanishes on \(Q_y\) for its coordinate \(y\), so \(Q_y\) cannot be invertible.
For example take \(\mathcal M=\prod_{n\ge1}M_2(\mathbb C)\) with trace weights \(2^{-n}\) on normalized matrix traces.
Let the two coordinates on block \(n\) be
\[
 \frac1n\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
 \frac1n\begin{pmatrix}1&0\\0&-1\end{pmatrix}.
\]
The square of the first gives the central block projections by spectral calculus, and the two matrices generate each full block.
Hence \(N=\mathcal M,\ e=0\).
The vectors on later blocks are joint approximate eigenvectors at zero.
This distinguishes (4) from the part recovered by the limiting measures.

## Current assessment

[Selected decision](#decision-reviewed-joint-mass)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T02:51 |
| status | open |
| reason | Check the metric derivative, word estimates, normalization, inversion and support comparison at the full stated scope. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Joint spectral mass, order and equality in arbitrary metrics, coefficient at zero, abelian summand and three inversion formulas. |
| argument | [Argument](#argument) | Trace differentiation, polynomial relations on all words, scalar integration, character evaluation and a product example. |
| dependency | [C844](Yin_C_A0844_v1.md#decision-reviewed-spectral-model) | Reconstruction of the marked star law when forming new real coordinates from unstarred probes. |
| support | [C832](Yin_C_A0832_v1.md#statement) | Rectangular logarithm convention. |
| support | [AP18](../literature/pdf/AP18.pdf#page=58) | Standard commutative representation by a spectral measure. |
| support | [CLV23](../audits/literature/CLV23/readme.md#unaudited-discovery-overview) | Shifted column and bottom singular value for matrices. |
| support | [CLL25](../audits/literature/CLL25/readme.md#unaudited-discovery-overview) | Sum of squares and the quadratic gap for a self-adjoint tuple. |
| support | [Han08](../literature/pdf/Han08.pdf#page=3) | Name and normalization of the power commutator formula for matrices. |

### Decision reviewed-joint-mass

| Field | Value |
| --- | --- |
| date | 2026-12-20T02:55 |
| status | proved |
| reason | The metric calculation identifies every direction of equality. The word estimates identify precisely the projection recovered by each of the three inversions, independently of the possible presence of other approximate joint eigenvalues. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Joint spectral mass, order and equality in arbitrary metrics, coefficient at zero, abelian summand and three inversion formulas. |
| argument | [Argument](#argument) | Trace differentiation, polynomial relations on all words, scalar integration, character evaluation and a product example. |
| dependency | [C844](Yin_C_A0844_v1.md#decision-reviewed-spectral-model) | Reconstruction of the marked star law when forming new real coordinates from unstarred probes. |
| support | [C832](Yin_C_A0832_v1.md#statement) | Rectangular logarithm convention. |
| support | [AP18](../literature/pdf/AP18.pdf#page=58) | Standard commutative representation by a spectral measure. |
| support | [CLV23](../audits/literature/CLV23/readme.md#unaudited-discovery-overview) | Shifted column and bottom singular value for matrices. |
| support | [CLL25](../audits/literature/CLL25/readme.md#unaudited-discovery-overview) | Sum of squares and the quadratic gap for a self-adjoint tuple. |
| support | [Han08](../literature/pdf/Han08.pdf#page=3) | Name and normalization of the power commutator formula for matrices. |
| review | [R802](../audits/reviews/Yin_R_A0802_v1.md#finding) | Independent inspection of the full statement and argument, including commutative functional calculus, normalization, limiting measures, and the use of marked reconstruction. |
