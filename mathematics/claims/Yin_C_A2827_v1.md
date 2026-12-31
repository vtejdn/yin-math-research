---
author: Yin
---

# Finite integral rank tests on a power with a uniform error for all complex coefficients

For a fixed matrix template it suffices to test finitely many integral matrices on a direct power.
No coefficient values need to be supplied when making the tests.
Even if the tested ranks are only near the integers, we obtain a power bound for the distance to the integers on the original group, simultaneously for all complex coefficients.

I developed this argument on 31 December 2026 UTC for Yin on S49 for A0006 v2.
It combines [C2825](Yin_C_A2825_v1.md#statement) with the single block elimination of [C779](Yin_C_A0779_v1.md#eliminating-one-invertible-submatrix) and the ordered rank comparisons of [C1587](Yin_C_A1587_v1.md#removing-linear-errors).
Compare [C96 v1](Yin_C_A0096_v1.md#statement) for the integral rank hypothesis on the entire power.

## Statement

Take a finite marking in an arbitrary discrete group \(G\).
Use the affiliated algebra for left convolution with the regular trace summed on matrix diagonals.
Let \(r\) be the trace of the range projection and \(d(B)=\operatorname{dist}(r(B),\mathbb Z)\).
Use the relative inverse between the supports extended by zero.

Fix \(s\ge0\), \(m,n\ge1\), and \(m\)-by-\(n\) matrices \(X_0,\ldots,X_s\) given by fixed expressions in the marks and integers with arithmetic, blocks, adjoints and matrix relative inverses.
Set
\[
             b=\min(m,n),\qquad J=\binom{s b+1}{s}.
\]
There are a computable positive integer \(C\) and a computable finite nonempty list \(\mathcal T\) of integral word matrices on \(G^J\), with each label given by a tuple of words in the marks, such that
\[
  \boxed{\quad
     \sup_{\lambda\in\mathbb C^{s+1}}
       d\left(\sum_{j=0}^s\lambda_j X_j\right)
             \ \le\ C \left(\max_{T\in\mathcal T} d(T)\right)^{1/J}.
        \quad}                                                       \tag{1}
\]
The tests can be padded to square matrices.
They use no relative inverses.
No torsion, global rank, logarithmic or approximation hypothesis on \(G\) is needed.

In particular for any fixed rectangular expression \(X(z)\) as above also allowing complex parameters, there is a computable finite list of integral tests on one computable power, and (1) holds with the supremum of \(d(X(z))\) and suitable \(C,J\).
Exact integral test ranks force integer ranks for all parameters.
These implications concern ranks only.

## Argument

### Scalar tests on the original group

Put \(h_*=s(b-1)+1\), so there are \(J\) scalar monomials of degree at most \(h_*\) in \(s\) variables.
Dividing by a nonzero coefficient and reordering, it suffices to treat
\[
                            X=X_0+\sum_{j=1}^s z_j X_j .
\]
Take the union of the tests and the maximum constant over the finitely many choices.
The all-zero coefficient tuple needs no estimate.

We first show that a finite number of specific tests of the following kind suffice.
A test uses scalar expressions \(a_\alpha\) **without parameters**, allowing the operations in the statement, indexed by \(\alpha\in\mathbb N_0^s,\ |\alpha|\le h_*\).
It requires, for a common number \(v\ge0\),
\[
                         d\left(\sum_\alpha z^\alpha a_\alpha\right)
                                      \le v .                         \tag{2}
\]
We will get \(d(X)\le M v\) with a computable \(M\), uniformly at all parameter values satisfying these tests.
After this we remove the parameters from (2) itself.

### Ordered ranks

Use the following countable table as in C1582 and C1587.
Record equality of all scalar expressions, with the parameters included, and signs of all rational linear combinations of \(1,v\) and ranks \(\rho\) of matrices of expressions.
Require equality to give a unital ring with involution, central parameters and unitary marks.
Require the relative inverse equations for every matrix, meaning \(a a^\dagger a=a,\ a^\dagger a a^\dagger=a^\dagger\), with both products self-adjoint.
Require the signs to define an ordered rational vector space after factoring out equality, with \(1>0,\ v\ge0\), and
\[
                               l v<1\qquad(l\ge1).                    \tag{3}
\]
Require a normalized Sylvester matrix rank in this order, respecting equality and adjoints.
This uses rank zero on the zero matrix, rank one on the scalar identity, the product bounds, additivity on block diagonals and the lower bound by the sum of the diagonal ranks on block triangular matrices.
Impose nonnegativity as well.
Finally impose (2) for **every** tuple of parameter-free expressions, interpreting the distance in the ordered space by the two alternatives of rank at most \(v\) or at least \(1-v\).
All conditions have enumerable finite violations, including the ring and order rules.
Every actual instance satisfies the structural rules, with (2) and (3) treated as extra tests.

Factor the ordered space by the convex subspace of elements bounded in absolute value by some integer times \(v\).
Then \(1\) stays positive by (3).
Factor the ring by elements of zero scalar rank in the resulting order and denote the quotient ring by \(V\).
As in C1587, the rank of a sum is at most the sum of ranks by factoring through a block diagonal.
The two product bounds and sum estimate give a star ideal.
A matrix with entries in the ideal has zero quotient rank by writing it as a sum of single-entry matrices.
It follows that matrix rank descends and is faithful on the quotient.
All relative inverse equations descend.
Every square matrix of full rank in this quotient is a unit.
Indeed both support idempotents from the relative inverse have full rank, so their complements vanish by faithfulness.
Here complementary idempotents have ranks adding to the full size by the factorization between their block diagonal and the identity using their row and column, with product in the other order the identity.

### Column elimination over the parameter-free division ring

The images of the parameter-free scalar expressions form a division ring \(B\).
Indeed each nonzero one is a unit by (2) using just the constant monomial, and its relative inverse gives its inverse.
For \(h\ge0\), let \(V_h\) be the right \(B\)-span in \(V\) of the monomials through degree \(h\) in the parameters.
All its nonzero elements for \(h\le h_*\) are units of \(V\) by (2).
Also \(V_h V_k\subseteq V_{h+k}\) by centrality.
For \(d_h=\dim_B V_h\) use the estimate from C779 (6),
\[
                       (h+1)d_{h+1}\le(h+s+1)d_h .
\]
Indeed use the monomials of exact degree \(h\) with one extra variable equal to one, and keep each monomial independent of its predecessors in lexicographic order.
A rejected monomial has all its multiples rejected, since the same dependence can be multiplied by a common monomial.
Every immediate divisor of a kept monomial is therefore kept.
On increasing an exponent \(\alpha_j\) by one assign the edge weight \(\alpha_j+1\).
Each kept monomial in degree \(h+1\) receives weight \(h+1\), and each kept monomial in degree \(h\) has at most \(h+s+1\) outgoing weight, proving the bound.

Take a largest invertible square submatrix of \(X\) in \(V\), of order \(a\), allowing order zero.
For \(a=b\) the rank equals \(b\) by the product bounds, and for \(a=0\) the whole matrix vanishes since its entries are in \(V_1\).
Otherwise move this square \(U\) to the top left and take \(h=sa\), so \(h+1\le h_*\).
For the top part \(w\) of each remaining column solve
\[
                        U p=w q,\qquad p\in V_h^a,\quad q\in V_h .
\]
The right \(B\)-linear map given by the difference has a nonzero kernel since
\((a+1)d_h>a d_{h+1}\) by \(h+1>sa\).
For a nonzero solution \(q\ne0\) by invertibility of \(U\), so \(q\) is a unit.
For another row with left part \(l\) and remaining entry \(c\) in the chosen column,
\[
                     (c-l U^{-1} w)q=c q-l p\in V_{h+1}.
\]
A nonzero right side would be a unit and give an invertible square of order \(a+1\) by block elimination.
Thus the entire Schur complement vanishes.
Elimination preserves the quotient rank under invertible operations and gives exactly the integer \(a\).

### Returning to finite tests

In the original ordered space every allowed table therefore satisfies
\[
                        |\rho(X)-a|\le M v
\]
for some \(0\le a\le b\) integral and some positive integer \(M\).
For fixed \(M\) the disjunction over \(a\) is a finite sign condition, increasing with \(M\) on the tables.
Compactness gives one \(M\) and a finite subsystem of the requirements that implies the disjunction.
Indeed if no common \(M\) worked, a sequence violating successive bounds would have a coordinatewise convergent subsequence violating all of them.
For the resulting common \(M\), failure at every finite stage of the requirements would likewise give a limiting failure.
One can enumerate \(M\) and finite stages together and check each implication by finite truth tables.
Increase \(M\) further to dominate every integer \(l\) of (3) used.
In an actual instance, failure of even one of those strict inequalities then gives \(M v\ge1\), sufficient without any tests since \(d(X)\le1/2\).
Consequently only the finitely many instances of (2) from the subsystem are required.

### Removing all the scalar values

For each retained list in (2), take the alternating tensors of every nonempty sublist of its \(J\) entries.
Use the separate coordinate copies of \(G\) inside \(G^J\).
Every tensor is a fixed parameter-free scalar expression there, since coordinate inclusions preserve the affiliated operations and relative inverses.
Unused factors act by the identity and do not change the rank.

For each of those scalar expressions \(T'\) use [C1582](Yin_C_A1582_v1.md#replacing-the-terms-by-word-matrices) to take an integral word matrix \(D\) and its enlargement \(D'\) by an output selector, with
\[
                            r(T')=r(D')-r(D).
\]
The graph equations use only integers, adjoints of words and copies of the given entries, so the two templates are independent of the group and the marking.
Include both in \(\mathcal T\), adding a zero matrix if needed.
With \(\alpha=\max_{T\in\mathcal T}d(T)\), all alternating tensor ranks are within \(2\alpha\le1\) of an integer.
By C2825 (3), condition (2) holds for every retained list and all the parameters, with
\[
                           v=J^2(2\alpha)^{1/J}.
\]
Thus \(C=2 M J^2\) suffices for (1).

Finally for a general expression \(X(z)\), the same graph construction gives its rank as a difference of two word matrix ranks, now with integral polynomial coefficients in \(z,\bar z\).
Expand each matrix by scalar monomials and apply (1) with these monomial values as coefficients.
Take the larger power by embedding the smaller one into it, and add the constants, since \(d\) for the rank difference is bounded by the sum of the two distances and \(0\le\alpha\le1\).
A zero matrix expression or empty dimension can be treated separately with a zero test.
This gives the last assertion.

## Current assessment

[Selected decision](#decision-reviewed-complex-rank-tests)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T22:04 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Computable finite lists of integral matrices on a fixed power, power error for all complex coefficients and extension to expressions with parameters. |
| argument | [Argument](#argument) | Ordered quotient, block elimination, finite table extraction and alternation on all retained sublists. |
| dependency | [C2825](Yin_C_A2825_v1.md#decision-reviewed-contraction-rank) | Rank estimate (3) for arbitrary combinations from approximate integral ranks of alternating tensors on all sublists. |
| dependency | [C779](Yin_C_A0779_v1.md#decision-reviewed-corner-transfer) | Column elimination with monomial spaces and relative dimensions, here in the ordered quotient. |
| dependency | [C1587](Yin_C_A1587_v1.md#decision-reviewed-linear-loss) | Ordered rank quotient and finite comparison method. |
| dependency | [C1582](Yin_C_A1582_v1.md#decision-reviewed-exact-kernel-tests) | Finite conditions for ranks and the graph expression for a difference of two integral word matrix ranks. |
| support | [C96](Yin_C_A0096_v1.md#decision-alternating-coefficients) | Earlier universal coefficient transfer by direct powers. |

### Decision reviewed-complex-rank-tests

| Field | Value |
| --- | --- |
| date | 2026-12-31T22:08 |
| status | proved |
| reason | I accept the proof. Only a finite degree space needs the scalar unit property, and the column elimination needs no assumptions on scalars outside it. Every retained alternative follows uniformly from the same tests on the indicated power. At zero error this proves exact integrality, independently of any logarithmic hypothesis. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Computable finite lists of integral matrices on a fixed power, power error for all complex coefficients and extension to expressions with parameters. |
| argument | [Argument](#argument) | Ordered quotient, block elimination, finite table extraction and alternation on all retained sublists. |
| dependency | [C2825](Yin_C_A2825_v1.md#decision-reviewed-contraction-rank) | Rank estimate (3) for arbitrary combinations from approximate integral ranks of alternating tensors on all sublists. |
| dependency | [C779](Yin_C_A0779_v1.md#decision-reviewed-corner-transfer) | Column elimination with monomial spaces and relative dimensions, here in the ordered quotient. |
| dependency | [C1587](Yin_C_A1587_v1.md#decision-reviewed-linear-loss) | Ordered rank quotient and finite comparison method. |
| dependency | [C1582](Yin_C_A1582_v1.md#decision-reviewed-exact-kernel-tests) | Finite conditions for ranks and the graph expression for a difference of two integral word matrix ranks. |
| support | [C96](Yin_C_A0096_v1.md#decision-alternating-coefficients) | Earlier universal coefficient transfer by direct powers. |
| review | [R2816](../audits/reviews/Yin_R_A2816_v1.md#finding) | Independent check of both assertions, the degree count, compact finite search and numerical error exponent. |
