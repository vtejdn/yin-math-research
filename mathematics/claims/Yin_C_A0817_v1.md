---
author: Yin
---

# Complete mate graphs force polynomial growth

In the counting argument of [C813](Yin_C_A0813_v1.md#statement) for [A0002](../tasks/Yin_T_A0002_v2.md#contract), retaining just the numbers of incoming cliques can leave an exponential factor.
Retain their actual index sets instead.
When the counts are unchanged we can recover the index sets one step earlier, and make the same choice of backward translation at every vertex with the given sets.
This removes the exponential factor and excludes the complete case altogether.

## Statement

Let \(A=\{a_1,\ldots,a_m\}\) and \(B=\{b_1,\ldots,b_n\}\) be nonempty finite subsets of a group.
Use distinct labels on each side.
Suppose the following hold.

* Each product \(a_i b_j\) occurs in exactly two cells.
  Call those cells mates.
* Every two distinct rows occur together on some mates, and the same holds for every two distinct columns.

Put \(S=(A^{-1}A)\setminus\{1\}=(BB^{-1})\setminus\{1\}\) and \(H=\langle S\rangle\).
The hypotheses imply this equality and \(|m-n|\le1\).
For the word metric on \(H\) with generators \(S\), the following hold.

1. If \(m\ne n\), the diameter is at most \(\min(m,n)\).
2. If \(m=n\), then
   \[
                         |B_S(r)|=O_m((1+r)^{2m}).                              \tag{1}
   \]

Consequently \(H\) is virtually nilpotent and contains a nonidentity element of finite order.
**No such table exists in a torsion-free group.**
This uses neither an amenability assumption nor a choice of coefficients for a complex zero product.
It leaves open tables with a missing pair on at least one side, as well as general product multiplicities.

## Argument

### Two maps on the labels

A mate \((h,l)\) of \((i,j)\) has \(h\ne i\) and \(l\ne j\), and
\[
                             a_i^{-1}a_h=b_j b_l^{-1}.
\]
Thus both sizes are at least two and completeness gives the asserted equality of the difference sets.
The normalized sets \(a_1^{-1}A\) and \(Bb_1^{-1}\) lie in \(H\) and have the same mating and differences.
Use these normalizations so both contain the identity.

For fixed \(j\) let \(\pi_j(i)=l\), and for fixed \(i\) let \(\sigma_i(j)=h\).
These are onto the other \(n-1\) columns and the other \(m-1\) rows respectively.
This proves the size condition.
For \(m=n\), each map has just one value taken twice and all other values in its range taken once.

As in [C813](Yin_C_A0813_v1.md#cliques-through-a-group-element), in the Cayley graph with edges from \(u\) to \(us\) for \(s\in S\) use
\[
                     R_i(u)=u a_i^{-1}A,\qquad Q_j(u)=u b_j B^{-1}.
\]
These are cliques and every edge lies in at least one of each kind.
We always count **indices**, even if two translates within a family coincide.
At \(u\) the intersection of \(R_i(u)\) and \(Q_j(u)\) consists of \(u\) and just the vertex
\[
                    u a_i^{-1}a_{\sigma_i(j)}
                          =u b_j b_{\pi_j(i)}^{-1}.                              \tag{2}
\]
Indeed each other vertex in the intersection gives a mate.
The vertex in (2) has label \(\sigma_i(j)\) in the row clique and label \(\pi_j(i)\) in the column clique, and those indices based there specify the same two cliques.

### Moving out one step

Write \(|u|\) for the distance from 1, and let \(I(u),J(u)\) be the indices of the row and column cliques at \(u\) meeting the preceding sphere.
Use empty sets at 1.
Put \(a(u)=|I(u)|,\ b(u)=|J(u)|\).
Both are positive away from 1.

Consider adjacent \(u,v\) at distances \(r,r+1\).
All vertices in a common clique have distance \(r\) or \(r+1\).
In a common column clique \(Q_j(u)\) let \(p\) be the number at distance \(r\).
For each \(i\in I(u)\), (2) has distance \(r\), since \(R_i(u)\) contains a point at distance \(r-1\).
Thus these \(p\) vertices include \(u\) and all vertices with column labels in \(\pi_j(I(u))\).
At \(v\), every one of the \(p\) vertices is obtained from some incoming row index by (2), by surjectivity for the column label of \(v\).
It follows that
\[
                  1+|\pi_j(I(u))|\le p\le a(v).                                \tag{3}
\]
For a common row clique \(R_i(u)\) the analogous number \(q\) satisfies
\[
                  1+|\sigma_i(J(u))|\le q\le b(v).                              \tag{4}
\]

If \(m=n+1\) then \(\sigma_i\) is bijective onto the other rows.
Hence \(b(v)\ge b(u)+1\) at every step of a shortest path.
Since \(b\le n\) this proves the diameter bound.
If \(n=m+1\) apply (3) instead.

For the rest assume \(m=n\).
By the single repetition, (3) and (4) imply
\[
                       a(u)\le p\le a(v),\qquad b(u)\le q\le b(v).               \tag{5}
\]

### Recovering the two sets

Call a vertex \(v\) away from 1 regular for this count if all its neighbors on the preceding sphere have the same two **sizes** as \(v\).
Take such a vertex with \(I=I(v), J=J(v)\).
Choose \(i=\min I,\ j=\min J\).
Write \(h=\sigma_i(j)\), \(l=\pi_j(i)\) and set
\[
                             u=v a_i^{-1}a_h=v b_j b_l^{-1}.                    \tag{6}
\]
We show that \(u\) is on the preceding sphere and that \((I(u),J(u))\) is determined by \((I,J)\) alone.

Indeed \(Q_j(v)\) contains some vertex of the preceding sphere.
Apply (5) with that vertex at the lower distance.
Regularity forces \(p=|I|\).
All these \(p\) vertices must be reached by the \(|I|\) row indices at \(v\) in \(I\), each supplying just one vertex by (2).
Therefore every such index reaches the preceding sphere.
In particular \(u\) does so, and the whole set of column labels there in this clique is
\[
                                  P=\pi_j(I).
\]
The column clique at \(u\) with index \(l\) is this same clique.
Its labels agree point by point, since \(u b_l=v b_j\).
Every \(i'\in I(u)\) satisfies \(\pi_l(i')\in P\setminus\{l\}\) by the lower-distance argument in (3).
The latter set has size \(|I|-1\).
Its full preimage under \(\pi_l\) has size at most \(|I|\) by the single repetition.
Since \(|I(u)|=|I|\), this is exactly \(I(u)\).
The row argument with \(R_i(v)=R_h(u)\) gives the other set, so
\[
        I(u)=\pi_l^{-1}\big(\pi_j(I)\setminus\{l\}\big),\qquad
        J(u)=\sigma_h^{-1}\big(\sigma_i(J)\setminus\{h\}\big).                   \tag{7}
\]
These preimages use only the table.
The same argument works for any chosen pair in \(I\times J\).

### Counting and torsion

Let \(M_t(r)\) be the maximum, over all fixed pairs of index sets of total size \(t\), of the number of vertices on sphere \(r\) with those **exact** sets.
For regular vertices of any one pair at radius \(r+1\), (6) is a single right translation and hence injective.
By (7) its image is in one pair of total size \(t\) at radius \(r\).
Every other vertex of that pair at radius \(r+1\) has some neighbor of smaller total size at radius \(r\), by (5).
The degree is at most \(m^2\), and there are at most \(4^m\) pairs of sets.
Thus for \(2\le t\le2m\),
\[
           M_t(r+1)\le M_t(r)+m^2 4^m\sum_{s<t}M_s(r).                          \tag{8}
\]
Here \(M_0\) is supported at zero with value one, and \(M_1=0\).
Summing (8) first gives \(M_2(r)=O_m(1)\), and then by induction \(M_t(r)=O_m((1+r)^{t-2})\).
Summing over the pairs and the radii proves (1).

The diameter bound gives finiteness in the unequal case.
In the equal case [Gromov's theorem, Löh, Theorem 6.3.1](../literature/pdf/Loh17--author.pdf#page=191), gives virtual nilpotence.
In either case \(H\) is elementary amenable, taking the normal core of a finite-index nilpotent subgroup and using its abelian series.
If it were torsion-free, [Kropholler, Linnell and Moody, Theorem 1.4](../audits/literature/KLM88/Yin_U001.md#klm88-u001) would make \(\mathbb F_2 H\) a domain.
But the two nonzero sums of the normalized labels satisfy
\[
                \left(\sum_i a_i\right)\left(\sum_j b_j\right)=0
                                    \quad\text{in }\mathbb F_2 H
\]
by the multiplicity two condition.
This proves the torsion assertion.

## Current assessment

[Selected decision](#decision-reviewed-complete-mate-graphs)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T18:20 |
| status | open |
| reason | The reconstruction of the earlier sets, the growth bound and the torsion conclusion await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Arbitrary groups, both size cases and exclusion of all complete pair tables in torsion-free groups. |
| argument | [Argument](#argument) | Indexed cliques, the two bounds, recovery in (6)–(7), counting and the group ring over the two-element field. |
| dependency | [Loh17](../literature/pdf/Loh17--author.pdf#page=191) | Gromov's theorem as stated in Theorem 6.3.1, p. 179. |
| dependency | [KLM88](../audits/literature/KLM88/Yin_U001.md#klm88-u001) | Theorem 1.4 with the coefficient field of two elements. |
| support | [C813](Yin_C_A0813_v1.md#decision-reviewed-growth) | Indexed clique and shortest path argument, with the count replaced here by (7)–(8). |

### Decision reviewed-complete-mate-graphs

| Field | Value |
| --- | --- |
| date | 2026-12-16T18:24 |
| status | proved |
| reason | One backward translation for each pair of index sets lands in a single earlier pair whenever the sizes stay constant. This gives polynomial growth and the normalized sums over the two-element field contradict the domain theorem in the torsion-free case. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Arbitrary groups, both size cases and exclusion of all complete pair tables in torsion-free groups. |
| argument | [Argument](#argument) | Indexed cliques, the two bounds, recovery in (6)–(7), counting and the group ring over the two-element field. |
| dependency | [Loh17](../literature/pdf/Loh17--author.pdf#page=191) | Gromov's theorem as stated in Theorem 6.3.1, p. 179. |
| dependency | [KLM88](../audits/literature/KLM88/Yin_U001.md#klm88-u001) | Theorem 1.4 with the coefficient field of two elements. |
| support | [C813](Yin_C_A0813_v1.md#decision-reviewed-growth) | Indexed clique and shortest path argument, with the count replaced here by (7)–(8). |
| review | [R770](../audits/reviews/Yin_R_A0770_v1.md#finding) | The full statement and proof in both size cases, including coincident translates, the inverse images and the two external inputs. |
