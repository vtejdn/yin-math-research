---
author: Yin
---

# Sharp exponential order for tensor intersection lists with two common coordinates

For [A0003](../tasks/Yin_T_A0003_v3.md#contract) along [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions), I investigated the [ordinary tensor comparison of C541](Yin_C_A0541_v1.md#scope-of-the-comparison) on 26 December 2026 UTC for Yin.
With two common coordinates one can bound the number of indices without any matrix approximation hypothesis on either side.
The key is the exact two-arrow calculation of [C1000](Yin_C_A1000_v1.md#the-calculation-on-blocks), including the contributions of singular chains and the residual part.
It separates the loss of dimension at an unmatched regular label from two ordered sequences of singular multiplicities.
Even diagonal coefficient matrices show that the exponential dependence on the reciprocal gap cannot be improved in order.

## Statement

As in [C1918](Yin_C_A1918_v1.md#statement), use an arbitrary von Neumann algebra \(M_i\) for each row and \(N_j\) for each column, with faithful normal tracial states.
Let \(P_i\in M_2(M_i),Q_j\in M_2(N_j)\) be projections, \(1\le i,j\le n\).
Use the spatial tensor product with product state and **sum** the trace on the two common coordinates.
With superscripts giving the two active positions in the order of common, row and column coordinates, put
\[
           b_{ij}=\mathrm t(P_i^{12}\wedge Q_j^{13}).
\]
Fix \(0<\eta\le2\).
Suppose for every \(i\ne j\) at least one of
\[
                 b_{ij}-b_{ii}\ge\eta,\qquad
                 b_{ji}-b_{jj}\ge\eta                               \tag{1}
\]
holds.
Then
\[
                         n\le \exp(120/\eta).                         \tag{2}
\]
This includes a gap in both orientations, a gap only above the diagonal, and after exchanging sides the corresponding column versions.
There is no bound required on the diagonal other than what follows from (1).
The same bound holds for one common coordinate by adding a zero coordinate on both sides.

For all sufficiently small \(\eta>0\) there are examples with \(n\ge\exp(c/\eta)\) for an absolute \(c>0\), even with zero diagonal and both inequalities for every pair.
They use finite commutative algebras with uniform states.

## Argument

### A nullity of a sum of two simple tensors

Write \(A_i,-B_i\) for the two rows of \(P_i\), and \(E_j,F_j\) for the two columns of \(I-Q_j\).
In the product algebra one has
\[
       (I-Q_j^{13})P_i^{12}=A_i\otimes E_j-B_i\otimes F_j .
\]
Indeed each entry sums the two products over the common coordinate and the two tensor factors commute.
The right matrix has input and output sizes two.
For \(X_i=(A_i,B_i)\) and \(Y_j=(E_j,F_j)\) its nullity in [C1000](Yin_C_A1000_v1.md#all-independent-pairs) is
\[
                   \beta(X_i,Y_j)=2-\mathrm t(P_i)+b_{ij}.           \tag{3}
\]
The kernel is the orthogonal sum of the kernel of \(P_i^{12}\) and the original intersection.
Hence a difference in (1) is unchanged by replacing \(b\) by \(\beta\).

### The dependence on a column

For a fixed pair \(X,Y\) of the indicated shapes use the nonnegative multiplicities of [C1000 (4)–(6)](Yin_C_A1000_v1.md#the-calculation-on-blocks) at unit weights.
Write \(r_j,s_j\), \(j\ge0\), and \(t_{\lambda,l}\), \(l\ge1,\ \lambda\in\mathbb C\cup\{\infty\}\), for the \(R_j,L_j,C_{\lambda,l}\) multiplicities of \(X\).
Use primes for \(Y\), using the swapped convention \(C_{\lambda,l}^{\rm sw}\) for its regular labels.
Put
\[
 \begin{split}
      r&=\sum_{j\ge0} r_j,\qquad s=\sum_{j\ge0}s_j,\qquad
      R(h)=\sum_{j\ge h}r_j,\qquad S(h)=\sum_{j\ge h}s_j,\\
      T(\lambda,h)&=\sum_{l\ge h}t_{\lambda,l}\qquad(h\ge1)
 \end{split}
\]
and similarly with primes.
The total-size bound of [C1000 (6)](Yin_C_A1000_v1.md#the-finite-labels-and-multiplicities) gives
\[
           \sum_j(2j+1)(r_j+s_j)+2\sum_{\lambda,l}l t_{\lambda,l}
                                  \le3
\]
on either side, since each pair has total size three.
In particular \(r,s\le3\), and the combined \(\ell^1\) mass of \(R,S,T\) is at most \(3/2\), with the same bound on the primed side.
Every family is countably supported.
Put \(v'=\sum_i i r'_i\).

For the first pair the output size is one and the input size two.
The three evaluations on a finite label of the second pair in C1000 (4) are
\[
 \begin{aligned}
    f(L_i)&=ir-\sum_{h=1}^i R(h),\\
    f(R_i)&=(i+1)r+(2-r)+i(1+s-r)-\sum_{h=1}^i S(h),\\
    f(C_{\lambda,i}^{\rm sw})&=ir+\sum_{h=1}^i T(\lambda,h).
 \end{aligned}
\]
For example, the expression for \(R_i\) is \(2(i+1)-i+\sum_{j<i}(i-j)s_j\).
To sum these formulas the widths of the three types are \(i,i+1,i\), respectively.
The parts proportional to width together with the residual contribution in [C1000 (5)](Yin_C_A1000_v1.md#the-calculation-on-blocks) give exactly \(r\), since the width of \(Y\) is one.
Thus
\[
       \beta(X,Y)=r+(2-r)r'+(1+s-r)v'
               -\langle R,S'\rangle-\langle S,R'\rangle
               +\langle T,T'\rangle .                                \tag{4}
\]
The brackets are sums of products of the nonnegative entries.
All sums converge absolutely by the stated mass bounds.
In particular all the regular labels contribute with the **positive** sign.
The two negative terms use decreasing sequences on the positive integers.

### Counting the possible indices

Set \(\delta=\eta/12\).
Classify the columns by the integer parts after division by \(\delta\) of \(r',v'\) and of every entry of \(R',S'\).
The two numbers give at most \((1+3/\delta)(1+3/(2\delta))\) possibilities.
Each rounded sequence is decreasing in the weak sense and its sum is at most \(\lfloor3/(2\delta)\rfloor\).
Such sequences are finite after removing the final zeros and are counted from above by the ordered lists of positive integers with that sum or less.
There are \(2^m\) such lists of sum at most \(m\), including the empty list, by choosing breaks in each possible positive sum.
Thus the number of classes is at most
\[
             \exp\big((9/2+3\log 2)/\delta\big).
\]
For columns in the same class and any fixed row, the part of (4) preceding the last term changes by at most
\[
             \big(2+4+3/2\big)\delta ,
\]
using \(|2-r|\le2,\ |1+s-r|\le4\) and the mass bound on \(R,S\).

Fix one class of indices, using the class of each index's column.
Write \(x_i=T_i,\ y_i=T'_i\) for the corresponding regular-label arrays from its row and column.
For each index take the finite set of coordinates
\[
                       A_i=\{\xi:x_i(\xi)>\delta\}.
\]
It has size at most \(3/(2\delta)\).
If \(b_{ij}-b_{ii}\ge\eta\) for two indices of the class, there is some \(\xi\in A_i\) with
\[
                         y_j(\xi)>y_i(\xi)+\delta .                  \tag{5}
\]
Indeed without such a coordinate the increase of the last term in (4) would be at most
\(\delta\|x_i\|_1+\delta\|y_j\|_1\le3\delta\), bounding the increase off \(A_i\) by nonnegativity and the threshold on \(x_i\).
The resulting total increase would be at most \(10.5\delta<\eta\), contrary to (3).

On the finite union of these sets choose independent exponential random variables \(Z_\xi\) of mean \(\delta\).
For index \(i\) require all \(Z_\xi\ge y_i(\xi)\), and also \(Z_\xi\le y_i(\xi)+\delta\) on \(A_i\).
By (5) and (1) these events are pairwise disjoint.
The probability at index \(i\) is at least
\[
           \exp(-\|y_i\|_1/\delta)(1-e^{-1})^{|A_i|}
                                 \ge \exp(-3/\delta).
\]
Hence a class has at most \(\exp(3/\delta)\) indices.
Combining the two counts and using \(9/2+3\log2+3<10\) proves (2).

### Diagonal examples

For a large integer \(m\), take \(n=\lfloor\exp(m/25)\rfloor\) independent uniform binary words of length \(m\).
For two distinct indices their Hamming distance \(d\) satisfies \(\mathbb E 2^{-d}=(3/4)^m\).
Therefore the probability of distance less than \(m/4\) is at most \((2^{1/4}3/4)^m\).
The union bound over all pairs tends to zero since \(2/25+(\log 2)/4+\log(3/4)<0\).
Fix a choice with every pair of words at distance at least \(m/4\).

Choose \(2m\) distinct complex lines \(\ell_{s,a}\subseteq\mathbb C^2\), \(1\le s\le m,\ a=0,1\).
On \(m\) equally weighted points let \(P_i\) project at \(s\) onto \(\ell_{s,w_i(s)}\) for the word \(w_i\).
Let \(Q_i\) project at \(s\) onto \(\ell_{s,1-w_i(s)}\).
In the product of the row and column probability spaces a nonzero meet requires the points to be equal and the two bits to differ.
Each such pair of points contributes \(1/m^2\) by the summed matrix trace.
Thus \(b_{ii}=0\) and \(b_{ij}\ge1/(4m)\) off the diagonal.
Taking \(m=\lfloor1/(4\eta)\rfloor\) gives the claimed lower bound, for example with \(c=1/200\) for sufficiently small \(\eta\).

This argument uses two common coordinates to express the relevant product as a difference of two simple tensors.
With three common coordinates the corresponding expression has three terms, and (4) is no longer supplied by the two-arrow calculation.

## Current assessment

[Selected decision](#decision-reviewed-two-coordinates)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T10:39 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two-coordinate length bound with arbitrary finite tracial coefficients and a gap in at least one orientation, plus exponential lower bound with uniform finite commutative coefficients. |
| argument | [Argument](#argument) | The exact nullity formula, bounds on rounded singular profiles, disjoint events from regular labels and the finite construction. |
| dependency | [C1000](Yin_C_A1000_v1.md#decision-reviewed-independent-tests) | Unit-weight formulas (4)–(6) for independent pairs, including normalization and the residual term. |
| support | [C541](Yin_C_A0541_v1.md#scope-of-the-comparison) | Origin of the ordinary tensor comparison. |
| support | [C1918](Yin_C_A1918_v1.md#statement) | Trace convention and comparison with the bounded size hypothesis. |

### Decision reviewed-two-coordinates

| Field | Value |
| --- | --- |
| date | 2026-12-26T10:42 |
| status | proved |
| reason | I accept the exponential upper bound with either orientation at each pair for arbitrary finite tracial coefficients, and the matching exponential order from commutative examples. The constants in the two exponents need not agree. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two-coordinate length bound with arbitrary finite tracial coefficients and a gap in at least one orientation, plus exponential lower bound with uniform finite commutative coefficients. |
| argument | [Argument](#argument) | The exact nullity formula, bounds on rounded singular profiles, disjoint events from regular labels and the finite construction. |
| dependency | [C1000](Yin_C_A1000_v1.md#decision-reviewed-independent-tests) | Unit-weight formulas (4)–(6) for independent pairs, including normalization and the residual term. |
| support | [C541](Yin_C_A0541_v1.md#scope-of-the-comparison) | Origin of the ordinary tensor comparison. |
| support | [C1918](Yin_C_A1918_v1.md#statement) | Trace convention and comparison with the bounded size hypothesis. |
| review | [R1908](../audits/reviews/Yin_R_A1908_v1.md#finding) | Independent review of the normalizations, all multiplicity and counting formulas, the separation argument and the examples. |
