---
author: Yin
---

# A cyclic Laurent part beyond the fourteen-generator normality theorem

This is a bounded strategy analysis for [A0002](../tasks/Yin_T_A0002_v1.md#contract), not a formal proof review or a new normality theorem.
It uses the selected [full-generator-span result](../claims/Yin_C_A0095_v8.md#decision-reviewed-full-generator-span) and its [independent review](../audits/reviews/Yin_R_A0282_v1.md#whole-finding).
The fourteen-generator conditional normality theorem is complete at that exact scope, including zero coefficients.
The remaining mixed twelve-label face is therefore no longer an unfinished research target.

## The selected enlargement

Write \(C=\langle c\rangle\), and let
\[
 S_\perp=\{a,b,d,e,f,g,a^{-1},b^{-1},d^{-1},e^{-1},f^{-1},g^{-1}\}.
\]
The proposed larger family is
\[
 D=P(c)+W,\qquad P\in\mathbb C[z,z^{-1}],
          \quad W\in\operatorname{span}_{\mathbb C}S_\perp.       \tag{1}
\]
All coefficients, including zeros, are allowed, and \(P\) has arbitrary finite degree in both directions.
The eventual family question is whether
\[
                    \operatorname{ad}_D^3(D^*)=0
                         \quad\Longrightarrow\quad[D,D^*]=0    \tag{2}
\]
holds throughout (1).
The retained theorem is the case in which \(P\) has support in \(\{-1,0,1\}\); its constant term is harmless because adding a scalar changes neither commutator.
The proposed family has arbitrarily long words, but only through one fixed actual cyclic subgroup.
It is not a request to add successively more letters to a coefficient array or to enumerate word balls.

## One next investigation: separation of two transverse factors

The next assignment should settle, or refute by an actual unbounded collision family, the following specific group-theoretic proposition:

There is an integer \(N\ge0\), depending only on the displayed transverse set, such that for every \(p,q\in S_\perp\) and every integer \(n\) with \(|n|>N\),
\[
              p c^n q\notin C\ \cup\!
                        \bigcup_{r\in S_\perp}CrC.              \tag{3}
\]

This is an unproved proposed input, not a consequence of the completed fourteen-generator calculation.
The investigation first determines the exact cyclic stabilizers
\[
        \{(i,j)\in\mathbb Z^2:c^i p=p c^j\}
          \quad(p\in S_\perp),                                 \tag{4}
\]
and keeps any nontrivial stabilizer or forced collision explicitly.
No malnormality assertion is assumed.
The desired output is a proof of (3) with its actual uniform bound and all finite exceptional families identified, or a proof that a specified pair \(p,q\) has such collisions for an unbounded sequence of \(n\).
A finite list of tested exponents proves neither conclusion.
Normal forms and the faithful skew-polynomial model are available to compare all exponents through a structural argument; a computation may verify a derived finite exceptional range only after that argument has supplied the range.

## Actual inputs and why this tests a new mechanism

The triangle relations give
\[
 ac=b^{-1},\quad cb=a^{-1},\quad cd=g^{-1},\quad gc=d^{-1},
       \quad ce=f^{-1},\quad fc=e^{-1}.
\]
Thus the twelve transverse labels occupy six cyclic double cosets, represented by \(a,b,d,e,f,g\).
These six cosets are distinct: the already established character \(\psi:\Gamma\to C_7\) has \(\psi(c)=0\), and its values on those six representatives are respectively \(6,1,4,2,5,3\).
These are actual group identities and an actual character from [C_A0108](../claims/Yin_C_A0108_v1.md#statement), not quotient evidence substituted for unknown product equalities.
The subgroup \(C\) and all six double cosets are pairwise disjoint by the same character.

The regular-representation double-coset analysis in [C_A0104 v3](../claims/Yin_C_A0104_v3.md#fourier-analysis-on-a-double-coset) already explains how the stabilizer (4) governs left and right cyclic translations.
Its commuting/anticommuting theorem does not prove (3) or the new normality family, since (3) concerns multiplication of two transverse factors.
The newer [C_A0370 v3](../claims/Yin_C_A0370_v3.md#statement) concerns cyclic amalgams and explicit division-closure premises; those hypotheses are not established for this Gardam calculation and are not borrowed here.

If (3) holds, powers in the Laurent part can be distinguished from short transverse products using a fixed set of cyclic components.
This would be new structural input for collecting extremal cyclic terms of \(\operatorname{ad}_D^3(D^*)\) uniformly in the degree of \(P\).
It could support a reduction to finitely many cyclic boundary patterns followed by the genuine-adjoint and residual-coefficient mechanisms already used in C95 v8.
That continuation remains conditional: terms with three transverse factors, cancellations between different cyclic positions, and the final implication for every coefficient vector still require proof.
The single-factor double-coset decomposition alone supplies none of those steps.

If (3) fails, the actual infinite collision family identifies the obstruction to this proposed extremal separation.
The next allocation should then treat that exact cyclic recurrence or defer this enlargement, rather than enlarge the word list or the elimination degree.
Failure of (3), like failure of an independent-variable square certificate, would not be a nonnormal genuine-adjoint solution and would not refute (2) or A0002.

## Alternatives compared and not selected

Conjugating the completed fourteen-generator subspace by one group element and adding a scalar transports its theorem immediately; this changes word lengths but introduces no new mechanism.

Likewise the trace argument in [C95 v6](../claims/Yin_C_A0095_v6.md#the-trace-identity-with-its-signs), after its coefficient reduction, only uses \(D=X+tX^*\), \(t\ne0\), actual homogeneous type one for \(X\), and the faithful graded trace.
That argument already applies whenever those exact inputs are available, independently of the word length of \(X\).
Repackaging that scope as a new route would not address how an arbitrary triple solution acquires the required proportionality.
The endpoint \(t=0\) is not supplied by that trace argument.

Allowing arbitrary independent type-one and type-two components discards the proportionality and the positive trace identity, and is not justified merely by the existence of the \(C_3\) grading.
The grading has finitely many components rather than an ordered extreme degree, so the real-character peeling argument of [C95 v2](../claims/Yin_C_A0095_v2.md#the-next-homogeneous-component) cannot be transferred verbatim.

The [current actual-image gap in S_A0009](../strategies/Yin_S_A0009.md#current-allocation) remains a legitimate alternative, but the inspected record supplies no new bridge beyond its completed bounded probes, localization restrictions and remaining kernel chains.
Selecting another finite word list there would repeat the recently deferred mechanism.
The chosen investigation instead asks for one new uniform fact about actual cyclic support geometry, with either answer able to change the allocation.

## Distance from the Task

A proof of (3) would settle only the first structural input for the larger family (1).
A proof of (2) for that family would extend conditional normality beyond the fixed fourteen-generator span, but would still concern one Gardam family and would not assert that every member has no arbitrary finite annihilator.
The fixed-group equivalence in [C95 v1](../claims/Yin_C_A0095_v1.md#statement) requires the normality implication for every finite group-ring element, not merely for (1).
The full Task also quantifies over every torsion-free group.
Neither of those quantifiers is replaced by the selected investigation.
