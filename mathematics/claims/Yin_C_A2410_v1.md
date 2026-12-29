---
author: Yin
---

# Testing a generalized inverse with arbitrary subgroup coefficients

On 29 December 2026 UTC I continued [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The row equation below can be tested using a different subgroup in each row.
Neither the subgroup operators in a trial solution nor their approximants need any bound or rational representation.
The integral tests on the subgroups will have coefficient sum at most a constant times the height of the original matrix.

## Statement

Let \(G\) be a discrete group, \(A\in M_{m,k}(\mathbb ZG)\) and \(H_1,\ldots,H_k\le G\).
Use the notation of [C2407](Yin_C_A2407_v1.md#statement), including affiliated algebras \(U\), rational regular closures \(R\), strict upper counts \(d\) and omitted-zero logarithmic determinants \(\mathcal P\).
Write
\[
           b_X(t)=\mathrm t\mathbf1_{(0,t]}(|X|),\qquad
           L_-(X)=\int_0^1 b_X(t)\,\frac{dt}{t} .
\]
Consider
\[
                 E=C A A^*-A^*,\qquad
       C_{ij}=\sum_\alpha z_{i\alpha}\, x_{ij\alpha}
                           \prod_{\ell}(1-u_{ij\alpha\ell})^{-1},
                          \qquad z_{i\alpha}\in U_{H_i}.              \tag{1}
\]
Use any finite lists of terms.
Permit repeated uses of a variable within one row, also within an entry, and fixed rational multipliers on the terms.
The labels \(x,u\) are in \(G\), and within each product the directions \(u\) commute and have infinite order.
Allow repetitions and empty products.
Let \(d\ge0\) bound the product lengths.

### Individual conclusion

If zero lies in the measure closure of the errors \(E\) with these fixed data, then there is an exact solution \(E=0\) in the same format with \(z_{i\alpha}\in R_{H_i}\).
For this solution \(CA=A^\dagger A\) is the initial support projection, with every entry in row \(i\) a finite sum
\[
                 \sum_g y_g g,\qquad
                    y_g\in R_{H_i}\cap M_{H_i},\quad g\in G.          \tag{2}
\]
If all integral matrices over each \(H_i\) have finite omitted-zero logarithm, then \(\mathcal P_G(A)>-\infty\).

### Uniform conclusion

Fix the sizes, term counts, positions and variable identifications in (1), the rational multipliers, the bound \(d\) and the number of group terms in \(A\).
All labels and all integral weights of \(A\) may vary, with weights bounded in absolute value by \(h\ge1\) integral.
Suppose the subgroups have the common bound [C2407 (4)](Yin_C_A2407_v1.md#uniform-assertions) with \(F\), and all rational group-ring matrices on each subgroup have ranks in \(b^{-1}\mathbb Z\) with a given positive integer \(b\).
There is an integer \(K\ge2\) depending only on the fixed data, \(F,b\), for which, writing
\[
               W=\log(2h)+F(K,Kh),
\]
the following single trial already suffices for the individual conclusions and the estimates below.
\[
                       d_E\big(\exp(-K W)\big)<1/K .                 \tag{3}
\]
In particular under the determinant sign on the subgroups the spectral tolerance is an inverse power of \(2h\).

There are square integral tests \(D_i\) over \(H_i\) of sizes at most \(K\) and absolute coefficient sums at most \(Kh\) such that, for every \(0<v<1\),
\[
 \begin{split}
             b_A(v^{d+1}/K)&\le K v+\sum_{i=1}^k b_{D_i}(v),\\
             L_-(A)&\le K+(d+1)\sum_{i=1}^k L_-(D_i),\\
             \boxed{\quad\mathcal P_G(A)&\ge-K W.\quad}
 \end{split}                                                         \tag{4}
\]
In particular the bound is logarithmic in \(h\) for subgroups satisfying the determinant sign.
This applies without any determinant or rank hypothesis on the ambient group.
At fixed \(h\) finite word and subgroup membership tests decide exact solvability and provide the solution, the matrices \(D_i\) and representations (2) by finite expressions.
The uniform bounds and tests are computable given a computable rational-valued \(F\).

The conclusions are conditional on the approximation or trial in this format.
An arbitrary matrix on a torsion-free group has no such representation established here.

## Argument

### Expanding the residual before inserting the weights

Fix a row \(i\) and take the adjoint of the row of \(E\).
Writing \(w\) for the column of the \(z_{i\alpha}^*\), the resulting column is
\[
                           B M\binom{w}{1}.                           \tag{5}
\]
To see this, expand \(AA^*C^*-A\) in that column without collecting.
For every term use one column of \(B\) supported in just the appropriate output coordinate, with rational weight from the format and one abelian fraction.
The two group elements coming from \(AA^*\) move past the commuting directions by conjugation.
Include also the terms of \(-A\) with empty product.
The corresponding row of \(M\) selects an unknown or the last coordinate and multiplies it by a product of at most two of the integral weights of \(A\).
We may append zero columns and rows as needed for empty lists.
Crucially \(B\) has fixed format independent of those integral weights.

First fix all data.
By [C2407](Yin_C_A2407_v1.md#exact-solutions-and-stability) on the first columns of \(BM\) the image on subgroup columns is closed in measure.
The final column with reversed sign is of the required form there.
Thus measure approximation to zero yields an exact solution over \(R_{H_i}\), and rows can be solved separately.
An exact solution gives, as in [C2350](Yin_C_A2350_v1.md#projections-and-a-tail-estimate),
\[
                CA=A^\dagger A,\qquad A^\dagger=C(AA^\dagger).        \tag{6}
\]
Indeed \(CA\) kills the kernel of \(A\) and is the identity on the image of \(A^*\), using the two support projections.
Each adjoint of an entry of \(CA\) is a bounded sum of abelian fractions with right coefficients in \(R_{H_i}\).
By [C2399 (3)](Yin_C_A2399_v1.md#relative-criterion) it is a sum on finitely many left cosets with coefficients obtained by subgroup abelian fractions acting on the right coefficients.
They belong to \(R_{H_i}\) and are bounded by C2399 (4), proving (2).
For the individual logarithmic conclusion, the [two graph tests of C516](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension) give finite positive logarithmic integrals for the solution entries under the hypothesis on the subgroups.
The inverse differences have this property by integration of the logarithm on the circle.
Use [C824 (2)](Yin_C_A0824_v1.md#products-sums-and-full-pivots) for the finite sums and products in (1) and (6).
The reciprocal singular law between the supports gives \(L_-(A)<\infty\).

### Subgroup calculations of bounded size

Now impose the two uniform hypotheses on the subgroups.
By [C2407 (5) with the rank lattice](Yin_C_A2407_v1.md#uniform-assertions) applied to \(B\) in (5), the subgroup kernel projection \(P\) is given by one of finitely many rational regular expressions, independently of \(h\).
Write
\[
       [N,y]=(I-P)M,\qquad
       T=(I-NN^\dagger)y,\qquad w_0=-N^\dagger y .                    \tag{7}
\]
All these are over \(R_{H_i}\).
By (2) of C2407 the equation is solvable precisely when \(T=0\), in which case \(w_0\) solves it.
Thus \(T\) and \(w_0\) have fixed finite formats where the only varying scalar operations needed are multiplications by the individual integral weights of \(A\).
In particular split every product of two such weights into successive multiplications.

We spell out the dependence on height for [C516 (1)](Yin_C_A0516_v1.md#a-single-graph-for-both-tails).
For any expression \(X\) just described, the graph tests \(D_x,D_y\) can be taken integral of sizes bounded by a fixed constant \(c\), with total absolute coefficient sums at most \(ch\) each.
Use a new variable for every wire in sums and compositions, also when constructing the adjoints.
A generalized inverse \(Y^\dagger\) on input \(v\) uses the conditions
\(u=Y^*w'\), \(Y^*(Yu-v)=0\) for the output \(u\) and an auxiliary \(w'\), using separate graph systems for each application.
Thus the entries of the defining matrix are sums of fixed rationals times group words or single integral weights times fixed rationals.
One clears only fixed denominators, and appending the input or output selector adds a bounded number of ones.
The comparison of C516 gives
\[
  \mathrm t\mathbf1_{[1/v,\infty)}(|X|)\le b_{D_x}(v)
         \quad(0<v<1),\qquad L_-(X)\le L_-(D_y).                      \tag{8}
\]
In particular for \(X=T\),
\[
              L_-(T)\le c_1\log(2h)+F(c_1,c_1h)                      \tag{9}
\]
with a fixed integer \(c_1\), by the norm bound \(ch\), square padding, the subgroup hypothesis and monotonicity.
All constants so far can be computed in the effective case.

### How small an error suffices

Suppose \(T\ne0\) in some row.
Its rank is at least \(1/b\), by the graph rank differences for rational regular expressions in [C2407](Yin_C_A2407_v1.md#two-continuous-tests).
Take \(K\ge c_1\) and \(t=\exp(-4bc_1 W)\).
By (9) the mass of its positive singular values up to \(t\) is at most \(1/(4b)\).
For every \(w\),
\[
                d_{Nw+y}(t)\ge d_T(t)\ge3/(4b),
\]
since projecting away from the image of \(N\) is contractive.
Use [C2407 (3)](Yin_C_A2407_v1.md#exact-solutions-and-stability) on \(B\) with subgroup column \(M(w,1)^{\mathsf T}\), \(\delta=1/(4b)\) and uniform \(\gamma\).
With \(s\) the number of columns of \(B\), this gives
\[
               d_E(a)\ \ge\ \gamma/(2b)-s(a/t)^2.
\]
Here (5) is a column of \(E^*\), so its upper count is at most that of \(E\).
Take the least \(\gamma\) and largest \(s\) needed for the finitely many rows.
With \(a=\exp(-KW)\) choose \(K>4bc_1\) so large that
\[
                 1/K+s\,2^{-2(K-4bc_1)}<\gamma/(2b).
\]
Since \(W\ge\log2\), this contradicts (3).
Thus the exact solution specified in (7) exists.
All these restrictions remain valid upon increasing \(K\).

### Spectral comparison and finite tests

In row \(i\) take the integral \(D_x\) from (8) for each occurrence of a solution coefficient, using the corresponding entry of \(w_0\) or its adjoint.
Take \(D_i\) to be their block sum, padded to a square with zeros, allowing a zero test for an empty row.
The sizes and absolute coefficient sums are at most \(c_2,c_2 h\) respectively for a fixed \(c_2\).
Cut each coefficient at \(1/v\) for \(0<v<1\).
By (8) the combined rank cost for the row is at most \(b_{D_i}(v)\).
Cut each inverse difference at \(1/v\) with rank loss at most \(v\) by the Haar law.
Since errors in sums and products add in rank, (6) writes \(A^\dagger\) as a matrix of norm at most \(c_3 v^{-d-1}\) plus one of rank at most
\[
                             c_3 v+\sum_i b_{D_i}(v).
\]
Indeed \(AA^\dagger\) is a contraction and the rational multipliers are fixed.
Use the reciprocal singular law and \(K>c_3\) to obtain the first bound of (4), with \(c_3\) still sufficient in front of \(v\).
This strict choice handles the included endpoint.

Integrating first with a fixed integer \(K_0>c_3\) in the spectral argument gives
\[
             L_-(A)\le k\log K_0+(d+1)c_3+(d+1)\sum_i L_-(D_i).
\]
Each summand is bounded by \(c_2\log(c_2h)+F(c_2,c_2 h)\), increasing \(c_2\) to at least two.
Choose \(K\) large enough for all assertions of (4) by monotonicity and \(\mathcal P_G(A)\ge-L_-(A)\).

At fixed \(h\) there are finitely many integral weight choices.
The rank test on (7) and the formulas above give the solution and integral matrices by finitely many word and membership tests.
For (2) one can apply C2407 once more without any assumption of a uniform bound on the number of cosets in advance.
Work in the group generated by the labels, intersecting each subgroup with it as in C2407.
On each solvable pattern, for each row, enumerate candidate lists of word representatives for (2) and append the equations \(CA=\sum_g y_g g\) in that row with new subgroup variables.
After taking adjoints the enlarged system is of the form in C2407, so exact solvability for each candidate is determined on finite patterns, with expressions for the new variables.
One may require the cosets \(H_i g\) to be distinct by the membership tests after enumeration of lists with no repeated representatives.
The new coefficients must then be bounded, since the prescribed projection is bounded and coefficient extraction after right translation uses conditional expectation, or by C2399 (4).
All solutions give the same projection by (6).
The earlier existence proof in the generated group supplies a successful list at every solvable pair.
For several subgroups use one bit space with the same normal subgroup and a separate membership sequence for each, as in [C2407](Yin_C_A2407_v1.md#two-continuous-tests).
Compactness gives a finite subcover by successful patterns together with the negative patterns for (1).
In the effective case dovetail the searches for all lists and include the forbidden patterns for inadmissible data as in [C2407](Yin_C_A2407_v1.md#compactness-and-the-gap-for-inhomogeneous-equations).
This gives the claimed finite tests.

## Current assessment

[Selected decision](#decision-reviewed-subgroup-inverse)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T18:36 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Recovery of the generalized inverse equation and spectral bounds under hypotheses on row subgroups. |
| argument | [Argument](#argument) | Unweighted expansion, linear control of coefficient sums, uniform separation and spectral cuts. |
| dependency | [C2407](Yin_C_A2407_v1.md#decision-reviewed-module-recovery) | Closed image, effective kernel expressions, the uniform recovery estimate and exact solvability tests. |
| dependency | [C2350](Yin_C_A2350_v1.md#decision-reviewed-inverse-tails) | The two support identities for an exact solution. |
| dependency | [C2399](Yin_C_A2399_v1.md#decision-reviewed-relative-tails) | Recovery on finitely many subgroup cosets with coefficient and tail bounds. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Integral graph tests for both logarithmic tails of subgroup expressions. |
| dependency | [C824](Yin_C_A0824_v1.md#decision-reviewed-graded-logarithm) | Positive logarithms of finite sums and products. |

### Decision reviewed-subgroup-inverse

| Field | Value |
| --- | --- |
| date | 2026-12-29T18:39 |
| status | proved |
| reason | Separating the integral weights from the group words keeps the subgroup expressions for the homogeneous kernel fixed as height grows. R2382 confirms the linear coefficient budget for the graph tests and both spectral bounds, including the tolerance for a single approximate solution. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Recovery of the generalized inverse equation and spectral bounds under hypotheses on row subgroups. |
| argument | [Argument](#argument) | Unweighted expansion, linear control of coefficient sums, uniform separation and spectral cuts. |
| dependency | [C2407](Yin_C_A2407_v1.md#decision-reviewed-module-recovery) | Closed image, effective kernel expressions, the uniform recovery estimate and exact solvability tests. |
| dependency | [C2350](Yin_C_A2350_v1.md#decision-reviewed-inverse-tails) | The two support identities for an exact solution. |
| dependency | [C2399](Yin_C_A2399_v1.md#decision-reviewed-relative-tails) | Recovery on finitely many subgroup cosets with coefficient and tail bounds. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Integral graph tests for both logarithmic tails of subgroup expressions. |
| dependency | [C824](Yin_C_A0824_v1.md#decision-reviewed-graded-logarithm) | Positive logarithms of finite sums and products. |
| review | [R2382](../audits/reviews/Yin_R_A2382_v1.md#finding) | Independent review of both conditional results and their proofs at all five interfaces. |
