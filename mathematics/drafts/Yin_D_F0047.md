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
<a id="single-spike-cubic"></a>
<a id="square-size-phases"></a>
<a id="true-root-phases"></a>
<a id="deterministic-bands"></a>
<a id="square-word-increments"></a>
<a id="square-resolvent-increments"></a>
<a id="bounded-history-phases"></a>
## Original positive-imaginary-axis comparison

The two [certified simple resonances](../claims/Yin_C_F0380_v1.md#statement) are the only real roots of the homogeneous pair polynomial \(Q(t)=p(t)p(-t)\).
The [deterministic-band theorem](../claims/Yin_C_F0373_v13.md#statement) gives the ordinary log after erasing slowly shrinking neighborhoods of these two roots.
The [exact neighboring-size kernel and finite-history phase estimate](../claims/Yin_C_F0373_v14.md#statement) now applies unconditionally to both roots for any fixed number of prior original tail pairs.
The next comparison treats an ordinary inverse after an entire fixed-band exterior has been filled, and allows a polynomial number of actual band draws.

<a id="macroscopic-safe-history"></a>
## The ordinary inverse after a macroscopic nonresonant history

Write \(\mathcal Z=\{t_*,-t_*\}\) and fix a sufficiently small constant \(0<\delta<|t_*|/4\).
Take the small background cutoff \(T=K\sqrt N\) with \(4K<\sigma(|t_*|-\delta)\).
At \(N=n^2\) a raw entry is a band entry when \(\operatorname{dist}(M/(\sigma n),\mathcal Z)\le\delta\).
All band entries are flags.
Call the remaining flags nonband.
The probabilities of both labels are of fixed positive order \(n^{-3}\) for these fixed constants, by the explicit \(k^{-4}\) law.
Therefore both counts are of order \(n\) with probability tending to one.
The actual constants can depend on \(\delta,K\).

Use the [independent background array](../claims/Yin_C_F0373_v13.md#uniform-pair), with alternative \(M_e^0\) at every flag.
On the nonband flag graph suppress collisions, large off-diagonal bracket incidences at threshold \(N^{-1/8}\), and pairs lacking the following fixed coefficient tolerance in their local six-degree polynomial \(q_e\).
Choose that tolerance \(c_\delta>0\) sufficiently small both for the normalized floor away from the \(\delta/2\)-bands and for the simple-root separation used below.
As in the [geometric selection](../claims/Yin_C_F0373_v13.md#selection), this graph is independent of the alternatives, \(Y,Z\) before the additional selections.
The expected count of the suppressed nonband flags on the base and count guards is at most
\[
        C_{\delta,K}\{1+N^{1/4}+n N^{-d_\delta}\}=o(n)              \tag{16}
\]
for some \(d_\delta>0\), by the [fixed-accuracy estimate](../claims/Yin_C_F0373_v13.md#uniform-pair) on a uniform pair.
Keep the alternative as the current value at every such suppressed flag.
On all geometrically retained nonband flags use the original true value, including arbitrarily large ones.
Every band flag is still at its alternative.
Call this actual integer completion the nonband state.
This selection uses the locations and the band versus nonband categories but no specific still-hidden band magnitude or band location is needed once the nonband edge locations are known.
The unused nonband values can be restored last at the [vanishing ordinary downward cost](../claims/Yin_C_F0373_v13.md#zero-and-restore), also after other integer values have been specified, since their conditional nonband law retains a fixed fraction of the full signed tail.

On guards of probability tending to one the normalized local blocks of all retained nonband pairs have least singular value bounded below by \(c'_\delta>0\).
Indeed \(\max_{\rm flags}|M_e^0|\le N^{1/4}\) with vanishing failure and their nonzero increments then stay at least \(\delta/2\) away from \(\mathcal Z\).
The full off-diagonal restriction has norm \(O(N^{-1/32})\) after dividing each pair row by \(1+|t_e|\).
The [two-channel identity](../claims/Yin_C_F0373_v13.md#all-amplitudes) therefore gives
\[
        \|\mathcal K_{\rm non}^{-1}\|\le C_\delta .
 \tag{17}
\]
This holds uniformly when any subset of the nonband values is replaced by its own small alternative, including a cut on their upper magnitudes.

For each of the nine full feature brackets, its entries in this ordinary nonband inverse obey the neighboring-square conclusion of the [bounded-base theorem](../claims/Yin_C_F0373_v14.md#square-resolvent-increments).
More explicitly couple the alternative arrays by the nested rejection streams there, using the first raw integer of each stream for the genuine full-sample value.
Use common infinite sign arrays.
For a fixed old endpoint or pair, \(n\) times the difference of each such bracket entry between \(n^2\) and \((n+1)^2\) tends to zero in probability.
These brackets themselves still converge in probability on a fixed pair to the free diagonal blocks at both sites and zero across distinct sites.
The latter follows directly from (17): the inverse change from the conditional-small base has rank \(O(n)\) and bounded operator norm on invariant probability guards, so old exchangeable site diagonals have mean absolute change \(O(1/n)\), and a uniform off-diagonal pair has vanishing second moment on those guards.
All exterior feature factors here are just fixed channel blocks and \(Y\), uniformly bounded on the sign guard.

We give details for the finer scaled difference.
First hold a large \(A>K\) fixed and keep the base integer instead of every retained original draw of magnitude \(>An\).
The expected number of these edges is \(O(n A^{-3})\).
Both the full and upper-capped nonband states have the ordinary inverse bound (17), and their inverse and all feature-bracket differences have rank at most a fixed multiple of this upper count.
Averaging absolute diagonal entries by trace norm on the common permutation-invariant guards bounds each specified site's expected error times \(n\) by \(C_\delta A^{-3}\).
For a distinct pair, averaging squared entries by the squared Hilbert--Schmidt norm gives an \(n\)-scaled error tending to zero for fixed \(A\).
Bounds off the guards cost a vanishing probability, without requiring an inverse norm bound there.
Thus it suffices to prove the scaled difference for each fixed \(A\) and then let \(A\to\infty\).

Compare the capped nonband state to the intrinsic independent-coordinate model in which one uses the original integer exactly on \(Kn<|M|\le An\) outside the bands and keeps the alternative otherwise, without any geometric suppression.
Every such coordinate is a symmetric raw variable bounded by \(C_A n\) with second moment tending to \(\sigma^2\) and higher absolute moments \(O_{A,h}(n^{h-3})\) at every integer \(h\ge4\).
For example the difference of its second moment from that of the original law is \(O_K(1/n)\) by the lost second tail moment, plus the alternative's bounded second moment times the flag probability.
Its coordinates and the two other colors are independent within size.
At adjacent old sizes the status of an edge can change only through the finitely many raw threshold strips about \(Kn,An\) or \(\sigma n(t_j\pm\delta)\), or because the nested stream selected different alternatives.
Each strip has fixed length away from zero in raw units at those sizes and probability \(O_{\delta,K,A}(n^{-4})\); a coincident boundary can be counted twice without harm.
Thus only \(O_{\delta,K,A}(1)\) old edges change in expectation before applying the different normalizations.
The intrinsic capped model has bounded full input norm with high probability by the same small-core and degree-two argument at the fixed upper cap.
The proof of [rooted word increments](../claims/Yin_C_F0373_v14.md#square-word-increments) therefore applies to this triangular law: old mismatch ranks have the same bounds, the conditional second moments converge to one after normalization by \(\sigma\), higher even moments obey the same counting power, and a fresh root-to-new edge beyond \(n^{1/2}\) still has total exception \(O(n^{-1/2})\).
This gives \(n\)-scaled neighboring increments tending to zero for all fixed words of the intrinsic capped model.
Each word on the capped nonband state differs from its intrinsic version by rank at most its fixed degree times the suppressed-edge count in (16).
Both norms are bounded at fixed \(A\) on the guards.
Averaging trace norm over old or new site indices gives \(o(1)\) at the \(n\)-multiplied diagonal scale, and similarly by squared Hilbert--Schmidt norm at distinct endpoints.
Thus all fixed words on the geometrically retained, capped nonband state have the same neighboring-square property.

To transfer this to its true ordinary inverse, use \(\mathcal K\) itself, with \(\|\mathcal K\|\le C_A\) and \(\|\mathcal K^{-1}\|\le C_\delta\) on the capped guards.
Its zero-input two-channel value is invertible, so padding old inputs by zeros preserves uniform inverse and norm bounds.
The [Neumann remainder proof](../claims/Yin_C_F0373_v14.md#square-resolvent-increments) applies with the following rank bookkeeping.
Scaling the good old inputs by \(n/(n+1)\) costs a multiplier interval of length \(O(1/n)\), with bounded derivative and a uniformly invertible \(\mathcal K\) all along that short segment at fixed \(A,\delta\).
After padding this scaled matrix, changing the three physical inputs to their next-square geometric versions costs rank \(O(n)\) in expectation on the joint guards: there are \(2n+1\) new sites, \(O(1)\) old threshold changes, and \(o(n)\) expected geometric deletions at each endpoint of this comparison.
The change of \(\mathcal K\), a fixed block polynomial, has the same rank bound.
For \(T_0=I-c\mathcal K^*\mathcal K\) with suitable constant \(c=c_{A,\delta}>0\), the inverse remainder \(T_0^{j+1}\mathcal K^{-1}\), including the exterior feature factors, has norm \(C_{A,\delta}\rho_{A,\delta}^{j+1}\), \(\rho_{A,\delta}<1\).
Its difference across the padded rank comparison has expected rank \(O((j+1)n)\) on the invariant common guards, by the exact inverse identity and telescoping.
The site-diagonal scaled expected absolute error is consequently at most \(C_{A,\delta}(j+1)\rho_{A,\delta}^j\), with the radial derivative costing the same bound and distinct-site entries controlled using squared Hilbert--Schmidt norm.
Send \(n\to\infty\) for the fixed polynomial approximants, then \(j\to\infty\) at the fixed cap and finally \(A\to\infty\).
This proves the asserted scaled continuity of the true unbounded-amplitude nonband history.

<a id="polynomial-band-history"></a>
## Subsequent true band values in polynomially growing number

There is \(\gamma=\gamma_{\delta,K}>0\) such that the following holds for every deterministic integer sequence \(0\le b_n\le N^\gamma\).
After building the nonband state, choose a uniform ordering of *all* original band edges.
Restore the first \(b_n\) genuine signed band values, with all their original reflected occurrences; choose the next band edge as the test pair.
With probability tending to one there are at least \(b_n+1\) band entries, since their binomial mean is of order \(\delta n\).
Denote the current physical two-channel matrix by \(\mathcal K_{\rm hist}\).
Its ordinary inverse exists in all integer configurations at \(i\).
For bounds let \(r_N=N^{-1/64}\) and choose \(0<\gamma<\min(1/128,d_\delta/2)\).
Then on events of probability tending to one
\[
              \|\mathcal K_{\rm hist}^{-1}\|\le C_\delta/r_N .
 \tag{18}
\]

Here the conditional sampling order is important.
First reveal the nonband flag locations, their used values, the full alternative array and the other colors, along with the total number of band edges if desired.
Conditional on the category counts the band edges are uniform without replacement from the unordered pairs outside the nonband locations.
This uses independent identically distributed signed raw values at each edge, and independence of the alternatives from every tail category and draw.
Consequently the first \(b_n\) band positions, after the nonband edge set has been given, are sampled uniformly from those remaining pairs.
Conditional on their positions their true signed values are independent with the original law conditioned on the fixed bands.
The next location, given the past locations and values, is again uniform on the still-available pairs.
The specific unexposed band locations are not revealed.

With probability tending to one these first \(b_n\) pairs do not touch any earlier nonband flag or each other: the union bound is \(O_{\delta,K}(b_n/n+b_n^2/N)\) on the full count guard.
They have the fixed coefficient tolerance simultaneously except with \(O_{\delta,K}(b_n N^{-d_\delta})+o(1)\) by independent base sampling and the uniform marginal distribution of each chosen pair.
The probability that a new endpoint has a large off-diagonal bracket against any retained nonband endpoint, its partner, or an earlier new endpoint tends to zero.
Indeed the nine bounded base matrices have at most \(C N^{1/4}\) entries exceeding \(N^{-1/8}\) in each row or column.
Conditional on the entire bounded base and nonband geometry a uniform unused unordered pair has endpoint mass \(O(1/N)\) at each site since only \(O(n+b_n)\) of the \(N(N-1)/2\) possible pairs are excluded.
The bound for incidences with the \(O(n+b_n)\) earlier sites is \(O_{\delta,K}(b_n N^{-1/4}+b_n^2 N^{-3/4})\), and the partner-pair bound is \(O_{\delta,K}(b_nN^{-3/4})\) by counting all large matrix entries.
For the small-entry operator estimate, the union of the unfiltered nonband endpoints and these \(b_n\) additional band positions is vertex-exchangeable and independent of the base conditional on its cardinality.
Its size is \(O(n)\) on the count guard.
The same fourth-trace argument bounds the full small-entry compression there by \(N^{-1/32}\) outside vanishing failure, before taking the further retained subset.
These probability bounds concern typical old configurations; they are not imposed on the still-fresh test magnitude.

For all good local coefficient arrays in a sufficiently small fixed neighborhood of \(Q\), if a real \(t\) in the bounded increment range of a band entry satisfies \(|q_e(t)|\le C r_N\), then \(t\) lies within \(C'_\delta r_N\) of the real part of one of the two roots in the designated simple-root disks.
Indeed each disk contains exactly one root, all other roots remain separated there, nonreal limiting roots stay off the real interval and the leading coefficient stays bounded away from zero.
On the uniformly bounded range the local norms are also bounded.
Thus \(\Pr\{s_{\min}(D_e(t)/(1+|t|))<c r_N\}\le C_\delta(r_N+n^{-1})\) conditionally on the fixed geometry and base at each of these edges.
The signed raw law conditional on the band has maximum atom \(O_\delta(1/n)\), from the \(k^{-4}\) masses and \(\Theta_\delta(n)\) candidate integers, and an interval of normalized length \(C'_\delta r_N\) contains \(O_\delta(nr_N+1)\) integers irrespective of its center or the base shift.
A union over \(b_n\) costs \(o(1)\).
Together with the fixed old nonband floors and the \(O(N^{-1/32})=o(r_N)\) off-diagonal error, the normalized inverse formula now gives (18).

The bracket differences from the nonband history have rank \(O(b_n)\) and operator norm \(O_\delta(r_N^{-1})\) on the old-history inverse guard.
For the next uniform edge outside \(O(n+b_n)\) used or excluded pairs, their diagonal test entries therefore have conditional expected absolute values \(O_\delta(b_n/(N r_N))\), since a site has probability \(O(1/N)\) of occurring as an endpoint and the trace norm bounds the absolute diagonal sum.
Their off-site test entries have conditional second moments \(O_\delta(b_n/(N^2 r_N^2))\) by summing the squared Hilbert--Schmidt norm over all remaining ordered pairs.
One uses the actual measurable current inverse bound in these conditional assertions, charging its marginal failures separately.
Both estimates give a vanishing \(n\)-scaled entry difference in probability.
The conditional norm at the test pair is bounded in probability since its nonband counterpart is bounded and this difference is small.
Consequently the six coefficients at the test pair differ from their nonband counterparts by \(o_{\Pr}(1/n)\).

Finally the nonband-background brackets at the fresh pair have, for purposes of bounded probability tests, the same limiting behavior as at an independent uniform edge.
The uniform law outside \(O(n+b_n)\) pairs differs from the uniform law on all unordered pairs by total variation \(O((n+b_n)/N^2)\).
The event that the total band count is insufficient has probability \(o(1)\) and may be discarded, so it does not change this conclusion for the marginal corrections.
By exchangeability the independent pair may be taken to be a fixed old pair in the neighboring-square experiment above.
Since both real roots are simple, the [circle phase test](../claims/Yin_C_F0373_v12.md#true-root-phases) and ordinary nonband kernel continuity give, just as in the [fixed-history argument](../claims/Yin_C_F0373_v14.md#bounded-history-phases),
\[
 \lim_{L\to\infty}L^{-1}\sum_{n\le L} n\,
    \Pr\{\text{the genuine next band restoration lowers the absolute determinant ratio
                      below }N^{-24}\}=0 .                          \tag{19}
\]
The event is taken empty when the next band edge does not exist.
On good coefficient neighborhoods, a drop requires a lattice hit at one of the two simple-root corrections with raw width \(O(nN^{-4})\).
Irrationality of \(\sigma t_*\) and \(-\sigma t_*\), weak adjacent-square continuity, and the \(o_{\Pr}(1/n)\) coefficient replacement give vanishing Cesaro average of either hit probability.
On any coefficient-neighborhood failure the fresh conditional band law still costs at most \(C_\delta/n\) in a relative disk at radius \(N^{-4}\) for an eligible root: \(|M_e|=O_\delta(n)\) there and \(|M_e^0|\le Kn\), hence the raw disk has radius \(O_\delta(nN^{-4})\).
The scaled exceptional cost therefore vanishes.
The remaining nonband suppressions have an ordinary recovery comparison, but (19) only covers a polynomially growing initial portion of the \( \Theta_\delta(n)\) true band draws.
There is no uniform control here of the ordinary inverse at a history containing a fixed positive fraction of those band values.


<a id="weighted-shells"></a>
## Shell-weighted comparison down to a polylogarithmic number of genuine pairs

Write \(n=\sqrt N\) throughout this argument, including in nonsquare dimensions, and \(l=\log(N+3)\).
Take the small fixed \(K>0\), independent alternative integers \(M_e^0\), and flags \(|M_e|>T=Kn\) of the [two-channel comparison](../claims/Yin_C_F0373_v13.md#all-amplitudes).
For a matched pair \(e\) let \(G_e\) now use its *complete* two-site feature compression, all nine base brackets including the two off-diagonal entries between its endpoints.
Put
\[
  t_e=(M_e-M^0_e)/(\sigma n),\quad
  D_e^\sharp(t)=(I_6+t(J\otimes W)G_e)/(1+|t|),\qquad
  u_e=\min\{1,s_{\min}(D_e^\sharp(t_e))\}.
\]
Thus only interactions between distinct physical pairs will form the error matrix.
Discard flags touching another flag, and those whose two-site \(G_e\) differs by more than a sufficiently small fixed tolerance from its limiting homogeneous block.
Call the remaining matching eligible.
These first discards precede every true tail draw.
The expected count of collisions is \(O_K(1)\).
The expected count of the second discards on the base and count guards is at most \(C_Kn N^{-d_0}\) for some \(d_0>0\).
Indeed the [fixed-accuracy diagonal bounds](../claims/Yin_C_F0373_v13.md#uniform-pair) apply at a uniform distinct pair, and an off-diagonal entry exceeds a fixed tolerance there with probability \(O(1/N)\) on the base guard by the squared Hilbert--Schmidt estimate.
The unfiltered isolated matching of a given size is uniform and independent of the base.

Let \(r=2^{-j_*}\), \(j_*=\lfloor\log_2(n/l^{20})\rfloor\) at sufficiently large sizes.
Thus \(l^{20}/n\le r<2l^{20}/n\).
Use the regular labels \(a=2^{-j}\), \(0\le j<j_*\), for \(a/2<u_e\le a\), and use the label \(a=r\) for the residual event \(u_e\le r\).
Conditional on the full base and flag graph these labels are independent across eligible pairs; let \(p_{e,a}\) denote the probabilities.
Uniformly for them,
\[
                         p_{e,a}\le C_K a .                          \tag{20}
\]
To see this, on the fixed coefficient neighborhood the normalized determinant \(\det D_e^\sharp(t)\) is bounded away from zero at large \(|t|\), by the nonzero six-degree leading term and coefficient continuity.
On the bounded real interval its only possible small values lie near the two simple roots of the [limiting pair polynomial](../claims/Yin_C_F0380_v1.md#statement).
Each small complex disk about one of these roots contains exactly one root of the local polynomial, and all its other factors there are bounded away from zero uniformly.
The local normalized block norm is bounded.
Thus \(u_e\le a\) for sufficiently small \(a\) requires \(t_e\) within \(C_Ka\) of one of those two local roots.
The genuine signed tail at \(T\) has maximal atom \(O_K(1/n)\), so the probability is \(O_K(a+1/n)=O_K(a)\) for \(a\ge r\); the larger labels are immediate.
At a residual pair all but one singular value of \(D_e^\sharp(t_e)\) are bounded below by a uniform constant.
Indeed at a real simple root of a matrix determinant its rank defect is exactly one, by the adjugate formula; the other five singular values stay bounded below on fixed small neighborhoods under the fixed tolerance on the matrix entries.

Put \(\theta=l^{-5}\).
For pairs \(e\ne f\) with realized labels \(a,b\), mark both for later restoration if any of the nine full base brackets \(B\) has an entry of modulus greater than \(\theta\sqrt{ab}\) from one of their sites to a site of the other, in either direction.
The locations of these newly marked pairs are known after the labels and before their exact integers are used.
The crucial estimate is that the true cost of restoring all these entries is \(o(1)\), even though conditioning on an individual label can give an arbitrarily small denominator \(p_{e,a}\).

For fixed \(a,b\) and a fixed bounded base bracket, let \(H^{ab}\) keep the off-diagonal entries of \(B\) with \(|B_{ij}|\le\theta\sqrt{ab}\), zero elsewhere.
Its row and column squared sums are bounded by \(C_K\), and \(\|H^{ab}\|\le C_K/(\theta\sqrt{ab})\) by discarding large entries of absolute row and column sums at most \(C_K/(\theta\sqrt{ab})\).
Uniformly over the \(O(l^2)\) label pairs and the finite bracket list, outside vanishing and dyadically summable failure,
\[
 \frac{\|\text{restriction of }H^{ab}\text{ from shell }b
                  \text{ to shell }a\text{ with same-pair blocks removed}\|}{\sqrt{ab}}
 \le C_K\left\{\frac{1}{n\theta r}+\sqrt{\frac{l}{nr}}+l\theta\right\}. \tag{21}
\]
We give the sampling details since labels depend on the sampled background entries.
Use the isolated matching before any background rejection, conditioning on its number of edges at most \(C_Kn\) and on the entire guarded base.
Give each edge an independent fair partition color.
For any realized arrays the left-shell/right-shell matrix with its whole same-pair blocks removed is four times the conditional mean of its restriction from the second partition color to the first.
Every ordered cross-pair entry receives the factor \(1/4\), and a same-pair entry never occurs.
Conditional on the original positions and partition, label membership on different edges is independent.
On the first side each shell indicator is dominated by an independent Bernoulli selector of probability \(\min(1,C_Ka)\), and on the second side use \(\min(1,C_Kb)\).
These envelopes can be drawn independent of the base and matching positions by the independent-uniform coupling on each side.
Pairs failing the coefficient guard are simply absent from the true indicators.
Taking the larger rectangular restriction can only increase its operator norm.
For each fixed pair of labels this coupling is only used to bound its marginal moment, so no independent joint labels on a single edge are assumed.

Given the envelope endpoint counts, their two site sets are uniform disjoint sets: the whole initial matching is uniform and independent of the envelope and partition colors.
The counts exceed \(C_K n a,C_K n b\) only with probability \(C\exp(-c_K nr)\) conditionally on the fixed size cap, by ordinary independent Bernoulli tails (with two endpoints per selected pair).
In moments of order \(k=C_D l\) the complement costs a negligible amount, since even the unrestricted norm of \(H^{ab}\) divided by \(\sqrt{ab}\) is \(O_K(1/(\theta r^2))\), polynomial in \(N\), and \(nr\ge l^{20}\).
For each fixed pair of admissible counts the uniform disjoint sets are independent uniform subsets of those sizes conditioned to be disjoint.
The latter conditioning probability is bounded below by \(c_K>0\), since both sets have size at most \(C_Kn\) in \(N=n^2\) sites, by the product formula for avoiding the first set.
Each independent uniform set is in turn dominated in moments by a Bernoulli site set of density \(C'_K a/n,C'_K b/n\), respectively, with a bounded factor from conditioning its cardinality to exceed the desired one.
The probabilities of both such cardinality guards can be taken at least one half using \(nr\to\infty\).

For completeness, if \(H_0\) has norm \(L_0\), row and column squared sums \(\le s_0^2\), and maximum entry \(\mu_0\), the two independent Bernoulli restrictions of densities \(p,p'\) satisfy
\[
 \|\|P H_0 P'\|\|_{L^k}\le
 C\left\{\sqrt{pp'}L_0+\sqrt{k(p+p')}s_0+k\mu_0\right\},
       \quad k\ge C\log N\text{ even}.
\]
Indeed the [positive selector estimate](../claims/Yin_C_F0374_v4.md#selectors) on column Gram matrices bounds the squared all-row selected-column norm in \(L^k\) by \(C(p'L_0^2+ks_0^2)\).
For the largest selected row squared length its scalar version gives \(C(p's_0^2+k\mu_0^2)\) after the \(N^{1/k}\) maximum factor.
Conditional positive selection of row Gram matrices then gives \(C(pp'L_0^2+k(p+p')s_0^2+k^2\mu_0^2)\) in squared norm, enough for the asserted moment.
Substitute the bounds for \(H^{ab}\) and \(p,p'\), then divide by \(\sqrt{ab}\) and use \(a,b\ge r\).
Jensen over the pair partition, Markov at a fixed factor above the moment and the \(O(l^2)\) union prove (21).
One may fix a single sufficiently large \(D\) to make all its polynomial failure probabilities dyadically summable.

After suppressing the marked shell incidences, the remaining cross-shell entries agree with those of \(H^{ab}\) on their retained sites.
Further input or output restrictions decrease the operator norms in (21).
Weight each retained six-coordinate pair of label \(a\) by \(a^{-1/2}\), writing \(W_s\) for this block diagonal weight.
Summing (21) over the shells and the nine brackets gives
\[
 \|W_s(G_E-\bigoplus_e G_e)W_s\|
 \le e_N=C_K l^2
       \left\{\frac1{n\theta r}+\sqrt{\frac l{nr}}+l\theta\right\}=o(1).
 \tag{22}
\]
Here \(G_E\) is the true two-channel feature restriction on all retained pairs.
The block diagonal row multiplier \(S^{-1}(J\otimes\Lambda)\) from the [exact normalized determinant](../claims/Yin_C_F0373_v13.md#all-amplitudes) has norm \(\le1\) and commutes with the scalar shell weight.
Consequently \(\widetilde F=W_s S^{-1}F W_s\) differs by at most \(e_N\) from \(\bigoplus_e D_e^\sharp(t_e)/a_e\).
On all regular labels that block's singular floor is \(1/2\), and its norm is \(O_K(1/r)\).
For the regular-only state, Schur--Woodbury recovers \(\|\mathcal K_{\rm reg}^{-1}\|\le C_K/r\).
Its ordinary normalized log tends to \(u(i)\) in probability and almost surely along the dyadics, since the base ordinary log does, all determinant comparison dimensions are \(O_K(n)\), and row scalings cost \(O_K(n\log N)\) on the polynomial full-norm guard.

On putting all retained residual pairs back, their number \(h\) is at most \(C_K l^{20}\) outside vanishing and dyadically summable failure.
Indeed (20) for label \(r\) on the \(O_K(n)\) unfiltered eligible matching gives expectation \(\le C_Knr\) and an independent-indicator exponential tail at a sufficiently large multiple of \(l^{20}\), conditional on base and graph before shell geometry deletions.
Eliminate the regular block of \(\widetilde F\) with inverse norm \(\le4\) and multiply the residual Schur block by \(r\).
The resulting \(6h\)-dimensional matrix differs from the direct sum of the residual \(D_e^\sharp(t_e)\) in norm by \(O(r e_N+r e_N^2)\), since the two cross rectangles have norms \(\le e_N\).
Use a separate left and right singular basis at each residual pair.
The five uniformly large directions per pair still have a direct-sum invertible perturbation with bounded inverse.
Their further Schur elimination leaves an exact \(h\)-dimensional matrix \(L_N\) with
\[
 \|L_N-\operatorname{diag}(s_{\min}(D_e^\sharp(t_e)):e\ {\rm residual})\|
           =O(r e_N),\qquad \|L_N\|\le C r .
 \tag{23}
\]
All eliminated determinants have absolute normalized logs \(o(1)\), including \(\det S\), the regular pair weights and the five-direction Schur factors.
In detail \(F=S W_s^{-1}\widetilde F W_s^{-1}\); the two weights supply \(\prod_e a_e^6\), whose factor \(r^{6h}\) exactly cancels the later residual multiplication by \(r\).
The other weight logs are at most \(O(n|\log r|)\).
The raw norm guard bounds \(\log\det S\) by \(O_K(n\log N)\).
Hence the ordinary normalized log on the clean retained state equals \(u(i)+N^{-1}\log|\det L_N|+o(1)\) in the two claimed modes.
When \(h=0\) its determinant is one.
All integer states have nonzero ordinary determinants at \(i\), including this clean one and its regular-only reference.
This gives no individual singular floor for the last \(h\) coordinates.

We finally restore all other original entries and account for their possibly biased labels.
For the shell-incidence marks reveal the shell labels but keep their actual integers hidden until restoration.
Conditional on these labels, all other exposed raw values, the base and graph, an edge in shell \(a\) has the true original signed tail law conditioned on its own shell.
If \(p_{e,a}>0\), a determinant drop below \(N^{-24}\) on that step costs at most \(\min(1,C_K/(n p_{e,a}))\), by the degree-six exact determinant and the [shifted relative disks](../claims/Yin_C_F0373_v13.md#zero-and-restore) about the alternative integer.
A label of probability zero is never observed.
The criterion for deferral involves only labels and geometry, so it remains valid after all other retained and earlier restored values are exposed.
On averaging the chance of such a failure at a marked \(e\), union over the separately labeled partner \(f\ne e\) that marked it.
Conditional on the full base and graph this costs at most
\[
     \frac{C_K}{n}\sum_{a,b}\sum_{e\ne f}
         \mathbf1_{\{\text{some bracket from }e,f
                      \text{ exceeds }\theta\sqrt{ab}\}}\ p_{f,b}.
\]
Here the probability \(p_{e,a}\) of the first label has canceled its conditioning denominator, by independence of the two tail draws.
The indicator is a union over only finitely many directed physical endpoint entries of bounded full brackets.
For each fixed \(a,b\) its sum over the actual pairs has expectation \(O_K(1/(\theta^2ab))\) on the base and size guards.
Indeed the endpoint set of the unfiltered isolated matching of size at most \(C_Kn\) is uniform independently of the base; its expected squared off-diagonal Hilbert--Schmidt mass for a bounded full bracket is \(O_K(1)\).
This estimate is taken prior to imposing the shell labels or the subsequent operator guards.
Since \(p_{f,b}\le C_K b\), the total shell restoration failure is bounded by
\[
       \frac{C_K}{n\theta^2}\sum_{a,b} a^{-1}
           \le\frac{C_K l}{n\theta^2 r}=O_K(l^{-9}).
 \tag{24}
\]
The expectation of the number of such shell marks itself is \(O_K(l^2/\theta^2)\), using \(p_{e,a}p_{f,b}\le C_K ab\); the deterministic \(O(n)\) flag guard already suffices to bound the total allowed log loss.
The earlier collision and fixed-coefficient discards do not need shell labels at all; conditionally restoring them last with their full true signed tail laws costs \(O_K(n^{-1}+N^{-d_0})\), using the initial expected counts.
No assertion here conditions a tail draw on a future successful determinant path or on the full true norm.
All these failures vanish in probability and have finite dyadic sum.
Away from them, the normalized ordinary downward loss from all deferred pairs is at most \(24\,O_K(n)\log N/N=o(1)\).

This gives a sufficient original lower comparison with at most \(O_K(\log^{20}N)\) remaining scalar singular channels, each corresponding to a distinct physical pair with its genuine raw conditional law.
The exact clean-state logarithm involves \(L_N\) in (23), and the late restoration to the original law gives only a one-sided ordinary comparison.
Bounding the negative log of this last exact matrix on the \(N\) scale is still required; an additive \(o(r)\) operator error does not decide that microscopic quantity.
