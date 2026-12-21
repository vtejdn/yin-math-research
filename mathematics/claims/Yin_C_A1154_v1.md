---
author: Yin
---
# Greatest extensions of matrix ranks to real valuation rings and their quotients

For every normalized Sylvester rank, consider adjoining commuting scalars from a real valuation ring with the original algebraically closed field among its constants.
There is a greatest extension of the rank, even after imposing a cutoff on the orders.
At a cutoff this statement gives a second definition of the order distribution.
No rank on the added scalars needs to be prescribed.
The assertion uses the actual ring of scalars, including any nilpotents introduced by the cutoff.

I developed this comparison for Yin on 21 December 2026 UTC, continuing the [exact spectrum in C1078](Yin_C_A1078_v1.md#definition) and the finite precision questions of [A0005](../tasks/Yin_T_A0005_v1.md#contract) and [A0008](../tasks/Yin_T_A0008_v2.md#original-question).
For fields the greatest extension is given by [C1028](Yin_C_A1028_v1.md#maximal-extensions).
[C1038](Yin_C_A1038_v1.md#statement) compares arbitrary ranks with the generic point for regular Noetherian domains and simple regular coefficients.
Here we can have both a nondiscrete value group and arbitrary noncommutative coefficients.

## Statement

Let \(k\) be an algebraically closed field of any characteristic, \(R\) a unital \(k\)-algebra and \(r\) a normalized Sylvester matrix rank on \(R\).
For a field extension \(L/k\) write \(r_L\) for the greatest extension on \(R\otimes_k L\).
Use the topology and order of pointwise convergence and comparison on all matrices.

Take a field \(K\) containing \(k\), with nontrivial additive valuation \(v:K^\times\rightarrow\mathbb R\) trivial on \(k^\times\), extended by \(v(0)=\infty\).
Let \(O=\{v\ge0\}\).
For \(t>0\) put \(A_t=O/\{v\ge t\}\).
If the value group is discrete with least positive element \(\gamma\), replace \(t\) by \(T=\gamma\lceil t/\gamma\rceil\).
Otherwise put \(T=t\).
Thus \(A_t=A_T\).

On both \(R\otimes_k O\) and \(R\otimes_k A_t\), the ranks extending \(r\) have a **greatest** member.
For \(X\) over \(R\otimes_k O\) their respective values are
\[
           \boxed{\quad r_K(X),\qquad
                  T^{-1}\int(T-s)_+\,d\mu_X(s).\quad}              \tag{1}
\]
The second value uses \(X\) as a lift of the matrix being tested.
To define \(\mu_X\) present \(X=Z(z)\) in finitely many integral scalars, using [C1151](Yin_C_A1151_v1.md#the-distribution-for-any-exact-point) with the orders \(v(f(z))\) for all scalar polynomials over \(k\).
Equivalently extend \(K\) to an algebraically closed valued field with value group \(\mathbb R\) and compute the measure there.
No section of the original residue field is required.

For either scalar ring, taking the greatest extension defines a continuous affine map preserving and reflecting order.
Its image is a closed face of all normalized Sylvester ranks.
For a field with full real value group, the second comparison says that the multiplier test of C1151 over the greatest residue rank singles out the greatest extension even among ranks subject to **neither** of these additional conditions.

There is also a finite calculation over \(k[W]/W^N\).
For every \(N\ge1\) the greatest rank extending \(r\) is the normalized rank of multiplication on the \(N\) standard powers of \(W\).

## Argument

### Polynomial and nilpotent substitutions

For an algebraically closed field \(l\), a unital \(l\)-algebra \(B\) and a rank \(b\) there, every rank \(\eta\) on \(B[y_1,\ldots,y_h]\) extending \(b\) satisfies
\[
                           \eta(P)\le b_{l(y)}(P).                \tag{2}
\]
Indeed use the multiplication matrix \(P_\ell\) on monomials of total degree through \(\ell\), with output degree through \(\ell+\deg P\).
In the polynomial ring with one more tuple of variables translate that tuple by \(y\).
This gives invertible changes of coordinates over \(l[y]\) on both sides, since the total degree filtration is preserved.
The new multiplication matrix has constant term \(P(y)\) in the added variables.
Keeping the coordinates through degree \(\ell\) gives a triangular matrix with \(\binom{\ell+h}{h}\) diagonal blocks \(P(y)\).
Thus \(b(P_\ell)\) is at least that many times \(\eta(P)\).
The normalized values tend to \(b_{l(y)}(P)\) by [C1151 (2) and (4)](Yin_C_A1151_v1.md#the-distribution-for-any-exact-point) for the trivial valuation on the independent tuple and the mass below infinity.
This proves (2), a version of [translation in C1038](Yin_C_A1038_v1.md#polynomial-coordinates).

Suppose now that \(W\) is a central element in an \(l\)-algebra with rank \(\sigma\), and \(P(w)\) is a polynomial matrix over that algebra of degree less than \(N\) in a formal central variable \(w\).
Write \(T_N(P)\) for multiplication modulo \(w^N\), retaining all \(N\) powers starting with the constant.
For input width \(n\),
\[
                   \sigma(P(W))\le
        \frac{\sigma(T_N(P))}{N}+n\sigma(W^N).                     \tag{3}
\]
Fix a nonzero \(a\in l\).
Compare multiplication modulo \(w^N\) with multiplication modulo \(w^N-(aW)^N\).
The difference factors through the diagonal with \(nN\) entries \(W^N\), since all terms introduced upon reduction contain this factor.
The second matrix is triangular in the basis of successive products of the factors \(w-a\zeta_j W\), starting with \(1\) and using degrees through \(N-1\).
Here \(\zeta_j\) list the \(N\)-th roots of unity **with multiplicities**.
The changes of basis are unit triangular over the center and the diagonal blocks are \(P(a\zeta_j W)\).
By [the polynomial sublevel theorem C1022](Yin_C_A1022_v1.md#polynomial-sublevels), for every \(\epsilon>0\) one can choose \(a\) so all these blocks have rank greater than \(\sigma(P(W))-\epsilon\).
Indeed the excluded set for the single argument \(c\) in \(P(cW)\) is a proper closed subset of the affine line since it misses \(1\).
There are only finitely many translates to avoid and \(l\) is infinite.
Use the triangular lower bound and let \(\epsilon\downarrow0\).
This proves (3), including when the characteristic divides \(N\).
For \(W^N=0\) the normalized multiplication rank is itself an extension of \(b\) on \(B[W]/W^N\), so (3) proves the stated finite calculation.

### Splitting a rank by central scalars

We prepare to enlarge the valued field while retaining an arbitrary competing rank.
Use \(u_s\) for any scalar of value \(s\) in the nonnegative value group, taking \(u_0=1\).
Different choices differ by units.
All limiting statements in this part use values in that group.

Let \(\sigma\) be a normalized rank over either scalar ring.
For a central scalar \(a\) write
\[
                   h_a(X)=\sigma(X)-\sigma(aX).
\]
We use the [dimension of projected equations in C982](Yin_C_A0982_v1.md#dimensions-of-projected-equations).
On an arbitrary left module the image \(V\) of \(X\) is stable under central scalars.
The difference \(h_a(X)\) is both the dimension of \(V\cap\ker a\) and the dimension of \(V\) modulo \(aV\).
Here dimension modulo means subtraction of dimensions.
Consequently \(h_a(XY)\le h_a(X),h_a(Y)\), by inclusion for the first and by surjection modulo \(a\) for the second.
The latter inequality also follows by subtracting kernel dimensions for the map \(X\) on \(\operatorname{im}Y\) and on its subsystem \(a\operatorname{im}Y\).
Direct sum additivity holds.

For a triangular matrix with diagonal \(X,Y\) and upper right block arbitrary, let \(V\) denote its image, \(J\) the kernel in \(V\) of projection to \(\operatorname{im}Y\).
In its first \(m\) coordinates \(J\) contains \(\operatorname{im}X\).
The projection of \(aV\) onto \(a\operatorname{im}Y\) has kernel in \(J\cap aL^m\) on each module \(L\).
The dimension of the latter system is at most
\[
                d_\sigma(aJ)+m\big(\sigma(a)-\sigma(a^2)\big).
\]
Indeed its intersection with \(J\cap\ker a\) has dimension at most \(m(\sigma(a)-\sigma(a^2))\), and the sum of these two systems lies in \(J\).
Subtracting gives the triangular lower bound for \(h_a\) with loss at most the displayed error term, since \(J\cap\ker a\) contains \(\operatorname{im}X\cap\ker a\).

Take \(a=u_s\) as \(s\rightarrow\infty\), or, in a dense value group, as \(s\downarrow0\) through positive values.
The ranks \(\sigma(u_s X)\) have limits by divisibility and the error tends to zero.
Thus
\[
             \sigma=\lim_s \sigma(u_s\,\cdot)+\lim_s h_{u_s}        \tag{4}
\]
is the sum of two nonnegative ranks, each normalized by its own mass if positive.
For the first summand use the block rules and move the multiplier onto either factor.
For the second use the preceding inequalities.
A summand of mass zero vanishes by the bounds from identity matrices.

At infinity the first summand has full normalized rank on every nonzero scalar of \(O\), so over the untruncated ring it extends to the field by clearing denominators.
It is dominated there by the greatest field extension of its restriction to \(R\).
The second summand has scalar rank tending to zero at infinity.
In a truncated ring every rank already has this last property.

At zero the first summand, if nonzero, after normalization satisfies
\[
                        \lim_{s\downarrow0}\sigma_+(u_s)=1.        \tag{5}
\]
The second one factors through the residue field.
Indeed for \(c>0\), \(\sigma(u_c)-\sigma(u_{c+s})\rightarrow0\) as \(s\downarrow0\).
The consecutive drops at spacing \(s\) are nonincreasing by the midpoint calculation of [C1151](Yin_C_A1151_v1.md#dimension-after-multiplication-by-a-scalar), and one can precede this drop by \(\lfloor c/s\rfloor\) such drops.
Thus the second summand kills every positive-order scalar and hence all matrices in the reduction ideal by subadditivity.
For the untruncated case, if the original scalar tail tends to zero at infinity, this remains so for both normalized parts.

The ranks on the right of (1) are affine and order preserving in \(r\).
For \(r_K\) this follows by [C1028](Yin_C_A1028_v1.md#decision-reviewed-maximal-extension) and the finite restriction formula there.
For the second rank it follows by (1) and (8) of C1151 applied over the greatest residue rank in an enlarged field.
The same formulas give continuity at fixed scalar data, using the uniform errors of (8), and give independence of all choices by (4) of C1151.
Indeed one can adjoin independent values and take an algebraic closure as in [C1151](Yin_C_A1151_v1.md#realizing-the-parameters-and-a-single-variable), keeping the original field.
The resulting ranks restrict to the indicated rings.
At height \(T\) the rank on integral lifts kills the ideal \(\{v\ge t\}=\{v\ge T\}\) of original scalars.
Both candidate ranks dominate the rank from reduction followed by the greatest extension to the residue field.
This is immediate from the two masses in (2) of C1151 and the integral formula, with field restrictions by C1028.
These facts justify applying the comparisons separately to the normalized summands of (4), with their respective restrictions to \(R\).

### Extending a competitor to a larger valued field

It remains to consider \(\sigma\) with scalar tail tending to zero at infinity and, for dense value group, satisfying (5).
We can pass to the metric completion \(\widehat K\).
It has the same value group and the same truncated rings at all positive heights, by approximation to strictly greater order.
Over the untruncated ring, take limits of ranks on approximations to the finitely many scalar coefficients, using a fixed vector space basis of \(R\) over \(k\).
The error for an \(n\)-column matrix with differences of orders at least \(s\) is at most \(n\sigma(u_s)\) by factoring out the common scalar.
This gives a rank extending \(\sigma\) by approximating all entries in each of the axioms.

Choose a valuation on an algebraic closure of \(\widehat K\) extending that on \(\widehat K\), by [valuation domination](../audits/literature/The26b/Yin_U001.md#finite-extension-valuation).
The values still embed in \(\mathbb R\), by the minimum in an algebraic equation as in C1151.
We show that \(\sigma\) extends to the corresponding ring for this algebraically closed field, using the **same height \(T\)** in the truncated case.
It suffices to do so over each finite intermediate field \(F\).
Indeed the rank axioms and the prescribed restrictions form closed conditions in a product of compact intervals, and each finite list involves only one finite subextension.

Write \(b=[F:\widehat K]\).
First suppose the original group is dense.
For each small positive \(\epsilon\) in that group choose a basis \(e_1,\ldots,e_b\) of \(F\) with
\[
  0\le v(e_j),\qquad
  \min_j v(a_j)\le v\left(\sum_j a_j e_j\right)
                    \le \min_j v(a_j)+\epsilon
                              \qquad(a_j\in\widehat K).             \tag{6}
\]
For a construction begin with \(1\) and a bound of zero on its span.
A span already constructed is closed, since the current bound makes every Cauchy family of vectors Cauchy in its coordinates and the ground field is complete.
Take a vector outside this span and subtract a member of the span to make the value within \(\epsilon/(3b)\) of the supremum attainable by such subtractions.
The supremum is finite by closedness.
By scaling, make the new vector have value in \([0,\epsilon/(3b))\), keeping the shortfall bound relative to its coset.
In any sum of an old vector and a multiple of the new one the value is the smaller value unless the two are equal.
In the latter case the excess is at most the shortfall bound, by subtracting an old vector after division by the multiplier.
This proves (6) by increasing the previous error by at most \(2\epsilon/(3b)\) at each step.
In the discrete case the value group in \(F\) is discrete too, since an equation of degree at most \(b\) puts it in \(\gamma\mathbb Z/b!\).
Use exact maxima and scale the basis to have values in \([0,\gamma)\).
Then the value of every sum is the minimum of the term values.

Let \(M(x)\) be the matrix of multiplication by \(x\in F\) on this basis and let \(a=u_\epsilon\) in the dense case, \(a=1\) in the discrete case.
For \(x\) integral the entries of \(aM(x)\) are integral by (6) or the discrete normalization.
In fact the image of each basis element has order at least \(v(x)\).
For \(v(x)\ge T\) all these entries have order at least \(T\), using \(T\in\gamma\mathbb Z\) in the discrete case.
Thus in the truncated setting the map \(x\mapsto aM(x)\) passes to the quotients.
In either case apply the resulting linear map to the scalar factor of every matrix \(X\), writing \(J(X)\) for its expansion.
The product formula is
\[
                         J(X)J(Y)=a J(XY).
\]
Take \(\sigma(J(X))/b\), using a cluster point of the entire family of values as \(\epsilon\downarrow0\) in the dense case.
Direct sums and the triangular rule hold before the limit, after permuting coordinates.
For the product bound the loss caused by multiplying \(J(XY)\) by \(a\), after division by \(b\), is at most the input width of \(XY\) times \(1-\sigma(a)\), tending to zero by (5).
On original matrices the same estimate compares the expansion with \(b\) diagonal copies.
This proves extension of the rank, with no error at all in the discrete case.
The scalar tail condition persists by comparison with the original scalars of arbitrarily high order.

### A finite list in a regular local ring

We may therefore work with an algebraically closed valued field \(K'\) whose value group is a nonzero divisible subgroup of \(\mathbb R\), hence dense.
Use height \(T\) in the truncated case.
The residue field \(l\) is algebraically closed and we may choose a section containing \(k\) by C1151.
Over the new constants \(B=R\otimes_k l\) the restriction of the competing rank is at most \(r_l\) by C1028.
To prove the required upper bounds over the enlarged field it suffices to use this new coefficient algebra and \(r_l\).
For the untruncated comparison \(r_{K'}\) is also the greatest extension of \(r_l\), by restriction and greatestness over \(k\).
At height \(T\) the multiplier test over this section gives the same candidate as in (1), by applying C1151 in an extension with full real value group and with the section retained.
In particular its restriction to the original scalars has the required value.
One can retain the section by including a transcendence basis of \(l\) in the construction of the section in the larger field.

Write an integral lift as \(Z(z)\) with coefficients in \(B\) and scalar tuple \(z\) in the new valuation ring \(O'\).
Take the integral affine variety with coordinate ring \(C=l[z]\subset O'\), here meaning the **actual** algebra of the tuple.
For any finite list of nonzero elements of \(C\) there is a regular local ring \(D\) containing \(C\), dominated by \(O'\), with residue field \(l\), in which the list consists of monomials in one regular system of parameters times units.

Indeed apply [de Jong, Theorem 4.1](../audits/literature/dJ96/readme.md#yin), taking the zero set of the product as the proper closed subset.
The finite extension of function fields embeds in \(K'\) since it is algebraically closed.
The valuation has a center on the alteration over the given center on the affine variety.
To see this directly, embed the projective compactification of the alteration in projective space.
Scale homogeneous coordinates of the generic point so they are integral and one is a unit.
The generic point then extends to the valuation ring in the corresponding affine chart.
The graph of the map from the alteration to the original variety is closed even in the product of the compactification and the original variety.
Indeed it is the image of the closed graph of the open immersion by base change of the proper alteration, using separatedness of the projective variety.
Thus the extension together with the original center lies in that graph, as can also be checked by the equations on the chosen chart.
The local ring there in the alteration is dominated by \(O'\) and has residue field \(l\), since it contains \(l\) and its residue embeds in \(l\).

The reduced inverse image has strict normal crossings.
In the regular local ring, the ideals of the components through the center are generated by individual parameters, which can be included simultaneously in a regular system.
Indeed each component is regular of codimension one and the scheme-theoretic intersection of any such list is regular of codimension its length by [de Jong, Section 2.4](../audits/literature/dJ96/readme.md#yin).
By [the regular quotient criterion and the graded ring calculation](../audits/literature/The26b/readme.md#yin-on-regular-parameters), their local equations are independent modulo the square of the maximal ideal.
The parameters generate prime ideals.
A power of their product belongs to the ideal of the original product of functions, by equality of the reduced zero sets.
Every function in the list therefore divides that power and is a monomial times a unit by primality and cancellation.
If the center misses the zero set they are all units.
In characteristic zero the regular local ring can even be chosen in the original function field by [Włodarczyk, Theorems 1.0.2 and 1.0.1](../audits/literature/Wlo05/readme.md#yin), first resolving the variety and then principalizing the product.
In this case one can follow the valuation directly in the blowups by choosing the chart of a generator of smallest value at each center.

### Comparing at the cutoff

Fix \(\ell\ge0\), and take \(d\) at least the degree of \(Z\).
In the previous construction choose the list to be a basis of \(P_{\ell+d}\) at \(z\) over \(l\) with distinct values, extending such a basis of \(P_\ell\) in the notation of [C1151 (4)](Yin_C_A1151_v1.md#the-distribution-for-any-exact-point).
Such bases exist by cancellation of leading residues since \(l\) is the residue field itself.
If the local ring is a field, \(C\) consists of constants and the claim follows from the restriction to \(B\).
Otherwise write \(x_1,\ldots,x_h\) for the chosen parameters and \(\gamma_j=v(x_j)>0\).
The completion of \(D\) is \(l[[x_1,\ldots,x_h]]\) in these coordinates by [the graded ring calculation and Krull intersection](../audits/literature/The26b/readme.md#yin-on-regular-parameters).
Indeed one can expand uniquely in successive degrees in the monomial bases of the graded pieces, and \(D\) embeds by intersection.
Let \(p\) be the length of the scalar tuple and write \(z=f(x)\) for these formal expansions.
Truncation below total degree \(m\) makes errors at the actual tuple of order at least \(m\min_j\gamma_j\), since the differences in \(D\) lie in its maximal ideal to power \(m\).

Choose elements \(W_N\) of orders \(\delta_N\) with
\[
        T/N\le\delta_N<T/N+N^{-2},\qquad T_N'=N\delta_N .
\]
Put \(a_j=\lfloor\gamma_j/\delta_N\rfloor\) and take \(N\) large so these integers are positive.
Use independent scalar variables \(y_1,\ldots,y_h\) and set
\[
             \widetilde z=f(y_1 w^{a_1},\ldots,y_h w^{a_h})
                       \in l[y][[w]]^p,\qquad
             P(w)=Z(\widetilde z)\bmod w^N                         \tag{7}
\]
with representative of degree less than \(N\).
At \(w=W_N,\ y_j=x_j/W_N^{a_j}\) all scalars are integral and this representative gives the actual matrix modulo orders at least \(T\).
Indeed the omitted monomials have weight at least \(N\delta_N\) and the finite degree errors above can be made of order greater than \(T\).
Write \(\sigma\) again for the competing rank.
By (3), \(W_N^N=0\) in this quotient, and by (2) for the independent variables, we have
\[
           \sigma(X)\le \frac{(r_l)_{l(y)}(T_N(P))}{N}.             \tag{8}
\]
Apply (2) to the pullback along the indicated evaluation of the variables \(y\).
Here the restriction on \(B\) can be smaller than \(r_l\).
Apply (2) at that restriction, then use monotonicity of the natural extension, which follows from the finite restriction formula of C1028.

Interpret \(w\) in \(l(y)((w))\) with value \(\delta_N\), trivial on \(l(y)^\times\).
Let \(\beta_N\) be the profile of \(\widetilde z\) on polynomials over \(l\).
The right side of (8) equals
\[
                     \frac{F_{Z,\beta_N}(T_N')}{T_N'}
\]
for the coefficient rank \(r_l\).
Indeed in a realizing field containing the Laurent series field, choose a section containing \(l(y)\).
The rank at that height on \(B\otimes_l l(y)[w]/w^N\) satisfies the finite multiplier rule of C1151, by the scalar formula on matrices over the section and restriction of the greatest residue rank.
Its value is therefore normalized multiplication on the powers of \(w\).
Series agreeing modulo \(w^N\) are identical in the truncated ring.

All scalar relations among monomials through degree \(\ell+d\) persist at \(\widetilde z\), since (7) before truncation is a homomorphism on the formal series ring.
Each basis element on our list has order \(\sum_j c_j\gamma_j\) from a monomial of exponents \(c_j\) times a unit.
After substitution its order is \(\sum_j c_j a_j\delta_N\) since the constant term of the unit is nonzero.
These orders tend to their original values, hence are eventually distinct in the same order.
Thus the scalar coefficient spaces and multiplication matrices in the indicated degrees can be identified in these bases.
Their row orderings at any threshold outside the finite list of original differences eventually agree.
Consequently \(D_\ell^{\beta_N}(s)\rightarrow D_\ell^\alpha(s)\) except at finitely many \(s\), where \(\alpha\) now denotes the orders at the original tuple over \(l\).

Use [C1151 (4)](Yin_C_A1151_v1.md#the-distribution-for-any-exact-point) with its upper bound for \(\beta_N\) and its lower bound for \(\alpha\).
Integrating the distribution functions and using \(T_N'\rightarrow T\) gives
\[
        \sigma(X)\le F_{Z,\alpha}(T)/T+
                              n(1-H_\ell/H_{\ell+d}).
\]
Here the width bound is [C1150 (2)](Yin_C_A1150_v1.md#counting-polynomial-dimensions), a monomial count over \(l\).
Letting \(\ell\rightarrow\infty\) proves the truncated comparison.

### No cutoff

Use the same regular local ring construction with no specified functions.
Retain the assumption that the competing scalar ranks tend to zero at infinity.
In positive local dimension fix a scalar \(W\) of order \(\min_j\gamma_j>0\) and put all \(a_j=1\) in (7).
At \(w=W,\ y_j=x_j/W\), the actual matrix now differs from \(P(W)\) by a matrix divisible by \(W^N\).
Equations (2) and (3) give
\[
     \sigma(X)\le \frac{(r_l)_{l(y)}(T_N(P))}{N}
                                             +2n\sigma(W^N).      \tag{9}
\]
The substitution \(x_j\mapsto y_j w\) into formal series is injective, since the nonzero first homogeneous part gives a nonzero polynomial in independent variables.
Thus the two field maps of \(\operatorname{Frac} C\), into \(K'\) and into \(l(y)((w))\), give the same greatest rank over \(r_l\) on the original matrix.
The first term in (9) is bounded by the latter rank by [C1046](Yin_C_A1046_v1.md#decision-reviewed-laurent-rank) on normalized truncations, applied over \(l(y)\) to the matrix of series \(Z(f(yw))\).
Its entries use only finitely many coefficient vectors over \(l(y)\), so the assertion about the tensor subring there applies.
Composition of natural ranks gives the indicated greatest rank.
The second term in (9) tends to zero.
This proves comparison in the remaining case.

Finally the greatest extensions form a closed face.
For a convex combination the gaps to the greatest extensions of the restrictions are nonnegative on every matrix, and they add with the mixture weights by affinity.
A mixture giving equality therefore has equality on both parts when both weights are positive.
Closedness follows by continuity and restriction, which also reflects the order of the original ranks.

## Current assessment

[Selected decision](#decision-reviewed-greatest-valued-extensions)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T20:26 |
| status | open |
| reason | Examine the order comparison for both scalar rings, extension of competing ranks, regular local parameters and finite truncation estimates. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both greatest extensions, finite truncated powers, topological, affine, order and face assertions. |
| argument | [Argument](#argument) | Whole argument including (2)–(9), the two splittings, continuous and discrete changes of field, principalization and the formal substitutions. |
| dependency | [C1028](Yin_C_A1028_v1.md#decision-reviewed-maximal-extension) | Greatest natural extension to a field, finite restriction formula and composition, monotonicity and continuity. |
| dependency | [C1151](Yin_C_A1151_v1.md#decision-reviewed-abstract-orders) | Multiplier characterization, affine order comparison, realization in enlarged fields, endpoint and two row estimates. |
| dependency | [C1150](Yin_C_A1150_v1.md#decision-reviewed-finite-orders) | Polynomial space dimension estimate and error width by the lower set count. |
| dependency | [C1022](Yin_C_A1022_v1.md#decision-reviewed-generic-center) | Polynomial sublevels of any matrix rank. |
| dependency | [C982](Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Dimensions on formulas, kernels, images, sums and intersections. |
| dependency | [The26b](../audits/literature/The26b/Yin_U001.md#finite-extension-valuation) | Extending the valuation to an algebraic closure by domination, Tag 00IA. |
| dependency | [dJ96](../audits/literature/dJ96/readme.md#yin) | Theorem 4.1 with the conventions of 2.4 and 2.20, accepted at the level of the stated regular alteration. |
| dependency | [The26b on regular rings](../audits/literature/The26b/readme.md#yin-on-regular-parameters) | Commutative Algebra, Lemmas 51.4 and 106.1–106.4 on the completion, primes and intersections of components. |
| dependency | [Wlo05](../audits/literature/Wlo05/readme.md#yin) | Theorems 1.0.2 and 1.0.1 for the additional characteristic zero observation without changing the function field. |
| dependency | [C1046](Yin_C_A1046_v1.md#decision-reviewed-laurent-rank) | Bound for normalized truncations on the tensor subring with Laurent series. |
| support | [C1038](Yin_C_A1038_v1.md#decision-reviewed-generic-bound) | Earlier comparison at a generic point and polynomial translation. |

### Decision reviewed-greatest-valued-extensions

| Field | Value |
| --- | --- |
| date | 2026-12-21T20:35 |
| status | proved |
| reason | Independent inspection confirms both comparisons and the change of valued field. The geometric inputs use the accepted statements on regular alterations and principalization. The almost orthogonal basis argument is also recorded in [CM18, Proposition 1.3](../audits/literature/CM18/readme.md#yin). |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both greatest extensions, finite truncated powers, topological, affine, order and face assertions. |
| argument | [Argument](#argument) | Whole argument including (2)–(9), the two splittings, continuous and discrete changes of field, principalization and the formal substitutions. |
| dependency | [C1028](Yin_C_A1028_v1.md#decision-reviewed-maximal-extension) | Greatest natural extension to a field, finite restriction formula and composition, monotonicity and continuity. |
| dependency | [C1151](Yin_C_A1151_v1.md#decision-reviewed-abstract-orders) | Multiplier characterization, affine order comparison, realization in enlarged fields, endpoint and two row estimates. |
| dependency | [C1150](Yin_C_A1150_v1.md#decision-reviewed-finite-orders) | Polynomial space dimension estimate and error width by the lower set count. |
| dependency | [C1022](Yin_C_A1022_v1.md#decision-reviewed-generic-center) | Polynomial sublevels of any matrix rank. |
| dependency | [C982](Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Dimensions on formulas, kernels, images, sums and intersections. |
| dependency | [The26b](../audits/literature/The26b/Yin_U001.md#finite-extension-valuation) | Extending the valuation to an algebraic closure by domination, Tag 00IA. |
| dependency | [dJ96](../audits/literature/dJ96/readme.md#yin) | Theorem 4.1 with the conventions of 2.4 and 2.20, accepted at the level of the stated regular alteration. |
| dependency | [The26b on regular rings](../audits/literature/The26b/readme.md#yin-on-regular-parameters) | Commutative Algebra, Lemmas 51.4 and 106.1–106.4 on the completion, primes and intersections of components. |
| dependency | [Wlo05](../audits/literature/Wlo05/readme.md#yin) | Theorems 1.0.2 and 1.0.1 for the additional characteristic zero observation without changing the function field. |
| dependency | [C1046](Yin_C_A1046_v1.md#decision-reviewed-laurent-rank) | Bound for normalized truncations on the tensor subring with Laurent series. |
| support | [C1038](Yin_C_A1038_v1.md#decision-reviewed-generic-bound) | Earlier comparison at a generic point and polynomial translation. |
| review | [R1106](../audits/reviews/Yin_R_A1106_v1.md#finding) | Both scalar rings, the finite calculation, continuity, the full proof, all declared inputs and comparisons. |
