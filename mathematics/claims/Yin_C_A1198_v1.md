---
author: Yin
---
# Which sets of atoms carry a state on the two rational closures?

Take one bounded selfadjoint operator of infinite spectrum.
Its spectral law gives two quite different sets, the closed support \(K\) and the possibly empty set \(F\) of points of positive mass.
In the division closure the poles away from \(F\) are allowed.
The regular closure also allows a pole at an atom if its value there is separately specified.
The distinction determines which subsets of \(F\) can be the positive weights of a state, whether a state can be faithful and whether all states extend.

I developed these tests for Yin on 22 December 2026 UTC for [the problem of distinguishing the two closures](../tasks/Yin_T_A0003_v3.md#contract) by the [marked quadratic spectrum](Yin_C_A1186_v2.md#bilateral-valuations-and-the-spectrum).
A delegated strategy researcher proposed the inverse moment test on a cyclic group.
I give the classification by the set of atoms, including the topology of restriction and the obstruction at a set without isolated points.

## Statement

### Algebras and states

Let \(x=x^*\) in a von Neumann algebra \(\mathcal M\) with faithful normal tracial state.
Suppose the spectrum \(K\subset\mathbb R\) is infinite.
Write \(\mu\) for the trace spectral law and
\[
             F=\{a:\mu(\{a\})>0\},\qquad
             p_a=\mathbf1_{\{a\}}(x)\quad(a\in F).
\]
Use the actual division and regular closures \(D,R\) of \(\mathbb C[x]\) in \(L^0(\mathcal M)\).
Write \(B_D=D\cap\mathcal M,\ B_R=R\cap\mathcal M\).
The algebras have the following descriptions as functions of \(x\), equalities being taken almost everywhere.

* \(D\) consists of the rational functions with no poles on \(F\).
* \(R\) consists of rational functions with arbitrary changes on a finite subset of \(F\), including assignments at all their poles in \(F\).
* \(B_D\) consists of the rational functions with no poles on \(K\).
* \(B_R\) consists of the functions in \(R\) whose rational part has poles on \(K\) only at **isolated points of \(K\)**.

An algebraic state on \(D\) or on \(R\) is integration against a probability \((w_b)_{b\in F}\) on \(F\).
For \(a\in\mathbb R,\ k\ge1\) integral put
\[
          M_{a,k}(w)=\sum_{\substack{b\in F\\ b\ne a}}
                              w_b|b-a|^{-2k}.
\]
The complete tests are
\[
  \boxed{\quad
     \begin{array}{ll}
       D:& M_{a,k}(w)<\infty\quad(a\notin F,\ k\ge1),\\
       R:& M_{a,k}(w)<\infty\quad(a\in\mathbb R,\ k\ge1).
     \end{array}\quad}                                              \tag{1}
\]
Every such state determines exactly one quadratic bilateral valuation, with the pointwise topology given by the values of the state.
The action of that state is bounded on each algebra element exactly when every allowed scalar function is bounded on its positive-weight set.

### Existence, faithfulness and extension

For either \(D\) or \(R\), a nonempty \(T\subseteq F\) occurs as the **set of points with positive weight** if and only if it is scattered in the following sense.
Every nonempty subset of \(T\) has an isolated point in its own relative topology.
This is a property of the set itself, without taking its closure.

Consequently the following assertions hold.

1. Both state spaces are empty if \(F=\varnothing\).
   Otherwise both are nonempty.
   There is a faithful state on \(D\) exactly when \(F\) is infinite.
   There is a faithful state on \(R\) exactly when \(F\) is infinite and scattered.
2. Restriction from \(R\) to \(D\) is injective with image a dense face on states and on quadratic bilateral valuations.
   It is onto exactly when \(F\) is discrete in its relative topology, and then it is a homeomorphism.
   If \(F\) is not discrete the inverse on the image is not continuous.
3. For the [binary lamplighter contraction \(H\) of C177](Yin_C_A0177_v1.md#statement) take \(x\) to be its restriction to the spectral corner \(0<H<1\), with the normalized trace.
   These two algebras are exactly the spectral functions in that corner obtained by restricting spectral functions of \(H\) in the respective group closures.
   Their states separate elements in both cases.
   Only the smaller algebra of spectral functions has a faithful state.

For example, take a probability with positive weights precisely at \(1/n,\ n\ge1\), and no other mass.
Both closures have faithful states and their marked spectra are identified homeomorphically by restriction, but \(D\ne R\).
All the group examples in this statement concern the indicated commutative subalgebras, without claiming extension of their states to the group closures.

## Argument

### Rational functions and the bounded parts

The support of \(\mu\) is \(K\) by faithfulness and continuous spectral calculus.
A nonzero polynomial has only finitely many zeros, so cannot vanish on this support.
An affiliated scalar function has a two-sided inverse if and only if it is nonzero almost everywhere.
This gives the description of \(D\) by reducing fractions, since denominator factors vanishing at atoms are excluded from ordinary inversions.
The proposed \(R\) is a star subalgebra and closed under relative inverses by finite exceptional sets and the ordinary rational inverse away from the zero set.
This includes the case of a zero rational part by taking the relative inverse of the finite correction.
Conversely all \(p_a\) belong to \(R\) by taking the relative inverse of \(x-a\), so the relative inverse of a polynomial denominator and finite corrections realize every stated function.

A pole at a nonisolated point of \(K\) prevents essential boundedness even after changing finitely many atoms.
Indeed every sufficiently small punctured neighborhood contains a support point outside the finite list and a neighborhood of positive measure around that point on which the modulus is large.
Every isolated point of \(K\) is an atom.
These facts give the descriptions of the bounded parts.
Notice that \(R\ne D\) as soon as \(F\ne\varnothing\), since a rational function zero off a single atom would have to vanish identically as a rational function on the infinite support.

### Why a state is concentrated on atoms

By [C1194](Yin_C_A1194_v1.md#decision-reviewed-extension-from-the-bounded-part), the bounded parts act contractively in the GNS construction, and the states of the full algebras are in affine homeomorphic correspondence with their quadratic bilateral valuations.
For clarity we describe the state directly.
On the polynomial algebra the cyclic vector has a probability law \(\nu\) on \(K\) for the bounded selfadjoint image \(T\) of \(x\).
Write \(\Omega\) for that vector.

For \(a\notin F\) the inverse of \(x-a\) exists in \(D\).
In an extending state \(\Omega=(T-a)\eta_a\) on the GNS space, for some \(\eta_a\).
Then
\[
                       \nu((a-r,a+r))\le r^2\|\eta_a\|^2
                                    \qquad(r>0).
\]
On the compact interval containing \(K\), centers with \(\|\eta_a\|^2\le n\) can be covered by \(O(1/r)\) such intervals using a partition of mesh less than \(r\).
The total bound tends to zero, so these centers form an outer null set.
The countable union in \(n\) proves \(\nu(\mathbb R\setminus F)=0\).

For each \(a\notin F\), \(T-a\) has dense range because its image contains the cyclic algebraic domain.
It is injective by selfadjointness.
Its inverse acts on that domain by the actual spectral reciprocal, by uniqueness.
For \(a\in F\) in the \(R\) case let \(Y\) denote the action of \((x-a)^\dagger\).
The image of \(p_a\) is a selfadjoint idempotent on the cyclic domain, thus extends to a projection.
Its range lies in \(\ker(T-a)\).
The complementary projection agrees on the domain with \((T-a)Y\), hence has range in the closure of \(\operatorname{Ran}(T-a)\).
This forces the image of \(p_a\) to be the spectral projection at \(a\), and \(Y\) to act as the actual reciprocal off that kernel since \(p_a(x-a)^\dagger=0\).

Nonreal poles pose no problem by the bounded resolvent.
All indicated algebra generators and their products therefore act on the cyclic domain by spectral functions of \(T\), by spectral calculus on their common invariant domain.
The cyclic space identifies with \(L^2(\nu)\), since polynomial vectors are dense for a compactly supported law and the other vectors are functions of \(T\) on \(\Omega\).
This gives the bounded action criterion and necessity of (1) by taking powers of the reciprocals.
Conversely partial fractions show that (1) makes every permitted function square integrable.
Integration against these weights gives a well-defined state since each point of \(F\) has positive original mass.
This proves the classification.

### Possible positive weights

Suppose \(T=\{b:w_b>0\}\) has a nonempty subset \(T_0\) with no isolated points.
Its closure \(L\) is compact with no isolated points.
For every \(n\ge1\) the relatively open subset
\[
             \bigcup_{b\in T_0}\{a\in L:|a-b|<\sqrt{w_b/n}\}
\]
is dense in \(L\).
The complements in \(L\) of each individual point of \(F\) are also open dense.
There is a point in the intersection of these countably many sets, since \(F\) is countable.
Indeed one can take successive nonempty relatively open balls with nested closures inside the next required sets, with radii tending to zero, and use compactness.
At the resulting \(a\notin F\) a term of \(M_{a,1}\) exceeds \(n\) for each \(n\), contradicting even the test for \(D\).

Conversely enumerate an infinite scattered set \(T=\{b_1,b_2,\ldots\}\).
Successively remove isolated points, taking intersections of the remaining sets at limit ordinals.
At every nonempty stage at least one point is removed.
This exhausts the set at a countable stage, since otherwise distinct removed points would inject all countable ordinals into \(T\).
Write \(\alpha_j\) for the removal stage of \(b_j\).
Choose \(0<r_j\le1\) so that the open interval of radius \(r_j\) about \(b_j\) meets no other point whose stage is at least \(\alpha_j\).
Put \(\rho_j=\min(r_j/2,1/j)\).

Every real \(a\) lies in at most finitely many of the open intervals of radii \(\rho_j\).
Otherwise their distinct centers along a subsequence tend to \(a\).
After any chosen member, a sufficiently late center is within the original radius \(r_j\) of that member and hence has strictly smaller stage.
This would give an infinite strictly decreasing sequence of ordinals.
Now give \(b_j\) weight proportional to \(2^{-j}\rho_j^{2j}\).
At each \(a\) and fixed \(k\), for all sufficiently large \(j\) the distance from \(b_j\) is at least \(\rho_j\), and the corresponding term of \(M_{a,k}\) is bounded by a fixed multiple of \(2^{-j}\).
The finitely many other terms cause no problem since a zero distance is omitted.
This proves (1) even for \(R\).
On finite nonempty sets any positive weights work.

Every infinite bounded subset of the real line contains an infinite relatively discrete subset, by taking a sequence of distinct points converging strictly from one side to an accumulation point.
A state is faithful on \(D\) precisely when its positive-weight set is infinite, by the zero sets of rational functions.
For faithfulness on \(R\) this condition is still necessary, and one needs positive weight at every \(p_a\).
These two requirements suffice since the rational part of a function vanishing on infinitely many points outside its finite exceptions must be zero.
This proves the faithfulness statements.

### The restriction map

The image is a face by the extra nonnegative moment tests.
Restriction is injective because the law was already fixed by the polynomial algebra.
Renormalized truncations of a probability to increasing nonempty finite parts of its positive-weight set converge on every integrable function.
This gives density.

If \(F\) is discrete each \(a\in F\) is at positive distance from \(F\setminus\{a\}\), so all the extra moment conditions are automatic.
The additional functions \(p_a\) and \(((x-a)^\dagger)^k\) restrict on \(F\) to functions extending continuously to the compact set \(\overline F\).
Convergence of the restricted states gives convergence on continuous functions there by polynomial approximation.
Every function in \(R\) is a sum of a member of \(D\) and a finite linear combination of these additional functions, by partial fractions.
Hence the inverse on the image is continuous.

If some \(a\in F\) is not isolated in \(F\), choose distinct \(b_j\ne a\) in \(F\) tending to \(a\) with \(|b_j-a|\le2^{-j}\).
Weights on the \(b_j\) proportional to \(|b_j-a|^2\) obey the \(D\) conditions since every point outside \(F\) is separated from this convergent sequence.
They violate \(M_{a,1}<\infty\).
Moreover the point states at \(b_j\) converge to that at \(a\) on \(D\), by continuity of each rational function at \(a\).
Their extensions fail convergence on \(p_a\).

For the lamplighter \(H\), [C177](Yin_C_A0177_v1.md#decision-spectral-atoms) gives \(K=[0,1]\) and \(F=\mathbb Q\cap[0,1]\).
The [two rationality tests of C178](Yin_C_A0178_v1.md#decision-spectral-functions) on the group closures allow arbitrary endpoint values even for the group division closure.
Thus to compare with the one-variable algebras we must first remove the two endpoints.
On the resulting corner the set of atoms is \(\mathbb Q\cap(0,1)\), and \(K\) is unchanged.
The two tests of C178 now agree exactly with the descriptions of \(D,R\).
The interior atom set is infinite and has no isolated points, so the two faithfulness conclusions follow.
In both algebras the point states already separate elements because the law is purely atomic.
Restoring the endpoints adds two scalar summands to each algebra of spectral functions in the group closures.

## Current assessment

[Selected decision](#decision-reviewed-scattered-weights)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T01:49 |
| status | open |
| reason | I submit the classification of the marked spectrum in one variable, including the condition on positive-weight sets, faithfulness, topology and the interior spectral corner of the lamplighter. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Descriptions of all four algebras, states, sets of positive weights, faithfulness and the restriction map. |
| argument | [Argument](#argument) | Pole tests, removal of isolated points, topological assertions and interpretation on the interior corner. |
| dependency | [C1194](Yin_C_A1194_v1.md#decision-reviewed-extension-from-the-bounded-part) | Contractivity on the bounded part and identification with the bilateral spectrum without a bounded action assumption on the full algebra. |
| dependency | [C177](Yin_C_A0177_v1.md#decision-spectral-atoms) | Exact spectrum and law of the cell contraction. |
| dependency | [C178](Yin_C_A0178_v1.md#decision-spectral-functions) | Full group rationality tests for spectral functions, including the independent endpoints. |

### Decision reviewed-scattered-weights

| Field | Value |
| --- | --- |
| date | 2026-12-22T01:55 |
| status | proved |
| reason | Every state concentrates its law on the original atoms. The interval construction gives all scattered positive-weight sets, and a sequence converging to another atom detects failure of extension. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Descriptions of all four algebras, states, sets of positive weights, faithfulness and the restriction map. |
| argument | [Argument](#argument) | Pole tests, removal of isolated points, topological assertions and interpretation on the interior corner. |
| dependency | [C1194](Yin_C_A1194_v1.md#decision-reviewed-extension-from-the-bounded-part) | Contractivity on the bounded part and identification with the bilateral spectrum without a bounded action assumption on the full algebra. |
| dependency | [C177](Yin_C_A0177_v1.md#decision-spectral-atoms) | Exact spectrum and law of the cell contraction. |
| dependency | [C178](Yin_C_A0178_v1.md#decision-spectral-functions) | Full group rationality tests for spectral functions, including the independent endpoints. |
| review | [R1149](../audits/reviews/Yin_R_A1149_v1.md#finding) | All stated algebra and state classifications, the topology and the interior spectral corner, with the three direct inputs. |
