---
author: Yin
---

# A gap in the growth of the number of nonzero coefficient words

Count each word separately, even if its product agrees with that of another word.
Subexponential growth forces a rational matrix family to split along an invariant flag into cycles with invertible transitions and zero families.
A quantitative gap gives a finite test.
An additional square norm condition on integral matrices makes the returns around the cycles periodic.

I developed this criterion for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The count concerns the coefficient matrices alone and precedes any choice of group elements.

## Statement

Let \(n,q\ge1\) and \(M_1,\ldots,M_q\in M_n(\mathbb Q)\).
For a word \(w=i_1\cdots i_k\) write \(M_w=M_{i_1}\cdots M_{i_k}\), with empty product \(I\), and set
\[
           b_k=\#\{w: |w|=k,\ M_w\ne0\},\qquad
           \beta=\limsup_{k\to\infty} b_k^{1/k}.
\]
The following conditions are equivalent.

1. \(\beta\le1\).
2. In some rational basis the matrices are simultaneously block upper triangular with diagonal families of the following two types.
   A zero family acts on a line.
   In a cycle the space is a direct sum of \(p\) nonzero rational spaces \(V_j\) indexed modulo \(p\).
   On \(V_j\) exactly one letter acts nontrivially and it maps \(V_j\) isomorphically to \(V_{j-1}\).
   The same letter may occur at several positions.
3. \(b_k\le B_k=n^{n+1}(q+1)^{n-1}(k+1)^{n-1}\) for all \(k\ge0\).

If the conditions fail then \(\beta\ge2^{1/(3n-2)}\).
In fact \(b_{m(3n-2)}\ge2^m\) for every \(m\ge1\).
Thus the single comparison with \(B_{m(3n-2)}\) at any \(m\) such that \(2^m>B_{m(3n-2)}\) decides the conditions.

Suppose further that the \(M_i\) are integral.
Then
\[
                   \rho\left(c\mapsto\sum_i M_i^* c M_i\right)\le1     \tag{1}
\]
holds precisely when a decomposition in condition 2 exists with every cycle return of finite order.
The return is the composition of the \(p\) successive isomorphisms starting on one \(V_j\).

## Argument

### Bounded gaps between prescribed words

Use a maximal rational flag of common invariant subspaces.
Consider a nonzero irreducible family \(D_i\) on a successive quotient of dimension \(d\).
Write \(a_k\) for its number of nonzero words of length \(k\).
Every contiguous factor of a nonzero word is nonzero.
The common kernel of the \(D_i\) is invariant and proper, hence zero.
The sum of their images is invariant and nonzero, hence the whole space.
These two observations give left and right extensions of every nonzero word by one letter, so \(a_k\) is nondecreasing from \(a_0=1\).

Any two nonzero words \(u,v\) can be joined in order by a word \(w\) of length at most \(d-1\) with \(D_uD_wD_v\ne0\).
Indeed take a nonzero vector in the image of \(D_v\).
The spans of its translates by words of length at most \(j\) increase strictly until they fill the space, since equality at one step gives an invariant subspace.
At \(j=d-1\) some translate therefore escapes \(\ker D_u\).
Taking one such bridge for each pair and recovering the pair from the initial and final segments gives
\[
                a_k a_l\le \sum_{j=0}^{d-1}a_{k+l+j}
                                     \le d\,a_{k+l+d-1}.             \tag{2}
\]

If every increase is strict then \(a_{2d-1}\ge2d\).
Iteration of (2) gives \(a_{m(3d-2)-(d-1)}\ge d\,2^m\) for every \(m\ge1\).
Since \(b_k\ge a_k\) for this diagonal family and \(a_k\) is nondecreasing, this gives the claimed exponential lower bound.
It remains to analyze equality at any step.

### The unique extensions give linear subspaces

Suppose \(a_k=a_{k+1}\) for some \(k\ge1\).
Equality at \(k=0\) also leads to this situation, since then only one letter is nonzero and extensions exist at all lengths.
Each nonzero word of length \(k\) has exactly one one-letter extension on each side.
In the directed graph with these words for vertices and the nonzero words of length \(k+1\) as edges from prefix to suffix, every vertex has one outgoing and one incoming edge.
The bridge property makes the graph strongly connected by following successive windows in \(uwv\).
It is therefore a single directed cycle of length \(p=a_k\).
All longer extensions in either direction are unique by sliding the length \(k\) window, with existence from extendability.

Write the vertices as \(w_j\) in cyclic order and put \(V_j=\operatorname{im}D_{w_j}\).
For each \(j\), a nonzero \(D_i V_j\) is possible only for the unique preceding letter, and that image lies in \(V_{j-1}\).
Thus \(\sum_j V_j\) is invariant, so is the entire quotient.
This sum is direct.
Indeed each word of length \(k\) can act nontrivially on at most one \(V_j\), by uniqueness of the next \(k\) letters.
The common kernel of all length \(k\) products is zero, by iterating the common kernel assertion for single letters.
Applying all length \(k\) products to a zero sum of vectors from these spaces therefore kills each vector separately and forces each to vanish.
Finally \(\sum_i\operatorname{im}D_i\) is the entire space, so the unique map from \(V_j\) to \(V_{j-1}\) is onto.
Going around the cycle forces equality of dimensions and gives isomorphisms.
Any zero irreducible family acts on a single line.
This proves condition 2 from condition 1.

### Counting paths and testing the square norm

Given condition 2, regard each \(V_j\) and each zero line as one position.
There are at most \(n\) positions in total.
Expand a product into paths through these positions, reading letters from right to left.
There are at most \(n-1\) moves between different diagonal blocks because of triangularity.
Within any block the next position and letter are forced whenever a step is possible.
For each nonzero word choose a nonzero path term.
Its starting position, the times of the moves between blocks, their letters and their target positions determine the word.
Hence
\[
             b_k\le n\sum_{j=0}^{n-1}\binom{k}{j}(qn)^j\le B_k .
\]
This proves condition 3, which implies condition 1.
The failing alternative and the finite test now follow from (2) and the flag construction.
When condition 2 holds, one may also obtain such a basis by enumerating rational bases and testing the finitely many block sizes and letter assignments at each basis.

For integral input assume (1).
The sum \(\sum_{|w|=k}\|M_w\|_{\rm HS}^2\) is the trace of the \(k\)-th iterate of the map at \(I\) and is polynomially bounded by Jordan form.
Each nonzero word contributes at least one.
Thus condition 1 holds and the preceding proof supplies a rational flag with irreducible quotients.

For a cycle on such a quotient choose a starting space \(V_j\) and let \(H\) be its return.
A nonzero proper rational invariant subspace for \(H\) would propagate around the cycle by the isomorphisms to a proper nonzero invariant direct sum for the family.
Thus \(H\) is irreducible over \(\mathbb Q\).
It preserves a full lattice in \(V_j\) in the sense of mapping it into itself.
Indeed intersect the rational flag spaces with \(\mathbb Z^n\), pass to the lattice on the quotient and intersect it with \(V_j\).
The return is a product of the induced integral actions restricted to \(V_j\).
Its powers are polynomially bounded, since they are restrictions of word products on that quotient in a fixed basis.
All its eigenvalues have modulus at most one and its nonzero integral determinant has modulus at least one, so all moduli are one.
Its minimal polynomial is irreducible since any nonzero vector generates the space as a simple \(\mathbb Q[x]\)-module.
This polynomial is separable in characteristic zero.
Hence \(H\) is diagonalizable over \(\mathbb C\), with bounded powers.
In a lattice basis these powers are integral, so two powers coincide and \(H\) has finite order.

Conversely, if condition 2 holds with returns of finite order then the products along all uninterrupted portions within a diagonal block are uniformly bounded, by division into full turns and a remainder.
The path count above also bounds the total number of nonzero path terms over all words.
Each term is bounded in norm by a constant since there are at most \(n-1\) changes and only finitely many transition matrices.
Thus the sum of squared Hilbert–Schmidt norms of the products is polynomially bounded, also in the original basis by equivalence of norms.
The map in (1) is positive, so each iterate has norm bounded by twice the norm of its value at \(I\) using real and imaginary parts of contractions.
The polynomial trace bound now gives (1).

## Current assessment

[Selected decision](#decision-reviewed-coefficient-cycles)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T16:39 |
| status | open |
| reason | The classification and the quantitative bound await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Growth gap, finite test, rational cycle decomposition and periodic returns under the integral square norm condition. |
| argument | [Argument](#argument) | Short bridges, unique extensions, quotient spaces, path count and lattice argument. |

### Decision reviewed-coefficient-cycles

| Field | Value |
| --- | --- |
| date | 2026-12-24T16:42 |
| status | proved |
| reason | The short bridges force either a quantitative growth gap or periodic transitions on every irreducible quotient. R1672 checks both directions. The direct lattice argument for periodic returns is a matrix version of the finiteness argument for Kronecker’s theorem recalled in [Boyd, p. 129](../literature/pdf/Boy78--kronecker.pdf#page=1). |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Growth gap, finite test, rational cycle decomposition and periodic returns under the integral square norm condition. |
| argument | [Argument](#argument) | Short bridges, unique extensions, quotient spaces, path count and lattice argument. |
| review | [R1672](../audits/reviews/Yin_R_A1672_v1.md#finding) | Independent inspection of the full classification, finite test and integral case. |
