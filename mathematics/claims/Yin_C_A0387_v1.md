---
author: Yin
---

# Deciding square-zero Laurent extensions of a fixed transverse support

## Statement

Let \(\Gamma\) be the actual Gardam group with the complete word problem of [C105 v2](Yin_C_A0105_v2.md#statement).
The inputs are a finite word representing \(g\in\Gamma\) and finitely many words representing a set W.
Every coefficient is free to vary in \(\mathbb C\), and zero coefficients are allowed.
There is a terminating algorithm deciding whether some finite Laurent polynomial \(P\in\mathbb C[t,t^{-1}]\), with no degree bound supplied in advance, and scalars \(b_w\in\mathbb C\) satisfy
\[
        0\ne D=P(g)+\sum_{w\in W}b_w w,\qquad D^2=0.       \tag{1}
\]
The algorithm can return a finite exact certificate for either answer.

For \(g\ne1\), membership of each w in \(\langle g\rangle\) is decidable from the same input.
After collecting repeated group labels and absorbing cyclic members into P, take \(W\subseteq\Gamma\setminus\langle g\rangle\).
Let H be the positive computable height of the actual full adjoint representation in the accepted [C386 height theorem](Yin_C_A0386_v1.md#decision-reviewed-height-bounds), and form
\[
 B(W,g)=\bigcup_{\substack{w\in W\\H(g)\mid H(w)}}
              \{-H(w)/H(g),H(w)/H(g)\},
 \qquad S=\{g^n:n\in B(W,g)\}\cup W.
\]
Every solution of (1) has zero collected constant coefficient and is supported in this computable finite set S.
If S is empty the answer is no.
Otherwise write \(S=\{s_1,\ldots,s_N\}\), collect the exact ordered product fibers in \(S^2\), and put
\[
 Q_t(z)=\sum_{s_i s_j=t}z_i z_j,\qquad
 I_j=\left\langle Q_t\ (t\in S^2),\ z_j-1\right\rangle
                       \subseteq\mathbb Q[z_1,\ldots,z_N].
\]
Then (1) holds if and only if at least one of the finitely many ideals \(I_j\) is proper.
A yes-instance has a witness with all coefficients in one number field.
For \(g=1\), the problem reduces to the ordinary finite-support square-zero problem after removing the collected identity coefficient.

For each separately prescribed integer \(r\ge2\), the corresponding question with \(D^r=0\) instead of \(D^2=0\) is also decidable by the same finite-support construction and degree-r coefficient equations.
No bound on an unspecified nilpotence index is asserted.
The algorithm neither decides arbitrary-index nilpotence in the same family nor supplies a stopping rule for the universal assertion over every finite W.
It does not replace nilpotence by the genuine-adjoint cubic equation.

## Argument

### Accepted inputs

The accepted [C386 decision](Yin_C_A0386_v1.md#decision-reviewed-height-bounds) supplies exact height computation, the all-integer power law, and the finite Laurent exponent restriction for actual nilpotents in every fixed normalized family.
The accepted [C383 decision](Yin_C_A0383_v1.md#decision-reviewed-class-trace-matching) supplies torsion-freeness, the nilpotent class-sum condition and the vanishing collected identity coefficient, including the g=1 branch.
The accepted [C105 decision](Yin_C_A0105_v2.md#decision-exact-balls) supplies the terminating complete actual-group normal form, used for equality and all product partitions.
Its bounded unique-product tests are not used.
All polynomial coefficients in the existence equations remain in characteristic zero.

### Deciding the input's cyclic exclusion

Normalize and deduplicate the supplied finite words using C105.
It decides whether g is the identity and whether any element of W is the identity.
For nontrivial g, the identity belongs to \(\langle g\rangle\) and is rejected from W.
For a remaining nonidentity w compute the positive integers H(g), H(w) using C386.
If \(H(w)/H(g)\) is not a positive integer, w cannot be in \(\langle g\rangle\).
Otherwise put \(N=H(w)/H(g)\) and test the two actual word equalities
\[
                       w=g^N,\qquad w=g^{-N}.               \tag{2}
\]
Every possible equality is among these two, by the height formula.
The exact normalizer tests both in finite time, so (2) decides cyclic membership.
Equality requires no solution of the harder conjugacy problem.
Constructing a word for either power is a finite operation for this computed integer N; no complexity bound uniform in N is asserted.

For arbitrary finite W, cyclic members are absorbed into the unknown Laurent polynomial, because its coefficients were unrestricted.
This preserves the family of actual elements D after coefficients of repeated labels are collected.
The condition \(W\cap\langle g\rangle=\varnothing\) is thus a decidable normalization of the input, rather than a non-effective promise.
If g is the identity, the separate elementary case has \(P(g)=P(1)\) scalar; nilpotence forces the collected identity coefficient to zero, leaving only the ordinary finite-support problem on \(W\setminus\{1\}\).
In that branch set \(S=W\setminus\{1\}\) and proceed directly to the product equations (4).
The height division is used only in the nontrivial-g case.

### The finite actual support and its quadratic equations

In the nontrivial-g branch, for the normalized transverse set W compute
\[
 B=B(W,g)=\bigcup_{\substack{w\in W\\H(g)\mid H(w)}}
                  \{-H(w)/H(g),H(w)/H(g)\},
 \qquad S=\{g^n:n\in B\}\cup W.                            \tag{3}
\]
This is a finite set of actual distinct group elements after normal-form collection.
Since H(w)>0, no exponent in B is zero; transverse W contains no identity either.
If (1) holds, C386 gives \(P_0=0\) and \(\operatorname{supp}P\subseteq B\), so \(D\in\mathbb C[S]\).
Conversely every element of \(\mathbb C[S]\) is an element of the original allowed Laurent family.
Thus no exact computation of the true conjugacy-matching set J is needed: the computable superset B suffices for both directions of the existence reduction.
If S is empty, the answer to (1) is no.

Otherwise list \(S=\{s_1,\ldots,s_N\}\) and introduce commuting coefficient variables \(z_1,\ldots,z_N\).
Normalize all \(N^2\) ordered products \(s_i s_j\) in the actual group and partition them by their exact resulting group element t.
For each \(t\in S^2\), define
\[
                    Q_t(z)=\sum_{s_i s_j=t}z_i z_j
                                      \in\mathbb Z[z_1,\ldots,z_N].        \tag{4}
\]
Then the actual complex group-basis identity is
\[
          \left(\sum_i z_i s_i\right)^2=\sum_{t\in S^2}Q_t(z)t.
                                                                    \tag{5}
\]
All ordered pairs are retained, including pairs in opposite order.
When both contribute the same commuting coefficient monomial to one fiber, its integer coefficient is two; it is not cancelled as in characteristic two.
The coefficient field in (1), (4) and (5) remains \(\mathbb C\), despite the characteristic-two representation used to compute heights.
Zeros of some coordinates are allowed, and the set S is a support bound rather than an exact-support requirement.

### Nonzero charts and exact ideal membership

For every j in \(\{1,\ldots,N\}\), form the rational polynomial ideal
\[
 I_j=\left\langle Q_t\ (t\in S^2),\ z_j-1\right\rangle
                           \subseteq\mathbb Q[z_1,\ldots,z_N].       \tag{6}
\]
A nonzero complex solution of all the homogeneous equations Q_t=0 has some \(z_j\ne0\).
Dividing every coordinate by that \(z_j\) puts it in the j-th chart and preserves Q_t=0, because each Q_t has degree two.
Conversely every solution of one chart gives a nonzero D with square zero, since its j-th group coefficient is one and the labels s_i are distinct.
There is no requirement to invert the other coordinates.

The j-th chart has a complex solution if and only if I_j is a proper ideal.
One direction follows by evaluating the rational polynomial ring at a complex solution.
For the other, choose a maximal ideal containing I_j.
The [finite residue-extension form of the Nullstellensatz](../audits/literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) makes its residue field a finite extension of \(\mathbb Q\).
Its coordinate images, followed by any embedding of that number field into \(\mathbb C\), give the desired solution.
In particular, a yes-instance has a witness with algebraic coefficients in one number field; transcendental coefficients do not create an additional existence case.

Therefore the answer to (1) is yes exactly when at least one of the finitely many ideals (6) does not contain one.
A standard terminating exact rational Gröbner-basis or ideal-membership procedure can decide these alternatives.
The certificate enumeration below gives a separate termination argument, so the proof does not rely on an uninspected solver implementation or a bound on Gröbner complexity.
The standard finite polynomial-ideal arithmetic is the same interface used in the [MD26b finite-pattern argument](../audits/literature/MD26b/Yin_U001.md#finite-primes); no numerical optimization or approximate zero test is involved.
No such Gröbner calculation was run in this investigation.

### Finite certificates and a direct termination interpretation

For a no-instance, each chart has a finite rational identity
\[
       1=\sum_{t\in S^2}A_{j,t}(z)Q_t(z)+B_j(z)(z_j-1).    \tag{7}
\]
These identities, together with the actual product partition, certify the negative answer by finite exact arithmetic.
Denominators may be cleared to give an equivalent identity with a nonzero integer on the left.

A positive certificate can use a nonconstant \(f(T)\in\mathbb Q[T]\) and polynomials \(p_i(T)\in\mathbb Q[T]\) satisfying
\[
        f\mid Q_t(p_1,\ldots,p_N)\quad(t\in S^2),
              \qquad f\mid p_j-1                         \tag{8}
\]
for one chart j.
At any complex root \(\alpha\) of f, the values \(z_i=p_i(\alpha)\) solve that chart.
Every yes-instance has such a certificate: a number-field solution from the preceding paragraph can be expressed using a primitive element of that finite characteristic-zero extension.
The standard primitive-element theorem is accepted at its statement scope for finite extensions of the rational field; no new inspection of its original proof is claimed here.
It is used only to express this number-field witness by one algebraic element.
Irreducibility of f need not be checked for verification of (8), since every nonconstant complex polynomial has a root.

This also supplies a direct computability interpretation independent of a complexity estimate for Gröbner bases.
Interleave enumeration of rational polynomial data for (7) for all charts with enumeration of the data in (8) for all charts, increasing finite degree and rational-coefficient bounds.
All proposed certificates are checked by finite rational polynomial arithmetic.
If every chart is improper, finite certificates (7) eventually appear for all of them.
If some chart is proper, a certificate (8) eventually appears for it.
Thus one branch must terminate with the correct answer for every supplied finite input; this enumeration is a proof of decidability and was not executed.

### Reuse and the exact new contribution

The actual-product-fiber equations reuse the mechanism of [C39 v1](../claims/Yin_C_A0039_v1.md#statement) and [C93](../claims/Yin_C_A0093_v1.md#statement).
Polynomial encoding and proper-ideal certificates for already fixed supports are standard, not a new group-algebra obstruction.
C39 treats specified residue points and full-support unit coordinates; neither its p-saturation condition nor inversion of every coordinate is imposed here.
C93's projective bilinear system has two independently chosen nonzero factors.
Its displayed rank criterion cannot simply be substituted for (6): square zero requires the same factor on both sides, so (4) is the restriction to the diagonal with identical variables.
An independent zero product on S and S need not be a square-zero solution in that support span.
For a direct control, in \(\mathbb C[C_2]\) with generator t one has \((1+t)(1-t)=0\), while \((x+yt)^2=0\) gives \(x^2+y^2=2xy=0\) and hence x=y=0.
This torsion-group control distinguishes the two algebraic tests; it is not a counterexample to any torsion-free-group assertion.

The specific additional content supplied by C386 is the computable replacement of the unbounded Laurent axis by B(W,g), and the finite equality test for the input's cyclic exclusion.
It permits a decision for each fixed transverse set without resolving the remaining actual conjugacy questions.
It provides no general practical runtime guarantee.

### Why the conclusion stops at square zero in the fixed family

For every separately fixed integer \(r\ge2\) and nontrivial g, C386 supplies the same finite support S for any nilpotent satisfying \(D^r=0\).
For g=1, C383 still removes the collected identity coefficient and leaves \(S=W\setminus\{1\}\).
The exact ordered r-fold product partition gives homogeneous integer equations of degree r.
Scaling a nonzero solution into a chart \(z_j=1\) preserves these equations, and the same proper-ideal equivalence and certificate enumeration apply.
Thus the existence question is decidable for each prescribed r.
This does not supply a uniform nilpotence-index bound when r is allowed to vary.
The span \(\mathbb C[S]\) need not be closed under multiplication, so its dimension cannot be used as a matrix dimension to invoke Cayley--Hamilton for arbitrary powers of D.
Taking a power of an arbitrary nilpotent can produce a square-zero element, but that power can leave the family \(P(g)+\mathbb C[W]\).
Thus the square-zero decision above does not decide existence of nilpotents of arbitrary index in the same fixed family.

The height restriction also cannot be imposed on every solution of the genuine-adjoint cubic equation.
For nontrivial g, already \(D=g^n\) is normal and satisfies \(\operatorname{ad}_D^3(D^*)=0\) for arbitrarily large positive and negative n, with all transverse coefficients zero.
No uniform Laurent support reduction for that cubic family follows from the nilpotent argument.

Finally, W is fixed and finite in each input to this decision.
Enumerating all finite W gives no stopping rule for a negative assertion over every support of \(\mathbb C[\Gamma]\), still less over every torsion-free group in A0002.
No positive witness, universal domain assertion, or completion of the original Task is claimed.


## Source and computation scope

The direct external algebraic input is the finite residue-extension statement in The26b U002, specifically the inspected official Tag 00FV(1), item 00FW, in the retained 25 November 2026 HTML edition.
It is applied to a maximal ideal of the finite-variable rational polynomial ring containing one proper chart ideal.
The standard primitive-element theorem is used only for the finite number-field certificate representation; no stronger effective bound or new original-proof audit is claimed.
Exact rational polynomial arithmetic verifies the certificates directly.
Gröbner ideal membership is an alternative standard implementation, while the two certificate enumerations supply the stated termination proof without running such a solver.

C39, C93 and the MD26b comparison identify the existing finite-table and ideal-certificate mechanisms; their local saturation, independent-factor rank criteria and shear theorems are not additional premises of this proof.
The finite C2 control above tests only the difference between independent factors and a repeated factor and supplies no torsion-free-group counterexample.
No solver, word search, approximate calculation or new native computation was executed for this candidate.
The substantive new input relative to those finite-support encodings is the accepted effective bound on the formerly unrestricted Laurent axis.

## Assessment history

### Decision square-zero-decision-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-02T12:22 |
| status | open |
| reason | The fixed-family decision statement, complete finite-system equivalence, input normalization, exact certificates, termination argument and prescribed-index limits are fixed for independent whole-chain review; no such review is yet selected. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Decidability and exact certificates for nonzero square-zero elements with unrestricted Laurent degree and supplied finite transverse support, effective normalization, identity-axis branch and the separate prescribed-r conclusion. |
| argument | [Argument](#argument) | Cyclic-membership tests, height support reduction, complete characteristic-zero ordered product equations, nonzero charts, proper-ideal equivalence, both certificate forms, dual enumeration and all stated boundaries. |
| dependency | [Accepted height bounds](Yin_C_A0386_v1.md#decision-reviewed-height-bounds) | Positive computable actual-group height, all-integer power scaling and the complete finite set B(W,g) containing every cyclic exponent of a nilpotent in the normalized family. No actual conjugacy algorithm is assumed. |
| dependency | [Accepted nilpotent class matching](Yin_C_A0383_v1.md#decision-reviewed-class-trace-matching) | Torsion-free actual group and vanishing nilpotent class sums, especially the collected identity coefficient and the empty-transverse case. |
| dependency | [Accepted complete normal form](Yin_C_A0105_v2.md#decision-exact-balls) | Exact equality, input collection and complete finite ordered product partitions for the supplied actual words; no finite-radius unique-product premise. |
| dependency | [Finite residue-extension input](../audits/literature/The26b/Yin_U002.md#the26b-u002) | Exactly the inspected Hilbert Nullstellensatz finite residue-extension statement, Tag 00FV(1)/00FW, for maximal ideals of finite type rational algebras; used to obtain number-field solutions from proper chart ideals. |

### Decision reviewed-fixed-family-decision

| Field | Value |
| --- | --- |
| date | 2026-12-02T12:41 |
| status | proved |
| reason | Independent whole-chain review verifies the complete finite-support equivalence, input normalization, decision and both certificate directions, including each prescribed nilpotence index while keeping the unspecified-index and universal-support questions open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Decidability and exact certificates for nonzero square-zero elements with unrestricted Laurent degree and supplied finite transverse support, effective normalization, identity-axis branch and the separate prescribed-r conclusion. |
| argument | [Argument](#argument) | Cyclic-membership tests, height support reduction, complete characteristic-zero ordered product equations, nonzero charts, proper-ideal equivalence, both certificate forms, dual enumeration and all stated boundaries. |
| dependency | [Accepted height bounds](Yin_C_A0386_v1.md#decision-reviewed-height-bounds) | Positive computable actual-group height, all-integer power scaling and the complete finite set B(W,g) containing every cyclic exponent of a nilpotent in the normalized family. No actual conjugacy algorithm is assumed. |
| dependency | [Accepted nilpotent class matching](Yin_C_A0383_v1.md#decision-reviewed-class-trace-matching) | Torsion-free actual group and vanishing nilpotent class sums, especially the collected identity coefficient and the empty-transverse case. |
| dependency | [Accepted complete normal form](Yin_C_A0105_v2.md#decision-exact-balls) | Exact equality, input collection and complete finite ordered product partitions for the supplied actual words; no finite-radius unique-product premise. |
| dependency | [Finite residue-extension input](../audits/literature/The26b/Yin_U002.md#the26b-u002) | Exactly the inspected Hilbert Nullstellensatz finite residue-extension statement, Tag 00FV(1)/00FW, for maximal ideals of finite type rational algebras; used to obtain number-field solutions from proper chart ideals. |
| review | [Independent whole finding](../audits/reviews/Yin_R_A0323_v1.md#whole-square-zero-finding) | Entire statement and proof, all declared inputs, exact examples or certificate directions, source applicability and original Task boundaries. |

## Current assessment

[Selected decision](#decision-reviewed-fixed-family-decision)
