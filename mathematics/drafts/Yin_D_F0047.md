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
## Spectral separation of the retained matching pairs

For each fixed nonreal point the [off-diagonal count and deep clipping estimate](../claims/Yin_C_F0373_v10.md#offsite-count) hold for the original untruncated matrix.
At \(i\) the [matching comparison](../claims/Yin_C_F0373_v10.md#matching-restoration) also permits removal of all colliding and very large tail edges for an ordinary lower bound.
We refine the latter comparison by selecting additional edges using only the bounded background and the flag locations.
The resulting entire coupling between different local pairs has polynomially small operator norm.
This permits elimination of every pair whose individual matrix has a spectral gap at the chosen polynomial singular scale.

Fix \(z=i\), use the small \(K=K_i\) of the physical comparison, and put \(T=K\sqrt N,\ L=\log^2(N+3),\ T'=L\sqrt N\).
Take the independent base integer \(M^0\) on each edge conditional on \(|M|\le T\), the independent Bernoulli flags, and the independent flagged tail integers as in the [original sampling construction](../claims/Yin_C_F0373_v10.md#offsite-count).
When suppressing a flagged edge in this argument retain its independent base integer rather than putting it at zero.
All resulting reference matrices therefore still have integer first-color numerators.
The bounded base \(P_0=(2+X_0)(X_0Y+YX_0+ZYZ)\) and its inverse at \(i\) satisfy the uniform guards before any flags are chosen.
Its ordinary logarithm tends to \(u(i)\) in probability and almost surely along the dyadics under every coupling.
Indeed on this representation the first color differs from the original zero-at-flag truncation only on \(J=O(\sqrt N)\) edges outside dyadically summable failures.
The difference of the physical polynomials has rank at most \(6J\).
Both physical operators at \(i\) and their inverses are uniformly bounded on the respective base and [zero-at-flag guards](../claims/Yin_C_F0373_v9.md#physical-tail-space).
Integrating the rank inequality against a log clipped on this common compact interval shows their normalized ordinary logarithms differ by \(O(J/N)\), and the zero-at-flag log already tends to \(u(i)\).

First suppress all edges touching another flag.
The remaining flagged edges form a matching.
Its endpoint set \(S\), conditional on its cardinality \(s\), is uniform among the \(s\)-element sets by invariance of the independent flag graph under every permutation of the vertices.
It is independent of the entire bounded base including both other colors.
There are \(s\le C_K\sqrt N\) sites except with exponentially small probability on the \(\sqrt N\) scale by the binomial bound for the full edge count.
On a good base use the finite list of full matrices \(B\) whose brackets appear in the [three-row compression](../claims/Yin_C_F0373_v10.md#offsite-count).
Their operator norms are at most \(C_K\).
For this experiment one may declare every edge unused if the base guard or the count guard fails and charge that entire event separately.

Let \(\theta=N^{-1/8}\).
Mark a matching edge for suppression if one of its endpoints is incident, within \(S\), to an off-diagonal entry of modulus greater than \(\theta\) of any \(B\) in the list.
For fixed \(B\) and \(s\le C_K\sqrt N\), a specified ordered pair of distinct sites is in \(S\) with probability \((s)_2/(N)_2\le C_K/N\), where \((n)_j\) denotes the falling factorial.
Thus the expected number of these additional edges on the guards is \(O_K(\theta^{-2})=O_K(N^{1/4})\): each large entry in the sample marks at most two edges and \(\sum_{ij}|B_{ij}|^2\le C_KN\).
Call the remaining matching endpoints \(S'\).
The selection of these suppressed edges is independent of every tail draw conditional on the full base and flag graph.

Here a fourth moment gives the needed uniform operator bound.
For each fixed \(B\) let \(H\) have just its off-diagonal entries of modulus at most \(\theta\), with all other entries zero.
Every row and column has squared Euclidean norm at most a constant.
The discarded large-entry matrix has absolute row and column sums at most \(C_K/\theta\), so the Schur test gives \(\|H\|\le C_K/\theta\).
For \(H_S\) its principal compression to the uniform \(S\), expand \(\operatorname{Tr}(H_S H_S^*)^2\) in cycles
\[
  H_{ij}\overline H_{kj}H_{kl}\overline H_{il}.
\]
Adjacent vertex equalities vanish.
For cycles on two sites the total over all labels is \(\sum_{i\ne j}|H_{ij}|^4\le C_KN\theta^2\).
On three sites either \(i=k\) or \(j=l\).
In either case all summands are nonnegative and their sum is at most \(C_KN\) by the squared row and column bounds.
The sum over four distinct sites is real and at most the unrestricted trace, since the omitted two- and three-site terms are nonnegative.
The unrestricted trace is at most \(\|H\|^2\|H\|_{\rm HS}^2\le C_KN\theta^{-2}\).
The sampling factor for \(d\) distinct sites is \((s)_d/(N)_d\le C_K N^{-d/2}\).
Consequently
\[
 \mathbb E[\|H_S\|^4\mid s,\mathrm{base}]
 \le C_K\{\theta^2+N^{-1/2}+N^{-1}\theta^{-2}\}
 \le C_K N^{-1/4}.
\]
With failure \(O_K(N^{-1/8})\) the finite list obeys \(\|H_S\|\le N^{-1/32}\) simultaneously, by Markov.
On \(S'\) the full off-diagonal part of each compressed \(B\) agrees with the further principal compression of \(H_S\), so its norm has this same bound.
No independence of \(S'\) from \(B\) is used.

Keep an edge in this remaining matching at its actual tail value if \(|M|\le T'\), otherwise at its base value.
Denote by \(P_{\rm keep}\) the resulting physical operator.
The stepwise ordinary restoration from \(P_{\rm keep}\) to \(P\) first puts back all suppressed geometry-selected or collided edges with \(T<|M|\le T'\), then all edges with \(|M|>T'\).
Both steps condition on the complete base and the flag graph, and additionally on the interval labels and the already used true entries.
The remaining coordinates in either interval are independent and have the indicated conditional signed integer law.
For the determinant polynomial in the raw entry, the comparison denominator is its value at \(M^0\), which is nonzero at \(i\) in every partial integer configuration.
A drop by \(N^{-48}\) requires membership in some disk \(|m-w|\le N^{-4}|w-M^0|\), for at most twelve roots.
Because \(|M^0|\le T<|m|\), this event is contained in \(|m-w|\le4N^{-4}|w|\) for large \(N\), by the triangle inequality.
The [two interval concentration bounds](../claims/Yin_C_F0373_v10.md#matching-restoration) apply.
Their union over the moderate restoration costs \(O_K((1+N^{1/4})(N^{-4}+T^{-1}))\), and over the upper restoration costs \(O_K(N^2(T')^{-3}(N^{-4}+(T')^{-1}))\).
The number of restored entries times \(48\log N/N\) tends to zero in probability and almost surely on dyadics by the same expectations and Markov.
The upper failure \(O(L^{-4})\) and the other polynomial failures are dyadically summable.
Thus \((N^{-1}\log|\det(P_{\rm keep}-i)|-U_N(i))_+\) tends to zero in both senses.
The selective removal does not apply after conditioning on whether an actual tail value produces a small local singular value.

Use \(S'\) for the exact reduced determinant \(F\) of \(P_{\rm keep}-i\) relative to \(P_0-i\), and write \(D\) for the corresponding matrix in which each compressed base operator is replaced by its diagonal.
It is the direct sum of \(6\)-dimensional matrices \(D_e\) over the remaining matching edges.
An upper draw beyond \(T'\) gives increment zero and \(D_e=I_6\).
The norm of the matching increment is at most \(C_K L\).
Telescoping the three row blocks in operator norm on the preceding guard now gives
\[
             \|F-D\|\le C_K(1+L)^2N^{-1/32}\le\delta=N^{-1/40}
\]
for sufficiently large \(N\).
Put \(r=N^{-1/80}\) and let \(\mathcal R=\{e:s_{\min}(D_e)\le r\}\), with \(\mathcal G\) its complement in this matching.
Conditional on the entire base and graph the matrices \(D_e\) depend on separate original signed tail draws.
The isolated-block determinant argument gives, uniformly,
\[
 \Pr(e\in\mathcal R\mid\mathrm{base,graph})
 \le C_K\{(r(1+L)^{10})^{1/12}+T^{-1}\}.
\]
Here the determinant degree is at most twelve and the other five singular values are each at most \(C_K(1+L)^2\).
Consequently \(|\mathcal R|\le N^{1/2-1/2000}\) outside vanishing and dyadically summable probabilities on the previous guards, since the conditional mean is \(O_K(N^{1/2-1/960}\log^{5/3}(N+3)+1)\).

In the direct sum indexed by \(\mathcal G,\mathcal R\), \(F_{\mathcal G\mathcal G}\) has singular floor \(r-\delta\ge r/2\), and the off-diagonal rectangles have norm at most \(\delta\).
The exact remaining matrix is
\[
   C_{\mathcal R}=F_{\mathcal R\mathcal R}
    -F_{\mathcal R\mathcal G}(F_{\mathcal G\mathcal G})^{-1}F_{\mathcal G\mathcal R},
 \qquad
 \|C_{\mathcal R}-D_{\mathcal R\mathcal R}\|\le\delta+2\delta^2/r .
\]
An empty block has determinant one and needs no inverse on a nonzero space.
The absolute log determinant of \(F_{\mathcal G\mathcal G}\) is \(O_K(\sqrt N\log N)\) from the singular floor, its \(O_K((1+L)^2)\) norm and its dimension.
Thus the remaining normalized downward loss for \(P_{\rm keep}\) is exactly \(-N^{-1}\log|\det C_{\mathcal R}|\) up to a term tending to zero in the two modes above.
Its positive log contribution is bounded by \(O_K(\sqrt N\log N)/N\).
This identifies a smaller Schur complement of explicit, independently tested local pairs on which controlling the negative logarithm suffices for the original lower bound.

There is a quantitative obstruction to recovering the full ordinary result just by counting these pairs.
Write \(p_e=\Pr(e\in\mathcal R\mid\mathrm{base,graph})\).
Conditioning on their identities also conditions each remaining raw draw on its own local failure set.
One can start with all those entries set to their base values and keep the nonresonant values unchanged.
The resulting local blocks at the replaced pairs become identities; the uniform off-diagonal operator estimate and all other local floors persist for this entire matrix.
Its normalized log therefore tends to \(u(i)\) by the base comparison, even if the remaining pairs have been assigned arbitrarily within their nonresonant sets.
Restoring the actual resonant entries one by one after revealing their indicators costs at most \(\min(1,C_K(N^{-4}+T^{-1})/p_e)\) per retained resonant pair with \(p_e>0\), by the integer polynomial test at \(M^0\).
The possible cumulative correction outside these failed steps is \(O(\sqrt N\log N/N)\).
After averaging over the independent indicators, the resulting conditional union cost is bounded by
\[
        C_K\sum_{e\ {\rm retained}}\min\{p_e,T^{-1}\}.
\]
Thus vanishing expectation of this explicit restricted sum on the base, graph and compression guards is sufficient for vanishing marginal lower-deficit probability, also along any deterministic subsequence for the corresponding limsup question.
The cardinality bound from the larger radius \(r\) alone still allows order one for that sum.
Neither the Schur estimate nor a conditional tail law concentrated on a local failure set proves a microscopic bound on the remaining determinant.


<a id="single-spike-cubic"></a>
## A real zero of the limiting one-pair determinant

The uniform background at \(i\) already obstructs excluding all possible real tail increments by a fixed lower bound.
This can be seen with an exact linearization of a single restored edge, which also halves the one-edge degree bound.
For real symmetric finite inputs write \(A=2+X_0,\ B=X_0Y+YX_0+ZYZ,\ R=(AB-i)^{-1},\ R'=(BA-i)^{-1}\) on the base guard.
The two-channel matrix and its inverse are
\[
  K=\begin{pmatrix}B&I\\ iI&A\end{pmatrix},\qquad
  K^{-1}=\begin{pmatrix}RA&-R\\-iR'&BR\end{pmatrix}.
\]
Indeed \(BR A=I+iR'\), and the other blocks follow from the inverse equations.
The polynomial identity \(\det K=\det(AB-i)\) follows first at invertible \(B\) by a Schur complement and then by continuity.
For a real unit \(v\), an increment \(X_0\mapsto X_0+t vv^{\mathsf T}\) changes \(K\) by \(t U J U^{\mathsf T}\), where
\[
 U=((v,0),(Yv,0),(0,v)),\qquad J=\begin{pmatrix}0&1&0\\1&0&0\\0&0&1\end{pmatrix}.
\]
The ratio of determinants is exactly \(\det(I_3+tJ U^{\mathsf T}K^{-1}U)\).
For a reflected physical edge use both coordinate columns at its endpoints in place of \(v\) and replace \(J\) by \(J\otimes W\), \(W=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)\), using feature-first ordering.
The exact ratio has degree at most six in its one normalized increment, also when the other original integer coordinates have arbitrary values and the starting determinant is nonzero.
No independent draw replaces the occurrence of \(Y\) in these columns.

For a uniform pair of distinct endpoints independent of the bounded conditional-small base, each of the \(2\)-square coordinate blocks in \(U^{\mathsf T}K^{-1}U\) tends in probability to the corresponding free trace times \(I_2\).
Here and below the window for this convergence is fixed.
We give details because \(K^{-1}\) is non-Hermitian and the upper tail cutoff grows in raw units.
On the base guards the physical inverse can be approximated in operator norm to any fixed precision by a fixed noncommutative polynomial: approximate \(x^{-1}\) uniformly on the compact positive interval containing the spectrum of \((AB-i)^*(AB-i)\) and right multiply by \((AB-i)^*\).
The same construction works for the free triple, whose inverse is bounded by the cyclic identity at \(A=2+s_x\ge0\), and for the transposed inverse.
All exterior factors are uniformly bounded on the guards.
Given a fixed word, compare \(X_0\) to \(X^{(h)}\) formed by keeping the entries of the coupled original \(X\) with raw magnitude at most a fixed \(h\) and zeroing the others.
For \(h<T\), the expected normalized squared Hilbert--Schmidt difference is at most \(C\{\mathbb E[|M|^2\mathbf1_{\{|M|>h\}}]+\Pr(|M|>T)\}\).
At a flag only the independent conditional-small base contributes; at unflagged coordinates the original and base coincide.
The norm of \(X^{(h)}\) is at most three with probability tending to one for each fixed \(h\), by the [symmetric bounded-core walk estimate](../claims/Yin_C_F0373_v5.md#core-norm) with variance at most that of the original.
Thus telescoping the word controls its mean squared error at a uniformly sampled diagonal site on joint norm guards by a constant times the displayed bound.

For bounded fixed raw laws the diagonal entry of each word at a specified site tends in probability to its free trace with the corresponding first-color variance.
In the usual anchored walk expansion the graph of any contributing walk is connected; nonzero terms require each independent colored edge to occur at least twice.
For length \(k\) only trees with \(k/2\) distinct edges used twice can contribute in the limit, because one label is fixed and the denominator is \(N^{k/2}\).
Their returning traversal pairs are the color-respecting noncrossing pairs, with the appropriate entry variances.
Loops and different colors on the same pair cannot enter a leading tree term.
For the variance two walks with independent edge sets have zero covariance, even if they share the fixed vertex.
A shared edge in a tree of leading size would have to be traversed twice by each of the two closed walks using it, contradicting total multiplicity two on that edge.
The finite remaining walk patterns vanish as powers of \(N\) for bounded raw variables.
Letting \(h\to\infty\) recovers variance one; the fixed free word traces then converge by the same pairing formula.
Finally the off-diagonal entry at the uniform distinct pair vanishes in probability since the squared Hilbert--Schmidt norm of each bounded block on the base guard is \(O(N)\).
This proves the asserted compressed convergence by fixing the polynomial approximation precision before passing to the dimension limit.
The endpoints of a uniform edge in the unsuppressed isolated matching have the same uniform distinct-pair distribution conditional on its positive edge count.
The expected \(O(N^{1/4})\) further geometric deletions remove a vanishing fraction of these edges in probability, since the total flag count divided by \(\sqrt N\) tends to a positive constant and the collision count has bounded expectation.

To compute the limit use the free trace \(\tau\) and, for this calculation, write \(X,Y,Z\) for the free standard semicirculars and again \(A=2+X,\ B=XY+YX+ZYZ\).
Let \(S=A^{1/2}\), \(C=SBS\), \(H=(I+C^2)^{-1}\), and put
\[
 a=\tau(SHS),\quad b=\tau(YSCHS),\quad c=\tau(YSHSY),\quad
 d=\tau(H),\quad e=\tau(YSHSB),\quad f=\tau(BSHSB).
\]
These scalars are real: the real moments of words pass to the continuous functional calculus on the bounded ranges here.
The common change \(Y\mapsto-Y\) preserves the joint law and makes \(B,C\) odd and \(H\) even.
The identities \(RA=S(C+i)HS\), \(R=iI-iS(C+i)HSB\), and \(\tau(R)=\tau((C-i)^{-1})\) give the limiting one-site block
\[
 G=\begin{pmatrix}ia&b&-id\\ b&ic&-e\\ d&-ie&f\end{pmatrix}.
\]
For its last row one may use \(R'=R^{\mathsf T}\) before passing to the limit, and reversal leaves the trace of real symmetric input words unchanged.
The limiting polynomial for the reflected pair is consequently \(p(t)p(-t)\) with \(p(t)=\det(I_3+tJG)\), by diagonalizing the real exchange matrix \(W\).
Convergence of its six-degree coefficients also yields uniform convergence in probability on each fixed compact set of \(t\).

Write \(v=1+bt\).
Direct expansion gives
\[
 p(t)=v^2+ac\,t^2+
 t\{ f v^2+2 e d\,t v+c d^2t^2+a(cf-e^2)t^2\}.
\]
In fact \(a,c,d>0\) and \(cf-e^2>0\).
The latter is the strict Gram determinant of \(H^{1/2}S Y,H^{1/2}S B\) in trace \(L^2\).
The positive \(H\) is boundedly invertible, \(S\) has zero kernel since the semicircle has no atom at \(-2\), and the reduced centered words \(XY,YX,ZYZ\) in \(B\) are nonzero and orthogonal to \(Y\).
Hence these two vectors are linearly independent.
The bracket in the display is strictly positive for every real \(t\), since the form with matrix \(\left(\begin{smallmatrix}f&e\\e&c\end{smallmatrix}\right)\) is positive definite on \((v,dt)\).
The cubic coefficient is
\[
     f b^2+2 e b d+c d^2+a(cf-e^2)>0 .
\]
Thus \(p(0)=1\), \(p(t)>0\) on \(t\ge0\), and \(p(t)\to-\infty\) as \(t\to-\infty\).
It has a negative real zero \(t_*\), giving real zeros of the reflected limit at both \(t_*\) and \(-t_*\).

In particular choose the initial cutoff still smaller if necessary so that \(K<\sigma|t_*|/4\).
For a uniform pair in the isolated matching the original base integer \(M^0\) is \(O_{\Pr}(1)\), before the negligible geometric deletion.
An allowed signed tail integer nearest \(M^0+\sigma\sqrt N\,t_*\) realizes an increment within \(1/(\sigma\sqrt N)\) of \(t_*\), with probability tending to one that its magnitude is within \((T,T']\).
The determinant ratio for this one physically restored edge at that available value tends to zero in probability by continuity of the limiting polynomial and the coefficient convergence.
This tests existence of an allowed tail value on a typical pair.
It gives no exponentially accurate approximation to a root and no lower bound for the probability of a macroscopic deficit after the independent actual tail draws.
A fixed root-free interval covering all normalized real spikes therefore cannot justify the needed microscopic estimate.
