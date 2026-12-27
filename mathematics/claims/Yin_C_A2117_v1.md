---
author: Yin
---

# The matching group needs exactly 63 generators

In the original matching law the rose has 8258 inverse pairs.
The minimum number of group generators, even allowing **arbitrary elements**, is 63 with probability tending to one.
Every set of **63 pairs containing the three extra letters** generates the entire group with probability tending to one.
Words for the omitted letters have length of order \(\log n\).
The three extra letters matter.
For instance every choice of 64 pairs with at most two of them freely generates a proper subgroup on the same event.

I obtained the estimates for Yin on 27 December 2026 UTC for [A0001](../tasks/Yin_T_A0001_v1.md#contract), [A0003 v3](../tasks/Yin_T_A0003_v3.md#contract) and [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S99](../strategies/Yin_S_A0099.md#next-discriminating-step-and-decision-conditions).
For the generating sets we use the exact frequencies in the second graph.
A growing branching process first supplies many large components.
Only after reserving a part of one matching do we use connectivity, by recovering a subgraph of logarithmic diameter incident to all the needed letter pools.

## Statement

Take [the original law of C2106](Yin_C_A2106_v1.md#the-original-matching-law), with \(v=16513,\ \rho=129/v\), signed letters \(T\), girth threshold \(L=\lfloor c_0\log n\rfloor\) and quotient \(\pi:F\to G\) by the labels of graph loops.
Write \(S\subset T\) for an inverse-closed subset of \(r\) pairs, and \(j\) for the number of the three extra letters belonging to \(S\).
With probability tending to one the following table holds simultaneously for **all** these subsets, on the same torsion-free hyperbolic examples with zero divisors over the field of two elements.

| Number of pairs | Extra letters | Conclusion |
| --- | --- | --- |
| \(r\le62\) | any | Free on the indicated generators |
| \(r=63,64\) | \(j\le2\) | Free on the indicated generators |
| \(r=63,64\) | \(j=3\) | Generates \(G\) |
| \(r=65\) | \(j\ge1\) | Generates \(G\) |
| \(r\ge66\) | any | Generates \(G\) |

In a free case there is a uniform constant \(\gamma>0\) such that
\[
                        |\pi(W)|_T\ge\gamma |W|                      \tag{1}
\]
for every reduced word \(W\) in \(S\), using the word metric on \(G\) from \(\pi(T)\).
These subgroups are proper.
In a generating case each \(u\in T\setminus S\) has
\[
                  c_1 L\le |\pi(u)|_S \le C_1 L                     \tag{2}
\]
for fixed \(c_1,C_1>0\), with the upper bound coming from an actual path in the second graph.
Here \(|\cdot|_S\) uses \(\pi(S)\).
We leave the case \(r=65,\ j=0\) out of the table.

On this event, intersected with [the simultaneous subgroup event of C2116](Yin_C_A2116_v1.md#statement), we have
\[
        \boxed{\quad \min\{|D|:D\subseteq G,\ \langle D\rangle=G\}=63 .\quad}
\]
In particular the freeness threshold for the **listed generators** is sharp in terms of \(r\) alone.
In the free cases all three [matrix consequences of C2111](Yin_C_A2111_v1.md#the-three-matrix-questions) apply on the indicated subgroups.
The generating cases permit rewriting any group-ring test in these alphabets, preserving the matrix size, coefficients after collection, rank and singular law.
In particular taking 63 pairs with the three extra letters places no restriction on the matrix question on the entire sampled group.
These statements concerning a specified alphabet distinguish injectivity on its words from freeness of a subgroup as an abstract group.

## Argument

### The two strict growth regimes

For the unconditioned uniform matchings we use [Ope26f, Section 2](../literature/pdf/Ope26f.pdf#page=4), with the same letter types as in C2106.
The outgoing labels on the second side comprise a projective line and, with frequency \(\rho\) independently of the line in the exact proportions, the entire set of extras.
Each letter occurs at \(n\rho\) vertices there.
For a path arriving by \(t\), the conditional frequency of \(u\ne\bar t\) given \(\bar t\) is
\[
 w(t,u)=
 \begin{cases}
           1/129&\bar t,u\text{ ordinary},\\
           \rho&\text{one ordinary and one extra},\\
           1&\text{both extra}.
 \end{cases}
\]
Use \(w(t,\bar t)=0\), and write \(W_S\) for this matrix on \(S\).
Each pair of distinct letters occurs together on a fixed positive proportion of the vertices of this side.

Give both letters of a pair of ordinary letters weight one.
Give an ordinary inverse of an extra letter weight \(b\) and an extra letter weight \(c\).
With \(o=2(r-j)\) the numbers of successors of these three kinds give the following three ratios of \(W_S f\) to the weight vector \(f\).
\[
 R_1=(o-1+jb)/129+j\rho c,\qquad
 R_2=((o+jb)\rho+(j-1)c)/b,\qquad
 R_3=((o+(j-1)b)/129+j\rho c)/c.                                   \tag{3}
\]
Use a ratio only for a class that occurs.
For example on arrival by an extra letter, exactly one ordinary letter of weight \(b\) is excluded.
Direct rational substitution gives the following strict bounds, with the displayed decimals exact.

| \(r\) | \(j\) | \(b\) | \(c\) | All applicable ratios |
| --- | --- | --- | --- | --- |
| 64 | 0 | 1 | 1 | \(<0.99995\) |
| 64 | 1 | 1.008 | 1 | \(<0.99995\) |
| 64 | 2 | 1.9924 | 0.9923 | \(<0.99995\) |
| 62 | 3 | 2.9638 | 0.98476 | \(<0.99995\) |
| 63 | 3 | 3 | 1 | \(>1.0001\) |
| 65 | 1 | 1.00769 | 0.99994 | \(>1.0001\) |
| 65 | 2 | 2 | 1 | \(>1.0001\) |
| 66 | 0 | 1 | 1 | \(>1.0001\) |

For a given \(j\) the free cases follow by restriction from the corresponding upper comparison.
The sum of the [products of turn weights](Yin_C_A2106_v1.md#graphs-and-a-count-on-chains) on all reduced words of length \(h\) in that alphabet is at most \(C(0.99995)^{h-1}\), by comparison of the constant vector with the positive vector \(f\).
The [uniform language estimate of C2111](Yin_C_A2111_v1.md#a-uniform-language-estimate) gives (1).
The number of possible alphabets is fixed independently of \(n\).
The empty alphabet causes no problem.
The omitted nonempty case has exactly \(R_1=1\).

For every generating case there is an inverse-closed subset in one of the last four rows of the comparison table.
It is enough to prove the generating assertion and the upper bound for such a subset.
Indeed an unchosen letter remains unchosen on restricting the alphabet.
In what follows take \(S\) in one of these four rows.

### Holding back part of each matching

Work on the second side before conditioning on girth.
Write \(N=n\rho\) and \(\lambda=0.99999\).
For each inverse pair in \(S\) randomly and independently order the two pools of outgoing slots, each of size \(N\).
A slot records a vertex carrying the indicated letter.
Expose the matching of equal positions in the first \(\lfloor\lambda N\rfloor\) places, leaving the remaining bijection uniform.
Use independent orderings from one pair to another and leave all matchings outside \(S\) unseen.
This gives the original unconditioned uniform law after completion.
Let \(\Delta\) be the exposed graph, with all \(n\) vertices retained.

There is a useful limiting law for a fixed number of steps after traversing an exposed edge of letter \(t\).
At its far end sample a vertex type with its exact frequency given \(\bar t\).
Each other slot of a letter \(u\in S\) at that type is used independently with probability \(\lambda\).
Its child has arrival letter \(u\).
Use this rule independently at the new vertices.
At a root of specified type the exposure rule applies to all its selected letters.
For each fixed radius these tree laws are the limits of the corresponding explorations.
Indeed in a bounded exploration, revealing membership in an initial segment removes only boundedly many slots from any pool, so the successive exposure probabilities differ from \(\lambda\) by \(O(1/N)\) at fresh slots.
Conditioned on a new exposed slot, its as yet unknown partner is uniform among the remaining eligible slots, by symmetry of the two orderings.
Previously inspected slots and vertices with any prior inspection cost \(O(1/N)\) in probability at each such step, since the total degree is bounded.
All other slots of the required inverse letter are exchangeable and their conditional type proportions differ from the prescribed ones by \(O(1/N)\).
This proves the assertion by finite exploration, with constants allowed to depend on the radius.

The matrix of expected offspring by letter is \(\lambda W_S\), which sends the positive vector from (3) strictly above itself in each coordinate.
For each letter the probability of reaching depth \(m\) in this tree is bounded below by \(c_*>0\) independent of \(m\).
In detail the recursion on probabilities is the monotone map
\[
             \Psi_t(z)=1-\mathbb E_t\prod_{\rm children\ }(1-z_u).
\]
Its derivative at zero is \(\lambda W_S\) and all the functions are polynomials.
For sufficiently small \(\epsilon>0\), \(\epsilon f\le 1\) componentwise and \(\Psi(\epsilon f)\ge\epsilon f\).
Iteration from the all-ones vector gives the bound.

Fix three distinct letters \(t_0,v_1,v_2\) of \(S\) occurring together at a positive proportion of vertices.
If there is an extra letter use it as \(t_0\) and take two ordinary letters on one line.
If all 132 letters are ordinary, take any \(t_0\).
The 131 other points meet only 129 lines through it, so some two can serve as \(v_1,v_2\).

### Many unused slots on large components

For a fixed integer \(M\ge2\) take the union \(D\) of the components of \(\Delta\) with at least \(M\) vertices.
Call a vertex in \(D\) marked if it has an unused \(t_0\) slot, and put it in \(D_-\) if it has an unused \(\bar t_0\) slot.
For each signed letter \(u\notin S\) let \(D_u\) consist of marked vertices at distance at most one in \(\Delta\) from a vertex carrying \(u\).
There is a constant \(p_0>0\) independent of \(M\) such that, except with probability \(\exp(-\Omega_M(n))\),
\[
                  |D_-|\ge p_0 n,\qquad
                  |D_u|\ge p_0 n\quad(u\notin S).                  \tag{4}
\]
Indeed for \(D_u\) start at a vertex of the triple type just chosen, leave \(t_0\) unused and use \(v_1,v_2\).
The neighbor along \(v_1\) carries \(u\) with strictly positive conditional probability, since \(\bar v_1\ne u\).
Independently in the limiting tree, the branch reached via \(v_2\) survives to depth \(M\) with probability at least \(c_*\).
For \(D_-\) use a type containing \(\bar t_0\) and another letter of \(S\), leaving the former unused and growing the latter branch.
Thus the expectations are at least \(2p_0 n\) for each fixed \(M\) and all sufficiently large \(n\), with one positive \(p_0\) by finiteness of the alphabet.
This use of the tree law needs only radius \(M+1\).
Even when selected slots are inverse to each other their two pool orderings were independent.

For the exponential estimate each count changes by at most a constant \(B_M\) under a transposition in any ordering.
A transposition affects a bounded number of slots and matching edges.
Whether a component has size at least \(M\) is visible in the ball of radius \(M\), and all degrees are bounded.
Expose the orderings one place at a time.
Two choices for a place give completions paired by a transposition, so the resulting martingale differences have absolute value at most \(B_M\).
For a centered difference in \([-B_M,B_M]\) the conditional exponential moment at \(s\) is at most \(\cosh(sB_M)\le\exp(s^2 B_M^2/2)\) by the chord bound for the exponential and its series.
Iterating over \(O(n)\) places and applying Markov's inequality at a sufficiently small fixed negative \(s\) proves (4).

### A connected part with logarithmic diameter

Fix \(0<\gamma_0<p_0/4\).
The following choices make \(M\) sufficiently large and \(\zeta>0\) sufficiently small, both fixed.
On (4), complete just the matching of \(t_0\) and its inverse.
On \(D\) keep all original exposed edges and all new edges with both endpoints there.
With failure probability exponentially small in \(n\), every cut with at least \(\gamma_0 n\) marked vertices on each side has at least \(\zeta n\) edges across it.

To prove this choose spanning trees of the original components in \(D\) before the completion.
There are at most \(n/M\) components.
A cut of fewer than \(\zeta n\) old edges is specified by the side of each tree root and the tree edges changing sides.
Hence the number to test is at most
\[
           2^{n/M}\sum_{a\le\zeta n}\binom na
         \ \le\ 2^{n/M}(n+1)\exp\big(\zeta n\log(e/\zeta)\big)       \tag{5}
\]
for \(0<\zeta<1/2\), using \(\binom na\le(en/a)^a\) for \(a>0\).
For a fixed such cut with enough marked vertices, one side has at least \(p_0n/2\) vertices of \(D_-\).
The other side has at least \(\gamma_0 n\) unused \(t_0\) slots.
If fewer than \(\zeta n\) edges join these slots to the specified \(D_-\) slots, we can delete at most \(\zeta n\) of the \(t_0\) slots and obtain no such matches.
For a fixed deletion list the probability is at most
\[
                  (1-p_0/2)^{(\gamma_0-\zeta)n}
\]
by sampling without replacement from a remaining pool of size at most \(n\).
The cost of choosing the list is at most the binomial sum in (5).
Choose \(\zeta<\gamma_0/2\) small enough and then \(M\) large enough for the union bound to decay exponentially.

Prune the graph on \(D\) as follows.
While possible, remove a nonempty vertex set \(U\) with at most half the remaining marks and with fewer than \(\zeta |U|\) edges from it to its complement in the remaining graph.
Fewer than \(\gamma_0 n\) marks in total can be removed.
At the first crossing of that bound at least \((p_0-\gamma_0)n/2>\gamma_0 n\) marks would still remain.
The boundary of the removed union in the original graph on \(D\) would have fewer than \(\zeta n\) edges by summing the boundary costs, contradicting the cut estimate.
Each ball in the final induced graph grows by a factor at least \(1+\zeta/132\) at each step while it contains at most half the remaining marks, by the maximum degree.
After \(O(\log n)\) steps from any vertex the ball therefore has more than half the marks.
All such balls intersect, giving connectedness and diameter \(O(\log n)\).

For each \(u\notin S\), at least \((p_0-\gamma_0)n\) marked vertices in \(D_u\) survive.
In the original exposed graph their distance-one neighborhoods contain at least \((p_0-\gamma_0)n/133\) distinct vertices carrying \(u\), by the degree bound.
They are allowed to be outside the pruned graph.
All these vertices for all the unchosen letters lie within mutual distance \(O(\log n)\) along exposed or just completed edges in \(S\).

Expose the matching for each omitted pair.
Between the indicated positive fractions of the \(u\) and \(\bar u\) pools there is a match except with exponentially small probability, by the same sampling without replacement.
Its endpoints are joined by a path of length \(O(\log n)\) in the chosen alphabet.
The path label equals the omitted letter in \(G\), since the path followed by the reverse of the new edge is closed.
This proves the upper bound in (2) before the conditioning, with exponent constants allowed to depend on the fixed alphabet.
The event of such paths depends only on the completed matchings, so using extra randomness in our exposure procedure does not change the estimate for it.

### Girth conditioning and the group

The [switch count of C44](Yin_C_A0044_v1.md#girth-conditioning-and-bounded-patterns) for the trivial quotient gives probability at least \(\exp(-o(n))\) for the girth condition used here.
In detail the expected number of edges on short cycles is bounded by \(2\sum_{k<L} k(2|T|/\rho)^k\) by [Ope26f, Lemma 2.2](../literature/pdf/Ope26f.pdf#page=6).
By the strict inequality in (2.5) there this is \(o(n^\nu)\) for some \(\nu<1\).
With probability tending to one at most \(n^\nu\) edges are bad.
The switches in that lemma give a valid tuple from any such input, and recording the at most \(n^\nu\) switches uses \(O(n^\nu\log n)=o(n)\) bits.
The tuple and record determine the input by undoing the transpositions.
The exponential probability bounds for the path assertion therefore survive the conditioning.

The [marked shortest relation estimate of C2106](Yin_C_A2106_v1.md#two-conclusions) now gives the lower bound in (2), since a reduced word over \(S\) followed by \(\bar u\) is nonempty and reduced.
The group is nontrivial by the same estimate.
By the [finite quotient argument of C44](Yin_C_A0044_v1.md#connectedness-and-factorization-through-the-finite-quotient) with the prescribed quotient trivial and target of order two, with probability tending to one there is no nontrivial homomorphism to that target.
It is the probability assertion in that proof we use here.
For the trivial prescribed quotient the block matchings are exactly the original matchings.
Thus \(G\) cannot be free since a nontrivial free group maps onto that target.
This proves properness and distinguishes the two outcomes.
The torsion-free hyperbolic and characteristic-two event is the [one used in C2114](Yin_C_A2114_v1.md#inputs-and-scale).
Since \(G\) is nonfree, C2116 excludes generation by 62 arbitrary elements on its event, whereas a set of 63 pairs with \(j=3\) generates by (2), using one element of each pair.
There are only finitely many alphabets to test, so all these events can be imposed simultaneously.

The matrix consequences in the free cases use that the subgroup embeds by (1), followed by the [right coset and free group calculation of C2111](Yin_C_A2111_v1.md#the-three-matrix-questions).
In a generating case the replacements from (2) do not change any element of the group ring at all.
In particular the length of a new spelling is separate from the sum of absolute coefficients in A0006.

## Current assessment

[Selected decision](#decision-reviewed-minimum-generators)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T19:00 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact minimum generator number, simultaneous alphabet table excluding the stated critical case, bounds (1)–(2) and the matrix consequences. |
| argument | [Argument](#argument) | The turn calculations, finite tree exploration, exposed components, concentration and cuts, conditioning and both group implications. |
| dependency | [C2106](Yin_C_A2106_v1.md#decision-reviewed-weighted-words) | Definition of the original law, weights and marked shortest relation bound. |
| dependency | [C2111](Yin_C_A2111_v1.md#decision-reviewed-adaptive-subgroups) | The simultaneous language estimate and the free subgroup matrix arguments. |
| dependency | [C2114](Yin_C_A2114_v1.md#decision-reviewed-free-pairs) | The common torsion-free hyperbolic and characteristic-two event. |
| dependency | [C2116](Yin_C_A2116_v1.md#decision-reviewed-free-subgroups) | Simultaneous freeness for all subgroups generated by at most 62 elements after sampling. |
| dependency | [C44](Yin_C_A0044_v1.md#decision-prescribed-finite-quotient) | The girth probability lower bound and the probability calculation for finite target maps, both in the trivial prescribed quotient case. |
| dependency | [Ope26f](../literature/pdf/Ope26f.pdf#page=4) | Section 2, exact frequencies on the second side, matching law, (2.5) and the short cycle switch of Lemma 2.2. |

### Decision reviewed-minimum-generators

| Field | Value |
| --- | --- |
| date | 2026-12-27T19:05 |
| status | proved |
| reason | I accept the simultaneous table at the listed values and the exact minimum of 63 even when arbitrary group elements are allowed. The table leaves 65 pairs of ordinary letters open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact minimum generator number, simultaneous alphabet table excluding the stated critical case, bounds (1)–(2) and the matrix consequences. |
| argument | [Argument](#argument) | The turn calculations, finite tree exploration, exposed components, concentration and cuts, conditioning and both group implications. |
| dependency | [C2106](Yin_C_A2106_v1.md#decision-reviewed-weighted-words) | Definition of the original law, weights and marked shortest relation bound. |
| dependency | [C2111](Yin_C_A2111_v1.md#decision-reviewed-adaptive-subgroups) | The simultaneous language estimate and the free subgroup matrix arguments. |
| dependency | [C2114](Yin_C_A2114_v1.md#decision-reviewed-free-pairs) | The common torsion-free hyperbolic and characteristic-two event. |
| dependency | [C2116](Yin_C_A2116_v1.md#decision-reviewed-free-subgroups) | Simultaneous freeness for all subgroups generated by at most 62 elements after sampling. |
| dependency | [C44](Yin_C_A0044_v1.md#decision-prescribed-finite-quotient) | The girth probability lower bound and the probability calculation for finite target maps, both in the trivial prescribed quotient case. |
| dependency | [Ope26f](../literature/pdf/Ope26f.pdf#page=4) | Section 2, exact frequencies on the second side, matching law, (2.5) and the short cycle switch of Lemma 2.2. |
| review | [R2086](../audits/reviews/Yin_R_A2086_v1.md#finding) | Independent verification of the full statement and argument, including the conditioning, diameter, exact turn ratios and the arbitrary-generator lower bound. |
