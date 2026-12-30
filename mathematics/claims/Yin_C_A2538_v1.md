---
author: Yin
---

# Two local null equations and quantitative tests for the logarithm on hyperbolic groups

For [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route), on 30 December 2026 UTC I asked for a parallel test of the limit in [C2144](Yin_C_A2144_v1.md#the-two-parameters-and-the-uniformity-still-needed).
The desired conclusion is individual finiteness for integral inputs, where both the weight and depth of regularization have to vary.
The parallel investigation obtained the estimates and examples below.
I checked the weighted domains, normalization of the finite tests and both directions of the series estimates.

## Statement

Consider an injective \(k\)-square matrix with integral group ring entries on a word-hyperbolic group, allowing torsion.
The estimates below also hold with complex coefficients, except for rationality of the stated finite systems.
Let \(p(\lambda)=\tau\mathbf1_{[0,\lambda]}(|A|)\) for the summed regular trace.
For example, there is a rational \(b>1\) for which at all sufficiently large integer radii \(m\),
\[
      p(b^{-m})\le2k\big(a_m(b^{-\lfloor m/2\rfloor})+b^{-m}\big).
\]
Here \(a_m(z)\) is the largest possible smaller squared root norm of two vectors of norm at most one satisfying the local equations for \(A,A^*\) and all the inequalities (17) at tolerance \(z\).
Summability of the first term suffices for the uniform integral in C2144 (17).
The [finite tests (16)–(19)](#a-finite-obstruction-using-all-cuts-at-once) impose simultaneous constraints from both equations, translations and angular cuts.
For a Gram input, solutions for the original factor can pass even the exponentially accurate tests.
There is a separate obstruction for arbitrary bounded operators on a square of a positive matrix.
For the precise bounds see (7), (13), the comparison (14) of two series computed on balls, (18)–(19) and the simultaneous positive kernels.
The limitations include (10)–(11) for bounded tests, (20)–(21) for finite balls and the examples on an axis and the tree.
The estimates do not establish finiteness for every injective input.

## Argument

### Testing both equations at a fixed weight

Fix such an \(A\), using the right-invariant metric and the summed regular trace of C2144.
Use its optimal \(X_s(t)[A,e^{-s}I_k]\) with squared weighted norm \(k\), and write \(\tau\) for the summed trace and \(\mu_{|A|}\) for the resulting measure of total mass \(k\).
The desired uniform bound is equivalent by C2144 to \(\tau\log^- |A|<\infty\), with \(\log^-x=\max\{0,-\log x\}\).
Let \(D\) multiply by \(e^{a|x|}\) for one fixed \(0<a<\alpha/2\), with \(\alpha\) as in C2144, and use \(\mathcal H_t\) with norm \(\|u\|_t=\|e^{t|\cdot|}u\|_2\) for any real \(t\).
In particular \(A\) and \(A^*\) act on this space by finite propagation.
We test solutions
\[
                    Av=0,\qquad A^*w=0
                    \quad\text{in }\mathcal H_{-a}.                 \tag{1}
\]
The two operators have zero kernel in ordinary square norm.
For \(A^*\) this follows from equality of the initial and final traces in the polar decomposition.
By a finite convolution matrix we mean a matrix over \(\mathbb C G\).

Use any family of pairs \(L,R\) of bounded operators on \(\ell^2(G)^k\) with
\[
       \|L\|,\|R\|,\|K\|\le1,\qquad K=D(AL-RA)D .                    \tag{2}
\]
The last condition means bounded extension from matrix entries.
One can restrict to compact \(K\).
For example, take \(L=R\) given by one of the ramps \(f\) of [C1162 (9)](Yin_C_A1162_v1.md#geodesic-cuts-with-many-centers), centered at the identity.
At propagation \(r\) a nonzero entry before applying the weights has the factor \(f(y)-f(x)\), bounded by \(16e^{-\alpha(|x|-r)}\).
Both the number of entries per row and per column are bounded, so the part of \(K\) outside the radius \(m\) square has norm \(O(e^{-(\alpha-2a)m})\) by the Schur test.
Left and right multiplication of the commutator by fixed right translations is allowed, since they commute with \(A\) and shift lengths by bounded amounts.
Rescale each pair in (2) as needed.
Write
\[
      J(v,w)=\sup_{(L,R)}
            |\langle D^{-1} w,K D^{-1}v\rangle|.
\]
On ordinary square summable vectors this is the supremum of the absolute pairings with \(AL-RA\).

### Two estimates with no small weight limit

For either equation in (1), with operator \(B=A\) or \(A^*\), there exist \(\beta>0\) and \(C<\infty\) such that
\[
  \operatorname{dist}_{-a}(u,\ker_{\mathcal H_{-a}}B)
       \le C\|Bu\|_{-\beta}\qquad (u\in\ell^2(G)^k).                \tag{3}
\]
Indeed in ordinary square norm the orthogonal complement of \(D^{-1}\ker_{\mathcal H_{-a}}B\) is the closure of the vectors \(DB^*\xi\) with \(\xi\) finite.
This follows by testing \(Bu=0\) at each site.
The pairing with \(D^{-1}u\) is \(\langle Bu,\xi\rangle\), bounded in modulus by \(\|Bu\|_{-\beta}\|\xi\|_\beta\).
Apply C2144 (2) to \(B^*\xi\) in its column form \(\|\xi\|_\beta\le C\|DB^*\xi\|_2\), using the adjoint input if necessary.
Take the smaller exponent and the larger constant for the two equations.

For any equivariant orthogonal projection \(P\) of summed trace \(p\),
\[
             \|D^{-1}P\|\le M\sqrt p                                  \tag{4}
\]
with a fixed \(M\ge1\).
Indeed its kernel of block norms has squared orbit norm \(p\) by \(P^*P=P\).
Restrict the output to the sphere of radius \(m\) and use [C1162 (4)](Yin_C_A1162_v1.md#summing-a-kernel-over-orbits) to bound the norm by \(C_0(1+m)\sqrt p\).
Square and sum with weights \(e^{-2am}\).

### A sufficient estimate and its cost

Take two fixed injective \(k\)-square finite convolution matrices \(U,V\) for which determinant class is already available.
The identity is allowed.
Use \(q_n=2^{-n}\), \(n\ge1\), and choose \(0<b_n\le1\) such that
\[
  \tau\mathbf1_{[0,b_n)}(|U^*|),\
  \tau\mathbf1_{[0,b_n)}(|V^*|)\le q_n/2,\qquad
               \sum_n q_n\log(1/b_n)<\infty .                       \tag{5}
\]
For each operator take its increasing quantile \(b(q)=\inf\{x:\tau\mathbf1_{[0,x]}(|U^*|)\ge q\}\) or the corresponding one for \(V\).
Take \(b_n\) to be the smaller value at \(q_n/2\), capped at one.
For either quantile the integral of \(\log^- b(q)\) on \([q_n/4,q_n/2]\) dominates \((q_n/4)\log^- b(q_n/2)\).
The intervals are disjoint up to endpoints and each quantile has the original spectral law under Lebesgue measure on \((0,k)\), proving (5) since a maximum is at most the sum of the two nonnegative terms.

Put \(c=1/(2\sqrt{2k})\).
Let \(\theta_n\) be the infimum of \(J(v,w)\), capped at one, over (1) with
\[
 \|v\|_{-a},\|w\|_{-a}\le M,\qquad
         \|(U^*v)(e)\|,\ \|(V^*w)(e)\|\ge c b_n .                    \tag{6}
\]
Use one for the empty test.
For a constant \(c_0>0\) independent of \(n\), the implication is
\[
 \begin{split}
   \theta_n>0\quad &\Longrightarrow\quad
     \tau\mathbf1_{[0,c_0 q_n\min(b_n,\theta_n)]}(|A|)<q_n,\\
   \sum_{n\ge n_0}q_n\log(1/\theta_n)<\infty\quad
     &\Longrightarrow\quad
     \sup_{0<t\le\alpha/2}\int_0^\infty e^{-2s}|X_s(t)|_t^2\,ds
                    <\infty .                                       \tag{7}
 \end{split}
\]
The second assertion uses no common power bound for the \(A\)'s.

To prove it, let \(P,Q\) cut \(|A|,|A^*|\) respectively at \([0,\lambda]\), of common trace \(p\ge q_n\) by polar decomposition.
For \(u_j=U\delta_{e,j}\) we have
\[
      \sum_{j=1}^k\|P u_j\|^2
        =\tau(P UU^*)\ge b_n^2(p-q_n/2)\ge b_n^2 p/2 .
\]
This follows by dropping the part below \(b_n\) for \(|U^*|\).
Choose a maximizing \(j\) and set \(v_0=P u_j/(\sqrt p\,\|P u_j\|)\).
Then \(\|(U^*v_0)(e)\|\ge2c b_n\), since the \(j\)-th component has modulus \(\|P u_j\|/\sqrt p\).
Use \(Q,V\) to choose \(w_0\) in the same manner.
Both have weighted norm at most \(M\) by (4), ordinary norm \(1/\sqrt p\), and the residuals \(Av_0,A^*w_0\) have ordinary norms at most \(\lambda/\sqrt p\).
Thus (2) gives \(J(v_0,w_0)\le2\lambda/p\).

Project in \(\mathcal H_{-a}\) onto the two kernels of (1).
The resulting \(v,w\) retain the upper norm bounds and each correction is at most \(C\lambda/\sqrt p\) by (3).
Evaluation at \(e\) after \(U^*,V^*\) is continuous on \(\mathcal H_{-a}\) by finite support.
Consequently (6) holds if \(\lambda\le c_0 q_n b_n\) with \(c_0\) small enough.
The bound on \(K\) also gives
\[
          J(v,w)\le 2\lambda/p+2MC\lambda/\sqrt p
                       \le (2+2MC\sqrt k)\lambda/p .
\]
Taking \(c_0\) smaller proves the first implication.
For the second, the negative logarithm of the increasing quantile of \(|A|\), cut off below by zero, on \([q_n,2q_n]\) is bounded by the negative logarithm of the threshold in (7).
Sum with (5), using \(\sum_n n q_n<\infty\).
The rest of the quantile interval is harmless by injectivity.
Now apply [C2144 (16)–(17)](Yin_C_A2144_v1.md#the-two-parameters-and-the-uniformity-still-needed).

### How to check a proposed lower estimate

For any finite list in (2) with compact \(K\), compress each \(K\) to the radius \(m\) square.
Use fields on that ball of weighted norm at most \(M\), impose (6) once the column supports fit, and impose the equations of (1) only on the radius \(m-r\) ball.
Every exact pair restricts to such a pair.
Hence the infimum of the finite maximum of absolute pairings, less \(M^2\) times the largest discarded operator norm, is a lower bound for \(\theta_n\) after capping at one.
For fixed \(n\) and list, the finite infima converge to the infimum on the whole space for that list.
Indeed a diagonal subsequence of near minimizers, extended by zero, converges weakly in the weighted spaces and coordinatewise.
Finite propagation gives (1) and the root constraints in the limit.
Compactness of each \(K\) gives convergence of the pairings.
An empty limiting feasible set forces eventual emptiness by the same argument.
Positive separation by an arbitrary family of compact \(K\)'s can also be witnessed up to any strict loss by a finite subfamily, using weak compactness and the open cover by strict inequalities.
These are finite tests of each proposed threshold with certified tail errors.
No bound on the radius or the number of pairs needed as \(n\) grows follows.

Another sufficient condition concerns the compression of rank one operators.
Let \(P_R,P_L\) be the ordinary orthogonal projections onto the images under \(D^{-1}\) of the two solution spaces in (1), respectively.
For each \(i,j\) seek an approximation to
\[
              P_L D\, |V\delta_{e,i}\rangle\langle U\delta_{e,j}|\,D P_R
                 \quad\text{by}\quad
              \sum_\ell z_\ell P_L K_\ell P_R .                       \tag{8}
\]
Use operator error at most \(c^2 b_n^2/(2kM^2)\) and \(\sum_\ell |z_\ell|\le L_n\), \(L_n\ge1\).
Then \(\theta_n\ge c^2 b_n^2/(2kL_n)\).
Indeed (6) gives a pair of components whose product in modulus is at least \(c^2 b_n^2/k\), and the compression error costs at most half of this.
Thus \(\sum_n q_n\log L_n<\infty\) suffices.
With \(b_n\ge c_1 2^{-dn}\) this permits \(L_n\) as large as \(\exp(C_1 n^h)\) for any fixed \(h>0\).

### What goes wrong for a Gram matrix

Take \(A=B^*B\) for any injective square matrix \(B\) of finite propagation over the group algebra.
Suppose the tests have a bounded intermediate operator \(F\) such that
\[
          D(BL-FB)D,\qquad D(B^*F-RB^*)D
                    \quad\text{are bounded}.                          \tag{9}
\]
This includes all the angular multipliers above with \(L=R=F\), their translates on either side by right translations and their finite linear combinations.
In fact every \(v,w\in\ker_{\mathcal H_{-a}}B\) has zero pairing.
Expand
\[
        AL-RA=B^*(BL-FB)+(B^*F-RB^*)B .
\]
The two middle differences in (9) map \(\mathcal H_{-a}\) continuously into \(\mathcal H_a\), so the identity extends by density and the two terms pair to zero by \(Bw=0\) and \(Bv=0\), respectively.

With (9), even positivity of \(\theta_n\) for arbitrarily large \(n\) forces one of the factorizations
\[
                  U=B^*Z\quad\text{or}\quad V=B^*Z                   \tag{10}
\]
with \(Z\) a bounded convolution matrix having exponentially decreasing coefficients in square norm.
First suppose \(b_n\to0\).
If both evaluations in (6) are nonzero somewhere on \(\ker_{\mathcal H_{-a}}B\), take those two fields separately and rescale to the norm bounds.
They pass (6) for all large \(n\), yet their pairing vanishes.
If the evaluation for \(U\) vanishes there, each \(D U\delta_{e,j}\) belongs to the closure of \(DB^*\xi\) for finite \(\xi\), by the orthogonality in (3).
By C2144 (2) the approximating preimages are Cauchy in \(\mathcal H_\beta\).
Their limits give the columns of \(Z\), whose translates define a bounded convolution by [C1162 (5)](Yin_C_A1162_v1.md#summing-a-kernel-over-orbits).
The case of \(V\) is identical.

If \(b_*=\limsup b_n>0\), both \(|U^*|,|V^*|\) are bounded below by \(b_*\) by (5) and faithfulness.
When \(B\) has no lower bound, (11) below gives separate solutions of \(Bv=Bw=0\) satisfying the upper norm bounds in (6) and both evaluations at least \(b_*/\sqrt k\).
They pass (6) for all large \(n\), contradicting positivity.
If \(B\) is bounded below, \(B^*\) has a bounded inverse by polar decomposition.
The inverse has exponentially decreasing coefficients by expanding \((B^*B)^{-1}\) as a geometric series in \(I-B^*B/\|B\|^2\) and multiplying by \(B\) on the left.
Indeed the terms have linearly growing propagation and geometrically decreasing norm.
Thus (10) holds for both choices.

The price in (10) is decisive.
For instance \(UU^*\le\|Z\|^2 B^*B\) would give determinant class of \(B\) directly by comparing low spectral dimensions.
Indeed the low space \(|B|\le x\) projects injectively onto \(|U^*|\le\|Z\|x\) by the displayed form inequality.
Thus lower estimates using only these angular tests on the Gram input have to supply an independent factor with enough control to resolve the original logarithm.
For the identity choice of both \(U,V\), a nonzero solution with nonzero root cannot be excluded whenever \(B\) is not bounded below, as shown next.

### Even unrestricted bounded tests can miss a square

Let \(H\ge0\) be injective of finite propagation in \(M_k(\mathbb CG)\), with \(0\) in its spectrum.
There is a field \(v\) satisfying
\[
         Hv=0,\qquad \|v(e)\|\ge 1/\sqrt k,\qquad
         \|\mathbf1_{\{|x|=m\}}v\|_2\le C_0(1+m),\qquad
         \|v\|_{-a}\le M .                                          \tag{11}
\]
Use the construction of \(v_0\) in (7) for \(H\) and \(U=I\) at \(\lambda\downarrow0\).
The projections have positive trace by faithfulness, and the sphere bound follows before summing in (4).
Even when \(\lambda/\sqrt p\) is large, each individual output entry of \(Hv_0\) is \(O(\lambda)\).
Indeed each row of \(H P\) has ordinary norm at most \(\|HP\|_{2,\tau}\le\lambda\sqrt p\) by equivariance, where \(\|T\|_{2,\tau}^2=\tau(T^*T)\).
Take a coordinatewise convergent subsequence and use finite propagation.
The same construction works for a general injective \(B\) with no lower bound, using the cuts of \(|B|\) and the rows of \(BP\).
For a prescribed \(U\) with \(|U^*|\ge b_*>0\) we may replace the lower bound on \(\|v(e)\|\) by \(\|(U^*v)(e)\|\ge b_*/\sqrt k\).
Indeed choose the maximizing column of \(U\) as in the proof of (7), now using \(\tau(P UU^*)\ge b_*^2 p\).
The sphere and residual bounds use only \(v_0\in\operatorname{ran}P\) and \(\|v_0\|_2=1/\sqrt p\).

For \(A=H^2\) **every** pair (2), even without compactness of \(K\) or (9), has zero pairing on any two \(H\)-solutions whose ordinary norms on the radius \(m\) spheres are \(O((1+m)^\sigma)\) for some \(1\le\sigma<3/2\).
In particular (11) gives such solutions with \(\sigma=1\).
For this argument rescale \(H\) to have norm at most one, which only multiplies the commutator by a fixed scalar.
There are polynomials \(p_N\) of degree at most \(2N\) with
\[
       p_N(0)=1,\qquad 0\le p_N(x)\le 1,\qquad
       x^2 p_N(x)\le N^{-4}\quad(0\le x\le1).
\]
Indeed for \(x=\sin^2(\theta/2)\) take
\[
                 p_N(x)=\left|N^{-1}\sum_{j=0}^{N-1}
                                      e^{ij\theta}\right|^4 .
\]
It is an even trigonometric polynomial, hence a polynomial in \(1-2x\), and the bounds follow from the triangle inequality and the geometric sum.
For an integer propagation bound \(r\ge1\) on \(H\), define
\[
                 v_N=p_N(H)\mathbf1_{\{|x|\le4Nr\}}v .
\]
Its ordinary norm is \(O(N^{\sigma+1/2})\) by the sphere bound, and \(\|H^2v_N\|_2=O(N^{\sigma-7/2})\).
It agrees with \(v\) on the radius \(2Nr\) ball by propagation, since \(p_N(H)v=v\) pointwise.
Hence \(v_N\to v\) in \(\mathcal H_{-a}\) by exponential weighting outside that ball.
Use the same construction for \(w\).
Then
\[
       |\langle w_N,(H^2 L-RH^2)v_N\rangle|=O(N^{2\sigma-3}) .
\]
Taking the limit by (2) proves the vanishing.
In particular (6) with \(U=V=I\) has \(\theta_n=0\) even if all the bounded tests are used, and the same argument with (11) excludes \(b_*>0\) for positivity at arbitrarily large \(n\).
The obstruction applies to every such \(H\) with integral coefficients, on the given group.

There is a necessary approximation condition also for \(b_n\to0\).
For \(1\le\sigma<3/2\) give columns the norm
\[
        \|u\|_{(\sigma)}
            =\sum_{m\ge0}(1+m)^\sigma
                        \|\mathbf1_{\{|x|=m\}}u\|_2 .
\]
If \(\theta_n>0\) for arbitrarily large \(n\), either every column at the identity of \(U\) or every such column of \(V\) belongs to the closure of \(H\) applied to finite columns in this norm.
Indeed a column outside the closure has a continuous separating functional by Hahn–Banach.
Restriction to each sphere represents the functional by a field of the indicated sphere growth, and annihilation of the image of finite columns gives the equation \(Hv=0\).
The selected column pairs nontrivially with this field.
If a column on each side fails the closure condition, take these two solutions and rescale to (6), contradicting the vanishing just proved.
One of \(U,V\) works simultaneously for every \(1\le\sigma<3/2\), by taking a subsequence as \(\sigma\uparrow3/2\) and using monotonicity of the norms.
By the shell bound of C1162 (4) this implies approximation of that matrix by \(H Z\) in operator norm for finite convolution matrices \(Z\).
The argument does not bound \(\|Z\|\), so this necessary condition alone does not give (10).

### Why changing the evaluated columns can matter

As a boundary check on the obstruction, put \(D_0=I-S\) on an infinite cyclic axis with \(S\delta_j=\delta_{j+1}\) and \(A=D_0^d\), \(d\ge1\).
Use \(f=\mathbf1_{[0,\infty)}\) on that orbit and zero on any other orbits.
Then \([D_0,f]=|\delta_0\rangle\langle\delta_{-1}|\).
Take \(L=R=D_0^{d-1} f\) before a constant normalization.
The commutator is finite rank with finitely supported entries, and
\[
       [A,L]=\sum_{j=0}^{d-1}
           D_0^{d-1+j}[D_0,f]D_0^{d-1-j}.
\]
For a pair in (1), the terms \(j\ge1\) vanish against \(w\), since \((D_0^*)^d w=0\).
The remaining term gives, in absolute value,
\[
          |((D_0^*)^{d-1}w)(0)|\,|(D_0^{d-1}v)(0)| ,
\]
using constancy of \(D_0^{d-1}v\) along the axis.
Thus \(U=(D_0^*)^{d-1}\), \(V=D_0^{d-1}\) suffice with \(\theta_n\ge c_d b_n^2\).
Here (5) with \(b_n\ge c'_d 2^{-(d-1)n}\) follows by the same circle estimate as in [C2144 (21)](Yin_C_A2144_v1.md#no-common-power-estimate-from-the-regularizing-block).
This only checks that the fixed-input test can accommodate vanishing of high order.

### Adding the amount of mass on a ball

The unrestricted test (6) forgets part of the information on a low spectral vector.
There is a stronger sufficient criterion which can avoid the obstruction (11).
Choose positive integers \(m_n\) such that \(\sum_n q_n m_n<\infty\).
In addition to (1) and (6) require
\[
        \|\mathbf1_{B_{m_n}}v\|_2,\ \|\mathbf1_{B_{m_n}}w\|_2
                         \le 2/\sqrt{q_n},                          \tag{12}
\]
where \(B_m\) is the radius \(m\) ball about the identity.
Denote the corresponding capped infimum by \(\theta_n'\).
Then
\[
        \sum_{n\ge n_0}q_n\log(1/\theta_n')<\infty
           \quad\Longrightarrow\quad
        \sup_{0<t\le\alpha/2}\int_0^\infty e^{-2s}|X_s(t)|_t^2\,ds
                        <\infty .                                    \tag{13}
\]
Indeed in (7) replace the threshold by \(c_0 q_n\min(b_n,\theta_n',e^{-a m_n})\).
The original fields \(v_0,w_0\) have ordinary norm at most \(1/\sqrt{q_n}\).
The two corrections on this ball have ordinary norms at most \(Ce^{a m_n}\lambda/\sqrt p\), each at most \(1/\sqrt{q_n}\) on taking \(c_0\) small.
The rest of the proof is unchanged, with the added logarithmic cost at most \(a\sum_n q_n m_n\).
The finite test above works starting at radii at least \(m_n\).
The factorization obstruction (10) was proved for (6) alone.
With (12) one has to test how fast the norms of the obstructing fields grow on balls.

### Two series computed from rational systems on balls

The mass restriction also leads to a comparison in both directions using only rational linear systems on the original integer input.
Choose an integer propagation bound \(r\ge1\) on \(A\).
For \(m>r\) let
\[
     d_m(B)=
       \sup\{\|v(e)\|^2:\ \operatorname{supp}v\subset B_m,\ \|v\|_2\le1,\
                      Bv=0\text{ on } B_{m-r}\},\qquad B=A,A^* .
\]
One can replace \(d_m(B)\) by the trace of the root block of the orthogonal projection onto this finite null space, between \(d_m(B)\) and \(k d_m(B)\).
For integral coefficients the projection is rational by choosing an independent list of the constraint rows and inverting its ordinary Gram matrix.
If the list is empty use the identity.
Let \(d_m^-,d_m^+\) denote the smaller and the larger of the two values.
Both are decreasing in the weak sense by restriction of solutions.
For \(B=A,A^*\) and \(j=1,\ldots,k\) minimize
\[
                \|\delta_{e,j}-B^*\xi\|_2
                    \quad(\operatorname{supp}\xi\subset B_{m-r}).
\]
The minimizer is unique by injectivity and has rational entries for integral inputs.
Let \(C_m\) be the largest of the norms of these minimizers through radius \(m\), including both matrices.
Set \(\ell_m=\log(m(1+C_m))\).
The following comparisons concern the actual logarithm of \(|A|\), or equivalently the uniform integral in (13).
\[
 \begin{split}
   &\ell_m=o(m),\\
   &\sum_{m>r}\frac{d_m^+}{m}
       \ \le C_2\big(1+\tau\log^- |A|\big),\\
   &\tau\log^-|A|
       \ \le C_3+ 2k\sum_{m>r}d_m^-(\ell_{m+1}-\ell_m).
                                                                    \tag{14}
 \end{split}
\]
Here the constants are finite and may depend on \(A\) and the marked group.
Replacing \(d_m^\pm\) by the corresponding root traces in convergence tests changes at most a factor \(k\).

For the upper bound the residual of each minimizer is exactly the projection of \(\delta_{e,j}\) onto the local solution space.
Indeed that space in the ball is the orthogonal complement of the image of \(B^*\) on vectors supported in \(B_{m-r}\).
The residual norm is at most \(\sqrt{d_m(B)}\), since the norm of evaluation at \(e\) on that space is \(\sqrt{d_m(B)}\).
The image \(B^*\xi\) has norm at most one by orthogonal projection.
[C2144 (2)](Yin_C_A2144_v1.md#the-original-matrix-and-the-graph) gives \(\|\xi\|_2\le C_t e^{tm}\) at every sufficiently small fixed \(t>0\), proving the first line of (14).
Project the residual identity onto \(P=\mathbf1_{[0,\lambda]}(|B|)\) at \(\lambda=e^{-\ell_m}\), so \(\lambda C_m\le1/m\).
Since \(\|PB^*\|\le\lambda\), summing squares over the \(k\) coordinates gives
\[
     \tau\mathbf1_{[0,e^{-\ell_m}]}(|A|)
          \le 2k(d_m^-+m^{-2}).                                     \tag{15}
\]
Integrate the decreasing mass function over the successive depth intervals \([\ell_m,\ell_{m+1}]\).
The series of \(m^{-2}(\ell_{m+1}-\ell_m)\) is finite by summation by parts since \(\ell_m=O(m)\).

For the lower bound in (14) normalize \(T=B^*B/L^2\) with \(L\ge\max(1,\|A\|)\).
At \(m\ge4r\) take \(N=\lfloor m/(2r)\rfloor\) and the degree \(N-1\) polynomial
\[
           f_N(\sin^2(\theta/2))
                    =\left|N^{-1}\sum_{j=0}^{N-1}e^{ij\theta}\right|^2 .
\]
Every local solution in the definition of \(d_m(B)\) satisfies \((f_N(T)v)(e)=v(e)\).
Indeed \(f_N(0)=1\) and evaluation of \(T^jv\) at the root for \(1\le j<N\) uses only values of \(Bv\) within distance \((2j-1)r\le m-r\).
Use Cauchy–Schwarz against \(f_N(T)\delta_{e,j}\) for each root component and sum.
By the geometric sum estimate,
\[
        d_m(B)\le \tau f_N(T)^2
              \le \int\min\{1,(L/(Nx))^4\}\,d\mu_{|A|}(x).
\]
The right hand side is the same for both choices.
Sum after division by \(m\) and split at \(m=4rL/x\).
The part before the split is bounded by a constant plus \(\log^-x\), and the rest by a constant since \(N\ge m/(4r)\).
This proves (14).

In particular \(\sum_m d_m^-<\infty\) suffices by summation by parts, using \(\ell_m=O(m)\).
If the norms of the indicated minimizers are bounded by a polynomial in the radius, then already \(\sum_m d_m^-/m<\infty\) suffices and is necessary.
Indeed \(\ell_m=O(\log m)\) in this case.
For decreasing \(a_m\ge0\), the partial sums of \(a_m(\ell_{m+1}-\ell_m)\) are then at most a constant times \(1+\sum a_m/m\) when \(a_m\le1\), by summation by parts and the same identity with \(\log m\).
Subexponential division alone does not give that comparison since, for example, abstract data \(d_m^-=d_m^+=1/m\), \(\ell_m=m/\log m\) have a divergent last series in (14) and a finite first series.
No realization of these data by convolution matrices is asserted.
For the cyclic difference the constant solution on the axis gives \(d_m^-\ge1/(2m+1)\), so the crude sufficient test \(\sum d_m^-<\infty\) misses this example.
The pairing test handles that case and its powers.

### A finite obstruction using all cuts at once

The following test of the original \(A\) imposes small pairings and the mass restriction simultaneously.
It only uses data in a finite ball at each radius, with rational constraints for integral inputs.
It gives necessary conditions on a divergent input even when the sufficient estimates in (14) are inconclusive.

Choose a rational \(b>1\) sufficiently close to one that \(2\log b\le\alpha\) and use the visual distance construction in [C1162 (9)](Yin_C_A1162_v1.md#geodesic-cuts-with-many-centers) at exponent \(2\log b\).
At radius \(m>r\) put \(l=\lfloor m/2\rfloor\).
On \(B_l\) take the finite polytope
\[
    0\le f(x)\le 1,\qquad
    |f(x)-f(y)|\le \tfrac12 b^{-2(x|y)_e}
                     \quad(x,y\in B_l,\ x\ne y).
\]
Every such \(f\) extends to the group with the same range and with \(1/2\) replaced by one.
Indeed the path metric of C1162 lies between one half and one times \(b^{-2(x|y)_e}\) for distinct points.
Take the minimum over \(z\in B_l\) of \(f(z)\) plus that distance to \(z\), then cap at one.
Denote the extension by \(\widetilde f\) and use functions as multiplication operators.
Writing \(\chi_l=\mathbf1_{B_l}\), let
\[
       J_f=\chi_l[A,\widetilde f]\chi_l,\qquad
       \|[A,\widetilde f]-J_f\|\le C b^{-2l}.                       \tag{16}
\]
The matrix \(J_f\) only uses the prescribed values.
For an omitted entry \(\max(|x|,|y|)>l\) and \(d(x,y)\le r\) give \((x|y)_e\ge l-r\).
Now use the finite row and column sums of \(A\).

Write \(\rho_g\delta_x=\delta_{xg}\).
For \(z>0\) let \(a_m(z)\) be the largest value of \(\min\{\|v(e)\|^2,\|w(e)\|^2\}\) over the two local unit-ball tests of \(d_m(A),d_m(A^*)\), imposing also
\[
       |\langle \rho_g w,J_f\rho_h v\rangle|
                   \le z\qquad (|g|,|h|\le\lfloor m/4\rfloor)         \tag{17}
\]
for every \(f\) above.
Thus \(0\le a_m(z)\le d_m^-\).
It suffices to test the vertices of the polytope by convexity.
For integral \(A\) and rational \(z\) these are finite inequalities with rational coefficients after squaring and taking real and imaginary parts, since \(2(x|y)_e\) is integral.

For all sufficiently large \(m\),
\[
 \begin{split}
  \tau\mathbf1_{[0,b^{-m}]}(|A|)
       &\le 2k\big(a_m(b^{-l})+b^{-m}\big),\\
  \tau\mathbf1_{[0,e^{-s_m}]}(|A|)
       &\le 2k\big(a_m(m^{-2})+m^{-8}\big),
       \qquad s_m=4\log m+\log(1+N_m),                              \tag{18}
 \end{split}
\]
where \(N_m\) is the larger of the reciprocal minimum norms of \(A,A^*\) on unit vectors supported in \(B_{m-r}\).
In particular \(s_m=o(m)\) by C2144 and it is nondecreasing.

To see this take low cuts \(P,Q\) as in (7) of trace \(p>0\) at depth \(-\log\lambda\).
Choose unit vectors \(v_0,w_0\) in their respective ranges with root norms at least \(\sqrt{p/k}\), by normalizing the largest root columns of the two projections.
Project their restrictions to \(B_m\) onto the two finite local null spaces to obtain \(v,w\).
Each correction in the ball has ordinary norm at most \(\lambda N_m\).
Indeed the equation matrix \(\chi_{m-r}B\chi_m\) has adjoint given by \(B^*\) on the smaller ball, with no truncation of its image by propagation.
Thus all its nonzero singular values are at least \(1/N_m\), and the residual in the smaller ball has norm at most \(\lambda\).
We have
\[
       p\le 2k\big(\min\{\|v(e)\|^2,\|w(e)\|^2\}+(\lambda N_m)^2\big).
\]
On \(v_0,w_0\) the pairing with \([A,\widetilde f]\) after the two right translations has modulus at most \(2\lambda\), since the right translations commute with \(A\) and \(A^*\).
Replacing it by \(J_f\) costs at most \(Cb^{-2l}\).
On the support of \(J_f\) both translated vectors use only entries from \(B_m\).
Consequently the corrections cost at most \(4\|A\|\lambda N_m\) in (17).
For the first line of (18) take \(\lambda=b^{-m}\) and use \(N_m\le C b^{m/4}\) from C2144.
For the second take \(\lambda=e^{-s_m}\), so \(\lambda N_m\le m^{-4}\).
These bounds prove both assertions.

The uniform integral in C2144 (17) follows from convergence of either series
\[
       \sum_{m>r} a_m(b^{-\lfloor m/2\rfloor}),\qquad
       \sum_{m>r} a_m(m^{-2})(s_{m+1}-s_m).                           \tag{19}
\]
This follows by integration on the two depth partitions, with the errors summable as in (14).
In particular a divergent input requires, for every \(\delta>0\), arbitrarily large balls admitting the exact local null equations on both sides, both root norms one, squared norms at most \(m(\log m)^{1+\delta}\) and all the pairings (17) bounded by \(m(\log m)^{1+\delta}b^{-\lfloor m/2\rfloor}\).
Indeed divergence of the first series forces \(a_m(b^{-l})\ge1/(m(\log m)^{1+\delta})\) infinitely often.
Rescale the two fields separately by their root norms.
The fields can change with the radius.

### Simultaneous positivity and all the columns

The necessary condition can retain positive definiteness on the same balls.
In this subsection \(V,W\) denote matrix fields, independently of the choice of evaluated columns in (5).
For any sequence of low cuts with \(\lambda\downarrow0\) and \(p/\lambda\to\infty\), there are two positive definite matrix functions \(V,W\) with
\[
\begin{split}
   &\operatorname{Tr}_k V(e)=\operatorname{Tr}_k W(e)=1,
                      \qquad AV=A^* W=0,\\
   &\Big(\sum_{|x|=j}\|V(x)\|_{\rm HS}^2\Big)^{1/2},
     \ \Big(\sum_{|x|=j}\|W(x)\|_{\rm HS}^2\Big)^{1/2}
                       \le C_0(1+j).
\end{split}
\]
Positive definiteness means positivity of the block kernels \(V(xy^{-1}),W(xy^{-1})\) on every finite set.
Every column of every right translate of \(V\) pairs to zero with every column of every right translate of \(W\) in (2), even allowing noncompact \(K\).
Thus exclusion of this simultaneous pair would give a linear bound on the mass through \(\lambda\).

Indeed let \(E:\mathbb C^k\to\ell^2(G)^k\) insert the root and put \(V_\lambda=PE/p,\ W_\lambda=QE/p\), read as matrix fields.
Equivariance and positivity of the two projections give the positive kernels, with the displayed normalization.
Their full squared Hilbert–Schmidt norms are \(1/p\).
Applying the sphere estimate in (4) to \(P(PE)\) and using \(\|PE\|_{\rm HS}=\sqrt p\) proves the stated sphere bounds before taking any limit.
The same applies to \(Q\).
At each individual site, the row block of \(AP\) has Hilbert–Schmidt norm at most \(\lambda\sqrt p\) by the trace identity in the proof of (11).
Thus the corresponding block of \(AV_\lambda=AP(PE)/p\) has Hilbert–Schmidt norm at most \(\lambda\), and likewise for \(A^*W_\lambda\).
A diagonal subsequence converges coordinatewise and strongly in \(\mathcal H_{-a}\) on all columns by the common sphere bounds.
This proves the equations by finite propagation.
Right translations are bounded on this weighted space, and the absolute pairings in (2) on translated columns are at most \(2\lambda/p\) before the limit, proving the vanishing.

If the logarithm diverges, fix \(\delta>0\) and take arbitrarily large \(m\) with
\[
          \lambda=b^{-m},\qquad p^{-1}\le m(\log m)^{1+\delta}.
\]
Such \(m\) exist by integration on the constant depth steps \(\log b\).
The positive kernels on the ball through radius \(l\) now use entries from \(B_m\) only.
Project the two fields columnwise to the respective exact local solution spaces as in (18).
Their squared norms on the ball stay at most \(m(\log m)^{1+\delta}\), and eventually each matrix field changes in ordinary square norm there by at most \(\lambda N_m/\sqrt p\le b^{-m/2}\).
The pairings (17) on all pairs of corrected columns are bounded by \(m(\log m)^{1+\delta} b^{-l}\) by applying the proof of (18) to the columns multiplied by \(\sqrt p\), each of norm at most one.
Thus one may impose proximity to positive definite arrays in addition to the equations, with exponentially small error in the entries.
Exact positivity of the corrected arrays is not asserted.

### When all the finite pairings are small automatically

For \(A=B^*B\) take the propagation bounds \(r_B\ge1\) for \(B\) and \(r=2r_B\) for \(A\).
In \(d_m(B)\) use \(r_B\).
Then for large \(m\),
\[
                    a_m(b^{-l})\ \ge\ d_m(B).                       \tag{20}
\]
Indeed take both fields equal to a maximizing local solution for \(B\).
It solves the local equation for \(A\) through \(m-r\).
After either translation \(B\rho_g v\) vanishes through \(m-r_B-\lfloor m/4\rfloor\), hence on \(B_l\) for all large \(m\).
Expand
\[
        [A,\widetilde f]=B^*[B,\widetilde f]+[B^*,\widetilde f]B .
\]
In the first pairing, \(B\rho_g w\) kills the part of \([B,\widetilde f]\) compressed to \(B_l\).
In the second pairing, \(B\rho_h v\) kills the compressed part of \([B^*,\widetilde f]\).
All remaining terms, including the passage to \(J_f\), cost \(O(b^{-2l})\) by (16) with the three matrices.
This proves (20) for every \(f,g,h\) simultaneously.

The polynomial tolerance in the second series of (19) has a different obstruction.
For \(A=H^d\), \(H\) positive of finite propagation and \(d\ge1\) an integer, every pair of local solutions of norm at most one already satisfies
\[
         |\langle \rho_g w,J_f\rho_h v\rangle|
                   \le C_d m^{-2d}                                  \tag{21}
\]
for all the tests in (17), where the constant may also depend on \(H,b\).
In particular \(a_m(m^{-2})=d_m^-\) for all sufficiently large \(m\) when \(d\ge2\).

To prove (21), normalize \(H\) by a positive constant to have norm at most one, keeping track of the resulting fixed scalar in \(A\).
Use \(f_N\) from the proof of (14) and put \(g_N(x)=1-(1-f_N(x)^d)^d\).
Then \(g_N-1\) is divisible by \(x^d\), the degree is at most \(d^2(N-1)\), and on \([0,1]\)
\[
        0\le g_N\le1,\qquad
        x^d g_N(x)\le d (x f_N(x))^d\le dN^{-2d}.
\]
Take \(N\) proportional to \(m\) with \(d^2 N\) times a positive propagation bound on \(H\) at most \(m/8\).
The vector \(g_N(H)v\) agrees with \(v\) on \(B_{\lfloor 3m/4\rfloor}\) for large \(m\), since their difference is a polynomial of propagation at most \(m/8\) applied to \(H^d v\), which vanishes through \(m-r\).
The new vector has norm at most one and its image under \(A\) has norm \(O(N^{-2d})\).
The same holds for \(w\).
Thus the pairing with \(J_f\) is unchanged after these replacements, even with both translations in (17).
Use the full commutator on the new vectors and pay the error in (16) to obtain (21).
For any proposed fixed polynomial tolerance one can take \(d\) large enough for it to have no effect on the two local null spaces.
Even for such inputs the dependence on the cost \(N_m\) in (18) can be useful.

The two depth partitions distinguish the cost of a small commutator from the cost of solving the local equations.
For \(A=I-S\) on \(\mathbb Z\) with the usual generator, use \(f=\mathbf1_{[0,\infty)}/2\) in (17).
The local equations give \(v(-1)=v(0)\), so \(a_m(z)\le2z\) for large \(m\).
For its square take \(v=w=(2m+1)^{-1/2}\mathbf1_{B_m}\).
These satisfy both local equations, and both translates in (17) remain constant on \(B_l\).
The sum of the entries of \(J_f\) equals
\[
           f(-l+1)-f(-l)+f(l)-f(l-1)
\]
by telescoping the two shifts.
Its modulus is at most \(b^{-2(l-1)}\).
Hence \(a_m(b^{-l})\ge1/(2m+1)\) eventually and the first series fails.
For the second, \(N_m=O(m^2)\) by summing first differences from an endpoint twice and using Cauchy–Schwarz on the interval.
The local equations make \(v,w\) affine on the central interval of radius \(m-2\), giving \(d_m^-\le C/m\) by averaging on that interval.
The second series converges by summation by parts since \(s_m=O(\log m)\).

### The extra condition can eliminate the obstruction for squares

To check that (12) matters even with no change of evaluated columns, take the integral \(H=6I-T\) on the free group of rank five with its usual generators, where \(T\) is the sum of the ten translations by generators and their inverses.
Use \(A=H^2\).
The adjacency quadratic form is bounded above by \(6\|v\|^2\) by orienting the tree toward a fixed end and using
\(2|v(x)v(y)|\le |v(x)|^2/3+3|v(y)|^2\)
for parent \(x\) and child \(y\).
Each vertex is parent nine times and child once.
Equality for a nonzero square summable vector is impossible since equality down every branch preserves the sum of squares in every generation of descendants.
Radial vectors \(3^{-|x|}\mathbf1_{\{|x|\le m\}}\) have squared norm of order \(m\) and image under \(H\) of bounded norm, since the interior recurrence is exact except at the root.
Thus (11) applies and the unrestricted test fails for \(U=V=I\).

Nevertheless \(d_m(H^2)=O(m^{-3})\).
Average any local solution on the spheres and denote its averages by \(3^{-j}P_j\).
The radial averaging commutes with adjacency at interior vertices by counting the parents and children on each level.
On positive levels \(H\) acts on \(P\) by \(3(2P_j-P_{j-1}-P_{j+1})\) in the same normalization.
At the root it acts by \(6P_0-(10/3)P_1\).
Thus \(H^2v=0\) on \(B_{m-2}\) gives zero fourth differences of \(P\) through index \(m\), so \(P_j=a_0+a_1 j+a_2j^2+a_3j^3\).
The root equation for \(H^2\) gives
\[
        6\big(6a_0-(10/3)P_1\big)
               -(10/3)\,3(2P_1-P_0-P_2)=0 .
\]
The coefficient of \(a_0\) is nonzero, hence \(|a_0|\le C\sum_{i=1}^3 |a_i|\).
The sum of \(|P_j|^2\) from \(0\) through \(m\) is bounded below by \(c' m\sum_{i=0}^3m^{2i}|a_i|^2\), since the discrete Gram matrices of the monomials at \(j/m\), divided by \(m\), converge to their positive definite integral Gram matrix on \([0,1]\).
The sum is at most \(\|v\|^2\) by spherical averaging and the sphere counts \(10\cdot9^{j-1}\) for \(j>0\).
This proves the bound.
At \(m_n=\lceil q_n^{-1/2}\rceil\), (12) now precludes (6) for all large \(n\) with \(b_n=1\).
This distinguishes the combined test from the obstructed one without inferring any regularity of all groups from the tree.

### Remaining issue and search scope

For the original \(A\), an unresolved step is to bound the cost in (13) with independently controlled \(U,V\), or to force convergence in (19) when the sufficient series of (14) is uncontrolled.
In particular, applying ordinary angular multipliers to a Gram matrix can require (10) before the estimate yields anything.
Equations (20) and (21) isolate the losses in the finite tests even when every cut is used.
The next discriminating case is the original factor before squaring, when the local masses fail to be summable and the costs of the local equations have no polynomial bound.
In that case one can try to exclude the simultaneous positive arrays at the required radii using the actual coefficient relations.
The proof of the conditional implication used finite propagation and geometry throughout.
Integrality by itself supplied no bound on the cost of the cut operators.

On 30 December 2026 UTC the parallel investigation checked the local work on the two weights, including [C2146](Yin_C_A2146_v1.md#the-estimates) on division modulo a kernel, the [matching comparison C2143 (3)](Yin_C_A2143_v1.md#statement), and the [weighted commutator obstruction C1352](Yin_C_A1352_v1.md#the-weighted-pairing).
The new test uses exact solutions in a negatively weighted space and bounded pairings between the two solution spaces.
It does not estimate a scalar compression of an optimal image projection.
The parallel investigation also searched for determinant class and Novikov–Shubin estimates on word-hyperbolic groups and for angular commutators, growth of generalized eigenfunctions and Wronskian pairings.
The results at discovery depth included [Bunina, Miasnikov and Muliarchyk](../audits/literature/BMM26/Yin_U001.md#bmm26-u001) on rank and an abstract for [Bordenave on logarithmic regularity](https://arxiv.org/abs/2606.03006) under a geometric condition.
No direct bound for (7) or (19) was found in that search, and the hypotheses and proof of the latter lead were not checked.
No new external theorem was used.

## Current assessment

[Selected decision](#decision-reviewed-local-solutions)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T11:31 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All sufficient and necessary conditions for an injective input including (7), (10)–(11), (13)–(15), (18)–(21), simultaneous positivity and the examples. |
| argument | [Argument](#argument) | The weighted estimates, compactness, reciprocal minimum norms, finite polynomials, sphere bounds and both calculations on an axis and the tree. |
| dependency | [C2144](Yin_C_A2144_v1.md#decision-reviewed-weighted-division) | Weighted division (2), optimal integral and limits (16)–(17), and the elementary circle estimate used in (21) there. |
| dependency | [C1162](Yin_C_A1162_v1.md#decision-reviewed-projection-tests) | Shell estimates (4)–(5), metric and angular cuts (9). |

### Decision reviewed-local-solutions

| Field | Value |
| --- | --- |
| date | 2026-12-30T11:37 |
| status | proved |
| reason | I accept the bounds at a fixed weight, the finite ball tests and the examples. The outer product in (8) uses the weighted finite columns, and the spectral comparison after (10) uses the injective projection on the low space. Neither series has been bounded in general. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All sufficient and necessary conditions for an injective input including (7), (10)–(11), (13)–(15), (18)–(21), simultaneous positivity and the examples. |
| argument | [Argument](#argument) | The weighted estimates, compactness, reciprocal minimum norms, finite polynomials, sphere bounds and both calculations on an axis and the tree. |
| dependency | [C2144](Yin_C_A2144_v1.md#decision-reviewed-weighted-division) | Weighted division (2), optimal integral and limits (16)–(17), and the elementary circle estimate used in (21) there. |
| dependency | [C1162](Yin_C_A1162_v1.md#decision-reviewed-projection-tests) | Shell estimates (4)–(5), metric and angular cuts (9). |
| review | [R2517](../audits/reviews/Yin_R_A2517_v1.md#finding) | Independent check of both local equations, the root and pairing tests with their errors, necessary conditions, examples and direct uses of the project estimates. |
