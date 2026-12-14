---
author: Yin
---

# Relative property (T) forced by a Fourier coefficient of a center-valued rank

The main agent for Yin developed this argument on 14 December 2026 UTC for [A0003](../tasks/Yin_T_A0003_v3.md#contract) from the [event commutators used for A0006](Yin_C_A0540_v1.md#crossing-an-event-boundary) and the [two sets of characters in C541](Yin_C_A0541_v1.md#producing-the-two-sets-of-characters).
We retain the rank of the commutator itself.
An almost invariant sector of a Gaussian variable has small boundary at the letters of a group-ring matrix.
If the central generator rotates this variable by any nonidentity angle, an interval of frequencies in the rotation cannot avoid a set of zeros of larger density.
The resulting rank bound is uniform even as the angle tends to zero.

## Statement

For a discrete group \(G\) use left convolution, its group von Neumann algebra \(M_G\) with canonical trace \(\tau_G\), and the [actual division and regular closures](Yin_C_A0417_v1.md#comparing-two-projection-lattices) \(D_G,R_G\) of \(\mathbb C G\) in the affiliated algebra.
Let \(E_G\) be the rank closure of \(R_G\).
Write \(T_G\) for the trace-preserving expectation onto \(Z(M_G)\), summed on the diagonal of matrices, and \(\operatorname{tr}_G\) for the scalar group trace with the same sum convention.
For \(a\in M_G\) write \(\widehat a(z)=\tau_G(z^{-1}a)\).

Suppose an infinite-order element \(z\in G\) and a finite matrix projection \(Q\) over \(E_G\) satisfy
\[
                         \widehat{T_G(Q)}(z)\ne0.                    \tag{1}
\]
Then \(z\) has finite conjugacy class.
There exists a finitely generated subgroup \(L\le C_G(z)\) containing \(z\) such that **\((L,\langle z\rangle)\) has relative property (T)**.
Consequently the same relative property holds with \(L\) replaced by \(C_G(z)\) or by \(G\).
Here [relative property (T)](Yin_C_A0533_v1.md#statement) requires a finite test and a positive tolerance ensuring a nonzero fixed vector for the specified subgroup in every ordinary unitary representation with a unit vector passing the test.

In particular suppose no infinite-order element with finite conjugacy class generates a subgroup having relative property (T) in \(G\).
Then
\[
                         T_G(Q)\in M_{\Delta^+(G)}
                      \qquad(Q\text{ as above}),                    \tag{2}
\]
where \(\Delta^+(G)\) is the group of finite-order elements with finite conjugacy class.
For torsion-free \(G\), (2) gives \(T_G(Q)=\operatorname{tr}_G(Q)1\) and \(d(G)=\iota(R_G)\), including infinity, with the [denominator and nilpotence index of C417](Yin_C_A0417_v1.md#conclusions).
For any \(G\) under this exclusion with \(d(G)<\infty\), we have \(D_G=R_G=E_G\).
This gives complete deletion in A0003 under the exclusion and finite denominator.
In the torsion-free case with finite denominator this ring is a single matrix ring of size \(d(G)\) over a division ring.

The conclusions in (2) and thereafter also hold if for each such infinite-order \(z\) one has **either** the absence of the relative property above **or** the integral determinant bound of one on every direct power of \(C_G(z)\).
These alternatives may depend on the element.
As in [C451](Yin_C_A0451_v1.md#statement), neither scalar rank integrality nor finite denominator follows from the asserted Fourier support alone.

### A quantitative test in the central case

Let \(z\) be central of infinite order in a countable group \(L\).
For a matrix \(A\) over \(\mathbb C L\) with \(k\ge1\) columns, let \(s_1,\ldots,s_m\) be all the labels with nonzero coefficient counted separately in each entry.
Set
\[
         a=k^{-1}\left|\widehat{T_L(\pi_{\ker A})}(z)\right|.
\]
If \(a>0\) then \(m\ge1\).
Put
\[
             c=\lceil 4/a\rceil,\qquad
             \beta=\frac{a^2}{2c},\qquad
             \eta=\frac{k\beta^2}{32cm}.
\]
In every unitary representation \(\pi\) of \(L\) having no nonzero vector fixed by \(z\), every unit vector \(\xi\) satisfies
\[
                 \max_{1\le i\le m}\|\pi(s_i)\xi-\xi\|
                                  \ \ge\ \eta .                    \tag{3}
\]
For scalar central action \(\pi(z)=\lambda I,\ \lambda\ne1\), one has more precisely
\[
           \sum_{i=1}^m \|\pi(s_i)\xi-\xi\|
                                  \ge k\beta^2/(32c).
\]
Here one may replace each displacement by \(\|\pi(s_i)\xi_{b_i}-\zeta_{a_i}\|\), choosing any unit vector for each column \(b_i\) and each row \(a_i\) of the corresponding entry.
In particular the bound is independent of the orders, if finite, of the phases by which \(z\) acts.

## Argument

### A rotation and two spectral projections

We first give the frequency estimate.
Take unitaries \(Z,W\) in a finite tracial von Neumann algebra with normalized trace \(\tau\).
Suppose
\[
              ZWZ^*=\lambda W,\qquad
              \tau(W^iZ^j)=\mathbf1_{\{i=j=0\}}
                                 \quad(i,j\in\mathbb Z)             \tag{4}
\]
with \(\lambda\in\mathbb T\).
For a measurable set \(E\) of the circle let \(r_E(x)\) be its mean on the coset of the closed subgroup generated by \(\lambda\) through \(x\).
Thus \(r_E\) is the mean over a finite cycle for finite order, and the Haar measure of \(E\) for infinite order.
Choose a measurable invariant set \(B\) on which \(r_E>\delta\) almost everywhere, for \(0<\delta<1\).
Let \(D\) be the spectral projection of \(W\) for the arc \([-\pi\delta,\pi\delta]\) in angle.
Then
\[
                 (D\,1_B(Z))\wedge(1-1_E(Z))=0,\qquad
                      \tau(D\,1_B(Z))=\delta\,|B|,                 \tag{5}
\]
using normalized Haar measure \(|\cdot|\).
Indeed \(1_B(Z)\) commutes with \(W\) by invariance.
The trace equality follows by (4) and approximation in the squared trace norm.

Both projections in the meet belong to the algebra generated by \(Z,W\), so we can compute the meet there, using the strong limit of powers of the compression of one projection by the other.
On the trace Hilbert space of this algebra use coordinates
\[
                     \sum_{j\in\mathbb Z} W^j f_j(Z)
                           \longleftrightarrow (f_j(x))_j .
\]
They identify it with \(L^2(\mathbb T,\ell^2(\mathbb Z))\) by (4) and density of words.
Left \(W\) shifts the index, and left \(Z\) multiplies the \(j\)-th term by \(\lambda^j x\).
Thus a vector in the meet is supported over \(B\).
For almost every \(x\) there, the sequence \(f_j(x)\) vanishes when \(\lambda^j x\in E\), and its Fourier series is supported on the given arc.

For \(R\) a positive integer the functions
\[
      \frac{1}{2R}\sum_{1\le |j|<R}
                       \log(R/|j|)\,1_E(\lambda^j x)
                                  \longrightarrow r_E(x)           \tag{6}
\]
converge in \(L^2\).
The sum of the weights tends to one by the integral of \(-\log u\) on \((0,1)\), or the upper and lower integral bounds for the decreasing function there.
On a Fourier monomial invariant under the rotation the claim follows from this weight sum.
On any other monomial the geometric partial sums are bounded, so partial summation gives \(O_\lambda(\log R/R)\) for that fixed frequency.
The weight sums are bounded, so density proves (6).
Take a subsequence giving convergence almost everywhere, also at all its countably many translates by \(\lambda^i\).

For any such \(x\), suppose the sequence is nonzero and \(f_{j_0}(x)\ne0\).
The Fourier integral on the arc gives an entire function \(F\) with
\[
               F(j)=f_j(x),\qquad |F(v)|\le C_x e^{\pi\delta|\Im v|}.
\]
Indeed use the inverse Fourier formula with complex index and the integrable representative of the Fourier series on the arc.
For any \(R>0\) Jensen's formula centered at \(j_0\) gives
\[
         \sum_{\substack{F(v)=0\\ |v-j_0|<R}}
                       \log\frac{R}{|v-j_0|}
            \le \log(C_x/|F(j_0)|)+2\delta R                       \tag{7}
\]
with multiplicities.
To see the formula, factor out the finitely many zeros in the disk for radii with no boundary zeros.
The remaining logarithm of the modulus is harmonic and has its mean at the center.
Each zero contributes the logarithmic difference between the radius and its distance to the center by the [circle mean of the linear factor](../audits/literature/Den09/Yin_U001.md#mahler-conventions-and-singularities), obtained by expanding the logarithm inside the unit disk.
The exponential bound gives the term \(2\delta R\) on averaging the absolute sine.
Limits from below give the estimate at all radii.

Counting only the prescribed integer zeros in (7), dividing by \(2R\) and using (6) at \(\lambda^{j_0}x\) gives \(r_E(x)\le\delta\), a contradiction.
This proves (5) for finite and infinite orders with the same estimate.

### Finding a common part of the central spectrum

We now prove (3), first for \(\pi(z)=\lambda I\) with \(\lambda\ne1\).
Let \(u(x)\) be the nullity of the central fiber of \(A\) at \(x\), divided by \(k\).
As in [C541](Yin_C_A0541_v1.md#producing-the-two-sets-of-characters), use Fourier coordinates on \(\langle z\rangle\), with regular trace in the twisted fibers on \(L/\langle z\rangle\).
The central coefficient agrees with that of the diagonal sum without central expectation, since \(z\) is central.
Thus \(0\le u\le1\) and \(|\int\bar x u(x)\,dx|=a\).

Sample a Haar point \(x\), then two independent points on the rotation coset through \(x\) with its normalized Haar law.
Write \(U,U'\) for the respective values of \(u\) at those points.
The conditional mean \(r_u\) of \(u\) is orthogonal to the first character since \(\lambda\ne1\).
By symmetry and conditional independence,
\[
           \mathbb E (U'-U)_+^2=\int |u-r_u|^2\ge a^2 .
\]
Hence \(\Pr(U'-U\ge a/2)\ge 3a^2/4\).
The gap \(a/2\) is at least \(2/c\).
For some integer \(j\) between \(0\) and \(c-1\), putting
\[
       B_0=\{u\le j/c\},\qquad B_1=\{u\ge(j+1)/c\}
\]
gives \(\int r_{B_0}r_{B_1}\ge\beta\).
Indeed the \(c\) such pairs cover the indicated gap event and \(3a^2/(4c)\ge\beta\).
On the invariant set
\[
      B=\{r_{B_0}\ge\beta/2,\ r_{B_1}\ge\beta/2\}
\]
we have both densities strictly greater than \(\delta=\beta/4\), and \(|B|\ge\beta/2\) by bounding the product outside by \(\beta/2\).

Use \(c\) copies of the input matrix on the diagonal and append \(l=kj\) independent free rows in
\[
           \widetilde L=L*_{\langle z\rangle}
                    (\langle z\rangle\times F_{l+k}).
\]
Each row has entries \(1,w,\ldots,w^{ck-1}\) for its own new generator \(w\).
Write \(T\) for the enlarged matrix and \(V\) for the matrix of the last \(k\) such rows with the remaining generators.
By the [two-set construction of C541](Yin_C_A0541_v1.md#producing-the-two-sets-of-characters),
\[
               p=\operatorname{lp}(V\pi_{\ker T})\in M_k(R_{\widetilde L})
\]
is a matrix of size \(k\), zero over \(B_0\) and the identity over \(B_1\).
Explicitly the fiber trace of this matrix projection is
\((cku-l)_+-(cku-l-k)_+\), since each free row removes one unit of nullity down to zero.
The choice of \(l\) gives the assertions, using faithfulness.
This uses the free row step of C541 successively for the last \(k\) rows and needs no torsion-free hypothesis beyond infinite order of \(z\).
The amalgam retains \(L\), the subgroup \(\langle z\rangle\) stays central and the fresh rows are free in each fiber by reduced words modulo that subgroup.

### An event with a small boundary

Extend \(\pi\) to \(\widetilde L\) by sending all the free generators to the identity.
Take the separable invariant subspace generated by the chosen vector.
On a probability space realize complex Gaussian variables \(X_v\), linear in the Hilbert space vector \(v\), using independent circular standard complex Gaussians for an orthonormal basis and taking the sums in \(L^2\).
A unitary change of vectors preserves the joint law by the Gaussian covariance identity.
One can use the law of the family \((X_{\pi(g)\xi})_{g\in\widetilde L}\) on the countable product of copies of \(\mathbb C\), with left translation on coordinate labels.
This gives a probability-preserving action whose action on the variables carries \(X_\xi\) to \(X_{\pi(g)\xi}\).
Let \(W=X_\xi/|X_\xi|\), arbitrarily defined on the null zero set.
This unitary has Haar law.
In the tracial crossed product let \(Z\) be the group letter \(z\).
Then \(ZWZ^*=\lambda W\), and (4) holds since \(z\) has infinite order and \(W\) has Haar law.

Let \(D\) denote both the sector event from (5) and its multiplication projection.
For every \(g\)
\[
                     \Pr(D\triangle gD)
                              \le\|\pi(g)\xi-\xi\| .                  \tag{8}
\]
Indeed the sector is the intersection of two half-planes through zero because \(\delta<1/2\).
For each half-plane the disagreement probability for two unit vectors at real angle \(\theta\) is \(\theta/\pi\).
The corresponding real Gaussian coordinates have correlation \(\cos\theta\), so this is the fraction of directions in the plane giving opposite signs, also valid at the two degenerate angles.
It is at most \(\|v-v'\|/2=\sin(\theta/2)\).
Summing proves (8).

For a rectangular operator \(X\) write \(\partial X=D X-X D\) with diagonal copies of \(D\).
The calculation in [C540](Yin_C_A0540_v1.md#crossing-an-event-boundary) gives
\[
           \operatorname{rk}(\partial T)
                       \le c\sum_{i=1}^m\|\pi(s_i)\xi-\xi\|,
                \qquad \partial V=0,
\]
because the additional letters all preserve \(D\).
For a kernel projection \(P=\pi_{\ker X}\), the two off-diagonal blocks of \(D\) between \(P\) and its complement have the same rank.
The block \((1-P)D P\) has rank at most \(\operatorname{rk}(\partial X)\), since \(X\) is injective on the complement and \(XDP=-(\partial X)P\).
The same bound for the left support uses \(X^*\) and complementation.
Applying these observations first to \(T\) and then to \(V\pi_{\ker T}\) yields
\[
                    \operatorname{rk}(\partial p)
                          \le 4c\sum_{i=1}^m\|\pi(s_i)\xi-\xi\| .      \tag{9}
\]

In size \(k\) put \(D_B=D\,1_B(Z)I_k\).
We have
\[
                         D_B\wedge p=D_B\wedge(1-p)=0 .
\]
For the first equality use \(p\le(1-1_{B_0}(Z))I_k\) and (5).
For the second use \(1-p\le(1-1_{B_1}(Z))I_k\).
Now \((1-D)pD\) is injective on the range of \(D_B\).
Indeed if \(v\) lies there and \(p v\) is in the range of \(D\), then both \(p v\) and \((1-p)v\) are in the range of \(D_B\), since \(1_B(Z)\) commutes with \(p\) by centrality in the group algebra.
Both vectors vanish by the two meets.
Taking traces and applying (9) gives
\[
       \frac{k\beta^2}{8}\le k\delta |B|
           \le\operatorname{rk}((1-D)pD)\le \operatorname{rk}(\partial p)
           \le 4c\sum_{i=1}^m\|\pi(s_i)\xi-\xi\| .                   \tag{10}
\]

For the row and column variant, before this construction adjoin independent free generators commuting with \(z\) in the same kind of central amalgam, one per row and column.
Multiply \(A\) on the left and right by the corresponding diagonal group matrices.
The kernel changes by right-side unitary conjugation, preserving the trace at \(z\) and the function \(u\) by [subgroup inclusion](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) and centrality.
Each original label is still a separate term within its entry.
Extend \(\pi\) by sending the column generators to unitaries taking \(\xi\) to the chosen column vectors and the row generators to unitaries taking the chosen row vectors to \(\xi\).
Such choices commute with the scalar action of \(z\).
Equation (10) on the transformed matrix gives the asserted variant.

### General unitary representations

Suppose a unit vector in a representation without \(z\)-fixed vectors violates (3) strictly.
The sum of its squared displacements at the \(m\) occurrences is strictly less than \(m\eta^2\).
The spectral projections of \(\pi(z)\) commute with the representation.
There is no spectral mass at \(1\), so we can first restrict the vector to a compact set away from \(1\) and normalize, retaining a sum strictly below some number \(b<m\eta^2\).
Partition this set into pieces of arbitrarily small diameter.
The sum for the current vector is the average of the sums for the normalized restrictions with weights the squared norms of the restrictions.
For each partition choose a nonzero piece with sum at most \(b\).

Along a sequence with diameters tending to zero, pass to a subsequence so that the pieces approach a point \(\lambda\ne1\) and the vector coefficients converge pointwise on the countable group.
The limit is a normalized positive definite function.
Use its Gram kernel on group symbols to form a cyclic unitary representation, as in [C540](Yin_C_A0540_v1.md#relative-property-and-projective-comparison).
On its cyclic vector \(z\) acts by \(\lambda\) because the norms of \((\pi(z)-\lambda)\) applied to the selected vectors tend to zero.
Thus \(z\) acts by this scalar on the entire space by centrality.
The squared displacement sum on the cyclic vector is at most \(b\).
This contradicts (10) by Cauchy-Schwarz, proving (3).

### Passage to an arbitrary conjugacy class

For a fixed \(z\) satisfying (1) the conjugacy class must be finite by square summability.
Approximate \(Q\) in rank by projections over \(R_G\) as in [C417](Yin_C_A0417_v1.md#operations-and-limits).
The trace norm of a difference of projections is bounded by its rank, so the coefficient at the class average is still nonzero for some approximant.
By the [central dimension differences in C409](Yin_C_A0409_v1.md#central-supports-and-dimension-differences) some group-ring matrix kernel has nonzero coefficient at that same class.

Take left coset coordinates for \(C_G(z)\) as in the [finite-index calculation of C451](Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes).
The coefficient at \(z\) of the diagonal sum for the restricted matrix kernel is the sum of the old coefficients over the class.
It is nonzero and \(z\) is now central.
Take \(L\) generated by \(z\) and the labels of the restricted matrix, with no change to the coefficient by subgroup inclusion.
Equation (3) proves the relative property for \(L\), hence for all the indicated larger groups by restricting representations to \(L\).
This proves the implication from (1) without assumptions on \(G\) or its cardinality.

If the determinant alternative holds for \(C_G(z)\), the same nonzero coefficient in that centralizer already contradicts [C451, (1)](Yin_C_A0451_v1.md#statement).
Thus either exclusion gives (2).
For constant center-valued ranks the [comparison of C417](Yin_C_A0417_v1.md#center-valued-comparison) gives equality of the denominator and nilpotence index, also when both are infinite.
For finite denominator the argument at the [end of the comparison in C451](Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) uses just the support in (2).
The subgroup \(\Delta^+(G)\) is then finite, so the central summand projections of \(R_G\) lie in its finite group algebra and [C412](Yin_C_A0412_v1.md#a-test-on-matrices-over-the-original-group-ring) gives the division closure equality.
Finite denominator makes the rank closure equal to the regular closure.
For torsion-free \(G\) only one summand is possible and the denominator is its size.
Apply the [criterion of C131](Yin_C_A0131_v1.md#statement) for complete deletion.

### Scope and comparison

The search of 14 December 2026 UTC covered center-valued Atiyah, delocalized dimensions on infinite-order elements, central extensions and relative property (T).
We use the normalization of [Knebusch, Linnell and Schick, KLS17, Definition 2.1, p. 664](../audits/literature/KLS17/Yin_U001.md#center-valued-trace-and-dimension).
The Fourier support conclusion (2) is weaker than their [trace lattice](../audits/literature/KLS17/Yin_U001.md#the-permitted-trace-lattice-and-the-conjecture).
The argument here has no projective generation or bounded-torsion assumption.
The projective comparison in [C540](Yin_C_A0540_v1.md#relative-property-and-projective-comparison) starts with relative property (T).
Here it is a consequence of a nonzero coefficient.
The case of an infinite central subgroup with relative property (T) and no known determinant exclusion is left open.

## Current assessment

[Selected decision](#decision-reviewed-central-test)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T02:17 |
| status | open |
| reason | The rotation estimate, amplification, commutator lower bound, uniform constant and applications await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both exclusions, general groups, Fourier support, comparison and the finite-denominator case. The [Quantitative test](#a-quantitative-test-in-the-central-case) includes arbitrary and scalar central actions, constants and the variant with row and column vectors. |
| argument | [Argument](#argument) | Whole proof, including (4)–(10), the scalar extraction and the centralizer. |
| dependency | [C540](Yin_C_A0540_v1.md#crossing-an-event-boundary) | Rank of event commutators in a finite crossed product and the trace convention. |
| dependency | [C541](Yin_C_A0541_v1.md#producing-the-two-sets-of-characters) | Free row construction and scalar central fiber disintegration, here with a final block of rows. |
| dependency | [C248](Yin_C_A0248_v2.md#removing-one-dimension-and-passing-to-a-scalar) | Each fresh row removes one unit of nullity down to zero. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Preservation of trace, support and actual inverses. |
| dependency | [C417](Yin_C_A0417_v1.md#operations-and-limits) | Rank approximation and the [index comparison](Yin_C_A0417_v1.md#center-valued-comparison). |
| dependency | [C409](Yin_C_A0409_v1.md#central-supports-and-dimension-differences) | Central dimensions of images as differences of kernel dimensions. |
| dependency | [C451](Yin_C_A0451_v1.md#statement) | Finite-index coefficient, direct-power alternative and implications from just the Fourier support. |
| dependency | [C412](Yin_C_A0412_v1.md#a-test-on-matrices-over-the-original-group-ring) | Finite denominator, torsion subgroup and central projections. |
| dependency | [C131](Yin_C_A0131_v1.md#statement) | Criterion for complete deletion. |
| support | [KLS17](../audits/literature/KLS17/Yin_U001.md#center-valued-trace-and-dimension) | Journal Definition 2.1 and separate scope of Definition 1.2. |

### Decision reviewed-central-test

| Field | Value |
| --- | --- |
| date | 2026-12-14T02:44 |
| status | proved |
| reason | The two fiber sets have a common set of rotation orbits of controlled measure. The extra rows separate their projections, and the spectral estimate forces the displayed event commutator rank. Scalar extraction and restriction to the centralizer complete the implication. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both exclusions, general groups, Fourier support, comparison and the finite-denominator case. The [Quantitative test](#a-quantitative-test-in-the-central-case) includes arbitrary and scalar central actions, constants and the variant with row and column vectors. |
| argument | [Argument](#argument) | Whole proof, including (4)–(10), the scalar extraction and the centralizer. |
| dependency | [C540](Yin_C_A0540_v1.md#crossing-an-event-boundary) | Rank of event commutators in a finite crossed product and the trace convention. |
| dependency | [C541](Yin_C_A0541_v1.md#producing-the-two-sets-of-characters) | Free row construction and scalar central fiber disintegration, here with a final block of rows. |
| dependency | [C248](Yin_C_A0248_v2.md#removing-one-dimension-and-passing-to-a-scalar) | Each fresh row removes one unit of nullity down to zero. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Preservation of trace, support and actual inverses. |
| dependency | [C417](Yin_C_A0417_v1.md#operations-and-limits) | Rank approximation and the [index comparison](Yin_C_A0417_v1.md#center-valued-comparison). |
| dependency | [C409](Yin_C_A0409_v1.md#central-supports-and-dimension-differences) | Central dimensions of images as differences of kernel dimensions. |
| dependency | [C451](Yin_C_A0451_v1.md#statement) | Finite-index coefficient, direct-power alternative and implications from just the Fourier support. |
| dependency | [C412](Yin_C_A0412_v1.md#a-test-on-matrices-over-the-original-group-ring) | Finite denominator, torsion subgroup and central projections. |
| dependency | [C131](Yin_C_A0131_v1.md#statement) | Criterion for complete deletion. |
| support | [KLS17](../audits/literature/KLS17/Yin_U001.md#center-valued-trace-and-dimension) | Journal Definition 2.1 and separate scope of Definition 1.2. |
| review | [Independent finding R487](../audits/reviews/Yin_R_A0487_v1.md#finding) | All statements including the uniform constant, row and column variant, finite denominator and alternative on each centralizer. |
| support | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-conventions-and-singularities) | Section 1 on the mean of a linear factor in the displayed Jensen estimate. |
