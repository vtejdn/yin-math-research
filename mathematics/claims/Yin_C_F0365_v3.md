---
author: Yin
---

# Fixed-point Wigner determinants along variance-preserving changes of an atomic entry law

<a id="statement"></a>
## The coefficient and the prescribed spectral point

Let \(R,H,Y,Z\) be four independent real symmetric Wigner colors in each dimension under the [fixed two-moment model](../tasks/Yin_T_F0014_v1.md#contract), with arbitrary coupling across dimensions.
Take \(R\) to have fair signs strictly above the diagonal and zero diagonal.
The other colors may have any of the real laws in that contract.
For real \(0\le t\le1\), put
\[
 d(t)=1+t^2,\qquad X(t)=\frac{(1-t^2)R+2tH}{d(t)},\qquad
 P(x,y,z)=(2+x)(xy+yx+zyz).
\]
Each upper law of \(X(t)\) is centered with variance one before Wigner normalization, since the squared weights sum to one.
The three colors \(X(t),Y,Z\) have the required independence within each size.
Fix the spectral point \(i\) throughout and put \(u=\log\Delta(P(s_x,s_y,s_z)-i)\) for a free standard semicircular triple.
There is a deterministic polar set \(E\) of real parameter values and a deterministic subsequence of dyadic dimensions such that for each fixed \(t\in[0,1]\setminus E\) the ordinary scalar log determinant divided by \(N\) converges in probability to \(u\) along this subsequence.
Consequently the almost-sure limsup through all dimensions equals \(u\) for each such \(t\) under every coupling of the three prescribed Wigner input laws.
This uses the [ordinary, unregularized determinant](../tasks/Yin_T_F0014_v1.md#contract).
The corresponding word-chain pencil has both logarithms divided by its fixed auxiliary size. [Finite and free transfer](../ledger/Yin_L_F0061_v2.md#linearization-transfer)

In particular choose an upper law for \(H\) with masses proportional to \(k^{-4}\) at \(\pm k\), \(k\ge1\), rescaled to variance one, zero diagonal, and take independent signs on and above the diagonals of \(Y,Z\).
For every \(0<t\le1\), the three upper laws are purely atomic and \(X(t)\) has tail of order \(r^{-3}\) as \(r\to\infty\).
Thus the conclusion covers quasi-every parameter in an entirely atomic family with an unbounded first input at the fixed positivity threshold \(2\).
It leaves the particular endpoint \(t=1\), where \(X=H\), subject to the polar exception.
The [microscopic root-distance formula](Yin_C_F0365_v2.md#fixed) still applies at that endpoint.

<a id="free"></a>
## A harmonic free logarithm on a complex neighborhood

For complex \(w\) define the operator polynomial
\[
 B(w)=d(w)^2\{P(X(w),Y,Z)-i\}.
\]
Cancellation of the denominators defines it at \(w=\pm i\) as well.
Its degree in \(w\) is at most four, since the degree of \(P\) in its first input is at most two.
Use \(B_N\) for finite evaluations, \(B_\infty\) for the corresponding free evaluation and \(f(w)=\log\Delta(B_\infty(w))\) where \(B_\infty(w)\) is invertible.
At a real \(t\) the free color \(x(t)\) is standard semicircular and free from \(y,z\), by orthogonal invariance of the free semicircular pair \(r,h\).
The factor \(a=2+x(t)\) is positive and \(b=x(t)y+yx(t)+zyz\) is selfadjoint.
The nonzero spectra of \(ab=a^{1/2}(a^{1/2}b)\) and \(a^{1/2}ba^{1/2}\) coincide by the identity for the inverses of \(1-UV\) and \(1-VU\).
Thus \(ab-i\) is invertible even at this positivity threshold.
There is a connected, relatively compact open neighborhood \(G\) of \([0,1]\) on which \(d(w)\ne0\) and \(B_\infty(w)\) is invertible.
On \(G\), \(f\) is harmonic.
Indeed, along a differentiable path of invertibles \(B\), the [traced derivative of the positive logarithm](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) applied to \(B^*B\) gives \(d\log\Delta B=\operatorname{Re}\tau(B^{-1}\,dB)\).
For holomorphic \(B\), the expression inside the real part has a local holomorphic primitive.
On the real interval \(f(t)=u+2\log d(t)\).

<a id="anchor"></a>
## A nonvanishing base value and an upper bound

Write \(g_N(w)=\det B_N(w)\) and \(V_N(w)=N^{-1}\log|g_N(w)|\), including the value \(-\infty\).
The [bounded-first-color result](Yin_C_F0361_v1.md#statement) gives \(V_N(0)\to f(0)\) in probability along the dyadic dimensions.
Choose deterministic \(\delta_N\downarrow0\) sufficiently slowly on those dimensions that \(A_N=\{|V_N(0)-f(0)|\le\delta_N\}\) has probability tending to one.
Discard finitely many dimensions with \(\Pr(A_N)=0\).
On \(A_N\) the finite polynomial \(g_N\) is nonzero and has degree at most \(4N\).

For each fixed \(w\in G\),
\[
 \mathbb E\,(V_N(w)-f(w))_+\longrightarrow0 .
\]
In fact the \(\epsilon\)-regularization of the normalized ordinary logarithm converges in \(L^1\) to its free regularization for every fixed \(\epsilon>0\), by the [Hermitized convergence and positive-log bounds](../claims/Yin_C_F0186_v4.md#statement) for the fixed polynomial \(B(w)\).
Now decrease \(\epsilon\) to zero and use the pointwise upper bound by the regularization.
The same reasoning on the almost-sure Hermitized control event gives the ordinary upper limit through all dimensions for each fixed input polynomial.
In particular \(\limsup_N\mathbb E[V_N(w)\mid A_N]\le f(w)\) at each such \(w\).

We also need an upper bound uniform over \(w\) on the unit circle.
Truncate each of the four physical matrices spectrally at magnitude \(L\ge1\).
On this circle the resulting \(B_N(w)\) has norm at most \(C(1+L)^4\).
Telescoping each monomial bounds the changed rank by a fixed constant times the sum of the numbers of input eigenvalues of magnitude above \(L\).
The singular-value counting inequality for a rank perturbation and integration in \(\log L\) give
\[
 \sup_{|w|=1}(V_N(w))_+
 \le C'\left(1+\sum_{W=R,H,Y,Z}\operatorname{tr}_N\log^+|W|\right).
\]
Here one can integrate first over singular values greater than \(16C\) and set the threshold equal to \(16CL^4\).
The expectation of the right side is bounded uniformly in \(N\), since the normalized input second moments have uniformly bounded expectations.
This estimate uses \(B_N\) after polynomial cancellation even at the two zeros of \(d\).

<a id="zeros"></a>
## Conditional mean measures of the parameter zeros

For \(w\in\mathbb C\), \(\zeta\in\mathbb C\), set \(K(w,\zeta)=\log|w-\zeta|-\log\max(1,|\zeta|)\), and put \(K(w,\infty)=0\).
On \(A_N\) place mass \(1/N\) at each zero of \(g_N\) with multiplicity and add any missing mass at infinity to obtain total mass four.
Let \(\rho_N\) be the conditional mean of this measure on the Riemann sphere given \(A_N\).
The finite zeros counted without ordering are measurable from the coefficients, for example by continuity of the degree-\(4N\) homogeneous divisor as a multiset on the sphere off the identically zero polynomial.
Let \(m_N\) be the conditional expectation of the unit-circle mean of \(V_N\).
Scalar polynomial factorization and the circle mean of \(\log|w-\zeta|\) give
\[
 v_N(w):=\mathbb E[V_N(w)\mid A_N]
       =m_N+\int K(w,\zeta)\,d\rho_N(\zeta).
\]
The mean is at least \(V_N(0)\) on each retained sample, so \(m_N\) is bounded below by \(f(0)-\delta_N\) and bounded above by the preceding estimate divided by \(\Pr(A_N)\).
The kernel is bounded above locally uniformly in \(w\), and the formula allows \(-\infty\) at a zero.

Take a deterministic subsequence on which \(m_N\to m\) and \(\rho_N\Rightarrow\rho\) on the sphere.
Then \(v_N\to v=m+\int K(\cdot,\zeta)\,d\rho(\zeta)\) locally in planar \(L^1\).
Indeed, for \(w\) in a compact disk the kernel tends uniformly to zero as \(\zeta\to\infty\).
For bounded \(\zeta\), clipping the logarithmic singularity below \(-T\) costs \(O((1+T)e^{-2T})\) in area integral uniformly in the center, with a constant depending on the disk of centers.
Weak convergence applies to the clipped continuous kernels.
The limit \(v\) is subharmonic and has distributional Laplacian \(2\pi\rho|_{\mathbb C}\), by the elementary identity for \(\log|w-\zeta|\).
Since \(v_N\) has pointwise upper limit at most \(f\) on \(G\), the \(L^1\) convergence gives \(v\le f\) almost everywhere there.
The submean inequality extends this to every point.
At \(0\), upper semicontinuity of the kernel on the sphere gives \(v(0)\ge\limsup v_N(0)=f(0)\).
The maximum principle for \(v-f\) now gives \(v=f\) on \(G\), so \(\rho(G)=0\).

<a id="extraction"></a>
## A deterministic exceptional set for the entry laws

Choose \(0\le\chi\le1\) continuous with compact support in \(G\), equal to one on a neighborhood of \([0,1]\).
Pass to a further deterministic subsequence \(N_j\) on which \(\int\chi\,d\rho_{N_j}\le 2^{-j}\).
The deterministic measure \(\sigma=\sum_j\chi\rho_{N_j}\) is finite.
By the [finite-energy estimate for a finite measure](../claims/Yin_C_F0358_v4.md#polar), \(E=\{t\in[0,1]:\int\log^-|t-\zeta|\,d\sigma(\zeta)=\infty\}\) is polar.
Outside \(E\) the contribution of \(\chi K\) to \(v_{N_j}(t)\) tends to zero, since the local negative potentials form a summable sequence and the other terms are bounded by a constant times \(\int\chi\,d\rho_{N_j}\).
On the compact interval the kernel \((1-\chi)K\) is jointly continuous after setting it to zero on the removed neighborhood of the diagonal.
Its mean thus converges uniformly there to the corresponding potential of \(\rho\).
Consequently \(v_{N_j}(t)\to f(t)\) for every \(t\) outside \(E\).
For such fixed \(t\),
\[
 \mathbb E[|V_{N_j}(t)-f(t)|\mid A_{N_j}]
 =2\mathbb E[(V_{N_j}(t)-f(t))_+\mid A_{N_j}]+f(t)-v_{N_j}(t)
 \longrightarrow0 .
\]
The conditional means are finite from some index onward at this \(t\).
Since \(\Pr(A_{N_j})\to1\), this proves convergence in probability without conditioning.
Subtract \(2\log d(t)\) to recover the ordinary logarithm at \(i\).
The probability statement concerns only one-size marginals, including when a coupling of \(X(t),Y,Z\) was not presented as a coupling of the four auxiliary colors.
The [arbitrary-coupling marginal criterion](Yin_C_F0190_v1.md#coupling-criterion), with the ordinary fixed-polynomial upper bound, gives the asserted limsup.

## Current assessment
[Selected decision](#decision-entry-law-arc-reviewed)

## Assessment history

### Decision entry-law-interpolation

| Field | Value |
| --- | --- |
| date | 2026-12-01T17:41 |
| status | open |
| reason | The parameter-zero argument gives a candidate fixed-shift theorem on variance-preserving arcs of atomic entry laws. Its full proof awaits independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Fixed spectral point](#statement) | Quasi-every real interpolation parameter at coefficient two under each permitted coupling. |
| argument | [Conditional parameter zeros](#zeros) | Harmonic contact in a complex neighborhood from the bounded-color anchor. |
| argument | [Marginal extraction](#extraction) | A common probability subsequence and a deterministic polar exceptional set. |
| support | [Free invertibility](#free) | The connected neighborhood and harmonic free logarithm. |
| support | [Bounded anchor and input tails](#anchor) | Controlled conditional means and upper regularization. |

### Decision entry-law-arc-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T17:57 |
| status | proved |
| reason | A bounded first input at the anchor and harmonicity of the free logarithm control the conditional parameter zeros. The prescribed-shift limsup follows outside a deterministic polar set of entry-law parameters. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Variance-preserving law arc](#statement) | Fixed spectral point i, coefficient two, and quasi-every real interpolation parameter under every coupling. |
| argument | [Conditional zeros and extraction](#zeros) | Harmonic contact, absence of limiting local divisor mass and the deterministic polar exception. |
| argument | [Transfer to the marginals](#extraction) | Common dyadic subsequence in probability and pointwise almost-sure limsup through all dimensions. |
| dependency | [Bounded first input](Yin_C_F0361_v1.md#statement) | Convergence at the anchor with arbitrary two-moment background colors. |
| dependency | [Hermitized and positive-log bounds](Yin_C_F0186_v4.md#statement) | Control of fixed complex evaluations in the free invertibility neighborhood. |
| review | [Independent whole-proof review](../audits/reviews/Yin_R_F0372_v3.md#entry-law-arc-whole-proof) | The entire variance-preserving law arc, all normalization factors, and the possible exception at the pure heavy-tailed endpoint. |
