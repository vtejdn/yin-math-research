---
author: Yin
---

# Two simultaneous translations recognize every unital ring

I obtained this criterion on 29 December 2026 UTC along [S116](../strategies/Yin_S_A0116.md#route) for the [base part of A0009 v6](../tasks/Yin_T_A0009_v6.md#completion-criteria).
The loss of information in [L166](../ledger/Yin_L_A0166_v1.md) suggests asking what remains of right multiplication if we observe only two of its outputs at a time and forget which multiplier produced them.
The crucial test is the graph of a **left** translation.

## Statement

### Spaces, sections and arrows

Write \(\mathbb T=\mathbb R/\mathbb Z\) additively.
Here a character is a continuous homomorphism to \(\mathbb T\).
Take a compact Hausdorff abelian group \(X\), a character \(\epsilon\) and a preorder on \(X^2\).
Require each principal lower set
\[
 P(x,y)=\{(u,v)\mid (u,v)\preceq(x,y)\}
\]
to be a closed subgroup of \(X^2\).
We require no joint closedness in the four variables.

In the ring of continuous group endomorphisms of \(X\), form
\[
 \mathscr T=\{T\mid (Tx,Ty)\in P(x,y)\text{ for all }x,y\},
 \qquad
 \mathscr L=\{L\mid LT=TL\text{ for every }T\in\mathscr T\}.
\]
Impose three conditions.

1. The characters \(\epsilon T\) with \(T\in\mathscr T\) separate points.
2. The characters \(\epsilon L\) with \(L\in\mathscr L\) separate points.
3. For \(L,M\in\mathscr L\), if \(Lx+My=0\), then \(Lu+Mv=0\) for every \((u,v)\in P(x,y)\).

The points of the spectrum are \(X_\bullet=\{x\mid\epsilon(x)\ne0\}\) with their subspace topology.
The group, unit test and comparison of pairs give the structure on them.
The group is their additive envelope in the precise sense explained below.
Admissible sections are restrictions of characters of \(X\) to \(X_\bullet\).
Use the same letters for sections and their extensions.
Their addition is pointwise and their unit is \(\epsilon\).
The product is
\[
                 \alpha\beta=\alpha T_\beta=\beta L_\alpha ,
 \qquad
          \epsilon T_\beta=\beta,\quad \epsilon L_\alpha=\alpha,
 \qquad T_\beta\in\mathscr T,\quad L_\alpha\in\mathscr L .
\]
An arrow from \(Y_\bullet\) to \(X_\bullet\) extends to a continuous group homomorphism \(f:Y\to X\) satisfying
\[
 \epsilon_X f=\epsilon_Y,\qquad
 P_X(fx,fy)\ \subseteq\ (f\times f)P_Y(x,y)\quad(x,y\in Y).
 \tag{1}
\]
In particular arrows are single-valued and defined everywhere on the point set.

### Recognition theorem

For a unital associative ring \(\mathcal R\), discrete as an additive group, set
\[
 \begin{split}
 X&=\widehat{\mathcal R_{\rm add}}
        =\operatorname{Hom}_{\mathbb Z}(\mathcal R,\mathbb T),
       &\epsilon(x)&=x(1),\\
 (T_a x)(b)&=x(ba), &(L_a x)(b)&=x(ab),\\
 P(x,y)&=\overline{\{(T_ax,T_ay)\mid a\in\mathcal R\}} .
 \end{split}
 \tag{2}
\]
Here and for other discrete duals the topology is pointwise convergence.
Only \(X,\epsilon,\preceq\) pass to the spectrum \(\operatorname{Spec}_{\rm uni}(\mathcal R)\).

These formulas define mutually inverse contravariant equivalences up to natural isomorphism between **all** such rings with unital homomorphisms and exactly the spaces above with (1).
In particular both extensions from points and both translation choices in the definitions are unique.
Evaluation gives isomorphisms
\[
 \mathcal R\xrightarrow{\ \sim\ }
 \Gamma_{\rm adm}(\operatorname{Spec}_{\rm uni}(\mathcal R)),
 \qquad
 X\xrightarrow{\ \sim\ }\widehat{\Gamma_{\rm adm}(X_\bullet)_{\rm add}} .
\]
The second isomorphism preserves all the structure.
The zero ring corresponds precisely to the empty spectrum.
Equality of the pair subgroups in (1) for every pair singles out the surjective ring maps among the homomorphisms.
Interchanging \(\mathscr T,\mathscr L\) in the orbit formula gives the opposite ring, so the two orientations are distinguishable exactly in the absence of an anti-isomorphism to oneself.

The three conditions are independent even on finite groups.
Single-character orbits can fail even on fields.
The boundary tests below include the commutative affine scheme, the Jacobson radical, matrix inversion, failure of direct finiteness and the passage from a Weyl algebra to a division ring.

## Argument

### Character separation used in both directions

The compact and discrete duality facts here are classical.
Compare Morris [Mor77](../audits/literature/Mor77/readme.md), Chapter 5, Theorem 15, its first corollary and Theorem 16.
We give details for the precise forms needed.

Characters of discrete abelian groups separate points and extend from subgroups.
Indeed a nonzero cyclic generator admits a nonzero value of the appropriate order.
For extension, adjoining one element requires at most solving \(nt=s\) in \(\mathbb T\) for the least positive relation modulo the subgroup.
This is possible by divisibility, and a maximal extension by Zorn's lemma has full domain.

A closed subgroup \(H\) of a finite torus and any \(z\notin H\) are separated by an integer frequency trivial on \(H\).
To see this, take a continuous function equal to zero on \(H\) and one on \(z+H\), using distances to these disjoint compact sets.
Approximate it uniformly within \(1/4\) by a trigonometric polynomial.
For instance convolve with products of the normalized one-dimensional kernels \((1+\cos(2\pi t))^n\).
Their mass outside any fixed arc about zero tends to zero by comparison with the integral on a smaller arc, and uniform continuity gives the approximation.
For each frequency in the polynomial nontrivial on \(H\), choose \(h\in H\) on which it is nontrivial and average the translates by \(kh\) for \(0\le k<N\).
The uniform limit as \(N\to\infty\) deletes that frequency by a geometric sum, introduces none and preserves both error bounds.
The surviving polynomial still distinguishes the cosets, proving the assertion.

If a subgroup \(D\) of characters separates points of a compact Hausdorff abelian group \(X\), evaluation identifies \(X\) homeomorphically with the dual of the discrete group \(D\).
Indeed the image is compact, and a missing homomorphism would already be missed on finitely many coordinates.
Separation on that finite torus would give an integer relation between those characters violated by the homomorphism.
Moreover \(D\) consists of **all** characters.
Otherwise a nonzero homomorphism on the quotient of the full character group by \(D\) would lift to a homomorphism given by evaluation, by the same reasoning for the full group.
Its evaluation point would be zero since \(D\) separates, a contradiction.
Also, a closed subgroup of \(X^m\) is the common zero set of the characters vanishing on it, by the same finite-coordinate argument applied to a point outside the subgroup.
The characters of a finite product are sums of characters on its factors.
In particular evaluation by the elements of any discrete abelian group gives the entire character group of its compact dual, since those evaluations already separate points.
The compactness here follows by closedness in a product of circles.

### The point set and its envelope

If \(X_\bullet\) is empty then the first separation condition forces \(X=0\).
Otherwise fix \(w\in X_\bullet\).
Every invisible \(z\) has the expression \((w+z)-w\) with both terms visible.
Consequently restrictions determine characters and arrows uniquely.
Even the topology of \(X\) is the quotient topology from
\(X_\bullet\sqcup X_\bullet^2\) by evaluation as a point or a difference.
This map is an open surjection since \(X_\bullet\) is open and group subtraction is open.
Thus one can equally specify equality, addition and pair comparison on these formal expressions by pulling the relations back from the envelope, with the quotient required to satisfy the stated axioms.
The empty case uses just the zero group.
There are no coordinates in the recognition conditions indexed by elements of a ring, and the only fixed target for the characters is the same circle in every characteristic.

### From a ring to a space

The orbit in (2) is a subgroup because translation depends additively on \(a\).
It contains the starting pair and its closure is invariant under every simultaneous translation, by continuity and \(T_aT_b=T_{ab}\).
This gives a preorder with the required principal lower sets.

Every \(T\in\mathscr T\) commutes with every \(L_b\).
Indeed \(P(x,L_bx)\) is contained in the closed graph of \(L_b\), since the two original actions commute.
It follows that \(\epsilon T\), which is evaluation at a unique \(a\in\mathcal R\) by character separation, determines \(T\) by the identity
\[
                 (Tx)(b)=\epsilon L_bTx
                       =\epsilon TL_bx=x(ba).
\]
Thus \(\mathscr T=\{T_a\}\).
Similarly \(\mathscr L=\{L_b\}\), by evaluating \(\epsilon L\) for \(L\in\mathscr L\) and commuting \(L\) past \(T_a\).
Both families read every coordinate at the unit.
Every relation \(Lx+My=0\) with \(L,M\in\mathscr L\) holds throughout the orbit, hence throughout its closure.
The product of evaluations at \(a,b\) is evaluation at \(ab\).
All three conditions and the first reconstruction follow, including for the zero ring.
For a nonzero ring some character is nonzero at \(1\), by discrete separation.

### From a space to its sections

The subgroup and preorder conditions make \(\mathscr T\) a unital subring under composition.
Additivity and negation use the subgroups, and composition uses transitivity.
The same subring conclusion holds for its commutant.
The two separating additive families \(\epsilon\mathscr T,\epsilon\mathscr L\) therefore both exhaust the continuous character group.
If \(\epsilon T=0\) then \(\epsilon LT=\epsilon TL=0\) for all \(L\in\mathscr L\), so \(T=0\) by the second separation.
Similarly \(\epsilon L=0\) forces \(L=0\).

For sections \(\alpha,\beta\), commutation gives
\[
        \alpha T_\beta=\epsilon L_\alpha T_\beta
                       =\epsilon T_\beta L_\alpha=\beta L_\alpha .
\]
Consequently \(T_{\alpha\beta}=T_\alpha T_\beta\) and \(L_{\alpha\beta}=L_\beta L_\alpha\).
This identifies the sections additively and multiplicatively with \(\mathscr T\), proving all ring laws, and identifies the opposite ring with \(\mathscr L\).
Character separation already gives the second evaluation homeomorphism, carrying the unit test and actions to (2).

For the entire comparison the definition of \(\mathscr T\) gives
\[
           \overline{\{(Tx,Ty)\mid T\in\mathscr T\}}
                         \subseteq P(x,y).
\]
Any character of the product is of the form
\((u,v)\mapsto\epsilon(Lu+Mv)\) with \(L,M\in\mathscr L\).
It vanishes on the left exactly when \(\epsilon T(Lx+My)=0\) for every \(T\), equivalently when \(Lx+My=0\).
The third condition makes it vanish on the right as well.
Closed subgroup separation proves equality.
In particular the density needed to reconstruct the comparison follows from transfer of ordinary two-variable linear relations.
The opposite space keeps \(X,\epsilon\) and uses the joint orbits under \(\mathscr L\), as follows directly by applying (2) to the opposite multiplication.

### Why arrows use an inclusion

Use the evaluation identifications and write \(Y\) for the compact dual of \(\mathcal S\).
An additive unital \(h:\mathcal R\to\mathcal S\) corresponds bijectively to a continuous group homomorphism \(f:Y\to X\) preserving the unit test, by \(fx=x\circ h\).
If \(h\) is multiplicative then \(T_a f=fT_{h(a)}\).
The right side of the inclusion in (1) is compact, so it contains the left side.

Conversely, fix \(u,a\in\mathcal R\), \(x\in Y\) and put \(y=L_{h(u)}x\).
All pairs \((v,w)\) on the right of (1) satisfy \(v(u)=w(1)\), by the graph test and unitality.
In particular this holds on \((T_a fx,T_a fy)\) by (1).
It says
\[
                     x(h(ua))=x(h(u)h(a)).
\]
Discrete separation proves multiplicativity.
Composition is ordinary composition of pullbacks and the evaluation identifications are natural by evaluation of a composite.
This proves the asserted duality, including the unique arrow from the empty spectrum to each spectrum.

If \(h\) is surjective, the image of the orbit already gives the target orbit and equality follows by compactness.
If the additive image is proper, take \(x\) annihilating it but with \(x(b)\ne0\) for some \(b\in\mathcal S\).
Then \(fx=0\) yet \(\epsilon_X f T_bx=x(b)\ne0\).
Use \((x,0)\) to disprove the reverse inclusion.
In particular the equality condition would exclude proper field inclusions.
Dropping the inclusion altogether admits transpose on a matrix ring because it is additive and unital, though the matrix units \(E_{12},E_{21}\) show its failure of multiplicativity in size two over a field.

### Independence and information lost by weaker tests

On \(X=\mathbb F_p^2\) take the first coordinate as \(\epsilon\), identifying \(\mathbb F_p\) additively with the subgroup of order \(p\) in \(\mathbb T\).
Take the joint orbits of all scalar endomorphisms as principal lower sets.
The ordered basis forces every admissible transformation to be a scalar.
Thus \(\mathscr L\) is the full endomorphism ring, the first separation fails and the second holds.
Transfer holds since scalars commute with all endomorphisms.
Using instead the joint orbits of all endomorphisms interchanges the outcomes.
Indeed commuting with all matrix units forces a scalar, and scalar relations transfer under every endomorphism.

On \(X=\mathbb F_p\) use the inclusion in \(\mathbb T\) and ordinary scalar orbits, except put \(P(0,y)=X^2\) for \(y\ne0\).
These sets are still subgroups defining a preorder, because no unmodified orbit meets a modified starting pair.
Both families are scalar and both separate.
The equation \(x=0\) fails to transfer.
Thus neither separation nor transfer is redundant.
Even in valid spectra joint closedness would be too strong.
For \(\mathbb Z\) with dual \(\mathbb T\), the subgroup at \((1/n,0)\) contains \((\lfloor n/2\rfloor/n,0)\), whereas \(P(0,0)=0\).

For every division ring the orbit of a single nonzero character is dense.
An element \(a\ne0\) annihilating the orbit would force that character to vanish on \(a\mathcal R=\mathcal R\).
Closed subgroup separation now applies.
For example \(\mathbb Q(t)\) and \(\mathbb Q(\mathrm i)(t)\) admit an additive isomorphism taking one to one, by extending the unit to rational bases of countably infinite dimension.
The dimension assertion follows from countability and independence of the monomials.
Their unit tests and single-character orbit closures therefore agree.
Only the second field contains a square root of \(-1\), as is seen by specializing any proposed rational function in the first at a rational non-pole.
Thus size two is sharp for this orbit construction.

For an orientation test over \(\mathbb F_2\), allow the diagonal and entries \(12,13\) in size three.
The set \(J\) of nilpotents is exactly the off-diagonal subspace and satisfies \(J^2=0\).
The spaces of \(a\) satisfying \(aJ=0\) and \(Ja=0\) have dimensions four and three, since these conditions respectively kill the first diagonal entry and the last two.
An anti-isomorphism would exchange them.
Forgetting which of the two opposite comparisons is marked would identify this algebra with its opposite.

### Ideals, poles and finite tests

These are intrinsic tests on sections and their translations.
A left ideal is an additive subgroup of sections stable under all left products \(\beta\mapsto\beta L_\alpha\).
Similarly right ideals use \(\alpha\mapsto\alpha T_\beta\).
Taking intersections of maximal proper left ideals recovers the Jacobson radical by its defining description, with no bound on its nilpotence required.
Thus this also recognizes semiprimitivity and, by descending chains of ideals on the specified side, the Artinian condition.
For example \(\mathbb F_p[d]/(d^2)\) and \(\mathbb F_p\times\mathbb F_p\) have the same additive group with distinguished unit.
The first has the unique maximal ideal \((d)\) since every element with nonzero constant coefficient is invertible.
The two coordinate kernels of the second already intersect in zero.
Every map of the first to a field kills \(d\), yet a character nonzero on \(d\) distinguishes it from zero on the spectrum by the point extension argument.
Even simple Artinian examples need no field-valued maps out of them.
The matrix units in \(M_n(\mathbb F_p)\) for \(n>1\) generate the whole ring from any nonzero two-sided ideal by isolating one nonzero entry.
Thus a unital map to a field would have to embed a noncommutative ring in a commutative one.

A section \(\alpha\) is invertible exactly when \(T_\alpha\) is a group automorphism with continuous inverse.
An inverse commutes with every \(L\) and hence is a right translation, by the graph and evaluation argument in (2).
More generally a square matrix \((\alpha_{ij})\) is invertible exactly when \((T_{\alpha_{ij}})\) is an automorphism of the finite product of envelopes.
The inverse then commutes with every diagonal copy of \(L\), so each block of the inverse is a right translation.
This detects inversion even at a prescribed arrow.
Requiring any chosen list of matrices to pass this test after pullback of their entries and taking the terminal arrow into the original space realizes universal inversion.
Indeed on rings the universal target is obtained by adjoining formal inverse entries freely and imposing both matrix inverse equations.
These equations give existence and uniqueness of every factorization, even when they force the zero ring.

For a concrete pole, write \(t,D\) for the Weyl generators with \(Dt-tD=1\) over \(\mathbb C\).
Multiplication and differentiation on \(\mathbb C[t]\) give a unital action in which \(t\) is not onto.
Thus \(t\) fails the invertibility test in \(A_1(\mathbb C)\) and passes after any embedding into a division ring, in particular in its division localization \(D_1(\mathbb C)\).
For clarity, the domain, simplicity and Noetherian hypotheses here can also be seen directly.
The ordered monomials \(t^iD^j\) span by the relation and are independent since repeated commutation with \(t\) extracts the top \(D\)-coefficient times a factorial, and a nonzero polynomial acts nontrivially.
Applying this operation and then repeated commutation with \(D\) to a nonzero ideal gives a nonzero constant.
Leading exponents in degree then lexicographic order add under products, proving the domain assertion.
On either side the leading exponents of a nonzero ideal form an upward closed subset of \(\mathbb N^2\) with finitely many minimal elements, since increasing first coordinates in an antichain force strictly decreasing second coordinates.
Representatives of the minimal exponents generate by leading-term cancellation and descent.

For an explicit ambient division ring use formal Laurent series bounded below in \(t\) with coefficients in \(\mathbb C(z)\) on the left and \(t q(z)=q(z-1)t\).
Each coefficient of a product is a finite sum, the shifts compose additively, and removing the leading monomial reduces inversion to a geometric series in strictly positive degrees.
The elements \(t,t^{-1}z\) obey the Weyl relation, giving an embedding by simplicity.
Any two nonzero elements \(a,b\) of the Weyl algebra have a nonzero common right multiple.
Indeed with \(F_n\) the span of ordered monomials of degree at most \(n\), the subspaces \(aF_n,bF_n\) both have dimension \((n+1)(n+2)/2\) and lie in \(F_{n+k}\) with fixed \(k\), so they intersect nontrivially for large \(n\).
The same holds on the left.
Consequently the right fractions \(ab^{-1}\) with nonzero denominator in the ambient division ring form a division subring.
Common right denominators give sums and the equality \(bu=cv\ne0\) rewrites \(b^{-1}c\) as \(uv^{-1}\) in products.
Equality of fractions is tested at a common denominator and therefore is independent of the embedding, which realizes the indicated division localization.
For free associative generators the augmentation sending them to zero likewise detects their failure of invertibility before embedding in a division ring.

Finally take the algebra of all endomorphisms of a vector space with basis indexed by \(\mathbb N\) over any field.
The forward shift \(U\) and backward shift \(V\) killing the initial vector satisfy \(VU=1\), \(UV\ne1\).
Thus the class includes rings failing even direct finiteness.
In fact no normalized additive matrix rank with the product bound and block-diagonal additivity exists here.
Two injections with images on the even and odd basis vectors and their partial inverses give a factorization of \(I_2\) through one column, forcing \(2\le1\).
In contrast the character test still separates every pair of sections.

### Commutative specialization

Commutativity is equivalent to equality of the two transformation families.
Indeed when the families coincide, uniqueness at the unit identifies \(T_\alpha=L_\alpha\) for each section, which makes the product symmetric, and conversely this identity holds for any commutative ring.
Field kernels of pullbacks of sections along arrows from field spectra give exactly the prime ideals.
A proper prime quotient embeds in its fraction field, and a field has no zero divisors.
This operation uses the spectrum as its input and does not identify individual circle characters with prime ideals.

One also obtains the usual affine scheme.
On these prime ideals use the basic opens \(D(a)\) of primes omitting \(a\).
Their rings are given by the preceding universal inversion of \(a\), equivalently the fractions \(\mathcal R[1/a]\), since an inverse commutes with everything commuting with \(a\).
The fraction formula makes restriction to smaller basic opens canonical.
Indeed \(D(b)\subset D(a)\) forces \(a\) to be a unit in \(\mathcal R[1/b]\), since otherwise a maximal ideal there would contradict the inclusion on contraction.
Here a nonzero commutative ring has maximal ideals by Zorn's lemma, and the same argument applies to any proper ideal.

For the sheaf property work after localization on a basic open and denote the resulting ring by \(B\).
Its primes correspond to the primes in that open by extension and contraction, since a fraction belongs to the extended prime exactly when its numerator does.
In any cover by basic opens \(D(b_i)\), the elements \(b_i\) generate the unit ideal, hence a finite subfamily already covers.
For that finite cover any chosen positive common powers also generate the unit ideal.
An element vanishing on the cover is killed by sufficiently large such powers and so vanishes.
Write compatible local sections as \(c_i/b_i^n\) with common denominator exponent.
Equality on overlaps says some common power of \(b_i b_j\) kills \(b_j^n c_i-b_i^n c_j\) for all pairs.
Increasing the exponent and scaling each numerator accordingly gives \(b_j^n c_i=b_i^n c_j\) for the new data.
If \(\sum_i d_i b_i^n=1\), the section \(\sum_i d_i c_i\) restricts to all the given sections by these equations.
It agrees on the rest of the original cover by uniqueness on intersections.
The empty cover of the empty basic open uses the zero ring.
Compatible sections on basic opens inside any open now give the structure sheaf, with stalk at a prime the fractions with denominators outside that prime by the direct limit description.
The construction is functorial by preimage of primes and the induced maps of fractions.
In particular the nilpotent section in the dual numbers survives in the global ring even though it vanishes in every residue field.

## Current assessment

[Selected decision](#decision-reviewed-pair-reconstruction)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T14:16 |
| status | open |
| reason | The simultaneous translation criterion and its boundary tests await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Recognition, orientation, morphisms and loss tests over all unital rings. |
| argument | [Argument](#argument) | Character separation, graph rigidity, recovery of the comparison and explicit boundary tests. |

### Decision reviewed-pair-reconstruction

| Field | Value |
| --- | --- |
| date | 2026-12-29T14:27 |
| status | proved |
| reason | I accept the proof on all unital rings. The classical comparisons requested at review are recorded below as attribution for steps proved in the argument. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Recognition, orientation, morphisms and loss tests over all unital rings. |
| argument | [Argument](#argument) | Character separation, graph rigidity, recovery of the comparison and explicit boundary tests. |
| support | [The26b](../audits/literature/The26b/readme.md#affine-schemes-on-basic-opens) | Affine schemes on a basis, Tag 01HR, construction and Lemma 26.5.4. |
| support | [Lin06](../audits/literature/Lin06/Yin_U001.md#matrix-localization-and-fixed-ambient-closures) | The universal matrix inversion property in Section 3, distinct from inverting within a given overring. |
| support | [EoM26b](../audits/literature/EoM26b/readme.md#unaudited-discovery-overview) | Classical Weyl algebra properties in characteristic zero and Ore fractions. |
| support | [Mor77](../audits/literature/Mor77/readme.md#unaudited-discovery-overview) | Compact and discrete duality in Chapter 5. |
| review | [R2314](../audits/reviews/Yin_R_A2314_v1.md#finding) | Independent review of the definitions, the two reconstructions, all arrows and the boundary examples. |
