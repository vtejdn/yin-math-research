---
author: Yin
---

# No finite price for the original generators of the hyperbolic groups in C755

On 30 December 2026 UTC I asked for a parallel test on [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
The investigating agent found the following transfer and the immediate consequence for fixed generators.
I checked the lift of the omitted incidences, the two interpolation steps and the width and norm estimates.
In [C755](Yin_C_A0755_v1.md#statement) the direction on a line depends on the difference of the column and row indices.
The [two independent directions in C2487](Yin_C_A2487_v1.md#the-fixed-supports-at-every-precision) were obtained by changing the group.
We can keep the original group by introducing two auxiliary points and using four quantities constant along each lifted line to index the rows and columns.
The interpolation in a row then only needs the second auxiliary point, and the interpolation in a column only the first.

## Statement

Fix **any** of the groups \(H_p\) in [C755 (4)](Yin_C_A0755_v1.md#a-regular-incidence-system-of-large-girth), including the choice of the least allowed field exponent.
Fix any finite generating set \(S\), without assuming closure under inverses.
Use integral group rings, left convolution, regular traces summed on matrix diagonals and the logarithmic integral \(\mathcal P\) of positive singular values omitting the kernel.
There are boundedly invertible pencils in the regular representation
\[
        A_m=A_{0,m}+\sum_{s\in S}P_{s,m}s,\qquad
        A_{0,m}\in M_{n_m}(\mathbb Z),
        \qquad n_m\asymp m^{399},
        \qquad \mathcal P(A_m)\le -c m n_m                            \tag{1}
\]
for all sufficiently large integers \(m\), with \(c>0\) independent of \(m\).
The \(P_{s,m}\) can be taken to be pairwise disjoint diagonal projections with entries zero and one.
We can arrange \(\log(2+\|A_m\|_{\ell^1})\asymp m\).
In addition a fixed positive fraction of the singular mass lies in \((0,4p^{-m}]\).
All constants may depend on the fixed data.
Consequently neither \(C n\) nor \(C\sum_s\operatorname{rank}_{\mathbb Q} A_s\) can bound the loss on integral pencils \(A_0+\sum_s A_s s\).
The indicated projections use at most one label multiplication per input coordinate with all integer operations free.
Thus no finite charge for each application of the original generators suffices even for these circuits.

These examples can be obtained in every sufficiently large size \(n\), with loss at least \(c' n^{1+1/399}\) and \(\log(2+\|A\|_{\ell^1})\asymp n^{1/399}\).
In (2) we also give a modular factorization on fixed supports, with a consequence for the rank tests of C2487 at the end of the argument.
Both the size and the integer coefficients grow, so this gives neither individual divergence nor unbounded loss with bounded size and coefficient sum.

## Argument

### A congruence on the original group

Write \(d=200\), \(r=d-1\), \(D=1+2r=399\), \(k=\mathbb F_q\), \(q=p^a\ge32(8d)^d\), \(s=\lfloor q/(4d)\rfloor\) and \(C\subset k\) for the set of size \(s\) used in C755.
Use \(Z\) for the finite multiplicative group of points
\[
          z=I_2+\sum_{j=1}^{50}U^j z_j,\qquad
          z_j\in M_2(k),\qquad U^{51}=0 .
\]
The first coordinate \(\theta(z)=(z_1)_{12}\) is an additive homomorphism, and \(K=\ker\theta\) has size \(q^r\).
Use the other coordinates of C755 to write \(z=(t,w)\), where \(t=\theta(z)\).
Set
\[
          N_j=\binom{1}{j}(-j,1),\qquad
          b_j(c)=I_2+cU N_j\qquad (j,c\in k).
\]
Then \(b_j(c)b_j(c')=b_j(c+c')\) and \(\theta(b_j(c))=c\).

Use the based edge elements \(\lambda_{z,u},\rho_{z,v},\xi_{i,u}\) of [C754](Yin_C_A0754_v1.md#the-matrix-tests-for-any-such-system-of-lines).
For \(u,v\in k\), let \(i=i(z,v-u)\) be the line \(z b_{v-u}(k)\).
The identity
\[
                \lambda_{z,u}^{-1}\rho_{z,v}=\xi_{i,u}
\]
holds except at \(z\in C^d,\ v=u+\theta(z)\).
At these positions let \(h_{z,u}=\lambda_{z,u}^{-1}\rho_{z,v}\xi_{i,u}^{-1}\), of infinite order.
The fixed target is \(Y_0=\operatorname{diag}_{z\in C^d,\,u\in k}(1-h_{z,u})\).

For \(m\ge1\) take the least power \(M\) of \(p\) at least \(m\), allowing \(M=1\).
Set
\[
        L=a q^{2r} M^D,\qquad N=q s^d L .
\]
We will produce, over \((\mathbb Z/p^m\mathbb Z)H_p\), a factorization
\[
        U_m V_m=Y_0\otimes I_L,\qquad
        U_m\in M_{N,b},\qquad V_m\in M_{b,N},\qquad
        \frac bN\le \frac{e^{4\sqrt r}}{q(s/q)^d}<\frac1{64}.         \tag{2}
\]
Both factors use finite support sets independent of \(m\).
The distinction between the modulus exponent \(m\) and the multiplicity \(M\) allows linear changes of variables on the truncated polynomials after reduction modulo \(p\).

### Three points on a lifted line

There are automorphisms \(\varphi_u,\psi_v\) of \(Z\) preserving \(\theta\) and satisfying
\[
         \varphi_u(b_v(c))=b_{v-u}(c),\qquad
         \psi_v(b_u(c))=b_{v-u}(c).                                  \tag{3}
\]
Indeed conjugating by \(\left(\begin{smallmatrix}1&0\\ j&1\end{smallmatrix}\right)\) adds \(j\) to the subscript of \(b\).
Take \(j=-u\) for \(\varphi_u\).
For \(\psi_v\) first replace \(U\) by \(-U\) and conjugate by \(\operatorname{diag}(1,-1)\), which negates the subscript, then add \(v\).
These formulas also work in characteristic two.
The maps are linear on the coordinate vectors, and left multiplication by a fixed element of \(Z\) is affine on them.

Use the \(q^{1+3r}\) triples \(\omega=(P,Q,z)\) with common first coordinate \(t\), writing \(P=(t,x)\) and \(Q=(t,y)\).
At a pair \(u,v\) partition these triples into lines by the action
\[
        (P,Q,z)\longmapsto
           (P b_u(c),Q b_v(c),z b_{v-u}(c)) \qquad(c\in k).
\]
For the row with index \(u\) and column with index \(v\) respectively, use additional indices
\[
 \begin{split}
       \alpha_u(\omega)&=(P b_u(-t),\,z\varphi_u(Q)^{-1})\in K^2,\\
       \beta_v(\omega)&=(Q b_v(-t),\,z\psi_v(P)^{-1})\in K^2 .          \tag{4}
 \end{split}
\]
Both are constant on the line by (3), since the new first coordinate is \(t+c\).
At one triple the row index is independent of \(v\) and the column index is independent of \(u\).

Given \(u,\alpha=(\alpha_1,\alpha_2)\) and \(z\), one recovers
\[
           P=\alpha_1 b_u(t),\qquad
           Q=\varphi_u^{-1}(\alpha_2^{-1}z),\qquad t=\theta(z).
\]
Given \(v,\beta=(\beta_1,\beta_2)\) and \(z\), one recovers
\[
           Q=\beta_1 b_v(t),\qquad
           P=\psi_v^{-1}(\beta_2^{-1}z).
\]
Thus the omitted triples, including the pair \(u,v=u+t\), correspond bijectively to the list \((u,\alpha,z\in C^d)\) and also to the list \((v,\beta,z\in C^d)\).
For fixed \(t,u,\alpha\) the relation \(z=\alpha_2\varphi_u(Q)\) identifies \(y\) with \(w\) by an invertible affine map of \(k^r\).
There is an identical assertion for \(x,w\) at fixed \(t,v,\beta\).

### A scalar pairing that sums to zero

Use the commutative ring \(R\) of [C2484](Yin_C_A2484_v1.md#interpolation-with-multiplicities) at precision \(p^m\), free of rank \(a\) over \(\mathbb Z/p^m\mathbb Z\) with \(R/pR=k\).
Use a section of the reduction map, denoted by hats on scalars and vectors.
Let
\[
  \mathcal B=R[T]/(T^M),\qquad
  \mathcal J=\mathcal B[X_1,\ldots,X_r,Y_1,\ldots,Y_r]/
                        (X_1^M,\ldots,X_r^M,Y_1^M,\ldots,Y_r^M).
\]
Write \(X^{\rm top},Y^{\rm top}\) for the products of the indicated variables each to exponent \(M-1\).
Put
\[
   d_t(T)=\prod_{c\in k\setminus\{t\}}(\widehat t+T-\widehat c)^M,\qquad
   \Lambda_t(h)=[T^{M-1} X^{\rm top}Y^{\rm top}]\, (h/d_t(T)).
\]
Each \(d_t\) is a unit.
The form \((f,g)\mapsto\Lambda_t(fg)\) on \(\mathcal J\) is perfect, since the top coefficient pairs complementary monomials and division by a unit is invertible.

On a lifted line write \(x=x_0+t\gamma,\ y=y_0+t\delta\), where \(x,y\) are the remaining coordinates after the first one.
Here \(x_0,\gamma\) depend only on \(P,u\), and \(y_0,\delta\) only on \(Q,v\).
Indeed right multiplication by \(b_j(c)\) is affine in \(c\), and replacing the starting point by another on that line leaves the slope unchanged.
Use
\[
     t_*=\widehat t+T,\qquad
     x_*=\widehat{x_0}+t_*\widehat\gamma+X,\qquad
     y_*=\widehat{y_0}+t_*\widehat\delta+Y .
\]
For each row index \((u,\alpha)\) use the monomial basis of polynomials \(F(l,y;X)\) of degree below \(sM\) in \(l\), total degree at most \(r(sM-1)\) in \(y\), and separate degrees below \(M\) in \(X\).
For each column \((v,\beta)\) take \(G(l,x;Y)\) with the corresponding bounds.
Define
\[
       B_{\omega,u,v}(F,G)
          =\Lambda_t\!\left(F(t_*,y_*;X)G(t_*,x_*;Y)\right).          \tag{5}
\]
Sum over the lifted line with \(F,G,u,v\) fixed.
The product before extraction, using a variable \(l\) in place of \(t_*\), is one polynomial of degree at most \(2d(sM-1)\le qM-2\) in \(l\).
The interpolation identity [C2484 (6)](Yin_C_A2484_v1.md#interpolation-with-multiplicities) gives zero for the sum.
Its proof uses pairwise unit differences of the lifts and comparison of the coefficient at degree \(qM-1\) in interpolation with multiplicity \(M\).
It applies over the truncated \(X,Y\) coefficient ring for any \(M\), independently of the modulus exponent.

Form the matrix over \(R H_p\) by adding for each \(\omega,u,v\) the block
\[
       \lambda_{z,u}^{-1}\rho_{z,v}\, B_{\omega,u,v}(F,G)
\]
in rows \((u,\alpha_u(\omega),F)\) and columns \((v,\beta_v(\omega),G)\).
The indices from (4) and \(\xi_{i,u}\) are constant along each lifted line.
By the zero sum we may subtract \(\xi_{i,u}\) from the product of the two leg labels.
Only the omitted positions then contribute, each with group coefficient \((h_{z,u}-1)\xi_{i,u}\).

### Separating every omitted position

For each fixed \(u,\alpha\) take the row evaluation
\[
         F\longmapsto
           \big(F(t_*,y_*;X)\big)_{z\in C^d}\in
                           \bigoplus_{z\in C^d}\mathcal J,             \tag{6}
\]
using the omitted triples determined by \(u,\alpha,z\), with \(v=u+t\) in \(y_*\).
This map has a right inverse over \(R\).
To see this it suffices to show surjectivity modulo \(p\), since a full row minor with nonzero residue has unit determinant.

Work over \(k\) and fix \(t\in C\).
First put \(T=0\).
The map on polynomials in \(y\) evaluates at \(y+Y\) for the \(y\)'s corresponding to \(w\in C^r\) under the affine isomorphism following (4).
Write this isomorphism as \(w=A y+b_0\).
Polynomials of separate degrees below \(sM\) in the \(w\) coordinates pull back to polynomials of total degree at most \(r(sM-1)\) in \(y\).
Their evaluations use \(w+A Y\).
The change \(Y\mapsto A Y\) is invertible on the truncated algebra, since \(M\) is a power of \(p\), so
\[
             \left(\sum_j A_{ij}Y_j\right)^M
                         =\sum_j A_{ij}^M Y_j^M
\]
and the same calculation applies to \(A^{-1}\).
The separate univariate interpolation isomorphisms on \(C\) with multiplicity \(M\) therefore give all the required values.
The \(X\) monomials are unrestricted within their truncations.

Now allow coefficients in \(k[T]/(T^M)\) in that fixed-\(t\) evaluation, so \(y_*\) reduces to \(y+Y+T\delta\) modulo \(p\).
Surjectivity at \(T=0\) gives a full minor invertible over \(k[T]/(T^M)\), even though \(\delta\) can vary with the point.
We can prescribe the coefficients independently for each \(t\) because evaluation at \(t+T\) on polynomials in \(l\) of degree below \(sM\) is an isomorphism onto the sum of those truncated rings over \(t\in C\).
This follows from the pairwise comaximal ideals \((l-t)^M\).
This proves surjectivity in (6) after reduction, and hence the claimed splitting over \(R\).
For fixed \(v,\beta\) use the affine isomorphism for \(x,w\), now with \(u=v-t\) in \(x_*\), to obtain the same assertion for the column evaluation \(G\mapsto(G(t_*,x_*;Y))_{z\in C^d}\).

Apply the transpose of a row right inverse on the left of the matrix and a column right inverse on the right, with these choices made separately for each row and column index.
By the two bijections following (4), a permutation gives a direct sum over the omitted triples.
Each summand is \((h_{z,u}-1)\xi_{i,u}\) times the matrix of the perfect pairing on \(\mathcal J\).
Remove this scalar matrix and multiply on the right by \(-\xi_{i,u}^{-1}\).
The result is diagonal with entries \(1-h_{z,u}\), each repeated \(q^{2r}M^D\) times because \(P,Q\) vary freely at the given first coordinate and \(\mathcal J\) has rank \(M^D\).

### The width at one triple

We factor the original matrix before the row and column restrictions.
Fix one triple \(\omega\).
The only indices needed for this triple are \((u,F)\) and \((v,G)\), placed at the corresponding positions of (4).
For \(F=X^i f(l,y)\), \(G=Y^j g(l,x)\), expand
\[
     f(l,\widehat y+W)=\sum_B f_B(l)W^B,\qquad
     g(l,\widehat x+W)=\sum_A g_A(l)W^A .
\]
Here \(A,B\in\mathbb Z_{\ge0}^r\).
Set \(D_u=x_*-\widehat x\), \(E_v=y_*-\widehat y\).
In (5) the summand at \(A,B\) is the pairing \([T^{M-1}](\eta\kappa/d_t(T))\) on \(\mathcal B\) of
\[
 \begin{split}
       \eta &= f_B(t_*) [X^{\rm top}]\,(X^i D_u^A),\\
       \kappa &= g_A(t_*) [Y^{\rm top}]\,(Y^j E_v^B) .
 \end{split}                                                         \tag{7}
\]
The first entry only uses the row, the second only the column, so this summand factors through \(M\) coordinates.
This is the separation of [C2484](Yin_C_A2484_v1.md#the-dimension-at-a-point) with one further restriction on the indices.

In fact each component of \(D_u\) is \(X_j\) plus an element of \((p,T)\) in \(\mathcal B\), and similarly for \(E_v\) with \(Y_j\).
Thus after multiplying the two factors, the total number of factors from \((p,T)\) is at least
\[
        \sum_{j=1}^r\big((A_j-M+1)_++(B_j-M+1)_+\big).
\]
This follows by expanding the powers and retaining at most \(M-1\) copies of each truncated variable.
The ideal \((p,T)^{m+M-1}\) vanishes in \(\mathcal B\).
It suffices to take the list \(\mathcal I\) of pairs where the displayed sum is at most \(m+M-2\).
For \(\lambda>0\), weighting each pair by the exponential of minus \(\lambda/M\) times that sum gives
\[
   |\mathcal I|
       \le e^{2\lambda}
               \left(M+\frac{1}{e^{\lambda/M}-1}\right)^{2r}
       \le M^{2r} e^{2\lambda+2r/\lambda}.
\]
The \(M\) terms at weight one for each coordinate account for indices from \(0\) to \(M-1\).
Taking \(\lambda=\sqrt r\) gives the bound in (2).

Indeed multiply the row factors by \(\lambda_{z,u}^{-1}\) and the column factors by \(\rho_{z,v}\), and concatenate over the \(q^{1+3r}\) triples.
The restrictions and permutation used after (6) are scalar, apart from the one inverse line element on the right.
The left support stays in the fixed set of inverse row legs and the right support in the fixed set of products of a column leg and an inverse line element.
Apply the multiplication representation of \(R\) on its free module over \(\mathbb Z/p^m\mathbb Z\).
The inner size is \(b=a q^{1+3r} M|\mathcal I|\), whereas the outer size is \(N=a q s^d q^{2r} M^{1+2r}\).
These give (2), since \(s\ge q/(5d)\) and
\[
          q(s/q)^d\ge32 (8/5)^d>64 e^{4\sqrt r}.
\]
For the strict inequality one may use \(\log(8/5)>3/8\) and \(4\sqrt{199}<60\).

### Integral pencils

With integral lifts of (2) on the same support sets put \(Y=Y_0\otimes I_L\) and use
\[
         B_m=\begin{pmatrix}
             p^m I_b&V_m\\ U_m&(U_m V_m-Y)/p^m
             \end{pmatrix}.                                          \tag{8}
\]
Its Schur complement is \(-Y/p^m\).
As in [C753 (10)](Yin_C_A0753_v1.md#the-integral-logarithm), every \(1-h_{z,u}\) is injective with dense range and logarithm zero by the infinite cyclic spectral measure.
Both eliminating shears have logarithm zero by the [product and triangular rules of Lück, Theorem 14.18](../audits/literature/Luc22/Yin_U001.md#the-determinant-excludes-the-kernel).
The diagonal blocks have dense range and are injective, so these rules apply with the summed traces.
Consequently \(B_m\) is injective and \(\mathcal P(B_m)=(b-N)m\log p\).
This already disproves a finite price per generator, using the fixed support sets and arbitrary integer operations.

### Bounded inverses on the same group

Any two \(h_{z,u}\) belonging to different omitted positions freely generate a group of rank two.
Indeed by the [section of C754](Yin_C_A0754_v1.md#the-finite-complex-and-the-based-words) each is a conjugate of the inverse of the corresponding omitted triangle word in \(J_0\).
In the [semidirect product there](Yin_C_A0754_v1.md#a-section-and-the-kernel-of-the-labeling) the original omitted words are [distinct members of a free basis](Yin_C_A0754_v1.md#eliminating-the-relations-in-a-free-group).
The action on these words translates their first index \(g\) and leaves the omitted position unchanged.
Thus inside that free group the two elements are conjugates of powers with exponent \(-1\) of two different basis elements.
After a common conjugation and taking inverses we have \(x\) and \(w y w^{-1}\) for distinct basis letters \(x,y\).
Remove a final power of \(y\) from \(w\) and conjugate away an initial power of \(x\).
With reduced \(w\) the resulting nonempty alternating products of nonzero powers are reduced after expanding each conjugated power, including when \(w\) is empty.
This proves freeness.

Choose a permutation \(\sigma\) without fixed points of the \(q s^d\) omitted positions, now denoted by \(i\).
Add (2) to its simultaneous permutation on the outer rows and columns, using separate inner coordinates.
This gives a factorization modulo \(p^m\) of
\[
             Y'=\operatorname{diag}_i(2-h_i-h_{\sigma(i)})\otimes I_L
\]
through \(2b\) coordinates with the same support bounds.
For each pair the real part of \(2-h_i-h_{\sigma(i)}\) is bounded below by \(2-\sqrt3\), by the adjacency estimate on the four-regular tree in [C1222 (7)](Yin_C_A1222_v1.md#an-invertible-output-with-a-small-pivot-cost), applied on the right cosets.
Thus \(Y'\) is boundedly invertible, since the same lower bound applies to each adjoint.
The contraction \(W_i=(h_i+h_{\sigma(i)})/2\) has all positive power traces zero by freeness.
Since \(\|W_i\|\le1\), its powers have vanishing positive logarithmic parts.
Together with the power traces, [C1865 (2)](Yin_C_A1865_v1.md#statement) gives \(\mathcal P(1-W_i)=0\) in the single group trace.
Summing after multiplication by two gives \(\mathcal P(Y')=N\log 2\).
Use (8) with these new factors, \(Y'\) and \(2b\) in place of \(Y\) and \(b\).
The resulting \(k_m\)-square matrix \(B'_m\) is boundedly invertible, with
\[
     k_m=N+2b,\qquad
     \mathcal P(B'_m)= -(N-2b)m\log p+N\log 2 .                      \tag{9}
\]
Here the product and triangular rules used in (8) apply to boundedly invertible factors.
All labels belong to one fixed finite set \(\Omega\), including the supports of the divided residuals because they are contained in the union of the product set and the target support.
With representatives in \([0,p^m-1]\) for factor coefficients, the residual coefficients are \(O(Np^m+1)\), by summing over the \(2b\) inner coordinates and the fixed label pairs and then dividing.

### Prescribed generators

Write \(B'_m=\sum_{g\in\Omega}D_g g\) and fix words \(w_g\) for \(\Omega\) over \(S\) and its inverses, with \(w_1\) empty.
Starting from the input \(x\) of width \(k_m\), compute each word from right to left on a separate chain.
For every step from the preceding vector \(w\) introduce two fresh vectors \(z,y\) of width \(k_m\).
For a forward step impose \(z-w=0,\ s z-y=0\) and use \(y\) as the new value.
For a reverse step impose \(y-w=0,\ s z-y=0\) and use \(z\) as the new value.
Use the sum of the terminal values multiplied by \(D_g\) as the original output, taking the input for an empty word.
In each step only the second equation uses a group element, on its own \(z\) column.
Permuting rows and columns independently puts these occurrences on disjoint diagonal positions with coefficient \(+1\).

Before these permutations the auxiliary block is lower block triangular in chronological order.
The two diagonal pivots of each step are identities up to sign for a forward step and an identity and \(s\) for a reverse step, ordering the two variables in their solving order.
Thus the auxiliary block is boundedly invertible with logarithm zero.
Its Schur complement is \(B'_m\), so the entire pencil is boundedly invertible with the logarithm in (9) unchanged by elimination or permutations.
Its size is \(n_m=k_m(1+2\sum_{g\in\Omega}|w_g|)\), using the chosen word lengths.
Since \(m\le M<pm\) for \(m\ge1\), this size is comparable to \(m^{399}\).
The original output still contains the scalar pivot \(p^m I_{2b}\) on the original input columns, and the total number of entries is polynomial in \(m\).
Together with (2), (9) and the coefficient bound after (9), this proves (1) and the two-sided logarithmic size estimate.

For the singular mass assertion, denote the lifted upper right block of \(B'_m\) by \(V'_m\).
Take the original inputs \((-p^{-m}V'_m x,x)\) for \(x\in\ell^2(H_p)^N\), and set every auxiliary variable to its computed value.
This gives a closed graph of trace dimension \(N\), since the map to the inputs retains \(x\) itself and has a bounded inverse onto its range.
The output has only the block \(-p^{-m}Y'x\) possibly nonzero.
Its norm is at most \(4p^{-m}\|x\|\), whereas the input norm is at least \(\|x\|\).
The graph, transported by the column permutation, intersects the spectral range of \(|A_m|\) on \((4p^{-m},\infty)\) trivially.
Equivalently the projection onto the complementary spectral range is injective on the graph, so its trace is at least \(N\) by polar decomposition.
As \(A_m\) is invertible there is no atom at zero, and \(N/n_m\) is bounded below independently of \(m\).

In fact every sufficiently large size \(n\) admits such a pencil with loss at least \(c' n^{1+1/399}\) and \(\log(2+\|A\|_{\ell^1})\asymp n^{1/399}\).
Take \(m=\lfloor(n/C_*)^{1/399}\rfloor\) for an upper bound \(n_m\le C_*m^{399}\).
Then \(n_m\le n\) and \(n_m\asymp n\), and adjoining an identity summand leaves the logarithm unchanged.

### Scope and comparison

Both the group and the list \(S\) are fixed before the precision increases.
The original incidence system of C755 has no separate slopes for the two leg indices.
The auxiliary coordinates (4) allow the two scalar expansions in (7) to separate while retaining the original group labels and a bijection on omitted positions.
This step is absent from the construction of the different group in [C2487](Yin_C_A2487_v1.md#statement).
It also brings the original \(H_p\) under the [simultaneous finite rank obstruction in C2487](Yin_C_A2487_v1.md#simultaneous-finite-rank-bounds).
Indeed use \(q s^d\) fixed positions, \(L\) repetitions, the two fixed support sets from (2) and \(\beta=e^{4\sqrt r}/(q(s/q)^d)\) there.
In the proof of [C2487 (8)](Yin_C_A2487_v1.md#simultaneous-finite-rank-bounds) the counting inequality for a fixed test only needs \(b\le\beta q s^d L\) at each precision before division by \(m L\) and passage to the limit.
More explicitly, after the common projection killing the multiplication defects, a fixed nonzero minor of order \(j\) and determinant \(c_0\) on the integral diagonal blocks in characteristic zero gives
\[
               (m-\nu_p(c_0))j L\le m b d_0
\]
for the size \(d_0\) of the specialized matrices, by the counting in [C2485](Yin_C_A2485_v1.md#argument).
This yields \(j\le\beta q s^d d_0\), including the trivial case of rank zero.
In characteristic \(p\) apply the width bound directly after reduction.
Adding back the lost images and using the padding and tensor argument after C2487 (8) gives the same simultaneous estimate (2) there with \(a\) there replaced by \(q s^d\), on the two support sets here.
Consequently, for each fixed field of characteristic zero or \(p\), at least \((1-16\beta)q s^d\) of these distinct infinite-order elements are killed by every homomorphism to a rank metric ultraproduct of general linear groups over that field.
Here the distance is the rank of the difference divided by the matrix size, as in C2487.

The restrictions in [C2488](Yin_C_A2488_v1.md#statement) and [C2493](Yin_C_A2493_v1.md#statement) charge integer additions or scalar logarithmic volumes.
Here such operations are free.
The argument leaves open a bound charging them on this fixed group and the torsion-free questions of A0006.

The search on 30 December 2026 UTC covered the project constructions of [C754](Yin_C_A0754_v1.md#decision-reviewed-free-kernel), C755, [C2484](Yin_C_A2484_v1.md#decision-reviewed-fixed-labels) and C2487, local literature overviews on interpolation and multiplicities, and the [public discovery coverage recorded in C2516](Yin_C_A2516_v1.md#argument).
A web search for Mghirbi and Douglas, linear soficity, hyperbolic determinant counterexamples and interpolation on finite field lines at increasing prime powers supplied no direct transfer at discovery depth.
The transfer above uses the project inputs, with no new external theorem or priority claim.

## Current assessment

[Selected decision](#decision-reviewed-fixed-hyperbolic-prices)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T12:13 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Every fixed C755 group and fixed generating set, including minimal field sizes, (1)–(2), all sufficiently large sizes, bounded invertibility, the small spectrum assertion and the simultaneous rank obstruction. |
| argument | [Argument](#argument) | The two auxiliary points, constant indices and bijections, interpolation, width, the pair of omissions, diagonal generators, rank comparison and all estimates. |
| dependency | [C755](Yin_C_A0755_v1.md#decision-reviewed-hyperbolic-examples) | The specified groups, finite point geometry, grid, field sizes and line directions. |
| dependency | [C754](Yin_C_A0754_v1.md#decision-reviewed-free-kernel) | Triangle identities, the embedding and free omitted words, and the based element convention. |
| dependency | [C2484](Yin_C_A2484_v1.md#decision-reviewed-fixed-labels) | The finite coefficient ring, interpolation identity (6) and separation by powers. |
| dependency | [C753](Yin_C_A0753_v1.md#decision-reviewed-stable-counterexample) | Cyclic differences and comparison with the integral pencil (10). |
| dependency | [Luc22 U001](../audits/literature/Luc22/Yin_U001.md#the-determinant-excludes-the-kernel) | Theorem 14.18 on products and triangular matrices with the stated support hypotheses. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Adjacency bound on the four-regular tree in the proof of (7). |
| dependency | [C1865](Yin_C_A1865_v1.md#decision-reviewed-integrated-tail) | Vanishing power traces and (2) for the mean of two free generators. |
| dependency | [C2487](Yin_C_A2487_v1.md#decision-reviewed-diffuse-rank) | The simultaneous rank tests (2) and (8) with the fixed set of omissions here. |
| dependency | [C2485](Yin_C_A2485_v1.md#decision-reviewed-linear-sofic) | Specialization, projection and counting for the finite rank test. |
| support | [C2488](Yin_C_A2488_v1.md#decision-reviewed-factor-cost) | Comparison with costs of the integral coefficient operations. |
| support | [C2493](Yin_C_A2493_v1.md#decision-reviewed-residual-growth) | Comparison with the scalar volume test. |

### Decision reviewed-fixed-hyperbolic-prices

| Field | Value |
| --- | --- |
| date | 2026-12-30T12:19 |
| status | proved |
| reason | I accept the transfer on the original groups, including the two bijections and the width estimate for every allowed field size. This excludes every finite price per generator when integer operations are free. The matrix size and scalar coefficients both grow. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Every fixed C755 group and fixed generating set, including minimal field sizes, (1)–(2), all sufficiently large sizes, bounded invertibility, the small spectrum assertion and the simultaneous rank obstruction. |
| argument | [Argument](#argument) | The two auxiliary points, constant indices and bijections, interpolation, width, the pair of omissions, diagonal generators, rank comparison and all estimates. |
| dependency | [C755](Yin_C_A0755_v1.md#decision-reviewed-hyperbolic-examples) | The specified groups, finite point geometry, grid, field sizes and line directions. |
| dependency | [C754](Yin_C_A0754_v1.md#decision-reviewed-free-kernel) | Triangle identities, the embedding and free omitted words, and the based element convention. |
| dependency | [C2484](Yin_C_A2484_v1.md#decision-reviewed-fixed-labels) | The finite coefficient ring, interpolation identity (6) and separation by powers. |
| dependency | [C753](Yin_C_A0753_v1.md#decision-reviewed-stable-counterexample) | Cyclic differences and comparison with the integral pencil (10). |
| dependency | [Luc22 U001](../audits/literature/Luc22/Yin_U001.md#the-determinant-excludes-the-kernel) | Theorem 14.18 on products and triangular matrices with the stated support hypotheses. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Adjacency bound on the four-regular tree in the proof of (7). |
| dependency | [C1865](Yin_C_A1865_v1.md#decision-reviewed-integrated-tail) | Vanishing power traces and (2) for the mean of two free generators. |
| dependency | [C2487](Yin_C_A2487_v1.md#decision-reviewed-diffuse-rank) | The simultaneous rank tests (2) and (8) with the fixed set of omissions here. |
| dependency | [C2485](Yin_C_A2485_v1.md#decision-reviewed-linear-sofic) | Specialization, projection and counting for the finite rank test. |
| support | [C2488](Yin_C_A2488_v1.md#decision-reviewed-factor-cost) | Comparison with costs of the integral coefficient operations. |
| support | [C2493](Yin_C_A2493_v1.md#decision-reviewed-residual-growth) | Comparison with the scalar volume test. |
| review | [R2521](../audits/reviews/Yin_R_A2521_v1.md#finding) | Independent review of the full statement and argument, all field sizes and generating sets, the spectral mass and the simultaneous rank bounds. |
