---
author: Yin
---

# Abelian centralizers, unique roots and small square-collision sets

## Statement

Use the actual faithful Gardam representation of [C108](Yin_C_A0108_v1.md#statement),
\[
 \rho:\Gamma\hookrightarrow\mathcal D^\times/K^\times,
       \qquad K=\mathbb F_2(s),\qquad \dim_K\mathcal D=9,
       \qquad Z(\mathcal D)=K,
\]
and put \(\mathcal P=\mathcal D^\times/K^\times\).
Then the following assertions hold.

1. For every noncentral \(Z\in\mathcal D\), the field \(F=K[Z]\) is a separable cubic extension of K and
   \[
                 C_{\mathcal D}(Z)=F,
                  \qquad C_{\mathcal P}([Z])=F^\times/K^\times.
   \]
   In particular the actual group centralizer \(C_\Gamma(q)\) is abelian for every \(q\ne1\).

2. For every integer \(m\ge1\) and all \(x,y\in\Gamma\), equality \(x^m=y^m\) forces x=y.
   Negative nonzero exponents have the same property by inversion.
   In particular both square roots and cube roots are unique.

3. If \(S\subseteq\Gamma\) is nonempty and \(|S|\le3\), then some \(s\in S\) satisfies
   \[
       uv=s^2,\quad u,v\in S\quad\Longrightarrow\quad u=v=s.
   \]
   Thus successive deletion of labels with uniquely represented diagonal squares empties every such set.

Consequently no set of at most three actual labels admits the [L92 proposed certificate](../ledger/Yin_L_A0092_v1.md#a-falsifiable-group-basis-interface-before-further-family-solving): a distinct conjugate mate for every label and a second ordered representation of every diagonal square.
Assertion 3 does not even need the conjugate-mate condition.
Unique roots concern equality of powers of two elements and are distinct from C383's separation of different powers of one element up to conjugacy.
They do not rule out general off-diagonal equalities \(uv=s^2\): the actual cyclic subgroup already has \(c\,c^3=(c^2)^2\).
No four-label classification or arbitrary-support domain conclusion is asserted.

## Argument

### Noncentral division-algebra centralizers

Use the accepted [C108 projective model](../claims/Yin_C_A0108_v1.md#decision-skew-triangle-model)
\[
        \rho:\Gamma\hookrightarrow\mathcal D^\times/K^\times,
       \qquad K=\mathbb F_2(s),\qquad \dim_K\mathcal D=9,
       \qquad Z(\mathcal D)=K.
\]
The [splitting construction in C110 v1](../claims/Yin_C_A0110_v1.md#the-splitting-matrices-and-the-norm-at-infinity) identifies \(\mathcal D\otimes_K\mathbb F_8(s)\) with \(M_3(\mathbb F_8(s))\).
It supplies the degree-three reduced characteristic polynomial and reduced norm for every element of \(\mathcal D\), not only the normalized type-kernel lift.

For every noncentral \(Z\in\mathcal D\), the subalgebra \(F=K[Z]\) is a field.
Its degree divides nine, by viewing \(\mathcal D\) as a finite left F-vector space, and is at most three because Z satisfies its reduced characteristic polynomial.
Noncentrality excludes degree one, so \([F:K]=3\).
The minimal polynomial is separable: an inseparable irreducible polynomial in characteristic two has even degree.
Over an algebraic splitting field, the matrix of Z therefore has three distinct eigenvalues, and its matrix centralizer has dimension three.
The linear centralizer equations preserve their rank under field extension.
Since the contained field F already has dimension three,
\[
                         C_{\mathcal D}(Z)=K[Z].             \tag{1}
\]
This is the same general noncentral-element calculation retained in [C110 v4](../claims/Yin_C_A0110_v4.md#excluding-the-common-centralizer-degeneracy-for-actual-word-pairs).
Its uses of trace-zero vectors or the original cubic test are not needed to obtain (1) once Z is noncentral.

### Projective centralizers of actual nonidentity words

Fix \(1\ne q\in\Gamma\), and choose a representative \(Z\in\mathcal D^\times\) of \(\rho(q)\).
Projective faithfulness makes Z noncentral.
For \(h\in C_\Gamma(q)\), choose a representative \(U\in\mathcal D^\times\) of \(\rho(h)\).
There is \(\alpha\in K^\times\) with
\[
                         UZU^{-1}=\alpha Z.                 \tag{2}
\]
Taking reduced norms in the degree-three algebra gives
\[
             \operatorname{Nrd}(Z)=\alpha^3\operatorname{Nrd}(Z),
                            \qquad\alpha^3=1.
\]
There is no norm-one assumption on Z or U here; the nonzero norm of Z is simply cancelled.
The only cube root of one in K is one.
Indeed, writing \(\alpha=A(s)/B(s)\) with coprime nonzero polynomials over \(\mathbb F_2\), the equality \(A^3=B^3\) and unique factorization force A and B to be equal units.
Consequently \(\alpha=1\) in (2), and U belongs to the commutative field \(K[Z]\) by (1).
The calculation applies to any noncentral Z and any class \([U]\in\mathcal P\) centralizing \([Z]\), whether or not either class is an actual word image.
Conversely every \(U\in K[Z]^\times\) commutes with Z, so the exact ambient projective centralizer is \(K[Z]^\times/K^\times\).
All representatives of elements of \(C_\Gamma(q)\) can therefore be chosen in the same commutative field, so
\[
                   C_\Gamma(q)\text{ is abelian for every }q\ne1.             \tag{3}
\]
This checks the projective scalar explicitly; noncommutative lifts cannot simply be treated as commuting before that step.

### Unique powers in the actual group

The accepted [C383 result](../claims/Yin_C_A0383_v1.md#decision-reviewed-class-trace-matching) proves the entire actual \(\Gamma\) torsion-free.
Suppose \(x^m=y^m=q\) with an integer \(m\ge1\).
If q=1, torsion-freeness gives x=y=1.
If q is nontrivial, both x and y belong to its abelian centralizer (3).
Hence
\[
                            (xy^{-1})^m=x^my^{-m}=1,
\]
and torsion-freeness gives x=y.
Thus each positive-integer power map on the actual \(\Gamma\) is injective; in particular square roots and cube roots are unique.
This conclusion concerns equality of arbitrary roots and is distinct from the already retained separation of powers of one fixed element up to conjugacy.
It is not deduced from that older statement alone.
Negative nonzero powers reduce to positive powers by inversion; no injectivity at exponent zero is asserted.

Unique square roots exclude a collision \(u^2=s^2\) for distinct labels u,s.
They do not exclude \(uv=s^2\) with u and v distinct and both different from s.
For example, even inside the actual infinite cyclic subgroup \(\langle c\rangle\), the equality \(c\,c^3=(c^2)^2\) has that latter form.
No order or domain assumption is needed for either observation.

### No diagonal-collision certificate on at most three labels

For one label the only square representation is its diagonal.
For two distinct labels a,b, an alternative representation of \(a^2\) could only be ab, ba or \(b^2\).
Cancellation excludes the first two and unique square roots exclude the last.
Thus no two-label set has all its diagonal squares represented a second time.

Let \(S=\{a,b,c\}\) have three distinct labels, and suppose every diagonal square has a second representation in \(S^2\).
Cancellation excludes any second representation containing that same label as one factor.
Unique square roots exclude a repeated other factor.
Hence each square must be an ordered product of the other two labels.
After interchanging b and c if necessary, take
\[
                       a^2=bc,
             \qquad b^2\in\{ac,ca\},\qquad c^2\in\{ab,ba\}.                \tag{4}
\]
If \(b^2=ca\), then
\[
                        a^3=(a^2)a=bca=b(b^2)=b^3,
\]
contradicting unique cube roots and a distinct from b.
If \(c^2=ab\), then
\[
                        a^3=a(a^2)=abc=(c^2)c=c^3,
\]
with the same contradiction.
The only remaining orientation is
\[
                       a^2=bc,\qquad b^2=ac,\qquad c^2=ba.
\]
Associativity gives, in the indicated order,
\[
 a^2c=(bc)c=b(c^2)=b(ba)=(b^2)a=(ac)a=aca.
\]
Cancelling the left a yields \(ac=ca\).
Therefore
\[
                  a^3=(a^2)a=bca=bac=b(ac)=b(b^2)=b^3,
\]
again contradicting unique cube roots.
This exhausts the possibilities by equations, without a word-ball or orientation search.
Every set of at most three actual labels thus has at least one uniquely represented diagonal square, and successive removals empty it.
The conjugate-mate condition is not needed for this exclusion, so the complete L92 certificate is impossible in this range as well.
The argument uses uniqueness of both squares and cubes; a proof using square-root uniqueness alone would leave the equal-cube branches unsupported.

### The first remaining case and the bounded stopping point

The first remaining cardinality for the L92 certificate is four.
For four distinct labels \(s_1,\ldots,s_4\), uniqueness of squares and cancellation leave exactly the necessary form
\[
             s_i^2=s_{j_i}s_{k_i},\qquad
             j_i\ne k_i,\quad j_i,k_i\ne i                 \tag{5}
\]
for every i, together with actual conjugators furnishing each label's distinct mate.
The conjugacy-class partition of four labels must have sizes four or two plus two.
C383 also forbids an element and its inverse from belonging to one of these same classes.
These are restrictions on a still-unresolved finite configuration, not a proof that (5) has a realization or a universal obstruction to it.
No four-label classification or enumeration was attempted.
A surviving such configuration would still be only a failure of the L92 screening rule, not a square-zero coefficient witness.
The new group-specific information is (3) and unique powers, together with the complete three-label diagonal-collision exclusion; the already known C19 square-zero support bound is not counted as new progress.
The arbitrary-support domain question and the full all-torsion-free-group task remain open.


## Relation to the already covered coefficient question

The complex square-zero exclusion for supports of size at most three is already available in [C19](../claims/Yin_C_A0019_v1.md#decision-cyclic-cosets).
For three distinct labels x,y,z, take the infinite cyclic subgroup \(H=\langle x^{-1}y\rangle\); the two left cosets xH and zH cover them.
C19 gives regular rank greater than one half for every nonzero element on that support.
But \(D^2=0\) implies \(\overline{\operatorname{im}D}\subseteq\ker D\), hence \(r(D)\le1-r(D)\), a contradiction.
One- and two-label cases have a one-coset cover or are included in this argument.
Thus no new support-three coefficient exclusion needs to be registered from the present work.
What remains distinct is the coefficient-free L92 certificate, which can occur in other torsion-free domain groups, as the Klein-bottle control there shows.

The preceding comparison is not an additional premise of the group-theoretic proof and is not counted as a new coefficient-support result.
The ordinary centralizer calculation is reused from the exact division-algebra and splitting arguments in C108/C110, with its degree and separability steps repeated at the general noncentral-element scope needed here.
The projective scalar step and the actual-group unique-power consequence are separate deductions.
No external domain, orderability or unique-root assertion about arbitrary torsion-free groups is used.
All orientation cases for the three-label conclusion are covered by the displayed equations; no native computation or enumeration was run.
The complete new proof is covered by the independent finding selected below.

## Assessment history

### Decision roots-and-collisions-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-02T14:48 |
| status | open |
| reason | The ordinary/projective centralizer distinction, actual-group unique powers and complete three-label diagonal-collision argument are fixed for independent whole-chain review; no such review is yet selected. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | General noncentral ordinary and projective centralizers in the actual division model, abelian nontrivial group centralizers, unique nonzero powers and the complete at-most-three-label unique-diagonal result. |
| argument | [Argument](#argument) | Cubic minimal fields, separable splitting centralizers, elimination of the projective scalar by reduced norm and the rational constant field, torsion-free unique powers, and every three-label product orientation. |
| dependency | [Accepted actual projective model](Yin_C_A0108_v1.md#decision-skew-triangle-model) | Faithfulness for the entire actual Gardam group, center K and the nine-dimensional division algebra; not merely the normalized type-kernel lift. |
| dependency | [Accepted splitting and norm interface](Yin_C_A0110_v1.md#decision-norm-tests) | Specifically the full algebra splitting into three-by-three matrices and reduced characteristic polynomial/norm in the splitting-matrices section; no three-term zero-product test is assumed. |
| dependency | [Accepted torsion and power-conjugacy facts](Yin_C_A0383_v1.md#decision-reviewed-class-trace-matching) | Torsion-freeness of the entire actual group for unique powers, and the separately retained inverse-power nonconjugacy used only to describe the first remaining four-label interface. No nilpotent class-trace premise is needed for assertions 1–3. |

### Decision reviewed-roots-and-collisions

| Field | Value |
| --- | --- |
| date | 2026-12-02T14:56 |
| status | proved |
| reason | Independent whole-proof review verifies ordinary and ambient projective centralizers, unique nonzero powers in the actual group and the complete at-most-three-label diagonal-collision exclusion, with the older coefficient-support result kept separate. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | General noncentral ordinary and projective centralizers in the actual division model, abelian nontrivial group centralizers, unique nonzero powers and the complete at-most-three-label unique-diagonal result. |
| argument | [Argument](#argument) | Cubic minimal fields, separable splitting centralizers, elimination of the projective scalar by reduced norm and the rational constant field, torsion-free unique powers, and every three-label product orientation. |
| dependency | [Accepted actual projective model](Yin_C_A0108_v1.md#decision-skew-triangle-model) | Faithfulness for the entire actual Gardam group, center K and the nine-dimensional division algebra; not merely the normalized type-kernel lift. |
| dependency | [Accepted splitting and norm interface](Yin_C_A0110_v1.md#decision-norm-tests) | Specifically the full algebra splitting into three-by-three matrices and reduced characteristic polynomial/norm in the splitting-matrices section; no three-term zero-product test is assumed. |
| dependency | [Accepted torsion and power-conjugacy facts](Yin_C_A0383_v1.md#decision-reviewed-class-trace-matching) | Torsion-freeness of the entire actual group for unique powers, and the separately retained inverse-power nonconjugacy used only to describe the first remaining four-label interface. No nilpotent class-trace premise is needed for assertions 1–3. |
| review | [Whole independent finding](../audits/reviews/Yin_R_A0330_v1.md#whole-finding) | Entire statement and argument, all direct dependency interfaces, the exact comparisons and every stated remaining limit. |

## Current assessment

[Selected decision](#decision-reviewed-roots-and-collisions)
