---
author: Yin
---

# Overlapping real alternating coefficients with arbitrary alternating drift

<a id="statement"></a>
## The original overlapping color sample

For \(v\in\mathbb R^3\) let \([v]_\times h=v\times h\).
Take any fixed number \(g\) of independent original real Wigner colors \(W_{c,N}\), each with fixed centered raw strict upper law of variance one and finite fourth moment, and fixed centered independent real diagonal law of finite second moment; normalization and reflections are those of [F0013](../tasks/Yin_T_F0013_v1.md#input-model).
Fix \(a,v_1,\ldots,v_g\in\mathbb R^3\) with \(V=(v_1,\ldots,v_g)\) of rank three.
At physical size \(N\) consider the prescribed center zero of
\[
  H_N=i[a]_\times\otimes I_N+i\sum_{j=1}^g [v_j]_\times\otimes W_{j,N}.
\]
The three coordinates of a new edge \(\sum_j v_j\xi_j\) may depend on the same original upper variables.
A scalar translation of the pencil and its tested center gives the identical question.
This version keeps the fixed [three-direction constant transformations](Yin_C_F0376_v4.md#statement) at their scope and addresses the overlapping real variables and the alternating drift.

Let \(C=VV^\mathsf T>0,\ d=\|C^{-1/2}a\|\), and let \(\mu_{\rm sc}\) denote the standard variance-one semicircle.
For \(\eta>0\) put \(m_{\rm sc}(z)=\int (x-z)^{-1}d\mu_{\rm sc}(x)\) and define \(c_\eta>0,\ b_\eta>0\) by
\[
 b_\eta=\Im m_{\rm sc}(-d+i(\eta+c_\eta)),\qquad
              \eta c_\eta+2c_\eta b_\eta=1 .
\]
Then the normalized free logarithm is finite and equals
\[
 u=\frac{\log\det C}{6}
      +\int_0^\infty \left(\frac{\eta}{1+\eta^2}
                      -\frac{2b_\eta+c_\eta}{3}\right)d\eta .       \tag{1}
\]
The candidate conclusions are \((3N)^{-1}\log|\det H_N|\to u\) in probability through all even \(N\), convergence to \(u\) almost surely on the dyadics under every cross-size coupling, and the full almost-sure limsup equal to \(u\) in each such coupling.
At every odd physical size the determinant is zero exactly by skew symmetry of \(H_N/i\).
No individual least-value polynomial bound is asserted.
For zero drift and \(C=I\) the integral is the log of the variance-two semicircle, \((\log 2-1)/2\).

<a id="argument"></a>
<a id="white"></a>
## Coefficient congruence and original independence

Set \(L=C^{1/2},\ W=L^{-1}V,\ a'=L^{-1}a\).
Then \(WW^\mathsf T=I_3\) and its three rows are orthonormal in \(\mathbb R^g\).
Use \(S=(\det L)^{1/2}L^{-\mathsf T}\), so \((\det S)S^{-\mathsf T}=L\).
The three-dimensional determinant identity for the scalar triple product gives \(S[x]_\times S^\mathsf T=[Lx]_\times\).
Thus the original finite pencil is congruent via \(S\otimes I_N\) to the pencil with axial coefficient matrix \(W\) and drift \(a'\), preserving the same original \(g\) Wigner samples.
The resulting additive shift of its normalized log is \((2/3)\log|\det S|=(\log\det C)/6\), also for the free Fuglede--Kadison determinant by multiplicativity with the invertible constant factor.
A real rotation of determinant one sends \(a'\) to \(d e_3\) without changing \(WW^\mathsf T\), so use that orientation below.
Write \(w_j\) for the columns after rotation.
No independence of the three mixed channel coordinates is imposed: conditional characteristic functions and matching are always taken over the original \(g\) coordinates of each edge.

<a id="dyson"></a>
## The positive-height solution and the zero-height derivative

The covariance for the whitened Hermitian pencil is \(\mathcal S(T)=(\operatorname{Tr}T)I-T^\mathsf T\), since \(\sum w_j w_j^\mathsf T=I\); this contracts the alternating tensors exactly as for three orthogonal color axes.
In the complex circular basis which diagonalizes \(i[d e_3]_\times\) to \((d,-d,0)\), complex conjugation interchanges the first two basis vectors and fixes the last one.
Physical ordinary transpose sends \(E_{ij}\) to \(E_{\tau(j),\tau(i)}\), where \(\tau\) interchanges \(+,-\) and fixes \(0\).
The case \(d=0\) uses the same fixed basis.
Set \(m_+=m_{\rm sc}(-d+i(\eta+c_\eta)),\ m_-=-\overline{m_+},\ m_0=i c_\eta\).
On diagonal matrices the covariance has entries \(m_++m_0,\ m_-+m_0,\ m_++m_-\), respectively.
Since \(m_{\rm sc}(z)=(-z-m_{\rm sc}(z))^{-1}\), these three scalars solve \(M=(i[d e_3]_\times-i\eta-\mathcal S(M))^{-1}\).
All have positive imaginary part.
In fact the determining equation for \(c=c_\eta\) is
\[
  \eta c+2\int \frac{c(c+\eta)}{(x+d)^2+(c+\eta)^2}\,d\mu_{\rm sc}(x)=1.
\]
At positive height its left side is continuous, strictly increasing from zero to infinity: write the integrand as \(c/(c+\eta)\) times \((c+\eta)^2/((x+d)^2+(c+\eta)^2)\).
At height zero the left side increases strictly from zero to two, since \(\mu_{\rm sc}\) has no atom at \(-d\).
It crosses one at a unique \(c_0>0\).
Testing the positive-height increasing functions at any two fixed positive numbers bracketing \(c_0\) proves \(c_\eta\to c_0\) by dominated convergence.

For uniqueness even among nondiagonal positive solutions \(M_1,M_2\), let \(Y_i=\Im M_i>0\).
The imaginary part identity gives both \(Y_i=M_i(\eta+\mathcal S(Y_i))M_i^*\) and \(Y_i=M_i^*(\eta+\mathcal S(Y_i))M_i\).
The difference \(D=M_1-M_2\) obeys \(D=M_1\mathcal S(D)M_2\).
On writing \(A_j=i[w_j]_\times\), its normalized matrix \(Y_1^{-1/2}DY_2^{-1/2}\) is fixed by \(X\mapsto\sum_j L_j X R_j\), where \(L_j=Y_1^{-1/2}M_1A_jY_1^{1/2}\), \(R_j=Y_2^{1/2}A_jM_2Y_2^{-1/2}\).
Both \(\sum L_jL_j^*<I\) and \(\sum R_j^*R_j<I\) by the strict \(\eta\) terms in those identities.
The operator row-column norm inequality thus makes this a strict contraction, giving \(D=0\).

At the boundary write \(m=m_+(0),\ b=\Im m,\ c=c_0\).
Then \(2bc=1\) and taking the imaginary part of the scalar equation gives
\[
                       |m|^2=\frac{b}{b+c}=\frac1{1+2c^2}.
\]
To test isolation, write the homogeneous linearized equation as \(T=M_0\mathcal S(T)M_0\).
On \(E_{+,-}\) and \(E_{-,+}\) the multiplier is \(|m|^2<1\).
The other four off-diagonal entries form two interchanged pairs, and the product of multipliers in either pair is \(c^2|m|^2<1\).
For a diagonal solution \(t_+,t_-,t_0\) the first two equations give \(t_+=m^2t_0/(1-m^2)\) and \(t_-=\bar m^2t_0/(1-\bar m^2)\).
The last equation requires
\[
       \left(1+2c^2\Re\frac{m^2}{1-m^2}\right)t_0=0 .
\]
Since \(\Re(z/(1-z))\ge-|z|/(1+|z|)\) in the unit disk, the parenthesis is at least \(1/(1+c^2)>0\).
Thus the derivative of the fixed-point equation moved to the left is invertible on all complex \(3\)-by-\(3\) matrices.
The boundary solution is isolated and its imaginary part is strictly positive in every direction.

The normalized Stieltjes transform of the free Hermitian pencil is the trace of this positive solution, by the operator-valued semicircular Dyson equation.
Its imaginary part is \((2b_\eta+c_\eta)/3\).
The limit at zero is bounded, so the free spectral mass of \([-t,t]\) is \(O(t)\) for small \(t\), and its log is integrable.
For the scalar kernel integrate \(\eta/(1+\eta^2)-\eta/(x^2+\eta^2)\) from zero to infinity to obtain \(\log|x|\).
Equivalently integrate first on \([\delta,R]\), pass to \(R\to\infty\) using bounded free support, then \(\delta\downarrow0\) by the log integrability.
This gives (1) with the previously determined congruence shift.

<a id="spread"></a>
## Lower bounds on the old channel directions with drift

In the common normalization of all prefixes of sizes \(M=N-O(N^{1/25})\), the native random scale is \(\sqrt{M/N}\); dividing by it changes the deterministic drift to \(\sqrt{N/M}\,i[d e_3]_\times\).
The resulting deterministic difference from the fixed drift is \(o(1)\), uniformly over these prefixes.
The [fourth-moment physical bound](Yin_C_F0374_v2.md#statement) applies with uniform constants to this triangular drift: in its [fixed-height and mesh proof](Yin_C_F0374_v1.md#continuation) insert the deterministic difference on each physical diagonal of the Schur equation.
It adds a uniform \(o(1)\) residual, independent of the fresh row, with the same positive-height uniqueness and the same strictly positive residual minimum on the zero-height isolation annulus.
All truncated-row moment bounds, deletion identities and sparse high-edge restoration are unchanged.
The [common high-cutoff charge](Yin_C_F0376_v3.md#common) at \(\epsilon_N\sqrt n\) still covers the \(O(N^{1/25})\) original prefixes once.
Consequently the true coarse count at height \(C_0 M^{-31/32}\) and the sitewise low-vector squared mass \(O(M^{-31/32})\) used by the alternating comparison hold with the same probabilistic budget.

For each real unit channel \(e\), complete it to an orthonormal frame.
On a vector \(e\otimes h\) the squared norm of the whitened real alternating matrix equals the sum of squared norms of two real color combinations applied to \(h\), each with an additive scalar from the projected drift.
Their color coefficient vectors are orthonormal because \(WW^\mathsf T=I\).
A real rotation of these two rows puts their scalar constants in the form \((\alpha,0)\).
The two limiting free linear combinations are free standard semicirculars, representable as \(s_1=\ell_1+\ell_1^*, s_2=\ell_2+\ell_2^*\) with orthogonal creation ranges.
For any unit \(h\) with \(\|s_2h\|\le\delta\), one has \(\|\ell_2^*h\|\ge1-\delta\) and \(\|\ell_1^*h\|\le\sqrt{2\delta}\).
Thus \(|\langle \ell_1h,h\rangle|\le\sqrt{2\delta}\) and
\[
  \|(s_1+\alpha)h\|\ \ge\ \|(\ell_1+\alpha)h\|-\sqrt{2\delta}
    \ \ge\ \sqrt{1-2\delta}-\sqrt{2\delta}.
\]
Here \(\alpha^2-2|\alpha|\sqrt{2\delta}\ge-2\delta\).
Taking a fixed small \(\delta>0\) gives a positive free gap for the stacked pair, uniformly even in \(\alpha\).
If the second component has norm \(>\delta\), its own norm already supplies the lower bound.

For each fixed frame the [spectral-inclusion theorem of Anderson](../literature/pdf/And13--arxiv-v3.pdf), p. 4, applies to the fixed selfadjoint polynomial in the \(g\) independent original real fourth-moment, zero-diagonal colors including the two scalar terms.
The actual second-moment diagonals are treated by the common cutoff, and the bounded constant drift is the same in the physical comparison.
The deterministic \(o(1)\) native drift or common scale changes give \(o(1)\) on bounded operator norms.
The [core approximation, Efron--Stein estimate and finite channel net](Yin_C_F0376_v3.md#channel) give the quantitative gap for all near-zero vectors with the same original-law exceptional probabilities.
Indeed for the truncated core, replacing one color-coordinate changes each of the two test operators by the previous independent coordinate difference multiplied by its fixed row coefficient.
The bounded deterministic scalar terms add \(O_d(1)\) to the normalized trace witness bound and do not enter those increments.
There are only \(g\) colors and a fixed channel net.
The true operator norms are uniformly bounded on the same guards, so the argument comparing \(v\) with its projection on \(e\otimes\mathbb R^M\) gives \(\sum_i(\|v_i\|^2 I-v_iv_i^\mathsf T)\ge c_d I\) for all sufficiently low unit vectors.

<a id="mixing"></a>
## Original-color projected areas and disjoint monomials

At each fresh old-to-new edge, write its true three-vector as \(r_i=W y_i\), where \(y_i\in\mathbb R^g\) has independent original raw upper coordinates.
The \(y_i\)'s are independent across physical sites, also conditional on all earlier sites and the independent new diagonal.
For the [two- and three-frame projected-area test](Yin_C_F0376_v2.md#balanced) the variance in a direction \(b\) against a new unit channel \(e\) is precisely \(\sum_i\|W^\mathsf T(e\times v_i)\|^2=\sum_i\|e\times v_i\|^2\), where \(v\) is the corresponding unit combination of old test vectors.
The largest individual \(g\)-color coefficient remains \(O_{g,W}(M^{-31/64})\).
The characteristic function factors over the original raw coordinates, giving the same Gaussian bound in the smoothing range, even when coordinates of \(r_i\) are dependent.
Chebyshev for the fixed-size projected matrix, smoothing at \(M^{-1/4}\) and the sphere net give the [conditional \(O(M^{-1/8})\) failure](Yin_C_F0376_v3.md#fresh).

For balanced old splits, the squared Hilbert--Schmidt norm of each cross block is \(2\|W y_i\|^2/N\) per edge.
Since \(\mathbb E[(W y_i)(W y_i)^\mathsf T]=I\), some \(b>0\) has \(\Pr(\|W y_i\|\ge b)>c>0\), uniformly over physical edges.
The independent edges and a union over all balanced splits give the same order-\(M\) lower bound for the squared Hilbert--Schmidt norm as in the fourth-moment comparison.
The true drift is on-site and commutes with the site projection; the full operator norm stays bounded.
Therefore the [commutator proof and recovery of the inverse channel blocks](Yin_C_F0376_v2.md#cubic) give the old array of disjoint large quadratic or cubic coefficients *in the formal three-vector variables* of the selected sites.

For each selected set of \(j=2,3\) distinct sites let \(\mathcal B\) be its real multilinear coefficient tensor on \((\mathbb R^3)^j\).
No other site contributes to this tensor since the polynomial has degree at most \(j\).
After substitution its actual raw tensor is \(\mathcal B\circ(W,\ldots,W)\).
For each three-vector coordinate unit \(e_a\), the vector \(W^\mathsf T e_a\) is an isometric preimage.
Each of these preimages has \(\ell^1\) norm at most \(\sqrt g\), so a formal coefficient of magnitude \(\lambda\) forces at least one original raw coefficient at those same sites of magnitude \(\lambda/g^{j/2}\).
The selected raw monomials stay disjoint across the different site sets.
In the even-to-odd quadratic step fix the axial component first as in the original pigeonhole argument; the substitution does not mix its three output components.
Every raw coordinate has two independent original endpoint copies whose absolute difference exceeds a fixed positive number with positive probability, uniformly over the finitely many colors.
Thus the [two-copy and sign matching argument](Yin_C_F0376_v3.md#fresh) applies on the original conditional product law with \(M^{-1/4+o(1)}\) failure.
The extra deterministic skew drift in the new site's diagonal contributes only constant or linear lower terms, just as an original random skew diagonal does.

The [gap comparison and ordinary return](Yin_C_F0376_v3.md#return) now apply without alteration to the full whitened true prefixes, retaining the same gap cutoff \(h\), all three remainders and both probability modes.
The uniform near-zero site bound used to compare the retained product with its fixed clip is available above; its free logarithm is finite by (1).
The deterministic congruence converts this ordinary determinant conclusion back to the original fixed pencil exactly.
No rank independence of the three formal coordinate lists, or independence of the three mixed matrices, has entered the argument.

## Current assessment
[Selected decision](#decision-overlapping-drift-reviewed)

## Assessment history

### Decision overlapping-drift-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T19:27 |
| status | open |
| reason | Covariance congruence, the isolated boundary root with arbitrary alternating drift, and coefficient recovery on the original overlapping colors give a candidate ordinary determinant limit, pending independent whole-proof review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Original overlapping pencil](#statement) | Any full-rank real axial coefficient matrix, fixed real alternating drift, fourth upper and second diagonal moments, free value and stated even and full limits. |
| argument | [Whitened physical pencil](#argument) | Exact constant congruence, covariance and determinant shift at the original sample. |
| support | [The drifted Dyson root](#dyson) | All positive heights, explicit boundary equation, stability in all matrix directions and finite free log. |
| support | [Original low subspace](#spread) | Moving deterministic prefix drift, two shifted free directions and the quantitative real channel guard. |
| support | [Matching on original colors](#mixing) | Joint edge covariance, original characteristic functions, disjoint sites and true selector experiment. |
| dependency | [Fourth-moment alternating comparison](Yin_C_F0376_v3.md#statement) | Ordinary real moment assumptions, gap and parity comparison, fresh-site laws and marginal and dyadic probability budgets. |
| dependency | [Fourth-moment physical resolvents](Yin_C_F0374_v2.md#statement) | Isolated invertible root and controlled original high cutoff on all tested prefixes. |

### Decision overlapping-drift-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T19:29 |
| status | proved |
| reason | Covariance normalization and the drift-dependent Dyson root give the ordinary determinant for overlapping real alternating directions on the original real entry laws. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Original overlapping colors](#statement) | Any finite number of original real fourth-moment upper and second-moment diagonal colors spanning the three axes and any fixed real alternating drift. |
| argument | [Drift and original-law comparison](#argument) | Normalized covariance, free logarithm, common prefix guards, Fourier bounds and matching on the original entries. |
| review | [Independent whole-proof review](../audits/reviews/Yin_R_F0382_v5.md#overlapping-alternating) | Drift-dependent positive solution and full complex Jacobian, coefficient normalization and every-coupling consequences. |
