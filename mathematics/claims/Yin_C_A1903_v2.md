---
author: Yin
---

# All inverse moments after independent restriction of a radial operator on a free group

A bounded measurable function of tree adjacency can be arbitrarily small throughout large spectral sets.
If it is nonzero almost everywhere, every strict independent restriction of the inputs gives inverse trace moments of all positive orders for the restricted Gram operator.
This holds with no quantitative assumption on the function.
The loss as retention tends to one can exceed any prescribed rate.

I obtained these results for Yin on 26 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route).
The proof uses an order determined by one end of the tree and [C1902](Yin_C_A1902_v1.md#decision-reviewed-ordered-interpolation).
In the estimates for one linear polynomial the doubly exponential scale is related to [Lifshitz tails on the Bethe lattice](../audits/literature/BS11/readme.md#unaudited-discovery-overview).
Here we retain all outputs, including at the spectral parameters inside the adjacency spectrum.
The estimates below do not assume any bounds for a random hopping model.

In the [first proposal](Yin_C_A1903_v1.md#decision-initial) I used the last weighted identity directly for a measurable multiplier.
C1414 states it for group-ring matrices.
I found this scope issue before review and include the passage through positive shifts here.
The statement and the arguments up to (4) are unchanged.

## Statement

Let \(G\) be a free group on \(l\ge2\) generators.
Its left Cayley graph for these generators and their inverses is a regular tree of degree \(d+1=2l\).
Write \(A\) for the adjacency operator divided by \(\sqrt d\), with group trace \(\tau\).
Use the parametrization \(\lambda=2\cos\theta\) for \(0<\theta<\pi\), with angular probability measure \(d\theta/\pi\).
For a bounded Borel function \(f\) on \([-2,2]\) put \(T=f(A)\).
For a mask \(D\) retaining each site independently with probability \(0<x<1\), also written as its diagonal projection, use
\[
           K_x=DT^*TD|_D,\qquad
           a_x(t)=\mathrm t_D\mathbf1_{[0,t^2]}(K_x).
\]
Here \(\mathrm t_D\) is the restricted stationary trace, the expected root diagonal after zero extension, with \(\mathrm t_D(D)=x\).
Use \(a_1\) for the full input.
Define
\[
         \eta(s)=\frac1\pi
              |\{\theta\in(0,\pi): |f(2\cos\theta)|\le s\}|,
\]
where the length is Lebesgue measure.

1. If \(\eta(0)=0\), then for every \(0<x<1\) and every \(r>0\),
   \[
                            \mathrm t_D K_x^{-r}<\infty .                   \tag{1}
   \]
   Zero in the retained space would count as infinite.
   The same conclusion holds for any other deterministic bounded positive convolution operator in place of \(T^*T\) that dominates \(T^*T\).
   The bounds are uniform at each fixed \(r,x,d\) over families admitting a common \(s>0\) with \(\eta(s)\) sufficiently small depending only on \(r,x,d\).

2. For every \(0<x<1\) set \(q=1-x\).
   For \(t>0\) and integers \(k\ge1\) with \(2k\eta(4t/\sqrt q)\le q/16\) we have
   \[
                       a_x(t)\le (d+1)^2 d^k e^{-q d^k/8}.                 \tag{2}
   \]
   In particular take \(T=A-\lambda\), \(\lambda\in[-2,2]\), and set \(\alpha=1\) for \(|\lambda|<2\), \(\alpha=1/2\) for \(|\lambda|=2\).
   For sufficiently small \(t>0\),
   \[
         \exp(-\exp(Ct^{-\alpha}))\le a_x(t)
                           \le\exp(-\exp(ct^{-\alpha})),                  \tag{3}
   \]
   with \(C,c>0\) allowed to depend on \(x,\lambda,d\).
   At \(\lambda=0\) multiplication by \(\sqrt d\) gives the ordinary integral adjacency matrix, with the same estimates after changing constants.

3. Given any nondecreasing finite \(h:[1,\infty)\rightarrow[0,\infty)\), one can take an injective positive contraction \(T=f(A)\) such that
   \[
          L_x=-\mathrm t_D\log K_x\ \ge\ 1+h(1/(1-x))
                                 \qquad(3/4\le x<1),                      \tag{4}
   \]
   while (1) holds at each \(0<x<1\) and \(L_1=+\infty\).
   One can arrange that even the weighted losses of [C1414 (3)](Yin_C_A1414_v1.md#distances) are infinite for every \(\beta>0\).
   This example uses measurable spectral calculus and gives no counterexample for integral group-ring matrices.

## Argument

### Coordinates directed toward an end

Fix an end of the tree.
Every vertex has one parent toward the end and \(d\) children.
Give each vertex an integer level increasing by one from parent to child, setting the level of the root to zero.
There is no requirement that this choice be stationary.
Define
\[
             U\delta_v=d^{-1/2}\sum_{w\text{ child of }v}\delta_w .
\]
Then \(U\) is an isometry, \(A=U+U^*\), and \(U^j U^{*j}\) averages on each block of \(d^j\) descendants at distance \(j\) of a common vertex.
These projections decrease strongly to zero, since their diagonal entries are \(d^{-j}\).
With \(W=\ker U^*\) and \(P_W=I-UU^*\), telescoping proves
\[
         \ell^2(G)=\bigoplus_{j\ge0} U^j W,\qquad
         \xi=\sum_{j\ge0} U^j w_j,\qquad w_j=P_W U^{*j}\xi .               \tag{5}
\]
The transform sending \(U^j w\) to \(s_j(\theta)w\), \(s_j=\sqrt2\sin((j+1)\theta)\), is unitary onto the angular space of square integrable \(W\)-valued functions by the sine basis.
It sends \(A\) to multiplication by \(2\cos\theta\) by the sine addition law, also at \(j=0\).

For \(\xi=\delta_v\), the vectors \(w_j\) are in distinct levels, each \(j\) levels above \(v\), and
\[
                   \|w_j\|^2=(1-d^{-1})d^{-j}.
\]
Thus the root spectral measure has angular density
\((1-d^{-1})\sum_{j\ge0}d^{-j}|s_j(\theta)|^2\), bounded by two and strictly positive on \((0,\pi)\).
This proves in particular that \(\eta(0)=0\) is exactly injectivity of \(T\).

### Recovering one coefficient on an angular set

Let \(E\subset(0,\pi)\) have angular measure \(\eta\le1/8\), and write \(J=(0,\pi)\setminus E\).
For each \(j\ge0\) we need a scalar function \(b_j\) supported in \(J\), with sine coefficients zero below \(j\) and one at \(j\), satisfying
\[
            \|b_j-s_j\|_2^2\le C\eta(j+1)\exp(C\eta(j+1)).                \tag{6}
\]
We give the elementary polynomial estimate used to construct these functions.

For \(P=\sum_{i=0}^j c_i s_i\), extend by odd symmetry to the circle with normalized arc measure and extend \(J,E\) by reflection.
Writing \(z=e^{\mathrm i\theta}\), \(z^{j+1}P\) is an ordinary polynomial \(R\) of degree at most \(N=2j+2\).
We claim
\[
          \|P\|_2^2\le C N e^{C N\eta}\|\mathbf1_J P\|_2^2.                \tag{7}
\]
Take \(P\ne0\) and \(M=\max_{|z|=1}|R(z)|\).
By the maximum principle applied also to \(z^N R(1/z)\), the bound in \(|z|\le1+1/N\) is \(e M\).
Cauchy's derivative estimate therefore bounds \(|R'|\) on the unit disk by \(eNM\).
At a maximum point \(\zeta\), put \(r=1-1/(4eN)\).
Then \(|R(r\zeta)|\ge 3M/4\).

Off a set of normalized measure at most \(a=\eta+1/(8N)\), we have
\(|R|\le m=\sqrt{8N}\|\mathbf1_J P\|_2\), by the squared integral on \(J\).
An arc of normalized length \(2a\) centered at \(\zeta\) contains good points of measure at least \(a\).
On this arc the Poisson kernel at \(r\zeta\) is at least \(c/(Na^2)\), since \(1-r\) is a constant times \(1/N\) and the chord distance to \(\zeta\) is at most \(2\pi a\).
Thus the harmonic measure of the good set is at least \(c/(Na)\).
If \(m<M\), the subharmonic mean inequality for \(\log|R|\) yields
\[
              \log(3M/4)\le\log M-\frac{c}{Na}\log(M/m).
\]
One may first use \(\log(|R|+\varepsilon)\) and pass to the limit.
Hence \(M\le m\exp(C(1+N\eta))\), also when \(m\ge M\), proving (7).

Let \(V_j\) synthesize the first \(j+1\) sines and put \(B_j=V_j^*\mathbf1_J V_j\).
This is a positive contraction with inverse of norm at most \(CN e^{CN\eta}\) by (7).
Take
\[
                       b_j=\mathbf1_J V_j B_j^{-1}e_j
\]
where the coordinate indices start at zero.
It has the required initial coefficients and squared norm \(\langle B_j^{-1}e_j,e_j\rangle\).
Since \(B_j^{-1}-I\le\|B_j^{-1}\|(I-B_j)\), the excess above one is at most
\(\|B_j^{-1}\|\|\mathbf1_E s_j\|_2^2\le 2\eta\|B_j^{-1}\|\).
This proves (6).

### Interpolation for an arbitrary injective multiplier

Fix \(s>0\) and take \(E=\{|f(2\cos\theta)|\le s\}\).
For \(\delta_v\) use the \(w_j\) above and replace its transformed vector \(\sum_j s_j w_j\) by \(\sum_j b_j w_j\).
Let \(z_v\) be the inverse transform of the latter vector.
For sufficiently small \(\eta=\eta(s)\), orthogonality of the \(w_j\) and (6) give convergence and
\[
             \|z_v-\delta_v\|^2
             \le (1-d^{-1})\sum_{j\ge0}d^{-j} C\eta(j+1)e^{C\eta(j+1)}
             \le C_d\eta .                                               \tag{8}
\]
Every term of the difference from index \(j\) uses only \(U^k w_j\) with \(k>j\), hence is supported strictly below \(v\) in the sense of larger level.
In particular \(\|z_v\|^2\le1+C_d\eta\).
The transform of \(z_v\) is supported on \(J\).
Dividing it there by \(\overline{f(2\cos\theta)}\) gives a vector \(u_v\) in the original Hilbert space after inverse transform, with
\[
                        T^*u_v=z_v,\qquad
                   \|u_v\|\le (1+C_d\eta)^{1/2}/s .
\]
This construction is simultaneous for the sites, without an operator norm bound on the matrix of all columns \(u_v\).

Order any finite set by increasing level, breaking ties arbitrarily.
We have [C1902 (1)](Yin_C_A1902_v1.md#decision-reviewed-ordered-interpolation) with \(\epsilon=\sqrt{C_d\eta}\) and the displayed bound on \(\|u_v\|\).
Given \(x,r\), take \(p=(1+x)/2\) and \(r'=\max(2,r)\).
As \(\eta(s)\downarrow0\), we may choose \(s>0\) so that \(\sqrt{C_d\eta(s)}\le(1-p)/(128\sqrt{r'})\).
The [moment bound of C1902 (4)](Yin_C_A1902_v1.md#decision-reviewed-ordered-interpolation) gives (1) at \(r'\).
It follows at \(r\) by the finite mass of the spectral measure.
The choices give exactly the asserted uniformity.
For a dominating operator its retained compression dominates \(K_x\), so its spectral mass below each threshold is at most that of \(K_x\).
Indeed the smaller spectral space of the dominating operator intersects the strictly higher space of \(K_x\) trivially, giving the dimension comparison by projection and polar decomposition.
Integrating the counts proves the asserted extension, without operator monotonicity of the inverse powers.

### How many coordinates can carry the mass?

If \(\xi\) in (5) has transform supported on an angular set of measure \(\eta\), Cauchy–Schwarz gives
\[
             \|w_j\|^2\le 2\eta\|\xi\|^2,\qquad
     \|(I-U^k U^{*k})\xi\|^2\le 2 k \eta\|\xi\|^2.                         \tag{9}
\]
In particular the concentration test in [C1901](Yin_C_A1901_v1.md#decision-reviewed-sparse-concentration) here satisfies
\[
                  \theta_m(s)\le C_d\,\eta(s)\log(2m).
\]
In fact take \(k=\lceil\log_d(2m)\rceil\).
The first \(k\) terms cost at most \(\sqrt{2k\eta}\|\xi\|\) in norm.
On \(m\) coordinates each later term \(U^j w_j\) has norm at most
\(\sqrt{m d^{-j}}\|w_j\|\) by averaging over the descendants, so their norms there sum to at most \(C_d\sqrt\eta\|\xi\|\).
When the small angular sets stay in a compact subinterval of \((0,\pi)\), the angular density at the root also gives \(\eta(s)\le C a_1(s)\).

For a direct proof of (2) let \(s=4t/\sqrt q\) and take a unit vector \(\xi\) in the retained spectral projection counted by \(a_x(t)\).
Since \(\|T\xi\|\le t\), its norm outside the angular set for \(s\) is at most \(t/s=\sqrt q/4\).
Applying (9) to the part inside gives
\[
                       \|(I-U^k U^{*k})\xi\|\le\sqrt q/2 .                \tag{10}
\]
Call a descendant block of depth \(k\) exceptional if fewer than \(q d^k/2\) of its vertices are omitted.
On a nonexceptional block the constant projection of a vector supported on retained sites has squared norm at most \(1-q/2\) times the squared norm there, by Cauchy–Schwarz.
Thus no vector as in (10) can vanish on all exceptional blocks.

The blocks used in (10) depend on the chosen end.
For a stationary set take the union of the exceptional blocks available over **all** choices of end.
At a given vertex the candidate blocks containing it have centers at distance \(k\), and at most \(d+1\) choices of the excluded parent direction for a center.
Thus there are at most \((d+1)^2 d^k\) candidates.
For a block of \(N=d^k\) sites the probability of fewer than \(qN/2\) omissions is bounded by
\[
   e^{qN/2}(1-q+q e^{-1})^N\le e^{-qN/8}
\]
by Markov's inequality for the exponential of the negative count.
Projection onto this union is injective on the spectral subspace by (10).
Both projections are stationary, so polar decomposition bounds \(a_x(t)\) by the expected root indicator of the union.
This proves (2).

### Matching scales for a linear polynomial

For \(\lambda=2\cos\theta_0\) with \(0\le\theta_0\le\pi\), the angular measure of \(|2\cos\theta-\lambda|\le s\) is at most \(C_\lambda s^\alpha\) for small \(s\), by the nonzero derivative in the interior and quadratic contact at the ends.
Take \(k=\lfloor c' t^{-\alpha}\rfloor\) in (2) with \(c'>0\) small enough.
Absorbing the factor exponential in \(k\) gives the upper bound in (3).

For the lower bound choose \(w\in W\) a unit vector equal to the normalized difference of two children of one vertex.
Use a nonzero twice continuously differentiable real function \(b\) supported in a compact subinterval of \((0,1)\).
For a large integer \(N\) let
\[
                   v_N=\sum_{j=0}^N e^{\mathrm i j\theta_0}
                                       b(j/N) U^j w .
\]
Its norm is comparable with \(\sqrt N\) by orthogonality and the Riemann sum.
The coefficients of \((A-\lambda)v_N\) are the two neighboring terms minus \(2\cos\theta_0\) times the middle one.
After the phase is removed the differences are \(O(1/N)\), and \(O(1/N^2)\) when \(e^{\mathrm i\theta_0}=e^{-\mathrm i\theta_0}\), by the ordinary second difference estimate.
The support of \(b\) avoids any endpoint correction for large \(N\).
Thus the normalized vector has residual at most \(C_\lambda N^{-1/\alpha}\) and support size at most \(2\sum_{j=0}^N d^j\).
Choose \(N=\lceil C' t^{-\alpha}\rceil\) so that the residual is at most \(t/2\).
Keeping this entire support gives the lower bound in (3) by [C1901 (2)](Yin_C_A1901_v1.md#decision-reviewed-sparse-concentration), applied after scaling both operator and threshold by the same constant if needed.

### The loss at full retention

Let \(u\) be the cumulative distribution function of \(A\) evaluated on its own spectral variable.
It has uniform distribution on \((0,1)\) since the angular density identified after (5) is positive in the interior and has no atoms.
With \(h\) as in part 3, put
\[
             \ell(u)=\frac{1+h(2/u)}u,\qquad f=\exp(-\ell(u)).
\]
This defines a bounded Borel function, with arbitrary endpoint values on null sets.
It has \(\eta(0)=0\), so (1) applies.
The original logarithmic loss is \(2\int_0^1\ell(u)\,du=+\infty\).

Since \(\ell\) is nonincreasing, the full spectral mass for \(T\) through \(e^{-\ell(2q)}\) is at least \(2q\).
Intersecting this space with the retained inputs loses dimension at most \(q\), and on the intersection the norm of \(T\) is at most \(e^{-\ell(2q)}\).
The spectral dimension comparison gives
\(a_x(e^{-\ell(2q)})\ge q\).
Hence
\[
                 L_x\ge 2q\,\ell(2q)=1+h(1/q),
\]
proving (4).
Replacing \(h(t)\) by \(h(t)+e^t\) makes the integral against \(\beta q^{\beta-1}dq\) infinite for every \(\beta>0\).

For completeness, we justify the identity for the weighted loss of this multiplier.
Use independent uniform labels \(U_y\) on the sites.
Let \(d_y\) be the distance from \(T\delta_y\) to the closed span of \(T\delta_z\) with \(U_z<U_y\).
For \(q\in[0,1)\) the sites \(U_y<1-q\) retain all their predecessors.
We claim
\[
           L_{1-q}=\mathbb E\big[\mathbf1_{\{U_e<1-q\}}(-\log d_e^2)\big].
                                                                        \tag{11}
\]
To pass from [C1414 (4)](Yin_C_A1414_v1.md#diagonal-traces-of-closed-paths), first keep a fixed shift \(a>0\).
Take real polynomials \(P_j\) on \([-2,2]\) with values in \([0,1]\) converging in the squared integral of the root spectral measure to \(f\).
They exist by density of continuous functions, truncation to \([0,1]\) and uniform polynomial approximation with an affine rescaling.
The matrices \(P_j(A)\) have finite propagation and converge strongly to \(T\), since the columns converge in norm by right translation and the norms are bounded.
The same is true of their squares.
Apply C1414 (4) to \(P_j(A)^2+aI\) on the retained coordinates with their indicated order.
For every mask the logarithms of these compressions converge strongly on the retained domain by polynomial approximation on \([a,1+a]\).
On the event that the root is retained, the minimum of the form with root coordinate one on its predecessors and itself equals the reciprocal root diagonal of the inverse on that set.
This follows by completing the square or by Cauchy–Schwarz in the positive definite form, and finite vectors suffice by density.
Those inverse diagonals converge by the same uniform spectral bounds.
Both logarithms are bounded by constants depending only on \(a\), so we can take expectations and pass to the limit.
Letting \(a\downarrow0\), the minima decrease to \(d_e^2\) by testing each fixed finite input.
Monotone convergence after subtraction from a common upper bound gives (11) also with infinite loss.

Finally integrate (11) against \(\beta q^{\beta-1}dq\).
Tonelli gives the weighted expectation
\(\mathbb E[(1-U_e)^\beta(-\log d_e^2)]\)
with the convention of [C1414 (3)](Yin_C_A1414_v1.md#decision-reviewed-random-past).
The fixed-retention result therefore gives no general weighted loss estimate even at arbitrarily large fixed positive weight exponent for measurable multipliers.

## Current assessment

[Selected decision](#decision-reviewed-radial-inverses)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T04:04 |
| status | open |
| reason | This version includes a shifted approximation for the final identity. Independent inspection of the full statement and argument is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All inverse trace moments, the general block bound, the two scales for a linear polynomial and arbitrarily fast endpoint loss. |
| argument | [Argument](#argument) | Tree isometry, trigonometric interpolation, all estimates (1)–(11), the invariant exceptional set, trial vectors and spectral examples. |
| dependency | [C1902](Yin_C_A1902_v1.md#decision-reviewed-ordered-interpolation) | Ordered finite interpolation and the strictly smaller retention in the inverse trace bound. |
| dependency | [C1901](Yin_C_A1901_v1.md#decision-reviewed-sparse-concentration) | Concentration on finite coordinate sets and the finite support lower bound (2). |
| dependency | [C1414](Yin_C_A1414_v1.md#decision-reviewed-random-past) | The shifted order formula (4) for finite propagation and the weighted expectation in (3), with the passage to the measurable example proved here. |

### Decision reviewed-radial-inverses

| Field | Value |
| --- | --- |
| date | 2026-12-26T04:07 |
| status | proved |
| reason | I accept v2 with R1867 after checking the one-sided interpolation, the invariant union over all possible ends and the fixed-shift passage for measurable multipliers. This use of C1414 replaces the unsupported direct application at the end of v1. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All inverse trace moments, the general block bound, the two scales for a linear polynomial and arbitrarily fast endpoint loss. |
| argument | [Argument](#argument) | Tree isometry, trigonometric interpolation, all estimates (1)–(11), the invariant exceptional set, trial vectors and spectral examples. |
| dependency | [C1902](Yin_C_A1902_v1.md#decision-reviewed-ordered-interpolation) | Ordered finite interpolation and the strictly smaller retention in the inverse trace bound. |
| dependency | [C1901](Yin_C_A1901_v1.md#decision-reviewed-sparse-concentration) | Concentration on finite coordinate sets and the finite support lower bound (2). |
| dependency | [C1414](Yin_C_A1414_v1.md#decision-reviewed-random-past) | The shifted order formula (4) for finite propagation and the weighted expectation in (3), with the passage to the measurable example proved here. |
| review | [R1867](../audits/reviews/Yin_R_A1867_v1.md#finding) | Independent review of the entire v2 statement and proof, including (11) and the absence of an endpoint implication. |
