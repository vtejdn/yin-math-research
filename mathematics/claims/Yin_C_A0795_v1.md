---
author: Yin
---

# Spectral tests for an amenable multiplication table and the case of equality

Consider a hypothetical counterexample to [A0002](../tasks/Yin_T_A0002_v2.md#contract).
Before looking for a group realizing a proposed partition of the cells of a multiplication table, one can test two finite conditional expectations.
Amenability of an infinite supporting group places a lower bound on the sum of their squared norms.
At equality, when every product occurs twice, the absence of nontrivial projections in the reduced group C*-algebra also gives a sign constraint on inner products.
We use the small positive spectrum of \(\beta\beta^*\) for the right factor \(\beta\) to rule out a one-dimensional kernel on either side of the table.

## Statement

Let
\[
 A=\{a_1,\ldots,a_m\},\qquad B=\{b_1,\ldots,b_n\},\qquad
 a_1=b_1=1,\qquad m,n\ge2
\]
be finite sets of distinct elements on each side in an infinite discrete amenable group \(H=\langle A\cup B\rangle\).
Give the row \(i\) and column \(j\) independent strictly positive laws \(p,q\), and put \(k=a_i b_j\) with its resulting law on \(AB\).
Let \(u,v\) be the squared norms on mean-zero functions of the two maps
\[
 f(k)\longmapsto \mathbb E[f(k)\mid i],
 \qquad f(k)\longmapsto \mathbb E[f(k)\mid j]
\]
between the corresponding probability \(L^2\) spaces.
All the tests below use just the partition by equal products, the indicated weights and, in one test, the coefficients.

1. For every choice of \(p,q\),
   \[
                              u+v\ge1.                              \tag{1}
   \]
   The [three lists of vectors](#a-finite-test-without-assuming-pair-fibers) also give a necessary test by positive semidefinite matrices.
   These assertions need neither a zero product nor torsion-freeness.
   Infinitude matters, since on the group of order two with both sets equal to the whole group and uniform weights the product is independent of each factor and \(u=v=0\).

[Condition (7)](#a-finite-test-without-assuming-pair-fibers) adds a necessary matrix test for a zero product with known coefficients on a torsion-free amenable group, at arbitrary multiplicities.

For the remaining assertions suppose \(H\) is torsion-free and use uniform weights.

2. If \(m=3\) and every product occurs at least twice, write \(t\) for the number of products occurring three times.
   Then
   \[
                    u=\frac{n-t}{4n},\qquad
                    v>\frac{3n+t}{4n}.                              \tag{2}
   \]
   The transposed test follows by inverting the two sets and exchanging their order.

3. Suppose that **every product occurs twice**.
   Write \((i',j')\) for the mate of \((i,j)\).
   Form the stochastic matrices
   \[
       R_A(i,h)=\frac{\#\{j:i'=h\}}{n},\qquad
       R_B(j,l)=\frac{\#\{i:j'=l\}}{m}.
   \]
   They are symmetric with zero diagonal.
   Write \(\mu_A,\mu_B\) for their largest eigenvalues on the respective mean-zero spaces, including the sign.
   Then
   \[
       u=(1+\mu_A)/2,\qquad v=(1+\mu_B)/2,\qquad
                         \mu_A+\mu_B\ge0.                           \tag{3}
   \]
   In particular for \(m=3\) the column walk must satisfy \(\mu_B>1/2\).

   Now assume further that the supports are inclusion-minimal among supports of pairs of nonzero complex group-ring elements with zero product
   \[
          \alpha=\sum_i c_i a_i,\qquad \beta=\sum_j d_j b_j,\qquad
            \alpha\beta=0,\qquad c_1=d_1=1 .
   \]
   Minimality excludes all such pairs on smaller rectangles, even with changed coefficients.
   If \(\mu_A+\mu_B=0\), then
   \[
     \mu_A=\mu_B=0,\qquad
           \min\{\dim\ker R_A,\dim\ker R_B\}\ge2.                     \tag{4}
   \]
   Under this same equality there must exist real positive semidefinite matrices \(K_A,L_A\) of size \(m\) and \(K_B,L_B\) of size \(n\), each with diagonal 1 and range in the corresponding kernel, such that on every pair
   \[
        K_A(i,i')=K_B(j,j'),\qquad L_A(i,i')=-L_B(j,j').             \tag{5}
   \]
   In particular it is impossible that on each side there is just one positive semidefinite matrix with that diagonal and range constraint.
   The [counts at equality](#the-graphs-at-equality) give further arithmetic tests.
   For instance if \(m<n\), then \(n-m\) divides \(n\), \(n-m\ge2\) and the column graph is complete multipartite with equal parts of size \(n-m\).

Every failure of A0002 gives supports of the normalized minimal kind, with no guarantee on product multiplicities.
Indeed one can shrink inside an initial finite rectangle until it is minimal and normalize by left and right translation and scalar rescaling.
By [C103, (2)–(5)](Yin_C_A0103_v1.md#statement) the two sets then each generate the same subgroup \(H\).
It is infinite since a zero product of nonzero factors needs at least two labels on each side and the ambient group is torsion-free.
This subgroup is amenable by [BHV08, Corollary G.3.4](../literature/pdf/BHV08--draft-2007.pdf#page=463), applied to closed subgroups of a discrete group.
The tests are necessary conditions.
They do not furnish a realization of a table passing them or prove the domain conjecture.

## Argument

### Relation to the spectral criterion for links

The link method of Garland, Żuk and Ballmann–Świątkowski is discussed in [BHV08, Chapter 5, p. 229](../literature/pdf/BHV08--draft-2007.pdf#page=235), in the draft of 23 February 2007.
Compare the calculation for three types of edges in [C765](Yin_C_A0765_v1.md#the-hilbert-space-estimate).
For the uniform weights the threshold in (1) agrees with the criterion for partite complexes of [Oppenheim, Theorem 3.6](../literature/pdf/Opp25--arxiv-v1.pdf#page=7), with the [matrix of link eigenvalues on p. 6](../literature/pdf/Opp25--arxiv-v1.pdf#page=6).

Indeed take the triangles
\[
                       (g,g a_i,g a_i b_j)
\]
on three disjoint copies of \(H\) and let \(H\) act by left multiplication.
This is a pure simplicial complex, with trivial stabilizers and finitely many orbits of simplices.
Its one-skeleton is connected by generation and the identity labels.
At the middle vertex the link is complete bipartite.
The first and last links record the incidences of \(i\) and \(j\) with \(k\), respectively, each cell contributing one edge in each link.
The walks between the two parts of such a link are the indicated conditional expectation and its adjoint, since under uniform weights the law on link edges is uniform.
A disconnected link gives norm 1 on the centered space by a function constant on each component.
Otherwise the second largest eigenvalues of the three link walks are \(\sqrt u,0,\sqrt v\), by the singular values of the off-diagonal blocks.
With connected links the triangles are connected by galleries, since one can pass between any two triangles at a common vertex by crossing edges there.
Thus \(u+v<1\) would give a positive definite link matrix with diagonal 1 and off-diagonal entries \(-\sqrt u,0,-\sqrt v\), hence property \((T)\) by that theorem.
The regular representation would contradict this by the almost invariant vectors used below.
We give the direct argument for (1) to allow arbitrary product laws and retain the equality conditions.
The link theorem is used for attribution only.

### Two lists of differences

For a unitary representation \(\rho\) put \(U_i=\rho(a_i)\), \(V_j=\rho(b_j)\).
We use inner products linear in the second variable.
Consider vector lists \(X_i,Y_j\) such that
\[
  X_i+U_iY_j=Z_k\quad\text{depends only on } k,\qquad
  \mathbb E X_i=\mathbb E V_j^*Y_j=0,\qquad
              \mathbb E U_i^*X_i=\mathbb E Y_j=w.                  \tag{6}
\]
The last two conditions say that the lists are orthogonal to the range of
\[
           \mathcal L(f,h,g)=\big((f-U_i h)_i,(h-V_jg)_j\big)
\]
with squared norm \(\mathbb E\|X_i\|^2+\mathbb E\|Y_j\|^2\) on the list space.
Every element of that range satisfies the first condition, with \(Z_k=f-\rho(k)g\).
Consequently subtraction of the orthogonal projection onto the **closure** of the range preserves the first condition.

For the proof of (1) there is some unitary representation with a nonzero pair as in (6).
To see this, start with the left regular representation \(\lambda\) of \(H\) and the usual Hilbert sum of three copies of \(\ell^2(H)\) as domain of \(\mathcal L\).
The map is injective, since a vector in its kernel has \(f=h=g\) by the identity labels and this vector is invariant under all the generators.
There is no nonzero invariant vector in \(\ell^2(H)\) for infinite \(H\).
On the other hand \(\mathcal L\) is not bounded below.
Use triples of equal normalized indicators of Følner sets for the two finite lists, by [BHV08, Theorem G.5.1](../literature/pdf/BHV08--draft-2007.pdf#page=472).
Each squared difference then tends to zero by the symmetric difference estimate in the theorem.

We use [bounded spectral calculus](../literature/pdf/AP18.pdf#page=37) for positive operators here and below.
For \(s>0\) the spectral subspace of \(\mathcal L^*\mathcal L\) on \((0,s]\) is nonzero.
Take a unit vector \(h_s\) in it and form the list \(\mathcal Lh_s/\|\mathcal Lh_s\|\).
This list has norm 1 and satisfies the first condition of (6).
Its image under \(\mathcal L^*\) has norm at most \(\sqrt s\), by \(x^2\le sx\) on that interval.

For clarity, take a sequence \(s\downarrow0\) and pass to a subsequence on which all pairwise inner products of all group translates of the list entries converge.
This is possible by countability, the fixed positive weights and the norm bound.
The limiting positive semidefinite Gram matrix defines a Hilbert space by dividing out null vectors in the formal span and completing.
Left translation on the indices preserves the inner products and gives a unitary representation.
The resulting lists have norm 1, and each relation with error tending to zero in norm becomes exact.
In particular they satisfy all of (6).

### A finite test without assuming pair fibers

Write
\[
     A_i'=U_i^*X_i,\qquad B_j'=Y_j,\qquad D_j=V_j^*Y_j,\qquad
                       W_k=\rho(k)^*Z_k .
\]
Then \(W_k=D_j+V_j^* A_i'\).
There must exist three positive semidefinite Gram matrices on the respective lists
\[
        (X_i,Z_k),\qquad (A_i',B_j'),\qquad (D_j,W_k),
\]
satisfying the mean conditions of (6) and the list normalization above.
These are linear conditions on the entries, by taking the squared norm of each required zero vector.
For each fixed \(i\) impose equality of the two Gram matrices of
\[
               (X_i,(Z_{a_i b_j})_j),\qquad
               (A_i',(A_i'+B_j')_j).
\]
For each fixed \(j\) impose the same on
\[
               (D_j,(W_{a_i b_j})_i),\qquad
               (B_j',(A_i'+B_j')_i).
\]
These conditions follow from \(U_i\) and \(V_j^*\), respectively.
Taking real parts gives a test with real matrices.
It keeps track of the different occurrences of a product in the same table.

There is also a test involving coefficients for arbitrary multiplicities.
Suppose \(H\) is torsion-free and \(\alpha\beta=0\) with nonzero factors on the displayed supports.
There must be two complex positive semidefinite matrices \(F_A,F_B\) with diagonal 1 such that
\[
  F_A c=0,\qquad F_B\overline d=0,\qquad
        F_A(i,h)=F_B(j,l)\quad\text{if }a_i b_j=a_h b_l.          \tag{7}
\]
This follows from the [small positive spectrum argument](#a-second-pair-of-gram-matrices) below.
Both tests use finitely many variables even if some products have more than two occurrences.

### The two conditional expectations

Use any nonzero pair satisfying (6) and put
\[
 x=\mathbb E\|X_i\|^2,\qquad y=\mathbb E\|Y_j\|^2,\qquad
 S=\mathbb E\|Z_k\|^2=\mathbb E\|W_k\|^2=x+y+2\|w\|^2>0 .
\]
The last identity uses independence and the two expressions for \(w\).
We have
\[
  \mathbb E[Z_k\mid i]=X_i+U_iw,\qquad
  \mathbb E[W_k\mid j]=D_j+V_j^*w.
\]
Thus the variance of the first conditional mean is
\[
 x+3\|w\|^2-\|(\mathbb E U_i)w\|^2\ge x+2\|w\|^2,
\]
and that of the second is at least \(y+2\|w\|^2\).
Here variance means the mean squared distance from the mean.
Apply the two scalar norm bounds to the centered vector-valued functions, coordinate by coordinate on their finite-dimensional spans.
This gives
\[
           uS\ge x+2\|w\|^2,\qquad vS\ge y+2\|w\|^2 .
\]
Addition proves (1).

Suppose \(u+v=1\).
Then \(w=0,\ x=uS,\ y=vS\), and \(Z,W\) have mean zero.
Each conditional expectation attains its norm on its indicated vector.
For example if \(P\) denotes the first map on centered functions then \(uI-P^*P\) is positive and its quadratic form vanishes on \(Z\).
As \(P^*\) takes conditional means over cells with the given product, we obtain
\[
        \mathbb E[X_i\mid k]=u Z_k,\qquad
        \mathbb E[D_j\mid k]=v W_k.                                \tag{8}
\]
The same argument with \(P P^*\) gives \(P P^*X=uX\), and similarly for \(D\) on the column side.
Under torsion-freeness \(u,v>0\).
Indeed if \(u=0\) then the product law in each row is the total product law.
The supports would satisfy \(a_iB=B\) for every \(i\), impossible for any \(a_i\ne1\) of infinite order.
The column argument uses right translation of \(A\).

### The strict bound for three rows

Suppose \(m=3\) and there are no singleton fibers.
A product occurs at most once in a given row or column by group cancellation.
Every triple uses all rows, and each unordered pair of rows is used by \((n-t)/2\) double fibers, as is seen by counting the \(n-t\) remaining cells at each row.
We have \(t<n\), since otherwise \(a_iB=B\).
For uniform weights the matrix \(P P^*\) on the full row space has diagonal \((n-t)/(2n)+t/(3n)\) and off-diagonal \((n-t)/(4n)+t/(3n)\).
Here we extend the conditional expectation to constants in computing the entries.
Subtracting gives \(u=(n-t)/(4n)\).

If \(t=0\), the column conditional expectation composed with its adjoint has matrix \((I+R_B)/2\) by averaging over each pair.
Equality in (1) would give the integer matrix \(3R_B\) the eigenvalue \(3/2\), impossible since a rational root of a monic integer polynomial is integral.

Let \(0<t<n\) and suppose equality in (1).
Take the nonzero lists in (6) and put \(q_i'=\|X_i\|^2,\ M=\max_i q_i'>0\).
At each triple, (8) gives \(Z_k=0\) since the three rows have sum zero.
Thus \(\|Y_j\|^2=q_i'\) at each triple cell.
At a double involving rows \(i,h\) and missing row \(l\), (8) gives
\[
                Z_k=-X_l/(2u),\qquad
                \|Y_j\|^2=\|-X_l/(2u)-X_i\|^2 .
\]
If \(q_l'=M\), this value is strictly larger than \(M\) since \(u<1/4\).

In every row the set of values of \(\|Y_j\|^2\) is the same, of size at most three.
It contains every \(q_i'\) and a value larger than \(M\).
Hence the three \(q_i'\) cannot all be distinct.
If exactly two coincide, consider the remaining row.
Its two types of doubles give the same squared norm, since \(X_1+X_2+X_3=0\) and the other two vectors have equal norm, hence equal real inner product with the remaining one.
This gives at most two values in that row, although three are needed.
Finally if all \(q_i'=M\), then only triple cells can occur in a column with \(\|Y_j\|^2=M\).
Let \(B_0\) be the nonempty set of such column labels.
Every product in these columns has all three occurrences there, including one in the identity row.
Thus \(a_iB_0\subseteq B_0\), again impossible.
This proves (2).

### When every product occurs twice

At uniform weights, averaging over a pair and then over a row gives \(P P^*=(I+R_A)/2\) on the full row space.
The column computation is the same.
Symmetry follows by interchanging the cells of a pair, which always have distinct rows and distinct columns.
This proves (3).

Assume minimality and equality in (3).
We use two consequences of [C103](Yin_C_A0103_v1.md#decision-minimal-support-degree).
First, each of \(A,B\) generates \(H\).
Second, if real numbers \(r_i,s_j\) satisfy \(r_i+s_j=r_{i'}+s_{j'}\) on each pair then each list is constant.
Indeed subtract the first entry on each side and use the finiteness of the normalized grading group in C103 (2).
Applied to \(\log|c_i|\) and \(\log|d_j|\), this shows that all coefficients have modulus 1.

Take any nonzero lists as in (6).
By (8) and \(U_i V_j=\rho(k)\),
\[
   X_{i'}=(2u-1)X_i+2u U_iY_j,\qquad
   \rho(k)D_{j'}=2v X_i+(2v-1) U_iY_j.                            \tag{9}
\]
Dividing the two outputs by \(\sqrt u,\sqrt v\) gives the image of the similarly scaled inputs under the orthogonal matrix
\[
          \begin{pmatrix} 2u-1&2\sqrt{uv}\\
                          2\sqrt{uv}&2v-1\end{pmatrix}.
\]
Hence \(\|X_i\|^2/u+\|Y_j\|^2/v\) is the same on a pair.
The grading argument makes the two lists separately constant, so
\[
                 \|X_i\|^2=uS,\qquad \|Y_j\|^2=vS.                 \tag{10}
\]

If \(\mu_A\ne0\), the squared norm in the first equation of (9) forces
\(\operatorname{Re}\langle X_i,U_iY_j\rangle=0\) for every cell.
By exchanging sides and taking adjoints if necessary we may suppose \(\mu_A<0\), since the two eigenvalues sum to zero.
Every pair of distinct row indices must then be adjacent.
Otherwise the difference of their coordinate vectors would have quadratic form zero under \(R_A\), contradicting strict negativity on the centered subspace.
Consequently (9) gives
\(\operatorname{Re}\langle X_i,X_h\rangle=\mu_A uS\) whenever \(i\ne h\).
By summing and using \(\sum_i X_i=0\) we get \(\mu_A=-1/(m-1)\).
But \(mR_B\) is integral and would have eigenvalue \(m/(m-1)\).
Here \(m>2\), since for two rows the pair condition implies \(a_2 B=B\).
This contradiction proves \(\mu_A=\mu_B=0\).

It follows from (8) and the row and column eigenvector equations that \(R_A X=R_B D=0\).
Equations (9) now read
\[
                 X_{i'}=U_iY_j,\qquad D_{j'}=V_j^*U_i^* X_i .
\]
The real parts of the Gram matrices of \(X,D\), divided by \(S/2\), give \(K_A,K_B\) in (5), since the real inner products on the pair are equal.

### A second pair of Gram matrices

First return to the general zero product of (7).
Regard group-ring operators as left convolution operators on \(\ell^2(H)\).
The countable torsion-free amenable group \(H\) has only the scalar projections 0 and 1 in \(C_r^*(H)\).
We use [HK97, Corollary 1.3](../audits/literature/HK97/Yin_U001.md#amenable-assembly) and [BCM04, Theorem 6.3](../audits/literature/BCM04/Yin_U001.md#assembly-trace), at the statement and application scope of the two source checks.
Indeed surjectivity puts a projection class in the assembly image and the trace there is integral since there is no nontrivial finite subgroup.
Faithfulness and normalization give the assertion.
This is the projection argument of [L94](../ledger/Yin_L_A0094_v1.md#bounded-gate-collapse-and-amenable-spectral-connectedness), used only on the [countable subgroup](../ledger/Yin_L_A0094_v2.md#scope-of-the-correction).

The nonzero operator \(Q=\beta\beta^*\) has nontrivial kernel since \(\alpha Q=0\) and \(\alpha\ne0\).
Zero cannot be isolated in its spectrum, since the resulting kernel projection would belong to \(C_r^*(H)\) by continuous functional calculus.
Take a unit vector \(\xi_s\) in the spectral subspace of \(Q\) for \((0,s]\).
It belongs to the closure of the range of \(Q\), so
\[
 \alpha\xi_s=0,\qquad 0<r_s=\|\beta^*\xi_s\|\le\sqrt s,\qquad
                      \|Q\xi_s\|\le\sqrt s\,r_s .                  \tag{11}
\]
Take limiting Gram matrices along a subsequence \(s\downarrow0\) of the lists \(\lambda(a_i)\xi_s\) and \(\lambda(b_j)^*\xi_s\).
These give \(F_A,F_B\) in (7) since \(a_i^{-1}a_h=b_j b_l^{-1}\) on the indicated cells.

Now return to the minimal pair case with \(\mu_A=\mu_B=0\).
For any vector \(\xi\) put
\[
            C_i=c_i\lambda(a_i)\xi,\qquad
            E_j=\overline{d_j}\lambda(b_j)^*\xi .
\]
Since \(c_i d_j=-c_{i'}d_{j'}\) and all four coefficients have modulus 1, we have
\[
            \langle C_i,C_{i'}\rangle=-\langle E_j,E_{j'}\rangle .
\]
Write \(J_m\) for the orthogonal projection onto constants in \(\mathbb C^m\), and use ordinary sums in finite list inner products.
Summing the identity over all cells gives
\[
 \frac1m\langle C,(2J_m-R_A) C\rangle+
 \frac1n\langle E,(2J_n-R_B) E\rangle
       =\frac{2}{m^2}\|\alpha\xi\|^2+
          \frac{2}{n^2}\|\beta^*\xi\|^2 .                           \tag{12}
\]
The scalar matrices act on the list indices.
They are positive semidefinite with kernels \(\ker R_A,\ker R_B\), since on constants they are the identity and on centered vectors they equal \(-R_A,-R_B\).
For \(\xi=\xi_s\) the distance of each list to its respective kernel with vector entries is \(O(r_s)\), by the smallest positive eigenvalue of each fixed matrix.
Taking subsequential limits of the real parts of the Gram matrices of these lists gives \(L_A,L_B\) as in (5).
The sign in this condition is opposite to the sign for the lists from (6).

### The graphs at equality

The matrix \(m(J_m-R_A)\) is positive semidefinite with diagonal 1.
Represent it by real unit vectors \(z_i\).
Then
\[
                    R_A(i,h)=(1-\langle z_i,z_h\rangle)/m .
\]
Thus nonadjacency, including the diagonal, is an equivalence relation, with equal rows within each part and every edge present across parts.
There are at least two parts.
The same argument gives \(R_B(j,l)\le2/n\) and the corresponding partition of the columns.
If \(m<n\) the nonzero entries of the integer matrix \(mR_B\) must all equal 1.
Every column vertex has \(m\) neighbors, so every part has size \(n-m\).
This size cannot be 1 since the complete graph has strictly negative centered spectrum.

Suppose on both sides the positive semidefinite matrix with diagonal 1 and range in the prescribed kernel were unique.
Then (5) forces the Gram entries across different parts to vanish.
In a real unit vector representation of the row matrix the sums on individual parts must therefore be zero, since they are mutually orthogonal and their total sum is zero by the kernel condition.
Identify one chosen unit vector in each of two parts with the same unit vector by isometrically embedding the spans of the individual parts into a common Euclidean space.
This preserves the zero sums and unit lengths and changes a cross entry.
The new Gram matrix still has range in the kernel since \(R_A\) is constant on each part in its column index.
This contradicts uniqueness.

### Excluding a one-dimensional kernel

Assume \(\dim\ker R_A=1\).
The unit diagonal in (5) gives a real spanning vector \(\sigma\) with \(\sigma_1=1\) and each \(\sigma_i=\pm1\).
We have \(\sum_i\sigma_i=0\) since \(R_A\) fixes constants.
We will turn (11) into a nonzero pair in (6) whose first list cannot be a vector multiple of \(\sigma\).

Equations (11) and (12) give
\[
             \|c_i\lambda(a_i)\xi_s-\sigma_i\xi_s\|=O(r_s)         \tag{13}
\]
for every \(i\), by comparing the first entry with the approximating list in the kernel.
The numbers \(\sigma_i/c_i\) are the values of a unitary character \(\chi\) of \(H\).
Indeed \(A\) generates \(H\), and applying (13) successively along any fixed word, including inverses by unitarity, gives an error \(O_{\mathrm{word}}(r_s)\) for the product of the proposed values.
For a word representing the identity this product must be 1 since \(\xi_s\) has norm 1.

Set
\[
     T_g=\overline{\chi(g)}\lambda(g),\qquad d'_j=d_j\chi(b_j).
\]
In this notation the original operators are
\(\alpha=\sum_i\sigma_i T_{a_i}\) and \(\beta=\sum_j d'_j T_{b_j}\).
For each fixed \(g\) the vectors
\[
                       b_s(g)=(T_g-I)\xi_s/r_s
\]
are bounded.
Also \(\sum_j d'_j=0\) since \(\beta^*\xi_s\) tends to zero and \(T_{b_j}^*\xi_s-\xi_s\) tends to zero for every \(j\).
Take limits of the Gram matrices of the \(b_s(g)\) as above, with limiting vectors denoted \(b(g)\).
The rule
\[
                    \rho(t)b(g)=b(tg)-b(t)
\]
gives a unitary representation on their closed span.
Indeed \(T_t b_s(g)=b_s(tg)-b_s(t)\), so the rule respects inner products, and composition and inversion follow on the generating vectors.
We have
\[
 \sum_i\sigma_i b(a_i)=0,\qquad
 v_0=\sum_j\overline{d'_j}b(b_j^{-1}),\qquad
 \|v_0\|=1,\qquad \left(\sum_j d'_j\rho(b_j)\right)v_0=0.          \tag{14}
\]
The first identity follows from \(\alpha\xi_s=0\).
The last two follow by taking limits of the norms of \(\beta^*\xi_s/r_s\) and \(Q\xi_s/r_s\) in (11).

Use \(U_i=\rho(a_i), V_j=\rho(b_j)\) in (6).
The lists \(X_i^0=b(a_i), Y_j^0=b(b_j)\) satisfy its first condition by the cocycle identity.
They lie outside the closure of the range of \(\mathcal L\).
Indeed the map
\[
                   Y\longmapsto -\sum_j\overline{d'_j}V_j^*Y_j
\]
takes \(Y^0\) to \(v_0\), since \(b(b_j^{-1})=-V_j^* b(b_j)\).
On the second list of \(\mathcal L(f,h,g)\) the image is \(-(\sum_j d'_j V_j)^*h\), orthogonal to \(v_0\) by (14).

Subtract the orthogonal projection onto the closure of the range to obtain nonzero lists \(X,Y\) satisfying all of (6).
By equality in (1) we have \(w=0\), \(R_A X=0\) and \(\mathbb E\|X_i\|^2=S/2>0\).
Thus \(X_i=\sigma_i z\) with \(z\ne0\), and \(\sum_i\sigma_i U_i^* z=0\).
The continuous functional
\[
                       X\longmapsto \sum_i\sigma_i\langle z,X_i\rangle
\]
vanishes on the first list of every \(\mathcal L(f,h,g)\), and on \(X^0\) by (14).
But it takes the value \(m\|z\|^2\) on \(X\), a contradiction.
Applying this proof to \(\beta^*\alpha^*=0\) excludes a one-dimensional column kernel as well.
This finishes (4).

## Current assessment

[Selected decision](#decision-reviewed-spectral-tests)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T14:34 |
| status | open |
| reason | The weighted norm test, strict three-row bound and two types of equality constraints await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Conclusions (1)–(4), finite tests and the necessary graphs and Gram matrices at equality. |
| argument | [Argument](#argument) | The two list spaces, conditional means, multiplicity cases, spectral constraints and the limiting cocycle. |
| dependency | [C103](Yin_C_A0103_v1.md#decision-minimal-support-degree) | Both generating sets and the finite normalized table grading under geometric inclusion-minimality over the complex numbers. |
| dependency | [BHV08](../literature/pdf/BHV08--draft-2007.pdf#page=472) | Corollary G.3.4 on p. 457 and Theorem G.5.1 on pp. 466–467 of the 2007 draft for subgroups and Følner sets. |
| dependency | [AP18](../literature/pdf/AP18.pdf#page=37) | Section 2.2, pp. 31–32, for continuous and bounded Borel functional calculus of bounded self-adjoint operators. |
| dependency | [HK97](../audits/literature/HK97/Yin_U001.md#amenable-assembly) | Corollary 1.3 for the reduced assembly map of the countable amenable group generated by the finite lists. |
| dependency | [BCM04](../audits/literature/BCM04/Yin_U001.md#assembly-trace) | Theorem 6.3 for the integral trace on the assembly image under torsion-freeness. |
| support | [Opp25](../literature/pdf/Opp25--arxiv-v1.pdf#page=7) | Theorem 3.6, with the matrix from p. 6, for attribution of the uniform link test proved directly here. |
| support | [C765](Yin_C_A0765_v1.md#the-hilbert-space-estimate) | The link comparison and its attribution to the earlier spectral method in Chapter 5 of BHV08. |
| support | [L94](../ledger/Yin_L_A0094_v2.md#scope-of-the-correction) | Countable scope of the earlier assembly comparison. |

### Decision reviewed-spectral-tests

| Field | Value |
| --- | --- |
| date | 2026-12-16T14:41 |
| status | proved |
| reason | The two conditional means give the bound for every positive product law. The equalities of the vector lists exclude the three-row endpoint. The spectral argument for a minimal zero product gives the opposite Gram constraints and excludes one-dimensional kernels at equality. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Conclusions (1)–(4), finite tests and the necessary graphs and Gram matrices at equality. |
| argument | [Argument](#argument) | The two list spaces, conditional means, multiplicity cases, spectral constraints and the limiting cocycle. |
| dependency | [C103](Yin_C_A0103_v1.md#decision-minimal-support-degree) | Both generating sets and the finite normalized table grading under geometric inclusion-minimality over the complex numbers. |
| dependency | [BHV08](../literature/pdf/BHV08--draft-2007.pdf#page=472) | Corollary G.3.4 on p. 457 and Theorem G.5.1 on pp. 466–467 of the 2007 draft for subgroups and Følner sets. |
| dependency | [AP18](../literature/pdf/AP18.pdf#page=37) | Section 2.2, pp. 31–32, for continuous and bounded Borel functional calculus of bounded self-adjoint operators. |
| dependency | [HK97](../audits/literature/HK97/Yin_U001.md#amenable-assembly) | Corollary 1.3 for the reduced assembly map of the countable amenable group generated by the finite lists. |
| dependency | [BCM04](../audits/literature/BCM04/Yin_U001.md#assembly-trace) | Theorem 6.3 for the integral trace on the assembly image under torsion-freeness. |
| support | [Opp25](../literature/pdf/Opp25--arxiv-v1.pdf#page=7) | Theorem 3.6, with the matrix from p. 6, for attribution of the uniform link test proved directly here. |
| support | [C765](Yin_C_A0765_v1.md#the-hilbert-space-estimate) | The link comparison and its attribution to the earlier spectral method in Chapter 5 of BHV08. |
| support | [L94](../ledger/Yin_L_A0094_v2.md#scope-of-the-correction) | Countable scope of the earlier assembly comparison. |
| review | [R747](../audits/reviews/Yin_R_A0747_v1.md#finding) | All tests and the equality analysis, including finite positive semidefinite constraints, the projection argument and the limiting cocycle. |
