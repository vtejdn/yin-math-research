---
author: Yin
---

# The greatest extension of a Sylvester matrix rank across a free group

A delegated researcher for Yin developed this argument on 15 December 2026 UTC for [A0007](../tasks/Yin_T_A0007_v4.md#contract) and [S22](../strategies/Yin_S_A0022.md#next-discriminating-steps-and-decision-conditions).
The starting question was whether invariant modular ranks on a kernel group can be retained after adjoining free normalizers.
The edge and vertex calculation of [C481](Yin_C_A0481_v1.md#two-monotonicities) led first to a test for comparisons of matrices from the kernel.
Allowing auxiliary columns in the coefficient matrices gives an exact formula for the greatest extension.
The comparison of two coefficient rings uses the objective of [C408](Yin_C_A0408_v1.md#comparing-with-a-larger-ring) and [C417](Yin_C_A0417_v1.md#comparing-two-projection-lattices) on finite presentations.

## Statement

Let \(R\) be a nonzero associative ring with identity, \(F\) a free group, and \(\alpha:F\to\operatorname{Aut}(R)\) an action.
Write
\[
           S=R\rtimes_\alpha F,\qquad
           u_g a=\alpha_g(a)u_g,\qquad u_g u_h=u_{gh}
\]
for the skew group ring, with elements finite sums \(\sum_g a_g u_g\).
A Sylvester matrix rank on \(R\) is a nonnegative function \(r\) on finite rectangular matrices, zero at zero, one at the scalar identity, additive on block direct sums, at most the smaller of the two ranks on products, and at least the sum of the diagonal ranks on block upper triangular matrices.
Both diagonal blocks may be rectangular.
We assume \(r(\alpha_g A)=r(A)\) for every \(g\) and every matrix \(A\), as is necessary for extension by the unit \(u_g\).

There is a Sylvester matrix rank \(r^F\) on \(S\) restricting to \(r\) which is **pointwise greatest** among all such extensions.
It has the following properties.

* For \(A=\sum_g A_g u_g\) of nonempty support \(D\),
  \[
               r^F(A)\ \ge\ \frac{r([A_g]_{g\in D})}{|D|},               \tag{1}
  \]
  with the coefficient matrices concatenated horizontally.
  In particular faithfulness on nonzero elements passes to the extension.
* The construction commutes with pullback along equivariant unital homomorphisms of coefficient rings.
  For fixed \(R,F,\alpha\) it depends affinely and continuously on the invariant rank, for pointwise convergence on all matrices.
  There are no cardinality or discreteness assumptions.
* For a discrete group \(\Gamma\) with an action of \(F\), take \(R=\mathbb Z\Gamma\) and let \(r\) be the regular rank.
  Then \(r^F\) is the regular rank on \(\mathbb Z[\Gamma\rtimes F]\).
  The same holds for the normalized rank of the summand \(p=(1-j)/2\) when \(j\) is a central involution of \(\Gamma\) fixed by \(F\).
* At a prime \(\ell\), suppose invariant Sylvester ranks \(r_a\) over \((\mathbb Z/\ell^a\mathbb Z)\Gamma\) satisfy
  \[
              b\, r_b(\ell^{b-a}X)=a\,r_a(X\bmod \ell^a)
                              \qquad(1\le a\le b) .                     \tag{2}
  \]
  The greatest extensions satisfy the same identities.
  In particular, if on reductions of integral matrices the original ranks tend to the regular rank, their greatest extensions tend to the regular rank on the semidirect product.
  The same convergence holds for the indicated summand.
  In either case every extended rank is bounded above by that limiting rank on integral lifts.

The central summand is included for applications at the prime two to [C467](Yin_C_A0467_v1.md#the-group).
The extension and convergence assertions alone do not control the sum of the logarithmic deficits in [C663, (2)](Yin_C_A0663_v1.md#statement).

## The coefficient calculation

### Finite observations

Fix a column width \(n\), and use a formal column \(X_z\) of width \(n\) for each \(z\in F\).
An observation \(W=(A,B)\) consists of a finite row block
\(A=(A_z)_{z\in F}\) with finite support and a matrix \(B\) of the same height with any finite number of columns.
All entries are over \(R\).
It denotes \(\sum_z A_z X_z\) modulo the image of \(B\), on right modules of columns.
Use
\[
                        h(W)=r([A\ B])-r(B).
\]
In computing ranks always drop unused site blocks of columns, or pad by zero columns to a common finite list.
A missing auxiliary block denotes zero.
Set \(W\le V=(C,D)\) if there are matrices \(L,K,J\) with
\[
                         A=LC+BK,\qquad LD=BJ.                       \tag{3}
\]
Thus the specified input map into the cokernel of \(B\) factors through that into the cokernel of \(D\).
Conversely such a map on cokernels lifts on the free presenting module by lifting the finitely many basis vectors.
All the equalities in (3) are equalities of matrices over the given ring.
No test on the dimensions of sets of solutions over \(R\) is used.

The relation is reflexive and transitive.
We identify observations comparable both ways.
The value \(h\) is nonnegative, and if (3) holds it is at most \(h(V)\).
Indeed replacing \(A\) by \(LC\) leaves \(h(W)\) unchanged by column operations.
Use the block upper triangular matrix
\[
                   \begin{pmatrix}D&C&0\\0&LC&B\end{pmatrix}.
\]
It has rank at least \(r(D)+r([LC\ B])\).
Subtract \(L\) times the first block row from the second, then eliminate \(-LD=-BJ\) by the last columns.
This gives rank \(r([C\ D])+r(B)\).
Invertible changes preserve rank by the product bound in both directions.

The join \(W\vee V\) has input block \(\binom AC\) and auxiliary block \(\operatorname{diag}(B,D)\).
The meet \(W\wedge V\) has blocks
\[
              \binom A0,\qquad
              \begin{pmatrix} B&0&A\\0&D&-C\end{pmatrix}.              \tag{4}
\]
The rightmost block in (4) uses one common finite list of input columns.
To check the join, take the projections onto the two groups of rows, and stack any two witnesses from (3) for a common upper bound.
For the meet, its input block is equivalent modulo the auxiliary columns to \(\binom0C\), so the two inclusions in the respective groups of rows give the lower-bound property.
For a common lower bound \((E,G)\), write
\[
         E=L_1A+GK_1=L_2C+GK_2,\qquad
         L_1B=GJ_1,\qquad L_2D=GJ_2.
\]
Then \([L_1\ L_2]\) sends the auxiliary block of (4) to
\(G[J_1\ J_2\ K_2-K_1]\), and sends the input to \(E-GK_1\).
This gives the required comparison.
In particular the meet is defined on the ordered classes, regardless of the choice of common support.

We have exact modularity
\[
               h(W\vee V)+h(W\wedge V)=h(W)+h(V).                     \tag{5}
\]
Indeed the auxiliary block of (4) has rank
\(h(W\vee V)+r(B)+r(D)\) by sign changes and permutations.
Adjoining the input of (4) splits the last columns into separate copies of \(A,C\) by subtraction and sign changes.
The resulting rank is \(r([A\ B])+r([C\ D])\).
This proves (5) with no assumption that the rank is induced by a representation in a regular ring.

Write \(I_E\) for observation of all input coordinates at a finite set \(E\subset F\).
Then \(h(I_E)=n|E|\), and an observation supported on \(E\) is at most \(I_E\).
Joins on disjoint site sets add the values by direct sums.
Also \(I_E\wedge I_L=I_{E\cap L}\).
For this last identity, a lower bound for both has all its input columns outside the intersection in the image of its auxiliary block by (3), which is precisely what is needed to discard them.
For arbitrary observations the increment \(h(W\vee V)-h(W)\) decreases as \(W\) increases, by (5) and monotonicity.

### A function on the tree

Use a free basis \(S_0\) of \(F\).
Write \(Wg\) for the observation with blocks
\[
                (\alpha_{g^{-1}} A_{z g^{-1}})_{z\in F},
                          \qquad \alpha_{g^{-1}} B .
\]
This is a right action preserving the order, joins, meets and \(h\).
It sends a support \(E\) to \(Eg\).
Define
\[
         \Phi(W)=h(W)-\sum_{s\in S_0}h(W\wedge Ws).                    \tag{6}
\]
Only the finitely many \(s\) with \(E\cap Es\ne\varnothing\) can contribute.
For a finite set of basis letters containing those, of size \(d\), (5) gives the equivalent expression
\[
              \Phi(W)=\sum_s h(W\vee Ws)-(2d-1)h(W).
\]

We show that \(\Phi(W)\ge0\), retaining a quantitative lower bound.
This step uses the random order of independent inputs and the edge maximum in the proof of [Csóka, Harangi and Virág, Theorem 3.1](../literature/pdf/CHV18--arxiv-v3.pdf#page=10), here with finite matrix rank increments.
Order the sites of a finite support \(E\) uniformly at random.
For \(z\in E\) put \(P=I_{\{x\in E:x<z\}}\) and let \(f_z(W)\) be the mean of
\[
        h(W\vee P)-h(P)-h(W\vee P\vee I_{\{z\}})+h(P\vee I_{\{z\}}).
\]
It is nonnegative, since it is the loss in the increment of \(I_{\{z\}}\) after adding \(W\) to the conditioning.
For the same reason \(f_z\) increases with \(W\).
One can enlarge \(E\) without change since inputs outside the support are on disjoint sites and the restricted order is uniform.
Take \(f_z=0\) off the support.
Telescoping and translation give
\[
           \sum_z f_z(W)=h(W),\qquad f_z(Ws)=f_{zs^{-1}}(W).
\]

In the union expression for \(\Phi\), take a finite set of basis letters \(J\) containing all those occurring in the reduced words of \(E\), with \(d=|J|\).
Use
\[
             f_z(W\vee Ws)\ge\max\{f_z(W),f_{zs^{-1}}(W)\}.
\]
For \(t>0\) let \(E_t=\{z:f_z(W)\ge t\}\).
The number \(\sum_{s\in J}|E_t\cup E_t s|\) is \(2d|E_t|\) minus the number of edges of the forest induced on \(E_t\) by the right-generator edges.
Subtracting \((2d-1)|E_t|\) therefore gives the number of components, at least one whenever \(E_t\ne\varnothing\).
Integrating the finite step functions gives
\[
                          \Phi(W)\ge\max_z f_z(W).                    \tag{7}
\]
In particular if \(W\ge V\) with \(V\) supported on a nonempty finite \(E\), then \(\Phi(W)\ge h(V)/|E|\).

For \(A=\sum_g A_g u_g\) over \(S\), write \(\widehat A\) for the observation without auxiliary columns having site blocks \(A_{z^{-1}}\).
Use the formula
\[
                        r^F(A)=\inf_{W\ge\widehat A}\Phi(W).          \tag{8}
\]
The width \(n\) of the input is the number of columns of \(A\).
For a matrix with no columns the value is zero, using the zero observation.
The same is true for any zero matrix.
Inequality (7) proves (1).
For matrices over \(R\), taking \(W=\widehat A\) gives the matching upper bound \(r(A)\), since the only input site needed is the identity.
Thus (8) extends \(r\).

## The rank axioms and maximality

### Enlargement by a neighbor

If \(W\ge V\) and \(a\in S_0\cup S_0^{-1}\), then
\[
                         \Phi(W\vee Va)\le\Phi(W).                    \tag{9}
\]
Use the union expression in (6) on a common finite list of \(d\) generators large enough for both observations and containing the letter underlying \(a\).
Put \(\delta=h(W\vee Va)-h(W)\).
For the union at \(s\) the possible increase is at most \(2\delta\), by the decreasing increments and invariance under translation.
One of the two increments can be omitted for the letter underlying \(a\).
If \(a=s\), then \(Va\le Ws\).
If \(a=s^{-1}\), then \(Vas=V\le W\).
The total increase in the union terms is at most \((2d-1)\delta\), proving (9).

Repeated use of (9) enlarges \(W\ge\widehat A\) to include any finite number of translates of \(\widehat A\), still without increasing \(\Phi\).
One uses the path of letters for each translate.
Since \(\widehat{u_g A}=\widehat A\,g^{-1}\), the observation \(\widehat{LA}\) for any matrix \(L\) over \(S\) is at most a finite join of such translates, by taking \(R\)-linear combinations.
Thus \(r^F(LA)\le r^F(A)\).

### Columns and block triangular matrices

For a matrix \(E\) over \(S\), write \(E=\sum_g E_g u_g\) and use the substitution on input columns
\[
            (E^\flat X)_z
                  =\sum_w\alpha_{z^{-1}}(E_{zw^{-1}})X_w.             \tag{10}
\]
Only finitely many sites enter each row.
Composition agrees with multiplication, by expanding
\((E D)_h=\sum_g E_g\alpha_g(D_{g^{-1}h})\).
Denote the observation obtained by this substitution by \(W E^\flat\), keeping its auxiliary block.
It commutes with the right translations of observations by the formula in (10), and \(\widehat A E^\flat=\widehat{AE}\).
It preserves (3) and cannot increase \(h\) by the product bound on the finite input columns, with the auxiliary columns unchanged.
If \(E\) is invertible, its inverse gives both reverse comparisons, so substitution is an order isomorphism preserving \(h\).
It follows from (6) and (8) that \(r^F(AE)=r^F(A)\) for invertible \(E\).

For two input blocks write each site column as \((X_z,X'_z)\) and an observation \(W\) as \(([C\ D],B)\), grouping the site columns according to this decomposition.
Write
\[
                      W_0=(C,B),\qquad W_1=(D,[B\ C]).
\]
Thus \(W_0\) sets the second input block to zero, and \(W_1\) treats the first as additional auxiliary columns.
We have \(h(W)=h(W_0)+h(W_1)\) by subtraction.
For \(W\vee Ws\) its first observation equals \(W_0\vee W_0s\).
The second dominates \(W_1\vee W_1s\), since the former uses a common set of first input variables whereas the latter allows separate auxiliary columns for them.
Explicitly the projections onto the two groups of rows send each common auxiliary column into the respective auxiliary images, as in (3).
Using (6) in its union form gives
\[
                          \Phi(W)\ge\Phi(W_0)+\Phi(W_1).               \tag{11}
\]

If \(W\ge\widehat{\left(\begin{smallmatrix}A&Z\\0&D'\end{smallmatrix}\right)}\), then
\(W_0\ge\widehat A\) and \(W_1\ge\widehat{D'}\).
Indeed the bottom rows of the given factorization through \(W\) kill all the first input columns as well as the auxiliary block.
Thus (11) gives the triangular rank bound.
Block direct sums have equality by taking independent observations in (8) on the two input blocks and using additivity of (6) on such sums.
In particular restriction to a subset of columns cannot increase \(r^F\), by the triangular bound with an empty second group of rows, or directly by (11) and (7).
For any compatible rectangular \(E\) over \(S\), the matrix \(AE\) is obtained from \([A\ 0]\) by right multiplication by
\(\left(\begin{smallmatrix}I&E\\0&I\end{smallmatrix}\right)\) followed by column restriction.
This proves the product bound on the other side.
We have now verified all the rank axioms for (8).

### Folding the input columns

Let \(\rho\) be any Sylvester rank on \(S\) extending \(r\).
Apply the observation calculus (3)–(5) also over \(S\) with this rank, writing \(h_\rho\) for the value.
For an \(R\)-observation \(W=(C,D)\), the value on its original finite list of columns is still \(h(W)\).
Folding means the substitution
\[
                           X_z=u_{z^{-1}}X ,
\]
using a single column \(X\) of width \(n\).
Write \(C^\circ=\sum_z C_z u_{z^{-1}}\), so the folded observation is \((C^\circ,D)\).
In particular \(\widehat A\) folds to \(A\).

For each \(s\) with intersecting supports let \(J_s=W\wedge Ws=(L,B)\), using any representative and, in this paragraph, suppressing the subscript \(s\) on \(L,B\).
We have \(J_s\le W\) and \(J_s s^{-1}\le W\).
Over \(S\) form the observation
\[
            \sum_z L_z\big(X_z-u_{s^{-1}}X_{z s^{-1}}\big)
                                  \pmod{\operatorname{im}B}.          \tag{12}
\]
It is at most \(W\).
Indeed the first part is \(J_s\), and multiplying the observation \(J_s s^{-1}\) on the left by \(u_{s^{-1}}\) gives the second part with auxiliary matrix \(B u_{s^{-1}}\).
This follows from \(u_{s^{-1}}\alpha_s(a)=a u_{s^{-1}}\) on every entry.
The two auxiliary images agree, so the two maps from the presenting cokernel of \(W\) can be subtracted.
Expression (12) vanishes after folding since
\(u_{s^{-1}}u_{(z s^{-1})^{-1}}=u_{z^{-1}}\).

The join of all the observations (12) has \(h_\rho\) equal to
\(\sum_s h(J_s)\).
In fact the edge differences in (12), taken once for each required pair \((s,z)\), are independent input columns in the following precise sense.
The \(S\)-linear map from the finitely many vertex columns to these edge differences has a right inverse.
There is just one directed pair for each edge used, since \(s\) ranges over a free basis.
The edges lie in a forest.
In each component set the column at one vertex to zero and solve successively for the next vertex from the prescribed difference, using the invertibility of \(u_{s^{-1}}\).
This gives a right inverse over \(S\).
Substitution therefore preserves \(h_\rho\) by the product bound in both directions.
With the differences as independent columns, the join is a direct sum over \(s\), with all the matrices \(L,B\) over \(R\), proving the equality.

Any observation at most \(W\) and zero after folding is at most \((C,[D\ C^\circ])\) over \(S\).
Indeed in (3) the corresponding map on the rows of \(W\) sends \(C^\circ\) into the target auxiliary image, by the zero after folding.
This applies to the whole join of (12).
The value of \((C,[D\ C^\circ])\) is \(h(W)-h_\rho(C^\circ,D)\) since \(C^\circ\) is a combination of the columns of \(C\).
It follows that
\[
                h_\rho(C^\circ,D)+\sum_s h(J_s)\le h(W).
\]
For \(W\ge\widehat A\) the folded value is at least \(\rho(A)\).
Taking the infimum in (8) proves \(\rho(A)\le r^F(A)\) for every \(A\).
In particular the answer is independent of the chosen free basis.

## Localizing the infimum and comparing ranks

### Removing a leaf

In (8) one may restrict \(W\) to the finite convex hull \(T\) of the support of \(\widehat A\) in the tree with edges \(z,zs\) for \(s\in S_0\).
For an empty support use the singleton \(\{1\}\).
To prove the assertion, let \(E\) be a finite subtree containing \(T\) and a support for \(W\).
If \(v\) is a leaf of \(E\) outside \(T\), put \(W'=W\wedge I_{E\setminus\{v\}}\).
It still dominates \(\widehat A\), and one can use only the remaining input columns by (3), dropping columns in the auxiliary image.
Write \(\delta=h(W)-h(W')\).
For any \(V\), replacing \(W\) by \(W'\) in the meet \(W\wedge V\) loses at most \(\delta\) in \(h\), by (5) and monotonicity on the joins.

Since \(W\wedge Ws\le I_{E\cap Es}\), removing \(v\) can affect this term in (6) only if \(v\) or \(vs\) belongs to \(E\cap Es\).
Equivalently \(vs^{-1}\) or \(vs\) belongs to \(E\).
Only one such neighbor exists among all basis letters and their inverses.
Hence for just one \(s\) and just one side of the meet can there be a loss, and that loss is at most \(\delta\).
We conclude \(\Phi(W')\le\Phi(W)\).
Repeating the removal proves the assertion.

### A finite comparison of two lattices of observations

Suppose there is a unital equivariant homomorphism \(R\to R'\), where \(R'\) has an invariant Sylvester rank \(r'\) pulling back to \(r\).
Write \(h',\Phi'\) for the values over \(R'\) and \(W'\) for the image of an observation over \(R\).
The image preserves comparisons, joins, meets, translates and \(h\), by (3)–(5) and the given pullback.
No injectivity is needed.
Thus the infimum over \(R'\) is at most that over \(R\).
We prove the reverse inequality using only finite differences of the objective in [C417, (1)](Yin_C_A0417_v1.md#comparing-two-projection-lattices).

Fix an \(R'\)-observation \(Y\) supported in a finite set \(E\).
For \(0\le t\le1\) set
\[
       F_Y(W,t)=h'(W'\wedge Y)-t h(W),\qquad
       g_Y(t)=\sup_W F_Y(W,t).
\]
One may take \(W\le I_E\), since intersecting with \(I_E\) does not decrease the objective.
In particular \(g_Y(0)=h'(Y)\), \(g_Y(1)=0\), and the function is decreasing and Lipschitz with constant \(K=n|E|\).
All suprema in this argument refer to finite observations.

For \(Y_1\le Y_2\) and observations \(U,V\) over \(R\),
\[
 F_{Y_1}(U,t)+F_{Y_2}(V,t)
      \le F_{Y_1}(U\wedge V,t)+F_{Y_2}(U\vee V,t).                     \tag{13}
\]
Indeed the intersections with \(Y_1,Y_2\) have meet \(U'\wedge V'\wedge Y_1\), and their join is at most \((U'\vee V')\wedge Y_2\).
Use (5) on both sides.
Thus if \(U,V\) have errors at most \(\eta_1,\eta_2\) from their respective suprema, their meet has error at most \(\eta_1+\eta_2\) for \(Y_1\).
Also when \(Z'\le Y\) the join \(U\vee Z\) cannot lower \(F_Y(U,t)\), since the gain in the intersection is at least the gain in \(h\), by (13) with \(Y_1=Z'\), \(Y_2=Y\), \(U=Z\) and \(V\) the original trial.
Here \(Z\) attains the supremum for \(Z'\), since \(h'(W'\wedge Z')\le\min(h(W),h(Z))\).

Take \(m\ge2,\ t_j=j/m\) for \(1\le j<m\).
If \(U_j\) is a trial within \(\eta\) of the supremum for \(Y\) at \(t_j\), then
\[
 \begin{split}
   g_Y(t_j)-g_Y(t_{j+1})-\eta
       &\le m^{-1}h(U_j)\\
       &\le g_Y(t_{j-1})-g_Y(t_j)+\eta .
 \end{split}
\]
Here \(t_0=0,t_m=1\).
These are the two comparisons with the same trial one grid step away.
By summation,
\[
   \left|m^{-1}\sum_{j=1}^{m-1}h(U_j)-h'(Y)\right|
                           \le K/m+m\eta .                              \tag{14}
\]

Now assume \(Y\ge(\widehat A)'\), using \(E\) containing a support of \(\widehat A\).
Take the trials \(U_j\) supported on \(E\), adjoining \(\widehat A\) to them without increasing the errors.
For \(Y_s=Y\wedge Ys\), take trials of the same accuracy and intersect them first with \(U_j\) and then with \(U_j s\).
By (13) their errors for \(Y_s\) are at most \(3\eta\), since \(U_js\) is a trial of accuracy \(\eta\) for \(Ys\).
Their values of \(h\) are at most \(h(U_j\wedge U_j s)\).
By (14), averaging these latter terms with factor \(1/m\) gives at least \(h'(Y_s)-K/m-3m\eta\).
Only finitely many \(s\) matter, determined by \(E\).
Using (14) also for \(Y\), taking \(\eta=m^{-2}\) and letting \(m\) tend to infinity gives
\[
                   r^F(A)\le\Phi'(Y).
\]
Indeed \((m-1)r^F(A)/m\le m^{-1}\sum_{j=1}^{m-1}\Phi(U_j)\), and the upper limit on the right is at most \(\Phi'(Y)\).
This proves the pullback assertion.

We record the exact scope of this argument for later use.
It only requires a map on observations preserving order, joins, meets and translations, multiplying all values by a fixed positive scalar, with the image of \(I_E\) dominating \(Y\).
In this setting divide the target values by that scalar throughout the comparison, and replace \((\widehat A)'\) by the image of the specified lower bound.
No ring map is used in (13) or (14).

### Affine dependence and continuity

For two invariant ranks on \(R\), take on \(R\times R\) their weighted sum after the two projections, using nonnegative weights of sum one.
In this product the formula for \(h\) is the corresponding weighted sum, and so is \(\Phi\).
Trials in the two factors for the same matrix can be chosen independently, padding them by zero rows and auxiliary columns to match the sizes.
They give a trial over the product, since witnesses in (3) also combine componentwise.
Conversely each trial projects to trials in both factors.
Taking the infima and using the pullback assertion for the diagonal map proves affinity.

For continuity, let a net \(r_i\) converge pointwise to \(r\) on \(R\).
For fixed \(A\) the upper limit of \(r_i^F(A)\) is at most \(r^F(A)\) by any fixed trial in (8).
Suppose a subnet stays at least \(\varepsilon>0\) below \(r^F(A)\).
Use the leaf removal to take trials \(W_i=(C_i,B_i)\) supported in the same finite tree \(T\), with
\[
                         \Phi_i(W_i)\le r^F(A)-\varepsilon/2 .
\]
The numbers of rows and auxiliary columns may be unbounded.
For this reason use the following comparison directly on bounded support, without treating those trials as matrices of a common size.

Take an ultrafilter containing the tails of this subnet, using the [compactness argument of C650](Yin_C_A0650_v1.md#choice-and-compactness).
Allow as target observations all families of finite observations indexed by this subnet, with a common finite bound on the set of sites used by each family.
Use pointwise order, joins, meets and translations, and give such a family the ultralimit of its values \(h_i\).
These values lie in \([0,n|E|]\) on a common support \(E\), and (5) and all the needed order properties pass to the limit.
The sum in (6) has only finitely many possible nonzero terms for each family.
Constant families give the observation map from \(R\) preserving \(h\) by pointwise convergence of the original ranks.
The target family \(Y=(W_i)_i\) lies below the image of \(I_T\) and above the image of \(\widehat A\).
Applying (13)–(14) to these families gives
\[
                    r^F(A)\le\lim_{\mathcal U}\Phi_i(W_i)
                                \le r^F(A)-\varepsilon/2 ,
\]
a contradiction.
This proves continuity without a uniform bound on the sizes of presentations.

## A formula for pencils

For distinct free basis letters \(s_1,\ldots,s_d\), put \(s_0=1\) and
\[
                    A=\sum_{i=0}^d A_i u_{s_i}.
\]
Write \(h(U\mid V)=h(U\vee V)-h(V)\).
Then
\[
             r^F(A)=\inf_P\left\{h(P)+
               h\left(\widehat A\,\middle|\,\bigvee_{i=0}^d P s_i^{-1}
                   \right)\right\},                                 \tag{15}
\]
where \(P\) ranges over observations on the single site \(1\), including arbitrary auxiliary columns.
One may use the tree with vertices \(1,s_1^{-1},\ldots,s_d^{-1}\) in (8) by leaf removal, also when some coefficients vanish.

Indeed for any trial \(W\) supported there put \(P=W\wedge I_{\{1\}}\) and \(K_i=(W\wedge W s_i)s_i^{-1}\) for \(1\le i\le d\).
The meet before translation is supported at \(1\), so \(K_i\le P s_i^{-1}\), and also \(K_i\le W\).
These \(K_i\) and \(P\) are on disjoint sites.
The observation \(W\) dominates their join with \(\widehat A\).
Subtracting \(\sum_i h(K_i)\) from \(h(W)\) and then enlarging the conditioning from the \(K_i\)'s to the \(P s_i^{-1}\)'s gives the lower bound in (15).
Conversely take \(W=\widehat A\vee\bigvee_{i=0}^d P s_i^{-1}\).
Each \(W\wedge W s_i\), \(1\le i\le d\), dominates \(P\).
Subtracting their values gives the upper bound.

### The regular rank

Take \(R=\mathbb Z\Gamma\), \(G=\Gamma\rtimes F\), and use \(p=1\) or the stated central summand.
The regular rank is the trace of the range projection, normalized on \(p\) and summed on matrix diagonals.
Use the coefficient ring \(R'=p\mathcal N(\Gamma)\) with identity \(p\) and its regular rank.
This is a Sylvester rank by the [projection and affiliated image calculus of C408](Yin_C_A0408_v1.md#rank-functions-from-the-center).
The unital map \(R\to R'\) is projection to the summand in the regular representation, and is equivariant.
By the pullback assertion we can compute (8) over \(R'\) for the image of \(A\).
Write \(r'\) for the rank in \(R'\).

For a pencil as in (15) with \(n\) columns, take any projection \(Q\in M_n(R')\) and let \(P\) be the observation \(I-Q\) on the single site, with no auxiliary columns.
In (15) its trial value is
\[
                    n-r'(Q)+
                    r'\left([A_i\alpha_{s_i}(Q)]_{i=0}^d\right).      \tag{16}
\]
Indeed subtract the part of \(\widehat A\) on the ranges of the translates of \(I-Q\) using the conditioning rows.
The remaining input support is orthogonal to the support of those rows, so the two ranks add.
Here the bracket is a horizontal concatenation, and the coefficients denote their images in \(R'\).

The infimum of (16) is the regular rank of \(A\) in the summand over \(G\).
For \(p=1\) this is precisely [C408, (8)](Yin_C_A0408_v1.md#the-smallest-maximizing-projection), whose proof of that formula takes arbitrary bounded coefficients without the discreteness hypothesis of other results there.
For a central summand use the argument of [C481, (7)](Yin_C_A0481_v1.md#the-kernel-term-and-the-pencil-test), which applies to any finite number of letters.
For clarity, the unrestricted projection splits into its two central parts, each preserved as a corner by all the automorphisms.
Each part of the trial in (16), with the original trace weights, bounds the corresponding rank from above since \(AQ\) factors through the displayed coefficient row.
The unrestricted optimum attains the sum of those two ranks.
It must attain each separate bound, after which one divides by the trace weight of the chosen summand.
If the free basis is infinite the same computation is on the subgroup generated by \(\Gamma\) and the displayed letters, which preserves the traces and ranks by [subgroup inclusion](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).

Thus the greatest extension is at most the regular rank on pencils.
The latter is an extension and supplies the reverse bound.
For arbitrary matrices use the [suffix equations of C408](Yin_C_A0408_v1.md#all-matrices-and-the-two-closures).
Introduce a separate column variable \(z_w\) for each required nonempty suffix of a reduced word, with \(z_1\) the original input.
For a positive initial letter impose \(z_{s_i w}-u_{s_i} z_w=0\) and for a negative one impose \(u_{s_i}z_{s_i^{-1}w}-z_w=0\).
Use the \(z_w\)'s in the given output rows.
This gives a pencil with an auxiliary square triangular block when arranged by length.
Its diagonal consists of identity or free-letter units, so the block is invertible.
Elimination by invertible operations gives the original matrix plus that many identity coordinates for both ranks.
This proves the regular rank assertion in all shapes.

### Further consequences

For a single generator \(s\) the formula is the natural extension of [Jaikin-Zapirain and López-Álvarez, arXiv v4, §3.1, p. 12](../literature/pdf/JZLA20--arxiv-v4.pdf#page=12).
Here is the comparison with their truncated right multiplication matrices.
Set \(V_i=\bigvee_{j=0}^{i-1}\widehat A s^{-j}\).
The increments \(h(V_{i+1})-h(V_i)\) decrease by translation and conditioning, and equal \(\Phi(V_i)\).
Their limit is \(\lim_i h(V_i)/i\), an upper bound on (8).
For any \(W\ge\widehat A\), using instead its first \(i\) translates gives
\(h(V_i)\le h(W)+(i-1)\Phi(W)\).
Thus the limit equals (8).
For \(A=\sum_{k=0}^d A_k u_s^k\), the observation \(V_i\) stacks the coefficient rows of \(u_s^j A\) for \(0\le j<i\), with blocks \(\alpha_{s^j}(A_k)\) at powers \(j+k\).
Deleting the column blocks of powers at least \(i\) changes the rank by at most \(dn\) and gives precisely the matrix of right multiplication in the truncated skew polynomial modules in the cited definition.
The error vanishes after division by \(i\).
Any Laurent matrix reduces to the polynomial case by multiplication by a unit power.

If the rank on \(R\) is invariant under an involution commuting with the action, the greatest extension is invariant under the induced matrix adjoint, using \(u_g^*=u_{g^{-1}}\).
Indeed the adjoint gives another extension by reversing product order and permuting the two diagonal blocks in the triangular inequality.
Maximality and applying the adjoint twice give equality.

For every invariant faithful rank the conclusion of (1) gives stable finiteness of \(S\).
If \(UV=I_n\) over \(S\), both have rank \(n\).
For compatible \(A,B\) with inner dimension \(n\), any Sylvester rank satisfies
\[
                 r(AB)\ge r(A)+r(B)-n
\]
by eliminating the identity in
\(\left(\begin{smallmatrix}A&0\\ I_n&B\end{smallmatrix}\right)\)
and using the triangular bound.
Apply this to \(A=I_n-VU,\ B=V\).
The product vanishes, forcing \(I_n-VU\) to have rank zero and hence to vanish entrywise by (1).

The theorem also applies to a crossed product presented with an invertible twisting cocycle and free quotient.
Choose one homogeneous unit above each basis letter and extend to all of \(F\) by the free group property.
The resulting homogeneous units multiply exactly.
Changing the units at group elements changes their conjugation actions on \(R\) only by inner automorphisms, which preserve the rank.
This reduces that presentation to the skew group ring used here.

## Compatibility between precisions

We prove (2) for the greatest extensions.
The same proof works with any ring \(R\) carrying an action, using \(R_a=R/\ell^a R\) and assuming (2) there.
For \(b\ge a\) put \(e=\ell^{b-a}\).
There is a map on coefficient observations sending \((A,B)\) over \(R_a\) to
\[
                        (e\widetilde A,e\widetilde B)                  \tag{17}
\]
over \(R_b\), with arbitrary lifts.
It preserves the order by lifting (3) and multiplying by \(e\), which kills the errors of the lifted identities.
It also preserves joins and meets by the formulas including (4), preserves translations, and multiplies \(h\) by \(a/b\) by (2).
It sends \(\widehat{X\bmod\ell^a}\) to \(\widehat{eX}\) for a matrix \(X\) over \(R_b\rtimes F\).
In particular (8) gives one inequality
\[
                        r_b^F(eX)\le (a/b)r_a^F(X\bmod\ell^a).
\]

For the reverse inequality we must allow trials above \(\widehat{eX}\) that are not in the image of (17).
Let \(D_E\) denote observation of all \(eX_z\) for \(z\in E\), now writing \(X_z\) for the formal input columns as before.
For any observation \(W\) over \(R_b\) supported on a finite \(E\) put
\[
             W_*=W\wedge D_E,\qquad
             h_c(W)=h_b(W\vee D_E)-h_b(D_E).
\]
These definitions do not depend on enlarging \(E\).
For the first one, if \(E\subset L\), then \(I_E\wedge D_L=D_E\).
Indeed any observation below \(I_E\) may drop all other input columns, and the comparison below \(D_L\) then restricts to \(D_E\) by deleting those same columns.
For the second definition use disjointness of the extra sites.
By (5), \(h_b(W)=h_b(W_*)+h_c(W)\).

The conditional function \(h_c\) is monotone and has decreasing increments.
On each common support it is obtained by adjoining the same \(D_E\) and subtracting a constant.
It is additive over disjoint supports, invariant under translation and zero at zero.
Consequently the proof of (7) applies verbatim to its version of the union expression
\[
           \Phi_c(W)=\sum_{s\in J}h_c(W\vee Ws)-(2|J|-1)h_c(W)
\]
for a sufficiently large finite set \(J\) of basis letters, giving \(\Phi_c(W)\ge0\).
In this proof the terminal conditioned increment vanishes because \(I_E\) dominates \(W\).
Also \((W\vee Ws)_*\ge W_*\vee W_* s\).
Splitting \(h_b\) in the union expression and using this inclusion proves
\[
                        \Phi_b(W)\ge\Phi_b(W_*)+\Phi_c(W)
                                       \ge\Phi_b(W_*).                 \tag{18}
\]

If \(W\ge\widehat{eX}\), choose \(E\) also containing the input sites for \(\widehat X\).
Then \(W_*\) still dominates \(\widehat{eX}\) and is below \(D_E\), the image of \(I_E\) under (17).
Apply the comparison (13)–(14) to (17), multiplying the target values by \(b/a\).
It gives \(r_a^F(X\bmod\ell^a)\le (b/a)\Phi_b(W_*)\).
By (18) and taking the infimum over \(W\), equality in (2) follows at the level of greatest extensions.

For each integral lift \(A\) put \(d_a=a r_a^F(A\bmod\ell^a)\), with \(d_0=0\).
The differences \(d_a-d_{a-1}\) are nonnegative and nondecreasing by (2) and the same elementary triangular calculation as in [C663](Yin_C_A0663_v1.md#changing-the-precision-without-a-new-choice-of-ranks).
Indeed at level \(a+1\) the triangular matrix with diagonal \(\ell A,\ell A\) and upper right block \(A\) is equivalent by invertible operations to \(\operatorname{diag}(A,-\ell^2 A)\).
The triangular bound gives \(2d_a\le d_{a+1}+d_{a-1}\).
Thus \(d_a/a\) increases.
By pullback and continuity, if the original ranks on integral lifts converge to the regular rank on the coefficient ring or the specified summand, these averages converge to the corresponding regular rank after extension.
The same is true of the increasing differences since their averages have that limit.
This proves the asserted upper bounds and convergence.

## Relation to other results

The following sources give comparisons or methods used in the argument.
The only analytic assertion about free extensions needed for the rank identification is [C408, (8)](Yin_C_A0408_v1.md#the-smallest-maximizing-projection), with the central cut as explained at (16).
The existence and maximality argument uses only the elementary rank axioms and the free tree.

* The [edge and vertex functional in C481](Yin_C_A0481_v1.md#two-monotonicities) gives the form of (6) and the splitting operation (9).
  In (7) the input increments and the maximum at an edge use the mechanism of [Csóka, Harangi and Virág, *Entropy and expansion*, arXiv v3, Theorem 3.1 and proof, pp. 10–11](../literature/pdf/CHV18--arxiv-v3.pdf#page=10).
  Their theorem concerns finite-state block factors on transitive unimodular graphs.
  We checked the proof through the edge maximum and counting argument and gave the calculation here directly for rank increments.
* The [filtration of C417](Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice) already removes the denominator assumption for the projection comparison in the rank closure.
  The finite differences in (13)–(14) apply to arbitrary observations (4) and require neither a complete projection lattice nor existence of maximizers.
* For comparison, [Jiang and Li, arXiv v2, Theorem 1.1](../literature/pdf/JL21--arxiv-v2.pdf#page=3) give a limit and infimum formula for amenable normal extensions preserving a Sylvester matrix rank.
  Their [Theorem 7.8](../literature/pdf/JL21--arxiv-v2.pdf#page=26) gives affine continuous dependence under weak quasitiling.
  We checked those statements for scope and did not use their proofs.
  In (8) the finite supports need no small boundary.
* For the division-ring comparison, [Jaikin-Zapirain and López-Álvarez, arXiv v4, §8 and Theorem 8.1](../literature/pdf/JZLA20--arxiv-v4.pdf#page=43) recall universality of the regular rank for a free group over \(\mathbb C\), and prove maximality among division ranks for a Hughes-free epic division ring of a crossed product over a division ring by a locally indicable group, assuming that ring exists.
  We checked the comparison statement and the [existing source audit](../audits/literature/JZLA20/Yin_U001.md#jzla20-u001).
  The order in (8) compares all Sylvester ranks extending one specified coefficient rank.
  No division-ring realization of the greatest extension is asserted.

## Current assessment

[Selected decision](#decision-reviewed-greatest-extension)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-15T20:03 |
| status | open |
| reason | The edge and vertex formula is proposed for arbitrary Sylvester ranks and finite presentations over the coefficient ring. Full verification of the observation calculus, optimality and comparison, including the passage between coefficient precisions, is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Greatest extension for every invariant Sylvester matrix rank and arbitrary free quotient, including the quantitative, affine, continuous and naturality assertions, analytic and central ranks and coherence at all powers of a prime. |
| argument | [Coefficient calculation](#the-coefficient-calculation) | Order and lattice on observations, rank modularity, the tree and (7)–(8). |
| argument | [Rank axioms and maximality](#the-rank-axioms-and-maximality) | All matrix axioms, the folded inputs and independent edge differences. |
| argument | [Localization and comparison](#localizing-the-infimum-and-comparing-ranks) | Restricting the infimum, pullback, affinity and continuity for unbounded presentations. |
| argument | [Pencils](#a-formula-for-pencils) | Pencil formula and regular ranks, the cyclic case, stable finiteness, adjoints and the cocycle convention. |
| argument | [Precision](#compatibility-between-precisions) | Both bounds for coefficient reductions and convergence of averages and increments. |
| dependency | [C650](Yin_C_A0650_v1.md#choice-and-compactness) | Choice and the compactness input for ultralimits. |
| dependency | [C408](Yin_C_A0408_v1.md#the-smallest-maximizing-projection) | Formula (8) on the full regular representation and the suffix construction for a general matrix. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Preservation of trace and rank on the subgroup generated by finitely many basis letters and the kernel. |
| support | [C481](Yin_C_A0481_v1.md#two-monotonicities) | Splitting on the tree and the central summand of the free pencil. |
| support | [C417](Yin_C_A0417_v1.md#comparing-two-projection-lattices) | Maximization for two lattices of projections, compared here by finite differences. |
| support | [C663](Yin_C_A0663_v1.md#changing-the-precision-without-a-new-choice-of-ranks) | The triangular calculation for convexity at consecutive precisions. |
| support | [Sources](#relation-to-other-results) | Entropy and expansion, amenable extensions and the division ring comparison. |

### Decision reviewed-greatest-extension

| Field | Value |
| --- | --- |
| date | 2026-12-15T20:16 |
| status | proved |
| reason | I accept the pointwise greatest extension, the comparison under pullback, continuity, regular ranks and coherence at all heights. The earlier theorem for one generator and an integer-valued coefficient rank is included in the references here. Convergence after extension does not include any bound on the weighted sum of losses. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Greatest extension for every invariant Sylvester matrix rank and arbitrary free quotient, including the quantitative, affine, continuous and naturality assertions, analytic and central ranks and coherence at all powers of a prime. |
| argument | [Coefficient calculation](#the-coefficient-calculation) | Order and lattice on observations, rank modularity, the tree and (7)–(8). |
| argument | [Rank axioms and maximality](#the-rank-axioms-and-maximality) | All matrix axioms, the folded inputs and independent edge differences. |
| argument | [Localization and comparison](#localizing-the-infimum-and-comparing-ranks) | Restricting the infimum, pullback, affinity and continuity for unbounded presentations. |
| argument | [Pencils](#a-formula-for-pencils) | Pencil formula and regular ranks, the cyclic case, stable finiteness, adjoints and the cocycle convention. |
| argument | [Precision](#compatibility-between-precisions) | Both bounds for coefficient reductions and convergence of averages and increments. |
| dependency | [C650](Yin_C_A0650_v1.md#choice-and-compactness) | Choice and the compactness input for ultralimits. |
| dependency | [C408](Yin_C_A0408_v1.md#the-smallest-maximizing-projection) | Formula (8) on the full regular representation and the suffix construction for a general matrix. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Preservation of trace and rank on the subgroup generated by finitely many basis letters and the kernel. |
| support | [C481](Yin_C_A0481_v1.md#two-monotonicities) | Splitting on the tree and the central summand of the free pencil. |
| support | [C417](Yin_C_A0417_v1.md#comparing-two-projection-lattices) | Maximization for two lattices of projections, compared here by finite differences. |
| support | [C663](Yin_C_A0663_v1.md#changing-the-precision-without-a-new-choice-of-ranks) | The triangular calculation for convexity at consecutive precisions. |
| support | [Sources](#relation-to-other-results) | Entropy and expansion, amenable extensions and the division ring comparison. |
| review | [R630](../audits/reviews/Yin_R_A0630_v1.md#finding) | All statements and proofs, including observations with auxiliary columns, the central summand and compatibility at every indicated coefficient precision. |
| support | [Jaikin-Zapirain and López-Álvarez](../literature/pdf/JZLA20--arxiv-v4.pdf#page=43) | Lemma 8.3, pp. 43–44 already gives the greatest extension for one generator and an invariant integer-valued rank. |
