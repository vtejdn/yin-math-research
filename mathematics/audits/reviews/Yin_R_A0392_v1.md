---
author: Yin
---

# Independent review of central Fourier coefficients from the trace pairing

## Trace pairing

At 2026-12-13T07:08 UTC I completed the independent review for Yin of the [worktree candidate dated 2026-12-13T06:59 UTC](../../claims/Yin_C_A0450_v1.md#decision-trace-pairing).
I received the task objectives, the fixed candidate and the review questions in a separate context.
I had no role in the development or repair of the argument and saw no drafts, development discussion, proposer defenses or earlier verdict on this candidate.
I reconstructed the argument and reported my first findings before consulting the earlier reviews of its inputs.
I checked the cited results at the scopes below and compared the trace formula with Simon's published proof.

The [argument](../../claims/Yin_C_A0450_v1.md#argument) establishes the full [statement](../../claims/Yin_C_A0450_v1.md#statement).
In particular, the same projection works for all \(\lambda,N\) and all the allowed lists of distinct scalars.
The sum of squares computes a coefficient of the quotient by the radical.
For example, over the trivial group the diagram \((J_2(0),I_2)\) has a two-dimensional endomorphism space, but the strict upper shift spans the radical since both vertex matrices are identical upper triangular Toeplitz matrices.
The transfer requires the stated integral kernel tests on direct powers.
It supplies no unconditional vanishing, scalar integrality, zero-divisor assertion or deletion theorem.

### Traces, supports and the coefficient field

For a partial isometry \(W\) over \(M_G\) with finitely many rows and columns, cyclicity of the summed trace and centrality of \(g\) give
\[
  \operatorname{tr}_G(g^{-1}WW^*)
  =\operatorname{tr}_G(W^*g^{-1}W)
  =\operatorname{tr}_G(g^{-1}W^*W).
\]
Thus the coefficient of the source of a bounded equivariant map is the sum of those of the kernel and the closure of the image.
For an affiliated matrix the polar partial isometry between its two supports is again bounded.
On affiliated columns the image is exactly the module of the final support by the relative inverse.
For a map restricted to a projection module one first multiplies on the right by that projection.
The estimate \(\lvert c_g(p)\rvert\le\operatorname{tr}_G(p)\) follows by compressing the unitary to \(p\).

I checked the [regularity input](../literature/JZ19/Yin_U001.md#regular-closure-definitions) with the [primary source checks in R350](Yin_R_A0350_v1.md#source-completeness-and-limits).
The inherited positive definite involution gives matrix regularity, and a rectangle can be put in an off-diagonal block of a square matrix.
Uniqueness identifies the relative inverse with the one in the ambient affiliated ring.
In the [coordinate construction](../../claims/Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) checked in [R172 v2](Yin_R_A0172_v2.md#whole-finding), \(y=x^*w\) places \(y\) on the initial support of \(x\), while \(x^*(xy-v)=0\) prescribes \(xy\) as the final support applied to \(v\).
These equations give precisely \(y=x^{[-1]}v\), also for \(x=0\).
The graph construction and the parallel construction for adjoints use only group-ring coefficients over \(F\) since \(F\) is closed under conjugation.
The unknown columns still range over \(U_G\).
If \(L\) selects the output of this system \(Y\), its image on \(\ker_U Y\) is the required projection module and its kernel there is \(\ker_U Y'\) with zeros inserted at the selected coordinates, where \(Y'\) retains just the other columns.
The polar identity therefore gives \(b_g(Y)-b_g(Y')\), as in [C409, (7)](../../claims/Yin_C_A0409_v1.md#central-supports-and-dimension-differences) and [R351](Yin_R_A0351_v1.md#nilpotence-index).
An empty kernel term can be represented by an identity matrix.

### The Hilbert space quotient and the two actions

Use right translations \(R_h\) in the group basis.
On a rank-one operator the two actions give
\[
 R_h(vw^*)R_k^{-1}=(R_hv)(R_kw)^*
 \quad\longleftrightarrow\quad R_hv\otimes\overline{R_kw}.
\]
Thus the two coordinates act separately and the second uses the conjugate representation.
In these bases the translation matrices are real.
Precomposition with \(A\) acts by \(\overline{A^*}\) on the second factor, so it transposes the matrix indices and inverts group elements.
The adjoint equations use \(A^*T_1^*=T_0^*A^*\) and the corresponding relation for \(B\).
Consequently both orthogonal projections \(P,Q\) are kernel projections of finite \(F[G^2]\)-systems.
No equivariance of an individual Hilbert–Schmidt operator is used.

The intertwiner equations are bounded in Hilbert–Schmidt norm.
With the Hilbert space inner product linear in its first variable, (2) is \(\langle T,S^*\rangle_{HS}\), bounded by the product of the two norms.
Its radical is the closed subspace \(\mathcal H\cap\ker Q\).
The quotient in the Hilbert space norm is complete and identifies isometrically with the orthogonal complement of this radical in \(\mathcal H\).
Since \(\ker(QP)=\ker P\oplus(\mathcal H\cap\ker Q)\), the projection \(\Pi\) onto the quotient space in this representation is the initial support of \(QP\).
This gives a single matrix over \(R_F(G^2)\), independently of any choice of pencil parameter or finite diagram.

For a nonzero finite indecomposable diagram \(C\), the two Hom spaces are closed in finite sums of regular or conjugate regular spaces.
For \(u\) in the first space the form \(d_C\beta_C(v,u)\) is its Hilbert inner product with \(v^*\).
The projection to \(\mathcal V_C^*\) therefore has initial space \(\mathcal U_C^0\) and final space \((\mathcal V_C^0)^*\) after taking the closure of the range.
Its polar isometry identifies their central coefficients.
The antiunitary taking \(v\) to \(v^*\) conjugates the projection matrix in the regular bases up to a coordinate permutation.
As \(g^{-1}\) is real in those bases, the coefficient on \(\mathcal V_C^0\) equals \(\overline{a_C(g)}\).
An isomorphism of finite diagrams gives bounded invertible changes on the two Hom spaces preserving the pairing by cyclicity.
It identifies the radicals and induces equivariant isomorphisms on the quotients, so the coefficient depends only on the class.

### Finite-rank detection and the completed tensor product

On a nonzero finite indecomposable diagram every endomorphism has one eigenvalue because the generalized eigenspaces at both vertices give subdiagrams.
That eigenvalue equals the total trace divided by \(d_C\).
Subtracting it times the identity leaves a singular endomorphism, whose product with any other endomorphism is still singular and hence has zero trace.
This proves multiplicativity of the normalized trace.
An invertible composite through another indecomposable would exhibit a split summand there by taking the inclusion and a left inverse.
Its complementary idempotent must vanish, forcing isomorphism.
These arguments also apply when one vertex is zero.
Cyclicity on the finite diagram then gives (5) with the factor \(d_C\), and gives zero between distinct classes.

For \(T,S\in\mathcal H\) with nonzero pairing, \(ST\) on the direct sum is trace class with that same nonzero trace.
It has an isolated nonzero eigenvalue \(\mu\) of finite algebraic multiplicity by the trace and spectral results checked below.
The two resolvents on one enclosing circle intertwine both arrows, since \(ST\) does.
Their contour projection \(E\) is a block diagonal endomorphism, with zero component allowed at either vertex.
On its finite-dimensional range \(ST\) is \(\mu\) plus a nilpotent, and \(EST\) vanishes on the complementary invariant kernel of \(E\).
Thus \([T,ES]=\mu\dim_{\mathbb C}\operatorname{ran}E\ne0\), even for a nonorthogonal projection.
The images of the two components of a finite-rank intertwiner form a finite diagram through which it factors.
Induction on total dimension splits this diagram into finitely many indecomposables.
This proves detection by the stated products without a density hypothesis on finite-rank intertwiners.

At vertex \(i\), the contraction defining \(uv\) sums \(\dim C_i\) diagonal tensor components, with norm bounded by \(\sqrt{\dim C_i}\) by Cauchy–Schwarz.
The two off-diagonal vertex components are discarded.
This supplies boundedness on the Hilbert space tensor product, which would not follow from a bilinear norm estimate alone.
Products with a radical input project to zero by (5), the cross-class vanishing and detection.
On each pair of complements the continuous linear functionals supplied by (3) have dense spans in the respective Hilbert duals, since their common annihilators are zero under Hilbert space duality.
The resulting elementary product functionals separate the completed tensor product, by density of simple tensor spans of their representing vectors.
Testing with the products for one class in (5) annihilates all other classes, and removing the radical by \(\Pi\) does not change any test.
Hence the projected map is injective on each finite direct sum.

Let \(Z\) be the closed span of all projected products.
Adjunction interchanges the two translations and conjugates scalars.
Thus \(Z^*\) is invariant and its projection has the same trace at the identity as that of \(Z\), by interchanging the matrix indices and group coordinates.
The orthogonal projection from \(\operatorname{ran}\Pi\) to \(Z^*\) has zero kernel by detection and the radical subtraction.
It gives \(\dim_{G^2}\operatorname{ran}\Pi\le\dim_{G^2}Z\).
Inclusion in the opposite direction and faithfulness in the finite ambient module prove equality of the subspaces.
This argument needs neither a bounded inverse for the trace pairing nor closedness of the product images.

For a finite set of classes, polar decomposition of the injection identifies the coefficient of its closed image with the sum of the coefficients on its tensor factors multiplied in pairs.
The product trace gives \(\lvert a_C(g)\rvert^2\) per class and \(a_C(1)^2\) at the identity.
The latter sums are bounded by \(n^2+m^2\), so only countably many classes have nonzero support.
Normality on the increasing image projections and \(\lvert a_C(g)\rvert\le a_C(1)\) give (4) with absolute convergence.
No orthogonality of the images of distinct classes is needed.

### The rectangular pencil and the estimate

I checked the [chain and graph calculations](../../claims/Yin_C_A0449_v1.md#argument) against [R391](Yin_R_A0391_v1.md#products-with-the-limit).
They hold here without a strict rank drop.
For \(C_k\) the identity arrow forces both endomorphism matrices to coincide, and commutation with the upper Jordan shift forces constant superdiagonals and zeros below the diagonal.
Thus an idempotent is zero or the identity, and distinct lengths give distinct indecomposables.

Write \(C:=A-\lambda B\).
The graph \(v\mapsto(v,Bv)\) on chains is a bounded equivariant isomorphism onto the first Hom space, with inverse given by the first vertex.
In the opposite direction the rows satisfy \(w_i^*C=w_{i+1}^*B\), with \(w_{k+1}=0\).
In particular these rows are precisely the adjoints of columns in \(\ker D_k^*\).
For \(i>1\) one has \(w_i^*Bv_i=w_{i-1}^*Cv_i=w_{i-1}^*Bv_{i-1}\).
Both vertices therefore contribute \(k\) times \(w_1^*Bv_1\) and normalization divides by \(2k\).
This explains why the parameter appears as \(\lambda\) in the row equation despite conjugation in the adjoint matrix.

Put \(Q_k:=\pi_{\ker D_k^*}\) and \(Jv:=(Bv_1,0,\ldots,0)^{\mathsf T}\).
The radical pulled back to Hilbert chains is the kernel of the stacked bounded equations \(D_kv=0,\ Q_kJv=0\).
Their kernel projection represents the same equations on affiliated columns.
There \(Q_kJv=0\) holds exactly when \(D_ky=Jv\) has a solution, by the final support identity.
Such a \(y\) supplies a chain \((v_1,y_1,\ldots,y_k)\), and every chain of length \(k+1\) gives both a length \(k\) truncation and such a tail.
Only the first component needs to be preserved.
The two first-coordinate maps thus have images \(V_k,V_{k+1}\) and the identical kernel of chains starting at zero.
Subtracting the two coefficient identities proves (6), without inferring an exact Hilbert lifting from a closed image.
That common kernel is a copy of the shorter chain kernel, with the zero space at \(k=1\), giving (7) by iteration.

For the comparison in (8) the companion update is a scalar column times the last coordinate row tensored with \(B\).
Its image has dimension at most \(m\), including when \(B\) is singular.
Distinct roots give a similarity, acting on the two block coordinates with the respective identity amplifications, to the blocks \(C-(t_j-\lambda)B=A-t_jB\).
This preserves the kernel coefficients even for nonunitary changes of basis.
Restriction of the difference to either kernel has kernel their intersection.
The two complementary projections therefore each have trace at most \(m\), proving (8).
Moreover,
\[
 a_1-\frac1N\sum_{k=1}^N a_k
 =\sum_{j=1}^{N-1}\frac{N-j}{N}(a_j-a_{j+1}).
\]
The sum \(\sum_{j=1}^{N-1}\lvert a_j-a_{j+1}\rvert^2\) is at most \(D\) by (4) and (6).
Cauchy–Schwarz gives the stated \(\sqrt{ND}\) bound, including the empty sum for \(N=1\).
Combining with (8) gives (1) with the unnormalized error \(2m/N\).
This also allows \(t_j=\lambda\) or \(B=0\).

### Field towers, cardinality and limits

Vanishing on the square over \(F\) kills \(D\) by the two kernel terms.
The tests on the original group over \(F\) then allow \(N\) to tend to infinity in (1).
One clears denominators chosen nonzero at \(\lambda\), also for algebraic \(\lambda\).
The equations \(x_j=z x_{j-1}\) make the polynomial kernel at \(\lambda\) the domain of a bounded equivariant graph isomorphism onto the affine kernel, with bounded coordinate inverse.
Thus they preserve the central coefficient.
After clearing integer denominators the induction invariant at \(K_j\) is vanishing on all \(G^{2^\ell}\) for \(0\le\ell\le s-j\), always at the corresponding repeated central element.
The next step uses adjacent levels \(\ell,\ell+1\), so the assertion holds down to \(\ell=0\), including the rational case \(s=0\).
Any complex group-ring matrix needs only finitely many such adjunctions by using \(i\) and the real and imaginary parts separately.

I checked the [subgroup inclusion](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) with [R275](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring).
Only its right coset decomposition is used, independently of any division-ring hypothesis.
For each finite test take the subgroup generated by \(g\) and all coordinates of the supports.
Kernels, adjoints, relative inverses and supports act identically on each right coset, and the coefficient at the specified element is read in the identity coset.
This also covers both sides of (4), since for each finite \(C\) the Hom equations and the supports of their pairing use the same subgroup with complex scalar matrices.
Thus the separable Hilbert space argument suffices for arbitrary discrete groups.
The integral hypotheses descend to this subgroup by the very same coefficient identity.

The finite system argument applies separately to every projection over \(R_{\mathbb C}(G)\).
For the rank closure I checked [C417, (8)](../../claims/Yin_C_A0417_v1.md#operations-and-limits) with [R359](Yin_R_A0359_v1.md#rank-filtrations).
Each of the three terms has rank at most that of the matrix difference, so relative inverses and hence left supports are rank continuous.
Taking left supports of matrix approximants gives projections \(p_j\) over the regular closure converging in rank to the specified projection \(p\).
Since \(-I\le p_j-p\le I\), the absolute coefficient error is bounded by \(\operatorname{tr}_G\lvert p_j-p\rvert\le\operatorname{rk}(p_j-p)\).
This proves the assertion and its contrapositive without requiring finite group support for the limit projection.

### Source completeness and limits

The source evidence suffices at the stated scope.
I read [Loreaux and Weiss, 2018, p. 146](../../literature/pdf/LW18--author.pdf#page=2) for cyclicity of Hilbert–Schmidt products and Theorem 2.
On 13 December 2026 UTC I followed up their attribution by searching for Lidskii's trace formula and a proof for quasinilpotent trace-class operators.
The [journal article by Simon](https://math.caltech.edu/SimonPapers/74.pdf#page=15) gives a direct proof, sufficient without identifying the earliest version.
I checked the separable Hilbert space and trace conventions on [p. 244](../../literature/pdf/Sim77--author.pdf#page=1), the nonzero spectral projection and multiplicity on [p. 247](../../literature/pdf/Sim77--author.pdf#page=4), and the passage from Theorem 4.2 to [Corollary 4.3 on p. 258](../../literature/pdf/Sim77--author.pdf#page=15) by comparing the linear coefficients of the determinant.
The trace-class product need not be normal.
I also checked [Kato, corrected second edition, 1995 reprint, III, Theorem 6.17 and (6.19)](../../literature/pdf/Kat95.pdf#page=201), [algebraic multiplicity on p. 181](../../literature/pdf/Kat95.pdf#page=204) and [Theorem 6.26 on p. 185](../../literature/pdf/Kat95.pdf#page=208).
Only a nonzero spectral value of a compact operator is used.
The restricted difference from that scalar is nilpotent on the finite spectral subspace and invertible on the complement, giving exactly the generalized eigenspace.
I accept these external results at their checked statements and applications without a new full proof audit of the determinant or spectral theory.

I checked the [Section 9 comparison](../literature/JZ19/Yin_U001.md#hilbert-schmidt-mechanism) and [single-operator statement](../../claims/Yin_C_A0002_v1.md#statement) with the [independent review of its corrected scope](Yin_R_A0003_v1.md#whole-argument-finding).
The single-operator centralizer estimate and the corrected distinct-parameter injection are comparisons only.
None of those earlier findings supplies the trace quotient formula or the passage to the larger coefficient field.
The review covers the fixed proof and its actual interfaces, without extending the prior reviews or certifying completion of any Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Trace pairing](#trace-pairing) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Trace pairing](#trace-pairing) | [Statement](../../claims/Yin_C_A0450_v1.md#statement) | Both assertions for every discrete group and central element, the single projection, (1), (4), all towers and the converse for rank closure projections. |
| [Trace pairing](#trace-pairing) | [Argument](../../claims/Yin_C_A0450_v1.md#argument) | Entire proof (1)–(8), completed tensor products, radical detection, both actions, chains, scalar tests, all field steps and limits. |
| [Trace pairing](#trace-pairing) | [Affiliated inclusion](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Right coset copies and preservation of supports and coefficients, including direct products. |
| [Trace pairing](#trace-pairing) | [Regular closures](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Positive definite involution, relative inverses, finite matrix regularity and kernel projections. |
| [Trace pairing](#trace-pairing) | [Coordinate images](../../claims/Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) | Graphs of relative inverses on affiliated columns, including the check over the specified field. |
| [Trace pairing](#trace-pairing) | [Central differences](../../claims/Yin_C_A0409_v1.md#central-supports-and-dimension-differences) | Coordinate subtraction in (7) paired with a central unitary. |
| [Trace pairing](#trace-pairing) | [Trace formula](../../literature/pdf/LW18--author.pdf#page=2) | Theorem 2 and cyclicity for Hilbert–Schmidt products, p. 146. |
| [Trace pairing](#trace-pairing) | [Direct proof of the trace formula](../../literature/pdf/Sim77--author.pdf#page=15) | Corollary 4.3 from Theorem 4.2 on p. 258, with the conventions on pp. 244 and 247. |
| [Trace pairing](#trace-pairing) | [Spectral projections](../../literature/pdf/Kat95.pdf#page=201) | III, Theorems 6.17 and 6.26, pp. 178–181 and 185, isolated nonzero compact spectrum and finite algebraic multiplicity. |
| [Trace pairing](#trace-pairing) | [Chains and linearization](../../claims/Yin_C_A0449_v1.md#argument) | Rectangular chains and first-coordinate images without strict drop, scalar denominator clearing and affine graph. |
| [Trace pairing](#trace-pairing) | [Rank closure](../../claims/Yin_C_A0417_v1.md#operations-and-limits) | Approximation by regular projections and passage to the coefficient limit. |
| [Trace pairing](#trace-pairing) | [Centralizers](../literature/JZ19/Yin_U001.md#hilbert-schmidt-mechanism) | Tensor convention and scope of Propositions 9.3, 9.7 and 9.9. |
| [Trace pairing](#trace-pairing) | [Spectral chains](../../claims/Yin_C_A0002_v1.md#statement) | Distinct-parameter single-operator injection and lower bound for comparison. |
