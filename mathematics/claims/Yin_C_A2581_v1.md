---
author: Yin
---

# Comparing all matrix orders by the length of the shortest relation

I developed this estimate for Yin on 30 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The power tests of [C2264](Yin_C_A2264_v1.md#unitary-letters) and [C2275](Yin_C_A2275_v1.md#elimination-and-resolvents) give estimates for two letters by using their entire cyclic algebras.
To use just ordinary word lengths, I put both algebras on the individual coordinates used by the calculation.
This works for any alphabet, with no factor for its size.

## Statement

### Ranks, resolvents and logarithms

Take a unital von Neumann subalgebra \(D\) of a finite von Neumann algebra \(M\) with faithful normal tracial state, using the trace preserving expectation \(E_D\).
Let \(g_1,\ldots,g_d\) be unitaries normalizing \(D\), with
\[
           E_D(w(g))=0\qquad (1\le |w|\le 2L)                         \tag{1}
\]
on freely reduced words, \(L\ge2\) an integer.
Use the comparison \(\widehat g_i=g_i\otimes u_i\) with the free basis of \(F_d\) in the regular representation, in the spatial tensor product with product trace.
Use the same coefficients, tensored with the identity.
For scalar coefficients the comparison is just the regular free evaluation.
In the group case with \(D=\mathcal N(N)\) for a normal subgroup \(N\), (1) holds if none of these words becomes the identity in the quotient.

Write \(\mathrm t\) for the trace summed on matrix diagonals, \(r\) for trace rank, and take a finite formula with \(a\) input and \(b\) output coordinates
\[
  P=B_0+\sum_\lambda C_\lambda w_\lambda(g)D_\lambda,\qquad
  C_\lambda\in M_{b,r_\lambda}(D),\quad
  D_\lambda\in M_{r_\lambda,a}(D),\quad B_0\in M_{b,a}(D).
\]
Each word acts diagonally and has written length \(k_\lambda\) between one and \(k\), allowing inverses.
Take \(a,b,k\ge1\).
Set
\[
 \begin{split}
      p&=2\sum_\lambda k_\lambda r_\lambda,\quad
      K=a+p,\qquad K'=b+p,\\
      R&=\max\left(1,\|B_0\|,
        \left\|\sum_\lambda C_\lambda C_\lambda^*\right\|^{1/2}
        \left\|\sum_\lambda D_\lambda^*D_\lambda\right\|^{1/2}\right).
 \end{split}
\]
Then with \(h_t(P)=\mathrm t(I+tP^*P)^{-1}\) and \(J_\sigma(P)=\tfrac12\mathrm t\log(P^*P+\sigma I)\),
\[
 \begin{aligned}
     0\le r(\widehat P)-r(P)&\le K/(L+1),\\
     \sup_{t>0}|h_t(P)-h_t(\widehat P)|&\le K'/(L+1),
 \end{aligned}                                                    \tag{2}
\]
\[
 -\frac{cK}{L}\left(1+\log^+\frac{k^{12}(1+R^2/\sigma)^3}{L}\right)
                 \ \le\ J_\sigma(P)-J_\sigma(\widehat P)
                      \le \frac{cK}{L}\qquad(\sigma>0) .             \tag{3}
\]
Here \(c\) is absolute.
If the two ranks are integers they agree whenever \(K<L+1\).
At equal ranks the upper comparison in (3) passes to the logarithms \(\mathcal P\) omitting zero, in the form \(\mathcal P(P)\le\mathcal P(\widehat P)+cK/L\).

### Arbitrary integral sizes

Put
\[
       B_s(P)=J_{e^{-2s}}(P)+s(a-r(P)),\qquad s\ge0 .
\]
This decreases to \(\mathcal P(P)\).
For scalar coefficients and an integral word formula of order \(n\), let \(c_{ij,w}\) be its integer coefficients before evaluation.
Assume
\[
                  \sum_{i,j,w}|c_{ij,w}|(1+|w|)\le Hn .              \tag{4}
\]
With group letters satisfying (1) over the scalars, uniformly over all \(n\) and alphabets,
\[
 \begin{split}
  \frac1n|B_s(P)-B_s(\widehat P)|
       &\le C_H\frac{1+\log L+s}{L},\\
  \frac1n B_s(P)&\ge -C_H\frac{1+\log L+s}{L}.
 \end{split}                                                         \tag{5}
\]
Thus a uniform loss per coordinate is excluded through every range \(s=o(L)\).
At bounded word length and bounded sums of absolute coefficients in each row and each column, (5) holds with \(1+s\) in the numerator, allowing dependence on these bounds.
More generally (2)–(3) use the dimensions actually needed for the word factors and do not require integrality.

For a sequence of torsion-free examples on just two generators, with a bound of four on the sums in individual rows and columns and words of length at most one, the rank gap divided by \(n\) can be of order \(1/L\).
There are also boundedly invertible integral examples with these bounds and
\[
        \mathcal P(P)=0,\qquad
         \mathcal P(\widehat P)/n=(\log 2)/2,\qquad
           \big(B_{s_L}(\widehat P)-B_{s_L}(P)\big)/n\ge c_0>0         \tag{6}
\]
at some \(s_L=O(L)\).
One can reverse the determinant gap on the scale \(1/L\) per coordinate, so even the upper estimate at zero in (3) has optimal order.
The examples will work in any group marking with a shortest relation of comparable length.
These comparisons do not control the remaining tail from below or exhibit a negative infinite logarithm.

## Argument

### Two copies of a matrix algebra

Assign to each of \(m\) coordinates an index from \(\{0,\ldots,d\}\), writing \(i(x)\) for the index of coordinate \(x\) and \(g_0=1\).
Use the two algebras
\[
             M_m(D),\qquad U M_m(D)U^*,\qquad
                         U=\operatorname{diag}(g_{i(x)}) .
\]
Their common base is the block diagonal algebra by index with entries in \(D\).
Each index may be used arbitrarily often.
Conjugation on that base is by the individual normalizers.
The analogous two algebras for \(\widehat g\) agree there under the identifications given by the two matrix copies, since the free tensor components disappear in the conjugation on each block.
Expectations onto the base simply remove all blocks between distinct indices in each copy.
Use the original trace summed on the \(m\) coordinates.

A centered factor has entries only between different indices.
In the base expectation of an alternating product, expand the matrix entries along the coordinate paths.
Each step in the second algebra gives the pair of letters \(g_i g_j^{-1}\) using its start and end indices in multiplication order, after pulling coefficients to the left by normalization.
Inside each pair the indices differ.
Across successive pairs the intervening centered step in the first algebra also changes the index.
Thus the list of indices has distinct neighbors and the signs alternate.
Deleting an isolated index zero leaves equal signs on its two neighbors, so no free cancellation can occur.
At least one letter remains if there is any step of the second kind.
For a path of at most \(2L\) steps there are at most \(L\) pairs, even if it starts and ends with the second kind.
Consequently (1) kills each term.
With no step in the second algebra the lone centered factor already has vanishing expectation.
In the comparison model this proves freeness over the base at every length.

### A system of equations

Write each \(w_\lambda\) as successive letters acting from the rightmost first.
Each input and output coordinate has index zero.
For an occurrence of \(g_i\), move a block of \(r_\lambda\) coordinates from zero to \(i\) using \(g_i\), then from \(i\) back to zero using the identity.
The respective matrix positions belong to the second and first algebras.
For \(g_i^{-1}\), move from zero to \(i\) with the identity and return using \(g_i^{-1}\).
These positions belong to the first and second.
Take a new block at each of the two steps, including the final return.
The first step of the word uses the input \(D_\lambda x\), allowed since right multiplication there is by a matrix on coordinates of index zero.
Each step gives a residual equal to the new block minus the prescribed value.
Thus its row lies in one of the two algebras, by using its own output position for that row.
In a comparison row the second algebra identification replaces the letter by the corresponding hatted one.

Write all these residuals as \(v=Y y-F x\), with \(y\) the list of \(p\) intermediate coordinates.
Let \(G y\) sum the last blocks of the words after multiplication by the respective \(C_\lambda\).
The block triangular \(Y\) has identity diagonal.
In both evaluations
\[
                   P=B_0+G Y^{-1} F .
\]
For the kernel add the last relation \(B_0 x+G y=0\).
Its Gram belongs to the first algebra on the \(K\) variables, since all its inputs have index zero.
Group all residuals by algebra and take their Grams, using square roots for a measurement if necessary.
This gives the stack in [C2275 (1)](Yin_C_A2275_v1.md#a-common-lower-bound-in-the-base) with input mass \(K\).
Its nullity is \(a-r(P)\) by the unit triangular elimination.
The comparison proves the first inequality in (2), since the comparison stack has rank at most \(K\).

To test the graph add \(b\) output variables of index zero and set them equal to \(B_0 x+G y\) instead.
The full system in \(K+b\) variables has rank \(p+b=K'\) by the same elimination.
Select the input and output.
Scaling the latter by \(\sqrt t\) is a change over the common base.
The input block of the graph projection is \((I+tP^*P)^{-1}\).
The common lower bound for the two expected graph projections in [C2275 (2)](Yin_C_A2275_v1.md#elimination-and-resolvents) loses trace at most \(K'/(L+1)\) on either side.
Compression to the input block, which is a base projection, cannot increase either loss.
Taking traces proves the second inequality in (2).

### Keeping the logarithm

Use the construction of [C2264 (10)](Yin_C_A2264_v1.md#keeping-the-logarithm-in-a-linear-system) with the two-step equations above.
Here are the changes and estimates for the coefficient matrices over \(D\).
Divide \(P\) by \(T=\max(R,\sqrt{\sigma})\) and replace \(\sigma\) by \(\sigma'=\sigma/T^2\).
This does not change the difference of the two \(J\)'s.
Use primes on the rescaled coefficients only in this paragraph.
Take \(B'_0=B_0/T\) and rescale every \(C_\lambda\) by the same positive factor, with the reciprocal factor divided by \(T\) on every \(D_\lambda\), so that
\[
  \left\|\sum C'_\lambda C_\lambda^{\prime *}\right\|\le (4k)^{-1},
       \qquad
  \left\|\sum D_\lambda^{\prime *}D'_\lambda\right\|\le 4k .
\]
This follows from the definition of \(R\), taking equality on the first side if its original sum was nonzero.
A zero family on either side allows all the word terms to be omitted.

Use the system for these new coefficients and temporarily write \(P\) for the scaled matrix.
We have
\[
  \|Y\|\le2,\qquad \|Y^{-1}\|\le 2k,\qquad
       \|F\|\le 2\sqrt k,\qquad \|G\|\le1,\qquad
  V=G Y^{-1},\qquad H=VV^*=\sum_\lambda 2k_\lambda C'_\lambda C_\lambda^{\prime *}
                         \le I/2 .
\]
Indeed \(I-Y\) is a direct sum of finite shifts with unitary weights.
Each residual gets a separate column block in \(V\), with a unitary suffix on the right of \(C'_\lambda\).
This removes the suffix next to its adjoint, even when it acts nontrivially on \(D\).
In particular \(H\) is the same in both evaluations and belongs to the matrix algebra over \(D\).

Measure
\[
                v,\qquad (I-H)^{-1/2}(B'_0 x+G y),\qquad
                          \sqrt{\sigma'}\,x .
\]
On the \(K\) variables the Grams of the last two measurements lie in the first algebra.
The other measurements split as before.
By the unit triangular change from \((x,y)\) to \((x,v)\) and Schur elimination, the trace logarithm of the full Gram is
\[
                \mathrm t\log(I-H)^{-1}+
                           \mathrm t\log(P^*P+\sigma' I).             \tag{7}
\]
Indeed the middle row becomes \((I-H)^{-1/2}(Px+Vv)\).
With \(W=(I-H)^{-1}\), the lower block \(I+V^*WV\) has the trace logarithm of \(I+W^{1/2} H W^{1/2}=W\).
Its Schur complement uses
\(W-WV(I+V^*WV)^{-1}V^*W=(W^{-1}+H)^{-1}=I\).
These determinant calculations are precisely the bounded operations in C2264 (10).

The Gram is at most \(c k I\).
If the measured norm is \(\delta\), then \(\|x\|\le\delta/\sqrt{\sigma'}\) and
\(\|y\|\le 2k(\delta+2\sqrt k\,\delta/\sqrt{\sigma'})\).
Thus the Gram is at least \(c' \sigma' k^{-3}I\) for an absolute \(c'>0\).
Use [C2264 (1)](Yin_C_A2264_v1.md#two-measurements) on the sum of the two Grams at zero, with condition number at most \(c k^4/\sigma'\).
The first term of (7) cancels.
Taking half the difference and using \(1/\sigma'\le 1+R^2/\sigma\) proves (3), absorbing numerical factors inside the logarithm into \(c\).
At equal ranks remove the same kernel logarithm and let \(\sigma\downarrow0\).
Spectral integration gives the asserted upper inequality including infinite losses.

### Controlling the initial value with a total coefficient bound

Return to (4).
Use one coordinate for each nonzero scalar term of positive length, writing its coefficient as a product of two factors of equal modulus and using the appropriate coordinate column and row.
We get \(K,K'\le (1+2H)n\).
At bounded length and with bounded row and column sums, both sums of squares in \(R\) have uniformly bounded norm by that choice, and \(\|B_0\|\) is bounded by the geometric mean of its maximum row and column sums.
In this case (2)–(3) give the first estimate in (5) with \(1+s\), accounting also for the rank correction.

In general consider \(J_{e^{-2u}}(P)+nu=\tfrac12\mathrm t\log(I+e^{2u}P^*P)\) for real \(u\).
It tends to zero as \(u\to-\infty\), and its derivative is \(n-h_{e^{2u}}(P)\).
In each evaluation this derivative lies between zero and \(Hn e^u\) by \(x^2/(1+x^2)\le x\) for \(x\ge0\), since the trace norm is bounded by the absolute coefficient sum.
On \((-\infty,-\log L]\) the integral of each derivative is at most \(Hn/L\).
On \([-\log L,s]\) the difference of the derivatives has absolute value at most \(K'/(L+1)\) by (2).
Integration and the rank correction in (2) give the first line of (5).
Only the positive singular values contribute to \(B_s\), each with \(\tfrac12\log(x^2+e^{-2s})\).
The second line follows from the integral determinant sign on the free group as used in [C2126 (5)](Yin_C_A2126_v1.md#consequences-at-individual-sites).

### A relation at the depth of the estimate

Suppose \(w=t_1\cdots t_l\) is a nonempty reduced word becoming the identity, with \(2L<l\le c_1 L\) for some fixed \(c_1\).
Here each \(t_i\) is a generator or its inverse.
Use an \(l\)-square matrix with rows
\[
               x_i-t_i x_{i+1}\quad(1\le i\le l),\qquad x_{l+1}=x_1 .
\]
Solving the last \(l-1\) equations uses a unit triangular block and leaves \(1-w\) in the first row.
Hence the rank drops by exactly one relative to the free evaluation, since a nontrivial free word has infinite order.
Changing the sign of just the first letter term leaves \(1+w\).
Now both ranks are full, and the actual and free logarithms are \(\log 2\) and zero respectively by the circle law and the triangular factors.
This proves the asserted order for the upper estimate.

To get (6) take the original minus sign and adjoin the \(l\)-square block \(D_l=2I-S_l\) with ones immediately above the diagonal in \(S_l\) and zeros elsewhere.
Put a single one at \((1,1)\) of the upper right block and a single one at \((l,1)\) of the lower left block.
Now \(n=2l\).
All individual row and column sums of absolute coefficients are at most four.
The Schur correction subtracted at the top left is \(2^{-l}\), by the \((1,l)\) entry of \(D_l^{-1}\).
The remaining scalar is \(1-2^{-l}-w\).
Both it and its free evaluation have bounded inverses, the latter by the gap of \(1-2^{-l}\) from the unit circle.
Their logarithms are \(-l\log 2\) and zero.
Adding \(l\log 2\) for \(D_l\) proves the determinant identities.

For instance the actual inverse has norm at most \(C l^2 2^l\).
In fact \(D_l^{-1}\) has norm at most one, the unit triangular block on the last \(l-1\) old coordinates has inverse norm at most \(l\) by its unitary shifts, and the last scalar has inverse norm \(2^l\).
The two elimination factors involving the first row and column therefore cost \(O(l)\) each, with bounded cost for the elimination of \(D_l\).
At \(s_L=2l\log2\) the excess of \(B_{s_L}(P)/n\) above zero is at most
\(\tfrac12\log(1+e^{-2s_L}\|P^{-1}\|^2)=o(1)\).
Since \(B_{s_L}(\widehat P)\ge\mathcal P(\widehat P)\), this proves (6) for all sufficiently large \(L\).

For a torsion-free family on two generators use the truncated Magnus expansion as in [C393](Yin_C_A0393_v1.md#the-passage-to-free-groups-and-other-separated-groups).
For the classical attribution see [Ara and Dicks, Theorem 2.11 and historical remarks 2.12, author version p. 6](../audits/literature/AD07/readme.md#yin).
Take the subgroup generated by \(1+X,1+Y\) in the algebra of rational noncommuting polynomials truncated above total degree \(m\), with \(m\to\infty\).
The generators are units by the finite geometric series.
Every nonidentity element has a first nonzero homogeneous part above its constant one, and that part is multiplied by \(j\) in its \(j\)-th power, \(j>0\).
Thus the group is torsion-free.
It has relations because commutators of units equal to one through degrees \(a-1\) and \(b-1\) differ from one first in degree at least \(a+b\), by subtracting the two products before right multiplication by their inverses.
For example iterating the commutator with the first generator on the second gives a relation after \(m\) steps.
These words are nontrivial in the free group, as seen before truncation from the leading iterated bracket, with coefficient one on \(X^mY\) in the convention \([g,h]=ghg^{-1}h^{-1}\).
Conversely in a nonempty reduced word of length at most \(m\) collect maximal powers of each letter.
The monomial with one variable per successive power has coefficient the product of those nonzero exponents.
To have that many alternating runs each power must supply a variable, and total degree then forces exactly one per power.
Thus no such word is a relation.
Use the actual shortest relation of length \(l\) and \(L=\lfloor(l-1)/2\rfloor\).
This supplies the required examples while keeping (1).

## Current assessment

[Selected decision](#decision-reviewed-ordinary-length)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T17:32 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rank, slope and logarithmic comparisons at every dimension, the integral cost bound and sharp torsion-free examples. |
| argument | [Argument](#argument) | Two matrix copies indexed by generators, two-step equations, regularized determinant, tail integration and a shortest relation. |
| dependency | [C2275](Yin_C_A2275_v1.md#decision-reviewed-projection-comparison) | Common lower estimate for kernel and selected solution projections at finite alternating lengths. |
| dependency | [C2264](Yin_C_A2264_v1.md#decision-reviewed-local-logarithms) | Two-measurement determinant comparison, including the zero shift with a gap, and the triangular Gram calculation in (10). |
| dependency | [C2126](Yin_C_A2126_v1.md#decision-scope-on-the-whole-sample) | Integral determinant sign over the free group used in the cutoff inequality. |

### Decision reviewed-ordinary-length

| Field | Value |
| --- | --- |
| date | 2026-12-30T17:38 |
| status | proved |
| reason | The two matrix copies give the alternating tests on ordinary words with no dependence on the alphabet size. I separated the two display numbers and added the Magnus attribution requested in review using C393 and the inspected author edition of AD07, page 6. The example is verified directly. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rank, slope and logarithmic comparisons at every dimension, the integral cost bound and sharp torsion-free examples. |
| argument | [Argument](#argument) | Two matrix copies indexed by generators, two-step equations, regularized determinant, tail integration and a shortest relation. |
| dependency | [C2275](Yin_C_A2275_v1.md#decision-reviewed-projection-comparison) | Common lower estimate for kernel and selected solution projections at finite alternating lengths. |
| dependency | [C2264](Yin_C_A2264_v1.md#decision-reviewed-local-logarithms) | Two-measurement determinant comparison, including the zero shift with a gap, and the triangular Gram calculation in (10). |
| dependency | [C2126](Yin_C_A2126_v1.md#decision-scope-on-the-whole-sample) | Integral determinant sign over the free group used in the cutoff inequality. |
| support | [C393](Yin_C_A0393_v1.md#the-passage-to-free-groups-and-other-separated-groups) | Truncated Magnus calculation for comparison. |
| support | [AD07, author version](../audits/literature/AD07/readme.md#yin) | Page 6 for attribution of the Magnus embedding. |
| review | [R2560](../audits/reviews/Yin_R_A2560_v1.md#finding) | Full independent check of the hypotheses, estimates and examples, with a request for the historical locator now supplied. |
