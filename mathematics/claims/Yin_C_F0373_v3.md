---
author: Yin
---

# Marginal control of a fixed cluster of small singular values at a prescribed imaginary shift

<a id="statement"></a>
## The original shared Wigner product

Use the [specified heavy-tailed first color](Yin_C_F0373_v1.md#statement) for the [scalar determinant task](../tasks/Yin_T_F0014_v1.md#contract).
Thus \(X_N\) has zero diagonal and independent strict upper entries \(\pi M_{ab}/\sqrt{15N}\), where the independent symmetric integers have magnitude probabilities \(k^{-4}/\zeta(4)\).
The independent real symmetric matrices \(Y_N,Z_N\) have independent signs divided by \(\sqrt N\) on and above their diagonals.
Omit subscripts and put \(A=2+X\), \(B=XY+YX+ZYZ\), \(S=|A|^{1/2}\), \(Q=\mathbf1_{(-\infty,0)}(A)\), \(r=\operatorname{rank}Q\), \(J=I-2Q\), \(C=SBS\) and \(M=C-iJ\).
The [finite factorization](Yin_C_F0358_v3.md#argument) gives \(|\det(AB-i)|=|\det M|\).
For \(s_1(M)\le\cdots\le s_N(M)\) the singular values of this full matrix, the candidate conclusion is
\[
  \Pr\{s_1(M)\le N^{-3},\ s_{k+1}(M)\ge N^{-1/4}\}\longrightarrow0
       \qquad\text{for every fixed integer }k\ge1 .
\]
This holds through all dimensions \(N>k\) under the original one-size marginals, and allows every cross-size coupling.
The underlying estimate for \(k=1\) is \(O(N^{-1/400})\) conditionally on a high-probability background and a sparse set of original middle signs designated for exposure, with all remaining middle signs frozen.
For each fixed \(k\) the proof permits arbitrary dependence of the \(k\) small singular directions on the realized signs and arbitrary rotation inside that cluster.
It bounds the joint event, without asserting a uniform conditional bound given the separation event or covering an unbounded cluster.
In particular the ordinary prescribed-point determinant limsup remains open for this model.

<a id="argument"></a>

<a id="flips"></a>
## Physical coordinates and the sparse mark set

Use the [sparse construction](Yin_C_F0373_v2.md#thin-mask) with a sufficiently large fixed \(A_0\): mark each strict upper edge of \(Y\) independently with probability \(A_0\log N/N\) for large \(N\).
The marks are independent of all three colors; the frozen information consists of \(X,Z\), the marks and the unmarked middle signs, including the diagonal.
Write \(Y_0,B_0,C_0\) for the matrices with marked middle signs set to zero.
Superscript \({\mathsf T}\) denotes ordinary transpose, including for complex vectors and matrices.
For \(e=(a,b)\), \(a<b\), put \(E=(e_a,e_b)\), \(T=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)\), \(U_e=(SX E,SE,SZ E)\), and \(K_e=\left(\begin{smallmatrix}0&T&0\\T&0&0\\0&0&T\end{smallmatrix}\right)\).
The actual change of \(C\) per unit change in the *normalized* real entry \(Y_{ab}=Y_{ba}\) is \(U_eK_eU_e^{\mathsf T}\), by the three terms \(X ETE^{\mathsf T}+ETE^{\mathsf T}X+ZETE^{\mathsf T}Z\) in \(B\).
For a complex unit vector \(w\), write \(G(w)=(Xw)w^{\mathsf T}+w(Xw)^{\mathsf T}+(Zw)(Zw)^{\mathsf T}\).

<a id="mixed-flip"></a>
## A finite flip on the effective left and right spaces

A Schur identity expresses an actual middle sign flip as one mixed bilinear observation on two different vectors.
Use now the right singular subspace of \(M_0=C_0-iJ\) at singular values at most \(1/2\), with dimension at most \(r\).
In a Takagi basis for this complex symmetric matrix, write the unitary change of domain as \(U=(U_l,U_h)\) with \(U^{\mathsf T} M_0 U\) diagonal and nonnegative.
Its high block has least singular value greater than \(1/2\).
The uniform masked perturbation bound in the [sparse construction](Yin_C_F0373_v2.md#thin-mask) makes every high block of \(U^{\mathsf T}(C(y)-iJ)U\) invertible with inverse norm at most three for all large \(N\) on the good event.
Fix all marked signs but one, and call the two resulting pencils \(M_\pm=C(y^\pm)-iJ\).
Set \(K_\pm=U_h^{\mathsf T}M_\pm U_h\), \(T_\pm=U_h^{\mathsf T}M_\pm U_l\), \(W_\pm=U_l-U_h K_\pm^{-1}T_\pm\), and \(F_\pm=U_l^{\mathsf T}M_\pm U_l-T_\pm^{\mathsf T} K_\pm^{-1} T_\pm\).
Then \(U_h^{\mathsf T}M_\pm W_\pm=0\) and \(U_l^{\mathsf T}M_\pm W_\pm=F_\pm=F_\pm^{\mathsf T}\).
Expanding against \(W_+\) and \(W_-\) on opposite sides and using these two equalities gives
\[
        F_+-F_- = W_+^{\mathsf T}(M_+-M_-)W_- .
 \tag{1}
\]
With \(U_e=(SX E,SE,SZ E)\) and the symmetric real matrix \(K_e\) from the [reflected edge calculation](#flips), \(M_+-M_- =2N^{-1/2} U_e K_e U_e^{\mathsf T}\).
For a fixed reduced vector \(x\) of the appropriate dimension, let \(\xi_\pm=U_e^{\mathsf T}W_\pm x\).
Subtracting the two high-block equations at the minus lift gives
\[
 \xi_+-\xi_-=-2N^{-1/2} U_e^{\mathsf T}U_h K_+^{-1}
                       U_h^{\mathsf T}U_e K_e \xi_- .
 \tag{2}
\]
Consequently for any edge satisfying \(6N^{-1/2}\|U_e\|^2\le d\), the actual scalar increment obeys
\[
 \left|\frac{\sqrt N}{2}x^{\mathsf T}(F_+-F_-)x-\xi_-^{\mathsf T}K_e\xi_-\right|
   \le d\|\xi_-\|^2 .
 \tag{3}
\]
This follows from (1), (2) and \(\|K_e\|=1\).
Thus checking \(|\xi_-^{\mathsf T}K_e\xi_-|>2d\|\xi_-\|^2\) would give a genuine two-sign difference of at least \(2d\|\xi_-\|^2/\sqrt N\) on that edge.
This comparison controls higher powers in the reflected flip by a local feature norm.
On the guards \(\|X\|\le C_\delta N^{1/6+\delta}\), \(\|Z\|\le K\), and \(N^{-1}\operatorname{Tr}X^2\le 2\), there are \(N-o(N)\) indices \(j\) with \(\|Xe_j\|\le\log N\), by the sum of squared column norms.
For edges between any two such indices, \(\|U_e\|^2\le C(2+\|X\|)(1+K^2+\log^2 N)\).
The coefficient \(d\) in (3) may therefore be chosen \(O_\delta(N^{-1/3+\delta}\log^2 N)\) on these edges.
The [many-coefficient bound](Yin_C_F0373_v1.md#statement) is an absolute lower bound for a single vector, and does not give the relative inequality in (3) for enough flips of a single adaptive vector.
Even such an inequality for one reduced vector would still require an argument controlling the least value or normalized determinant of the complete reduced matrix.

<a id="relative-edges"></a>
## Many actual sign flips for an adaptive reduced vector

The relative comparison in (3) can be verified simultaneously on many marked edges.
There are constants \(c_1,c_2>0\) such that, except on events of probability \(o(1)\) in \(X,Z\), the marks and the unmarked middle signs, the following holds for every completion \(y\).
Use the common cutoff \(1/2\), low-channel matrix \(U_l\), and effective pencil \(F(y)\) above.
If \(\|x\|=1\) and \(\|F(y)x\|\le1/8\), then at least \(c_1N\log N\) marked strict upper edges satisfy
\[
        |x^{\mathsf T}(F(y^e)-F(y))x|\ \ge\ N^{-9/4}.
        \tag{4}
\]
The vector here can depend on the *whole* sign configuration.
The same vector is tested at the two neighboring completions.
We first sharpen the coefficient estimate on the light rows to make the quadratic-error bound relative to the response at these edges.

The [weighted-net proof for row erasures](Yin_C_F0373_v1.md#erasures) gives the following stronger tolerances.
There exist fixed \(\delta_0,\gamma>0\) so that, with probability tending to one, simultaneously for each \(I\) of size at most \(\gamma N\) and \(O=I^c\), the following configurations do not occur:
\[
\begin{split}
 &\|w\|=1,\quad \|P_Ow\|,\|P_OZw\|\le\delta_0,\\
 &\|w\|=1,\quad |\lambda|,|\mu|\le 2N^6,\quad
 (1+|\mu|)\|P_O(X-\lambda)w\|\le\delta_0,\quad
                 \|P_O(Z-\mu)w\|\le\delta_0 .
\end{split}
\tag{5}
\]
Indeed retain the constants \(K,a,\eta,\kappa,\gamma,d\) in the order of the fixed proof, and then choose \(\delta_0>0\) sufficiently small.
For the first exclusion \(w\) lies within \(\delta_0\) of the sparse coordinate ball, so passage to its fixed mesh costs at most \(K(\delta_0+\eta)+\delta_0<a\).
For the second, round \(\lambda,\mu\) at mesh \(N^{-15}\), which changes either residual after its indicated weight by \(o(1)\).
With the same spectral slice and inverse on its complement, \(\operatorname{dist}(w,V)\le 2d^{-1}\delta_0/(1+|\mu|)\).
The diagonal weight \(T\) from that proof has norm at most \(\max(1,|\mu|)\).
Choosing \(2d^{-1}\delta_0<\eta/2\) therefore gives the same fixed mesh for \(Tw\) as in the original argument.
The original output translation gains at most \(\delta_0\) in the rectangle test; choosing it smaller if necessary preserves the fixed bound \(a\).
The same entropy, ordering of the \(X,Z\) exposures and conditional rectangle probabilities prove (5).

Let \(I_*\) contain both ends of all strict edges with \(|X_{ab}|>1\).
It has size at most \(\gamma N/8\) with probability tending to one because its expected size is \(O(\sqrt N)\).
On the [truncated norm guard](Yin_C_F0373_v2.md#thin-mask) take \(L=K_1\log N\) sufficiently large that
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
If \(\|a\|\le\delta_0^2/(8L)\), then \(\|c'\|^2\le\delta+2\|a\|L\); for sufficiently small \(c_2\) the contrary bound on \(\delta\) would violate the first exclusion in (5).
Otherwise set \(\mu=a^*c'/\|a\|^2,\lambda=a^*b/\|a\|^2\).
They have magnitudes at most \(C L\) and \(C L^2\), respectively.
The projections from the [rank-three calculation](Yin_C_F0373_v1.md#matching) give
\[
 \|c'-\mu a\|\le\sqrt\delta,\qquad
 (1+|\mu|)\|b-\lambda a\|\le CL^2(\delta+K\sqrt\delta).
\]
Again \(\delta<c_2L^{-4}\) violates (5) after decreasing \(c_2\).

Every eligible surviving block therefore has an entry of modulus at least \(b_N=c_2/(N L^4)\).
The [matching and rank-three count](Yin_C_F0373_v1.md#matching) applies with diagonal threshold \(b_N\), strict-edge threshold \(b_N/4\) and cross-edge threshold \(b_N/16\).
Four diagonal entries with off-diagonal entries smaller than one fourth the diagonal bound would be strictly diagonally dominant, and the same comparison applies to four different matched pairs.
There remain a positive proportion of the sites as deletion budget, so this gives at least \(cN^2\) strict upper edges with
\[
 |G_{ab}(w)|\ge b_N/16,\qquad
 \|f_a\|,\|f_b\|\le C_\gamma L/\sqrt N,\qquad a,b\notin I_* .
 \tag{6}
\]
On a fixed \(N^{-10}\)-mesh of the unit sphere apply the binomial lower tail to the number of such edges among the marks, taking \(A_0\) large enough for the union bound of cost \((1+2N^{10})^{2N}\).
If two unit vectors differ by \(N^{-10}\), their \(G\)-matrices differ in norm by \(O(N^{-8})\) on the polynomial guard, and their feature vectors at light sites differ by \(O(LN^{-10})\).
Therefore every unit \(w\), simultaneously, has at least \(cN\log N\) marked edges as in (6), with the first lower bound halved and the second upper bound doubled.
The good event sees none of the marked middle signs.

Return to a given completion \(y\) and a given reduced \(x\) in (4).
The [sparse perturbation bound](Yin_C_F0373_v2.md#thin-mask) holds uniformly over every completion.
The unmarked \(Y_0\), conditionally on the marks, also has bounded norm with probability \(1-e^{-cN}\) by the same real-sphere sign-net argument as for \(Z\), now with some coefficients set to zero.
Hence \(\sup_y\|Y(y)\|\le K'\), using the maximum marked degree for the omitted part.
The high inverse for the two neighboring completions in (1) has norm at most three.
Set \(v=W(y)x\).
Its low coordinates equal \(x\), hence \(\|v\|\ge1\), and \(\|M(y)v\|=\|F(y)x\|\), by applying the unitary \(U^{\mathsf T}\).
It follows that \(\|Sv\|\ge(7/8)/(\|S\|\|B(y)\|)\).
With \(\delta'=1/48\), on the established heavy-tail norm guard we thus have \(\|Sv\|\ge cN^{-1/4-3\delta'/2}\) since \(\|B(y)\|\le K'(2\|X\|+K^2)\).
Take \(w=Sv/\|Sv\|\), however it was selected, and use the simultaneous marked version of (6).
On each selected edge \(\xi=U_e^{\mathsf T}v\) obeys \(\|\xi\|^2=\|Sv\|^2(\|f_a\|^2+\|f_b\|^2)\), and \(\xi^{\mathsf T}K_e\xi=2\|Sv\|^2 G_{ab}(w)\).
Consequently \(|\xi^{\mathsf T}K_e\xi|\ge c L^{-6}\|\xi\|^2\) and also \(|\xi^{\mathsf T}K_e\xi|\ge c\|Sv\|^2/(N L^4)\).
The bound \(6N^{-1/2}\|U_e\|^2\le C N^{-1/3+\delta'}L^2\) is \(o(L^{-6})\) for all these edges.
Equation (3) holds with the current completion as reference, whichever sign it carries, by interchanging \(+\) and \(-\) if necessary.
The resulting scalar flip difference is at least \(cN^{-3/2}L^{-4}\|Sv\|^2\ge c N^{-2-3\delta'}L^{-4}\).
This exceeds \(N^{-9/4}\) for all sufficiently large \(N\) and proves (4).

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
        \tag{7}
\]
The estimates are for every sufficiently large dimension and use only the one-size law.
They do not bound \(\Pr\{s_1(M)\le N^{-3}\}\) when two or more singular values lie below the separation scale.

Use the background-and-mask guards for (6), take \(\delta'=1/48\), and also require \(|I_*|\le N^{2/3}\), which fails with probability \(O(N^{-1/6})\) by its expected size.
Condition on those background data and every unmarked middle sign, including the guard on \(\|Y_0\|\).
The marked signs remain independent fair signs.
Fix any marked completion \(y\) satisfying the event in (7), and choose its own Takagi basis with unit first vector \(v\), in which the full matrix is the diagonal sum \(s\oplus D\), \(s=s_1(M)\le N^{-3}\), \(s_{\min}(D)\ge g=N^{-1/4}\).
The vector \(v\) and the complementary basis \(U_h\) may depend on \(y\).
As above \(\|Sv\|\ge cN^{-1/4-3\delta'/2}\); set \(w=Sv/\|Sv\|\).
Draw a uniform subset \(\mathcal J\) of \(\ell=\lfloor N^{1/200}\rfloor\) distinct marked edges, independently of \(y\), to be refreshed by independent fair signs.
In particular, given \(y\), this draw does not depend on the adaptive choice of \(v\).

Let \(\epsilon_0=1/100\).
Except on \(O(\ell(N^{-1/3}+N^{-2\epsilon_0})+1/\ell)\) conditional probability in this draw, all selected endpoints are light and satisfy \(\|f_a\|\le L N^{\epsilon_0}/\sqrt N\), and at least \(c'\ell\) selected edges satisfy the stronger bounds (6).
Indeed, on the light sites \(\sum\|f_a\|^2\le C L^2\), so there are at most \(CN^{1-2\epsilon_0}\) light sites violating the looser norm bound.
The maximum marked degree \(O(\log N)\) and marked count comparable to \(N\log N\) imply the claimed exceptional endpoint probability uniformly for this \(w\).
By (6) a fixed positive fraction of the marked edges are strong, so the hypergeometric variance bound and Chebyshev give the stated \(O(1/\ell)\) failure for the strong count.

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
 \tag{8}
\]
For the remainder put \(b_*=\|Sv\|^2 N^{-3/2}L^{-4}\).
The selected endpoint bounds give \(\sum_e\|\xi_e\|^2\le C\ell\|Sv\|^2 L^2 N^{-1+2\epsilon_0}\).
Using the block matrix with columns all the \(U_e\), its squared norm is at most \(\sum_e\|U_e\|^2\), and \(\max_e|a_e|\le2/\sqrt N\).
The remainder in (8) is therefore at most
\[
 \frac{8}{Ng}
        \Big(\sum_e\|U_e\|^2\Big)\Big(\sum_e\|\xi_e\|^2\Big)
 \le C b_*\,\ell^2 N^{-1/3+\delta'+1/4+2\epsilon_0} L^8=o(b_*).
 \tag{9}
\]
Here \(2/200+1/48+2/100<1/12\).
The complementary block change and off-diagonal coupling are both \(o(g)\).
The triangular elimination of this coupling has both factor inverse norms bounded by two, since \(\|(D')^{-1}U_h^{\mathsf T}Hv\|=o(1)\).
Consequently \(s_1(M(y'))\le N^{-3}\) implies that the scalar Schur complement has modulus at most \(4N^{-3}\), since \(g/2\gg N^{-3}\).
The lower bound on \(\|Sv\|\) gives \(N^{-3}=o(b_*)\).

All strong selected edges have \(|\xi_e^{\mathsf T}K_e\xi_e|/\sqrt N\ge c b_*\).
The linear part of (8) is an affine function of the \(\ell\) independent newly drawn signs with these coefficients fixed at the original \(y\).
If the new configuration has small \(s_1\), this linear form must have modulus \(o(b_*)\), by (9) uniformly in the new signs.
Take real or imaginary parts, keeping at least half the strong coefficients in the same component of magnitude at least \(cb_*/\sqrt2\).
After conditioning on the other signs and reflecting coefficient signs as needed, the interval preimage is an antichain, of conditional probability \(O(\ell^{-1/2})\).
Uniformly for every original \(y\) in (7), averaging the good and exceptional choices of \(\mathcal J\) thus gives conditional probability \(O(N^{-1/400})\) that the refreshed configuration has \(s_1\le N^{-3}\).

Write \(A\) for the event in (7) and \(p=\Pr(A\mid\text{frozen information})\).
Given \(\mathcal J\) and all original signs outside it, the old and refreshed configurations are independent samples from the same conditional law.
Their joint probability of \(A\), conditional only on the frozen information, is at least \(p^2\) by Jensen.
The bound starting from any old \(y\in A\) makes that joint probability at most \(p\,O(N^{-1/400})\).
Thus \(p=O(N^{-1/400})\) on the good frozen information.
Its exceptional probability is \(o(1)\), proving (7).
The proof uses the actual complementary inverse after refreshing several signs together; a fixed-direction test alone would not give this marginal.

<a id="finite-clusters"></a>
## Every fixed number of small singular directions

For every fixed integer \(k\ge1\),
\[
 \Pr\{s_1(M)\le N^{-3},\ s_{k+1}(M)\ge N^{-1/4}\}=o_k(1).
 \tag{10}
\]
The cutoff, signs and full pencil are the same as in (7); no lower gap among the first \(k\) singular values is assumed.
Here and below the asymptotics concern \(N>k\).

Enlarge the good mask event used in (6) to make its marked-edge count valid also after any extra prescribed set of at most \(\gamma N/8\) vertices has been discarded.
Indeed the old matching argument in (6) retains a linear deletion budget after adding these sites, and the corresponding union over the additional sets in the mask sampling costs at most \(2^N\), absorbed by the same \(O(N\log N)\) net bound after a fixed increase of \(A_0\).
Fix an old \(y\) in (10) and use as low space the singular vectors below \(g=N^{-1/4}\) in its Takagi basis.
Its dimension \(d\) lies between one and \(k\).
Let \(U_l,U_h\) be the two blocks of this unitary, \(D_l,D_h\) their Takagi diagonals, and
\[
      W=(U_l^*S^2U_l)^{-1/2},\qquad V=U_lW .
\]
Since \(\|Mv\|\le g\) for every unit vector in the low space, the argument before (8) gives \(\|Sv\|\ge cN^{-1/4-3\delta'/2}\) there.
In particular \(W\) exists, \(\|W\|\le C N^{1/4+3\delta'/2}\), and \(SV\) is an isometry.
For a reduced unit vector \(x\), all the following feature tests use the equally normalized full vector \(w=SVx\).
This normalization prevents a power-of-\(N\) change in scale between different low-space directions.

Let \(w_1,\ldots,w_d\) be the columns of \(SV\).
Discard, in addition to the heavy vertices, all light vertices where some \(\|f_j(w_i)\|>C_k L/\sqrt N\).
Taking \(C_k\) large enough, the bounds on the sum of squared features on light sites show that this adds at most \(\gamma N/8\) extra vertices.
Call edges avoiding these vertices and heavy sites regular.
On the regular endpoints every unit \(x\) has feature norm at most \(\sqrt d\,C_kL/\sqrt N\).
Test a fresh independent uniform draw \(\mathcal J\) of \(\ell=\lfloor N^{1/200}\rfloor\) marks as in (7).
Uniformly in the old \(y\), with probability \(1-o_k(1)\), two conditions hold.
All the drawn endpoints are light and satisfy \(\|f_j(w_i)\|\le L N^{\epsilon_0}/\sqrt N\) for all \(d\) basis vectors, by the same degree bound and a union over \(i\).
For each reduced unit \(x\), at least \(c'\ell\) drawn regular edges have \(|G_{ab}(SVx)|\ge c/(N L^4)\).
For the latter condition use the strengthened (6) with the common extra deletion set and a fixed \(N^{-5}\)-net of the reduced sphere determined after fixing \(y\).
For any one net point, hitting a positive fraction of the strong edges has lower-tail failure at most \(e^{-c\ell}\) by sampling without replacement; this follows also from the hypergeometric probability formula or its exponential Markov bound.
The reduced net costs \((1+2N^5)^{2d}\) choices and the net error in \(G\) is \(O(N^{-3})\) before the bounded change of constants.

Fix such a draw.
In the original Takagi basis the high block after any refresh is \(D'=D_h+U_h^{\mathsf T}HU_h\), with \(\|(D')^{-1}\|\le2/g\).
The off-diagonal coupling \(U_h^{\mathsf T}H U_l\) has norm \(o(g)\).
As in (8), congruence of the low Schur complement by \(W\) gives the affine part \(W^{\mathsf T}D_l W+V^{\mathsf T}H V\) plus the correction
\[
     -(U_h^{\mathsf T}HV)^{\mathsf T}(D')^{-1}(U_h^{\mathsf T}HV).
\]
On the preceding draw, for each unit \(x\), \(\sum_{e\in\mathcal J}\|U_e^{\mathsf T} Vx\|^2\le C_k\ell L^2N^{-1+2\epsilon_0}\).
The block estimate (9) therefore bounds the correction in *operator norm* by \(o_k(b)\), \(b=N^{-3/2}L^{-4}\), using the operator norm of \(U_h^{\mathsf T}HV\) and the uniform bound on that sum.
If the refreshed full matrix has \(s_1\le N^{-3}\), the original Schur complement has least singular value at most \(4N^{-3}\) by the two triangular inverse bounds.
Congruence by \(W\) gives least value at most \(4N^{-3}\|W\|^2\), by the singular-value product inequalities.
Thus, after dividing the affine part by \(b\sqrt\ell\), its least singular value must be at most
\[
  \bigl(4N^{-3}\|W\|^2+o_k(b)\bigr)/(b\sqrt\ell)=o_k(\ell^{-1/12}).
 \tag{11}
\]

In the refreshed cube, freeze the fresh signs on the nonregular selected edges to arbitrary values.
The normalized affine matrix then has the form \(D+\sum_{e\ {\rm regular}}\epsilon_e B_e/\sqrt\ell\), where \(D\) is a complex symmetric matrix, all remaining \(\epsilon_e\) are independent fair signs and \(B_e=V^{\mathsf T}U_eK_eU_e^{\mathsf T}V/(b\sqrt N)\).
Regularity implies \(\|B_e\|\le C_k L^6\), since for each unit \(x\) its feature norm at either endpoint is at most \(\sqrt d\,C_k L/\sqrt N\).
By the count of selected regular strong edges, one also has
\[
    \ell^{-1}\sum_{e\ {\rm regular}} |x^{\mathsf T} B_e x|^2\ge c_k
       \qquad(\|x\|=1).
 \tag{12}
\]
These bounds do not depend on the drift \(D\) from the frozen signs.
We next check the required uniform small-value estimate for such a finite-dimensional affine family.

<a id="finite-gaussian"></a>
### A uniform finite-dimensional Gaussian estimate

In the real vector space of complex symmetric \(d\)-square matrices use its real Hilbert--Schmidt coordinates.
Convolving the indicator of \(s_{\min}(D+\cdot)\le2\rho\) with a smooth unit-mass kernel supported in a ball of radius \(\rho=\ell^{-1/12}\) gives a majorant for the indicator at \(\rho\) and a minorant for the indicator at \(3\rho\).
Its derivatives of order three are bounded by \(C_k\rho^{-3}\), uniformly in \(D\).
Replacing the independent signs by independent real Gaussians of variance one gives a total error bounded by \(C_k\rho^{-3}L^{18}\ell^{-1/2}=o_k(1)\), by Taylor expansion and matching the first two moments.
Thus it suffices to bound the Gaussian small-value probability at \(3\rho\).

Its centered Gaussian perturbation can be written \(G=\sum_{j=1}^{D_0} g_j H_j\), \(D_0=d(d+1)\), for independent real standard Gaussians and fixed complex symmetric \(H_j\).
Indeed a real covariance square root gives this representation with \(\|H_j\|\le C_kL^6\) by the trace covariance bound.
Equation (12) becomes \(\sum_j |x^{\mathsf T}H_jx|^2\ge c_k\) for all complex unit \(x\).
Both bounds transfer to any common compression \(U'^{\mathsf T}H_j U'\) by a complex isometry \(U'\).

On each nonzero such subspace of dimension \(q\le k\), there is a real unit direction \(\theta\in\mathbb R^{D_0}\) with
\[
  \left|\det \sum_j\theta_j\, U'^{\mathsf T}H_jU'\right|\ge L^{-D_k}
 \tag{13}
\]
for some constant \(D_k\), uniform in \(U'\) and all the data.
Suppress \(U'\) in the construction and denote the compressed matrices again by \(H_j\).
For every unit \(x\) some \(|x^{\mathsf T}H_jx|\ge c'_k>0\).
Start with one such matrix; it has at least one singular value bounded below by \(c'_k\).
If a real combination has \(r<q\) singular values at least \(a\), \(0<a\le1\), use its Takagi basis and retain these large coordinates and one further unit coordinate \(x\) with Takagi value \(s\).
Choose a direction \(H_j\) detected by \(x\), and add either sign of \(t H_j\) with \(t=c''_ka/L^{12}\).
At least one sign has \(|s\pm t x^{\mathsf T}H_jx|\ge t c'_k\).
The \(r\)-block remains invertible with inverse norm at most \(2/a\) for either sign.
In this principal \((r+1)\)-block its scalar Schur correction has modulus at most \(2t^2 C_k^2L^{12}/a\le t c'_k/2\) by choosing \(c''_k\) sufficiently small.
The triangular inverse factors have norm at most two, and hence the block has least value at least a constant times \(t\), capped at \(a/2\).
The full matrix retains at least \(r+1\) singular values that large by the variational inequalities for restrictions and projections.
After at most \(q\) steps the smallest singular value is at least \(c_k L^{-12k}\).
The total coefficient norm is bounded by \(1+k\), so normalizing this combination and taking its determinant proves (13) for a sufficiently large \(D_k\).

Uniformity in the drift also requires handling large singular values of \(D\).
With probability \(1-o_k(1)\), \(\|G\|\le L^8\), by the fixed number of Gaussian coordinates.
Choose \(M_0>10\) and a fixed increasing list \(M_1,\ldots,M_{k+1}\) with \(M_{j+1}>16+(k+1)M_j+D_k+10\).
One interval \((L^{M_j},L^{M_{j+1}}]\) contains no singular value of the drift.
Use its Takagi coordinates with low values at most \(L^{M_j}\) and high values above \(L^{M_{j+1}}\); the split is deterministic before the Gaussian draw.
If there is no low dimension, \(s_{\min}(D+G)>3\rho\) on the norm guard.
Otherwise the high block has inverse norm at most \(2L^{-M_{j+1}}\), and its Schur correction costs at most \(2L^{16-M_{j+1}}\) in operator norm.
The triangular inverse factors have norm at most two.
Thus \(s_{\min}(D+G)\le3\rho\) on the guard forces
\[
 |\det(D_{ll}+G_{ll})|
 \le (12\rho+2L^{16-M_{j+1}})(L^{M_j}+L^8)^{q-1},
\]
where \(q\) is the low dimension.
The same bound with zero Schur correction applies if there is no high dimension.
For sufficiently large \(N\) this upper bound is at most \(L^{-D_k-2}\), uniformly over the finitely many possible gaps.
Apply (13) to this low space, rotating the real Gaussian coordinates to expose that direction last.
Conditional on all orthogonal coordinates its determinant is a degree \(q\) polynomial of a single real standard Gaussian, with leading coefficient of modulus at least \(L^{-D_k}\).
If its absolute value is at most \(L^{-D_k-2}\), one of its complex roots must be within \(L^{-2/q}\) of the real Gaussian variable.
The bounded real Gaussian density therefore gives probability at most \(C q L^{-2/q}=o_k(1)\).
This last estimate is taken before imposing the Gaussian norm guard, whose failure was charged separately.
It proves the uniform small-value probability needed in (11), irrespective of the particular nonregular fresh signs that were fixed.

Finally the resampling positivity argument after (9) applies to the event in (10).
Starting at any old \(y\) in that event, the probability of \(s_1(M(y'))\le N^{-3}\) is \(o_k(1)\) after including the exceptional block draws.
Conditional on the frozen information, the joint probability of this event in both the old and new copies is at least the square of its one-copy probability when both copies are required to satisfy (10).
It follows that the one-copy probability in (10) tends to zero; then average out the good frozen information.
This treats possible rotation or exchange of finitely many near-null directions.
It yields no fixed polynomial floor on configurations with a growing number of singular values below \(N^{-1/4}\).

## Current assessment
[Selected decision](#decision-fixed-clusters-reviewed)

## Assessment history

### Decision finite-clusters-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T18:16 |
| status | open |
| reason | A candidate block-resampling proof controls the full smallest singular value jointly with separation beyond any specified finite cluster. Independent whole-proof review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Original one-size marginals](#statement) | Shared heavy-tailed model at \(i\), ordered singular values, two scales and each fixed cluster size. |
| argument | [Full proof](#argument) | Physical edges, the actual inverse update, probabilistic resampling, finite clusters and removal of the frozen background. |
| support | [Finite flips](#mixed-flip) | Exact two-sided lift and control of the complementary inverse. |
| support | [Relative observations](#relative-edges) | Uniform erasures, light rows and sampled strong coordinates for adaptive directions. |
| support | [Moving null direction](#rotating-kernel) | Why pointwise movement alone does not control the new least singular value. |
| support | [An isolated small value](#isolated-marginal) | Scalar Schur remainder, original-law refresh, intersection inequality and conditional rate. |
| support | [Fixed finite clusters](#finite-clusters) | Metric normalization on the adaptive Takagi space, simultaneous regular edges and bounds on every fresh completion. |
| support | [Uniform shifted Gaussian matrix estimate](#finite-gaussian) | Smooth comparison, invertible directions on compressed spaces, drift splitting and uniform least-value probability. |
| dependency | [Erasure estimates](Yin_C_F0373_v1.md#erasures) | Independent rectangle and weighted-net estimates at the strengthened tolerances. |
| dependency | [Rank-three count](Yin_C_F0373_v1.md#matching) | Projection, matching and four-site determinant amplification. |
| dependency | [Sparse marked signs](Yin_C_F0373_v2.md#thin-mask) | Marking law, degree bound, truncated and full first-color norm guards, and uniform perturbation estimate. |

### Decision fixed-clusters-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T18:21 |
| status | proved |
| reason | Sparse resampling and a finite-dimensional Gaussian small-ball comparison control the joint event of one exceptionally small singular value and a gap after a fixed number of bottom singular values. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Fixed cluster at i](#statement) | The specified original atomic model and each fixed positive cluster size, including directions depending on the completed matrix. |
| argument | [Whole fixed-cluster argument](#argument) | Paired reflected signs, effective Schur changes, resampled marginal comparison and Gaussian control in fixed dimension. |
| support | [Treatment of a finite cluster](#finite-clusters) | Takagi bases with arbitrary rotation and the normalization by the first factor. |
| dependency | [Background and sparse-mask estimates](Yin_C_F0373_v2.md#statement) | The original power-law background and the actually retained independent signs. |
| review | [Independent fixed-cluster review](../audits/reviews/Yin_R_F0380_v3.md#fixed-cluster-whole-proof) | Every fixed k, the stronger isolated-case conditional estimate, and the remaining unbounded-cluster and log-loss questions. |
