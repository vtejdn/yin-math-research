---
author: Yin
---
# Keeping all regular ranks with no kernel vectors in a prescribed smaller sequence space

A nonzero matrix over a group ring can acquire a nontrivial regular kernel even when its action on finite columns is injective.
For example a free group incidence row has this property.
What if one also requires injectivity on \(\ell^p\), for a fixed \(p\) arbitrarily close to two, in both directions and with no increase in matrix size?
The construction below shows that this restriction leaves the entire set of ranks unchanged if we allow a free product and a direct product with free groups.
It also preserves the two determinant questions.

I developed this argument for Yin on 23 December 2026 UTC for [A0001](../tasks/Yin_T_A0001_v1.md#contract), [A0004](../tasks/Yin_T_A0004_v2.md#contract), [A0005](../tasks/Yin_T_A0005_v1.md#contract) and [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The column argument in [C1400](Yin_C_A1400_v1.md#compression-on-both-sides-of-the-threshold) supplies a simultaneous test of a nonzero entry.
The other ingredient is an incidence operator on a tree with different degrees on its two sides.

## Statement

Let \(G\) be any discrete group.
Use left convolution, the group trace and the unnormalized matrix trace.
Fix positive integers \(m,n,d\), \(1\le p<2\) and \(0<\epsilon<1\).
There is an overgroup
\[
             \Gamma=(G*F_{d-1})\times F_b
\]
with \(F_j\) free of rank \(j\), integral square matrices \(V_m,V_n\) of the indicated sizes over the auxiliary letters and an integer \(M>0\).
The parameters and words are independent of \(G\).
For every nonzero \(m\)-by-\(n\) matrix \(X\) over \(\mathbb CG\) with at most \(d\) group elements per entry, put
\[
                      Z=V_m^* X V_n .
\]
Then the following hold.

1. \(Z\) and \(Z^*\) are injective on the corresponding \(\ell^p\) spaces, and
   \[
                   \operatorname{rk}_\Gamma Z=\operatorname{rk}_G X .
   \]
   All entries of \(V_s\) have augmentation zero.
   We can use the same matrix on both sides when \(m=n\), preserving positivity and Gram form.
2. We have \(\|V_s/M-I_s\|\le\epsilon\) in operator norm for \(s=m,n\).
   In particular \(\|Z/M^2-X\|\le(2\epsilon+\epsilon^2)\|X\|\).
   For the omitted-zero logarithmic integral of the positive singular values and \(r=\operatorname{rk}_G X\),
   \[
       \mathcal P_G(X)+2r\log(M(1-\epsilon))
        \ \le\ \mathcal P_\Gamma(Z)\
        \le\ \mathcal P_G(X)+2r\log(M(1+\epsilon)).              \tag{1}
   \]
3. With the same words, over **any field** and for any nonzero input of the indicated support size, \(Z\) is injective on finitely supported columns, as is its transpose with group elements inverted.
   Here the operation on the integral matrices is formal transpose with group inversion.
4. There is also a choice giving 1 and 3 with all entries of \(V_s\) signed, meaning every nonzero coefficient is \(1\) or \(-1\).
   With two independent sets of auxiliary letters from the last free factor this takes signed \(X\) to signed \(Z\), including in size one.
   The norm and logarithmic estimates in 2 are reserved for the first choice.

One can drop the support bound if the number of free letters in the first factor is allowed to depend instead on a positive lower bound for the rank of one nonzero entry in each input, for conclusions 1 and 2.
In this formulation omit 3 and the assertion about signed coefficients.

### Consequences

For any given \(1\le p<2\), the rank assertions of A0001, A0004 and A0005 can each be tested just on matrices of augmentation zero that are injective on \(\ell^p\) in both directions.
For A0005 the auxiliary operations preserve the least common multiple of the orders of finite subgroups.
The individual and uniform logarithmic lower bound questions likewise reduce to these tests, including for scalars alone and with any of the restrictions to torsion-free groups, finitely presented groups or both.
These reductions allow changing groups and keep the original matrix size.
For integral inputs one may require injectivity on finite columns in every characteristic in which the original matrix remains nonzero.

In particular, over torsion-free groups the ranks of nonzero complex scalars injective on \(\ell^p\) in both directions form either \(\{1\}\) or \((0,1]\), with the latter case exactly when a nonzero complex group-ring scalar has a nonzero regular kernel somewhere.
Integral scalar squares of augmentation zero suffice, even on two-generator groups without nontrivial finite-dimensional linear representations over any field.
In the latter case any prescribed countable set of these positive ranks occurs on one such group, and each interval \([\delta,1]\), \(0<\delta<1\), is covered by one fixed scalar square on varying generating pairs.
In either the finitely presented or the unrestricted torsion-free class, existence of a scalar defect is equivalent to existence of a **signed** scalar defect of augmentation zero injective on \(\ell^p\) in both directions and on finite columns in both directions over every field.

These are separate assertions for each \(p<2\).
The overgroups need not be amenable.
In particular the test for an analytic scalar defect makes no claim that the original algebraic zero product, if present, survives on the transformed scalar.

## Argument

### Testing a nonzero coefficient

Write \(g_1=1\) and let \(g_2,\ldots,g_d\) be free generators of the first free factor.
For \(0\ne x\in\mathbb CG\) of support size at most \(d\), the column
\[
                           (xg_l)_{1\le l\le d}                    \tag{2}
\]
is injective on \(\ell^2\).
Indeed \(r(x)\ge1/d\) by [the support bound in C1400](Yin_C_A1400_v1.md#realizing-the-entire-interval).
The conjugates \(g_l^{-1}Gg_l\) generate their free product by normal form.
Thus the sum of the conjugates of \(x^*x\) has rank \(\min(1,d\,r(x))=1\) by the [free positive sum calculation](Yin_C_A0124_v1.md#free-conjugates-and-sums-of-positive-operators).
The same reasoning uses just \(d\,r(x)\ge1\).
Passage to the product with the last free group preserves this injectivity by coset decomposition.

For finite inputs over an arbitrary field, if \(d=1\) the claim follows from the one-term condition.
If \(d\ge2\), suppose \(0\ne\xi\) has finite support and \(x\xi=0\), restricting to a single right coset of \(G*F_{d-1}\).
In each occupied right coset \(Gw\), at least two terms of \(\xi\) occur, since the contributions to \(x\xi\) separate by those cosets.
Count the free letters in reduced words, with the length of each free syllable taken in the free generators.
Take a term of maximal such length beginning with a nonidentity \(G\)-syllable, possible by the two-term observation.
Left multiplication by \(g_2\) increases its free length by one.
Every term attaining this new length begins with a free syllable.
Hence the chosen translated term is alone in its right \(G\)-coset, contradicting \(xg_2\xi=0\).
This also works without a support bound when \(d\ge2\).

### A tree with two degrees

Fix \(s=m\) or \(s=n\).
Use \(q=s^2d\) types \(a=(i,j,l)\) for \(1\le i,j\le s,\ 1\le l\le d\).
For an even integer \(k\) give each type \(k\) labels \(u_{a,h}\).
They are distinct free generators of the last free factor, except for \(u_{(i,i,1),1}=1\).
We can use separate generators for the two matrix sizes or two copies.
Give each identity label the same positive odd coefficient \(M\), and every other label a coefficient \(c_{a,h}=\pm1\), writing \(c_{a,1}=M\) at the identity labels.
Choose the signs to sum to zero including the identity coefficient in each type, which is possible when \(M\le k-1\).
Set
\[
     L_a=\sum_{h=1}^k c_{a,h} u_{a,h},\qquad
     (V_s)_{ij}=\sum_{l=1}^d L_{(i,j,l)}g_l .                      \tag{3}
\]

Consider the single row with entries \(L_a\) indexed by the types.
Its incidence graph has inputs \((a,w)\), outputs \(v\), and an edge from \((a,w)\) to each \(u_{a,h}w\), for \(w,v\in\Gamma\).
This is a forest.
In a reduced cycle the successive passages through input vertices give words \(u_{a,h'}u_{a,h}^{-1}\) with \(h'\ne h\).
Even if consecutive types agree, the label ending one passage and the label starting the next must differ.
To check that the identity labels cause no problem, first regard **all** labels as distinct free letters \(v_{a,h}\).
The resulting cycle word is freely reduced.
Replacing one letter per distinguished type by the identity preserves nontriviality for these products of differences.
Indeed the differences \(v_{a,h}v_{a,1}^{-1}\) for \(h\ge2\), together with \(v_{a,1}\), are a free basis in each type.
Setting \(v_{a,1}=1\) embeds the subgroup of the differences.
This proves the assertion.

For a kernel vector of the row choose any input vertex with nonzero value and work away from it in the tree.
At an output reached from an input of value \(x\) along an edge of coefficient \(c\), the absolute sum of the weighted child contributions must be at least \(|c x|\).
For \(1<p<2\), put \(p'=p/(p-1)\) and
\[
                  H=(q(k+M^{p'}))^{1/p'} .
\]
This bounds the \(\ell^{p'}\)-norm of all incident coefficients at every output.
For \(p=1\) take \(H=M\).
By Hölder's inequality the sum of the \(p\)-th powers on the children is at least \(|cx|^p/H^p\).
Every input has at least \(k-1\) forward outputs, each with \(|c|\ge1\).
Thus the next generation of inputs has total \(p\)-th power at least
\[
                         \frac{k-1}{H^p}                            \tag{4}
\]
times that of the preceding one.
For fixed \(p,q\) and \(M=O(\sqrt k)\), we have \(H=O(\sqrt k)\) since \(p'>2\) when \(p>1\).
The factor in (4) tends to infinity.
For large \(k\) no nonzero vector in the kernel belongs to \(\ell^p\).

Over any field delete edges whose coefficients vanish.
At least \(k-1\ge2\) edges remain at each input.
A finite nonzero kernel vector would give a finite forest on its occupied inputs and all their neighbors, with degree at least two at every vertex, an impossibility.

### The two normalizations

For the norm estimate use a common large even \(k\) and take \(M\) to be the smallest odd integer at least \(2\max(m,n)\sqrt{dk}/\epsilon\).
This gives the required growth and \(M\le k-1\) for large \(k\).
Each entry of \(V_s-MI_s\) has norm at most \(2\sqrt{dk}\).
Indeed it is a sum of at most \(dk\) distinct positive free letters times commuting unitaries from the other factor, with signs.
For each letter split the input according to whether the last factor word begins with the inverse of that letter.
The cancellation parts have disjoint input spaces and their sum is bounded by \(\sqrt{dk}\) by Cauchy–Schwarz.
The remaining parts have disjoint output spaces and satisfy the same bound.
The matrix norm is at most \(s\) times the largest entry norm.
This proves the claimed approximation and bounded invertibility.
For the signed choice simply take \(M=1\), increasing \(k\) as needed for (4).

Both choices give injectivity of \(V_s\) and \(V_s^*\) on finite columns in every characteristic and on \(\ell^2\) over \(\mathbb C\).
Assign height one to one nonidentity free letter of type \((i,i,1)\) for each \(i\), and height zero to every other generator and \(G\).
The highest block of \(V_s\) is a diagonal matrix of signed group elements.
The highest occupied height therefore proves the finite column assertion, and the lowest does so for the adjoint.
For the Hilbert space assertion, the projection onto the kernel of \(V_s\) compressed to any \(N\) successive heights has trace \(N\) times the regular nullity, using the trace of the height-zero subgroup on each diagonal block.
The image of the compression consists of restrictions of kernel vectors.
The equations on the successive internal heights uniquely determine each preceding height from the next by the invertible height-one block.
Hence these restrictions lie in a bounded graph over the last height, of dimension \(s\) for the height-zero subgroup.
The compression is a positive contraction, so the nullity is at most \(s/N\) for every \(N\).
The adjoint has the same nullity by polar decomposition.

### Applying the row

If \(X V_n\xi=0\) on \(\ell^p\), each output coordinate \(j\) gives
\[
           \sum_{i,a,l} L_{(i,a,l)}
                           \big(X_{ji}g_l\xi_a\big)=0 .
\]
Here the labels \(u\) commute with the coefficients of \(X\).
The row result forces \(X_{ji}g_l\xi_a=0\) separately for all indices.
Take one nonzero entry and apply (2) to each \(\xi_a\), using \(\ell^p\subseteq\ell^2\).
This gives \(\xi=0\).
The left multiplier \(V_m^*\) is injective on \(\ell^2\), so the conclusion holds for \(Z\).
Use \(X^*\) in place of \(X\) for the other direction.
The argument on finite columns works over every field by the two finite tests.
Both outer matrices are square with trivial Hilbert kernels and dense range, so they preserve regular rank.
When the two last-factor alphabets are disjoint, the last-factor word of each term in an entry of \(Z\) recovers its left and right labels separately.
An absent label on one side uniquely specifies that side's identity term for the given outer coordinate.
This recovers the inner indices and both \(g_l\) factors, so equality of terms then forces the same group element from the same entry of \(X\).
This proves signedness.

The operator norm comparison follows by expanding the two factors about the identity.
For the logarithm, multiplication on the left by a bounded invertible matrix with norm at most \(B\) and inverse norm at most \(1/A\) puts the squared modulus between \(A^2 X^*X\) and \(B^2 X^*X\).
The three kernels agree.
Spectral counting is ordered in the same way, by intersecting the spectral space strictly above any threshold for the smaller operator with the space at or below it for the larger.
Integration on the common positive mass, truncating first at zero, gives the two logarithmic bounds with shifts \(r\log A,r\log B\).
Right multiplication follows by adjoints since the positive singular distributions agree by polar decomposition.
This proves (1).

### Classes and the scalar alternatives

By free product normal form finite subgroups of \(G*F_{d-1}\) are conjugate into \(G\), for instance by the finite subtree argument in [C561](Yin_C_A0561_v1.md#an-infinite-order-element-killed-by-linear-representations).
They project trivially to the last free factor in \(\Gamma\).
Finite presentation and finite generation are preserved when present.
There is nothing to test on the zero matrix.
For integral inputs of bounded size and bounded total absolute coefficient sum, a single \(d\) works and all auxiliary coefficients and sizes in (1) are bounded in terms of these bounds for fixed \(p,\epsilon\).
Thus the rank and logarithmic tests follow, in both directions.

For the scalar rank assertions apply [C1400](Yin_C_A1400_v1.md#the-range-of-ranks) and take equal multipliers for a scalar square.
If the input is \(c^*c\), the output is \((cV_1)^*(cV_1)\).
A compact interval away from zero uses a fixed input word and hence fixed auxiliary words.
For a countable family one may take a countable free product and use the [countable embedding of C124 v2](Yin_C_A0124_v2.md#two-generators-for-the-supplementary-group), then [C561](Yin_C_A0561_v1.md#statement).
For the fixed expression use C561 directly on the fixed finite marking.
All these embeddings preserve \(\ell^p\) injectivity and finite column injectivity by decomposing over right cosets.
For existence of a signed defect take the alternating scalar of [C1400](Yin_C_A1400_v1.md#small-positive-ranks) before squaring and apply the signed construction with two independent alphabets.
No coefficient vanishes in any characteristic.
The converse is immediate.

## Current assessment

[Selected decision](#decision-reviewed-tree-injectivity)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T11:12 |
| status | open |
| reason | The two normalizations, the finite-field assertion and the scope of the applications await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Simultaneous injectivity on a fixed sequence space and on finite columns, preservation of rank, logarithmic bounds, signed variants and scalar alternatives. |
| argument | [Argument](#argument) | Free conjugate tests, propagation in a forest, norm and height estimates, multiplication on both sides and transfer to the indicated classes. |
| dependency | [C124 v1](Yin_C_A0124_v1.md#free-conjugates-and-sums-of-positive-operators) | Ranks of sums over free conjugates. |
| dependency | [C124 v2](Yin_C_A0124_v2.md#two-generators-for-the-supplementary-group) | Countable torsion-free embedding. |
| dependency | [C561](Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | Finite subgroups and fixed words for two-generator embeddings. |
| dependency | [C1400](Yin_C_A1400_v1.md#decision-reviewed-scalar-compression) | Support bound, scalar ranks, signed alternation and fixed interval expressions. |

### Decision reviewed-tree-injectivity

| Field | Value |
| --- | --- |
| date | 2026-12-23T11:16 |
| status | proved |
| reason | I accept the statements for every fixed \(p<2\) in the indicated range. The growth estimate remains effective for the large diagonal coefficients, the height argument also covers the signed choice, and the two finite tests survive reduction over all fields for nonzero input. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Simultaneous injectivity on a fixed sequence space and on finite columns, preservation of rank, logarithmic bounds, signed variants and scalar alternatives. |
| argument | [Argument](#argument) | Free conjugate tests, propagation in a forest, norm and height estimates, multiplication on both sides and transfer to the indicated classes. |
| dependency | [C124 v1](Yin_C_A0124_v1.md#free-conjugates-and-sums-of-positive-operators) | Ranks of sums over free conjugates. |
| dependency | [C124 v2](Yin_C_A0124_v2.md#two-generators-for-the-supplementary-group) | Countable torsion-free embedding. |
| dependency | [C561](Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | Finite subgroups and fixed words for two-generator embeddings. |
| dependency | [C1400](Yin_C_A1400_v1.md#decision-reviewed-scalar-compression) | Support bound, scalar ranks, signed alternation and fixed interval expressions. |
| review | [R1357](../audits/reviews/Yin_R_A1357_v1.md#finding) | Independent inspection of both choices, the incidence forest, every-field assertions, logarithmic bounds, examples and the rank applications. |
