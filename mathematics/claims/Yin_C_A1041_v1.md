---
author: Yin
---

# The joint measure from the minimal ranks below a given rank

At a single prime, smaller residue ranks come from specializations.
A probability may mix uncountably many primes.
We choose specializations simultaneously on a countable family of finite restrictions, so that each original polynomial test becomes exact along a sequence of probabilities on closed points.

## Statement

### Specializing the measure

Let \(\Omega\) be an uncountable algebraically closed field and \(A\) a nonzero commutative unital algebra countably generated over \(\Omega\).
Use \(X=\operatorname{Spec}A\) with the constructible topology.
The maximal ideals form a Borel set \(Y\) and are exactly the kernels of evaluations in \(\Omega\) over \(\Omega\).

For every regular Borel probability \(\mu\) on \(X\) there is a sequence of regular Borel probabilities \(\nu_j\) on \(X\) such that

1. \(\nu_j(Y)=1\), and \(\mu,\nu_j\) have a regular coupling supported on pairs \(\mathfrak p\subseteq\mathfrak q\) in that order.
2. On each clopen set \(U\subseteq X\), \(\nu_j(U)=\mu(U)\) for all sufficiently large \(j\), with the threshold allowed to depend on \(U\).
   In particular \(\nu_j\to\mu\) on all continuous tests.

If \(\mu\) is a unit mass, the \(\nu_j\) can be taken to be unit masses.

### Order reconstruction

Let \(E\) be a simple unital von Neumann regular ring complete for a faithful normalized Sylvester rank, \(K=Z(E)\), and let \(A\) as above also be a unital \(K\)-algebra.
We allow \(K\) and \(\Omega\) to have different images in \(A\).
Use all normalized Sylvester ranks on \(S=E\otimes_K A\) and the probability and integral rank \(\mu_\rho,\mathscr S\rho\) of [C1034](Yin_C_A1034_v1.md#statement).
Minimality means that the only normalized rank below the given one on all matrices is itself.

The minimal ranks are exactly the integrals of the residue ranks with probabilities giving full mass to \(Y\).
The ranks both minimal and extreme are exactly the residue ranks at maximal ideals.
For **each** \(\rho\) there is a sequence of minimal ranks \(\eta_j\le\rho\) converging on all matrices to \(\mathscr S\rho\).
In particular
\[
           \mathscr S\rho(T)
             =\sup\{\eta(T):\eta\le\rho,\ \eta\text{ minimal}\}
                      \qquad\text{on every matrix }T.              \tag{1}
\]
Thus the same map is obtained by taking the least upper bound in the rank order of all minimal elements below \(\rho\).
Its image is both the closure and the sequential closure of the minimal ranks.

## Argument

### Finite restrictions of a probability

Fix algebra generators \(x_1,x_2,\ldots\), using repeats or zero entries if the list is finite.
By the [cardinality form of the Nullstellensatz](../audits/literature/The26b/readme.md#yin-on-countably-generated-algebras), maximal ideals give exactly evaluations in \(\Omega\).
The condition on a prime is therefore
\[
        \mathfrak p\in\bigcap_{i\ge1}\ \bigcup_{c\in\Omega}
                                   \{\mathfrak q:x_i-c\in\mathfrak q\}.
\]
Indeed if every coordinate has such a value, \(A/\mathfrak p=\Omega\).
Each union is open in the constructible topology, giving the Borel assertion.

For \(n\ge1\) take the ideal of relations at \(\mathfrak p\) on the first \(n\) coordinates,
\[
           P_n(\mathfrak p)=
              \ker\big(\Omega[X_1,\ldots,X_n]\to A/\mathfrak p\big).
\]
These prime-valued maps are continuous in the constructible topologies by the membership tests.
The pushed probabilities are regular by compact inner approximation and passage to complements.
Each is concentrated on at most countably many primes of positive mass, by [the scattered space calculation of C1036](Yin_C_A1036_v1.md#atoms-and-components-of-the-rank) applied to a Noetherian polynomial ring.
There is a Borel subset \(H\subseteq X\) of full mass on which every \(P_n\) is in its countable list.
Use the corresponding primes as nodes at level \(n\), with parent given by contraction and with the zero ideal of \(\Omega\) as root.
The parent of a positive mass node has positive mass.

Choose finite ideal generators at each node.
All their coefficients together lie in a countable subfield \(k\subseteq\Omega\) by the countable number of nodes.
Choose increasing subfields \(k_j\) of \(\Omega\) containing \(k\) with union \(\Omega\) and with \(\operatorname{trdeg}(\Omega/k_j)\) infinite for each \(j\).
Indeed a transcendence basis over \(k\) is uncountable.
Set aside countably many disjoint infinite countable subsets.
For \(k_j\) take the elements algebraic over the field generated over \(k\) by the remaining basis elements and the first \(j\) of those subsets.
Every element of \(\Omega\) is algebraic over a finite part of the basis.

### A compatible choice of closed points

Fix \(j\).
For a node \(P\) at level \(n\) form the field
\[
               L_P=\operatorname{Frac}
                \big(k_j[X_1,\ldots,X_n]/(P\cap k_j[X_1,\ldots,X_n])\big).
\]
It contains the parent field by contraction.
Starting with the identity on \(k_j\), choose embeddings into \(\Omega\) over \(k_j\), one per node, extending the chosen embedding of its parent.
The extension at each step adjoins just the class of \(X_n\).
In the algebraic case use a root of its minimal polynomial in \(\Omega\), and in the transcendental case there are still elements transcendental over the embedded parent, whose transcendence degree over \(k_j\) is finite.
No compatibility between different children is needed.

For \(\mathfrak p\in H\) this gives values in \(\Omega\) for the entire sequence of coordinates.
On the first \(n\) coordinates their ideal of relations over \(k_j\) is exactly the contraction of \(P_n(\mathfrak p)\).
The evaluations kill that whole prime over \(\Omega\) because its chosen generators already have coefficients in \(k\).
In particular they kill all the relations defining \(A\).
Thus these values give a maximal ideal \(\mathfrak q_j(\mathfrak p)\) containing \(\mathfrak p\), and for each polynomial \(f\) in the first \(n\) variables over \(k_j\) one has
\[
           f(x)\in\mathfrak q_j(\mathfrak p)
                    \quad\Longleftrightarrow\quad f(x)\in\mathfrak p .
                                                                    \tag{2}
\]
Even for a polynomial over \(\Omega\), membership of its value in \(\mathfrak q_j(\mathfrak p)\) depends only on the countably many choices of node at level \(n\).
The corresponding event on \(H\) is Borel.

### Regular couplings without a metrizability assumption

The map \(\mathfrak p\mapsto(\mathfrak p,\mathfrak q_j(\mathfrak p))\) on \(H\) now specifies probabilities of all clopens of \(X\times X\) by inverse images and \(\mu\).
Indeed a clopen is a finite union of cylinders on finitely many membership tests by compactness.
Integration on functions constant on a finite clopen partition gives a positive unital functional.
These functions are uniformly dense in the continuous functions by finite clopen covers of arbitrarily small oscillation.
Extend by continuity and use [Riesz representation](../audits/literature/BHV08/readme.md#regular-probability-measures) to obtain the regular probability on the product.
This avoids assuming that an uncountable union of the inverse images used above is measurable.

Its first marginal is \(\mu\) by clopen tests.
The order holds on its support because every clopen rectangle witnessing a failure has probability zero, and failure is open with such a rectangle around every point.
For the second marginal \(\nu_j\), each coordinate \(x_i\) takes values in a countable list in \(\Omega\), one value per node at level \(i\), with total probability one by the countable partition of \(H\).
This assertion uses just countable additivity on the disjoint clopen value sets for distinct values.
Intersecting over \(i\) gives \(\nu_j(Y)=1\).
For a fixed clopen \(U\) all finitely many coefficients needed to describe it belong to \(k_j\) for large \(j\).
Then (2) gives the claimed equality and hence weak convergence.
For a unit mass at \(\mathfrak p\) the constructed coupling is the unit mass at \((\mathfrak p,\mathfrak q_j(\mathfrak p))\).

### The minimal ranks

A minimal rank equals its integral rank by the inequality in C1034.
For a fixed point \(\theta\) whose measure gives full mass to \(Y\), suppose \(\rho\le\theta\).
Then \(\mathscr S\rho\le\theta\), so by [C1035](Yin_C_A1035_v1.md#statement) there is an ordered coupling from \(\mu_\theta\) to \(\mu_\rho\).
Almost every first prime is maximal, so the two primes agree almost surely.
It follows that \(\theta=\mathscr S\rho\le\rho\), proving minimality.

For an arbitrary \(\rho\) apply the constructed sequence to \(\mu_\rho\).
The integral ranks \(\eta_j\) of the \(\nu_j\) are minimal by the preceding paragraph, and the couplings give \(\eta_j\le\mathscr S\rho\le\rho\).
By the continuity of the residue ranks in C1034 they converge on all matrices to \(\mathscr S\rho\).
If \(\rho\) is minimal, already \(\eta_1=\rho\), so its probability gives full mass to \(Y\).
All minimal ranks below \(\rho\) lie below \(\mathscr S\rho\) by greatestness on the square face in C1035.
This and the sequence give (1) and the least upper bound.
The closed face is consequently both indicated closures.
Finally its extreme points are exactly the unit masses by C1034 and they are extreme in the full space because it is a face.
This gives the assertion about minimal extreme ranks.

## Current assessment

[Selected decision](#decision-reviewed-minimal-elements)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T21:52 |
| status | open |
| reason | Check the simultaneous specialization of arbitrary regular probabilities and the recovery of the integral rank from the order alone. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The closed points and approximations for any countably generated algebra over the indicated field, the minimal ranks, all of (1) and both closures. |
| argument | [Argument](#argument) | Countable trees of finite restrictions, compatible field embeddings, clopen probabilities and regular couplings, and the comparison of minimal elements. |
| dependency | [The26b](../audits/literature/The26b/readme.md#yin-on-countably-generated-algebras) | Maximal ideals over an uncountable algebraically closed field. |
| dependency | [C1036](Yin_C_A1036_v1.md#atoms-and-components-of-the-rank) | Countable concentration at each finite stage. |
| dependency | [BHV08](../audits/literature/BHV08/readme.md#regular-probability-measures) | Regular probabilities from positive unital functionals. |
| dependency | [C1034](Yin_C_A1034_v1.md#statement) | Integral ranks, square identities, inequalities and continuity. |
| dependency | [C1035](Yin_C_A1035_v1.md#statement) | Characterization by ordered couplings and greatestness below a given rank. |

### Decision reviewed-minimal-elements

| Field | Value |
| --- | --- |
| date | 2026-12-20T21:58 |
| status | proved |
| reason | Countably many finite restrictions suffice simultaneously at almost every prime. Embeddings coherent along each branch give regular ordered couplings and eventually exact clopen probabilities. The edition locator uses the compilation on the title page. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The closed points and approximations for any countably generated algebra over the indicated field, the minimal ranks, all of (1) and both closures. |
| argument | [Argument](#argument) | Countable trees of finite restrictions, compatible field embeddings, clopen probabilities and regular couplings, and the comparison of minimal elements. |
| dependency | [The26b](../audits/literature/The26b/readme.md#yin-on-countably-generated-algebras) | Maximal ideals over an uncountable algebraically closed field. |
| dependency | [C1036](Yin_C_A1036_v1.md#atoms-and-components-of-the-rank) | Countable concentration at each finite stage. |
| dependency | [BHV08](../audits/literature/BHV08/readme.md#regular-probability-measures) | Regular probabilities from positive unital functionals. |
| dependency | [C1034](Yin_C_A1034_v1.md#statement) | Integral ranks, square identities, inequalities and continuity. |
| dependency | [C1035](Yin_C_A1035_v1.md#statement) | Characterization by ordered couplings and greatestness below a given rank. |
| support | [The26b](../audits/literature/The26b/readme.md#yin-on-transcendence-degree) | Transcendence bases in the countable family of intermediate fields. |
| review | [R1000](../audits/reviews/Yin_R_A1000_v1.md#finding) | All measure and rank assertions, the constructions in the nonmetrizable topology, the finite polynomial rings and the distinction between the label and the compilation of the Stacks chapter. |
