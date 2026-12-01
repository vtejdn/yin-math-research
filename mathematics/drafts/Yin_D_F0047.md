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
## The frozen singular space and its complement

The [sparse original-sign construction](../claims/Yin_C_F0373_v2.md#thin-mask) uniformly moves the full matrix by \(O(N^{-1/8}\log N)\) on its good events.
Its [vector estimate](../claims/Yin_C_F0373_v2.md#many-output-directions) supplies exponentially small conditional ball probabilities after deletion of at most \(N/100\) output dimensions.
The [quantitative negative-edge count and restriction estimate](../claims/Yin_C_F0373_v2.md#edge-count) allow adaptive selection of \(v\) within the entire frozen near-kernel.
The effective operator requires the projection onto the small left singular space; it discards at least \(N-\operatorname{rank}Q\) outputs.
To determine how a change of one physical sign affects this operator, the calculation below tracks both complementary-space lifts through that same change.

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

<a id="relative-edges"></a>
## Many actual sign flips for an adaptive reduced vector

The relative comparison in (15) can be verified simultaneously on many marked edges.
There are constants \(c_1,c_2>0\) such that, except on events of probability \(o(1)\) in \(X,Z\), the marks and the unmarked middle signs, the following holds for every completion \(y\).
Use the common cutoff \(1/2\), low-channel matrix \(U_l\), and effective pencil \(F(y)\) above.
If \(\|x\|=1\) and \(\|F(y)x\|\le1/8\), then at least \(c_1N\log N\) marked strict upper edges satisfy
\[
        |x^{\mathsf T}(F(y^e)-F(y))x|\ \ge\ N^{-9/4}.
        \tag{16}
\]
The vector here can depend on the *whole* sign configuration.
The same vector is tested at the two neighboring completions.
We first sharpen the coefficient estimate on the light rows to make the quadratic-error bound relative to the response at these edges.

The [weighted-net proof for row erasures](../claims/Yin_C_F0373_v1.md#erasures) gives the following stronger tolerances.
There exist fixed \(\delta_0,\gamma>0\) so that, with probability tending to one, simultaneously for each \(I\) of size at most \(\gamma N\) and \(O=I^c\), the following configurations do not occur:
\[
\begin{split}
 &\|w\|=1,\quad \|P_Ow\|,\|P_OZw\|\le\delta_0,\\
 &\|w\|=1,\quad |\lambda|,|\mu|\le 2N^6,\quad
 (1+|\mu|)\|P_O(X-\lambda)w\|\le\delta_0,\quad
                 \|P_O(Z-\mu)w\|\le\delta_0 .
\end{split}
\tag{17}
\]
Indeed retain the constants \(K,a,\eta,\kappa,\gamma,d\) in the order of the fixed proof, and then choose \(\delta_0>0\) sufficiently small.
For the first exclusion \(w\) lies within \(\delta_0\) of the sparse coordinate ball, so passage to its fixed mesh costs at most \(K(\delta_0+\eta)+\delta_0<a\).
For the second, round \(\lambda,\mu\) at mesh \(N^{-15}\), which changes either residual after its indicated weight by \(o(1)\).
With the same spectral slice and inverse on its complement, \(\operatorname{dist}(w,V)\le 2d^{-1}\delta_0/(1+|\mu|)\).
The diagonal weight \(T\) from that proof has norm at most \(\max(1,|\mu|)\).
Choosing \(2d^{-1}\delta_0<\eta/2\) therefore gives the same fixed mesh for \(Tw\) as in the original argument.
The original output translation gains at most \(\delta_0\) in the rectangle test; choosing it smaller if necessary preserves the fixed bound \(a\).
The same entropy, ordering of the \(X,Z\) exposures and conditional rectangle probabilities prove (17).

Let \(I_*\) contain both ends of all strict edges with \(|X_{ab}|>1\).
It has size at most \(\gamma N/8\) with probability tending to one because its expected size is \(O(\sqrt N)\).
On the [truncated norm guard](../claims/Yin_C_F0373_v2.md#thin-mask) take \(L=K_1\log N\) sufficiently large that
\[
       \|P_{I_*^c}X\|\le L,\qquad
       \|Xe_j\|\le L\quad (j\notin I_*),\qquad \|Z\|\le K .
\]
The first two inequalities follow by equality to the corresponding rows and columns of the truncated matrix.
Fix any unit \(w\), and write \(f_j=(w_j,(Xw)_j,(Zw)_j)\).
Outside \(I_*\), the sum of \(\|f_j\|^2\) is at most \(1+L^2+K^2\).
Thus we can further delete at most \(\gamma N/8\) sites so that each surviving \(\|f_j\|\le C_\gamma L/\sqrt N\).
Use \(I\) consisting of these deletions, \(I_*\), and any additional sites up to the total \(\gamma N\).
Write \(a=P_Ow,\ b=P_OXw,\ c'=P_OZw\) and \(\delta=\|ab^{\mathsf T}+ba^{\mathsf T}+c'(c')^{\mathsf T}\|\).
We claim \(\delta\ge c_2 L^{-4}\).
If \(\|a\|\le\delta_0^2/(8L)\), then \(\|c'\|^2\le\delta+2\|a\|L\); for sufficiently small \(c_2\) the contrary bound on \(\delta\) would violate the first exclusion in (17).
Otherwise set \(\mu=a^*c'/\|a\|^2,\lambda=a^*b/\|a\|^2\).
They have magnitudes at most \(C L\) and \(C L^2\), respectively.
The projections from the [rank-three calculation](../claims/Yin_C_F0373_v1.md#matching) give
\[
 \|c'-\mu a\|\le\sqrt\delta,\qquad
 (1+|\mu|)\|b-\lambda a\|\le CL^2(\delta+K\sqrt\delta).
\]
Again \(\delta<c_2L^{-4}\) violates (17) after decreasing \(c_2\).

Every eligible surviving block therefore has an entry of modulus at least \(b_N=c_2/(N L^4)\).
The [matching and rank-three count](../claims/Yin_C_F0373_v1.md#matching) applies with diagonal threshold \(b_N\), strict-edge threshold \(b_N/4\) and cross-edge threshold \(b_N/16\).
Four diagonal entries with off-diagonal entries smaller than one fourth the diagonal bound would be strictly diagonally dominant, and the same comparison applies to four different matched pairs.
There remain a positive proportion of the sites as deletion budget, so this gives at least \(cN^2\) strict upper edges with
\[
 |G_{ab}(w)|\ge b_N/16,\qquad
 \|f_a\|,\|f_b\|\le C_\gamma L/\sqrt N,\qquad a,b\notin I_* .
 \tag{18}
\]
On a fixed \(N^{-10}\)-mesh of the unit sphere apply the binomial lower tail to the number of such edges among the marks, taking \(A_0\) large enough for the union bound of cost \((1+2N^{10})^{2N}\).
If two unit vectors differ by \(N^{-10}\), their \(G\)-matrices differ in norm by \(O(N^{-8})\) on the polynomial guard, and their feature vectors at light sites differ by \(O(LN^{-10})\).
Therefore every unit \(w\), simultaneously, has at least \(cN\log N\) marked edges as in (18), with the first lower bound halved and the second upper bound doubled.
The good event sees none of the marked middle signs.

Return to a given completion \(y\) and a given reduced \(x\) in (16).
The [sparse perturbation bound](../claims/Yin_C_F0373_v2.md#thin-mask) holds uniformly over every completion.
The unmarked \(Y_0\), conditionally on the marks, also has bounded norm with probability \(1-e^{-cN}\) by the same real-sphere sign-net argument as for \(Z\), now with some coefficients set to zero.
Hence \(\sup_y\|Y(y)\|\le K'\), using the maximum marked degree for the omitted part.
The high inverse for the two neighboring completions in (13) has norm at most three.
Set \(v=W(y)x\).
Its low coordinates equal \(x\), hence \(\|v\|\ge1\), and \(\|M(y)v\|=\|F(y)x\|\), by applying the unitary \(U^{\mathsf T}\).
It follows that \(\|Sv\|\ge(7/8)/(\|S\|\|B(y)\|)\).
With \(\delta'=1/48\), on the established heavy-tail norm guard we thus have \(\|Sv\|\ge cN^{-1/4-3\delta'/2}\) since \(\|B(y)\|\le K'(2\|X\|+K^2)\).
Take \(w=Sv/\|Sv\|\), however it was selected, and use the simultaneous marked version of (18).
On each selected edge \(\xi=U_e^{\mathsf T}v\) obeys \(\|\xi\|^2=\|Sv\|^2(\|f_a\|^2+\|f_b\|^2)\), and \(\xi^{\mathsf T}K_e\xi=2\|Sv\|^2 G_{ab}(w)\).
Consequently \(|\xi^{\mathsf T}K_e\xi|\ge c L^{-6}\|\xi\|^2\) and also \(|\xi^{\mathsf T}K_e\xi|\ge c\|Sv\|^2/(N L^4)\).
The bound \(6N^{-1/2}\|U_e\|^2\le C N^{-1/3+\delta'}L^2\) is \(o(L^{-6})\) for all these edges.
Equation (15) holds with the current completion as reference, whichever sign it carries, by interchanging \(+\) and \(-\) if necessary.
The resulting scalar flip difference is at least \(cN^{-3/2}L^{-4}\|Sv\|^2\ge c N^{-2-3\delta'}L^{-4}\).
This exceeds \(N^{-9/4}\) for all sufficiently large \(N\) and proves (16).

<a id="rotating-kernel"></a>
## A moving-kernel obstruction to a scalar inference

A deterministic real symmetric Schur example shows why testing the same vector at both endpoints of a flip does not suffice to bound the new smallest singular value, even with no higher powers of an individual sign in the effective matrix.
Take \(k\) independent sign coordinates \(y_j\), write \(t=k^{-1}\sum_j y_j\), and first regard the \(y_j\) as real variables.
Define
\[
 F(y)=\begin{pmatrix}1&t\\t&t^2+k^{-2}\sum_j(1-y_j^2)\end{pmatrix}.
\]
It is the Schur complement with low block \(\left(\begin{smallmatrix}1&t\\ t&1/k\end{smallmatrix}\right)\), high block \(\operatorname{diag}(-1,1,\ldots,1)\) of size \(k+1\), and coupling whose first column vanishes and whose second column equals \((t,y_1/k,\ldots,y_k/k)^{\mathsf T}\).
The full matrix is affine in the variables and the high inverse has norm one.
The effective matrix is affine in each individual \(y_j\), since the individual squares in \(t^2\) cancel.
At each sign vertex it has rank one with unit kernel vector \(x=(-t,1)^{\mathsf T}/\sqrt{1+t^2}\).
Every one-coordinate flip has
\[
     x^{\mathsf T}(F(y^e)-F(y))x=4/[k^2(1+t^2)]\ge2/k^2 .
\]
Nevertheless the neighbor also has an exact null vector obtained by replacing \(t\) by its new value.
Adding a fixed tiny positive scalar to both low diagonal coordinates preserves the flip comparison and makes every effective least eigenvalue that scalar.
This example imposes neither the original Wigner pencil nor its sign constraints on the high-dimensional coefficient representation.
It isolates the remaining problem: a bound for one lifted vector under many genuine two-point sign changes does not yet bound the probability that a different vector gives a small determinant at the new sign vertex.

<a id="isolated-marginal"></a>
## Marginal probability of an isolated small singular value

The local relative estimates and a block resampling argument do control an actual small singular value when the next one is separated.
Write \(s_1(M)\le s_2(M)\) for the two smallest singular values of the full complex symmetric \(M=C-iJ\).
In the original three-color model,
\[
        \Pr\{s_1(M)\le N^{-3},\ s_2(M)\ge N^{-1/4}\}=o(1).
        \tag{19}
\]
The estimates are for every sufficiently large dimension and use only the one-size law.
They do not bound \(\Pr\{s_1(M)\le N^{-3}\}\) when two or more singular values lie below the separation scale.

Use the background-and-mask guards for (18), take \(\delta'=1/48\), and also require \(|I_*|\le N^{2/3}\), which fails with probability \(O(N^{-1/6})\) by its expected size.
Condition on those background data and every unmarked middle sign, including the guard on \(\|Y_0\|\).
The marked signs remain independent fair signs.
Fix any marked completion \(y\) satisfying the event in (19), and choose its own Takagi basis with unit first vector \(v\), in which the full matrix is the diagonal sum \(s\oplus D\), \(s=s_1(M)\le N^{-3}\), \(s_{\min}(D)\ge g=N^{-1/4}\).
The vector \(v\) and the complementary basis \(U_h\) may depend on \(y\).
As above \(\|Sv\|\ge cN^{-1/4-3\delta'/2}\); set \(w=Sv/\|Sv\|\).
Draw a uniform subset \(\mathcal J\) of \(\ell=\lfloor N^{1/200}\rfloor\) distinct marked edges, independently of \(y\), to be refreshed by independent fair signs.
In particular, given \(y\), this draw does not depend on the adaptive choice of \(v\).

Let \(\epsilon_0=1/100\).
Except on \(O(\ell(N^{-1/3}+N^{-2\epsilon_0})+1/\ell)\) conditional probability in this draw, all selected endpoints are light and satisfy \(\|f_a\|\le L N^{\epsilon_0}/\sqrt N\), and at least \(c'\ell\) selected edges satisfy the stronger bounds (18).
Indeed, on the light sites \(\sum\|f_a\|^2\le C L^2\), so there are at most \(CN^{1-2\epsilon_0}\) light sites violating the looser norm bound.
The maximum marked degree \(O(\log N)\) and marked count comparable to \(N\log N\) imply the claimed exceptional endpoint probability uniformly for this \(w\).
By (18) a fixed positive fraction of the marked edges are strong, so the hypergeometric variance bound and Chebyshev give the stated \(O(1/\ell)\) failure for the strong count.

Fix such a draw.
For any refreshed signs, write
\[
        H=M(y')-M(y)=\sum_{e\in\mathcal J}a_e U_eK_e U_e^{\mathsf T},
        \qquad a_e=(y'_e-y_e)/\sqrt N .
\]
The common light-endpoint bound gives
\(\sum_e\|U_e\|^2\le C\ell N^{1/6+\delta'}L^2\) and
\(\|H\|\le C\ell N^{-1/3+\delta'}L^2=o(g)\).
Thus in the chosen adaptive basis the complementary block \(D'=D+U_h^{\mathsf T}H U_h\) has inverse norm at most \(2/g\), uniformly over all refreshed signs.
Its scalar Schur complement is
\[
 s+\sum_{e\in\mathcal J}a_e\,\xi_e^{\mathsf T}K_e\xi_e
       -(U_h^{\mathsf T}Hv)^{\mathsf T}(D')^{-1}U_h^{\mathsf T}Hv ,
       \qquad \xi_e=U_e^{\mathsf T}v .
 \tag{20}
\]
For the remainder put \(b_*=\|Sv\|^2 N^{-3/2}L^{-4}\).
The selected endpoint bounds give \(\sum_e\|\xi_e\|^2\le C\ell\|Sv\|^2 L^2 N^{-1+2\epsilon_0}\).
Using the block matrix with columns all the \(U_e\), its squared norm is at most \(\sum_e\|U_e\|^2\), and \(\max_e|a_e|\le2/\sqrt N\).
The remainder in (20) is therefore at most
\[
 \frac{8}{Ng}
        \Big(\sum_e\|U_e\|^2\Big)\Big(\sum_e\|\xi_e\|^2\Big)
 \le C b_*\,\ell^2 N^{-1/3+\delta'+1/4+2\epsilon_0} L^8=o(b_*).
 \tag{21}
\]
Here \(2/200+1/48+2/100<1/12\).
The complementary block change and off-diagonal coupling are both \(o(g)\).
The triangular elimination of this coupling has both factor inverse norms bounded by two, since \(\|(D')^{-1}U_h^{\mathsf T}Hv\|=o(1)\).
Consequently \(s_1(M(y'))\le N^{-3}\) implies that the scalar Schur complement has modulus at most \(4N^{-3}\), since \(g/2\gg N^{-3}\).
The lower bound on \(\|Sv\|\) gives \(N^{-3}=o(b_*)\).

All strong selected edges have \(|\xi_e^{\mathsf T}K_e\xi_e|/\sqrt N\ge c b_*\).
The linear part of (20) is an affine function of the \(\ell\) independent newly drawn signs with these coefficients fixed at the original \(y\).
If the new configuration has small \(s_1\), this linear form must have modulus \(o(b_*)\), by (21) uniformly in the new signs.
Take real or imaginary parts, keeping at least half the strong coefficients in the same component of magnitude at least \(cb_*/\sqrt2\).
After conditioning on the other signs and reflecting coefficient signs as needed, the interval preimage is an antichain, of conditional probability \(O(\ell^{-1/2})\).
Uniformly for every original \(y\) in (19), averaging the good and exceptional choices of \(\mathcal J\) thus gives conditional probability \(O(N^{-1/400})\) that the refreshed configuration has \(s_1\le N^{-3}\).

Write \(A\) for the event in (19) and \(p=\Pr(A\mid\text{frozen information})\).
Given \(\mathcal J\) and all original signs outside it, the old and refreshed configurations are independent samples from the same conditional law.
Their joint probability of \(A\), conditional only on the frozen information, is at least \(p^2\) by Jensen.
The bound starting from any old \(y\in A\) makes that joint probability at most \(p\,O(N^{-1/400})\).
Thus \(p=O(N^{-1/400})\) on the good frozen information.
Its exceptional probability is \(o(1)\), proving (19).
The proof uses the actual complementary inverse after refreshing several signs together; a fixed-direction test alone would not give this marginal.
