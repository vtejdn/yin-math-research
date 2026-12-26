---
author: Yin
---
# Ordinary rank and the least Hilbert–Schmidt norm for a prescribed diagonal

A delegated researcher for Yin developed this argument on 26 December 2026 UTC for [A0001](../tasks/Yin_T_A0001_v1.md#contract) along [S72](../strategies/Yin_S_A0072.md#next-discriminating-step-and-decision-conditions).
For a full kernel of noninteger nullity over a torsion-free group the [inverse moments in C1895](Yin_C_A1895_v1.md#decision-reviewed-inverse-moments) give a least Hilbert–Schmidt norm solution of the diagonal equation.
For a difference of two distinct sites in the same relevant coset there is a finite-rank solution, even a rank-one solution for certain pairs of sites.
Yet the least norm solution has infinite ordinary rank.
Thus the obstruction to using this solution for the [finite tensors in C157 v2](Yin_C_A0157_v2.md#statement) persists for data of total sum zero.
At a smallest fractional matrix of size at least two, the cost of approximating the solution in each finite Schatten exponent can be read from the decreasing rearrangement of its scalar multiplier, up to constants and a constant factor in the allowed rank.

In particular, prescribing a diagonal discards information even when the lifting operator belongs to the correct corner.

## Statement

Let \(G\) be a countable discrete group, \(\mathcal H=\ell^2(G)\), \(\lambda_s\delta_x=\delta_{sx}\) and \(\rho_s\delta_x=\delta_{xs}\).
Use \(J_x^{(n)}v=v\otimes\delta_x\) from \(\mathbb C^n\) to \(\mathcal H^n\), \(E_x^{(n)}=J_x^{(n)}J_x^{(n)*}\), and site multiplication \(M_w^{(n)}\) by a scalar function \(w\).
We omit multiplicities where the spaces specify them.
Take a nonzero rectangular matrix \(A\) over \(\mathbb CG\) with \(n\) columns, acting by left convolution.
Write \(P\) for its full kernel projection, \(Q=I-P\), and \(P_g=J_g^*P J_e\).
For \(w\in c_0(G)\) put
\[
                   X_w=Q M_w P,\qquad
                   H=\langle g:P_g\ne0\rangle .
\]
All ranks of compact operators below are ordinary complex ranks, with infinity allowed.

Use the diagonal \(\mathcal D(T)(x)=\operatorname{Tr}_n(J_x^*T J_x)\) on Hilbert–Schmidt operators in the corner \(T=QTP\).
Then the following assertions hold.

1. For a finite choice of rows defining the same kernel, the relative inverse yields the identities (3) with finite-rank terms, and (4)–(7) compare singular value counts and Schatten approximation with differences of \(w\).
   If \(G\) is torsion-free and \(H\ne\{e\}\), then \(X_w\) has finite rank exactly for finitely supported \(w\).
   At a matrix of noninteger rank of least sum of its sizes with \(n\ge2\), (8)–(9) give the exact rank for finite support and two-sided approximation estimates for every positive Schatten exponent.
2. For finitely supported data \(f\), a finite-rank lift \(\mathcal D(T)=f\) exists precisely when \(f\) sums to zero on every right coset of \(H\).
   Differences on one edge in the graph of (10) have rank-one lifts, with the commutator identity (11) on the sum of their diagonal coordinate blocks.
3. Suppose \(G\) is torsion-free and the kernel has noninteger trace.
   For every \(u\in H\setminus\{e\}\) and every nonzero Laurent polynomial \(b\), the datum \(f=b(\rho_u)\delta_e\) has a least Hilbert–Schmidt norm lift.
   This lift has infinite ordinary rank and belongs to every Schatten class of exponent greater than one.
   If \(b(1)=0\), finite-rank lifts of those same data incur the strictly positive excess at each fixed rank bound in (16).
   For the point mass at a smallest fractional matrix with \(n\ge2\), the least norm lift is in weak trace class and is not trace class.
   The rank separation for point differences also occurs for the explicit integer-nullity row on the free group below.

## Argument

### Finite equations for the full kernel

We first replace the rows of \(A\) by finitely many rows \(c_i=\sum_{s\in S_i} c_{i,s}\lambda_s\) with nonzero scalar rows \(c_{i,s}\in M_{1,n}(\mathbb C)\), so that
\[
          c_i P=0,\qquad
          \sum_{s\in S_i} b_s c_{i,s}\lambda_s P=0
               \quad\Longleftrightarrow\quad
          b_s\text{ is constant on }S_i.                         \tag{1}
\]
Indeed, if a nonconstant coefficient list \(b\) gives a relation for a row \(c\) killing \(P\), subtract each of two distinct entries of \(b\) from every entry of the list.
The two resulting relations have smaller supports and their difference is a nonzero multiple of \(c\).
Iterate and discard zero rows.
For the resulting matrix \(C\) of \(m\) rows we have \(CP=0\) and every row of \(A\) is a scalar linear combination of rows of \(C\).
Consequently \(\ker C=\ker A\).
This use of the full kernel ensures that \(C^\dagger C=Q\) for the actual affiliated relative inverse.

In fact
\[
                   H=\langle S_i^{-1} S_i:1\le i\le m\rangle .    \tag{2}
\]
The Fourier support of \(c_{i,s}\lambda_s P\) is contained in \(sH\).
Terms in distinct left cosets must cancel separately, so (1) puts each \(S_i\) in one left coset of \(H\).
Conversely, left multiply row \(i\) by \(\lambda_{s_i^{-1}}\) for one \(s_i\in S_i\).
The resulting matrix is over the group ring of the subgroup on the right of (2) and has unchanged kernel.
It acts separately on each right coset of that subgroup, so its full kernel projection has Fourier support there.

### An ordinary finite-rank identity before summation

Write \(C=V|C|\), \(Z=C^\dagger\) and \(d=P+|C|\).
The bounded positive operator \(d\) commutes with \(P\), is injective and satisfies \(dZ=V^*\) in the affiliated algebra.
For \(C=\sum_s C_s\lambda_s\) put
\[
     T_s=V^* J_e^{(m)} C_s J_e^{(n)*}P,\qquad
     Y_w=d X_w=V^* C M_w P.
\]
We have
\[
 \begin{split}
    Y_{\delta_e}
     &=dZ(C E_e^{(n)}-E_e^{(m)}C)P
       =\sum_s[\rho_s,T_s],\\
    Y_w&=\sum_{s,x}\big(w(x)-w(sx)\big)
                   \rho_x\rho_s T_s\rho_x^*.
 \end{split}                                                       \tag{3}
\]
For the first equality \(CP=0\) and \(ZC=Q\) are both necessary in this calculation.
Each difference at the identity site uses
\(\lambda_s E_e-E_e\lambda_s=|\delta_s\rangle\langle\delta_e|-|\delta_e\rangle\langle\delta_{s^{-1}}|=[\rho_s,E_e]\)
on \(\mathcal H\).
For the second line, expand \(V^*(C M_w^{(n)}-M_w^{(m)} C)P\).
The block from \(x\) to \(sx\) before the outer factors is \((w(x)-w(sx))C_s\).
For each \(s\) the sum converges in operator norm since these scalar differences vanish at infinity and the blocks have disjoint input and output sites before the bounded outer factors.

This is the matrix form of the [relative inverse calculation in C157 v2](Yin_C_A0157_v2.md#a-direct-normalized-identity-from-the-rational-scalar), with a denominator adapted to the finite matrix.
Each primitive has actual rank \(\operatorname{rank}_{\mathbb C}(V^*J_e^{(m)}C_sJ_e^{(n)*}P)\le\operatorname{rank}_{\mathbb C} C_s\).
All its translates in (3) have this same rank before scalar multiplication.
There is no assertion of additivity across translates.
The range of \(CM_wP\) lies in the final space of \(V\), so \(Y_w\) and \(CM_wP\) have identical singular values.
Injectivity of \(d\) gives \(\operatorname{rank}Y_w=\operatorname{rank}X_w\) even if \(|C|\) has no lower bound on \(Q\).

### Counting the nonzero rows

Put
\[
          \omega_w(i,x)=\max_{s,t\in S_i}
                     |w(s^{-1}x)-w(t^{-1}x)|.
\]
For a compact operator \(T\) write \(N_T(t)\) for the number of singular values strictly greater than \(t\), and for a scalar array count absolute values in the same way.
There are constants \(a,b>0\) and a positive integer \(L\) depending on the fixed system such that for every \(w\in c_0(G)\) and \(t>0\),
\[
         N_{Y_w}(bt)\le N_{\omega_w}(t)
                      \le L N_{Y_w}(at).                           \tag{4}
\]

Indeed the \((i,x)\) row of \(CM_wP\) applies the functional
\[
            \zeta\longmapsto
           \sum_{s\in S_i}w(s^{-1}x)c_{i,s}(P\zeta)(s^{-1}x).
\]
At \(x=e\) the corresponding linear map in the list of weights has kernel precisely the constants by (1), since a convolution row vanishing at the identity on every input vanishes at every site by right translation.
All other sites give translates of the same map.
Equivalence of norms on the finite-dimensional quotient by constants therefore bounds each row norm between \(a_0\omega_w(i,x)\) and \(b_0\omega_w(i,x)\) for fixed \(a_0,b_0>0\).
Singleton supports give zero on both sides.

Normalize each nonzero row to norm one and leave zero rows zero.
This matrix \(R\) satisfies \(\|R\|^2\le B\) for a fixed \(B\ge1\).
To see this, the representing vector of each normalized row lies in the translate by \(\rho_x\) of
\[
             W_i=\operatorname{span}
              \{ P J_{s^{-1}} e_j:s\in S_i,\ 1\le j\le n\}.
\]
For any orthonormal basis vector \(v\) of \(W_i\), write \(v=P f\) with \(f\) finitely supported.
Then \(\sum_x|\langle\zeta,\rho_x v\rangle|^2\le\|f\|_1^2\|\zeta\|^2\) by expanding \(f\) in the site and coordinate basis, using the triangle inequality in \(\ell^2(G)\) and \(\|P\|\le1\).
Summing over the finitely many basis vectors and \(i\) gives the bound.

Deleting the rows of \(CM_wP\) with \(\omega_w>t\) leaves norm at most \(b_0\sqrt B\,t\), which gives the first inequality of (4).
Restrict \(R\) to the \(k=N_{\omega_w}(t)\) deleted rows.
Its squared singular values sum to \(k\), each is at most \(B\), and there are at most \(k\) of them.
At least \(k/(2B)\) exceed \(1/2\) when \(k>0\).
Restoring the row norms multiplies each singular value by at least \(a_0t\), by the lower bound on the diagonal rescaling.
The full operator dominates this row restriction in singular values, proving (4) with \(a=a_0/\sqrt2\), \(b=b_0\sqrt B\) and \(L=\lceil 2B\rceil\).

Passing to \(t\downarrow0\) gives
\[
    \operatorname{rank} X_w\le|\operatorname{supp}\omega_w|
                         \le L\operatorname{rank} X_w.             \tag{5}
\]
If \(G\) is torsion-free and \(H\ne\{e\}\), this rank is finite exactly when \(w\) has finite support.
Indeed choose distinct \(s,t\) in one \(S_i\) using (2).
Then \(w(y)-w(t^{-1}s y)\) has finite support if (5) is finite.
On every orbit of the infinite-order element \(t^{-1}s\), both tails of \(w\) are then constant and hence zero.
Only finitely many orbits can have a nonzero difference.
The converse follows immediately from \(X_w=QM_wP\).
If \(H=\{e\}\), the matrix \(P\) acts sitewise and \(X_w=0\) for every \(w\).

### Approximation by finite rank

For \(0<p<\infty\) and a nonnegative integer \(r\), set
\[
  D_{p,r}(T)^p=\sum_{j>r}s_j(T)^p,\qquad
  \sigma_{p,r}(w)^p=\sum_{j>r}(w_j^*)^p,
\]
where the lists start at one and \(w_j^*\) are the decreasingly rearranged absolute values.
The first quantity before taking the \(p\)-th power is the best Schatten \(p\) error at rank at most \(r\), allowing infinity.
Truncation gives the upper bound and \(s_{j+r}(T)\le s_j(T-F)\) for \(\operatorname{rank}F\le r\) gives the reverse by the singular value min-max principle.
The scalar analogue is approximation by arrays with at most \(r\) nonzero entries.
Here and below constants in \(\lesssim\) may depend on \(p\) and the system, independently of \(w,r\).
Integrating (4) using \(D_{p,r}(T)^p=\int_0^\infty p t^{p-1}(N_T(t)-r)_+\,dt\) gives
\[
 \sigma_{p,Lr}(\omega_w)\lesssim D_{p,r}(Y_w)
                         \lesssim\sigma_{p,r}(\omega_w).
                                                                    \tag{6}
\]
We also have
\[
     D_{p,r}(Y_w)\le\|d\|D_{p,r}(X_w),\qquad
     D_{p,r}(X_w)\le n^{1/p}\sigma_{p,\lfloor r/n\rfloor}(w)       \tag{7}
\]
by multiplication by bounded operators and truncation of \(M_w\).

Suppose now that \(A\) is a matrix of noninteger canonical rank of least sum of its sizes and \(n\ge2\).
Use the group trace \(\tau\) and its unnormalized matrix sum \(\mathrm t\).
By [C892](Yin_C_A0892_v1.md#minimality-and-supported-compressions) the matrix is square, \(0<\mathrm t(P)<1\), and \(P\mathcal H^n\) meets the closed image of every single group-ring column only in zero.
Thus \(P\mathcal H^n\) contains no nonzero finitely supported vector.
For \(F=\operatorname{supp}w\) finite let \(E_F=\sum_{x\in F}E_x\).
Since \(Q\) is injective on the range of \(E_F\) and \(M_w\) is invertible there,
\[
  \operatorname{rank}X_w=\operatorname{rank}(E_F P)
        \ge\operatorname{Tr}(E_F P E_F)=\mathrm t(P)|F| .           \tag{8}
\]
Here \(\operatorname{Tr}\) is the usual trace on \(\mathcal B(\mathcal H^n)\) and the inequality uses \(0\le E_F P E_F\le I\).

A quantitative extension is
\[
       \sigma_{p,2Lr}(w)\lesssim D_{p,r}(Y_w)
                  \lesssim D_{p,r}(X_w)
                  \lesssim\sigma_{p,\lfloor r/n\rfloor}(w).        \tag{9}
\]
In particular at \(r=0\) the two Schatten quantities are comparable to \(\|w\|_p\), also for \(p<1\).
To prove the first inequality, fix one row \(i\) and write \(S=S_i\).
[C910 (3)](Yin_C_A0910_v1.md#one-row) gives \(|SF|\ge2|F|\) for every nonempty finite \(F\), since \(c_i\ne0\) and \(c_iP=0\).
For a nonnegative finitely supported \(v\), consider \(F_t=\{v^p>t\}\).
At least \(|F_t|\) sites \(x\) have some \(s^{-1}x\) in \(F_t\) and some outside, since the sites with all of them inside lie in a fixed translate of \(F_t\).
Integration yields \(\sum_x\omega_{v^p}(i,x)\ge\|v\|_p^p\).

Delete any \(k\) entries from the array \(\omega_w\), and let \(D\) be the deleted sites in row \(i\).
For \(\varepsilon>0\) put \(u=(|w|-\varepsilon)_+\), \(T=u_{2k+1}^*\) and \(v=\min(u,T)\).
When \(T=0\) we have \(\sigma_{p,2k}(u)=0\).
Otherwise \(\|v\|_p^p\ge(2k+1)T^p\), so
\[
      \tfrac12\|v\|_p^p\le \sum_{x\notin D}\omega_{v^p}(i,x).
\]
For \(p\le1\), each summand is at most \(\omega_w(i,x)^p\) by subadditivity and contraction under truncation.
For \(p>1\), it is at most \(p\,\omega_w(i,x)\max_{s\in S}v(s^{-1}x)^{p-1}\).
Hölder's inequality and \(\sum_x\max_{s\in S}v(s^{-1}x)^p\le |S|\|v\|_p^p\) give in both cases
\[
       \sigma_{p,2k}(u)\le\|v\|_p\lesssim
              \left(\sum_{x\notin D}\omega_w(i,x)^p\right)^{1/p}.
\]
Let \(\varepsilon\downarrow0\), delete the \(k\) largest entries and take \(k=Lr\) in (6).
This proves (9).
More generally (9) needs only one row of (1) with this expansion property.
The scalar case has (4)–(7) but the expansion used for (9) is unavailable from C910.

### Exact finite-rank lifts of finite diagonals

On the Hilbert space of Hilbert–Schmidt operators \(T=QTP\), define
\[
           \mathcal D(T)(x)=\operatorname{Tr}_n(J_x^* T J_x).
\]
Its norm into \(\ell^2(G)\) is at most \(\sqrt n\) by Cauchy–Schwarz.
For finitely supported \(f\), a finite-rank \(T=QTP\) with \(\mathcal D(T)=f\) exists precisely when
\[
                       \sum_{x\in H y} f(x)=0
                                      \quad\text{for every }y.     \tag{10}
\]
Indeed the orthogonal projection \(E_{Hy}\) onto the coordinates supported in \(Hy\) commutes with \(P\), so the trace of \(E_{Hy}QTP\) vanishes by cyclicity.
For sufficiency we use the actual rows.

Fix \(i,x\), set \(\xi=c_i^*\delta_x\in Q\mathcal H^n\) and vary \(\eta\in P\mathcal H^n\).
The diagonal of \(|\xi\rangle\langle\eta|\) is supported on \(S_i^{-1}x\), with value \(\overline{c_{i,s}\eta(s^{-1}x)}\) at \(s^{-1}x\).
These diagonals fill the entire zero-sum subspace on those sites.
Indeed the image of \(\eta\mapsto(c_{i,s}\eta(s^{-1}x))_{s\in S_i}\) has annihilator precisely the constant lists by (1) and the same translation argument as for (4).
One can even take \(\eta=P v\) for finitely supported \(v\), since the target is finite dimensional and the restricted image is dense in the full image.
By (2) the graph joining all pairs in each \(S_i^{-1}x\) has components \(Hy\).
Every finitely supported \(f\) satisfying (10) is a finite sum of multiples of differences along edges, by joining the finitely many occupied sites in each component to a common site.
This proves sufficiency, with ordinary rank at most the number of edges used, counted with multiplicity.

There is also an exact finite commutator identity for the sum of the coordinate blocks of each such lift.
Writing \(\xi=(\xi_j)_j\), \(\eta=(\eta_j)_j\), we have on \(\mathcal H\)
\[
 \sum_j|\xi_j\rangle\langle\eta_j|
   =\sum_{s\in S_i}[\lambda_{s^{-1}},|\delta_x\rangle\langle c_{i,s}\eta|].
                                                                    \tag{11}
\]
The first terms of the commutators give the left side since \(\xi(s^{-1}x)=c_{i,s}^*\).
The second sum is \(|\delta_x\rangle\langle c_i\eta|=0\).
Conjugation by the linear unitary \(\delta_y\mapsto\delta_{y^{-1}}\) turns each \(\lambda_{s^{-1}}\) into \(\rho_s\) and inverts the sites of the diagonal.
Equation (11) concerns the coordinate sum only.
It does not identify the original matrix lift with a prescribed tensor or the rank-one corner of C157 v2.

### The least norm lift and its rank

The adjoint of \(\mathcal D\) is \(w\mapsto X_w\) for \(w\in\ell^2(G)\), since orthogonal projection in Hilbert–Schmidt norm onto the corner sends \(M_w\) to \(Q M_wP\).
By the Fourier coefficient formula in [C1893 (1)](Yin_C_A1893_v1.md#statement),
\[
  \mathcal D(X_w)=K w,\qquad K=K(Q,P)=K(P,Q)
                             =\sum_{g\ne e}\|P_g\|_{\rm HS}^2(1-\lambda_g).
                                                                    \tag{12}
\]
Indeed the coefficient at \(g\) is \(\operatorname{Tr}_n(Q_g P_g^*)\), which is \(-\|P_g\|_{\rm HS}^2\) off the identity, and the identity coefficient is the sum of the off-identity squared norms by \(P^2=P\).
In particular \(\|X_w\|_{\mathcal S_2}^2=\langle K w,w\rangle\).
Whenever \(Kw=f\), the operator \(X_w\) is orthogonal to \(\ker\mathcal D\), hence the unique least Hilbert–Schmidt norm lift in the corner.
For every other lift \(T\) there,
\[
           \|T\|_{\mathcal S_2}^2
               =\|X_w\|_{\mathcal S_2}^2+\|T-X_w\|_{\mathcal S_2}^2.
                                                                    \tag{13}
\]

Assume now \(G\) torsion-free and \(\mathrm t(P)\notin\mathbb Z\).
Apply [C1895 (1)](Yin_C_A1895_v1.md#the-full-kernel) to \(A^*A\) and \(Q=I-P\).
Then \(K\) has zero kernel and
\[
                         h=K^{-1}\delta_e\in\ell^2(G).
\]
The [subgroup argument in C1895](Yin_C_A1895_v1.md#forcing-nonpolynomial-growth-from-the-full-kernel) gives a subgroup of \(H\) which is not virtually nilpotent, since every selected label has nonzero \(P_g\).
In particular \(H\) is infinite and is not virtually cyclic.

For clarity, let \(\kappa=\sum_{g\ne e}\|P_g\|_{\rm HS}^2>0\) and \(R=I-K/(2\kappa)\).
This is a positive contraction and convolution by a symmetric probability measure with holding probability \(1/2\).
The partial sums of
\[
                h=(2\kappa)^{-1}\sum_{j\ge0}R^j\delta_e              \tag{14}
\]
converge in \(\ell^2\) by the spectral theorem and the square integrability of \(K^{-1}\) in the group trace.
Each term has nonnegative entries of sum one before the prefactor, and the steps generate \(H\).
Thus \(h\) is strictly positive on \(H\), zero elsewhere and has infinite sum.
Every inverse moment is finite, so \(\|R^j\delta_e\|_2=O_m((1+j)^{-m})\) for every positive integer \(m\), by bounding \(u^m(1-u/(2\kappa))^j\) on \([0,2\kappa]\) and applying \(K^{-m}\) to \(\delta_e\).
Interpolation with the \(\ell^1\) norm one of each term yields \(h\in\ell^p\) for \(1<p<2\), and \(\ell^2\subseteq\ell^p\) for \(p\ge2\).
Therefore \(X_h\) lies in every \(\mathcal S_p\) for \(p>1\) by (7).

Fix \(u\in H\setminus\{e\}\).
For every nonzero Laurent polynomial \(b\), let
\[
             f=b(\rho_u)\delta_e,\qquad w=b(\rho_u)h.
\]
Right translations commute with \(K\), so \(Kw=f\).
The multiplier \(w\) has infinite support.
Otherwise on each left coset of \(\langle u\rangle\) missing that finite support, the restriction of \(h\) would be an \(\ell^2\) vector killed by the nonzero Laurent polynomial of the bilateral shift.
The shift polynomial is injective by Fourier transformation, since a nonzero Laurent polynomial vanishes only on a finite subset of the circle.
This contradicts strict positivity of \(h\) on every such coset contained in \(H\).
There are infinitely many such cosets in \(H\).
Now (5) gives
\[
                          \operatorname{rank}X_w=\infty.           \tag{15}
\]
Equivalently the right translates \(\rho_{u^j}X_h\rho_{u^j}^*\), \(j\in\mathbb Z\), are linearly independent modulo the finite-rank operators.

For \(b(1)=0\), (10) gives an exact finite-rank lift of the same \(f\).
Every point difference within \(Hy\) is the right translate of such a difference \(\delta_e-\delta_u\) with \(u\in H\), and conjugating by a right translation preserves the corner, the norm and the rank.
In particular take \(f=\delta_e-\delta_u\) with \(u=t^{-1}s\ne e\) for \(s,t\in S_i\).
The sites \(e,u\) both belong to \(S_i^{-1}s\), giving a rank-one lift.
Its rank is minimal since \(f\ne0\).
For any lift of ordinary rank at most \(r\), (13) gives the strictly positive excess
\[
                \|T\|_{\mathcal S_2}^2-\|X_w\|_{\mathcal S_2}^2
                                    \ge D_{2,r}(X_w)^2>0.          \tag{16}
\]
This holds even though the diagonal has total sum zero.
At a smallest fractional matrix of size at least two, (9) bounds the right side below by a constant times \(\sigma_{2,2Lr}(w)^2\).
The upper bound in (9) allows arbitrary approximants, with no requirement to preserve the diagonal.

#### Weak trace class at a smallest matrix of size at least two

In this case (9) at \(p=2,r=0\) and (12) give \(K\ge\gamma I\) for some \(\gamma>0\).
For \(a>0\) put \(v=\min(h,a)\).
The expression in (12) for the quadratic form is half the weighted sum of squared differences under left translations.
Since truncation is nondecreasing and \(1\)-Lipschitz, each squared difference of \(v\) is bounded by the product of the corresponding differences of \(h\) and \(v\).
Consequently
\[
        \gamma a^2|\{h>a\}|\le\gamma\|v\|_2^2
                 \le\langle Kv,v\rangle\le\langle Kh,v\rangle
                 =v(e)\le a.
\]
The singular values of \(X_h\) are bounded by those of \(M_h^{(n)}\), so \(N_{X_h}(a)\le n/(\gamma a)\).
Both \(X_h\) and \(Y_h\) belong to weak trace class.
Neither is trace class by (9) at \(p=1,r=0\) and the infinite sum in (14).

### A full kernel of integer nullity with the same separation

Take the free group \(G=F_2=\langle a,b\rangle\) and the single row \(A=[1,a,b]\).
Since \(AA^*=3\), its full kernel projection is \(P=I_3-A^*A/3\), of trace two.
For \(A'=[z_e,z_a a,z_b b]\) we have \(A'A^*=z_e+z_a+z_b\), so \(A'P=0\) precisely when all three coefficients coincide.
Thus \(C=A\) satisfies (1) and \(H=G\).

For \(S=\{e,a,b\}\), form the bipartite graph on two copies of \(G\) joining a left vertex \(x\) to \(x,ax,bx\) on the right, as in the [three-label argument of C910](Yin_C_A0910_v1.md#three-labels-and-the-two-free-generators).
Contracting the identity matching yields the free Cayley tree.
Any cycle before contraction would give a nonempty closed trail of distinct remaining edges in this tree, so the bipartite graph is a forest.
For a finite nonempty left set \(F\), all its incident edges therefore satisfy \(3|F|\le |F|+|SF|-1\).
In particular (9) applies and \(K\) has a spectral gap.
This supplies every inverse moment directly, and \(H\) is not virtually cyclic since its abelianization is \(\mathbb Z^2\).
The derivation of (14)–(16) now applies without assuming fractional nullity.
In particular the diagonal \(\delta_e-\delta_a\) admits a rank-one lift in this corner while its least norm lift has infinite ordinary rank.

### Consequence for the finite tensor test

[C1353](Yin_C_A1353_v1.md#a-single-infinite-orbit) obtains infinite rank for geometric damping on a single cyclic orbit of a rank-one operator.
Here (3) uses a finite matrix and its actual relative inverse, while (5) treats arbitrary multipliers vanishing at infinity.
In (15) the coefficients of the multiplier can occupy all of \(H\), and (10)–(16) compare operators for exactly the same prescribed diagonal.
The trace-class example of [L168](../ledger/Yin_L_A0168_v1.md#schwartz-rank-one-boundary) does not give the rank comparison or the expansion estimate.
The use of the full kernel in (2) and (3) also precludes replacing it by a fractional subprojection through the [homogeneous equations of L168](../ledger/Yin_L_A0168_v1.md#subprojection-inheritance).

The diagonal minimum therefore cannot decide the ordinary finite-rank boundary question, even for one edge.
A further test would have to constrain the component in \(\ker\mathcal D\) using the prescribed tensor factors or additional orbits.
Neither (11) nor (16) gives that constraint.

## Current assessment

[Selected decision](#decision-reviewed-diagonal-lifts)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T03:41 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The two ranks, the diagonal criterion, the Schatten bounds for all positive exponents and the contrast with a least norm lift. |
| argument | [Argument](#argument) | Full rows, relative inverses, (1)–(16), the example and the limitation of the tensor test. |
| dependency | [C157 v2](Yin_C_A0157_v2.md#decision-reviewed-projection-rank-cost) | The scalar cross-corner identity compared with the matrix computation here. |
| dependency | [C892](Yin_C_A0892_v1.md#decision-reviewed-minimal-fractional-matrix) | Avoidance of the image of each group-ring column when the minimal matrix has size at least two. |
| dependency | [C910](Yin_C_A0910_v1.md#decision-reviewed-finite-rows) | Single row expansion (3) and the graph for three labels. |
| dependency | [C1893](Yin_C_A1893_v1.md#decision-reviewed-diagonal-products) | Formula (1) for the group Laplacian given by the two projections. |
| dependency | [C1895](Yin_C_A1895_v1.md#decision-reviewed-inverse-moments) | Inverse moments and existence of a subgroup of nonpolynomial growth for the full kernel. |
| dependency | [C1353](Yin_C_A1353_v1.md#decision-reviewed-weighted-arrays) | Scope of the earlier infinite rank test on a single orbit. |

### Decision reviewed-diagonal-lifts

| Field | Value |
| --- | --- |
| date | 2026-12-26T03:55 |
| status | proved |
| reason | I accept (1)–(16) after checking the row decompositions, the two distinct roles of rank and the integer-nullity example with R1863. The least norm lift leaves the part with zero diagonal undetermined for finite-rank witnesses. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The two ranks, the diagonal criterion, the Schatten bounds for all positive exponents and the contrast with a least norm lift. |
| argument | [Argument](#argument) | Full rows, relative inverses, (1)–(16), the example and the limitation of the tensor test. |
| dependency | [C157 v2](Yin_C_A0157_v2.md#decision-reviewed-projection-rank-cost) | The scalar cross-corner identity compared with the matrix computation here. |
| dependency | [C892](Yin_C_A0892_v1.md#decision-reviewed-minimal-fractional-matrix) | Avoidance of the image of each group-ring column when the minimal matrix has size at least two. |
| dependency | [C910](Yin_C_A0910_v1.md#decision-reviewed-finite-rows) | Single row expansion (3) and the graph for three labels. |
| dependency | [C1893](Yin_C_A1893_v1.md#decision-reviewed-diagonal-products) | Formula (1) for the group Laplacian given by the two projections. |
| dependency | [C1895](Yin_C_A1895_v1.md#decision-reviewed-inverse-moments) | Inverse moments and existence of a subgroup of nonpolynomial growth for the full kernel. |
| dependency | [C1353](Yin_C_A1353_v1.md#decision-reviewed-weighted-arrays) | Scope of the earlier infinite rank test on a single orbit. |
| review | [R1863](../audits/reviews/Yin_R_A1863_v1.md#finding) | Independent verification of all assertions, including the rank-one lift, strict excess and example. |
