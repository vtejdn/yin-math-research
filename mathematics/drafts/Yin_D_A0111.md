---
author: Yin
---

# Gaussian mass of kernel lattices and a test at powers of two

The comparison on a single double cover at the end of this draft is a test of a proposed monotonicity.
The asymptotic comparison along a full tower remains open here.

A delegated researcher for Yin developed this calculation on 15 December 2026 UTC for [A0007](../tasks/Yin_T_A0007_v4.md#contract) and [S22](../strategies/Yin_S_A0022.md#heights-on-the-normal-subgroup).
The question was whether the monotonicity on central covers used for [C681](../claims/Yin_C_A0681_v1.md#a-double-cover) could be applied to a monotone function of integral observations giving the determinant comparison.
The functions below use the probability of zero under an integer Gaussian input.
They have the conditional Gram bound with no additive constant, and a single sufficiently large power-of-two modulus gives a uniform approximation for each fixed test list.
The first modulus is monotone under the covers.
We isolate the extra term at the higher moduli.

## A function of integral observations

For \(M>0\), a lattice \(L\) in its Euclidean span and a finite integer matrix \(A\) with \(n\) columns, put
\[
  \Theta_M(L)=\sum_{x\in L}e^{-\pi\|x\|^2/M^2},\qquad
  \theta_M=\Theta_M(\mathbb Z),\qquad
  L(A)=\{x\in\mathbb Z^n:Ax=0\}.
\]
The zero lattice has mass one.
Define
\[
  g_M(A)=n\log\theta_M-\log\Theta_M(L(A))
                        =-\log\Pr(A\xi=0),                           \tag{1}
\]
where the input coordinates are independent with mass
\(\theta_M^{-1}e^{-\pi k^2/M^2}\) at \(k\in\mathbb Z\).
The value depends only on the real row space \(W\) of \(A\) and is denoted also by \(g_M(W)\).
For a rational subspace \(W\subseteq\mathbb R^n\) the corresponding lattice is \(W^\perp\cap\mathbb Z^n\), of full rank in \(W^\perp\) by rational elimination and clearing denominators.
The value is increasing under inclusion and additive on orthogonal coordinate direct sums by the product of masses.
It is invariant under signed coordinate permutations.
It vanishes at zero and takes \(k\log\theta_M\) on a coordinate subspace of dimension \(k\), unchanged by adding unused coordinates.

For two such subspaces and any integer \(m\)-by-\(n\) matrix \(B\) we have
\[
 \begin{split}
    g_M(U+W)+g_M(U\cap W)&\le g_M(U)+g_M(W),                           \tag{2}\\
    g_M(W+\operatorname{row}B)-g_M(W)
        &\le \tfrac12\log\det(I_m+M^2 B P_{W^\perp}B^*).             \tag{3}
 \end{split}
\]
Here \(P\) denotes orthogonal projection.
These estimates apply to singular and rectangular matrices.
The normalization differs slightly from [C676, condition 3](../claims/Yin_C_A0676_v1.md#statement).
For \(M>1\) multiply the whole function by \(\log M/\log\theta_M\), which is at most one by the Gaussian summation formula below.
This gives the exact coordinate normalization \(\log M\) per coordinate while retaining (2)–(3).

### Positive correlation

The lattice inequality giving (2) is [Regev and Stephens-Davidowitz, *An Inequality for Gaussians on Lattices*, arXiv v3, Theorem 5.1, p. 8](../literature/pdf/RS15--arxiv-v3.pdf#page=8).
We checked the statement and its proof via Proposition 4.3, the [sum and difference identity and Corollary 2.2, pp. 3–4](../literature/pdf/RS15--arxiv-v3.pdf#page=3).
It uses unit scale, which amounts to dividing all the lattices by \(M\).
In the present case take
\[
     L=(U\cap W)^\perp\cap\mathbb Z^n,\qquad
     L_1=U^\perp\cap\mathbb Z^n,\qquad L_2=W^\perp\cap\mathbb Z^n.
\]
The required inequality is
\(\Theta_M(L_1)\Theta_M(L_2)\le\Theta_M(L)\Theta_M(L_1\cap L_2)\).
Here is a direct proof in this setting.

Let \(x,y\) be independent with the normalized Gaussian masses on \(L\).
For \(f_a(x)=\cos(2\pi\langle a,x\rangle)\), the covariance of \(f_a,f_b\) is half the expectation of
\[
                  (f_a(x)-f_a(y))(f_b(x)-f_b(y)).
\]
Set \(u=x+y,\ v=x-y\).
The new pairs are precisely \(u,v\in L\) in the same class modulo \(2L\), each with weight proportional to \(e^{-\pi(\|u\|^2+\|v\|^2)/(2M^2)}\).
The product of differences is four times
\[
 \sin(\pi\langle a,u\rangle)\sin(\pi\langle b,u\rangle)
 \sin(\pi\langle a,v\rangle)\sin(\pi\langle b,v\rangle).
\]
Its sum on each class is nonnegative, being a positive factor times a square.
Thus the covariances are nonnegative, as in [Corollary 2.2, (4e)](../literature/pdf/RS15--arxiv-v3.pdf#page=4).
Each sublattice here is defined inside \(L\) by finitely many integer equations.
The indicator of \(Dx=0\) is the integral of \(f_{D^*t}(x)\) over the unit cube in the row dimension of \(D\), by orthogonality of integer frequencies.
Integrate the covariance inequality for the two systems to get the required positive correlation.
All integrands are bounded and the Gaussian sums converge absolutely.

### Fourier estimates for lattice Gaussians

Let \(L\) be a lattice spanning a Euclidean space \(E\), with dual
\(L^*=\{v\in E:\langle v,x\rangle\in\mathbb Z\ (x\in L)\}\).
For the normalized Gaussian \(x\) on \(L\),
\[
 \mathbb E e^{2\pi i\langle v,x\rangle}
     =\frac{\sum_{w\in L^*} e^{-\pi M^2\|w-v\|^2}}
             {\sum_{w\in L^*} e^{-\pi M^2\|w\|^2}}
     \ \ge\ e^{-\pi M^2\|v\|^2}\qquad(v\in E).                       \tag{4}
\]
The inequality follows by pairing \(w,-w\) and using \(\cosh t\ge1\).
We also use
\[
      \Theta_M(L+z)\le\Theta_M(L)\quad(z\in E),\qquad
      \theta_M=M\theta_{1/M}.
                                                                         \tag{5}
\]
For clarity, these Gaussian summation identities follow by periodizing
\(e^{-\pi\|x\|^2/M^2}e^{2\pi i\langle v,x\rangle}\) over \(L\).
The Fourier coefficient at \(w\in L^*\) is
\[
          M^{\dim E}\operatorname{covol}(L)^{-1}
                               e^{-\pi M^2\|w-v\|^2}.
\]
Indeed integrate the absolutely convergent periodization over a fundamental parallelepiped.
The translates unfold to the integral over \(E\), and the one-dimensional Gaussian transform follows by differentiating in the frequency and integrating by parts, with value \(M\) at zero by the Gaussian integral.
That integral at \(M=1\) has square one by polar coordinates in the plane.
The periodized sum converges uniformly on compact sets by Gaussian decay.
The absolutely convergent Fourier series recovers the continuous function, for example by convolution in basis coordinates with products of the kernels
\(k^{-1}|\sum_{j=0}^{k-1}e^{2\pi i j t}|^2\).
They have integral one and mass outside any fixed neighborhood of zero modulo one tending to zero by the geometric sum.
Evaluation at zero, with and without the modulation, proves the equality in (4).
For \(v=0\) all coefficients are nonnegative, giving the maximum of the periodization at zero and both assertions of (5).
Zero-dimensional spaces obey these formulas with empty products.

### The unit cube and a positive quadratic form

For every real positive semidefinite \(m\)-square matrix \(Q\),
\[
       \int_{[-1/2,1/2]^m} e^{-\pi u^*Q u}\,du
                         \ \ge\ \det(I_m+Q)^{-1/2}.                 \tag{6}
\]
To see this, replace one uniform coordinate density at a time by the probability density \(e^{-\pi t^2}\) on the real line.
After integrating the other coordinates, the function of this coordinate before multiplication by either density is even and log-concave.
Evenness follows by simultaneous reversal of all signs.
For log-concavity start with the exponential of the negative quadratic and the remaining Gaussian factors, integrating each remaining variable over an interval or the whole line.

Here is the one-variable integration fact used at every step.
For a positive continuous log-concave function \(f(x,y)\) on a product with an interval in \(y\), suppose the integrals in \(y\) are finite and positive.
For two choices \(x_0,x_1\) write \(c_i=\int f(x_i,y)\,dy\) and \(p_i=f(x_i,\cdot)/c_i\).
The increasing map \(T\) matching the two cumulative distributions has derivative \(T'(y)=p_0(y)/p_1(T(y))\) in the interior.
For \(0<\lambda<1\), change the integration variable to \((1-\lambda)y+\lambda T(y)\) in the integral at \((1-\lambda)x_0+\lambda x_1\).
This increasing change covers the same interval.
Log-concavity and \((1-\lambda)+\lambda T'\ge(T')^\lambda\) bound the new integrand below by
\[
        c_0^{1-\lambda}c_1^\lambda
                         p_0(y)^{1-\lambda}p_1(T(y))^\lambda(T'(y))^\lambda
                =c_0^{1-\lambda}c_1^\lambda p_0(y).
\]
Integration proves the fact.
The intermediate functions in (6) are continuous by dominated convergence, using the fixed Gaussian factors on the unbounded coordinates.

An even log-concave function decreases on the positive half-line.
Its integral against the uniform density on \([-1/2,1/2]\) is at least that against \(e^{-\pi t^2}\), since the former density is larger inside the interval and zero outside and both have integral one.
One may subtract the function value at \(1/2\) to check the sign on both regions separately.
After all the replacements the integral is the full Gaussian integral for \(I_m+Q\), yielding (6).

### The conditional estimate

In (3) take \(L=W^\perp\cap\mathbb Z^n\) and sample \(x\) from its normalized Gaussian.
The increment on the left is \(-\log\Pr(Bx=0)\).
The probability itself is
\[
       \int_{[-1/2,1/2]^m}\mathbb E
                      e^{2\pi i\langle P_{W^\perp}B^*u,x\rangle}\,du
\]
by integrality of \(Bx\).
Formula (4) bounds it below by the integral in (6) for \(Q=M^2 BP_{W^\perp}B^*\).
This proves (3).

## A determinant criterion using just congruence kernels

Let \(P=\Gamma\rtimes F\), with \(F\) free on finitely many generators \(S\).
Use the regular trace or its normalized restriction to the negative summand at a central involution of \(\Gamma\) fixed by \(F\), writing \(p\) for the corresponding projection.
Use signed permutation models \(\rho\) of \(\Gamma\) of size \(N\) as in [the table tests](Yin_D_A0101.md#statement), including the exact trace requirement on the tested labels.
Use \(T_s\rho=\rho\circ\alpha_{s^{-1}}\) for the specified action.
For a fixed matrix \(D\) over \(\mathbb Z\Gamma\) put
\[
 \begin{split}
      g_{D,M}(\rho)&=N^{-1}g_M(\rho(D)),\\
      Z_{M,q}(A)&=\sum_{x\in\mathbb Z^n:\ Ax\in q\mathbb Z^m}
                                         e^{-\pi\|x\|^2/M^2},\\
      g_{D,M,q}(\rho)&=N^{-1}\big(n\log\theta_M-
                                      \log Z_{M,q}(\rho(D))\big),      \tag{7}
 \end{split}
\]
where \(A\) in the middle line has size \(m\)-by-\(n\), and \(m,n\) in the evaluation are the actual numbers of rows and columns after applying the model.
Take \(q\) to be a positive integer or zero, with \(q=0\) meaning the exact kernel.
Thus \(g_{D,M,0}=g_{D,M}\).
For \(q>0\) the sum is a finite sum over the residue kernel with weights that are products of the one-dimensional masses of the corresponding congruence classes.

For \(D\) with \(l\) columns and \(k\) rows, and \(C>0\) bounding the sum of absolute coefficients in the whole matrix, we have
\[
             0\le g_{D,M}(\rho)-g_{D,M,q}(\rho)
                         \le k\log\theta_{CM/q}\qquad(q>0).            \tag{8}
\]
Indeed \(A=\rho(D)\) has operator norm at most \(C\).
The preimage of \(qz\) in the integers, if nonempty, is a coset of \(L(A)\).
Its real orthogonal displacement off \(\ker A\) has norm at least \(q\|z\|/C\).
After separating that Gaussian factor the remaining mass is at most \(\Theta_M(L(A))\) by (5) within \(\ker A\).
Sum over \(z\in\mathbb Z^{kN}\) and take logarithms.
The bound tends to zero as \(q\to\infty\), uniformly over all sizes and models, by summing the one-dimensional Gaussian tail.

Here is a sufficient condition for \(\mathcal P_p(X)\ge0\) on every square integral matrix over \(P\).
For an unbounded set of \(M>1\), for each finite list of coefficient matrices \(D\), every prescribed finite model test and every \(\varepsilon>0\), suppose that for arbitrarily large \(a\) one can choose a model meeting the test such that
\[
              |g_{D,M,2^a}(T_s\rho)-g_{D,M,2^a}(\rho)|
                     <\varepsilon\quad\text{for all listed }D,\ s\in S .
                                                                        \tag{9}
\]
It suffices likewise to have finite probability mixtures with the absolute value outside the expectations.
Approximating the weights by dimension weights of direct sums gives single models since the masses multiply on independent coordinate direct sums.
The condition does not require the same models for different \(a\) or different \(M\).

To verify sufficiency, first use (8) on the finite list and its translates at fixed \(M\).
The coefficient bounds are the same after the automorphisms.
This gives arbitrarily accurate simultaneous invariance of (1) on those model matrices.
The calculation of [the height criterion](Yin_D_A0101.md#applying-the-test) applies with the function \(g_M\log M/\log\theta_M\) instead of \(L_M\).
For clarity, the inputs at distinct sites are coordinate rows.
On their unions the normalized value is the number of input coordinates per site times \(\log M\), summed over the sites.
The chain increments decrease under adding conditioning rows by (2) and monotonicity, and the criterion uses (3) on the conditional input or output rows.
The real predictor in that calculation is allowed since for a conditioning span \(W\) the projection in (3) removes every change by a row in \(W\).
Replacing \(P_{W^\perp}\) by \((I+M^2D_1^*D_1)^{-1}\) for any earlier real residual rows \(D_1\) in \(W\) gives the same Schur complement bound as (23) there.
All changes under translation in the finite calculation are differences of values of fixed integral observation lists.
Thus a matrix with negative logarithm would give a fixed positive lower bound on a finite sum of translated differences for each sufficiently large \(M\).
First choose such an \(M\), then the finite list and the model test, and only then take \(a\) large in (8)–(9).
This contradicts that lower bound.
The proof uses the singular correction there before fixing the finite list.
No limit of lattice sums at increasing matrix sizes is interchanged with the limit in \(a\).

## The double cover at each modulus

Let \(C,E\) be integer matrices of size \(m\)-by-\(n\), and put
\[
       B=\begin{pmatrix} C&E\\ E&C\end{pmatrix},\qquad
       U=C+E,\qquad V=C-E.
\]
We give the exact comparison for \(Z_{M,q}\) at \(q\ge1\).
For \(c\in(\mathbb Z/2\mathbb Z)^n\), \(d\in(\mathbb Z/2\mathbb Z)^m\), set
\[
         z_U(c,d)=\sum_{\substack{x\in\mathbb Z^n,\ x\equiv c\bmod 2\\
                                      Ux\equiv qd\bmod 2q}}
                                  e^{-\pi\|x\|^2/(2M^2)}
\]
and similarly for \(V\).
Using the Euclidean inner product of these two finite arrays,
\[
      Z_{M,q}(B)=\langle z_U,z_V\rangle,\qquad
      Z_{M,q}(U)=\|z_U\|_2,\qquad Z_{M,q}(V)=\|z_V\|_2 .              \tag{10}
\]
Indeed for two input blocks \(x,y\), use \(u=x+y,\ v=x-y\).
Then \(u\equiv v\bmod2\), and every such pair occurs once.
The two outputs are \((Uu+Vv)/2\) and \((Uu-Vv)/2\).
They are both zero modulo \(q\) precisely if \(Uu,Vv\) are multiples of \(q\) with the same residual vector \(d\) modulo two after division by \(q\).
The Gaussian weights factor with the doubled variance in the displayed arrays.
This proves the first equality.
Applying it to \(\operatorname{diag}(U,U)\) and \(\operatorname{diag}(V,V)\) proves the others, using multiplicativity.
This is the sum and difference operation of [RS15, (1)–(3)](../literature/pdf/RS15--arxiv-v3.pdf#page=3) with the two congruence requirements retained.

Write \(G_{M,q}(A)=n\log\theta_M-\log Z_{M,q}(A)\) for an unnormalized value on a matrix with \(n\) columns.
In particular \(G_{M,0}=g_M\).
By (10),
\[
 \begin{split}
     G_{M,q}(B)-2G_{M,q}(U)
        &=G_{M,q}(V)-G_{M,q}(U)+e_{M,q},\\
     e_{M,q}&=-\log\frac{\langle z_U,z_V\rangle}
                                      {\|z_U\|_2\|z_V\|_2}\ \ge0.    \tag{11}
 \end{split}
\]
The inner product is positive by the zero vectors in the sums.
For \(q=2\) the first difference on the right vanishes since \(U\equiv V\bmod2\).
Thus the normalized function \(g_{D,M,2}\) cannot decrease on passing to a central double cover of the regular models, with \(M\) fixed.
Indeed [C681, the double cover](../claims/Yin_C_A0681_v1.md#a-double-cover) identifies the upper and lower evaluations with \(B,U\) by pairing the two lifts in either the full regular action or the negative action when the distinguished involution remains nontrivial below.
The model size doubles and signed permutation changes preserve the masses.
Factoring a central two-group cover into double covers gives the same assertion there.

For the groups and interval of [C681, the central quotients](../claims/Yin_C_A0681_v1.md#a-family-of-central-quotients), the mean absolute changes of \(g_{D,M,2}\) under \(T_y,T_d\) therefore tend to zero.
The \(y\)-change vanishes by simultaneous conjugacy on each fixed list.
The \(d\)-value lies between the neighboring values in the interval by the subgroup inclusions there.
As the ordinary values increase and lie in \([0,l\log\theta_M]\), the sum of the mean absolute changes over the two generators is at most \(2l\log\theta_M/|I_n|\) for all sufficiently late intervals.
This is the averaging step of [C681](../claims/Yin_C_A0681_v1.md#one-choice-for-all-levels) with a different function.
Only the finite models, their exact conjugacies and the ordering of the covers from C681 are used in this application.
We use its construction independently of the subsequent rank extension.

### What changes at the next modulus

For \(q=4\), the sign of \(G_{M,q}(B)-2G_{M,q}(U)\) can already be negative.
For example \(C=E=(1)\) gives \(U=(2)\).
Take \(M=\sqrt{\pi/\log 4}>1\) and put \(t=e^{-\pi/M^2}=1/4\).
Write \(a_j=\sum_{v\equiv j\bmod4}t^{v^2}\), so \(a_3=a_1\).
Then
\[
       Z_{M,4}(B)-Z_{M,4}(U)^2
          =a_0^2+2a_1^2+a_2^2-(a_0+a_2)^2
          =2(a_1^2-a_0a_2)>0 .
\]
Indeed \(a_1\ge t\), \(a_0\le1+2t^{16}/(1-t^{16})<2\), and
\(a_2\le2t^4/(1-t^4)<3t^4\), so \(a_0 a_2<6t^4<t^2\).
Taking negative logarithms gives the claimed sign.
This example tests the single-level inequality on a double cover.
It gives no persistent difference on the particular approximating sequences of C681.
