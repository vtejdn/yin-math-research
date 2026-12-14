---
author: Yin
---

# Weighted projective incidence identities over composite moduli

The main researcher for Yin developed this deduction on 14 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S25](../strategies/Yin_S_A0025.md#a-common-row-at-several-moduli).
The [common row in C605](Yin_C_A0605_v1.md#a-common-row) suggests allowing arbitrary coefficients on the left of the signed products of Mghirbi and Douglas while keeping the two right sides small.
We test the resulting factorization of intersection sums prior to passing to group labels.
For the full projective type systems the intersection weights are forced to be constant, even over a ring with zero divisors.
This also determines which prime powers can support a nontrivial unit equation at the root.

## Statement

Let \(\mathcal P\) be a finite projective plane of order \(Q\ge2\).
Use its points as ordinary letters and adjoin a disjoint finite set \(E\) of extra letters.
Let the alphabet carry a fixed-point-free involution \(t\mapsto\bar t\) sending each extra letter to an ordinary letter.
On each of two sides take a finite list of sets called types, with repetitions allowed.
Each type \(A_i\) or \(B_j\) is a line together with some extras.
On **each** side require that every plain line occurs and that the extras appearing across the types cover \(E\).
Define
\[
                 d=\gcd\big(Q,\ |A_i\cap B_j\cap E|\ (i,j)\big),
\]
so \(d=Q\) if all the displayed counts vanish.
For \(n\ge2\) and \(c_t=c_{\bar t}\) in \(\mathbb Z/n\mathbb Z\) put
\[
                      M_{ij}(c)=\sum_{t\in A_i\cap B_j}c_t .
\]

**The equality \(M(c)=\alpha\beta^{\mathsf T}\) for some column vectors over \(\mathbb Z/n\mathbb Z\) holds if and only if**
\[
                         c_t=\lambda\ \text{for all }t,\qquad
                                      d\lambda=0 .                     \tag{1}
\]
In that case \(M(c)\) has all entries equal to \(\lambda\).
The factors themselves need not have unit entries.
In particular if the coefficients together generate the unit ideal then \(n\mid d\).
This is a calculation for a single product of a column and a row, without a rank convention over composite rings.

For an odd prime \(p\), use the full families in [Mghirbi and Douglas, arXiv v1, Definition 6.2, p. 19](../literature/pdf/MD26.pdf#page=19), or their full non-root families in [Definition 7.1, p. 24](../literature/pdf/MD26.pdf#page=24) with the pairing of [Lemma 7.5, p. 26](../literature/pdf/MD26.pdf#page=26).
In both applications \(d=p\).
Thus the factorization is possible only for constant coefficients killed by \(p\), and every such constant works.

### A unit at the root

In the second application write \(A\) for the first list including one root \(r\), \(B\) for the second list of non-root types, as specified below.
Use the same notation \(M^{AA},M^{AB}\) for the two choices of sides.
Suppose
\[
      M^{AA}(c)=\alpha\beta^{\mathsf T}+u e_r e_r^{\mathsf T},
                  \qquad M^{AB}(c')=\alpha\gamma^{\mathsf T},
                      \qquad u\in(\mathbb Z/n\mathbb Z)^\times ,         \tag{2}
\]
where \(e_r\) is the coordinate column at the root.
Both weight lists satisfy inverse symmetry.
They may differ.

For every prime power \(l^a\) exactly dividing \(n\), the reductions of (2) to this component are as follows.

* If \(l^a=p\), one possibility is
  \[
               c_t=u,\quad c'_t=\lambda',\quad
               \alpha_i=h,\quad \beta_i=u/h,\quad
                       \gamma_j=\lambda'/h                             \tag{3}
  \]
  with arbitrary unit \(h\) and arbitrary \(\lambda'\) in the component.
* The only other possibility, and the only one at every \(l^a\ne p\), is
  \[
       c=c'=0,\quad\alpha=h e_r,\quad
                 \beta=-u h^{-1}e_r,\quad\gamma=0                       \tag{4}
  \]
  with \(h\) a unit.

These choices can be made independently on the prime-power components.
In particular at \(n=p^a\) for \(a\ge2\), the root equation permits no nonzero right column \(\gamma\).
For a general modulus put
\[
                     n_0=\begin{cases}n/p& p\mid n,\ p^2\nmid n,\\
                                       n&\text{otherwise}.\end{cases}
\]
Then \(\gamma\) vanishes modulo \(n_0\).
For any group and any labels \(h_j\), every integral group polynomial \(Z\) lifting \(\sum_j\gamma_j h_j^{-1}\) modulo \(n\) consequently satisfies
\[
                          Z=0\qquad\text{or}\qquad
                          \|Z\|_{\ell^1}\ge n_0 .                       \tag{5}
\]
This holds after any coincidences among the labels and also for a sum restricted to a sublist.

### Scope for group-ring constructions

These statements concern type identities on the specified lists.
They apply to complete components separately whenever their type lists satisfy the same hypotheses, including all the indicated types in the two applications.
Positivity of the multiplicities in a graph before taking components does not imply this for each component.
The results do not cover cancellations relying only on additional equalities in the group, or on weights varying from edge to edge for a single letter.
They do not rule out the condition of C605 on a different construction or settle the general determinant question.

## Argument

### Factoring the intersection sums

First take \(n=l^a\).
If all \(c_t\) vanish the result holds.
Otherwise take the largest \(b<a\) for which all are divisible by \(l^b\).
There is an ordinary point \(x\) at which the valuation is exactly \(b\), since every extra weight also occurs on an ordinary point.
Two different plain lines through \(x\) intersect precisely there.
Thus the minimum valuation of the entries of \(M(c)\), with zero assigned valuation \(a\), is \(b\).

If \(M(c)=\alpha\beta^{\mathsf T}\), the minimum valuations of the two columns therefore add to \(b\).
Divide each column by its respective power of \(l\), and all weights by \(l^b\), working modulo \(l^{a-b}\).
This is well defined at the indicated precision, since either column was divided by a power at most \(l^b\).
The resulting product identity still holds, and \(c_x\) in the new notation is a unit.

Select one occurrence of each plain line on each side.
For two distinct lines through \(x\) we have
\[
                         \alpha_L\beta_{L'}=c_x .
\]
In particular the factors on the pencil of lines through \(x\) are units.
Any two rows on the pencil can be compared using a third line for the column, since \(Q+1\ge3\).
Thus the row factors there are equal, and so are the column factors.
Write their respective common values as \(h,k\), with \(hk=c_x\).

For another point \(y\), choose two distinct lines \(M,N\) through \(y\) different from the line \(xy\).
Neither contains \(x\).
Pairing with \(xy\) gives \(\alpha_M k=c_y=h\beta_N\), while \(\alpha_M\beta_N=c_y\).
Hence
\[
                              c_y^2=c_x c_y .
\]
The only idempotents of \(\mathbb Z/l^{a-b}\mathbb Z\) are zero and one, since one of any two consecutive integers is prime to \(l\) when the other is divisible by \(l\).
Thus \(c_y\) is either zero or \(c_x\).
On any plain line not through \(x\), all the weights are equal by pairing that row with the different lines through \(x\).
If \(c_y\ne0\) for one \(y\ne x\), the lines through \(y\) not containing \(x\) cover every point off \(xy\).
Then a point off \(xy\) with this same weight gives it also on \(xy\) by using lines through that point.
It follows that the ordinary support is either the singleton \(x\) or the entire plane.

The singleton is impossible.
Indeed the partner of \(x\) would have to be an extra letter \(e\), and \(e\) would be the only nonzero extra weight, by injectivity of the involution.
Testing each row against a plain line through \(x\) gives \(\alpha_i=h\,\mathbf1_{\{x\in A_i\}}\).
This includes the case where the two ordinary lines agree, since only \(x\) has nonzero ordinary weight.
Similarly \(\beta_j=k\,\mathbf1_{\{x\in B_j\}}\).
An occurrence of \(e\) on each side now adds \(c_x\) to the required product in their common entry, a contradiction.

Thus every ordinary point and hence every letter has weight \(c_x\).
On a repeated plain line the product is \(hk=c_x\) whereas the sum is \((Q+1)c_x\).
Therefore \(Q c_x=0\).
Testing arbitrary rows and columns against plain lines now shows that their factors are \(h,k\), respectively.
Each extra intersection size times \(c_x\) must vanish.
This proves (1) after restoring the common factor \(l^b\).
Combining components gives necessity for arbitrary \(n\).
Conversely (1) and the two possible sizes of ordinary intersections give the constant matrix of value \(\lambda\), a product of the all-ones column and the constant row.

### The two families and the exceptional entry

We checked the type definitions in the arXiv v1 passages linked in the statement, together with [Lemma 6.3](../literature/pdf/MD26.pdf#page=20), [Lemma 7.2](../literature/pdf/MD26.pdf#page=24) and [Proposition 7.6](../literature/pdf/MD26.pdf#page=26) for the counts and occurrence of the types.
These are the data to which we apply (1).
The argument uses no random-graph existence theorem or geometric presentation.
The projective incidence properties used above follow directly for the coordinate planes in those passages by viewing points and lines as the one- and two-dimensional subspaces of a three-dimensional vector space over a finite field.

For Definition 6.2 the plane order \(Q\) is a power of \(p\).
The extras number \(2p-1\).
The first side takes either none or a \(p\)-subset, the other either none or all, within each ordinary line class.
Each extra is paired to an ordinary letter.
The possible extra intersection sizes are zero and \(p\), giving \(d=p\).

For Definition 7.1 the ordinary plane again has order a positive power of \(p\).
The extras are the points of a separate projective plane of order \(p\).
On both sides each plain line occurs and so do all types obtained by adding the complement of an extra line.
The nonempty extra intersection sizes are \(p^2\) and \(p^2-p\), by counting the complements of one or two lines in the plane of \(p^2+p+1\) points.
Thus \(d=p\) for the non-root lists, both for the first list against itself and against the second.
The involution sends the extra letters into the ordinary plane by Lemma 7.5.
For (2) we add to the first list one root \(r\) with all the extras and a fixed ordinary line.

By (1) on the non-root lists, \(c,c'\) are constant \(\lambda,\lambda'\) killed by \(p\).
Adding the root gives the same intersection weights with every non-root type, since the extra intersection count with a non-root is zero or \(p^2\).
At the root against itself the sum is \(2\lambda\), since \(p\lambda=0\).
Thus the first product in (2) must satisfy
\[
  \alpha_i\beta_j=\lambda\quad((i,j)\ne(r,r)),\qquad
  \alpha_r\beta_r=2\lambda-u .
\]
The second product must be constant \(\lambda'\).

Work in one component.
If \(\lambda\) is a unit we must have \(l^a=p\), and comparison through any non-root row and column forces both columns \(\alpha,\beta\) to be constant units with product \(\lambda\).
The exceptional entry gives \(\lambda=u\), hence (3).
Otherwise \(2\lambda-u\) is a unit and so are \(\alpha_r,\beta_r\).
For \(i,j\ne r\) we have
\[
        \lambda(2\lambda-u)
           =(\alpha_i\beta_j)(\alpha_r\beta_r)
           =(\alpha_i\beta_r)(\alpha_r\beta_j)=\lambda^2 .
\]
Since \(\lambda-u\) is a unit, \(\lambda=0\).
Now \(\alpha,\beta\) vanish away from \(r\), so the constant \(\lambda'\) is zero by any non-root row.
Since \(\alpha_r\) is a unit, \(\gamma=0\).
This gives (4), and substitution verifies both alternatives.
Combining them by the Chinese remainder identity proves the assertion and (5) by divisibility of every coefficient.

### Why these are the relevant factorizations

Use the [signed pairing in C605](Yin_C_A0605_v1.md#application-to-signed-cancellations-and-limits), following [Mghirbi and Douglas, Lemma 6.1 and Proposition 7.11](../literature/pdf/MD26.pdf#page=18).
On two complete components let the group labels be \(g_x,h_y\), with simultaneous steps by a shared letter \(t\) acting on both labels by right multiplication by its group value.
Write \(\sigma_x\) for the alternating signs on the first component.
In the product sum with entries \(\sigma_x M_{xy}(c)\,g_x h_y^{-1}\), each shared letter pairs with its inverse at the next pair of vertices.
The group element is unchanged and the signs reverse, while \(c_t=c_{\bar t}\).
Thus the sum is zero.
An outer product of the intersection weights gives a zero product with vertex coefficients \(\sigma_x\alpha_x\) on the left and \(\gamma_y\) on the right, using the \(AB\) equation in (2).
For the \(AA\) equation take the same component on the two sides with root sign \(+1\).
Then the right column \(-\beta\) gives product \(u\), since the exceptional group label is the identity.
This is the weighted version of the [two products on p. 30](../literature/pdf/MD26.pdf#page=30).

The modular restriction already arises before checking those identities in a particular group.
For instance on the full type system of Definition 7.1, a sequence as in [C605 (1)–(3)](Yin_C_A0605_v1.md#a-common-row) arising by (2) at a common modulus \(n\), with nonzero \(Z\), would require \(\log n_0=o(\log n)\).
Individual factorizations on the same lists at pairwise coprime moduli combine entrywise into (2) when the left column is shared within each pair of identities.
Thus taking more prime factors or raising the exponent of \(p\) does not by itself supply the proposed growth on those lists.

## Current assessment

[Selected decision](#decision-reviewed-weighted-lines)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T13:23 |
| status | open |
| reason | The intersections on ordinary pencils determine all weights at each precision after removing their common divisor. The classification and the application to the unit equation await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All of (1)–(5) and the scope on full type lists. |
| argument | [Argument](#argument) | Whole proof including normalization, singleton exclusion, the two sets of extras, the unit component and the signed pairing. |
| dependency | [MD26, Definition 6.2](../literature/pdf/MD26.pdf#page=19) | ArXiv v1, pp. 19–20, for the two lists and the matching of extras to ordinary letters. |
| dependency | [MD26, Definition 7.1](../literature/pdf/MD26.pdf#page=24) | ArXiv v1, pp. 24–26, Lemmas 7.2 and 7.5 and Proposition 7.6 for the type lists, involution and the single root. |
| support | [MD26, signed products](../literature/pdf/MD26.pdf#page=18) | ArXiv v1, Lemma 6.1 and [Proposition 7.11](../literature/pdf/MD26.pdf#page=30), for comparison with the calculation here. |
| support | [C605](Yin_C_A0605_v1.md#a-common-row) | The common-row criterion and size requirement to which (5) applies. |

### Decision reviewed-weighted-lines

| Field | Value |
| --- | --- |
| date | 2026-12-14T13:54 |
| status | proved |
| reason | Two plain pencils determine the factors after division by their least valuations. The extra rows and their intersections then give exactly the specified annihilator. The application uses all the stipulated types before any coincidences of group labels. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All of (1)–(5) and the scope on full type lists. |
| argument | [Argument](#argument) | Whole proof including normalization, singleton exclusion, the two sets of extras, the unit component and the signed pairing. |
| dependency | [MD26, Definition 6.2](../literature/pdf/MD26.pdf#page=19) | ArXiv v1, pp. 19–20, for the two lists and the matching of extras to ordinary letters. |
| dependency | [MD26, Definition 7.1](../literature/pdf/MD26.pdf#page=24) | ArXiv v1, pp. 24–26, Lemmas 7.2 and 7.5 and Proposition 7.6 for the type lists, involution and the single root. |
| support | [MD26, signed products](../literature/pdf/MD26.pdf#page=18) | ArXiv v1, Lemma 6.1 and [Proposition 7.11](../literature/pdf/MD26.pdf#page=30), for comparison with the calculation here. |
| support | [C605](Yin_C_A0605_v1.md#a-common-row) | The common-row criterion and size requirement to which (5) applies. |
| review | [Independent finding R559](../audits/reviews/Yin_R_A0559_v1.md#finding) | All of (1)–(5), both directions, nonunit weights and the type and root assumptions for the signed products. |
