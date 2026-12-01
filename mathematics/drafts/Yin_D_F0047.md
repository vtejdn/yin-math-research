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

<a id="raw-tail-restore"></a>
## At the raw-tail lattice scale

The [one-edge restoration comparison](../claims/Yin_C_F0373_v4.md#raw-tail-restore) localizes downward logarithmic changes when restoring large raw integers; in particular a slowly growing normalized cutoff makes them negligible on the dyadics.
The [ordinary deficit estimate](../claims/Yin_C_F0373_v4.md#ordinary-deficit) leaves only singular values beyond a stretched-exponential depth in the unmodified model.
Here we keep the normalized raw cutoff **fixed**, so that there are order \(\sqrt N\) restored entries and their one-coordinate lattice atoms are of order \(1/\sqrt N\).
Their separate moderate losses can still be controlled directly in normalized logarithmic units.

Let \(T=K\sqrt N\) for any fixed \(K>0\) and sufficiently large \(N\).
Follow the same original integer restoration, revealing the flagged values one at a time after the flags and all unflagged data have been drawn.
At step \(h\) let \(f_h\) be the conditional univariate determinant polynomial, \(t_h\) the next raw integer, and \(Z_h=\log^-|f_h(t_h)/f_h(0)|\), using \(\log^-a=\max(0,-\log a)\).
All intermediate determinants at integer arguments are nonzero.
The degree and relative-root interval estimate give, for every \(x\ge0\),
\[
 \Pr\{Z_h>x\mid\text{flags and past}\}
    \le C(e^{-x/12}+T^{-1}).
\]
For \(x\le12\log 2\) enlarge \(C\) and use the trivial bound.
Integrating this tail up to \(bN\) and summing conditionally over the \(J_T\) flagged entries yields, for \(b>0\),
\[
 \mathbb E\,N^{-1}\sum_{h\le J_T}\min(Z_h,bN)
      \le C\bigl(N T^{-3}+b N^2T^{-4}\bigr).
 \tag{4}
\]
In particular, at every fixed \(\varepsilon>0\),
\[
 \Pr\{U_N<U_N^{[T]}-\varepsilon\}
 \le C_\varepsilon(N T^{-3}+b N^2 T^{-4})
       +\Pr\{\ \text{some }Z_h>bN\ \}.
 \tag{5}
\]
The term due to moderate losses has limsup at most \(C_\varepsilon b/K^4\).
The estimate is on the loss from the truncation and makes no assumption on the least singular values or the determinant at the starting matrix.

There is a concrete one-dimensional remaining test for the last term.
For each nonzero root \(z\) of each \(f_h\), counted with multiplicity, use the predictable weight
\[
  W_T(z)=\min(1,(T/|z|)^4)\,
     \mathbf1_{\{\operatorname{dist}(z,\{n\in\mathbb Z:|n|>T\})
                          \le |z|e^{-bN/12}\}} .
\]
When a disk is occupied its center has modulus at least \(T/(1+e^{-bN/12})\).
The integer atom bound used for the fixed restoration theorem gives for that disk probability at most \(C(e^{-bN/12}+W_T(z)/T)\).
The term with \(e^{-bN/12}\) allows intervals wider than one point at arbitrarily large roots.
Conditional union at the first violating step and the tower property therefore give
\[
 \Pr\{\exists h:Z_h>bN\}
 \le C\,\mathbb E J_T\,e^{-bN/12}
       +{C\over T}\mathbb E\sum_{h\le J_T}\sum_{z:f_h(z)=0}W_T(z).
 \tag{6}
\]
For fixed \(K>0\), if the final weighted frequency divided by \(T\) tends to zero for each fixed \(b>0\) on favorable dimensions, (5)--(6) and then \(b\downarrow0\) prove that the *original* ordinary log has no downward discrepancy of fixed size from this truncation on those dimensions.
The expected total number of candidate closest atoms without the lattice-distance test is only \(O(\mathbb E J_T/T)=O(K^{-4})\) after multiplication by their one-site probabilities.
This bound alone does not tend to zero for fixed \(K\).
Quantitative avoidance of the integer lattice by the conditional roots, and the ordinary logarithm of the starting truncated model, remain open.

<a id="mean-compression"></a>
## The middle-color conditional mean on the whole negative space

Return to the pure \(k^{-4}\) mass at the prescribed point \(i\).
In view of the [one-sided ordinary-log comparison](../claims/Yin_C_F0373_v4.md#raw-tail-restore), first truncate at the growing raw threshold \(T=\sqrt N\log^2(N+2)\).
In this section put \(X'=X^{[T]},\,A'=2+X',\,S=|A'|^{1/2},\,Q=\mathbf1_{(-\infty,0)}(A')\), \(B=X'Y+YX'+ZYZ,\ C=SBS,\ R=(C-i)^{-1}\), \(D=I_Q+2iQRQ\).
The mean matrix
\[
        D_*=\mathbb E_Y D
           =I_Q-2Q\,\mathbb E_Y[(I+C^2)^{-1}]\,Q
 \tag{7}
\]
is Hermitian and depends only on \(X',Z\).
The formula uses the symmetry \(Y\mapsto -Y\), under which \(C\mapsto-C\).
Writing \(t_N=N^{-1/40}\), we have
\[
       \Pr(\|D-D_*\|>t_N)\longrightarrow0,\qquad
       \sum_j\Pr(\|D-D_*\|>t_N)\big|_{N=2^j}<\infty .
 \tag{8}
\]
This controls every direction of the negative subspace, without selecting that direction independently of \(Y\).

Write \(L=\log(N+3)\).
Work on the background guards \(\|X'\|\le C L^2,\ \|Z\|\le K,\ \operatorname{rank}Q\le N^{11/12}\).
The first guard holds with vanishing and dyadically summable failure by the [truncated norm bound](../claims/Yin_C_F0373_v4.md#raw-tail-restore), and the second by the sign matrix norm bound.
By rank interlacing \(\operatorname{rank}Q\le n_-(2+X)+2J_T\).
The [negative index estimate](../claims/Yin_C_F0373_v4.md#power-edge) and \(\mathbb E J_T=O(\sqrt N)\) bound the failure of the rank guard by \(O(N^{-1/12})\).
Condition on such a fixed \(X',Z\); all middle signs, including diagonals, are still independent and fair.

For each fixed pair of complex unit vectors \(u,v\) put \(F(Y)=u^*Rv\).
We claim that uniformly in all sign configurations
\[
            \sum_e |F(Y^e)-F(Y)|^2\le C L^{24}/N ,
 \tag{9}
\]
where \(e\) runs through the diagonal and strict upper sign coordinates and \(Y^e\) flips that coordinate with its reflection.
For off-diagonal \(e=(a,b)\) use the six-column factor \(U_e\) and symmetric matrix \(K_e\) in the [physical edge calculation](../claims/Yin_C_F0373_v3.md#flips) with \(X'\) in place of \(X\).
For \(e=(a,a)\) use the three columns \(SX'e_a,Se_a,SZe_a\), with the symmetric matrix interchanging the first two coordinates and fixing the third.
In both cases the change of \(C\) is \(h U_eK_eU_e^{\mathsf T}\), \(|h|=2/\sqrt N,\ \|K_e\|=1,\ \|U_e\|^2\le C L^6\).
For any vector \(w\) put
\[
 a_j(w)^2=|(X'Sw)_j|^2+|(Sw)_j|^2+|(ZSw)_j|^2.
\]
The sum over \(j\) is at most \(C L^6\|w\|^2\).
At a strict edge, \(\|U_e^{\mathsf T}w\|^2=a_a(w)^2+a_b(w)^2\); a diagonal edge uses only its one site.

Since \(\|R\|\le1\), the rank update has \(\|(I+hK_eU_e^{\mathsf T}RU_e)^{-1}\|\le2\) for large \(N\).
The resolvent identity therefore expresses \(F(Y^e)-F(Y)\) as the leading term
\(-h\,u^*R U_eK_e U_e^{\mathsf T}Rv\) plus an error of modulus at most
\[
  2h^2\|U_e\|^2
        \|U_e^{\mathsf T}R^*u\|\,\|U_e^{\mathsf T}Rv\|.
\]
Set \(w=R^*u,\ x=Rv\), both of norm at most one.
At a strict edge the leading contraction without \(h\) is bounded by \(a_a(w)a_b(x)+a_b(w)a_a(x)\), because \(K_e\) pairs different physical endpoints.
At a diagonal edge use \(a_a(w)a_a(x)\).
The squared sum of the leading terms is thus at most \(C L^{12}/N\).
For the errors it suffices to use \(\sum_e\|U_e^{\mathsf T}w\|^2\|U_e^{\mathsf T}x\|^2\le C N L^{12}\), by expanding the two-site sums and counting each site at most \(N\) times in the terms with repeated endpoints.
The extra factor \(h^4\max_e\|U_e\|^4\) bounds the squared error sum by \(C L^{24}/N\).
This proves (9); replacing a true flip by its derivative without estimating the repeated-endpoint terms would not suffice.

For a real component \(f\) of \(F\), (9) yields conditional tails at most \(2\exp(-cNt^2/L^{24})\) around its conditional mean.
Indeed the one-coordinate entropy of \(e^{\lambda f}\) is at most its covariance with \(\lambda f\), by concavity of \(\log\).
For two equally likely values this covariance is bounded by a constant times \(\lambda^2\mathbb E_e[e^{\lambda f}(f-f^e)_+^2]\) for \(\lambda>0\), since \(e^a-e^b\le e^a(a-b)\) for \(a\ge b\).
Tensorization of entropy on the independent signs and the uniform squared-difference bound give \(\operatorname{Ent}(e^{\lambda f})\le C\lambda^2L^{24}\mathbb E e^{\lambda f}/N\).
Integrating \((\lambda^{-1}\log\mathbb E e^{\lambda f})'\) and applying exponential Markov proves the two-sided bound, also using \(-f\).
Use the real and imaginary parts and a fixed \(1/4\)-net for both unit vectors in \(\operatorname{ran}Q\).
There are at most \(9^{4\operatorname{rank}Q}\) pairs, and the net gives an operator norm bound by a fixed multiple of its bilinear-form maximum.
Since \(Nt_N^2/L^{24}=N^{19/20}/L^{24}\gg N^{11/12}\), the conditional failure in (8) is at most \(\exp(-cN^{19/20}/L^{24})\) on the guards.
This proves (8) in both asserted senses.

Let \(k_N\) be the number of eigenvalues of \(D_*\), counted with multiplicity, whose absolute values are at most \(2t_N\).
List the singular values of \(D\) in increasing order \(\delta_1,\ldots,\delta_{\operatorname{rank}Q}\).
On (8)'s good event, \(\delta_j\ge t_N\) for \(j>k_N\) by the singular-value perturbation inequality.
All \(\delta_j\le1\) since \(D\) is the compression of a unitary.
Thus, up to \(o_{\Pr}(1)\) and an error vanishing almost surely on dyadic sizes, the *entire* normalized negative log of this truncated compression is \(N^{-1}\sum_{j\le k_N}\log^-\delta_j\).
Indeed the error is bounded on the guards by \(N^{-1}\operatorname{rank}Q\log(1/t_N)\).
The dimension \(k_N\) in this remaining estimate is a function of \(X',Z\) alone.
In particular \(k_N=0\) with probability tending to one on favorable dimensions would suffice for the lower bound.

To check the Hermitian reference for this truncated sample without equating \(S\) to its original counterpart, compare their inertia distribution functions.
The [finite inertia comparison](../claims/Yin_C_F0358_v3.md#comparison) tests \(C\) against the Hermitian polynomial \(A'BA'-tA'\), with an error at most \(n_-(A')+\dim\ker A'\) for every real \(t\).
Both here and in the original sample the kernel of \(2+X'\) or \(2+X\) is exactly zero: each underlying symmetric integer matrix has algebraic eigenvalues, and its nonzero eigenvalues scaled by \(\pi/\sqrt{15N}\) cannot equal \(-2\).
For fixed \(t\) the two Hermitian polynomial evaluations differ in rank by at most \(C J_T\) by telescoping, uniformly in \(t\).
The distribution functions of the Hermitian references therefore differ by at most \(C(r_{\rm orig}+J_T)/N\), by rank interlacing and \(\operatorname{rank}Q\le r_{\rm orig}+2J_T\).
Outside summable probabilities both Hermitian reference norms are bounded by some fixed power of \(N\), using the original Hilbert--Schmidt input guards.
On that interval the variation of \(\frac12\log(1+t^2)\) is \(O(\log N)\).
The normalized reference logarithms consequently differ by \(o_{\Pr}(1)\) and almost surely by \(o(1)\) along dyadics, by the index and flag bounds already used.
The original Hermitian reference tends almost surely to \(u(i)\).
Together with the one-sided restoration this gives, along any deterministic subsequence of dyadic dimensions,
\[
   u(i)-U_N(i)\ \le\ {1\over N}\sum_{j\le k_N}\log^-\delta_j+o(1)
\]
almost surely under every coupling, and the same inequality with \(o_{\Pr}(1)\) through all dimensions.
Determining or bounding this conditional mean's spectrum near zero at \(t=1\) in the pure \(k^{-4}\) model remains an additional mathematical input.

<a id="critical-recurrence"></a>
## The original critical law under independent size completions

For the pure \(k^{-4}\) mass, the original one-size marginals already yield the exact dimension-limsup for every fixed nonreal \(z\) when the dimensions are sampled independently.
Indeed even under an arbitrary coupling the event
\[
        \limsup_j U_{2^j}(z)=\limsup_N U_N(z)=u(z)
\]
has probability at least a constant \(c_z>0\).
In particular any coupling with trivial size-tail sigma-field gives this event probability one.
This statement alone does not give probability one for unrestricted couplings.

Choose a sufficiently small fixed \(K>0\), depending on the prescribed nonreal point, and start the [restoration path](#raw-tail-restore) at \(T=K\sqrt N\) in raw integer units.
The [closed-walk norm comparison](../claims/Yin_C_F0373_v5.md#core-norm) for the symmetrically truncated core at \(T_0=\sqrt N/\log^3(N+3)\) uses only entry symmetry, the variance bound and the normalized size cutoff.
It therefore applies to the present \(\Pr(V>T)\asymp T^{-3}\) law.
The probability of three incident edges above \(T_0\) is \(O(N^{-1/2}\log^{27}(N+3))\) by the same count, which is summable on all dyadic dimensions.
Thus, except with vanishing probability and eventually on all dyadic sizes almost surely, the strip up to \(K\sqrt N\) adds a symmetric matrix of norm at most \(2K/\sigma\).
In particular, for \(K\le1\), the truncated first color and both sign inputs have norms bounded by fixed constants independent of \(K\) on guards of these types, and \(\|(A_T)_-\|\le 2K/\sigma+o(1)\).
All limits in probability and dyadic almost-sure bounds for the Hermitian reference \(N^{-1}\log|\det(C_T-z)|\to u(z)\) in the [bounded reference argument](../claims/Yin_C_F0373_v5.md#reference) apply at this *fixed* cutoff multiplier.
They use only the bounded norms, \(J_T/N\to0\) and fixed-polynomial weak limits.
The negative-rank fraction \(\operatorname{rank}Q_T/N\to0\) in probability and almost surely along the dyadics, by interlacing with the original first color (rank difference at most \(2J_T\)) and the atomless semicircle at \(-2\).
Choose \(K=K_z>0\) small enough that
\[
 (2/|\operatorname{Im}z|)\|B_T\|\sqrt{\|A_T\|\|(A_T)_-\|}\le1/2
\]
on the guards with probability tending to one and eventually almost surely on the dyadics.
For example first fix common upper norm guards using \(K\le1\), then take \(K\) so small that their constant multiple of \(\sqrt{3K/\sigma}\) is below \(1/2\).
The negative-space compression is within \(1/2\) of minus the identity.
Its normalized log is bounded in absolute value by \((\log 2)\operatorname{rank}Q_T/N\), which tends to zero.
This gives the ordinary starting log limit at this particular fixed \(K_z\), as well as an eventually nonzero determinant almost surely on dyadic sizes.

Given the flags at \(T=K_z\sqrt N\), all nonexceeding entries and \(Y,Z\), a nonzero starting determinant permits successive conditional successes with probability at least \(1-C(N^{-4}+T^{-1})\) at each step, up to the first failure.
Induction now gives the *product* lower bound
\[
 \Pr\{\text{every restoration succeeds}\mid\text{flags and fixed values}\}
       \ge [1-C(N^{-4}+T^{-1})]^{J_T}
\]
on such a starting sample, with the success threshold \(N^{-48}\) for each ratio.
Here \(J_T\) is binomial with mean at most \(C_{K_z}\sqrt N\); a fixed larger bound \(J_T\le C'_{K_z}\sqrt N\) fails with at most \(e^{-c_{K_z}\sqrt N}\) by binomial concentration.
For large \(N\) the displayed conditional probability is consequently at least \(c_z>0\) on these starting guards; its constant can be small and is independent of \(N\) and the desired log tolerance.
On complete success \(U_N(z)\ge U_N^{[T]}(z)-48J_T\log N/N\).
Since the starting log tends to \(u(z)\) in probability, every fixed lower neighborhood \(U_N(z)>u(z)-\varepsilon\) has \(\liminf_N\) probability at least \(c_z\).

For the asserted statement on arbitrary couplings, define \(G_N\) as complete success on a nonzero starting determinant with \(J_T\le C'_{K_z}\sqrt N\).
Its one-size probabilities have limit inferior at least \(c_z\).
For any coupling, the probability of infinitely many of the dyadic \(G_N\) is at least this constant, by the elementary lower bound for the probability of a limsup of events.
On an event of probability one the starting statistics converge along those dimensions and the [original upper bound](../claims/Yin_C_F0186_v4.md#statement) holds on all dimensions.
This yields the positive-probability limsup equality.
The equality of the two limsups with \(u(z)\) is a size-tail event, so in particular it has probability one when this tail field is trivial.
Independent dimensions are one instance; alternatively complete-success events from independent dyadic samples satisfy the second Borel--Cantelli lemma directly.
A further sufficient coupling condition is that, given the flags, nonexceeding first-color entries and other colors at every size, the flagged dyadic arrays are conditionally independent across sizes and each whole array has the product conditional law of the original signed tail coordinates at that size.
For almost every such environment the nonzero and count guards hold eventually along the dyadics, and the same conditional product lower bound and Borel--Cantelli give infinitely many successes.
The unrestricted-coupling problem still asks for one-size lower failure probabilities tending to zero along favorable dimensions, which a fixed positive success probability cannot provide.

<a id="physical-tail-space"></a>
## Physical reduction at the small fixed cutoff

The [physical inverse and rank comparison](../claims/Yin_C_F0373_v9.md#physical-tail-space) localize any remaining original deficit to at most \(O(\sqrt N)\) physical singular values and to depths beyond \(o(\sqrt N)\).
The [exact three-block determinant](../claims/Yin_C_F0373_v9.md#flagged-determinant) retains the linear and quadratic terms of the same original integer at its true pair of sites.
A base sampled independently of the flag set will be used to distinguish the contributions of isolated site pairs from the coupling between them.

<a id="conditional-dyson"></a>
## A six-parameter equation for the middle-color mean

Use the *growing* cutoff \(X'=X^{[\sqrt N\log^2(N+2)]}\) and notation from [the mean compression](#mean-compression).
Conditional on \(X',Z\), that mean can be approximated without summing over sign completions.
On the guards \(\|X'\|\le C L^2,\|Z\|\le K\), \(L=\log(N+3)\), put
\[
 (T_1,T_2,T_3)=(SX',S,SZ),\qquad (W_1,W_2,W_3)=(S,X'S,ZS).
\]
For a physical matrix \(V\) define the completely positive map
\[
    \Sigma_0[V]=\sum_{l,r=1}^3 T_l\,\operatorname{tr}_N(W_l V W_r^*)\,T_r^* .
\]
It is completely positive, for instance by expanding the normalized trace against the matrix units to obtain Kraus operators.
More explicitly \(\Sigma_0[V]=N^{-1}\sum_{a,b}K_{ab}V K_{ab}^*\) with \(K_{ab}=\sum_l T_l e_a e_b^{\mathsf T}W_l\).
There is a unique solution with \(0<V_*\le I\) to \(V_*=(I+\Sigma_0[V_*])^{-1}\), and
\[
          \|\mathbb E_Y R-iV_*\|\le C(1+L)^{60}/\sqrt N .
 \tag{13}
\]
Here constants depend only on the norm guards, not on a cross-size coupling.
In particular \(D_*\) in (7) can be replaced in the \(t_N=N^{-1/40}\) window argument by \(I_Q-2QV_*Q\), with an enlargement of its fixed window constant.
The six real entries of the symmetric matrix \((\operatorname{tr}_N W_l V_* W_r^{\mathsf T})_{lr}\) determine this positive equation.

To prove (13), write \(H_e=U_e K_e U_e^{\mathsf T}\) for the normalized-entry directions used in (9).
Equivalently \(H_e=\sum_l T_l E_e W_l\), where \(E_e\) is the corresponding symmetric coordinate matrix.
Set \(\Sigma_N[V]=N^{-1}\sum_e H_e V H_e^*\).
For any matrix \(B\) direct summation gives
\[
  N^{-1}\sum_e E_e B E_e=\operatorname{tr}_N(B)I+
        N^{-1}(B^{\mathsf T}-\operatorname{diag} B)
\]
with the actual single contribution of each diagonal sign.
As \(\|T_l\|,\|W_l\|\le C L^3\), this gives \(\|\Sigma_N[B]-\Sigma_0[B]\|\le C L^{12}\|B\|/N\).
In particular \(\|\Sigma_0[I]\|\le C L^{12}\).

Forcing sign \(e\) to either value gives resolvents \(R^\pm_e\) with norm at most one.
The exact two-value sign identity, applied before averaging over the other signs, gives
\[
  \mathbb E_Y[C R]=-\frac1N\sum_e H_e\,\mathbb E_Y[R^+_e H_e R^-_e].
\]
We compare this sum to \(-\mathbb E_Y[\Sigma_N[R]R]\) in operator norm.
The errors can be bounded simultaneously at every sign configuration by testing any unit \(u,v\).
The resolvent update gives \(\|R^\pm_e-R\|\le 2\|H_e\|/\sqrt N\), \(\|U_e^{\mathsf T}R^\pm_e v\|\le2\|U_e^{\mathsf T}R v\|\) and \(\|(R^\pm_e-R)v\|\le C\|U_e\|\|U_e^{\mathsf T}Rv\|/\sqrt N\), using \(\|U_e\|^2\le C L^6\).
The endpoint-feature sum gives \(\sum_e\|U_e^{\mathsf T}x\|^2\le C N L^6\|x\|^2\) by counting the incident edges at each site, and hence \(\sum_e\|H_e x\|^2\le C N L^{12}\|x\|^2\).
In the expansion of \(R^+_e H_e R^-_e-R H_e R\), the first error has bilinear absolute value after the outer \(H_e\) bounded by \(C L^9 N^{-1/2}\|H_e u\|\|U_e^{\mathsf T}Rv\|\).
This uses \(\|R^+_e-R\|\) and \(\|H_e R^-_e v\|\le2\|U_e\|\|U_e^{\mathsf T}Rv\|\).
The second error has the same bound using \(\|(R^-_e-R)v\|\) and \(\|H_e\|\le C L^6\).
Cauchy--Schwarz in the sum and the factor \(1/N\) now bound the resulting operator error by \(C L^{18}/\sqrt N\).

Let \(\bar R=\mathbb E_Y R\).
The concentration used in (9), before taking any net, bounds the standard deviation of each fixed unit bilinear form of \(R\) by \(C L^{12}/\sqrt N\).
By averaging the \(N\) coordinate bilinear forms and the bounds on the exterior factors, each scalar \(\operatorname{tr}_N W_l R W_r^*\) differs from its mean in \(L^1\) by at most \(C L^{18}/\sqrt N\).
It follows that \(\|\mathbb E[\Sigma_0[R]R]-\Sigma_0[\bar R]\bar R\|\le C L^{24}/\sqrt N\).
Using \((C-i)R=I\) and the covariance correction, we obtain
\[
          \|I+i\bar R+\Sigma_0[\bar R]\bar R\|\le C L^{24}/\sqrt N.
\]
Symmetry of the middle signs gives \(\bar R=iV\) with \(0<V\le I\), so for \(T=(I+\Sigma_0[V])^{-1}\) we have \(\|V-T\|\le e_N=C L^{24}/\sqrt N\).

Here is the stability and uniqueness argument, retaining the dependence on the possibly growing background norm.
Set \(\lambda=(1+\|\Sigma_0[I]\|)^{-1}\).
The continuous map \(B\mapsto(I+\Sigma_0[B])^{-1}\) preserves the compact convex real symmetric interval \([\lambda I,I]\); finite-dimensional Brouwer gives a real symmetric solution \(V_*\) there.
Any positive Hermitian solution lies in this interval.
The approximate solution satisfies \(T\ge\lambda I,\ V\ge(\lambda-e_N)I\).
Use a Kraus expression \(\Sigma_0[B]=\sum_\nu A_\nu B A_\nu^*\) and normalize \(V-V_*\) by \(V^{-1/2}\) on the left and \(V_*^{-1/2}\) on the right.
The inverse identity \(T-V_*=-T\Sigma_0[V-V_*]V_*\) gives a two-sided map with factors \(L_\nu=V^{-1/2}TA_\nu V^{1/2}\) and \(B_\nu=V_*^{1/2}A_\nu^* V_*^{1/2}\).
Its row variance is
\(\sum L_\nu L_\nu^*=V^{-1/2}(T-T^2)V^{-1/2}\le I\), since \(e_N<\lambda^2\) for large \(N\).
Its column variance is \(\sum B_\nu^*B_\nu=I-V_*\le (1-\lambda)I\).
Row-column Cauchy--Schwarz thus bounds the normalized linear term by \(\sqrt{1-\lambda}\) times the norm of the normalized difference.
The remaining term has norm at most \(2e_N/\lambda\).
This gives \(\|V-V_*\|\le C e_N/\lambda^2\), establishing (13).
With zero error the same argument gives uniqueness for any other exact positive solution.
This replacement computes the conditional mean to a much smaller scale than (8) but does not estimate the number or logarithmic loss of its near-zero compressed modes.

<a id="offsite-count"></a>
## Averaging the coupling between the flagged site pairs

For the original pure critical law, at each fixed \(z\notin\mathbb R\) the following is a strengthening of the [square-root physical count](../claims/Yin_C_F0373_v9.md#statement) at a polynomial threshold:
\[
        \#\{j:s_j(P-z)\le N^{-1/4}\}\le N^{49/100}
 \tag{14}
\]
with probability tending to one and eventually almost surely along the dyadics under every coupling.
In particular (11)'s original physical clipping conclusion extends to \(b_N=o(N^{51/100})\), \(b_N\to\infty\).
The argument uses the tail exponent three and a second independent base draw; simply conditioning on a zeroed subgraph does not make its resolvent independent of the locations of the flags.

Choose a sufficiently small fixed \(K=K_z>0\), \(T=K\sqrt N\), a second threshold \(T'=N^{1/2+\eta}\) with \(\eta=1/200\), and \(t=N^{-1/5}\).
Independently on each strict upper edge draw a base integer \(M^0\) with the signed law conditioned on \(|M|\le T\), and a flag with probability \(\rho=\Pr(|M|>T)\le C_KN^{-3/2}\).
All flags are independent of the entire base matrix and of \(Y,Z\).
At flagged edges draw independent original integers from the conditional tail law in place of \(M^0\); this yields exactly the original Wigner input.
For an intermediate matrix replace a flagged integer by its tail draw only when the latter has magnitude at most \(T'\); otherwise keep the base integer.
No extra independence is imposed between different sizes by this one-size representation.

The base matrix \(P_0=(2+X_0)B_0\) has \(\|(P_0-z)^{-1}\|,\|X_0\|,\|Y\|,\|Z\|\le C_z\) on a base-measurable guard whose failure vanishes and is summable along dyadic sizes.
Here \(X_0\) is the independent conditional base, \(B_0=X_0Y+YX_0+ZYZ\).
To see these guards directly, the conditional small first-color law has raw truncated second moment at most \(\sigma^2/(1-\rho)\) and its tail below \(T\) is bounded by the original tail divided by \(1-\rho\).
At \(T_0=\sqrt N/\log^3(N+3)\) the [core walk bound](../claims/Yin_C_F0373_v5.md#core-norm) applies after multiplying the core by \(\sqrt{1-\rho}\); the resulting fixed-margin bound on its norm about two has summable failures.
The conditional tail between \(T_0,T\) has maximum degree at most two with failure \(O(N^{-1/2}\log^{27}N)\).
It adds norm at most \(2K/\sigma\).
With the sign norm guards this yields the fixed small-negative-part estimate in the [physical inverse argument](../claims/Yin_C_F0373_v9.md#physical-tail-space), after choosing \(K\) and fixed core norm margins sufficiently small for the chosen \(z\).
Thus the inverse and the other base operators are bounded before any flag locations are drawn.

Let \(S\) be the actual set of sites incident to any flag, \(s=|S|\), and let \(E\) be its coordinate isometry.
The near-full intermediate-to-original rank cost for the polynomials is at most \(6J_{T'}\) by the same rank identity, with \(\mathbb E J_{T'}=O(N^{1/2-3\eta})\).
Write \(\Lambda=E^{\mathsf T}(X_{\rm mid}-X_0)E\).
With vanishing and dyadically summable failure the flag graph has maximum degree two, by the three-edge count, and \(s=O(\sqrt N)\), by its binomial edge count.
On these events \(\|\Lambda\|\le C_zN^\eta\), since a nonzero restored difference has magnitude at most \((T'+T)/(\sigma\sqrt N)\).
For any physical matrix \(B\) put \([B]=E^{\mathsf T}BE\) and let \([B]_{\rm diag}\) keep just the diagonal entries.
Conditionally on a good base sample, for every fixed base-measurable \(B\) of norm at most \(C_z\),
\[
    \mathbb E_{\rm flags}\|[B]-[B]_{\rm diag}\|_{\rm HS}^2\le C_z .
\]
Indeed for distinct sites \(i,j\), both can be selected either by their own edge, of probability \(\rho\), or by two distinct incident flags, together of probability at most \(N^2\rho^2\).
Multiplying this \(O_K(N^{-1})\) upper bound by \(\sum_{ij}|B_{ij}|^2\le N C_z^2\) gives the result.
This estimate is taken before imposing any degree or count guard on the flags.

Let \(A_0=2+X_0,\ R_0=(P_0-z)^{-1}\), \(T_1=I,T_2=A_0,T_3=A_0Y\).
For the intermediate matrix use the [three-block factorization](../claims/Yin_C_F0373_v9.md#flagged-determinant), with \(F=I_{3s}+\mathcal V R_0\mathcal U\), \(\mathcal U=(T_1E,T_2E,T_3E)\).
For its \(j\)-th block column the three block rows added to the identity are
\[
 \begin{split}
 &\Lambda[B_0R_0T_j]+\Lambda^2[YR_0T_j]
              +\Lambda[Y]\Lambda[R_0T_j],\\
 &\Lambda[YR_0T_j],\qquad \Lambda[R_0T_j].
 \end{split}
\]
Define \(F_{\rm loc}\) by replacing every square bracket here by its diagonal.
Every compressed base operator is bounded by a fixed constant before taking its diagonal.
On the good flag graph event, telescoping the products and using the Hilbert--Schmidt ideal inequality gives
\[
  \|F-F_{\rm loc}\|_{\rm HS}^2
   \le C_z N^{4\eta}\sum_B\|[B]-[B]_{\rm diag}\|_{\rm HS}^2 ,
\]
where \(B\) runs through only the displayed finite list, independent of \(N\).
The conditional expectation of the right side is \(O_z(N^{4\eta})\).
Thus the expected number of singular values of this difference above \(t\), charged only on the good base and flag guards, is at most \(C_zN^{4\eta}t^{-2}\).
No statement of small full operator norm is needed.

The matrix \(F_{\rm loc}\) splits over connected components of the flag graph, since only \(\Lambda\) has off-diagonal entries in the physical-site coordinate.
The total number of sites in components with at least three vertices has bounded expectation: \(\mathbb E\sum_i\binom{\deg(i)}2=O(N^3\rho^2)=O(1)\).
A connected component of size \(v\ge3\) contains at least \(v-2\ge v/3\) such incident pairs, as is already seen on a spanning tree.
Charge all three auxiliary dimensions of those sites.
Each other component is an isolated flagged edge, with a \(6\)-square matrix depending on just its one tail integer and the data already fixed in the base and flag graph.
When the normalized increment on that edge is zero this matrix is the identity.
As a function of its increment \(\lambda=(m-M^0)/(\sigma\sqrt N)\) it has entries of degree at most two, and its determinant \(f(\lambda)\) has degree at most twelve with \(f(0)=1\).
If the tail draw exceeds \(T'\) the intermediate increment is zero, so it cannot produce \(s_{\min}\le2t\).
Otherwise its norm is at most \(C_z N^{2\eta}\), hence a singular value at most \(2t\) requires \(|f(\lambda)|\le C_z t N^{10\eta}\).

For any root \(w\ne0\) of this polynomial let \(h=(C_z t N^{10\eta})^{1/12}\).
The necessary event \(|\lambda-w|\le h|w|\) becomes \(|m-(M^0+\sigma\sqrt N w)|\le h|\sigma\sqrt N w|\).
On \(|m|>T\) and \(|M^0|\le T\), occurrence forces \(|\sigma\sqrt N w|\le 2|m|/(1-h)\).
For sufficiently small \(h\) its event is consequently contained in a relative disk at \(M^0+\sigma\sqrt N w\) with relative radius at most \(4h\), by the triangle inequality.
The original tail lattice estimate bounds its conditional probability by \(C_K(h+T^{-1})\).
Using all at most twelve roots and then averaging the binomial number of flagged edges gives expected small-singular-value count of the isolated blocks bounded by
\[
 C_z\sqrt N\bigl((t N^{10\eta})^{1/12}+T^{-1}\bigr).
\]
The bound holds after fixing the graph, prior to exposing the independent tail magnitudes; multiplying the uniform conditional bound by the expected edge count is legitimate.
The floors \(t=N^{-1/5},\eta=1/200\) make this \(O_z(N^{39/80})\).
The contribution from the Hilbert--Schmidt error is \(O_z(N^{21/50})\).
Indeed, split \(F-F_{\rm loc}\) at singular threshold \(t\); its bounded-norm part and its remaining rank imply
\[
     \#\{s(F)\le t\}\le\#\{s(F_{\rm loc})\le2t\}+\#\{s(F-F_{\rm loc})>t\}.
\]

To pass the count to the physical matrix put \(A=R_0\mathcal U\), \(B=\mathcal V\), so \(R_0(P_{\rm mid}-z)=I+AB\), \(F=I+BA\).
The block matrix \(\left(\begin{smallmatrix}I&A\\-B&I\end{smallmatrix}\right)\) admits the two unit triangular reductions with diagonal forms \(\operatorname{diag}(I+AB,I)\) and \(\operatorname{diag}(I,F)\).
All factors and their inverses cost at most \((1+\|A\|)^2(1+\|B\|)^2\le C_zN^{4\eta}\) in the singular-value comparison, since \(\|A\|\le C_z,\|B\|\le C_zN^{2\eta}\).
The extra factor \(R_0\) in the physical spectrum has bounded norm.
For large \(N\), \(C_zN^{4\eta}N^{-1/4}<t<1\), so the count for \(P_{\rm mid}-z\) below \(N^{-1/4}\) is bounded by the one for \(F\) below \(t\), and the inserted unit values do not enter.
The original-to-intermediate rank cost has expectation \(O_z(N^{97/200})\).
These estimates give expected count \(O_z(N^{39/80})\) on the good base and flag guards, with the guard indicators discarded from the positive upper bounds when taking expectations.
Markov at \(N^{49/100}\) costs \(O_z(N^{-1/400})\), and the guard failures vanish and are summable on the dyadics.
This proves (14).

The original log clipped at \(N^{-1/4}\) tends to \(u(z)\) by the [physical comparison](../claims/Yin_C_F0373_v9.md#statement).
Lowering the clip to \(e^{-b_N}\) costs at most \(N^{49/100}b_N/N=o(1)\) on (14), and a shallower \(b_N\to\infty\) already satisfies that earlier square-root clipping result.
This proves the claimed improvement of the logarithmic window in all-size probability and dyadic almost-sure convergence under every coupling.
It still permits a nonvanishing ordinary deficit from fewer singular values at exponentially smaller scales.
