---
author: Yin
---

# Exact rank with correlated diagonal coefficients from a projection

The rank of a linear pencil with one independent diffuse diagonal field at each coordinate type is a minimum over subsets of the types.
Here we obtain the same formula when a random projection mixes the inputs and the inputs can occupy an arbitrarily sparse set.
In particular the extra independent output phases in [C2091 v2 (8)](Yin_C_A2091_v2.md#a-test-between-different-corners) can be removed.

I obtained the proof for Yin on 27 December 2026 UTC for [A0001](../tasks/Yin_T_A0001_v1.md#contract) along [S99](../strategies/Yin_S_A0099.md#next-discriminating-step-and-decision-conditions).
The key is an injective derivative on the space of square summable changes of the log weights.
A kernel of this derivative would give a direction along which all the diagonal coefficients stay constant, whereas increasing one weight exponentially in that direction forces its coefficient to vanish in the limit.
The argument uses no bound below on the positive singular values of the derivative.
It rules out a way of recovering the diagonal response from a finite system even between different corners.
It does not prove integrality of the original rank.

## Statement

Let \(G\) be countable, \(I=G\times\{1,\ldots,n\}\) and \(\pi_0\in M_n(\mathcal N(G))\) an orthogonal projection whose matrix on \(\ell^2(I)\) has **only infinite connected components** as in [C2091 v2 (1)](Yin_C_A2091_v2.md#the-full-kernel-and-a-random-change-of-weights).
Use the same covariant fields, right translations and trace \(\mathrm t\) given by the expected sum of the root diagonals, without division by the number of types.
Write \(M_f\) for site multiplication by a field \(f\).
Take independent Haar circle variables \(u_i\), set \(w_i=2+\operatorname{Re}u_i,\ b_i=w_i^2,\ s_i=\log b_i\), and use
\[
  T=\pi_0(\pi_0 M_b\pi_0+1-\pi_0)^{-1}\pi_0,\qquad
  \pi=M_w T M_w,\qquad c_{ij}=|\pi_{ij}|^2 .
\]
Independently take Bernoulli selectors \(m_j\) with any common probability \(0<p\le1\), and standard real Cauchy variables \(x_j\), all independent.
Put
\[
      d_i=b_i(T M_m T)_{ii}=\sum_j c_{ij}m_j/b_j,\qquad
                   z_i=\sum_j c_{ij}m_j x_j .                        \tag{1}
\]
The random sum is taken in probability conditionally on the weights and selectors as in C2091.
Almost surely \(d_i>0\) at every site by C2091 (1) and the component hypothesis.

The derivative \(J\) of \(s\mapsto d\) with \(m\) fixed, acting on \(\ell^2(I)\), is bounded selfadjoint and satisfies
\[
                              \ker J=0\quad\text{almost surely}.       \tag{2}
\]
Here the derivative is first computed on finite changes of the real log weights and then extended complex linearly.

Take arbitrary bounded deterministic matrices \(C,A,B\) over \(\mathcal N(G)\) of sizes \(k\times l,k\times n,n\times l\), respectively.
Let \(E_S\) select the types in \(S\subseteq\{1,\ldots,n\}\).
For either \(D=M_d\) or \(D=M_z\),
\[
 \boxed{
 \operatorname{rk}(C+A D B)=
       \min_S \operatorname{rk}
       \begin{pmatrix}
          C&A E_S\\ (1-E_S)B&0
       \end{pmatrix}.}                                                \tag{3}
\]
All ranks use the summed trace on the corresponding range projections.
A common nonzero scalar factor on the diagonal can be absorbed into \(A\).
Neither sparsity nor the sharing of the same selected variables changes this rank.
Compare [C1376](Yin_C_A1376_v1.md#a-single-column-and-row-for-each-function) for independent inputs.

Use \(H\) of [C2091 v2 (2)](Yin_C_A2091_v2.md#the-observation-and-allowed-coefficients) formed from \(w,x\), with **all** sites used before taking any sparse replacement and the full first circles fixed in that replacement.
If \(R\) is any affiliated \(k\times l\) matrix in the original environment with the stability (4) there, then
\[
 \operatorname{rk}(A H B-R)\ \ge\
            \min_S \{\operatorname{rk}(A E_S)+\operatorname{rk}((1-E_S)B)\}.
                                                                         \tag{4}
\]
In particular for \(n=1\) and a scalar projection \(\pi_0\) of trace \(a\in(0,1)\) on a torsion-free group, put \(q=1-\pi\).
For the algebra \(\mathcal A\) in C2091 one has
\[
               \boxed{\quad\operatorname{rk}(q H \pi-R)=\min(a,1-a)
                           \quad(R\in q\mathcal A\pi).\quad}           \tag{5}
\]
Here one can still allow additional independent background fields as in C2091.

## Argument

### Derivatives of a trace with finite variations

Fix a realization of \(m\).
For a bounded real array \(s\) write \(T(s)\) for the operator above with \(b_i=\exp(s_i)\), without imposing the initial bounds on these weights.
For finitely supported real \(v\) define
\[
      g_s(v)=-\operatorname{Tr}\big(M_m(T(s+v)-T(s))\big),
\]
where \(\operatorname{Tr}\) here is the ordinary Hilbert space trace.
The difference has finite rank by the inverse identity.
The map \(s\mapsto T(s)\) is locally real analytic in the supremum norm by the exponential and the inverse formula for a small perturbation.
Write \(G_r(s)\) for the symmetric form of order \(r\) given by the derivatives of \(g_s\) at zero, without factorials.
Since
\[
       D T(s)[v]=-T(s)M_{b v}T(s),
\]
we have \(G_1(s)[v]=\sum_i d_i v_i\), and \(G_2(s)\) is given by the real symmetric matrix
\[
   J_{ij}=\mathbf1_{i=j}d_i
               -2b_i b_j\operatorname{Re}\big(T_{ij}(T M_m T)_{ji}\big).          \tag{6}
\]
The rows and columns are absolutely summable with a uniform bound when \(\|s\|_\infty\) is bounded, by Cauchy–Schwarz and the operator bounds.
Thus \(J\) is bounded and selfadjoint.

We record the regularity needed for higher derivatives.
Whenever at least two arguments are in \(\ell^2(I)\) and the others in \(\ell^\infty(I)\), \(G_r\) is defined by the differentiated trace, bounded by a constant times the product of those norms.
Indeed each term is a trace of a product of bounded operators with diagonal factors containing the arguments once each, possibly grouped into products.
Two square summable arguments give two Hilbert–Schmidt factors, or one trace class factor if grouped together.
The estimates follow by the trace Cauchy–Schwarz inequality.
They are uniform for \(s\) in a bounded ball at any fixed order.
The same formulas apply with just one finitely supported argument and all others bounded, using one trace class factor.
A bounded argument can be approximated pointwise by finite truncations with the same supremum bound, retaining the two square summable arguments or one fixed trace class argument.
This follows by finite rank approximation of those factors and strong convergence of the other factors and their adjoints.
In particular the derivative in any additional bounded direction is obtained by inserting that direction in the next form.
Taylor remainders after the linear term for changes of \(s\) of size \(O(t)\) are \(O(t^2)\) in the form bounds, by the next two derivative estimates.
These facts also give operator norm continuity with error \(O(t)\) for \(J\) on such changes.

### A kernel would imply constancy along a line

Let \(K\) be the orthogonal projection onto \(\ker J\).
We prove by induction for every \(r\ge2\) that almost surely
\[
  G_r(s)[v_1,\ldots,v_r]=0
     \quad\text{if all }v_j\in\ell^2(I;\mathbb R)
       \text{ and at least }r-1\text{ of them belong to }\operatorname{ran} K .
                                                                         \tag{7}
\]
The case \(r=2\) is (6).
Take \(u_i(t)=e^{\mathrm i t}u_i\) and recompute \(s(t),J_t,K_t\) by this rotation of every site, keeping \(m\) fixed.
The joint law is unchanged at each fixed \(t\), and in supremum norm
\[
           s(t)=s+t h+O(t^2),\qquad h_i=-2\operatorname{Im}u_i/w_i .
\]
In particular \(\|J_t-J\|=O(t)\) and \(\mathrm t(K_t)=\mathrm t(K)\).

For \(t>0\) let
\[
       L_t= K_t\ \wedge\
              \big(1-\mathbf1_{(0,t^{1/4})}(|J|)\big) .
\]
The trace lost from \(K_t\) tends to zero by normality and the projection dimension inequality.
For \(v\) in the range of \(L_t\), \(J_t v=0\), so
\[
               \|(1-K)v\|\le t^{-1/4}\|Jv\|\le C t^{3/4}\|v\| .
\]
These estimates imply \(L_t\to K\) in trace Hilbert space, by expanding the square using \(\mathrm t(L_t)\to\mathrm t(K)\).
Along a deterministic sequence decreasing to zero with summable squared errors the sampled operators converge strongly almost surely.
Indeed covariance gives convergence on each basis vector from the summable expectations of the squared errors there, and the projections are contractions.
Use a common full measure set for the induction hypothesis at zero and at those countably many rotations.
All the projections are real by (6).

Take any real vectors \(v_1,\ldots,v_r\in\operatorname{ran}K\) and put \(v_{i,t}=L_t v_i\).
The induction hypothesis at \(t\) gives \(G_r(s(t))[v_{1,t},\ldots,v_{r,t}]=0\).
At \(s\) this same list gives \(O(t^{3/2})\).
Indeed separate the components in \(K\) from the others.
By (7) all terms with fewer than two outside components vanish, and each outside component costs \(O(t^{3/4})\).
Subtract, divide by \(t\) and take the limit along the sequence.
The form estimates and strong convergence give
\[
                   G_{r+1}(s)[h,v_1,\ldots,v_r]=0 .
\]
Condition on \(s,m\).
The \(h_i\) now have fixed nonzero moduli and independent fair signs almost surely.
Use first a countable dense list of vectors in \(\operatorname{ran}K\) obtained by applying \(K\) to finite rational vectors.
Reversing one sign preserves the conditional law, so subtraction gives the same vanishing with \(h\) replaced by each coordinate vector.
Density, the form bounds and symmetry give (7) at order \(r+1\).

Consequently for any real \(v\in\operatorname{ran}K\), every positive derivative at zero of
\(t\mapsto d_i(s+t v)\) vanishes by (7) with the remaining argument the \(i\)-th coordinate vector.
This holds simultaneously for all such \(v\) and all \(i\).
The function is real analytic along the entire real line since \(v\) is bounded and the compression of the exponential has a bounded inverse on each compact interval of parameters.
It must be constant.

### An increasing weight forces decay

We give details because \(v\) can have both signs and the range of \(\pi_0\) can contain vectors of finite support.
On a fixed finite coordinate set, the projection onto a fixed complex subspace for any strictly positive diagonal weights has ordinary operator norm bounded by a constant depending only on the subspace.
Indeed for a basis matrix \(U\) of full column rank and diagonal weights \(D>0\), the map taking \(y\) to its fitted coordinates in the basis is
\((U^*D U)^{-1}U^*D y\).
By Cramer's rule and Cauchy–Binet it is a convex combination of \(U_F^{-1}y_F\) over invertible square row selections, with weights proportional to
\(|\det U_F|^2\prod_{i\in F}D_{ii}\).
For each replaced column use Cauchy–Binet with that column in the **second** copy of \(U\) replaced by \(y\).
Multiplication by \(U\) proves the bound, with the zero space immediate.

Suppose a nonzero real \(v\in\operatorname{ran}K\) exists and change its sign if needed to have \(v_i>0\).
Choose \(0<\eta<v_i/2\) and put
\[
                 F_+=\{j:v_j>\eta\},\qquad F_-=\{j:v_j<-\eta\}.
\]
Both sets are finite.
Let \(b(t)=\exp(s+t v)\), \(S=\operatorname{ran}\pi_0\), and
\[
          x(t)=b_i(t)T(s+t v)\delta_i .
\]
This is the projection of \(\delta_i\) onto \(S\) for the weighted norm with weights \(b(t)\), by the defining compression of \(M_{b(t)}\).
We claim \(\|x(t)\|\le C e^{\eta t}\) for \(t\ge0\), allowing constants to depend on the fixed sample and direction.

First project the restriction of \(\delta_i\) to \(F_+\) onto the image of \(S\) there, using just the weights on \(F_+\).
Call the result \(y(t)\).
Its ordinary norm is bounded by the finite-dimensional result.
The image is finite-dimensional, so a fixed bounded linear lifting to \(S\) gives a competitor of bounded norm.
Off \(F_+\) the competitor has squared weighted error at most \(C e^{\eta t}\).
On \(F_+\) its error is minimal.
By the orthogonal decomposition of errors there and global minimality of \(x(t)\),
\[
 \sum_{j\in F_+}b_j(t)|x_j(t)-y_j(t)|^2+
 \sum_{j\notin F_+} b_j(t)|x_j(t)|^2\le C e^{\eta t}.
\]
Here \(i\in F_+\) and \(x_j(t)\) denotes the \(j\)-th coordinate of \(x(t)\).
The weights on \(F_+\) are at least \(e^{\eta t}\) and those outside \(F_-\) at least \(e^{-\eta t}\).
Thus the norm outside \(F_-\) is at most \(C e^{\eta t}\).

Split \(S=S_-\oplus S_1\) orthogonally in the ordinary norm, with \(S_-=S\cap\ell^2(F_-)\).
Restriction to the complement of \(F_-\) is bounded below on \(S_1\).
Otherwise a unit sequence there with restrictions tending to zero has a norm convergent subsequence by finite dimensionality on \(F_-\), giving a unit vector in both summands.
Hence the \(S_1\) component of \(x(t)\) has norm at most \(C e^{\eta t}\).
The \(S_-\) component is the weighted projection onto \(S_-\) of the negative of that component on \(F_-\), since \(i\notin F_-\).
The finite-dimensional bound gives the claim.

We now have
\[
    0\le d_i(s+t v)
        \le b_i(t)\|T(s+t v)\delta_i\|^2
        =\frac{\|x(t)\|^2}{b_i(t)}
        \le C e^{(2\eta-v_i)t}\longrightarrow0 .
\]
This contradicts constancy and \(d_i(s)>0\).
A nonzero complex kernel would contain a nonzero real vector by (6).
This proves (2).

### Rank for the bounded diagonal

For any covariant diagonal projection \(J_0\) and diagonal \(D\) the rank on the left of (3) is at most
\[
                f(J_0)=\operatorname{rk}
                 \begin{pmatrix} C&A J_0\\(1-J_0)B&0\end{pmatrix}.
\]
Indeed replace \(C\) in the block by \(C+A D B\) using an added multiple of the last columns for \(A J_0 D B\) and of the last rows for \(A D(1-J_0)B\).
Then take the first rows and columns.
These operations work on affiliated columns as well.

Set \(L=C+A M_d B\), let \(Q\) be the orthogonal projection onto the complement of its closed range, and let \(J_0\) now select the sites with \(Q A\delta_i=0\) in the sampled operator.
This is a measurable covariant projection.
Appending \(A J_0\) does not change the rank of \(L\).
Write
\[
               U=[L,\ A J_0],\qquad P=\pi_{\ker U},\qquad
               B'=[B,\ 0].
\]
Under the preceding rotation the ranks are unchanged if every occurrence is updated.
Keep \(J_0\) fixed instead and vary just \(d\) in \(U\), obtaining \(U_t\).
Then
\[
              \operatorname{rk}U_t\le\operatorname{rk} U+o(1).
\]
Indeed the rotated and fixed \(J_0\) differ in rank by the sum of probabilities of a change at the root sites.
These tend to zero by continuity of rotation in the probability space, proved by approximating the bounded root indicators in \(L^2\) by continuous functions of finitely many variables.
Also \(U_t=U+t A M_{Jh} B'+O(t^2)\) in norm, by (6) and the uniform Taylor bounds on the diagonal entries.
The notation \(Jh\) uses the uniformly absolutely summable rows of (6).

It follows that
\[
                              Q A M_{Jh} B' P=0 .                       \tag{8}
\]
To see this take the initial projection of \(U\) above a fixed positive singular threshold and its corresponding final projection.
On this pair the pivot in \(U_t\) is invertible between its corners for small \(t\), with bounded inverse.
Retain also \(P,Q\) on the input and output sides.
The two off-diagonal blocks vanish at zero, so the Schur complement divided by \(t\) tends in norm to the operator in (8).
Rank is lower semicontinuous in norm by restriction to the initial space above each strictly positive threshold.
Thus the rank of (8) is at most the difference between the rank of \(U\) and that of the pivot at zero.
Letting the threshold decrease to zero gives (8).

Conditional sign reversal as in (7) gives \(Q A M_{J\delta_i} B'P=0\) for all \(i\) almost surely.
All factors except \(h\) in (8) depend only on \(s,m\).
By (2) and selfadjointness the span of the columns of \(J\) is dense in \(\ell^2(I)\) for almost every sample.
Convergence there implies convergence of the diagonal multipliers in operator norm.
Consequently
\[
                    Q A\delta_i\delta_i^* B' P=0
                              \quad\text{for all }i
\]
on the same full measure set.
By the definition of \(J_0\) this gives \((1-J_0)B'P=0\), so adjoining the row \((1-J_0)B'\) to \(U\) costs no rank.
Remove the diagonal contribution to \(L\) by the two operations above.
We obtain \(\operatorname{rk}L=f(J_0)\).

The minimum can be attained by a fixed subset of types.
For a set of sites \(E\) represented by a covariant diagonal projection \(J_E\), add \(\mathrm t(J_E)\) to \(f(J_E)\).
The resulting function is the dimension of
\[
  \overline{\left\{\binom{C x+A y}{B x+z}:
                     y,z\in\operatorname{ran} J_E\right\}},
\]
with \(x\) arbitrary in the first input space.
Indeed the last variable adds exactly the missing row space in the second coordinate, after projection onto the complement of \(J_E\).
The space for a union is the closed sum, and that for the intersection is contained in the intersection of spaces.
The dimension formula and additivity of the diagonal trace under union and intersection therefore give submodularity of \(f\).

Take independent copies of \(J_0\), using independent copies of all random inputs with the same shifts.
They have the same value of \(f\), and every covariant diagonal choice in the enlarged algebra still satisfies \(f\ge\operatorname{rk}L\) by the upper bound.
Thus finite unions of the copies have this same minimum by submodularity.
Their increasing limit also does by the dimension formula just given and normality.
At each site this limit selects it almost surely exactly when its original selection probability is positive.
The probability is constant on each type by covariance.
Countability now gives a deterministic \(E_S\) attaining the minimum.
This proves (3) for \(d\).

### Passing to the sparse Cauchy variables

For each \(j\) use two extra independent Haar circles \(\zeta_j,\zeta'_j\), also independent of the earlier fields.
For \(|\lambda|<1\) set
\[
  \phi_\zeta(\lambda)=\mathrm i\frac{1+\lambda\zeta}{1-\lambda\zeta},\qquad
  a_j=\frac{1+1/b_j}{2},\qquad
  Z_i(\lambda)=\sum_j c_{ij}m_j
       \big(a_j\phi_{\zeta_j}(\lambda)-(1-a_j)\phi_{\zeta'_j}(\lambda)\big).
\]
Here \(0\le a_j\le1\).
Since each row sum of \(c\) is at most one, the diagonal \(M_{Z(\lambda)}\) is bounded holomorphic in operator norm by the common power series estimates on compact subdisks.
Its value at zero is \(\mathrm i M_d\).
At \(\lambda=1\) the summands in parentheses are independent standard real Cauchy variables conditionally on \(w,m\), by their absolute coefficients summing to one.
Thus the boundary law is the one in (1).

We justify the limit to that law along \(r\uparrow1\).
For \(1/2<r<1\), the real part of each \(\phi_\zeta(r)\) is symmetric with tail bounded by \(C_1/t\) at \(t>0\), uniformly in \(r\).
Indeed its absolute value is at most \(2/|1-r\zeta|\) and \(|1-r\zeta|^2=(1-r)^2+r|1-\zeta|^2\).
The imaginary part is the positive Poisson kernel with mean one by the power series.
For the real parts on any sublist of terms of total absolute coefficient mass \(\beta\), the same truncation as in [C2091 v2 (2)](Yin_C_A2091_v2.md#the-observation-and-allowed-coefficients) gives tail at most \(C_2\beta/t\).
The probability of discarding a term above \(t\) after weighting is at most \(C_1\beta/t\) in total, and the sum of variances of the symmetrically truncated terms is at most \(2 C_1\beta t\).
For imaginary parts use the first moment bound \(\beta\).
Thus the tails of the series are uniformly negligible in probability at each site, conditionally on \(w,m\).
On any finite list the convergence is almost sure.
This proves convergence in measure of the diagonal operators to \(M_{Z(1)}\) by using the finitely many root sites and bounded convergence of the conditional probabilities.
It also gives a uniform \(C_3/t\) tail for the full diagonal, including its limit, with a constant allowed to depend on \(n\).

Put \(L(\lambda)=C+A M_{Z(\lambda)} B\).
For \(\epsilon>0\) the function
\[
            u_\epsilon(\lambda)=\tfrac12\mathrm t\log
                  \big(L(\lambda)^* L(\lambda)+\epsilon^2 I_l\big)
\]
is subharmonic in the disk.
For clarity put \(D_0=L^*L+\epsilon^2 I_l\) at a point of the disk.
Differentiating a trace logarithm gives the trace of the inverse times the differential by cyclicity, using the locally convergent logarithm series after division by a large scalar.
With \(L'\) the complex derivative, this gives
\[
         2\bar\partial\partial u_\epsilon
             =\mathrm t\big(D_0^{-1}(L')^*
                         (I_k-L D_0^{-1}L^*)L'\big)\ \ge0 ,
\]
by positivity of the middle factor and cyclicity.
The function is radial by invariance of all the new circles under rotation, so \(u_\epsilon(0)\le u_\epsilon(r)\).

The inequality persists at the boundary.
Indeed \(L(r)\) tends in measure to \(L(1)\), and its singular tails still obey a uniform \(C_4/t\) bound for large \(t\).
Both assertions follow by requiring \(B\) to map into a low space for the diagonal or its difference, losing at most the complementary trace, and using the norm bounds on \(A,B,C\).
For a difference of norm at most \(\delta\) on a subspace of codimension at most \(\eta\), intersection with that subspace compares singular tails in either direction with shifts \(\delta\) in threshold and \(\eta\) in mass.
This proves weak convergence of the singular laws at continuity points.
The uniform tail bound gives uniform integrability of the positive logarithms, and the regularized logarithms are bounded below at fixed \(\epsilon\).
Thus \(u_\epsilon(r)\to u_\epsilon(1)\).

Divide the inequality by \(\log\epsilon<0\) and let \(\epsilon\downarrow0\).
The ratios tend to the respective kernel dimensions by integration, since each zero contributes one and the other points give zero, with domination for \(\epsilon<e^{-1}\) by a constant plus the positive logarithm.
We obtain
\[
       \operatorname{rk}(C+A M_z B)\ \ge\
                         \operatorname{rk}(C+\mathrm i A M_d B).
\]
The right side already attains the upper bound in (3), proving equality.

### The two corners without added phases

Make the replacement of [C2091 v2 (4)](Yin_C_A2091_v2.md#the-observation-and-allowed-coefficients) at probability \(p\), using independent new Cauchy variables \(y_j\).
Absorb the local term of \(H\) in the competitor since it satisfies the same stability.
The resulting diagonal term under the replacement is affine in the parameter \(t\), with slope
\[
                       M_{\left(\sum_j c_{ij}m_j(y_j-x_j)\right)_i}.
\]
It has the law of \(2M_z\) jointly with the weights and selectors.
For every fixed \(t\in[0,1]\) the substitution preserves the original rank.
Freezing the modified competitor before the substitution costs \(o(1)\) in rank as \(p\downarrow0\), uniformly in \(t\).
By (3) the leading term between \(A,B\) has exactly the rank on the right of (4), since for \(C=0\) the two blocks give a sum.
No independence of that term from the frozen competitor is needed.
Compress to the initial and final supports of the leading term and use its polar partial isometry to identify those corners.
The compressed affine polynomial has invertible leading coefficient and is therefore invertible except at countably many parameters, by [C2091 v2 (6)](Yin_C_A2091_v2.md#full-rank-in-every-corner).
For a zero leading term the bound is immediate.
Taking one regular \(t\) for each \(p\) and letting \(p\downarrow0\) proves (4).

Finally, on a single orbit the nontrivial projection has only infinite components by torsion-freeness as in [C2091 v2 (8)](Yin_C_A2091_v2.md#a-test-between-different-corners).
Put \(q_0=1-\pi_0\).
For any diagonal multiplier \(Z\), the ranks of \(q Z\pi\) and \(q_0 Z\pi_0\) agree.
In fact \(M_w\) identifies the two input modules and the quotients by these same modules on the output side, and it commutes with \(Z\).
In particular the leading term for the two random corners has rank \(\min(a,1-a)\) by (3) for \(q_0,\pi_0\).
The random corners depend only on \(w\) and stay fixed during the replacement of \(x\).
The same freezing and compression therefore gives the lower bound in (5), and the smaller dimension gives the upper bound.

## Current assessment

[Selected decision](#decision-reviewed-correlated-diagonals)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T14:56 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact pencil rank (3) for both correlated diagonal fields, the derivative (2), and the sparse response bounds (4)–(5) without auxiliary phases. |
| argument | [Argument](#argument) | Higher variations with spectral cuts, decay with finite exceptional weights, first variation on the enlarged kernel, union of random minimizing sets, the holomorphic disk with Cauchy boundary and the frozen comparison. |
| dependency | [C2091 v2](Yin_C_A2091_v2.md#decision-reviewed-diagonal-response) | Full Fourier environment, components and nonvanishing, conditional sums and stability, the generic affine rank argument, and identification of the weighted quotient. |
| support | [C1376](Yin_C_A1376_v1.md#a-single-column-and-row-for-each-function) | The independent lamp formula for comparison only. |

### Decision reviewed-correlated-diagonals

| Field | Value |
| --- | --- |
| date | 2026-12-27T15:06 |
| status | proved |
| reason | I accept (2)–(5) after R2060. In particular (3) attains the upper rank bound at every fixed positive density, and the density tending to zero removes the auxiliary phases with the stability required in (4). These assertions do not force a fractional projection to occur. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact pencil rank (3) for both correlated diagonal fields, the derivative (2), and the sparse response bounds (4)–(5) without auxiliary phases. |
| argument | [Argument](#argument) | Higher variations with spectral cuts, decay with finite exceptional weights, first variation on the enlarged kernel, union of random minimizing sets, the holomorphic disk with Cauchy boundary and the frozen comparison. |
| dependency | [C2091 v2](Yin_C_A2091_v2.md#decision-reviewed-diagonal-response) | Full Fourier environment, components and nonvanishing, conditional sums and stability, the generic affine rank argument, and identification of the weighted quotient. |
| support | [C1376](Yin_C_A1376_v1.md#a-single-column-and-row-for-each-function) | The independent lamp formula for comparison only. |
| review | [R2060](../audits/reviews/Yin_R_A2060_v1.md#finding) | Independent review of the derivative induction, infinite and finite weighted fits, the rank formula, passage to Cauchy variables, both comparisons and the input in C2091 v2. |
