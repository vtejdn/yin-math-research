---
author: Yin
---

# Constant terms of kernels with orthogonal rows and a commutator with one group element

I obtained this project deduction for Yin on 28 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route).
In [C1079](Yin_C_A1079_v1.md#statement) and [C2204](Yin_C_A2204_v1.md#statement) a logarithmic loss after taking a constant coefficient need not come from an integral matrix on the base.
Here a fixed row identity makes that coefficient integral up to a known factor.
The question is how much information can still be encoded with that identity, a constant diagonal and only two heights.
We also use the resulting pair of projections to study geometric sums as in [C2205](Yin_C_A2205_v1.md#statement).

## Statement

### Rows of equal length

Use left convolution, the group trace summed on matrix diagonals, regular rank \(r\) and the [omitted-zero logarithmic integral](../tasks/Yin_T_A0006_v2.md#upgraded-lower-bound-questions) \(\mathcal P\) for any bounded matrix.
Use \(E_G\) on \(G\times\langle z\rangle\) to retain height zero in the infinite central letter \(z\).
An integral lower bound here means either individual finiteness of \(\mathcal P\) on square integral group-ring matrices or a uniform finite lower bound at fixed size and bounded total absolute coefficient sum.
Use the same choice on both sides of each equivalence, including effective bounds if required.

Fix **any** power of two \(m\ge2\).
On any group \(G\), or uniformly on any class of groups, the integral lower bound is equivalent to the corresponding lower bound at fixed dimensions on
\[
                            E_G(\pi_{\ker L})                         \tag{1}
\]
for the following rectangular matrices over \(G\times\langle z\rangle\).

* Each nonzero entry is a single \(\pm g z^a\), with \(g\in G\) and \(0\le a<m\).
  The height depends only on the column.
* Each row has \(8m\) nonzero entries, each column has \(8(m-1)\) and
  \[
                          LL^*=8mI .
  \]

In particular every diagonal entry of \(\pi_{\ker L}\) is \(1/m\).
For \(m=2\) all positive singular values of \(L\) equal four.
The equivalence also holds with the same restriction on both sides to injective inputs, meaning that (1) is injective on the test side.
On all torsion-free groups, or on all finitely presented torsion-free groups, just the injective tests suffice for the unrestricted integral lower bound.

### Two more tests on torsion-free groups

Take either of those last two classes.
Use a selfadjoint involution \(R\) of size \(n\) over the rational group ring with zero diagonal, with \(8R\) integral and with absolute coefficient sum at most \(40\) in each row of \(8R\).
Put \(P=(I+R)/2\) and take a single group element \(t\), acting diagonally.
The integral lower bound is equivalent to each of the following lower bounds, with uniformity now at fixed \(n\).

1. A lower bound for \(\mathcal P(I-RtRt^{-1})\).
   One can equivalently test the additive commutator \(8(Rt-tR)\).
2. A lower bound for \(\mathcal P(S)\), where for any one fixed \(0<a<1\)
   \[
                    S=(1-a)\sum_{j\ge0}a^j t^j P t^{-j}.              \tag{2}
   \]
   For effective statements use a fixed rational \(a\), for instance \(1/2\).

In either test one may require injectivity.
For sufficiency one may also restrict to products with the same integral Heisenberg group, taking \(t\) to be one of its two standard generators.

### Exact changes of the integral

Suppose \(A\) is \(k\)-by-\(k\) over \(\mathbb ZG\) with at most three signed terms per row and per column, counting multiplicity.
Set
\[
                      B=A/4,\qquad r=r(A),\qquad N=8k.
\]
There are tests as above with \(mN\) columns in \(L\) and \(n=2N\) in the last two tests, satisfying
\[
\begin{aligned}
 \mathcal P(E_G(\pi_{\ker L}))
      &=m\big(2\mathcal P(B)+(k-r)\log 2-(N-k+r)\log m\big),\\
 \mathcal P(I-RtRt^{-1})
      &=4\mathcal P(B),\\
 \mathcal P(S)
      &=4\mathcal P(B)-(N-2k+2r)\log(4/a).                           \tag{3}
\end{aligned}
\]
Here \(\mathcal P(B)=\mathcal P(A)-r\log4\), and all three identities hold even at \(-\infty\).
The three nullities are respectively \(m(k-r),4(k-r),2(k-r)\).
No torsion hypothesis is needed for (3).

## Argument

### Two partitions of the same coordinates

Use \(N\) slots, each with a row label and a column label from \(1,\ldots,k\) and a signed group element.
Give every signed term of \(A\) two slots with its two indices and the indicated sign and group element.
The remaining deficits to eight occurrences of each row and each column are even, nonnegative and equal in total on the two sides.
Match the pairs of vacant positions on the two sides arbitrarily, putting \(1,-1\) on each resulting pair.
Thus the sum at each row-column pair is the corresponding entry of \(2A\).

Let \(W,V\) be \(N\)-by-\(k\) isometries.
In a given slot the only nonzero entry of \(W\) is \(1/\sqrt8\) in the row label, and that of \(V\) is the signed element divided by \(\sqrt8\) in the column label.
Put
\[
                  W^*V=B,\qquad p=VV^*,\qquad q=WW^* .
\]
Both projections have diagonal \(1/8\), each with eight entries per row of the form \(\pm g/8\).
Complete \(V,W\) separately to unitaries using the eight columns of the normalized Walsh matrix in each block of eight slots, with the original signed left multipliers.
Here the Walsh matrices are tensor powers of
\(\frac1{\sqrt2}\left(\begin{smallmatrix}1&1\\1&-1\end{smallmatrix}\right)\), with constant first column.

### The two-dimensional calculation

The row and column bounds give \(\|B\|\le3/4\) by Cauchy-Schwarz.
Use \(W\) and \(Y=(1-q)V(I-B^*B)^{-1/2}\) as orthogonal isometries.
In these coordinates \(V\) is the column with entries \(B,\sqrt{I-B^*B}\).
On the complementary space of trace \(N-2k\) both \(p,q\) vanish.

For \(0<c<1\) set
\[
                    T_c=c p+(1-c)(I-q).
\]
On the first two spaces, use the polar decomposition of \(B\) between its supports to identify the positive singular part with two copies of the same spectral space.
At a singular value \(s>0\), the two matrices \(p,q\) are
\[
         \begin{pmatrix}s^2&s\sqrt{1-s^2}\\s\sqrt{1-s^2}&1-s^2\end{pmatrix},
         \qquad
         \begin{pmatrix}1&0\\0&0\end{pmatrix}.
\]
Thus \(T_c\) has trace one and determinant \(c(1-c)s^2\) on this pair.
On the kernels of \(B^*\) in the first space and \(B\) in the second, each of trace \(k-r\), its values are respectively zero and one.
The complement contributes just \(1-c\).
Consequently
\[
 \begin{aligned}
  \mathcal P(T_c)
    &=2\mathcal P(B)+r\log(c(1-c))+(N-2k)\log(1-c),\\
  \mathcal P(p+q-I)&=2\mathcal P(B).                                  \tag{4}
 \end{aligned}
\]
Indeed \(p+q-I\) squares to \(s^2 I\) on the paired positive spectrum, is zero on both kernels and equals \(-I\) on the complement.
Both computations integrate nonpositive logarithms.

### Orthogonal integral rows

Take the direct sum of the completion of \(V\), the completion of \(W\) and \(m-2\) more copies of the latter.
Mix the \(m\) output blocks by the normalized Walsh matrix of order \(m\), obtaining a unitary \(U\).
Select the original \(V\) columns in the first block and all columns **except** the original \(W\) columns in the second block, selecting nothing elsewhere.
Let \(U_0,U_1\) consist of the selected and remaining columns respectively and put
\[
  D=\operatorname{diag}(1,z,\ldots,z^{m-1})\otimes I_N,
  \qquad L=\sqrt{8m}\,U_1^* D .
\]
Each column of \(U\) has \(8m\) entries of the indicated modulus \(1/\sqrt{8m}\) times signed group elements.
Each row has \(8m\) such entries, exactly eight of them in \(U_0\).
These counts follow from the eight positions in each original block and the nonzero Walsh coefficients.
This proves the integral entry, counting and row assertions.
The kernel projection is \(D^* U_0 U_0^* D\).
Taking the constant term keeps just its diagonal blocks, all equal to
\[
                        (p+I-q)/m=(2/m)T_{1/2}.
\]
Each has rank \(N-k+r\).
This gives the first identity and nullity in (3) by (4).
Conversely, for **every** \(L\) in the test the kernel projection is \(I-L^*L/(8m)\).
Its diagonal follows by counting, and multiplying (1) by \(8m\) gives an integral matrix on the original group with coefficient sum bounded in terms of the dimensions and \(m\).

### Turning one conjugation into a scalar phase

Adjoin by direct product the group of integral upper unitriangular matrices of order three with generators \(t=I+e_{12},h=I+e_{23}\) and central \(d=I+e_{13}\).
Thus \(tht^{-1}=dh\).
Moving \(t\) past \(h\) and collecting \(d\) gives unique normal forms by the three entries, so these relations with centrality present the group.
It is torsion-free by the first superdiagonal and the central coordinate.
The trace on \(d\) is Haar on the unit circle, independent of \(G\), by the traces of the powers.

Put \(X=p+q-I\) and take
\[
       R=\begin{pmatrix}p-q&X h^{-1}\\ h X&p-q\end{pmatrix}.
\]
Indeed \(P=(I+R)/2\) is obtained from \(\operatorname{diag}(p,I-q)\) by conjugation first by the Walsh matrix of order two and then by \(\operatorname{diag}(I,h)\).
Thus \(R\) is a selfadjoint involution with the required zero diagonal, denominator and row bound, since the row sums for \(p,q\) are one in absolute coefficients.
Multiplication on the left by \(R\) changes \(I-RtRt^{-1}\) into \(R-tRt^{-1}\).
This has just the off-diagonal blocks of \(R\) multiplied respectively by \(1-d^{-1},1-d\).
In each block the singular law therefore multiplies that of \(X\) by the independent scalar \(|1-d|\).
The Haar integral of \(\log |1-d|\) is zero.
For instance first integrate the convergent logarithmic series at radius \(b<1\) and pass to \(b\uparrow1\) using \(|1-bd|^2=(1-b)^2+b|1-d|^2\) and integrability of \(\log|\theta|\) at zero.
This also justifies integrating over the strictly positive spectrum of \(X\) even if its negative logarithm diverges.
By (4) the commutator has the second logarithm and nullity in (3).
For any selfadjoint involution the same unitary multiplications and right multiplication by \(t\) identify the singular laws before the factor eight in the additive version.

In (2) the lower off-diagonal block of \(P\) acquires the factor
\[
                         f(d)=\frac{1-a}{1-ad}
\]
and the upper block its conjugate, with both diagonal blocks unchanged.
Remove \(h\) and the phase of \(f\) by diagonal unitary conjugation.
The order-two Walsh matrix now gives \(T_c\oplus T_{1-c}\) with \(c=(1+|f|)/2\) in each central fiber.
Almost everywhere \(0<c<1\), and
\[
             c(1-c)=\frac{a |1-d|^2}{4|1-ad|^2},
             \qquad\int\log(c(1-c))=\log(a/4)
\]
by the same circle calculation with normalized measure.
Adding the two instances of (4) proves the last identity of (3) and counts both kernels.

### Reduction and the restriction to injective inputs

For an arbitrary integral matrix use the [occurrence and partial sum construction of C1603](Yin_C_A1603_v1.md#fixing-every-other-entry).
Split coefficients into signed copies.
Use distinct variables for occurrences of an input connected by equality chains, retaining one original variable, and use successive partial sums in each long row.
Every variable introduced has one defining row, triangular with unit coefficient, and occurs in at most three terms across the system.
Each final row has at most three terms as well.
The size is bounded computably by the original size and total absolute coefficient sum.
On eliminating the new variables we recover the original square matrix \(A_0\) with an identity summand up to invertible row and column operations.
All elementary operations and their inverses have computably bounded norms at these bounds, by formal triangular substitution using the coefficient sums.

For clarity, multiplying a matrix on either side by an invertible with both norms bounded by \(M\ge1\) preserves the rank and changes a finite logarithmic integral by at most rank times \(\log M\), preserving divergence as well.
Indeed contraction on the left cannot increase the dimension above any singular threshold by comparison of quadratic forms, and adjoints give the same conclusion on the right.
Apply this after scaling to the operation and its inverse, and integrate the resulting comparisons of positive singular values in decreasing order.
This proves preservation of both lower-bound questions and injectivity under the reduction.
Together with the first construction and its integral converse it proves the assertions on arbitrary groups for (1).

In either torsion-free class, the integral lower bound on injective matrices implies integer rank for every complex group-ring matrix by [C1396](Yin_C_A1396_v1.md#statement) with trivial finite subgroup.
Indeed a failure gives a single injective integral Gram matrix of divergent negative logarithm in that class.
When ranks are integral, any matrix of positive rank \(r\) has an injective \(r\)-by-\(r\) submatrix.
Scan columns, retaining those increasing rank, then do the same for rows of the retained matrix.
Each strict increase is one and a skipped column or row remains redundant by containment of the corresponding closed spans.
Taking this submatrix preserves rank and decreases positive singular values by the contraction comparison.
Its coefficient sum does not increase.
This proves the injective reduction for the original question.

The necessity of the commutator bound follows by the integral additive version.
For (2) assume the original integral bound and hence integer ranks in the class.
For \(j\ge0\) let \(Q_j\) be the join of the first \(j\) projections \(t^iPt^{-i}\) starting at \(i=0\).
Its trace is an integer since it is the rank of their sum, with denominators cleared.
At equality \(Q_j=Q_{j+1}\) one has \(tQ_j t^{-1}\le Q_j\) and the sequence stays constant.
Thus the support of \(S\) is \(Q_n\) in size \(n\), since either equality occurred or \(Q_n=I\).
Consequently
\[
           S\ \ge\ \frac{(1-a)a^{n-1}}{16}
                        \sum_{i=0}^{n-1} t^i(16P)t^{-i}
\]
with equal support on both sides.
The sum is integral with computably bounded coefficient sum at fixed \(n\).
The positive spectral comparison proves necessity including uniformity.
For sufficiency in the last two tests, apply (3) to the sparse injective inputs and use the injective reduction.
The direct product used there preserves both classes.
This completes the proof.

## Current assessment

[Selected decision](#decision-reviewed-orthogonal-rows)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-28T14:40 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Orthogonal rows at every dyadic number of heights, the two torsion-free scopes, both commutators and the geometric sum with exact integrals and nullities. |
| argument | [Argument](#argument) | Slot construction, two projections, central phase, both lower bounds and injective tests. |
| dependency | [C1603](Yin_C_A1603_v1.md#decision-reviewed-single-moving-power) | Occurrence variables and partial sums to keep three terms per row and per column. |
| dependency | [C1396](Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | Failure of complex rank integrality produces a divergent injective Gram matrix in the indicated torsion-free class. |
| support | [C1079](Yin_C_A1079_v1.md#decision-reviewed-logarithm-after-averaging) | Prior divergence after averaging a kernel on a group with torsion. |
| support | [C2204](Yin_C_A2204_v1.md#decision-reviewed-averaged-scalar) | Conditional example of the same obstruction for amenable torsion-free groups. |
| support | [C2205](Yin_C_A2205_v1.md#decision-reviewed-solvable-descent) | Geometric averages in a subgroup support obstruction. |

### Decision reviewed-orthogonal-rows

| Field | Value |
| --- | --- |
| date | 2026-12-28T14:43 |
| status | proved |
| reason | The two slot isometries encode every sparse matrix as their overlap. The orthogonal rows recover the logarithm on the original group and the central phase gives both commutator and geometric tests. R2171 verified the reductions and all zero-mass and scaling terms. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Orthogonal rows at every dyadic number of heights, the two torsion-free scopes, both commutators and the geometric sum with exact integrals and nullities. |
| argument | [Argument](#argument) | Slot construction, two projections, central phase, both lower bounds and injective tests. |
| dependency | [C1603](Yin_C_A1603_v1.md#decision-reviewed-single-moving-power) | Occurrence variables and partial sums to keep three terms per row and per column. |
| dependency | [C1396](Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | Failure of complex rank integrality produces a divergent injective Gram matrix in the indicated torsion-free class. |
| support | [C1079](Yin_C_A1079_v1.md#decision-reviewed-logarithm-after-averaging) | Prior divergence after averaging a kernel on a group with torsion. |
| support | [C2204](Yin_C_A2204_v1.md#decision-reviewed-averaged-scalar) | Conditional example of the same obstruction for amenable torsion-free groups. |
| support | [C2205](Yin_C_A2205_v1.md#decision-reviewed-solvable-descent) | Geometric averages in a subgroup support obstruction. |
| review | [R2171](../audits/reviews/Yin_R_A2171_v1.md#finding) | Independent inspection of both directions, the three identities, the injective reductions and the scope of uniformity. |
