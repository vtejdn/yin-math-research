---
author: Yin
---

# Counting nonzero minors in linear approximations of groups

The arithmetic estimates in this draft concern the proportion of conjugate embeddings needed for a trace test.
Their use for a single distribution, with no simultaneous model, is unresolved.

A delegated researcher for Yin developed this argument on 15 December 2026 UTC for [A0007](../tasks/Yin_T_A0007_v4.md#contract) and [S38](../strategies/Yin_S_A0038.md#exact-tests-with-joint-finite-image).
The main researcher asked which algebraic matrix models can detect the central involution of the dyadic example.
[C641](../claims/Yin_C_A0641_v1.md#a-criterion-involving-only-relators-at-the-other-embeddings) treats unitary generators over totally real or CM fields, and [C658](../claims/Yin_C_A0658_v1.md#a-representation-preserving-both-distances) treats finite complex linear groups.
We give a rank estimate for a single invertible matrix over any field.
It applies to arbitrary number fields by counting minors with their norms.
The models here can have infinite image, variable degree and unbounded operator norm.

## Statement

Let \(F\) be a field and \(A\in\operatorname{GL}_n(F)\), \(n\ge1\).
For \(S\subseteq [n]=\{1,\ldots,n\}\) put
\[
 b_A(S)=\#\{I\subseteq[n]: |I|=|S|,\ \det A_{I,S}\ne0\},
 \qquad h(A)=2^{-n}\sum_S\log_2 b_A(S).
\]
The empty minor is one.
Every set of columns is independent, so each count is positive.
A monomial matrix is an invertible matrix with precisely one nonzero entry per row and per column.
Write \(d(A)\) for the least ordinary rank of \(A-M\) over all monomial \(M\).

### Rank and minors

For every such \(A\),
\[
 d(A)\le64h(A),\qquad
 b_A(S)\le \sum_{j=0}^{\min(2d(A),n)}\binom nj .
 \tag{1}
\]
In particular, along any sequence or ultrafilter the following are equivalent.

* \(d(A)/n\) tends to zero.
* \(h(A)/n\) tends to zero.
* \(\log_2(\max_S b_A(S))/n\) tends to zero.
* The logarithm to base two of the total number of nonzero square minors, including the empty one, is \(n+o(n)\).

### Groups

On \(\operatorname{GL}_n(F)\) use the normalized rank distance \(\operatorname{rank}(A-B)/n\).
On its quotient by scalars use the infimum of \(\operatorname{rank}(A-zB)/n\) over nonzero scalars \(z\).
All the quantities in (1) are invariant under nonzero scalar multiples.
A group is sofic if and only if it embeds into a metric ultraproduct of general linear groups with representatives satisfying \(h(A)/n\to0\) on a generating set.
The same is true of projective linear groups.
The fields can vary and any fixed field suffices for the forward implication.
For homomorphisms into either ultraproduct the condition on a generating set implies that the image is sofic.
It is enough that each generator have one such family of representatives.
This additional condition on minors restricts the question of [Arzhantseva and Păunescu, Question 8.5](../literature/pdf/AP17.pdf#page=20) about general linear sofic groups.

### Number fields

Let \(K\) be a number field of degree \(d\).
Write \(\mathbb E_\sigma\) for the uniform mean over its complex embeddings.
For \(A\in M_n(K)\), allow zero singular values with \(\log^+0=0\) and define
\[
 \begin{split}
 L(A)&=\mathbb E_\sigma\sum_{j=1}^n\log^+ s_j(\sigma A),\\
 D_0(A)&=\min_u \frac1d\log |N_{K/\mathbb Q}(u)|,\qquad
 H(A)=\frac{L(A)+D_0(A)}n .
 \end{split}
 \tag{2}
\]
Here \(s_j\) are the singular values in decreasing order, unmarked logarithms are natural, and \(u\ne0\) is a single algebraic integer in \(K\) such that \(u\Delta\) is integral for every square minor \(\Delta\) of \(A\).
Such \(u\) exist by clearing denominators and the minimum exists by integrality of their nonzero norms.
In particular \(D_0(A)=0\) for integral entries.

For invertible \(A\),
\[
       \log b_A(S)\le 2nH(A),\qquad
       \frac{d(A)}n\le\frac{128}{\log 2}\,H(A).
       \tag{3}
\]
One also has \(H(A^{-1})=H(A)\) and \(H(AB)\le H(A)+H(B)\).
Consequently rank models with \(H\to0\) on the generators give only sofic groups, also projectively.
Below we give criteria for the required rank estimates from singular values at a positive proportion of embeddings, including signed traces at a central involution.

## Proof of the rank estimate

### A nested choice of independent rows

In the columns \(S\), consider the rows in order and keep a row exactly when it increases the span of the preceding rows.
Let \(f(S)\subseteq[n]\) be the kept indices.
Then \(|f(S)|=|S|\) and \(f(S)\subseteq f(T)\) for \(S\subseteq T\).
In fact dependence on the preceding rows after enlarging the column set would imply the same dependence before enlargement.

Write \(r_S=\operatorname{rank}A_{f(S)^c,S}\).
Fix \(r_S\) independent rows outside \(f(S)\).
Any subset of these can be extended to a row basis by adjoining only rows of \(f(S)\).
Distinct subsets of this fixed independent set give distinct bases, by looking outside \(f(S)\).
Hence \(2^{r_S}\le b_A(S)\) and \(\mathbb E_S r_S\le h(A)\), where the mean is over all subsets.
Moreover
\[
             |f(S)\cap f(S^c)|\le r_S+r_{S^c}.
             \tag{4}
\]
Indeed the number of rows outside both chosen sets equals the size of their intersection by the two cardinalities.
These outside rows are independent in all columns together by invertibility, while their ranks in \(S\) and \(S^c\) are bounded by the two terms on the right.

### Choosing a single permutation

We use finite orthogonal expansions on the set of all subsets.
For each row \(i\) put \(g_i(S)=(-1)^{\mathbf1_{i\in f(S)}}\) and write
\[
       g_i=\sum_{T\subseteq[n]} a_{iT}\chi_T,\qquad
       \chi_T(S)=(-1)^{|S\cap T|}.
\]
These functions \(\chi_T\) are an orthonormal basis for the uniform mean.
Pairing the two subsets differing in one coordinate in \(T\triangle T'\) gives orthogonality for \(T\ne T'\).
Put \(W_{ij}=a_{i,\{j\}}\) and \(E=\sum_i a_{i,\varnothing}^2\).
Averaging \(g_i(S)\) with \(g_i(S^c)\) gives
\[
  E\le\sum_i |a_{i,\varnothing}|
       \le 2\mathbb E_S |f(S)\cap f(S^c)|\le4h(A).
       \tag{5}
\]
Indeed the average of the two signs is nonzero only for rows in both sets or in neither.

Adding \(j\) to a set missing it adds exactly one row to \(f\).
Thus \(W_{ij}\) is the fraction of these additions that add row \(i\), by pairing the two inputs in its coefficient formula.
In particular \(W\ge0\) and its columns sum to one.
The same fraction is \(\mathbb E_S |g_i(S)-g_i(S\triangle\{j\})|^2/4\).
The orthogonal expansion therefore gives
\[
 W_{ij}=\sum_{T\ni j}a_{iT}^2,\qquad
 \sum_j W_{ij}=\sum_T |T|a_{iT}^2\ge 1-a_{i,\varnothing}^2.
 \tag{6}
\]
Summing the row sums in (6) gives \(n\), also the sum of all \(a_{iT}^2\) by orthogonality.
Subtracting the two shows \(\sum_{i,\,|T|\ge2}(|T|-1)a_{iT}^2=E\).
Consequently
\[
                          \sum_{ij} W_{ij}^2\ge n-2E .
\]

The total deficit of the row sums below one is at most \(E\) by (6).
Reduce the row sums above one to one by moving mass to deficient rows in the same columns until all row sums equal one.
For the resulting doubly stochastic matrix \(W'\),
\(\sum_{ij} W_{ij}W'_{ij}\ge n-3E\), since at most \(E\) moved and all weights are between zero and one.
There is a permutation \(\pi\) from columns to rows with \(\sum_j W_{\pi(j),j}\ge n-3E\).
For the elementary doubly stochastic matrix argument, while there are fractional entries, the bipartite graph of these entries has degree at least two at every nonisolated vertex and so contains an even cycle.
Increase and decrease alternate entries around it, choosing the sign so the pairing with \(W\) does not decrease.
Stop when one reaches an endpoint of \([0,1]\), reducing the number of fractional entries.
This gives a permutation after finitely many steps.

For each matched pair the fraction of inputs at which output row \(\pi(j)\) and input column \(j\) have different membership is \((1-W_{\pi(j),j})/2\).
Therefore
\[
            \mathbb E_S |f(S)\triangle \pi(S)|
                    \le 3E/2\le6h(A).
                    \tag{7}
\]

### Off-diagonal ranks

Let \(P\) be the permutation matrix of \(\pi\), and set \(B=P^{-1}A\).
Since \(f(S)\) and \(\pi(S)\) have the same size, changing the excluded rows from the former to the latter adds at most half the size of their symmetric difference to the rank.
Thus
\[
           \mathbb E_S\operatorname{rank} B_{S^c,S}
             \le\mathbb E_S r_S+\tfrac12\mathbb E_S|f(S)\triangle\pi(S)|
             \le4h(A).
\]
Choose disjoint row and column sets \(I,J\) with \(B_{I,J}\) a nonsingular square matrix of maximum such size \(q\).
Then \(q\le16h(A)\).
Indeed for a uniform \(S\) the columns \(S\cap J\) restricted to \(I\) are independent.
Given \(S\cap J\), choose a basis of rows for these columns inside \(I\).
On average half those rows lie in \(S^c\) since \(I\cap J=\varnothing\).
They remain independent, proving \(\mathbb E_S\operatorname{rank} B_{S^c,S}\ge q/4\).

For \(q=0\) the matrix \(B\) is diagonal and we are done.
Otherwise put
\[
      C=B_{[n],J}(B_{I,J})^{-1} B_{I,[n]},\quad
      Y=B-C,\quad K_0=[n]\setminus(I\cup J).
\]
Here \(C\) has rank \(q\), and \(Y\) vanishes in rows \(I\) and columns \(J\).
The block \(Y_{K_0,K_0}\) is diagonal.
Indeed a nonzero entry with distinct indices there would enlarge the chosen minor by one row and one column, by the Schur complement.
Moreover \(Y_{I^c,J^c}\) is invertible by the Schur complement of the same block in the invertible \(B\).
Its rows indexed by zero diagonal entries of \(Y_{K_0,K_0}\) are supported on \(I\), so there are at most \(q\) such entries.
One can therefore make a monomial matrix \(M\) agreeing with the nonzero diagonal entries of that block, assigning its remaining rows in \(K_0\) to distinct columns in \(I\), and completing arbitrarily.
The support of \(Y-M\) lies in the union of rows \(I\cup J\) and columns \(I\).
Hence
\[
                  \operatorname{rank}(A-PM)
                   \le q+3q\le64h(A).
\]

Conversely, if \(A-M_1\) has rank \(d(A)\) for a monomial matrix \(M_1\) with permutation \(\pi_1\), every nonzero minor counted for \(S\) uses at most \(d(A)\) rows outside \(\pi_1(S)\).
This is because the rank on those outside rows is bounded by the perturbation rank.
The symmetric difference from \(\pi_1(S)\) determines the chosen rows and has size at most \(2d(A)\).
This gives the second inequality in (1).
If \(d(A)=o(n)\), the logarithm of its right side is \(o(n)\).
Indeed for \(0<x<1\) the sum is bounded by \(x^{-2d(A)}(1+x)^n\), and one first takes the normalized upper limit for fixed \(x\), then lets \(x\) decrease to zero.
Finally
\[
       h(A)\le\log_2\left(2^{-n}\sum_S b_A(S)\right)
                   \le \log_2\max_S b_A(S)
\]
by concavity.
The total count is \(\sum_S b_A(S)\).
This proves all equivalences, including for bounded dimensions along an ultrafilter.

## From monomial matrices to permutations

Replace each generator representative by a monomial matrix using (1).
The error in normalized rank tends to zero, also for the projective distance.
Rank distance is invariant under left and right multiplication by invertible matrices and under taking inverses, and the same holds after passing to scalar classes.
Thus these changes preserve all fixed word tests.

For the resulting matrices we give the permutation construction explicitly, allowing arbitrary fields and phases of infinite order.
Fix finitely many generators, a finite word test and a coordinate \(n\).
The multiplicative subgroup \(C\le F^\times\) generated by the nonzero entries of these matrices is finitely generated abelian.
Choose a homomorphism \(a:C\to Q\) to a finite group separating all distinct entries on fixed columns of the tested words, including the scalar one in the list of values to be separated.
Such a quotient exists by [Hungerford, Theorems II.1.4 and II.1.6](../literature/pdf/Hun74.pdf#page=99).
Indeed write the group as a quotient of a finite-rank free abelian group, diagonalize the subgroup there, and reduce the free coordinates modulo a sufficiently large integer while retaining the finite factors.

Write \(M e_i=c_i e_{\pi(i)}\).
For the ordinary distance take the permutation of \([n]\times Q\) defined by
\[
                           (i,u)\longmapsto(\pi(i),a(c_i)u).
\]
It respects multiplication of all monomial matrices with entries in \(C\) at their nonzero positions.
For a tested word value \(M\) let \(p_z\) be the fraction of all columns fixed by \(\pi\) with entry \(z\).
The moved fraction is \(1-p_1\).
Putting \(r_z=\operatorname{rank}(M-zI)/n\) we have
\[
                         r_z\le 1-p_z\le 2r_z
                         \qquad(z\in F^\times).
                         \tag{8}
\]
Indeed each cycle of length \(k\ge2\) contributes at least \(k-1\) to the rank, since any eigenvector on it is determined by one entry.
Each mismatched fixed column contributes one.

For the projective distance use \([n]^2\times Q\) and the permutation
\[
               (i,j,u)\longmapsto
                 (\pi(i),\pi(j),a(c_i c_j^{-1})u).
\]
This respects multiplication and is unchanged by a common scalar in \(C\).
At a tested word its fixed fraction is \(\sum_z p_z^2\), since the ratio test is exact on its fixed columns.
Put \(p=\max_z p_z\) and \(r_*=\inf_{z\in F^\times}r_z\).
Since \(p^2\le\sum_z p_z^2\le p\), (8) gives
\[
                 r_*\le1-p\le 1-\sum_z p_z^2
                         \le 2(1-p)\le4r_* .
                         \tag{9}
\]
In particular a word projectively far from the identity is detected by these permutations even if its permutation of single columns is trivial.

Given finitely many tests in the image group, use words for their representatives and products.
Every trivial word has moved fraction tending to zero, and each required nontrivial word has a positive lower bound on its moved fraction on an ultrafilter set.
Cartesian powers and the choice of a common coordinate, as in [C658](../claims/Yin_C_A0658_v1.md#sofic-images-and-the-common-involution), give the tests for soficity.
This proves the group assertions in one direction.
Conversely sofic approximations by permutation matrices work over every field with \(h=0\).
The normalized rank distance of a permutation matrix to any scalar is at least half the moved fraction by the cycle estimate, and the distance to the identity is at most that fraction.
Passing to an ultrafilter containing the tails of the finite tests gives the ordinary and projective embeddings.

## Arithmetic estimates

### Minor counts and products

For a fixed column set \(S\) of size \(k\) and a complex embedding \(\sigma\), Cauchy–Binet gives
\[
   \sum_{|I|=k}|\sigma(\det A_{I,S})|^2
     =\left\|\bigwedge^k(\sigma A)e_S\right\|^2
     \le \prod_{j=1}^k s_j(\sigma A)^2.
\]
Here \(e_S\) is the wedge of the chosen unit vectors in increasing order.
The exterior power has the minors as entries by multilinearity, and its norm is the product on the right before squaring by singular value decomposition in the two orthonormal bases.
Compare [the Cauchy–Binet calculation in C606](../claims/Yin_C_A0606_v1.md#why-the-strict-tests-are-exact-on-locally-finite-p-groups).
For every nonzero minor \(\Delta\), taking the norm of the nonzero algebraic integer \(u\Delta\) gives
\[
                   \mathbb E_\sigma\log|\sigma\Delta|\ge-D_0(A)
\]
using a minimizing \(u\) in (2).
For an invertible matrix there are \(b_A(S)\) positive terms on the left of the squared norm identity at each embedding.
The arithmetic-geometric mean inequality on just those terms, followed by averaging logarithms over \(\sigma\), gives
\[
                  \log b_A(S)-2D_0(A)\le 2L(A).
\]
This proves (3) by (1).

At each embedding the sum of the positive logarithms of singular values is the logarithm of the maximum of the exterior-power norms, including degree zero.
This gives \(L(AB)\le L(A)+L(B)\).
Since each minor of \(AB\) is a sum of products of minors of \(A,B\), multiplying the two clearing integers gives \(D_0(AB)\le D_0(A)+D_0(B)\).
For invertible \(A\),
\[
 \begin{split}
   L(A^{-1})&=L(A)-\mathbb E_\sigma\log|\sigma(\det A)|,\\
   D_0(A^{-1})&\le D_0(A)+\mathbb E_\sigma\log|\sigma(\det A)|.
 \end{split}
\]
Indeed singular values invert in reverse order.
For the second inequality use \(u\det A\), since a minor of \(A^{-1}\) times \(\det A\) is up to sign the complementary minor of \(A\) with interchanged indices.
This last identity follows by permuting the relevant rows and columns to the front, then using the inverse of the Schur complement of the complementary block.
If that block is singular, add a formal indeterminate times its identity and specialize the resulting rational identity at zero, where the full determinant is nonzero.
Applying the sum inequality to the inverse also gives the reverse inequality for \(H\).
This proves all assertions about (2)–(3).

### From a small error in singular values to a rank estimate

Fix an invertible \(A\), a nonempty set \(\Sigma\) of embeddings of relative size \(c\), and \(0<\delta<1\).
Write
\[
   r=\operatorname{rank}(A-I)/n,\qquad
   \varepsilon=\mathbb E_{\sigma\in\Sigma}\,
          n^{-1}\#\{i:s_i(\sigma A-I)>\delta\}.
\]
Then
\[
      c(r-\varepsilon)\log(2/\delta)\le H(A)+r\log 2 .
      \tag{10}
\]
Every minor of \(A-I\) is an integral linear combination of minors of \(A\) by expansion, including the empty one.
Choose a nonzero minor of size \(nr\) of \(A-I\).
The logarithm of its modulus at \(\sigma\) is bounded above by the sum of the logarithms of all \(nr\) positive singular values there.
Their number is unchanged at every embedding.
The mean of that sum is therefore at least \(-D_0(A)\).
For the upper bound use \(s_i(\sigma A-I)\le s_i(\sigma A)+1\), by restricting to the orthogonal complement of the first \(i-1\) right singular vectors of \(\sigma A\).
Each of the \(nr\) summands is at most \(\log2+\log^+s_i(\sigma A)\).
On the selected embeddings each positive singular value at most \(\delta\) improves this upper bound by at least \(\log(2/\delta)\).
Combining gives (10), also when \(r=0\).

In particular for \(H(A)\to0\) and \(c\) bounded below by \(c_0>0\), it suffices to have \(\varepsilon\to0\) at a single fixed threshold with \(c_0\log(2/\delta)>\log2\) to deduce \(r\to0\).
For \(c=1\) any fixed \(\delta<1\) suffices.
For a word of length \(\ell\) in invertible generators and inverses one may replace \(H(A)\) in (10) by \(\ell\) times the maximum over the generators.
The set of embeddings can depend on the word.

### Scalar multiples in the error test

A version of (10) handles projective relators even when the comparison scalars depend on the embedding and do not belong to the number field.
Let \(\mathcal A=A\otimes(A^{-1})^{\mathsf T}\), the matrix of conjugation on the space of matrices in matrix-unit coordinates.
Then \(H(\mathcal A)\le2H(A)\).
Indeed \(A\otimes I\) is a direct sum of \(n\) copies up to permutations of the coordinates, so \(L\) is multiplied by \(n\) and \(D_0\) is at most multiplied by \(n\).
For the latter use \(u^n\) since any nonzero minor is a product of minors on the summands.
Transposition preserves (2), and the same comparison applies to the other tensor factor.

Suppose \(s_i(\sigma A/z_\sigma-I)\le\delta<1\) except on a fraction \(b_\sigma\) of the indices for each \(\sigma\in\Sigma\), with \(z_\sigma\in\mathbb C^\times\).
By singular value decomposition one can write \(\sigma A/z_\sigma=Y+E\) with \(\|Y-I\|\le\delta\) in operator norm and \(\operatorname{rank} E\le n b_\sigma\).
Both matrices \(Y\) and \(Y+E\) are invertible, and their inverses differ by the same rank.
Their conjugation matrices differ by rank at most \(2n^2 b_\sigma\) by expanding the two tensor factors.
The conjugation by \(Y\) has operator norm distance at most \(2\delta/(1-\delta)\) from the identity on the Hilbert–Schmidt space.
This follows by writing its difference from the identity at \(X\) as \(((Y-I)X-X(Y-I))Y^{-1}\).
Thus for \(\delta<1/3\), (10) applies to \(\mathcal A\) with threshold \(2\delta/(1-\delta)\) and with an exceptional fraction at most \(2\mathbb E_{\Sigma} b_\sigma\).

To compare ranks, set \(r_{\rm alg}=\inf_{z\in\overline K^\times}\operatorname{rank}(A-zI)/n\).
Then
\[
   r_{\rm alg}\le\operatorname{rank}(\mathcal A-I)/n^2
                        \le2r_{\rm alg},\qquad
   \inf_{z\in K^\times}\operatorname{rank}(A-zI)/n\le2r_{\rm alg}.
   \tag{11}
\]
The upper bound on the conjugation rank follows by comparison with a scalar and the tensor expansion.
For the lower bound work over an algebraic closure and put \(b_{\lambda,l}\) equal to the number of Jordan blocks at eigenvalue \(\lambda\) of length at least \(l\).
The dimension of the commuting matrices is \(\sum_{\lambda,l} b_{\lambda,l}^2\), as in [Jaikin-Zapirain, Proposition 9.7 and Corollary 9.8](../literature/pdf/JZ19.pdf#page=63).
Indeed an intertwiner between blocks of different eigenvalues is zero by the generalized eigenspaces.
For blocks of sizes \(a,b\) at the same eigenvalue the image of a cyclic vector is arbitrary in a kernel of dimension \(\min(a,b)\) for the corresponding nilpotent power.
Summing gives the displayed dimension, at most
\(n\max_\lambda b_{\lambda,1}=n^2(1-r_{\rm alg})\).
Finally if this maximum is greater than \(n/2\), the maximizing eigenvalue belongs to \(K\), since distinct conjugates have equal eigenspace dimensions.
Otherwise \(2r_{\rm alg}\ge1\).
This proves (11).

## Traces of words over arbitrary number fields

Let \(P\) be generated by \(g_1,\ldots,g_s\) and let \(\tau\) be a normalized positive definite class function on \(P\).
For a sequence of number fields \(K_j\), sizes \(n_j\) and matrices \(A_{j,i}\in M_{n_j}(K_j)\), assume that
\[
  \mathbb E_{\sigma\in\Sigma_j}\operatorname{tr}_{n_j}
        w(\sigma A_{j,1},\ldots,\sigma A_{j,s})
                \longrightarrow \tau(w(g_1,\ldots,g_s))
                \qquad\text{for all words }w
                \tag{12}
\]
where \(\operatorname{tr}_n=\operatorname{Tr}/n\) and \(\Sigma_j\) are sets of embeddings of relative size bounded below by a positive constant.
Allow letters and their formal adjoints in any order, with no free reduction before evaluation on matrices.
The adjoint is taken **after** applying \(\sigma\), while on \(P\) the formal adjoint denotes the inverse.
In particular no commutation of embeddings with complex conjugation is assumed.
Singular generating matrices are allowed.

Suppose \(H(A_{j,i})\to0\) for each \(i\).
An alternative sufficient hypothesis for this condition under (12) is
\[
  D_0(A_{j,i})/n_j\to0,\qquad
  \limsup_j\mathbb E_{\sigma}\operatorname{tr}_{n_j}
       ((\sigma A_{j,i})^*\sigma A_{j,i})\le1
       \qquad(1\le i\le s),
       \tag{13}
\]
where this last mean uses **all** embeddings.
Then the quotient of \(P\) by \(\{g:\tau(g)=1\}\) is sofic.
In particular the regular trace in (12) forces \(P\) sofic.
Conversely sofic permutations give (12)–(13) for the regular trace with \(K_j=\mathbb Q\).

### Recovering rank separation

We give details using a slightly weaker hypothesis than (12).
For complex matrix families indexed by \(j,\sigma\), write \(X\sim Y\) if, for every \(\delta>0\), the mean over \(\Sigma_j\) of the fraction of singular values of \(X-Y\) greater than \(\delta\) tends to zero.
Equivalently at each fixed \(\delta\) the difference is a sum of a matrix of norm at most \(\delta\) and one of mean normalized rank tending to zero, by singular value decomposition and restriction to the kernel of the latter.
This relation is transitive, is preserved by adjoints, and allows products of any fixed number of factors each equivalent to a unitary.
Indeed expanding the product, terms with an exceptional rank factor have vanishing mean normalized rank altogether.
The other terms differ from the product of the unitaries by norm at most \((1+\delta)^\ell-1\) for \(\ell\) factors.
For invertible \(X\sim U\) with \(U\) unitary, also \(X^{-1}\sim U^*\).
For \(0<\delta<1\) first invert the norm perturbation of \(U\), changing the inverse by at most \(\delta/(1-\delta)\), then use invariance of rank distance under inversion.

It suffices that there be unitary matrices \(U_{j,i,\sigma}\) with
\[
   \sigma A_{j,i}\sim U_{j,i,\sigma},\qquad
   \mathbb E_{\sigma\in\Sigma_j}\operatorname{tr}_{n_j}
            w(U_{j,1,\sigma},\ldots,U_{j,s,\sigma})
             \longrightarrow \tau(w(g_1,\ldots,g_s)).
   \tag{14}
\]
Indeed (12) implies (14).
Apply (12) to the expansion of the normalized squared Hilbert–Schmidt norm of each Gram matrix minus the identity.
Its mean tends to zero.
The unitary obtained by replacing all singular values of \(\sigma A_{j,i}\) by one is therefore equivalent to that matrix since \(|x-1|\le |x^2-1|\) for \(x\ge0\).
The word evaluations are equivalent by the product argument, and (12) gives bounded mean normalized squared Hilbert–Schmidt norms of the original word evaluations by testing \(w^*w\).
Consequently their traces have the same limits as on the unitaries.
To check this, for an equivalent difference of bounded mean squared norm, bound the absolute normalized trace by the mean singular value.
The part at most \(\delta\) contributes at most \(\delta\), and Cauchy–Schwarz bounds the rest by the square root of its vanishing mean proportion times a bounded root mean square.

In (14) the common rank \(k\) of all embeddings of a given \(A=A_{j,i}\) satisfies \(k/n\to1\), writing \(n=n_j\).
This follows from the kernel dimension and equivalence to a unitary.
To verify the sufficient condition (13), take a nonzero minor of size \(k\) as in the proof of (10).
It gives
\[
          \mathbb E_\sigma\sum_{l\le k}\log s_l(\sigma A)\ge-D_0(A).
\]
Since \((x-1)^2\le x^2-1-2\log x\) for \(x>0\), the mean of \(n^{-1}\sum_{l\le k}(s_l(\sigma A)-1)^2\) is at most
\(\mathbb E_\sigma\operatorname{tr}_n((\sigma A)^*\sigma A)-k/n+2D_0(A)/n\).
This tends to zero by (13) and nonnegativity.
Using \(\log^+x\le |x-1|\) gives \(L(A)/n\to0\).

Replace \(A\) by an invertible matrix \(B\) keeping a nonsingular \(k\)-row, \(k\)-column submatrix, zeroing both off-diagonal rectangles in the corresponding decomposition, and using a permutation matrix between the complementary coordinates.
This changes rank by at most \(2(n-k)\) in the sense that \(\operatorname{rank}(A-B)\le2(n-k)\).
Each minor of \(B\) is zero or a signed minor of \(A\), and the singular values of the preserved submatrix are bounded term by term by those of \(A\) by compression.
Thus \(H(B)\le H(A)\).
For the word value \(B_w\) use the repaired matrices and their algebraic inverses.
By (14), \(\sigma B_w\sim w(U)\) on the selected embeddings.
If \(\tau(w(g))=1\), the mean squared normalized distance of \(w(U)\) to the identity tends to zero, so (10) gives \(\operatorname{rank}(B_w-I)/n\to0\).

Conversely, for any fixed \(0<\delta<1\) the fraction of singular values of \(w(U)-I\) above \(\delta\) is at most
\(\operatorname{rank}(B_w-I)/n\) plus the fraction above \(\delta\) for \(w(U)-\sigma B_w\).
This follows by intersecting the kernel of \(\sigma B_w-I\) with the subspace on which the latter difference has norm at most \(\delta\).
The mean of the second fraction tends to zero, and every singular value of the unitary difference from the identity is at most two.
Hence
\[
   2-2\operatorname{Re}\tau(w(g))
       \le \delta^2+4\liminf_j\operatorname{rank}(B_w-I)/n .
\]
Letting \(\delta\) decrease to zero gives positive separation exactly when \(\tau(w(g))\ne1\), since a normalized positive definite function has modulus at most one.
Passing to the rank ultraproduct gives a homomorphism on \(P\) with the asserted kernel, in particular showing directly that it is normal.
Now (3) and [the permutation construction](#from-monomial-matrices-to-permutations) prove the claim.

The control needed for separation is substantive.
For \(n\ge2\) the diagonal matrix with \(n-1\) entries one and remaining entry \(1-n\) has normalized trace zero and \(H\to0\), while its normalized rank distance from the identity tends to zero.
A single unbounded trace test cannot replace the word hypotheses.

### Coefficients in a sofic group ring

Under (12)–(13) one may in particular take integral coefficients in \(\mathcal O_{K_j} Q_j\) for a sofic group \(Q_j\), with \(D_0\) unnecessary in this formulation.
Use the normalized matrix trace paired with the regular group trace, and take adjoints also on the group labels.
For each fixed \(j\) and a finite list of tests replace the finitely many group labels by permutation matrices from a common sofic approximation of \(Q_j\), using adjoints of the substituted matrices in the adjoint letters.
The errors in all specified traces can be made arbitrarily small at all the finitely many embeddings simultaneously.
Indeed the resulting traces are finite linear combinations of normalized traces of permutation words converging to the identity bits of the original labels multiplied in order.
This is the [coefficient substitution in C559](../claims/Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions).
Take accuracy \(1/j\) for increasing finite lists including the generator second moments at all embeddings.
The resulting ordinary matrices have algebraic integer entries, so \(D_0=0\) and the result just proved applies.
In particular one can keep a prescribed sofic group acting by exact group-ring coefficients in the initial models.

## Encoding the tuple in one nilpotent matrix

There is a single matrix for which a simultaneous approximation of all moments in that matrix and its adjoint already forces the same conclusion.
This reduction allows arbitrary number fields, without assuming that the embeddings commute with conjugation.

Use the same \(P,g_1,\ldots,g_s,\tau\), with \(s\ge1\).
Set \(m=s+2\) and
\[
            X=\sum_{i=1}^{m-1} E_{i,i+1}
                   +\sum_{i=3}^{m} E_{1i}\,g_{i-2}
                \ \in M_m(\mathbb ZP).
                \tag{15}
\]
It satisfies \(X^m=0\) and \(X^{m-1}=E_{1m}\), by the strictly increasing index paths.
Suppose matrices \(A_j\in M_{n_j}(\mathcal O_{K_j})\) have
\[
      \mathbb E_\sigma\operatorname{tr}_{n_j}
          w(\sigma A_j,(\sigma A_j)^*)
           \longrightarrow
           (\operatorname{tr}_m\otimes\tau)w(X,X^*)
           \quad\text{for every word in two letters}.
           \tag{16}
\]
The mean uses all embeddings.
Then \(P/\{g:\tau(g)=1\}\) is sofic.
The same is true with \(\mathcal O_{K_j} Q_j\) as coefficients for arbitrary sofic \(Q_j\), by the preceding finite substitution argument applied directly to (16).
No nilpotence assumption on the approximating matrices is needed.

### Recovering coordinate projections

We first justify two facts about simultaneous moment convergence.
Use normalized matrix traces averaged over all embeddings.
If each of several matrix families has bounded means of every positive even power of its singular values, then the same holds for any fixed sum or product of these families and their adjoints.
A family of this kind with mean squared singular value tending to zero can be dropped from a sum in any joint moment.
For the product assertion, write \(s_l\) in decreasing order.
One has
\[
                   s_{2l-1}(UV)\le s_l(U)s_l(V)
                   \qquad(2l-1\le n).
\]
Indeed require the input to be in the subspace of codimension \(l-1\) giving the bound for \(V\), and its image to lie in the corresponding subspace for \(U\), imposing at most another \(l-1\) conditions.
The same intersection argument gives \(s_{2l-1}(U+V)\le s_l(U)+s_l(V)\).
Bounding successive pairs of singular values and applying Cauchy–Schwarz proves the boundedness assertions by iteration.
For the replacement in a moment, telescope one factor at a time, rotate the trace to the difference and use trace Cauchy–Schwarz with the bounded second moment of the remaining product.

Suppose \(T_j\) has algebraic integer entries and the means of the first and second normalized trace moments of \((\sigma T_j)(\sigma T_j)^*\) both tend to \(\alpha>0\).
Let \(R_j,C_j\) be the coordinate projections on the nonempty rows and columns of \(T_j\), meaning those containing at least one nonzero entry.
These are independent of \(\sigma\).
Each nonzero entry contributes at least one to the mean squared Frobenius norm by the arithmetic-geometric mean inequality for its conjugates and the integral norm.
So \(T_j\) has at most \((\alpha+o(1))n_j\) nonzero entries.
Its rank is at least \((\alpha-o(1))n_j\), by Cauchy–Schwarz applied to the positive squared singular values with the same rank at all embeddings.
Both projections therefore have normalized rank tending to \(\alpha\).
For \(Z=(\sigma T_j)(\sigma T_j)^*\) the mean normalized squared Hilbert–Schmidt distance to \(R_j\) is
\[
                     \mathbb E_\sigma\operatorname{tr}_{n_j}(Z^2-2Z+R_j)
                               \longrightarrow0 ,
\]
using \(R_j Z=Z\).
The corresponding Gram matrix is close in the same sense to \(C_j\).
This gives actual coordinate projections, so subsequent algebraic operations with them can be made before applying an embedding.

### Extracting square matrices

Suppress the sequence index for the moment.
Apply the projection argument first to \(T=A^{m-1}\).
In (15) the corresponding product with its adjoint is \(E_{11}\), and the reverse product is \(E_{mm}\).
We obtain coordinate projections \(P_1,P_m\) with joint moments together with \(A\) and its adjoint converging to those of \(E_{11},E_{mm},X,X^*\), by the replacement argument.
For \(i=m,m-1,\ldots,3\) apply the same procedure to the integral matrix
\[
                        (I-P_1)A P_i .
\]
Its limiting expression is \(E_{i-1,i}\), so the row projection gives the next \(P_{i-1}\) with joint moment convergence.
In each case \(\alpha=1/m\).
The product of two different recovered projections has normalized trace tending to zero.
As the projections are coordinate projections, we may delete all overlaps and then truncate each set to the common minimum size \(q\).
This changes them on \(o(n)\) coordinates, preserving joint moments, and \(q/n\to1/m\).

Define maps from the range of \(P_i\) to the range of \(P_1\) for \(3\le i\le m\) by
\[
    V_i=P_1 A P_i,\qquad
    T_i=(P_1 A P_2)(P_2 A P_3)\cdots(P_{i-1} A P_i).
\]
Use the coordinate bases to regard them as \(q\)-square matrices over the same ring of algebraic integers.
Their limiting expressions in the original matrix size are respectively \(E_{1i}g_{i-2}\) and \(E_{1i}\).
Thus after compression the normalized first and second Gram moments of each tend to one.
Indeed the trace of any positive power of its Gram matrix is multiplied by \(n/q\) under compression from normalized size \(n\) to normalized size \(q\).
Similarly the joint moments of the \(V_i T_i^*\) on the first range tend to those of the \(g_{i-2}\) with trace \(\tau\).
In this statement and the next, stars in the models always follow the embedding.

For each of \(V_i,T_i\), the rank is \(q-o(q)\) and its embedded matrices are equivalent in the sense of (14) to unitaries, by the Gram moments.
The estimate in the proof of (13) gives \(H\to0\), since the entries are integral.
Repair both to invertibles \(\widetilde V_i,\widetilde T_i\) by the compression and permutation argument above.
Then
\[
                     B_{i-2}=\widetilde V_i\widetilde T_i^{-1}
                     \quad\text{satisfies}\quad H(B_{i-2})\to0 .
\]
The embedding of this product is equivalent to the product of the chosen unitary approximations to \(V_i,T_i\) with the second inverted.
Those unitary products have the required limiting word traces, since the original products with adjoints converge in moments and the trace comparison in (14) applies.
Thus (14) for the \(B_{i-2}\) proves the assertion.
Working with the inverse in this last step is essential for using a common algebraic matrix before all embeddings.

## Application to the dyadic groups

For the group \(K\) of [C659](../claims/Yin_C_A0659_v1.md#a-finitely-presented-hyperlinear-example), the common kernel of all homomorphisms to sofic groups is the central subgroup \(A=\mathbb Z[1/2]/\mathbb Z\).
The same holds for the other [dyadic group in C659](../claims/Yin_C_A0659_v1.md#a-concrete-starting-group).
Hence none of (12) with \(H\to0\), (12)–(13) over sofic coefficient groups, or (16) can hold for either regular trace or either trace normalized on the summand \((1-j)/2\) of the central involution.
Indeed these traces take the values zero and minus one respectively at \(j\), which would survive in the resulting sofic quotient.

More generally, write \(K=U\rtimes L\) using the last column \(U=A\oplus\mathbb Z[1/2]^6\) and take \(N_r=U^r\rtimes L\) with \(L\) acting diagonally on the columns.
Every homomorphism from \(N_r\) to a sofic group kills \(A^r\) by restriction to the \(r\) copies of \(K\).
Therefore any trace in (12) or (16) under the indicated hypotheses equals one on all of \(A^r\).
Among averages of characters of \(A^r\) extended by zero off \(A^r\), this permits only concentration on the trivial character.
Indeed the characters must take value one almost surely at each element separately by the real part, and \(A^r\) is countable.
This includes the case of integral matrices with exact group-ring coefficients in \(L\), since \(L\) is residually finite by odd reductions of its entries.

The test (16) requires all mixed words in the single matrix and its adjoint.
Individual singular-value laws of its powers would give no such obstruction.
In fact for \(1\le k<m\), \(X^k\) has entries \(E_{i,i+k}\) with coefficient one, and additional entries only in row one at columns \(j>k+1\), with coefficients \(g_{j-k-1}\).
This follows because a step longer than one can only occur at the first row.
Right multiplication by a diagonal unitary cancels those additional coefficients one column at a time.
Left multiplication by a diagonal unitary, trivial in the first position, restores the unit entries in the remaining rows.
The singular-value law of each \(X^k\) is thus the same as for the trivial group.
These observations do not decide the integral determinant bound.

## How small a proportion of Galois embeddings suffices

For [S34](../strategies/Yin_S_A0034.md#finite-images-and-galois-averages) we give the sharp order in the proportion of selected embeddings for the finite-image models of [C658, (16)](../claims/Yin_C_A0658_v1.md#consequences-for-approximations).
Put
\[
           \ell(c)=1+\log(1+\log(1/c)),\qquad
           a(c)=c/\ell(c)\qquad(0<c\le1).
\]
For a finite-image unitary representation \(\rho:F_s\to U(n)\) of the free group of rank \(s\ge1\), take the cyclotomic field of order \(|\operatorname{im}\rho|\).
The normalized traces belong to it by the orders of the eigenvalues.
For a set of embeddings of relative size at least \(c\), let \(b(w)\) be their uniform average applied to \(\operatorname{tr}_n\rho(w)\).
Then
\[
    \tfrac14 e^{-32}a(c)^2\,r(w)
          \le 1-\operatorname{Re} b(w)\le2r(w),\qquad
    r(w)=n^{-1}\operatorname{rank}(\rho(w)-I).
    \tag{17}
\]
The following distinction holds for **every** prescribed sequence \(c_j\to0\) in \((0,1]\).

Fix a surjection \(\pi:F_s\to P\) and require finite-image representations and sets of embeddings of relative sizes at least \(c_j\), with
\(b_j(w)\to\mathbf1_{\ker\pi}(w)\) for every fixed \(w\).

1. If one also requires \(1-\operatorname{Re}b_j(w)=o(a(c_j)^2)\) for each fixed \(w\in\ker\pi\), these models exist exactly for sofic \(P\).
2. If the additional requirement is \(1-\operatorname{Re}b_j(w)=O_w(a(c_j)^2)\) for each fixed \(w\in\ker\pi\), these models exist exactly for \(P\) embeddable in a Hilbert–Schmidt metric ultraproduct of finite unitary subgroups.
   The relative sizes in the constructed models can lie between \(c_j\) and \(2c_j\) eventually.

The constants in the second condition can depend on the individual word.
The two classes differ by [the nonsofic group and its finite monomial models in C467](../claims/Yin_C_A0467_v1.md#selected-characters).
For a finite presentation the small error requirement in either part need only be imposed on its defining relators.
Indeed by taking direct sums of the conjugate representations as below, \(\sqrt{2-2\operatorname{Re} b_j(w)}\) is a bi-invariant length, so a fixed product of conjugates of relators and inverses has the corresponding bound.

### Counting the conjugates close to one

For a root of unity \(\xi\ne1\) of order \(m\), its conjugates occur uniformly among the primitive roots of order \(m\).
This follows from [Hungerford, Proposition V.8.3, pp. 299–300](../literature/pdf/Hun74.pdf#page=325), as in [C636](../claims/Yin_C_A0636_v1.md#proof-of-cm-field-and-cyclotomic-s-unitary-complexity-lower-bounds).
Restriction from a cyclotomic field whose order is a multiple of \(m\) is uniform by the surjection of the residue unit groups.
To see the surjection, lift the given unit at the prime powers dividing \(m\) and require residue one at each new prime.

We give an elementary upper estimate for \(m/\varphi(m)\).
For \(x\ge2\) and \(s=1+1/\log x\),
\[
 \prod_{p\le x}(1-1/p)^{-1}
          \le e^4\prod_{p\le x}(1-p^{-s})^{-1}
          \le e^4(1+\log x),
 \tag{18}
\]
where products are over primes.
In fact the logarithm of the ratio of the two products is at most \((s-1)\sum_{p\le x}\log p/(p-1)\) by integration.
For \(N=\lfloor x\rfloor\) we have
\(\sum_{p\le x}\lfloor N/p\rfloor\log p\le\log(N!)\) by counting the multiples of each prime.
Using \(\lfloor N/p\rfloor\ge N/(2p)\) bounds \(\sum_{p\le x}\log p/(p-1)\) by \(4\log x\).
The second product in (18) is at most \(\sum_{j\ge1}j^{-s}\le1+1/(s-1)\) by geometric expansion and integration.

Take \(x=\max(2,\log m)\).
There are at most \(\log m/\log x\) prime divisors above \(x\), each contributing at most \(2/x\) to the logarithm of the product.
Counting coprime residues by inclusion and exclusion therefore gives
\[
                   m/\varphi(m)=\prod_{p\mid m}(1-1/p)^{-1}
                                   \le e^8\ell(1/m).
                   \tag{19}
\]
For \(0<\delta\le1/2\), the proportion of primitive roots within distance \(\delta\) of one is at most
\[
                                      e^{11}\delta\ell(\delta).
                                      \tag{20}
\]
Indeed \(2\sin(\pi y)\ge4y\) on \(0\le y\le1/2\), so the residue must be within \(\delta m/4\) of one of the two endpoints \(0,m\).
If \(m\le\delta^{-2}\), counting all positive distances gives at most \(\delta m/2\) residues and (19) proves (20), since \(\ell(\delta^2)\le2\ell(\delta)\).
If \(m>\delta^{-2}\), inclusion and exclusion at the two ends gives at most
\(\delta\varphi(m)/2+4\sqrt m\) coprime residues.
Indeed each divisor contributes at most one rounding error per endpoint, and the number of divisors is at most \(2\sqrt m\) by pairing.
Now \(\ell(1/m)/\sqrt m\le\delta\ell(\delta^2)\), since \((1+\log(1+y))e^{-y/2}\) decreases for \(y\ge1\).
This proves (20) also in this case.

Set \(\delta=e^{-16}a(c)\).
Then \(\ell(\delta)\le4\ell(c)\), by substitution and \(\log\ell(c)\le\log(1/c)\).
Thus (20) is less than \(c/2\).
At least half the selected embeddings have \(|1-\sigma(\xi)|\ge\delta\) for each nontrivial eigenvalue separately.
Sum \(1-\operatorname{Re}\sigma(\xi)=|1-\sigma(\xi)|^2/2\) over eigenvalues and average over the selection to obtain (17).

### The two rates of convergence

Under the first error hypothesis, (17) gives normalized rank tending to zero on all relators.
On the other words the upper bound in (17) and trace convergence give positive separation.
The rank comparison for finite linear groups in [C658](../claims/Yin_C_A0658_v1.md#consequences-for-approximations) proves soficity.
Conversely sofic permutation models have rational trace, unchanged by all embeddings, and at stage \(j\) one can make the errors on increasing finite tests at most \(a(c_j)^2/j\).

For necessity in the second assertion, any such \(b_j\) is the normalized trace of a finite-image unitary representation.
Extend each selected field embedding to the field generated by the entries of the finite image.
One can keep a transcendence basis over the cyclotomic field fixed, then extend over the remaining finite algebraic extension by successive choices of roots in \(\mathbb C\).
The resulting entries still obey the multiplication table and the representation can be made unitary by averaging an inner product over the finite group.
The direct sum over the embeddings has precisely the desired trace and still has finite image.
Consequently the trace convergence by itself gives the required Hilbert–Schmidt embedding.

For the converse take finite-image monomial models of \(F_s\) approaching the regular trace pulled back through \(\pi\), by [C658, (12)](../claims/Yin_C_A0658_v1.md#a-representation-preserving-both-distances).
We first choose a phase denominator \(q\) for a prescribed small \(c\).
Put \(T=\log(1/c)\ge16\), \(x=\sqrt T\), and start with the product of all primes at most \(x\).
Its logarithm is at most \(x\log x\le T\).
Multiply it by the largest power of two for which the resulting \(q\) still satisfies \(\varphi(q)\le1/c\).
As the product already includes two,
\[
           c\le1/\varphi(q)<2c,\qquad
           q/\varphi(q)\ge\sum_{1\le k\le x}1/k
                   \ge\log x\ge\ell(c)/4.
                   \tag{21}
\]
The sum is bounded by the prime product since every integer up to \(x\) uses only the included primes.
In particular \(q^{-1}\le8a(c)\).
Even a single primitive \(q\)-th root under the identity embedding, of relative size \(1/\varphi(q)\), shows that the order of the coefficient of \(r(w)\) in (17) cannot be improved up to absolute factors.

Use (21) with \(c=c_j\) at all sufficiently late stages.
After choosing \(q\) choose a monomial model accurate to \(1/q\) in normalized Hilbert–Schmidt distance from the identity on the tested relators, and to \(1/q\) in normalized trace on the tested nonidentities.
Round each nonzero entry of each generator to a nearest \(q\)-th root of unity.
The change in operator norm is at most \(4/q\), by the half-angle spacing and monomiality.
The change on any word of length \(l\) is at most \(4l/q\) by telescoping.
The new generators still generate a finite monomial group.
Take enough repeated copies to have dimension at least \(q^2\), then append one scalar block of dimension one on which the first generator acts by a primitive \(q\)-th root and the others act trivially.
This ensures that \(q\) divides the order of the image, and adds at most \(4/q^2\) to the squared normalized error at any relator.

All word traces lie in \(\mathbb Q(\zeta_q)\).
Choose all embeddings of the cyclotomic field of the image order fixing this subfield, of relative size \(1/\varphi(q)\).
The averaged traces are unchanged.
They converge to the required regular trace on increasing tests, while every fixed relator has \(1-\operatorname{Re} b_j(w)=O_w(q^{-2})=O_w(a(c_j)^2)\).
This proves the second assertion.

## Small selections over arbitrary number fields

There is a related estimate for (10) even when the image need not be finite.
Keep (2) and put
\[
           B(c)=\frac{c^2\ell(c)^3}{\log(e/c)^4},\qquad
           \delta(c)=e^{-16}a(c) .
\]
For \(A\in\operatorname{GL}_n(K)\) and a set \(\Sigma\) of relative size \(c>0\) in the embeddings of \(K\), one has
\[
 \frac{\operatorname{rank}(A-I)}n
       \le 3\,\mathbb E_{\sigma\in\Sigma}\,
          n^{-1}\#\{i:s_i(\sigma A-I)>\delta(c)\}
                    + e^{65}\frac{H(A)}{B(c)} .
                    \tag{22}
\]
Thus even for selections of vanishing relative size the rank conclusion follows if the exceptional proportions tend to zero and \(H(A)=o(B(c))\).
For a fixed word in generators it suffices to impose the latter condition on the generators, by (2)–(3).
In particular, for a free presentation of a group and invertible generator models, suppose each defining relator satisfies the two conditions above, with the height condition imposed on the generators.
If nonidentity words also stay separated in normalized rank, the group is sofic.
For the projective case use (22) on the conjugation matrix and [the comparison in (11)](#scalar-multiples-in-the-error-test).
We claim the sharp scale of the threshold up to absolute factors for \(H=0\) by the rounded examples above.
We do not claim optimal dependence on \(H\).

### Heights of the monomial entries

For an algebraic number \(z\ne0\) of degree \(d_z\), write \(P_z\) for the primitive integral minimal polynomial with positive leading coefficient \(b_z\).
Let
\[
               h_{\rm abs}(z)=\frac{\log b_z}{d_z}
                                  +\mathbb E_\sigma\log^+|\sigma z|
\]
be the absolute logarithmic height, with the mean over the embeddings of any number field containing \(z\).
The conjugates occur with equal multiplicity by separability.
We can use in (3) a monomial matrix \(M\) with nonzero entries \(z_1,\ldots,z_n\) satisfying
\[
                         \sum_i h_{\rm abs}(z_i)\le nH(A).
                         \tag{23}
\]
Use the construction in [the proof of (1)](#off-diagonal-ranks), taking all freely chosen nonzero entries equal to one.
The other entries are nonzero diagonal entries of the Schur complement on \(K_0\).
Let \(p=\det B_{I,J}\) be the pivot there, taking \(p=1\) if its size is zero.
For every subset of these entries the product times \(p\) is a signed minor of \(A\).
Indeed adjoin just their indices as further rows and columns in \(B\) and use diagonality on \(K_0\) after eliminating the pivot.
This also accounts for arbitrary subsets of all the \(z_i\), as any extra factors are one.
At each embedding selecting the entries of modulus greater than one gives
\[
                \log|\sigma p|+\sum_i\log^+|\sigma z_i|
                           \le\sum_j\log^+s_j(\sigma A).
\]

For \(u\) in (2) the polynomial \(up\prod_i(X_i-z_i)\) has algebraic integer coefficients by the same minor identities.
Taking the product over embeddings gives an integral polynomial
\[
             N_{K/\mathbb Q}(up)\prod_i
                         (P_{z_i}(X_i)/b_{z_i})^{d/d_{z_i}} .
\]
Its coefficients are rational by the formula and algebraic integers by construction.
The product of the primitive integral polynomials with the indicated powers is primitive, since it is nonzero modulo every prime.
It follows that \(\sum_i(\log b_{z_i})/d_{z_i}\le d^{-1}\log|N_{K/\mathbb Q}(up)|\).
Combining with the archimedean estimate proves (23).
Using a common pivot for all subsets avoids paying its denominator separately for each entry.

### Conjugates of a number of small height

We show that for \(z\ne0,1\),
\[
 h_{\rm abs}(z)\le e^{-64} B(c)
      \quad\Longrightarrow\quad
 \Pr_\sigma\{|1-\sigma z|\le\delta(c)\}<c/2 .
 \tag{24}
\]
Here the probability is over all embeddings.
For roots of unity this was proved in (20).
Otherwise write \(D=d_z\) and \(h=h_{\rm abs}(z)\).
By [Voutier, Theorem, p. 3](../literature/pdf/Vou96--arxiv-v1.pdf#page=3), with [the height on p. 1](../literature/pdf/Vou96--arxiv-v1.pdf#page=1), for \(D\ge3\) one has
\(Dh>\tfrac14(\log\log D/\log D)^3\).
In particular, for all \(D\ge1\),
\[
                  h\ge e^{-16}
                    \frac{\ell(1/D)^3}{D\log(eD)^3}.
                  \tag{25}
\]
For \(D\ge3\) use \(\log\log D\ge\ell(1/D)/100\), checked at 3 and then by differentiation.
In degrees one and two, a leading or absolute constant coefficient at least two gives \(Dh\ge\log 2\).
For a monic polynomial with constant coefficient of modulus one in these degrees, the only nontrivial case is quadratic.
The quadratic formula gives a root of modulus at least \((1+\sqrt5)/2\) unless the roots are roots of unity.

Write \(L_c=\log(e/c)\) and \(D_*=e^{28}L_c/c^2\).
The function of \(D\) on the right of (25) decreases, since \((1+\log u)/u\) decreases for \(u\ge1\).
At \(D_*\) it is at least \(e^{-44}B(c)/32^3\), using \(\log(eD_*)\le32L_c\) and \(\ell(1/D_*)\ge\ell(c)\).
By the hypothesis of (24) we must have
\[
                 D>D_*,\qquad
                 \log(eD)/D\le32e^{-28}c^2<e^{-24}c^2 .
                 \tag{26}
\]

Here is the analytic estimate for these large degrees.
List the conjugates \(\alpha_1,\ldots,\alpha_D\) and put
\(u_i=\alpha_i/\max(1,|\alpha_i|)^2\).
They satisfy
\[
   \frac{|\alpha_i-\alpha_j|}
        {\max(1,|\alpha_i|)\max(1,|\alpha_j|)}
           \le |1-u_i\overline{u_j}|.
\]
For one point inside and one outside the circle this is equality.
For both on the same side use \(|u_i-u_j|\le |1-u_i\overline{u_j}|\) on the disk.
For \(|v|\le1,\ 0<t<1\) we also have \(|1-tv|\ge t|1-v|\) by squaring.
The discriminant \(b_z^{2D-2}\prod_{i<j}(\alpha_i-\alpha_j)^2\) is a nonzero integer.
Indeed the squared Vandermonde product is symmetric integral of degree at most \(2D-2\) in each variable.
In its expression in the elementary symmetric polynomials each monomial uses at most \(2D-2\) factors.
To see this, eliminate a lexicographic leading monomial with descending exponents \(a_1,\ldots,a_D\) by subtracting a multiple of the product of the elementary symmetric polynomials with exponents \(a_i-a_{i+1}\), taking \(a_{D+1}=0\).
This uses \(a_1\) factors and introduces no higher individual degree.
Each elementary symmetric value has denominator dividing \(b_z\), as required.
It follows that
\[
                \sum_{i\ne j}\log|\alpha_i-\alpha_j|
                                   \ge -(2D-2)\log b_z .
\]
Combining these inequalities with the convergent logarithm series gives
\[
 \begin{split}
 E_t&=\sum_{l\ge1}\frac{t^l}{l}
            \left|\frac1D\sum_i u_i^l\right|^2
       =-\frac1{D^2}\sum_{i,j}\log|1-tu_i\overline{u_j}|\\
    &\le 2h-\log t + D^{-1}\log(1/(1-t)).
 \end{split}
 \tag{27}
\]
The last term bounds the diagonal, and in the off-diagonal part each \(\log^+|\alpha_i|\) occurs \(2(D-1)\) times before normalization.

Take \(k=\lfloor\min(\sqrt D,1/(8\delta(c)))\rfloor\) and \(t=1-1/k^2\).
Then \(k\ge e^{12}/c\) by (26), \(-\log t\le2/k^2\), and \(\log(1/(1-t))\le\log D\).
As \(B(c)\le c^2\), (27) gives \(E_t\le4e^{-24}c^2\).
For \(|u|\le1\) put
\[
          F_k(u)=1+2\operatorname{Re}\sum_{l=1}^k
                        (1-l/(k+1))u^l .
\]
This is nonnegative on the disk.
For orthonormal vectors \(e_0,\ldots,e_k\), set \(v_0=e_0\) and \(v_i=u v_{i-1}+\sqrt{1-|u|^2}\,e_i\).
The squared norm of \(\sum_{i=0}^k v_i\) divided by \(k+1\) is \(F_k(u)\).
When \(|1-\alpha_i|\le\delta(c)\), one has \(|1-u_i|\le\delta(c)\) and \(|1-u_i^l|\le l\delta(c)\le1/8\) for \(l\le k\).
Hence \(F_k(u_i)\ge(k+1)/2\).
On the other hand Cauchy–Schwarz gives
\[
          \frac1D\sum_i F_k(u_i)
                 \le 1+2\sqrt{E_t}\left(\sum_{l=1}^k l t^{-l}\right)^{1/2}
                 \le 1+4k\sqrt{E_t},
\]
using \(t^{-k}\le e\).
The desired fraction is at most \(2/(k+1)+8\sqrt{E_t}<c/2\), proving (24).

### Applying the scalar estimate to matrices

Use \(M\) from (23), and write \(b=\operatorname{rank}(A-M)/n\le128H(A)/\log2\).
At every embedding the fraction of singular values of \(\sigma M-I\) above \(\delta(c)\) is at most the corresponding fraction for \(\sigma A-I\) plus \(b\), by restriction to the kernel of the difference.
Let the selected mean for \(\sigma A-I\) be \(\varepsilon\).

For each permutation cycle of \(M\) of length \(l\ge2\), choose \(\lfloor l/2\rfloor\) vertices disjoint from their images, by taking alternate vertices and dropping the last if necessary.
On the span of their coordinate vectors, \(\sigma M\) has range orthogonal to that span, so \(\sigma M-I\) stretches every vector by at least one.
At least \(l/3\) singular values on this cycle are at least one.
On a fixed coordinate with nonidentity entry satisfying the height hypothesis of (24), at least half the selected embeddings contribute a singular value above \(\delta(c)\).
The fraction of all entries violating that height hypothesis is at most \(e^{64}H(A)/B(c)\) by (23).
These cycle and single-coordinate counts add since the blocks are orthogonal.
Thus the fraction of columns on which \(M\) differs from the identity is at most
\(3(\varepsilon+b)+e^{64}H(A)/B(c)\).
Adding \(b\) for the rank discrepancy between \(A\) and \(M\), and using \(B(c)\le1\), proves (22).

## Relation to Galois bounded microstates

In [Charlesworth, de Santiago, Hayes, Jekel, Kunnawalkam Elayavalli and Nelson, Definition 3.2](../literature/pdf/CDH+23--arxiv-v2.pdf#page=8), use the field formulation immediately following the definition.
It requires algebraic integer entries, a uniform bound on the degrees of the finite Galois extensions and a uniform bound on operator norms at all embeddings.
The third bullet of the definition itself prints finiteness of the orbit with no supremum over the sequence.
The following field formulation and the use of \(d\) at the bottom of p. 8 specify the uniform interpretation used here.
Convergence of the joint moments with adjoints is in the given embedding.
[Definitions 3.6–3.7 on p. 10](../literature/pdf/CDH+23--arxiv-v2.pdf#page=10) require in addition that each polynomial in the matrices and their adjoints have asymptotically constant diagonal for algebraic soficity of the tuple.
Their Proposition 3.8 gives this property for the canonical unitaries of a sofic group.

For a **fixed tuple of group generators with regular trace**, the following restricted converse follows from (12)–(13).
Suppose the tuple has Galois bounded microstates as above and the entries at each stage lie in a common totally real or CM field of bounded degree.
Then the group is sofic.
One may omit the condition on diagonals.
The approximants need not be exactly unitary.
Indeed let \(A\) be one generating matrix and \(Y=A^*A-I\).
All embeddings commute with conjugation by [C636](../claims/Yin_C_A0636_v1.md#proof-of-cm-field-and-cyclotomic-s-unitary-complexity-lower-bounds), so \(\sigma Y=(\sigma A)^*\sigma A-I\).
The selected embedding alone has uniformly positive relative weight and \(\|Y\|_2\to0\) there in normalized Hilbert–Schmidt norm.
At every embedding the operator norm of \(Y\) is at most a fixed \(M\ge1\).
If \(Y\) has rank \(r>0\), take a nonzero \(r\)-minor.
Its integral norm shows that the average over the embeddings of the sum of the \(r\) logarithms of positive singular values is nonnegative.
At the given embedding all but \(o(n)\) singular values are below any fixed \(\delta>0\), while elsewhere the positive values are at most \(M\).
Taking \(\delta\) so small that \(\log M+c_0\log\delta<0\), with \(c_0\) the lower bound on the weight of the given embedding, forces \(r=o(n)\).
Indeed the upper bound for that average is \(r\log M+c_0(r-o(n))\log\delta\).
It follows that \(\| \sigma Y\|_2\to0\) uniformly at every embedding by the norm and rank bounds.
This gives (13), and (12) uses the given embedding.
The converse uses permutation matrices.

Without the field condition, boundedness alone need not force (13), even for a sequence witnessing algebraic soficity of one canonical group unitary.
Take
\[
  \alpha=(\sqrt5-1)/2,\qquad \beta=\sqrt\alpha,\qquad
  R=\begin{pmatrix}\alpha&\beta\\\beta&-\alpha\end{pmatrix},\qquad
  X=\begin{pmatrix}0&R\\R&0\end{pmatrix}.
\]
The entries are algebraic integers.
In the given embedding \(R^2=I\) since \(\alpha^2+\alpha=1\).
Thus \(X\) is a self-adjoint involution of trace zero giving the law of the regular generator of \(C_2\).
Every polynomial in \(X,X^*\) has constant diagonal, since it is a linear combination of \(I,X\).
Repeated direct sums have bounded conjugate norms and lie in a fixed number field, hence also in its fixed Galois closure.
At an embedding taking \(\alpha\) to \(-(1+\sqrt5)/2\), the image of \(\beta\) is purely imaginary.
The normalized squared Hilbert–Schmidt norm of the conjugate of \(X\) is then \(|\sigma\alpha|^2+|\sigma\alpha|>1\).
At the embeddings preserving \(\alpha\) it is one, so (13) fails.
The example distinguishes hypotheses on models of a sofic group.
The general converse without the field condition remains outside this argument.

## Sources and scope

The search of 15 December 2026 UTC covered rank approximations by linear and monomial groups, diagonal subalgebras, counts of nonzero minors, Galois bounded microstates, small heights and the distribution of algebraic conjugates.
No priority conclusion is drawn.
The combinatorial rank estimate and the logarithmic estimates (18)–(20), (23), (26)–(27) are proved here.
The comparisons with other formulations use the following passages.

* I checked the [author manuscript of AP17, Question 8.5, p. 20](../literature/pdf/AP17.pdf#page=20), which asks the general question without our minor condition.
  I checked [Hun74, Theorems II.1.4 and II.1.6, p. 73](../literature/pdf/Hun74.pdf#page=99) on finitely generated abelian groups and [Proposition V.8.3, pp. 299–300](../literature/pdf/Hun74.pdf#page=325) for the action on primitive roots.
  These statements are accepted at the indicated scope.
* I checked the finite centralizer formula and the descent of a large eigenspace in [JZ19, journal edition, Proposition 9.7 and Corollary 9.8, p. 526](../literature/pdf/JZ19.pdf#page=63), as in [the earlier inspection](../audits/literature/JZ19/Yin_U001.md#hilbert-schmidt-mechanism).
  The elementary proof of (11) gives the comparisons needed here.
* I checked the definitions and the scope of Proposition 3.8 in [CDH+23, arXiv:2305.19463v2, pp. 7–10](../literature/pdf/CDH+23--arxiv-v2.pdf#page=7).
  Their equation (1) on p. 7 changes the embedding when passing through an adjoint.
  In (12) and (16) adjoints are always taken on complex matrices after embedding.
  The source's determinant theorem is not a premise here.
* I checked the height normalization and accept the [theorem of Vou96, arXiv:1211.3110v1, pp. 1 and 3](../literature/pdf/Vou96--arxiv-v1.pdf#page=3) for nonzero algebraic numbers of degree at least three that are not roots of unity.
  Only (24) for the non-root case and hence the general estimate (22) use that theorem.
  These source checks do not constitute full proof audits.

The obstacles apply to simultaneous models and to the specified moment tests for a single matrix.
They leave open the effect of using a different approximation for each individual singular-value distribution and the [integral determinant question](../tasks/Yin_T_A0007_v4.md#contract).
