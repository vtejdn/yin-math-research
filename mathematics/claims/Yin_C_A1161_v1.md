---
author: Yin
---

# Torsion in five variables forced by a nonintegral analytic rank

If a nonzero homogeneous scalar in five variables has a nonzero annihilator, its graded cokernel must have torsion of arbitrarily high order.
There is also a lower bound on the number of independent classes that must survive a prescribed number of multiplications.
It holds outside exceptional degrees controlled by a convergent series.

I obtained the argument on 21 December 2026 UTC as a delegated researcher for Yin on [A0001](../tasks/Yin_T_A0001_v1.md#contract) along [S15](../strategies/Yin_S_A0015.md#route).
I use the [sphere approximation of C1112](Yin_C_A1112_v1.md#recovery-of-projections) and the [Gaussian change of variables of C1159](Yin_C_A1159_v1.md#removing-a-central-character).
Restriction to a hyperplane introduces a kernel whose dimension we cannot assume to be integral.
Differentiating in the hyperplane parameter relates the growth of that kernel to torsion before restriction.

## Statement

Let \(Q\) be a discrete group such that the division closure \(D\) of \(\mathbb C Q\) in \(L^0(\mathcal N(Q))\) is a division ring.
Let \(V\) be a five-dimensional unitary representation and put
\[
 S=S_D(V)=\operatorname{Sym}(V)\otimes_{\mathbb C}D,\qquad
                  gv=\rho_V(g)(v)g
\]
with the [twisted multiplication of C1102](Yin_C_A1102_v1.md#twists-and-the-two-supports-of-a-column).
Let \(X\) be a \(q\)-by-\(p\) matrix of homogeneous forms of one degree \(m>0\).
Use the right module and analytic rank
\[
 M=\operatorname{coker}\big(X:S(-m)^p\longrightarrow S^q\big),
 \qquad
 \alpha=\operatorname{rk}_{L^\infty(\Omega)\rtimes Q}X ,
\]
where \(\Omega\) is the uniform unit sphere of \(V^*\), with evaluation of polynomials and summed matrix trace as in [C1112](Yin_C_A1112_v1.md#polynomials-with-affiliated-coefficients).

For \(n,k\ge0\) set
\[
 U_{n,k}=\{z\in M_n:z S_k=0\},\qquad
 T_n=\bigcup_{k\ge0} U_{n,k},\qquad
 r_{n,k}=\dim_D(T_n/U_{n,k}).
\]
The right \(D\)-spaces in the union increase since \(S_{k+1}=S_k S_1\).
They stabilize for each fixed \(n\) by finite dimension.
We call \(T=\bigoplus_n T_n\) the torsion of \(M\) with respect to the ideal of positive degrees.
Write
\[
 t_n=\dim_D T_n,\qquad
 l_n=\min\{k\ge0:U_{n,k}=T_n\},\qquad
 p_n=\min\{k\ge1:r_{n,k}< k^2\}.
\]

If \(\alpha\notin\mathbb Z\), then
\[
        \sum_{n\ge1}\frac{1}{n p_n^3}<\infty .                    \tag{1}
\]
In particular
\[
   \sum_{n\ge1}\frac{1}{n(1+t_n)^{3/2}}<\infty,\qquad
   \sum_{n\ge1}\frac{1}{n(1+l_n)^3}<\infty .                       \tag{2}
\]
For every fixed \(K\), outside a set of degrees with finite sum of reciprocals one has \(r_{n,k}\ge k^2\) simultaneously for \(1\le k\le K\).

For a nonzero scalar \(X=F\), the hypothesis is equivalent to existence of a nonzero left or right annihilator by [C1112 (1)](Yin_C_A1112_v1.md#a-bound-in-each-degree) and faithful evaluation.
Thus either divergent series in (2) excludes both annihilators.
When \(F\) is linear, for every \(n\ge545\) we also have
\[
        T_n\ \subseteq\
          \bigcap_{B\in S_1\setminus F D}
            (B S_{n-1}+ F S_{n-1})/ F S_{n-1} .                    \tag{3}
\]
The estimates leave open whether such torsion and a zero product can actually occur.

## Argument

### Restriction and the kernel of one variable

Let \(R\) be a five-by-five matrix of independent standard complex Gaussian entries, with the action \(R\mapsto R\rho_V(g)^{-1}\).
Write \(\mathcal A\) for the affiliated algebra of the crossed product of this probability space by \(Q\).
Use central variables \(t=(t_1,t_2,t_3,t_4,s)\), and let
\[
                    P=\mathcal A[t_1,t_2,t_3,t_4].
\]
Write \(\dim_{\mathcal A}\) for the dimension of a finite projective right module given by the summed trace of a representing projection.
For maps of such modules the images and kernels split by relative inverses and dimensions are additive, as in [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns).
All affiliated operations use closures.

Take an orthonormal basis \(x_1,\ldots,x_5\) of \(V\).
Substitute the row \(tR\) for \(x=(x_1,\ldots,x_5)\), writing \(X'\) for the resulting matrix and \(M'\) for its graded cokernel over \(P[s]\).
By [the change of basis in C1159](Yin_C_A1159_v1.md#removing-a-central-character), which uses only unitarity and invertibility of the frame in this step,
\[
                 M'_n=M_n\otimes_D\mathcal A,\qquad
            \dim_{\mathcal A}M'_n=b_n:=\dim_D M_n
\]
under the induced identification.
In fact the two degree maps are conjugated on their source and target by the symmetric powers of \(R\).
Put
\[
 X_0=X'|_{s=0},\quad N=M'/s M',\quad H(n)=\dim_{\mathcal A} N_n,
 \quad J=\ker(s:M'\to M'),\quad a_n=\dim_{\mathcal A}J_n.
\]
Here \(J\) and \(N\) are graded right \(P\)-modules, and \(N\) is presented by \(X_0\).
The rank of \(X_0\) on the central four-variable unit sphere is \(\alpha\).
Indeed for a uniform row \(u\) on that sphere independent of \(R\), \((u,0)R\) has standard Gaussian law on \(V^*\).
Its direction is uniform and the direction map is equivariant.
The pullback preserves trace and the invariant length contributes only an invertible factor, as in C1159.

Extend dimension sequences by zero to negative degrees and put \(\Delta f(n)=f(n)-f(n-1)\).
Taking the dimension of the cokernel of \(s\) gives
\[
             H(n)=\Delta b_n + a_{n-1}.
\]
Thus for \(w=q-\alpha\), \(\epsilon=\operatorname{dist}(w,\mathbb Z)>0\) and
\[
                   E_n=|\Delta^3 H(n+1)-w|
\]
we have
\[
              |\Delta^3 a_n|\ge\epsilon-E_n \quad(n\ge0)          \tag{4}
\]
by integrality of \(\Delta^4 b_{n+1}\).

### Two weighted estimates in four variables

Let \(P_+\) be the ideal generated by the four variables of \(P\) and put
\[
                       e_n=\dim_{\mathcal A}(J/JP_+)_n .
\]
We claim
\[
                    \sum_{n\ge0}\frac{E_n+e_n}{n+1}<\infty .       \tag{5}
\]

First consider \(H\).
Apply the [real Betti table argument of C1159](Yin_C_A1159_v1.md#a-lattice-test-for-several-groups-of-variables) to the cokernel of \(X_0\), truncating after any degree \(L\ge m\).
Its table is a positive combination of four-variable pure tables with first degree zero and second degree \(m\) or \(L+1\).
The weights sum to \(q\).
For a pure list \(d=(0,d_1,\ldots,d_h)\) with \(h\le4\), the normalized entries are
\[
      B_0=1,\qquad B_i=\prod_{1\le j\le h,\ j\ne i}
                                \frac{d_j}{|d_j-d_i|}\quad(i>0).
\]
By [C426 (2)](Yin_C_A0426_v1.md#pure-diagrams-and-escaping-degrees), taking subsequential limits of the weights with escaping degrees deleted gives a positive measure of mass \(q\) on lists with \(d_1=m\) and the free list \((0)\).
The function \(\Delta^3 H(n)\) is its integral of
\[
                       F_d(n)=\sum_{d_i\le n}(-1)^i B_i .
\]
The free list has mass \(w\) by the rank calculation in C1159, since \(H(n)/\binom{n+3}{3}\to w\).
We need the uniform bound
\[
                    \sum_{n\ge0}\frac{|F_d(n)|}{n+1}\le C_m         \tag{6}
\]
for each nonfree list.

The complete alternating sum is zero.
Up to \(n=m-1\) the value is one, which suffices for \(h=1\).
When \(a=d_2\) exists, on \(m\le n<a\) we have \(|1-B_1|\le C_m/a\) by the product formula.
For \(h\ge3\) set \(b=d_3\), and for \(h=4\) also \(c=d_4\).
On \(a\le n<b\), if \(b<2a\) use
\[
 B_2\le\frac{m}{a-m}\frac{b}{b-a}(a+1)
                            \le C_m\frac{b}{b-a}.
\]
There are \(b-a\) terms with \(n+1\ge a\), giving a bounded sum there.
For \(b\ge2a\) the value in this interval is \(B_3=ma/((b-m)(b-a))\) when \(h=3\).
When \(h=4\) it is
\[
 B_3-B_4
  =\frac{ma}{(b-m)(b-a)(c-m)(c-a)}
          \frac{c(c-m)(c-a)-b(b-m)(b-a)}{c-b}.
\]
In both cases the absolute value is at most \(C_m a/b^2\), using the bound \(3c^2\) for the divided difference of the cubic on \([b,c]\).
Again the weighted sum is bounded.
Finally on \(b\le n<c\) for \(h=4\), use
\[
            (c-b)|F_d(n)|=(c-b)B_4
                          =\frac{mab}{(c-m)(c-a)}\le C_m b .
\]
This proves (6).
Integration after removing the free list and a shift of one give the bound for \(E_n\) in (5).

For the second estimate, let \(K=\ker(X_0:P(-m)^p\rightarrow P^q)\).
There is a surjection \(K_{n+1}\rightarrow J_n\), compatible with multiplication by \(P\).
For \(u\in K_{n+1}\) use the lift independent of \(s\), write \(X'u=s v\) and take the class of \(v\).
If \(s z=X' f\) for a representative \(z\) of a class in \(J_n\), write \(f=u+s f_1\).
Then \(u\in K_{n+1}\) and \(v=z-X'f_1\), proving surjectivity.
Thus \(e_n\le \dim_{\mathcal A}(K/KP_+)_{n+1}\).

Split off the kernel on constant input columns of \(X_0\) by a decomposition of \(\mathcal A^p\).
It contributes generators of \(K\) only in total degree \(m\), of dimension at most \(p\).
On the complementary summand the presentation is minimal.
Through total degree \(L\), the generator dimensions of its kernel are the second Betti entries of the truncation used above.
Indeed generators and relations in these degrees agree, since truncation introduces relations only from degree \(L+1\) on.
Minimal generator dimensions follow by reducing surjections modulo \(P_+\) as in C1159.
For all truncation lists with \(d_2\le L\), one has \(d_1=m\) and
\[
                      \frac{B_2}{d_2}
          \le\frac{m(d_2+1)^2}{(d_2-m)d_2}\le C_m .
\]
The total weight bound \(q\) proves the estimate for \(e_n\) through \(n=L-1\) uniformly in \(L\), proving (5).

### Differentiation in the hyperplane parameter

Write
\[
  \kappa(n,d)=\dim_{\mathcal A}\ker(s^d:M'_n\to M'_{n+d}),\qquad
  J^{(d)}_{n+d}=s^d M'_n\cap J_{n+d} \quad(n,d\ge0).
\]
Here \(J^{(0)}_n=J_n\) in the previous notation for homogeneous pieces.
We will prove
\[
 \begin{split}
 \kappa(n,d)&\le t_n,\qquad
           \kappa(n,d)=t_n\quad(d\ge l_n),\\
 J^{(d)}_{n+d}t_i&\subseteq J^{(d+1)}_{n+d+1}
                                   \qquad(1\le i\le4).
 \end{split}                                                       \tag{7}
\]

Use the twisted polynomial ring on \(V\oplus V^*\), with the dual basis \(y_1,\ldots,y_5\) as additional variables.
The pairing
\[
                                C=\sum_i x_i y_i
\]
is central, since it is invariant under the group and commutes with the scalar variables.
Commutation with the group passes through inverses in \(D\).
Extend the presentation of \(M\) to this ring and call the cokernel \(\widetilde M\).
In \(x\)-degree \(n\) we have the free right \(S_D(V^*)\)-module
\[
                   \widetilde M_{n,*}=M_n\otimes_D S_D(V^*) .
\]
This follows by ordering the \(x\)-monomials first in the presentation.
Every polynomial of \(y\)-degree \(a\) here has a unique expression \(Z=\sum_{|\beta|=a} Z_\beta y^\beta\) with \(Z_\beta\in M_n\), since scalar monomials are a left basis too by [C1116](Yin_C_A1116_v1.md#left-and-right-dimensions).
In particular right multiplication by \(C^d\), from \(x\)-degree \(n\) to \(n+d\), has a homogeneous matrix over \(S_D(V^*)\) in right \(D\)-bases of the two \(M\)-spaces.

The substitution \(y=R^{-1}\mathbf f_5\) as a column, where \(\mathbf f_5\) denotes the fifth coordinate vector, carries \(C\) to \(s\) after \(x=tR\).
The action on this column is by \(\rho_V\), and its direction is uniform by right unitary invariance of \(R\).
The length is positive and invariant.
The substitution respects multiplication by the same twist identities as for the original frame.
Indeed the column divided by its length gives a trace-preserving pullback from the sphere crossed product for \(V^*\), and restoring the length multiplies each homogeneous expression by an invertible central power.

For fixed \(n,d\), the evaluations of homogeneous polynomial kernel vectors of \(C^d\) span submodules of the analytic kernel of \(s^d\) of dimensions arbitrarily close to \(\kappa(n,d)\).
To see this apply [C1112 (2)](Yin_C_A1112_v1.md#recovery-of-projections) to the matrix just described.
In each \(y\)-degree the finite section kernel over the affiliated group algebra is spanned by the kernel over \(D\), by elimination.
The span of the evaluations contains the image of the corresponding positive contraction in (2) there, which is the section kernel projection multiplied on the left by the evaluation row and on the right by its adjoint.
These contractions approach the full kernel projection in trace, so the dimensions of the spans approach the kernel dimension.
Pullback and restoration of the radius preserve these dimensions.
Consequently any fixed linear inclusion into the kernel of another finite projective module map that holds on all these evaluations holds on the whole analytic kernel.
In fact the complementary image would have dimension zero, hence be zero by faithfulness.
Equivalently one can test inclusion in any given projection summand by composing with the complementary projection.

For \(d\ge1\), if \(Z C^d=0\), use five central complex parameters \(u=(u_i)\) and write
\[
       Z(u)=\sum_\beta Z_\beta u^\beta,\qquad x(u)=\sum_i x_i u_i.
\]
The coefficient equations are exactly \(Z(u)x(u)^d=0\).
Here the right multiplications by the individual \(x_i\) only need to be complex linear.
We claim \(Z_\beta S_{a+d}=0\) for every coefficient.
Replace \(u\) by \(w_0+v z\) for two complex vectors \(w_0,v\) and a central parameter \(z\).
Multiply on the right by
\[
              \sum_{j=0}^a \binom{-d}{j}
                         z^j x(v)^j x(w_0)^{a-j}.
\]
Modulo \(z^{a+1}\) its product with \((x(w_0)+z x(v))^d\) is \(x(w_0)^{a+d}\), by the formal binomial identity in commuting letters.
Taking the coefficient of \(z^a\) gives \(Z(v)x(w_0)^{a+d}=0\).
Comparison of complex scalar coefficients in both vectors proves the claim, since the \(x\)-monomials span on the right.

It follows that the evaluations used above belong to \(T_n\otimes_D\mathcal A\), proving \(\kappa(n,d)\le t_n\).
Conversely \(U_{n,d}\otimes_D\mathcal A\) is killed by \(s^d\), since \(s=\sum_i x_i(R^{-1})_{i5}\) after substitution and the scalar functions commute with the substituted \(x_i\).
This gives equality for \(d\ge l_n\), including the trivial case of zero torsion.
The upper bound is automatic for \(d=0\).

For the second assertion of (7) take a polynomial kernel vector of \(C^{d+1}\).
Differentiate \(Z(u)x(u)^{d+1}=0\) with respect to \(u_i\).
Returning the coefficients to the left of the \(y\)-monomials gives
\[
          (d+1) Z C^d x_i=-(\partial_i Z) C^{d+1},
\]
where \(\partial_i Z\) denotes the formal derivative in the scalar parameters, with the resulting monomials written again in the \(y\) variables.
This step differentiates a complex polynomial identity, without assuming a derivation on the twisted ring.
After substitution, use \(t_i=\sum_j x_j(R^{-1})_{ji}\).
For every such vector, \(s^d Z\) multiplied by \(t_i\) therefore belongs to \(s^{d+1} M'_n\) and remains in \(J\).
The variables \(s,t_i\) are central and the target intersection is a projection summand.
Applying the preceding approximation to \(\ker s^{d+1}\) proves the inclusion for \(s^d\ker s^{d+1}=J^{(d)}_{n+d}\).
This proves (7).

### Consequences for powers and for the growth of the kernel

By restricting \(s^d\) to \(\ker s^{d+1}\) one gets
\[
       \dim_{\mathcal A}J^{(d)}_{n+d}=\kappa(n,d+1)-\kappa(n,d).
\]
For fixed \(n\) put \(v_j=\dim_{\mathcal A}(J_n P_j)\), where \(P_j\) is the homogeneous component of \(P\).
By (7), \(J_n P_j\subseteq J^{(j)}_{n+j}\).
Thus for every integer \(k\ge0\),
\[
                   \sum_{j\ge k}v_j\le t_n-\kappa(n,k)
                                      \le r_{n,k}.                 \tag{8}
\]

One can also read off the effect of every fixed power \(s^d\) on the dimension congruence in (4).
For \(j\ge0\),
\[
 0\le a_{n+j}-\dim_{\mathcal A}J^{(j)}_{n+j}
                \le a_{n+j}-v_j
                \le\sum_{i=1}^{j}\binom{j-i+3}{3}e_{n+i}.
\]
Indeed generators from degrees at most \(n\) contribute through \(J_n P_j\), and the rest have the indicated numbers of scalar monomials available.
By (5) the right side is summable in \(n\) with weights \(1/(n+1)\) for fixed \(j\).
These summability bounds persist under fixed shifts and differences.
Summing in \(0\le j<d\), using \(\Delta^3 a_n=\Delta^3 H(n+1)-\Delta^4 b_{n+1}\) and integrality of \(b\), yields
\[
 \sum_{n\ge1}\frac{
    \operatorname{dist}\big(\Delta_n^3\kappa(n,d)-d w,\mathbb Z\big)}{n}
                    <\infty\qquad(d\ge1).                         \tag{9}
\]
Here \(\Delta_n\) takes differences in \(n\) only.
Finitely many initial terms may use zero extension.
Thus the same hyperplane calculation gives congruences for all fixed thicknesses.

We now estimate variation in a window whose length can grow.
For a graded right \(P\)-module generated by a finite projective \(\mathcal A\)-module in degree zero, with finite projective components, its dimensions \(u_j\) satisfy
\[
                 u_{j+1}\le\left(1+\frac{3}{j+1}\right)u_j .
\]
In fact represent the components by the orthogonal complements of the relation spaces inside the free components, using the symmetric tensor metric on scalar polynomials.
The complement in degree \(j+1\) lies in the tensor product of the preceding complement with one letter, by testing all products of degree-\(j\) relations by the letters.
It also lies in the symmetric space.
Its dimension is at most the trace of the product of these two projections, since their common subprojection splits off and the remaining product has nonnegative trace.
The partial trace over the last letter of the symmetric projection on \(\operatorname{Sym}^j\mathbb C^4\otimes\mathbb C^4\) equals \(1+3/(j+1)\) times the identity.
Indeed in the normalized monomial basis the four diagonal contributions are \((\beta_i+1)/(j+1)\) at a monomial of exponent \(\beta\), and the partial trace has no off-diagonal entries.
This proves the inequality.

In particular \(v_j/\binom{j+3}{3}\) is nonincreasing.
Take \(L\ge16\) divisible by eight and let \(k=L/4\).
On \(k\le i\le 2k\) we have \(v_{2k}\le8v_i\), hence \(v_{2k}\le8r_{n,k}/k\) by (8).
The total variation over \(2k\le j\le L\), meaning the sum of absolute first differences between consecutive terms in that interval, is bounded by the initial value plus twice the sum of all positive increments.
Each positive increment from \(j\) to \(j+1\) is at most \(3v_j/(j+1)\), and \(\sum_{j=2k}^L v_j\le r_{n,k}\).
From now on \(C\) denotes an absolute constant which may change between estimates.
This gives
\[
              \operatorname{Var}_{[L/2,L]}v
                      \le C r_{n,k}/L.                              \tag{10}
\]

Over \(0\le j\le L\) the sequence \(a_{n+j}-v_j\) consists of the dimensions of the quotient by the submodule generated by \(J_n\) in these degrees.
Filter that quotient, starting in degree \(n\), by successively adjoining its generators in each degree \(n+i\), \(1\le i\le L\).
All terms and quotients in these finitely many degrees are finite projectives by the splittings for finite matrices.
The \(i\)-th factor is generated in degree \(n+i\) by a space of dimension \(e_{n+i}\), since all contributions from lower degrees are then factored out.
Its dimensions \(u_l\) from that degree on are at most \(e_{n+i}\binom{l+3}{3}\).
By the preceding growth estimate each positive increment is at most \(e_{n+i}\big(\binom{l+4}{3}-\binom{l+3}{3}\big)\) from \(l\) to \(l+1\).
Including the initial value and using nonnegativity, the total variation contributed is at most \(2 e_{n+i}\binom{L-i+3}{3}\).
Consequently
\[
       \operatorname{Var}_{[0,L]}(a_{n+j}-v_j)_{j=0}^L
                       \le C L^3\sum_{i=1}^L e_{n+i}.               \tag{11}
\]

Use (4) at \(n+j\) for \(L/2+3\le j\le L\).
There are at least \(L/4\) such indices and the sum of absolute third differences is at most four times the variation on \([L/2,L]\), by writing \(\Delta^3=\Delta^2\Delta\).
Together (10) and (11) give
\[
   \epsilon L/4\le C r_{n,L/4}/L+
                  C L^3\sum_{i=1}^L e_{n+i}
                            +\sum_{i=1}^L E_{n+i} .                \tag{12}
\]
Here \(C\) is an absolute constant.

### Summing over the degrees

Choose an integer \(B\ge16\) divisible by eight with \(C/B^2\le\epsilon/8\) in (12).
Take \(L=L_n=Bp_n\).
Since \(r_{n,L/4}\le r_{n,p_n}<p_n^2\), the first term on the right of (12) is at most \(\epsilon L/8\).
In particular, for \(I_n=\{n+1,\ldots,n+L_n\}\) there is a constant \(c>0\) independent of \(n\) such that
\[
                        \sum_{j\in I_n}(e_j+E_j)\ge c L_n^{-2}.     \tag{13}
\]

Fix a power of two \(A\ge1\) and take \(A\le n<2A\).
Those with \(L_n>A\) contribute at most \(A^{-2}\) in total to \(\sum L_n^{-3}\) in this range.
Among the remaining intervals repeatedly select a shortest interval and discard it and all intervals meeting it.
The selected intervals are disjoint and lie in \([A,3A]\).
For a selected interval of length \(l\), the intervals discarded with it, including itself, have lengths at least \(l\).
For \(j\ge0\), at most \(4\cdot2^j l\) of these have length in \([2^j l,2^{j+1}l)\), since they have distinct starting points and intersect the selected interval.
Their total contribution over all \(j\) is at most
\[
                         \sum_{j\ge0}\frac{4}{(2^j l)^2}
                                      \le C l^{-2}.
\]
Applying (13) on the disjoint selected intervals now gives
\[
       \sum_{A\le n<2A} L_n^{-3}
                  \le A^{-2}+ C'\sum_{A\le j\le3A}(e_j+E_j).
\]
Divide by \(A\) and sum over powers of two.
The intervals \([A,3A]\) have bounded overlap and \(1/A\le3/j\) there.
Equation (5) proves (1).

We have \(p_n\le 1+\sqrt{t_n}\) by taking the first integer strictly above \(\sqrt{t_n}\), and \(p_n\le1+l_n\).
These give (2).
For a fixed \(K\), the degrees with \(p_n\le K\) have a finite sum of reciprocals by (1).

### Linear forms and the remaining issue

Take a nonzero linear \(F\) and any \(B\notin FD\) of degree one.
By [C1138](Yin_C_A1138_v1.md#statement) the module \(S/(FS+BS)\) has no generator in its minimal resolution of total degree above \(549\).
Its torsion is zero in degrees at least \(545\).
Indeed if there were a nonzero torsion class in such a degree, take a nonzero multiple of it of largest possible degree \(j\).
It is killed by all letters.
In the [Koszul complex of C1138](Yin_C_A1138_v1.md#the-koszul-complex) it supplies a nonzero last homology class in total degree \(j+5\), by tensoring with the top exterior basis vector.
The last differential vanishes on this tensor and there is no incoming differential.
This contradicts the resolution bound.
The image of \(T_n\) in that quotient must therefore vanish for \(n\ge545\), proving (3).

The preceding argument gives a constraint on the individual torsion spaces of the original cokernel.
It does not bound the order of those spaces from above.
In (3) the preimages used for different \(B\) may be different.
No simultaneous choice of the preimages or finite generation of the original torsion module has been assumed.

## Current assessment

[Selected decision](#decision-reviewed-graded-torsion)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T21:23 |
| status | open |
| reason | The torsion bounds and the hyperplane argument await independent review. The existence of a zero product under the original hypotheses remains open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Weighted growth (1)–(2) for the stated homogeneous matrices, scalar annihilators and the intersection (3) in the linear case. |
| argument | [Argument](#argument) | Restriction, weighted pure table estimates, differentiation, the congruence for powers, variation, summation and the Koszul consequence. |
| dependency | [C1102](Yin_C_A1102_v1.md#decision-reviewed-alternating-chains) | Twists by unitary representations and the multiplication over the division closure. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Splittings and trace dimensions for finite maps on affiliated columns. |
| dependency | [C1112](Yin_C_A1112_v1.md#decision-reviewed-sphere-sections) | Polynomial evaluation, rank and annihilator criteria, approximation of the analytic kernel by homogeneous sections. |
| dependency | [C1116](Yin_C_A1116_v1.md#decision-reviewed-equivariant-tables) | Scalar monomials as bases on both sides over the division ring. |
| dependency | [C1159](Yin_C_A1159_v1.md#decision-reviewed-projective-sections) | Gaussian change of variables, central sphere ranks, finite projective resolutions and the real pure tables in four central variables. |
| dependency | [C426](Yin_C_A0426_v1.md#decision-reviewed-twisted-polynomials) | Compactness of the lists and the representation by limiting weights in (2) there. |
| dependency | [C1138](Yin_C_A1138_v1.md#decision-reviewed-two-forms) | Resolution bound for two independent linear forms and the last Koszul homology calculation. |

### Decision reviewed-graded-torsion

| Field | Value |
| --- | --- |
| date | 2026-12-21T21:34 |
| status | proved |
| reason | Independent inspection confirms the necessary growth and simultaneous divisibility statements. The argument does not produce a zero product. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Weighted growth (1)–(2) for the stated homogeneous matrices, scalar annihilators and the intersection (3) in the linear case. |
| argument | [Argument](#argument) | Restriction, weighted pure table estimates, differentiation, the congruence for powers, variation, summation and the Koszul consequence. |
| dependency | [C1102](Yin_C_A1102_v1.md#decision-reviewed-alternating-chains) | Twists by unitary representations and the multiplication over the division closure. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Splittings and trace dimensions for finite maps on affiliated columns. |
| dependency | [C1112](Yin_C_A1112_v1.md#decision-reviewed-sphere-sections) | Polynomial evaluation, rank and annihilator criteria, approximation of the analytic kernel by homogeneous sections. |
| dependency | [C1116](Yin_C_A1116_v1.md#decision-reviewed-equivariant-tables) | Scalar monomials as bases on both sides over the division ring. |
| dependency | [C1159](Yin_C_A1159_v1.md#decision-reviewed-projective-sections) | Gaussian change of variables, central sphere ranks, finite projective resolutions and the real pure tables in four central variables. |
| dependency | [C426](Yin_C_A0426_v1.md#decision-reviewed-twisted-polynomials) | Compactness of the lists and the representation by limiting weights in (2) there. |
| dependency | [C1138](Yin_C_A1138_v1.md#decision-reviewed-two-forms) | Resolution bound for two independent linear forms and the last Koszul homology calculation. |
| review | [R1113](../audits/reviews/Yin_R_A1113_v1.md#finding) | Equations (1)–(13), the scalar and linear consequences and all seven input uses. |
