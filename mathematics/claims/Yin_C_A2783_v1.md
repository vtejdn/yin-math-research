---
author: Yin
---

# Testing binary address instructions on a subspace by short products of commutators

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md), the [binary instructions of C491](Yin_C_A0491_v1.md#a-sequence-of-instructions) use a different word on each address.
The [measured implementation](Yin_C_A2619_v1.md#the-ordered-product-and-its-actual-positive-trace) still needs projections outside the group ring.
A delegated strategy researcher for Yin found the row partition test below allowing phases that vary with the address.
I added a test using only products of two powered commutators or their adjoints by comparing the linear relations across all remaining rows.
The group and the period may vary freely with the number of addresses.

## Statement

### Moves and tests

Use a finite von Neumann algebra with a faithful normal tracial state \(\varphi\), containing \(M_k(\mathcal N(\Gamma))\) unitally with the regular group trace and matrix trace divided by \(k\), for a torsion-free discrete group \(\Gamma\), \(k\ge1\).
Write \(\|X\|_2^2=\varphi(X^*X)\).
The summed trace on the indicated matrix algebra is \(k\varphi\).

Take \(d\ge1,\ D=2^d\), and \(d\) unitary monomial \(k\)-square matrices \(S_i\), with entries of modulus one times group elements at the permutation positions.
This includes all unitaries over \(\mathbb Z\Gamma\), since the squares of the integer coefficients in each column sum to one by the identity coefficient of \(S_i^* S_i\), and likewise in each row.

Take orthogonal projections \(p_a\) indexed by \(a\in\{0,1\}^d\), of trace at most \(1/D\), and put \(q=\sum_a p_a\).
Let \(V_i\) be unitaries of the \(q\)-corner commuting with the address projections and satisfying
\[
                  V_i p_a=\omega_{i,a} u_{a_i,a}.
\]
In each nonzero corner \(p_a\) the two unitaries \(u_{0,a},u_{1,a}\) have commutator of Haar law in its normalized trace.
The \(\omega_{i,a}\) are commuting unitaries there commuting with this pair.
In particular arbitrary measurable phases of this kind are allowed.
Write \([x,y]=xyx^*y^*\) and
\[
                 A_i=[S_1,S_i]^{k!},\qquad B_i=[V_1,V_i]^{k!}.
\]

For \(t\ge0\), test a projection \(Q\le q\) by requiring
\[
                     \|(w(A)-w(B))Q\|_2\le e^{-t}                      \tag{1}
\]
for each word on one of the following two lists, considered separately.

* List I consists of all products of one or two of the letters or their adjoints.
* List II consists of all positive products of lengths one through \(\max(3,k)\).

The selected \(Q\) need not commute with the addresses or reduce the moves.
If it reduces all \(V_i\), then \(\|(S_i-V_i)Q\|_2\le e^{-t}/(4k!m)\) for every \(i\) suffices for the list of maximum length \(m\).

### Bounds

Write \(b_i(t)\) for the supremum of \(\varphi(Q)\) over the data with \(k,d\) fixed for list \(i=\mathrm{I},\mathrm{II}\).
With an absolute constant \(C\) and constants depending only on \(k\) denoted by \(C_k\),
\[
 \begin{split}
       b_{\mathrm I}(t)&\le 2^{2k+1}/D+C k^3(k+t)e^{-2t/21},\\
       b_{\mathrm {II}}(t)&\le 2(k+1)/D+
                          C_k(1+t)^{2k}e^{-2t/(7(2k+1))},\\
       \int_0^T b_i(t)\,dt&\le C_k(1+T/D)\qquad(T\ge0).               \tag{2}
 \end{split}
\]
Thus at fixed \(k\), either list precludes retaining enough trace at exponential precision in the finite address construction specified below.
The second list gives a linear dependence on \(k\) in the term independent of \(t\).
The first list uses at most \(8k!\) of the original moves and inverse moves, and has an exponential rate independent of the matrix size.

## Argument

### Comparing the rows with the addresses

The sufficient condition for (1) follows by telescoping the products from the right.
On \(Q\), if it reduces \(V_i\), the inverse error equals \(-S_i^*(S_i-V_i)V_i^*Q\) and has the same norm in trace square as the forward error.
Each ideal suffix acts unitarily on \(Q\).

Use the first \(r\) bit positions for an integer \(1\le r\le d\).
Each \(A_i\) is diagonal since the permutation of the commutator has order dividing \(k!\).
At row \(h\) write its entry as \(\gamma_{i,h}g_{i,h}\), with \(\gamma_{i,h}\) a unit scalar and \(g_{i,h}\in\Gamma\).
In particular \(A_1=I\).
On \(p_a\) the phases cancel from every \(B_i\).
Writing \(b_{i,a}=\mathbf1_{a_i\ne a_1}\), we have
\[
            (B_i-q)p_a=b_{i,a}(U_a-p_a),\qquad
            U_a=[u_{a_1,a},u_{1-a_1,a}]^{k!}.
\]
Here \(U_a\) is Haar in the corner, by the Haar hypothesis since inversion and a nonzero power preserve the circle law.

We use two elementary trace estimates.
The singular mass through \(s\in(0,1]\) of a difference of two phased group elements with distinct labels is at most \(s\) in group trace.
Indeed the quotient has Haar law by torsion-freeness, and the bound follows from the length of the circle arc within distance \(s\) of one.
For a product of \(l\) such differences, the mass through \(s^l\) is at most \(ls\).
At each factor require that the preceding output be orthogonal to its singular space through \(s\), applying the factors from right to left.
Each condition costs dimension at most \(s\) by polar decomposition of the preceding product followed by that spectral projection.
On the intersection each nonzero input to a factor has output norm strictly greater than \(s\) times its norm.
The intersection therefore misses the singular space through \(s^l\) except at zero.

Also, if \(E\) reduces \(X\) and the trace of the singular space through \(v>0\) within \(E\) is at most \(a_0\), then
\[
                  \|EQ\|_2^2\le a_0+v^{-2}\|XQ\|_2^2.                 \tag{3}
\]
Split \(E\) at \(v\) and use \(|X|^2\ge v^2\) on the upper part.

Consider rows with at least three distinct group labels among \(g_{i,h}\) for \(i\le r\).
Let \(E_*\) be the sum of their diagonal projections.
For each such row we give a diagonal test \(X\) with \(\|XQ\|_2\le8e^{-t}\) and row singular mass at most \(3s\) through \(s^3\) in group trace.

* For list II choose three indices with distinct labels there and use
  \[
               X=(A_i-A_j)(A_j-A_l)(A_l-A_i).
  \]
  The ideal product vanishes since at each address two of the three values agree, and all commute on that address.
  Use (1) on its eight terms and the product estimate.
* For list I, if the row has two noncommuting labels, use \(X=A_i A_j-A_j A_i\) at those indices.
  The corresponding ideal product difference vanishes and the two group products have distinct labels there.
  Otherwise choose two distinct nonidentity labels, possible since the first is the identity.
  Take
  \[
               X=(A_i-I)(A_j^*-I)-(A_j-I)(A_i^*-I).
  \]
  Again the ideal expression with \(q\) as unit vanishes.
  On this row with commuting entries \(u,v\) the expression is \((u-I)(v-I)(v-u)/(uv)\) by scalar algebra in the commuting unitaries.
  All three differences have distinct labels within each difference, so the same bound applies.
  In both cases the nonconstant terms in the expansion are covered by (1).

For the projection \(E_h\) of a tested row, (3) gives
\(\|E_h Q\|_2^2\le3s/k+64s^{-6}e^{-2t}\).
Sum over the tested rows and take \(s=e^{-2t/7}\).
For either list,
\[
                     \|E_* Q\|_2\le C\sqrt k\, e^{-t/7}.               \tag{4}
\]

### Linear relations for list I

Each remaining row has at most two labels, one of which is the identity.
On those rows the diagonal entries of \(A_i-I\) are linear combinations of the identity and at most one fixed further label per row.
Record the scalar coefficients of each such matrix as a column, of length at most \(2k\).
Let \(p\le2k\) be the rank of the resulting array and choose a \(p\) by \(p\) minor of maximum absolute determinant.
Use its columns, with index set \(J\), as a basis.
Each column \(i\) is a combination with coefficients \(c_{ij}\), \(j\in J\), of modulus at most one by Cramer's rule on that minor.
For rank zero use empty sums.

Consequently
\[
           X_i=A_i-I-\sum_{j\in J}c_{ij}(A_j-I)
\]
vanishes on the remaining rows.
Let \(Y_i\) be the expression with \(B\) and \(q\) in place of \(A\) and \(I\).
By (4), \(X_i=X_i E_*\), \(\|X_i\|\le 2(1+p)\), and (1) on letters,
\[
                     \|Y_i Q\|_2\le C k^{3/2} e^{-t/7}.
\]
On address \(a\), \(Y_i\) equals \((b_{i,a}-\sum_{j\in J}c_{ij}b_{j,a})(U_a-p_a)\).
There are at most \(2^{2k+1}\) prefixes for which all these scalar coefficients have modulus strictly less than \(1/2\).
Indeed the basis bits \(b_{j,a}\) determine the sums, and at most one of zero and one can be at distance strictly below \(1/2\) from a given sum.
Also choose \(a_1\) to recover the actual prefix.
Each length \(r\) prefix carries trace at most \(2^{-r}\).

On the other addresses some coefficient has modulus at least \(1/2\).
Outside the arc \(|U_a-p_a|\le s\) in each of these corners, \(\sum_{i\le r}Y_i^*Y_i\) is at least \(s^2/4\).
The arcs together have trace at most \(s\) by the Haar law.
Compress this inequality by \(Q\) and take traces to obtain
\[
               \varphi(Q)\le2^{2k+1-r}+s+C s^{-2} r k^3 e^{-2t/7}.
\]
Take \(r=\min(d,2k+1+\lfloor t\rfloor)\) and \(s=e^{-2t/21}\).
Then \(2^{2k+1-r}\le 2^{2k+1}/D+2^{1-t}\), proving the first bound of (2).

### Row partitions for list II

Each remaining row gives a partition of \(\{1,\ldots,r\}\) into at most two classes by equality of the group labels.
Set aside addresses whose first \(r\) bits are constant or whose partition by equal bits coincides with any one of these partitions.
Each partition determines at most two prefixes, so the trace set aside is at most \(2(k+1)2^{-r}\).
If there are no remaining rows, (4) alone bounds the whole trace and proves the required estimate.

For any other address choose for each remaining row \(h\) a pair \(i_h,j_h\le r\) whose group labels there coincide and whose bits differ at the address.
Otherwise the row partition would refine the two nonempty bit classes and hence equal that partition.
Use \(\lambda_h=\gamma_{i_h,h}/\gamma_{j_h,h}\) in the ordered products
\[
      X=\prod_h(A_{i_h}-\lambda_h A_{j_h}),\qquad
      Y=\prod_h(B_{i_h}-\lambda_h B_{j_h}).
\]
Each remaining row has its own vanishing factor in \(X\), so diagonality gives \(X=XE_*\).
Consequently \(\|XQ\|_2\le 2^k\|E_*Q\|_2\).
Expanding the products gives \(\|(X-Y)Q\|_2\le 2^k e^{-t}\) by (1), hence \(\|YQ\|_2\le C_k e^{-t/7}\) by (4).

Let \(E\) be the sum of all addresses where the bits differ for every chosen pair.
On each such address all factors of \(Y\) are functions of \(U_a\), with moduli of the form \(|U_a-\lambda|\) for unit scalars \(\lambda\).
Outside a union of arcs of normalized length at most \(ks\), the product has modulus greater than \(s^k\).
By (3),
\[
      \|EQ\|_2^2\le ks+C_k s^{-2k}e^{-2t/7}
              \le C'_k e^{-2t/(7(2k+1))}
\]
on taking \(s=e^{-2t/(7(2k+1))}\).
At most \(r^{2k}\) choices of pairs suffice, since each phase ratio is fixed by the row and its pair.
The corresponding projections cover all addresses outside the set put aside.
Sum \(\varphi(EQ)=\|EQ\|_2^2\) and take \(r=\min(d,1+\lfloor t\rfloor)\).
Now \(2^{-r}\le 1/D+2^{-t}\), which gives the second bound of (2).
Both suprema are nonincreasing in \(t\), and the decaying terms are integrable, proving the last bound.

### Application to the proposed encoding

In [C2619](Yin_C_A2619_v1.md#the-ordered-product-and-its-actual-positive-trace) the first two free letters commute with the original address lamps.
Every nonzero power of the commutator of these two letters is a nonidentity free word, so the trace of that power times each address projection is zero by the subgroup and lamp decomposition.
Thus the binary letter readings fit the ideal model, before the other instructions, with equal address weights.
For the [finite systems](Yin_C_A1114_v1.md#effective-small-spaces) with parameter \(P\), the padded address count satisfies \(D\ge n\ge n_0\) in the notation of [C1108](Yin_C_A1108_v1.md#parameters-and-the-split-weights).
Indeed the input of width at least \(n\) is retained in the padded circuit of C491.
There \(n_0=R S s^{21}\), \(S=32PR+1\), \(R=\lfloor P^{10^{-6}}\rfloor\) and \(s=\lfloor P^{1-10^{-9}}\rfloor\), so \(P/D\to0\).
Here \(d=\log_2 D\) in our test is independent of the dimension parameter named \(d\) in C1108.

Even restoring the summed trace, \(kP b_i(cP)\to0\) for each fixed \(c>0,k\), and \(k\int_0^{C'P} b_i(t)\,dt\) stays bounded at fixed \(C',k\).
Thus the tested portion cannot supply a divergent product of trace and depth at this precision.
These conclusions require the short comparisons (1).
They do not follow from a small final residual alone and do not rule out indirect implementations by nonunitary integral equations.

## Current assessment

[Selected decision](#decision-reviewed-short-products)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T17:46 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Tests on products of at most two powered commutators with adjoints, and on positive words of length through the larger of three and the matrix size, with (2) and the finite-scale consequence. |
| argument | [Argument](#argument) | Row exclusion, linear relations using a full-rank minor, the row partition calculation and the normalization of the address count. |
| dependency | [C2619](Yin_C_A2619_v1.md#decision-reviewed-geometric-clock) | The measured binary letter readings and the trace on the original address bits. |
| dependency | [C491](Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Circuit padding retaining at least the original input size and the use of the two free letters. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Size and summed trace parameters in (2) for the application only. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | The parameters and multiplicities of the finite systems in the application. |

### Decision reviewed-short-products

| Field | Value |
| --- | --- |
| date | 2026-12-31T17:51 |
| status | proved |
| reason | Both short lists give the stated bounds for a selected input without commutation assumptions on that input. R2769 checks the parameter comparison for the concrete repeated input of C1108. It does not extend the ratio of address count to depth to other choices based just on the search constraints in C1114. I retain the requirement of the indicated word errors. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Tests on products of at most two powered commutators with adjoints, and on positive words of length through the larger of three and the matrix size, with (2) and the finite-scale consequence. |
| argument | [Argument](#argument) | Row exclusion, linear relations using a full-rank minor, the row partition calculation and the normalization of the address count. |
| dependency | [C2619](Yin_C_A2619_v1.md#decision-reviewed-geometric-clock) | The measured binary letter readings and the trace on the original address bits. |
| dependency | [C491](Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Circuit padding retaining at least the original input size and the use of the two free letters. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Size and summed trace parameters in (2) for the application only. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | The parameters and multiplicities of the finite systems in the application. |
| review | [R2769](../audits/reviews/Yin_R_A2769_v1.md#finding) | Independent full review, including the two cutoffs, the row selection and the trace loss in the specified construction. |
