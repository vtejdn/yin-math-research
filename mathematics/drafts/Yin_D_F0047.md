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

The [fixed candidate](../claims/Yin_C_F0373_v1.md#statement) gives a positive proportion of strict upper coefficients uniformly in the vector on a high-probability event of \(X,Z\).
On any unit vector \(w\) chosen from this background, its [original middle-color estimate](../claims/Yin_C_F0373_v1.md#fixed-vector) bounds the probability of a ball of radius \(N^{-48}\) by \(C/N\).
A vector from the near-kernel of \(C-iJ\) uses \(Y\) and cannot be held fixed in this estimate.
For the actual two-flip comparison (3), the determinant update can contain its cubic and fifth powers of the same raw sign.
We can withhold an independent sparse set of edges that sees every proposed vector while changing the indefinite pencil by \(o(1)\) in norm.

<a id="thin-mask"></a>
## Sparse independent middle edges

Take the event in the [uniform coefficient argument](../claims/Yin_C_F0373_v1.md#many-edges), with \(\|X\|\le N^2,\ \|Z\|\le K\) as in its proof.
Independently mark each strict upper edge with probability \(p=A_0\log N/N\), where \(A_0\) is a sufficiently large fixed constant.
Use one mark for both reflected entries.
With conditional probability tending to one uniformly on the background event, the marked set has maximum physical degree \(O(\log N)\), and for every complex unit \(w\) at least \(c' pN^2\) of the marked coordinates have \(|G_{ab}(w)|\ge N^{-47}/2\).
In fact, for a given vector the number of marked coefficients of modulus at least \(N^{-47}\) is a binomial variable of mean at least \(c pN^2\), with lower-tail failure at most \(\exp(-c pN^2/8)\).
A Euclidean \(N^{-51}\)-net of the complex unit sphere costs at most \((1+2N^{51})^{2N}\) points.
On the background guard \(\|G(w)-G(v)\|\le (4\|X\|+2\|Z\|^2)\|w-v\|\) for unit vectors, so a net approximation costs less than \(N^{-47}/2\).
Choose \(A_0\) large enough for the union bound.
The maximum degree claim follows by the scalar binomial upper tail and union over the \(N\) rows.
For each fixed vector conditional on \(X,Z\), the marks and all unmarked middle signs, the [antichain estimate](../claims/Yin_C_F0373_v1.md#fixed-vector) on the marked signs now has right side \(C/\sqrt{N\log N}\) at radius \(N^{-48}\).
The vector here may depend on all unmarked signs.

The specified heavy-tailed first color also satisfies \(\|X\|\le C_\delta N^{1/6+\delta}\) with probability tending to one, for each fixed \(\delta>0\).
For the part with normalized magnitudes \(v_{ij}\le1\), independence and \(\exp(t)\le 1+(e-1)t\) for \(0\le t\le1\) imply \(\max_i\sum_j v_{ij}^2\mathbf1_{\{v_{ij}\le1\}}\le C\log N\) with probability tending to one, using \(\sum_j\mathbb E v_{ij}^2\le1\) and a union over the rows.
Given all magnitudes, the truncated matrix is a sum of independent symmetric signed matrices; the sum of their squares is diagonal with precisely these row sums.
The [matrix sign moment estimate](../claims/Yin_C_F0356_v1.md#negative-sites) with moment order \(2\lceil\log N\rceil\) bounds the truncated operator norm by \(C'\log N\) with probability tending to one.
The proof of that estimate uses only selfadjoint coefficients through the variance bound and the trace dimension, so it applies to the indefinite reflected edge matrices.
The expected number of stars having any three distinct edges of normalized magnitude above one is \(O(N^4(N^{-3/2})^3)=O(N^{-1/2})\).
By the raw tail of order \(t^{-3}\), the probability of any normalized entry exceeding \(N^{1/6+\delta}\) is \(O(N^{-3\delta})\).
Except on these two events the large-entry part has operator norm at most \(2N^{1/6+\delta}\) by its row sums.
This proves the claimed bound.

Set all marked middle signs to zero to form \(Y_0,B_0,C_0\), retaining every diagonal sign.
Uniformly over all sign completions on the good mark and norm events,
\[
 \|C-C_0\|
 \le \|\,2+X\,\|(2\|X\|+\|Z\|^2)
        O(\log N/\sqrt N)
 \le C_\delta N^{-1/6+2\delta}\log N .
\]
The first bound uses the maximum degree to control \(\|Y-Y_0\|\) for every completion.
Taking, for instance, \(\delta=1/48\) makes the last bound \(O(N^{-1/8}\log N)\).
Let \(V_0\) be the right singular subspace of \(C_0-iJ\) at singular values at most \(N^{-1/16}\).
It is determined without any marked middle sign.
Its dimension is at most \(\operatorname{rank}Q=o(N)\) almost surely for the first color, since \(C_0-iJ=(C_0-i)+2iQ\), the first term has least singular value at least one, and \(\operatorname{rank}Q/N\to0\) by the semicircle law.
On the good events a unit vector with \(\|(C-iJ)v\|\le N^{-1/8}\) satisfies
\[
 \operatorname{dist}(v,V_0)
 \le N^{1/16}\bigl(N^{-1/8}+\|C-C_0\|\bigr)
 = O(N^{-1/16}\log N).
\]
This step puts near-kernel vectors near a space independent of the tested signs.
The space can grow with \(N\), and the approximation error is larger than the scalar test radius.
Controlling the simultaneous small singular values of the effective operator on that space, including its dependence on the signs through its complementary resolvent, remains necessary for this approach.

<a id="many-output-directions"></a>
## Independent vector observations on the sparse set

The same sparse mask, with \(A_0\) sufficiently large, gives an exponentially small conditional concentration probability for the *vector* \(Bw\) on each frozen direction \(w\).
There are constants \(c_3,c_4>0\) and events of background-and-mask probability tending to one such that, on each such event, for every unit \(w\), center \(u\in\mathbb C^N\), and subspace \(E\subset\mathbb C^N\) of dimension at most \(c_3N\), fixed before revealing the marked middle signs,
\[
 \Pr\{\operatorname{dist}(Bw-u,E)\le N^{-20}\mid X,Z,\text{mask},Y_{\rm unmarked}\}
       \le \exp(-c_4N).
 \tag{8}
\]
The center, space and vector can all depend on the conditioning information.
This tests the linear image in the original physical space and does not give the nonlinear determinant bound (3).

First, for every sufficiently small fixed \(\rho>0\) there is a fixed \(\tau>0\) such that, with probability tending to one, each affine matrix \(aX+bI+cZ\), \(|a|^2+|b|^2+|c|^2=1\), has fewer than \(\rho N\) singular values below \(\tau\).
The scalar pencils on this compact coefficient sphere are all full, so their free singular masses up to \(4\tau\) are uniformly small by the [uniform free estimate](../claims/Yin_C_F0352_v1.md#statement).
At each point of a fixed coefficient net the [finite weak singular law](../claims/Yin_C_F0186_v4.md#statement) bounds the count at \(2\tau\), using a continuous majorant supported in \([0,4\tau]\).
The weak law of large numbers for the independent squared magnitudes in \(X\) bounds \(N^{-1/2}\|X\|_{\rm HS}\) by a fixed constant with probability tending to one, and \(N^{-1/2}\|Z\|_{\rm HS}=1\).
Changing coefficients by at most \(s\) costs at most \(C s\sqrt N\) in Hilbert--Schmidt norm.
The singular decomposition of this difference splits off a part of rank at most \(C^2s^2N/\tau^2\), leaving norm at most \(\tau\).
Choosing the fixed mesh \(s\) sufficiently small proves the uniform assertion by rank interlacing.

Write \(H_{ij}=e_ie_j^{\mathsf T}+e_je_i^{\mathsf T}\), and let \(g_{ij}(w)=(XH_{ij}+H_{ij}X+ZH_{ij}Z)w\), without \(N^{-1/2}\).
The columns indexed by a fixed endpoint \(j\) satisfy
\[
 g_{ij}(w)=L_j e_i+L_i e_j,\qquad
 L_j=w_jX+(Xw)_jI+(Zw)_j Z .
 \tag{9}
\]
On the first [row-erasure exclusion](../claims/Yin_C_F0373_v1.md#erasures), for every unit \(w\) there are at least \(\gamma N\) indices \(j\) with \(\max(|w_j|,|(Zw)_j|)\ge N^{-5}\), up to rounding down.
Otherwise remove all such indices, and both residual norms outside them are at most \(N^{-9/2}\), contradicting that exclusion.
Take \(\rho<1/16\) in the affine singular count and fix any subspace \(V\) of dimension at most \(N/8\).
For each retained \(j\), project away \(V+\operatorname{span}(Xe_j,e_j,Ze_j)\) and divide \(L_j\) by the Euclidean norm \(d_j\) of its coefficient triple.
The projected normalized matrix still has at least \(3N/4\) singular values at least \(\tau\) for large \(N\), by interlacing and the bound on \(\rho\).
At least \(N/2\) of its columns have norm at least \(\tau/4\).
Otherwise take a set of \(\lceil N/2\rceil\) smaller columns; their squared Hilbert--Schmidt norm is less than \((N/2+1)\tau^2/16\), whereas their submatrix retains at least \(N/4-1\) singular values of size \(\tau\).
The term \(L_i e_j\) vanishes in this projection.
Since \(d_j\ge N^{-5}\), counting ordered pairs and then removing the diagonal and double counts gives at least \(c_5N^2\) strict upper edges satisfying
\[
     \operatorname{dist}(g_{ij}(w),V)\ge(\tau/4)N^{-5}.
 \tag{10}
\]
All these deterministic implications on the one background event hold simultaneously for all \(w,V\) in the stated ranges.

Conditional on its cardinality, the marked set is uniformly distributed, so we may reveal its edges in uniformly random order without replacement.
With probability tending to one there are at least \(L=\lfloor A_0N\log N/4\rfloor\) marks, by the binomial tail bound.
For a fixed unit \(w\) accept each of the first \(L\) sampled columns whose distance to the span already accepted exceeds \(\tau N^{-5}/8\), stopping at \(k=\lfloor N/8\rfloor\) accepted columns.
Before stopping, at most \(L=o(N^2)\) original choices have been removed, so (10) gives a conditional success probability at least a fixed \(c_6>0\) at each new draw.
Comparison with \(L\) independent Bernoulli trials of parameter \(c_6\), or iteration of their conditional exponential bound, gives failure at most \(\exp(-c_7L)\).
On success the complex Gram volume of the \(k\) selected columns exceeds \((\tau N^{-5}/8)^k\).
The norm of the matrix of all marked columns is at most \(C N^2\): a coefficient vector of Euclidean norm one forms a complex symmetric matrix \(H\) of Hilbert--Schmidt norm \(\sqrt2\), and \(\|(XH+HX+ZHZ)w\|\le (2\|X\|+\|Z\|^2)\|H\|\).
If more than half of the selected singular values were below \(N^{-15}\), their product would be at most \(N^{-6k}\) for large \(N\), contradicting the volume lower bound.
Adding the remaining marked columns only increases the squared singular values of the output Gram matrix.
Consequently at least \(\lfloor k/2\rfloor\) singular values of the complete marked map exceed \(N^{-16}\), uniformly in \(w\), with conditional probability tending to one.
For the uniform assertion, first union the failure probabilities for a fixed \(N^{-21}\)-net, choosing \(A_0\) so large that \(c_7 L>50N\log N\).
The number of net points is at most \((1+2N^{21})^{2N}\), and the linearity of the map in \(w\) changes its operator norm by at most \(CN^2N^{-21}\) in passing from a net point to its neighboring vector.

To prove (8), fix a background and a marked set with these properties, and condition on all unmarked signs.
Project the marked map away from \(E\) with \(\dim E\le N/100\), losing at most its codimension cost \(\dim E\) among its large singular values.
Even after projecting off the span of \(j<N/100\) further marked columns, at least \(N/40\) singular values still exceed \(N^{-16}\) for large \(N\).
The squared Hilbert--Schmidt norm of this projected map is at least \((N/40)N^{-32}\); as it has at most \(N^2\) columns, some column has distance at least \(N^{-18}\) from the previously selected output space.
Choose \(\lfloor N/100\rfloor\) such successive columns before seeing their middle signs.
After revealing every other marked sign, two different sign vectors on these chosen columns give projected outputs separated by at least \(2N^{-18}/\sqrt N\): use the last coordinate on which they differ and project off the preceding columns.
All \(2^{\lfloor N/100\rfloor}\) sign configurations are equiprobable, and a ball of radius \(N^{-20}\) meets at most one.
This proves (8), with arbitrary shifts due to the unmarked and remaining marked signs.

If a frozen proposed space \(W\) has \(\dim W=o(N/\log N)\), (8) may also be applied on a polynomially fine net of its unit sphere, since its entropy then is \(o(N)\).
For example, condition on the complete unmarked background and take a fixed linear map \(T\) of polynomial norm and fixed output erasure space \(E\) of the stated dimension; the target \(u=Tw\) can be used at each point.
On the norm guards \(\|B\|\) is polynomially bounded for every marked completion, by the row-degree bound and the polynomial norm of \(Y\).
For such \(W\), after choosing a sufficiently fine polynomial mesh, the probability of some unit \(w\in W\) with \(\operatorname{dist}((B-T)w,E)\le N^{-20}/2\) is at most \(\exp(-c'N)\).
An exact near-kernel vector of the complete indefinite pencil need only lie at the larger distance \(O(N^{-1/16}\log N)\) from the frozen space under the preceding estimate.
Moreover an effective equation on that space has the complementary inverse evaluated at the same marked signs.
Thus (8) proves a uniform linear test on sufficiently small frozen spaces and leaves the required approximation or nonlinear resolvent estimate open.

<a id="edge-count"></a>
## The actual frozen near-kernel in the power-law model

For this first color, with \(r=\operatorname{rank}Q=\#\{\lambda(X)<-2\}\), one has
\[
       \mathbb E(r/N)\le C N^{-1/12}.
       \tag{11}
\]
In particular \(r\le N^{23/24}\) except with probability \(O(N^{-1/24})\), summable on all dyadic dimensions.
We give a rate only for this specified raw law.
Truncate each raw upper entry in magnitude at \(\sqrt N\) by setting larger entries equal to zero.
Its truncated mean is zero by symmetry, the missing variance is \(O(N^{-1/2})\), and the truncated absolute third moment is \(O(\log N)\) by summing the \(k^{-4}\) masses.
The expected rank cost is \(O(\sqrt N)\), since each removed edge costs at most two and has probability \(O(N^{-3/2})\).
Write \(m_H(z)=N^{-1}\operatorname{Tr}(H-z)^{-1}\).
At height \(0<\eta\le1\) the rank cost in the expected Stieltjes transform is \(O(N^{-1/2}\eta^{-1})\), using rank interlacing and the integral of the absolute derivative of \((x-z)^{-1}\).

Replace the truncated upper entries one at a time by independent real Gaussians of variance one before division by \(\sqrt N\); include independent diagonal GOE entries of raw variance two in place of the zero diagonals.
For a real raw parameter multiplying \(H_{ij}/\sqrt N\), the absolute \(j'\)-th derivative of the normalized resolvent trace is at most \(2j'!\,N^{-1-j'/2}\eta^{-1-j'}\) for \(1\le j'\le3\), since the differentiated product has rank at most two.
The diagonal entries obey the same bound.
Taylor expansion through second order for each replacement, using independence from the common entry-deleted matrix, bounds the uniform expected-transform difference to the usual variance-one GOE by
\[
 C\bigl(N^{-1/2}\eta^{-1}
       +N^{-1/2}\eta^{-3}
       +N^{-1/2}\log(N+2)\eta^{-4}\bigr).
\]
The second term allows the variance mismatch, including the \(N\) zero diagonals whose cost is \(O(N^{-1}\eta^{-3})\).

For the comparison GOE, Gaussian integration by parts using
\(\mathbb E H_{ij}H_{kl}=(\delta_{ik}\delta_{jl}+\delta_{il}\delta_{jk})/N\)
and \(\partial R=-R(\partial H)R\), \(R=(H-z)^{-1}\), gives
\[
     1+z\,\mathbb E m_H=-\mathbb E m_H^2-N^{-2}\mathbb E\operatorname{Tr} R^2 .
\]
For example, the expectation of \(N^{-1}\sum_{ij}H_{ij}R_{ji}\) sums the two pairings into \(-N^{-2}\sum_{ij}(R_{jj}R_{ii}+R_{ji}^2)\).
The diagonal factor of two is included in this sum.
Replacing one independent upper-row group costs at most \(C/(N\eta)\) in normalized trace by rank interlacing, so the sum of squared replacement bounds gives \(\mathbb E|m_H-\mathbb E m_H|^2\le C/(N\eta^2)\).
Together with \(|\operatorname{Tr} R^2|\le N/\eta^2\), the quadratic equation at \(\mathbb E m_H\) has residual \(O(1/(N\eta^2))\).
If \(m_{\rm sc}\) is the upper-half-plane solution of \(m^2+zm+1=0\), its other root \(-z-m_{\rm sc}\) has imaginary part below \(-\eta\).
Factoring the quadratic and using \(\operatorname{Im}\mathbb E m_H>0\) bounds the difference to \(m_{\rm sc}\) by \(C/(N\eta^3)\).

Take \(\eta=N^{-1/12}, T=N^{1/24}\).
Eigenvalues below \(-T\) cost \(O(T^{-2})\) in expected normalized count by the trace second moment.
For each real eigenvalue in \([-T,-2]\), its Lorentz kernel integrates to at least \(\pi/2\) over \([-2T,-2+\eta]\), an interval containing both of its adjacent half-windows of width \(\eta\) for large \(N\).
The semicircle integral over this interval is \(O(\eta)\).
Indeed a reference point \(-2+s\) with \(0\le s\le2\eta\) contributes at most \(\pi\), and for \(s>2\eta\) its contribution on the entire left half-line ending at \(-2+\eta\) is at most \(2\eta/s\).
Integration against the semicircle density bounded by \(C\sqrt s\) on \(0\le s\le4\) proves this claim.
The uniform transform comparison on the interval costs \(O(TN^{-1/2}\log(N+2)\eta^{-4}+T/(N\eta^3))=O(N^{-1/8}\log(N+2))\).
Combining these bounds proves (11).

In particular the test (8) on the whole frozen space does apply with the actual probability estimates.
Fix a small \(s_0>0\) with \(\dim\mathbf1_{\{S<s_0\}}\le N/100\) with probability tending to one.
Such a constant exists by the first-color semicircle law and its zero mass at \(-2\).
On the established norm guards, \(\|S\|\le 2N,\ \|B_0\|\le C N^{5/2}\), and \(\sup_Y\|C-iJ\|\le C N^5\) over the possible marked completions.
Every unit \(v\in V_0\) satisfies \(1-N^{-1/16}\le\|C_0v\|\le\|S\|\|B_0\|\|Sv\|\), so \(\|Sv\|\ge N^{-4}\) for large \(N\).
Use \(w=Sv/\|Sv\|\) and let \(E\) be the spectral subspace \(S<s_0\).
On \(E^\perp\) apply \(S^{-1}\), of norm at most \(1/s_0\), to the residual \((C-iJ)v\).
For this frozen \(v\), the event \(\|(C-iJ)v\|\le 2N^{-26}\) forces \(Bw\) to lie within \(2N^{-22}/s_0\) of the affine space \(E+u(v)\), where \(u(v)=i(S|_{E^\perp})^{-1}P_{E^\perp}Jv/\|Sv\|\) is fixed under the conditioning.
Apply (8) and union over a Euclidean \(N^{-34}\)-net in the unit sphere of \(V_0\).
On \(r\le N^{23/24}\) its entropy is \(o(N)\); the norm bound \(C N^5\) makes the transfer error \(o(N^{-26})\).
It follows that, outside background-and-mask probability \(o(1)\), conditionally on the frozen information,
\[
 \Pr\{\ \exists v\in V_0,\ \|v\|=1:\ \|(C-iJ)v\|\le N^{-26}\ \}
      \le e^{-cN}.
 \tag{12}
\]
The exact singular vector of \(C-iJ\) may have a component outside \(V_0\); its image can cancel the residual of the frozen component in (12).
Passing to a Schur complement would require control in the small *left* singular space after compensating for that component.
Estimate (8) permits erasure of at most \(N/100\) output dimensions, whereas projection onto this left space erases at least \(N-r\).
Thus (12) addresses adaptive linear combinations within the frozen space and pinpoints the remaining complementary-space dependence.

<a id="mixed-flip"></a>
## A finite flip on the effective left and right spaces

A Schur identity expresses an actual middle sign flip as one mixed bilinear observation on two different vectors.
Use now the right singular subspace of \(M_0=C_0-iJ\) at singular values at most \(1/2\), with dimension at most \(r\).
In a Takagi basis for this complex symmetric matrix, write the unitary change of domain as \(U=(U_l,U_h)\) with \(U^{\mathsf T} M_0 U\) diagonal and nonnegative.
Its high block has least singular value greater than \(1/2\).
The uniform masked perturbation bound in the [sparse construction](#thin-mask) makes every high block of \(U^{\mathsf T}(C(y)-iJ)U\) invertible with inverse norm at most three for all large \(N\) on the good event.
Fix all marked signs but one, and call the two resulting pencils \(M_\pm=C(y^\pm)-iJ\).
Set \(K_\pm=U_h^{\mathsf T}M_\pm U_h\), \(T_\pm=U_h^{\mathsf T}M_\pm U_l\), \(W_\pm=U_l-U_h K_\pm^{-1}T_\pm\), and \(F_\pm=U_l^{\mathsf T}M_\pm U_l-T_\pm^{\mathsf T} K_\pm^{-1} T_\pm\).
Then \(U_h^{\mathsf T}M_\pm W_\pm=0\) and \(U_l^{\mathsf T}M_\pm W_\pm=F_\pm=F_\pm^{\mathsf T}\).
Expanding against \(W_+\) and \(W_-\) on opposite sides and using these two equalities gives
\[
        F_+-F_- = W_+^{\mathsf T}(M_+-M_-)W_- .
 \tag{13}
\]
With \(U_e=(SX E,SE,SZ E)\) and the symmetric real matrix \(K_e\) from the [reflected edge calculation](#flips), \(M_+-M_- =2N^{-1/2} U_e K_e U_e^{\mathsf T}\).
For a fixed reduced vector \(x\) of the appropriate dimension, let \(\xi_\pm=U_e^{\mathsf T}W_\pm x\).
Subtracting the two high-block equations at the minus lift gives
\[
 \xi_+-\xi_-=-2N^{-1/2} U_e^{\mathsf T}U_h K_+^{-1}
                       U_h^{\mathsf T}U_e K_e \xi_- .
 \tag{14}
\]
Consequently for any edge satisfying \(6N^{-1/2}\|U_e\|^2\le d\), the actual scalar increment obeys
\[
 \left|\frac{\sqrt N}{2}x^{\mathsf T}(F_+-F_-)x-\xi_-^{\mathsf T}K_e\xi_-\right|
   \le d\|\xi_-\|^2 .
 \tag{15}
\]
This follows from (13), (14) and \(\|K_e\|=1\).
Thus checking \(|\xi_-^{\mathsf T}K_e\xi_-|>2d\|\xi_-\|^2\) would give a genuine two-sign difference of at least \(2d\|\xi_-\|^2/\sqrt N\) on that edge.
This comparison controls higher powers in the reflected flip by a local feature norm.
On the guards \(\|X\|\le C_\delta N^{1/6+\delta}\), \(\|Z\|\le K\), and \(N^{-1}\operatorname{Tr}X^2\le 2\), there are \(N-o(N)\) indices \(j\) with \(\|Xe_j\|\le\log N\), by the sum of squared column norms.
For edges between any two such indices, \(\|U_e\|^2\le C(2+\|X\|)(1+K^2+\log^2 N)\).
The coefficient \(d\) in (15) may therefore be chosen \(O_\delta(N^{-1/3+\delta}\log^2 N)\) on these edges.
The [many-coefficient bound](../claims/Yin_C_F0373_v1.md#statement) is an absolute lower bound for a single vector, and does not give the relative inequality in (15) for enough flips of a single adaptive vector.
Even such an inequality for one reduced vector would still require an argument controlling the least value or normalized determinant of the complete reduced matrix.
