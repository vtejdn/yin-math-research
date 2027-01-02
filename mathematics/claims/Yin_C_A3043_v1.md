---
author: Yin
---

# Finite tests for simultaneous rank and logarithmic volume comparisons

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route), I needed the specialization of C3041 even when only finitely many expressions have integral ranks.
On 2 January 2027 UTC I combined its use of all row bases with the ordered degrees in C1271 and C1439.
The degree choices need only exist on a finite list of subgroups in the quotient.
The comparisons work for all tests on the normal subgroup, including tests with coefficients of infinite support.

## Statement

### Finite requirements

Use discrete \(G\), any \(N\lhd G\), a finite tuple \(g\) in \(G\), and its image \(\bar g\) in \(G/N\).
Use the regular trace summed on matrix diagonals, affiliated operators \(U_G\) in the left regular representation, rank \(r\) given by the range projection and \(L_+,L_-\) the integrals of the positive and negative parts of the logarithm on **positive** singular values.
As in C3041, \(\mathscr L_G\) requires \(L_+<\infty\), and \(\lambda\) uses the logarithm on the full input, counting zero.

Fix a finite family of rectangular expressions \(B_i\) in the marks and complex parameters \(z\), with integers, arithmetic, blocks, adjoints and matrix relative inverses in the affiliated algebra.
One can compute a finite list of tuples of words, a finite list of scalar expressions, a finite list \(\mathcal E\) of rectangular expressions and a finite list of possible outputs.
Assume only the following two tests.

1. For each listed tuple \(h\) with \(\langle h(\bar g)\rangle\ne1\), this subgroup maps onto the integers.
2. Each listed scalar expression on \(g,z\) is either zero or an affiliated unit.

Then \(b_i=r(B_i)\) are integers.
There is an output giving, for each \(i\), an \(n_i\)-by-\(b_i\) matrix \(B_i^0\) of rank \(b_i\) over \(U_N\), where \(n_i\) is the number of rows of \(B_i\).
Its entries are fixed expressions in the original parameters and words in \(g\) which take values in \(N\).
The words in each such expression are part of the output.

Take matrix isometries \(U_i,U_i^0\) with \(b_i\) columns onto the respective closed images of \(B_i,B_i^0\), over the respective group von Neumann algebras.
For any finite list of indices \(i_1,\ldots,i_s\), with repetitions allowed, and arbitrary \(Y_j\in M_{m,n_{i_j}}(U_N)\), put
\[
        Z=[\,Y_1 U_{i_1}\ \cdots\ Y_s U_{i_s}\,],
   \qquad Z_0=[\,Y_1 U^0_{i_1}\ \cdots\ Y_s U^0_{i_s}\,].
\]
The output works simultaneously for all these tests, with
\[
                              r(Z)\ge r(Z_0).                        \tag{1}
\]
If all the expressions in \(\mathcal E\) have finite \(L_++L_-\), then for the same output and all such \(Y_j\) over \(\mathscr L_N\),
\[
         \lambda(Z)\ \ge\ \lambda(Z_0)
            -s\sum_{A\in\mathcal E}\big(L_+(A)+L_-(A)\big).             \tag{2}
\]
The list for the sum can include repetitions.
The computation of the finite data does not decide the group tests or find epimorphisms in a given group.

### Lengths

Suppose \(G\) and \(G/N\) each satisfy C3033 (1) at fixed height \(h\) and radius \(R\), with their own lengths.
There are computable positive integers \(u,C\) and a finite computable list \(\mathcal B\) of nonzero integral polynomials, depending only on the family and \(h\), with the following property.
If each mark and its image have length at most \(R/u\) in the respective groups, (1) holds and the loss in (2) is at most
\[
                s C H_{\mathcal B}(a),\qquad a=(z,\bar z),\qquad
 H_{\mathcal B}(a)=1+\log\max(1,\|a\|_\infty)
                         +\sum_{p\in\mathcal B,\ p(a)\ne0}|\log|p(a)|| . \tag{3}
\]
An empty parameter tuple has norm zero.
In particular one can impose C3033 (1) only on the quotient and pull back the length when \(N\) is locally indicable.
There is no assertion of an integral rank or a logarithmic bound for arbitrary expressions on \(G\) at that same radius.

## Argument

### Tables of exact equalities and degrees

Use the finite-pattern argument of C1582 with the following requirements.
All symbols have finite alphabets, with countably many symbols indexed by finite syntax.
A failed requirement is witnessed by finitely many symbols, and such forbidden patterns can be enumerated.

* Word equality in the quotient gives a marked group \(Q\).
  For each tuple of words record the signs of all integral linear combinations of its degrees.
  The signs give a translation invariant total preorder on the free abelian group on the tuple positions, with every relation on the tuple in \(Q\) having degree zero.
  For a tuple generating a nontrivial \(S\le Q\) require a nonzero degree on at least one of its members.
  Thus the quotient by equality of degrees is a finitely generated ordered abelian group \(\Gamma\), with an epimorphism \(\pi:S\to\Gamma\).
  It is free abelian since the order excludes torsion and it is finitely generated.
  The degree group may vary with the tuple.
* Record equalities on all scalar expressions, with matrix operations interpreted entrywise or by their indicated blocks.
  Require a congruence giving a nonzero unital ring \(V\) with positive definite involution, unitary marks and central parameters.
  The integer constants and the arithmetic and matrix operations have their indicated meanings, imposed by the corresponding equality tests.
  Use the four relative inverse equations for every matrix and require each nonzero scalar to multiply with its relative inverse to the identity on both sides.
  Here positive definiteness means that a zero sum of squares \(x_i^*x_i\) forces all \(x_i=0\).
  Consequently \(V\) is a division ring.
  Any division subring closed under adjoints is closed under the matrix relative inverse operations.
  Indeed factor a matrix of positive rank as a product of an independent column matrix and an independent row matrix by elimination.
  Each Gram on the independent side is invertible by positive definiteness.
  For the factorization \(L R\) the matrix \(R^*(RR^*)^{-1}(L^*L)^{-1}L^*\) therefore belongs to that subring and is the relative inverse by the four equations and uniqueness.
  For the zero matrix take zero.
* Let \(A\) consist of values of expressions in the parameters and words trivial in \(Q\) with all the allowed operations.
  This is a division subring, invariant under conjugation by words.
  Require independence on the left over \(A\) of words representing distinct elements of \(Q\).
  For each tuple also require independence of tuple words of distinct degrees on the left over expressions using \(A\) and tuple words of degree zero.
  These requirements are tests on finite sums with at least one nonzero coefficient.
  Each use of a kernel word or a zero degree word includes the corresponding validity test.

Word equality in \(Q\) does not impose equality of its two lifts in \(V\).
Here and below words are group words, using the adjoint of each unitary mark for its inverse.
The independence requirements give the crossed product \(A*Q\) in \(V\), using one word representative per label.
Its division closure in \(V\) is all of \(V\) by generation and the relative inverse observation.
For \(S\le Q\) write \(D_S\) for the division subring generated by \(A*S\).

### Choosing the row bases with ordered degrees

At a complete table start with the column spaces of the \(B_i\) over \(V\).
Use all the normalized basis matrices of C3041 and choose written scalar expressions for their nonzero entries over the crossed product with coefficient division ring \(A\).
Take the single subgroup \(S\) of \(Q\) generated by the union of their formal label sets for **all** spaces.
If it is trivial the entries are already given by expressions in \(A\).
Otherwise take a tuple of word representatives of these labels and its map \(\pi:S\to\Gamma\).
One can replace any lift by another with the same label by absorbing the difference into \(A\).

The degree independence requirement realizes the finite sums over \(\Gamma\) with coefficients in \(D_{\ker\pi}\) as a crossed product in \(D_S\).
Indeed the latter coefficient ring is generated by \(A\) and tuple words of degree zero, since words with the same label differ by a kernel word.
The fraction argument of C1271 works on the right, and on every subgroup of \(\Gamma\).
In detail two nonzero elements with supports in a box of radius \(a\) in free abelian coordinates of rank \(r\) have a common nonzero right multiple.
With unknown right multipliers in the box of radius \(l\) there are \(2(2l+1)^r\) right scalar unknowns and at most \((2l+2a+1)^r\) right linear equations over the coefficient division ring.
For large \(l\) there is a nontrivial solution, giving a nonzero multiple since there are no zero divisors.
This puts the generated division ring in right fractions by clearing successive denominators.

For each row basis matrix \(B\) take a common nonzero right denominator \(c\), so \(Bc\) has finite support in degrees, using the same scalar on all columns of that matrix.
Shift and normalize on the right by the inverse of the least homogeneous term of \(c\) so its least degree is zero with term the identity.
Use one epimorphism \(\eta:\Gamma\to\mathbb Z\) preserving the strict comparisons among the finitely many degrees of these normalized denominators, numerators and zero for **all** the row bases of the entire family.
Such a choice exists by the finite separation argument of C1439, using any epimorphism if no comparisons are needed.
Clearing denominators over \(\ker\eta\) as in C1271 shows that distinct powers of a lift of degree one are independent over \(D_{\ker(\eta\pi)}\).
Indeed this division ring consists of fractions over the subgroup \(\ker\eta\) of degrees, and the supports after clearing such denominators are disjoint between different powers.
For left coefficients use common left denominators, given by the same box count on the left.
Thus we have the cyclic skew fraction description and the formal Laurent expansion required by C1431.

In this cyclic expansion choose for each space the basis \(B\) of nonnegative valuations from C3041.
The normalized denominator has valuation zero.
The terms of \(M=Bc\) therefore have only nonnegative degrees for \(\eta\), hence for the original order by the retained comparisons.
Its term \(M_0\) at degree zero is the constant coefficient of \(B\), since \(c\) has constant term the identity.
It has the same number of independent columns and defines the specialized space.
By the argument on all row bases in C3041, the family of nonzero normalized entries has strictly smaller total tree complexity, using C1431 for \(\eta\pi\).
The strict decrease uses that \(\eta\pi\) is onto and the formal labels generate \(S\).
Although the integer direction was chosen at the table, only positivity and equality of finitely many degrees in the recorded order were needed to exhibit \(M,M_0\).
Repeating the simultaneous descent terminates with basis matrices over \(A\).

### Which finite equalities are needed

For clarity here are the data to be checked by a finite test on a table.
Write \(B^\dagger\) for the matrix relative inverse.
Equalities of column spaces are tested by equality of the projections \(B B^\dagger\).
In the division ring this projection has image the column space by the relative inverse equations.
Two selfadjoint projections with the same image are equal, since each fixes the image of the other and one can take adjoints.
A matrix with independent columns is tested by \(B^\dagger B=I\).

* Specify an integer \(0\le b_i\le n_i\) per space.
  Require a zero input matrix when \(b_i=0\) and omit that space, with empty output columns.
* Give a finite sequence of steps.
  In each step specify one tuple generating a nontrivial subgroup of \(Q\), common to every remaining space.
  For each \(i\) give an \(n_i\)-by-\(b_i\) matrix
  \[
                 M_i=M_{i,0}+\sum_\nu M_{i,\nu}w_{i,\nu}
  \]
  with the \(w_{i,\nu}\) tuple words of strictly positive degree and all coefficient entries expressions on parameters, kernel words and degree zero tuple words.
  Require that both \(M_i\) and \(M_{i,0}\) have independent columns.
  The image of \(M_i\) must be the current space, starting with the image of \(B_i\).
  Use the image of \(M_{i,0}\) as the current space at the next step.
* Give the final \(B_i^0\) using only parameters and kernel words, with independent columns and image equal to the current space.
  Require all word validity and degree comparisons in the lists.

These data exist by the preceding construction, since each degree is represented by a tuple word, and the coefficients after removing that word belong to the indicated division subring.
This also covers an empty sequence of steps.
The tests for any such displayed data involve only finitely many symbols.
They are enumerable by syntax, with no search for proofs of the recorded equalities or bounds on trees.

By compactness, finitely many of the tests cover every complete allowed table.
Moreover this cover works using just finitely many of the forbidden patterns imposed above.
Otherwise tables escaping the finite cover and avoiding longer initial lists of forbidden patterns would have a coordinatewise convergent subsequence by diagonal choice on finite alphabets.
Its limit would be a complete allowed table escaping the cover.
The same compactness argument gives the finite cover itself.
As in C1582, enumerate finite collections of the displayed data together with finite initial segments of the forbidden patterns.
Check the cover on all assignments of the finitely many symbols involved that avoid the indicated patterns.
The search terminates.

Use the tuples needed by this finite search, including those in the displayed steps, for requirement 1 of the statement.
For requirement 2 list every scalar to which the search applies the nonzero scalar inverse rule.
Take for \(\mathcal E\) all \(M_i,M_{i,0}\) and all displayed coefficient matrices \(M_{i,\nu}\) at every step of all retained choices.
All the displayed terminal matrices and their word lists are the possible outputs.

### Application to actual operators

Choose the genuine quotient word equalities, and for each required nontrivial tuple subgroup choose an epimorphism onto the integers.
Use the signs of its degrees.
Trivial tuples have zero degrees.
Enter actual equality of expressions in the affiliated algebra.
These values satisfy all the finitely required patterns.
In fact the ring, involution and relative inverse identities hold in that algebra, and the scalar inverse requirements hold by test 2.
For the independence over \(A\), the actual coefficients are affiliated to \(N\) and the words lie in disjoint cosets.
Multiply by a common affiliated unit on the left making the coefficients bounded, as in C3041, and use the disjoint Fourier supports.
The same reasoning applies to degree independence, taking the kernel of the chosen integer homomorphism in the preimage of the tuple subgroup.
No division requirement beyond test 2 is used.

Consequently one sequence of displayed steps passes all its tests.
The equality tests on projections are now literal equalities of Hilbert space range projections, and \(M^\dagger M=I\) gives full column rank.
The range at the beginning, at every intermediate stage and at the end therefore has trace \(b_i\) for each \(i\).
The terminal matrices use words in \(N\) and have those ranks over \(N\) by restriction.
Isometries onto all the ranges exist by the polar decompositions of the full column matrices.

At a step let \(K\) be the kernel just described in the preimage of the common tuple subgroup.
The displayed \(M_i\) are polynomials of nonnegative degrees over \(U_K\) in a lift of degree one, with constant matrices \(M_{i,0}\).
This follows by removing the appropriate powers of the lift from the words on the right.
All \(Y_j\) are over \(U_N\subset U_K\).
The rank comparison on height intervals from C3041 applies to the concatenation of the \(Y_j M_{i_j}\).
Its proof used only the full column ranks of \(M_i,M_{i,0}\) to pass between them and the isometries.
It did not require a division hypothesis on the other operators.
All these calculations can be made in the preimage group by subgroup inclusion.
Changing isometries at a common range between two steps only multiplies the concatenation on the right by a block unitary in the whole group.

If the cost list is finite in both logarithmic parts, the positive polar factors of \(M_i,M_{i,0}\) are units of the matrix logarithmic ring.
For the volume comparison we also need the coefficients of the polynomials to be in this ring.
This is why the displayed coefficient matrices are also included in \(\mathcal E\).
After removal of the powers of the lift their products by group unitaries still lie in the logarithmic ring by preservation of singular laws, and terms of equal degree can be added there.
Thus the volume argument of C3041 applies to the same concatenation, including its compression by the adjoint polar isometry of the constant matrix of that test when its logarithm is finite.
For each occurrence the cost is at most \(L_+(M_i)+L_-(M_{i,0})\).
Summing over the steps yields (2).
The data used for both comparisons are independent of every test matrix \(Y_j\).

### The length cut

Choose \(u\) at least as large as the integers in C3033 (2) for the finitely many scalar expressions and the full cost list.
Integral rank of a scalar is zero or one and gives precisely test 2.
Use the union of the polynomial lists there and enlarge \(C\) to absorb the finite sum of their constants.
For each required tuple choose \(u\) also strictly greater than the sum of its word lengths before substitution.
Then its evaluated entries in the quotient have total length less than \(R\).
A nontrivial generated subgroup maps onto the integers by projecting at the first nontrivial layer in C3033 (1), or by local indicability in the terminal group if it lies there.
At a nontrivial layer its finitely generated image projects nontrivially to a free group, so maps onto the integers as in C3033.
This gives test 1 and proves (3).
The pullback assertion is the homomorphism case of C3033.

The finite search uses existing local arguments for ordered degree data and compact tables.
The new selection keeps all row bases during the existence proof but tests only finitely many polynomial matrices and their reductions on actual groups.
In particular the proof does not identify a single cyclic quotient that works uniformly at nearby markings.

## Current assessment

[Selected decision](#decision-reviewed-finite-specialization)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T07:08 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Computable finite conditions on tuple subgroups and scalar units giving simultaneous specialization of ranges and quantitative logarithmic volume comparisons for every test over the normal subgroup. |
| argument | [Argument](#argument) | Ordered degree data, right fractions for all row bases, selection by finite equality tests, simultaneous cyclic comparisons and control at a fixed fraction of the length radius. |
| dependency | [C3041](Yin_C_A3041_v1.md#decision-reviewed-specialization) | All row bases, strict descent in one cyclic direction and the two analytic comparisons for full column matrix polynomials. |
| dependency | [C1431](Yin_C_A1431_v1.md#decision-reviewed-positive-tor) | Complexity and homogeneous terms with coefficients in a division ring. |
| dependency | [C1271](Yin_C_A1271_v1.md#decision-reviewed-coefficient-heights) | Degrees with a noncyclic limiting order, common multiples by boxes and a cyclic direction preserving finitely many comparisons. |
| dependency | [C1439](Yin_C_A1439_v1.md#decision-reviewed-corner-tables) | Finite selection of an integer functional and use of actual height choices on subgroups. |
| dependency | [C1582](Yin_C_A1582_v1.md#decision-reviewed-exact-kernel-tests) | Compact tables with finite equality and degree tests and the effective search for covers. |
| dependency | [C3033](Yin_C_A3033_v1.md#decision-reviewed-total-length) | Lengths, scalar integrality and both logarithmic bounds for fixed expressions. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Matrix logarithmic ring and the cyclic lower bound used in the volume step. |

### Decision reviewed-finite-specialization

| Field | Value |
| --- | --- |
| date | 2027-01-02T07:13 |
| status | proved |
| reason | The order comparisons and exact identities admit a finite cover by successful choices. On actual inputs the same tuple direction works for all matrices at each step. The cost includes the polynomial coefficients, and applies simultaneously to all tests with logarithm taken on the whole input. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Computable finite conditions on tuple subgroups and scalar units giving simultaneous specialization of ranges and quantitative logarithmic volume comparisons for every test over the normal subgroup. |
| argument | [Argument](#argument) | Ordered degree data, right fractions for all row bases, selection by finite equality tests, simultaneous cyclic comparisons and control at a fixed fraction of the length radius. |
| dependency | [C3041](Yin_C_A3041_v1.md#decision-reviewed-specialization) | All row bases, strict descent in one cyclic direction and the two analytic comparisons for full column matrix polynomials. |
| dependency | [C1431](Yin_C_A1431_v1.md#decision-reviewed-positive-tor) | Complexity and homogeneous terms with coefficients in a division ring. |
| dependency | [C1271](Yin_C_A1271_v1.md#decision-reviewed-coefficient-heights) | Degrees with a noncyclic limiting order, common multiples by boxes and a cyclic direction preserving finitely many comparisons. |
| dependency | [C1439](Yin_C_A1439_v1.md#decision-reviewed-corner-tables) | Finite selection of an integer functional and use of actual height choices on subgroups. |
| dependency | [C1582](Yin_C_A1582_v1.md#decision-reviewed-exact-kernel-tests) | Compact tables with finite equality and degree tests and the effective search for covers. |
| dependency | [C3033](Yin_C_A3033_v1.md#decision-reviewed-total-length) | Lengths, scalar integrality and both logarithmic bounds for fixed expressions. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Matrix logarithmic ring and the cyclic lower bound used in the volume step. |
| review | [R3037](../audits/reviews/Yin_R_A3037_v1.md#finding) | Independent check of the table construction, joint descent, finite selection, analytic transfer and length bounds. |
