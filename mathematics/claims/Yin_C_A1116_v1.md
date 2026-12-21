---
author: Yin
---
# Equivariant Betti inequalities and domains over division rings

The integral rank test of [C426](Yin_C_A0426_v1.md#statement) used sofic models to reach ordinary polynomial rings.
Here a linear complex carrying the action on the variables acts directly on a resolution over the division ring.
One more point matters for zero divisors.
A positive rank in the limit must be proved for **every** nonzero polynomial.
We get it by comparing the left and right dimensions of a bimodule in large tensor powers.

I developed this argument for Yin on 21 December 2026 UTC for [A0001](../tasks/Yin_T_A0001_v1.md#contract) along [S15](../strategies/Yin_S_A0015.md#route).
It applies in particular to the homogeneous ranks on the [sphere in C1112](Yin_C_A1112_v1.md#a-bound-in-each-degree).
The algebraic argument does not require the sphere realization.

## Statement

Let \(D\) be a division ring generated as a division ring by central complex scalars and the image of a group \(Q\) in \(D^\times\).
Write \(g\) for the image of \(g\in Q\).
A finite dimensional complex representation on \(V\) of dimension \(r>0\) will be called compatible here if
\[
             g\longmapsto\rho_V(g)\otimes g
\]
extends to a unital complex algebra homomorphism \(\Phi_V:D\rightarrow M_r(D)\).
This is a hypothesis about the given division ring.
It is automatic for unitary representations when \(D\) is the division closure of \(\mathbb C Q\) in \(L^0(\mathcal N(Q))\) and this closure is a division ring.

For a compatible representation form \(S=S_D(V)=\operatorname{Sym}(V)\otimes_{\mathbb C}D\), with coefficients on the right, the given products on both factors and \(gv=\rho_V(g)(v)g\).
Write \(S_n\) for the homogeneous piece of degree \(n\), of right dimension \(h_n=\binom{n+r-1}{r-1}\).
We prove the following.

1. For a finite dimensional graded right module over \(S\), with dimension over \(D\), the minimal graded Betti table is a positive combination of ordinary pure tables of length \(r+1\), allowing the empty sum.
   The precise normalization is in (3) below.
   There is no bound on \(r\) for this conclusion.
2. For every nonzero \(F\in S_m\) and \(n\ge0\),
   \[
                   \dim_D(FS_n)\ge
                     \frac{h_n}{\dim_D(DFD)}\ge\frac{h_n}{h_m}.      \tag{1}
   \]
   Here \(DFD\) denotes the additive span.
   The dimensions in (1) are right dimensions.
3. For \(r\le4\) and any matrix \(X\) of homogeneous forms of one degree \(m\), the normalized rank has an integer limit.
   \[
           \lim_{n\rightarrow\infty}
            \frac{\operatorname{rk}_D(X:S_n^p\rightarrow S_{n+m}^q)}
                 {h_n}.                                             \tag{2}
   \]
   The ring \(S\) is a domain and admits left and right fractions.
   The limit in (2) is the rank in its division ring of fractions.
   In particular no pair of nonzero polynomials can have zero product, in **any** degrees.
4. The domain and fraction conclusions hold for direct sums of compatible representations of dimensions at most four, for subrepresentations of sums of tensor products of these representations, and for compatible filtered representations with successive quotients of these types.
   In the case of the actual group division closure above, finite image factors of any dimension are also allowed in these constructions.

In particular no soficity is needed for unitary actions in the indicated classes.
This does not assume or prove automatic compatibility for all representations of an arbitrary group division ring.
The restriction to four concerns one factor at a time.
The positivity assertion alone need not make a limit integral in five variables, as the ordinary examples of [C430](Yin_C_A0430_v1.md#statement) show.

## Argument

### Passing the group action through division

The extension defining compatibility is unique.
For two compatible twists the entrywise composite gives the tensor product twist by its values on the group.
A scalar intertwiner continues to intertwine the actions of \(D\), since the identity passes through inverses of nonzero elements.
Every invariant complex subspace and its quotient inherit compatible twists.
Indeed in an adapted basis upper block triangularity is preserved by inversion of invertible matrices in finite dimension over a division ring, since the two square diagonal blocks must then be invertible.
This proves the assertion first on the group algebra and then through all division operations.
Thus all symmetric and exterior powers are compatible.
Writing
\[
                 E(U)=U\otimes_{\mathbb C}D
\]
with left action through \(\Phi_U\), the identification \(E(U)\otimes_D E(W)=E(U\otimes W)\) is given on scalar bases by concatenation.
Symmetrization, multilinear products and all other equivariant complex maps extend to bimodule maps.
In particular the indicated algebra \(S\) is well defined and associative.
The group-algebra rule and finite generation by ring operations and inversions from the given elements force its product.
For the group division closure the unitary assertion follows from [C1102](Yin_C_A1102_v1.md#twists-and-the-two-supports-of-a-column).

All finite dimensional rational representations of \(\mathrm{GL}(V)\) restricted along \(\rho_V\) are compatible.
Indeed \(\det V\) is compatible by exterior powers and its twist is an automorphism since the image contains each \(g\) and all scalars.
Thus its inverse character is compatible.
For a rational representation, the map taking \(u\) to the vector valued function \(A\mapsto A\cdot u\) is injective and intertwines the action with right translation of the argument.
Its components are polynomials in the entries divided by one fixed power of the determinant.
Under right translation each row of coordinate functions transforms as \(V\), so the whole space with a fixed polynomial degree bound and that denominator is a sum of symmetric powers of copies of \(V\) tensored with a determinant character.
This proves the claim.

### Left and right dimensions

For a compatible \(U\) of dimension \(b\), the scalar basis of \(E(U)\) spans on the left as well.
Its left span is stable under right multiplication by each \(g\), by passing \(g\) across the basis using \(\rho_U(g^{-1})\).
Every nonzero right multiplier preserving that span maps it onto itself by finite left dimension and injectivity.
The span is therefore stable under all of \(D\).

Let \(W\subseteq E(U)\) be a subbimodule, with left and right dimensions \(a,c\).
Over a division ring tensoring preserves injections.
Consequently \(W^{\otimes_D k}\) embeds in \(E(U^{\otimes k})\) and has left and right dimensions \(a^k,c^k\), respectively, by using bases on the corresponding sides.
For each scalar tensor basis vector the complex span of its \(Q\)-orbit has dimension at most
\[
                           M_k=\binom{k+b^2-1}{b^2-1}.
\]
Indeed \(\rho_U(g)^{\otimes k}\) has entries homogeneous of degree \(k\) in just \(b^2\) variables, so each orbit lies in the span of the coefficient vectors of these monomials.
Filter \(U^{\otimes k}\) by adding these orbit spans successively.
Each quotient has dimension at most \(M_k\).
Apply \(E\) and intersect the filtration with \(W^{\otimes_D k}\).
Every nonzero factor of this last filtration has both dimensions between one and \(M_k\), by the preceding left spanning argument on the ambient quotient.
It follows that \(a^k\le M_k c^k\) and \(c^k\le M_k a^k\).
Taking roots gives \(a=c\).
In particular the scalar basis of \(E(U)\) is a basis on either side.

Take \(W=DFD\subset S_m\) and the image \(W S_n\subseteq S_{m+n}\).
Both are bimodules.
The elements \(F x^\beta\) over scalar monomials of degree \(n\) are **left** independent.
Indeed expand \(F\) with coefficients on the left and take its largest monomial in a multiplicative order.
In any left linear combination the largest translated leading monomial from a nonzero summand cannot cancel.
Thus the right dimension of \(W S_n\) is at least \(h_n\) by equality of the two dimensions.
A right basis of \(W\) can be taken from \(d_iF\), \(d_i\in D^\times\).
Hence \(W S_n=\sum_i d_i F S_n\) and each summand has right dimension \(\dim_D(F S_n)\).
This proves (1).

### Finite modules and their tables

Let \(M\) be a graded right \(S\)-module of finite total dimension over \(D\).
It has a finite resolution by finitely generated graded free modules of length at most \(r\).
Indeed the filtration by degrees has factors that are finite sums of shifts of \(D=S/S_{>0}\).
This last module has its right Koszul resolution, with terms \(\bigwedge^i V\otimes_{\mathbb C} S(-i)\) and ordinary alternating removal of a letter followed by left multiplication by that letter.
Exactness follows from the usual polynomial complex tensored on the right with \(D\).
For instance in a nonzero multidegree the scalar complex is the exterior complex on the supported indices with contraction by the all-ones functional, contracted back by wedging one supported basis vector.
The zero multidegree gives the augmentation.
To extend two resolutions across a short exact sequence, lift free generators in degree zero of the quotient resolution to homogeneous preimages and add those from the submodule resolution.
The kernel then has a short exact sequence with the two old kernels by projection to the quotient generators.
Repeat on the kernels, yielding the bound on length.

Whenever a differential has a nonzero scalar entry in \(D\) between equal shifts, clear its row and column by homogeneous basis changes and cancel the two-term isomorphism.
Adjacent differentials are zero on that isolated pair by the complex identity.
We obtain
\[
           F_i=\bigoplus_k S(-k)^{\beta_{i,k}},\qquad 0\le i\le r
\]
with each differential strictly decreasing the generator degree \(k\) on every nonzero component.
The multiplicities are the minimal Betti numbers.
They are independent of choices since after reducing modulo \(S_{>0}\) the differentials are zero.
Indeed the identity on the module lifts between free resolutions in either direction by lifting homogeneous generators successively, and the composites are homotopic to the identities by the same lifts on the differences after removing previously constructed homotopy terms.

A pure table of type \(d=(d_0<\cdots<d_r)\) has just one nonzero entry per column, in degree \(d_i\), of size
\[
                b_i(d)=\frac{\prod_{j>0}(d_j-d_0)}
                               {\prod_{j\ne i}|d_j-d_i|}.            \tag{3}
\]
In particular \(b_0=1\).
The table \(\beta\) and these pure tables obey
\[
            \sum_{i,k}(-1)^i\beta_{i,k}\,P(k)=0
                   \quad(\deg P<r).                                 \tag{4}
\]
For \(\beta\) this follows by divisibility of the alternating Laurent numerator by \((1-t)^r\), since the Hilbert series of \(M\) is finite and \(S\) has Hilbert series \((1-t)^{-r}\).
For (3) use the leading coefficient of polynomial interpolation.

### The adjacent inequalities

We give the positivity argument over \(D\).
The choice of tests is due to [Eisenbud and Schreyer, Sections 4 and 7](../audits/literature/ES09/Yin_U001.md#use-of-the-pairing).
For now let \(r\ge2\).
Take any list \(f_0<\cdots<f_r\) of integers with \(f_\tau=c,\ f_{\tau+1}=c+2\) for some \(0\le\tau<r\).
Use the \(r-1\) integers \(f_i\) with these two removed, denoted collectively by \(A\).
Define
\[
       j(k)=\#\{a\in A:a<k\},\qquad p(k)=\prod_{a\in A}|a-k|.
\]
For each \((i,k)\) set \(j=j(k)\) and \(q=i-j\).
Keep the entry if
\[
        q\ge2\quad\text{or}\quad
        \big(0\le q\le1\ \text{ and }\
          [\,j<\tau\ \text{or}\ (j=\tau,\ k\le c+q)\,]\big).
\]
We claim
\[
                   \sum_{\rm kept} (-1)^q p(k)\beta_{i,k}\ge0.       \tag{5}
\]

Put \(S^0=\operatorname{Sym}(V)\).
By [the equivariant bundle and linear complex of ES09](../audits/literature/ES09/Yin_U001.md#es09-u001), take a free complex with terms \(E^j=S^0(a+j)\otimes_{\mathbb C}U_j\), \(0\le j<r\), for the root sequence consisting of \(-a'\), \(a'\in A\), in decreasing order.
Take \(a\) large enough for the entire finite window of twists \(-k\) in the table.
In degree \(-k\) the cohomology vanishes except in index \(j(k)\), with dimension a fixed positive multiple of \(p(k)\) there.
The multiple is independent of \(k\).

Here the complex can be taken rationally \(\mathrm{GL}(V)\)-equivariant.
We justify this use of the construction on [p. 33](../literature/pdf/ES09--arxiv-v3.pdf#page=33).
The bundle on \(\mathbb P(V^*)\) is a twisted Schur functor of the tautological quotient as in [Theorem 6.2](../literature/pdf/ES09--arxiv-v3.pdf#page=29).
Its dual embeds equivariantly in a twist of a trivial bundle with a rational coefficient representation, by dualizing the Schur quotient of the trivial bundle.
Thus the section spaces of its twists are rational representations as subspaces of vector valued forms, with equivariant multiplication.
The linear resolution of the truncated section module starts in degree \(a\) with the full section space in that degree.
At each following step take the **whole** kernel in the next generator degree.
These spaces generate the successive kernels since the resolution is linear, and there are no relations in a generator degree among those generators.
Inductively this is the same linear resolution up to basis changes, with equivariant maps and rational coefficient spaces.
Its graded dual complex over \(S^0\) gives the desired \(E^j\).
No equivariant choice of a splitting is needed.

Replace each graded piece of this complex by its bimodule \(E(-)\) from the first part of the proof, using the ordinary polynomial multiplication to act on the left.
Write \(\widetilde E^j\) for the resulting graded left \(S\), right \(D\) bimodule.
Equivariance makes the differential linear on both sides.
In fact
\[
               \widetilde E^j=S(a+j)\otimes_D E(U_j)
\]
by concatenation, so it is free as a left \(S\)-module.
Form the total complex of \(F_i\otimes_S\widetilde E^j\) in internal degree zero with chain degree \(i-j\), giving one differential the usual sign to make the two anticommute.
It is a finite complex of right \(D\)-spaces.
It has zero homology in positive chain degrees since every row at fixed \(j\) is exact for \(i>0\).
Indeed one removes the least \(j\) part of a positive degree cycle by horizontal exactness and continues to larger \(j\).

We record how to compute its homology after cancelling vertical differential pairs.
Split each vertical column separately in each generator summand of \(F_i\) into cohomology spaces and pairs on which the vertical differential is an isomorphism.
Cancel the isomorphisms by ordinary elimination in a complex.
For one such arrow \(u\) this removes its source and target after replacing a remaining block \(d\) between the same two chain degrees by \(d-bu^{-1}a'\), where \(a'\) goes to the removed target and \(b\) leaves the removed source.
This is the row and column clearing used above.
All corrections use arrows that decrease \(i\) and decrease the generator degree by at least the decrease in \(i\), with the inverse of the cancelled vertical arrow preserving both labels.
Thus the other vertical pairs remain unchanged at fixed \(i\) and can all be cancelled.

The remaining space \(C_q\) in chain degree \(q\) consists of the vertical cohomology summands with \(i-j(k)=q\).
Their right dimensions are the indicated constant times \(\beta_{i,k}p(k)\).
Every arrow out of \((i,j,k)\) goes to some
\[
                 (i-l,\ j-l+1,\ k'),\qquad l\ge1,\quad k'\le k-l .
\]
In particular the kept part \(B'\) of \(C_1\) maps to the kept part \(A'\) of \(C_0\).
For \(j=\tau\) only \(l=1\) can leave \(j\) unchanged, in which case \(k\le c+1\) gives \(k'\le c\).
By exactness in positive degrees,
\[
           \sum_{q\ge2}(-1)^q\dim_D C_q
                       =\dim_D\ker(C_1\rightarrow C_0)
                       \ \ge\ \dim_D B'-\dim_D A'.
\]
This proves (5).

For \(r=1\) take the same (5) with \(A\) empty and \(j=0,\ p=1\).
The generators in column one with \(k\le c+1\) map only to generators in column zero with \(k\le c\).
Restrict the injection to these summands in a sufficiently high common degree and count dimensions, using \(h_n=1\).

### The cone in a finite window

We include the finite argument for sufficiency of (4), nonnegativity and (5).
It uses the facet distinction in [ES09, Proposition 2.1](../literature/pdf/ES09--arxiv-v3.pdf#page=11).
Choose integers \(l<u\) so large in range that all entries of the table lie in the window \(l+i\le k\le u+i\).
In this space the \(r\) equations (4) are independent by testing distinct degrees.
The resulting real space has dimension \(1+(r+1)(u-l)\).
Consider the strictly increasing lists in the window ordered coordinatewise.
Maximal chains from the bottom list to the top list increase one entry by one at each step, since one can reach any larger list by raising the rightmost deficient position first.
There are exactly \(1+(r+1)(u-l)\) lists on a maximal chain.
Their pure tables are independent.
Indeed after omitting zero weights, the first list in a positive combination is read from the least occupied degree in each column.
Its coefficient is the minimum over columns of the entry there divided by (3), since some column advances at the next list and never returns.
Subtract and continue.
This also proves uniqueness across chains, and hence by separating signs proves independence.
Thus the cones of nonnegative combinations on these chains are full dimensional and intersect in common faces.

A facet given by deleting one list belongs to two cones if the two steps around that list can be interchanged and are distinct.
They lie on opposite sides since their interiors are disjoint.
Deleting the first or last list, or a list between two advances in the same position, gives a coordinate hyperplane, with the remaining cone on the nonnegative side.
The only other case is when advancing position \(\tau+1\) and then \(\tau\) is forced by consecutive entries of the lower neighbor.
The deleted intermediate list \(f\) has \(f_\tau=c,\ f_{\tau+1}=c+2\).
The preceding list \(f^-\) has \(c,c+1\) there and the following list \(f^+\) has \(c+1,c+2\).

The functional (5) vanishes on the latter facet and is positive on the omitted table.
To verify this, entries at \(k\in A\) contribute zero anyway.
For \(k\le f_i^-\) all other entries are kept.
Indeed before \(\tau\) we have \(j\le i\), in the two distinguished columns we have \(j\le\tau\) with the indicated degree bounds, and later \(j\le i-2\).
The signed weight there is \((-1)^i\prod_{a\in A}(a-k)\), so (4) gives zero on every pure table of type at most \(f^-\).
For \(k\ge f_i^+\) the nonzero weights are all discarded.
Before \(\tau\) one has \(j>i\), in the two distinguished columns \(j\ge\tau\) with the degree cut excluding equality at \(\tau\), and later \(j\ge i-1>\tau\).
At \(f\) only the positive weight in column \(\tau\) at \(c\) contributes.
This proves the assertion.

The union of the chain cones contains every table satisfying the displayed tests.
Indeed if such a table were outside the closed finite union, join it to a generic interior point of one cone by a segment avoiding all faces of codimension at least two before the endpoint.
Such choices exist since the cones from the endpoint through these lower dimensional faces have empty interior.
At first exit the segment crosses an exterior facet from the strictly positive side, contradicting the corresponding weak inequality at the endpoint.
At the crossing there is an interval immediately before exit in one cone, and the affine functional is strictly positive on that interval.
This proves the first assertion.

### Truncation and the integer limit

Let \(X\) be as in (2).
For \(m=0\) the rank on \(S_n\) is \(h_n\) times the matrix rank over \(D\), by elimination using constant matrices.
Suppose \(m>0\).
Use the cokernel of \(S(-m)^p\rightarrow S^q\), and quotient out all pieces in degrees \(>L\), \(L\ge m\).
This is a finite dimensional graded right module with \(q\) minimal generators in degree zero and all first relations generated in degrees \(m,L+1\).
Indeed the extra relations come from the full free space in degree \(L+1\), which generates all higher degrees.
The preceding theorem gives a positive combination of (3) for its minimal resolution.
Every list used starts at zero and has second entry \(m\) or \(L+1\), since the individual pure entries are positive.
The total mass is \(q\).

Let \(H(n)\) be the dimension of the untruncated cokernel, with \(H(n)=0\) at negative degrees, and write \(\Delta H(n)=H(n)-H(n-1)\).
For \(n\le L\), \(\Delta^{r-1}H(n)\) is the corresponding weighted sum of
\[
                      \sum_{d_i\le n}(-1)^i b_i(d).
\]
This follows by multiplying the Hilbert series by \((1-t)^{r-1}\).
Let \(L\) tend to infinity along a subsequence on which the weights converge weakly on the compact space of lists allowing terminal entries \(+\infty\).
One can use the finite prefix argument of [C426](Yin_C_A0426_v1.md#pure-diagrams-and-escaping-degrees).
For fixed \(n\) the displayed expression is continuous, since escaping degrees vanish from the sum and their factors in each remaining coefficient tend to one.
The limiting measure is carried on the list \((0)\) and lists starting with \(0,m\), with the infinite entries omitted.
This gives exactly [C426, (2)](Yin_C_A0426_v1.md#pure-diagrams-and-escaping-degrees) with total mass \(q\).

For \(r\le4\) the [numerical estimate and summation in C426, (3)–(4)](Yin_C_A0426_v1.md#the-four-variable-estimate) apply.
For each nonfree list the absolute sums of the displayed expression through \(N\) are bounded by \(C_m(N+1)\), and for each fixed such list the expression is eventually zero.
Thus the Cesàro mean of \(|\Delta^{r-1}H(n)-w|\) tends to zero, with \(w\) the mass of \((0)\).
The differences are integers, so \(w\) is an integer.
Summing back gives \(H(n)/h_n\rightarrow w\) when \(r\ge2\).
For \(r=1\), (1) gives injectivity for every nonzero scalar homogeneous polynomial on each \(S_n\), since \(h_m=h_n=1\).
For an equal degree matrix write \(X=x^m A\) with \(A\) constant and the single variable \(x\) on the left.
Its rank is the constant rank of \(A\) in each degree by elimination followed by the injective \(x^m\).
Thus the limit in (2) exists in all the stated cases, equal to \(q-w\) by using \(H(n+m)\) and \(h_{n+m}/h_n\rightarrow1\), or by Cesàro averaging in one variable.

For nonzero homogeneous scalars (1) now forces the limit to be one.
A zero product of nonzero homogeneous \(F,G\) is impossible since \(G S_n\) would lie in the kernel of \(F\) on \(S_{n+\deg G}\), whereas their normalized dimensions tend to one and zero respectively.
Taking highest parts proves the domain assertion.

### Fractions and matrix ranks

The left and right dimensions of \(S_{\le n}\) are both \(\binom{n+r}{r}\).
For nonzero elements of degrees at most \(b\), the two right translates \(x S_{\le n},y S_{\le n}\) meet nontrivially in \(S_{\le n+b}\) for large \(n\), since their dimensions add to more than the ambient dimension.
The same holds for left multiples.
Thus both Ore conditions hold.
One can see the fraction division ring directly for any such domain.
On the spaces \(S_{\le n}\) take left multiplication followed by truncation, in the product of their right endomorphism rings modulo sequences of ranks \(o(\dim_D S_{\le n})\).
The latter sequences form an ideal by the rank inequalities.
Products agree on inputs of degrees at most \(n-b\) for the corresponding fixed degree bound \(b\) on the first operator applied.
Every nonzero multiplier has full limiting normalized rank by injectivity there, and is a unit in the quotient by inverting on complements of the kernels and extending by zero.
Consequently \(S\) embeds, and its right fractions form a division ring by common right multiples as in [C426](Yin_C_A0426_v1.md#the-polynomial-ring).
Common left multiples give the same ring.
A map on \(S\) into any ring sending the nonzero elements to units extends uniquely by evaluating the fractions, since two right fractions agree exactly when the numerators agree after passing to a common denominator.

For a fixed matrix, reduction over the fraction division ring by invertible matrices changes the section ranks only by errors of order \(o(\dim_D S_{\le n})\), since the inverses in this quotient give the reverse rank inequalities.
Thus their normalized limit is its fraction rank.
For a matrix of degree \(m\) as in (2) the truncated rank is the sum of the homogeneous ranks through input degree \(n-m\).
Consequently (2) equals this fraction rank.

### Several representations

Suppose \(U\) is compatible and \(S_D(U)\) is a domain.
Write \(T\) for its fraction division ring.
A further compatible representation \(V\) of \(Q\) remains available over \(T\).
In detail use the abstract group \(Q'=Q*F\), with \(F\) free on a basis of \(U\), mapping these new group generators to the corresponding nonzero variables in \(T\).
The representation \(V\) is taken trivial on \(F\).
Extend its twist first from \(D\) to \(S_D(U)\) by sending each variable to the same scalar diagonal matrix.
This respects multiplication because \(\Phi_V\) and each twist by \(\operatorname{Sym}^n U\) commute up to the scalar flip of the two representation spaces, by the identities on \(Q\).

Every nonzero \(x\in S_D(U)\) goes to an invertible matrix over \(T\).
Indeed the action of its twisted matrix on a column over \(S_D(U)\) of bounded degree \(n\), with output allowed up to \(n+\deg x\), is the map
\[
           (L_x:S_{\le n}\rightarrow S_{\le n+\deg x})
                                      \otimes_D\operatorname{id}_{E(V)}
\]
after moving the \(V\) coordinate to the front by the scalar flip, with \(S=S_D(U)\) in this display.
For a variable this is ordinary multiplication, and for a coefficient of \(D\) it is the twist commutation just verified.
This map is injective by flatness over \(D\).
A kernel column over \(T\) could be cleared by a common right denominator, which proves the assertion.
The fraction property therefore gives the required compatible twist on \(T\).
The image of \(Q'\) generates \(T\) as a division ring over \(\mathbb C\), as needed for the dimension argument.

The polynomial algebra for \(U\oplus V\) embeds into \(S_T(V)\) by using \(U\) inside \(T\).
The two sets of variables commute and ordering the \(V\) variables first proves injectivity coefficient by coefficient.
Thus we can adjoin compatible blocks of dimension at most four successively.
For the actual group division closure, start by combining any finite image summands into one block.
They are unitarizable by averaging over the finite image.
The [finite action argument of C426](Yin_C_A0426_v1.md#starting-with-a-block-of-arbitrary-finite-image) through the proof that \(S_0\) is a domain uses only the finite coset decomposition of the group division ring and [C393](Yin_C_A0393_v1.md#polynomial-coefficients-with-a-finite-action).
One may take the whole \(Q\) and all complex coefficients there.
In particular the coset summands over the division ring generated by the kernel are independent by [the subgroup and crossed product calculation](../audits/literature/LL18/Yin_U001.md#normal-crossed-product).
They are closed under multiplication and exhaust \(D\) by finite dimension over that subring.
This identifies the crossed product there with the indicated twisted polynomial ring.
No finite approximation of \(Q\) is used.

For tensor products use the [polynomial substitution of C426](Yin_C_A0426_v1.md#the-polynomial-ring).
For a tensor summand of dimension \(e\), take \(e\) separate copies of its list of factors and send a simple tensor to the sum over copies of the products of its entries.
The dual map sums \(e\) simple tensors and is onto by expansion in a tensor product basis.
Hence the substitution on scalar polynomials is injective, also on a subrepresentation and for several summands using disjoint copies.
Use a one-dimensional trivial factor for an empty tensor product.
Equivariance and the intertwiner property in each finite degree give an injection with right coefficients in \(D\).

Finally take a compatible representation with a finite invariant filtration as stated.
Give a basis in successive layers increasing integer weights starting at one.
Products of variables add weights.
The action on polynomials of fixed degree preserves the weight filtration, and the same is true of \(D\) by the invariant subspace argument.
The associated graded twist is the one for the direct sum of the layers, since this holds on the group.
The product of two highest weight parts is nonzero by the direct sum and substitution assertions, proving the result.
The left and right dimension and fraction arguments apply unchanged in every dimension once the domain property holds.

## Current assessment

[Selected decision](#decision-reviewed-equivariant-tables)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T16:32 |
| status | open |
| reason | The direct equivariant construction, the dimension comparison over a division ring and the extensions to further blocks need independent verification. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Pure decomposition, positive lower bound, integer rank in at most four variables, domains and fractions for the larger classes. |
| argument | [Argument](#argument) | Compatible actions, tensor powers, finite resolutions, equivariant linear complexes and facet tests, truncation, rank and iteration. |
| dependency | [ES09](../audits/literature/ES09/Yin_U001.md#es09-u001) | Equivariant bundle and linear resolution with the stated cohomology in any finite window, Theorems 6.2 and 6.4 and Propositions 6.8 and 6.9. |
| dependency | [C426](Yin_C_A0426_v1.md#decision-reviewed-twisted-polynomials) | Compactness of weighted lists, absolute sum estimate in dimensions through four, fraction comparison, finite image starting block and scalar tensor substitution. |
| dependency | [C1102](Yin_C_A1102_v1.md#decision-reviewed-alternating-chains) | Extension of unitary twists for the group division closure. |
| dependency | [C393](Yin_C_A0393_v1.md#decision-reviewed-permutation-products) | Domain for the finite action crossed product. |
| dependency | [LL18](../audits/literature/LL18/Yin_U001.md#normal-crossed-product) | Independence of finite coset summands in the actual group case. |
| support | [C430](Yin_C_A0430_v1.md#decision-reviewed-graded-rank-tests) | Scope of the obstruction to using only graded Betti limits in higher dimension. |

### Decision reviewed-equivariant-tables

| Field | Value |
| --- | --- |
| date | 2026-12-21T16:38 |
| status | proved |
| reason | The equivariant complex gives all adjacent inequalities after cancellation over the division ring. Polynomial orbit growth forces equality of the two dimensions, so every nonzero polynomial has positive limiting rank. The integer test and extension of the remaining twists then apply. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Pure decomposition, positive lower bound, integer rank in at most four variables, domains and fractions for the larger classes. |
| argument | [Argument](#argument) | Compatible actions, tensor powers, finite resolutions, equivariant linear complexes and facet tests, truncation, rank and iteration. |
| dependency | [ES09](../audits/literature/ES09/Yin_U001.md#es09-u001) | Equivariant bundle and linear resolution with the stated cohomology in any finite window, Theorems 6.2 and 6.4 and Propositions 6.8 and 6.9. |
| dependency | [C426](Yin_C_A0426_v1.md#decision-reviewed-twisted-polynomials) | Compactness of weighted lists, absolute sum estimate in dimensions through four, fraction comparison, finite image starting block and scalar tensor substitution. |
| dependency | [C1102](Yin_C_A1102_v1.md#decision-reviewed-alternating-chains) | Extension of unitary twists for the group division closure. |
| dependency | [C393](Yin_C_A0393_v1.md#decision-reviewed-permutation-products) | Domain for the finite action crossed product. |
| dependency | [LL18](../audits/literature/LL18/Yin_U001.md#normal-crossed-product) | Independence of finite coset summands in the actual group case. |
| support | [C430](Yin_C_A0430_v1.md#decision-reviewed-graded-rank-tests) | Scope of the obstruction to using only graded Betti limits in higher dimension. |
| review | [R1071](../audits/reviews/Yin_R_A1071_v1.md#finding) | All four assertions, including the bundle and resolution inputs and the scope of the misprint in the proof of ES09 Theorem 6.2. |
