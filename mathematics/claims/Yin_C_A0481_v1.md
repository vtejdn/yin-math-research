---
author: Yin
---
# Determinant inequalities on finite balls of a free quotient

This project deduction for [A0007](../tasks/Yin_T_A0007_v1.md#contract) concerns the [negative central summand of the nonsofic extension](../strategies/Yin_S_A0022.md#current-question-and-mechanism).
The finite sets below lie in the free quotient.
Their compressions are matrices over the group von Neumann algebra of the kernel.
The comparison uses a difference of logarithms, so the determinant bound for individual matrices over the kernel leaves a further inequality to prove.

## Statement

Let \(P=\Gamma\rtimes F\), where \(F=\langle y,d\rangle\) is free of rank two.
Write \(\alpha_x=\operatorname{Ad}_x\) on the group von Neumann algebra of \(\Gamma\).
One can take \(p=1\) or \(p=(1-j)/2\) for a central involution \(j\in\Gamma\) fixed by \(F\).
On \(p\mathcal N(G)\) for \(G=\Gamma,P\) use the tracial state \(\tau_{G,p}(T)=\tau_G(pT)/\tau_G(p)\) from left convolution.
Write \(\operatorname{Tr}_{G,p}\) for its sum on the matrix diagonal in any size.
All matrices, identities, kernels and ranges below are taken on this summand, with group-ring entries acting by restriction.
For \(A\in M_k(\mathbb ZP)\), \(k\ge1\), put
\[
  C=A^*A,\qquad \nu=\operatorname{Tr}_{P,p}\mathbf1_{\{0\}}(C),\qquad
  \mathcal P_{P,p}(A)=\operatorname{Tr}_{P,p} f(|A|),
  \quad f(0)=0,\quad f(u)=\log u\ (u>0).
\]

For \(C=\sum_{g\in F}C_g g\), with coefficients on the left, and a finite \(U\subset F\), define
\[
   C[U]_{x,z}=\alpha_{x^{-1}}(C_{xz^{-1}})\quad(x,z\in U),\qquad
   L_t(U)=\operatorname{Tr}_{\Gamma,p}\log(C[U]+tI)\quad(t>0).
\]
In particular \(C[U]\) compresses the whole Gram matrix, including products through intermediate sites outside \(U\).
Write \(B_R=\{x\in F: |x|\le R\}\) for integer \(R\ge0\), \(S=\{y,d\}\), and
\[
   E_s(R)=B_R\cup B_Rs,\qquad
   F_R(t)=\sum_{s\in S} L_t(E_s(R))-3L_t(B_R).
\]

1. For fixed \(t>0\), \(F_R(t)\) decreases to \(\operatorname{Tr}_{P,p}\log(C+tI)\) as \(R\to\infty\).
   For fixed \(R\), \(F_R(t)\) increases with \(t\).
   Consequently
   \[
        2\mathcal P_{P,p}(A)
           =\inf_{R\ge0,\ t\in\mathbb Q,\ 0<t\le1}
                        \bigl(F_R(t)-\nu\log t\bigr).                 \tag{1}
   \]
   The equality allows \(-\infty\).
2. If \(\nu=0\) and the [omitted-zero bound](../tasks/Yin_T_A0007_v1.md#original-question) holds on the chosen summand of \(\Gamma\), then each \(C[U]\) is injective with finite logarithmic determinant.
   Using those logarithms to define \(F_R(0)\), we have
   \[
        F_R(0)\ \downarrow\ 2\mathcal P_{P,p}(A).
                                                                    \tag{2}
   \]
   For singular inputs, even injectivity of every finite compression need not justify (2).
3. For the [group of C467](Yin_C_A0467_v1.md#the-group) take \(p=(1-j)/2\).
   Then \(D(P)\) is equivalent to
   \[
                   F_R(t)\ge\nu\log t                                \tag{3}
   \]
   for every \(k,A,R,t\) in (1).
   It suffices to test all square pencils
   \[
                    A=Y_0+Y_1y+Y_2d,\qquad Y_i\in M_k(\mathbb Z\Gamma).
                                                                    \tag{4}
   \]
   In this test one may even subtract \(b\nu\) on the right of (3) for one fixed \(b\ge0\) independent of the pencil, its size, \(R\) and \(t\).
   The nullity in (4) has a formula using only projections over the kernel group, given in (7) below.

We also give [two failures of removing the regularization first](#zero-singular-values-in-finite-compressions).
They concern the finite compression procedure, and neither gives a violation of \(D(P)\).

## Argument

### The trace of a polynomial on the tree

Decompose \(\ell^2(P)\) using \(x\Gamma\), identifying \(\delta_h\) in copy \(x\) with \(\delta_{xh}\) for \(h\in\Gamma\).
The action of \(C_g g\) from copy \(z\) lands in copy \(x=gz\) and acts there by \(\alpha_{x^{-1}}(C_g)\) in the indicated coordinates.
The projection \(p\) acts identically in all copies.
Thus \(C[U]\) is the stated compression, and translating all indices on the right by \(a\in F\) applies the trace-preserving automorphism \(\alpha_{a^{-1}}\) to all blocks.
Applying \(\tau_{\Gamma,p}\) to the diagonal block at \(1\) and summing over the \(k\) coordinates gives the \(P\)-trace on the summand.
Indeed taking this block on group-ring elements retains the coefficient of the trivial free word, and multiplication by \(p\) retains the same free coordinates.

For a continuous real function \(h\) on a common spectral interval, write
\[
 G_h(U)=\operatorname{Tr}_{\Gamma,p}h(C[U]),\qquad
 T_R(h)=\sum_{s\in S}G_h(E_s(R))-3G_h(B_R).
\]
Use the tree with edges \(x\leftrightarrow sx\), \(s\in S\).
Its metric is invariant under right translations.
Let \(l\ge1\) bound the word lengths with \(C_g\ne0\).
For a polynomial \(h\) of degree \(m\),
\[
             T_R(h)=\operatorname{Tr}_{P,p} h(C)\qquad(R\ge ml).
                                                                    \tag{5}
\]
To see this, expand a monomial into closed walks of blocks, retaining the starting site of each walk.
Every orbit under right translations has a unique walk starting at \(1\).
Its trace weight is constant on the orbit, by the automorphism calculation.
For the finite set \(K\) of sites visited by that representative put
\[
                 I=\bigcap_{x\in K} B_R x .
\]
This is the set of centers whose radius \(R\) ball contains \(K\).
It is a finite subtree since balls are convex, and it contains \(1\) by the propagation bound.
No connectedness of \(K\) is required.

The number of translates of the walk contained in \(B_R\) is \(|I|\), by translating the ball back instead.
Likewise, summing over \(s\in S\), the edge terms count all unoriented edges whose two radius \(R\) balls together cover \(K\).
Indeed each unoriented edge is a unique right translate of one of \(\{1,y\},\{1,d\}\).
These edges are precisely the ones incident to \(I\).
For the nontrivial direction let \(\{u,v\}\) have the covering property.
Each ball \(B_Rx\) with \(x\in K\) contains \(u\) or \(v\).
Choose \(w\in I\), say on the \(u\)-side after deleting the edge.
If such a ball contains \(v\), it also contains \(u\) by convexity along the path from \(w\).
Thus \(u\in I\).
The number of edges incident to \(I\) is \(4|I|-(|I|-1)=3|I|+1\).
Subtracting \(3|I|\) leaves the weight of the single walk starting at \(1\), also for a constant monomial.
This proves (5).

### Uniform approximation at a fixed positive parameter

We need control independent of the exponentially growing sizes of the compressions.
Take \(M\ge1\) with \(\|C\|\le M\).
For \(a\in S\cup S^{-1}\), let \(D_a(R)\) be the part of \(B_R\) on the \(1\)-side of the edge \(\{1,a\}\), including \(1\).
Use \(D_a(-1)=\varnothing\).
The two parts of \(E_s(R)\) after cutting its central edge are \(D_s(R)\) and \(D_{s^{-1}}(R)s\).
The branches of \(B_R\) after deleting \(1\) are the sets \(D_{a^{-1}}(R-1)a\).
For \(D_b(R)\) the same list omits the branch \(a=b\).

For each of these three kinds of set \(V\), define \(J_h(V)\) as \(G_h(V)\) minus the sum of \(G_h\) on the indicated parts or branches.
The trace of the root itself remains in \(J_h\) when the root was deleted.
Right-translation invariance gives
\[
   T_R(h)=\sum_{s\in S}J_h(E_s(R))
           +\sum_{a\in S\cup S^{-1}}J_h(D_a(R))-3J_h(B_R).            \tag{6}
\]
Indeed the edge parts give each \(D_a(R)\) once, and their decompositions give each branch of \(B_R\) three times.

Let \(D\) be the direct sum of the compressions on these pieces, adding a zero \(k\)-block at the deleted root when necessary.
A nonzero block of \(C[V]-D\) joins sites at distance at most \(l\) across the cut, or involves the deleted root.
Both sites must lie within distance \(l\) of the root or of an endpoint of the central edge.
Thus \(C[V]-D\) is supported on a coordinate projection of trace at most \(2k|B_l|\), even if individual steps skip sites.
Its norm is at most \(2M\), and the segment between \(D\) and \(C[V]\) stays between \(0\) and \(MI\).
Differentiating a polynomial along this segment under the trace and using cyclicity gives
\[
 |J_h(V)|\le k|h(0)|+4kM|B_l|\,\|h'\|_{\infty,[0,M]} .
\]
In fact the derivative is the trace of \(h'\) at the interpolated matrix times \(C[V]-D\), so one may compress the product to the indicated projection.
The estimate extends to \(C^1\) functions by uniformly approximating the derivative by polynomials and integrating with the prescribed value at zero.
This extension is first made on each finite set separately.
Equation (6) then gives a uniform bound for \(T_R\) by nine times the displayed right-hand side.
Combining with (5) and the bound \(k\|h\|_\infty\) for the limiting trace proves convergence for every \(C^1\) function.
In particular \(h(u)=\log(u+t)\) gives the claimed limit for \(F_R(t)\).

### Two monotonicities

Fix \(t>0\).
For \(U\subset V\) finite and \(x\notin V\), the increment of \(L_t\) on adjoining \(x\) to \(V\) is at most that for \(U\).
Indeed the increment is the trace of the logarithm of the Schur complement at \(x\), by triangular elimination and [multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation).
The [triangular determinant formula](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) makes the shear costs zero.
For an input vector at \(x\) the quadratic form of this Schur complement is the minimum over the other coordinates of the form of \(C+tI\), by completing the square.
Enlarging the allowed coordinates decreases the minimum.
The trace of the logarithm preserves this order, as follows from the integral of \((1+s)^{-1}I-(T+sI)^{-1}\) over \(s>0\) for a positive invertible \(T\), and order reversal for inversion.
The latter follows by conjugating the larger operator by the inverse square root of the smaller one.

Here use the other tree, with edges \(x\leftrightarrow xs\) for \(s\in S\).
Its balls at \(1\) are the same \(B_R\).
For \(K\) a finite connected set in this tree, form
\[
           F(K,t)=\sum_{s\in S}L_t(K\cup Ks)-3L_t(K).
\]
Adjoin a vertex \(x\) adjacent to \(K\).
Let \(\delta=L_t(K\cup\{x\})-L_t(K)\).
In the \(s\)-term the potential new sites are \(x\) and \(xs\).
Across the two terms precisely one of the four occurrences already belongs to the old union, since \(x\) has exactly one neighbor in \(K\).
Each genuinely new site costs at most \(\delta\), by the increment inequality starting from \(K\) or \(Ks\) and right-translation invariance.
This counts exactly three increments, which matters even for negative \(\delta\).
Hence \(F(K\cup\{x\},t)\le F(K,t)\).
Growing \(B_R\) to \(B_{R+1}\) proves the first monotonicity.

For the other one, \(L_t'(U)=\operatorname{Tr}_{\Gamma,p}(C[U]+tI)^{-1}\).
When passing from \(U\) to a larger set the diagonal blocks of the inverse at the old sites increase in positive order.
Indeed the compression of the new inverse to \(U\) is the inverse of the Schur complement there, and that complement is at most \(C[U]+tI\).
For each \(s\), count a copy of every \(x\in K\) at \(x\) in \(K\cup Ks\), and also a copy at \(xs\) in the same union.
The inverse trace at either copy dominates the original contribution at \(x\).
Collisions in a given union occur precisely for \(x,xs\in K\) at the site \(xs\), and each collision is between two copies.
There is one such collision per edge of the tree on \(K\).
Root this finite tree and discard at each collision the copy contributed by the child.
Each nonroot vertex loses one of its four copies, and the root keeps all four.
All remaining copies are distinct within their respective unions.
Positivity therefore gives
\[
      \sum_{s\in S}L_t'(K\cup Ks)\ \ge\ 3L_t'(K).
\]
In particular \(F_R'(t)\ge0\).

### The kernel term and the pencil test

Subtracting \(\nu\log t\) from the limiting trace of \(\log(C+tI)\) removes the atom at zero exactly.
On the positive spectrum the logarithms then decrease as \(t\downarrow0\).
They are bounded above for \(t\le1\), so monotone convergence applied to their differences from a constant proves (1), including possible divergence.
If \(A\) is injective, the same is true of \(C[U]\) by extending vectors by zero and testing the quadratic form.
These are restrictions of integral matrices over \(\Gamma\), so the assumed determinant bound gives finite logarithms at \(t=0\).
The two monotonicities now allow taking the infimum in \(t\) first, proving (2).

For C467 the [trace splitting in C470](Yin_C_A0470_v1.md#decision-reviewed-central-projection) gives the bound on the chosen summand of \(\Gamma\) and identifies \(D(P)\) with nonnegativity on the corresponding summand of \(P\).
This gives (3) for all matrices by (1).

In the pencil case put \(u_0=1,u_1=y,u_2=d\).
With rank the trace of the range projection in the indicated summand, one has
\[
 \nu=\max_{W=W^*=W^2\in M_k(p\mathcal N(\Gamma))}
 \left\{\operatorname{Tr}_{\Gamma,p}(W)-
   \operatorname{rk}_{\Gamma,p}
       [Y_i\alpha_{u_i}(W)]_{i=0}^2\right\},                         \tag{7}
\]
where the bracket denotes a horizontal row of three blocks.
For \(p=1\) this is [C408, equation (8)](Yin_C_A0408_v1.md#the-smallest-maximizing-projection), whose argument at that step uses arbitrary bounded coefficients without any discreteness hypothesis.
For the central cut, every coefficient projection in the unrestricted problem splits along \(p,1-p\), the automorphisms fix these projections, and the objective is the sum of the two objectives with their inherited traces.
The two trial projections may be chosen independently.
On each cut the objective is at most the nullity there by factoring \(AW\) through the displayed row.
The unrestricted maximizer attains the sum of the two nullities and so attains each upper bound.
Dividing by \(\tau_P(p)=\tau_\Gamma(p)\) gives (7).

We prove sufficiency even with the stated loss \(b\nu\).
By (1) the relaxed inequalities give \(2\mathcal P_{P,p}(A)\ge-b\nu\) on all pencils.
For an arbitrary integral \(A\) realize \(C=A^*A\) as a Schur complement of a pencil
\[
            \begin{pmatrix}D&Q\\ U&V\end{pmatrix},
               \qquad C=V-UD^{-1}Q.
\]
Use the [suffix equations of C408](Yin_C_A0408_v1.md#all-matrices-and-the-two-closures).
Take the input \(z_1\) and auxiliary \(k\)-vectors \(z_w\) for the nonempty suffixes of the free words in \(C\).
For \(u=y,d\), impose \(z_{uw}-uz_w=0\) for a positive leading letter and \(uz_{u^{-1}w}-z_w=0\) for a negative one, whenever the indicated suffix occurs in reduced form.
In increasing length these equations give \(Dz+Qz_1=0\) with \(D\) triangular and diagonal blocks \(I\) or \(uI\).
The final output \(\sum_w C_w z_w\) gives the lower row.
The pivot has a bounded integral inverse and ordinary logarithmic determinant zero.
An empty pivot can be replaced by an independent identity block.

Use the [positive diagonal chain of C474](Yin_C_A0474_v1.md#a-chain-with-bounded-kernel-dimension) with this pivot.
Take \(n\) diagonal copies of the displayed pencil with identity blocks just above the diagonal among the final output and input coordinates.
The result \(M_n\) is still a pencil.
The two elimination shears and their inverses have norms bounded independently of \(n\), since their off-diagonal blocks are direct sums of \(UD^{-1}\) and \(D^{-1}Q\) up to sign.
They reduce \(M_n\) to the direct sum of the pivots and
\[
            I_n\otimes C+S_n\otimes I_k,\qquad
                  (S_n)_{ab}=\mathbf1_{b=a+1}.
\]
On the kernel of \(C\) this last operator is a shift with all its positive singular values one and nullity \(\nu\).
On the orthogonal complement the diagonal is injective, so back substitution gives injectivity.
The triangular formula there gives logarithm \(n\mathcal P_{P,p}(C)\), with the inherited trace.
Consequently \(M_n\) has nullity \(\nu\).
By the [change of metric formula of C347](Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric), each shear of ordinary determinant one changes the omitted-zero logarithm by at most \(\nu\) times the logarithm of the larger of its norm and its inverse norm, preserving \(-\infty\) as well.
Indeed the correction is a trace over the complementary range or initial projection, each of trace \(\nu\).
These finite tracial arguments apply inside \(p\) with the chosen trace.
Thus for some \(c\) independent of \(n\),
\[
   -b\nu/2\ \le\ \mathcal P_{P,p}(M_n)
        \ \le\ n\mathcal P_{P,p}(C)+c\nu
        = 2n\mathcal P_{P,p}(A)+c\nu .
\]
Letting \(n\to\infty\) proves the sufficiency.
In particular, linearization here has no per-copy loss in the final bound, even though a single elimination can change the omitted-zero logarithm.

### Zero singular values in finite compressions

Write \(\nu(U)=\operatorname{Tr}_{\Gamma,p}\mathbf1_{\{0\}}(C[U])\).
Then
\[
        \sum_{s\in S}\nu(E_s(R))-3\nu(B_R)\ \le\ \nu.
                                                                    \tag{8}
\]
Indeed divide the comparison \(F_R(t)\ge\operatorname{Tr}_{P,p}\log(C+tI)\) by the negative number \(\log t\) for \(0<t<1\) and let \(t\downarrow0\).
On the bounded spectral interval, \(\log(u+t)/\log t\) is uniformly bounded for \(0<t\le1/2\) and tends pointwise to \(\mathbf1_{\{0\}}(u)\).
The same argument shows that the left side in (8) increases with \(R\).
Two examples illustrate the effect of replacing logarithms by omitted-zero logarithms before taking a limit.
Their entries use only the free letters, whose traces on either summand are the regular trace of \(F\), since a nontrivial free coordinate is unchanged by multiplication by \(j\).

First take
\[
             A=\begin{pmatrix}1-y&1-d\\0&0\end{pmatrix}.
\]
The adjoint of the first row is injective, since no nonzero square-summable vector can be invariant under translation by \(y\).
Polar decomposition gives \(\nu=1\).
The free group is residually finite by the [finite path construction in C467](Yin_C_A0467_v1.md#two-central-quotients).
Its regular trace is approximated by finite quotient actions, so the [Elek–Szabó theorem](../audits/literature/ES05/Yin_U001.md#es05-u001) gives \(\mathcal P_{P,p}(A)\ge0\).

For a nonempty finite connected \(U\) in the tree with edges \(x\leftrightarrow sx\), the two columns at each \(x\in U\) are the oriented incidence vectors joining \(x\) to \(yx,dx\).
Together these edges form a finite tree.
They are distinct and connect all sites of \(U\) because every internal edge has its initial endpoint there.
The tree has \(2|U|\) edges and \(2|U|+1\) vertices.
The Gram matrix \(C[U]\) is scalar on the coefficient space, is injective and has logarithm \(L_0(U)=\log(2|U|+1)\).
Indeed deleting any one row of the incidence matrix gives determinant of absolute value one by removing leaves other than that chosen root.
Expanding the Gram determinant as the sum of the squares of the maximal minors gives the stated value.
The same independence of the columns holds on arbitrary finite subsets by inclusion in a ball.
Now \(|B_R|=2\cdot3^R-1\) and \(|E_s(R)|=3^{R+1}-1\), by counting levels on the two sides of the central edge.
Thus the left side in (8) is always zero, and
\[
       F_R(0)=2\log(2\cdot3^{R+1}-1)-3\log(4\cdot3^R-1)
                    \ \longrightarrow\ -\infty .
\]
This loss persists with positive Gram compressions and no finite kernel.

For a separate obstruction consider \(A=1+y\), with zero nullity and logarithm zero.
Indeed \(y\) has Haar spectral law and the integral of \(\log|1+z|\) on the circle vanishes by factoring \(1-z^2\) and using invariance under \(z\mapsto z^2\).
The logarithmic singularities are integrable.
Use the selfadjoint matrix
\[
                   H=\begin{pmatrix}0&A\\ A^*&0\end{pmatrix}.
\]
Here consider compressing \(H\) itself on a different tree.
For each \(x\in F\) there are two vertices \((-,x),(+,x)\), and \((-,x)\) is joined to \((+,gx)\) for \(g=1,y,d\).
This is a three-regular tree.
It is connected since two steps allow multiplication by each free letter or its inverse.
On any nonbacktracking cycle the alternating product of labels and inverse labels is nontrivial, since adjacent labels differ and removing a single identity label puts like signs together.
In \(H\) the \(d\)-edges have weight zero and the remaining edges have weight one.

With \(G_h(V)\) now denoting the trace of \(h\) of the compression of \(H\) to \(V\), take the sum on one radius \(R\) edge neighborhood for each of the three labels, minus twice the sum on one radius \(R\) vertex ball for each of the two signs.
An edge neighborhood is the union of the balls at its two endpoints.
Denote this difference by \(T_R^{\mathrm{bi}}(h)\).
If \(h_n\) is the trace for adjacency on a path of \(n\) vertices, \(h_0=0\), then
\[
                  T_R^{\mathrm{bi}}(h)=2(h_{2R+2}-h_{2R+1}).
\]
To verify it, let \(V\) be the value on a vertex ball, and \(D_g\) the value on its part after removing the branch starting with label \(g\).
These values are independent of sign by the label-preserving symmetries of the tree.
The component of the root after ignoring zero edges is a path of \(2R+1\) vertices, and it has \(R+1\) vertices in \(D_g\) for an active label.
Gluing two such parts along an active edge therefore gives \(2D_g+h_{2R+2}-2h_{R+1}\), while the inactive edge gives \(2D_d\).
When adding the three \(D_g\), each off-path component of the ball is counted twice, because it lies in a single branch.
The root components together contribute \(2h_{R+1}+h_{2R+1}\).
Substituting these counts and subtracting \(4V\) proves the formula.

An even path has invertible adjacency of determinant of absolute value one.
For an odd path of \(2R+1\) vertices the nullity is one and the omitted-zero logarithm is \(\log(R+1)\).
Indeed the characteristic polynomials satisfy \(P_0=1,\ P_1=X,\ P_n=XP_{n-1}-P_{n-2}\) by endpoint expansion, giving \(P_{2R}(0)=(-1)^R\) and \(P_{2R+1}'(0)=(-1)^R(R+1)\) by induction.
Hence \(T_R^{\mathrm{bi}}\) on the kernel indicator is \(-2\), and on the function \(u\mapsto f(|u|)\) it is \(-2\log(R+1)\).
Both target traces are zero.
This failure for an injective input concerns the alternative selfadjoint compression and is compatible with (2).

### Sources and limits

The comparison with [Austin, *Annealed almost periodic entropy*, arXiv v3](https://arxiv.org/pdf/2507.08909v3#page=7) is with Theorem A, (1.2)–(1.4) on pp. 6–7 and Corollary 4.11, (4.11) on p. 28.
There the finite determinants are those of ordinary complex matrices from a matrix-valued positive definite function on the free group.
Inverting the indices converts the left translates in (1.4) to right translates with inverse generators, which give the same two-set values by translation.
The source also discusses the regular determinant in §13.3.1, (13.8)–(13.9).
[Bowen, *A measure-conjugacy invariant for free group actions*, arXiv v2](https://arxiv.org/pdf/0802.4294v2#page=12), Proposition 5.1, gives the splitting monotonicity for partition entropies.
Here the increments of the operator logarithms can be negative, so the exact count in the growth step is needed.
The earlier [scalar periodic tree comparison](../ledger/Yin_L_A0016_v1.md#setting-and-inspected-sources) records BBGSS23, Theorem 2.1, (2.6) for the vertex and edge product with the [positive edge hypotheses](../ledger/Yin_L_A0015_v1.md#a-geometric-index-mechanism-beyond-algebraicity).
These comparisons concern the origins and scope of the formulas.
The argument above proves the trace limit and both monotonicities directly for the coefficient algebra and action here.
A bounded search on 13 December 2026 for determinant formulas on trees, free quotients and free-group entropy identified these related formulas.
The comparison uses the indicated passages without a full audit of the papers or a claim of priority.

The real number \(\nu\) in (3) still requires a von Neumann dimension, which (7) locates over \(\Gamma\).
Even for (2) nonnegativity of each individual \(L_0\) does not by itself control the subtraction in \(F_R(0)\).
The sign of (3) for all pencils of C467 remains open.

## Current assessment

[Selected decision](#decision-reviewed-finite-ball-test)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-13T19:00 |
| status | open |
| reason | The finite-ball comparison, treatment of kernels, reduction to pencils and two counterexamples to premature removal of the regularization await review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both monotonicities, (1)–(4), the nullity formula (7), the allowed loss and the failures of changing the order of limits. |
| argument | [Argument](#argument) | Walk counts, control near the cut, growth and inverse comparisons, central restriction, chains and the two finite tree calculations. |
| dependency | [C467](Yin_C_A0467_v1.md#decision-reviewed-explicit-extension) | Group and free action, fixed central involution, residual finiteness of the free group and the role of the nonsofic example. |
| dependency | [C470](Yin_C_A0470_v1.md#decision-reviewed-central-projection) | The normalized central test for both groups and the determinant bound on the kernel summand. |
| dependency | [C408, (8)](Yin_C_A0408_v1.md#the-smallest-maximizing-projection) | Unrestricted projection formula applied before the central cut. |
| dependency | [C408, suffix equations](Yin_C_A0408_v1.md#all-matrices-and-the-two-closures) | Integral linearization in the positive free generators. |
| dependency | [C474](Yin_C_A0474_v1.md#a-chain-with-bounded-kernel-dimension) | Positive diagonal chain and bounded nullity at growing size. |
| dependency | [C347](Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric) | Change of the logarithm on complementary projections under elimination. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Multiplicativity for the Schur comparison. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Triangular factors with the inherited corner traces. |
| dependency | [ES05](../audits/literature/ES05/Yin_U001.md#es05-u001) | Nonnegativity over the free subgroup in the first example. |

### Decision reviewed-finite-ball-test

| Field | Value |
| --- | --- |
| date | 2026-12-13T19:35 |
| status | proved |
| reason | The two tree decompositions give the trace limit and both monotonicities. Keeping the kernel term yields the signed test in every size and the pencil reduction, including a uniform loss proportional to nullity. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both monotonicities, (1)–(4), the nullity formula (7), the allowed loss and the failures of changing the order of limits. |
| argument | [Argument](#argument) | Walk counts, control near the cut, growth and inverse comparisons, central restriction, chains and the two finite tree calculations. |
| dependency | [C467](Yin_C_A0467_v1.md#decision-reviewed-explicit-extension) | Group and free action, fixed central involution, residual finiteness of the free group and the role of the nonsofic example. |
| dependency | [C470](Yin_C_A0470_v1.md#decision-reviewed-central-projection) | The normalized central test for both groups and the determinant bound on the kernel summand. |
| dependency | [C408, (8)](Yin_C_A0408_v1.md#the-smallest-maximizing-projection) | Unrestricted projection formula applied before the central cut. |
| dependency | [C408, suffix equations](Yin_C_A0408_v1.md#all-matrices-and-the-two-closures) | Integral linearization in the positive free generators. |
| dependency | [C474](Yin_C_A0474_v1.md#a-chain-with-bounded-kernel-dimension) | Positive diagonal chain and bounded nullity at growing size. |
| dependency | [C347](Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric) | Change of the logarithm on complementary projections under elimination. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Multiplicativity for the Schur comparison. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Triangular factors with the inherited corner traces. |
| dependency | [ES05](../audits/literature/ES05/Yin_U001.md#es05-u001) | Nonnegativity over the free subgroup in the first example. |
| review | [Independent finding R423](../audits/reviews/Yin_R_A0423_v1.md#finding) | Full proof including the distinct Cayley tree conventions, the kernel formula, both counterexamples and the restricted source comparisons. |
