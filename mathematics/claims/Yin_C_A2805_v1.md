---
author: Yin
---

# Bounding a finite inverse from the number of terms in its first difference

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md), an integral matrix \(V\) with finite rational inverse \(A\) may have long intervals of constant coefficients even if \((1-z)V\) has few terms.
We bound the interval lengths from the spread of the entries of \(A\) on certain cyclic cosets.
An arbitrary number of terms within each of a bounded number of intervals is allowed, and the intervals may be separated by arbitrarily large gaps.

## Statement

Let \(z\) have infinite order in a discrete group \(G\).
Let \(V\in M_k(\mathbb ZG)\) and \(A\in M_k(\mathbb QG)\) be inverse matrices.
Write \(Y=(1-z)V\) and \(Z=\langle z\rangle\).
Fix a row of \(Y\) and write its collected terms in groups indexed by \(i\) according to their column \(b_i\) and right coset \(Z y_i\).
Thus the group of terms in position \(i\) is
\[
             \sum_{j=1}^{n_i} p_{ij}z^{m_{ij}}y_i,\qquad
             \sum_j p_{ij}=0,\qquad m_{i1}=0,                         \tag{1}
\]
choosing the first occupied element as \(y_i\).
Each \(p_{ij}\) is a nonzero integer.
Put \(d=\sum_i(n_i-1)\) and assume \(\sum_i n_i\le K\).

Let \(T\ge1,\ L\ge0\) be integers.
For every \(i\), output column \(b\), and \(s\in G\), suppose the finite set
\[
        \{u\in\mathbb Z:
               (A_{b_i b})_{\,y_i^{-1} z^u s}\ne0\}                    \tag{2}
\]
is covered by at most \(T\) intervals of diameter at most \(L\).
The covers can vary, and (2) uses collected group coefficients.
Then the indices \(j\) in each group in (1) can be partitioned into classes with zero sum of coefficients in each class and
\[
                 |m_{ij}-m_{ij'}|\le C_K(1+L) T^d                     \tag{3}
\]
for any two indices in that class.
The constant is effective, independent even of the matrix size and the numbers and relative locations of the occupied cosets of the inverse.

Consequently, if the same \(K,T,L\) work for every row and \(d_*\) is the maximum of the row parameters \(d\), then with total absolute coefficient sum one has
\[
              \|V\|_{\ell^1}\le
                    C_K(1+L)T^{d_*}\|Y\|_{\ell^1}.                    \tag{4}
\]
Taking singleton intervals bounds the ratio by a fixed power of the maximum number of coefficients along the indicated cyclic cosets, regardless of the separations.
For one interval per set (2) the bound is linear in its diameter.
There is no normality or centrality hypothesis.

## Argument

### Exponent equalities in one output

Let the chosen row have index \(a\).
In \((YA)_{ab}\) work on a right coset \(Zs\), taking \(s=1\) for the identity coset.
For each \(i\), split the set (2) into disjoint pieces by assigning each exponent to one covering interval.
Write the exponents in piece \(l\) as \(\beta_{il}+v\) with \(0\le v\le L\).
Use the actual coefficients of \(A_{b_i b}\) there as coefficients of \(X^v\) in \(q_{il}(X)\).
Empty pieces can be omitted.
The Laurent identity on this coset is
\[
           \sum_{i,j,l}p_{ij} X^{m_{ij}+\beta_{il}} q_{il}(X)
                         =\delta(1-X),                               \tag{5}
\]
where \(\delta=1\) for \(a=b,\ s=1\) and zero otherwise.
Indeed left multiplication by \(z^{m_{ij}}y_i\) sends the label in (2) to \(z^{m_{ij}+u}s\).
All products contributing to the coset are obtained this way.
There are finitely many relevant instances \((b,Zs)\) by finite support.
The polynomials and the offsets \(\beta_{il}\) in (5) are local to the instance, while every \(m_{ij}\) is shared.

Keep **all equalities of exponents** among the terms in each expanded (5), including the two right terms whenever \(\delta=1\).
Let \(m'_{ij},\beta'_{il}\) be variable replacements, with \(m'_{i1}=0\).
For a left term, the exponent to be compared is \(m'_{ij}+\beta'_{il}+v\).
The right exponents remain fixed.
We need the same \(m'\) across all instances, allowing the \(\beta'\)'s to vary separately.
The original values solve the equations.

In one instance take a vertex for each nonempty piece and one vertex for a fixed offset zero.
The number of vertices is at most \(KT+1\).
The equations are differences of two offsets equal to differences of two \(m'\)'s plus a constant of absolute value at most \(L+1\), also allowing the value zero for a missing \(m'\).
Choose a spanning tree per component, fixing the zero vertex where present and otherwise giving a root offset zero.
Express all offsets by path sums.
The remaining equations, including loops, impose just linear equations on the \(d\) free variables \(m'\).
They have integer coefficients of absolute value at most \(2(KT+1)\) and right sides of absolute value at most \((KT+1)(L+1)\), by using the tree path between the two vertices and the one extra edge.
These conditions are necessary and sufficient for the local offsets to exist.

### Small replacements and all moments

Stack the equations on \(m'\) from all instances.
Select an independent set of rows of full rank \(r\le d\), then \(r\) independent columns there and set the unused variables to zero.
Consistency ensures that the solution of this square subsystem solves all the equations.
For \(r=0\) use the zero vector.
Otherwise the determinant in the denominator has absolute value at least one.
Expanding the numerator determinants gives
\[
             \max_{ij}|m'_{ij}|\le r!\,[2(KT+1)]^r(1+L)
                             \le C'_K T^d(1+L).
\]
Obtain all the local offsets by the chosen paths.
Rational replacements suffice.
They are only used to compare which exponent changes agree.

Write \(d_{ij}=m_{ij}-m'_{ij}\), \(h_{il}=\beta_{il}-\beta'_{il}\) in each instance.
Terms meeting at the same original exponent in (5) have the same total change \(d_{ij}+h_{il}\), with change zero if a right term occurs there.
The signed sum of the coefficients at each original exponent is zero.
Weight these sums by the exponential of the change times a real variable \(w\), and add them.
The two right terms cancel, so
\[
                 \sum_{i,j,l}p_{ij} e^{w(d_{ij}+h_{il})}q_{il}(1)=0 .    \tag{6}
\]
This does not require distinct exponents to stay distinct.

We claim that \(\mu_{i,r}=\sum_j p_{ij}d_{ij}^r\) vanishes for every \(i\) at all orders \(r\ge0\), starting with the sum in (1).
Assume vanishing at all smaller orders.
Differentiating (6) at zero to order \(r\) gives
\[
                          \sum_i \mu_{i,r}\sum_l q_{il}(1)=0,
\]
because the offsets \(h_{il}\) do not depend on \(j\) and every term with a positive power of an offset contains a lower moment.

Use the free vector space with basis the right cosets \(Z\backslash G\), with its right action by \(G\).
In a row of length \(k\) over that space put \(\mu_{i,r}\) at \(Z y_i\) in coordinate \(b_i\) and zero elsewhere.
Multiplying this row by \(A\) gives zero.
Indeed the coefficient in column \(b\) at \(Zs\) is the displayed sum, since \(Z y_i g=Zs\) holds exactly at the group labels of the form \(g=y_i^{-1}z^u s\).
Multiplication on the right by \(V\) now gives the zero row.
All the positions \((b_i,Z y_i)\) are distinct, so each \(\mu_{i,r}\) vanishes.
This proves the induction.

Group the \(j\)'s for fixed \(i\) by equality of the change \(d_{ij}\).
The vanishing moments force zero coefficient sum in each class by the invertible Vandermonde matrix on the distinct changes.
Within a class the original differences of exponents equal the replacement differences.
This proves (3) with \(C_K=2 K!\,[2(K+1)]^K\).

### Returning to the integral matrix

Within each class pair the positive and negative signed terms with multiplicities.
After division on the left by \(1-z\), each pair contributes a signed interval of length at most (3).
These intervals reconstruct \(V\) since left multiplication by \(1-z\) is injective on finite group sums, by the infinite order of \(z\).
The number of pairs is at most \(\|Y\|_{\ell^1}\).
This gives (4).

## Current assessment

[Selected decision](#decision-reviewed-interval-moments)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T20:05 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform interval and total coefficient bounds for an integral matrix with finite rational inverse from the grouped first difference and coverings of (2). |
| argument | [Argument](#argument) | Local exponent equalities, elimination of offsets, vanishing of every moment in the right coset space and the interval pairing. |

### Decision reviewed-interval-moments

| Field | Value |
| --- | --- |
| date | 2026-12-31T20:13 |
| status | proved |
| reason | I accept the proof. The spanning forests bound the number of shared integer variables. Right multiplication by the inverse separates the moments before the local changes of offsets can interfere. This controls gaps within each zero sum and therefore the actual integral coefficient sum. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform interval and total coefficient bounds for an integral matrix with finite rational inverse from the grouped first difference and coverings of (2). |
| argument | [Argument](#argument) | Local exponent equalities, elimination of offsets, vanishing of every moment in the right coset space and the interval pairing. |
| review | [R2793](../audits/reviews/Yin_R_A2793_v1.md#finding) | Independent review of the entire statement and argument, including all moment orders and the right coset space. |
