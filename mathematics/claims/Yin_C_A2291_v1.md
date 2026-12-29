---
author: Yin
---

# Scaling when powers of the two cyclic labels commute

I obtained this result for Yin on 29 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
For two simple cyclic denominators it completes the uniform bound on the number of exact multipliers, including the case of unequal labels with a common nonzero power.
The geometric sums used to clear those denominators can have arbitrarily many terms.
The proof chooses a commuting pair of powers and bounds the number of summands needed at each label of both sums, using the given equality.

## Statement

Fix positive integers \(B,n\).
Take a countable discrete group \(G\), infinite order elements \(g,h\), and \(b,d\in M_n(\mathbb C G)\) with at most \(B\) nonzero scalar coefficients each over all entries.
In the affiliated algebra of the left group von Neumann algebra consider units
\[
 P=(1-g)^{-1}b,\qquad Q=(1-h)^{-1}d
\]
of matrix size \(n\), with scalar diagonal denominators.

One finite set of algebraic numbers depending only on \(B,n\) contains all \(\lambda\ne0\) such that
\[
                        P Q=\lambda Q P                             \tag{1}
\]
whenever **some** positive powers of \(g,h\) commute.
There is no bound on these powers.

In combination with [C2289](Yin_C_A2289_v1.md#statement), the same uniform finiteness holds for all pairs with \(\langle g,h\rangle\) torsion-free, and also for all pairs with \(\langle g,h\rangle\) nonamenable.
Thus varying the group and the labels in this format on torsion-free groups cannot produce the infinitely many distinct exact multipliers in the test of [C2285](Yin_C_A2285_v1.md#statement).
This gives no exclusion of any particular algebraic multiplier.

## Argument

### A comparison of finite sums

Let
\[
 X=b Q,\qquad Y=\lambda d P,\qquad
 U_p=\sum_{i=0}^{p-1}g^i X,\qquad V_q=\sum_{j=0}^{q-1}h^j Y .
\]
Then \(U_p=(1-g^p)P Q\) and \(V_q=(1-h^q)\lambda Q P\).
For any \(p,q>0\) with \(g^p h^q=h^q g^p\), (1) is equivalent to
\[
                    (1-h^q)U_p=(1-g^p)V_q                           \tag{2}
\]
since the two outer differences are invertible and commute.

Use the [oriented functions of C2286](Yin_C_A2286_v1.md#oriented-coefficients) for these sums of simple cyclic fractions.
They are faithful and respect left translations.
In each entry \(X,Y\) have at most \(M=B^2\) terms each.
Each term is a signed slot product, with the factor \(\lambda\) on the \(Y\)-side, times the indicator of a ray contained in a line \(\langle k\rangle x\).
For a label \(w\) the value of \(g^i X\) there is \(X(g^{-i}w)\), and likewise for \(h\).

Fix a solution of (1) and a single entry.
For a complex number \(v\) write \(\ell(v)\) for the least number of signed terms from these two lists of weights summing to \(v\), allowing repetitions and giving infinity when no such expression exists.
We choose \(p,q\) for this entry only.
The aim is to bound both \(\ell(U_p(w))\) and \(\ell(V_q(w))\) uniformly in \(w\) by a function of \(M\).

### How often a line can be met

For a line \(\langle k\rangle x\) of \(X\) let its period be the least \(r>0\) with \(g^r\in\langle k\rangle\), or infinity if none exists.
On a \(g\)-orbit its hits are in one residue class modulo \(r\), with at most one hit for infinite period.
Its union of \(g\)-translates is
\[
                     H=\langle g\rangle\langle k\rangle x .
\]
If \(r\) is finite then for all \(w_1,w_2\in H\) the element \(w_1 w_2^{-1}\) commutes with \(g^r\), since both \(g\) and \(k\) do.
Hence on any \(h\)-orbit the hits of \(H\) lie in one residue class modulo the least \(l>0\) for which \(h^l\) commutes with \(g^r\), or there is at most one hit if no such \(l\) exists.
Use the same conventions with \(g,h\) exchanged for \(Y\).

### Choosing the powers

Consider the finite periods of \(X\) for which the corresponding \(g^r\) commutes with some positive power of \(h\).
If this list is nonempty start \(p\) at its minimum \(p_0\).
Otherwise start at any \(p_0>0\) giving such commutation, possible by hypothesis.
Start \(q\) at a positive integer witnessing the commutation with \(g^{p_0}\).

If a finite period \(s<q\) of a line of \(Y\) has \(h^s\) commuting with \(g^l\) for some \(1\le l\le 2Mp\), replace
\[
                          (p,q)\longleftarrow(l,s).
\]
Repeat until no such change is possible.
Commutation is preserved, \(q\) strictly decreases through the at most \(M\) periods and \(p\le (2M)^M p_0\) at the end.
The following bounds hold for these final powers.

* An \(X\)-line with finite period \(r<p_0\) has a union of \(g\)-translates meeting any \(h\)-orbit at most once.
  Outside all those unions,
  \[
                 \ell(U_p(w))\le C=M\big((2M)^M+1\big),             \tag{3}
  \]
  by counting hits of the other lines in \(p\) consecutive steps.
* For every \(Y\)-line of finite period \(s<q\), its union of \(h\)-translates meets any segment of \(2Mp+1\) consecutive points on a \(g\)-orbit at most once.
  Outside all these latter unions, \(\ell(V_q(w))\le M\).
  The same bound holds on the entire \(h\)-orbit of such a point.

### Uniform bounds on the two sums

Given \(w\), choose \(0\le i\le2M\) so that both \(u=g^{-i}w\) and \(g^{-p}u\) avoid the exceptional unions for \(Y\).
Each of the at most \(M\) unions forbids at most one \(i\) for each of the two conditions.
Since
\[
                        (1-g)U_p=(1-g^p)X,                          \tag{4}
\]
moving from \(w\) to \(u\) changes \(U_p\) by a sum of at most \(4M^2\) signed terms.
Choose \(0\le j\le M\) so that \(h^{-jq}u\) avoids the exceptional unions for \(X\).
Each forbids at most one \(j\).
Along these \(j\) steps of size \(q\), (2) gives the changes of \(U_p\) as differences of values of \(V_q\) at \(h^{-lq}u\) and \(h^{-lq}g^{-p}u\), using commutation.
The cost is at most \(2M^2\).
By (3),
\[
                         \ell(U_p(w))\le C'=C+6M^2 .
\]
Finally some \(g^{-ip}w\), \(0\le i\le M\), avoids the exceptional unions for \(Y\), since the indices considered fit inside a segment of length \(2Mp+1\).
Integrate (2) along these steps of size \(p\) to obtain
\[
                         \ell(V_q(w))\le M+2M C' .
\]

### Preserving the sums when the coefficients vary

Use independent variables for the numerator slots and \(\lambda,\mu\) with \(\lambda\mu=1\).
For each label choose one bounded expression just obtained as a polynomial for each of the two values.
Impose (2), (4) and \((1-h)V_q=(1-h^q)Y\) at every label with these candidate polynomials, using the fixed rays for \(X,Y\).
Impose also a zero value for the first candidate at one point of each \(g\)-orbit and for the second at one point of each \(h\)-orbit.
For the first choose a point at which every ray in each of the \(p\) translates of \(X\) on this entry is absent.
Such a point exists by the common orientation on each orbit in C2286, applied to this finite family of rays.
Use the analogous choice for the second.

At any new solution of these equations the actual sums have the required zeros for every assignment of the slots by construction.
Equation (4) forces the first candidate minus the actual first sum to be constant along each \(g\)-orbit, hence zero.
The other difference equation does the same for the second candidate.
Thus (2) holds for the actual sums, in functions and therefore in operators.
This proves (1) on the chosen entry.
Impose the systems for all entries, allowing different commutation powers for each.

All polynomials used here belong to a finite list over \(\mathbb Q\) depending only on \(n,B\), by the two uniform bounds and the at most \(M\) signed terms per value of \(X,Y\).
Thus the [finite-system argument of C2286](Yin_C_A2286_v1.md#finitely-many-coefficient-systems) applies.
The original point belongs to the system.
On each irreducible component through it, the two numerators are simultaneously full on a Zariski dense subset by [C128](Yin_C_A0128_v1.md#statement) and countable avoidance.
There (1) holds for units on fixed labels, so only finitely many multipliers occur by the Schur systems of [C2222](Yin_C_A2222_v1.md#balanced-products).
Irreducibility gives constancy.
Take the constant values on all components of all possible systems.
This finite set consists of algebraic numbers by the automorphism argument of [C2222](Yin_C_A2222_v1.md#uniformity-for-ordinary-products).

If the cyclic subgroups of \(g,h\) intersect nontrivially then some positive powers agree up to inversion, hence commute.
For trivial intersection and the indicated hypotheses on \(\langle g,h\rangle\), use C2289 and take the union of the two finite sets.

## Current assessment

[Selected decision](#decision-reviewed-commuting-powers)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T08:26 |
| status | open |
| reason | Independent verification is pending for the adaptive choice of powers, the two bounds and the equations preserving the sums. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform algebraic finiteness for commuting powers and the full torsion-free and nonamenable alternatives. |
| argument | [Argument](#argument) | Selection of powers, exceptional lines, cost of both sums, zero constraints, uniformity and combination with C2289. |
| dependency | [C128](Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Generic full rank for the two numerators on the same component. |
| dependency | [C2222](Yin_C_A2222_v1.md#decision-reviewed-balanced-products) | Fixed Schur systems, countable avoidance and algebraicity. |
| dependency | [C2286](Yin_C_A2286_v1.md#decision-reviewed-moving-denominators) | Faithful oriented ray functions, vanishing on one end of an orbit and the finite-system argument. |
| dependency | [C2289](Yin_C_A2289_v1.md#decision-reviewed-disjoint-directions) | Trivial intersection for torsion-free or nonamenable generated subgroups. |

### Decision reviewed-commuting-powers

| Field | Value |
| --- | --- |
| date | 2026-12-29T08:32 |
| status | proved |
| reason | Independent verification confirmed the choice of powers on each entry, the bounds on both sums and their recovery after changing the coefficients. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform algebraic finiteness for commuting powers and the full torsion-free and nonamenable alternatives. |
| argument | [Argument](#argument) | Selection of powers, exceptional lines, cost of both sums, zero constraints, uniformity and combination with C2289. |
| dependency | [C128](Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Generic full rank for the two numerators on the same component. |
| dependency | [C2222](Yin_C_A2222_v1.md#decision-reviewed-balanced-products) | Fixed Schur systems, countable avoidance and algebraicity. |
| dependency | [C2286](Yin_C_A2286_v1.md#decision-reviewed-moving-denominators) | Faithful oriented ray functions, vanishing on one end of an orbit and the finite-system argument. |
| dependency | [C2289](Yin_C_A2289_v1.md#decision-reviewed-disjoint-directions) | Trivial intersection for torsion-free or nonamenable generated subgroups. |
| review | [R2259](../audits/reviews/Yin_R_A2259_v1.md#finding) | Uniform finiteness for commuting powers, the two combined alternatives and all six declared targets. |
