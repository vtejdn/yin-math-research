---
author: Yin
---

# Concentrating the denominators of dyadic orthogonal words under direct sums

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), I examined on 1 January 2027 UTC a difference of two costs in the tensor comparison of agent-S.
The first family makes all binary choices independently.
The second only uses the two constant paths.
Here both families use the same integer lattice, even with one fixed prime for every denominator.
The mechanism is to approximate repeated ordinary orthogonals while keeping the entire denominator in a single cyclic group.
This requires distinguishing the size of that group from its number of generators.

## Statement

### Arithmetic of one orthogonal

For a rational orthogonal \(M\) of size \(d\) and \(\Lambda=\mathbb Z^d\), use
\[
  \mathcal D(M)=(\Lambda+M\Lambda)/\Lambda,\qquad
  c(M)=\frac{\log|\mathcal D(M)|}{d}.
\]
Write \(k(M)\) for the least number of generators of this finite abelian group, zero for the trivial group.
For \(N\ge2\) take the difference between the two normalized indices of [C2960](Yin_C_A2960_v1.md#lattices-on-the-full-product) on the specific product lattice,
\[
   e_N(M)=\frac{1}{Nd^N}\log
       \left[\sum_{\omega\in\{0,1\}^N}
                          (\bigotimes_i M^{\omega_i})\Lambda^{\otimes N}
                     :\Lambda^{\otimes N}+M^{\otimes N}\Lambda^{\otimes N}
       \right].
\]
Then
\[
               \boxed{\quad \frac{c(M)}{d}\le e_N(M)
                        \le\frac{(N-1)k(M)}{d}\,c(M) .\quad}         \tag{1}
\]
In particular \(e_2(M)=c(M)/d\) whenever \(\mathcal D(M)\) is cyclic.

### Simultaneous approximation

Fix any finite list of ordinary real orthogonals \(Q_j\) of common size \(m\), and \(\epsilon>0\).
For an unbounded sequence of positive integers \(q\) there are dyadic orthogonal words \(U_j\) of size \(d=qm\), using the four-coordinate reflections and signed permutations of [C2870 v2](Yin_C_A2870_v2.md#realizing-plane-rotations-with-the-fixed-four-coordinate-operation), such that
\[
 \begin{split}
         &\|U_j-Q_j^{\oplus q}\|<\epsilon,\qquad k(U_j)\le1,\qquad
           c(U_j)\le C,\\
         &k(W)\le l,\qquad c(W)\le l C,\qquad
               e_N(W)\le (N-1)l^2 C/d .                            \tag{2}
 \end{split}
\]
The norm is operator norm, \(W\) is **any** word of length at most \(l\) in the \(U_j\) and their inverses, and \(C\) may depend on the input list and tolerance but is independent of \(q,l,N\).
Repeated entries can be assigned the same word and the identity can be kept exactly.
One can use every \(q\) divisible by a fixed positive integer depending only on \(m\).
Thus the bound on the difference of the two indices can be made arbitrarily small at any prescribed finite length and tensor order.
No assertion of small individual indices or exact preservation of relations is made.

### Different factors and unrestricted primes

There is a second way to cancel the indices if different orthogonals in the \(N\) positions and arbitrary denominator primes are allowed.
For any finite list at each position, of a common size within that position, approximate all its members in operator norm to any prescribed tolerance by rational orthogonals.
One can choose these approximations **without** changing the dimensions, so that for every simultaneous choice of a word in each list and its inverses the two sum lattices are exactly equal.
Here the full integer tensor lattice and the two path families are used as above with the chosen word matrix \(M_i\) in each position \(i\).

## Argument

### The difference of the indices

Take the rational Smith form of \(M\), obtained by clearing and restoring a denominator.
At a prime \(p\) let \(X\) be the log absolute value with \(|p|_p=p^{-1}\) of a uniformly chosen diagonal entry of this form.
Its law is symmetric since \(M^{-1}=M^{\mathsf T}\), and transposition preserves the Smith entries whereas inversion reciprocates them in reverse order.
The sum of the mean positive parts over primes equals \(c(M)\).
Indeed a diagonal entry in lowest terms with denominator \(u\) contributes a cyclic group of order \(u\) to \(\mathcal D(M)\).
In particular \(\Pr(X\ne0)\le 2k(M)/d\), by counting denominators divisible by \(p\) and using symmetry.
The count of such entries equals the dimension of \(\mathcal D(M)/p\mathcal D(M)\) over \(\mathbb F_p\).
The maximum of these counts is \(k(M)\), by decomposing the finite abelian group into invariant factors.

As in [the two constant paths of C2961](Yin_C_A2961_v1.md#small-cost-without-small-ranks), use independent copies \(X_i\).
The left Smith change acts simultaneously on both choices in every factor since it preserves the integer lattice.
After this change each image lattice is diagonal.
At each coordinate, taking the sum takes the lowest valuation at \(p\) among the lengths, by the greatest common divisor after clearing denominators.
For the full cube this chooses exactly the positive \(X_i\) for the corresponding coordinate at \(p\).
Thus its normalized log index over the original lattice is \(c(M)\).
For the two constant paths only the sign of \(\sum_i X_i\) matters.
The contribution at \(p\) to \(e_N\) is
\[
  \frac12\left(\mathbb E|X|-N^{-1}\mathbb E\left|\sum_i X_i\right|\right)
   =\frac1N\mathbb E\min\left(\sum_i X_i^+,\sum_i X_i^-\right).       \tag{3}
\]
Here \(X_i^\pm=\max(0,\pm X_i)\).
The first expression is nondecreasing in \(N\) by convexity applied to the mean of the \(N\) averages omitting one entry each.
For \(N=2\) it is \(\tfrac14\mathbb E\min(|X_1|,|X_2|)\) by the independent signs.
Every strictly positive value of \(|X|\) occurs with probability at least \(2/d\).
Conditioning on \(|X_1|\) and matching that value gives the lower bound \(\mathbb E|X|/(2d)\).

For an upper bound the smaller sum in (3) is at most the sum of the pairwise minima between the positive and negative lists.
Indeed each term of the smaller sum is at most the entire opposite sum and is covered by the corresponding minima.
For an unordered pair of indices the expected contribution is \(\tfrac12\mathbb E\min(|X_1|,|X_2|)\), at most \(\tfrac12\Pr(X\ne0)\mathbb E|X|\).
Summing and dividing by \(N\) gives the upper bound \((N-1)k(M)\mathbb E|X|/(2d)\).
This proves (1) on summing over primes.

### Arithmetic of products

Both \(\log|\mathcal D|\) and \(k\) are subadditive under multiplication.
Indeed for rational invertible \(U,V\), the subgroup \(\mathcal D(UV)\) of
\[
                 (\Lambda+U\Lambda+UV\Lambda)/\Lambda
\]
lies in an extension of a quotient of \(\mathcal D(V)\) by \(\mathcal D(U)\).
The quotient map for the first group in this extension sends \(x\) in \(\Lambda+V\Lambda\) to \(Ux\) modulo \(\Lambda+U\Lambda\).
It is onto and kills \(\Lambda\).
Use the order bound and the bound on the number of generators of an extension by taking lifts and adjoining generators of the kernel.
Passing to a subgroup of a finite abelian group cannot increase the number of generators, by counting elements killed by each prime, or by invariant factors.
For orthogonals inversion leaves both quantities unchanged by the Smith calculation above.

Let \(v\) have exactly four nonzero entries, each \(1\) or \(-1\), and put \(R_v=I-vv^{\mathsf T}/2\).
This reflection has denominator group cyclic of order two, since all its columns modulo \(\Lambda\) belong to \(\{0,v/2\}\) and at least one gives the nonzero class.
For a product
\[
                      R_{v_1}\cdots R_{v_h}P                        \tag{4}
\]
with \(P\) a signed permutation, require every two consecutive supports to have odd intersection size.
For \(h>0\), after multiplying by \(2^h\) and reducing modulo two, the result is
\[
            v_1(v_1^{\mathsf T}v_2)\cdots
                            (v_{h-1}^{\mathsf T}v_h)v_h^{\mathsf T}P
                       \ne0 \pmod2 .
\]
Thus some image column has order \(2^h\) modulo the coordinate lattice.
The order bound above is exactly \(2^h\), so the group is cyclic of that order.
For \(h=0\) the group is trivial.

### Words with the intersection condition

In dimension at least five the ordinary words in these reflections and signed permutations are dense in the orthogonal group by the plane rotation argument of C2870 v2.
In fact the plane rotations reduce any real orthogonal to diagonal signs by clearing successive columns.
Move every signed permutation to the right, conjugating the later reflections.
This preserves the permitted vectors.

We can impose the intersection condition in (4) to any tolerance.
On the four-element subsets use the graph joining two sets if they differ by one exchange.
It is connected since one may replace unwanted entries one at a time.
It has a triangle among any three four-element subsets of a five-element set.
Thus between any two specified sets there is a walk of odd length, using a detour around the triangle to change parity when necessary.
For two successive reflections with unwanted intersection place the even number of internal vertices of such a walk between their supports.
Use the vectors with positive entries there.
Group these internal vertices into consecutive pairs and replace each pair of reflections by a positive power of that pair arbitrarily close to \(I\).
Such powers exist by compactness, taking two distinct powers close together and using orthogonality.
All new consecutive supports, including at the repetition joins, intersect in three positions.
The inserted product is arbitrarily close to \(I\) by telescoping over the finite list.
Consequently (4) with the required condition is dense.
The same insertion works on any two designated blocks of coordinates of combined size at least five, with the new reflections supported on their union.

### Amplifying without accumulating operator norm error

First repeat the given tuple a fixed number of times to get block size \(m_0\ge5\).
For each member choose an approximation of the form (4) in that size with error below \(\epsilon/2\).
Use \(k\) disjoint copies of this block, so \(d=k m_0\).
If no reflections are needed the repeated permutation already suffices.
Otherwise write the repeated approximation as a product of the reflection portions on successive blocks followed by the common block diagonal permutation.
At each join between successive blocks use the same insertion on those two blocks, transported by the block coordinates, with error below a fixed \(0<\tau<1\) satisfying \(2\tau/(1-\tau)<\epsilon/2\).
The insertion length is independent of \(k\).
This gives a word of length \(O(k)\) in reflections satisfying the intersection condition, with a final signed permutation.

For the norm estimate move the inserted products to the right past the original reflection portions.
Each new product \(C_i\), \(1\le i<k\), is conjugated only by block diagonal orthogonals, so \(C_i-I\) acts within blocks \(i,i+1\) and vanishes on all others.
Its norm is at most \(\tau\).
It suffices to bound \(C_1\cdots C_{k-1}-I\).
On a vector \(x\) let
\[
        y_i=(C_i-I)C_{i+1}\cdots C_{k-1}x,\qquad y_k=0,
\]
and let \(P_i\) project onto blocks \(i,i+1\).
Then
\[
            \|y_i\|\le\tau(\|P_i x\|+\|y_{i+1}\|)
                 \qquad(1\le i<k).
\]
Indeed the suffix applied to \(x\) is \(x+\sum_{j>i}y_j\), and only \(y_{i+1}\) among these changes can meet \(P_i\).
The square sum norm of the \(\|P_i x\|\) is at most \(\sqrt2\|x\|\).
Taking square sum norms in the inequality and using that at most two of the \(y_i\) meet any block gives
\[
   \|(C_1\cdots C_{k-1}-I)x\|
       =\left\|\sum_i y_i\right\|
       \le\sqrt2\left(\sum_i\|y_i\|^2\right)^{1/2}
       \le\frac{2\tau}{1-\tau}\|x\| .
\]
This proves the approximation in (2).
For each generator (4) now gives a cyclic group of order \(2^{O(k)}\), so \(c\) is bounded independently of \(k\).
The remaining bounds follow from subadditivity, inversion and (1).
The choices are made once for each distinct member, with the identity fixed.

### Coprime denominators

For a fixed finite set of forbidden primes, put \(b\) equal to their product.
For a plane rotation use the rational parametrization from the [rotation in C2951](Yin_C_A2951_v1.md#an-index-and-a-coefficient-of-a-polynomial), in the form
\[
             \frac1{1+t^2}\begin{pmatrix}1-t^2&-2t\\2t&1-t^2\end{pmatrix}.
\]
It covers all rotations except the negative identity, which needs no approximation.
Approximate a prescribed parameter by \(t=br/(bn+1)\), choosing \(r\in\mathbb Z\) by nearest rounding as \(n\to\infty\).
The resulting entries have denominators dividing \((bn+1)^2+b^2 r^2\), which is prime to \(b\).
Use the plane decomposition and diagonal signs to approximate each member.
At each successive tensor position forbid all denominator primes already used in earlier positions.
This gives disjoint sets of denominator primes between positions, even for any words and inverses within each position since inversion is transposition.

For the resulting matrices \(M_i\), compare the two constant paths with the full cube in the common diagonal lattice calculation of (3).
At each prime only one position can have a nonzero log modulus, since a rational orthogonal integral at that prime has inverse integral there too.
Therefore the maximum over the cube at every coordinate equals the maximum over the two constant paths.
This gives equal indices, hence equality of the nested sum lattices.
All comparisons use only the multiplication matrices in finite dimension and imply no assertion that a given group can be approximated by them.

## Current assessment

[Selected decision](#decision-reviewed-cyclic-denominators)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T21:21 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Bounds on the difference of the full and constant path indices and simultaneous approximation after direct sums by dyadic orthogonals with cyclic denominator group, with exact cancellation when arbitrary primes and unequal factors are allowed. |
| argument | [Argument](#argument) | Prime-by-prime Smith computation, word estimates for the finite abelian groups, reflections with consecutive odd intersections, norm control along repeated blocks and the coprime construction. |
| dependency | [C2870 v2](Yin_C_A2870_v2.md#decision-reviewed-dyadic-transfer) | Ordinary density of plane rotations generated by the four-coordinate words. |
| dependency | [C2951](Yin_C_A2951_v1.md#decision-reviewed-relative-index) | Two-lattice index and rational plane rotations. |
| dependency | [C2960](Yin_C_A2960_v1.md#decision-reviewed-tensor-width) | Binary tensor choices, full lattice convention and diagonal index calculation. |
| support | [C2961](Yin_C_A2961_v1.md#small-cost-without-small-ranks) | The two constant paths and the normalization of the two indices. |

### Decision reviewed-cyclic-denominators

| Field | Value |
| --- | --- |
| date | 2027-01-01T21:26 |
| status | proved |
| reason | The Smith form gives the two bounds in (1). The odd intersections concentrate the dyadic denominator in one cyclic group, including across arbitrarily many repeated blocks with uniform norm approximation. R2952 checks these steps and the exact sum equality at disjoint denominator primes. The estimates concern the difference of the costs, without a bound forcing either cost to vanish. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Bounds on the difference of the full and constant path indices and simultaneous approximation after direct sums by dyadic orthogonals with cyclic denominator group, with exact cancellation when arbitrary primes and unequal factors are allowed. |
| argument | [Argument](#argument) | Prime-by-prime Smith computation, word estimates for the finite abelian groups, reflections with consecutive odd intersections, norm control along repeated blocks and the coprime construction. |
| dependency | [C2870 v2](Yin_C_A2870_v2.md#decision-reviewed-dyadic-transfer) | Ordinary density of plane rotations generated by the four-coordinate words. |
| dependency | [C2951](Yin_C_A2951_v1.md#decision-reviewed-relative-index) | Two-lattice index and rational plane rotations. |
| dependency | [C2960](Yin_C_A2960_v1.md#decision-reviewed-tensor-width) | Binary tensor choices, full lattice convention and diagonal index calculation. |
| support | [C2961](Yin_C_A2961_v1.md#small-cost-without-small-ranks) | The two constant paths and the normalization of the two indices. |
| review | [R2952](../audits/reviews/Yin_R_A2952_v1.md#finding) | Independent review of both index estimates, the word construction, norm control, products, simultaneous choices and the variant at disjoint primes. |
