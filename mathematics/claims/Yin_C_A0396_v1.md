---
author: Yin
---

# Rank obstructions for matched darts and for collected group products

A zero product of nonzero complex group-ring elements forces a rank identity on every finite rectangle of test points.
Its columns carry the coefficients at the ends of the available steps.
This gives a way to test [Kaplansky's question](../tasks/Yin_T_A0002_v1.md#contract) without choosing a flow on a matching graph.
We also give a rank bound for matrix weights on such graphs and for the [finite-rank commutator formulation](Yin_C_A0157_v1.md#statement) of [strong Atiyah](../tasks/Yin_T_A0001_v1.md#contract).
A family of finite covers separates cancellation on simultaneous components from the identities on actual supports.

## Statement

### Matrix spaces and classes

**Definition.**
Let \(T\) be a finite alphabet with a fixed-point-free involution \(t\mapsto\bar t\).
Choose finite-dimensional complex Hilbert spaces \(E_t=E_{\bar t}\) and isometries \(U_t:E_t\rightarrow H\) into one complex Hilbert space.
Write \(G_{tu}:=U_t^*U_u\).
On \(\bigoplus_t\mathcal B(E_t)\) define the positive linear map
\[
             (\mathcal P F)_{\bar t}:=\sum_{u\ne t}G_{tu} F_u G_{ut}.        \tag{1}
\]
Positivity refers to preservation of the cone of tuples of positive semidefinite matrices.
Call the test strict when the spectral radius on this finite-dimensional complex vector space is below one.

In a finite labelled graph each directed edge, or dart, of letter \(t\) has reverse letter \(\bar t\).
Assume immersion, meaning at most one outgoing dart of each letter at each vertex.
Write \(L_x\) for the outgoing letters at \(x\) and \(X_t:=\{x:t\in L_x\}\).
The step \(x\mapsto x\cdot t\) bijects \(X_t\) with \(X_{\bar t}\).
Partition \(X_t\) into nonempty classes \(C_{ti}\) carried bijectively to the corresponding \(C_{\bar t i}\).
Use as \(U_t\) the matrix with columns \(\mathbf1_{C_{ti}}/\sqrt{|C_{ti}|}\) in the vertex space with counting measure.
One class per active letter gives the ordinary [squared-turn test](../audits/literature/MD26/Yin_U001.md#type-incidence-and-squared-turn-matrix), with matrix
\[
             M_{\bar t,u}:=\mathbf1_{u\ne t}|X_t\cap X_u|^2/|X_t|^2.
\]
Only active letters are used in this formula.

**Subspaces and boundaries.**
If (1) is strict, every family \(S_t=S_{\bar t}\subseteq E_t\) of subspaces with some \(S_t\ne0\) satisfies
\[
                    \dim\sum_t U_t S_t>\tfrac12\sum_t\dim S_t.             \tag{2}
\]
For two strict systems \(U^A,U^B\), let \(K_t:E^B_t\rightarrow E^A_t\) have the same range and the same adjoint range as \(K_{\bar t}\), with at least one nonzero block.
Then
\[
             \operatorname{rank}\sum_t U^A_t K_t (U^B_t)^*\ge2.          \tag{3}
\]
In particular, a rank-one sum of commutators of right translations with finite-rank operators on a torsion-free group forces failure of at least one of the two [endpoint tests](#subspaces-and-commutators), at every total rank.
On two immersed graphs with strict tests, outgoing sums of simultaneous dart weights depending on the two classes cannot form a rank-one matrix if reversal preserves or negates the weights with a fixed sign for each inverse pair.

### Actual supports

Let \(A,B\) be finite nonempty subsets of a torsion-free group \(G\).
Use nonzero complex coefficients on the entire indicated supports and put
\[
                 \alpha:=\sum_{x\in A}a_x x,\qquad
                 \beta:=\sum_{y\in B}b_y y^{-1}.
\]
Extend the coefficients by zero elsewhere.
For any finite nonempty \(X,Y\subseteq G\) take the common columns
\[
     D:=X^{-1}A\cap Y^{-1}B,\qquad
     W_A(x,t):=a_{xt},\quad W_B(y,t):=b_{yt}
             \quad(x\in X,\ y\in Y,\ t\in D).
\]
If \(\alpha\beta=0\), then
\[
         W_AW_B^{\mathsf T}=0,\qquad
         \operatorname{rank}W_A+\operatorname{rank}W_B\le |D| .           \tag{4}
\]
For nonempty \(D\) each rank admits the coefficient-independent bound below.
For \(X=A,\ Y=B\), delete the column \(e\) from both matrices, obtaining \(V_A,V_B\) on \(T:=D\setminus\{e\}\).
Thus
\[
                        V_A V_B^{\mathsf T}=-ab^{\mathsf T}.              \tag{5}
\]
On each support use every right step by a letter \(t\in T\) staying in that support, with \(\bar t:=t^{-1}\).
If the two ordinary tests are strict, (5) excludes coefficients of constant modulus on each side.
More generally, on at least one side the test (1) for the normalized columns of \(V\) fails to be strict under *every* positive diagonal row scaling.
If (5) holds, the ratios \(\kappa_A,\kappa_B\) of largest to smallest coefficient modulus on the respective supports obey
\[
                  \max\{\kappa_A^4\rho(M_A),\kappa_B^4\rho(M_B)\}\ge1.    \tag{6}
\]

### Weighted support bound

**Definition.**
For either matrix in (4) or (5) with a nonempty column set, discard zero rows and write \(L_x\) for the support of row \(x\).
Choose any \(\eta_{xt}>0\) on its incidences and write \(s_x:=\sum_{t\in L_x}\eta_{xt}\), \(c_t:=\sum_{x:t\in L_x}\eta_{xt}\).
For each distinct pair \(t,u\) occurring together, distribute unit mass by strictly positive numbers \(\theta_{x,tu}=\theta_{x,ut}\) over the rows containing both.
Define
\[
 \omega_x:=\max_{\substack{p_t\ge0\ (t\in L_x)\\\sum p_t=1}}
          \sum_{\substack{t,u\in L_x\\t\ne u}} \frac{p_t p_u}{\theta_{x,tu}},
 \qquad
 R:=\frac{(\sum_t c_t)^2}{\sum_t c_t^2+\sum_x s_x^2\omega_x}.           \tag{7}
\]
The sum uses ordered pairs.
For arbitrary complex entries realizing the given pattern, the rank is at least \(\lceil R\rceil\).
In particular, for a zero product the sum of these two integer bounds cannot exceed \(|D|\) in (4) or \(|T|+1\) in (5).
The two choices of weights are independent.
Tests on smaller rectangles retain all common columns of those rectangles.

### Geometry and multiplicities

For the two support graphs assume only that every represented \(xy^{-1}\) occurs at least twice.
This is necessary for a zero product.
Let \(f_m\) count product fibers of cardinality \(m\).

* If both ordinary tests are strict, at least one fiber has size at least three, and
  \[
                 \sum_{m\ge4}m(m-1)(m-3) f_m < 2 f_2^{\,*},              \tag{8}
  \]
  where \(f_2^{\,*}\) counts double fibers whose joining letter in either orientation also occurs on an edge in a larger fiber.
* For any classes on one side with \(n\) vertices, \(q:=|T|\) and average degree \(\bar d\), strictness forces
  \[
              q\le\sum_t\dim E_t\le 2n-2,\qquad
              (\bar d-1)^2<q-1.                                          \tag{9}
  \]
  If this side is connected and its test is strict, it has at least \(n-n\bar d/(n-1)\) distinct starting vertices of reduced two-step walks whose letter strings cannot be read anywhere on the other side, and at least one such vertex.
  Both sides are connected for a zero product minimal under restriction of its two factors.
* If the two class partitions together determine the cardinality of a fiber at each simultaneous dart, their tests cannot both be strict, even without coefficients.

### Occurrence graphs and protected vertices

On arbitrary immersed graphs the simultaneous graph on vertex pairs uses each common letter to step on both sides.
A group realization assigns inverse group values to inverse letters and vertex values satisfying \(g_{x\cdot t}=g_x t\) on each side, writing \(t\) also for its value.
A protected vertex is one whose group value occurs only once on its side.

There are finite connected bipartite graphs of arbitrarily large girth on both sides with strict ordinary tests and nonzero vertex coefficients whose products sum to zero on every simultaneous component.
In the [five-type construction](#five-types-and-arbitrarily-large-girth) no matrices with the two vertex-letter incidence patterns can satisfy (5) with nonzero \(a,b\), even with unrestricted entries on those patterns.
The component cancellation gives two nonzero factors over the group of order two.
In every torsion-free realization of this construction the first factor vanishes after collection.
More generally, a connected finite immersed graph with consistent values in a torsion-free group and one protected vertex has the following property.
Every walk visiting all vertices has a letter string readable from only one starting vertex.
One such string of length \(2(n-1)\) exists from every prescribed start, allowing immediate retracing.

## Argument

### Subspaces and commutators

For a strict system let \(F:=\sum_{j\ge0}\mathcal P^j I\), where \(I\) is the tuple of identities.
The series converges by finite-dimensionality and the spectral radius hypothesis.
Each \(F_t\ge I\) and \((\mathcal PF)_{\bar t}=F_{\bar t}-I\).
For a nonzero \(S_t\) write \(J_t:S_t\rightarrow E_t\) for inclusion, and put
\[
 B_t:=(J_t^*F_t^{-1}J_t)^{-1},\qquad D_t:=J_tB_tJ_t^*,\qquad
 Y:=\sum_t U_tD_tU_t^*,
\]
with \(D_t:=0\) on omitted blocks.
This choice gives \(D_t\le F_t\), since \(F_t^{-1/2}D_tF_t^{-1/2}\) is the orthogonal projection onto \(F_t^{-1/2}S_t\).
For \(0<\epsilon\le1/2\),
\[
 U_t^*(Y+\epsilon I)U_t
   \le D_t+\sum_{u\ne t}G_{tu}F_uG_{ut}+\epsilon I
   \le D_t+F_{\bar t}-\tfrac12 I .
\]
For \(Z\) bounded positive and bounded below by a positive constant, an isometry \(U\) satisfies \(U^*Z^{-1}U\ge(U^*ZU)^{-1}\).
Indeed the projection of \(Z^{-1/2}Ux\) onto \(\operatorname{ran}(Z^{1/2}U)\) is \(Z^{1/2}U(U^*ZU)^{-1}x\), whose squared norm is the smaller quadratic form.
Inversion reverses positive definite order, as seen by conjugating by the inverse square root of the smaller operator.
Thus on every nonzero \(S_t\),
\[
 \begin{aligned}
 J_t^*U_t^*(Y+\epsilon I)^{-1}U_tJ_t
 &\ge J_t^*(D_t+F_{\bar t}-\tfrac12 I)^{-1}J_t\\
 &>J_t^*(D_t+F_{\bar t})^{-1}J_t=(B_t+B_{\bar t})^{-1}.
 \end{aligned}
\]
For the last equality solve \((D_t+F_{\bar t})z=J_tx\).
Then \(w:=J_t^*z\) satisfies \(w=B_{\bar t}^{-1}(x-B_tw)\) because \(J_t=J_{\bar t}\).

Multiply inside the trace by \(B_t\) and sum over the nonzero blocks.
The left sum is \(\operatorname{Tr}(Y(Y+\epsilon I)^{-1})\), with the usual trace.
The middle bound retains a strictly positive gap independent of \(\epsilon\).
The two right traces of each inverse pair sum to \(\dim S_t\).
As \(\epsilon\downarrow0\), the left side tends to the rank of the finite-rank positive operator \(Y\).
Its kernel is the orthogonal complement of \(\sum_t U_t S_t\), since \(B_t\) is positive definite on \(S_t\).
This gives (2) without assuming that arbitrary subspace compressions decrease the spectral radius.

For (3) use \(S_t^A:=\operatorname{ran}K_t\), \(S_t^B:=\operatorname{ran}K_t^*\).
The middle map on their direct sums is invertible between spaces of the same even dimension \(N:=\sum_t\operatorname{rank}K_t\).
Both outer maps, the column map on the left and the adjoint column map on the right, have rank at least \(N/2+1\) by (2).
Thus the kernel on the left can absorb at most \(N/2-1\) dimensions of the right-hand image.

For a torsion-free group \(G\), on \(\ell^2(G)\) write \(R_s v:=v s\) for right translation.
Discard the identity and combine inverse labels using
\([R_{s^{-1}},T]=-[R_s,R_{s^{-1}}TR_{s^{-1}}]\).
For a nonzero finite-rank tuple on distinct remaining representatives write \(T_s=X_sK_sY_s^*\) using orthonormal bases of the range and the adjoint range.
For the commutator \(R_sT_s-T_sR_s\) the two pairs of isometries are
\[
                   (R_sX_s,X_s),\qquad (Y_s,R_s^*Y_s)
\]
with blocks \(K_s,-K_s\).
Hence (3) rules out rank one when both tests are strict, without a scalar injectivity premise.
This supplements the [endpoint dimension argument](Yin_C_A0166_v2.md#endpoint-dimensions-and-a-cyclic-chain).
By [the fixed-marking criterion](Yin_C_A0157_v1.md#decision-rank-one-separation), failure of complex strong Atiyah for a finitely generated torsion-free group supplies a rank-one boundary on any finite marking.
Consequently such a failure requires a witness with a non-strict endpoint test on every marking.
This uses the criterion only for that implication.

### Turning in two classes

For class indicators the overlap entry is \(|C_{ti}\cap C_{uj}|/\sqrt{|C_{ti}||C_{uj}|}\).
Divide coordinate \(F_t(i,i')\) by \(\sqrt{|C_{ti}||C_{ti'}|}\).
Since the inverse class sizes agree, (1) becomes the nonnegative matrix with entries
\[
 (\bar t,i,i')\longrightarrow (u,j,j')\qquad
      \frac{|C_{ti}\cap C_{uj}|}{|C_{ti}|}
      \frac{|C_{ti'}\cap C_{uj'}|}{|C_{ti'}|},\qquad u\ne t,              \tag{10}
\]
and zero for \(u=t\).
This is a similarity.
It describes two independent uniform samples inside the incoming classes and requires a common next letter, allowing different next classes.
It makes no independence assertion about a path in a fixed matching.

For simultaneous weight \(w_t(i,j)\) on the two sides, set
\(K_t(i,j):=\sqrt{|C^A_{ti}||C^B_{tj}|}\,w_t(i,j)\).
The matrix of outgoing sums is exactly the sum in (3).
Equal or opposite reverse weights, with the choice fixed per inverse pair, give equal or opposite reverse blocks, respectively.
Separate nonzero row and column factors preserve rank.
In particular, when signs on the first side change across each edge, multiplying rows by those signs turns equal reverse weights into opposite ones.

An array of vertex-pair values summing to zero on each component always admits opposite reverse weights when singleton classes are allowed.
On a spanning tree remove a leaf, assign its required value to its outgoing dart and the opposite value to its reverse, then add the removed requirement to the parent's requirement.
Set weights off the tree to zero.
The last requirement is zero by conservation of the sum.
But a cyclically reduced nonempty closed walk on either side gives a directed cycle of unit entries in (10) with singleton classes, by following the same walk twice.
Powers along that cycle force spectral radius at least one.
Thus a representation of a component solution alone supplies no strictness.

### Collected products and column ranks

In (4) the entry at \(x,y\) sums \(a_{xt}b_{yt}\) over all \(t\) contributing to the coefficient of \(xy^{-1}\).
Indeed \(x'(y')^{-1}=xy^{-1}\) holds precisely when \(x^{-1}x'=y^{-1}y'\).
The transpose involves no conjugation.
Vanishing therefore gives (4), including the rank bound by containment of the image of \(W_B^{\mathsf T}\) in the kernel of \(W_A\).
These identities for all rectangles are also sufficient, by taking single test points \(x,y\) with \(xy^{-1}\) arbitrary.
For the actual supports, the identity column contributes \(ab^{\mathsf T}\), giving (5).
Each nonempty product fiber is a complete simultaneous component with
\[
                    m(x,y)=1+|L_x\cap L_y| .
\]
Any zero product has \(m(x,y)\ge2\), so \(T\ne\varnothing\).
Conversely (5) checks every represented product.
The group and support hypotheses are essential to using this interpretation on an occurrence array.
For a minimal zero product, restricting to one connected component on one side preserves entire fibers wherever it meets them, proving connectedness.

If both matrices in (5) can separately be scaled by positive row factors so their normalized columns pass (1), their ranks are each greater than \(|T|/2\) by (2) with one-dimensional blocks.
This contradicts (5), since the rank of the product is at least the sum of the ranks minus \(|T|\), and \(|T|\) is even.
For the unscaled columns on one side, with \(r_t:=|X_t|\) on that support, the normalized inner product in absolute value is at most
\(\kappa^2 |X_t\cap X_u|/\sqrt{r_t r_u}\).
Here the numerator uses two largest moduli and the norms use the smallest modulus on every incidence.
After squaring, the diagonal similarity of (10) with one class puts the matrix below \(\kappa^4 M\) entrywise.
Nonnegative powers preserve this comparison, giving the spectral upper bound and (6).

### Scaling an arbitrary incidence pattern

We give the proof of (7) for a matrix \(W\) with the prescribed nonempty supports.
Scale its entries by positive row and column factors to a matrix \(Z\) whose squared moduli have row sums \(s_x\) and column sums \(c_t\).
For existence minimize
\[
       \sum_x s_x\log\left(\sum_{t\in L_x}|W(x,t)|^2 e^{v_t}\right)
                          -\sum_t c_t v_t
\]
over real \(v\), fixing one coordinate at zero in each connected component of the graph joining columns that occur together.
The objective is unchanged under a common shift on such a component.
Up to an additive constant it is bounded below by
\[
         \sum_x\sum_{t\in L_x}\eta_{xt}
                      \bigl(\max_{u\in L_x}v_u-v_t\bigr).
\]
Thus every sublevel set bounds the differences on each edge, and the fixed coordinates give compactness.
At the minimum all derivatives vanish, including the fixed coordinates by shift invariance.
Multiplying column \(t\) by \(e^{v_t/2}\) and normalizing the squared row sums to \(s_x\) now gives the required column sums by the derivative equations.

For \(H:=Z^*Z\), weighted Cauchy–Schwarz on the common rows gives
\[
   \sum_{t\ne u}|H_{tu}|^2
       \le\sum_x\sum_{\substack{t,u\in L_x\\t\ne u}}
                 \frac{|Z(x,t)|^2|Z(x,u)|^2}{\theta_{x,tu}}
       \le\sum_x s_x^2\omega_x,
\]
by taking \(p_t:=|Z(x,t)|^2/s_x\) separately in each row.
The diagonal of \(H\) is \(c\).
Cauchy–Schwarz on its nonzero eigenvalues gives \((\operatorname{Tr}H)^2\le\operatorname{rank}(W)\operatorname{Tr}(H^2)\), proving (7).
For example, with \(q\) columns each of size \(r\), rows of size \(d\) and column overlaps at most \(h\), use \(\eta_{xt}:=1/r\) and uniform distributions on overlaps.
Then \(\omega_x\le h(1-1/d)\) and the rank is at least \(q/(1+h(d-1)/r)\).
Thus \(h(d-1)<r\) on both sides of (5) excludes all coefficient choices.
The local weights in (7) can handle unequal column sizes, as the five-type example will illustrate.

### What the multiplicities force

For a zero product the array \(a_x b_y\) has an explicit antisymmetric flow on the simultaneous graph.
Assign to its dart of letter \(t\) the value
\[
                        \frac{a_x b_y-a_{xt}b_{yt}}{m(x,y)} .
\]
The other values in the fiber sum to \(-a_x b_y\), so the outgoing sum is \(a_x b_y\).
This representation uses only the two endpoint coefficients and outgoing letter sets of each side edge.
Even without coefficients, any class data determining \(m\) jointly on common darts allow equal reverse weights \(1/(m-1)\) when no product is unique.
Their outgoing sum is the all-ones matrix.
Thus (3) prevents both tests from being strict.
The same multiplicity issue occurs for \(A=P,\ B=Q^{-1}\) in the [seventeen-by-twenty-eight rectangle](Yin_C_A0105_v3.md#decision-first-radius-sum), where all products repeat yet no nonzero factors on these supports multiply to zero over any field.
In particular, retaining all multiplicities can destroy the usefulness of the class test even on an excluded rectangle.

Suppose both ordinary tests are strict.
The preceding argument excludes the case of only double fibers.
For each letter put \(h_t:=|A_t||B_t|\), and put \(C_{tu}:=|A_t\cap A_u||B_t\cap B_u|\) for \(u\ne t\), with \(C_{tt}:=0\).
The symmetric matrix \(C\) has row sums
\[
                   w_t:=\sum_{(x,y)\in A_t\times B_t}(m(x,y)-2).
\]
Reversal gives \(w_t=w_{\bar t}\).
Choose positive vectors \(v^A,v^B\) with \(M_A v^A<v^A\) and \(M_B v^B<v^B\), using the convergent series of powers on the all-ones vector.
With \(z_t:=\sqrt{v_t^A v_t^B}\), Cauchy–Schwarz gives
\[
                    \sum_u C_{tu} z_u < h_t z_{\bar t}.
\]
For \(w_t>0\), take logarithms after dividing by \(w_t\) and use concavity of the logarithm.
This yields
\[
          w_t\log(w_t/h_t)+\sum_u C_{tu}\log z_u < w_t\log z_{\bar t}.
\]
Sum over the nonempty set of rows with \(w_t>0\).
The logarithms of \(z\) cancel by symmetry and reversal.
Since \(w\log(w/h)\ge w-h\) for positive \(w,h\), we have \(\sum_{w_t>0}(w_t-h_t)<0\).
Each fiber of size \(m\ge3\) contributes \(m(m-1)\) darts, all counted and each contributing \(m-3\).
A double fiber contributes \(-2\) if its joining letter has positive \(w_t\), and zero otherwise.
This proves (8).

### A bound for arbitrary class partitions

On either support all degrees are at least two.
A vertex of degree zero gives a unique product.
If its only letter is \(t\), every vertex on the opposite side must carry \(t\), so right multiplication by \(t\) permutes that finite nonempty support, contradicting torsion-freeness.
The first part of (9) follows from (2) in the vertex space and the even total number of classes.

For the degree bound define a nonnegative matrix \(P\) on single classes by
\[
 P_{(\bar t,i),(u,j)}:=\frac{|C_{ti}\cap C_{uj}|}{|C_{ti}|}
              \quad (u\ne t),
\]
with other entries zero.
We first show \(\rho(P)\ge\bar d-1\).
From class \((\bar t,i)\) sample \(x\) uniformly in \(C_{ti}\), then choose \(u\in L_x\setminus\{t\}\) uniformly and move to \((u,j)\) with \(x\in C_{uj}\).
The distribution proportional to class size is stationary.
Indeed each \(x\in C_{uj}\) contributes to that class from its \(d_x-1\) other letters, each with probability \(1/((\sum_z d_z)(d_x-1))\), where \(d_x:=|L_x|\).
Weight each step by \(d_x-1\).
The resulting one-step expectation is \(P\).
For a stationary start the expected product of the weights over \(k\) steps is at most \(\|P^k\|_\infty\), the maximum row sum.
It is at least
\[
           \exp\left(k\,\frac{\sum_x d_x\log(d_x-1)}{\sum_x d_x}\right)
              \ge(\bar d-1)^k
\]
by Jensen's inequality, since \(d\log(d-1)\) is convex for \(d\ge2\).
This adapts the [uniform directed-edge estimate](Yin_C_A0088_v1.md#a-finite-length-and-a-positive-fraction-of-alphabets) to sampling within a class.

For one fixed starting class group the entries contributing to its row sum in \(P^k\) by successive letters, calling the sums \(b_w\).
In (10) the row starting at two copies of that class has sum \(\sum_w b_w^2\) after \(k\) steps, since both class paths are summed independently for the same letters.
There are at most \((q-1)^k\) words.
Taking a starting class maximizing the first row sum and applying Cauchy–Schwarz gives
\[
              \rho(\mathcal P)\ge \rho(P)^2/(q-1)
                              \ge(\bar d-1)^2/(q-1)
\]
by taking \(k\)-th roots and limits of the matrix norms.
This proves (9).

If the support graph is connected and incomplete, each vertex of degree less than \(n-1\) starts a path to a vertex at distance two.
Its two letters cannot occur successively on the other side.
Otherwise their product lies in both difference sets and is nonidentity, furnishing a shortcut edge on the first side.
At most \(n\bar d/(n-1)\) vertices have full degree.

It remains to exclude a complete graph under strictness.
For \(n\ge5\), (9) contradicts \((n-2)^2\ge 2n-3\).
For \(3\le n\le4\), if a letter occurs at \(n-1\) vertices, its partial permutation is a single path through all \(n\) vertices, since a cycle would give torsion.
The support then has the form \(\{g,gt,\ldots,gt^{n-1}\}\).
At \(g\) all outgoing letters are positive powers of \(t\), and a last element of the opposite support in any occupied left coset of \(\langle t\rangle\) has none of them.
This gives a unique product.
No letter can occur at all \(n\) vertices either.
Hence each class has size at most \(n-2\).
Restrict (10) to equal pairs of classes in both row and column.
The row sum at \((\bar t,i,i)\) is at least
\[
        \frac{\sum_{u\ne t,j}|C_{ti}\cap C_{uj}|}{|C_{ti}|^2}
                   =\frac{n-2}{|C_{ti}|}\ge1,
\]
because the numerators before squaring are integers.
Powers of this principal submatrix contradict strictness.
Smaller orders are ruled out by the degree bound.

### Five types and arbitrarily large girth

Use letters \(1,\ldots,6\) in inverse pairs \((1,2),(3,4),(5,6)\).
The base has five vertices with the indicated outgoing sets, written as strings,
\[
           L:12,\quad A:135,\quad B:146,\quad C:236,\quad D:245 .
\]
Use the following edges and their reverses.
\[
 \begin{array}{c|l}
  1 & L\rightarrow C,\quad A\rightarrow D,\quad B\rightarrow L\\
  3 & A\rightarrow B,\quad C\rightarrow D\\
  5 & A\rightarrow C,\quad D\rightarrow B
 \end{array}
\]
The graph is immersed and connected, with odd cycle \(A,C,D,A\).
On each side take any finite connected bipartite cover, with the lifted letters.
One exists by doubling each vertex into two signs and switching sign on each edge.
The odd cycle joins the signs over one vertex and connectivity then gives the whole double cover.

Path lifting gives equal fiber sizes over the five vertices of each cover.
The ordinary matrix \(M\) therefore has row sums \(5/9\) at \(1,2\), from five distinct continuations each with frequency \(1/3\).
Every other row has four possible continuations of frequency \(1/2\), two leading to \(1,2\).
Thus the maximum row sum of \(M^2\) is at most \(7/9\).

Give every first-side vertex its bipartition sign \(\sigma(x)\) and every second-side vertex coefficient one.
Distinct base types have exactly one common letter and stay distinct after the step by injectivity of each base letter.
Such pairs belong to two-vertex components with cancelling values.
Equal types stay equal, and each component of these pairs projects as a covering onto the connected first side.
Every first-side dart at a pair has a unique simultaneous lift there, also for the reverse.
Every base type admits an odd closed walk, by walking to the odd cycle and back.
Lifting that walk bijects the two signs above that type on the first side.
The sign sum is therefore zero on the first side and on each component covering it.

Nevertheless every matrix with this incidence pattern has rank at least four.
Keep one row per type and use (7) with \(\eta_{xt}:=1/|X_t|\) on the five retained rows.
The column sizes are \(3,3,2,2,2,2\), and every two columns overlap in at most one row.
The row sums \(s_x\) are \(2/3\) at \(L\) and \(4/3\) elsewhere, with \(\omega_x\) equal to \(1/2\) and \(2/3\), respectively.
Thus \(R=36/(6+134/27)>3\).
Two such matrices with six common columns give product rank at least \(4+4-6=2\) after transposing the second.
Even locally the edge from \((L,L)\) to \((C,C)\) changes the number of common letters from two to three, impossible inside a complete product fiber.

To increase the girth, orient each unoriented edge in the current bipartite graph once and give it a distinct coordinate vector in \(\mathbb F_3^E\), where \(E\) is the set of unoriented edges.
Use the negative vector in reverse and lift each step by adding this vector to an auxiliary coordinate.
Any connected component covers the current graph and is bipartite.
A shortest cycle upstairs projects to a cyclically reduced closed walk, so its length is at least the old girth.
At equality the projection would be a simple cycle, since a repeated vertex gives a shorter cycle by taking a shortest nonempty closed subwalk.
The edge vectors of a simple cycle have nonzero sum, contradicting closure upstairs.
Iteration gives arbitrarily large girth.

### What survives collection

In the cyclic group of order two send every letter to the nonidentity element \(z\) and each vertex to \(1\) or \(z\) according to its sign.
The two collected factors \(\sum_x\sigma(x)g_x\) and \(\sum_y h_y^{-1}\), with second-side values \(h_y\), are nonzero multiples of \(1-z\) and \(1+z\).

For any connected finite cover of a connected labelled graph, consistent values in a torsion-free group force every base closed walk to have trivial label.
Indeed it permutes the corresponding finite fiber by lifting, so a positive power lifts to a closed walk.
The label of that power is trivial by cancellation of the initial group value.
Torsion-freeness removes the exponent.
A path between lifts of the same base vertex therefore has trivial label.
Thus a protected vertex forces the covering degree to be one.
For the five types both signs above each type have equal multiplicity and identical group values, and the first collected factor vanishes.

More generally, suppose a walk visiting every vertex can be read from \(x\) and \(y\).
At every prefix the second vertex value is the first multiplied on the left by \(g_y g_x^{-1}\).
This multiplier sends the finite nonempty set of all values into itself and so permutes it.
A positive power fixes a value, forcing the multiplier to be trivial by cancellation and torsion-freeness.
At the prefix visiting the protected vertex both readings therefore coincide there.
Reading the reverse prefix gives \(x=y\) by immersion.
Traversing a spanning tree in both directions gives the asserted length from any start.
On the three-vertex path \(1,g,g^2\) with both forward steps labelled \(g\) of infinite order, no freely reduced string singles out the middle start.
For actual supports a spanning walk read on the other side would also give a left translate of the first support inside the second, by the same prefix identity.

## Sources and scope

The matrix argument extends the [scalar proof of Mghirbi and Douglas](../audits/literature/MD26/Yin_U001.md#proof-check).
The [component equations](../ledger/Yin_L_A0090_v1.md#matching-dependent-planned-components-give-a-different-finite-system), [ratios on isolated pairs](Yin_C_A0046_v1.md#isolated-edges-and-their-bipartite-graphs) and [synchronous pairs on one side](Yin_C_A0045_v1.md#synchronous-components-and-protected-vertices) concern prescribed occurrences.
Different simultaneous components can have the same product and vertex values can repeat.

On 12 December 2026 UTC, the initial search on squared turns, projected label collisions, incidence rank, double representations and readable paths found the scalar argument and related graphical group leads, including [arXiv 2611.30651](https://arxiv.org/abs/2611.30651) at search-result level only.
It supplied no matrix-subspace bound or protected realization for the correlated matchings.
The subsequent search on design matrices, column overlaps and scaling found Dvir, Saraf and Wigderson.
In [arXiv 1211.0330v1, Definition 1.1 and Theorem 1.3, p. 2](../literature/pdf/DSW14--arxiv-v1.pdf#page=2), an \(m\)-by-\(n\) complex matrix with at most \(d\) nonzeros per row, at least \(k\) per column and pairwise column intersections of size at most \(h\) has rank at least \(n/(1+d(d-1)mh/(nk^2))\).
The statement and the [Gram estimate in Lemma 3.4 and its use on pp. 11–12](../literature/pdf/DSW14--arxiv-v1.pdf#page=11) were inspected for comparison.
Formula (7) adapts this method to separate overlap distributions and prescribed compatible margins, with a direct minimization extending the [positive three-by-three calculation](Yin_C_A0276_v1.md#scaling-and-an-exposed-matching-on-the-universal-tree).
The argument above supplies all scaling and rank steps independently of the source theorem.
These comparisons suffice for the methods used here and establish no priority claim.

The support bounds do not show that every possible pair admits a rectangle violating (4).
The ordinary tests alone have not been shown to exclude arbitrary coefficient moduli in (5).
On the operator side no choice producing two strict tests for every putative rank-one boundary is supplied.
The covering example rules out extending the ordinary scalar obstruction to unrestricted component cancellation and gives no torsion-free counterexample.

## Current assessment

[Selected decision](#decision-reviewed-column-ranks)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-12T20:47 |
| status | open |
| reason | Candidate project deduction for Yin from an agent-S proposal and its further development by a research agent, awaiting mathematical review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Subspace and rank bounds, actual support tests, multiplicities, directed paths, component cancellation and protection. |
| argument | [Argument](#argument) | Complete candidate argument for these assertions. |
| dependency | [Rank-one separation](Yin_C_A0157_v1.md#decision-rank-one-separation) | From failure of strong Atiyah to a rank-one finite-rank commutator boundary for a fixed marking. |
| dependency | [First radius sum](Yin_C_A0105_v3.md#decision-first-radius-sum) | The repeated products and all-fields coefficient exclusion in the seventeen-by-twenty-eight example only. |

### Decision reviewed-column-ranks

| Field | Value |
| --- | --- |
| date | 2026-12-12T20:55 |
| status | proved |
| reason | I accept the complete proof, including the distinction between occurrence graphs and the actual product fibers. The exact scaling in the proof of (7) also has the source identified below. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Subspace and rank bounds, actual support tests, multiplicities, directed paths, component cancellation and protection. |
| argument | [Argument](#argument) | Complete candidate argument for these assertions. |
| dependency | [Rank-one separation](Yin_C_A0157_v1.md#decision-rank-one-separation) | From failure of strong Atiyah to a rank-one finite-rank commutator boundary for a fixed marking. |
| dependency | [First radius sum](Yin_C_A0105_v3.md#decision-first-radius-sum) | The repeated products and all-fields coefficient exclusion in the seventeen-by-twenty-eight example only. |
| support | [Rothblum and Schneider, Theorem 2, printed p. 743](../literature/pdf/RS89b.pdf#page=7) | Apply (b) to (a) to the entrywise squared modulus of \(W\). The feasible matrix is \(\eta\) extended by zeros with margins \(s,c\), as in [the proof on p. 751](../literature/pdf/RS89b.pdf#page=15). Taking square roots of the diagonal factors scales \(W\). This is attribution for the independently derived scaling step. |
| review | [Whole independent finding](../audits/reviews/Yin_R_A0338_v1.md#whole-finding) | The entire statement, argument, earlier inputs and source comparisons including the scaling step. |
