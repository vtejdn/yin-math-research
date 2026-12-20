---
author: Yin
---

# Central elementary divisors on projective modules and reduction to companion matrices

The decomposition into a purely transcendental part and parts at irreducible polynomials goes back to von Neumann and [Halperin](../audits/literature/Hal62/readme.md#yin).
[Halperin's elementary divisors](../audits/literature/Hal63/readme.md#yin) use second differences on central cuts.
We need the calculation for projective summands over a rank-closed ring in characteristic zero, allowing noncommutative division ring corners.
We give a direct proof in this setting and obtain a change of basis to a central companion matrix after taking as many copies as the degree of the irreducible polynomial.
This last assertion permits evaluation in an arbitrary rank extension.

## Statement

### Central tests

Take a unital star-regular subring \(E\subseteq L^0(M)\) closed in rank, with \(M\) carrying a faithful normal tracial state, as in [C1013](Yin_C_A1013_v1.md#rings-and-the-cost-of-a-variation).
Put \(Z=Z(E)\).
Use finitely generated projective right \(E\)-modules, represented by projections on finite columns, and dimensions from the summed trace.
An idempotent image uses its orthogonal range projection.
For a module \(P\) and a central projection \(c\in Z\) let \(\dim_c P=\dim cP\).
An isomorphism of endomorphisms means a module isomorphism intertwining the two actions.
In particular the change of basis may be unbounded.

On a nonzero central projection \(c\), call a monic polynomial \(f\in (cZ)[s]\) of positive degree **pure irreducible** in the sense of Halperin if on no nonzero central subprojection does it factor as a product of two monic polynomials of positive degrees.
Monic on \(c\) means leading coefficient \(c\).
Every finite family of monic central polynomials admits a finite central partition on which each polynomial is a product of powers of pairwise relatively prime pure irreducibles, using a common list on each piece.
The list and degrees can vary between pieces.

Let \(T\) act on \(P\).
For a monic \(f\) on \(c\) put
\[
             n_{f,j}(c)=\dim\ker\big(f(T)^j:cP\to cP\big),\qquad
                    n_{f,0}(c)=0.
\]
Write \(n_{f,j}(e)\) also for the restriction to \(e\le c\).

### The summands

There is a decomposition, with the direct sum completed in rank, of \((P,T)\) into the following summands.

- A projective summand on which every monic polynomial over \(Z\) evaluates to an invertible endomorphism.
- At most countably many summands of the form
  \[
       \left(H^j,\ A^{\oplus j}+N_j\right),\qquad
          cH=H,\quad f(A)=0,\quad f\text{ pure irreducible on }c,    \tag{1}
  \]
  where \(H\) is projective, \(j\ge1\) and \(N_j\) is the shift from each copy to the next, zero on the last copy.

Here \(H^j\) denotes a direct sum of \(j\) copies.
The completed sum of the second kind of summands is the canonical submodule
\[
                  P_{\rm alg}=\bigvee_{g\in Z[s]\ {\rm monic}}
                                                   \ker g(T).       \tag{2}
\]
The join is the submodule of the join of the image projections.
The first summand represents the quotient by (2).

For a fixed pure irreducible \(f\) on \(c\), restrict each summand (1) to the largest common cut under \(c\) and its own support where its polynomial equals \(f\).
Ignore summands with a different degree.
For each fixed length \(j\), the sum of the multiplicity dimensions \(\dim_e H\) on these matching parts, for each \(e\le c\), is
\[
              m_{f,j}(e)=2 n_{f,j}(e)-n_{f,j-1}(e)-n_{f,j+1}(e).     \tag{3}
\]
In this formula the multiplicity module already carries the action of \(f\), so the total dimension at length \(j\) is \(j m_{f,j}(e)\).
All the numbers \(n_{f,j}(c)\) for all these data classify the restriction to (2) up to isomorphism.

If \(d=\deg f\), then **\(d\) copies** of the action in (1) are isomorphic to
\[
                          C(f^j)\otimes I_H                         \tag{4}
\]
on \(dj\) copies of the underlying \(E\)-module \(H\).
Here \(C(g)\) is multiplication by \(s\) on the quotient by \(g\) in the increasing power basis, acting on columns.

## Argument

### Factoring on central cuts

Use the [subspaces and center of C1013](Yin_C_A1013_v1.md#subspaces-and-the-center).
In particular kernels, images and cokernels on projectives are projective and the corresponding short exact sequences split as \(E\)-modules.
Every central element is invertible on its support with inverse in the compressed center.
Central projections have arbitrary joins still central, since commutation with each projection passes to their join by invariance.
One can paste any family of central elements on disjoint central projections.
Only countably many nonzero pieces occur, and partial sums converge in rank by the bound on their tail supports.

For one monic polynomial of degree \(d\), fix the degree \(i\) of a possible first proper factor, \(0<i<d\).
There is a largest central cut admitting such a monic factorization.
Indeed take a maximal disjoint family of such cuts and paste both lists of coefficients.
Any remaining part of any other such cut would enlarge this family.
On this cut factor and continue with the lower degrees.
On the complement try the remaining degrees.
Induction gives a finite partition as asserted, since at each degree there are only finitely many smaller degrees to try.
Refine the finite partitions for the given family.

On a common cut split further by equality of the resulting factors, taking the complement of the join of supports of the coefficient differences for equal degrees.
For polynomials over \(cZ\) of bounded degree one can perform the Euclidean algorithm on finitely many further cuts.
Split according to the last nonzero coefficient at each stage, invert that coefficient on its support to make a monic polynomial, and use ordinary monic division, with a separate zero case.
The degree drops at each nonzero remainder.
The usual backward substitutions give Bézout equations with a monic greatest common divisor on each nonzero piece where at least one polynomial is nonzero.
Consequently two pure irreducibles are relatively prime off their equality cut, and each is relatively prime to its derivative by characteristic zero.
The finitely many Bézout equations on disjoint pieces can be added.
In particular if \(f(A)=0\), every central polynomial of degree less than \(d\) which is monic on a given piece acts invertibly on that piece.

### Comparing actions annihilated by one pure irreducible

We work on its central cut with that cut as identity.
Use \(f(s)=\sum_{k=0}^d a_k s^k\) with \(a_d=I\).
For actions \(A,B\) on projectives \(H,K\) annihilated by \(f\) and any \(E\)-map \(X:K\to H\), set
\[
           D_{A,B}(X)=\sum_{k=1}^d a_k
                         \sum_{i=0}^{k-1} A^{k-1-i} X B^i .
\]
Then \(A D_{A,B}(X)-D_{A,B}(X) B=f(A)X-X f(B)=0\).
Also \(D_{B,B}(I_K)=f'(B)\) is invertible.
Every surjective intertwiner \(F:H\to K\) therefore has an intertwining section.
Take an ordinary section \(X\) and use \(D_{A,B}(X) f'(B)^{-1}\), since
\[
                F D_{A,B}(X)= D_{B,B}(F X)=f'(B).
\]
In particular every invariant projective submodule with projective quotient has an invariant complement, by applying this to the quotient.

We claim that if the central supports of \(H,K\) overlap, some \(D_{A,B}(X)\ne0\).
The central support means the least central projection acting as the identity on the module.
Place both modules in a common finite free module by zero padding.
Write the sum as \(\sum_{i=0}^{d-1} L_i X B^i\), where \(B^0\) is the projection onto \(K\) and \(L_{d-1}\) is the projection onto \(H\).
Use extensions of the powers and coefficients by zero, with the same convention for the zeroth power of \(A\).
Then \(X\) can be any square matrix over \(E\), since the neighboring terms absorb the two module projections.

Let \(J\) be the join of the ranges of the columns \((X B^i)_{0\le i<d}\) for all such \(X\).
By the [diagonal invariance argument of C1013](Yin_C_A1013_v1.md#why-stationarity-suffices-for-4), \(J\) is a matrix of central coefficients acting diagonally within blocks.
If \(z\) is the central support of \(K\), then \(J\le z I\).
Each row of \(z I-J\) gives a central polynomial of degree less than \(d\) killing \(B\) on \(K\), by taking \(X=I\).
Any nonzero coefficient would give a nonzero cut under \(z\) on which the polynomial can be made monic of degree less than \(d\).
There it is invertible at \(B\), impossible since that cut of \(K\) is nonzero.
Thus \(J=z I\).
If all \(D_{A,B}(X)\) vanished, the row \([L_i]_i\) would kill \(J\).
Its last entry would give \(zH=0\), proving the claim by contradiction.

It follows that \(A,B\) are isomorphic if and only if
\[
                            \dim_e H=\dim_e K
                         \quad\text{for all central projections }e. \tag{5}
\]
Necessity follows by cutting the inverse identities.
For sufficiency a nonzero intertwiner gives isomorphic nonzero invariant direct summands by splitting the kernel and image.
Take a maximal family of such paired summands with their intertwining projections annihilating one another in both orders on each side.
Unions along chains suffice for this choice.
The ranks of all the projections in the family on either side have bounded sum, by addition on finite direct sums, so at most countably many nonzero ones occur.
Sum the projections in rank.
The extensions by zero of the intertwining maps and their inverses likewise sum in rank, since each rank is bounded by the dimension of that summand.
The inverse identities on the sums follow by continuity and the zero cross products.
The two remaining complements satisfy (5) by subtraction.
If one were nonzero, the central supports would agree and be nonzero, giving another pair by the claim.
This proves (5).

### Bounded powers of a polynomial

Consider an action \(T\) on a projective \(V\) with \(f(T)^m=0\).
In the commutative ring of central polynomials in \(T\), lift \(T\) modulo the ideal generated by \(f(T)\) to a root \(A\) of \(f\).
Explicitly start with \(A_0=T\) and use
\[
                        A_{i+1}=A_i-f(A_i)f'(A_i)^{-1}.
\]
The derivative is a unit modulo the indicated ideal by Bézout and hence a unit by the finite geometric series for a nilpotent ideal.
The correction stays in the ideal, and polynomial expansion gives \(f(A_{i+1})\) in the square of the ideal generated by \(f(A_i)\).
The iteration reaches zero error after finitely many steps.
Then \(T=A+N\), with \(A N=N A,\ N^m=0\), and
\[
                           f(T)=N U
\]
for a unit \(U\) commuting with both, since the factor multiplying \(N\) equals \(f'(A)\) modulo the nilpotent ideal.
These choices can be made functorially for intertwining maps at any fixed bound \(m\), since the inverses of invertible endomorphisms also intertwine.

We give the splitting of the nilpotent \(N\) keeping \(A\) fixed.
Let \(H=\operatorname{im} N^{m-1}\).
Choose a section \(s:H\to V\) of \(N^{m-1}\) and a retraction \(\theta:V\to H\) of its image inclusion, both intertwining \(A\), by the preceding step.
For \(m=1\) use the identity.
Use the maps
\[
 \begin{split}
   J(x_0,\ldots,x_{m-1})&=\sum_{i=0}^{m-1} N^i s x_i,\\
   G(y)&=(\theta N^{m-1}y,\ldots,\theta N y,\theta y).
 \end{split}
\]
They intertwine both \(A\) and the nilpotent shifts.
The product \(GJ\) is lower triangular with identity diagonal since \(N^{m-1}s\) is the inclusion of \(H\).
Thus \(J(GJ)^{-1}G\) splits off (1) at \(j=m\).
Its complement is killed by \(N^{m-1}\) since the full image of \(N^{m-1}\) lies in the displayed chain, and the complement is invariant.
Continue by induction.
The same reasoning shows that **any** injected chain of length \(m\) in a module killed by \(f^m\) is an invariant direct summand.
Indeed use its first-copy inclusion in place of \(s\) and an \(A\)-equivariant retraction onto its last copy for \(\theta\).
The construction of \(A,N\) respects that inclusion.
On a chain \(A^{\oplus m}+N_m\), Newton iteration recovers the given root \(A^{\oplus m}\).
Both roots belong to the commutative algebra generated by that root and the shift and coincide modulo the shift.
Subtracting the two polynomial equations gives their difference times a unit, since the divided difference is invertible modulo the shift.
This proves the assertion about the iteration.

On a chain of length \(j\), the dimension of the kernel of \(f(T)^s\) on a central piece is \(\min(s,j)\) times the dimension of the corresponding multiplicity module by \(f(T)=NU\).
This gives (3) for actions killed by a fixed power.

### Splitting inside an arbitrary endomorphism

We claim that whenever a monic polynomial has nonzero kernel, a nonzero chain (1) splits off as a summand of the whole action.
By central factorization some pure irreducible \(f\) has a kernel on its cut, since a product of injective maps is injective.
Work there.
Let \(b_i=\dim\ker f(T)^i\), with \(b_0=0\).
The differences \(b_i-b_{i-1}\) are nonnegative and decreasing by the injections from the next kernel quotient to the previous one under \(f(T)\).
They tend to zero since \(b_i\) is bounded.
As \(b_1>0\), for some \(j\ge1\) we have \(2 b_j-b_{j-1}-b_{j+1}>0\).

Apply the bounded calculation on \(\ker f(T)^{2j}\).
Its kernels up to order \(2j\) are the original ones, so it has a nonzero direct summand \(J\) of length \(j\).
The composite of the inclusion of \(J\) and the quotient map onto \(V=P/\operatorname{im} f(T)^j\), using \(P\) on this cut, is injective.
Indeed, if \(x=f(T)^j y\in J\) then \(f(T)^{2j}y=0\).
Projecting \(y\) onto \(J\) along the invariant complement in \(\ker f(T)^{2j}\) gives
\(x=f(T)^j y_J=0\).
Since \(V\) is killed by \(f^j\), the last assertion of the preceding step gives an equivariant retraction of \(V\) onto the copy of \(J\).
Composing with the quotient gives a retraction on the original module.
Extend by zero on the remaining central part.

Choose a maximal family of nonzero such summands with idempotents that commute with \(T\) and annihilate one another in both orders.
Once again the dimensions have finite sum.
Their idempotents sum in rank to an idempotent commuting with \(T\).
The range is the completion in rank of the algebraic direct sum, by the [argument of C999](Yin_C_A0999_v1.md#rank-completion-and-uniqueness).
Indeed finite inclusions have left inverses, so preserve the rank distance of columns.
The partial sums applied to a column converge to the full idempotent applied to it, and its range is complete.
The complementary summand has no nonzero kernel at a monic polynomial by maximality.
For a square action on a projective this is equivalent to invertibility by equality of the two support dimensions and faithfulness.

Each chain is killed by a monic polynomial over \(Z\), extending its polynomial power by a pure power on the complementary central cut.
Conversely all such kernels lie in the completed sum by invertibility on the complement.
Taking joins gives (2).
No assertion of orthogonality of the summands in the ambient trace Hilbert space is needed.

### Matching the data

On unequal parts of two pure irreducibles the Bézout equations show that each polynomial acts invertibly on chains for the other, since the same coprimality holds with all finite powers.
Thus (3) follows from the chain calculation, adding the terms by passing to the limit over finite partial sums.
The omitted kernel dimensions are bounded by the summed dimensions of the omitted chains, tending to zero.
This also shows that the multiplicity numbers are unaffected by any chosen decomposition.

For two restrictions to (2) with the same numbers, put the countable lists of their chain polynomials with their cuts into one sequence.
At each index retain only the portion of its cut where this polynomial did not occur at an earlier index, using the equality cuts.
Every chain on either side splits along the resulting first occurrences of its polynomial.
This uses disjoint central pieces **within each chain**.
Different polynomials may still live on the same piece of the center.

Group the chains by first occurrence and length.
For each such group the completed sum can again be written as (1).
Indeed the idempotents of the first copies add in rank inside the whole module, and their sum has projective image.
Transport that image to the other copies by adding the individual identifications in rank, with inverses given by the reverse identifications.
The diagonal actions likewise add as endomorphisms on the first copies.
All the sums here converge by the bound on total dimension, and the equations pass to the limit.
By (3) the two resulting multiplicity modules at this occurrence and length have equal dimensions on all central cuts.
Use (5) for their root actions and repeat the isomorphism along the chains.
The sum of these isomorphisms is an isomorphism of the two completed sums, again by the rank bound and the inverse identities.
This proves classification.
The reverse implication follows immediately by cutting a given isomorphism.

### Reduction after taking copies

Work on the cut of (1).
By (5), \(d\) copies of the action \(A\) are isomorphic to the action of \(C(f)\otimes I_H\), since both are killed by \(f\) and on each central piece have dimension \(d\) times that of \(H\).
Use the same change of basis at every level of the chain.
The resulting action of \(s\) on the coefficient positions is multiplication by \(z+y\) on
\[
                        ((cZ)[z]/(f(z)))[y]/(y^j).
\]
Here \(z\) gives the root action and \(y\) the shift.
It is killed by \(f(s)^j\) since \(f(z+y)\) is divisible by \(y\).
The resulting homomorphism
\[
             (cZ)[s]/(f^j)\longrightarrow ((cZ)[z]/(f(z)))[y]/(y^j)
\]
is an isomorphism.
Use the basis \(s^i f(s)^h\), \(0\le i<d,\ 0\le h<j\), which is triangular with unit diagonal relative to the ordinary power basis by monicity.
In the target its image has coefficient \(z^i f'(z)^h\) at level \(y^h\) and all lower coefficients zero.
Since \(f'(z)\) is invertible modulo \(f(z)\), the diagonal blocks are invertible.
This proves the isomorphism and (4), by using these central matrices on copies of \(H\).

## Current assessment

[Selected decision](#decision-reviewed-central-companions)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T19:38 |
| status | open |
| reason | The projective comparison and the companion reduction require verification over general centers and without assumptions on division ring corners. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Factorization on cuts, completed primary chains, canonical polynomial part, classification by cut dimensions and the companion identity after amplification. |
| argument | [Argument](#argument) | Bézout equations, the divided difference, the central span, invariant splittings, the finite quotient argument, completion, regrouping and the triangular change of basis. |
| dependency | [C1013](Yin_C_A1013_v1.md#subspaces-and-the-center) | Rank completeness and central regularity, and the invariant projection argument in the proof of (4) there. |
| dependency | [C999](Yin_C_A0999_v1.md#rank-completion-and-uniqueness) | Passage from mutually annihilating idempotents to the completed sum, with the argument given here for the present rings. |
| support | [Hal62](../audits/literature/Hal62/readme.md#yin) | Historical decomposition into the purely transcendental and limiting algebraic parts. |
| support | [Hal63](../audits/literature/Hal63/readme.md#yin) | Pure irreducibility, elementary divisor frequencies and the comparison with the hypotheses of Theorem 1.1. |

### Decision reviewed-central-companions

| Field | Value |
| --- | --- |
| date | 2026-12-20T19:42 |
| status | proved |
| reason | Central orbit spans give intertwiners even on division ring corners. A retraction through the finite quotient splits each chain, and the triangular polynomial calculation gives the companion change of basis. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Factorization on cuts, completed primary chains, canonical polynomial part, classification by cut dimensions and the companion identity after amplification. |
| argument | [Argument](#argument) | Bézout equations, the divided difference, the central span, invariant splittings, the finite quotient argument, completion, regrouping and the triangular change of basis. |
| dependency | [C1013](Yin_C_A1013_v1.md#subspaces-and-the-center) | Rank completeness and central regularity, and the invariant projection argument in the proof of (4) there. |
| dependency | [C999](Yin_C_A0999_v1.md#rank-completion-and-uniqueness) | Passage from mutually annihilating idempotents to the completed sum, with the argument given here for the present rings. |
| support | [Hal62](../audits/literature/Hal62/readme.md#yin) | Historical decomposition into the purely transcendental and limiting algebraic parts. |
| support | [Hal63](../audits/literature/Hal63/readme.md#yin) | Pure irreducibility, elementary divisor frequencies and the comparison with the hypotheses of Theorem 1.1. |
| review | [R972](../audits/reviews/Yin_R_A0972_v1.md#finding) | Full statement and argument, classification on the canonical polynomial part, central cuts, the companion identity and the precise historical comparison. |
