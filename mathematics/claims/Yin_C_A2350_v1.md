---
author: Yin
---

# Finite kernel projections and logarithmic bounds from a generalized inverse

On 29 December 2026 UTC for Yin I continued [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S99](../strategies/Yin_S_A0099.md#route) for [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [A0001](../tasks/Yin_T_A0001_v1.md#contract).
The generalized inverse may have poles and arbitrarily large complex coefficients.
We bound the word lengths in the kernel projection even with variable coefficients.
For integral inputs a small spectral error in the inverse equation suffices for an exact solution with controlled height.

## Statement

### A single matrix

Use regular convolution for a discrete group \(G\), affiliated algebra \(U_G\), trace \(\mathrm t\) summed over matrix diagonals, and
\[
        F_A(t)=\mathrm t\mathbf1_{(0,t]}(|A|),\qquad
        \mathcal P(A)=\int_{(0,\infty)}\log t\,dF_A(t).
\]
Take \(A\in M_{m,k}(\mathbb C G)\).
Suppose \(C\in M_{k,m}(U_G)\) satisfies
\[
                              C A A^*=A^*.                             \tag{1}
\]
In each row of \(C\) use the same lists of first directions for all entries, allowing zero coefficients, in the expressions of [C2348](Yin_C_A2348_v1.md#two-successive-products).
Thus each entry is a finite sum of
\[
              c\left(\prod_j(1-u_{ij})^{-1}\right)
                          x\prod_l(1-v_l)^{-1} ,                       \tag{2}
\]
where the first product may be empty, and the second list may vary by term and may be empty.
Each product separately uses commuting elements of infinite order.
For the nonempty first lists use the column bound [C2348 (2)](Yin_C_A2348_v1.md#two-successive-products) and the orbit condition there in (3) for every second list of the row.
There are no restrictions between different rows.

Then
\[
              \boxed{\quad \pi_{\ker A}=I-CA\in M_k(\mathbb C G),
                                \qquad \mathcal P(A)>-\infty .\quad}   \tag{3}
\]
In particular \(\operatorname{rk} A\) is an integer for torsion-free \(G\).
If \(A\) and all the weights in \(C\) are integral then \(\ker A\) consists exactly of the coordinate summands of the zero columns, for any \(G\).
These assertions apply with \(C=A^\dagger\), the inverse between the supports extended by zero, whenever it has the stated form.

### A fixed format

Fix the matrix sizes, terms, positions and words for the labels of \(A,C\) on finitely many marks.
Use arbitrary complex weights \(a\) for the group terms in \(A\) and \(c\) for (2) in \(C\), one per occurrence.
Use (3) of C2348 for conjugating words in the marks, working in the subgroup they generate.
For each row assume either a given positive rational lower bound in (2) of C2348, or that specified positive powers of each pair of first directions from different lists freely generate on that pair.
One may always use the bound one with a single first list.

There are computable finite word tests with these consequences on the indicated family.

1. The tests determine (1) by polynomial equations in \(a,\bar a,c\) over the integers.
   Whether it is solvable in \(c\) is determined by ordinary linear algebra at fixed \(a\).
   With a computable \(\rho>0\), an error in (1) of rank less than \(\rho\) must vanish.
2. There is a computable finite list of words supporting \(\pi_{\ker A}\) for **all** solutions, even as the group and the weights vary.
   The tests determine each coefficient by integer linear combinations of \(1\) and the products \(c_j a_l\), hence also determine rank by the trace.
   The word answers themselves are inputs, without a group word algorithm.

### Integral height and a spectral tolerance

Let \(a\) be integral, \(\|a\|_\infty\le H,\ H\ge1\).
Let \(s\ge1\) bound the number of variables in \(c\), and \(d\ge1\) the total number of difference factors in any one summand (2), counting both products and repetitions.
Under the same uniform hypotheses there are computable rational constants \(\gamma>0,\ K\ge1\) depending only on the format and the fixed promises.
Suppose that for some complex \(c\), writing \(E=C A A^*-A^*\), one has
\[
                \mathrm t\mathbf1_{[\gamma H^{-2s},\infty)}
                                    (|E|)<\gamma.                     \tag{4}
\]
Then (1) has an exact solution in the same format with rational \(c'\), a positive common denominator at most \(K H^{2s}\), and numerators of modulus at most \(K H^{2s-1}\).
In particular (3) holds with the exact replacement \(C'=C(c')\), and
\[
 \begin{split}
                 F_A(t)&\le K\big(H^{2s-1}t\big)^{1/d},\qquad t>0,\\
                 \mathcal P(A)&\ge
             -(2s-1)\operatorname{rk}(A)\log H-K.                     \tag{5}
 \end{split}
\]
The bound holds in particular at fixed matrix size, total sum of absolute coefficients of \(A\) and fixed bounds on the number and lengths of products in (2), with uniform promises as above.
The labels of all terms can be arbitrary group elements, by taking each as a mark.
There is no assertion of a representation (1) in this class for all matrices.

## Argument

### Projections and a tail estimate

Let \(p=A^\dagger A,\ q=A A^\dagger\).
These are the initial and final support projections.
Multiplying (1) on the right by \((A^*)^\dagger\) and using \(A^*(A^*)^\dagger=p\) gives
\[
                              CA p=p,\qquad CA=p
\]
since \(A p=A\).
Right multiplication of (2) by a group element \(g\) replaces \(x\) by \(xg\) and each \(v\) by \(g^{-1}v g\).
The orbit condition is unchanged, and sums in an entry of \(CA\) use first directions from one row.
Apply [C2348 (4)](Yin_C_A2348_v1.md#two-successive-products) to each bounded entry, using the additive group generated by the products of the scalar weights.
This gives \(p\) in the group ring with those coefficients.
For the integer trace on a torsion-free group use [C2041](Yin_C_A2041_v1.md#the-integer-trace) with empty denominator list, applied to this actual group-ring idempotent.
For an integral projection \(p\), each diagonal trace lies in \(\{0,1\}\) since it lies in \([0,1]\) and is integral.
On each coordinate vector at the identity this is the squared norm of its orthogonal projection, so \(p\) fixes or kills that vector.
By right translation this holds on the whole coordinate summand.
The killed coordinates correspond exactly to zero columns of \(A\).

Also \(A^\dagger=C A A^\dagger=C q\).
A bound on the weights of any one solution therefore controls the positive singular values near zero.
Indeed cut each inverse \( (1-v)^{-1}\), including first factors, at norm \(R\ge1\).
The discarded part has rank at most \(1/R\) by the circle law.
A telescoping expansion in \(U_G\) shows that the cost in rank of all cuts is at most \(D/R\) where \(D\) counts all factors across the matrix.
The remaining matrix has norm at most \(B R^d\), where \(B\ge1\) bounds the sum of absolute weights in the solution.
Right multiplication by \(q\) preserves the bounds.
On taking \(R=(2Bt)^{-1/d}\) for \(2Bt\le1\), intersection with the kernel of the discarded part bounds the trace for \(|A^\dagger|\ge1/t\) by \(D(2Bt)^{1/d}\).
This trace equals \(F_A(t)\) by polar decomposition.
For other \(t\) use the dimension bound.
This proves finiteness in (3).

### Uniform linear tests

First consider any matrix \(T(w)\) with entries of the specified form and independent complex weights \(w\).
We claim the effective conclusions of [C2334 (1)](Yin_C_A2334_v1.md#uniformity).
A finite list of word answers determines a rationally defined subspace \(V=\ker T\) of the weight space.
For a computable rational \(\rho>0\),
\[
             \mathrm t\mathbf1_{[\rho\,\operatorname{dist}(w,V),\infty)}
                             (|T(w)|)\ge\rho\qquad (w\notin V).        \tag{6}
\]
These conclusions continue to hold for adjoining extra group-ring terms as separate variables.

Here are the changes in the proof.
All promises form a closed family of markings with enumerable word constraints.
For the orbit restriction enumerate violations using two distinct indices, nonzero powers, a conjugating word and two words in the same list of second directions.
For a fixed lower bound test finite rational vectors as in [C2338](Yin_C_A2338_v1.md#compact-families-and-effective-tests).
The first directions of different lists with the specified free pairs cannot have commuting nonzero powers, giving the orbit condition there as well.

For this last alternative the gap holds at each marking.
Otherwise take unit tuples with \(D z\to0\) in the notation of C2348.
If the \(i\)-th first list has length \(l_i\), the component \(z_i\) is, up to \(o(1)\), a sum of at most \(l_i\) bounded vectors, each asymptotically invariant under one direction of that list.
Indeed split by the commuting spectral cutoffs where \(|1-u_{ij}|\le\eta\), assigning overlaps to the first such index.
The norm outside the union is at most \(\eta^{-l_i}\|A_i z_i\|\), with \(A_i\) denoting the product in C2348.
Take \(\eta\downarrow0\) sufficiently slowly.
Each piece is asymptotically invariant also under its designated powers.
By the [free prefix argument of C2338](Yin_C_A2338_v1.md#compact-families-and-effective-tests), pieces from different lists have inner products tending to zero.
Thus the squared norm of the sum row tends to one, a contradiction.

At each marking [C2348 (5)](Yin_C_A2348_v1.md#a-finite-solution) supplies positive word certificates for exact relations.
The kernel is rationally defined.
Indeed, for each scalar relation one can use \(X=D Z\) from that proof.
Write the weights of the auxiliary terms of \(Z\) as integer combinations of the given weights.
The remaining equalities are relations of abelian fractions after moving the monomials to the appropriate side, so by C2334 the weights satisfying those equalities form a rationally defined subspace.
It lies in the kernel and contains the given vector.
Taking a sum for a complex basis proves rationality.
One can enumerate sufficient certificates for a rational vector by guessing the words, powers and rational weights for \(Z\), then using the [finite derivations of C2334](Yin_C_A2334_v1.md#effective-data) on the abelian equalities.
Include the group equalities guaranteeing the inverted powers and commutations.
No test of the gap at the destination is used in this verification.

The [triangular moment test and finite cover of C2334](Yin_C_A2334_v1.md#a-lower-spectral-count-from-ordinary-moments) therefore apply.
The auxiliary equations take each successive inverse in its actual order.
At a marking the certificate of a kernel basis and the strict moment tests on the unit sphere perpendicular to the kernel give that same kernel and (6) in a neighborhood.
Finite covers are found by the enumeration there, since all restrictions above are enumerable and the certificates exist at every point.
For matrices intersect the entry kernels and use the minimum over the unit sphere in the orthogonal complement of the maximum entry distance, as in C2334.
With an empty sphere the spectral assertion is vacuous.
The data use only the words, sizes and promises.

Apply this to \(E=C A A^*-A^*\) after expansion, with separate variables for each occurrence.
Right multiplication preserves the first lists and the allowed second subgroups up to conjugation.
Substitution of the actual coefficients gives polynomial equations over the integers for (1) by clearing rational denominators.
They are affine linear in \(c\) at fixed \(a\).
If the rank of \(E\) is below \(\rho\), (6) gives \(E=0\).

### Bounding the support even at variable complex weights

Fix a marking and use the preceding finite tests for \(E\).
Within its pattern exactly the same pairs \((a,c)\) satisfy (1).
Write \(C A=T(w)\) with weights \(w\) the list of the relevant products \(c_j a_l\).
Let \(W\) be the complex span of these lists from **all** solutions of (1) at the marking.
On \(W\), \(T\) takes values in finite group sums by (3) and linearity.
A basis gives a finite union of supports represented by words.
Indeed all computations can take place inside the subgroup generated by the marks.

At this marking each coefficient on that support, as a functional of \(w\in W\), is given by a single integer row.
For each \(w\) separately, C2348 (4) applied with the additive span of its entries gives some integer row for that coefficient.
If no row worked identically on \(W\), the countably many equality sets of those rows would be proper complex subspaces covering \(W\), impossible by Lebesgue measure in finite dimension.
Use the zero row on a zero space.
Thus we have word formulas for \(T(w)\), linear over the integers on \(W\).

Subtract these finite sums from the corresponding entries of \(T\).
The exact tests for the enlarged format show that all these identities on \(W\) hold throughout another neighborhood.
Intersect with the original pattern for \(E\) and retain the word answers distinguishing the supporting words and the identity.
This proves the assertion locally and hence on finitely many patterns by compactness.

For effectivity enumerate finite candidate word lists with integer rows.
For each, run the tests just proved on the enlarged format, and refine by the tests for \(E\) and the equalities among those words and the identity.
On each resulting pattern check that the polynomial equations for (1) imply the polynomial equations for the proposed support formula after substitution of \(w\).
This is a first-order question over the reals with rational coefficients on separating real and imaginary parts.
I use [Coste, Theorem 1.9 and remark](../audits/literature/Cos00/readme.md#elimination-with-rational-coefficients) for this step.
I checked the algorithmic statement and preservation of rational coefficients on [printed pp. 11–12 of the October 2002 text](../literature/pdf/Cos00--october-2002.pdf#page=12) and the first-order formulation on [p. 28](../literature/pdf/Cos00--october-2002.pdf#page=29).
I accept this elimination input without rechecking the underlying root counting proof.
Keep the patterns passing the implication and search in parallel for a finite cover, checking finite Boolean implications with the enumerable marking restrictions as in C2334.
The local formulas above guarantee success.
This yields the projection by subtraction from the identity.

### The affine consistency test at integral inputs

For the expanded \(E\) write its weight vector as \(w=M c-b\) after inserting the integral \(a\).
The entries in \(M,b\) are integers bounded respectively by fixed multiples of \(H^2,H\).
For each of the finitely many possible kernels use an integer matrix \(L\) with that kernel.
Then (1) is equivalent to
\[
                               L M c=L b .
\]
Let \(j=\operatorname{rank}(L M)\le s\), using ordinary rank.

If this system is inconsistent, choose \(j\) independent columns and the last column \(L b\) with a nonzero minor of size \(j+1\).
Its modulus is at least one.
For any complex \(c\) subtract \(L M c\) from the last column and expand in that column.
All cofactors have modulus at most a computable constant times \(H^{2j}\).
Thus \(\|L w\|\ge c_0 H^{-2s}\) for a computable \(c_0>0\), also for \(j=0\).
Dividing by an upper bound on \(\max(1,\|L\|)\) gives such a bound for the distance to the kernel.
Now choose \(\gamma\le\rho\) sufficiently small using (6) and all the finitely many matrices \(L\).
Inconsistency contradicts (4).

If \(j=0\) in the consistent case take \(c'=0\).
Otherwise solve on the chosen independent columns using a nonsingular \(j\)-row minor and put all other variables to zero.
Consistency gives a solution on all rows.
Cramer's rule gives a positive common denominator at most a constant times \(H^{2j}\) and numerators bounded by a constant times \(H^{2j-1}\), since one column now has size \(O(H)\).
All constants can be computed by finite sums and products using the integer lists.

This gives \(B\le K_1 H^{2s-1}\) in the tail estimate with computable \(K_1\).
It yields the first inequality of (5).
For the negative logarithmic part integrate \(F_A(t)\,dt/t\) from zero to one.
Up to \(H^{1-2s}\) the first inequality contributes at most \(d\) times its constant.
Above that point use \(F_A(t)\le\operatorname{rk} A\).
This gives the second inequality on enlarging \(K\).
At fixed sum of absolute coefficients of the integral matrix \(A\) one may use one term per nonzero coefficient and take maxima over the finitely many sizes of the lists and placements in the matrix.

## Current assessment

[Selected decision](#decision-reviewed-inverse-tails)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T14:44 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Group-ring projection, effective support, rational replacement under spectral tolerance and logarithmic bound. |
| argument | [Argument](#argument) | Projection calculus, free pairs, effective tests, uniform support at complex weights, minors and singular tails. |
| dependency | [C2348](Yin_C_A2348_v1.md#decision-reviewed-successive-products) | Endpoint descent with coefficient control, rational witnesses and word transfer. |
| dependency | [C2334](Yin_C_A2334_v1.md#decision-reviewed-uniform-fractions) | Rational tests on abelian fractions, moment estimates, effective compactness and matrices. |
| dependency | [C2338](Yin_C_A2338_v1.md#decision-reviewed-two-directions) | Closed gap condition and the free prefix estimate. |
| dependency | [C2041](Yin_C_A2041_v1.md#decision-reviewed-abelian-denominators) | Integer trace of an actual group-ring idempotent on a torsion-free group. |
| dependency | [Cos00](../audits/literature/Cos00/readme.md#elimination-with-rational-coefficients) | Effective check of polynomial implications over the reals with rational coefficients. |

### Decision reviewed-inverse-tails

| Field | Value |
| --- | --- |
| date | 2026-12-29T14:48 |
| status | proved |
| reason | The finite tests control the entire span of the projection weights. Integer minors give the error threshold and the height of the exact replacement used in (3) and (5). R2319 confirms these deductions and the specialization to the sum of absolute coefficients. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Group-ring projection, effective support, rational replacement under spectral tolerance and logarithmic bound. |
| argument | [Argument](#argument) | Projection calculus, free pairs, effective tests, uniform support at complex weights, minors and singular tails. |
| dependency | [C2348](Yin_C_A2348_v1.md#decision-reviewed-successive-products) | Endpoint descent with coefficient control, rational witnesses and word transfer. |
| dependency | [C2334](Yin_C_A2334_v1.md#decision-reviewed-uniform-fractions) | Rational tests on abelian fractions, moment estimates, effective compactness and matrices. |
| dependency | [C2338](Yin_C_A2338_v1.md#decision-reviewed-two-directions) | Closed gap condition and the free prefix estimate. |
| dependency | [C2041](Yin_C_A2041_v1.md#decision-reviewed-abelian-denominators) | Integer trace of an actual group-ring idempotent on a torsion-free group. |
| dependency | [Cos00](../audits/literature/Cos00/readme.md#elimination-with-rational-coefficients) | Effective check of polynomial implications over the reals with rational coefficients. |
| review | [R2319](../audits/reviews/Yin_R_A2319_v1.md#finding) | Independent inspection of both uniform alternatives, the spectral bound, all project interfaces and the stated elimination input. |
