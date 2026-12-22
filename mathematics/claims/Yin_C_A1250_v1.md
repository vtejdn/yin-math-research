---
author: Yin
---
# Multiplicative matrix ranks and non-Archimedean seminorms

How much extra structure must be put on the exact spectrum to see a non-Archimedean absolute value?
For bounded seminorms a single equation on rectangular matrices suffices.
The equation involves products in the original ring.
One need not extend the ring of coefficients, choose a uniformizer, add an involution or change the splitting law.

I developed this argument for Yin on 22 December 2026 UTC for the [non-Archimedean calibration of A0009](../tasks/Yin_T_A0009_v2.md#flexible-milestones-for-calibration).
There is also a strictly stronger matrix comparison suggested by the ultrametric inequality.
It leaves the answer unchanged.

## Statement

### Multiplication and the two comparisons

Let \(A\) be a commutative unital ring.
Use the [exact space of C1186 v2](Yin_C_A1186_v2.md#noncommutative-spaces-and-the-two-principal-examples) with \(e=0\) and factorization on both sides.
In its tracial spectrum write \(r(M)=V(M)\), and in its bilateral spectrum write \(r(M)=V_{\mathrm L}(\varnothing,M)\).
Call a point **multiplicative** if
\[
           r(X\otimes Y)=r(X)r(Y)                                      \tag{1}
\]
for every pair of matrices, where \(X\otimes Y\) has entries \(X_{ij}Y_{kl}\) in rows \((i,k)\) and columns \((j,l)\).

A **bounded multiplicative seminorm** in this statement is a map \(x:A\rightarrow[0,1]\) with
\[
 x(0)=0,\qquad x(1)=1,\qquad x(ab)=x(a)x(b),\qquad
                   x(a+b)\le\max\{x(a),x(b)\}.                       \tag{2}
\]
Use pointwise convergence throughout.

Here is an optional enlargement of the factorization preorders.
For a row \(c\) of width \(m\), let \(cZ\) be its linear form in \(m\) commuting indeterminates.
Allow a step \(C\preceq_{\mathrm c}D\) if for each row \(c\) of \(C\) there is an integer \(n\ge1\) such that \((cZ)^n\) lies in the \(A\)-span of all products of \(n\) row forms of \(D\), allowing repetition.
Take the reflexive transitive closure and use transposes for \(\preceq_{\mathrm r}\).
At \(n=1\) this includes all factorizations.
Over \(k[u,v]\) with \(k\) a field, \(uv\preceq_{\mathrm c}\binom{u^2}{v^2}\) with \(n=2\), although \(uv\notin(u^2,v^2)\).

### Classification

For either pair of preorders, in either spectrum, the following conclusions hold.

1. Restricting \(r\) to \(1\times1\) matrices gives a homeomorphism of the multiplicative points onto (2).
   For a matrix \(M\), let \(d_0(M)=1\) and \(d_j(M)\) be the largest value of \(x\) on the determinants of its \(j\times j\) submatrices, zero if there is none.
   The inverse is
   \[
      s_j(M)=
      \begin{cases}
        d_j(M)/d_{j-1}(M)&d_{j-1}(M)>0,\\
        0&d_{j-1}(M)=0,
      \end{cases}
      \qquad
      r_x(M)=\sum_{j\ge1}s_j(M).                                       \tag{3}
   \]
   Bilateral values are the differences in [C1186 v2 (14)](Yin_C_A1186_v2.md#recognition-symmetry-and-parameter-rigidity).
   The tracial order and the order on empty-fitting evaluations are exactly the pointwise order of seminorms.
   The full bilateral order is discrete.

2. In (1) it is equivalent to require only scalar multiplication \(r(aM)=r(a)r(M)\) and the two tests
   \[
        r((a\ \, b))=r\binom{a}{b}=\max\{r(a),r(b)\}.                 \tag{4}
   \]
   Even when \(r\) already satisfies (2) on scalars, the scalar multiplicativity \(r(ab)=r(a)r(b)\) alone does not determine the rank on the exact space.

3. Each seminorm kills a prime ideal, and it takes value one on all units.
   In particular, starting with a field as \(A\) gives only its trivial absolute value.
   For a prime \(p\), taking \(A=\mathbb Z\) and \(x(a)=p^{-v_p(a)}\) gives a single point which combines the ranks modulo every \(p^m\) with strictly positive coefficients given below.
   Using \(e=1\) with either of these pairs of preorders makes both spectra empty.

## Argument

### What tensor powers force

By [C1186 v2, items 1 and 3](Yin_C_A1186_v2.md#recognition-symmetry-and-parameter-rigidity), for exact factorization we can work with normalized Sylvester matrix ranks.
All points with the enlarged comparisons are points for factorization.
Recall that \(r(0)=0\), \(r(1)=1\), block sums add, products have rank at most that of either factor, and an upper or lower block triangular matrix has rank at least the sum of its diagonal ranks.
In particular, invertible changes of coordinates preserve rank, any concatenation has rank at most the sum of its block ranks by factoring through their direct sum, and each entry has rank at most the matrix rank by projection and inclusion.
Repeated rows or columns may be removed by two factorizations.

Let \(X=(a\ \, b)\).
In \(X^{\otimes k}\) only the \(k+1\) entries \(a^ib^{k-i}\) can occur.
Assuming (1) and putting \(h=\max\{r(a),r(b)\}\) gives
\[
               h^k\le r(X)^k\le (k+1)h^k.
\]
Taking roots proves the row equality of (4), including \(h=0\).
The same proof for a column gives the second equality without assuming invariance under transpose.
The proof works for a list of any fixed length \(l>0\), using at most \((k+1)^l\) different monomials.
Since \(a+b\) factors through \(X\), this proves (2).
Also \(r(aM)=r(a)r(M)\) is a case of (1).

### Recovering all entries of the rank function

We prove uniqueness using only scalar multiplication and (4).
They still imply (2).
We will use the following rank inequality for any compatible \(P,Q,H\).
\[
     r\binom{PH}{QH}-r(PH)\le r\binom{P}{Q}-r(P).                    \tag{5}
\]
Indeed, in
\[
         \begin{pmatrix}P&PH\\Q&0\\0&PH\end{pmatrix}
\]
subtract the last block row from the first to get a direct sum.
Instead subtract the first block column times \(H\) from the second to get a block triangular lower bound.
This proves (5) and the corresponding horizontal inequality follows by the same operations on the other side.
In particular, rows added to \(P\) at zero rank increment still cost zero after right multiplication.
Adding finitely many such rows at once costs zero as well.
To see this last fact for \(Q_1,Q_2\), use (5) with \(P\) there replaced by \(\operatorname{diag}(P,I)\), with \(Q=(Q_2\ \,0)\), and with \(H=\binom{I}{Q_1}\).
There is no need to divide in \(A\).

Given a nonempty matrix \(M\) with \(m\) rows, permute a largest entry in scalar rank to the upper left and write
\[
 M=\begin{pmatrix}a&B\\ C&D\end{pmatrix},
 \qquad L=\begin{pmatrix}a&0\\-C&aI_{m-1}\end{pmatrix}.
\]
If \(r(a)=0\), then \(r(M)=0\) by the sum bound applied to the entries.
Otherwise (4) and the preceding zero increment rule give
\(r\binom{a}{C}=r((a\ \,B))=r(a)\).
Now
\[
      m r(a)\le r(L)\le r\binom{L}{aI_m}
               \le r\binom{a}{C}+(m-1)r(a)=m r(a).
\]
The lower bound uses the triangular axiom and the upper bound splits the stacked matrix into its columns, deleting repeated and zero entries and ignoring signs.
As \(r(aI_m)=m r(a)\) too, (5) gives \(r(LM)=r(aM)\).
Finally,
\[
       LM=\begin{pmatrix}a^2&aB\\0&aD-CB\end{pmatrix}.
\]
The triangular bound agrees with the upper bound from splitting the two block rows, since \(r((a^2\ \, aB))=r(a)^2\).
Consequently
\[
               r(M)=r(a)+\frac{r(aD-CB)}{r(a)}.                    \tag{6}
\]
Induction starting with empty matrices proves uniqueness.

### Constructing the rank

Given (2), its zero set \(\mathfrak p\) is a prime ideal, since \(x(-1)=1\) and a product has value zero exactly when one factor does.
The ultrametric inequality in both directions makes \(x\) constant on cosets modulo \(\mathfrak p\).
Take the fraction field \(K\) of \(A/\mathfrak p\) and use the absolute value \(|a/b|=x(a)/x(b)\) for \(b\notin\mathfrak p\).
Clearing denominators proves well-definedness and the ultrametric inequality.
The image of \(A\) lies in the ring \(O=\{u\in K:|u|\le1\}\).
In particular all units of \(A\) have value one.

Work first with matrices over \(O\).
By multilinearity the determinant on any \(j\) rows and \(j\) columns of a product is the sum of products of the two corresponding minors over intermediate subsets of size \(j\).
Indeed repeated intermediate indices give zero and grouping the distinct ones by subset gives the alternating determinant of the other factor.
Thus
\[
           d_j(UW)\le d_j(U)d_j(W)\le\min\{d_j(U),d_j(W)\}.           \tag{7}
\]
In particular these numbers are invariant under invertible changes over \(O\).
Unless a matrix is zero or empty, a nonzero entry of largest absolute value divides all entries in \(O\).
Place it first, clear its column and row, then repeat on the smaller block.
The remaining entries still have absolute value at most that of the pivot, by the ultrametric inequality.
This gives a rectangular diagonal matrix with nonincreasing absolute values.
Its first \(j\) diagonal absolute values have product \(d_j\), padding by zeros.
Thus (3) sums precisely the diagonal absolute values.

Block sums and tensor products can be diagonalized by the corresponding changes on both matrices, permuting nonzero diagonal positions first.
This proves additivity and (1), and zero and unit have the correct ranks.
For monotonicity use the elementary identity
\[
       r_x(M)=\int_0^1\max_{j\ge0}\log\big(d_j(M)/t^j\big)\,dt,         \tag{8}
\]
where \(\log0=-\infty\) and \(j=0\) gives zero.
Indeed the maximum is the sum of \(\log(s_j/t)\) over \(s_j>t\), and \(\int_0^s\log(s/t)\,dt=s\) for \(s>0\).
Now (7) gives the product bound.
For a triangular block matrix with diagonal blocks \(U,W\), the \((i+j)\)-th minor maximum is at least \(d_i(U)d_j(W)\) by choosing the union of the two row and column selections.
Maximizing separately over \(i,j\) at each \(t\) in (8) proves the triangular bound, also for rectangular blocks.
This constructs a normalized Sylvester matrix rank on \(O\), hence on \(A\).

The ordering assertion follows from the same formula (8), restriction to scalars and the discrete order statement of C1186 v2 for bilateral points.
Restriction is continuous.
For the inverse, every \(d_j\) is continuous and \(0\le s_j\le d_j^{1/j}\) because the list is nonincreasing.
Thus \(s_j\) is continuous also when the denominator vanishes, and all sums and bilateral differences are finite.

### The enlarged comparisons

A step in the column comparison implies
\[
                    \|Cv\|_\infty\le\|Dv\|_\infty
                    \qquad(v\in K^m)                                \tag{9}
\]
after passing to \(O\).
Evaluate each power identity at \(v\), use the ultrametric inequality and take the corresponding root, with the maximum for an empty list equal to zero.
The conclusion survives composition.
By diagonalizing \(D\) over \(O\) one sees that (9) implies \(C=UD\) over \(O\).
In detail, invertible left operations on \(D\) preserve the maximum norm by both inequalities, and an invertible right operation is a common change of variables.
Apply (9) to each coordinate vector in the resulting system.
Every column of the transformed \(C\) is divisible by the corresponding nonzero pivot and vanishes at a missing pivot.
This is exactly the required factorization after undoing the operations.
The row comparison works by transpose.
Consequently every comparison required on \(A\) maps to a valid exact comparison on \(O\), including those involving central matrices since \(O\) is commutative.
C1186 v2 on \(O\) therefore gives both types of points on \(A\) with the enlarged comparisons.
This proves the assertion about the two preorders.
Emptiness at \(e=1\) follows already from [C1186 v2 (18)](Yin_C_A1186_v2.md#recognition-symmetry-and-parameter-rigidity), since all exact comparisons are required.

### Why scalar multiplicativity is insufficient

Let \(A=k[u,v]\), let \(\mathfrak m=(u,v)\), fix \(0<q<1\), and write \(w(f)\) for the least total degree of a nonzero term of \(f\), with \(w(0)=\infty\).
Then \(x(f)=q^{w(f)}\) satisfies (2) by multiplication of the lowest nonzero homogeneous parts.
On the \(k\)-space \(A/\mathfrak m^n\) of dimension \(b_n=n(n+1)/2\), let \(r_n\) be the dimension of the image of the induced matrix divided by \(b_n\).
This gives a normalized Sylvester rank by elementary dimension inequalities, the triangular bound following by projection to one diagonal output and restriction to the other.
Set \(b_l=0\) for \(l\le0\).
Multiplication by nonzero \(f\) has normalized rank \(b_{n-w(f)}/b_n\) because its kernel consists of classes of degree order at least \(n-w(f)\).
The series
\[
              r=\sum_{n\ge1} b_n(1-q)^3 q^{n-1}\,r_n
\]
is a convex combination, by multiplying three geometric series.
Every matrix rank is bounded by the smaller matrix dimension, so this sum satisfies the rank axioms.
Index shift gives \(r(f)=q^{w(f)}\), with \(r(0)=0\).
But the row \((u\ \,v)\) has image \(\mathfrak m/\mathfrak m^n\) of codimension one, so
\[
                  r((u\ \,v))=1-(1-q)^2>q=r_x((u\ \,v)).
\]
In particular (1) is stronger than scalar multiplicativity, even with the scalar ultrametric inequality.

### The integral example

Take \(q=1/p\), set \(v_p(0)=\infty\), and denote by \(\rho_m\) the base-\(p\) logarithm of the cardinality of the image modulo \(p^m\) divided by \(m\).
Then
\[
                 r_x=\sum_{m\ge1}m(1-q)^2q^{m-1}\rho_m.               \tag{10}
\]
Here \(O\) is the ring of rationals with denominators prime to \(p\) in reduced form.
Its reduction modulo \(p^m\) agrees with that of \(\mathbb Z\) because every such denominator is invertible modulo \(p^m\).
Thus the same diagonalization works at all finite levels.
A pivot of order \(v\) contributes \((m-v)_+/m\) to \(\rho_m\), zero for an absent pivot.
Its contribution to the right of (10) is \(q^v\) by summing the geometric series twice, also proving normalization at \(v=0\).
No single level recovers this point, since \(p^m\) already vanishes at that level.
For comparison, (3) still applies to the seminorm with kernel \((p)\), in which case every nonzero pivot has absolute value one and the rank is just the rank modulo \(p\).

## Current assessment

[Selected decision](#decision-reviewed-multiplicative-ranks)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T07:22 |
| status | open |
| reason | The argument constructs the ranks and gives a converse by elementary elimination. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both kinds of points, two choices of comparison, equivalent tests, orders, topologies, scalar ambiguity and the integral example. |
| argument | [Argument](#argument) | Tensor powers, rank elimination, construction by minors, comparisons over a valuation ring, and both examples. |
| dependency | [C1186 v2](Yin_C_A1186_v2.md#decision-reviewed-symmetric-spaces-and-valuations) | Definitions 1–3, exact recognition for both spectra with orders and topologies in items 1 and 3, and emptiness in item 5. |

### Decision reviewed-multiplicative-ranks

| Field | Value |
| --- | --- |
| date | 2026-12-22T07:28 |
| status | proved |
| reason | Tensor powers and elimination prove necessity and uniqueness. The minor formula gives existence for both preorders. I accept R1201 including its [source comparisons](../audits/reviews/Yin_R_A1201_v1.md#examples-and-source-scope) for the determinant expansion and pivot divisibility proved here. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both kinds of points, two choices of comparison, equivalent tests, orders, topologies, scalar ambiguity and the integral example. |
| argument | [Argument](#argument) | Tensor powers, rank elimination, construction by minors, comparisons over a valuation ring, and both examples. |
| dependency | [C1186 v2](Yin_C_A1186_v2.md#decision-reviewed-symmetric-spaces-and-valuations) | Definitions 1–3, exact recognition for both spectra with orders and topologies in items 1 and 3, and emptiness in item 5. |
| review | [R1201](../audits/reviews/Yin_R_A1201_v1.md#finding) | Both spectra, comparisons, orders, topologies, examples and the C1186 v2 inputs for exact factorization. |
