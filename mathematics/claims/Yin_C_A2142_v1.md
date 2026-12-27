---
author: Yin
---

# Counting trivial words with weights at the square summability threshold

In [C2106 (3)](Yin_C_A2106_v1.md#two-conclusions) the sum of the squared weights on each sphere decays at a fixed exponential rate.
Here we allow **polynomial growth** on the spheres.
The cost is a damping factor whose exponent can itself be exponentially small in the girth parameter.
One event suffices for all linear representations of bounded size in the square summable class.
In particular the representation can be chosen after sampling.

I obtained the estimates for Yin on 27 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), to compare resolvents when the spectral parameter approaches the spectrum.
For the distinction between word coefficients and operators on a quotient see [C2138](Yin_C_A2138_v1.md#square-summable-word-coefficients).
We estimate the **sum of absolute values** in the fiber of the identity, excluding the empty word.

## Statement

Take the graph hypotheses, alphabet \(T\), free group \(F\), quotient \(\pi:F\to G\), parameter \(L\) and fixed turn or word weights \(p\) of [C2106 (1)–(2)](Yin_C_A2106_v1.md#graphs-and-a-count-on-chains).
In particular these hypotheses include the [original matching law](Yin_C_A2106_v1.md#the-original-matching-law).
Identify elements of \(F\) with reduced words.

Take a fixed weight \(0\le b(w)\le1\) on nonempty reduced words, invariant under inversion and submultiplicative on reduced concatenations.
Suppose
\[
                 \sum_{|w|=h}b(w)^2\le C(1+h)^D
                              \qquad(h\ge1)
\]
for fixed \(C,D\ge1\).
There exist \(c,\kappa>0\) such that, with probability tending to one,
\[
  \boxed{\quad
     \sum_{w\in\ker\pi\setminus\{e\}}
                      e^{-\rho |w|} b(w)\le e^{-cL},
              \qquad \rho=e^{-\kappa L} .\quad}                       \tag{1}
\]
The same bound then holds for all larger damping exponents.

For every fixed integer \(m\ge1\) there are \(c,\kappa>0\) with the following simultaneous conclusion on one event of probability tending to one.
For **every** function \(f\) on the free monoid \(T^*\) with
\[
           \operatorname{rank}(f(uv))_{u,v\in T^*}\le m,\qquad
                   \|f\|_2^2=\sum_{w\in T^*}|f(w)|^2<\infty ,
\]
one has
\[
     \sum_{w\in\ker\pi\setminus\{e\}}
                  e^{-\rho |w|}|f(w)|\le e^{-cL}\|f\|_2,
                          \qquad \rho=e^{-\kappa L}.                \tag{2}
\]
In this sum use just the reduced words.
For example one may take \(f\) zero on nonreduced words provided the stated rank bound holds for this extension.
Rank of the infinite matrix means the supremum of ranks of finite submatrices.

## Argument

### Recovering a strict bound on the exposed intervals

Replace \(b\) by its maximum with \(e^{-B|w|}\) for a fixed sufficiently large \(B\).
This preserves all the assumptions up to increasing \(C,D\).
We prove that the [bounded system estimate C2106 (5)](Yin_C_A2106_v1.md#a-bound-for-systems-of-bounded-total-length) still holds with the new weights.
Thus for systems of boundedly many immersed paths of total length \(H\) between \(L\) and a fixed multiple of \(L\), paired at distinct undirected edges and with a bounded number of comparison and exposed intervals as there, we need
\[
        \sum_{\text{distinct exposed lists}}\prod_a b(w_a)
                                    \le e^{-\alpha H+A_0 r} .       \tag{3}
\]
Here \(r\) counts the unpaired and unexposed occurrences, and \(\alpha>0,A_0<\infty\) must be independent of all the fixed system bounds.

Use the image, multiplicity levels, common mesh \(s\) and underlying blocks of [C2106 (6)–(7)](Yin_C_A2106_v1.md#the-image-and-its-multiplicities).
These depend on the graph, traversals and interval comparisons and do not use \(b\).
For a block word \(W_i\) take the same integer bins
\[
              d_i=\lfloor-\log p(W_i)\rfloor,\qquad
              t_i=\lfloor-\log b(W_i)\rfloor
\]
with \(t_i\) needed only on exposed blocks.
As there, zero \(p\) gives no embedding almost surely.
All bins are \(O(s)\), \(t_i\ge0\), \(d_i\ge\delta s\) and the number of choices at a given \(d_i\) is at most \(\exp(2d_i-\delta s)\) for fixed sufficiently small \(\delta>0\) by the hypothesis on \(p\).
At a given \(t_i\) we now have only \(\exp(2t_i+O(\log s))\) choices by the polynomial bound and block length \(s+O(1)\).
This is the change in [C2106 (8)](Yin_C_A2106_v1.md#paying-for-excess-multiplicity-on-an-exposed-block).

For a component of the matched blocks abbreviate the sum and maximum of their multiplicities by \(S,z\) and the minimum of the \(d_i\) there by \(d_*\).
Take \(E=\sum_i e_i't_i\) on the component, with \(e_i'\) the exposed multiplicities and zero summands when there are none.
Let \(r_*\) here count that component's full block occurrences neither exposed nor matched.
Use \(l\) as logarithmic bound for the choice of a root word, up to \(o(s)\) for propagation per block as in C2106.
We claim that one can take
\[
                -\sum_i m_i d_i+z l-E
                         \le -\tfrac14\delta s S+A_0 s r_* .        \tag{4}
\]
The loop case has \(l=0\) up to the stated propagation error.
Otherwise \(l\le2d_*-\delta s\) is available by choosing the minimizing block as root.
When \(2z\le S\), this gives a loss of at least \((S-2z)\delta s+z\delta s\).
When \(2z>S\), at a block of multiplicity \(z\) the exposed count \(e'\) satisfies
\(2z-S\le e'+r_*\), by [C2106 (9)](Yin_C_A2106_v1.md#paying-for-excess-multiplicity-on-an-exposed-block).
If \(e'=0\), pay for \((2z-S)d_*\) by \(A_0 s r_*\), leaving a loss of \(z\delta s\).
If \(e'>0\), let \(t_*\) be its exposure bin.
We can use the better of the two bounds for \(l\), since a spanning tree can be started at either root even if the blocks differ.
Bounding their minimum by a convex combination gives
\[
 \begin{split}
 z l &\le \tfrac S2(2d_*-\delta s)
                  +(z-\tfrac S2)(2t_*+O(\log s))\\
     &\le S d_*-\tfrac12 S\delta s+E+A_0 s r_*+O(S\log s).
 \end{split}
\]
This proves (4) for large \(s\).

The rest of the [multiplicity argument through C2106 (11)](Yin_C_A2106_v1.md#looking-at-all-stages-of-one-sample) now gives (3).
Indeed the number of bins still contributes only \(\exp(o(L))\) over all blocks.
The root count occurs at exactly \(z\) stages, since restrictions of the possible full strings suffice at each of those stages.
The joint upper bounds on those counts apply on the same event for all patterns by the Markov estimates there.
The powers of \(n\) have nonpositive total exponent by (6) there, and submultiplicativity pays \(-E\) with the full exposure multiplicities.
Thus summing (4) and using (7) there gives (3), for example with \(\alpha=\delta/8\) and a sufficiently large \(A_0\).

### Summing the free interval lengths

Take all the parameters in [the cutting argument of C2106](Yin_C_A2106_v1.md#from-bounded-systems-to-one-arbitrary-word) in the order there using (3).
For a nonempty cyclically reduced trivial outer word let \(H_0\ge L\) be the total inner length in the picture.
The bound for all outer intervals going to inner pieces with any fixed arrangement is \(e^{-\alpha H_0/2}\).
Indeed that part of the proof up to (12) there uses only (3), submultiplicativity, and the bound on the cost of arbitrary words of total length at most \(\xi H_0\) on the discarded pieces.
Here those words cost at most \(|T|^{\xi H_0}\).
This estimate includes the feasibility tests at inner components with no exposed intervals.

Use the [arrangements of C2106](Yin_C_A2106_v1.md#counting-arrangements-without-naming-the-disks) with at most \(40 H_0/L\) outer intervals.
For fixed \(H_0\), before naming the lengths of intervals paired to other outer intervals, the number of specifications is at most \(\exp(O(H_0\log L/L))\).
Indeed the partition of the ordered intervals into retained systems, pairs and unused singletons is noncrossing and costs at most an exponential in their number, including type choices.
There are at most \(H_0/L\) systems, each costing a fixed power of \(L\) including its exposed lengths and correspondences.
Any individual interval going to a discarded or deleted piece has length at most \(UL\), in the notation of C2106.
There is no need to specify cut positions on a word of fixed outer length, since we are summing over **all** lengths and the consecutive interval lengths give those positions.
We keep only specifications meeting the numerical bounds above.

Use the damping factor just on pairs of outer intervals.
The lengths of the two intervals in a pair are equal and their words inverse, so summing over the common length and the word costs at most
\[
           \sum_{h\ge1}e^{-2\rho h} C(1+h)^D
                                  \le C_1 \rho^{-D-1}
                           \qquad(0<\rho\le1)
\]
by comparison with an integral.
Thus the total bound at \(H_0\) is
\[
        \exp\left(-\alpha H_0/2+O(H_0\log L/L)
                                      +40(D+1)\kappa H_0\right).
\]
Choose \(\kappa>0\) sufficiently small to leave an exponent at most \(-\alpha H_0/4\) for large \(L\).
Sum the geometric tail starting at \(L\).
Finally a nonempty reduced trivial word has a reduced expression \(u w u^{-1}\) with \(w\) nonempty cyclically reduced and trivial.
Summing the cost of \(u\) contributes at most \(1+C_1\rho^{-D-1}\).
Decreasing \(\kappa\) further proves (1).

### One weight for all representations of a given size

Use \(m\)-by-\(m\) complex matrices \(M_a\), one per signed letter, with
\[
                        \sum_{a\in T}M_aM_a^*\le I_m .
\]
For a monoid word \(w=a_1\cdots a_h\) put \(M_w=M_{a_1}\cdots M_{a_h}\), with empty product \(I_m\).
On reduced words define
\[
                 b_0(w)=\max_{(M_a)}\|M_w\|,\qquad
                  b(w)=\max(b_0(w),b_0(w^{-1})).
\]
These maxima exist by compactness, are at most one and are submultiplicative on reduced concatenations.
For fixed matrices,
\(\sum_{|w|=h}M_wM_w^*\le I_m\) even summing over all monoid words, by induction.

We verify the polynomial square bound **after** taking the separate maxima.
On the compact set of tuples take the space of restrictions of complex polynomials of degree at most \(h\) in the entries.
Its dimension \(q\) is at most \((h+1)^{|T|m^2}\).
Choose \(q\) tuples maximizing the absolute determinant of their evaluation rows in a fixed basis.
The maximum is nonzero because evaluations span the dual.
Each other evaluation is a linear combination of these with coefficients of modulus at most one, by replacing rows in the determinant.
Apply this simultaneously to all entries of \(M_w\).
By Cauchy–Schwarz the squared norm at its maximizing tuple is at most \(q\) times the sum of the squared Hilbert–Schmidt norms at the \(q\) chosen tuples.
Summing over \(w\) of length \(h\) gives at most \(q^2 m\), by the matrix inequality above.
Inversion at most doubles this bound.
Thus (1) holds for this single weight.

For an \(f\) as in (2), use the space of functions spanned by \(v\mapsto f(uv)\) in \(\ell^2(T^*)\).
Its dimension is at most \(m\) since any finite independent list is distinguished on a finite set of arguments.
In an orthonormal basis the map \(g(v)\mapsto g(av)\) is right multiplication of row coordinates by a matrix \(M_a\).
Summing the squared norms of these images over \(a\) gives \(\|g\|^2-|g(\varnothing)|^2\).
Hence these matrices satisfy the stated inequality, with zero padding if necessary.
The coordinates of \(f\) have norm \(\|f\|_2\), and evaluation at the empty word has norm at most one.
Applying the maps in word order gives \(|f(w)|\le \|f\|_2 b(w)\) on nonempty reduced words.
This proves (2).

## Current assessment

[Selected decision](#decision-reviewed-critical-weights)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T21:24 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exponential bound (1) at a vanishing exponential damping for a fixed weight of polynomial square growth, and the single-event assertion on all square summable series of bounded Hankel rank. |
| argument | [Argument](#argument) | Revised logarithmic counts, multiplicity stages, cut pictures, summation over unbounded lengths, norming contractions and the representation in an orthonormal basis. |
| dependency | [C2106](Yin_C_A2106_v1.md#decision-reviewed-weighted-words) | Graph and law hypotheses including the original matching example, bounded pattern proof through (11), and the cutting and arrangement argument through (12) with the modifications proved here. |
| support | [C2138](Yin_C_A2138_v1.md#square-summable-word-coefficients) | Comparison with linear realizations at bounded fiber size. |

### Decision reviewed-critical-weights

| Field | Value |
| --- | --- |
| date | 2026-12-27T21:29 |
| status | proved |
| reason | I accept (1) at polynomial square growth and the common event for (2) at bounded Hankel rank. The damping exponent is strictly positive and may decrease exponentially. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exponential bound (1) at a vanishing exponential damping for a fixed weight of polynomial square growth, and the single-event assertion on all square summable series of bounded Hankel rank. |
| argument | [Argument](#argument) | Revised logarithmic counts, multiplicity stages, cut pictures, summation over unbounded lengths, norming contractions and the representation in an orthonormal basis. |
| dependency | [C2106](Yin_C_A2106_v1.md#decision-reviewed-weighted-words) | Graph and law hypotheses including the original matching example, bounded pattern proof through (11), and the cutting and arrangement argument through (12) with the modifications proved here. |
| support | [C2138](Yin_C_A2138_v1.md#square-summable-word-coefficients) | Comparison with linear realizations at bounded fiber size. |
| review | [R2111](../audits/reviews/Yin_R_A2111_v1.md#finding) | Independent verification of the revised counts through all lengths and the single weight dominating the entire bounded-rank family. |
