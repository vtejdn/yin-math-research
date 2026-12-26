---
author: Yin
---

# Local uniqueness for a fixed commutator solution and the cost of a movable term

On 26 December 2026 UTC a delegated researcher for Yin developed the fixed-solution test and the shorter-list obstructions for [A0003](../tasks/Yin_T_A0003_v3.md#contract) along [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions).
I checked these arguments and added the bounds on both endpoint dimensions and the consequences at the first possible rank above the threshold.
For each fixed solution, a finite family of extra commutator equations with prescribed ranges can replace [the local test](Yin_C_A0131_v4.md#statement).
For a solution of minimum total rank, failure of the local test forces a nonzero rank-one commutator sum after deleting any one term that moves under a local map.
The argument below gives the exact rank increment on the shorter list and an analogous obstruction when minimizing the dimension of an endpoint space.
Whether those obstructions can occur in a torsion-free group remains open here.

## Statement

For the fixed marking let \(m\) be the least total complex input rank giving a nonzero commutator sum of complex rank one, or infinity if none exists.
The conclusions below concern the original finite-rank equation (1) of A0003, with \(k\) the sum of its input ranks.

* For a given solution the local uniqueness of C131 v4 is equivalent to (4) below.
  At the level of existence this gives a criterion on every marking with a single common denominator and only existential quantifiers on operators.
* At minimum \(k\), every movable position gives the fractional increment (5) after its deletion.
  Failure of local uniqueness then requires movable labels satisfying a relation even after identifying inverses and repetitions.
  Minimizing a range or endpoint dimension separately still gives a proper sublist obstruction.
* If \(k\le m\), then \(u\in D_G\), and every solution of minimum total rank passes the local test.
  If \(u\notin D_G\), both endpoint dimensions of any solution are at least \(m+2\).
* At \(k=m+1\) and \(u\notin D_G\), both dimensions are \(k+1\), every position is movable on both sides, and each single deletion on each side gives a square matrix of size \(m\) with rank strictly between \(m-1\) and \(m\).
  The corresponding projections of (5) obey the rationality restrictions proved below.

## Argument

### The fixed solution

Let \(G=\langle X_1,\ldots,X_d\rangle\) be a finitely generated torsion-free discrete group with the marking fixed.
Identify a group element with its left multiplier in \(M=\mathcal N(G)\), and let \(U=L^0(M)\), \(H=\ell^2(G)=L^2(M,\tau)\) for the group trace.
Write \(D_G\) for the division closure of \(\mathbb CG\) in \(U\).
Take any \(u\in U\) with a solution of [equation (1)](../tasks/Yin_T_A0003_v3.md#contract), including both denominators \(s,t\).
For \(g\in G\) write \(\rho_g\) for right multiplication, \(\Psi_g(l\otimes r)=lg\otimes r-l\otimes gr\), and \(\delta v=v\otimes1-1\otimes v\).
All tensors use the algebraic tensor product over \(\mathbb C\).
Under the [finite-rank identification](Yin_C_A0131_v1.md#balancing-and-ordinary-finite-rank) \(\Theta(l\otimes r)\xi=l\tau(r\xi)\), decompose \(-s^{-1}\Theta^{-1}(T_j)t^{-1}\) into as few simple tensors as possible for each position \(j\) in the marking.
Listing the resulting terms, with \(g_i\) the label at their position, gives
\[
 \delta u=\sum_{i=1}^{k}\Psi_{g_i}(l_i\otimes r_i),\qquad
 k=\sum_j\operatorname{rank}_{\mathbb C} T_j,\qquad
 V=\mathbb C1+\sum_j s^{-1}\operatorname{Ran}T_j
   =\operatorname{span}_{\mathbb C}\{1,l_1,\ldots,l_k\}.                   \tag{2}
\]
Conversely, any such tensor expression gives a solution with the same or smaller ranks per position by clearing its outer factors.
All minimizations below allow the denominators to change.
The normalized space \(V\) and its first translates have exactly the relations of \(sV\) and its translates.

Put \(E=V+\sum_j VX_j\).
Local uniqueness means that every complex-linear map \(\phi:E\rightarrow U\) with \(\phi(1)=0\) and \(\phi(vX_j)=\phi(v)X_j\) on \(V\) vanishes on \(V\).
The local test on \(sV\) with values in \(H\) is equivalent by transport and simultaneous left clearing of a finite basis of images, followed by extension by zero off the finite-dimensional domain. [Relation matrix](Yin_C_A0131_v4.md#the-relation-matrix-of-the-prescribed-subspace)
The equation gives \(u\in E\) by contracting the second tensor factor with a linear functional taking value one on \(1\).
Applying \(\phi\) to the first factor and multiplying in \(U\) then gives \(\phi(u)=0\).

### Extra finite-rank equations for the given solution

Local uniqueness is equivalent, for this very solution and on every marking, to
\[
                  \delta V\subseteq\sum_j\Psi_{X_j}(V\otimes U).         \tag{3}
\]
Indeed applying a local map on the first factor and multiplying gives \(\phi(v)=0\) from a representation of \(\delta v\).
For the converse, choose a basis \(v_1=1,\ldots,v_n\) of \(V\), extended to \(v_1,\ldots,v_N\) of \(E\).
Write \(v_iX_j=\sum_p v_p a_{pij}\) for \(i\le n\).
In the coordinates of \(E\otimes U\), all the boundaries on the right of (3) form the column image over \(U\) of the matrix
\[
             F_{p,(i,j)}=a_{pij}-\delta_{pi}X_j .
\]
Let \(F_0\) omit row one.
A row in the left kernel of \(F_0\), prefixed by a zero, gives the values of a local map on the basis of \(E\).
Local uniqueness makes it zero on \(V\), hence on \(E\).
Thus \(F_0\) has a right inverse over \(U\) by the relative inverse between supports. [Affiliated matrix argument](Yin_C_A0137_v1.md#testing-a-whole-space-or-a-single-vector)
For each \(2\le i\le n\), we can now match \(\delta v_i\) by boundaries in all coordinates except the first.
Their difference is \(1\otimes z\) for some \(z\in U\).
Multiplication in \(U\) kills both \(\delta v_i\) and every boundary, giving \(z=0\).

Equivalently, for the fixed solution require one bounded affiliated unit \(h\) with \(v_i h\in H\) for every \(i\) and finite-rank operators \(S_{ji}\) satisfying
\[
 \operatorname{Ran}S_{ji}\subseteq sV,\qquad
 \sum_{j=1}^d[\rho_{X_j},S_{ji}]
       =\Theta(s\otimes v_i h-sv_i\otimes h),\qquad 2\le i\le n.           \tag{4}
\]
For necessity choose \(h\) clearing the second factors in all the representations from (3) as well.
After outer multiplication by \(s,h\), take minus the corresponding operators.
Conversely a tensor representing an operator with range in \(sV\) belongs to \(sV\otimes H\), so outer division in (4) gives (3).
Each additional operator has complex rank at most \(n\).
When \(u\in V\setminus\mathbb C1\), one may take \(v_2=u\) and omit the corresponding condition in (3) by (2).
For (4) one can choose \(h=t h_0\) with \(h_0\) a bounded affiliated unit clearing the remaining second factors after right multiplication by \(t\), and use \(T_j h_0\) in that column.

In the existential criterion for \(u\in D_G\), one may use \(s=t=h=c\), a positive injective contraction, throughout (1) and (4).
Indeed [the prescribed-space criterion](Yin_C_A0131_v4.md#statement) first gives a solution with local uniqueness.
After (3) has been obtained, clear \(u\), the \(v_i\), and all factors in (2) and (3) simultaneously on both sides by
\(c=(1+\sum_z(zz^*+z^*z))^{-1/2}\) with this finite list of \(z\).
The inequalities \(czz^*c,cz^*zc\le1\) give bounded products.
Outer multiplication preserves tensor ranks and yields exactly \(cV\) as the new prescribed space.
The reverse implication follows from (4), (3) and the same prescribed-space criterion.
Thus the universal operator test can be exchanged for finitely many existential finite-rank equations with no new freely chosen subspace.
The additional second factors are genuine unknowns.
The [complex rank comparison](Yin_C_A0171_v1.md#statement) restricts those factors to \(V\), which can fail even on all solutions for [a free word](Yin_C_A0171_v1.md#a-free-marking).

### Deleting one term in a minimum-rank solution

Assume \(u\notin\mathbb C1\).
Write
\[
       L=\operatorname{span}_{\mathbb C}\{l_i,l_i g_i\}_i,\qquad
       R=\operatorname{span}_{\mathbb C}\{r_i,g_i r_i\}_i .
\]
Each contains \(1,u\) because both factor spaces of the rank-two tensor on the left of (2) equal \(\operatorname{span}_{\mathbb C}\{1,u\}\).
In particular \(V\subseteq L\subseteq E\).
Use the unnormalized matrix trace in the regular rank \(\operatorname{rk}_G\).
Call a position \(i\) movable on the left if the \(l_i\)-coordinate changes among the solutions of (2) with the entire right list and all labels fixed.
The other left coordinates may change simultaneously.

Choose a basis column \(w=(1,u,w_3,\ldots,w_b)^{\mathsf T}\) of \(R\).
Write \(r_i=c_iw,\ g_i r_i=d_iw\) for complex rows, and let \(B\) have rows \(g_i c_i-d_i\).
Then \(Bw=0\), and equating coefficients in the second leg in (2) gives
\[
                  lB=(-u,1,0,\ldots,0),\qquad l=(l_1,\ldots,l_k).
\]
Deleting the first column gives \(B'\).
Since \(Bw=0\) with first entry of \(w\) equal to one, the full equation is equivalent to \(lB'=e_1^*\), with \(e_1\) now in \(\mathbb C^{b-1}\).

Let \(U p_i\) be the possible \(i\)-th coordinates of rows \(z\) with \(zB'=0\), for a projection \(p_i\in M\).
Indeed the rows equal \(z=zP\) for \(P=I-B'(B')^{[-1]}\), so their \(i\)-th coordinates are all left multiples of the column \(P e_i\).
The relative inverse of this column shows that its right support is the required \(p_i\).
Thus position \(i\) is movable precisely when \(p_i\ne0\), and it can be set to zero precisely when
\[
                             y_i=l_i(1-p_i)=0.
\]
Let \(A_i\) be the adjoint of \(B'\) with row \(i\) deleted before taking the adjoint.
Then
\[
           \operatorname{rk}_G[A_i,e_1]-\operatorname{rk}_G A_i
                      =\operatorname{rk}_G y_i .                         \tag{5}
\]
To see this, for \(x\in U\) ask when \(e_1 x^*\) belongs to \(A_i U^{k-1}\).
Taking adjoints gives exactly the existence of \(l'\) with \(l' B'=x e_1^*\) and \(l'_i=0\).
All solutions to the first equation are \(xl+z\) with \(zB'=0\), so the second is possible exactly when \(x l_i\in U p_i\), equivalently \(x y_i=0\).
The column \((I-A_i A_i^{[-1]})e_1\) therefore has the same right kernel as \(y_i^*\) over \(U\).
Its rank is both the left side of (5), by projection onto the old image complement, and the rank of \(y_i\).

If \(k\) is minimal among solutions of (1) for \(u\), no term can be set to zero.
Otherwise clearing the changed factors would yield a solution of total rank at most \(k-1\).
Consequently at every movable position
\[
             0<\operatorname{rk}_G y_i\le1-\tau(p_i)<1 .
\]
The columns of \(A_i\) have the form \(c\,g_j^{-1}-d\) for the remaining positions \(j\ne i\).
By [the prescribed-list equivalence](Yin_C_A0167_v2.md#statement), (5) gives a nonzero rank-one commutator sum with inputs of complex rank at most one per remaining position.
More precisely, put \(q_i=y_i y_i^{[-1]}\), the left support of \(y_i\).
The [construction from the pencil](Yin_C_A0167_v2.md#constructing-the-rank-one-sum-from-the-pencil) takes \(E_i=I-A_i A_i^{[-1]}\) and gives output factors \(-e_1^*E_i e_1\) and \((1-q_i)t'\) for some bounded affiliated unit \(t'\).
Indeed the right kernel of \(E_i e_1\) is \((1-q_i)U\) by (5) and its proof.
The first factor has support \(q_i\) since \(e_1^*E_i e_1=(E_i e_1)^*E_i e_1\).
Outer multiplication by \(-(e_1^*E_i e_1)^{[-1]}\) and by \((t')^{-1}\) therefore gives a tensor representation of \(q_i\otimes(1-q_i)\) on that shorter list, with factors in \(U\).
The identity \(\Psi_{g^{-1}}(v\otimes w)=-\Psi_g(vg^{-1}\otimes g^{-1}w)\) restores the original labels without changing the rank bounds.

If local uniqueness fails on \(V\), applying a nonzero local map to the first leg of (2) gives a homogeneous boundary with coefficients \(z_i=\phi(l_i)\), since \(\phi(1)=\phi(u)=0\).
Some \(z_i\ne0\), so that position is movable.
In fact the labels with \(z_i\ne0\), after removing duplicates and identifying inverse pairs, cannot freely generate their subgroup.
Orient these labels consistently by the inverse identity above, using one of the marked representatives of each pair.
Within each oriented label the resulting right factors are complex-linearly independent.
Otherwise the corresponding part of (2) could be compressed to fewer terms and assigned to that representative, contradicting minimality.
Thus at least one oriented homogeneous tensor is nonzero.
After clearing the factors it gives a nonzero finite-rank tuple with zero boundary on these labels.
If the labels freely generated a subgroup, right multiplication would decompose on its left cosets into copies of the right regular representation of that free group.
Between any two cosets, the corresponding blocks of the tuple would form a finite-rank homogeneous solution for the free basis.
[Homogeneous injectivity](Yin_C_A0131_v4.md#a-free-marking-or-a-finite-group) would make every block zero, a contradiction.
Since the identity label is absent by minimality and every other label has infinite order, at least two labels distinct up to inversion must occur.
Each gives a single-position deletion admitting a rank-one sum.

### Endpoint dimensions and a second minimization

If no single-position deletion admits a rank-one sum, the preceding calculation at a minimum total rank gives \(p_i=0\) for all \(i\).
Hence \(B'\) has full row rank \(k\), so \(b\ge k+1\).
Apply the same argument to the adjoint reversal \(v\otimes w\mapsto w^*\otimes v^*\) of (2), which gives the equation for \(u^*\) with labels \(g_i^{-1}\) after cancellation of the two minus signs.
This reversal preserves minimality for the inverted marking and preserves the deletion exclusion by reorientation.
It gives \(\dim L\ge k+1\).
The [endpoint inequality](Yin_C_A0189_v1.md#endpoint-spaces) gives \(\dim L+\dim R\le2k+2\), so both dimensions equal \(k+1\).
In particular \(B'\) is square and invertible over \(U\), recovering \(l=e_1^*(B')^{-1}\) over \(D_G\) by [Gram elimination](Yin_C_A0132_v1.md#argument).
The same reasoning applies to the other side.
The preceding local-map argument already gives the original local uniqueness and \(u\in D_G\).

One may instead minimize \(\dim V\) or \(\dim L\) among solutions, without minimizing \(k\).
For either minimum, failure of local uniqueness still produces a rank-one sum on some proper sublist of the actual list.
Here is the separate argument, since arbitrary variation of one side with the other fixed could enlarge the minimized space.

Choose a basis row \(v=(1,u,v_3,\ldots,v_a)\) of \(L\) and write \(l_i=v f_i,\ l_i g_i=v h_i\) for complex columns.
Put \(K=[f_i g_i-h_i]_i\) and delete its first two rows to obtain \(K_0\), writing bars for that coordinate quotient.
Equating first-leg coefficients and using the endpoint identities gives
\[
          Kr=(u,-1,0,\ldots,0)^{\mathsf T},\qquad vK=0
\]
for the column \(r\) of right factors.
The column image of \(K\) projects onto that of \(K_0\).
Its part in the first two coordinates is exactly \((u,-1,0,\ldots,0)^{\mathsf T}U\), by the two displayed identities.
Thus \(\operatorname{rk}_G K_0=\operatorname{rk}_G K-1\le k-1\).

Write \(P_0=I-K_0K_0^{[-1]}\).
A local map nonzero on \(V\) restricts on \(L\) to a row \((0,0,z)\) with \(zK_0=0\), and \(z\bar f_i\ne0\) for some \(i\).
For that position the rank of \(P_0\bar f_i\) is positive.
If it were one, a left inverse of this column would give a row \(z'=z'P_0\) with \(z'\bar f_i=-l_i\).
The linear map taking the basis row \(v\) to \(v+(0,0,z')\) would fix \(1,u\), send \(l_i\) to zero and respect every edge \(l_j\mapsto l_jg_j\) since \(z'K_0=0\).
Applying it to (2) and then taking minimal decompositions would strictly reduce both \(\dim V\) and \(\dim L\).
Indeed the new first factors and endpoints lie in the images of their old spaces, both of which contain the nonzero vector \(l_i\) in the kernel.
This contradicts either minimality assumption.

It follows that \(\operatorname{rk}_G[K_0,\bar f_i]-\operatorname{rk}_G K_0\) is strictly between zero and one.
If \(\operatorname{rk}_G K_0\) is integral, project the enlarged matrix to the constant quotient by \(\mathbb C\bar f_i\).
This lowers rank by one and turns edge \(i\) into a constant column.
Quotient again by its span if it is nonzero, lowering rank by one more.
The remaining noninteger rank is realized on the other \(k-1\) labels.
If \(\operatorname{rk}_G K_0\) is nonintegral, take the first nonintegral column increment in any ordering of \(K_0\).
Discard preceding zero increments, whose columns are already in the preceding affiliated image.
Keeping the preceding unit increments and this fractional increment uses at most \(\lfloor\operatorname{rk}_G K_0\rfloor+1\le k-1\) columns.
In either case [the prescribed-list equivalence](Yin_C_A0167_v2.md#statement) gives the asserted rank-one sum.

### Scope of the obstruction

Now use the minimum \(m\) from the statement, keeping the marking fixed.
Every \(u\) admitting (1) at total rank at most \(m\) belongs to \(D_G\).
Indeed pass to a minimum-rank solution, which for nonscalar \(u\) cannot fail local uniqueness because a proper sublist would have length below \(m\).
For scalars the minimum is zero and \(V=\mathbb C1\).
The assertion concerns every minimum solution, including for \(u\in D_G\), and does not impose uniqueness on arbitrary solutions.

For larger ranks the first unresolved step is exclusion of a proper nonzero left ideal of allowed changes \(U p_i\) with \(l_i(1-p_i)\ne0\).
Such a step cannot be justified by minimality alone in the calculation above.
Excluding all rank-one sums for a torsion-free group is equivalent to the [complex strong Atiyah conjecture](Yin_C_A0157_v1.md#separating-the-ranges-and-excluding-rank-one).
The shorter-list obstruction does not establish that equivalence for automatic local uniqueness, nor does it produce an example in \(D_G\) for which all minimum solutions fail.
The extra existential equations (4) do not settle whether [equation (1) alone](Yin_C_A0131_v1.md#which-rationality-is-detected) detects \(D_G\).

### Two endpoint bounds

Suppose \(u\notin D_G\) admits (1).
Then \(m<\infty\), and every corresponding solution fails the local test.
This also holds for \(u^*\) with the inverted marking, since \(D_G\) is closed under adjoints by its definition.
The minimum \(m\) is unchanged by inverting the marking, using the identity for \(\Psi_{g^{-1}}\) above and clearing the factors.
In particular, on at most \(m-1\) columns with labels from the marking or their inverses every matrix of the form in C167 has integral rank, as does each augmentation by a constant column.

Consider a solution minimizing \(a=\dim L\).
I claim that
\[
                        \operatorname{rk}_G K_0>m-1 .                     \tag{6}
\]
Otherwise its image is generated over \(U\) by at most \(m-1\) of its columns.
Indeed append columns successively, discarding zero increments.
A first fractional increment after \(h\) unit increments would have \(h\le m-2\), contradicting the preceding integrality on \(h+1\) columns.
The retained columns and the constant \(\bar f_i\) in the second minimization would now violate the same integrality by their fractional increment.
This proves (6).
As \(K_0\) has \(a-2\) rows, every solution must have \(a\ge m+2\).
Reversing the tensor gives \(b=\dim R\ge m+2\) for every solution as well.

Suppose henceforth \(k=m+1\).
The endpoint inequality forces \(a=b=m+2=k+1\).
This solution therefore minimizes each endpoint dimension and the total rank.
Use \(B_0\) for \(B\) with its first two columns deleted, so that \(B_0^*\) serves as \(K_0\) for the reversed tensor in the adjoint basis.
Equation (6) on both sides and the nonzero local maps annihilating the corresponding matrices put each of \(\operatorname{rk}_G K_0,\operatorname{rk}_G B_0^*\) strictly between \(m-1\) and \(m\).
In fact they are equal.
Write \(F=[f_i]_i,\ J=[h_i]_i\), with bars denoting deletion of the first two rows, and write \(C,D\) for the matrices with rows \(c_i,d_i\).
The constant maps \((-\bar J,\bar F)\) and \(\binom C D\) have full row and column ranks respectively by the endpoint bases.
Their product is zero by (2) in the quotient of \(L\) by \(\operatorname{span}_{\mathbb C}\{1,u\}\).
Their respective ranks \(m,m+2\) sum to \(2k\), so the latter image is the former kernel, also over \(U\).
Intersect this image with the graph of \(\operatorname{diag}(g_i)\).
In the graph coordinates the resulting dimension is \(k-\operatorname{rk}_G K_0\).
In the coordinates supplied by \(\binom C D\) it is \(b-\operatorname{rk}_G B\), since the equation is \(\operatorname{diag}(g_i)Cw'=Dw'\).
The first column of \(B\) is in the image of \(B'\) by \(Bw=0\), and its second column contributes one beyond \(B_0\) by \(l B'=e_1^*\).
This gives the equality and we write
\[
             \operatorname{rk}_G K_0=\operatorname{rk}_G B_0^*=m-\gamma,
                      \qquad 0<\gamma<1 .                                \tag{7}
\]

### Every position at the first possible rank

Each pair \(\bar f_i,\bar h_i\) is independent over \(\mathbb C\).
If both vanish, the two independent endpoints \(l_i,l_i g_i\) span \(1,u\).
Independence follows since a nonzero affine polynomial in \(g_i\) is an affiliated unit by infinite order, using the bilateral shift on its cyclic cosets.
Writing \(1=l_i P(g_i)\) for such a polynomial would then put \(l_i,u\) in \(D_G\).
If the pair spans just one line, the column \(\bar f_i g_i-\bar h_i\) is a constant direction times an affiliated unit.
Quotient the rows by this direction and delete that column.
The remaining rank is \(m-1-\gamma\) on \(m\) labels, impossible because the first fractional increment would occur with at most \(m-1\) retained columns as in (6).
This proves independence, and the same holds on the other side.

Deleting any one position \(i\) leaves the right endpoints spanning \(R\).
Otherwise a nonzero functional \(\lambda\) on \(R\) annihilating all other endpoints gives
\[
                l_i(\lambda(r_i)g_i-\lambda(g_i r_i))
                          =u\lambda(1)-\lambda(u)
\]
by contraction of (2).
The two scalar coefficients in parentheses cannot both vanish.
This contradicts independence modulo \(1,u\) on the left.
In particular the constant coefficient columns of \(A_i\) span its whole target of dimension \(m+1\).

Now \(A_i\) has rank \(m\).
Its rank is at least \(m-\gamma\), since \(B'^*\) has rank \(m+1-\gamma\).
If it has fractional rank, apply the [complementary column calculation of C1920 (5)](Yin_C_A1920_v1.md#length-and-the-complementary-list) to this \(m\)-column list.
The complementary matrix has the same \(m\) labels inverted, \(2m-(m+1)=m-1\) rows and rank \(\operatorname{rk}_G A_i-1\).
Here one needs only the block identity of C1920 and the full constant row rank just proved.
The complementary rank is fractional and below \(m-1\), again impossible by retaining columns as in (6).

Consequently \(\ker B'^*\) has dimension \(\gamma\) and its coordinate projection to every position is injective, since deletion leaves a full column matrix.
Taking adjoints of the rows \(zB'=0\) gives \(\tau(p_i)=\gamma\) at every position.
All are movable.
Write \(H_i\) for \(B_0^*\) with column \(i\) deleted.
The extra column \(e_1\) at \(A_i\) allows quotient by its span, leaving \(H_i\).
Thus (5) gives
\[
       0<\tau(q_i)=1+\operatorname{rk}_G H_i-m\le 1-\gamma .             \tag{8}
\]
This is the asserted strict rank interval for each of the square matrices \(H_i\).
Applying the argument to the reversed tensor gives the interval also for the matrices obtained by deleting a column of \(K_0\).

### What rational projections on the shorter lists would imply

At this same threshold the following three conclusions hold.
For clarity write \(A=B'^*\), \(e=e_1\) in its target, and \(\pi_{\ker H_i}\) for the kernel projection on affiliated columns, acting on the right module of columns by left multiplication.

1. \(q_i\in D_G\) exactly when \(\pi_{\ker H_i}\) has entries in \(D_G\).
2. If \(q_i\in D_G\), then \((1-q_i)u\in D_G\) and \(\operatorname{rk}_G H_i<\operatorname{rk}_G B_0^*\).
3. If all \(q_i\in D_G\), then \(\bigwedge_i q_i\ne0\).

All three apply also to the reversed tensor and its own projections.
We use closure of \(D_G\) under adjoints and [matrix inversion on affiliated units](Yin_C_A0132_v1.md#argument).
In particular, for a matrix \(Z\) over \(D_G\) with right support \(P\) over \(D_G\), the relative inverse is
\((Z^*Z+I-P)^{-1}Z^*\) over \(D_G\).
The inverse exists by the support decomposition, and the formula gives both the inverse on the supports and zero on the complement of the image.
In particular \(A_i^{[-1]}\) and \(E_i=I-A_i A_i^{[-1]}\) have entries in \(D_G\).

The map \(A_i\) takes \(\ker H_i\) isomorphically to \(e(1-q_i)U\) by full column rank and the right kernel formula for \(E_i e\).
If \(q_i\in D_G\), the column \(A_i^{[-1]}e(1-q_i)\) has right support \(1-q_i\) and image \(\ker H_i\).
The relative inverse formula gives the rational image projection.
Conversely \(A_i\pi_{\ker H_i}\) has right support \(\pi_{\ker H_i}\) and image projection \(e(1-q_i)e^*\).
This proves the first assertion.

If \(q_i\in D_G\), insert a zero at coordinate \(i\) in \(A_i^{[-1]}e(1-q_i)\) to obtain a rational column \(z\) satisfying \(Az=e(1-q_i)\).
Write \(B_1\) for the first column of \(B\).
Then \(z^* B'=(1-q_i)e^*\) and \(B_1=-B'(u,w_3,\ldots,w_b)^{\mathsf T}\), so
\[
                            (1-q_i)u=-z^* B_1\in D_G .
\]
If \(\operatorname{rk}_G H_i=\operatorname{rk}_G B_0^*\), (7) and (8) give
\(\operatorname{rk}_G[A_i,e]=\operatorname{rk}_G A\).
Their images coincide by inclusion, since \(A l^*=e\).
The projection onto that image is the sum of \(I-E_i\) and the image projection of \(E_i e\), both rational since \(E_i e\) has right support \(q_i\).
Applying the relative inverse formula to \(A^*\) now gives \(A^{[-1]}\) over \(D_G\).
Replacing \(z\) above by \(A^{[-1]}e\) recovers \(u\) itself, a contradiction.
This proves the second assertion.

Finally, if all \(q_i\) are rational and their meet is zero, then \(\sum_i(1-q_i)\) is a rational affiliated unit by positivity and the kernel formula for a sum of positive operators.
Its product with \(u\) is rational by the second assertion, again impossible.
This proves the third assertion.
No rationality of the shorter projections is assumed in (8).

## Current assessment

[Selected decision](#decision-reviewed-critical-lists)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T08:21 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Fixed witnesses, three choices of minimum, the rank threshold and the critical lists. |
| argument | [Argument](#argument) | All arguments (2)–(8) and the concluding rationality restrictions. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Identification of simple tensors, clearing the outer factors and the unrestricted equation. |
| dependency | [C131 v4](Yin_C_A0131_v4.md#decision-prescribed-space) | The local test on the prescribed range and injectivity of the boundary on a free marking. |
| dependency | [C132](Yin_C_A0132_v1.md#decision-maximal-fiber) | Matrix inversion by Gram elimination over the division closure. |
| dependency | [C137](Yin_C_A0137_v1.md#decision-two-vanishing-tests) | Affiliated matrix solutions and the local map description. |
| dependency | [C157](Yin_C_A0157_v1.md#decision-rank-one-separation) | The relation with strong Atiyah on a fixed marking. |
| dependency | [C167 v2](Yin_C_A0167_v2.md#decision-prescribed-list-rank-increments) | Prescribed labels, fractional rank increments and the construction of output factors. |
| dependency | [C171](Yin_C_A0171_v1.md#decision-witness-range-tensors) | Comparison with the scalar rank test and the example on a free marking. |
| dependency | [C189](Yin_C_A0189_v1.md#decision-low-witness-ranks) | Endpoint dimensions for a list of rank-one terms. |
| dependency | [C1920](Yin_C_A1920_v1.md#decision-reviewed-completions) | The complementary list block identity (5) with no assumption on minimality across different markings. |

### Decision reviewed-critical-lists

| Field | Value |
| --- | --- |
| date | 2026-12-26T08:27 |
| status | proved |
| reason | I accept the existential criterion on a fixed solution, the three minimizations, and the rank and rationality constraints on both endpoint lists at the first possible rank of a counterexample. These statements leave complete deletion open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Fixed witnesses, three choices of minimum, the rank threshold and the critical lists. |
| argument | [Argument](#argument) | All arguments (2)–(8) and the concluding rationality restrictions. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Identification of simple tensors, clearing the outer factors and the unrestricted equation. |
| dependency | [C131 v4](Yin_C_A0131_v4.md#decision-prescribed-space) | The local test on the prescribed range and injectivity of the boundary on a free marking. |
| dependency | [C132](Yin_C_A0132_v1.md#decision-maximal-fiber) | Matrix inversion by Gram elimination over the division closure. |
| dependency | [C137](Yin_C_A0137_v1.md#decision-two-vanishing-tests) | Affiliated matrix solutions and the local map description. |
| dependency | [C157](Yin_C_A0157_v1.md#decision-rank-one-separation) | The relation with strong Atiyah on a fixed marking. |
| dependency | [C167 v2](Yin_C_A0167_v2.md#decision-prescribed-list-rank-increments) | Prescribed labels, fractional rank increments and the construction of output factors. |
| dependency | [C171](Yin_C_A0171_v1.md#decision-witness-range-tensors) | Comparison with the scalar rank test and the example on a free marking. |
| dependency | [C189](Yin_C_A0189_v1.md#decision-low-witness-ranks) | Endpoint dimensions for a list of rank-one terms. |
| dependency | [C1920](Yin_C_A1920_v1.md#decision-reviewed-completions) | The complementary list block identity (5) with no assumption on minimality across different markings. |
| review | [R1889](../audits/reviews/Yin_R_A1889_v1.md#finding) | Independent review of all arguments through (8), the three rationality conclusions and the nine direct inputs. |
