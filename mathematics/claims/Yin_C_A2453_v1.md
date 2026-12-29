---
author: Yin
---

# Determinant bounds over quotients with invariant random forests

I obtained this criterion on 29 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract), [S49](../strategies/Yin_S_A0049.md#route).
It replaces the free quotient of [C677](Yin_C_A0677_v1.md#statement) by a quotient in which invariant forests connect each specified pair with probability tending to one.
It imposes no rank test on the finite submatrices of [C2450](Yin_C_A2450_v1.md#statement).
Instead, one tests a height on the kernel.
Finite matrices over a pullback group also give bounds with a cost for transporting one coordinate.

## Statement

Take surjections of countable discrete groups
\[
           G\xrightarrow{\rho}Q\xleftarrow{\pi}H,\qquad
           N=\ker\rho,\qquad P=G\times_Q H
           =\{(g,w):\rho(g)=\pi(w)\}.
\]
Identify \(N\) with \(N\times\{1\}\) in \(P\).
Use left convolution, regular traces summed on matrix diagonals, and the logarithmic determinant \(\mathcal P\) omitting zero as in A0006.
Write \(D\) for its nonnegativity on every square integral group-ring matrix.

Suppose there is a sequence of random undirected forests on the vertex set \(Q\).
Each law is invariant under simultaneous right translation of the vertices, and
\[
                  \Pr(1\leftrightarrow q)\longrightarrow 1
                              \quad(q\in Q),                            \tag{1}
\]
where the event means connection by a finite path.
Edges need not come from a fixed generating set.
In particular one invariant random spanning tree suffices.
Such a law results from any essentially free probability preserving action of \(Q\) with a measurable tree on each orbit given by a treeing almost everywhere.
Indeed, for a random point \(z\) pull the tree back by \(q\mapsto qz\).
Changing \(z\) to \(tz\) reroots by right translation, and by countability we can discard all translates of the exceptional null set.

Then
\[
       D(P)\Longrightarrow D(G).                                      \tag{2}
\]
If \(H=F\) is free, the following are equivalent.

1. \(D(G)\).
2. \(D(P)\).
3. There exists a height as in [C676, condition 2](Yin_C_A0676_v1.md#statement) over \(N\) invariant under conjugation by every element of \(G\).

In particular if \(D(N)\) holds and the image of \(G\) in the outer automorphism group of \(N\) is finite, then \(D(G)\) holds.

### A bound for individual matrices

Mark each directed traversal \(x\to y\) of a forest edge by an element of \(H\) projecting to \(yx^{-1}\).
Require inverse marks on the two traversals of an edge and joint invariance of the marked law under right translations.
This is always possible by orienting edges from lower to higher independent continuous uniform vertex labels, and choosing a fixed lift of the displacement for the forward direction.
Write \(w(x,y)\) for the product of the marks on the unique simple path between connected sites, first step on the right, and \(w(x,x)=1\).

Use a fixed finite linear circuit over \(G\) with matrix \(A\).
Its gates apply rectangular integral matrices \(T\) over \(N\), or multiply a single coordinate by a specified \(g\in G\).
Allow arbitrary reuse of coordinates.
Every integral matrix over \(G\) occurs.
Assume now \(H=F\) with free basis \(S\).
Fix a homomorphism \(\sigma:F\to G\) lifting \(\pi\), by lifting the basis.
Under \(P=N\rtimes F\) the action of \(s\in S\) is conjugation by \(\sigma(s)\).
Choose kernel prices \(p\) and basis prices \(c_s\) as in [C2369 (1)](Yin_C_A2369_v1.md#statement).
Assume a height with cost \(p\) there satisfies the variation bounds (4) of that result for this action.
For \(\pi(w)=\rho(g)\), let \(d(g,w)\) be the infimum of prices of C2369 circuits over \(P\) for the one-coordinate multiplier \((g,w)\).
For example
\[
     0\le d(g,w)\le p([g\sigma(w)^{-1}])+\sum_{s^{\pm1}\text{ in }w}c_s,        \tag{3}
\]
using a reduced spelling with multiplicity and a one by one matrix in the first term.

Then, summing over gates with their multiplicities and integrating only on the indicated events,
\[
  \boxed{\quad\mathcal P_G(A)\ \ge\
      -\sum_T p(T)
      -\liminf_j\sum_g
       \int_{\{1\leftrightarrow\rho(g)\}}
                d\big(g,w(1,\rho(g))\big)\,d\Pr_j .\quad}              \tag{4}
\]
Here \(j\) indexes the marked forests in (1).
One need only assume (1) for the displacements of the multiplier gates in this circuit.
For instance if \(p=0\) and each \(g\) in a prescribed set can use the same sequence with limsup expected cost at most \(L\), the lower bound is \(-mL\) on circuits with at most \(m\) such multipliers and no other multipliers outside the kernel.
If the prescribed set is \(G\), one may take \(m=\|A\|_{\ell^1}\) for integral matrices by expanding their terms.

## Argument

### Finite pairings

Fix a marked forest law.
Delete edges outside a finite inverse-closed set of marks.
Now degrees are bounded since the displacement determines the neighbour uniquely.
Fix a positive integer \(R\).
There are finitely many types \(a\) of radius \(R\) balls in the resulting forest with root, marks in both directions and hence displacements.
Each vertex position relative to the root is the product of successive displacements, first on the right.
Let \(p_a\) be the root probability at \(1\), and \(p_{a,q,b}\) the probability of type \(a\) there with neighbour \(q\) of type \(b\).
Use only displacements in the finite set of possibilities.
Invariance gives
\[
  \sum_a p_a=1,\qquad
  \sum_b p_{a,q,b}=\mathbf 1_{\{q\text{ adjacent in }a\}}p_a,\qquad
  p_{a,q,b}=p_{b,q^{-1},a}.                                           \tag{5}
\]
We use the rational approximation and pairing of [Elek and Lippner, proof of Theorem 4, arXiv v1 p. 15, (1)–(3)](../literature/pdf/EL10--arxiv-v1.pdf#page=15), who credit the rational approximation to Bowen.
Here we may keep all short cycles in the finite model.

Approximate the array arbitrarily closely by a rational nonnegative solution of (5) with exactly the same support.
Indeed, impose all zero coordinates as rational equations, solve the remaining affine system by rational elimination and approximate the free variables, preserving every strict positivity.
Scale to even integers with common denominator \(n\).
Take the prescribed counts of sites of each type.
At each such site place one half-edge for each incidence at its root.
For each type \(a\) and displacement \(q\), partition those half-edges according to the counts prescribed for \(b\).
Pair each class with the reverse class, using arbitrary bijections or pairing within one class for a self-reverse class.
Compatible marks on the two ends are automatic since each used triple occurs in an actual forest.
This yields a finite graph with \(n\) sites, where identifications and multiple edges are allowed.

A site of type \(a\) permits exactly the marked walks of length at most \(R\) from the root of \(a\), read by successive displacements and with no requirement on coincidences of sites.
Indeed across a paired edge the new type agrees to radius \(R-1\) with the actual ball about the corresponding neighbour, as witnessed by the positive triple.
After \(i\) steps there is agreement to radius \(R-i\), by induction since passing to an adjacent root loses at most one unit of radius.
A consecutive step and its reverse always use paired half-edges by uniqueness at each displacement.
Thus a walk cancelling by immediate reversals in the actual forest also returns to its start in the finite graph, with mark product one.

### Matrices recording the paths

For a fixed circuit take \(L\ge1\) and \(R\ge 2L\).
For \(q=\rho(g)\), look in each site's type for a simple path of length at most \(L\) to relative position \(q\).
If present it is unique, including the empty path for \(q=1\).
Follow its displacements in the finite graph.
This defines a partial permutation of the sites.
In fact the reverse walk is seen at the endpoint in its own type as a path without immediate reversals to \(q^{-1}\), hence a simple path since the type is a tree.
It must be the one selected there.
The same reasoning starting with the inverse displacement proves both inverse identities.
Assign the matrix \(U_g\) over \(\mathbb ZP\) with entry
\[
                             (g,w)
\]
in endpoint row and starting column for each defined path, using its mark product \(w\).
All remaining entries vanish.
The operator is a contraction and the adjoint is the same construction for \(g^{-1}\).
For \(g\in N\) it is the diagonal with entries \((g,1)\).
Apply each kernel gate on the \(n\) copies separately and use \(U_g\) for the corresponding multiplier gate, obtaining a block output \(A'\) over \(P\).

Consider a word in the finitely many group elements used, including the terms in the kernel gates, and their inverses.
If the product in \(G\) is nonidentity, its matrix product has zero normalized trace over \(P\), since even on returning to a site the first component is nonidentity.
If the product is the identity and the length is at most \(R/L\), every starting site where all paths exist contributes one.
Indeed the concatenation is read in its initial type and the total displacement is one.
In that actual rooted tree it must end at the root and cancel by immediate reversals.
This proves the assertion even with spurious finite cycles.
If each partial permutation omits at most a fraction \(\eta\) of sites, at most a fraction \(m\eta\) is lost in a word of length \(m\), by injectivity at each step.

### Measures and costs

For the \(j\)-th law keep finitely many marks and choose \(L\) large enough to reduce each required connection probability by at most \(1/j\) when requiring a retained path of length at most \(L\).
This is possible since every connection has a finite path with finitely many marks and there are only finitely many gates.
Invariance equates the probabilities for a displacement and its inverse.
Use \(R=(j+2)L\).
Take the rational approximation close enough that all probabilities of finding the required paths change by at most \(1/j\).
When proving (4) also require the sum of expected prices of the retained paths to change by at most \(1/j\).
These are finite linear tests on the type frequencies since only finitely many words are now used.

Consequently \(\eta\to0\).
With the trace on \(A'_j\) divided by the number \(n_j\) of sites, the singular measures converge weakly to the singular measure of \(A\).
Indeed testing each fixed power of \({A'_j}^*A'_j\) uses only finitely many words as above.
The norms are uniformly bounded by expansion of the fixed circuit using contractions, so polynomials in the squared singular value suffice by uniform approximation.
Use the domain side including all zero mass.

Suppose along a subsequence
\[
                     \mathcal P_P(A'_j)/n_j\ge -C_j,\qquad
                                 C_j\longrightarrow C<\infty .
\]
Write \(\mu_j,\mu\) for the corresponding singular measures and \(r_j,r\) for their masses on the open positive half-line.
Then \(r\le\liminf r_j\), and for \(t>1\)
\[
 \int\log(1+t x^2)\,d\mu(x)
    =\lim_j\int\log(1+t x^2)\,d\mu_j(x)
    \ge r\log t-2C .
\]
Subtract \(r\log t\) and use decreasing convergence on the positive half-line as \(t\to\infty\), with a uniform upper bound, to get \(\mathcal P_G(A)\ge-C\).
This proves (2) with \(C_j=0\) on square tests.

For (4) take a subsequence realizing the liminf when finite.
In \(P\), each \(U_g\) can be implemented by separate one-coordinate multipliers on the defined columns followed by routing and filling zeros with ordinary integer matrices.
Apply [C2369 (3)](Yin_C_A2369_v1.md#statement) and take infima over these finite choices of circuits.
The cost divided by \(n_j\) is bounded by the kernel gate sum plus the average of the prices of the defined multiplier paths.
Before rational approximation the latter sum is bounded by that in (4), since retaining a path keeps its original word and all costs are nonnegative.
The additional \(1/j\) is harmless.
This gives the required \(C_j\) and proves (4).

### Invariance on the kernel

Assume \(D(G)\).
By [C676](Yin_C_A0676_v1.md#decision-reviewed-heights) a height on \(G\) restricts to \(N\).
Conjugating a projection over \(N\) entrywise by \(g\) in the ambient algebra translates the corresponding subspace by left multiplication by \(g\) in every coordinate.
The invariance in C676 gives condition 3 here.
That condition implies \(D(P)\) for \(H=F\) by [C677](Yin_C_A0677_v1.md#decision-reviewed-free-quotient), since the lifts of the free generators act by the indicated conjugations.
This closes the equivalence using (2).

Finally under \(D(N)\) the nonempty convex space of heights is preserved by automorphisms, which preserve the integral matrices and trace and transport the defining inequalities.
Inner automorphisms fix each height by the same translation argument.
When the outer image is finite, averaging over it gives condition 3.

## Current assessment

[Selected decision](#decision-reviewed-forest-quotients)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T21:01 |
| status | open |
| reason | Independent verification is pending for the finite models, their trace limits and the determinant and height consequences. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Implication for pullbacks, equivalence for free lifts, finite outer image and individual cost bound. |
| argument | [Argument](#argument) | Marked edge pairing, partial permutations, preservation of moments and prices, singular measures and height transport. |
| dependency | [C676](Yin_C_A0676_v1.md#decision-reviewed-heights) | Existence, restriction, convexity and translation invariance of heights. |
| dependency | [C677](Yin_C_A0677_v1.md#decision-reviewed-free-quotient) | Sufficiency of an invariant height for the semidirect product with a free group. |
| dependency | [C2369](Yin_C_A2369_v1.md#decision-reviewed-flag-prices) | Height with cost, flag conditions and lower bound for circuits over a free quotient. |
| support | [EL10](../literature/pdf/EL10--arxiv-v1.pdf#page=15) | Elek and Lippner, proof of Theorem 4, arXiv v1 p. 15, balance equations and pairing. The variant for marked forests with arbitrary pairings is proved here. |

### Decision reviewed-forest-quotients

| Field | Value |
| --- | --- |
| date | 2026-12-29T21:05 |
| status | proved |
| reason | I accept the pullback comparison, including the cost and invariant height conclusions. I separately identified (1) with the forest formulation of approximate treeability in [Goldbring, Seward and Tucker-Drob, Proposition 2.4(3)](../literature/pdf/GST25.pdf#page=16) by inversion, independent orientation and the finite union bound. The proof uses (1) directly. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Implication for pullbacks, equivalence for free lifts, finite outer image and individual cost bound. |
| argument | [Argument](#argument) | Marked edge pairing, partial permutations, preservation of moments and prices, singular measures and height transport. |
| dependency | [C676](Yin_C_A0676_v1.md#decision-reviewed-heights) | Existence, restriction, convexity and translation invariance of heights. |
| dependency | [C677](Yin_C_A0677_v1.md#decision-reviewed-free-quotient) | Sufficiency of an invariant height for the semidirect product with a free group. |
| dependency | [C2369](Yin_C_A2369_v1.md#decision-reviewed-flag-prices) | Height with cost, flag conditions and lower bound for circuits over a free quotient. |
| support | [EL10](../literature/pdf/EL10--arxiv-v1.pdf#page=15) | Elek and Lippner, proof of Theorem 4, arXiv v1 p. 15, balance equations and pairing. The variant for marked forests with arbitrary pairings is proved here. |
| review | [R2423](../audits/reviews/Yin_R_A2423_v1.md#finding) | All hypotheses and conclusions, including EL10, marked pairings, the trace and logarithm limits and the three height inputs. |
