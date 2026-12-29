---
author: Yin
---

# Central actions, reversals and positive one-parameter subgroups

On 29 December 2026 UTC I tested the independent linear and involutive structures in [A0009 v6](../tasks/Yin_T_A0009_v6.md#completion-criteria) on [S116](../strategies/Yin_S_A0116.md#route).
A unit test reads an operator as a section.
A one-parameter subgroup reads a section as a real number.
These two observations allow one to distinguish the existence of an involution, an order, a state and a bounded representation.

## Statement

### Structural choices

Use the spaces, translations \(\mathscr T,\mathscr L\), unit \(\epsilon\), sections \(\mathcal R=\Gamma_{\rm adm}(X_\bullet)\) and arrows of [C2346](Yin_C_A2346_v1.md#decision-reviewed-pair-reconstruction).
In particular \(T_a,L_a\) denote the transformations uniquely determined by the section \(a\).
Write \(1=\epsilon\).

* The intersection \(\mathscr T\cap\mathscr L\) reads out the center, and the additive order of \(\epsilon\) gives the characteristic, with infinite order recorded as characteristic zero.
  To specify scalars over any commutative unital ring \(k\), choose maps \(c_\lambda\in\mathscr T\cap\mathscr L\) for \(\lambda\in k\) satisfying
  \[
    c_1=I,\qquad c_{\lambda+\mu}=c_\lambda+c_\mu,\qquad
    c_{\lambda\mu}=c_\lambda c_\mu .
  \]
  No faithfulness of the action is imposed.
* To specify an involution choose a continuous additive map \(j:X\to X\) with
  \[
           j^2=I,\qquad \epsilon j=\epsilon,\qquad
           j\mathscr T j=\mathscr L.
  \]
  When also prescribing an involution on \(k\), require \(jc_\lambda j=c_{\lambda^*}\) for compatibility.
* Without any scalar hypothesis the preceding choice determines the minimal matrix order tests, namely finite sums of Hermitian squares \(\Sigma_n\) in size \(n\).
  To specify stronger matrix preorders one may choose additive submonoids \(D_n\) of the Hermitian matrices of transformations in \(\mathscr T\) containing the identities, closed under direct sums and congruences \(H\mapsto B^*HB\) by arbitrary rectangular matrices of such transformations with compatible sizes.
  Here the adjoint of an entry \(T\) is the unique member of \(\mathscr T\) with unit test \(\epsilon Tj\), and matrix adjoint also transposes.
  Requiring \(D_n\cap(-D_n)=0\) specifies proper cones.
  With real scalars and the usual involution this convention is closed under nonnegative real scaling automatically.

Arrows commute with each retained scalar or reversal operation, intertwining the operations of the two spaces.
For the optional order tests require that pulling back the unit-test entries takes each specified cone into the corresponding cone.
These choices give contravariant equivalences for the corresponding unital \(k\)-algebras, involutive rings, involutive \(k\)-algebras and ordered versions, with the respective preserving homomorphisms.
The recovered actions on sections are \(\lambda a=a c_\lambda\) and \(a^*=a j\), using composition on the right.
The scalar and involutive choices are independent, with just the indicated compatibility when both are present.

### Paths and state tests

A path here means a continuous homomorphism \(p:\mathbb R\to X\), without an assumption of visibility at each parameter.
For every section \(a\) it determines a unique real slope
\[
             a(p(t))=t\,b_p(a)\pmod{\mathbb Z}.
 \tag{1}
\]
All additive real-valued functions on sections arise uniquely this way.
With real scalars require \(p(rt)=c_r p(t)\) for real \(r,t\) to obtain the real-linear ones.
With complex scalars use this same requirement on the real subfield and set
\[
                 \varphi_p(a)=b_p(a)-\mathrm i b_p(\mathrm i a)
 \tag{2}
\]
to obtain all complex-linear functionals.
The topology of pointwise convergence of slopes on sections is the topology of uniform convergence of the paths on bounded parameter intervals in the compact group uniformity.

A **state** here is a normalized Hermitian functional nonnegative on squares.
For bare involutive rings use real-valued additive functionals, for real involutive algebras use real-linear ones and for complex involutive algebras use complex-linear ones with conjugate scalar involution.
Hermitian means \(\varphi(a^*)=\overline{\varphi(a)}\).
For a general base one can always use the bare-ring convention after forgetting scalars.
Use \(\varphi_p=b_p\) in the real-valued cases.
The state paths satisfy exactly
\[
        jp=p,\qquad b_p(1)=1,\qquad b_p(a^*a)\ge0\quad(a\in\mathcal R).
 \tag{3}
\]
Within these paths traciality is equivalent to \(T_a p=L_a p\) for all sections \(a\).
Paths and states pull back along the corresponding structure-preserving arrows by composition of paths with the group maps.

Here is an algebraic classification including the stateless case.
Let \(B\) be the given real or complex algebra in the scalar cases and \(\mathbb R\otimes_{\mathbb Z}\mathcal R\) for a bare ring, with induced multiplication and involution.
In the latter case write the elements of \(\mathcal R\) by their images in \(B\), allowing a kernel.
In the selfadjoint real space \(V\) of \(B\) let \(P\) consist of all finite sums of squares \(x^*x\) with \(x\in B\).
For a finite-valued function \(r:B\to[0,\infty)\), let \(P_r,H_r\) denote the cones generated by finite sums and nonnegative real multiples in the formulas
\[
 \begin{split}
 P_r&=\operatorname{cone}\big(P,\ r(a)^2 1-a^*a\ :\ a\in B\big),\\
 H_r&=\operatorname{cone}\big(P,\ x^*(r(a)^2 1-a^*a)x\ :\ a,x\in B\big).
 \end{split}
 \tag{4}
\]

1. There is a state if and only if \(-1\notin P_r\) for some \(r\).
   This is also equivalent to a unital involution-preserving representation on a nonzero real or complex pre-Hilbert space in the corresponding convention, by operators with everywhere defined adjoints there, with no boundedness requirement.
2. There is a nonzero unital bounded Hilbert space representation if and only if \(-1\notin H_r\) for some \(r\).
   For fixed \(r\) this tests representations with \(\|\pi(a)\|\le r(a)\) on \(B\).
   Equivalently a state can be chosen whose cyclic representation obeys those bounds.
3. For either cone at fixed \(r\) with \(-1\) excluded, the selfadjoint tests nonnegative on all its normalized positive functionals are exactly
   \[
                   h+\delta1\in\text{the cone for all }\delta>0 .
   \]
   For tracial states add the real span of the Hermitian parts of commutators to the cone, and use the same criteria for the corresponding states and cyclic bounds.

Thus failure for every \(r\) in the first test characterizes statelessness.
Failure in the second test alone is weaker.
For every nonzero ring a realization separating all sections is available even in the stateless case, with a circle-valued pairing for bare rings and a nondegenerate Hermitian form over the real or complex field.
We also obtain the usual real spectrum of a commutative real algebra, including its non-Archimedean orderings, and the strict positivity criterion for an Archimedean preordering, as detailed below.

## Argument

### Reading the operations

Under the unit test \(T_a\) is in \(\mathscr L\) exactly when \(T_aT_b=T_bT_a\) for every \(b\), equivalently \(ab=ba\).
Then \(T_a=L_a\) by uniqueness.
This proves the assertion about the center and identifies the scalar choices precisely with the unital maps \(k\to Z(\mathcal R)\).
Since \(n\epsilon\) is evaluation at \(n1\), characteristic is already visible without a scalar choice.
In particular \(\mathbb C[t]\) and the polynomial ring over any field of characteristic two in [L166](../ledger/Yin_L_A0166_v1.md) are distinguished.

The condition on \(j\) gives \(jT_a j=L_{a^*}\), since both read as \(aj\) at the unit.
The right and left families compose in opposite orders, so \((ab)^*=b^*a^*\).
The other axioms give unitality, additivity and the identity \((a^*)^*=a\).
Conversely an additive involutive anti-automorphism acts on the compact group by \(x\mapsto x\circ *\) under evaluation.
Substitution gives all three conditions and the scalar rule precisely when \((\lambda a)^*=\lambda^* a^*\).
This includes inversion of group elements extended linearly on \(\mathbb Z[G]\).
No complex polarization enters these conclusions.

For a group arrow \(f:Y\to X\), its section map \(h\) is \(a\mapsto af\).
Testing \(fc_\lambda^Y=c_\lambda^X f\) or \(fj_Y=j_X f\) against all sections proves equivalence with scalar or involution preservation, since sections separate the envelope.
The entrywise isomorphism \(T_a\leftrightarrow a\) identifies the optional cone systems in both directions, including their arrows.
Congruences from identities force all rectangular squares \(B^*B\), and their finite sums themselves satisfy the axioms, proving minimality.
When real scalars are specified, congruence with a scalar square root gives nonnegative scaling.
All constructions commute with forgetting choices whenever the remaining definitions make sense.

### Paths without choosing a norm

For the real character calculation compare [Mor77](../audits/literature/Mor77/readme.md), Chapter 3, Example 3, p. 48.
Near zero a continuous additive map \(\mathbb R\to\mathbb T\) lifts uniquely to a continuous function valued in \((-1/4,1/4)\).
The lift is locally additive since the integer error in any such sum has absolute value less than one.
Rational subdivision of an interval and continuity make it linear there, and subdivision gives the formula at all parameters.
Two slopes giving the same character are equal.
Composing \(p\) with every section therefore gives (1) with additive slopes.
Conversely an additive \(b\) gives the path \(t\mapsto(a\mapsto t b(a)\bmod\mathbb Z)\) on the compact dual of the discrete sections.
This path is continuous coordinate by coordinate.
Scalar covariance is equivalent to \(b(ra)=r b(a)\), and (2) is the unique complex-linear functional with real part \(b\), by multiplication by \(\mathrm i\).

The compact group uniformity is induced by its embedding by all sections into a product of circles.
Pointwise convergence of slopes thus gives uniform convergence on bounded intervals in each finite set of coordinates.
Conversely if a difference of slopes \(s\) has \(|s|\ge1/4\), some \(t\in[0,1]\) gives \(st=\pm1/4\).
Otherwise the distance to zero in the circle at \(t=1\) is \(|s|\).
This proves the claimed topology in both directions.

The condition \(jp=p\) expresses \(b_p(a^*)=b_p(a)\), since sections separate points.
In the complex case applying this also to \(\mathrm i a\) gives exactly Hermitian symmetry of (2).
It makes the value at a selfadjoint section real.
Now (3) follows.
Likewise \(T_a p=L_a p\) equates the slopes on all \(ba,ab\), giving the complex equality also by replacing \(b\) by \(\mathrm i b\).
For a group arrow \(f\) the identity \(a(fp(t))=(af)(p(t))\) proves naturality.

### Two orders of testing a bound

For the realification, an additive real functional extends uniquely by real linearity.
It is positive on squares in \(B\) if positive on the original squares.
Indeed every rational linear combination of elements of the ring has the form \(a/n\) in \(B\), and approximating the finitely many real coefficients in a putative square by rationals suffices by polynomial continuity.
This also gives equivalence of the tracial conditions by bilinearity.
A bare ring representation by real-linear operators likewise extends by real scalar extension.
A representation of a bare ring on a complex inner product space can also be viewed as a real representation by taking the real part of its inner product.
On any of the three choices of \(B\), a real linear functional on \(V\) extends uniquely to a Hermitian functional in the selected convention.
In the real case first take the symmetric part of an argument.
In the complex case use its real and imaginary Hermitian parts.
For traciality it suffices to kill all symmetric parts of commutators, since complex arguments include scalar multiples by \(\mathrm i\).

We give the order argument for (4) explicitly.
It uses only real Hahn–Banach domination, as in [Con90](../audits/literature/Con90/readme.md#yin), Chapter III, Section 6.
Write \(D\) for either cone, possibly with the commutator subspace added.
The inclusion of \(r(h)^2 1-h^2\) and \((h\pm1)^2\) for \(h\in V\) shows that \(\frac12(1+r(h)^2)1\pm h\) belongs to \(D\).
Thus the unit dominates every vector.
If \(-1\notin D\), the function
\[
               m(v)=\inf\{t\in\mathbb R\mid t1-v\in D\}
\]
is finite on both sides, since a lower bound follows from an upper bound for \(-v\) and exclusion of strictly negative multiples of \(1\).
It is sublinear and \(m(t1)=t\).
At any \(v\), a real linear functional dominated by \(m\) and attaining \(m(v)\) exists by extending the linear function on the line through \(v\), using \(-m(v)\le m(-v)\).
The functional is normalized by testing \(\pm1\), and nonnegative on \(D\) by testing its negative.
Conversely every normalized functional nonnegative on \(D\) is dominated by \(m\).
This proves existence and the test for nonnegativity on all such functionals by evaluating \(m(-h)\).
Inclusion of \(-1\) plainly prevents normalization.
This includes the case \(B=0\).

For any state \(\varphi\), taking \(r(a)=\sqrt{\varphi(a^*a)}\) gives positivity on \(P_r\).
Conversely positivity on \(P_r\) gives a state.
For the representation take the positive semidefinite form
\[
                  \langle x,y\rangle_\varphi=\varphi(x^*y)
\]
on \(B\), linear in the second variable.
A null vector is orthogonal to everything by Cauchy–Schwarz, which follows by positivity on all linear combinations of two vectors.
Left multiplication by \(a\) has the formal adjoint given by left multiplication by \(a^*\), hence preserves the null space.
The quotient is the desired pre-Hilbert space with cyclic unit vector \([1]\).
Conversely any unit vector of a nonzero such representation yields a state.

Positivity on \(H_r\) says exactly that the same cyclic operators satisfy
\[
                    \|[a x]\|^2\le r(a)^2\|[x]\|^2
                      \qquad(a,x\in B).
\]
They then extend to the completion with the required adjoints and identities.
Conversely for any bounded representation take its operator norms for \(r\) and any unit vector state.
With fixed bounds it suffices that they dominate these norms.
Adding the commutator subspace restricts the cyclic construction to tracial vector states.
These are the GNS calculations in the present scalar conventions.
For comparison see [Oza13](../audits/literature/Oza13/readme.md), Sections 3 and 6 and Theorem 1 for an already bounded order, and [Con90](../audits/literature/Con90/readme.md#yin), Theorem VIII.5.14 for the \(C^*\) case.
No boundedness of the cyclic representation follows just from finite bounds on the cyclic vector.

There is also a test for a faithful bounded realization with fixed \(r\).
Require \(-1\notin H_r\) and \(m(a^*a)>0\) for every nonzero \(a\in B\), using that cone for \(m\).
A faithful representation has a unit vector detecting each such \(a\).
Conversely take the Hilbert direct sum of the above cyclic representations for functionals attaining those positive values.
The common bounds ensure boundedness on the sum and the vector tests give faithfulness.
This statement concerns nonzero Hilbert spaces, so it excludes the zero algebra.
For a nonzero bare ring this tests a faithful representation of the realification.
To test faithfulness on the ring alone require the positive value for the image of every nonzero ring element, so an element lost under realification is also an obstruction.

### What positivity can miss

An involution always has a faithful algebraic realization.
On the additive group \(\mathcal R\oplus X\) use the symmetric biadditive pairing
\[
             ((v,x),(w,y))\longmapsto y(v)+x(w)\in\mathbb T
\]
under evaluation.
It is nondegenerate by character separation.
Both summands are totally isotropic.
The action of \(a\) by \((v,x)\mapsto(av,L_{a^*}x)\) is multiplicative since the left translations on the dual compose in reverse order.
Its adjoint for this pairing is exactly the action of \(a^*\), by substitution, and the first summand proves faithfulness.
The construction even works in positive characteristic.

Over the reals or complexes one can instead use the underlying vector space \(W\) of the algebra and its algebraic antilinear dual \(W^\sharp\), linear in the real case.
Use the form
\[
             [(v,\xi),(w,\eta)]=\eta(v)+\overline{\xi(w)}
\]
and the same action, replacing \(L_{a^*}\xi\) by \(w\mapsto \xi(a^*w)\).
This action is linear in \(a\) by the two conjugations in that formula.
The form is Hermitian and nondegenerate since the antilinear dual separates, and has both signs for any nonzero algebra by taking \(\xi(v)=\pm1\).
The same substitution proves adjointness.
This is an algebraic indefinite representation, with no assertion of a Hilbert topology or bounded operators.

The following examples separate the various decisions.

* For \(k=\mathbb F_p[t]\), evaluate \(t\) at zero or one in the same ring \(\mathbb F_p\).
  The underlying spectrum is the same and no unital map of that ring identifies the two scalar structures.
  Even whether a given ring arrow is complex-linear can be lost, as conjugation of the complex field shows.
* On \(M_2(\mathbb Z)\) compare transpose with \(a\mapsto J^{-1}a^{\mathsf T}J\), where \(J\) has rows \((0,1),(-1,0)\).
  The second map sends the rows \((a,b),(c,d)\) to \((d,-b),(-c,a)\).
  It is an involutive reversal and the fixed additive groups have ranks three and one respectively.
  The two structures cannot be isomorphic.
  Normalized ordinary matrix trace is a state for transpose.
  In the second structure \(\operatorname{diag}(1,-1)\) has Hermitian square \(-I\).
  Dropping the exchange of the translation families would allow the identity on this noncommutative ring, which cannot reverse products.
* The complex involutive algebra presented by \(u^*u=-1\) is nonzero.
  In \(\mathbb C^2\) take involution \((z,w)^*=(\bar w,\bar z)\) and \(u=(1,-1)\).
  No normalized positive functional exists on the presented algebra, since \(-1\) is already a square.
  Likewise a nonzero ring of positive characteristic has no real-valued normalized additive functional.
* Even a proper cone of squares need not yield a state.
  In the real field of formal Laurent series \(\mathbb R((z))\), use the identity involution and the order given by the sign of the leading coefficient.
  Leading terms give a total field order, so the cone of squares is proper.
  For every positive integer \(n\), \(z^{-2}-n\) is a square because a series of constant term one whose square is \(1-nz^2\) is determined recursively by division by two.
  A state would have to assign \(z^{-2}\) a value at least \(n\) for every \(n\).
* For a state without any possible bounded representation, take the unital complex involutive algebra of endomorphisms generated on the finite sequences on \(\mathbb Z\) by \(Ue_n=e_{n+1}\), \(U^{-1}\) and \(He_n=n e_n\), with adjoints on that domain.
  The vector \(e_0\) gives a state.
  In any nonzero unital bounded representation \(U\) would be unitary and \(U^{-m}HU^m=H+m1\) would have constant norm, impossible as \(m\to\infty\).
* Even bounded vector states do not force a tracial state.
  In the bounded operators on \(\ell^2(\mathbb N)\), the two isometries onto even and odd coordinates have range projections summing to the identity.
  Traciality and normalization would make each projection have value one.

### Real orderings and strict positivity

On a commutative real algebra with trivial involution one can also take a scalar preordering \(D\) closed under addition and multiplication and containing every square.
The associated minimal matrix tests containing this scalar choice are finite sums of \(B^*dB\) for single rows \(B\) and \(d\in D\), by congruence and direct sum.
For example on \(\mathbb R[t]\), the preorderings generated respectively by \(t\) and \(-t\) on top of the squares give different answers on the section \(t\), as evaluation at \(-1\) shows.
Even up to isomorphism one can distinguish the preordering of squares and the one generated by \(t\), since every automorphism preserves squares and \(t\) is not a sum of them.
Thus positivity conventions stronger than squares are genuine data.

One recovers the real spectrum by taking all such preorderings \(P'\) on the transformations with \(P'\cup(-P')\) the entire ring and \(P'\cap(-P')\) a prime ideal.
Use \(a\in P'\setminus(-P')\) for the subbasic open tests, the Harrison topology as in [JSY22](../audits/literature/JSY22/Yin_U001.md#real-spectrum).
Equivalently use signs in ordered field images, identifying maps giving identical signs.
Indeed the prime quotient has a total order compatible with the ring laws and positive products remain positive since it is a domain.
The order extends to its fraction field by taking the sign of a product of numerator and denominator, which is invariant under changing representatives.
The converse follows by preimage, as does continuous functoriality.
This includes the Laurent series ordering above with no real state.
Requiring \(P'\supseteq D\) imposes chosen weak inequalities.

Suppose now that \(D\) is Archimedean in the sense that \(N1\pm h\in D\) for some integer \(N\) for every \(h\).
Then \(h\) strictly positive under all real algebra homomorphisms \(\chi\) to \(\mathbb R\) with \(\chi(D)\ge0\) belongs to \(D\).
This is the real preordering case of the representation criterion in [BSS12](../audits/literature/BSS12/readme.md), Theorem 6.1 and Corollary 4.4.
Here are the details.
If \(-1\in D\), the order-unit bounds imply \(D\) is the entire ring.
Otherwise the same domination argument as for (4) gives a nonempty set of normalized positive linear functionals, compact in the product of the closed coordinate intervals given by the bounds.
A minimum on \(h\) is attained at an extreme state.
Indeed the minimizing face has a minimal nonempty compact face by intersection of chains, and distinct members would permit a further proper minimizing face on a separating coordinate.
For such an extreme \(\varphi\) and any \(b\), take \(r>|\varphi(b)|\) large enough for \(r1\pm b\in D\).
The normalized functionals
\[
              a\longmapsto\frac{\varphi((r1\pm b)a)}{r\pm\varphi(b)}
\]
are positive by multiplicative closure.
Their convex combination with weights \((r\pm\varphi(b))/(2r)\) is \(\varphi\), so they coincide with it.
This gives multiplicativity.
By hypothesis the minimum is strictly positive.
Applying the formula for \(m(-h)\) with \(D\) as cone yields \(h-\delta1\in D\) for some \(\delta>0\), as required.
In particular strict positivity on all the orderings containing \(D\) suffices too, since every such real homomorphism determines one of them.

## Current assessment

[Selected decision](#decision-reviewed-central-order-and-state-tests)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T14:41 |
| status | open |
| reason | The scalar, involutive and order equivalences and the two state criteria await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Independent scalar and involutive structures, matrix orders and state criteria with separate cyclic and uniform bounds. |
| argument | [Argument](#argument) | Equivalences, one-parameter subgroups, cone tests, indefinite forms, separation examples and real orderings. |
| dependency | [C2346](Yin_C_A2346_v1.md#decision-reviewed-pair-reconstruction) | The base equivalence and identification of the two commuting actions. |
| support | [Mor77](../audits/literature/Mor77/readme.md) | Real characters, Chapter 3, Example 3. |
| support | [Con90](../audits/literature/Con90/readme.md#yin) | Real Hahn–Banach domination, Chapter III, Section 6, and the classical Hilbert space constructions. |
| support | [Oza13](../audits/literature/Oza13/readme.md) | Comparison to ordered algebras with bounds already specified. |
| support | [JSY22](../audits/literature/JSY22/Yin_U001.md#real-spectrum) | Prime cones and Harrison topology. |
| support | [BSS12](../audits/literature/BSS12/readme.md) | Attribution for the strict positivity criterion, proved here. |

### Decision reviewed-central-order-and-state-tests

| Field | Value |
| --- | --- |
| date | 2026-12-29T14:47 |
| status | proved |
| reason | I accept the proof for the listed scalar conventions and involution-preserving representations. The default positive states test squares. Positivity on a prescribed larger cone must be required as well when that extra choice is used. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Independent scalar and involutive structures, matrix orders and state criteria with separate cyclic and uniform bounds. |
| argument | [Argument](#argument) | Equivalences, one-parameter subgroups, cone tests, indefinite forms, separation examples and real orderings. |
| dependency | [C2346](Yin_C_A2346_v1.md#decision-reviewed-pair-reconstruction) | The base equivalence and identification of the two commuting actions. |
| support | [Mor77](../audits/literature/Mor77/readme.md) | Real characters, Chapter 3, Example 3. |
| support | [Con90](../audits/literature/Con90/readme.md#yin) | Real Hahn–Banach domination, Chapter III, Section 6, and the classical Hilbert space constructions. |
| support | [Oza13](../audits/literature/Oza13/readme.md) | Comparison to ordered algebras with bounds already specified. |
| support | [JSY22](../audits/literature/JSY22/Yin_U001.md#real-spectrum) | Prime cones and Harrison topology. |
| support | [BSS12](../audits/literature/BSS12/readme.md) | Attribution for the strict positivity criterion, proved here. |
| review | [R2318](../audits/reviews/Yin_R_A2318_v1.md#finding) | Independent verification of both equivalences, their omission tests, the order, path and state results, and the cited interfaces. |
