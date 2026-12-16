---
author: Yin
---

# Superlinear logarithmic loss on one fixed generating pair

The estimate in [S49](../strategies/Yin_S_A0049.md#current-question-and-mechanism) asks for a linear lower bound for pencils on fixed group elements when the integer scalar coefficients are unrestricted.
On 16 December 2026 UTC I combined the [recovery of integer vectors in C785](Yin_C_A0785_v1.md#statement) and the [simultaneous congruences in C786](Yin_C_A0786_v1.md#statement), developed in parallel for Yin.
The new triangles can use a single central element of infinite order.
The number of translations per original coordinate grows more slowly by a power of the parameter than the logarithm of the product of the primes.
The saving survives passage to a single finite presentation and linearization on just two generators.

## Statement

Use left convolution with the group trace summed on matrix diagonals.
Write \(\mathcal P\) for the integral of \(\log t\) on the positive singular values with zero omitted.
Use natural logarithms unless the base is indicated.

There is a **fixed finitely presented torsion-free group** \(V\) with a fixed generating pair \(x,y\) and no nontrivial finite-dimensional linear representations over any field, on which the following holds.
For unbounded sizes \(K\) there are integer scalar matrices \(A\) of size \(K\) and diagonal projections \(P_x,P_y\) of disjoint supports such that
\[
 \begin{split}
       M&=A+xP_x+yP_y\quad\text{has a bounded inverse on the regular Hilbert space},\\
       \det(A+XP_x+YP_y)&=\pm X^i Y^j\qquad (i,j\ge0),\\
                     \mathcal P_V(M)&\le -K^{1+10^{-11}} .
 \end{split}                                                       \tag{1}
\]
Here \(X,Y\) commute.
One can also obtain (1) for **one fixed positive odd** \(l\) and \(x=b,\ y=s^{-l}bs^l\) in the fixed finitely presented torsion-free group \(U\) of [C413](Yin_C_A0413_v1.md#two-elements-of-a-finitely-presented-group), without the generation or representation condition on \(U\).

Thus all five equivalent assertions of [C774](Yin_C_A0774_v1.md#statement) fail both for torsion-free groups and for the unrestricted class.
In particular the logarithmic weighting of translations in C774 (2) is insufficient.
The bound on the pencil size in (1) uses the constant and variable positions of a linear pencil.
The entries of \(A\) are unrestricted and their absolute sum is not controlled linearly in \(K\).
Each individual logarithm in (1) is finite.
The individual finiteness and fixed-template questions of [A0006](../tasks/Yin_T_A0006_v2.md#contract) remain separate.

## A central element for prescribed triangular relations

Take a finite connected triangle complex with vertices of three types \(O,V,W\), allowing any number of each and parallel edges.
Every triangle has edges \(\lambda:O\to V,\ \rho:O\to W,\ \xi:V\to W\), with vertices at the indicated endpoints.
Assume the links at the first type are simple bipartite graphs and those at the other two types are simple bipartite graphs of girth at least eight.
Give each triangle \(f\) an integer \(b_f\).
Take the presentation with all edge symbols as generators, no tree relations, one extra central generator \(\zeta\), and
\[
                         \lambda \xi \rho^{-1}=\zeta^{b_f} .         \tag{2}
\]
The resulting group is torsion-free and \(\zeta\) has infinite order.

Indeed, give each triangle the flat right isosceles metric with unit legs and right angle at the first vertex.
Unused edges can be given their corresponding lengths.
An angular circuit has length at least \(2\pi\) in each link by the two girth bounds.
As in the [subdivision in C607](Yin_C_A0607_v1.md#the-euclidean-triangle-complex), the triangle closures are embedded and subdivision into chains of faces gives a simplicial complex.
An old link is subdivided with unchanged angular metric, an edge midpoint has semicircles sharing endpoints or just the two directions when unused, and a face barycenter has a circle of length \(2\pi\).
The finitely many flat shapes with straight sides satisfy [Osajda and Przytycki, §1 and Theorem E](../literature/pdf/OP22.pdf#page=2).
Completeness and [Theorem 2.1](../literature/pdf/OP22.pdf#page=3) give a \(\mathrm{CAT}(0)\) universal cover.
In particular it contracts to a point by taking geodesics to the point, continuous by triangle comparison.
The fundamental group has no torsion, by the unique center of a finite orbit of deck transformations as in C607.

Killing \(\zeta\) gives the free product of the fundamental group with a finitely generated free group, by the [tree path change of generators in C782](Yin_C_A0782_v1.md#a-central-extension-for-one-direction).
In detail, choose paths \(q_A\) in a spanning tree from one base vertex to the vertices \(A\).
Use the nontrivial tree paths as new free generators and the based edge loops \(q_A e q_B^{-1}\) for nontree edges \(e:A\to B\).
This change is invertible, with trivial based loops for tree edges.
The faces give just the usual relations on based loops after conjugation.
The same change before killing \(\zeta\) gives these relations with the central corrections unchanged.
It suffices to show that the group on based loops with these corrections has an infinite central generator.

Let \(F\) be the free group on the nontree based loops and \(N\) the kernel of its map to the fundamental group.
A word of \(N\) gives a closed edge path starting at a fixed lift of the base vertex, hence a finite cellular one-cycle in the cover.
It bounds a **unique** finite cellular two-chain over the integers, since the cover is contractible and has no cells above dimension two.
Here we use [Hatcher, Corollary 2.11](../literature/pdf/Hat02--author-electronic.pdf#page=120), [Theorem 2.35](../literature/pdf/Hat02--author-electronic.pdf#page=148) and the [cellular boundary formula](../literature/pdf/Hat02--author-electronic.pdf#page=149), with orientations given by (2).
Weight the coefficients of this chain by \(b_f\) on every lift of \(f\) and sum.
This gives a homomorphism \(\theta:N\to\mathbb Z\), since cancellation of reversed paths preserves the one-chain and concatenating based closed paths adds their chains.
Conjugation by \(F\) preserves \(\theta\).
Indeed the paths to and from the translated base vertex cancel in the cycle, and a deck translate of the unique filling has the same weights.
The based boundary word of \(f\) has value \(b_f\) by taking a single lifted face.

It follows that \(\{(v,-\theta(v)):v\in N\}\) is normal in \(F\times\mathbb Z\) and intersects the second factor trivially.
The quotient realizes the corrected relations with \(\zeta\) the image of \((1,1)\).
This proves infinitude.
The kernel of killing \(\zeta\) in the original presentation is cyclic by centrality and the quotient is torsion-free by free product normal form.
This proves the assertion.

## Combining the two incidence constructions

Use the parameter \(P\) of C786, a sufficiently large power of two.
Write \(Q\) for its product of primes, \(m,n\) for the two widths and use
\[
           \delta=10^{-6},\qquad B=\lceil P^{10^{-5}}\rceil,
           \qquad \eta=1/8188 .
\]
Thus \(5m<n=O(m)\) and \(\log Q\sim P\), the latter by the number of primes chosen in \((P,16P]\).
A computation below permits arbitrary integer linear combinations and copies for free.
It charges one translation each time a single coordinate is multiplied on the left by a single group label.

For the terms of [C786 (4)](Yin_C_A0786_v1.md#statement) using lists, take equal list lengths \(q\) by padding, and a common bound \(L_0\) on uses per position.
We can take
\[
          1\le q=O(mP^\delta B\log^2 P),\qquad
          L_0\asymp P\log^2 P .
\]
Use the [simultaneous expansion of C785](Yin_C_A0785_v1.md#statement), with its \(Q,L\) equal to \(q,L_0\) here.
It specifies a polynomial number \(T\) of copies.
Take that many copies of C786 with separate edges, retaining **one common vertex** for each \(V_u\) and \(W_v\).
Use a separate apex for each original copy.
The left graph on lines \(\xi\) and main vertices \(\lambda\) in one copy is the disjoint union of the original links at its \(V_u\), so has girth at least eight.
The right graph uses the links at the \(W_v\).
Main vertices here are vertices of links, hence distinct between copies.
The list terms with a given \(\xi\) are a partial matching by the last condition in C786 (4).

Set \(m'=Tm,\ n'=Tn\).
Embed every vector of length \(n\) from a copy by zero extension into its own \(n\)-block of the \(n'\) coordinates.
Apply the expansion (2) of C785 to these vectors.
Use a single extra apex and make the left and right storage labels \(\mu,\nu\) edges from it to the \(V_u,W_v\), respectively.
Their endpoints are well-defined because a label serves only one position across copies and the position has fixed endpoint.
Omit unused labels.
For every pair supplied on a line \(\xi\) add a triangle
\[
                                \mu\xi\nu^{-1}=1 .
\]
No such pair occurs twice, so the new apex has simple bipartite link.
On each line the new pairs form a matching, so the two other kinds of links have no repeated edges.
By [the last girth assertion of C785](Yin_C_A0785_v1.md#expansion-and-the-two-incidence-graphs) they retain girth at least eight.
If no new labels are needed, omit the extra apex.
This is a connected complex since the original point edges connect each original apex to all the tips.
Use (2) with \(b_f=-\epsilon\) on the original faces of [C786 (1)](Yin_C_A0786_v1.md#statement) and zero on the added faces, obtaining a finitely presented torsion-free group \(H\).

With one common \(\zeta\), the direct sums of the identities from C786 give
\[
                         L\Pi J=QZ+(\zeta-1)D .                    \tag{3}
\]
The letters \(L,\Pi,J,Z,D\) now denote the enlarged matrices.
Here \(D\) is diagonal with group elements on the diagonal.
To compute \(Z\), use the following operations.

* For each individual term outside the lists, compute the scalar row on the input, apply the indicated edge translation, and multiply by the scalar output column.
  Sum separately for the two exponents of \(\zeta\), applying \(\zeta\) to the second output.
* For the list terms the signed expansion gives sums of
  \(a X_\mu Y_\nu^{\mathsf T}\zeta^e\mu^{-1}\nu\), with the signs absorbed into \(a\).
  Indeed \(\mu^{-1}\nu=\xi\) on the entire expansion of each matched term.
  Thus even the entries between different copies in the scalar outer products cancel as required by C785 (2).
  For each \(e=0,1\), form all \(Y_\nu^{\mathsf T}\) on the input, translate once per right label by \(\nu\), apply the integer matrix with entries given by the summed coefficients \(a\) for this exponent, translate once per left label by \(\mu^{-1}\), and form the output with columns \(X_\mu\).
  Again apply \(\zeta\) just to the second output.

The number of translations for \(Z\) is at most
\[
  O\left(m' P^{1+\delta}\log^2 P/B + TqL_0^{1-\eta}+n'\right)
                  =O\big(m' P^{1-1/200000}\big).                   \tag{4}
\]
The first exponent before logarithms is \(1-9\cdot10^{-6}\) and the second is \(1+11\cdot10^{-6}-\eta\).
Both leave room for the indicated power bound.
The matrices \(L,J\) take at most \(2Rm'\) translations together by C786 (3) with fixed \(R=2^{24}\), and \(D\) takes at most \(n'\).
The middle factor \(\Pi\) is scalar.
Every translation used here is by a single presented generator or its inverse.

### Sizes and effectivity

Here are loose polynomial bounds to make the exponent in (1) explicit.
In [the construction of the sheets](Yin_C_A0786_v1.md#permutations-of-the-sheets) the number of required symbols is \(O(P^4)\), so the length \(\ell\) used there is at most \(5\log_2 P\) eventually.
It follows that
\[
         S\le(3^{330\log_2 P}+2)^4\le P^{2200},
                \qquad m,n\le P^{2205},\qquad q\le P^{2206}
\]
for large \(P\).
The parameter \(M\) of C785 is at most \(P\), since its \(k\) is \(O(L_0^{1/2047})\).
Thus \(3Mq^2+1\le P^{4414}\) and
\[
              T=\big(M(3Mq^2+1)^2\big)^2\le P^{17660},
                    \qquad m',n'\le P^{19865}.                    \tag{5}
\]
There are \(O(mP)\) original faces per copy, each \(\xi\) occurs on a face, and the extra edges are bounded by (4).
So the number of presented generators is at most \(P^{21000}\) eventually.

These constructions can be chosen recursively for all sufficiently large powers of two.
For C786 one can enumerate primes by trial division, generate its finite matrix group by multiplication, use integer representatives for the residues and find the prescribed permutations by finite search.
The fixed integer controlling the recursive multiplication can be chosen by the integer inequality \((2b-1)^{1000000}<b^{1000001}\).
For the count \(h=\lfloor P/\log P\rfloor\) it also suffices to choose an integer within two of \(P/\log P\) by rational approximation.
Indeed the proof only uses a supply of at least \(h\) primes, the upper bound on the position uses and \(\log Q\sim P\), all unchanged with that choice by [C608](Yin_C_A0608_v1.md#primes-and-the-two-targets).
The same slack permits rounding \(L_0\) up to a power of two after computing the actual use counts and imposing a lower bound \(P(\log_2 P)^2\).
One can search the finite choices in [the deletion argument of C785](Yin_C_A0785_v1.md#counting-short-cycles) to get the required incidence graph, and use integer comparisons for the rational powers.
No test of equality in the resulting groups is required.
A fixed starting exponent beyond the finitely many exceptions suffices for existence of a recursive presentation below.

## The loss before linearization

As in [C782](Yin_C_A0782_v1.md#a-bounded-inverse-and-its-logarithm), take the free product with the free group on \(a,b\) and adjoin \(t_a,t_b\) by HNN extensions with
\(t_j\zeta t_j^{-1}=j\) for \(j=a,b\).
These use isomorphisms of infinite cyclic subgroups.
The base embeds and torsion-freeness passes by [HNN normal form and the tree argument](Yin_C_A0746_v1.md#the-hnn-extension-and-its-kernel).
Call the new group \(H_P\).
Use
\[
  T_j=(1-j^{-1})t_j,\qquad
  B_P=\begin{pmatrix}
     Q I_{m'}&0&\Pi J&0&0\\
     0&Q I_{m'}&0&\Pi J&0\\
     0&0&t_aD&0&-I_{n'}\\
     0&0&0&t_bD&-I_{n'}\\
     T_a L&T_b L&T_a Z&T_b Z&0
  \end{pmatrix},
                \qquad k_0=2m'+3n'.
\]
By (4) it takes \(O(m' P^{1-1/200000})\) translations.
The upper triangular block on the first four positions has logarithm \(2m'\log Q\).
At a last input \(y\), vanishing of the first four outputs sets the third and fourth inputs to \(w_j=D^{-1}t_j^{-1}y\) and the first two to \(-\Pi J w_j/Q\).
This leaves
\[
          \sum_{j=a,b}T_j(Z-L\Pi J/Q)w_j
                   =Q^{-1}h_* y,\qquad h_*=4-a-a^{-1}-b-b^{-1}
\]
by (3).
The [free tree bound of C479](Yin_C_A0479_v1.md#dimensions-supports-and-the-positive-target) gives \(4-2\sqrt3\le h_*\le4+2\sqrt3\).
Thus \(B_P\) has a bounded inverse.
By [bounded multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) and [unit triangular elimination](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization),
\[
      \mathcal P(B_P)=(2m'-n')\log Q+n'\mathcal P(h_*)
                   \le -\tfrac18 k_0\log Q                         \tag{6}
\]
eventually, since \(n'>5m'\).

We also have \(k_0+\|B_P\|_{\ell^1}\le Q^{10}\) for large \(P\).
Indeed the coefficient norms of \(L,J,\Pi\) are each bounded by a polynomial in \(P\) times \(Q\) by (5) and C786.
For \(Z\) use the exact identity (3) and submultiplicativity, giving at most a polynomial times \(Q^2\).
This bounds the norm of the actual matrix even when individual integers in the computation are large.

### Identity augmentation with a fixed factor

Use \(t=2^{14}\) and the [positive matrix \(T(B_P,t)\) of C560](Yin_C_A0560_v1.md#statement) on \(H_P\times \Gamma^{14}\), where \(\Gamma\) now denotes the fixed torsion-free lifted triangle group there.
Call this matrix \(C_P\).
Its size is \(t k_0\), its augmentation is the identity, and it is integral and boundedly invertible.
By C560 (1) and (6),
\[
          \mathcal P(C_P)
           \le -\tfrac14(t-1) k_0\log Q
                         +80 k_0\log(2t Q^{10})
           \le -k_0\log Q                                         \tag{7}
\]
eventually.

The [formula C560 (4)](Yin_C_A0560_v1.md#the-reducing-summands) uses only a fixed number of copies of \(B_P,B_P^*\), fixed matrices over \(\Gamma^{14}\) acting separately at each coordinate, and integer scalar operations.
The adjoint costs at most the original translation count with inverses allowed.
Indeed apply the adjoints of the successive linear operations in reverse order, accumulating the contributions from all uses of each coordinate by addition, which is free.
Equivalently a step retaining its old inputs and adding an extra output \(g x_i\) has adjoint adding \(g^{-1}\) times the extra input to coordinate \(i\).
The scalar steps remain scalar.
Consequently (4) still bounds the number of translations up to a constant, using the enlarged finite presentations.

## One fixed finite presentation

Form the free product of the groups \(H_P\times\Gamma^{14}\) over the chosen powers \(P=2^j\).
It is torsion-free by free product normal form and has a countable recursive presentation by the size and construction discussion.
Order its given generator symbols by increasing \(j\), and within each presentation use its constructed order.
By (5) and the edge count, every generator from level \(P\) has index at most \(P^{22000}\) eventually.

Use the [short words of C774](Yin_C_A0774_v1.md#counting-the-translations) on this whole countable list.
For the \(i\)-th generator \(g_i\) choose distinct positive words \(w_i\) of length at most \(1+\log_2 i\) on two fresh generators, by deleting the leading binary digit of \(i\).
Allow the empty word.
Adjoin these two generators and a third free generator \(c\) by free product.
The list \(u_i=w_i c w_i^{-1}\) is free by reduction between consecutive powers of \(c\).
The list \(g_i u_i\) is free by projection onto the new free group.
Adjoin a stable letter \(v\) with \(v^{-1}u_i v=g_i u_i\).
The HNN argument applies to these lists since they freely generate isomorphic subgroups, and gives a torsion-free group containing all the original groups.
It is generated by the four new letters.
Each original generator \(g_i=v^{-1}u_i v u_i^{-1}\) from level \(P\) has length \(O(\log P)\).
Substituting these words in the recursive presentation eliminates the old generators and keeps a recursive presentation on four letters.

By [C746](Yin_C_A0746_v1.md#statement), embed this group in one finitely presented torsion-free group.
The four generators have fixed word representatives on its finite marking.
Apply the [two-generator construction (7) of C774](Yin_C_A0774_v1.md#two-generators-and-a-scalar-determinant) to this marking and then [C561](Yin_C_A0561_v1.md#statement).
This gives one finitely presented torsion-free \(V=\langle x,y\rangle\) with the stated representation property.
The words (7) have exponent sum zero in each letter, a property preserved under further substitutions.
All translations in the computations of \(C_P\) now use words in \(x,y\) of length \(O(\log P)\) with both exponent sums zero.
Inclusions of groups preserve regular spectral measures and bounded invertibility by right cosets.

For the other assertion, apply [C413](Yin_C_A0413_v1.md#an-orbit-with-prescribed-odd-distances) to this one marked \(V\).
Its generators are given by the two prescribed words on \(b,s^{-l}bs^l\) in \(U\) for some positive odd \(l\), fixed for all levels.
Make this substitution before the following linearization.
Both exponent sums remain zero and the same length bound applies.

## Linearization with the translation count

Replace each translation by its sequence of single-letter operations.
There are now \(O(m'P^{1-1/200000}\log P)\) such steps.
Between successive steps every available scalar combination can be expressed integrally in the original inputs and the outputs of earlier single-letter steps.
Keep only those inputs and outputs as coordinates.
This costs no variables for the scalar operations.

At each step take a fresh coordinate \(z\) equal to the needed combination by a defining equation and a fresh output \(w\).
For letter \(x\) impose \(xz-w=0\), and for \(x^{-1}\) impose \(xw-z=0\).
Use \(y\) in the same manner.
Append equations saying that the final scalar combinations giving \(C_P\) vanish.
The system is square, and the auxiliary block is triangular with diagonal entries signed group units.
Its Schur complement is \(C_P\).
Each positive variable letter occurs once in its own row and column, so permutations put all letter occurrences on the diagonal with coefficient \(+1\).
This yields \(M\) as in (1), boundedly invertible with logarithm (7) by the same determinant formulas as in (6).

Over the commuting Laurent ring every full translation word evaluates to one.
The Schur complement there is therefore the augmentation of \(C_P\), which is the identity.
The auxiliary determinant is a signed monomial with nonnegative exponents, since each inverse step used the positive letter as pivot.
This gives the determinant identity in (1).

For both choices of pair the size satisfies, for large \(P\),
\[
 t k_0\le K\le t k_0+O(m'P^{1-1/200000}\log P)
           \le m' P^{1-1/400000}\le P^{21000}.
\]
In particular \(K\) tends to infinity.
Equation (7), \(\log Q\sim P\) and \(k_0\ge 2m'\) give
\[
       -\mathcal P(M)/K\ \ge\ P^{1/400000}
                           \ \ge\ K^{10^{-11}}
\]
eventually.
This proves (1).

### Consequences and scope

By [C769](Yin_C_A0769_v1.md#statement), the group \(V\) admits no finite rate for any finite generating set.
Indeed the two fixed generators can be written in any such set with bounded lengths, so a finite rate would give a linear bound on (1).
The same holds for \(U\) using the one fixed pair there.
In particular the hypothesis of [C726 (1)](Yin_C_A0726_v1.md#statement) cannot be imposed on all fixed markings of finitely presented torsion-free groups.
This gives no failure of the conclusion on complex rank convergence in C726.
The loss per translation comes from taking scalar operations for free.
Bounds depending on their integer sizes, in particular the separate linear coefficient estimate in C774, require a different argument.

## Sources and scope of inspection

The metric input is the [scope of C607](Yin_C_A0607_v1.md#sources-and-scope), with the links checked here and in C785 and C786.
The maximal tree and covering arguments use the [Hatcher statements inspected for the triangle complexes](../audits/literature/Hat02/readme.md#yin).
I also checked the three homology statements cited above on pp. 111, 139 and 140 of that electronic copy.
The normal form, determinant, two-generator embedding and augmentation inputs are used at their cited scopes.
I did not audit the full general source proofs afresh.

## Current assessment

[Selected decision](#decision-reviewed-superlinear-loss)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T13:28 |
| status | open |
| reason | Check the central kernel, combined link graphs, matrix computation, exponent margins and uniformity of the two fixed groups and pairs. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equation (1), both fixed pairs and the five failed tests, with the restrictions on scalar complexity. |
| argument | [Central extension](#a-central-element-for-prescribed-triangular-relations) | Metric links, cellular fillings, conjugation and infinite order in (2). |
| argument | [Merged graphs](#combining-the-two-incidence-constructions) | Common tips, new faces, signed expansion, identity (3) and the costs (4). |
| argument | [Sizes](#sizes-and-effectivity) | Polynomial bounds (5), choice of primes and recursive construction. |
| argument | [Logarithm](#the-loss-before-linearization) | HNN extensions, Schur complement, coefficient norm and (6). |
| argument | [Augmentation](#identity-augmentation-with-a-fixed-factor) | Transfer to (7) and cost of the adjoints. |
| argument | [One group](#one-fixed-finite-presentation) | Countable embedding, word lengths, balanced representatives and the orbit substitution. |
| argument | [Linearization](#linearization-with-the-translation-count) | Auxiliary pivots, regular inverse, scalar determinant and the exponent in (1). |
| argument | [Scope](#consequences-and-scope) | Fixed generating sets, limits for rank questions and the separate coefficient bound. |
| dependency | [C785](Yin_C_A0785_v1.md#statement) | Both graph conclusions, matching, simultaneous vector expansion and number of copies. |
| dependency | [C786](Yin_C_A0786_v1.md#statement) | Grids for several primes, main links, list bounds, congruence and coefficient norm. |
| dependency | [C607](Yin_C_A0607_v1.md#the-euclidean-triangle-complex) | Subdivision and fixed point argument. |
| dependency | [Osajda and Przytycki](../literature/pdf/OP22.pdf#page=2) | Flat simplicial criterion, completeness and [Theorem 2.1](../literature/pdf/OP22.pdf#page=3). |
| dependency | [Hatcher](../audits/literature/Hat02/readme.md#yin) | Covering and tree statements, homotopy invariance, cellular comparison and oriented boundary formula. |
| dependency | [C608](Yin_C_A0608_v1.md#primes-and-the-two-targets) | Quantitative supply of primes. |
| dependency | [C782](Yin_C_A0782_v1.md#statement) | Free product after killing a central generator and the determinant construction with one modulus. |
| dependency | [C479](Yin_C_A0479_v1.md#dimensions-supports-and-the-positive-target) | Bounds for the free tree operator. |
| dependency | [C560](Yin_C_A0560_v1.md#statement) | Fixed group, identity augmentation and logarithmic error in the positive matrix. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded determinant multiplication. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Unit triangular factors. |
| dependency | [C746](Yin_C_A0746_v1.md#statement) | Finite presentation preserving torsion-freeness and [HNN embedding](Yin_C_A0746_v1.md#the-hnn-extension-and-its-kernel). |
| dependency | [C774](Yin_C_A0774_v1.md#statement) | Five tests, short conjugates, balanced word substitution and scalar determinant calculation. |
| dependency | [C561](Yin_C_A0561_v1.md#statement) | Two-generator representation property and preservation of finite presentability. |
| dependency | [C413](Yin_C_A0413_v1.md#two-elements-of-a-finitely-presented-group) | One odd distance carrying the fixed recursively presented pair. |
| dependency | [C769](Yin_C_A0769_v1.md#statement) | Passing a finite rate from another generating set. |
| support | [C726](Yin_C_A0726_v1.md#statement) | Hypothesis for convergence of complex ranks. |

### Decision reviewed-superlinear-loss

| Field | Value |
| --- | --- |
| date | 2026-12-16T13:37 |
| status | proved |
| reason | The three link checks give an infinite central generator and honor every signed expansion with one edge multiplier. Both translation costs leave a power saving after integer linearization. The same finite presentation and the same pair suffice at every size, even with bounded inverses and the prescribed commuting determinant. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equation (1), both fixed pairs and the five failed tests, with the restrictions on scalar complexity. |
| argument | [Central extension](#a-central-element-for-prescribed-triangular-relations) | Metric links, cellular fillings, conjugation and infinite order in (2). |
| argument | [Merged graphs](#combining-the-two-incidence-constructions) | Common tips, new faces, signed expansion, identity (3) and the costs (4). |
| argument | [Sizes](#sizes-and-effectivity) | Polynomial bounds (5), choice of primes and recursive construction. |
| argument | [Logarithm](#the-loss-before-linearization) | HNN extensions, Schur complement, coefficient norm and (6). |
| argument | [Augmentation](#identity-augmentation-with-a-fixed-factor) | Transfer to (7) and cost of the adjoints. |
| argument | [One group](#one-fixed-finite-presentation) | Countable embedding, word lengths, balanced representatives and the orbit substitution. |
| argument | [Linearization](#linearization-with-the-translation-count) | Auxiliary pivots, regular inverse, scalar determinant and the exponent in (1). |
| argument | [Scope](#consequences-and-scope) | Fixed generating sets, limits for rank questions and the separate coefficient bound. |
| dependency | [C785](Yin_C_A0785_v1.md#statement) | Both graph conclusions, matching, simultaneous vector expansion and number of copies. |
| dependency | [C786](Yin_C_A0786_v1.md#statement) | Grids for several primes, main links, list bounds, congruence and coefficient norm. |
| dependency | [C607](Yin_C_A0607_v1.md#the-euclidean-triangle-complex) | Subdivision and fixed point argument. |
| dependency | [Osajda and Przytycki](../literature/pdf/OP22.pdf#page=2) | Flat simplicial criterion, completeness and [Theorem 2.1](../literature/pdf/OP22.pdf#page=3). |
| dependency | [Hatcher](../audits/literature/Hat02/readme.md#yin) | Covering and tree statements, homotopy invariance, cellular comparison and oriented boundary formula. |
| dependency | [C608](Yin_C_A0608_v1.md#primes-and-the-two-targets) | Quantitative supply of primes. |
| dependency | [C782](Yin_C_A0782_v1.md#statement) | Free product after killing a central generator and the determinant construction with one modulus. |
| dependency | [C479](Yin_C_A0479_v1.md#dimensions-supports-and-the-positive-target) | Bounds for the free tree operator. |
| dependency | [C560](Yin_C_A0560_v1.md#statement) | Fixed group, identity augmentation and logarithmic error in the positive matrix. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded determinant multiplication. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Unit triangular factors. |
| dependency | [C746](Yin_C_A0746_v1.md#statement) | Finite presentation preserving torsion-freeness and [HNN embedding](Yin_C_A0746_v1.md#the-hnn-extension-and-its-kernel). |
| dependency | [C774](Yin_C_A0774_v1.md#statement) | Five tests, short conjugates, balanced word substitution and scalar determinant calculation. |
| dependency | [C561](Yin_C_A0561_v1.md#statement) | Two-generator representation property and preservation of finite presentability. |
| dependency | [C413](Yin_C_A0413_v1.md#two-elements-of-a-finitely-presented-group) | One odd distance carrying the fixed recursively presented pair. |
| dependency | [C769](Yin_C_A0769_v1.md#statement) | Passing a finite rate from another generating set. |
| support | [C726](Yin_C_A0726_v1.md#statement) | Hypothesis for convergence of complex ranks. |
| review | [R739](../audits/reviews/Yin_R_A0739_v1.md#finding) | Independent review of the central extension, incidence identities, both costs, effectivity, logarithm, embeddings, exponent and both fixed pairs. |
