---
author: Yin
---

# The center after completing a rational function extension

Approximating a central element by a function with noncommutative coefficients gives a uniform bound on commutators.
After specialization this puts the function close in rank to a scalar at each point.
Its scalar values satisfy an algebraic equation with a unique root.
In positive characteristic this still permits an inseparable function.
Substitution of one Jordan block removes that ambiguity.

## Statement

### Center of the completion

Suppose \(E\) is a non-discrete simple unital von Neumann regular ring complete for a faithful normalized Sylvester rank \(r\).
Let \(K=Z(E)\) and let \(B\) be the completion of \(E_{K(t)}=E\otimes_K K(t)\) in its unique Sylvester rank \(r_g\) of [C1020](Yin_C_A1020_v1.md#central-restriction).
Then \(B\) is simple regular and
\[
                            Z(B)=K(t).                            \tag{1}
\]
The field is the original embedded rational function field.
There is no perfection or infinitude assumption on \(K\).

### Polynomial sublevels

For any unital algebra over any field \(k\), any normalized Sylvester matrix rank \(\rho\) on the algebra, any matrix polynomial \(D\) with coefficients there in \(s\) central commuting variables and any real \(a\), the set
\[
                        \{x\in k^s:\rho(D(x))\le a\}              \tag{2}
\]
is Zariski closed over \(k\).

## Argument

### Interpolation at a point

We give the argument for (2) to make explicit its scope beyond tracial rings.
Use the filtration in [C541](Yin_C_A0541_v1.md#uniform-separation-of-two-ranks-by-equations), here in a single field.
Take \(a\ge0\), let \(Y\) denote (2), and suppose \(z\) is in its closure.
Take an irreducible component \(V\) of that closure containing \(z\).
There are finitely many components by [Noetherianity of finitely generated algebras over a field](Yin_C_F0091_v1.md#reuse-and-accepted-source-inputs).
The intersection \(Y\cap V\) is dense in \(V\) by first removing the other components.
The ring of polynomial functions on \(V\) is a domain by irreducibility.

Write \(L_n\) for the restrictions to \(V\) of polynomials of degree at most \(n\), \(h_n=\dim_k L_n\), and \(l\) for a nonnegative degree bound on \(D\).
Filter \(L_{n+l}\) by intersection with powers of the maximal ideal at \(z\) in the local ring of this domain.
Localization is injective.
The filtration terminates by finite dimension and [Krull intersection, The26b, Lemma 51.4, Tag 00IP](../literature/pdf/The26b--algebra-20261002.pdf#page=121) applied to the Noetherian local ring as a module over itself.
Select a basis adapted to the filtration and to \(L_n\) by extending the basis of each graded subspace from \(L_n\).
Represent each multiplication by a monomial of degree at most \(l\) from \(L_n\) to \(L_{n+l}\) in these bases.
Combine these matrices with the corresponding coefficients of \(D\) by tensor products and addition.

Retaining the output coordinates belonging to \(L_n\) gives a block triangular matrix with \(h_n\) diagonal blocks \(D(z)\), since subtracting the value of a monomial at \(z\) increases the filtration order.
On the other hand one can evaluate on \(h_{n+l}\) points of \(Y\cap V\) giving an invertible evaluation matrix on \(L_{n+l}\).
Indeed by density the evaluation functionals span its dual.
After this invertible output change the combined matrix factors through the diagonal of the matrices \(D(x)\) at those points by evaluating the inputs.
The triangular axiom and the product bound give
\[
                         h_n\rho(D(z))\le h_{n+l} a .
\]
If \(\rho(D(z))>a\), this is impossible for \(a=0\) or \(l=0\), and otherwise forces exponential growth along multiples of \(l\) despite \(h_n\le\binom{n+s}{s}\).
This proves (2).

### Rank at scalar specializations

Write \(\Omega\) for an algebraic closure of \(K\).
On \(E_\Omega\) use the rank \(\bar r\) obtained from finite subextensions by [C1021](Yin_C_A1021_v1.md#scalar-extension-and-completeness).
Every finite list of entries lies in one finite subextension and normalization is compatible there.
We use two properties for matrices with entries in \(E[t]\),
\[
 \bar r(D(\lambda))\le r_g(D),\qquad
             \bar r(D(\lambda))\longrightarrow r_g(D)
                        \quad(\lambda\in\Omega\text{ off finite sets}).       \tag{3}
\]
The first follows from greatestness in C1020 by pulling back the rank.
For the second, any sequence of distinct \(\lambda\)'s gives ranks all of whose cluster points have full rank at every nonzero central polynomial, since it has only finitely many roots.
By compactness and C1020 the sequence converges to \(r_g\), ruling out infinitely many exceptions to any prescribed tolerance.
This also works for rational expressions with **scalar** denominators away from their zeros by clearing denominators.

By [C1021](Yin_C_A1021_v1.md#statement), \(B\) is regular.
Use \(r_g\) also for the completed rank.
Fix \(z\in Z(B)\), \(0<\epsilon<1/40\), and take
\[
         v=H(t)/d(t),\qquad H\in E[t],\quad 0\ne d\in K[t],
                     \qquad r_g(z-v)<\epsilon .
\]
For every \(\lambda\in\Omega\) at which \(d\ne0\) and every \(Y\in E_{K(\lambda)}\),
\[
                        \bar r([v(\lambda),Y])<2\epsilon .          \tag{4}
\]
Indeed \(Y\) lifts to a polynomial over \(E\) because \(\lambda\) is algebraic.
The commutator with this polynomial in \(B\) has rank less than \(2\epsilon\) by centrality.
Apply (3) after clearing \(d\).
The inequality is uniform over all the lifted polynomials, with no bound on their degrees.

### Small commutators give a scalar

We first check a finite matrix fact over an arbitrary field.
For \(A\in M_n(k)\) use ordinary rank divided by \(n\).
If all \([A,X]\) have normalized rank at most \(\delta\), then some \(c\in k\) satisfies \(\operatorname{rk}(A-cI)/n\le4\delta\), where \(\operatorname{rk}\) in this inequality is ordinary rank.
Take as many vectors \(u_i\) as possible for which all \(u_i,Au_i\) together are independent, say \(m\) pairs.
Projection onto the first vectors along their images and a complement gives a commutator of rank at least \(m\).
On a complement of the \(2m\) vectors, the compression of \(A\) preserves every line, since otherwise another pair could be added.
Such a linear map is scalar by applying it to basis vectors and their pairwise sums.
If the complement is zero take any scalar.
After scalar subtraction only the \(2m\) rows and \(2m\) columns belonging to the pairs can contribute, proving the bound.

For each \(\lambda\) in (4), the ring \(E_{K(\lambda)}\) is simple regular, complete and non-discrete, with center \(K(\lambda)\), by C1021.
By [BS24, Theorem 9.5](../audits/literature/BS24/Yin_U001.md#bs24-u001), approximate \(v(\lambda)\) within \(\epsilon/10\) in rank by an element of a unital copy of \(M_n(K(\lambda))\).
The normalized matrix rank there is the restricted rank by matrix units.
Its commutators within that copy have normalized rank less than \(2\epsilon+2\epsilon/10\).
Thus the finite matrix fact gives \(s_\lambda\in K(\lambda)\) with
\[
                         \bar r(v(\lambda)-s_\lambda)<10\epsilon. \tag{5}
\]

This already rules out nontrivial central idempotents of \(B\).
For \(z\) such an idempotent and any sufficiently small \(\epsilon\), choose the approximation above and then a specialization with rank within \(\epsilon\) of \(r_g(v)\) by (3).
Since every scalar has rank zero or one, \(r_g(z)\) is within \(12\epsilon\) of this two-point set.
Letting \(\epsilon\) decrease, faithfulness gives \(z=0\) or \(z=I\).
For a central \(z\) in a regular ring, if \(zaz=z\) then \(za=az\) is a central idempotent.
Indeed it acts as the identity on the ideal \(zB=Bz\) on both sides, so multiplication by it on either side of any element equals compression by it.
Thus every nonzero central element is a unit.
Since \(B\) is a complete faithful rank ring with field center, [BS24, Remark 3.6, Theorem 4.4 and Remark 4.5](../audits/literature/BS24/Yin_U001.md#bs24-u001) give irreducibility, continuity and simplicity.

### An equation for the scalar

Return to arbitrary \(z\) and fix one \(\epsilon\) and \(v\) as above.
The set
\[
        \{(x,y)\in\Omega^2:\bar r(H(x)-d(x)y)\le10\epsilon\}
\]
is closed by (2).
For \(d(x)\ne0\) it has precisely one point over \(x\), by (5) and the triangle inequality, since distinct scalars have distance one.
It follows that there exist \(R(t)\in\Omega(t)\) and \(q=1\) in characteristic zero or a power of the characteristic \(p>0\), allowing \(p^0\), such that
\[
                        s_\lambda^q=R(\lambda)
                            \quad\text{off a finite set}.          \tag{6}
\]

Here are the details.
Use finitely many defining polynomials and take their monic greatest common divisor in \(\Omega(t)[y]\).
At least one polynomial is nonzero and the divisor is nonconstant in \(y\), since a Bézout identity for the unit would exclude all but finitely many fibers.
Outside finitely many poles, division and the Bézout identity for the divisor show that its roots are exactly the fiber.
It has only one monic irreducible factor up to multiplicity.
Two different factors stay coprime at all but finitely many points by another Bézout identity and would give two roots there.
Write the factor as \(h(y^q)\) with \(h'\ne0\) by extracting powers of \(p\) from all exponents if necessary.
Then \(h\) is irreducible and coprime to its derivative, hence its specializations away from a finite set have as many distinct roots as its degree.
Each root gives a root of the original factor in \(\Omega\).
Thus \(h\) is linear, proving (6).

In fact \(R\in K(t)\).
If \(K\) is infinite, use \(s_\lambda\in K\) for \(\lambda\in K\).
We use the elementary fact that a rational function over a larger field taking values in a subfield at infinitely many distinct arguments in that subfield belongs to its rational function field.
For a common degree bound \(m\) on numerator and denominator, the equations \(P(\lambda)=R(\lambda)Q(\lambda)\) have coefficients in the subfield.
Use more than \(2m\) points to obtain by linear algebra a nonzero solution over the subfield, necessarily with \(Q\ne0\).
Cross multiplication proves equality.
If \(K\) is finite, the Frobenius map over the finite field, \(x\mapsto x^{|K|}\), preserves \(\bar r\) on applying it to the scalar factors, by changing basis in each finite subextension.
Uniqueness of the fiber gives \(s_{\lambda^{|K|}}=s_\lambda^{|K|}\).
Consequently (6) makes \(R\) invariant under this automorphism applied to its coefficients, by agreement at infinitely many points.
Its coprime numerator and monic denominator then have coefficients in \(K\).

At the good points of (6), the difference \(v(\lambda)^q-R(\lambda)\) factors through \(v(\lambda)-s_\lambda\) since the scalar commutes.
Thus (3) and (5) give
\[
   r_g(v^q-R(t))\le10\epsilon,\qquad
   r_g(z^q-R(t))\le11\epsilon.
\]
The second bound again uses a single factor \(z-v\) since \(z\) is central.
As the center is a field, this proves \(z^q=R(t)\).

### Removing inseparability

It remains to consider \(q>1\).
Substitution \(t\mapsto tI_q+J_q\), with the upper nilpotent Jordan block of order \(q\), defines a map
\[
              E_{K(t)}\longrightarrow M_q(E_{K(t)})
\]
diagonal on \(E\), since every nonzero scalar polynomial gives an invertible triangular matrix.
The normalized rank of its image equals the original rank by uniqueness in C1020.
Thus it extends continuously to \(B\to M_q(B)\).
Images remain upper triangular with the original element on the diagonal, by continuity of all entries.
In particular \(z\) goes to \(zI_q+N\) where \(N^q=0\) and \(N\) commutes with \(zI_q\).
Taking the \(q\)-th power in characteristic \(p\) gives
\[
                        R(tI_q+J_q)=R(t)I_q .
\]
This forces \(R(t)=S(t^q)\) with \(S\in K(t)\).
Indeed expand \(R(t)\) uniquely in \(1,t,\ldots,t^{q-1}\) over \(K(t^q)\), by grouping polynomial exponents modulo \(q\) and multiplying a denominator into its \(q\)-th power.
If the highest nonconstant term has exponent \(j\), the \(j\)-th superdiagonal after substitution is precisely its nonzero coefficient since \((tI_q+J_q)^q=t^q I_q\).
This is impossible.

For infinite \(K\), (6) gives \(S(\lambda^q)\in K^q\) at infinitely many \(\lambda^q\in K^q\), hence \(S\in K^q(t)\) by the same rational interpolation.
For finite \(K\) this holds by perfection.
It follows that \(R\) is a \(q\)-th power in \(K(t)\).
The \(q\)-th power is injective on the field \(Z(B)\), so \(z\in K(t)\).
Conversely \(K(t)\) still commutes with the completion by continuity.
This proves (1).

## Current assessment

[Selected decision](#decision-reviewed-generic-center)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T20:24 |
| status | open |
| reason | Check the entire passage from commuting in the completion to membership in its original rational function field, including purely inseparable powers. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The field center and simplicity in (1), and Zariski closed sublevels (2) for arbitrary Sylvester ranks. |
| argument | [Argument](#argument) | Filtered finite interpolation, specialization, small commutators, descent of the unique scalar graph, the shift substitution and imperfect ground fields. |
| dependency | [C1020](Yin_C_A1020_v1.md#central-restriction) | Greatestness, uniqueness after localization and preservation of ranks under the Jordan substitution. |
| dependency | [C1021](Yin_C_A1021_v1.md#statement) | Regular completion and complete simple coefficient rings over all finite scalar extensions. |
| dependency | [BS24](../audits/literature/BS24/Yin_U001.md#bs24-u001) | Approximation of one specialized element and the irreducible continuous ring criterion. |
| dependency | [C541](Yin_C_A0541_v1.md#uniform-separation-of-two-ranks-by-equations) | Filtration method and source check for The26b, Lemma 51.4, Tag 00IP, checked again here on p. 121. |
| dependency | [C F91](Yin_C_F0091_v1.md#reuse-and-accepted-source-inputs) | Noetherianity for a finite type algebra over a field. |

### Decision reviewed-generic-center

| Field | Value |
| --- | --- |
| date | 2026-12-20T20:29 |
| status | proved |
| reason | Uniform specialization of commutators gives an algebraic graph with one scalar in each good fiber. The shift substitution and interpolation on powers remove inseparability. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The field center and simplicity in (1), and Zariski closed sublevels (2) for arbitrary Sylvester ranks. |
| argument | [Argument](#argument) | Filtered finite interpolation, specialization, small commutators, descent of the unique scalar graph, the shift substitution and imperfect ground fields. |
| dependency | [C1020](Yin_C_A1020_v1.md#central-restriction) | Greatestness, uniqueness after localization and preservation of ranks under the Jordan substitution. |
| dependency | [C1021](Yin_C_A1021_v1.md#statement) | Regular completion and complete simple coefficient rings over all finite scalar extensions. |
| dependency | [BS24](../audits/literature/BS24/Yin_U001.md#bs24-u001) | Approximation of one specialized element and the irreducible continuous ring criterion. |
| dependency | [C541](Yin_C_A0541_v1.md#uniform-separation-of-two-ranks-by-equations) | Filtration method and source check for The26b, Lemma 51.4, Tag 00IP, checked again here on p. 121. |
| dependency | [C F91](Yin_C_F0091_v1.md#reuse-and-accepted-source-inputs) | Noetherianity for a finite type algebra over a field. |
| review | [R981](../audits/reviews/Yin_R_A0981_v1.md#finding) | Both conclusions and all supporting steps, including the filtration in any characteristic and the actual embedded field in the completion. |
