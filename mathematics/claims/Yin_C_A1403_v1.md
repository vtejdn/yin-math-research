---
author: Yin
---
# A dimension bound for the denominator of the regular trace

A group with bounded torsion acting uniformly properly on a bounded-valence hyperbolic graph has a common denominator for all its complex group-ring ranks.
The bound below depends only on the orders of its finite subgroups and the dimension of a model for proper actions.
For the trace on the image of assembly the same bound works for general countable discrete groups.
It contains an extra factorial contribution at small primes.

I developed this argument for Yin on 23 December 2026 UTC for [A0005](../tasks/Yin_T_A0005_v1.md#contract).
It continues the comparison of central twists in [S48](../strategies/Yin_S_A0048.md#route) and the [low-dimensional calculation](Yin_C_A1173_v1.md#statement).
The two-primary calculation uses the [topological period-index theorem](../audits/literature/AW21/readme.md#yin).

## Statement

Let \(G\) be countable discrete, let \(n\ge0\), put \(m=\lfloor n/2\rfloor\) and for \(d\ge1\) set
\[
           D(d,m)=d^{m+1}\prod_{p\mid d}p^{v_p(m!)}.               \tag{1}
\]
The product is over prime divisors and \(v_p\) denotes the exponent of \(p\).
Use the complex indices \(B_X=\tau\mu_X\) and \(I_X\) of [C1171](Yin_C_A1171_v1.md#statement).
These use respectively the regular trace on the reduced index and the trivial representation on the maximal index.
Matrix traces are summed.

1. Let \(X\) be a proper \(G\)-CW complex of dimension at most \(n\) with finitely many cell orbits and all isotropy orders dividing \(d\).
   The rational equivariant bundle ring has a unique idempotent \(e_X\) restricting on each orbit of stabilizer \(F\) to the regular representation divided by \(|F|\).
   Its multiple \(D(d,m)e_X\) belongs to the image of the integral bundle ring.
   For \(x\in K_0^G(X)\),
   \[
        B_X(x)=I_X(e_X\cap x)\ \in\ D(d,m)^{-1}\mathbb Z.           \tag{2}
   \]
   Consequently (1) clears the traces of the assembly image if \(G\) has an \(n\)-dimensional model for proper actions and \(d=\ell(G)\) is finite.
   Here \(\ell(G)\) is the least common multiple of the finite subgroup orders.
   Surjectivity in degree zero gives the same conclusion for \(K_0(C_r^*G)\).

2. Suppose \(G\) acts freely on the vertices of a nonempty connected bounded-valence hyperbolic graph \(V\).
   This is the graph description of \(\mathcal P_0\) used in [C1162](Yin_C_A1162_v1.md#statement).
   Then \(d=\ell(G)\) is finite and such a finite-dimensional model always exists.
   For any such dimension bound \(n\), (1) clears all ordinary ranks of matrices over \(\mathbb CG\).
   In fact it clears ranks for arbitrary families of rows with finitely many columns and a common positive exponent of exponential square summability in the orbit length as in C1162 (1).
   In particular the least common denominator for finite support exists, is a multiple of \(d\) and divides \(D(d,m)\).

This gives the upper bound \(d^2\) in dimensions two and three and \(d^3\gcd(2,d)\) in dimensions four and five.
The question for finite supports is whether \(d\) alone suffices.

## Argument

### Extending the idempotent

Use complex equivariant vector bundles throughout.
Write \(X^i\) for the \(i\)-skeleton, \(K\) for \(K_G^0\) and \(K_{\mathbb Q}\) for its rationalization.
We use [Lück and Oliver, Theorem 3.2, Lemma 3.4 and Theorem 3.12](../audits/literature/LO01/readme.md#yin).
Thus we have multiplicative cohomology on finite proper pairs and on a cell orbit we have the theory of its disk for the stabilizer \(F\).
In particular the relative groups of a skeleton over the previous one are direct sums of \(R(F)\) in the parity of the cells and zero in the other parity, with \(R(F)\) the complex representation ring.

The ideal of classes vanishing on the previous skeleton has square zero at each positive step.
Indeed these classes come from the relative group, and multiplication on the relative group is computed on the disks by excision.
Any class vanishing on the previous skeleton restricts to zero on every such disk by evaluation at a boundary point.
In particular the kernel of restriction to the vertices is nilpotent, by iterating the square-zero property.
These facts hold over \(\mathbb Q\) too.

For each stabilizer \(F\) let \(e_F\) have character the indicator of the identity.
These rational idempotents agree under restriction and conjugation.
Start with them at the vertices.
Across an even skeleton extension is automatic by exactness.
Across an odd skeleton the obstruction is computed on the attaching spheres by the boundary map.
On each such sphere the pulled-back idempotent is constant with value \(e_F\).
For a zero-sphere this follows at both endpoints.
For a positive-dimensional sphere the reduced ideal has square zero and idempotents agreeing modulo a nilpotent ideal in a commutative ring are equal.
Here the fiber values on the lower skeleton follow inductively by restricting to disks and then to their boundaries.
Thus the obstruction vanishes.
Any lift \(z\) can be replaced by \(3z^2-2z^3\), an idempotent since \((z^2-z)^2=0\).
Uniqueness follows from nilpotence, proving existence and uniqueness on \(X\).
The same reasoning applies to any family of rational idempotents with the same compatibility.
In particular the classes are natural under equivariant maps when the families agree by restriction.

### Controlling the even steps

Work at one prime \(p\) at a time, calling a rational class integral at \(p\) if it comes from \(K\otimes\mathbb Z_{(p)}\).
An integral multiple of a rational class means a multiple in the image, so torsion in \(K\) causes no choice of splitting.
Suppose \(L e_{X^{i-1}}\) is integral at \(p\).
Choose a representative over \(\mathbb Z_{(p)}\).
It extends across the next skeleton because the only possible obstruction lies in a sum of localized representation rings and is zero rationally.
At an odd step the extension already represents \(L e_{X^i}\) rationally.
At an even step \(i=2j>0\) the error lies in the rational image of the relative group.

Use the natural Adams operation \(\psi^k\) for a positive integer \(k\), defined on bundles by the Newton polynomial in exterior powers.
It is an additive and multiplicative operation, as the identities for sums and tensor products hold in the unitary representation rings by evaluating characters on diagonal elements and then pass to associated bundles.
This also gives the formula \(\chi(g)\mapsto\chi(g^k)\) at a finite stabilizer.
On the relative group at this even step the action is
\[
                           k^j\psi_F^k                             \tag{3}
\]
on the summand of a cell with stabilizer \(F\).
Indeed the operation on the kernel of restriction from the double along the previous skeleton to one copy defines it on relative classes, compatibly with the map to absolute classes.
Pullback along the doubled characteristic disks computes the excision isomorphism.
On the resulting spheres one has the representation factor times the external Bott power.
On \(S^2\), the class \(1-H\) for the Hopf line has square zero, so \(1-H^k=k(1-H)\).
External products give the factor \(k^j\), also on the smash product sphere since its reduced group injects into the group of the product by the split suspension decomposition.

If \(k\equiv1\bmod d\), then \(\psi^k\) fixes \(e_X\) by uniqueness and is the identity on the coefficient rings.
Thus applying \(k^j-\psi^k\) to a lift gives an integral representative at \(p\) of
\[
                         (k^j-1)L e_{X^{2j}}.
\]
At the vertices we can start with \(L=d\).
If \(p\nmid d\) take \(k\) also divisible by \(p\).
If \(p\mid d\) and either \(p\) is odd or \(4\mid d\), take \(k=1+d\).
Then \(v_p(k^j-1)=v_p(d)+v_p(j)\).
Indeed raising \(1+a\) to an exponent prime to \(p\) leaves the valuation of its difference from one unchanged and raising to \(p\) adds one, by the binomial theorem in this range.
Summing the costs gives (1) at these primes.

### Separating the involutions

It remains to consider \(d=2b\) for \(b\) odd, at the prime two.
Choose \(k\) even and congruent to \(1\bmod b\).
Let \(h=\psi^k e_X\).
Its character is the indicator of elements of order dividing two and \(\psi^k h=h\), since \(k^2\equiv k\bmod d\).
It is integral at two on every orbit.
Indeed its coefficient at an irreducible character is the sum of character values at the identity and the involutions divided by the group order.
Each involution gives an integer congruent to the degree modulo two.
For an even-order stabilizer there are an odd number of involutions by inversion pairing and only one factor of two in the order.

Across a positive even step the operator
\[
                         (\psi^k)^2-k^j\psi^k
\]
kills the error in a lift of \(h\) by (3), since \((\psi_F^k)^2=\psi_F^k\).
Its value on \(h\) is \((1-k^j)h\) with odd factor.
The same lifting argument thus gives integrality at two on all of \(X\).

Let \(\sigma_F\) be the sign of the permutation representation formed from \(d/|F|\) copies of the regular \(F\)-set.
These characters agree on restriction, and have value \(-1\) at every involution.
We will construct a rational class \(S\) restricting to \(\sigma_F\) on each orbit and satisfying
\[
                       S^2=1,\qquad
                  2^{m+v_2(m!)} S\ \text{integral}.                \tag{4}
\]
Any two such square roots with these fibers agree.
Their sum is a unit since it is a unit modulo the nilpotent kernel of restriction to vertices, with inverse there given by half the common class.
Now \(h(1+S)/2\) is an idempotent with exactly the characters of \(e_X\).
This gives the required exponent \(1+m+v_2(m!)\) at two.
Integrality at all primes suffices since a nonzero element of the quotient by the integral image stays nonzero at some prime.

### The sign bundle

It suffices to construct (4) on a finite proper ordered simplicial \(G\)-complex \(Z\) of dimension at most \(n\) receiving an equivariant map from \(X\).
Take the join of countably many copies of the union of \(G/F\) over finite subgroups of order dividing \(d\), ordered by copy.
Map the vertices equivariantly to vertices and extend across each representative disk by coning its boundary to a vertex in a fresh copy fixed by its stabilizer.
The image is contained in a subcomplex \(Z\) with finitely many simplex orbits, with dimension increasing by at most one at each step.
Order is preserved and no two vertices of a simplex are in one orbit.
The quotient \(Q=Z/G\) has ordered simplices, allowing distinct simplices with the same vertices.

Cover \(Q\) by the open stars of its vertices.
An intersection splits into open stars of the simplices on the indicated vertices, each contractible by contraction towards its barycenter.
Over the inverse image of a vertex star take the equivariant real line induced from the sign of a representative vertex stabilizer.
On each component of the intersection of two stars choose an equivariant isometric identification upstairs.
Indeed on a chosen lift of the edge star the two signs agree on the edge stabilizer, and translation then defines the identification on the entire inverse image of that component.
Take inverse identifications in reverse order.
On triangles the defects are signs and on tetrahedra they satisfy the cocycle identity, giving a two-cocycle \(c\) on the ordered simplices with coefficients in \(\mathbb Z/2\).
This represents the Čech obstruction to gluing those lines.
The star description identifies simplicial and Čech cocycles here, with a value for each component of a multiple intersection.

We give a finite universal complex for this particular calculation.
Take the ordered face system with \(q\)-simplices the two-cocycles on the standard \(q\)-simplex with coefficients in \(\mathbb Z/2\) and face maps restriction.
Realize by gluing faces only and let \(B\) denote its \((2m+2)\)-skeleton.
It is a finite CW complex and the universal two-cocycle \(u\) reads a triangle's label.
Restriction of \(c\) to each simplex defines a map \(Q\to B^{2m+1}\) pulling \(u\) back to \(c\).
We use the usual comparison of cellular and Čech cohomology on finite polyhedra, natural also for the face maps here.
One can subdivide twice to get simplicial complexes, since after the first subdivision each individual simplex has distinct vertices indexed by strictly increasing dimensions.

The full realization is rationally acyclic.
In its augmented rational chain complex send each simplex to the average of all extensions with a new first vertex.
There is one vertex to use on the augmentation generator.
For a cocycle on an old simplex, the possible values on triangles involving the new vertex form a nonempty affine space over the one-cocycles of the old simplex.
Indeed the coboundary of the edge assignment has to be the old cocycle, which is exact on a simplex.
One-cocycles are differences of vertex values, so restriction to any nonempty face is onto on these spaces of choices and has constant fiber size.
Consequently every face other than the first has the same average as extending the corresponding old face.
The alternating boundary gives a contraction.
It follows that \(B^{2m+1}\) has zero rational cohomology in positive even degrees.
By the [ordinary rational Chern character](../audits/literature/LO01b/readme.md#yin), a bundle on this skeleton has rational class its rank.

Use \(u\) on \(B\), taking signs in the circle and then the exponential sequence, to obtain a two-torsion Brauer class.
[Antieau and Williams, Theorem A and §2](../audits/literature/AW21/readme.md#yin) show that the greatest common divisor of degrees \(a\) representing this class divides \(2^{m+v_2(m!)}\).
For a zero class one can take degree one.
For any representative of degree \(a\) choose local unitary lifts of its projective transition matrices.
Here a matrix algebra bundle has structure group reducible to \(PU(a)\), since \(PGL_a(\mathbb C)/PU(a)\) is contractible by polar decomposition.
The products of the lifts around triples give its circle obstruction.
After refinement these products can be made the signs of a fixed Čech representative of \(u\), since equality in the circle sheaf cohomology allows multiplication of the lifts by a scalar one-cochain.
Thus their tensor squares define an ordinary bundle already on \(B\).

Pull the matrices back to \(Q\).
After a common refinement we may change them by signs to realize exactly the defects of the local lines above, by equality of the two sign classes in Čech cohomology.
This leaves the tensor squares unchanged.
Tensor with the complexified local lines upstairs to obtain an honest equivariant bundle \(E_a\) on \(Z\).
Its fibers have character \(a\sigma_F\) and its tensor square is pulled back from the ordinary tensor-square bundle on \(B^{2m+1}\), since the squares of the local line identifications are canonical.
Hence \([E_a]^2=a^2\) rationally.
By uniqueness the classes \([E_a]/a\) agree for all representatives.
Bézout's identity for the degrees proves (4) on \(Z\), and pullback proves it on \(X\).

### Identifying the trace

We verify (2), since a statement about rational fibers alone would leave open a contribution from higher cells.
Write \(A_W=C_0(W)\rtimes_{\max}G\) for any of the invariant spaces in the skeletal filtration.
On \(K_{0,\mathbb R}(A_W)=KK_{\mathbb R}(\mathbb C,A_W)\), consider the actions by right product with the following two classes.
Use [Antonini, Azzali and Skandalis, §§2–3](../audits/literature/AAS20/readme.md#yin) for the real coefficients and full descent \(J\).
The actions are
\[
           U_W=J(1_{C_0(W)}\otimes[\tau]),\qquad
           E_W=J([e_X|_W]).
\]
In the second formula one uses the bundle correspondence of [C1171](Yin_C_A1171_v1.md#index-and-bundle-conventions), extended rationally.
Both operations are idempotent and commute, by centrality of the trace class and compatibility of descent with products.
They intertwine both restriction to closed skeleta and inclusion of the open cell ideals.
For bundles these identities follow by tensoring the module of sections with the restriction homomorphism, or restricting multiplication on the left to the open ideal, respectively.
In the latter case the essential module is the sections vanishing off the open set, giving the class extended by the ideal inclusion.
For \(U_W\) the identities follow by naturality of the coaction.

The groups here are exact at the middle term for a skeletal ideal and quotient.
Indeed full crossed products preserve the extension and the algebras are nuclear, by induction using the cell ideals, which are sums of suspensions of compact matrices over finite group algebras.
Thus the sequence stays exact on tensoring with a tracial factor, and ordinary K-theory exactness passes to the real coefficient limit.
Equivalently the quotient is nuclear and the extension completely positively split.

On a cell orbit both operators act on the orbit factor with Bott suspension on the Euclidean coordinate.
For \(G/F\) take the corner at \(F\), namely \(C^*F\), as in [C1171](Yin_C_A1171_v1.md#orbits-and-free-actions).
The real coefficient group has the minimal projections of its simple blocks as real basis, by the dimension trace of the factor.
For \(U_W\), use the coaction followed on the extra factor by a trace-preserving map of the reduced group algebra to a finite factor, as in [AAS20, Proposition 3.3](../literature/pdf/AAS20.pdf#page=9).
For a minimal projection in the \(\rho\)-block its value in the \(\pi\)-block has trace
\[
                         \frac{\dim\pi\,\dim\rho}{|F|}.
\]
Indeed only the identity coefficient survives in the second factor.
For \(E_W\), descent of a representation \(V\) in this corner gives the module \(V\otimes C^*F\) with left action \(g\mapsto V(g)\otimes g\) for \(g\in F\), directly from the crossed module of sections.
At the \(\pi\)-block we thus count the multiplicity of \(\rho\) in \(V\otimes\pi\).
Taking the regular representation divided by \(|F|\) gives the same answer.

Consequently the difference of the operations is nilpotent on \(K_{0,\mathbb R}(A_X)\).
Indeed a power killing the previous skeleton maps into the image of the open cell ideal by exactness, where one more application kills it.
Commuting idempotents with nilpotent difference are equal, since the cube of their difference is that difference.

Apply the equality to the cutoff projection \(P_1\) of [C1171, (5)](Yin_C_A1171_v1.md#index-and-bundle-conventions) and pair with the dual Green–Julg class \(\widehat x\).
The coaction sends \(P_1\) to \(P_\lambda\) after passage in the extra variable to the reduced group algebra.
Taking the factor trace gives \(B_X(x)\) by that formula.
On the other side \(J([e_X])\otimes_{A_X}\widehat x\) corresponds to \(e_X\cap x\).
Indeed the dual Green–Julg map is full descent followed by the trivial representation on the right, as in [C1173, (6)](Yin_C_A1173_v1.md#test-classes-on-the-fixed-sets), so this is associativity of the product.
The pairing is \(I_X(e_X\cap x)\), proving (2).
Passing to the colimit over finite subcomplexes gives the assertion about assembly.

### A finite-dimensional model and the rank bound

Choose an integer hyperbolicity constant \(\delta\ge0\) with four-point error \(2\delta\).
Let \(R=8\delta+10\).
The Rips complex with simplices the finite subsets of \(V\) of diameter at most \(R\) has finite dimension by bounded valence.
Its barycentric subdivision is a proper \(G\)-CW complex since vertex stabilizers in \(V\) are trivial and setwise simplex stabilizers act by permutations.

For any finite subgroup \(F\), take a minimizer of the radius of a finite \(F\)-orbit as in [C1165](Yin_C_A1165_v1.md#assembly-and-ranks).
The orbit \(O\) of this minimizer has diameter at most \(4\delta+2\), which also proves a uniform order bound and hence finiteness of \(d\).
The fixed point space of the Rips complex is the complex whose vertices are \(F\)-orbits of diameter at most \(R\), with simplices when the union has diameter at most \(R\).
This follows from barycentric coordinates constant on each orbit.

Use the invariant integer height \(r(x)=\max_{w\in O}d_V(x,w)\).
Start with any finite collection of these orbit vertices and the full subcomplex on them.
If the maximal height \(r\) exceeds \(R\), choose an orbit of that height.
For a point \(x\) of the orbit choose \(w\in O\) at distance \(r\) and a point \(y\) on a geodesic from \(x\) to \(w\) at distance \(a=2\delta+1\) from \(x\).
Transport this choice by \(F\).
Whenever \(r(z)\le r\) and \(d_V(x,z)\le R\), the four-point inequality gives
\[
      d_V(y,z)\le\max\{d_V(z,w)-(r-a),\, d_V(x,z)-a\}+2\delta\le R.
\]
Using \(z\in O\) in the first inequality, with \(d_V(x,z)\le r\), gives
\(r(y)\le\max\{4\delta+2-r+a,r-a\}+2\delta<r\).
Each replacement is within \(R\) of all points of the old orbit, so applying the same estimate with a replacement as \(z\) gives mutual distances at most \(R\).
Thus the orbit replacement defines a simplicial map contiguous to the inclusion.
Iterate, decreasing the number of orbits of maximum height until the maximum falls.
At heights at most \(R\) one may cone to \(O\).
It follows that each finite subcomplex contracts in the fixed set, which is therefore contractible by the CW criterion.
This proves the model assertion including the case of the trivial subgroup.

Now [C1165](Yin_C_A1165_v1.md#assembly-and-ranks) gives ordinary assembly surjectivity, and [C1162, (2)](Yin_C_A1162_v1.md#statement) realizes each of the indicated ranks as the trace of a reduced projection.
The bound follows from (2).
Conversely an average over a finite subgroup \(F\) has rank \(1/|F|\), proving the divisibility from below.

## Current assessment

[Selected decision](#decision-reviewed-assembly-bound)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T11:47 |
| status | open |
| reason | The integral lift, real coefficient calculation and rank consequences await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Universal denominator in every dimension for the bundle idempotent and assembly traces, and a common rank denominator on hyperbolic graphs. |
| argument | [Argument](#argument) | Adams operations, gluing over the universal sign cocycle, identification with the trace by full descent and contraction of fixed sets. |
| dependency | [LO01](../audits/literature/LO01/readme.md#yin) | Theorem 3.2, Lemma 3.4 and Theorem 3.12 for the bundle ring on finite proper pairs. |
| dependency | [LO01b](../audits/literature/LO01b/readme.md#yin) | Ordinary rational Chern character on the odd skeleton. |
| dependency | [AW21](../audits/literature/AW21/readme.md#yin) | Theorem A and §2 for the greatest common divisor of degrees on the even skeleton. |
| dependency | [AAS20](../audits/literature/AAS20/readme.md#yin) | Real coefficient descent, central trace idempotent and maximal coaction formula. |
| dependency | [C1171](Yin_C_A1171_v1.md#decision-reviewed-character-test) | Bundle correspondences, orbit corners, the two cutoff pairings and (5). |
| dependency | [C1173](Yin_C_A1173_v1.md#decision-reviewed-cyclic-tests) | Compatibility of full descent with the dual Green–Julg description in (6). |
| dependency | [C1165](Yin_C_A1165_v1.md#decision-reviewed-graph-ranks) | The small orbit of a finite subgroup and surjectivity of ordinary assembly. |
| dependency | [C1162](Yin_C_A1162_v1.md#decision-reviewed-projection-tests) | Projection representatives of ranks with a common exponential moment. |

### Decision reviewed-assembly-bound

| Field | Value |
| --- | --- |
| date | 2026-12-23T11:52 |
| status | proved |
| reason | I accept the proof and R1360. The sign cocycle calculation uses the even skeleton to control degrees and the odd skeleton to trivialize the tensor square rationally. The commuting idempotents identify the entire trace and the graph model gives a single denominator for all sizes. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Universal denominator in every dimension for the bundle idempotent and assembly traces, and a common rank denominator on hyperbolic graphs. |
| argument | [Argument](#argument) | Adams operations, gluing over the universal sign cocycle, identification with the trace by full descent and contraction of fixed sets. |
| dependency | [LO01](../audits/literature/LO01/readme.md#yin) | Theorem 3.2, Lemma 3.4 and Theorem 3.12 for the bundle ring on finite proper pairs. |
| dependency | [LO01b](../audits/literature/LO01b/readme.md#yin) | Ordinary rational Chern character on the odd skeleton. |
| dependency | [AW21](../audits/literature/AW21/readme.md#yin) | Theorem A and §2 for the greatest common divisor of degrees on the even skeleton. |
| dependency | [AAS20](../audits/literature/AAS20/readme.md#yin) | Real coefficient descent, central trace idempotent and maximal coaction formula. |
| dependency | [C1171](Yin_C_A1171_v1.md#decision-reviewed-character-test) | Bundle correspondences, orbit corners, the two cutoff pairings and (5). |
| dependency | [C1173](Yin_C_A1173_v1.md#decision-reviewed-cyclic-tests) | Compatibility of full descent with the dual Green–Julg description in (6). |
| dependency | [C1165](Yin_C_A1165_v1.md#decision-reviewed-graph-ranks) | The small orbit of a finite subgroup and surjectivity of ordinary assembly. |
| dependency | [C1162](Yin_C_A1162_v1.md#decision-reviewed-projection-tests) | Projection representatives of ranks with a common exponential moment. |
| review | [R1360](../audits/reviews/Yin_R_A1360_v1.md#finding) | Independent review of both assertions, the sign construction, descent, the graph model and the external statements at their points of use. |
