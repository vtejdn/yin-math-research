---
author: Yin
---

# Scalar minimization for heights on an arbitrary group with the determinant bound

On 16 December 2026 UTC the main researcher for Yin asked whether the finite quotient hypothesis in [C730 (2)](Yin_C_A0730_v1.md#statement) can be removed, suggesting the use of rational central components and number fields.
I developed the following proof as a delegated researcher for [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0007](../tasks/Yin_T_A0007_v4.md#contract) and [A0008](../tasks/Yin_T_A0008_v2.md#contract) along [S42](../strategies/Yin_S_A0042.md#route).
It uses [C724](Yin_C_A0724_v1.md#statement) and [C725](Yin_C_A0725_v1.md#statement) on an abelian subgroup which may have both torsion and elements of infinite order.
The main estimate is a bound for polynomial combinations of two powers, proved below by comparing the volume of a lattice with that of its kernel.

## Statement

Let \(G\) be any discrete group satisfying \(D(G)\), the nonnegativity of the omitted-zero logarithmic Fuglede–Kadison determinant \(\mathcal P\) for integral square matrices over \(G\).
Use left convolution, canonical trace \(\tau\) and its unnormalized sum \(\operatorname{tr}\) on matrix diagonals.
Use \(d(W)=\operatorname{tr}P_W\) for the dimension of a subspace with orthogonal projection \(P_W\) and take all sums and images closed.
Let \(R_{\mathbb Q}(G)\) be the actual \(*\)-regular closure of \(\mathbb QG\) in the affiliated algebra and \(E_{\mathbb Q}(G)\) its rank closure.
A subspace over either ring has orthogonal projection over that ring.
For a real symmetric positive definite scalar matrix \(C\) of size \(n\), write
\[
  \ell_W(C)=\operatorname{tr}_{W}\log(P_W C P_W|_W),\qquad
  J_C(W)=2h(W)+\ell_W(C),
\]
using the inherited trace, with zero for the zero corner.
Here \(h\) is a height as in [C676, condition 2](Yin_C_A0676_v1.md#statement), on subspaces over \(R_{\mathbb Q}(G)\) in all sizes.
For \(t\in\mathbb R\) put
\[
   b_C(t)=\min_{V\le\mathbb Q^n}
           \{\log\det(D_V^* C D_V)+t\dim V\},
\]
where the columns of \(D_V\) form a basis of \(V\cap\mathbb Z^n\).
The zero trial uses the empty determinant.

There exists a single height \(h\) such that for every \(n,C,t\),
\[
             \inf_{W\ {\rm over}\ R_{\mathbb Q}(G)}
                        \{J_C(W)+t d(W)\}=b_C(t).                    \tag{1}
\]
Every common fixed height for the finite permutation twists in [C730 (14)](Yin_C_A0730_v1.md#a-common-choice-for-twists-by-finite-representations) works.
On subspaces of an abelian subgroup the corresponding lower bound holds for every height, even after lower semicontinuous extension as specified below.

In particular both estimates of [C730 (3)](Yin_C_A0730_v1.md#the-integral-inequalities) hold in this generality, using the decreasing family \(S_t\) of largest scalar minimizers.
For every rectangular \(X\) over \(\mathbb ZG\) with \(n\) columns,
\[
 \begin{split}
 J_C(W)&\ge-\int_0^\infty d(W\cap S_t)\,dt,\\
 \operatorname{tr}\log(X^*X+C)-\log\det C
    &\ge\int_0^\infty \operatorname{rk}(X P_{S_t})\,dt .             \tag{2}
 \end{split}
\]
The second inequality no longer involves the choice of height.
For \(D(G_1),D(G_2)\), the two integral rows of [C730 (9)](Yin_C_A0730_v1.md#a-bound-depending-only-on-the-common-coordinates) over \(G_1*G_2\) therefore satisfy
\[
 \mathcal P(T)\ge
 -\big(n_0-\operatorname{tr}(P_{E_0}\pi_{\ker T})\big)\log 2,\qquad
 T=X_1^*X_1+X_2^*X_2,                                               \tag{3}
\]
where \(E_0\) consists of the \(n_0\) shared input coordinates and the remaining inputs split into disjoint private blocks.
The loss per shared coordinate on the stacked rectangular operator is at most \(\tfrac12\log 2\).
The argument supplies no determinant sign for all free products and no entropy bound of [C692 (3)](Yin_C_A0692_v1.md#statement) on the original group.

## The abelian subgroup that remains after the twists

Suppose first that the lower bound in (1) holds for the extended height on subspaces over \(E_{\mathbb Q}(A)\) for every abelian \(A\le G\).
Take the common fixed height from C730.
Recall that the twist \(g\mapsto g\otimes\pi(g)\) by a permutation representation of degree \(l\) is implemented on the regular amplification by the fiberwise permutation \(\pi(x)\) at \(x\in G\).
The associated operation on heights divides by \(l\).
These continuous affine operations commute by interchanging the copy indices, so successive averages for finite lists and compactness in C676 give a common fixed height.

At a differentiability point of the concave function on the left of (1), the projections of a minimizing sequence have a common rank limit \(P\) over \(E_{\mathbb Q}(G)\).
This is the [almost minimizing projections argument](Yin_C_A0730_v1.md#almost-minimizing-projections).
Indeed the dimensions of all approaching trials converge to the derivative.
The weighted submodularity in [C730 (5)](Yin_C_A0730_v1.md#changing-the-inner-product) gives the same conclusion for joins and meets of two such trials, proving the Cauchy assertion and uniqueness in rank distance.
Inner invariance of \(h\) makes the entries of \(P\) central, so their group Fourier coefficients vanish outside the subgroup \(\Delta(G)\) of elements with finite conjugacy class.
The amplified infimum function for \(l\) copies is \(l\) times the original by projection onto successive copies, as after C730 (5).
Thus the twisted and repeated projections have the same limit on these copies.
As in [C730 (6)](Yin_C_A0730_v1.md#the-center-and-finite-twists), comparison of Fourier coefficients implies that every group label of \(P\) lies in
\[
         A=\Delta(G)\cap\bigcap_{\pi}\ker\pi ,
\]
where \(\pi\) ranges over finite permutation representations.
This subgroup is abelian.
In fact every element in the common kernel acts trivially by conjugation on the finite conjugacy class of each element of \(\Delta(G)\).
By Fourier restriction the entries of \(P\) lie in \(M_A\), the subgroup von Neumann algebra.
By [C724 (2)](Yin_C_A0724_v1.md#statement) and the change to \(K=\mathbb Q\) in [C725 (4)](Yin_C_A0725_v1.md#statement), they lie in \(E_{\mathbb Q}(A)\).

The compression logarithm is continuous along this sequence by continuous functional calculus on \(P_W C P_W+1-P_W\), with spectrum in a fixed compact positive interval.
The lower semicontinuous extension therefore gives the lower bound in (1) at the differentiability point.
For the opposite bound the height of every amplified rational subspace equals the logarithmic Euclidean covolume of its primitive lattice, by applying C676 (1) to \(D_V\) and an integral left inverse as in [C730 (7)](Yin_C_A0730_v1.md#from-real-to-rational-scalar-subspaces).
Both infimum functions are Lipschitz with constant \(n\), giving equality everywhere by density.
The scalar minimum, largest trials and their nesting follow by the same exterior product and submodularity argument there.
This also gives (2) by the intersection and kernel estimates of C730, and (3) by its equal split of the shared positive metric in (10)–(13).
The only use of the conjugacy hypothesis in those deductions was to supply the common scalar minimum.

## Heights in the rank closure

Fix any height \(h\) on \(G\).
As in [C712](Yin_C_A0712_v1.md#a-number-field-and-its-subspaces), now just over \(\mathbb Q\), use
\[
 \bar h(W)=\lim_{\epsilon\downarrow0}
       \inf\{h(Y):Y\text{ over }R_{\mathbb Q}(G),\quad
                    \operatorname{rk}(P_Y-P_W)<\epsilon\}
\]
on subspaces over \(E_{\mathbb Q}(G)\).
Use rank approximation of projections, for instance by taking range projections of matrix approximants, and the [continuity of finite lattice operations in rank](Yin_C_A0417_v1.md#operations-and-limits).
The value can be infinite.
At an original trial we need only \(\bar h\le h\).
The function is nonnegative, lower semicontinuous, invariant under coordinate permutations and complementation, and submodular by applying the inequalities to approximants tending to the indicated values.
At finite-height \(W\) and every integral \(T\),
\[
    \bar h(\ker(T|_W))+\bar h(TW)
                  \le\bar h(W)+\mathcal P(TP_W).                     \tag{4}
\]
Indeed kernels within the domain and images converge in rank.
The restricted logarithm is upper semicontinuous by [C712, the determinant inequality on the closure](Yin_C_A0712_v1.md#the-determinant-inequality-on-the-closure), truncating from below and subtracting the kernel term.
Thus the two output heights are finite.
Direct sums give an upper bound by the sum of the heights.
Projection onto a coordinate block in (4) gives the reverse bound since it is contractive.

We will use finite-height projections in the commutative algebra \(M_A\) for an abelian subgroup \(A\le G\).
Work in its Fourier representation with Haar probability measure.
For a finite-height subspace \(W\) over \(E_{\mathbb Q}(A)\), every indicator of a level of its pointwise rank has finite height and belongs to \(E_{\mathbb Q}(A)\).
Indeed project \(W\) onto the first coordinate, then project its kernel onto the next coordinate and continue.
The successive images give scalar projections of finite height by (4), and the sum of their indicator functions is the pointwise rank by ordinary elimination.
Boolean combinations of these projections have finite height by submodularity, nonnegativity and complementation.
For two such subspaces the set of fiberwise equality also has this property, by comparing the two rank functions with the rank of the intersection.
For such an indicator \(e\), restriction of \(W\) to \(e\) is intersection with \(e^n\), the direct sum of \(n\) copies of the range of \(e\).
We use the same symbol for a scalar projection and its range.

### Conditioning on disjoint projections

Let \(p,e\) be disjoint finite-height scalar projections in \(E_{\mathbb Q}(A)\).
For a finite-height subspace \(V\subseteq e^n\) over the same ring set
\[
           h_p(V)=\bar h(p^n+V)-n\bar h(p).
\]
Suppose \(T\) over \(\mathbb ZA\) maps \(V\) injectively into \(e^k\) with dense image there.
Then
\[
        h_p(V)\ge k(\bar h(p+e)-\bar h(p))-\mathcal P(TP_V).         \tag{5}
\]
Apply (4) to \((x,y)\mapsto Tx+y\) on \((p^n+V)\oplus p^k\).
Its image is \((p+e)^k\).
Its kernel is the graph of \(-T\) on \(p^n\), since \(T\) respects both supports and is injective on \(V\).
The logarithm on the two \(p\) summands is the logarithm \(g\) of the graph embedding, since the nonzero Gram determinants are those of \(1+TT^*\) and \(1+T^*T\) there.
The logarithm on \(V\) is the remaining term in (5).
Projection of the graph back onto \(p^n\) has logarithm \(-g\), so the height of the graph is at least \(n\bar h(p)+g\) by (4).
This cancels \(g\) and proves (5).
The same inequality applies to any number of identical copies, with \(h_p\) additive on those copies.
It needs no integral lift of \(p\) or \(e\).

For a finite measurable partition by such \(e_j\), put \(p_j=\sum_{i<j}e_i\) and \(W_j=e_j W\).
Then
\[
          \bar h(W)\ge\sum_j h_{p_j}(W_j).                          \tag{6}
\]
Use submodularity on \(\sum_{i\le j}W_i\) and \(p_j^n\).
Their intersection is \(\sum_{i<j}W_i\), giving (6) by summation.
In particular if \(r_j\) is the constant pointwise rank on \(e_j\) and these ranks are in decreasing order, then
\[
  \sum_j r_j\big(\bar h(p_j+e_j)-\bar h(p_j)\big)\ge0                \tag{7}
\]
by telescoping and nonnegativity.
These formulas retain the cost of each measurable projection even when the height is not additive under unions of disjoint events.

## A small polynomial in the ideal generated by two powers

Let \(K\) be a number field of degree \(d\), \(O\) its ring of integers and \(\mathrm N(I)=[O:I]\) for a nonzero integral ideal \(I\).
Use the embedding lattice of \(O\) in the real vector space of conjugate-compatible tuples over its \(d\) embeddings, with squared norm \(\sum_\sigma |z_\sigma|^2\).
Write \(c\) for its covolume.
We use the [Dedekind property and index calculation of C471 (6)](Yin_C_A0471_v1.md#paying-only-for-the-denominator-ideal).
In particular the covolume of \(I^{-m}\) is \(c\,\mathrm N(I)^{-m}\), by the same calculation on consecutive fractional ideal quotients.
For a nonzero polynomial the ideal generated by its coefficients is called its content here.
Content is multiplicative, since in each discrete valuation ring one can divide the coefficients by their common power of a uniformizer and reduce the product of the remaining polynomials in a polynomial ring over a field.

Take two nonzero polynomials \(f,g\) in \(q\ge2\) commuting variables over \(O\) which are coprime over \(K\), both of content \(I\).
For \(m\) tending to infinity there exist polynomials \(a,b\) over \(O\) such that
\[
  H=f^m a+g^m b\ne0,\qquad
  \max_\sigma\log\|\sigma H\|_1
           \le \frac{m}{d}\log\mathrm N(I)+o(m),                     \tag{8}
\]
where the norm is the sum of absolute coefficients.
No coefficient bound on \(a,b\) is asserted.

### The two multiplication maps

Put \(F=f^m,\ L=g^m\) and let \(w_j\) be the larger of the two degrees of \(F,L\) in variable \(j\).
All widths are \(O(m)\) for these fixed polynomials.
Put \(N=m^5\) and use the following integer boxes of exponent vectors for sufficiently large \(m\),
\[
 B=[0,N)^q,\qquad B_-=\prod_j[0,N-w_j),\qquad
 B_+=\prod_j[0,N+w_j).
\]
Write \(b_0,b_-,b_+\) for their cardinalities.
Use the coefficient Hilbert spaces, with the embedding norm above when all embeddings are used together.
On these spaces consider the maps
\[
 R:(u,v)\mapsto Fu+Lv\quad(B\oplus B\ \text{to}\ B_+),
 \qquad
 S:z\mapsto(-Lz,Fz)\quad(B_-\ \text{to}\ B\oplus B).
\]
Over \(K\) the kernel of \(R\) is exactly the image of \(S\).
Indeed \(F,L\) are coprime, so divisibility gives the indicated form by unique factorization over a field, as in [C706](Yin_C_A0706_v1.md#decision-reviewed-rectangular-monomials).
The degree in each variable adds under multiplication, giving precisely the stated support restriction.
The map \(S\) is injective.
These rank identities persist under scalar extension at every embedding.
On the input lattice \((O^B)^2\) the kernel is exactly \(S((I^{-m})^{B_-})\), by the content calculation.
Write
\[
                 r=2b_0-b_-,\qquad
                 \delta=b_+-r=O(m^2N^{q-2}).
\]
The bound follows by expanding the two box products and canceling the linear terms.

For each embedding, the compression of \(RR^*\) to the interior output box \(\prod_j[w_j,N)\) is \(S^*S\) after translating indices.
In fact no coefficient needed for convolution by the adjoint is lost on that box.
The two matrices there are the compression of multiplication by \(|F|^2+|L|^2\) on the torus, since the maps \(F,L\) act by scalar convolution with finite support.
Here and in this comparison the letters denote their values at that embedding.
We next bound the ratio of the product of the positive singular values of \(R\) to the product for \(S\).

The operator norm of \(R\) is at most \(\exp(O(m))\) by the coefficient sums.
The least singular value of \(S\) is at least \(\exp(-O(mN))\).
For the latter estimate it suffices to bound multiplication by \(F\).
Choose a positive integer weight vector with distinct weights on the monomials of \(f\), and let \(a_0\) be its unique monomial exponent of smallest weight.
Recover the coefficients of any input \(u\) to a single multiplication from \(fu\) in increasing weight order.
The equation at \(a_0+\alpha\) expresses \(u_\alpha\) by division by the fixed nonzero leading coefficient and subtraction of a fixed finite sum of coefficients of strictly smaller weight.
On boxes of side \(O(N)\) there are \(O(N)\) different integer weights, so the inverse on the range costs at most \(\exp(O(N))\) in supremum norm, and also in Euclidean norm by the polynomial number of coordinates.
All \(m\) successive multiplications stay in such boxes and the estimates may be taken uniformly over the finitely many embeddings.

For clarity let \(\lambda_1\ge\cdots\ge\lambda_{b_+}\) and \(\mu_1\ge\cdots\ge\mu_{b_-}>0\) be the eigenvalues of \(RR^*\) and \(S^*S\) at one embedding.
Exactly \(r\) of the former are positive.
For \(1\le i\le b_- -\delta\) we have
\(\lambda_{i+b_+-b_-}\le\mu_i\), since the top \(i+b_+-b_-\) eigenvectors span a space meeting the compression box in dimension at least \(i\).
Thus the first \(b_+-b_-\) numerator factors can be bounded by the squared operator norm and at most \(\delta\) denominator factors require the lower singular value bound.
Writing \(\mathcal P_{\rm fin}\) for the logarithm of the product of positive singular values, we obtain
\[
   \mathcal P_{\rm fin}(R)-\mathcal P_{\rm fin}(S)
       \le O\big((b_+-b_-)m+\delta mN\big)=o(m b_0).                \tag{9}
\]
The estimate holds also on the real embedding spaces, since complexification is the direct sum over all embeddings.
This accounts for the zeros of the row Gram matrix.

### Extracting a nonzero combination

The output lattice \(\Lambda=R((O^B)^2)\) is contained in \(O^{B_+}\) and has real rank \(dr\).
The volume formula for a lattice, its kernel and its image gives
\[
  \log\operatorname{covol}\Lambda
   =2b_0\log c-b_-(\log c-m\log\mathrm N(I))
         +\mathcal P_{\rm fin}(R)-\mathcal P_{\rm fin}(S).
\]
Indeed extend an integer basis of the saturated kernel and project the added vectors off its span, as in [C730](Yin_C_A0730_v1.md#integer-bases-and-a-finite-group-example).
The factor for \(S\) comes from the lattice description of the kernel.
Divide by \(dr\) and use \(b_-/r\to1\) and (9).
A cube in the span of \(\Lambda\) of side \(2(\operatorname{covol}\Lambda)^{1/(dr)}\) gives a nonzero lattice vector of length at most \(\sqrt{dr}\) times this side, by the [lattice difference argument in C475 (5)](Yin_C_A0475_v1.md#a-multiplier-balanced-at-the-embeddings).
At each embedding its coefficient sum is at most \(\sqrt{b_+}\) times that length.
The extra logarithms are \(O(\log m)\), proving (8).

## A lower bound from a Plücker vector

Now let \(K\) be cyclotomic.
For an \(r\)-dimensional subspace of \(K(X)^n\), with a finite tuple \(X\) of indeterminates, choose a nonzero exterior product of a basis and rescale it to a vector \(u(X)\) of polynomials over \(O\) with no common nonconstant factor over \(K\).
Let \(I\) be the ideal generated by all coefficients of these polynomials.
Use the norm \(\|\cdot\|_C\) on the \(r\)-th exterior power induced by \(C\), so that the squared norm of an exterior product is its Gram determinant.
For Haar probability on the torus of \(X\) we claim
\[
  \frac1d\sum_\sigma\int \log\|\sigma u(x)\|_C\,dx
               -\frac1d\log\mathrm N(I)\ \ge\ \frac12 b_C(0).        \tag{10}
\]
With no variables the integral means evaluation at a single point.

Take the coefficient vector \(u_0\ne0\) of the lexicographically largest exponent occurring in \(u\).
It is decomposable.
Indeed give the variables sufficiently separated positive integer weights realizing the lexicographic order on this finite support.
Substitute the corresponding powers of a real variable and divide by the highest power.
The resulting vectors are decomposable outside a finite exceptional set and converge to \(u_0\) at infinity.
Indeed one can take the graph coordinates using any minor with nonzero leading coefficient, and this minor stays nonzero outside a finite set on the chosen curve.
Decomposability is closed away from zero, since with any fixed nonzero minor one recovers a basis in graph form by ratios of minors.
The same graph formula gives a subspace over \(K\).
For each embedding, apply a norm-one linear functional taking \(\sigma u_0\) to its norm in the exterior metric.
The [successive circle formula of C566](Yin_C_A0566_v1.md#logarithms-on-finitely-generated-subgroups) applied to the resulting scalar polynomial bounds the integral from below by \(\log\|\sigma u_0\|_C\).
It also proves integrability since the norm has a finite upper bound.
The ideal \(I_0\) generated by the entries of \(u_0\) lies in \(I\), so \(\mathrm N(I_0)\ge\mathrm N(I)\).
It suffices to prove (10) for a constant exterior vector \(u_0\) with its own ideal.

### Scalar descent for a number field

For \(V\le K^n\) of dimension \(r\), let \(\Lambda_V=V\cap O^n\) with the embedding metric using \(C\) at every embedding.
Put
\[
     L_C(V)=\frac{\log\operatorname{covol}_C\Lambda_V-r\log c}{d}.
\]
If \(u_0\) spans its exterior line, with integral entries as above, then
\[
     L_C(V)=\frac1d\left(\sum_\sigma\log\|\sigma u_0\|_C
                                   -\log\mathrm N(I_0)\right).       \tag{11}
\]
To see this choose any \(r\) independent integral columns spanning \(V\).
For their \(O\)-span the covolume is \(c^r\) times the product of the exterior norms at the embeddings, since the induced real volume factor at a complex pair is the square of the complex volume factor.
The index of this span in \(\Lambda_V\) is the norm of the ideal of its maximal minors.
Indeed over each local discrete valuation ring one can diagonalize the columns by moving an entry of least valuation first and clearing its row and column, then continuing.
The valuation of the minor ideal is the sum of the diagonal valuations, exactly the length of the quotient by this span in its saturation.
Multiplying the local cardinalities gives the index, as in the ideal calculation of C471.
Changing the exterior vector by a scalar in \(K^\times\) changes the two terms in parentheses equally, by the determinant of scalar multiplication on the embedding lattice.
This proves (11).

The function \(L_C\) is submodular.
For two subspaces, extend a basis of the lattice on their intersection to bases on the two subspaces.
After projecting off the common span, the volume of the combined list of added vectors is at most the product of the two separate volumes, by further orthogonal projection.
The resulting lattice on the sum may have finite index, which only strengthens the desired inequality.
The term linear in the rank cancels.
Also \(L_C\) attains its minimum, since the exterior coordinates of bases of primitive integer sublattices of a fixed lattice form discrete sets in each rank and bounded covolume bounds their norms.
There is a largest minimum subspace by submodularity.
It is fixed by the Galois group, which acts by permutations of the embeddings preserving the metric.
Hence it is defined over \(\mathbb Q\), by uniqueness of the reduced row echelon form and rationality of the fixed field as in [C718](Yin_C_A0718_v1.md#component-matrices-and-orbits).
For a rational subspace \(V_0\), its primitive integer basis extends to a basis of \(\mathbb Z^n\), so the corresponding \(O\)-span is saturated and
\[
                 L_C(KV_0)=\tfrac12\log\det(D_{V_0}^* C D_{V_0}).
\]
Thus the minimum is exactly \(\tfrac12 b_C(0)\), establishing (10).

## A test matrix for one component

Let \(B\le A\) be finitely generated abelian, written as the direct sum of a finite group \(F_0\) and a free abelian group with variables \(X\).
The Fourier coordinates for \(B\) are the characters of \(F_0\) and the circle coordinates of \(X\).
Fix a character \(\chi\) of \(F_0\) and put \(K=\mathbb Q(\chi(F_0))\) and \(d=[K:\mathbb Q]\).
Use the whole orbit of \(\chi\) under the embeddings \(\sigma\) of \(K\).
Let \(Q\) be an orthogonal projection over \(R_{\mathbb Q}(B)\) on \(n\) coordinates.
On that orbit its ranges are the subspaces given by a single subspace over \(K(X)\) and its coefficient conjugates.
Indeed the rational group ring has this component description by finite Fourier inversion, with the torus entries Laurent polynomials.
Relative inverses preserve rational functions and the conjugacy relations by the finite-dimensional kernel and image operations over a field, since adjoints use inversion of the variables and conjugation of coefficients, which commutes with the embeddings on roots of unity.
The ordinary ranks hold almost everywhere by the minor test as in [C718 (9)](Yin_C_A0718_v1.md#component-matrices-and-orbits).
Write \(r\) for the common rank on this orbit.

Let \(e\in E_{\mathbb Q}(A)\) be any scalar projection of finite height supported on the inverse image of this orbit in the full character space of \(A\).
Under restriction of Haar measure to \(e\), the \(B\) coordinates have measure \(\tau(e)/d\) times Haar probability on the torus at each of the \(d\) characters.
To check this, approximate \(e\) in rank by scalar projections over actual regular closures on finitely generated subgroups of \(A\) containing \(B\).
Such approximation follows by taking supports and using that any finite regular expression uses finitely many group elements.
Each approximating projection selects a union of Galois orbits on the enlarged finite torsion subgroup, since a rational function idempotent on a torus is constant.
For a fixed character of that finite subgroup the \(X\) coordinates have Haar distribution, since every nonconstant monomial in them has infinite order and its integral against the finite character indicator vanishes by Fourier orthogonality.
The numbers of selected extensions of each \(\sigma\chi\) agree by extending automorphisms to a common cyclotomic splitting field, as in [C718](Yin_C_A0718_v1.md#the-symmetry-of-the-finite-data).
Rank convergence of scalar projections gives convergence in measure of the sets, proving the assertion.
This argument applies also when \(A\) itself has no chosen splitting into torsion and free parts.

For \(p\) as in (5), and \(V=e\,\operatorname{im} Q\), we claim
\[
  2h_p(V)+\ell_V(C)
     \ge 2r\big(\bar h(p+e)-\bar h(p)\big)+\tau(e)b_C(0).            \tag{12}
\]
The case \(r=0\) follows since \(b_C(0)\le0\).
Suppose \(r\ge1\).
Choose \(u(X)\) as for (10) on the component \(\chi\).

### Two determinants with common rows

Adjoin independent variables \(Y\) as the entries of \(r-1\) row vectors \(U\) of length \(n\) and two more rows \(v,w\).
Define
\[
         f=(U_1\wedge\cdots\wedge U_{r-1}\wedge v)(u),\qquad
         g=(U_1\wedge\cdots\wedge U_{r-1}\wedge w)(u).
\]
Their content ideals both equal \(I\) since the determinant expansions read all coordinates of \(u\) on distinct monomials, up to sign.
They are coprime over \(K\).
Indeed over \(K(X)\) a column change of basis makes the exterior vector a multiple of the first \(r\) coordinate vectors wedged together.
This is an invertible linear change in the independent row variables.
In these coordinates a common divisor is independent of \(v,w\) and must divide every maximal minor of the common \((r-1)\)-by-\(r\) matrix.
For each column there is a minor independent of that column, so the divisor is constant in all variables \(Y\).
For \(r=1\) the empty minor is one.
Returning to \(K[X,Y]\), a factor depending only on \(X\) must divide every entry of \(u\), so is constant as well.

Use (8) on the full tuple \((X,Y)\), which has at least two variables.
At each \(m\ge2\) take the polynomials \(a,b\) obtained there.
In \(m\) copies of the original \(n\) coordinates impose the following \(mr\) rows.

* Apply the \(r-1\) rows \(U\) on each copy.
* For \(1\le i<m\), apply \(v\) on copy \(i\) plus \(w\) on copy \(i+1\).
* Apply \(a v\) on copy \(m\) plus \((-1)^{m-1}b w\) on copy \(1\).

The determinant of this row matrix on \(m\) copies of the exterior vector \(u\) is, up to a common sign,
\[
                             a f^m+b g^m=H.
\]
Indeed after the common rows exactly one row must be taken on each copy.
The only two choices are all diagonal terms or the cyclic permutation, with relative sign \((-1)^{m-1}\).
In Euclidean orthonormal coordinates on the domain subspace one divides the absolute determinant by \(\|u\|_{I_n}^m\).

### Realizing the rows over the original group

The ring \(\mathbb Z[\chi(F_0)]\) has finite index in \(O\), since powers of a generator of the cyclic image span \(K\) over \(\mathbb Q\).
Choose an integer \(D>0\) with \(DO\subseteq\mathbb Z[\chi(F_0)]\).
Multiply just the last row by \(D\).
Now every coefficient lifts to \(\mathbb ZF_0\) by evaluation at \(\chi\), with the corresponding conjugate values on the orbit.
The \(X\) monomials are group elements of \(B\).
This introduces exactly one factor \(D\) in the restricted determinant before implementing \(Y\), regardless of \(m\).

For each fixed \(m\) choose integer exponents \(l_j>0\) so substituting \(Y_j=z^{l_j}\) leaves \(H(X,Y)\) nonzero.
It suffices to separate the finitely many \(Y\) exponents by a sufficiently large integer base.
For each embedding some coefficient in \(X\) is then a nonzero polynomial in \(z\).
Choose a prime \(p_0\) so large that no primitive \(p_0\)-th root is a zero of any of these finitely many chosen coefficients.
Let \(L_0=p_0-1\) and substitute for \(z\) the integral companion matrix of \(1+z+\cdots+z^{p_0-1}\).
This gives a matrix \(T\) over \(\mathbb ZB\) acting on \(mL_0\) copies and mapping \(V^{\oplus mL_0}\) injectively into \(e^{mrL_0}\) with dense image there.
Indeed simultaneous diagonalization on the copy index gives the substitutions by the nonidentity \(p_0\)-th roots.
Every restricted determinant is nonzero almost everywhere by the polynomial choice and the distribution on \(e\).
The diagonalization need not be unitary.
It changes the domain and target bases on the copy index by the same invertible matrix with the same multiplicity \(mr\), so the absolute determinants of these changes cancel fiberwise.

Consequently, using (8) to bound the absolute value of every specialization on the unit torus,
\[
 \frac{\mathcal P(TP_{V^{\oplus mL_0}})}{mL_0}
 \le \tau(e)\left(
       \frac{\log D}{m}+\frac{\log\mathrm N(I)}{d}+o(1)
                  -\frac1d\sum_\sigma\int\log\|\sigma u(x)\|_{I_n}\,dx
                           \right).                                 \tag{13}
\]
The finite-dimensional logarithms integrate to the group logarithm by Fourier representation and restriction to the subgroup, with zero omitted outside the domain.
They are integrable by the circle formula for the nonzero determinants and exterior coordinates.
The bound uses the coefficient sum of \(H\) before substitution and is independent of the chosen exponents and the prime.

Apply (5) to these copies, divide by \(mL_0\), insert (13) and let \(m\) tend to infinity.
The metric term on \(V\) is
\[
  \ell_V(C)=\frac{2\tau(e)}{d}
       \sum_\sigma\int \log\frac{\|\sigma u(x)\|_C}
                                       {\|\sigma u(x)\|_{I_n}}\,dx .
\]
Thus (10) gives (12).
Only the last row of the cyclic construction used coefficients lifted from the number field.
Clearing a denominator on every copy could have left a term independent of \(m\) in (13).

## Passing to an arbitrary abelian rank limit

Let \(W\) be over \(E_{\mathbb Q}(A)\), and suppose \(\bar h(W)<\infty\), the other case being immediate.
For each \(\epsilon>0\) choose a projection \(Q\) over \(R_{\mathbb Q}(B)\) for some finitely generated \(B\le A\) with
\(\operatorname{rk}(P_W-Q)<\epsilon\).
The set where the fiber subspaces are different has measure less than \(\epsilon\), since a nonzero difference has rank at least one.
Its indicator has finite height by the rank tests after (4).
Split the equality set into the finitely many character orbits above.
The orbit indicators are rational group projections by finite Fourier inversion and Galois invariance, so each resulting piece has finite height.
Use (12) on all of them.

Split the exceptional set by pointwise rank \(r\) of \(W\) and a coordinate projection onto \(r\) coordinates giving full rank on that fiber.
Use the first such projection in a fixed order.
The sets have finite height by the same rank tests applied to the coordinate images in (4).
On each such piece \(e\), the coordinate projection has logarithm at most zero on \(eW\), so (5) gives
\[
    2h_p(eW)+\ell_{eW}(C)
          \ge 2r\big(\bar h(p+e)-\bar h(p)\big)
                   -n\tau(e)\max(0,\log\|C^{-1}\|).
\]
This covers rank zero as well.

Order the entire partition by decreasing rank.
The metric terms add because the supports are disjoint and the metric is scalar.
Use (6) and (7), noting \(b_C(0)\le0\), to obtain
\[
      2\bar h(W)+\ell_W(C)
             \ge b_C(0)-n\epsilon\max(0,\log\|C^{-1}\|).
\]
In particular no control of the heights of the partition projections in terms of \(\epsilon\) was required.
Let \(\epsilon\) decrease to zero and replace \(C\) by \(e^t C\).
This proves the required abelian lower bound for all \(t\), and hence (1)–(3).

## The loss in the entropy test

For the height of (1) and the metric \(C\), list the distinct values of the largest scalar minimizer \(S_t\) in increasing order of inclusion as \(0=V_0\subset\cdots\subset V_l=\mathbb R^n\).
Write \(-\lambda_j\) for the parameter at which \(V_{j-1},V_j\) are both minimizing, with \(\lambda_1<\cdots<\lambda_l\).
Put \(k_j=\dim V_j-\dim V_{j-1}\) and \(r_j=d(W\cap V_j)-d(W\cap V_{j-1})\).
Then
\[
              J_C(W)\ge\sum_j r_j\lambda_j,\qquad
              \log\det C=\sum_j k_j\lambda_j .                      \tag{14}
\]
Indeed apply (2) to \(e^u C\) for \(u<-\lambda_l\).
Its scalar minimizer at \(t\) is \(S_{t+u}\), so the integral on the right before taking the negative is \(\sum_j r_j(-\lambda_j-u)\).
The term \(u d(W)\) cancels.
For the identity subtract the equal trial values at each tie and telescope.

If \(\rho=d(W)/n\) and \(d(W\cap V)\le\rho\dim V\) for all complex scalar subspaces \(V\), then
\[
                  2h(W)+\ell_W(C)\ge\rho\log\det C.                \tag{15}
\]
Indeed the partial sums of \(r_j-\rho k_j\) are nonpositive and their total is zero, so their pairing with the increasing slopes is nonnegative by summation by parts.
The difference between (15) and the required right side of the [entropy test](Yin_C_A0693_v1.md#statement) is exactly \(nH(\rho)/2\le n(\log2)/2\), with \(H(x)=-x\log x-(1-x)\log(1-x)\) and \(0\log0=0\).
Thus (15) is uniform in the metric, with a possible loss linear in the width.

The proof uses the abelian subgroup comparison only for the minimizing projection.
It gives no general extension of a prescribed height to a group with an added free generator.
For example the choice of diagonal matrices for a group of order two in [C730](Yin_C_A0730_v1.md#integer-bases-and-a-finite-group-example) with zero height on the positive eigenspace of an involution is compatible with the abelian minimum proved here.
In one coordinate at the identity metric that minimum is zero, whereas the entropy condition of C692 would require twice the height of this eigenspace to be at least \(\tfrac12\log 2\).

## Current assessment

[Selected decision](#decision-reviewed-arbitrary-groups)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T01:39 |
| status | open |
| reason | The conditional height inequality and the two-polynomial lattice estimate are meant to remove all finite quotient conditions on the common scalar minimum. Check their use for arbitrary abelian rank limits and the transfer to the common-coordinate loss for free sums. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All discrete groups with the determinant bound, one simultaneous height, the abelian lower bound for every height, both inequalities in (2) and the loss in (3). |
| argument | [Twists](#the-abelian-subgroup-that-remains-after-the-twists) | Central minimizing projection, abelian subgroup, coefficient descent and transfer to the free sum. |
| argument | [Height](#heights-in-the-rank-closure) | Lower semicontinuity, indicators, conditioning, partition and telescoping in (4)–(7). |
| argument | [Polynomial](#a-small-polynomial-in-the-ideal-generated-by-two-powers) | Contents, kernel lattice, interior compression, eigenvalue comparison and volume in (8)–(9). |
| argument | [Exterior coordinates](#a-lower-bound-from-a-plücker-vector) | Absolute values, circle averages, index of minors and Galois descent in (10)–(11). |
| argument | [Test](#a-test-matrix-for-one-component) | Character weights, coprime determinants, companion matrices and the cost of the last row in (12)–(13). |
| argument | [Abelian limit](#passing-to-an-arbitrary-abelian-rank-limit) | Equality sets, rank perturbation and use of finite-height pieces. |
| argument | [Slopes](#the-loss-in-the-entropy-test) | Full scalar flag in (14) and precise remaining difference in (15). |
| dependency | [C730](Yin_C_A0730_v1.md#statement) | Identity (5), projection limits, (6), lattice basis and [simultaneous twists](Yin_C_A0730_v1.md#a-common-choice-for-twists-by-finite-representations). The [height and logarithm comparison](Yin_C_A0730_v1.md#the-integral-inequalities) and [loss in (9)](Yin_C_A0730_v1.md#a-bound-depending-only-on-the-common-coordinates) only need scalar minimization there. |
| dependency | [C724](Yin_C_A0724_v1.md#statement) | The filtration comparison at the abelian subgroup without any torsion condition. |
| dependency | [C725](Yin_C_A0725_v1.md#statement) | Comparison over the rational rank closure in (4). |
| dependency | [C676](Yin_C_A0676_v1.md#statement) | Nonnegative submodular height, integral maps and compactness. |
| dependency | [C712](Yin_C_A0712_v1.md#approximating-invariant-subspaces) | Passage to the closure by infima over rank balls. |
| dependency | [C417](Yin_C_A0417_v1.md#operations-and-limits) | Rank continuity of the lattice operations and relative inverses. |
| dependency | [C471](Yin_C_A0471_v1.md#paying-only-for-the-denominator-ideal) | Ideal calculations, local indices and covolume scaling. |
| dependency | [C475](Yin_C_A0475_v1.md#a-multiplier-balanced-at-the-embeddings) | Lattice difference argument. |
| dependency | [C566](Yin_C_A0566_v1.md#logarithms-on-finitely-generated-subgroups) | Successive circle formula. |
| dependency | [C718](Yin_C_A0718_v1.md#component-matrices-and-orbits) | Component ranks, rationality under coefficient conjugation and orbit weights. |
| support | [C706](Yin_C_A0706_v1.md#decision-reviewed-rectangular-monomials) | Factorization over a polynomial ring over a field. |
| support | [C692](Yin_C_A0692_v1.md#statement) | The extra entropy term. |
| support | [C693](Yin_C_A0693_v1.md#statement) | Criterion for the determinant bound on a free product. |

### Decision reviewed-arbitrary-groups

| Field | Value |
| --- | --- |
| date | 2026-12-16T02:08 |
| status | proved |
| reason | The conditional heights and the polynomial tests on finite abelian pieces give the same scalar minimum under the determinant sign on a single group. The resulting free sum estimate still loses a term on the shared inputs. The stronger entropy inequality remains a separate question. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All discrete groups with the determinant bound, one simultaneous height, the abelian lower bound for every height, both inequalities in (2) and the loss in (3). |
| argument | [Twists](#the-abelian-subgroup-that-remains-after-the-twists) | Central minimizing projection, abelian subgroup, coefficient descent and transfer to the free sum. |
| argument | [Height](#heights-in-the-rank-closure) | Lower semicontinuity, indicators, conditioning, partition and telescoping in (4)–(7). |
| argument | [Polynomial](#a-small-polynomial-in-the-ideal-generated-by-two-powers) | Contents, kernel lattice, interior compression, eigenvalue comparison and volume in (8)–(9). |
| argument | [Exterior coordinates](#a-lower-bound-from-a-plücker-vector) | Absolute values, circle averages, index of minors and Galois descent in (10)–(11). |
| argument | [Test](#a-test-matrix-for-one-component) | Character weights, coprime determinants, companion matrices and the cost of the last row in (12)–(13). |
| argument | [Abelian limit](#passing-to-an-arbitrary-abelian-rank-limit) | Equality sets, rank perturbation and use of finite-height pieces. |
| argument | [Slopes](#the-loss-in-the-entropy-test) | Full scalar flag in (14) and precise remaining difference in (15). |
| dependency | [C730](Yin_C_A0730_v1.md#statement) | Identity (5), projection limits, (6), lattice basis and [simultaneous twists](Yin_C_A0730_v1.md#a-common-choice-for-twists-by-finite-representations). The [height and logarithm comparison](Yin_C_A0730_v1.md#the-integral-inequalities) and [loss in (9)](Yin_C_A0730_v1.md#a-bound-depending-only-on-the-common-coordinates) only need scalar minimization there. |
| dependency | [C724](Yin_C_A0724_v1.md#statement) | The filtration comparison at the abelian subgroup without any torsion condition. |
| dependency | [C725](Yin_C_A0725_v1.md#statement) | Comparison over the rational rank closure in (4). |
| dependency | [C676](Yin_C_A0676_v1.md#statement) | Nonnegative submodular height, integral maps and compactness. |
| dependency | [C712](Yin_C_A0712_v1.md#approximating-invariant-subspaces) | Passage to the closure by infima over rank balls. |
| dependency | [C417](Yin_C_A0417_v1.md#operations-and-limits) | Rank continuity of the lattice operations and relative inverses. |
| dependency | [C471](Yin_C_A0471_v1.md#paying-only-for-the-denominator-ideal) | Ideal calculations, local indices and covolume scaling. |
| dependency | [C475](Yin_C_A0475_v1.md#a-multiplier-balanced-at-the-embeddings) | Lattice difference argument. |
| dependency | [C566](Yin_C_A0566_v1.md#logarithms-on-finitely-generated-subgroups) | Successive circle formula. |
| dependency | [C718](Yin_C_A0718_v1.md#component-matrices-and-orbits) | Component ranks, rationality under coefficient conjugation and orbit weights. |
| support | [C706](Yin_C_A0706_v1.md#decision-reviewed-rectangular-monomials) | Factorization over a polynomial ring over a field. |
| support | [C692](Yin_C_A0692_v1.md#statement) | The extra entropy term. |
| support | [C693](Yin_C_A0693_v1.md#statement) | Criterion for the determinant bound on a free product. |
| support | [Bost and Chen](../literature/pdf/BC13--arxiv-v1.pdf#page=5) | Proposition 1.2 for the established constant-vector case over number fields. |
| support | [Meckes](../literature/pdf/Mec19.pdf#page=24) | Theorem 3.11, first inequality, for the directly proved compression estimate. |
| support | [Regev and Stephens-Davidowitz](../literature/pdf/RS24--arxiv-v6.pdf#page=12) | Lemma 2.4 and Proposition 2.5 for the sublattice inequality and canonical filtration. |
| review | [R682](../audits/reviews/Yin_R_A0682_v1.md#finding) | Independent review of (1)–(15), the unrestricted abelian limit, last-row cost, free products and known sources. |
