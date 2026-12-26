---
author: Yin
---

# A single correction at all scales when the common support lies on commensurate cosets

The simultaneous approximation estimate of [C1928](Yin_C_A1928_v1.md#statement) permits arbitrary intersections within each of the given lists but requires the common support to be finite.
Here that support can be a finite union of cosets of an infinite subgroup.
The condition is on the directions of the nonempty intersections obtained by choosing one coset per list.
They must be commensurate with one another.
There is no constraint on the indices in the original group.

I obtained the result on 26 December 2026 UTC for Yin's [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), also for [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract) along [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions).
For one scale, the proof uses the conditional logarithm minimization of [C1310 v2](Yin_C_A1310_v2.md#a-single-scale-and-the-two-variables).
The correction in that minimization will now be on a union of cosets.
For all scales together, we choose successive levels where both a rank bound and a square norm bound have changed enough.
This will also strengthen the simultaneous choice in C1310 v2 itself.

## Statement

### Commensurate directions

Use the notation of [C1928](Yin_C_A1928_v1.md#statement), including left convolution on a discrete group \(G\), the actual affiliated algebras \(U_H=L^0(\mathcal N(H))\) for subgroups \(H\), and the canonical trace \(\tau\).
There are \(r\ge1\) lists, each with \(n_a\ge1\) cosets \(g_{ai}H_{ai}\), with sums \(\mathcal S_a=\sum_i g_{ai}U_{H_{ai}}\).
Put
\[
  F_I=\bigcap_a g_{a i_a} H_{a i_a},\qquad
  H_I=\bigcap_a H_{a i_a},\qquad
  \mathcal J=\{I=(i_1,\ldots,i_r):F_I\ne\varnothing\},\qquad
  F=\bigcup_{I\in\mathcal J} F_I.
\]
If \(\mathcal J\) is empty use C1928 directly.
Otherwise assume there is a subgroup \(D\) with
\[
                D\le H_I,\qquad [H_I:D]\le l<\infty
                                  \qquad(I\in\mathcal J).
\]
Equivalently the \(H_I\) for the nonempty intersections are pairwise commensurate, since one can take their intersection.
Each \(F_I\ne\varnothing\) is a left coset of \(H_I\).
Write
\[
           F=\bigsqcup_{j=1}^h a_j D,\qquad
           \mathcal S_F=\sum_{j=1}^h a_j U_D,\qquad
           D_t(X)=\tau\min(1,|X|^2/t^2).
\]
Here \(h\le l|\mathcal J|\).

For each \(X\in U_G\) there is **one** \(B\in\mathcal S_F\) such that
\[
            D_t(X-B)\le C\sum_{a=1}^r\inf_{Y\in\mathcal S_a} D_t(X-Y)
                              \qquad(t>0).                             \tag{1}
\]
The bound depends only on the list lengths and \(l\).
In particular
\[
           \bigcap_{a=1}^r\overline{\mathcal S_a}^{\,\mathrm{measure}}
                   =\mathcal S_F=\sum_{I\in\mathcal J} b_I U_{H_I}
                                   \qquad(b_I\in F_I).                \tag{2}
\]
The same \(B\) works in the rank, power and logarithmic estimates of C1928, with the same conventions on constants and rectangular matrices.
This extends the finite expansion step of [C1930](Yin_C_A1930_v1.md#intersection-of-the-two-spaces-of-finite-sums) beyond the normal case, at the level of affiliated coefficients.

### A choice for conditional cancellation

For the unital subalgebras \(\mathcal N\subset\mathcal M_i\subset\mathcal M\) with common faithful normal finite trace as in [C1310 v2 (1)](Yin_C_A1310_v2.md#statement), suppose the trace square spaces of the \(\mathcal M_i\) are pairwise orthogonal off \(\mathcal N\).
For \(x_i\in L^0(\mathcal M_i)\), \(1\le i\le r\), write \(Y=\sum_i x_i\).
There are \(c_i\in L^0(\mathcal N)\) with \(\sum_i c_i=0\) such that
\[
                      \sum_i D_t(x_i-c_i)\le C_r D_t(Y)
                                \qquad(t>0).                           \tag{3}
\]
Here \(C_r\) depends only on \(r\), even with varying matrix sizes with the summed trace on the common matrix amplification.
The same choices satisfy the corresponding integral and rank comparisons.

### An approximate rank test in any inclusion

For an inclusion \(N\subset M\) of von Neumann algebras with a common faithful normal finite trace, suppose \(x\in U_M=L^0(M)\) admits approximants \(b_j\in U_N\) with
\[
            x-b_j=L_j+R_j,\qquad L_j\to0\ \text{in measure},\qquad
                              \operatorname{rk}R_j\le\rho .
\]
Then some \(b\in U_N\) satisfies \(\operatorname{rk}(x-b)\le2\rho\).
The estimate is valid also for rectangular matrices using the summed trace.

## Argument

### Combining the scales

We first give the argument that will choose a single correction for each assertion.
Use any von Neumann algebra with a faithful normal finite trace.
For a tuple take the direct sum trace, in particular treating tuples as elements of a direct sum algebra.
Use rank for the trace of the support and \(\|\cdot\|_2\) for the trace square norm.
By [C1928 (3)](Yin_C_A1928_v1.md#elementary-scale-comparisons) one has
\[
  D_t(S+T)\le4(D_t(S)+D_t(T)),\qquad
                   D_t(S+T)\le D_t(S)+\operatorname{rk}T .             \tag{4}
\]
Put \(d(t)=D_t(W)\) for a fixed affiliated operator \(W\), possibly in a different finite algebra, and \(v(t)=t^2 d(t)\).
Take a linear subspace \(\mathcal E\) of affiliated operators closed in measure.
Suppose
\[
 \begin{split}
 \inf_{B\in\mathcal E}D_t(X-B)&\le K d(t) \qquad(t>0),\\
 \operatorname{rk}(X-B_*)&\le K\operatorname{rk}W
                          \quad\text{for some }B_*\in\mathcal E,\\
 \text{each }A\in\mathcal E\text{ at each }s>0
     \text{ has } A&=L+R,\qquad L,R\in\mathcal E,\\
     \|L\|_2^2&\le K s^2 D_s(A),\qquad
          \operatorname{rk}R\le K D_s(A).
 \end{split}                                                         \tag{5}
\]
We may take \(K\ge1\).
We show that some \(B\in\mathcal E\) satisfies \(D_t(X-B)\le C_K d(t)\) simultaneously for every \(t\).
This adapts the [level selection in C1310 v2](Yin_C_A1310_v2.md#one-choice-for-all-large-thresholds) to control the full clipped square.

If \(W=0\), closedness gives \(X\in\mathcal E\).
Otherwise \(d\) decreases weakly to zero at infinity and \(v\) increases weakly, both continuously and strictly positive on positive scales.
Choose \(t_0>0\) with \(d(t_0)\ge\operatorname{rk}W/2\).
Given \(t_i\), take the first larger scale \(t_{i+1}\) with
\[
                d(t_{i+1})\le d(t_i)/2,\qquad
                       v(t_{i+1})\ge2v(t_i),                           \tag{6}
\]
if it exists.
At least one comparison in (6) is then equality.
An infinite sequence tends to infinity since \(t_{i+1}\ge2t_i\).
Write \(d_i=d(t_i),v_i=v(t_i)\).
Use \(B_0=B_*\), so \(D_{t_0}(X-B_0)\le2K d_0\), and at the other finite scales choose \(B_i\in\mathcal E\) with \(D_{t_i}(X-B_i)\le2K d_i\).

If the last scale is \(t_m\), we have \(v_\infty=\lim_{t\to\infty}v(t)\le 2v_m\) because \(d(t)\to0\).
In this case adjoin a last approximant \(B_\infty\in\mathcal E\) with
\[
                        \|X-B_\infty\|_2^2\le2K v_\infty .
\]
Here is a construction.
Choose \(s_j\to\infty\) with \(\sum_j d(s_j)<\infty\) and take approximants \(A_j\in\mathcal E\) with \(D_{s_j}(X-A_j)\le2K d(s_j)\).
Write \(X-A_j=L'_j+R'_j\) by the right spectral cut at \(s_j\).
The \(L'_j\) have squared norms at most \(2K v_\infty\), while the ranks of \(R'_j\) have finite sum.
One can take finite convex combinations from successive tails of the \(L'_j\) converging in square norm.
Indeed the infima of the norms in the convex hulls of the tails increase to a finite limit.
Choose combinations with norms tending to that limit.
The midpoints of any two choices lie in the convex hull of the earlier tail, so the parallelogram identity makes the choices Cauchy.
The corresponding combinations of \(R'_j\) tend to zero in rank by the rank sum bound.
The combinations of \(A_j\) thus converge in measure to the required \(B_\infty\), by closedness and completeness of the trace Hilbert space.

For each consecutive pair of approximants, including this last one when present, use the intermediate scale
\[
                  s=(v_{i+1}/d_i)^{1/2}
\]
where the next index can be \(\infty\).
It lies between \(t_i\) and \(t_{i+1}\) with the evident convention at infinity.
At that scale \(D_s(X-B_i)\le2K d_i\) and \(D_s(X-B_{i+1})\le2K v_{i+1}/s^2=2K d_i\) by the monotonicities.
Apply (4) and (5) at \(s\) to obtain
\[
       B_{i+1}-B_i=L_i+R_i,\qquad
       \|L_i\|_2^2\le16K^2v_{i+1},\qquad \operatorname{rk}R_i\le16K^2d_i,
       \qquad L_i,R_i\in\mathcal E .
\]

Take \(B=B_0+\sum_i R_i\), converging in measure by the summable ranks and the [finite trace measure topology](../audits/literature/FK86/Yin_U001.md#measure-topology-interface).
Every tail is supported on the right by the join of the corresponding right supports, with trace at most the tail sum.
At each finite chosen scale
\[
           X-B=(X-B_i)+\sum_{j<i}L_j-\sum_{j\ge i}R_j .
\]
The two sums have square norm at most \(C_K\sqrt{v_i}\) and rank at most \(C_K d_i\), respectively, by geometric summation.
This gives \(D_{t_i}(X-B)\le C_K d_i\) by (4).
Between two finite successive scales, use the earlier estimate and monotonicity of \(D_t\) if the first inequality of (6) is equality.
If the second is equality, use the later estimate and monotonicity of \(t^2D_t\).
For \(t>t_m\) after a last finite scale, the same expansion at \(\infty\), with no rank tail and one additional \(L_m\), gives \(\|X-B\|_2^2\le C_K v_\infty\le2C_K v_m\).
For \(t<t_0\) use the rank of \(X-B_*\) plus the rank tail starting at zero, at most \(C_K d_0\) together.

### Obtaining the actual rank bound

To prove the approximate rank test take two copies of \(M\) free over \(N\) in the [tracial amalgamated product of C1299](Yin_C_A1299_v1.md#free-amalgamation-and-subalgebras), using [GY19, Appendix A](../audits/literature/GY19/readme.md#the-two-factors-and-the-common-algebra).
Normalize the finite trace for the construction and restore the scale afterwards.
Use superscripts \(1,2\) for the embeddings and their normal extensions to affiliated operators.
Assume \(x\) has \(p\) input and \(q\) output coordinates, taking \(p=q=1\) for a single element.
Since \(b_j^1=b_j^2\), we have
\[
                        \operatorname{rk}(x^1-x^2)\le2\rho .
\]
Indeed the two copies of \(R_j\) together cost at most this rank, and the difference of the copies of \(L_j\) tends to zero in measure.
Compare the singular tail at each fixed positive height by intersecting with the kernel of \(R_j^1-R_j^2\), then let the height decrease to zero.

Let \(P\) be the graph projection of \(x\) on the \(p+q\) coordinates.
On affiliated columns this graph is the image of the stack of \(I_p,x\), obtained by the relative inverse.
The intersection of the two graph copies has dimension at least \(\dim I_p-2\rho\), since projection to the first coordinate block identifies it with \(\ker(x^1-x^2)\).
Use the [two-row calculation of C7 v13 (4)](Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) on the bounded complementary projections \(I-P^1,I-P^2\).
The [full expected support step there](Yin_C_A0007_v13.md#free-vertex-projections-with-a-common-kernel-of-full-expected-support) holds over an arbitrary tracial base.
In fact the two copies are free over \(N\) here by construction, so their matrix algebras are free over the matrix base by expanding centered products.
Cutting each row to the support of the expected common kernel and adding the complementary space to each individual kernel gives full expected support, exactly the hypotheses of that step.
Thus for this base support \(Q\), with \(s=\dim Q\) and \(a=\dim(P\wedge Q)\), we get
\[
             \dim(P^1\wedge P^2)=s-2(s-a)=2a-s.                       \tag{7}
\]
Indeed each restricted complementary projection has rank \(s-a\).

Inside \(Q\), remove its vertical part \(Q_v=Q\wedge(0\oplus I_q)\).
Its dimension is at most \(s-a\), since a graph meets the vertical subspace trivially.
The orthogonal remainder \(Q-Q_v\) is a graph over a submodule of the first block, computed over \(U_N\).
Explicitly take the map from this remainder to the first block and compose its relative inverse with projection from the remainder to the second block.
The resulting rectangular \(b\) is zero on the complement of the initial submodule and its graph contains the remainder.
Consequently
\[
           \dim(P\wedge P_b)\ge a-\dim Q_v\ge 2a-s\ge\dim I_p-2\rho,
\]
where \(P_b\) denotes its graph projection.
The first coordinate identifies the meet with \(\ker(x-b)\), proving the rank test.

### Application to the conditional sum

For (3) take the tuple \(X=(x_i)_i\), \(W=Y\), and \(\mathcal E\) the tuples over \(L^0(\mathcal N)\) with sum zero.
It is closed in measure by continuity of addition and closedness of the affiliated subalgebra, the latter also following by passage to bounded transforms and trace square limits.
For (5) at one scale, use [C1310 v2 (2)](Yin_C_A1310_v2.md#statement) and
\[
                  f(t)\le\min(1,t)\le 2f(t),\qquad f(t)=t/(1+t).
\]
To get the rank assertion in (5), take approximations at scales tending to zero, with tuple errors of \(D_t\) at most \(K_0 D_t(Y)\) for a constant \(K_0\) depending only on \(r\).
The right cut of each error above \(t\) has rank at most \(K_0\operatorname{rk}Y\) and its low part has norm at most \(t\).
Apply the approximate rank test to each of the first \(r-1\) entries, and set the last correction equal to minus the sum of those chosen.
The rank of its error is at most \(\operatorname{rk}Y\) plus the sum of the preceding error ranks.
This gives the required bound, also for \(r=1\).

For the last part of (5), for \(A=(a_i)\in\mathcal E\) let \(q\) be the join of the right cuts of \(|a_i|\) above \(s\).
Take \(L_i=a_i(1-q)\) and \(R_i=a_iq\) for the entries of the two parts.
The sum constraints persist.
The rank cost is at most \(r\tau q\le r D_s(A)\).
Each low squared norm is at most \(s^2 D_s(a_i)\), by comparison with the cut of that entry alone.
These verifications prove (3) by (5), with all trace and matrix conventions stated there.

### Coefficient recovery on one finite list of \(D\)-cosets

For \(A=\sum_{j=1}^h a_j z_j\in\mathcal S_F\) put \(T=(\sum_j z_j^*z_j)^{1/2}\).
Column polar decomposition gives \(z_j=c_j T\) with \(\sum_j c_j^*c_j=s(T)\).
Write \(V=\sum_j a_j c_j\).
As in [C581 (7)](Yin_C_A0581_v1.md#traces-of-intersections-of-large-spectral-subspaces), \(\|V\|\le\sqrt h\) and on the cut \(p=\mathbf1_{(s,\infty)}(T)\),
\(\|V p\|_2^2=\tau p\) by orthogonality of the different left cosets.
Let \(q=\mathbf1_{(s/\sqrt2,\infty)}(|A^*|)\).
Since \(V p=A T^{[-1]}p\), using the inverse between supports,
\[
           \tau p=\|q Vp\|_2^2+\|(1-q)V p\|_2^2
                            \le h\tau q+\tfrac12\tau p .
\]
Integrating the tail inequality and using equality of the positive tails of \(|A|\) and \(|A^*|\) gives
\[
                               D_s(T)\le4h D_s(A).                   \tag{8}
\]
In particular the coordinates are unique, and \(\mathcal S_F\) is closed in measure.
For a Cauchy sequence in this space, apply (8) to differences and use \(|z_j|^2\le T^2\) and the spectral dimension comparison on low spaces to see that all coordinate sequences are Cauchy in measure.
They have limits in \(U_D\), giving the limit of the original sequence.

The splitting in (5) follows here with \(R=A p\), \(L=A(1-p)\).
The rank of \(R\) is at most \(\tau p\le D_s(T)\).
The squared norm of \(L\) is at most \(h s^2 D_s(T)\) by the bound on \(V\).
Both belong to \(\mathcal S_F\) because it is a right module over \(U_D\).

We will also need an actual rank approximation in \(\mathcal S_F\) whenever
\[
        X-A_n=L_n+R_n,\qquad A_n\in\mathcal S_F,\quad
          L_n\to0\ \text{in measure},\quad \operatorname{rk}R_n\le\rho .
\]
A second auxiliary group, with infinite cyclic lamps, separates the unknown coefficients by a fixed matrix.
Use \((\bigoplus_{G/D}\mathbb Z)\rtimes G\) for the left action, with lamp \(z\) at \(D\) and \(z_j'=a_j z a_j^{-1}\) at \(a_j D\).
The \(z_j'\) are independent commuting Haar unitaries under the group trace, as their joint integer moments vanish off the zero multi-index.
Thus the matrix
\[
                       V'=\big((z_j')^k\big)_{0\le k<h,\,1\le j\le h}
\]
is an affiliated unit.
Indeed the joint law is product Haar by the moments and the Vandermonde determinant is nonzero off the pairwise diagonals of measure zero.

Set
\[
                   T_j(X)=a_j^{-1}\sum_{k=0}^{h-1}(V'^{-1})_{jk} X z^k .
\]
Then \(\sum_j a_j T_j(X)=X\) by the first row of \(V'\), and \(T_j(A_n)\) is precisely coefficient \(j\) in \(U_D\), since \(z\) commutes with \(U_D\).
Each \(T_j(L_n)\to0\) in measure by continuity of multiplication and \(\operatorname{rk}T_j(R_n)\le h\rho\).
The approximate rank test on the inclusion of \(\mathcal N(D)\) in this auxiliary group algebra gives \(b_j\in U_D\) with \(\operatorname{rk}(T_j(X)-b_j)\le2h\rho\).
It follows by summation and the original subgroup inclusion that
\[
                      \operatorname{rk}(X-\textstyle\sum_j a_j b_j)
                                             \le 2h^2\rho.             \tag{9}
\]

### The mixed differences and their common right action

Use the order-two lamps, involutions \(T_{Ia}\) and product
\[
       \Lambda=\prod_{I\in\mathcal J}(1-T_I),\qquad T_I=\prod_a T_{Ia}
\]
of [C1928 (4)–(8)](Yin_C_A1928_v1.md#one-independent-coordinate-per-tuple-and-list).
In particular \(T_I\) uses a separate pair of lamp positions for every list, on the \(G\)-set \(G/H_{a i_a}\), acting on the left at \(g_{a i_a} H_{a i_a}\) and on the right at \(H_{a i_a}\).
The second index \(a\) here is a list number, unrelated to the representatives \(a_j\) of the \(D\)-cosets.
The expansion of \(\Lambda\) has \(n=2^{|\mathcal J|}\) signed terms \(u_S X v_S^{-1}\), one per subset \(S\) of \(\mathcal J\).
The idempotent expansion and the [removal of empty tuples](Yin_C_A1928_v1.md#removing-all-the-empty-intersections) there use no finiteness of any nonempty coset intersection.
In particular
\[
          D_t(\Lambda X)\le C\sum_a\inf_{Y\in\mathcal S_a} D_t(X-Y).
                                                                         \tag{10}
\]
Every \(v_S\) commutes with \(U_D\), since \(D\) fixes all its lamp positions.
Thus \(\Lambda\) is right \(U_D\)-linear and vanishes on \(\mathcal S_F\) by (4) of C1928.
The [orthogonality identity (9) there](Yin_C_A1928_v1.md#the-remaining-translates) does not need finiteness and gives
\[
                       \|\Lambda W\|_2^2=n\|W-P_F W\|_2^2.            \tag{11}
\]
Here \(P_F\) is Fourier restriction, equal on bounded operators to \(\sum_j a_j E_D(a_j^{-1}W)\) with the trace-preserving subgroup expectation \(E_D\).

For \(S\ne S'\) consider the intersection of \(v_S G v_S^{-1}\) and \(v_{S'}G v_{S'}^{-1}\).
In the notation of C1928 it consists exactly of the common conjugates of elements of
\[
                       K=\bigcap_{I\in S\triangle S'} H_I ,
\]
since the stabilizer of \(v_S^{-1}v_{S'}\) is \(K\).
In particular \(D\le K\) and \([K:D]\le l\).
For a projection \(p\in\mathcal N(G)\) and its translates \(p_S=v_S p v_S^{-1}\), this gives
\[
              \tau(p_S p_{S'})=\|E_K p\|_2^2
                             \le l\|E_D p\|_2^2 .                    \tag{12}
\]
Indeed only the identical Fourier coefficients at the common conjugates contribute.
For \(Z\ge0\) bounded in \(\mathcal N(K)\), expand \(Z^{1/2}\) on the finitely many left cosets of \(D\) there, using the bounded coefficients from subgroup expectation.
The square of the norm of the sum on each vector is at most \(l\) times the sum of the squares, giving \(Z\le l E_D Z\) since the cross terms vanish under expectation.
Apply this to \(Z=E_K p\), multiply in the trace by \(Z\) and use \(E_D E_K=E_D\).
This proves (12).

### A bound at a single scale for the union of cosets

We show
\[
              \inf_{B\in\mathcal S_F}D_t(X-B)\le C D_t(\Lambda X)
                                  \qquad(t>0).                       \tag{13}
\]
Scale to \(t=1\) and first assume \(X\) bounded.
Choose a small \(0<\epsilon<1\), to be fixed in terms of \(n,l\).
Use the functional of [C1310 v2 (4)](Yin_C_A1310_v2.md#a-single-scale-and-the-two-variables) in one variable with the new correction space.
Minimize up to \(0<\delta<1\) over bounded \(B\in\mathcal S_F\) and bounded invertible \(b\in\mathcal N(D)\) the quantity
\[
           \tau\log(I+Z^*Z)+\epsilon\tau(b^*b-I-\log(b^*b)),
                      \qquad Z=(X-B)b .
\]
Both terms are nonnegative.
By the polar and clipping argument in C1310 we can take \(0<b\le I\), keeping bounded invertibility.
Indeed removing a right unitary preserves both traces and clipping \(b\) from above at one decreases the penalty weakly and does not increase the first term, by writing its positive input as \(I+|X-B|b^2|X-B|\) under the trace.

Put \(A=Z^*Z\), \(d=\tau f(A)\), \(p=\mathbf1_{(1,\infty)}(|Z|)\).
The proof of [C1310 v2 (5)–(6)](Yin_C_A1310_v2.md#a-single-scale-and-the-two-variables) varies only \(b\), so gives
\[
             \|E_D f(A)-\epsilon(I-b^2)\|_1\le C\sqrt{\delta}.         \tag{14}
\]
Indeed variation by \(b e^{sH}\) on the right, with \(H\) a selfadjoint contraction over \(D\), costs at most
\(2s\tau(H(E_D f(A)-\epsilon(I-b^2)))+Cs^2\)
by the trace tangent bound there applied to \(I+A^{1/2} e^{2sH} A^{1/2}\) and multiplicativity for the bounded invertible penalty.
Take \(H\) equal to the negative sign of the difference and \(s=\sqrt\delta\).
The constants here and until choosing \(\epsilon\) do not depend on it.
Since \(p\le 2 f(A)\), (12) and (14) imply
\[
         \tau(p_S p_{S'})\le 2 l\big(\epsilon\tau p+C\sqrt\delta\big),
                       \qquad \tau p\le2d .                           \tag{15}
\]
In fact \(\tau((E_D p)^2)\le2\tau((E_D p) E_D f(A))\) and \(E_D p\) is a contraction.

Now \(\Lambda Z=(\Lambda X)b\).
Apply the join argument of [C1928 (10)](Yin_C_A1928_v1.md#the-remaining-translates) using (15) for each pair.
In detail, for \(S\) nonempty sum the \(p_S\) to \(A'\), with support \(J'\).
Since \(J'\le2A'+(A'-J')^2\) and
\(\tau((A'-J')^2)\le\tau((A')^2-A')\),
we have \(\tau(pJ')\le C(\epsilon d+\sqrt\delta)\).
Enlarging \(J'\) to the join with the right cut of \(|\Lambda Z|\) above one increases this bound by at most \(D_1(\Lambda X)\).
On the complementary subspace \(Z\) has norm at most \(n\), since the other \(n-1\) terms and their signed sum with \(Z\) each have norm at most one there.
For \(R=\mathbf1_{(2n,\infty)}(|Z|)\le p\), left multiplication by the partial inverse of \(Z\) on this cut bounds the compression of the complementary subspace into \(R\) by \(1/2\).
Consequently
\[
                \tau R\le C\big(\epsilon d+\sqrt\delta+D_1(\Lambda X)\big).
                                                                         \tag{16}
\]

Set \(Z_0=Z(I-R)\) and \(C_0=P_F Z_0\in\mathcal S_F\), bounded by the conditional expectation formula.
The difference \(\Lambda Z_0-\Lambda Z\) has rank at most \(n\tau R\), and \(\Lambda Z_0\) has norm at most \(2n^2\).
By (11) and (4),
\[
             \|Z_0-C_0\|_2^2\le C\big(D_1(\Lambda X)+\tau R\big).
\]
Replace \(B\) by \(B+C_0 b^{-1}\), allowed because \(\mathcal S_F\) is a right \(U_D\)-module.
This changes \(Z\) to \(Z-C_0\) and leaves the penalty unchanged.
By the trace tangent bound as in [C1310 v2 (10)](Yin_C_A1310_v2.md#removing-the-conditional-means),
\[
        d\le\delta+\|(Z-C_0)(I+A)^{-1/2}\|_2^2
             \le\delta+2\|Z_0-C_0\|_2^2+2\tau R .
\]
Here \(ZR(I+A)^{-1/2}\) is a contraction of rank at most \(\tau R\).
Together with (16) this gives
\[
                        d\le C\big(D_1(\Lambda X)+\sqrt\delta+\epsilon d\big).
\]
Choose \(\epsilon\) so the last term can be absorbed.
Taking traces in (14) bounds \(d+\tau(I-b^2)\) by a constant times \(D_1(\Lambda X)+\sqrt\delta\).

For completeness put \(K=b(I+A)^{-1}\).
Completing the square in the variable \(K\) gives
\[
      \tau f(|X-B|^2)\le\|(X-B)K\|_2^2+\|I-K\|_2^2
                           \le 3d+2\tau(I-b^2).
\]
Indeed the minimum of the middle expression is attained at \((I+|X-B|^2)^{-1}\).
For the upper bound use \(I-K=I-b+b f(A)\).
Since \(D_1(X-B)\le2\tau f(|X-B|^2)\), letting \(\delta\) decrease to zero proves (13) for bounded inputs.
Cutting any affiliated input on the right at large absolute value changes it by terms of rank tending to zero.
Each perturbation of rank \(\eta\) changes the two sides of (13) by at most \(\eta\) and \(Cn\eta\), respectively, by (4).
This proves (13) generally.

### Conclusion on the common support

Use (5) with \(\mathcal E=\mathcal S_F\) and \(W=\Lambda X\).
Closedness and splitting were proved at (8).
The first hypothesis holds by (13).
As the scale tends to zero, take approximate choices in (13) with an additive error tending to zero.
Cutting the errors at the respective scales yields an error tending to zero in measure plus one of rank bounded by \(C\operatorname{rk}(\Lambda X)\) if \(\Lambda X\ne0\), by allowing twice the bound in (13).
If \(\Lambda X=0\), (13) at one scale and closedness give \(X\in\mathcal S_F\).
Thus (9) gives the rank hypothesis of (5) in every case.
We obtain one \(B\) for all scales, giving (1) by (10).

Every element of \(\mathcal S_F\) lies in every \(\mathcal S_a\).
Indeed each \(a_j D\) in \(F\) is contained in some \(F_I\) because \(a_j\) belongs to such a set and \(D\le H_I\).
Consequently \(a_j U_D\subseteq b_I U_{H_I}\subseteq g_{a i_a} U_{H_{a i_a}}\) for that \(I\) and each \(a\).
Conversely all the \(b_I U_{H_I}\) lie in \(\mathcal S_F\) by [finite-index expansion on cosets](Yin_C_A0581_v1.md#commensurate-subgroups-and-cyclic-coefficients).
The first equality of (2) follows by (1) at \(t=1\) and these containments.
For both (1) and (3), take fixed approximants where necessary and apply the [limits and integrations in C1928](Yin_C_A1928_v1.md#limits-logarithms-and-matrices).
This gives rank, powers \(0<p\le2\) and the regularized logarithmic comparisons.
Rectangular versions of (1) follow entrywise with the same matrix approximants, at cost depending on the sizes.
In (3) the proof works in the common amplification itself, since the rank test and the estimates in (5) have constants independent of the total trace.

## Current assessment

[Selected decision](#decision-reviewed-common-direction)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T09:21 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Approximation on commensurate directions, equality of the simultaneous measure closures, conditional cancellation at all scales and the approximate rank test. |
| argument | [Argument](#argument) | All proofs through (14) and (16), including the choice of scales, the two group extensions and the uniformity assertions. |
| dependency | [C1928](Yin_C_A1928_v1.md#decision-reviewed-finite-common-support) | Mixed lamps through empty-tuple removal, Hilbert space identity, tail method, elementary comparisons and integrals. |
| dependency | [C1310 v2](Yin_C_A1310_v2.md#decision-reviewed-conditional-tails) | First estimate at a prescribed scale, level choice, trace tangent bound and the variational method adapted here. |
| dependency | [C1299](Yin_C_A1299_v1.md#decision-reviewed-simultaneous-inclusions) | Tracial construction and normal inclusions in the amalgamated product. |
| dependency | [C7 v13](Yin_C_A0007_v13.md#decision-vertex-graph-ranks) | Free projections with full expected support and the two-row identity (4) applied to graph projections over the given base. |
| dependency | [C581](Yin_C_A0581_v1.md#decision-reviewed-coset-sums) | Finite-index expansion and column normalization with orthogonality. |
| dependency | [GY19](../audits/literature/GY19/readme.md#the-two-factors-and-the-common-algebra) | Appendix A, the amalgamated product with normal expectations as used in C1299. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Completeness in measure for finite traces and continuity of operations. |
| support | [C1930](Yin_C_A1930_v1.md#intersection-of-the-two-spaces-of-finite-sums) | The finite expansion for normal subgroups as a point of comparison. |

### Decision reviewed-common-direction

| Field | Value |
| --- | --- |
| date | 2026-12-26T09:27 |
| status | proved |
| reason | I accept the proof for commensurate directions and the all-scale conditional estimate, including the rank approximation by one element of a unital tracial subalgebra and the stated constants. The comparisons for families concern the corrected errors. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Approximation on commensurate directions, equality of the simultaneous measure closures, conditional cancellation at all scales and the approximate rank test. |
| argument | [Argument](#argument) | All proofs through (14) and (16), including the choice of scales, the two group extensions and the uniformity assertions. |
| dependency | [C1928](Yin_C_A1928_v1.md#decision-reviewed-finite-common-support) | Mixed lamps through empty-tuple removal, Hilbert space identity, tail method, elementary comparisons and integrals. |
| dependency | [C1310 v2](Yin_C_A1310_v2.md#decision-reviewed-conditional-tails) | First estimate at a prescribed scale, level choice, trace tangent bound and the variational method adapted here. |
| dependency | [C1299](Yin_C_A1299_v1.md#decision-reviewed-simultaneous-inclusions) | Tracial construction and normal inclusions in the amalgamated product. |
| dependency | [C7 v13](Yin_C_A0007_v13.md#decision-vertex-graph-ranks) | Free projections with full expected support and the two-row identity (4) applied to graph projections over the given base. |
| dependency | [C581](Yin_C_A0581_v1.md#decision-reviewed-coset-sums) | Finite-index expansion and column normalization with orthogonality. |
| dependency | [GY19](../audits/literature/GY19/readme.md#the-two-factors-and-the-common-algebra) | Appendix A, the amalgamated product with normal expectations as used in C1299. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Completeness in measure for finite traces and continuity of operations. |
| support | [C1930](Yin_C_A1930_v1.md#intersection-of-the-two-spaces-of-finite-sums) | The finite expansion for normal subgroups as a point of comparison. |
| review | [R1897](../audits/reviews/Yin_R_A1897_v1.md#finding) | Independent review of all three assertions and the supporting free product and conditional steps. |
