---
author: Yin
---

# Principal singular-value trims for a quartic with two repeated Wigner colors

<a id="statement"></a>
## Scalar retained logarithms

Let \(X_N,Y_N\) be independent real symmetric Wigner matrices with the [fixed real two-moment laws](../tasks/Yin_T_F0012_v3.md#contract).
For each color its independent strict upper entries have a centered variance-one law divided by \(\sqrt N\), its independent diagonals have a centered finite-second-moment law divided by \(\sqrt N\), and the two families are independent.
Let \(P_4(x,y)=1+x^2y^2+yx\) and \(u(w)=\tau\log|P_4(s_1,s_2)-w|\) at two free standard semicirculars.
Choose deterministic principal sets with \(n=N-o(N)\) and form \(P_4(X,Y)\) after restricting the inputs, retaining the size-\(N\) normalization.
Write \(s_1(w)\le\cdots\le s_n(w)\) for the singular values of this scalar matrix minus \(wI\), and set \(b_j(w)=N^{-1}\sum_{a=j+1}^{n}\log s_a(w)\), \(h_n=\lceil\log(n+3)\log\log(n+3)\rceil\).
Under every permitted cross-size coupling, almost surely,
\[
 b_{h_n}\longrightarrow u,\qquad b_{2h_n}\longrightarrow u,\qquad
 (h_n/N)\log^-s_{2h_n+1}\longrightarrow0
 \quad\text{in local planar }L^1 .
\]
For each prescribed deterministic sequence \(w_N\to w\notin\mathbb R\), the two retained logarithms at \(w_N\) also converge to \(u(w)\) almost surely.
The ordinary determinant still contains the omitted bottom \(h_n\) values.
The statement supplies the two original principal trims needed for the [quartic terminal problem](../ledger/Yin_L_F0070_v1.md#quartic).
The previous [commutator cubic trims](Yin_C_F0367_v2.md#statement) have a different polynomial and mechanism.

<a id="y-direction"></a>
## A deterministic directional bound for the first color pair

For the [quartic border](../ledger/Yin_L_F0070_v1.md#quartic) put \(P_4=I+X^2Y^2+YX\) with real symmetric inputs, and let \(K=\max(1,\|X\|,\|Y\|)\).
For a unit vector \(u\) with \(\|(P_4-w)u\|\le\delta\) or \(\|(P_4-w)^*u\|\le\delta\), one has \(|{\rm Im}\langle u,P_4u\rangle|\ge |{\rm Im}\,w|-\delta\).
Put \(a=\langle u,Yu\rangle\in[-K,K]\); it minimizes \(\|(Y-\lambda)u\|\) over all complex \(\lambda\).
One has \(\|(Y^2-a^2)u\|\le2K\|(Y-a)u\|\).
The reference scalar \(1+a^2\langle u,X^2u\rangle+a\langle u,Xu\rangle\) is real.
Using selfadjointness of \(Y\) in the \(YX\) term gives
\[
        \inf_{\lambda\in\mathbb C}\|(Y-\lambda)u\|
        \ \ge\ \frac{|{\rm Im}\,w|-\delta}{2K^3+K}.
\]
Consequently for a fixed unit auxiliary direction \((\alpha,\beta)\) and on a compact nonreal region, \(\|(\alpha+\beta Y)u\|\ge cK^{-4}\) whenever \(\delta\) is sufficiently small.
Indeed apply the gap at \(-\alpha/\beta\) when \(|\beta|\ge1/(4K)\) and the triangle inequality otherwise.
This is a directional estimate for a unit vector and fixed coefficients in the first physical pair.
It does not bound \(\|(I-\pi_S)Y u\|\) for an entire random near-kernel \(S\) containing \(u\).

<a id="quartic-two-rectangles"></a>
## Two independent rectangles exclude alignment with a spectral window of the squared input

Take the original two independent fixed-law real finite-variance Wigner colors, on a prescribed near-full old principal minor of size \(l/N\to1\), without changing the \(N^{-1/2}\) normalization.
This estimate uses the original independent strict upper coordinates of the second color.
Fix a compact set of \(w\) bounded away from the real axis.
Outside summable exceptions, a unit vector \(f\) with either \(\|(P_4-w)f\|\le N^{-20}\) or \(\|(P_4-w)^*f\|\le N^{-20}\) satisfies
\[
                \inf_{\lambda\in\mathbb C}\|(X^2-\lambda)f\|
                          \ge N^{-30}.                            \tag{1}
\]
The estimates below apply simultaneously to at most \(N\) prescribed nested minors whose relative sizes tend uniformly to one.

First condition on \(X\) with at least \(7l/8\) eigenvalues of \(X^2\) above a fixed positive threshold.
Choose the threshold small enough from the semicircle mass around zero; expectation convergence and row-rank bounded differences give this event outside \(Ce^{-cl}\), uniformly in the chosen near-full minor.
For a fixed complex unit vector \(f\), choose its real or imaginary part \(g\) of norm at least \(1/\sqrt2\).
Take the \(\lfloor l/8\rfloor\) coordinates \(I\) of largest \(|g_i|\), so \(\|g_I\|\ge c>0\).
Partition the other sites into \(J,O\) with \(|J|=\lfloor l/4\rfloor\), and let \(E_S\) denote inclusion of the coordinates in \(S\).
Let \(Q\) project off \(\operatorname{ran}(X^2 E_I)\).
The matrix \(QX^2E_O\) has at least \(cl\) singular values above a positive constant.
Indeed restriction of the domain to \(O\) leaves at least \(|O|-l/8\) such values, by intersection with the large spectral subspace; projecting off an output subspace of rank at most \(|I|\) loses at most \(|I|\) more.

Hold the entries of \(Y\) outside the two rectangles \(J\times I,\ O\times J\) and their transposes fixed.
The actual rectangle laws are independent, with independent strict upper coordinates and no diagonal.
For any deterministic target \(b\), a small-norm event for \(P_4 f-b\) implies the corresponding bound for its selected real or imaginary part.
Two Cartesian Cauchy--Schwarz steps require its four sampled values to be small with probability at least the fourth power of the original conditional probability.
Taking their alternating difference cancels the affine and target terms.
Write \(U\) and \(V\) for the normalized independent-copy differences in \(J\times I\) and \(O\times J\).
The symmetric reverse occurrences are still present: the alternating difference of \(Y^2g\) is \(E_OVUg_I + E_IU^{\mathsf T}V^{\mathsf T}g_O\).
The left projection \(QX^2\) kills its second term identically.
The surviving term is \(QX^2E_OVUg_I\).
The [independent-coordinate projection estimate](Yin_C_F0186_v41.md#flattening) bounds \(\|Ug_I\|\) below by \(c\|g_I\|\) except with \(Ce^{-cl}\), since the coefficient map for the raw coordinates has \(|J|\) singular values \(\|g_I\|\) before normalization.
Conditional on \(s=Ug_I\), the map from the raw coordinates of \(V\) to \(QX^2E_OVs\) has singular values equal to those of \(QX^2E_O\) times \(\|s\|/\sqrt N\).
The same estimate applies to these independent real differences, whose variance is two, giving a second exponential bound.
Consequently \(\Pr\{\|P_4 f-b\|\le c_1\mid X\}\le Ce^{-c_2 l}\), after reducing \(c_1\) for the fourfold difference and taking its fourth root.
The bounds are uniform over each prescribed \(f,b\) and admissible \(X\).

For \(P_4^*\), the term of degree two in \(Y\) is \(Y^2X^2f\).
Take the real or imaginary part \(g\) of \(X^2 f\) with norm at least \(\|X^2 f\|/\sqrt2\), and choose \(I,J,O\) for that \(g\).
Direct projection onto \(O\) kills the reverse term in the same difference.
This gives \(\Pr\{\|P_4^* f-b\|\le c_1\|X^2 f\|\mid X\}\le Ce^{-c_2l}\) whenever \(\|X^2 f\|>0\).
On the full input norm guard \(K\le N^2\), with \(t=\|X^2 f\|\), one has \(|{\rm Im}\langle f,P_4 f\rangle|\le K^2 t + K\sqrt t\), using \(\|Xf\|^2\le t\).
Thus a left near-vector at any of the prescribed nonreal \(w\) must have \(t\ge c N^{-4}\).
The guard failure is charged once under the original laws, without conditioning the two rectangle draws on it.

To pass from fixed vectors to (1), take \(\lambda=\langle f,X^2 f\rangle\in[0,N^4]\) on the same polynomial guard.
Let \(\delta=N^{-\gamma}\), where \(\gamma>0\) is small enough for the [uniform real-center spectral counts](Yin_C_F0367_v1.md#thin-spaces).
Use a grid of spacing \(\delta^2\) for \(\lambda\).
The spectral space \(E\) of \(X\) on \(|x^2-\lambda_{\rm grid}|\le 2\delta^2\) lies in at most two real intervals of width \(O(\delta)\), hence has dimension \(O(l/\log^2 N)\) simultaneously over the grid outside the stated summable exceptions.
In detail the expected normalized count in a width-\(4\delta\) interval is \(O(\delta)\) uniformly over its center, and row-rank bounded differences at threshold \(l/\log^2N\) cost \(O(N^{3+\gamma}e^{-cN/\log^4 N})\) over all prescribed minors and the real center mesh, by the [two-moment count](Yin_C_F0351_v12.md#real-trim).
If (1) fails, \(f\) has distance at most \(N^{-30}\delta^{-2}\) to \(E\), by spectral calculus.
Take \(N^{-20}\)-nets of the complex unit spheres in these spaces and of the compact parameter set.
Their total cardinality is \(\exp(O(l/\log N))\) times a fixed power of \(N\).
After projecting, normalizing and choosing net points \(f_0,w_0\), the tested residual of \(P_4\) or its adjoint is \(O(N^{-12})\) since \(\|P_4\|\le C N^8\).
In the left case \(\|X^2 f_0\|\ge cN^{-4}/2\) for large \(N\).
The fixed-vector bounds therefore exclude these residuals even after the net union, at cost \(Ce^{-cl}\) conditional on the old \(X\) satisfying its specified guards.
Add the full norm and spectral-count failures separately, and sum over prescribed minors.

<a id="five-channels"></a>
## Three incoming and three outgoing directions on five channels

Index channels by \(0,\ldots,4\) and form the affine pencil
\[
 L=\begin{pmatrix}
  (1-w)I&X&0&0&Y\\
  0&-I&X&0&0\\
  0&0&-I&Y&0\\
  Y&0&0&-I&0\\
  X&0&0&0&-I
 \end{pmatrix}.
\]
The lower-right pivot is triangular with diagonal \(-I\); its Schur complement is \(P_4(X,Y)-wI\).
Up to residuals, the right and left graphs over their physical first component are
\[
       (f,XY^2f,Y^2f,Yf,Xf),\qquad (g,Xg,X^2g,YX^2g,Yg).
\]
Indeed the last four equations follow from the corresponding rows of \(L\) or \(L^*\).
For a unit vector with \(\|Lv\|\le\tau\) or \(\|L^*v\|\le\tau\), recursively substituting these four rows changes any of the displayed auxiliary components by at most \(C(1+K)^2\tau\), and the reduced scalar residual before normalization by at most \(C(1+K)^3\tau\).
Thus the first component has norm at least \(c(1+K)^{-3}\ge N^{-7}\) on \(K\le N^2\) for large \(N\) and \(\tau=N^{-110}\).
After dividing it by its norm, its scalar residual is less than \(N^{-20}\).
These assertions hold for every unit vector in the indicated low singular space, not only a selected singular basis.

Retain incoming channels \(1,3,4\); at a fixed unit auxiliary direction their two raw color coefficients at a left vector are \((\alpha g,\beta X^2g+\gamma g)\), up to a common conjugation convention and \(C(1+K)^2\tau\) errors.
Retain outgoing channels \(2,3,4\); the coefficients at a right vector are \((\alpha f,\beta Yf+\gamma f)\) up to the same errors after permuting the auxiliary coefficients.
These are the actual cross columns of \(X,Y\); each occurrence of a reflected fresh coordinate uses that same coordinate.
For a normalized physical component (1) gives a lower bound \(cN^{-34}\) for every unit pair of coefficients in \(\beta X^2+\gamma I\): if \(|\beta|\ge1/[4(1+K^2)]\), use (1) at \(-\gamma/\beta\); otherwise use the triangle inequality.
The deterministic \(Y\) bound gives \(cK^{-4}\) for \(\beta Y+\gamma I\).
If the separate coefficient \(|\alpha|\) is at least \(1/2\), the first color alone gives a floor, and otherwise the length of \((\beta,\gamma)\) is at least \(\sqrt3/2\).
Multiplying by the first-component bound and subtracting the graph errors gives at least \(\rho=N^{-45}\) for the joint raw coefficient norm on either side.
This is a fixed-direction bound for the entire old low singular space.
It does not compare the image of one vector in that space with another unrelated vector.

<a id="products"></a>
## Growth of the retained product and the scalar limit

Write \(p_r\) for the product of the \(r\) largest singular values of \(L\) on \(l\) sites, with deficit \(d=5l-r\ge24\).
If fewer than \(d/2\) old values are at most \(\tau\), at least \(r+6\) exceed \(\tau\), and compression alone bounds the new \(p_{r+6}\) below by \(p_r\tau^6\).
Otherwise both tails off the first \(r+3\) left and first \(r\) right singular vectors contain at least \(\lfloor d/4\rfloor\) low singular vectors.
For each fixed auxiliary direction the preceding lower bound holds on their whole unit sphere.
Min--max gives at least \(\lfloor d/4\rfloor\) singular values of the corresponding raw projected input map above \(\rho\).
The [finite-variance input projection bound](Yin_C_F0186_v41.md#flattening) for the two stacked independent original color columns gives normalized output norm at least \(c\rho\sqrt{d/N}\) outside conditional probability \(Ce^{-cd}\).
The current raw stacked norm exceeds \(N^2\) with conditional probability \(O(N^{-3})\).
On its complement the normalized border map is \(O(N^{3/2})\)-Lipschitz in the auxiliary direction, so a mesh \(N^{-50}\) on each fixed three-dimensional unit sphere suffices.
Intersect the two successes by a union bound, preserving all shared fresh coordinates.
The [paired-volume inequality](Yin_C_F0366_v1.md#statement) now applies to the \(3+3\) selected border, which is a compression of the full extension.
It gives \(p_{r+6}(L')\ge N^{-C}p_r(L)\) with conditional failure at most \(N^{O(1)}e^{-cd}+O(N^{-3})\) at each admissible history, independently of the two new diagonals in the corner.
The old directional guard is measurable in the current minor; charge failures in the prescribed chain separately from the fresh-column estimate and do not condition on future successes.
There are five new channels per physical site, so the deficit decreases by one.

For \(j=h_n\) or \(2h_n\), start at \(l=n-m,\ m=\lfloor n/\log^3(n+3)\rfloor\), with deficit \(m+j\).
There are \(m\) iterations with \(d\ge h_n\), and each has log cost \(O(\log N)\).
Their total cost is \(o(N)\); the fresh-column exceptions sum over all \(N\) since \(h_n/\log N\to\infty\) and \(mN^{-3}\le N^{-2}\).
The old spectral-count, norm and rectangle exceptions also sum over all \(N\), by their simultaneous bounds above.

Use the [compact full-family initialization](Yin_C_F0367_v1.md#trim) with the five-channel pencil at scale \(s=\sqrt{l/N}\to1\).
Its scalar Schur complement \(1+s^4x^2y^2+s^2yx-w\) is nonzero for every \(w\) in the prescribed compact and \(1/2\le s\le2\).
The [uniform free singular counts](Yin_C_F0352_v1.md#statement) and [finite comparison after conditioning](Yin_C_F0195_v4.md#free-background) therefore give the same polynomial window.
At a sufficiently small inverse-power cutoff, row-rank concentration bounds the initial small-value count by \(o(l/\log^3 N)\) outside summable failures.
It is less than the initial deficit, and removing the other \(O(m+j)\) factors costs at most \(O((m+j)\log N)\) in the normalized-limit lower comparison before division by \(N\).
The full clipped logarithm at the starting minor converges to the limiting pencil potential by the cited initialization, with physical normalization \(1/N\).
At the endpoint the fixed-clip upper bound and decreasing free regularization give the reverse limit.
Polynomially bounded triangular shears reduce \(L\) to \(P_4-wI\) plus four auxiliary \(-I\) blocks without changing the absolute determinant.
By the [omitted singular-value argument](Yin_C_F0186_v41.md#assembly) the retained comparison costs \(O(j\log N)\) before normalization, also at singular parameters by continuity.
These estimates apply to each prescribed \(w_N\to w\notin\mathbb R\) on the same compact nonreal region, proving both moving-parameter limits.

Apply Fubini to constant \(w\notin\mathbb R\) under a fixed coupling.
On each disk the normalized total positive log singular values of the scalar quartic are eventually bounded almost surely.
Indeed truncate the input restrictions at norm \(L\ge1\) and telescope the four-letter words: the singular count of \(P_4-wI\) above \(C_R L^4\) is bounded by a fixed multiple of the sum of input counts above \(L\).
The restriction singular values are dominated by those of the full inputs, whose normalized positive logs obey the [finite-variance control](Yin_C_F0186_v4.md#positive-tail).
Integrating the counts in \(\log L\) gives the upper envelope.
The retained log is bounded below by the monic full scalar log minus that same upper envelope, and the negative part of the full scalar log has uniformly bounded disk \(L^2\) norm by Jensen for the translated negative logarithmic kernel.
Uniform integrability now gives the two asserted local planar limits.
Finally \(h_n\log^-s_{2h_n+1}\) is at most \(N(b_{2h_n}-b_{h_n})\) plus the \(h_n\) positive logs at indices \(h_n+1,\ldots,2h_n\).
Their sum is \(O(h_n\log N)\) on the full polynomial guard, proving the adjacent loss assertion.

## Current assessment
[Selected decision](#decision-quartic-trims-reviewed)

## Assessment history

### Decision quartic-trims-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T18:07 |
| status | open |
| reason | A deterministic first-direction test and a two-rectangle second-direction estimate supply the two three-dimensional border volumes on the five-channel realization. The resulting principal-trim proof awaits independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Principal quartic trims](#statement) | Two original real Wigner colors with finite second moments, all couplings, moving nonreal shifts, disk limits and the adjacent loss. |
| argument | [Physical five-channel growth](#five-channels) | Exact left and right graphs, three selected channels on each side and their input min--max estimates. |
| support | [First color pair](#y-direction) | Rayleigh quotient comparison and deterministic \(Y\) nonalignment. |
| support | [Two independent rectangles](#quartic-two-rectangles) | Symmetric reverse-term removal, fixed-vector two-moment small balls, spectral localization and nets for the \(X^2\) direction. |
| support | [Retained limit](#products) | Polynomial growth cost and summable failures down to \(h_n\), initialization, scalar transfer and disk integration. |

### Decision quartic-trims-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T18:18 |
| status | proved |
| reason | Two independent rectangles exclude alignment with a narrow squared-input spectral window, and three directions on each side of a five-channel pencil recover both principal trims. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Two quartic retained logarithms](#statement) | Two original real finite-variance Wigner colors, admissible diagonal laws, arbitrary couplings, moving nonreal points and local planar limits. |
| argument | [Conditional rectangles and five-channel volumes](#quartic-two-rectangles) | Original-law small-ball bounds on a narrow subspace, a fixed-direction min-max estimate, and the gain of one per added site. |
| argument | [Principal product iteration](#products) | The two polylogarithmic omissions and the adjacent loss on prescribed near-full principal blocks. |
| dependency | [Rectangular singular-volume inequality](Yin_C_F0366_v1.md#statement) | Product bound for the selected three incoming and three outgoing directions. |
| review | [Independent quartic trim review](../audits/reviews/Yin_R_F0375_v3.md#quartic-trims-whole-proof) | Complete principal-trim proof and all reflected rectangular inputs. The bottom block of the ordinary determinant remains open. |
