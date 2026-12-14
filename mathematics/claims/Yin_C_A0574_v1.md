---
author: Yin
---

# Recovering the positive singular values from Fourier coefficients of partial isometries

A delegated researcher for Yin developed this project deduction on 14 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract), [S23](../strategies/Yin_S_A0023.md#route), [S25](../strategies/Yin_S_A0025.md#route) and [S24](../strategies/Yin_S_A0024.md#route).
Starting with the [distance test of C573](Yin_C_A0573_v1.md#distances-and-logarithmic-losses), we asked for a converse allowing a small contribution from nearby words.
For a positive matrix a single trace at the identity suffices in the original group.
One infinite cyclic factor lets us use the entire coefficient at the identity or even the largest coefficient over the group.
The proof also gives a restriction on the input labels of general systems with auxiliary variables.

## Statement

### Traces and the Fourier tests

Use left convolution of discrete groups, the canonical trace \(\tau\) on their von Neumann algebras and its unnormalized matrix extension \(\operatorname{tr}\).
Let \(\mu_T^+\) denote the trace spectral measure of \(|T|\) restricted to \((0,\infty)\) for any bounded rectangular matrix \(T\).
Write
\[
 \begin{split}
 b_T(t)&=\mu_T^+((0,t]),\qquad
 I_T(t)=\int_{(0,\infty)}(t-s)_+\,d\mu_T^+(s)=\int_0^t b_T(u)\,du,\\
 L(T)&=\int_{(0,\infty)}\log^-(s)\,d\mu_T^+(s),\qquad
 \log^-(s)=\max(0,-\log s)\quad(s>0).
 \end{split}                                                                    \tag{1}
\]
Here \(t\ge0\), \(v_+=\max(v,0)\), and \(L(T)\) is allowed to be infinite.

Let \(G\le J\).
For a bounded \(b\)-by-\(a\) matrix \(B\) over \(\mathcal N(J)\) and \(S\subseteq J\), put
\[
 \begin{split}
 \Phi_S(B)&=\sup\{|\operatorname{tr}(B^*W)|:\ \|W\|\le1,\ \operatorname{supp} W\subseteq S\},\\
 h_1(B)&=\sup_{g\in J}\|\widehat B(g)\|_1,\qquad
 \widehat B(g)_{ij}=\tau(g^{-1}B_{ij}).
 \end{split}                                                                    \tag{2}
\]
Here \(W\) is over \(\mathcal N(J)\) with the same size as \(B\), the support is the set of nonzero coefficient matrices and \(\|\cdot\|_1\) denotes the trace norm, including on ordinary complex matrices.
The supremum permits infinite support in \(S\).
The height \(h_1\) agrees in the scalar case with [Ioana, Popa and Vaes, (3.1)](../literature/pdf/IPV13.pdf#page=10).
In particular \(\Phi_{\{e\}}(B)=\|\widehat B(e)\|_1\), and \(\Phi_G(B)=\|E_G B\|_1\) for the trace-preserving restriction of Fourier coefficients to \(G\).

### An upper bound for systems

Fix
\[
           D_x P+D_yY+D_z Z=0,\qquad Y^*Y=P,\qquad T=[D_y\ D_z],                 \tag{3}
\]
where \(D_y,D_z\) have entries in \(\mathbb C G\), \(D_x\) has entries in \(\mathbb C J\), and \(P\) is a projection in \(M_a(\mathcal N(J))\).
The input and output blocks have \(a,b\) columns, \(Y\in M_{b,a}(\mathcal N(J))\), and \(Z\) may have arbitrary entries in the affiliated ring of \(\mathcal N(J)\).
The auxiliary block may have zero columns.
Require minimality, meaning \(Y^*y=0\) whenever \(D_y y+D_z z=0\) on affiliated columns.
Take \(\kappa>0\) with \(\|D_x\|\le\kappa\).
Let \(S\) be any union of right \(G\)-cosets containing the support of \(D_x\).
For \(p\le P\) a projection put
\[
                            m(p)=\kappa\Phi_S(Yp).
\]
Use the following two quantities for this and other nonnegative tests \(m\), with \(m(0)=0\),
\[
 \begin{split}
 \mathcal R_m(t)&=\sup_{p\le P}\bigl(t\operatorname{tr}p-m(p)\bigr),\\
 \mathcal L_m&=\sup_{\{p_i\}}\sum_i\theta_i
                            \log^-\!\bigl(m(p_i)/\theta_i\bigr),
                   \qquad \theta_i=\operatorname{tr}p_i .
 \end{split}                                                                    \tag{4}
\]
The second supremum uses finite families of mutually orthogonal nonzero subprojections of \(P\), including the empty family.
We can equivalently allow countable families.
All tests used in (4) are strictly positive on nonzero projections in their stated setting.

Then
\[
                    \mathcal R_m(t)\le I_T(t),\qquad
                    \mathcal L_m\le L(T).                                        \tag{5}
\]
For every fixed \(T\in M_{m_0,k}(\mathbb C G)\) both bounds can be equalities for one solution, simultaneously for all \(t\).
Use \(J=G\times\mathbb Z\), \(S=G\), \(\kappa\ge\max(1,\|T\|)\), and the equations
\[
                     TY=\kappa P_{\rm low},\qquad
                     Y^*Y=P,\qquad s(|T|)Y=Y,                                   \tag{6}
\]
where \(a=k+m_0\), \(b=k\), \(P_{\rm low}\) denotes the last \(m_0\) rows of \(P\), and \(s\) denotes the support projection.
Thus \(D_x=-\kappa[0\ I_{m_0}]\) and the last condition is exactly minimality.
For integral \(T\) one may take \(\kappa\) integral.

### A positive matrix and the coefficient at the identity

Let \(T\in M_{k,m_1}(\mathbb C G)\) be arbitrary and now apply (6) to \(A=T^*T\), with \(a=2m_1\), \(b=m_1\) and \(\kappa\ge\max(1,\|A\|)\).
For \(B=Yp\), write \(B_{\rm last}\) for its last \(m_1\) columns and \(\operatorname{Tr}\) for the ordinary matrix trace.
For every solution and every overgroup \(J\), the following four tests satisfy (5) with \(A\) in place of \(T\).
\[
 \begin{split}
 m_{\rm tr}(p)&=\kappa\operatorname{Tr}\widehat{B_{\rm last}}(e),\\
 m_e(p)&=\kappa\|\widehat B(e)\|_1,\qquad
 m_h(p)=\kappa h_1(B),\qquad
 m_G(p)=\kappa\Phi_G(B).
 \end{split}                                                                    \tag{7}
\]
The first quantity is real and nonnegative.
Already with \(J=G\) there is a solution attaining both equalities for \(m_{\rm tr}\).
With \(J=G\times\mathbb Z\) there is a single solution attaining for all four tests
\[
                     \mathcal R_m(t)=I_A(t)\quad(t\ge0),\qquad
                     \mathcal L_m=L(A)=2L(T).                                   \tag{8}
\]
For this solution one countable family suffices to witness divergence when \(L(T)=\infty\).

There is also a version with prescribed radii.
Use any fixed finite tuple of marked elements in \(G\) and adjoin the generator of the new cyclic factor to it.
Write \(\mathcal B(R)\) for the resulting word ball of radius \(R\) in \(J\).
Fix any finite-valued nonincreasing function \(R:(0,1]\to[0,\infty)\).
The same solution in (8) can be chosen so that
\[
      2L(T)=
      \sup\left\{\sum_i\theta_i\log(1/\epsilon_i):
        \ \kappa\max\bigl(h_1(Yp_i),\Phi_{\mathcal B(R(\epsilon_i))}(Yp_i)\bigr)
                           \le\theta_i\epsilon_i,\quad 0<\epsilon_i\le1\right\}. \tag{9}
\]
Here the families are as in (4), with one allowance \(\epsilon_i\) for each index.
Either of the two bounds inside the maximum suffices on its own for the same equality.
For instance \(R(\epsilon)=1/\epsilon\) gives a weighted sum of logarithms of radii, with allowance \(\theta_i/(\kappa R)\) in the ball of radius \(R\ge1\).
Taking \(R(\epsilon)=\exp(1/\epsilon)\) gives the weight \(\log\log R\) and allowance \(\theta_i/(\kappa\log R)\) for \(R\ge e\).

The partial isometries constructed below use spectral calculus.
The proof gives no finite-support or regular-closure assertion for them.
For integral \(T\) one can keep the linear equations integral by choosing integer \(\kappa\).
In (6) the support condition simply requires \(Y=T^*Z'\) for some affiliated matrix \(Z'\), by inversion on the support.
The projection and partial isometry requirements remain conditions on the solutions.

### What these tests decide

For a fixed \(G\), individual determinant class for integral matrices over \(G\) is equivalent to finiteness of the sums in (4) for \(m_{\rm tr}\) on every countable family for every solution of (6) over \(G\) with a positive integral Gram matrix.
It is also equivalent to the corresponding assertion with any one of the other tests of (7), or (9), in the single prescribed extension \(G\times\mathbb Z\), always using matrices from \(G\).
Equivalently one can require a finite upper bound for the logarithmic sums for each fixed matrix and test over all its solutions, with \(\kappa\) fixed as above.
The [conclusions for varying evaluations](#fixed-and-varying-groups) distinguish the extra transfer needed if the group changes.
The [coset test](#input-cosets-and-diagonal-lists) also applies without the special form (6).

## Argument

### Pairings and the range projection

Compression of a scalar operator in \(\mathcal N(J)\) to \(\ell^2(G)\) commutes with the right translations of \(G\).
Its coefficients are precisely the original coefficients on \(G\).
This gives \(E_G\) entrywise and preserves the trace.
For \(W\) supported in \(G\), the trace pairing in (2) equals that with \(E_G B\) by orthogonality of group elements.
The supremum is the trace norm by polar decomposition, taking the polar partial isometry for equality.
For the singleton \(\{g\}\) the same argument with the matrix coefficient at \(g\) gives \(\Phi_{\{g\}}(B)=\|\widehat B(g)\|_1\).
In particular \(h_1(B)\le\|B\|_1\).
The trace conventions give \(\|Yp\|_1=\operatorname{tr}p\).

In (3) let \(E=\pi_{\ker D_z^*}\), \(E D_y=U A_0\) the polar decomposition, and \(A_0=|E D_y|\).
The last two operators belong to the matrix spaces over \(\mathcal N(G)\).
By inversion of \(D_z\) on supports in the affiliated ring, the admissible outputs at zero input form the kernel module of \(E D_y\).
Hence \(s(A_0)Y=Y\).
Also
\[
       b_{A_0}(t)\le b_T(t),\qquad A_0Y=W P,\qquad
                   W=-U^* E D_x,\qquad \|W\|\le\kappa .                         \tag{10}
\]
For the inequality restrict \(T^*\) to the range of \(E\).
It acts there as the column with blocks \(D_y^*\) and zero.
The restricted singular subspace for \([0,t]\) has trivial intersection with the full singular subspace for \((t,\infty)\) by the norm bounds.
Use the dimension formula and subtract the common kernel, since \(\ker T^*\) lies in the range of \(E\).
The positive singular distribution of the restriction is that of \(D_y^*E\), equal to that of \(A_0\), as in [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails).
The distributions over \(G\) agree with those in \(J\) by right coset decomposition.
The equality for \(A_0Y\) follows by multiplying (3) by \(U^*E\).

The Fourier support of \(W\) is contained in \(S\) since all left multipliers of \(D_x\) are over \(\mathcal N(G)\).
For \(p\le P\), put \(Q_p=YpY^*\).
This projection lies in \(s(A_0)\), has the same trace as \(p\), and different orthogonal \(p\)'s give orthogonal \(Q_p\)'s.
By (10),
\[
             \operatorname{tr}(A_0Q_p)
                =\operatorname{tr}((Yp)^*W)\le \kappa\Phi_S(Yp).                 \tag{11}
\]
Indeed \(Pp=p\) removes the extra \(P\) in the pairing by cyclicity.
The left side is strictly positive for nonzero \(p\).

### From the trace pairings to the logarithm

The following argument applies to any \(m(p)\ge\operatorname{tr}(A_0Q_p)\).
For \(p\le P\) we have
\[
       t\operatorname{tr}p-m(p)\le\operatorname{tr}((tI-A_0)Q_p)
                               \le I_{A_0}(t)\le I_T(t).
\]
For the middle inequality discard the negative part of \(tI-A_0\) inside \(s(A_0)\), and use \(Q_p\le s(A_0)\).
This exclusion of the kernel is essential.
The last inequality follows by integration in (10).
For a finite family take just those \(i\) with \(t\theta_i>m(p_i)\) and sum over their orthogonal \(Q_{p_i}\).
The same argument gives
\[
                  \sum_i\theta_i(t-m(p_i)/\theta_i)_+\le I_T(t).                \tag{12}
\]
The scalar identity
\[
               \log^-(s)=(1-s)_+ +\int_0^1 (t-s)_+\,\frac{dt}{t^2}
                                      \qquad(s>0)                                \tag{13}
\]
follows by integrating from \(s\) to one when \(s<1\).
Apply (12) at one and under the integral, using nonnegativity.
This proves (5), also for countable families by increasing finite sums.

We record the exact case of this argument.
Let \(B_0=|T|\), and suppose a solution admits for every Borel spectral projection \(F'\le s(B_0)\) of \(B_0\) a subprojection \(p(F')\le P\) such that
\[
        \operatorname{tr}p(F')=\operatorname{tr}F',\qquad
        m(p(F'))=\operatorname{tr}(B_0 F'),                                     \tag{14}
\]
preserving orthogonality of the spectral projections.
Taking \(F'=\mathbf 1_{(0,t)}(B_0)\) gives \(\mathcal R_m(t)=I_T(t)\) when the upper bounds just proved hold.
For the logarithm partition \((0,1]\) into the intervals
\((e^{-(j+1)\eta},e^{-j\eta}]\) for \(j\ge0\), with \(\eta>0\).
On each part of positive trace the ratio \(m(p(F'))/\operatorname{tr}F'\) is the mean spectral value on that part.
Its negative logarithm differs from that of each value by at most \(\eta\).
Thus the sum over the parts is at least \(L(T)-\eta\operatorname{tr}s(B_0)\), with infinite sum when \(L(T)=\infty\).
Finite partial sums suffice for the supremum.
This proves equality and the countable witness assertion whenever (14) is available.

### One cyclic extension for a rectangular matrix

For (6) put \(F=s(|T|)\), \(S_0=T/\kappa\), let \(z\) generate the extra cyclic factor and form
\[
       V=\binom{z(F-S_0^*S_0)^{1/2}}{S_0},\qquad
       P=VV^*,\qquad Y=V^*.                                                     \tag{15}
\]
We have \(V^*V=F\), \(VF=V\), so \(P\) is a projection and \(Y^*Y=P\).
Its range projection \(YY^*=F\) gives minimality.
Moreover \(P_{\rm low}=S_0V^*\), as needed in (6).
For any spectral \(F'\le F\), \(p(F')=V F' V^*\) preserves trace and orthogonality.
The first block of \(Yp(F')=F'V^*\) has cyclic exponent \(-1\), so
\[
                          E_G(Yp(F'))=[0\ \ F' S_0^*].
\]
The trace norm of \(F'T^*\) is \(\operatorname{tr}(|T|F')\), since \(F'\) commutes with \(|T|\).
This proves (14) for \(m=\kappa\Phi_G(Yp)\), establishing the first sharpness assertion.

### The positive case in the original group

For \(A=T^*T\) apply (6) to \(A\).
Now \(A_0=A\) and for \(p\le P\),
\[
               (Yp)_{\rm last}=\kappa^{-1} Q_p A .
\]
Indeed \(AY=\kappa P_{\rm low}\) gives \(\kappa^{-1}Y^*A=P_{\rm right}\), the last \(m_1\) columns of \(P\), and \(YpP=Yp\).
Consequently
\[
                   m_{\rm tr}(p)=\operatorname{tr}(Q_p A).
\]
The ordinary trace on the indicated square block of a coefficient matrix has absolute value at most the trace norm of the whole coefficient matrix, by testing with \([0\ I_{m_1}]\).
Thus \(m_{\rm tr}\le m_e\le m_h\), and \(m_e\le m_G\).
All four tests have the upper bounds (5) with \(A\).

For equality with \(m_{\rm tr}\), use (15) for \(A\) with the identity in place of \(z\), entirely over \(G\).
Then \(Q_{p(F')}=F'\) and (14) applies to \(A\).
In fact the same argument works for \(m_{\rm tr}\) for any solution with \(YY^*=s(A)\), taking \(p(F')=Y^*F'Y\).
If \(A=0\) all minimal solutions have \(Y=P=0\) and the equalities hold directly.

### Making all Fourier coefficients small at once

For any \(\eta>0\) and \(R_0\ge0\), there is a unitary in \(\mathcal N(\mathbb Z)\) supported at exponents greater than \(R_0\) with all Fourier coefficients of absolute value at most \(\eta\).
Start with the [cyclic unitary of C570 v2](Yin_C_A0570_v2.md#from-and-to-a-marked-jump)
\[
                 u(z)=(I-2z)(2I-z)^{-1}
                      =\tfrac12 I-\tfrac34\sum_{j\ge1}2^{-(j-1)}z^j .
\]
The two factors have the same absolute value and the series converges absolutely.
Choose an integer \(n\) with \((3/4)^n<\eta/2\).
For an integer \(d\ge2\) truncate the series to exponents \(0,\ldots,d-1\), obtaining \(v_d\).
All exponents in the expansion of \(\prod_{i=0}^{n-1}v_d(z^{d^i})\) have unique digit representations, so all coefficients are bounded by \((3/4)^n\) in absolute value.
Replacing \(v_d\) by \(u\) throughout changes the product in operator norm by at most \(n\epsilon_d(1+\epsilon_d)^{n-1}\), with \(\epsilon_d\) the sum of absolute values of the discarded coefficients.
This tends to zero for fixed \(n\).
The resulting product is unitary, has only nonnegative exponents and for large \(d\) has all coefficients bounded by \(\eta\).
Multiply by \(z^l\) with an integer \(l>R_0\) to finish.

Return to the positive matrix \(A\), put \(F=s(A)\), and let
\[
           F_j=\mathbf 1_{(\lambda_j,2\lambda_j]}(A),\qquad
           \lambda_j=2^{-j},\qquad j\in\mathbb Z .
\]
Ignore empty projections.
For each remaining index choose a cyclic unitary \(u_j\) with coefficient bound \(\lambda_j/\kappa\) and exponents greater than \(R(\min(1,\lambda_j))\) for the prescribed function in (9).
A constant radius zero suffices if only (8) is desired.
Set
\[
      B_0=(F-A^2/\kappa^2)^{1/2},\qquad
      V=\binom{\displaystyle\sum_j u_j B_0 F_j}{A/\kappa},
      \qquad P=V V^*,\qquad Y=V^*.                                              \tag{16}
\]
The upper series converges strongly because it acts on orthogonal initial spaces with orthogonal ranges and norms at most one.
The sum of its squared absolute values on the respective spaces is \(B_0^2\).
Thus \(V^*V=F\), and (16) gives (6) for \(A\) just as in (15).

For a spectral \(F'\le F\), \(Yp(F')=F'V^*\) has last block \(F'A/\kappa\), positive and supported on \(G\).
Its first block has strictly negative cyclic exponents.
Consequently
\[
        \Phi_G(Yp(F'))=\|\widehat{Yp(F')}(e)\|_1
                                =\operatorname{tr}(F'A)/\kappa .                 \tag{17}
\]
Here the coefficient at the identity of the last block is a positive complex matrix whose ordinary trace is the group matrix trace of that block.

The coefficients of the last block have trace norms at most the right side of (17) by the singleton test in (2).
For the first block, at any fixed pair of group and cyclic coordinates the \(j\)-th summand contributes a trace norm at most
\[
          \frac{\lambda_j}{\kappa}\|F' B_0 F_j\|_1
                             \le \frac{\lambda_j}{\kappa}\operatorname{tr}(F'F_j).
\]
Indeed the cyclic coefficient factors from the group coefficient, and \(B_0\) is a positive contraction commuting with the spectral projections.
The sum of these bounds is at most \(\operatorname{tr}(F'A)/\kappa\).
The two blocks have disjoint cyclic supports, so the same bound holds for every coefficient of the entire matrix.
Equality occurs at the identity.
This proves (14) for all tests in (7) for this same \(Y\), hence (8), using \(L(T^*T)=2L(T)\) by spectral calculus.

For (9), either bound in its maximum controls \(m_e\) because the identity lies even in the ball of radius zero.
Thus every admissible sum is at most \(\mathcal L_{m_e}\).
For the reverse inequality subdivide the exponential partition used after (14) also at the dyadic endpoints.
For each resulting spectral part \(F'\) of positive trace, contained in one \(F_j\), set
\[
                    \epsilon=\operatorname{tr}(F'A)/\operatorname{tr}F'
                                     \in(\lambda_j,1].
\]
The first block of \(Yp(F')\) is supported at cyclic exponents of absolute value greater than \(R(\lambda_j)\ge R(\epsilon)\).
Every marked word has length at least the absolute value of its cyclic exponent, even if the marked letters in \(G\) fail to generate \(G\).
Thus only the last block contributes to pairings in the ball test, with trace norm \(\epsilon\operatorname{tr}F'/\kappa\).
Equation (17) and the height calculation give the same bound for \(h_1\).
These parts are admissible in (9) with total logarithmic sum at least \(L(A)-\eta\operatorname{tr}F\) for mesh \(\eta>0\) in the logarithm.
This proves (9), with a single countable family giving infinity when \(L(A)=\infty\).

## Applications and scope

### The omitted-zero convention

The right derivative of \(I_T(t)\) is \(b_T(t)\) by (1) and right continuity of the distribution function.
Thus the response in (8) gives \(b_T(u)=b_A(u^2)\).
The total positive mass is \(\operatorname{tr}s(|T|)\) and the missing mass from the column count is the kernel dimension.
For \(M_1\ge\max(1,\|T\|)\), the [omitted-zero logarithm](../tasks/Yin_T_A0006_v2.md#upgraded-lower-bound-questions) is
\[
        \mathcal P(T)=\operatorname{tr}s(|T|)\log M_1
                              -\int_0^{M_1} b_T(t)\,\frac{dt}{t}.
\]
This follows by integrating \(\log(M_1/s)\) on the positive spectrum only.
An ordinary integral of \(\log s\) over the whole singular distribution would be \(-\infty\) for any kernel of positive trace.
For example \(T=0\) with positive column count gives \(I_T=L(T)=\mathcal P(T)=0\), with omitted-zero determinant one.

For comparison with the [entrywise height of C570 v2](Yin_C_A0570_v2.md#systems-and-uniform-approximation), put \(h(B)=\sup_{g,i,j}|\widehat B(g)_{ij}|\).
Then
\[
             h(B)\le h_1(B)\le C_{a,b} h(B),\qquad C_{a,b}=\sqrt{ab\min(a,b)},
\]
by bounding the trace norm by the Hilbert–Schmidt norm times the square root of the smaller dimension.
Thus replacing \(m_h\) in (4) by \(\kappa h(Yp)\) increases the logarithmic supremum by at most \(a\log C_{a,b}\), since \(\sum_i\theta_i\le a\).
The entrywise version has the same finiteness criterion.

### Input cosets and diagonal lists

Suppose \(S=\bigcup_{f\in F_0}G f\) for the finite set of labels \(F_0\) in \(D_x\).
For scalar input and output let \(p_i\le P\) be mutually orthogonal nonzero projections in \(\mathcal N(K)\) for any subgroup \(K\le J\).
If \(Yp_i=g_i p_i\) for a group element \(g_i\), then
\[
                               g_i\in\bigcup_{f\in F_0}G f K .                    \tag{18}
\]
Indeed otherwise \(g_i K\) misses \(S\) and \(\Phi_S(Yp_i)=0\), contradicting (11).
Thus labels in distinct \(G,K\) double cosets require at least that many input labels, regardless of the number of auxiliary variables over \(G\).
This concerns the specified subgroup for \(D_y,D_z\).
If their labels are enlarged, the double cosets can merge.

For indices failing (18), suppose instead that
\(\|Yp_i-g_i p_i\|_2\le\epsilon_i\sqrt{\theta_i}\) with \(\epsilon_i>0\).
The trace norm of the error is at most \(\epsilon_i\theta_i\) by Cauchy–Schwarz on the right support \(p_i\).
The target still pairs to zero with every matrix in the test on \(S\), so
\[
                     \sum_{i\text{ failing (18)}}\theta_i
                                    \log^-(\kappa\epsilon_i)\le L(T).             \tag{19}
\]
This estimate concerns approximate labels on an actual solution of (3).
For exact labels that do satisfy (18), (5) measures the retained Fourier coefficients and can still give a lower bound.

### Fixed and varying groups

For a fixed \(G\), if every integral matrix over \(G\) is of determinant class, (5) bounds every sum in (4) for systems (3) with \(T\) integral, even in arbitrary overgroups and with complex \(D_x\).
In particular all the stated tests for a positive integral Gram matrix are finite by (7)–(9).
Conversely, an integral \(T\) over \(G\) with \(L(T)=\infty\) gives a single divergent sum for \(A=T^*T\) by (14)–(17).
For \(m_{\rm tr}\) this works already in \(G\).
The other realizations require only the prescribed product.
A divergent sum in that product for the test of a matrix from \(G\) forces divergence for the matrix over \(G\) itself by the upper bound.
Both group classes in A0006 are stable under the indicated product.

Now vary the evaluation of a fixed integral template \(T\) in one of the classes.
In (6) for \(A=T^*T\) we may choose one positive integer \(\kappa\) from a bound on the formal coefficient sum of \(A\).
Taking the supremum of (8) or (9) over evaluations characterizes boundedness of \(L(T)\) by the corresponding uniform bounds on the test sums.
This is also equivalent to a uniform lower bound on \(\mathcal P(T)\), since the size and norm of the template bound the positive part of the logarithm.
More generally, unbounded sums in (5) or (19) for systems with \(T=[D_y\ D_z]\) a fixed integral template force unbounded \(L(T)\).
Allowing the matrices defining the output and auxiliary equations to have unbounded complexity would leave the fixed-template step unjustified.

For clarity, unbounded loss over changing evaluations gives an individual divergent matrix in the class allowing torsion, and in the torsion-free class under failure of complex strong Atiyah there.
Pad the template to a square with zeros, restrict to the marked subgroups by right coset decomposition, and select evaluations with \(L(T)\ge4^j\) for \(j\ge0\).
The [integrated interval estimate of C448](Yin_C_A0448_v1.md#individual-finiteness-forces-uniform-bounds) then has infinite lower bound since \(\sum_j 2^{-j-2}4^j=\infty\) and the scale cost is fixed.
Use [C461](Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero) for the order-two version with torsion and for the supplement giving an injective integral Gram matrix after a possible further change of group.
This additional transfer is unnecessary for the fixed-group implications.
The variational identities leave the existence of a divergent test family for integral equations unresolved.

## Current assessment

[Selected decision](#decision-reviewed-variational-fourier)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T07:32 |
| status | open |
| reason | The variational bounds, simultaneous equalities, prescribed radii, coset tests and consequences await independent proof review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Fixed matrix upper bounds, exact realizations, the four tests, balls of prescribed radius and fixed-group implications. |
| argument | [Argument](#argument) | Equations (1)–(17), restrictions, positive spectrum, spectral partitions, the single cyclic factor and simultaneous tests. |
| argument | [Applications and scope](#applications-and-scope) | Omitted-zero recovery, entrywise heights, (18)–(19), subgroup implications and the transfer for varying groups. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Affiliated support inverses and the restricted singular value estimate in (10). |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | Integrated interval estimate for changing evaluations of a fixed template. |
| dependency | [C461](Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities) | The interval construction with torsion and the injective Gram matrix consequence. |
| support | [C570 v2](Yin_C_A0570_v2.md#decision-reviewed-active-labels) | Minimal output, the scalar cyclic unitary used in the coefficient construction and comparison of height conventions. |
| support | [C573](Yin_C_A0573_v1.md#distances-and-logarithmic-losses) | Motivation for the converse with an allowance on every word in a prescribed ball. |

### Decision reviewed-variational-fourier

| Field | Value |
| --- | --- |
| date | 2026-12-14T07:39 |
| status | proved |
| reason | Compression against the last identity block gives the exact positive Gram trace. The single cyclic coordinate permits arbitrarily dispersed other coefficients with the indicated radii. The formulas and their coset consequences therefore hold with the stated kernel convention. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Fixed matrix upper bounds, exact realizations, the four tests, balls of prescribed radius and fixed-group implications. |
| argument | [Argument](#argument) | Equations (1)–(17), restrictions, positive spectrum, spectral partitions, the single cyclic factor and simultaneous tests. |
| argument | [Applications and scope](#applications-and-scope) | Omitted-zero recovery, entrywise heights, (18)–(19), subgroup implications and the transfer for varying groups. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Affiliated support inverses and the restricted singular value estimate in (10). |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | Integrated interval estimate for changing evaluations of a fixed template. |
| dependency | [C461](Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities) | The interval construction with torsion and the injective Gram matrix consequence. |
| support | [C570 v2](Yin_C_A0570_v2.md#decision-reviewed-active-labels) | Minimal output, the scalar cyclic unitary used in the coefficient construction and comparison of height conventions. |
| support | [C573](Yin_C_A0573_v1.md#distances-and-logarithmic-losses) | Motivation for the converse with an allowance on every word in a prescribed ball. |
| review | [Independent finding R519](../audits/reviews/Yin_R_A0519_v1.md#finding) | Entire proof, including all four tests, the prescribed radii, countable sums, the original-group case, transfer and both coset statements. |
