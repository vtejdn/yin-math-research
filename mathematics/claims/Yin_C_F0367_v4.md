---
author: Yin
---

# Principal trims for two powers of independent real Wigner matrices

<a id="statement"></a>
## Two scalar trims for every fixed pair of powers

Fix integers \(p,q\ge2\) and put \(P(x,y)=1+x^p y^q+yx\).
In each dimension take independent real symmetric Wigner colors \(X_N,Y_N\); in each color the strict upper entries have a fixed centered real law of variance one divided by \(\sqrt N\), the diagonals have a fixed centered real law of finite second moment divided by \(\sqrt N\), and all upper coordinates are independent.
Permit arbitrary coupling across dimensions as in [F0012](../tasks/Yin_T_F0012_v3.md#contract).
Let \(u(w)=\tau\log|P(s_x,s_y)-w|\) for two free standard semicirculars.
Choose deterministic principal sets with \(n=N-o(N)\); restrict both inputs first, keeping the original normalization, and evaluate \(P\) there.
For the ascending singular values \(t_1(w),\ldots,t_n(w)\) of the resulting \(P(X,Y)-wI\), set \(b_j(w)=N^{-1}\sum_{a=j+1}^{n}\log t_a(w)\) and \(h_n=\lceil\log(n+3)\log\log(n+3)\rceil\).
Almost surely under each coupling,
\[
 b_{h_n}\longrightarrow u,\qquad b_{2h_n}\longrightarrow u,\qquad
 (h_n/N)\log^-t_{2h_n+1}\longrightarrow0
 \quad\text{in local planar }L^1.
\]
For each fixed deterministic sequence \(w_N\to w\notin\mathbb R\), \(b_{h_n}(w_N),b_{2h_n}(w_N)\to u(w)\) almost surely.
The constants may depend on the fixed powers, the entry laws and the chosen compact nonreal region.
No ordinary-determinant lower bound is part of this statement.
The [previous quartic trims](Yin_C_F0367_v3.md#statement) treated \(p=q=2\).

<a id="rectangles"></a>
## A fixed scalar vector tested by a power of the independent color

Put \(d=p+q,\ D=d+5\), and fix a compact set of nonreal shifts with \(|{\rm Im}\,w|\ge c>0\).
On an old near-full principal minor of size \(l\), write \(K=\max(2,\|X\|,\|Y\|)\).
The full input norm guard \(K\le N^2\) fails with \(O(N^{-3})\) by the expected squared Hilbert--Schmidt norms of the two full matrices.
Its complement is added after the independent coordinate tests.

On the left, the adjoint scalar equation uses \(P^*=1+Y^qX^p+XY\).
For a unit vector \(f\) with adjoint residual at most \(N^{-12D}\), set \(t=\|X^p f\|\).
The spectral theorem gives \(\|Xf\|\le t^{1/p}\).
Taking imaginary parts in the scalar numerical range yields \(c-N^{-12D}\le K^q t+K t^{1/p}\).
On the guard this forces \(t>N^{-3D}\) for all large \(N\).
On the right use \(t=\|Y^q f\|\) and \(c-N^{-12D}\le K^p t+K t^{1/q}\), with the same conclusion.

Condition on \(X\) for the left test and first fix a deterministic unit vector \(f\) in this conditioning.
Choose the real or imaginary part \(g\) of \(X^p f\) with norm at least \(t/\sqrt2\).
Select \(\lfloor l/(q+1)\rfloor\) coordinates of largest magnitude for \(I_0\), and partition the remaining coordinates into \(q\) disjoint sets \(I_1,\ldots,I_q\) of sizes comparable with \(l\).
Then \(\|g_{I_0}\|\ge c_q t\).
Leave the \(q\) rectangles joining consecutive sets and their reflected transposes unrevealed, fixing the other coordinates of \(Y\).
These rectangular blocks have independent original strict upper entries.
The choice between real and imaginary parts, the panels and any prescribed target are fixed before the rectangle draws.
Take the Cartesian alternating difference through all \(q\) rectangles in \(P^*f\), and test its selected real or imaginary part on \(I_q\).
The affine term disappears since \(q\ge2\).
In the term of degree \(q\) every selected rectangle must occur once.
A walk of length \(q\) ending at \(I_q\) and traversing all \(q\) distinct edges of this path necessarily starts at \(I_0\) and uses each edge in increasing order.
Thus the result is the product \(U_q\cdots U_1g_{I_0}\) of the independent differences with their actual \(N^{-1/2}\) normalizations.
The symmetric reverse walks contribute on the opposite end and do not enter the test on \(I_q\).
For a nonzero fixed input \(v\), the map of the unnormalized independent coordinates of \(U_j\) onto its output has \(|I_j|\) singular values \(\|v\|/\sqrt N\) after normalization.
The [finite-variance input projection estimate](Yin_C_F0186_v41.md#flattening) for differences of the fixed law (variance two) therefore bounds \(\|U_j v\|\ge c_q'\|v\|\) except with \(Ce^{-cl}\), uniformly in \(v\).
Condition successively on the earlier rectangles.
The [Cartesian difference argument for original rectangles](Yin_C_F0186_v42.md#word-spread) then gives
\[
 \Pr\{\|P^* f-b\|\le c_1\|X^p f\|\mid X\}\le C e^{-c_2 l}
 \qquad(\|X^p f\|>0)
\]
for any target \(b\) fixed in this conditioning.
Indeed, all \(2^q\) evaluations are small with probability at least the conditional event probability to power \(2^q\), whereas their alternating difference has norm at least \(c_q''t\) except with the displayed exponential error.
Choose \(2^q c_1<c_q''\).
For a right vector condition on \(Y\) and apply the same \(p\)-rectangle argument to \(X^pY^q f\), with threshold \(c_1\|Y^q f\|\).
This argument allows different laws for the two colors and requires no residual or norm guard on the variable being resampled.

<a id="directions"></a>
## Direction bounds for the powers of the frozen color

For any polynomial \(F(x)=\sum_{j=0}^m a_jx^j\) with \(\sum |a_j|^2=1\) and \(m\le d\), take \(\delta=N^{-\gamma}\), where \(0<\gamma<1/4\) is sufficiently small for the [uniform real-center count](Yin_C_F0351_v12.md#real-trim).
The set \(\{x\in[-N^2,N^2]:|F(x)|\le N^{-4D}\}\) is covered by at most \(m\) intervals of radius \(2\delta\) from a fixed \(\delta\)-mesh.
Otherwise \(m+1\) points separated by \(\delta\) can be selected before rounding centers to the mesh.
Lagrange interpolation there bounds the coefficients by \(C_m(1+N^2)^m\delta^{-m}N^{-4D}\), contradicting their normalization for large \(N\).
For \(m=0\) the sublevel set is empty.
The proof is valid also when the leading coefficient is arbitrarily small.

For up to \(N\) prescribed nested minors with \(l/N\to1\) uniformly, row-rank concentration and the uniform expected \(O(\delta)\) interval mass bound in the cited proof give ranks \(O(l/\log^2 N)\) on every mesh interval, outside \(O(N^{3+\gamma}e^{-cN/\log^4 N})\) for each color.
If \(\|F(X)f\|\le N^{-20D}\) for a left near-vector, \(f\) is within \(N^{-16D}\) of the spectral space of one such union of at most \(m\) intervals.
Condition on \(X\); the number of these unions is at most \((C N^{2+\gamma})^m\) and their dimensions are \(O_d(l/\log^2 N)\).
Use \(N^{-12D}\)-nets for their complex unit spheres and the compact set of parameters, of total log size \(O_d(l/\log N)\).
After projecting, normalizing and choosing net points \(f_0,w_0\), the norm guard and \(\|P\|\le C_d N^{2d}\) give scalar residual \(O(N^{-12D+2d})\) and \(\|X^p f_0\|\ge N^{-3D}/2\) for large \(N\).
This costs less than the threshold of the fixed-vector estimate with target \(\bar w_0 f_0\).
The exponential conditional failure bounds therefore exclude such a vector, even after the net and minor unions.
Use the full norm and count exceptions as separate original-law events rather than conditioning the fresh rectangles on them.
The same reasoning for the right frame uses \(Y\) and target \(w_0 f_0\).
Consequently outside summable exceptions every unit scalar vector with residual at most \(N^{-12D}\) has
\[
  \|F(X) f\|\ge N^{-20D}\ \text{on the left for }\deg F\le p,
  \qquad
  \|F(Y) f\|\ge N^{-20D}\ \text{on the right for }\deg F\le q
\]
for all polynomials with the indicated coefficient normalization.
Each minor's usable event for the subsequent fresh site is a property of that minor alone.

<a id="channels"></a>
## Selecting the actual incoming columns and outgoing rows

Let \(c_1,\ldots,c_d\) be the consecutive letters of \(x^p y^q\).
Index the affine pencil by \(0,\ldots,d\).
The root row has blocks \(L_{00}=(1-w)I,\ L_{01}=X,\ L_{0d}=Y\).
Every other channel has diagonal \(-I\); for \(1\le j\le d-2\) put \(L_{j,j+1}=c_{j+1}(X,Y)\), and close the two paths by \(L_{d-1,0}=Y,\ L_{d,0}=X\).
Its scalar Schur complement over the triangular auxiliary block is \(P(X,Y)-wI\).
On the long path a right near-kernel vector is a graph over its physical \(f\) with component \(c_{j+1}\cdots c_d f\) at \(1\le j\le d-1\); the short component is \(X f\).
A left vector over \(g\) has component \(c_j\cdots c_1 g\) at those indices and short component \(Yg\).
For input residual at most \(\tau=N^{-100D}\), these graph formulas have errors at most \(C_d(1+K)^{d-2}\tau\) by back substitution, and the scalar residual is at most \(C_d(1+K)^{d-1}\tau\).
The first component of a unit vector therefore has norm at least \(N^{-3D}\) on \(K\le N^2\), for large \(N\).
The corresponding normalized scalar residual is less than \(N^{-12D}\).

Select incoming columns \(1,\ldots,p,\ p+1,\ d\).
The first \(p\) contribute the coefficients \(g,Xg,\ldots,X^{p-1}g\) of one raw \(X\) column, and the last two contribute \(X^pg,g\) of the independent \(Y\) column.
Select outgoing rows \(p,\ldots,d-1,\ p-1,\ d\).
The first \(q\) contribute \(Y^{q-1}f,\ldots,f\) of the \(Y\) column, while the last two contribute \(Y^qf,f\) of the \(X\) column.
In both cases the stated expressions are up to the preceding graph errors and the common conjugation convention of the adjoint test.
The indices within each list are distinct because \(p,q\ge2\).
For a unit auxiliary direction at least one of its two color coefficient subvectors has norm at least \(1/\sqrt2\).
Apply the polynomial-direction bound to that group's normalized coefficients and the normalized scalar vector.
On the whole low singular space the combined raw coefficient norm is at least \(\rho=N^{-25D}\) after restoring the first-component norm and subtracting the graph errors.
This tests each auxiliary direction on one low singular vector at a time, with no bound involving two separately chosen frame vectors.

<a id="assembly"></a>
## The principal trims and the adjacent loss

There are \(p+2\) useful incoming and \(q+2\) useful outgoing directions, and \(d+1\) new physical coordinates per site.
Apply the [unequal-volume singular-product inequality](Yin_C_F0366_v1.md#statement), interchanging the sides using the adjoint if fewer directions are incoming.
For old retained index \(r\), put \(s=(d+1)l-r\).
When \(s\ge4(d+4)\), if fewer than \(s/2\) singular values are at most \(\tau\), old compression alone supplies \(p_{r+d+4}(L')\ge\tau^{d+4}p_r(L)\), where \(p_j\) multiplies the largest \(j\) values.
Otherwise both required tails, after removing at most \(r+\max(p+2,q+2)\) singular directions, contain at least \(\lfloor s/4\rfloor\) low directions.
Min--max on these spaces gives that many singular values at least \(\rho\) of each directed raw input map.
The [finite-variance projected-column and net argument](Yin_C_F0367_v1.md#rectangular-step) applies to the actual stacked independent strict upper columns.
For a fixed auxiliary direction it gives normalized projected norm at least \(c\rho\sqrt{s/N}\) outside \(Ce^{-cs}\), conditional on the old minor.
On the raw norm guard \(\|g_{\rm raw}\|\le N^2\) of conditional failure \(O(N^{-3})\), fixed-dimensional meshes of size \(N^{-30D}\) in both unit spheres preserve inverse-polynomial floors since the normalized map is \(O_d(N^{3/2})\)-Lipschitz.
Take the union of the two failure bounds before applying the volume inequality, so reflected shared entries keep their original joint law.
The retained index gains \(d+4\) at a cost \(N^{-C_d}\); the deficit decreases by three with conditional failure at most \(N^{C_d}e^{-cs}+O(N^{-3})\).
The corner diagonals are arbitrary in the volume inequality.

For \(j=h_n\) or \(2h_n\), begin at \(l=n-b\), \(b=\lfloor n/\log^3(n+3)\rfloor\), with deficit \(3b+j\).
The \(b\) additions end at \(j\), cost \(O_d(b\log N)=o(N)\) in the unnormalized log, and have summable total failures since \(s\ge h_n\), \(h_n/\log N\to\infty\), and \(bN^{-3}\le N^{-2}\).
Charge the global norm, old directional and count guards at their original probabilities, without conditioning any new column on later success.
The initial scaled pencil has triangular auxiliary pivot and full scalar complement \(1+a^d x^p y^q+a^2 yx-w\) with \(a=\sqrt{l/N}\to1\).
It is a nonzero free polynomial for \(1/2\le a\le2\) and all shifts in a compact set.
The [uniform free singular counts](Yin_C_F0352_v1.md#statement), [finite two-moment comparison](Yin_C_F0195_v4.md#free-background) and [initialization of the retained logarithm](Yin_C_F0367_v1.md#trim) therefore apply.
At a sufficiently small inverse-power cutoff the initial count below it is \(o(l/\log^3 N)\) outside summable failures, the clipped potential has the free limit, and removing the other initial \(O(b+j)\) factors costs at most \(O_d((b+j)\log N)\) in the lower comparison.
The endpoint fixed clip and decreasing free regularization supply the upper limit.
Triangular factors and their inverses have polynomial norm on the guard; the [omitted-factor comparison](Yin_C_F0186_v41.md#assembly) therefore removes the auxiliary units at cost \(O_d(j\log N)\), including singular shifts by continuity.
This proves the two scalar limits at each prescribed converging nonreal sequence.

Fubini gives planar almost-everywhere convergence in each coupling.
On a bounded disk, truncate the two inputs at magnitude \(L\ge1\) and telescope the words of degree at most \(d\).
The singular count above \(C_R(1+L)^d\) is bounded by a fixed multiple of the sum of input counts above \(L\); the principal restrictions are dominated in singular values by the original full inputs.
Integrating yields a uniform bound on normalized positive logs from the [pathwise positive-log control](Yin_C_F0186_v4.md#positive-tail).
The retained log is bounded below by the full monic scalar log minus this envelope, and its negative part has bounded disk \(L^2\) norm by Jensen for the translated negative logarithmic kernel.
Uniform integrability gives the local planar \(L^1\) claims for both trims.
The adjacent negative loss multiplied by \(h_n\) is bounded by \(N(b_{2h_n}-b_{h_n})\) plus the \(h_n\) positive logs at positions \(h_n+1,\ldots,2h_n\).
Their sum is \(O_d(h_n\log N)\) on the polynomial guard, completing the stated adjacent estimate.

## Current assessment
[Selected decision](#decision-two-powers-trims-reviewed)

## Assessment history

### Decision two-powers-trims-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T18:49 |
| status | open |
| reason | The two independent-color power tests give \(p+2\) and \(q+2\) selected directions, which control the two principal truncations of this family. The fixed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Principal trims](#statement) | Every fixed pair \(p,q\ge2\), the original real two-moment laws, both principal cuts, nonreal moving shifts, local planar limits and the adjacent loss. |
| argument | [Power-rectangle argument](#rectangles) | Conditional fixed-vector lower bound, polynomial direction tests, actual two-path realization and full retained-product iteration. |
| support | [Coefficient sublevels](#directions) | Low polynomial values, spectral windows, conditional measurability and joint finite-dimensional nets. |
| support | [Physical channels](#channels) | Exact selected indices and projected-coefficient bounds for the actual fresh two-color border. |
| support | [Product and potential limits](#assembly) | Constant deficit decrease, finite-variance initialization, principal normalization and local planar passage. |

### Decision two-powers-trims-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T18:55 |
| status | proved |
| reason | The two principal trims and adjacent loss for each fixed pair of powers have passed independent whole-proof review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Both principal trims](#statement) | Every fixed pair of powers at least two under the original real two-moment Wigner laws. |
| argument | [Principal-trim proof](#rectangles) | Independent rectangles, selected channels, initialization and both trims. |
| review | [Independent whole-proof review](../audits/reviews/Yin_R_F0375_v4.md#two-powers-trims-whole-proof) | Original real Wigner laws, arbitrary size coupling, two scalar trims and adjacent loss. |
