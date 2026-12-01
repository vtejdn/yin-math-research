---
author: Yin
---

# A reflected sign at a prescribed imaginary shift

For [the scalar determinant question](../tasks/Yin_T_F0014_v1.md#contract), consider the [heavy-tailed atomic first color and sign middle color](../strategies/Yin_S_F0034.md) in the shared product at the point \(i\).
We examine exact roots and the change of the indefinite Hermitian pencil when one physical sign is altered.

For the [precise original laws](../claims/Yin_C_F0373_v1.md#statement) put \(A=2+X\), \(B=XY+YX+ZYZ\), and \(P=AB\).
The [algebraic argument](../claims/Yin_C_F0373_v1.md#exact) excludes an exact root at \(i\) for this particular normalization.
It does not give a lower bound for \(|\lambda-i|\).

<a id="sensitivity"></a>
## A matrix coefficient at a nearly singular configuration

Take any real symmetric \(X,Y,Z\) of the same size, with \(A,B\) as above, and put \(S=|A|^{1/2}\), \(Q=\mathbf 1_{(-\infty,0)}(A)\), \(J=I-2Q\), \(C=SBS\).
The [negative-subspace determinant](../claims/Yin_C_F0358_v3.md#argument) equals \(\det(C-iJ)/\det(C-i)\).
Let \(L\ge\max(2,\|S\|,\|B\|,\|Z\|)\), and let \(v\in\mathbb C^N\) be a unit vector with \(\|(C-iJ)v\|\le1/8\).
Set \(w=Sv/\|Sv\|\), \(t=(8L^2)^{-2}\), and
\[
 G=(Xw)w^{\mathsf T}+w(Xw)^{\mathsf T}+(Zw)(Zw)^{\mathsf T}.
\]
Then
\[
 \|Sv\|\ge {7\over8L^2},\qquad
 \|G\|\ge {t^3\over4L^2(1+L)^2}.
 \tag{1}
\]
Here transposes in \(G\) are ordinary transposes, even though \(w\) can be complex.
For a real symmetric change \(H\) of the middle color,
\[
 v^{\mathsf T}S(XH+HX+ZHZ)Sv=\|Sv\|^2\operatorname{Tr}(HG).
 \tag{2}
\]
In particular, at least one of the original diagonal or reflected off-diagonal directions has absolute coefficient in (2) at least \(\|Sv\|^2\|G\|/N\).

To prove (1), the residual gives \(7/8\le\|Cv\|\le L^2\|Sv\|\).
The imaginary part of \(v^*(C-iJ)v\) gives \(|v^*Jv|\le1/8\), so each sign subspace of \(J\) carries squared mass at least \(7/16\) of \(v\).
For \(E=\mathbf 1_{\{|A|\le t\}}\), commutation with \(J\) gives \(\|Ev\|\le1/8+\|ES\|\|B\|\|Sv\|\le1/4\).
Each of the two projections \(\mathbf 1_{\{A>t\}},\mathbf 1_{\{A<-t\}}\) therefore carries norm at least \(1/2\) of \(v\), and at least \(\sqrt t/(2L)\) of the unit vector \(w\).
Their \(X\)-spectra lie on opposite sides of \(-2\), at distance at least \(t\) from \(-2\).
For the real number \(w^*Xw\), one of these two parts thus lies at distance at least \(t\).
With \(\Pi=I-ww^*\), this proves \(\|\Pi Xw\|\ge t^{3/2}/(2L)\).
Write \(\delta=\|G\|\).
Since \(\Pi G\Pi^{\mathsf T}=(\Pi Zw)(\Pi Zw)^{\mathsf T}\), the norm of the latter rank-one matrix gives \(\|\Pi Zw\|\le\sqrt\delta\).
Also \(\Pi G\bar w=\Pi Xw+((Zw)^{\mathsf T}\bar w)\Pi Zw\), so \(\|\Pi Xw\|\le\delta+L\sqrt\delta\).
For \(\delta<1\) these inequalities give (1), and for \(\delta\ge1\) its lower bound is automatic.
Equation (2) follows by multiplying out the three terms.
Its coordinate assertion uses \(\max_{a,b}|G_{ab}|\ge\|G\|/N\) and the equality \(G_{ab}=G_{ba}\).
The large coordinate can depend on the complete realization and can be diagonal.
This matrix coefficient does not bound the difference of the determinants at the two values of a sign.

<a id="flips"></a>
## The actual reflected sign and a two-flip test

Fix \(X,Z\) and all the middle signs except the edge \(e=(a,b)\), \(a<b\).
Write \(Y=Y_0+sH\), \(H=E T E^{\mathsf T}\), where \(E=(e_a,e_b)\), \(T=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)\), and \(s=\pm N^{-1/2}\).
The same physical sign enters all three terms of \(B\).
Writing \(U=(SX E,SE,SZ E)\) and \(K=\left(\begin{smallmatrix}0&T&0\\T&0&0\\0&0&T\end{smallmatrix}\right)\) gives \(C(s)=C(0)+sUKU^{\mathsf T}\).
In particular \(F(s)=\det(C(s)-iJ)=\sum_{j=0}^6c_js^j\) has degree at most six, by multilinearity and the rank bound.
Writing \(h=N^{-1/2}\), the actual difference is exactly \(2h(c_1+h^2c_3+h^4c_5)\).
An isolated bound on the linear coefficient leaves both higher odd coefficients to control.
For every real \(s\) the inverse \(R_s=(C(s)-i)^{-1}\) exists and has norm at most one.
The resolvent identity gives the following update on \(\operatorname{ran}Q\) for the compressed unitary \(D(s)=I_Q+2iQR_sQ\):
\[
 D(s)-D(0)=-2is\,QR_0 U
 (I+sK U^{\mathsf T}R_0U)^{-1}K U^{\mathsf T}R_0Q .
\]
The six-dimensional inverse exists by the determinant lemma applied to \(C(s)-i\) and \(C(0)-i\).

Here is a sufficient estimate using actual uniformly chosen distinct edges; it allows a single edge to have very small influence.
Let \(m=N(N-1)/2\), denote the complete sign array of \(Y\) by \(y\), and let \(y^e\) flip both entries of one strict upper edge.
For an ordered uniformly random distinct pair \(e,f\), chosen independently of the original inputs, put
\[
 H_e(y)=\frac{\det(C(y^e)-iJ)}{\det(C(y)-i)} .
\]
For any fixed \(\varepsilon>0\), suppose along a deterministic sequence of dimensions
\[
 \Pr\bigl\{\ |H_e(y)-H_f(y)|\le e^{-\varepsilon N/2}\ \bigr\}\longrightarrow0 .
 \tag{3}
\]
Then \(\Pr\{|\det D(y)|<e^{-\varepsilon N}\}\longrightarrow0\) along that sequence.
Indeed there is a guard of probability \(1-o(1)\) on which all \(\|C(y^e)-C(y)\|\) are bounded by a fixed power of \(N\).
For example \(\|X\|\le N^2\) with probability tending to one by the second moment of \(\|X\|_{\mathrm{HS}}\), while \(\|Y\|,\|Z\|\le\sqrt N\) deterministically here.
On the guard the ratio \(|\det(C(y^e)-i)/\det(C(y)-i)|\) is polynomially bounded uniformly in \(e\), by the rank-six update and \(\|R_0\|\le1\) with the resolvent now taken at \(y\).
More explicitly, \(|\det(I+V)|\le(1+\|V\|)^6\) for the rank-at-most-six product \(V=(C(y^e)-C(y))(C(y)-i)^{-1}\).
If both flipped configurations have compressed determinant below \(e^{-\varepsilon N}\), then their difference in (3) is at most \(e^{-\varepsilon N/2}\) for all sufficiently large \(N\) on this guard.

Let \(p\) be the one-size marginal probability of the small compressed determinant, and \(r\) the probability that it is small at both \(y^e,y^f\).
Conditional on the inputs, the fraction \(V_y\) of single-edge flips with small determinant has expectation \(p\) after averaging over the inputs, since each deterministic reflected flip preserves the sign law.
Averaging \(V_y^2\) over equal and distinct ordered edges gives \(p^2\le p/m+(1-1/m)r\).
The preceding comparison bounds \(r\) by the probability in (3) plus the guard failure.
This proves the assertion.
If (3) holds for each positive tolerance along suitable further deterministic dimensions, the [marginal limsup criterion](../claims/Yin_C_F0190_v1.md#coupling-criterion) and the [Hermitian comparison potential](../claims/Yin_C_F0358_v3.md#comparison) imply the required ordinary limsup at \(i\).
The criterion (3) is sufficient; its probability for the specified heavy-tailed atom and the sign colors remains open.

<a id="fresh"></a>
## Conditioning in the middle color

The [reviewed coefficient bound](../claims/Yin_C_F0373_v1.md#decision-original-sign-reviewed) gives a positive proportion of strict upper coefficients uniformly in the vector on a high-probability event of \(X,Z\).
On any unit vector \(w\) chosen from this background, its [original middle-color estimate](../claims/Yin_C_F0373_v1.md#fixed-vector) bounds the probability of a ball of radius \(N^{-48}\) by \(C/N\).
A vector from the near-kernel of \(C-iJ\) uses \(Y\) and cannot be held fixed in this estimate.
For the actual two-flip comparison (3), the determinant update can contain its cubic and fifth powers of the same raw sign.
We can withhold an independent sparse set of edges that sees every proposed vector while changing the indefinite pencil by \(o(1)\) in norm.

<a id="thin-mask"></a>
## The frozen singular space and its complement

The [sparse original-sign construction](../claims/Yin_C_F0373_v2.md#thin-mask) uniformly moves the full matrix by \(O(N^{-1/8}\log N)\) on its good events.
Its [vector estimate](../claims/Yin_C_F0373_v2.md#many-output-directions) supplies exponentially small conditional ball probabilities after deletion of at most \(N/100\) output dimensions.
The [quantitative negative-edge count and restriction estimate](../claims/Yin_C_F0373_v2.md#edge-count) allow adaptive selection of \(v\) within the entire frozen near-kernel.
The effective operator requires the projection onto the small left singular space; it discards at least \(N-\operatorname{rank}Q\) outputs.
To determine how a change of one physical sign affects this operator, the calculation below tracks both complementary-space lifts through that same change.

<a id="mixed-flip"></a>
## Resampling and the number of near-null directions

The [exact two-point Schur identity](../claims/Yin_C_F0373_v3.md#mixed-flip) and its [relative lower bound](../claims/Yin_C_F0373_v3.md#relative-edges) estimate the response on the same adapted direction at adjacent sign vertices.
A [rotating-null example](../claims/Yin_C_F0373_v3.md#rotating-kernel) isolates the insufficiency of testing one vector alone.
The [original-law resampling estimate](../claims/Yin_C_F0373_v3.md#finite-clusters) instead bounds the joint event that \(s_1(C-iJ)\le N^{-3}\) and \(s_{k+1}(C-iJ)\ge N^{-1/4}\), for each fixed \(k\).
The proof normalizes the \(S\)-metric on the actual Takagi space, refreshes the same signs at every occurrence in the product, and tests the resulting Schur complement over every direction in that space.
A remaining event has a growing number of singular values below \(N^{-1/4}\); the [negative-index estimate](../claims/Yin_C_F0373_v2.md#edge-count) alone only bounds this number by a power of \(N\).
The Gaussian comparison in the finite-cluster proof incurs dimension-dependent error, and its one-variable determinant bound loses the reciprocal cluster dimension in the exponent.
An alternative continuation is to estimate the width or the normalized logarithmic contribution of a growing cluster directly, or to obtain a sufficiently tight microscopic count for \(C-iJ\).

<a id="growing-cluster-loss"></a>
## The logarithmic deficit on a growing cluster

Continue with the power-law first color and the two sign colors above.
Write \(M=C-iJ\), \(M_0=C-iI\), \(r=\operatorname{rank}Q\) and \(U_N=N^{-1}\log|\det M|\).
The matrix \(M_0\) has every singular value at least one, and \(M-M_0=2iQ\) has rank \(r\).
In particular there are at most \(r\) singular values of \(M\) below one.
Fix a large constant \(K\) so that both operator norms are at most \(N^K\) outside summable failures, using the Hilbert--Schmidt second-moment bound for each input before multiplying the fixed number of factors.
Apply rank interlacing to the increasing test clipped to the interval \([-3\log N,K\log N]\) in the logarithmic coordinate.
The normalized sums of this test on the two singular spectra differ by at most \((K+3)r\log N/N\).
The [negative-index estimate](../claims/Yin_C_F0373_v2.md#edge-count) makes this error vanish in probability through all dimensions and almost surely along the dyadics, by Markov's inequality and dyadic summability.
The [Hermitian comparison logarithm](../claims/Yin_C_F0358_v3.md#comparison) tends to \(u(i)\) almost surely.
Hence, with \(L_N=N^{-1}\sum_j\log^+(N^{-3}/s_j(M))\), one has \(U_N=u(i)-L_N+o_{\Pr}(1)\), and the error tends to zero almost surely along dyadic sizes under every coupling.
In particular a fixed positive downward deviation of \(U_N\) requires \(s_1(M)<N^{-3}\) outside an event of vanishing marginal probability.

Write \(m_N=\#\{j:s_j(M)<N^{-1/4}\}\).
The [fixed-cluster theorem](../claims/Yin_C_F0373_v3.md#decision-fixed-clusters-reviewed) implies
\[
 \Pr\{U_N<u(i)-\varepsilon,\ m_N\le k\}\longrightarrow0
 \qquad(\varepsilon>0,\ k\text{ fixed}).
\]
One can choose a deterministic integer sequence \(k_N\to\infty\), without an explicit rate, on which the same conclusion holds for every fixed \(\varepsilon>0\).
For each integer \(j\) choose an increasing threshold \(n_j\) such that the probability with \(k=j,\varepsilon=1/j\) is at most \(1/j\) for every \(N\ge n_j\), and set \(k_N=j\) between thresholds.
This only localizes a possible deficit to the large-count event.
A sufficient new estimate would bound \(L_N\) on \(m_N>k_N\) in marginal probability along favorable dimensions.
