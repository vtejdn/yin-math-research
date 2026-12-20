---
author: Yin
---

# Spectral inversion on the space of factorial laws

In the [early classical tests](../tasks/Yin_T_A0009_v1.md#flexible-milestones) the mass of simultaneous localization counts exactly the abelian part.
Here we keep the whole mass by using separate localization.
The spectral coordinates are the center-valued traces of words.
This gives a concrete formula for the usual decomposition of a trace into factorial traces, with further tests using the two copies of a marked algebra.

## Statement

### Factorial resolution of a marked law

Fix \(d\) bounded self-adjoint generators, initially contractions.
Write \(K\) for the space of their tracial laws with the topology of word moments.
Each law \(\lambda\) uses the faithful normal trace in its own tracial representation \(N_\lambda=W^*(X^\lambda)\).
We write \(\lambda(w)\) for the trace of \(w(X^\lambda)\).
A law is **factorial** if \(Z(N_\lambda)=\mathbb C\).
For a general tuple take real and imaginary parts and a common bound for rescaling.

Fix weights \(a_i>0\) summing to one and scales \(s_i>0\).
Use the same formula at every law for the map on the generated algebra
\[
  T(B)=\sum_{i=1}^d a_i(s_i/\pi)^{1/2}
      \int_{\mathbb R}e^{-s_i(X_i-y)^2/2}\,B\,e^{-s_i(X_i-y)^2/2}\,dy .
\]
Then \(\lambda\) has a unique Borel probability \(\mu_\lambda\) concentrated on factorial laws with barycenter \(\lambda\).
It is determined without a prior decomposition by
\[
 \int_K\prod_{j=1}^r\eta(w_j)\,d\mu_\lambda(\eta)
       =\lim_{m\to\infty}\lambda\!\left(\prod_{j=1}^r T^m(w_j(X))\right) .       \tag{1}
\]
All finite word lists are allowed, with adjoints represented by reversed words.
The measure is independent of the positive scales and weights.
The factorial laws are precisely the extreme points of \(K\).
The map \(\lambda\mapsto\mu_\lambda\) is affine and Borel.
For \(d\ge2\) its support can include nonfactorial laws.
The real and imaginary parts of the center-valued word traces generate the center of \(N_\lambda\).
Their joint law is \(\mu_\lambda\) in the moment coordinates on \(K\).

For every fixed polynomial matrix \(L\) one has the identity of summed singular measures and its consequences
\[
 \sigma_{\lambda,L}=\int_K \sigma_{\eta,L}\,d\mu_\lambda(\eta),\qquad
 (r,\nu,F_\epsilon,P)_{\lambda,L}
   =\int_K (r,\nu,F_\epsilon,P)_{\eta,L}\,d\mu_\lambda(\eta).           \tag{2}
\]
Use the input width for total mass and \(P\) for the omitted-zero logarithm, possibly \(-\infty\).
A presentation by polynomial equations on \(X^\lambda\) holds throughout the support.
When the tuple commutes this resolution is the usual joint measure on scalar evaluations.
Under a self-adjoint polynomial change of generators one first pushes laws forward and then resolves each image into factorial laws.
If the old coordinates are recovered by polynomials in the new ones, pushforward alone suffices.
All tuples used in a change of coordinates can be bounded by rescaling.

### A diagonal test of fiber size

For a pair of laws in the same marking let
\[
   q(\eta,\xi)=
    \sum_i (X_i^\eta\otimes 1-1\otimes (X_i^\xi)^{\rm op})^2,\qquad
   b(\eta,\xi)=(\eta\otimes\xi^{\rm op})(1_{\{0\}}(q(\eta,\xi))).
\]
Use the spatial tensor product in the respective tracial representations.
For factorial laws the exact formula is
\[
 b(\eta,\xi)=
 \begin{cases}
       n^{-2}, & \eta=\xi,\quad N_\eta\simeq M_n(\mathbb C),\\
       0, & \text{otherwise}.
 \end{cases}                                                            \tag{3}
\]
In particular the Borel function \(b(\eta,\eta)\) at a factorial point records its matrix size or its infinite dimension.
The two ways of coupling the spectral measures give
\[
 \begin{split}
 \int b(\eta,\eta)\,d\mu_\lambda(\eta)
       &=\sum_{n\ge1} n^{-2}\mu_\lambda\{\eta:N_\eta\simeq M_n\},\\
 b(\lambda,\lambda)
       &=\sum_{n\ge1} n^{-2}
          \sum_{\eta:\,N_\eta\simeq M_n}\mu_\lambda(\{\eta\})^2 .
 \end{split}                                                            \tag{4}
\]
In the second line only the atoms contribute.
For \(n=1\) the mass in the first line is precisely the trace of the largest abelian summand.
For every \(n\), the corresponding mass is recovered by the distribution of \(b(\eta,\eta)\) on factorial laws, including nonatomic parts.

## Argument

### Central coordinates

The simplex theorem for tracial states and the use of the center-valued trace are classical.
Compare [Blackadar and Rørdam, Theorem 1.1](../literature/pdf/BR26--arxiv-v2.pdf#page=1) and [their finite part of the bidual](../literature/pdf/BR26--arxiv-v2.pdf#page=9).
We give the inversion argument for the marked tracial representation, including uniqueness.

The countable word coordinates of \(K\) lie in closed unit disks.
They satisfy normalization, conjugation, the trace identities, positivity and
\[
           \lambda(p^*x_i^2 p)\le\lambda(p^*p)
\]
for all polynomials and indices.
These are closed conditions and suffice by the [bounded tracial construction](Yin_C_A0844_v1.md#which-germs-occur).
Thus \(K\) is compact metrizable and convex.
A law determines its generated tracial representation, including the operator relations.
Indeed equality of word pairings identifies the dense polynomial vectors and intertwines the generators.

Write \(Z=Z(N_\lambda)\), \(z_w=E_Z(w(X))\).
The \(z_w\) generate \(Z\) as a von Neumann algebra.
In fact the linear span of the words is dense in \(L^2(N_\lambda)\), so their projections have dense span in \(L^2(Z)\).
Each bounded element of \(Z\) is then fixed by expectation onto the von Neumann algebra generated by these projections, by the orthogonal projection description of [AP18, Theorem 9.1.2](../literature/pdf/AP18.pdf#page=146).

Use the Gelfand representation on the unital abelian \(C^*\)-algebra generated by the \(z_w\).
At each character their values give a law, since \(E_Z\) is positive, tracial and unital, and hence carries the conditions above into central identities and inequalities.
This embeds the compact character space in \(K\).
Let \(\mu_\lambda\) be the image of its trace measure.
Faithfulness gives this image as the full support.
Taking finite lists of real and imaginary parts, the [three inversions in C847](Yin_C_A0847_v1.md#recovery-by-three-kernels) give the same finite-dimensional distributions.
In particular its barycenter is \(\lambda\).

By [C848, (3)](Yin_C_A0848_v1.md#recovering-the-full-relative-commutant), \(T^m(B)\to E_Z(B)\) in \(L^2\) for \(B\in N_\lambda\).
The iterations preserve the operator norm bound.
Indeed the column of heat factors, with the indicated scalar weights under integration, is an isometry since the integrated sum of their squares is the identity.
Compression of pointwise action by \(B\) gives \(T(B)\).
Thus convergence of products in (1) follows by telescoping in \(L^2\).

At each fixed \(m\) the trace on the right of (1) is continuous affine in \(\lambda\).
To see this, approximate the heat integrals uniformly over all self-adjoint contractions, first truncating the tails using \(e^{-s_i(|y|-1)_+^2}\), then using scalar polynomial approximation on the fixed compact intervals.
Finite compositions and products on bounded balls are therefore uniformly approximable by polynomials in the generators, with coefficients independent of the law.
Their traces are linear in the moments.
These arguments apply also to expressions such as \(\|T^m(w)\|_2^2\).
Consequently (1) makes \(\mu_\lambda\) affine and Borel by uniform density of the moment polynomials in \(C(K)\).
That density follows from Stone–Weierstrass since the conjugate of a word coordinate is the reversed word coordinate.

### Why the measure is concentrated on factors

For each word set
\[
       D_w(\eta)=\lim_{m\to\infty}
                \big(\|T^m(w)\|_{2,\eta}^2-|\eta(w)|^2\big)
           =\|E_{Z(N_\eta)}(w)-\eta(w)\|_{2,\eta}^2.                \tag{5}
\]
These nonnegative Borel functions vanish simultaneously exactly on factorial laws by the density argument above.
The first term inside the limit has integral \(\|T^m(w)\|_{2,\lambda}^2\) by the uniform polynomial approximation and the barycenter property.
Its limit is \(\|z_w\|_2^2\).
The second term already has this integral by the central construction.
Bounded convergence gives \(\int D_w\,d\mu_\lambda=0\).
There are only countably many words.
Thus the measure is concentrated on the Borel set of factorial laws.

If another probability concentrated there has the same barycenter, integrate the finite-\(m\) expression on the right of (1) against it.
One gets that same expression evaluated at \(\lambda\).
On factorial laws the limit is the product of the scalar word traces.
Bounded convergence proves agreement on all moment polynomials, giving uniqueness.
In particular a factorial law has representing probability its point mass.
If it were a nontrivial convex combination, the affineness just proved would force the same point mass for each constituent, hence the same law.
A nonfactorial law has a nonconstant real or imaginary central coordinate and decomposes by conditioning its measure on a strict cut of that coordinate with positive measure on both sides.
The two barycenters differ there.
This proves the assertion about extreme points.

For an example about support take the normalized matrix laws of
\[
                \begin{pmatrix}1&0\\0&-1\end{pmatrix},\qquad
           n^{-1}\begin{pmatrix}0&1\\1&0\end{pmatrix}
                  \qquad(n=1,2,\ldots)
\]
and add zero coordinates if needed.
All are factorial and their limit is a nontrivial mixture of two scalar laws.
The mixture of the sequence with weights \(2^{-n}\) has this nonfactorial limit point in the support of its unique resolution.

### Transport of the data

Moments of \(L^*L\) are sums of word traces and its norm is bounded uniformly in \(K\) for fixed coefficients and degree.
Uniform approximation proves (2) against continuous functions of the singular value and hence as finite measures.
The kernel and rank formulas follow by Borel integration.
For \(P\) the positive part is bounded and the negative part uses monotone convergence with value zero assigned at zero.
This includes the case where the individual logarithms are finite almost everywhere but their negative parts have infinite integral.
For a relation \(p\) use the continuous nonnegative coordinate \(\eta(p^*p)\).
If it vanishes in mean it vanishes on the whole support, so this conclusion holds simultaneously for any family of relations.
For a commuting tuple this forces commutation on the support, hence scalar coordinates almost everywhere by factoriality.
The resulting scalar measure agrees with the joint one by its moments.

Let \(g\) be a self-adjoint polynomial tuple on the bounded coordinates and write \(g_*\eta\) for its law, rescaled if needed.
It depends continuously on \(\eta\).
The probability
\[
              \int_K \mu_{g_*\eta}\,d\mu_\lambda(\eta)
\]
is well defined by Borel measurability, is concentrated on factorial laws in the target space and has barycenter \(g_*\lambda\).
This gives the transport formula by uniqueness.
A polynomial inverse on the input holds on the support by the relation argument, preserving the generated algebra and therefore factoriality there.
Without such preservation even a single matrix factor can split, for example on retaining only the first of the displayed two matrices.

### Two representations of the same words

For the single-factor calculation compare [Connes and Shlyakhtenko, pp. 12–13](../literature/pdf/CS05--arxiv-v1.pdf#page=12), especially the Hilbert–Schmidt argument in Proposition 2.7 and the factors in Corollary 2.8 and Proposition 2.9.
Here the two input laws may be different.
The function \(b\) is the decreasing limit of the traces of \(\exp(-m q)\), which are continuous in the two laws by uniform polynomial approximation.

Use \(H_\eta=L^2(N_\eta,\eta)\), \(H_\xi=L^2(N_\xi,\xi)\).
The tensor \(a\otimes c^{\rm op}\) gives the rank-one map \(h\mapsto a\,\xi(ch)\) from \(H_\xi\) to \(H_\eta\).
Here \(\xi\) denotes the trace on the second algebra as well.
Inner products of such maps are precisely the tensor inner products, and the maps span a dense subspace of the Hilbert–Schmidt class.
Left multiplication by \(1\otimes x^{\rm op}\) replaces \(c\) by \(cx\), giving composition on the right by left multiplication by \(x\) on \(H_\xi\).
Thus the zero space of \(q\) consists of Hilbert–Schmidt intertwiners of the marked left actions.
The tensor trace is faithful, so the mass at zero is positive exactly when there is a nonzero such intertwiner.

Suppose the two generated algebras are factors.
For a nonzero intertwiner \(U\), \(U^*U\) commutes with the second generators.
Any positive eigenvalue has a nonzero finite-dimensional eigenspace which reduces them, and \(U\) maps it bijectively to a reducing subspace for the first algebra.
The unitary obtained by dividing this restriction by the square root of the eigenvalue intertwines the restricted tuples.
These are nonzero normal representations of the respective factors and hence faithful.
Indeed a weakly closed two-sided ideal of a von Neumann algebra is generated by a central projection, obtained as the join of the supports of its positive elements by spectral calculus and weak closure.
Thus each factor is finite dimensional and hence a full matrix algebra.
The unitary identification of the images preserves the unique normalized trace of a full matrix algebra, so the two laws agree.

Conversely, for the same matrix law use its one tracial representation.
The commuting maps on \(L^2(M_n)\) for the left action are exactly right multiplications by matrices, since the map is determined by its value on the identity.
This gives kernel dimension \(n^2\) in the \(n^4\)-dimensional tensor Hilbert space.
The normalized trace of left action is the normalized tensor trace, giving \(1/n^2\) as claimed.
The size classes in (4) are Borel by (3) and (5).

For independent draws, polynomial moments of the tensor letters integrate against the product of the two resolution measures by (1) with \(r=1\) on each side.
Approximate the exponentials as above and let \(m\to\infty\).
This gives the integral of \(b(\eta,\xi)\) against the product measure.
On the diagonal this measure counts the squared masses of the atoms.
For one shared draw the weighting instead gives the first line of (4).
Its regularized approximants can be computed without any products of discontinuous functions of the law.
For each fixed heat time and polynomial approximation of the exponential, the required products of two word traces come from (1).
Take the iteration limit first, the polynomial approximation next and the diagonal heat limit last.

Finally for a fixed \(s\) the simultaneous heat mass of [C847](Yin_C_A0847_v1.md#statement) integrates against \(\mu_\lambda\) by (2) or direct word approximation and the Gaussian bound.
It is at most one.
Its limit in each factor is one precisely for a scalar factor and zero otherwise.
Bounded convergence and the same limit at \(\lambda\) identify the size-one mass with \(\tau(e)\).

For example take a fixed generating self-adjoint pair of \(M_n\) and a third scalar coordinate with a diffuse real law in \([0,1]\), using the tensor product trace.
A real diagonal matrix with distinct entries and a self-adjoint matrix with all entries nonzero give such a pair after rescaling, by multiplying with the diagonal spectral projections on both sides.
At each value of the last coordinate the law is factorial.
The resulting resolution is nonatomic by the third coordinate and uniqueness.
The two tests in (4) then give \(1/n^2\) and zero respectively.

## Current assessment

[Selected decision](#decision-reviewed-factorial-resolution)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T03:05 |
| status | open |
| reason | Check the recovery of the factorial measure, its action on data and the two tensor couplings, including non-atomic laws. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Factorial resolution by iterated heat tests, transport and singular measures, matrix-size classification and the difference between two diagonal masses. |
| argument | [Argument](#argument) | Center-valued coordinates, the word variance test, uniqueness, finite spectral integration and Hilbert–Schmidt intertwiners. |
| dependency | [C844](Yin_C_A0844_v1.md#decision-reviewed-spectral-model) | The tracial representation and recovery of marked laws from the original germ. |
| dependency | [C847](Yin_C_A0847_v1.md#decision-reviewed-joint-mass) | Continuous inversion for finite commuting tuples and the limiting joint mass. |
| dependency | [C848](Yin_C_A0848_v1.md#decision-reviewed-localization) | Iteration of the separate heat maps in the generated algebra. |
| support | [AP18](../literature/pdf/AP18.pdf#page=146) | Orthogonal projection interpretation of conditional expectation. |
| support | [BR26](../audits/literature/BR26/readme.md#unaudited-discovery-overview) | Classical simplex theorem and the center-valued trace for comparison. |
| support | [CS05](../audits/literature/CS05/readme.md#comparison-with-the-zeroth-invariant) | Hilbert–Schmidt comparison and the product weights of matrix factors. |

### Decision reviewed-factorial-resolution

| Field | Value |
| --- | --- |
| date | 2026-12-20T03:10 |
| status | proved |
| reason | Finite heat iterations give an inversion on word coordinates. The variance computation proves concentration, the product formula gives uniqueness, and the two tensor couplings explain exactly which finite-dimensional fibers survive. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Factorial resolution by iterated heat tests, transport and singular measures, matrix-size classification and the difference between two diagonal masses. |
| argument | [Argument](#argument) | Center-valued coordinates, the word variance test, uniqueness, finite spectral integration and Hilbert–Schmidt intertwiners. |
| dependency | [C844](Yin_C_A0844_v1.md#decision-reviewed-spectral-model) | The tracial representation and recovery of marked laws from the original germ. |
| dependency | [C847](Yin_C_A0847_v1.md#decision-reviewed-joint-mass) | Continuous inversion for finite commuting tuples and the limiting joint mass. |
| dependency | [C848](Yin_C_A0848_v1.md#decision-reviewed-localization) | Iteration of the separate heat maps in the generated algebra. |
| support | [AP18](../literature/pdf/AP18.pdf#page=146) | Orthogonal projection interpretation of conditional expectation. |
| support | [BR26](../audits/literature/BR26/readme.md#unaudited-discovery-overview) | Classical simplex theorem and the center-valued trace for comparison. |
| support | [CS05](../audits/literature/CS05/readme.md#comparison-with-the-zeroth-invariant) | Hilbert–Schmidt comparison and the product weights of matrix factors. |
| support | [ISV25](../literature/pdf/ISV25--arxiv-v2.pdf#page=2) | The paragraph before Theorem A recalls the classical factorial characterization of extreme traces, proved locally here. |
| review | [R804](../audits/reviews/Yin_R_A0804_v1.md#finding) | Independent inspection of (1)–(5), all transport statements and both coupling formulas, including the classical attributions. |
