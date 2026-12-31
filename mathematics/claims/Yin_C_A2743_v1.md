---
author: Yin
---

# Collecting a linear representation along the paths of a free group

For A0006 v2 on S49, the subgroup tests require combining contributions with different labels for the same group element.
Here we do the collection on a free group by splitting at the first visit to one vertex.
Only convergence for each group element is required.

## Statement

### Reduction of words

Let \(F\) have a finite free basis \(X\) and put \(S=X\sqcup X^{-1}\).
For a function \(y:F\to\mathbb C\), write \(m(y)\) for its coefficients on reduced words in \(S^*\), extended by zero on nonreduced words.
Call a series recognizable if its coefficient on \(w\) has the form \(u M_w v\) for a fixed finite row and column and the ordered product of fixed complex letter matrices.
Include the empty word with identity product.

Take a finite alphabet \(T\), a monoid homomorphism \(\rho:T^*\to F\) and such a representation of size \(d\ge1\) on \(T\).
For \(g\in F\) use the power series
\[
                y_g(z)=\sum_{\rho(w)=g} u M_w v\, z^{|w|}.           \tag{1}
\]
Suppose these series converge for \(|z|<1\) when grouped by length and have finite limits \(y_g\) as \(z\uparrow1\) on the real axis.
This includes the case of only finitely many nonzero word coefficients over each \(g\), without any common bound on their numbers.

Then \(m(y)\) is recognizable, of dimension at most
\[
        1+|S|d\left(1+\sum_{a\in T}(\ell(\rho(a))-1)_+\right),        \tag{2}
\]
where \(\ell\) is reduced length.
The same conclusion holds when all the functions (1) instead have holomorphic continuations from a neighborhood of zero to a common connected open set containing zero, and one takes simultaneous pointwise limits along a sequence in that set.
No square summability is needed here.

### Square summable functions

Use left convolution, regular probability trace, and \(D_F\) the division closure of \(\mathbb C F\) in the affiliated algebra \(U_F\).
Identify square summable functions with elements of \(L^2(\mathcal N(F))\) by Fourier coefficients.
For \(y\in\ell^2(F)\) one has
\[
             y\in D_F\quad\Longleftrightarrow\quad
                      m(y)\text{ is recognizable}.                   \tag{3}
\]
In either case \(y\) is bounded and lies in the scalar inverse closure of \(\mathbb CF\) in \(C_r^*(F)\).
Thus (3) applies in particular to square summable outputs of (1).

## Argument

### First visits

For a fixed \(g\) there are only finitely many words of each length in (1), and the sum of absolute values over all words converges for sufficiently small \(|z|\) by a geometric bound using the largest matrix norm.
Expand each letter \(a\) to the path of \(\ell(\rho(a))\) individual steps of its reduced word, or to one stay if that length is zero.
In a directed graph use one common vertex and one separate return path from it to itself for each letter, using distinct interior vertices.
Each step carries a matrix, \(zM_a\) on the first step of its path and the identity on the others.
The number of vertices is
\[
                  n=1+\sum_{a\in T}(\ell(\rho(a))-1)_+ .
\]
Walks from the common vertex back to it, with the given initial row and final column, correspond exactly to the words, allowing repeated visits to that vertex.

Consider reduced words \(p,q\) in \(S^*\) with their concatenation reduced.
The group path of a walk evaluating to \(pq\) starts at the identity and must visit \(p\) in the right Cayley tree.
Split the walk at its first visit there, including time zero for empty \(p\).
The left part is any first visit to \(p\), ending at some graph vertex \(j\).
The right part is any continuation from \(j\) back to the common vertex with group product \(q\).
Conversely these two choices determine exactly one walk of the required kind with the indicated split.

For each \(j\) sum the left rows and right columns separately.
They converge absolutely for sufficiently small \(|z|\), since a partial walk differs from complete letter paths by at most one fixed partial letter at the split, with only finitely many possibilities.
Consequently \(y_{pq}(z)\) is a product of a row depending only on \(p\) and a column depending only on \(q\), of length \(dn\) after summing over \(j\).
On every finite rectangle of such pairs all minors of order \(dn+1\) vanish.
The identities continue on the stated domain by holomorphy and hold for the pointwise limits by continuity of each finite determinant.

In the full matrix \((m(y)(pq))_{p,q\in S^*}\), take the empty column separately and group the other reduced columns by their first letter \(s\).
The only possibly nonzero rows on such a group of columns are reduced and do not end in \(s^{-1}\).
This is exactly a rectangle of the above form.
All nonreduced columns vanish.
The full rank, measured by finite submatrices, is at most \(1+|S|dn\).
This gives a linear representation of that size by the [residual construction](Yin_C_A2138_v1.md#recovering-all-entries-of-the-linear-system).
Indeed the row span has the indicated finite dimension bound since independence of finitely many functions is detected on finitely many arguments.
The map \(h(q)\mapsto h(sq)\) sends the row indexed by \(p\) to the row indexed by \(ps\).
Start with the row for the empty word, use these matrices acting on row coordinates on the right, and finish by evaluation at the empty word.

### From the graph to the reduced coefficients

Suppose \(y\in D_F\) is square summable.
There is nothing to prove for the trivial group, so assume \(X\ne\varnothing\).
Let \(P\) be the graph projection of left convolution by \(y\), and let \(Q\) be the projection onto reduced words ending in \(s^{-1}\) for \(s\in S\).
Use \(Q'=Q\oplus Q\).
By [C406 v2 (2)](Yin_C_A0406_v2.md#the-group-and-the-uniform-length-bound), with trivial coefficient group, the operator
\[
                            (I-Q')P Q'
\]
has finite ordinary rank.
Indeed its finite coordinate blocks have uniformly bounded ordinary rank by that criterion for the bounded graph projection.
The scalar coefficient condition is automatic.
The bound extends to the whole operator since any finite independent list of columns is detected on finitely many coordinates, and the coordinate span is dense.
Taking adjoints gives finite rank also for \(Q'P(I-Q')\), hence for the commutator and for \((I-P)Q'P\).

Every finitely supported vector \(\xi\) lies in the domain of \(y\) since \(y\) is square summable, first on the identity vector and then by right translations.
For such \(\xi\) with \(Q\xi=\xi\),
\[
             (I-P)Q'P(\xi,y\xi)=-(I-P)(0,(I-Q)y\xi).
\]
The restriction of \(I-P\) to the vertical space is injective since an operator graph contains no nonzero vertical vector.
Thus the vectors \((I-Q)y\xi\) span a finite-dimensional space.
For a reduced \(q\) beginning with \(s\) take \(\xi=\delta_{q^{-1}}\).
The coefficient at a reduced \(p\) not ending in \(s^{-1}\) is \(y_{pq}\) by left convolution.
This bounds the rank of the column group above for each \(s\), proving recognizability.

Conversely, for a square summable \(y\) with \(m(y)\) recognizable, [Duchamp and Reutenauer, Lemma 10 and Proposition 9](../audits/literature/DR97/Yin_U004.md#statements-and-conventions) give a bounded convolution operator in the indicated scalar inverse closure.
Here the word series is supported on reduced words and square summability is exactly that required in this result.
In particular the operator belongs to \(D_F\), proving (3).

For comparison [Lauve and Reutenauer, Theorem 3.1](../literature/pdf/LR13--arxiv-v1.pdf#page=6) treats the Connes operator for formal free group series and [Theorem 4.2](../literature/pdf/LR13--arxiv-v1.pdf#page=11) treats removing simplifications from a well-defined rational expression.
I checked the statements in arXiv v1, pp. 6 and 11, for this distinction.
The first-visit argument above works directly with coefficient limits and the specified linear representation.

## Current assessment

[Selected decision](#decision-reviewed-first-visit)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T13:02 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rank bound on the reduced word series for coefficient limits and characterization for square summable functions. |
| argument | [Argument](#argument) | First visits and continuation of minors, graph projections on the domain of convolution and bounded realization. |
| dependency | [C2138](Yin_C_A2138_v1.md#decision-reviewed-projection-series) | Finite residual representation for the Hankel matrix. |
| dependency | [C406 v2](Yin_C_A0406_v2.md#decision-reviewed-finite-reconstruction) | Bounded graph projection and the finite ranks of the crossing blocks for trivial coefficient group. |
| dependency | [DR97](../audits/literature/DR97/Yin_U004.md#statements-and-conventions) | Lemma 10 and Proposition 9 for a square summable recognizable series supported on reduced words. |
| support | [LR13](../literature/pdf/LR13--arxiv-v1.pdf#page=11) | Comparison of formal series and removal of simplifications, Theorems 3.1 and 4.2. |

### Decision reviewed-first-visit

| Field | Value |
| --- | --- |
| date | 2026-12-31T13:06 |
| status | proved |
| reason | The independent review confirms the finite rank of each first-visit block, the two passages to limiting coefficients and the reduction from the graph of a square summable affiliated element. The last implication uses the indicated bounded realization of DR97. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rank bound on the reduced word series for coefficient limits and characterization for square summable functions. |
| argument | [Argument](#argument) | First visits and continuation of minors, graph projections on the domain of convolution and bounded realization. |
| dependency | [C2138](Yin_C_A2138_v1.md#decision-reviewed-projection-series) | Finite residual representation for the Hankel matrix. |
| dependency | [C406 v2](Yin_C_A0406_v2.md#decision-reviewed-finite-reconstruction) | Bounded graph projection and the finite ranks of the crossing blocks for trivial coefficient group. |
| dependency | [DR97](../audits/literature/DR97/Yin_U004.md#statements-and-conventions) | Lemma 10 and Proposition 9 for a square summable recognizable series supported on reduced words. |
| support | [LR13](../literature/pdf/LR13--arxiv-v1.pdf#page=11) | Comparison of formal series and removal of simplifications, Theorems 3.1 and 4.2. |
| review | [R2728](../audits/reviews/Yin_R_A2728_v1.md#finding) | Independent review of the full statement and argument including the two comparison locators. |
